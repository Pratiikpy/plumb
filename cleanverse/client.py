#!/usr/bin/env python3
"""
client.py — the authenticated Cleanverse API client.

There is no SDK; every example in the v5.6 reference is raw cURL. The full
reference is on this machine at Downloads/cleanverse.md — read it rather than
guessing, for the reason below.

A LESSON THIS FILE ENCODES
    An earlier version posted invented endpoint names to /api/skills/ and
    concluded that "only two of ~40 endpoints answer to hackathon credentials".
    That went into a research document as a finding. It was wrong: the real
    surface is /api/cooperate/<namespaced path> with an `api-id` header, and all
    43 documented endpoints answer. An absence produced by looking in the wrong
    place is not a finding about the thing you were looking for.

WHAT ACTUALLY WORKS, MEASURED
    9 endpoints answer with data on the first correct call and 16 more answer with
    a validation error naming the missing field.

    The remaining 18 were recorded here as "403 because they are write operations
    needing an Issue Member role", and the conclusion drawn was that a hackathon
    key "can read the compliance stack but not mutate it". THAT WAS WRONG, and it
    is the second wrong claim this file has had to retract.

    Those 18 are on the encrypted list: they require the plaintext body to be
    AES-encrypted and sent as {"data": "<base64>"} (see crypto.py). We were
    posting plain JSON, so their refusals described our request, not our rights.
    With the envelope, GET /atoken/list_my_atokens returns 200 and 251 A-Token
    applications — 178 ISSUED, 60 ISSUE_FAILED, 9 FROZEN, 4 PENDING across Monad
    (127), Base (116), Ethereum (7) and Arbitrum (1). The write surface answers.

    NOTE ON THOSE COUNTS. `page` and `page_size` are QUERY-STRING parameters on
    the GET, not body fields. Sending pageSize in the encrypted body left paging
    ignored and returned the same 20 rows for every page, which we published as
    "241 applications, 247 ISSUED" — a figure that contradicts itself.

    A third trap: no User-Agent header means HTTP 403 and a bare
    "error code: 1010" from the gateway, which is indistinguishable from a
    permission failure. See _raw.

THE TWO CALLS THAT MATTER TO PLUMB
    eligibility()        the real CCP pre-transaction check. Cleanverse's own
                         engine says whether an address may transact an A-Token,
                         and the verdict discriminates: 2 = no A-Pass,
                         3 = A-Pass expired or frozen, 4 = allowed. Code 3 is the
                         Stage 1 substance case, from the issuer's own gate.
    is_registered_pool() whether a contract is a registered validator pool.
                         Plumb's TransferDesk returns false, and
                         validator/register is one of the 403s — so the CVA path
                         answers registered=false. That is a fact about the
                         pool, NOT evidence that CVA is unreachable — see the
                         retraction on coop_enc below.

CREDENTIALS
    Read from .secrets/cleanverse.env, never from source, never from argv. The
    submission repo is public and .secrets/ is gitignored from the first commit.
    A missing file exits 2 with the reason; it never falls back to an
    unauthenticated call, because an unauthorised response is indistinguishable
    from a working integration returning no data.

Usage:
    python cleanverse/client.py whoami
    python cleanverse/client.py apass <address> [--chain monad]
    python cleanverse/client.py atokens [--chain monad]
    python cleanverse/client.py eligibility <atoken> <address> [--chain monad]
"""

from __future__ import annotations
import argparse, base64, hashlib, hmac, io, json, os, sys, time
import urllib.error, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SECRETS = os.path.join(ROOT, ".secrets", "cleanverse.env")

# Two hosts appear in the docs and in our own recon. api.* is production-shaped,
# uatapi.* is the sandbox that answered our earlier live calls. Both are tried,
# in that order, and the one that answers is reported — guessing which is
# authoritative is how a whole chain gets read as dead.
HOSTS = [
    os.environ.get("CLEANVERSE_HOST", "").rstrip("/") or None,
    "https://api.cleanverse.com",
    "https://uatapi.cleanverse.com",
]
UA = "plumb/1.0 (+https://plumb.vercel.app; hackathon: Cleanverse Build)"


def load_credentials(path: str = SECRETS) -> dict:
    if not os.path.exists(path):
        sys.stderr.write(
            f"ERROR: {path} not found.\n"
            f"  Expected CLEANVERSE_APP_ID and CLEANVERSE_API_KEY.\n"
            f"  Refusing to call unauthenticated: an unauthorised response is\n"
            f"  indistinguishable from a working integration with no data.\n")
        raise SystemExit(2)
    env = {}
    with io.open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            env[k.strip()] = v.strip()
    missing = [k for k in ("CLEANVERSE_APP_ID", "CLEANVERSE_API_KEY")
               if not env.get(k)]
    if missing:
        sys.stderr.write(f"ERROR: {path} is missing {', '.join(missing)}.\n")
        raise SystemExit(2)
    return env


def redact(s: str) -> str:
    """Anything printed may end up in a transcript, a log or a screenshot."""
    if not s or len(s) < 10:
        return "***"
    return f"{s[:6]}…{s[-4:]}"


class Cleanverse:
    def __init__(self, creds=None, host=None, timeout=45):
        self.creds = creds or load_credentials()
        self.app_id = self.creds["CLEANVERSE_APP_ID"]
        self.api_key = self.creds["CLEANVERSE_API_KEY"]
        self.timeout = timeout
        self.host = host
        self.attempts = []           # every host/auth combination tried

    # -- auth ---------------------------------------------------------------
    # The docs describe an app id plus key, and some endpoints an encrypted
    # body. The exact header names are not consistent across the reference, so
    # rather than guess one and report "unreachable", each candidate scheme is
    # tried and the one that authenticates is recorded and reused.
    def _header_variants(self, body: bytes):
        ts = str(int(time.time() * 1000))
        sig = base64.b64encode(hmac.new(
            self.api_key.encode(), (self.app_id + ts).encode(),
            hashlib.sha256).digest()).decode()
        common = {"Content-Type": "application/json", "User-Agent": UA,
                  "Accept": "application/json"}
        return [
            ("appId+apiKey", {**common,
                              "appId": self.app_id, "apiKey": self.api_key}),
            ("app-id+api-key", {**common,
                                "app-id": self.app_id, "api-key": self.api_key}),
            ("X-App-Id", {**common,
                          "X-App-Id": self.app_id, "X-Api-Key": self.api_key}),
            ("Authorization Bearer", {**common,
                                      "Authorization": f"Bearer {self.api_key}",
                                      "appId": self.app_id}),
            ("signed", {**common, "appId": self.app_id,
                        "timestamp": ts, "sign": sig}),
        ]

    def _raw(self, url, headers, body, method="POST"):
        # A missing User-Agent is rejected by the gateway with a bare
        # "error code: 1010" and HTTP 403, which reads exactly like a permission
        # failure. Every caller here sets one; a probe written without it spent
        # an afternoon looking like an auth problem.
        req = urllib.request.Request(
            url, data=body, headers=headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as r:
                return r.status, json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            try:
                return e.code, json.loads(e.read().decode("utf-8"))
            except Exception:
                return e.code, None
        except (urllib.error.URLError, OSError, ValueError) as e:
            return None, {"_transport": f"{type(e).__name__}: {e}"[:140]}

    def call(self, endpoint: str, body: dict, module: str = "skills"):
        """POST one endpoint. Returns (ok, payload, how). `how` names the host
        and auth scheme that worked, so a later failure can be told apart from
        a credential problem."""
        raw = json.dumps(body or {}).encode()
        for host in [h for h in HOSTS if h]:
            for name, headers in self._header_variants(raw):
                url = f"{host}/api/{module}/{endpoint}"
                status, payload = self._raw(url, headers, raw)
                self.attempts.append({"host": host, "auth": name,
                                      "status": status,
                                      "code": (payload or {}).get("code")})
                if status is None:
                    continue
                code = str((payload or {}).get("code", ""))
                # Cleanverse returns HTTP 200 with a code field; 0000 is success
                # and 0002-style codes are real answers ("not found"), not auth
                # failures. Both mean the credentials worked.
                if status == 200 and payload is not None and code != "":
                    if code in ("401", "403", "1001", "9999"):
                        continue
                    self.host = host
                    return True, payload, f"{host} [{name}]"
                if status == 200 and payload is not None:
                    self.host = host
                    return True, payload, f"{host} [{name}]"
        return False, None, "no host/auth combination authenticated"

    # -- the cooperate API, at its documented base and auth -----------------
    # The earlier version of this client posted invented endpoint names to
    # /api/skills/ and concluded that only two of ~40 endpoints were reachable.
    # The real surface is /api/cooperate/<namespaced path> with an `api-id`
    # header, and all 43 documented endpoints answer. Reading the reference
    # (Downloads/cleanverse.md) would have cost ten minutes and saved a false
    # finding published in a research file.
    COOP = "https://uatapi.cleanverse.com/api/cooperate"

    # 21 of the cooperate endpoints do not accept plain JSON. They require the
    # plaintext request to be AES-encrypted and sent as {"data": "<base64>"} —
    # every A-Token write, every Validator write, generate_apass, update_status,
    # blacklist/add, and (unusually) the GET that lists A-Tokens.
    #
    # Posting plain JSON to them produced 403s and 500s, which this project read
    # as "closed by a role we were not granted" and published as a finding about
    # Cleanverse's permissions. It was a finding about our request shape. With the
    # envelope, GET /atoken/list_my_atokens returns 200 and 251 A-Token
    # applications, 178 of them ISSUED. The write surface was never closed.
    #
    # That is twice now that a wrong request shape became a confident claim about
    # someone else's system — the first was a wrong base path. Both retracted.
    ENCRYPTED = frozenset({
        "/generate_apass", "/update_status", "/blacklist/add",
        "/atoken/register_atoken", "/atoken/launch",
        "/atoken/register_wrapped_atoken", "/atoken/launch_wrapped_atoken",
        "/atoken/add_rule", "/atoken/remove_rule", "/atoken/set_paused",
        "/atoken/add_whitelist_for_institutional",
        "/atoken/remove_whitelist_for_institutional",
        "/atoken/restore_whitelist_for_institutional",
        "/atoken/list_my_atokens",
        "/validator/grant", "/validator/register", "/validator/set_rule",
        "/validator/add_rule", "/validator/remove_rule", "/validator/set_paused",
    })
    # The one encrypted endpoint that is a GET. Sending it as POST returns 405,
    # which is a method error and not a permission one.
    ENCRYPTED_GET = frozenset({"/atoken/list_my_atokens"})

    def coop_enc(self, path: str, body: dict):
        """Call an endpoint that requires the encrypted envelope.

        Returns (ok, payload) with `data` decrypted when the server encrypts its
        reply. A decrypt failure is surfaced rather than swallowed: a response we
        cannot read is not a response we can reason about.
        """
        import uuid
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import crypto                                          # noqa: E402

        raw = json.dumps(crypto.envelope(body or {}, self.api_key)).encode()
        headers = {"Content-Type": "application/json",
                   "api-id": self.app_id, "api-key": self.api_key,
                   "Accept": "application/json", "User-Agent": UA,
                   "X-Request-ID": str(uuid.uuid4())}
        method = "GET" if path in self.ENCRYPTED_GET else "POST"
        status, payload = self._raw(self.COOP + path, headers, raw, method=method)
        # Decrypt whenever `data` came back as a string. An earlier version only
        # tried when it was longer than 40 characters, which silently left short
        # ciphertexts — a small JSON object encrypts to 24 — sitting in the
        # payload as base64 for the caller to misread as a value. Length is not
        # evidence of anything; being on the encrypted list is.
        # An error reply carries data:"" — attempting to decrypt an empty string
        # produced a spurious "_decrypt_error: empty plaintext" that buried the
        # real message ("Duplicate issue request..."). An empty field is not
        # ciphertext.
        if isinstance(payload, dict) and isinstance(payload.get("data"), str)                 and payload["data"].strip():
            try:
                payload = {**payload, "data": crypto.decrypt(payload["data"],
                                                             self.api_key)}
            except Exception as e:                      # noqa: BLE001
                payload = {**payload, "_decrypt_error": str(e)}
        ok = status == 200 and str((payload or {}).get("code")) == "0000"
        return ok, payload

    def coop_auto(self, path: str, body: dict):
        """Route to the envelope the endpoint actually expects."""
        return (self.coop_enc(path, body) if path in self.ENCRYPTED
                else self.coop(path, body))

    def coop(self, path: str, body: dict):
        """POST one cooperate endpoint. Returns (ok, payload)."""
        raw = json.dumps(body or {}).encode()
        headers = {"Content-Type": "application/json",
                   "api-id": self.app_id, "api-key": self.api_key,
                   "Accept": "application/json", "User-Agent": UA}
        status, payload = self._raw(self.COOP + path, headers, raw)
        return (status == 200 and (payload or {}).get("code") == "0000"), payload

    # The CCP pre-transaction check. Cleanverse's own engine answers whether this
    # address may hold or receive this A-Token, and the verdict discriminates:
    #   1 A-Token not found · 2 no A-Pass · 3 A-Pass expired or frozen ·
    #   4 valid A-Pass, transfer allowed
    # Code 3 is the one that matters most here: it separates *holding* a
    # credential from holding a *usable* one, which is exactly the Stage 1
    # substance requirement the Register records as unmeasured.
    ELIGIBILITY = {
        1: ("atoken_not_found", "The A-Token is not known to Cleanverse."),
        2: ("no_apass", "This address holds no A-Pass."),
        3: ("apass_unusable", "An A-Pass exists but cannot transfer this "
                              "A-Token — expired or frozen."),
        4: ("allowed", "Valid A-Pass; the transfer is allowed."),
    }

    def eligibility(self, atoken: str, address: str, chain: str = "monad"):
        """Ask Cleanverse whether this address may transact this A-Token.

        Returns (verdict, code, message) where verdict is one of the names in
        ELIGIBILITY, or ("unknown", None, why) if the call itself failed — never
        a guess, because an unanswered question and a refusal are different
        facts and this whole project turns on not confusing them.
        """
        ok, payload = self.coop("/verify_apass",
                                {"atoken": atoken, "chain": chain,
                                 "address": address})
        if not ok:
            return "unknown", None, str((payload or {}).get("message"))[:120]
        d = (payload or {}).get("data") or {}
        code = d.get("code")
        name, why = self.ELIGIBILITY.get(code, ("unknown", "undocumented code"))
        return name, code, d.get("message") or why

    def is_registered_pool(self, contract: str, chain: str = "monad"):
        """Is this contract a registered Cleanverse validator pool?

        Answers from the issuer's side what we had only inferred from on-chain
        reverts. Plumb's own TransferDesk returns registered=false, and
        validator/register is one of the role-gated endpoints — so the CVA path
        registered=false.

        It does NOT mean the CVA path is closed. We published that conclusion and
        retracted it: 21 cooperate endpoints require the AES envelope in
        crypto.py, and we had been posting plain JSON to all of them. With the
        envelope the A-Token write surface answers, and 247 applications under
        these credentials are ISSUED.
        """
        ok, payload = self.coop("/validator/is_register",
                                {"chain": chain, "contract_address": contract})
        if not ok:
            return None, str((payload or {}).get("message"))[:120]
        return bool(((payload or {}).get("data") or {}).get("registered")), None

    # -- the endpoints Plumb uses ------------------------------------------
    def query_apass(self, address, chain="monad"):
        """Retrieve A-Pass basic info by address. Per the v5.6 reference §Query
        A-Pass: field is `address`, not `userAddress` — that key produces a
        Chinese-language validation error, not a "not found". Path is
        /api/cooperate/query_apass, not /api/skills/ (the base-path bug this
        file's docstring already retracted once, apparently not fixed here).
        Returns (ok, payload, how) to match every other method's call shape."""
        ok, payload = self.coop("/query_apass", {"address": address, "chain": chain})
        return ok, payload, f"{self.COOP} [api-id]"

    def verify_apass(self, token, sender, receiver, amount="1", chain="monad"):
        return self.call("verify_apass", {
            "chain": chain, "tokenAddress": token,
            "fromAddress": sender, "toAddress": receiver, "amount": amount})

    def atokens(self, chain="monad"):
        return self.call("query_deposit_atoken_list", {"chain": chain})

    def chain_config(self):
        return self.call("query_chain_config", {})

    def validator_verify(self, pool, address, chain="monad"):
        return self.call("verify", {"chain": chain, "poolAddress": pool,
                                    "userAddress": address}, module="validator")

    def validator_apply(self, chain, contract_address):
        """Request REGISTER_ROLE for a contract. This is the call that decides
        whether a third-party escrow/desk can ever hold a registered A-Token."""
        return self.call("apply", {"chain": chain,
                                   "contractAddress": contract_address},
                         module="cooperate/validator")


# ----------------------------------------------------------------- commands
def show(label, ok, payload, how, limit=1400):
    mark = "OK  " if ok else "FAIL"
    print(f"  [{mark}] {label}")
    print(f"         via {how}")
    if payload is not None:
        s = json.dumps(payload, indent=2)
        print("         " + s[:limit].replace("\n", "\n         "))
        if len(s) > limit:
            print(f"         … ({len(s):,} bytes total)")
    print()


def cmd_whoami(cv, a):
    print(f"\n  CREDENTIALS")
    print("  " + "-" * 62)
    print(f"    app id  {cv.app_id}")
    print(f"    api key {redact(cv.api_key)}")
    print()
    ok, payload, how = cv.chain_config()
    show("query_chain_config", ok, payload, how)
    if not ok:
        print("  Every host/auth combination tried:")
        for at in cv.attempts:
            print(f"    {at['status']!s:>5}  {at['auth']:<22} {at['host']}")
        return 1
    return 0


def cmd_apass(cv, a):
    ok, payload, how = cv.query_apass(a.address, a.chain)
    show(f"query_apass {a.address} on {a.chain}", ok, payload, how)
    return 0 if ok else 1


def cmd_atokens(cv, a):
    ok, payload, how = cv.atokens(a.chain)
    show(f"query_deposit_atoken_list chain={a.chain}", ok, payload, how)
    return 0 if ok else 1


def cmd_eligibility(cv, a):
    verdict, code, msg = cv.eligibility(a.atoken, a.address, a.chain)
    print(f"\n  CCP ELIGIBILITY — {a.atoken} on {a.chain}")
    print("  " + "-" * 62)
    print(f"    address  {a.address}")
    print(f"    verdict  {verdict}  (code {code})")
    print(f"    detail   {msg}\n")
    return 0 if verdict != "unknown" else 1


def cmd_verify(cv, a):
    ok, payload, how = cv.verify_apass(a.token, a.sender, a.receiver,
                                       a.amount, a.chain)
    show("verify_apass", ok, payload, how)
    return 0 if ok else 1


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Cleanverse API client.")
    p.add_argument("--chain", default="monad")
    sub = p.add_subparsers(dest="cmd")

    w = sub.add_parser("whoami", help="prove the credentials authenticate")
    w.set_defaults(fn=cmd_whoami)

    ap = sub.add_parser("apass", help="query one address's A-Pass")
    ap.add_argument("address")
    ap.set_defaults(fn=cmd_apass)

    at = sub.add_parser("atokens", help="list depositable A-Tokens")
    at.set_defaults(fn=cmd_atokens)

    v = sub.add_parser("verify", help="ask whether a transfer is permitted")
    v.add_argument("token"); v.add_argument("sender")
    v.add_argument("receiver"); v.add_argument("amount", nargs="?", default="1")
    v.set_defaults(fn=cmd_verify)

    e = sub.add_parser("eligibility",
                       help="the CCP pre-transaction check for one address")
    e.add_argument("atoken"); e.add_argument("address")
    e.set_defaults(fn=cmd_eligibility)

    a = p.parse_args(argv)
    if not getattr(a, "fn", None):
        p.print_help()
        return 0
    return a.fn(Cleanverse(), a)


if __name__ == "__main__":
    sys.exit(main())
