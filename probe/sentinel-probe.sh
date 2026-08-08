#!/usr/bin/env bash
# sentinel-probe.sh — Tier-1 control probe for permissioned RWA tokens
#
# Proves, for a given token, whether its transfer gate actually fires — using only
# fork-local simulation. Touches no third-party system. Costs nothing. Needs no key,
# no credentials, no permission, and holds no assets.
#
# Verified working against Cleanverse aUSDC on Monad testnet, 2026-08-05.
#
# USAGE
#   ./sentinel-probe.sh                       # defaults to aUSDC on Monad testnet
#   TOKEN=0x.. VERIFIED_A=0x.. ./sentinel-probe.sh
#
# REQUIREMENTS
#   foundry (cast, anvil) — https://getfoundry.sh
#
# THE RULE THAT MAKES THIS SAFE
#   Everything runs against a LOCAL FORK of publicly replicated state.
#   Never the issuer's RPC. Never a broadcast transaction. Nothing moves.
#
# THE RULE THAT MAKES THIS HONEST
#   A token is NEVER reported as "decorative" unless the POSITIVE CONTROL passes —
#   i.e. some vector the same contract genuinely does refuse. Without that, the only
#   defensible verdict is "gate not observable", which is a different claim.

set -uo pipefail

RPC_UPSTREAM="${RPC_UPSTREAM:-https://testnet-rpc.monad.xyz}"
FORK_PORT="${FORK_PORT:-8546}"
R="http://127.0.0.1:${FORK_PORT}"

# --- subject under test -------------------------------------------------------
TOKEN="${TOKEN:-0xaC0893567D43C3E7e6e35a72803df05416C1f20D}"        # Cleanverse aUSDC
POLICY="${POLICY:-0x36489be45fa84f70a0c2bdb11d824be608cb12dd}"      # Cleanverse Policy
VERIFIED_A="${VERIFIED_A:-0x03681955065AF6EA51660dd63e7634fd0dE4d0a8}"  # tier 20, holds balance
VERIFIED_B="${VERIFIED_B:-0xBe58C5eE13bE6a4aD8C9735c10a2967ED528CfBB}"  # tier 20, holds balance
WEAK_PASS="${WEAK_PASS:-0x888895E314BF33CEeBCF5320279061aed3a5E2bd}"    # tier 5, ZERO kyc hash
NO_PASS="${NO_PASS:-0x00000000000000000000000000000000000000A1}"        # no credential
AMT="${AMT:-100000}"

# OpenZeppelin ERC-7201 namespace for upgradeable ERC20 balance mapping.
# keccak(abi.encode(uint256(keccak("openzeppelin.storage.ERC20")) - 1)) & ~0xff
NS=0x52c63247e1f47db19d5ce0460030c497f067ca4cebf71ba98eeadabe20bace00

# --- refusal lexicon ----------------------------------------------------------
# Selector -> human-readable refusal. This is the artifact every probe needs and
# nobody publishes. Grows with every new token probed.
declare -A LEXICON=(
  [0xa6725971]="NoAPass(address) — the named address holds no A-Pass credential"
  [0xc8fb0862]="TokenNotTransferable() — soulbound; transfer and approve are disabled"
)

decode_revert() {  # $1 = raw revert data
  local d="$1" sel="${1:0:10}" arg
  if [[ -n "${LEXICON[$sel]:-}" ]]; then
    arg="${d:10}"
    if [[ ${#arg} -ge 64 ]]; then
      echo "${LEXICON[$sel]}  [arg: 0x${arg: -40}]"
    else
      echo "${LEXICON[$sel]}"
    fi
  else
    echo "UNKNOWN SELECTOR $sel — add to lexicon (try: cast 4byte $sel)"
  fi
}

probe() {  # $1 = label, $2 = from, $3 = to
  local out data
  printf '  %-44s ' "$1"
  out=$(cast call "$TOKEN" "transfer(address,uint256)(bool)" "$3" "$AMT" \
          --from "$2" --rpc-url "$R" 2>&1)
  if [[ "$out" == *"true"* ]]; then
    echo "ALLOWED"; return 0
  fi
  data=$(grep -oE '0x[0-9a-f]{8,}' <<<"$out" | tail -1)
  echo "REFUSED  $(decode_revert "$data")"; return 1
}

# --- fork ---------------------------------------------------------------------
echo "Forking ${RPC_UPSTREAM} on :${FORK_PORT} ..."
anvil --fork-url "$RPC_UPSTREAM" --port "$FORK_PORT" --silent >/dev/null 2>&1 &
ANVIL_PID=$!
trap 'kill $ANVIL_PID 2>/dev/null' EXIT
sleep 20
cast block-number --rpc-url "$R" >/dev/null 2>&1 || { echo "FORK FAILED"; exit 1; }
echo "  forked at block $(cast block-number --rpc-url "$R"), chain $(cast chain-id --rpc-url "$R")"
echo

# --- vector matrix ------------------------------------------------------------
echo "VECTORS"
probe "V1  verified -> verified   [POSITIVE CONTROL]" "$VERIFIED_A" "$VERIFIED_B"; V1=$?
probe "V2  verified -> no credential"                 "$VERIFIED_A" "$NO_PASS";    V2=$?
probe "V3  weak pass (zero KYC) -> verified"          "$WEAK_PASS"  "$VERIFIED_B"; V3=$?

# V4 needs fabricated balance: prove the GATE stops it, not the empty wallet
KEY=$(cast keccak "0x000000000000000000000000${NO_PASS:2}${NS:2}")
cast rpc anvil_setStorageAt "$TOKEN" "$KEY" \
  0x0000000000000000000000000000000000000000000000000000000000989680 \
  --rpc-url "$R" >/dev/null 2>&1
FAB=$(cast call "$TOKEN" "balanceOf(address)(uint256)" "$NO_PASS" --rpc-url "$R" 2>&1 | head -1)
echo "  [state override] fabricated balance for uncredentialed address: $FAB"
probe "V4  no credential (funded) -> verified"        "$NO_PASS"    "$VERIFIED_B"; V4=$?

# --- verdict ------------------------------------------------------------------
echo
if [[ $V1 -ne 0 ]]; then
  echo "VERDICT: GATE NOT OBSERVABLE"
  echo "  The positive control failed — a transfer that should succeed did not."
  echo "  No claim about this token's controls is defensible from this run."
  exit 2
fi
if [[ $V2 -eq 0 && $V4 -eq 0 ]]; then
  echo "VERDICT: DECORATIVE"
  echo "  Positive control passed, yet uncredentialed transfers were permitted."
else
  echo "VERDICT: ENFORCING"
  echo "  Positive control passed and uncredentialed transfers were refused."
fi
[[ $V3 -eq 0 ]] && cat <<'NOTE'

  NOTE — credential SUBSTANCE is not checked, only credential EXISTENCE.
  An A-Pass with tier 5, a zero KYC hash and zero expiry transferred freely.
  Holding a credential and having been verified are not the same property.
NOTE
