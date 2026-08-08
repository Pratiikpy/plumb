# conformance — an open test suite for ERC-3643 transfer control

**$32B rides on ERC-3643 and there is no conformance suite under it.**

This is one: a versioned, citable vector set (`vectors.json`) plus a runner that
executes it against any deployed token and emits a reproducible artifact.

```bash
python conform.py --token 0x… --holder 0x… --receiver 0x…
python conform.py --token 0x… --holder 0x… --json --out artifact.json
python conform.py --token 0x… --rpc http://127.0.0.1:8546     # fork-local
```

Read-only `eth_call`. Never a broadcast transaction. No key, no credentials, no
permission, nothing held. An issuer can run it in CI before deployment; anyone can
run it against anyone else's token afterwards, **without asking**.

---

## Every vector cites the standard

`vectors.json` carries the spec's identity — title, status, URL, retrieval date —
and **every vector names the ERC-3643 clause it derives from**. None is invented.
The clause travels into the artifact next to the result, so a reader checks our
vectors against the standard rather than trusting our reading of it.

```json
{ "id": "BEHAV-UNVERIFIED-RECEIVER", "class": "behaviour", "level": "MUST",
  "spec_clause": "The receiver MUST be whitelisted on the Identity Registry and
                  verified (hold the necessary claims on his onchain Identity)" }
```

Vectors are grouped into four classes, and the split is load-bearing:

| class | asks |
|---|---|
| `interface` | does the function required by the standard exist? |
| `wiring` | is the compliance contract actually **bound** to this token, or merely pointed at? |
| `behaviour` | is the control **enforced**, observed by simulating a real transfer? |
| `control` | can we trust this run at all? |

A token can expose `pause()` and not honour it. Conflating interface with behaviour
would let an unenforced control read as a working one, so they never merge.

## Four outcomes, never two

```
PASS            the vector ran and the requirement held
FAIL            the vector ran and the requirement did not hold
NOT_OBSERVABLE  the vector could not be run at all
NOT_APPLICABLE  the precondition does not exist on this token right now
```

**A vector that could not run is never a pass and never a fail.** Collapsing these
four into two is precisely how a conformance badge becomes a lie — an unreachable
node or an unfunded holder would silently render as compliance. The headline always
states how many of the vectors were actually executable.

`NOT_APPLICABLE` is separate from `NOT_OBSERVABLE` on purpose: a token that is not
currently paused cannot demonstrate its pause control, and that is a different
statement from "we could not look".

## Three controls, all enforced in code

**Positive control** — some transfer this token genuinely allows must succeed. Without
it, a refusal proves nothing: the token may be unreachable, the holder unfunded, the
node broken. If behaviour vectors fail and the positive control did not pass, the
verdict is `INCONCLUSIVE` and exit code 6 — in the headline, not a footnote. Supply
`--receiver`. Passing the holder as its own receiver is rejected, because a
self-transfer is permitted by construction and would be a false positive.

**Negative control** — an address holding no identity must be refused. If it is
permitted, the verdict is `GATE_NOT_FILTERING` and nothing else in the run matters.

**Interface reachability control** — at least one ERC-20 getter on the token must have
returned data before any interface FAIL is allowed to stand. Otherwise an absent
function and a dead address are indistinguishable, and we would report the second as
the first. When it does not pass, every interface and wiring FAIL is downgraded to
`NOT_OBSERVABLE` automatically.

## One defect is counted once

A token that does not expose `identityRegistry()` fails **that** vector. Every vector
targeting the registry then becomes `NOT_OBSERVABLE`, not a further failure. Inflating
one missing function into a dozen failures would make the number meaningless, and
there is a test asserting it does not happen.

## Verdicts

| | |
|---|---|
| `CONFORMANT_ON_OBSERVED` | every executable vector passed. The count of unexecutable ones is stated and **not** counted as passes. |
| `NON_CONFORMANT` | at least one MUST-level vector failed, each citing its clause |
| `GATE_NOT_FILTERING` | the negative control was permitted |
| `INCONCLUSIVE` | behaviour vectors failed without a passing positive control |
| `NOTHING_OBSERVED` | not one vector was executable — about our access, not the token |

## Exit codes

| | |
|---|---|
| `0` | ran, and the token conformed on every observable vector |
| `1` | ran, and at least one MUST vector failed |
| `2` | bad arguments, or the vector set could not be loaded |
| `4` | RPC unusable — the result would describe the node, not the token |
| `6` | inconclusive — the positive control did not pass, so no verdict is defensible |

## What this cannot tell you

- **`CONFORMANT_ON_OBSERVED` is not a certification.** It says the vectors that ran,
  passed. The unexecutable count sits next to it for exactly that reason.
- **Freezing and pausing vectors need state that must already exist.** Fabricating
  them needs a fork plus a known storage layout per token. Until then they are
  reported unobserved rather than absent — an unenforced freeze and an unexercised
  one are not the same finding.
- **It measures the code layer only.** A control enforced off-chain is invisible here.
- **It does not check whether the asset behind the token is real.**

## Tests

```bash
python -m unittest discover -s test    # 27 unit tests
./test/user-acceptance.sh              # vector-set integrity + a live run
```

The unit tests script a fake node to force each dangerous case directly: an
unreachable contract must not be called non-conformant, a missing registry must not
double-count, a behaviour failure without a positive control must be inconclusive, and
an unpaused token must yield `NOT_APPLICABLE` rather than a pass.
