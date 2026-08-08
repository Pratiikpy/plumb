# sentinel — at what position size does each holder right switch on?

Everyone reports *whether* a transfer is allowed. Nobody reports **at what size**.

Yet that is the number that decides whether a right is real for a retail holder. A
redemption that only works above 100,000 units is not a redemption a small holder
has, and no product in this category publishes the threshold.

```bash
python rights.py --token 0x… --holder 0x… --rpc http://127.0.0.1:8546 --fabricate
python rights.py --token 0x… --holder 0x… --rights transfer,redeem --json
```

Fork-local `eth_call`. Never a broadcast transaction. Nothing held.

---

## How the boundary is found

A logarithmic ladder (1, 10, 100 …) locates the decade; a binary search finds the
exact unit inside it. A linear sweep would cost thousands of calls to learn the same
thing.

```
transfer : allowed at 1, allowed at 10,000, REFUSED at 10,001
           -> an undocumented per-transfer ceiling at 10,000
```

`--fabricate` sets balance via `anvil_setStorageAt` so sizes **above** the holder's
real position can be probed — which is the entire point. Without it every large size
fails for lack of funds and no ceiling above the real balance is discoverable. The
tool detects when fabrication had no effect and says so, rather than letting an
all-mechanical run read as "this holder has no rights".

## Three rules that stop a threshold being invented

**1 — Mechanical is not compliance.** Running out of balance is not a right being
withheld. A threshold is published only when the boundary refusal is a *compliance*
refusal; an insufficient-balance revert at size N is discarded, never reported as
"your transfer right ends at N". A mechanical failure **during** the binary search
aborts it with `MECHANICAL_INTERFERENCE` rather than being folded into the answer.

**2 — Monotonicity is verified, not assumed.** Binary search is only valid if the
answer flips once. Both sides of the boundary are re-probed afterwards, and if the
behaviour does not reproduce, the result is `NON_MONOTONE` with the raw samples —
not a number that would look cleaner than the truth.

**3 — Absent is not withheld.** A selector a contract does not implement reverts with
*empty* returndata. If every attempt comes back bare **and** the contract demonstrably
answers other calls, the state is `FUNCTION_ABSENT` — the right does not exist, rather
than being restricted. If nothing answers at all, that is `NO_RIGHT_OBSERVED` and may
be about our access instead.

## Result on the live Cleanverse A-Token

| right | state |
|---|---|
| `transfer` | `NO_CEILING_FOUND` — allowed at every size up to 10¹² |
| `approve` | `NO_CEILING_FOUND` — allowed at every size up to 10¹² |
| `redeem` | **`FUNCTION_ABSENT`** |
| `burn` | **`FUNCTION_ABSENT`** |

**There is no redemption and no burn.** A holder cannot exit to the issuer at all —
the only exit is a peer-to-peer transfer to an eligible counterparty, which is exactly
the population `exit/reach.py` measures. `NO_CEILING_FOUND` is a bound on our ladder,
not proof that no ceiling exists.

## States

| | |
|---|---|
| `THRESHOLD_FOUND` | exact boundary, with the compliance refusal that caused it |
| `NO_CEILING_FOUND` | allowed at every probed size — bounded by the ladder |
| `FUNCTION_ABSENT` | the token does not implement this right |
| `NO_RIGHT_OBSERVED` | nothing succeeded, and it is not demonstrably absent |
| `NON_MONOTONE` | the answer does not flip once; samples reported instead |
| `MECHANICAL_INTERFERENCE` | a balance failure interrupted the search |

## Exit codes

| | |
|---|---|
| `0` | completed |
| `2` | bad arguments, or an unknown right |
| `4` | RPC unusable |

## Tests

```bash
python -m unittest discover -s test    # 14 unit tests
```

They force each fabrication path: an insufficient-balance revert must never become a
ceiling, a flaky endpoint must yield `NON_MONOTONE` rather than a clean number, an
absent function must not be reported as a withheld right, and an unreachable contract
must not be reported as an absent function.
