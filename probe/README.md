# Control probe

**Does this permissioned token's transfer gate actually fire, or is it decorative?**

Answers that question with evidence, for any ERC-20-shaped permissioned token, using only
fork-local simulation. Costs nothing. Needs no key, no credentials, no permission, no assets,
and no cooperation from anyone.

Verified working against Cleanverse A-Tokens on Monad testnet and Base Sepolia, 2026-08-05.

---

## The two rules

**1. Safety — fork-local only.**
Everything adversarial runs against a *local copy* of publicly replicated state. Never the
issuer's RPC. Never a broadcast transaction. Nothing moves, nothing is spent, nothing is
touched. This is not a policy we follow, it is the architecture: there is no code path that
sends a transaction.

**2. Honesty — the positive control gates every negative claim.**
A token is **never** reported `DECORATIVE` unless the positive control passed — some vector
this same contract genuinely *does* allow, proving the gate is observable at all. Without
that, the only defensible verdict is `GATE_NOT_OBSERVABLE`, which is a different claim.

That rule is enforced in code and covered by an exhaustive test
(`test_never_decorative_without_positive_control`). If it ever fails, this tool is unsafe to
publish from.

---

## Quick start

```bash
# one token, human-readable, with state-override demo
./sentinel-probe.sh

# every A-Token on a chain
anvil --fork-url https://testnet-rpc.monad.xyz --port 8546 --silent &
python scan.py --chain monad --rpc http://127.0.0.1:8546 --fabricate

python -m unittest discover -s test -v
```

Requires [foundry](https://getfoundry.sh) (`cast`, `anvil`) and Python 3.9+. No pip
dependencies — the RPC client is stdlib `urllib`.

---

## Exit codes

Scriptable. A non-zero exit always means *do not trust the output file*.

| Code | Meaning |
|---|---|
| `0` | scan completed |
| `2` | bad arguments — unknown chain or flag |
| `3` | `--fabricate` requested but the endpoint is not a fork (prints the exact `anvil` command to fix it) |
| `4` | everything unreachable **because of the node** — `DOWN` or `RESTRICTED`. **Not a finding** |

### Preflight — three states, three different meanings

Before interpreting any result the scanner establishes *which* failure it is looking at.
These look identical downstream and mean completely different things:

| State | Meaning | If everything then fails |
|---|---|---|
| `DOWN` | the endpoint does not answer at all | exit 4 — about the node |
| `RESTRICTED` | answers `eth_chainId` but **rejects `eth_call`** — typical of a rate-limited or method-restricted public node | exit 4 — says **nothing** about whether the contracts exist |
| `HEALTHY` | `eth_call` works | exit **0** and reported as a **FINDING**: the contracts are absent at those addresses |

Conflating `RESTRICTED` with "contracts absent" would have produced a confident, wrong
claim about Cleanverse's deployments on Ethereum, Polygon and BSC. It nearly did.

`--limit` never overwrites a full scan; it writes `scan-<chain>-partial<N>.json` instead.

## Verdicts

| Verdict | Meaning |
|---|---|
| `ENFORCING` | Positive control passed **and** an uncredentialed recipient was refused |
| `DECORATIVE` | Positive control passed **and** an uncredentialed recipient was permitted |
| `GATE_NOT_OBSERVABLE` | Positive control failed, or no credentialed holder could be established. **No claim is made** |
| `NO_SUPPLY` | `totalSupply() == 0` — a deployment, not a market. Nothing to gate |
| `UNREACHABLE` | Contract did not answer `totalSupply()` |

## Vectors

| Vector | What it tests |
|---|---|
| `V1_positive_control` | credentialed → credentialed. Must pass before any negative claim |
| `V2_to_uncredentialed` | credentialed → address with no credential |
| `V3_self` | credentialed → self |
| `V4_zero_to_uncredentialed` | zero-amount to uncredentialed — does the gate check identity *before* amount? |

## Balance fabrication (`--fabricate`)

Most permissioned tokens have no holder we can borrow, so the positive control is impossible
and no verdict can be reached. `--fabricate` writes a balance into the **local fork** for a
known credentialed holder so the control can run.

It fabricates **holdings, never credentials**, and every record that used it carries
`"fabricated_balance": true` plus an explicit note. Fork only — `anvil_setStorageAt` fails
harmlessly against a real node.

The slot is derived from OpenZeppelin's ERC-7201 namespace for `ERC20Upgradeable`:

```
namespace = keccak(abi.encode(uint256(keccak("openzeppelin.storage.ERC20")) - 1)) & ~0xff
          = 0x52c63247e1f47db19d5ce0460030c497f067ca4cebf71ba98eeadabe20bace00
key       = keccak(pad32(holder) ++ namespace)
```

The key depends only on the holder, so one key works for every `ERC20Upgradeable` contract.
Precomputed in `BALANCE_SLOT` to avoid a keccak dependency.

---

## The refusal lexicon

`lexicon.json` maps revert selectors to plain English. **Every on-chain rejection today is an
unreadable hex string**; this is the translation, and nobody publishes it.

Every selector the scans have seen, each with provenance and a **kind**. Three are listed as `unidentified`: they are real — live reverts returned them — but no name has been established for them, and an admitted gap is better than a
plausible guess that would be read as a translation.


| Selector | Signature | Kind | Meaning |
|---|---|---|---|
| `0xa6725971` | `NoAPass(address)` | compliance | the named address holds no credential |
| `0x9742a8f1` | _unidentified_ | unidentified | observed in live reverts (8x); no name established — see note in lexicon.json |
| `0x51d86cca` | _unidentified_ | unidentified | observed in live reverts (4x); no name established — see note in lexicon.json |
| `0xe3e32fdb` | _unidentified_ | unidentified | observed in live reverts (1x); no name established — see note in lexicon.json |
| `0xc8fb0862` | `TokenNotTransferable()` | compliance | soulbound — transfer and approve disabled |
| `0x308b32a5` | `CountryBlacklisted(address)` | compliance | blocked by a jurisdiction rule |
| `0x8a4e1859` | `ComplianceFailed(address)` | compliance | failed the token's rule set (tier / group) |
| `0x649815a5` | `TokenIsPaused()` | compliance | globally paused; no transfer can proceed |
| `0xe450d38c` | `ERC20InsufficientBalance(address,uint256,uint256)` | **mechanical** | sender holds too little — **not a gate decision** |
| `0x259ba1ad` | `TokenNotRegistered()` | **registration** | the Policy engine has no record of this token and will not rule on it — **not a refusal** |

**Discovered** selectors end there. The eight below are **constructed**, not discovered —
this project's own `TransferDesk` writes them into its `RefusalLedger` as
`bytes4(uint32(uint8(Eligibility.Reason.X)) | 0x52464e00)`, so a stored record states
*which* rule refused and is checkable against the reason rather than against our prose.
They are **not function signatures and not in the 4byte registry**, and they are listed
separately so nobody mistakes one for a selector observed in the wild.

| Selector | Marker | Kind | Meaning |
|---|---|---|---|
| `0x52464e01` | `RFN:NoCredential` | compliance | no A-Pass credential at all |
| `0x52464e02` | `RFN:Frozen` | compliance | the credential exists but its status is not active |
| `0x52464e03` | `RFN:Expired` | compliance | the credential has expired |
| `0x52464e04` | `RFN:NoExpirySet` | compliance | the credential has no expiry set and the issuer requires one |
| `0x52464e05` | `RFN:NoKycBehindIt` | compliance | the credential has no KYC behind it — a pass with nothing under it |
| `0x52464e06` | `RFN:TierTooLow` | compliance | tier below the issuer's stated minimum |
| `0x52464e07` | `RFN:SubTierTooLow` | compliance | sub-tier below the issuer's stated minimum |
| `0x52464e08` | `RFN:WrongGroup` | compliance | the group is not one the issuer accepts |

Without these the UI rendered our *own* refusals as `unknown selector — reported, not
guessed`: honest, but useless on a page whose whole purpose is the plain-English reading.

**A third `kind`, and why it had to exist.** `TokenNotRegistered()` is returned for
*any* unregistered token **regardless of the parties** — the same answer for a fully
eligible pair as for a fully ineligible one. So it is a statement about the token's
registration, not about anybody's eligibility. Counting it as a compliance refusal
would report an unregistered token as gated; counting it as mechanical would be wrong
too. It is `kind: registration`, and `is_registration()` keeps it out of both buckets.

**Why `kind` matters.** A positive control that failed *mechanically* has told you
nothing about the gate. Conflating the two was a real bug: CWUSD was reported
`GATE_NOT_OBSERVABLE` when the sender simply held no balance. Now a mechanical failure
triggers a fabricate-and-retry instead of discarding the token.

**An unknown selector is never assumed mechanical** — that would let an unrecognised
compliance error silently license a verdict.

`NoAPass` was not in the 4byte registry and was recovered by selector brute-force. Note that
it carries the failing address in its payload — **the error names *who* failed**, not merely
that something did.

Two selectors resist identification and are recorded under `_pending` as **unknown**:
`0x9742a8f1` (blocks *credentialed* holders on 4 tokens) and `0x51d86cca`. They are reported
as unknown rather than guessed. Adding an entry requires either a `cast sig` match or a 4byte
hit — enforced by `TestLexiconIntegrity`.

---

## Reproducing a finding

Every claim is a proposition about code and state at a named block, re-derivable by anyone:

```bash
cast call <token> "transfer(address,uint256)(bool)" <uncredentialed> 100000 \
  --from <credentialed-holder> --rpc-url <rpc>
```

Results land in `results/scan-<chain>.json` with every vector, every raw revert payload, the
sender and recipient used, and whether fabrication was involved.

## Files

```
sentinel-probe.sh   single-token demo, human-readable, includes the state-override proof
scan.py             multi-token scanner, JSON output
lexicon.json        refusal lexicon, with provenance and a pending list
test/test_scan.py   22 tests; the invariant test is the important one
results/            tokens.tsv (universe) and scan-<chain>.json (findings)
```

## What this does not do

It measures the **code layer only**. A control enforced by an off-chain signed order, a
compliance oracle, a sequencer policy, or a front-end will look absent to a fork and must be
reported `GATE_NOT_OBSERVABLE`, never `DECORATIVE`. That distinction is the whole reason the
positive control exists, and it is the tool's honest limit — 21 of ~22 documented RWA failures
happened off-chain, where no simulator reaches.
