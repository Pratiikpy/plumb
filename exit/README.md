# exit — can this holder actually get out?

`reach.py` answers one question for a specific holder of a specific gated token:

> Of the counterparties that exist, how many are you **legally permitted** to sell to,
> and for the ones you are not, which rule stops you?

Read-only `eth_call` against live or forked state. No key, no credentials, no
permission, nothing held, nothing broadcast.

```bash
python reach.py --token 0xaC08…f20D --holder 0x0368…D0a8 --size 1000000
python reach.py --token 0x… --holder 0x… --json --out report.json
python reach.py --token 0x… --holder 0x… --rpc http://127.0.0.1:8546   # stay off the issuer's node
```

---

## The distinction this tool exists to protect

**Eligibility reach is not liquidity.**

A counterparty you are permitted to transfer to is not a counterparty who wants to
buy. Propellr's CEO, on the 2018 tokenisation wave that died:

> *"What they were claiming as liquidity, is really market access."*

Eight years later the category still reports market access and calls it liquidity. So
this tool reports eligibility reach, labels it as such in every output path, and
reports bid depth as a **separate field that is explicitly `NOT_MEASURED`** unless a
venue adapter is wired. The verdict line never merges the two, and
`--require-bids` turns the omission into exit code 5 rather than a footnote.

An acceptance test greps the live output to confirm the tool never uses the word
*liquidity* about its own number.

## Why this number is hard for anyone else to produce

Eligibility-adjusted reach needs **on-chain consultable identity for arbitrary
counterparties**. That exists on 2 of 20 ecosystems surveyed (Provenance, XRPL), plus
Cleanverse's undocumented free path on Monad:

| Input | Call | Cost |
|---|---|---|
| Is this pair permitted? | `Policy.canTransfer(token, from, to, amount)` | free, uncredentialed, **typed revert naming the rule** |
| Who is this counterparty? | `APass.getAPassData(address)` | free, uncredentialed |
| Does a credential exist at all? | `APass.ownerOf(uint160(addr))` | free, soulbound tokenId scheme |

Neither of the first two appears in any Cleanverse documentation.

## What it actually does per counterparty

Two independent questions, kept separate on purpose:

1. **`Policy.canTransfer`** — Cleanverse's own oracle
2. **`token.transfer`, simulated from the holder** — what the token itself does

They can disagree. A disagreement is a **finding**, so both answers are reported
verbatim and the mismatch is flagged rather than smoothed over. The token's answer is
the one that governs a real transfer, and that is stated where it is used.

This is the difference between a depth chart and an observation: the tool does not
predict what would happen, it runs the call against live state and reports the
outcome, including the verbatim revert. Anyone can re-run the same `eth_call`.

## The three rules enforced in code

**1 — A negative control runs every time.**
`0x…00A1` provably holds no credential and is added to every run whether the caller
asks for it or not. If it comes back **reachable**, the gate is not filtering and the
verdict becomes `GATE_NOT_FILTERING` — no reach number from that run means anything.
It is excluded from the denominator so it cannot understate reach either.

**2 — "Nobody is reachable" and "we cannot see anything" are different verdicts.**
If not one counterparty produces a decodable answer, the result is
`POLICY_NOT_OBSERVABLE` — a statement about the node or our call, never about the
holder's ability to exit. Collapsing these would publish a confident, wrong claim.

**3 — Every result states its denominator.**
Monad's public RPC caps `eth_getLogs` at 100 blocks and retains ~3.3h of state, so
full holder enumeration is not available from the public endpoint. Reach is therefore
always labelled a **LOWER BOUND** with its counterparty provenance attached. *4 of 4
known* is not *4 of all*, and an empty counterparty set exits 2 rather than reporting
a reach of 0/0 that would read as a finding.

## Verdicts

| | Meaning |
|---|---|
| `ELIGIBLE_COUNTERPARTIES_EXIST` | the holder may transfer to at least one enumerated counterparty. **Not a bid.** |
| `NO_ELIGIBLE_COUNTERPARTY` | every enumerated counterparty was refused, each with the rule that caused it |
| `POLICY_NOT_OBSERVABLE` | nothing decodable came back — about the node, not the asset |
| `GATE_NOT_FILTERING` | the negative control was permitted; the run is invalid |
| `NO_COUNTERPARTIES_ENUMERATED` | a coverage gap, not a finding |

## Exit codes

Non-zero always means *do not trust the output*.

| | |
|---|---|
| `0` | completed |
| `2` | bad arguments, unreadable counterparty file, or an empty counterparty set |
| `4` | RPC unusable — the result would describe the node, not the asset |
| `5` | `--require-bids` was given and bid depth was not measured |

## What this cannot tell you

- **Whether anyone will buy.** Eligibility reach is a permission measurement. Bid
  depth is unimplemented and says so; it is never inferred from reach.
- **The full counterparty set.** Only what can be enumerated, always labelled.
- **Anything off-chain.** A control enforced by a signed order or a front-end is
  invisible here.
- **Whether the asset is real.** 21 of ~22 documented RWA failures happened off-chain.

## Tests

```bash
python -m unittest discover -s test    # 27 unit tests
./test/user-acceptance.sh              # CLI contract + a live run against Monad
```

The unit tests use a stubbed RPC and cover the honesty invariants directly: a
reachable negative control must invalidate the run, unobservable must not render as
"nobody reachable", the holder must never count as its own counterparty, and bid depth
must be present and unmeasured in every report.
