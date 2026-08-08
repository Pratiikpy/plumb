# ui — read the ledger without trusting us

A single static `index.html`. It reads a deployed `RefusalLedger` over JSON-RPC and
renders every decision, with each refusal translated from a hex selector into plain
English.

```bash
../run.sh ui                      # serves on http://127.0.0.1:8800
../run.sh demo                    # deploy on a fork, publish, then open this
```

Then paste a ledger address into the page.

---

## No wallet, no signing, no backend

The page never asks for a wallet, never requests a signature, and has no server
behind it. It issues `eth_call` reads and nothing else, so there is no transaction it
could induce you to send and nothing it could take.

That is a deliberate constraint, not a missing feature. A compliance-evidence viewer
that asks for wallet access is asking you to trust it with exactly the thing it exists
to hold to account.

## Why a plain-English refusal matters

Every rejection on-chain today is an unreadable hex string. `0xa6725971` tells a
holder nothing; *"no A-Pass credential — and here is the address that failed"* tells
them what to do next.

The translation comes from `probe/lexicon.json`, the same table the prober and every
other tool here uses. One decoder, used everywhere, so no two surfaces can disagree
about what a selector means. An unknown selector renders **as unknown** — never
guessed, never softened into a plausible-sounding label.

## What it shows

- every decision in order: allows **and** refusals
- the failing party, the amount, the asset, the block it was observed at
- the raw selector next to the plain-English reading, so the translation is checkable
- `Refused` and `RefusedMechanical` kept visibly distinct — a short balance is not a
  gate decision, and merging them would inflate the "compliance blocked me" count
- the attestor who submitted each record, because a record is only as good as its
  source and the reader should filter, not us

## What it deliberately does not show

No score, no rating, no verdict about any named party. The ledger stores facts —
parties, asset, outcome, selector — and the page renders them. Publishing a legal
conclusion about a named party is a liability with no undo. The reader concludes.

## Verifying anything on the page

Every row re-derives from public state at the block it names:

```bash
cast call <ledger> "get(uint256)" <id> --rpc-url https://testnet-rpc.monad.xyz
```

If the page and the chain disagree, the chain is right.
