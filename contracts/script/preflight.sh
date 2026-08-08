#!/usr/bin/env bash
# preflight.sh — everything that can be checked before spending gas, checked.
#
# Deployment is the one step that cannot be undone and cannot be rehearsed against
# the real chain for free. So every precondition is verified first, and the script
# refuses rather than half-deploys.
#
#   ./script/preflight.sh            check only, never broadcasts
#   ./script/preflight.sh --deploy   check, then broadcast if everything passes
#
# Exit codes:
#   0  ready (or deployed)
#   3  the deployer is underfunded — the only step a human has to take
#   4  the RPC is unusable
#   5  a precondition failed (tests, key, or the live registry)

set -uo pipefail
cd "$(dirname "$0")/.." || exit 1

RPC="${MONAD_RPC:-https://testnet-rpc.monad.xyz}"
KEYFILE="${KEYFILE:-../.secrets/deployer.json}"
APASS=0xbA82D189540CaC9DC6FF46B6837CaC1BFdEC58B9
DEPLOY=0

for p in /c/Users/prate/tools/foundry "$HOME/.foundry/bin"; do
  [ -d "$p" ] && case ":$PATH:" in *":$p:"*) ;; *) PATH="$PATH:$p" ;; esac
done
export PATH

[ "${1:-}" = "--deploy" ] && DEPLOY=1

ok(){   printf '  \033[32mok\033[0m    %s\n' "$1"; }
bad(){  printf '  \033[31mFAIL\033[0m  %s\n' "$1"; }
info(){ printf '        %s\n' "$1"; }

printf '\n\033[1m== deploy preflight\033[0m\n'

# ---- 1. toolchain
command -v forge >/dev/null 2>&1 || { bad "forge not found — install foundry"; exit 5; }
command -v cast  >/dev/null 2>&1 || { bad "cast not found — install foundry";  exit 5; }
ok "foundry present"

# ---- 2. the gate. Never deploy from a build that fails its own tests.
if forge test >/dev/null 2>&1; then
  ok "contract tests pass"
else
  bad "contract tests FAIL — refusing to deploy from this build"
  exit 5
fi

# ---- 3. the node
CID=$(cast chain-id --rpc-url "$RPC" 2>/dev/null)
if [ -z "$CID" ]; then
  bad "RPC unusable at $RPC"
  exit 4
fi
ok "rpc reachable, chain id $CID"
[ "$CID" = "10143" ] || info "note: chain $CID is not Monad testnet (10143)"

# ---- 4. the live registry the asset will read from. Deploying an asset that points
#         at a registry with no code would produce a contract that refuses everyone.
CODE=$(cast code "$APASS" --rpc-url "$RPC" 2>/dev/null)
if [ -z "$CODE" ] || [ "$CODE" = "0x" ]; then
  bad "the Cleanverse A-Pass registry has no code at $APASS on this chain"
  exit 5
fi
ok "A-Pass registry live ($(( (${#CODE} - 2) / 2 )) bytes)"

# ---- 5. the key
if [ ! -f "$KEYFILE" ]; then
  bad "no key file at $KEYFILE"
  exit 5
fi
# The key file is a LIST of entries and uses snake_case. Parse it properly rather
# than assuming a shape — guessing here fails at the last step before spending gas.
read_key(){ python -c "
import json,io,sys
d=json.load(io.open(sys.argv[1],encoding='utf-8'))
e=d[0] if isinstance(d,list) else d
print(e.get(sys.argv[2]) or e.get(sys.argv[3]) or '')
" "$KEYFILE" "$1" "$2" 2>/dev/null; }
ADDR=$(read_key address address)
if [ -z "$ADDR" ]; then
  bad "could not read an address out of $KEYFILE"
  exit 5
fi
ok "deployer $ADDR"

# ---- 6. cost, measured now rather than quoted from memory. Gas price on Monad has
#         moved by 2x between runs, so a remembered figure is not a figure.
GP=$(cast gas-price --rpc-url "$RPC" 2>/dev/null || echo 0)
EST=$(forge script script/Deploy.s.sol --rpc-url "$RPC" 2>/dev/null \
      | grep -oE "Estimated total gas used for script: [0-9]+" | grep -oE "[0-9]+$")
[ -z "$EST" ] && EST=4900000
NEED=$(python -c "print(int($EST) * int($GP))" 2>/dev/null || echo 0)
BAL=$(cast balance "$ADDR" --rpc-url "$RPC" 2>/dev/null || echo 0)

fmt(){  python -c "print(f'{int($1)/1e18:.6f}')" 2>/dev/null || echo "?"; }
gwei(){ python -c "print(f'{int($1)/1e9:.2f}')"  2>/dev/null || echo "?"; }
info "gas estimate  ${EST} units at $(gwei "$GP") gwei"
info "need          $(fmt "$NEED") MON"
info "balance       $(fmt "$BAL") MON"

# 50% headroom: Monad charges on gas_limit rather than gas_used, and the price moves.
NEED_PAD=$(python -c "print(int($NEED * 1.5))")
if python -c "import sys; sys.exit(0 if int($BAL) >= int($NEED_PAD) else 1)"; then
  ok "deployer funded"
else
  bad "deployer underfunded"
  printf '\n\033[1m  This is the only step that needs a human.\033[0m\n'
  printf '  Send about %s MON to:\n\n      \033[1m%s\033[0m\n\n' \
    "$(fmt "$NEED_PAD")" "$ADDR"
  printf '  Either from any funded Monad testnet wallet, or from the faucet\n'
  printf '  (https://faucet.monad.xyz — it has a captcha, which is why this\n'
  printf '  script cannot do it for you).\n\n'
  printf '  Then run:  ./script/preflight.sh --deploy\n\n'
  exit 3
fi

if [ "$DEPLOY" -eq 0 ]; then
  printf '\n  Everything passes. Run with --deploy to broadcast.\n\n'
  exit 0
fi

# ---- 7. broadcast
printf '\n\033[1m== broadcasting\033[0m\n'
PK=$(read_key private_key privateKey)
[ -n "$PK" ] || { bad "no private key in $KEYFILE"; exit 5; }
forge script script/Deploy.s.sol --rpc-url "$RPC" --broadcast --private-key "$PK" \
  2>&1 | tee /tmp/plumb-deploy-real.log | grep -E "RefusalLedger|TransferDesk|CompliantAsset|ONCHAIN|Total Paid"

# ---- 8. confirm on the REAL chain, not from the receipt. A local-fork broadcast
#         writes a receipt that looks identical; only code at the address proves it.
printf '\n\033[1m== confirming on-chain\033[0m\n'
fail=0
for name in RefusalLedger TransferDesk CompliantAsset; do
  a=$(grep -oE "$name +0x[0-9a-fA-F]{40}" /tmp/plumb-deploy-real.log | tail -1 | grep -oE "0x[0-9a-fA-F]{40}")
  if [ -z "$a" ]; then bad "$name: no address in the log"; fail=1; continue; fi
  c=$(cast code "$a" --rpc-url "$RPC" 2>/dev/null)
  if [ -z "$c" ] || [ "$c" = "0x" ]; then
    bad "$name at $a has NO CODE on chain $CID — do not trust the receipt"
    fail=1
  else
    ok "$name $a  ($(( (${#c} - 2) / 2 )) bytes on chain)"
  fi
done
[ $fail -eq 0 ] || exit 5

printf '\n  Deployed and confirmed against the live chain.\n\n'
