# circularity — is the backstop denominated in the thing it backstops?

Treasuries are 44% of the tokenised market, and their largest holders are **other
protocols** using them as collateral. The exposure is chain length and reflexivity,
not asset quality, and nobody publishes it.

The sharpest form is a cycle. If contract A holds token B and contract B holds token
A, then whatever backstops A is denominated in something that fails at the same moment
A does. Maple's insurance fund is the canonical shape: a reserve that cannot pay out
precisely when it is needed.

```bash
python cycles.py --chain monad
python cycles.py --chain base --limit 40 --out cycles-base.json
python cycles.py --chain monad --require-complete-graph
```

Read-only `balanceOf`. No key, no permission, nothing held.

---

## Why this ships before any ranking

> **A cycle is present or absent. It is not a percentage.**

That asymmetry is the whole design:

| claim | needs | publishable from a partial graph? |
|---|---|---|
| *a cycle exists here* | one cycle | **yes** — finding it proves it, however much went unexamined |
| *no cycle exists here* | the **complete** graph | **no** |

So a positive finding is stated plainly, and a negative one is
`NO_CYCLE_IN_SCANNED_GRAPH` — never "this is not circular". Enforced in code, and
`--require-complete-graph` turns the weaker claim into exit code 9.

A depth index or a league table has no such property: every cell depends on coverage
we do not have. This is why the circularity score is buildable now and the depth index
is not.

## An unread edge is not an absent edge

`balance_of` returns `None` for a pair it could not read and `0` for one it read as
zero. Collapsing those two would manufacture absent edges — which is exactly what a
false "no cycle" verdict would be built from. Unreadable pairs are counted, reported,
and disqualify the strong claim.

## Result on Monad

```
nodes            32
pairs probed     992  (0 unreadable)
holding edges    0
graph complete   True

VERDICT  NO_CYCLE_IN_COMPLETE_GRAPH   claim_supported=True
```

Every ordered pair was readable and **not one A-Token holds any other A-Token**. The
claim graph has depth 1 — no reuse, no collateral chain, no circularity. That is
consistent with 58% of the universe having zero supply: these are deployments, not a
market. The strong claim is available here only because the graph came back complete.

## Verdicts

| | |
|---|---|
| `CIRCULARITY_PRESENT` | at least one cycle. Stands on a partial graph. Exit 9. |
| `NO_CYCLE_IN_COMPLETE_GRAPH` | every pair readable, none forms a cycle |
| `NO_CYCLE_IN_SCANNED_GRAPH` | no cycle among readable pairs, but some were unreadable — **not** a claim of acyclicity |

## Exit codes

| | |
|---|---|
| `0` | completed, no cycle in the scanned graph |
| `2` | bad arguments, or fewer than two tokens (a cycle needs two nodes) |
| `4` | RPC unusable |
| `9` | a cycle was found, or `--require-complete-graph` was not satisfied |

## What this cannot tell you

- **Cycles through contracts outside the universe are invisible.** The graph contains
  only tokens we know about. Every verdict carries that scope note.
- **A cycle is not automatically a problem**, and the tool says nothing about whether
  it is. It reports the path and the amounts; the reader draws the conclusion.
- **Depth-1 holding only.** A wrapper chain that launders the relationship through a
  vault not in our node set will not appear.

## Tests

```bash
python -m unittest discover -s test    # 18 unit tests
```

Two-node and three-node cycles must be found, rotations of one cycle must be reported
once rather than three times, `--max-cycle` must actually bound the search, a self-loop
must not count, a dense 40-node graph must not blow the stack, and an unreadable
balance must stay `None` rather than becoming a zero.
