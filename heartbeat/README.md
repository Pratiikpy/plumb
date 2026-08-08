# heartbeat — the dead-man indexer

Every monitoring tool in this category watches for a bad event. **The failures that
actually happened did not emit one.** RealT's ledger kept working while the houses sat
vacant. Lofty holders reported missing K-1s and no distributions long before anything
on-chain looked wrong.

So this watches for the thing that should have happened and did not.

```bash
python watch.py --chain monad --observe     # take one observation now
python watch.py --report                    # what has gone quiet?
python watch.py --observe --report --alarm-on-silence   # exit 8 if anything is overdue
```

It needs no holdings and no permission, which is why it reaches the gated
private-credit assets a real-money sentinel can never enter.

---

## It is worth exactly as much as the time it has been running

This is a longitudinal instrument. One observation establishes nothing, and the tool
says `NO_BASELINE` rather than pretending otherwise. Every day it is not running is a
day that cannot be recovered — which is why state is append-only and why the first run
produces no findings at all.

## Three rules, enforced in code

**1 — No alarm without a baseline.**
Below `--min-beats` pulses there is no established cadence, and the state is
`NO_BASELINE`. An alarm from one data point is a guess with a siren attached.
`--min-beats` cannot be set below 2: a cadence needs two pulses to have an interval.

**2 — No alarm while we were not watching.**
If our last observation is older than the asset's cadence, the state is
`COVERAGE_GAP`, not `OVERDUE`. **The silence may be ours**, and blaming the asset for
our own downtime would be a fabricated finding.

**3 — Absence is a measurement, never a verdict about a party.**
The output is *"no pulse in 432000s against an established cadence of 86400s (5.0x).
This states what was not observed; it makes no claim about why."* It is never "the
issuer has defaulted". A test asserts the alarm text contains none of *default*,
*fraud*, *insolvent*, *scam*, *failed*.

## A pulse is a change, not an observation

Us looking is not the asset acting. A pulse is recorded only where a watched value
**differs from the previous observation**. A token whose supply never moves produces
zero pulses however often we check it, and therefore never establishes a cadence —
which is the honest answer, not a heartbeat.

Cadence is the **median** interval, so one long outage does not silently become the
new normal. There is a test for exactly that.

## States

| | |
|---|---|
| `BEATING` | last pulse is within twice the established cadence |
| `OVERDUE` | no pulse in more than twice the cadence, **and we were watching throughout** |
| `COVERAGE_GAP` | we stopped observing for longer than the cadence — our gap, not theirs |
| `NO_BASELINE` | too few pulses for a cadence to exist yet |

## State is append-only, and written the hard way

Observations are appended in **binary mode with an explicit `flush` + `fsync`**.
Python's text-mode append is not atomic on Windows — that exact bug silently lost
records in the claim archive, and a lost observation here would manufacture a false
silence in an append-only file that cannot be corrected afterwards.

A corrupt line is **reported, never skipped**. A parser that quietly drops bad records
turns a damaged history into a clean-looking one.

For the same reason, `--observe` against an unhealthy RPC **exits 4 and writes
nothing**. Recording an unreachable asset as silent cannot be undone.

## Exit codes

| | |
|---|---|
| `0` | completed |
| `2` | bad arguments, or `--report` with no recorded history |
| `4` | RPC unusable — nothing was written |
| `8` | `--alarm-on-silence` was given and at least one asset is overdue |

## What this cannot tell you

- **Why something went quiet.** Silence has many causes and this instrument
  distinguishes none of them. It reports the interval and stops.
- **Anything on its first run.** See above.
- **Anything about an asset whose administration leaves no on-chain trace.** If
  nothing observable changes when the issuer acts, there is no pulse to miss.

## Tests

```bash
python -m unittest discover -s test    # 18 unit tests
```

They force each false-alarm path directly: a single observation must not alarm, a
year-long gap in our own watching must be `COVERAGE_GAP` rather than `OVERDUE`, a flat
value must produce no pulses, one 30-day outage must not move the median cadence, a
corrupt record must be counted, and `--observe` against a dead RPC must leave no file
behind.
