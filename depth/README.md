# depth — how many parties stand between you and the asset?

Treasuries are 44% of the tokenised market and their largest holders are **other
protocols**. The exposure is chain length, not asset quality, and nobody publishes it.
Monad alone carries ~$447M of TVL double-counted through curator-vault stacking — the
same dollar counted at every layer.

```bash
python graph.py --chain base --limit 20
python graph.py --chain base --from-block N --to-block M --out depth.json
python graph.py --chain base --require-exact
```

---

## Depth increments only on a credit edge

| edge | meaning | adds depth? |
|---|---|---|
| **credit** | a *new* party gained a claim | **yes** |
| **wrapper** | the same owner in a different shell | **no** |
| **terminal** | an EOA, or a contract that issues no claim — nobody stands behind it | no |

Counting wrapper edges is exactly what produces the double-counted number. That single
rule is the whole reason this measurement is worth making.

## Why it reports an interval, not a number

Telling a credit edge from a wrapper edge is **not always decidable from chain state**.
A contract that holds the token and issues a claim of its own might be handing that
claim to new parties (credit) or back to the same depositors (wrapper); resolving it
needs the wrapper's own holder set, which is another full log scan per wrapper.

Rather than guess, such an edge is `UNCLASSIFIED` and widens the answer:

```
depth_min : counting only CONFIRMED credit edges
depth_max : counting unclassified edges as credit too
```

When the two agree and no chunk failed, the classification was complete and the number
is exact. When they do not, the interval **is** the answer. `--require-exact` exits 10
rather than let an interval get rounded into a headline.

A single confident number here is how $447M got counted twice.

## The holder set is derived, never guessed

Holders come from `Transfer` logs over the scanned range, then every candidate's
current balance is **confirmed** — a past recipient may hold nothing now, and a holder
set built from history alone would overstate the graph. Failed chunks are retried
serially before coverage is conceded.

## It refuses outright on Monad

Depth needs the holder set; the holder set needs Transfer history. Monad's public
endpoint serves **no historical state** and caps `eth_getLogs` at 100 blocks, so the
holder set there would have to be guessed — and every downstream number would be
fiction. The tool exits **5** and produces nothing:

```
ERROR: monad serves no historical state, so the holder set cannot be enumerated
and any depth figure would rest on a holder set we guessed. Refusing to produce one.
```

Base serves history at a 2,000-block log range, so it works there. This is the same
split the archaeology tool reports, measured the same way.

## Result on Base

15 tokens over a 1,009,001-block window, 505 chunks, **0 failed, 100% coverage**:

```
holder candidates    51
live holdings        36
credit edges          0
wrapper edges         0
terminal edges       31
unclassified edges    5

DEPTH  [1, 2]   (interval, not a number)
```

31 of 36 live holdings are terminal — an EOA, or a contract issuing no claim at all.
Five contracts hold a token *and* issue a claim, and which kind of edge those are is
not decidable from a single read. So the honest answer is that depth is 1 or 2, and
the tool says exactly that.

## Exit codes

| | |
|---|---|
| `0` | completed |
| `2` | bad arguments, or a half-specified block range |
| `4` | RPC unusable |
| `5` | the chain cannot support holder enumeration; no depth was produced |
| `10` | `--require-exact` given and depth is an interval |

## What this cannot tell you

- **Whether an unclassified edge is credit or wrapper.** Resolving it needs a full
  holder scan of the wrapper. Until then it widens the interval, which is the point.
- **Anything outside the scanned window.** A holder who exited before the range began
  and re-entered after it ended is invisible.
- **Anything on a chain without archive access.** See above; it refuses rather than
  approximate.

## Tests

```bash
python -m unittest discover -s test    # 12 unit tests
```

An EOA and a claimless contract must both be terminal, a claim-issuing contract must
be `UNCLASSIFIED` rather than assumed either way, an unreadable balance must not become
a zero, the `Transfer` topic and the measured log-span limits must not drift, and a
chain without history must refuse to produce a depth at all.
