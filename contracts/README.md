# contracts — a refusal that outlives the transaction

Every compliance system on-chain can prove what it permitted. None can prove what it
stopped. Chainlink's ACE documentation says so directly: it indexes *"only successful
transactions, since the `PolicyRunComplete` event is only persisted on-chain when the
transaction succeeds."*

These four contracts close that gap, and one of them cost a redesign to get right.

```bash
forge test                                     # 76 tests
forge test --match-path 'test/ForkMonad.t.sol' \
  --fork-url https://testnet-rpc.monad.xyz     # 8 more, against the LIVE registry
./script/preflight.sh                          # every deploy precondition, no gas spent
./script/preflight.sh --deploy                 # broadcast, then confirm code on-chain
```

---

## The trade nobody in this category has made

The first `TransferDesk` recorded the refusal *before* reverting, on the assumption
that ordering was enough. **It is not. A revert rolls back the entire transaction,
including the ledger write made earlier in the same call.** The test caught it; the
contract had a comment confidently claiming otherwise.

There is no clever ordering that fixes this. On the EVM, durability and reverting are
mutually exclusive: for a refusal to persist, **the refusing transaction has to
succeed.**

So `send` does not revert when a transfer is refused. It records, moves nothing, and
returns `false`. That is a real cost, and it is not hidden:

- callers **must** check the returned `moved` flag. One that ignores it will believe a
  refused transfer went through, and there is a test asserting exactly that hazard.
- `sendOrRevert` keeps the familiar throw and **loses the record**.
  `test_TheRevertingVariantLosesIt` sends the identical refusal down both paths and
  asserts only one survives, so nobody can quietly revert the decision.

## The four contracts

| | |
|---|---|
| **`CompliantAsset`** | ERC-20 that re-checks eligibility on **every** transfer, not just at issuance. No pause, no freeze, no forced transfer, no upgrade, no rescue. |
| **`Eligibility`** | Checks credential **substance**, not existence. Returns *which* requirement failed, never a bare false. |
| **`Disclosure`** | Immutable terms. An issuer that will not state the insolvency waterfall or the price basis **cannot deploy at all**. |
| **`RefusalLedger`** | Append-only evidence of decisions — refusals as well as allows. No update, no delete, no admin. |
| **`TransferDesk`** | Routes a transfer so the refusal actually persists. See above. |

## What is deliberately absent

**No pause. No freeze. No forced transfer. No admin key that can move or seize a
holder's balance.** An issuer who can confiscate has not sold you an asset, and every
"compliance" backdoor in this category is that. The issuer controls issuance and
redemption; it does not control you.

**No upgradeability.** Cleanverse's own contracts are UUPS proxies whose upgrade
authority cannot be determined from the chain — that is the actual root of trust in
their stack, and it is unknowable. These rules are the rules, permanently.

**Exit is never gated.** A holder who becomes ineligible can still redeem. Trapping
them would be confiscation by another name, and there is a fork test for it.

## Mechanical is not compliance

A short balance is not a gate decision. Recording one as `Refused` would manufacture a
false "compliance blocked me" claim — exactly what this ledger exists to make
impossible. The desk classifies those as `RefusedMechanical`, and
`tallyByAsset` counts them separately so the number an auditor reads is not inflated.

The refusal selector encodes *which* rule fired (`RFN` + the reason ordinal), so a
record is checkable against the reason rather than against our prose for it.

## Proven on a real deployment

Broadcast to a Monad fork, then exercised — not a dry run:

```
issue → credentialed holder ....... balance 1,000,000
issue → tier-5 zero-KYC hole ...... REVERTED, balance stays 0
desk.send → credentialed .......... moved 500,  ledger 0 → 1
desk.send → tier-5 zero-KYC ....... moved 0,    ledger 1 → 2   ← the refusal PERSISTED
tally: 1 allowed, 1 refused, 0 mechanical
```

The stored refusal reads `0x52464e05` = `RFN` + ordinal 5 = `NoKycBehindIt`. Nothing
moved, and the refusal is still there afterwards, decodable without our tooling.

## The fork tests are the ones that matter

`test/ForkMonad.t.sol` runs against the **real** Cleanverse registry at
`0xbA82…58B9`, not a mock we wrote. It pins the live credential the whole thesis rests
on and asks Cleanverse's own Policy contract and our gate the same question:

```
0x888895…E2bd — active, tier 5, expirationTime 0, currentKycHash 0x0

  cleanverse policy  canTransfer → true
  plumb              → refused: "credential has no KYC behind it"
```

If Cleanverse ever backfills that KYC hash, **the test fails and the claim comes
down.** That is the point of pinning it.

## Deploying

`./script/preflight.sh` checks everything checkable before spending gas: foundry
present, **contract tests passing** (never deploy from a failing build), RPC
reachable, the live A-Pass registry actually has code, the key parses, and the cost
measured *now* — Monad's gas price has moved 2× between runs, so a remembered figure
is not a figure.

With `--deploy` it broadcasts, then confirms by reading **code at each address on the
real chain**. A local-fork broadcast writes a receipt that looks identical — same
chain id, status `0x1` — so the receipt alone is never trusted.

| exit | |
|---|---|
| `0` | ready, or deployed and confirmed |
| `3` | deployer underfunded — the only step that needs a human |
| `4` | RPC unusable |
| `5` | a precondition failed |
