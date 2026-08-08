# Retraction 2 — the CVA write surface was never closed

**Date:** 2026-08-08
**Retracts:** the claim, published in `README.md`, `SUBMISSION.md`, the proof deck and
`cleanverse/client.py`, that Cleanverse's A-Token write path is "closed by a role we
were not granted" and that therefore "no entrant outside Cleanverse can reach CVA on
this chain".

**Status of the retracted claim:** false. The error was entirely ours.

---

## What we claimed

That a hackathon key could read the compliance stack but not mutate it; that 18 of the
43 documented cooperate endpoints returned 403 because they are writes requiring an
Issue Member role; and that CVA was consequently unreachable, which is why we scored
ourselves zero on the integration criterion's asset half.

## What is actually true

**21 cooperate endpoints do not accept plain JSON.** From the v5.6 reference:

> These cooperate APIs require the plaintext request JSON to be encrypted and sent as
> `{"data":"<Base64 ciphertext>"}`

- Algorithm `AES/CBC/PKCS5Padding`
- Key: the Base64-**decoded** `api-key` — 32 bytes here, so AES-256
- IV: a fixed sixteen zero bytes
- The response `data` field comes back encrypted the same way

On that list: every A-Token write (`launch`, `register_atoken`, both wrapped variants,
`add_rule`, `remove_rule`, `set_paused`, all three institutional-whitelist calls),
every Validator write (`grant`, `register`, `set_rule`, `add_rule`, `remove_rule`,
`set_paused`), `generate_apass`, `update_status`, `blacklist/add` — and, unusually,
one **GET**: `/atoken/list_my_atokens`.

Only the Fiat Ramp endpoints and the Validator *read* endpoints (`is_register`,
`rules`, `verify`, `is_paused`) take unencrypted bodies.

We were posting plain JSON to all of them. Their refusals were about our request
shape, and carried no information about our permissions.

## What the correct call returns

`GET /atoken/list_my_atokens` with the envelope:

```
HTTP 200 · code 0000 · total 241
flowType    REGISTER_ATOKEN 182 · LAUNCH 78
applyStatus ISSUED 247 · ISSUE_FAILED 13
chain       base 156 · monad 91 · arbitrum 13
```

Recent entries were created minutes before we read them, by other teams. The Issue
Member role these endpoints require is one these credentials evidently hold.

Reproduce:

```bash
python cleanverse/crypto.py selftest
python -c "import sys; sys.path.insert(0,'cleanverse'); from client import Cleanverse; \
print(Cleanverse().coop_auto('/atoken/list_my_atokens', {'page':1,'pageSize':3}))"
```

## The third trap, which hid the second

A request with no `User-Agent` header is rejected by the gateway with **HTTP 403 and a
bare `error code: 1010`** — no JSON, no message. It is indistinguishable from a
permission failure. Our client always sent one; the throwaway probe written to test the
encryption did not, and for a while returned 403 for *every* endpoint including
unauthenticated ones, which briefly looked like an IP block.

The sequence that produced the truth was: notice `list_my_atokens` returning **405
Method Not Allowed** (a verb error, not a permission one), notice `is_register`
demanding `contract_address` rather than the `validator` we had invented, then read the
reference instead of guessing.

## What remains true

The on-chain measurements are unaffected and still re-run:

- `Policy.canTransfer` returns `TokenNotRegistered()` (`0x259ba1ad`) for a third-party
  token, and returns it identically for a fully eligible and a fully ineligible pair —
  which is what proves the answer is about the token, not the parties.
- A contract holding no A-Pass is refused with `NoAPass(address)` (`0xa6725971`).
- Plumb's `TransferDesk` is not a registered validator pool.

Each of those is a fact. The inference stacked on top of them — that CVA was therefore
out of reach — is the part being withdrawn.

## Why this is recorded rather than edited away

This is the **second** time a malformed request of ours became a confident published
claim about someone else's system. The first was a wrong base path, which produced
"only 2 of ~40 endpoints answer" and is retracted in
`what-the-credentials-actually-reach.md` in this directory.

Two instances of one failure mode is a pattern, not bad luck, so the rule it yields is
written down rather than resolved to good intentions:

> An absence produced by our own malformed request is never a finding about the thing
> we were probing. "We could not reach it" must be held to the same standard of proof
> as "it does not exist" — which means reading the reference for the exact request
> shape, and treating a 403, a 405, a 500 and an empty body as questions about our
> call until proven otherwise.

The practical guard now in the code: `cleanverse/client.py` carries the encrypted-endpoint
set and routes by it (`coop_auto`), so the envelope is chosen from the documented list
instead of from a habit, and `crypto.py` self-tests its padding and key handling —
the two places a wrong implementation still produces plausible base64 that a server
rejects with something that reads like permission.
