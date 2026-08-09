# End-to-end judge walkthrough — real transactions, multiple wallets

**Date:** 2026-08-09 · **Chain:** Monad Testnet (10143)

Not a fixture, not a fork, not a simulation. Five transactions from three different
wallets against the deployed contracts, each one predicted before it was sent and
checked against the prediction afterwards.

## The wallets

| Role | Address | Credential |
|---|---|---|
| Issuer / deployer | `0xa79E4D3B7cb21C11C05588a449BeFfE16476CfA6` | none |
| QA wallet B | `0x139B7Ec10EA8B85779C4A4Fefcd79Fff96961f3c` | none, by design |
| QA wallet C | `0xF58856AC649d52DA2378Fd75800CE5FB146CB5AD` | none, by design |
| Real holder, tier 20 | `0x03681955065AF6EA51660dd63e7634fd0dE4d0a8` | live A-Pass, real KYC hash |
| Real holder, tier 28 | `0x83C130ed9fb92830F09ea2b30E49009EF03065Bb` | live A-Pass, real KYC hash |
| No credential | `0x00000000000000000000000000000000000000A1` | `ownerOf` reverts for it |

B and C were generated for this run and funded 0.08 MON each from the issuer. They
hold no A-Pass on purpose: the refusal path needs an uncredentialed sender, and using
a real holder's wallet is impossible because their keys are not ours.

## Predicted first, with the view function

`CompliantAsset.checkTransfer(from, to, 1)` was called for every pair *before* any
transaction was sent, so the run had something to be wrong against:

| from → to | allowed | failing party | reason |
|---|---|---|---|
| B → tier-20 holder | false | B | 1 `NoCredential` |
| C → no-credential | false | C | 1 `NoCredential` |
| tier-20 holder → no-credential | false | **the recipient** | 1 `NoCredential` |
| tier-20 holder → tier-28 holder | **true** | — | 0 `Eligible` |

The third row is the one that matters: a fully credentialed sender is refused because
the *recipient* has no credential. The fourth is the positive control — without it,
"refused" could just mean the gate refuses everything.

## What was sent

| # | Wallet | Call | tx | status |
|---|---|---|---|---|
| 1 | Issuer | `CompliantAsset.issue(tier20, 1000000)` | `0x0e3dfbd0ece3be1bf607b0d567151e356c6f8ec0ca3f3f64a1783eeabd7298b8` | `0x1` |
| 2 | Issuer | `TransferDesk.attest(asset, tier20, tier28, 100000)` | `0x91f7eb8952f2c6baa38491beaaae178c929929244cd2effe655008b778e72ba3` | `0x1` |
| 3 | Issuer | `TransferDesk.attest(asset, tier20, noPass, 1)` | `0x10bd1f68842fedb153febb8cd3b1329905d07d7956484988ec2199804c8f80a9` | `0x1` |
| 4 | **B** | `TransferDesk.send(asset, tier20, 1)` | `0xcead2c62e35c35a9597c5c7e5b707c32ae0b37bd6c644a0fc7ce61000e91949d` | `0x1` |
| 5 | **C** | `TransferDesk.send(asset, noPass, 1)` | `0xe7fc30191b47579d31d4f2886adbc0244f4a74cccd62cf5314d2f06896aaf8b1` | `0x1` |

**Every refusal transaction succeeded.** That is the whole thesis in one column: the
transfer did not happen, the record of the refusal did, and `status 0x1` is why it
survived.

The ledger went from **4 decisions to 8**. `issue` writes no ledger record — it is a
mint, not a desk decision — so five transactions produced four records.

## What the ledger holds now

`RefusalLedger.tallyByAsset(asset)` → **allowed 2 · refused 4 · mechanical 2 ·
unobservable 0**.

| record | outcome | selector | meaning |
|---|---|---|---|
| 4 | `Allowed` | — | tier-20 → tier-28, permitted. The positive control. |
| 5 | `Refused` | `0x52464e01` | `RFN` + reason 1: no A-Pass credential at all, on the **recipient** |
| 6 | `RefusedMechanical` | — | wallet B holds no tokens |
| 7 | `RefusedMechanical` | — | wallet C holds no tokens |

## Where the run corrected us

Records 6 and 7 were predicted as compliance refusals and recorded as **mechanical**.
The contract is right and the prediction was incomplete. `TransferDesk._classify`
does this deliberately:

```solidity
if (reason == Eligibility.Reason.NoCredential) {
    if (CompliantAsset(asset).balanceOf(from) < amount) {
        return (RefusalLedger.Outcome.RefusedMechanical, bytes4(0));
    }
}
```

A sender with no tokens would have failed whatever their credential said, so counting
it as a gate refusal would manufacture a false "the gate blocked me" claim. The
invariant the README states — *insufficient balance never inflates a refusal count* —
is doing exactly what it promises, and it caught us.

The consequence is worth stating plainly: **we cannot produce a compliance-refused
`send()` from a wallet we control**, because that needs a sender who holds both the
asset and no valid credential, and the asset can only be issued to credentialed
addresses. `attest()` is the honest route to that evidence, and record 5 is it.

## Side effect, deliberately kept

`issue()` gave our own `CompliantAsset` a real credentialed holder with a balance, so
its gate is now driveable on live state instead of only on a fork. Its Register row
still reads "No stage" until the next sweep observes it — the table is not edited by
hand.

## Reproduce

```bash
cast call 0x85D4fb97f61756c1934Ce7C0d2A26B51fA7813A2 "total()(uint256)" \
  --rpc-url https://testnet-rpc.monad.xyz
cast call 0x85D4fb97f61756c1934Ce7C0d2A26B51fA7813A2 \
  "tallyByAsset(address)(uint256,uint256,uint256,uint256)" \
  0x88Cc48FD13cDd707CBed8c5d77C4ee2ea61340E5 --rpc-url https://testnet-rpc.monad.xyz
python qa/judge.py          # then read them back through the UI, as a judge does
```

Wallet keys are in `.secrets/qa-wallets.env`, gitignored. They are throwaway wallets
holding testnet dust; nothing here depends on keeping them.
