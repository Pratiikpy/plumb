# archaeology — has a compliance control ever actually been used?

Issuers describe freezes, clawbacks, forced transfers and pauses as capabilities.
Nobody has published how often any of them has ever actually fired.

`dig.py` scans the public log history for the events those actions emit, and counts
them. Read-only `eth_getLogs`. No key, no credentials, no permission.

```bash
python dig.py --chain base                     # full history where the chain serves it
python dig.py --chain base --require-complete  # exit 7 unless coverage is complete
python dig.py --chain monad --window 50000     # bounded window; zero claim refused
```

---

## The rule that makes this worth anything

> **A "this never happened" claim requires complete coverage.**

A zero from complete history is a finding. A zero from 3% of history is noise wearing
a finding's clothes, and publishing it would be the worst thing this tool could do.

So coverage is computed from real block counts, and `claim_supported` is `False`
whenever a single chunk failed **or** the range was a window rather than full history.
`--require-complete` turns that into exit code 7. A window that scanned perfectly
still reports `claim_supported: false` — 100% of a window is not 100% of history, and
the tool will not let those read the same.

## Two chains, two ceilings — measured, not assumed

Both limits below were probed against the live endpoints before any code depended on
them, and a unit test pins them so silent drift cannot collapse coverage unnoticed.

| | Base Sepolia | Monad testnet |
|---|---|---|
| historical state | **served** | **not served** |
| `eth_getLogs` cap | 2,000 blocks | **100 blocks** |
| deployment block discoverable | yes, binary search on `eth_getCode` (~26 calls) | no |
| full history reachable | **yes** | no — ~500,000 requests, unbounded |
| what the tool does | scans the complete life of every token | scans a window, **refuses the zero claim** |

That refusal is the correct output, not a failure. Monad's public endpoint cannot
support a historical claim, so the tool does not make one.

## How the scan is cheap enough to be complete

Filtering by **topic** rather than by address means one pass covers every contract on
the chain at once — 6,178 requests for 12.4M blocks, instead of one scan per token.
Hits on addresses outside our universe are **kept, not dropped**: they are the
built-in positive control.

## The positive control is intrinsic

A zero across our universe only means something if the scan can find these events at
all. Because the scan is chain-wide, every run reports how many of the same events, in
the same blocks, with the same topics, were found on **other** contracts. If that
number is zero too, the scan proves nothing and says so.

## What it hunts

Eight events, each hashed with `cast keccak` from the exact signature in the standard
— not copied from a lookup table.

| event | means |
|---|---|
| `AddressFrozen(address,bool,address)` | a wallet was frozen or unfrozen |
| `TokensFrozen(address,uint256)` | part of a balance was frozen |
| `TokensUnfrozen(address,uint256)` | part of a balance was unfrozen |
| `RecoverySuccess(address,address,address)` | tokens moved from a lost wallet |
| `Paused(address)` / `Unpaused(address)` | all transfers stopped / resumed |
| `IdentityRemoved(address,address)` | an investor removed from the registry |
| `CountryUpdated(address,uint16)` | an investor's jurisdiction changed |

An unrecognised topic is labelled `unknown` and never guessed.

## Exit codes

| | |
|---|---|
| `0` | the dig completed |
| `2` | bad arguments, or the token universe is unusable |
| `4` | the RPC is unusable |
| `7` | `--require-complete` was given and coverage was not complete |

## What this cannot tell you

- **It sees events, not intent.** A pause that fired says a pause fired. It says
  nothing about why, and the tool publishes no conclusion about any named party.
- **An action taken without emitting an event is invisible.** A token that freezes
  balances silently would read as never having frozen anything. This measures the
  emitted record, which is the only thing anyone can check.
- **A zero on a chain we cannot fully scan is not a zero.** See the rule above.

## Tests

```bash
python -m unittest discover -s test    # 14 unit tests
```

They cover the boundary directly: a failed chunk must lower coverage, chunking must
tile the range with no gaps or overlaps, out-of-universe hits must be kept, unknown
topics must stay unknown, the measured span limits must not drift, and
`--require-complete` on a window must exit 7.
