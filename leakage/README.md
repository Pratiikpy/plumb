# leakage — is there a way around the gate?

The issuer blocks 22 jurisdictions with KYC/KYB and professional-investor proof. The
venue trading those exact tokens asks for nothing. Compliance is enforced at issuance
and evaporates at secondary — and of 21 products torn down, only Centrifuge
acknowledges the two-tier structure.

```bash
python routes.py --token 0x… --chain monad
python routes.py --token 0x… --candidates holders.txt --json
```

Read-only `eth_call`. No key, no permission, nothing held.

---

## What a route is, mechanically

A leakage route is a holder that is **both**:

1. a contract holding a balance of the gated token, **and**
2. the issuer of a claim that is itself transferable to someone with no credential

Because then the gated exposure is reachable by acquiring the wrapper, and the wrapper
does not ask who you are.

**Every hop is verified, never inferred.** The wrapper must actually hold a non-zero
balance (`balanceOf` read directly), must actually have code, and its transferability
is *tested* by simulating a transfer to an address that provably holds no A-Pass.

## The line this tool does not cross

> **A route that exists is not a route that is usable.**

Usable requires a live bid on the wrapper at a size that matters — a separate and
harder question, which is why `exit/reach.py` exists. So a found route is reported as
structural, and `acquirable` is **always null** with the reason attached.

Route *count* is deliberately not the headline. Counting routes nobody can trade is
how this measurement turns into marketing, and a test asserts that no route record
ever claims acquirability.

## The denominator is always stated

We can only examine candidates we can enumerate. Every run reports how many were
checked and where the list came from, and a null result is
`NO_ROUTE_AMONG_CANDIDATES` — never "no route exists". An empty candidate set exits 2
rather than reporting zero routes. An unreadable balance is `UNREADABLE`, never
silently treated as zero, because that would shrink the search without saying so.

## Result on the live A-Token

36 candidates examined, 3 holders found, **no structural route among them**. Two are
EOAs, which issue no claim. The third holds the largest position of the three and has
code — an **EIP-7702 delegated smart account**:

```
0x888895…E2bd   code 0xef0100d3963796f41a502f7aa256a8e91b4cafe69fff5e   (23 bytes)
                holds 15,100,000 of 152,140,000 supply  =  9.93%
```

That is the same address the fork tests pin as **tier 5 with a zero KYC hash**. So
just under 10% of this token's float sits behind a credential with nothing behind it,
in an account whose behaviour is defined by a delegate contract. It is not a leakage
route — it issues no claim — but it is the largest single holding found.

## States

| | |
|---|---|
| `ROUTE` | holds the gated token and issues a claim that moves to an uncredentialed party |
| `WRAPPER_ALSO_GATED` | holds it and issues a claim, but the claim is gated too — the control survives the hop |
| `CONTRACT_NO_CLAIM` | a contract holds it but exposes no `totalSupply`, so there is nothing to acquire |
| `EOA_HOLDER` | holds it, but has no code and issues no claim |
| `UNREADABLE` | the pair could not be read — unexamined, not clear |

## Exit codes

| | |
|---|---|
| `0` | completed, no structural route among candidates |
| `2` | bad arguments, or an empty/malformed candidate set |
| `4` | RPC unusable |
| `9` | at least one structural route found |

## A note on running this against a fork

`run.sh leak` points at the **live** node deliberately. A fork can carry fabricated
balances left behind by `run.sh rights`, and a fabricated holding must never reach a
published figure. This was not hypothetical — a first run reported a holder at
2,000,000,000,000 units, which was storage the sentinel had written.

## Tests

```bash
python -m unittest discover -s test    # 13 unit tests
```

A route must have every hop verified; an EOA, a claimless contract and a gated wrapper
must each be excluded for their own reason; an unreadable balance must not become a
zero; and no route record may ever assert acquirability.
