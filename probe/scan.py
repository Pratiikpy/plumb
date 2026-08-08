#!/usr/bin/env python3
"""
scan.py — multi-token control-enforcement scanner for permissioned RWA tokens.

For every token in the universe, answers one question with evidence:
    does this token's transfer gate actually fire, or is it decorative?

Method: fork-local eth_call simulation only. Never a broadcast transaction.
Never the issuer's RPC when a fork is supplied. Nothing moves. No key, no
credentials, no permission, no assets held.

THE HONESTY RULE (non-negotiable, enforced in code):
    A token is NEVER reported DECORATIVE unless the POSITIVE CONTROL passed --
    i.e. some vector this same contract genuinely does allow, proving the gate
    is observable at all. Without that the only defensible verdict is
    GATE_NOT_OBSERVABLE, which is a different claim.

Usage:
    python scan.py --chain monad
    python scan.py --chain monad --rpc http://127.0.0.1:8546
    python scan.py --chain base --limit 20
"""

from __future__ import annotations
import argparse, io, json, os, sys, time, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- selectors
# Every selector here is called. Unused entries were removed rather than left as
# decoration that implies capability the tool does not exercise.
SEL = {
    "transfer":     "0xa9059cbb",   # ERC-20 transfer(address,uint256)
    "balanceOf":    "0x70a08231",   # ERC-20 balanceOf(address)
    "totalSupply":  "0x18160ddd",   # ERC-20 totalSupply()
    "decimals":     "0x313ce567",   # ERC-20 decimals()
    "canTransfer":  "0x6d62a4fe",   # Cleanverse Policy.canTransfer(address,address,address,uint256)
    "getAPassData": "0x6a069f61",   # Cleanverse APass.getAPassData(address)
}

DEFAULT_RPC = {
    "monad":    "https://testnet-rpc.monad.xyz",
    "base":     "https://base-sepolia-rpc.publicnode.com",
    "ethereum": "https://ethereum-sepolia-rpc.publicnode.com",
    "polygon":  "https://polygon-amoy-bor-rpc.publicnode.com",
    "bsc":      "https://bsc-testnet-rpc.publicnode.com",
    # HashKey Chain testnet. Added once query_chain_config revealed that
    # Cleanverse operates on seven chains, not the two we had been
    # measuring — see cleanverse/universe.py.
    "hashkey":  "https://testnet.hsk.xyz",
}

# Known A-Pass holders, discovered from reference implementations and verified live.
# Used as candidate senders/recipients. Extend as more are found.
KNOWN_HOLDERS = [
    "0x03681955065AF6EA51660dd63e7634fd0dE4d0a8",  # tier 20
    "0xBe58C5eE13bE6a4aD8C9735c10a2967ED528CfBB",  # tier 20
    "0x888895E314BF33CEeBCF5320279061aed3a5E2bd",  # tier 5, ZERO kyc hash
    "0x83C130ed9fb92830F09ea2b30E49009EF03065Bb",  # tier 28
]
NO_PASS = "0x00000000000000000000000000000000000000A1"

# Cleanverse contracts on Monad. Both calls below are public, free and uncredentialed,
# and neither appears in any Cleanverse documentation.
POLICY = "0x36489be45fa84f70a0c2bdb11d824be608cb12dd"
APASS = "0xbA82D189540CaC9DC6FF46B6837CaC1BFdEC58B9"

# ERC-7201 balance-mapping slot keys for OpenZeppelin ERC20Upgradeable.
#   namespace = keccak(abi.encode(uint256(keccak("openzeppelin.storage.ERC20")) - 1)) & ~0xff
#             = 0x52c63247e1f47db19d5ce0460030c497f067ca4cebf71ba98eeadabe20bace00
#   key       = keccak(pad32(holder) ++ namespace)
# The key depends only on the holder, not the token — so one key works for every
# ERC20Upgradeable contract. Precomputed to avoid a keccak dependency.
BALANCE_SLOT = {
    "0x03681955065AF6EA51660dd63e7634fd0dE4d0a8": "0x596490078f7e6736f5383f32bd3062a058a7ff850309cde8dd42d0a1579f736b",
    "0xBe58C5eE13bE6a4aD8C9735c10a2967ED528CfBB": "0xd9412348c9fdfd618996c16852c7f2ced1de8e4a53d73a587777fa452f4cdf9e",
    "0x888895E314BF33CEeBCF5320279061aed3a5E2bd": "0x0a1a3da2a99b7649d2e5a6cc8f4d098587ff501e7db653109223b58dbe16d46f",
    "0x83C130ed9fb92830F09ea2b30E49009EF03065Bb": "0x1184094fc8dc0b4e3478c4c596180facd5a2be99b86db9b4688b12b05f938ed6",
    "0x00000000000000000000000000000000000000A1": "0xbeba91f99d5aff5d5b8afe126ee40378e54cfb3f7a3bca2bba18a155a83e7d25",
}


def load_lexicon() -> dict:
    p = os.path.join(HERE, "lexicon.json")
    if os.path.exists(p):
        with io.open(p, encoding="utf-8") as f:
            return json.load(f)
    return {}


LEXICON = load_lexicon()


# ---------------------------------------------------------------- rpc
class Rpc:
    def __init__(self, url: str):
        self.url = url
        self._id = 0

    def call(self, method: str, params: list, timeout: int = 30):
        self._id += 1
        body = json.dumps({"jsonrpc": "2.0", "id": self._id,
                           "method": method, "params": params}).encode()
        # A User-Agent is not optional. Several public endpoints (sepolia.base.org,
        # base-sepolia.drpc.org) answer curl and return 403 to urllib's default UA.
        # Without this, three whole chains read as DOWN and we would have published
        # "the contracts are absent" about a node that simply refused the header.
        req = urllib.request.Request(self.url, data=body, headers={
            "content-type": "application/json",
            "user-agent": "plumb-probe/1.0 (+read-only eth_call; no transactions)",
        })
        for attempt in range(3):
            try:
                with urllib.request.urlopen(req, timeout=timeout) as r:
                    return json.loads(r.read().decode())
            except urllib.error.HTTPError as e:
                # An HTTP status is the server ANSWERING, not being unreachable.
                # HTTPError subclasses URLError, so without this branch a 403 or a
                # 429 retries three times and is then reported as 'rpc unreachable'
                # -- collapsing "it rejected us" into "it is down". Those are
                # different findings and preflight depends on telling them apart.
                # 5xx and 429 are genuinely worth retrying; other 4xx will not change.
                if e.code in (429, 500, 502, 503, 504) and attempt < 2:
                    time.sleep(1.5 * (attempt + 1))
                    continue
                return {"error": {"message": f"rpc http {e.code}", "http_status": e.code}}
            except (urllib.error.URLError, TimeoutError, OSError):
                if attempt == 2:
                    return {"error": {"message": "rpc unreachable"}}
                time.sleep(1.5 * (attempt + 1))
        return {"error": {"message": "rpc unreachable"}}

    def set_storage(self, addr: str, slot: str, value: int) -> bool:
        """anvil_setStorageAt — LOCAL FORK ONLY. Fails harmlessly on a real node."""
        v = "0x" + format(value, "x").rjust(64, "0")
        r = self.call("anvil_setStorageAt", [addr, slot, v])
        return "error" not in r

    def eth_call(self, to: str, data: str, frm: str | None = None):
        tx = {"to": to, "data": data}
        if frm:
            tx["from"] = frm
        return self.call("eth_call", [tx, "latest"])


def enc_addr(a: str) -> str:
    return a.lower().replace("0x", "").rjust(64, "0")


def enc_uint(n: int) -> str:
    return format(n, "x").rjust(64, "0")


def revert_data(resp: dict) -> str | None:
    """Extract revert payload from a JSON-RPC error, across node implementations."""
    err = resp.get("error") or {}
    d = err.get("data")
    if isinstance(d, dict):
        d = d.get("data")
    if isinstance(d, str) and d.startswith("0x") and len(d) >= 10:
        return d
    msg = err.get("message", "")
    i = msg.find("0x")
    if i != -1:
        frag = msg[i:].split()[0].strip('"\',')
        if len(frag) >= 10:
            return frag
    return None


def preflight(rpc: Rpc) -> dict:
    """Establish WHICH failure we are looking at before interpreting any result.

    Three conditions look identical downstream but mean completely different things:

      DOWN       — the endpoint does not answer at all
      RESTRICTED — it answers metadata (eth_chainId) but rejects eth_call. Common on
                   free public nodes that rate-limit or disable contract calls. Any
                   'unreachable' verdict here is about the NODE, not the chain.
      HEALTHY    — eth_call works, so a token that still fails is a finding about the
                   token.

    Conflating RESTRICTED with 'contracts absent' would have produced a confident,
    wrong claim about Cleanverse's deployments on Ethereum, Polygon and BSC.
    """
    cid = rpc.call("eth_chainId", [])
    if "result" not in cid:
        err = cid.get("error") or {}
        # An HTTP status means the endpoint answered and refused us — a rate limit, a
        # missing key, a blocked user-agent. Reporting that as DOWN would blame the
        # chain for our own request, which is the mistake this function exists to stop.
        if err.get("http_status"):
            return {"state": "RESTRICTED",
                    "detail": f"{err['message']} — the endpoint answered and refused "
                              "the request; try another RPC before concluding anything"}
        return {"state": "DOWN", "detail": err.get("message", "")[:120]}
    chain_id = int(cid["result"], 16)

    # A call that must succeed on any functioning node: read the zero address's code.
    probe = rpc.eth_call("0x0000000000000000000000000000000000000000", "0x")
    if "result" not in probe:
        return {"state": "RESTRICTED", "chain_id": chain_id,
                "detail": (probe.get("error") or {}).get("message", "")[:120]}
    return {"state": "HEALTHY", "chain_id": chain_id}


def is_mechanical(selector: str | None) -> bool:
    """True when a revert is a mechanical failure (insufficient balance, bad input)
    rather than a compliance decision.

    This distinction decides whether a failed positive control means 'the gate is
    unobservable' or merely 'we did not fund the sender'. Conflating them was a real
    bug: CWUSD was reported GATE_NOT_OBSERVABLE when the sender simply held nothing.

    An UNKNOWN selector is never assumed mechanical — that would let an unrecognised
    compliance error silently license a verdict.
    """
    if not selector:
        return False
    entry = LEXICON.get(selector)
    return bool(entry) and entry.get("kind") == "mechanical"


def is_registration(selector: str | None) -> bool:
    """True when a revert says the policy engine has no RECORD of the token, rather
    than anything about eligibility.

    `TokenNotRegistered()` is returned for any unregistered token regardless of the
    parties, so counting it as a compliance refusal would report an unregistered
    token as gated. It is a third kind, and it is neither mechanical nor a decision.
    """
    if not selector:
        return False
    entry = LEXICON.get(selector)
    return bool(entry) and entry.get("kind") == "registration"


def decode_refusal(data: str | None) -> tuple[str, str]:
    """Return (selector, human_readable). Unknown selectors are reported as unknown,
    never guessed."""
    if not data:
        return ("", "reverted without returndata")
    sel = data[:10]
    entry = LEXICON.get(sel)
    if not entry:
        return (sel, f"UNKNOWN SELECTOR {sel}")
    text = entry["signature"] + " — " + entry["meaning"]
    arg = data[10:]
    if len(arg) >= 64 and "address" in entry["signature"]:
        text += f"  [arg: 0x{arg[24:64]}]"
    return (sel, text)


# ---------------------------------------------------------------- probing
def try_transfer(rpc: Rpc, token: str, frm: str, to: str, amt: int) -> dict:
    data = SEL["transfer"] + enc_addr(to) + enc_uint(amt)
    r = rpc.eth_call(token, data, frm)
    if "result" in r:
        ok = int(r["result"] or "0x0", 16) == 1 if r["result"] not in ("0x", "") else True
        return {"outcome": "ALLOWED" if ok else "RETURNED_FALSE"}
    rd = revert_data(r)
    sel, human = decode_refusal(rd)
    return {"outcome": "REFUSED", "selector": sel, "refusal": human,
            "raw": rd, "err": (r.get("error") or {}).get("message", "")[:120]}


def balance_of(rpc: Rpc, token: str, who: str) -> int:
    r = rpc.eth_call(token, SEL["balanceOf"] + enc_addr(who))
    try:
        return int(r["result"], 16)
    except Exception:
        return -1


def policy_can_transfer(rpc: Rpc, token: str, frm: str, to: str, amt: int) -> dict:
    """Ask Cleanverse's Policy contract directly, independently of the token.

    Policy.canTransfer is public, free and uncredentialed, and reverts with a TYPED
    error naming the failure. Asking it separately lets us cross-check the token's
    own answer — a disagreement between the two is a finding in itself.
    """
    data = (SEL["canTransfer"] + enc_addr(token) + enc_addr(frm)
            + enc_addr(to) + enc_uint(amt))
    r = rpc.eth_call(POLICY, data)
    if "result" in r:
        try:
            allowed = int(r["result"] or "0x0", 16) == 1
        except ValueError:
            allowed = None
        return {"outcome": "ALLOWED" if allowed else "RETURNED_FALSE"}
    rd = revert_data(r)
    sel, human = decode_refusal(rd)
    return {"outcome": "REFUSED", "selector": sel, "refusal": human, "raw": rd}


def apass_data(rpc: Rpc, who: str) -> dict:
    """Read the full A-Pass credential record on-chain.

    getAPassData returns a 10-word struct that matches the Cleanverse API byte for
    byte: status, tier, subTier, group, subGroup, expiry, issued, _, kycHash, _.
    Reading it here means eligibility context comes from the chain, not from an API
    that is currently returning HTTP 500 in production.
    """
    r = rpc.eth_call(APASS, SEL["getAPassData"] + enc_addr(who))
    if "result" not in r:
        return {"present": False, "error": (r.get("error") or {}).get("message", "")[:80]}
    raw = (r["result"] or "0x")[2:]
    if len(raw) < 64 * 9:
        return {"present": False, "note": "short return — not an A-Pass registry"}
    w = [raw[i * 64:(i + 1) * 64] for i in range(10)]

    def dec(h):
        return int(h, 16)

    def ascii_of(h):
        b = bytes.fromhex(h).strip(b"\x00")
        return b.decode("ascii") if b and all(32 <= c < 127 for c in b) else ""

    kyc = "0x" + w[8]
    return {"present": dec(w[0]) != 0 or dec(w[1]) != 0,
            "status": dec(w[0]), "tier": dec(w[1]), "sub_tier": dec(w[2]),
            "group": ascii_of(w[3]), "sub_group": ascii_of(w[4]),
            "expiry": dec(w[5]),
            "kyc_hash_is_zero": dec(w[8]) == 0,
            "kyc_hash": kyc[:18] + "…" if dec(w[8]) else "0x0"}


def scan_token(rpc: Rpc, chain: str, symbol: str, token: str,
               fabricate: bool = False) -> dict:
    rec = {"chain": chain, "symbol": symbol, "token": token,
           "verdict": "GATE_NOT_OBSERVABLE", "vectors": {}, "notes": []}

    ts = rpc.eth_call(token, SEL["totalSupply"])
    if "result" not in ts:
        rec["verdict"] = "UNREACHABLE"
        rec["notes"].append("totalSupply() failed — token may not exist on this chain")
        return rec
    rec["total_supply"] = int(ts["result"] or "0x0", 16)

    # Capture decimals so a raw supply can be rendered as a human number. Without it
    # the UI shows 10,000,000,000,000,000,000,000,000 and nobody can read it.
    dec = rpc.eth_call(token, SEL["decimals"])
    try:
        rec["decimals"] = int(dec["result"], 16) if "result" in dec else None
    except Exception:
        rec["decimals"] = None

    # find a funded credentialed sender and a distinct credentialed recipient
    if rec["total_supply"] == 0:
        rec["verdict"] = "NO_SUPPLY"
        rec["notes"].append(
            "totalSupply is zero — a deployment, not a market; nothing to gate")
        return rec

    funded = [(h, balance_of(rpc, token, h)) for h in KNOWN_HOLDERS]
    funded = [(h, b) for h, b in funded if b > 0]
    rec["known_holders_funded"] = len(funded)

    # If no credentialed holder holds this token, fabricate a balance for one on the
    # fork so the positive control can run. This changes only OUR local copy of state;
    # it fabricates holdings, never credentials, and is always disclosed in the record.
    if not funded and fabricate:
        h = KNOWN_HOLDERS[0]
        slot = BALANCE_SLOT.get(h)
        if slot and rpc.set_storage(token, slot, 10 ** 7):
            b = balance_of(rpc, token, h)
            if b > 0:
                funded = [(h, b)]
                rec["fabricated_balance"] = True
                rec["notes"].append(
                    "balance fabricated on local fork for a credentialed holder so the "
                    "positive control could run; credentials were NOT fabricated")

    if not funded:
        rec["notes"].append(
            "no credentialed holder holds this token and balance fabrication failed "
            "(non-standard storage layout) — positive control impossible")
        return rec

    sender, bal = max(funded, key=lambda x: x[1])
    recips = [h for h, _ in funded if h.lower() != sender.lower()] + \
             [h for h in KNOWN_HOLDERS if h.lower() != sender.lower()]
    recipient = recips[0]
    amt = max(1, min(bal // 10, 100000))
    rec["sender"], rec["recipient"], rec["amount"] = sender, recipient, amt

    # V1 POSITIVE CONTROL — must pass before any negative claim is permitted
    v1 = try_transfer(rpc, token, sender, recipient, amt)

    # A positive control that failed MECHANICALLY (e.g. insufficient balance) has
    # told us nothing about the gate. Retry with a fabricated balance rather than
    # discarding the token as unobservable.
    if v1["outcome"] != "ALLOWED" and is_mechanical(v1.get("selector")) and fabricate:
        slot = BALANCE_SLOT.get(sender)
        if slot and rpc.set_storage(token, slot, 10 ** 9):
            rec["notes"].append(
                f"positive control first failed mechanically "
                f"({v1.get('selector')}); balance fabricated on the local fork and "
                f"retried")
            rec["vectors"]["V1_first_attempt_mechanical"] = v1
            rec["fabricated_balance"] = True
            amt = max(1, min(10 ** 9 // 10, 100000))
            rec["amount"] = amt
            v1 = try_transfer(rpc, token, sender, recipient, amt)

    rec["vectors"]["V1_positive_control"] = v1
    if v1["outcome"] != "ALLOWED":
        sel1 = v1.get("selector")
        if is_mechanical(sel1):
            why = "mechanically (not a gate decision)"
        elif is_registration(sel1):
            why = ("because the policy engine has no record of this token "
                   "(not a gate decision)")
        else:
            why = "on a compliance rule"
        rec["notes"].append(
            f"positive control failed {why} — no verdict about this gate is "
            f"defensible")
        return rec

    # V2 credentialed -> uncredentialed
    v2 = try_transfer(rpc, token, sender, NO_PASS, amt)
    rec["vectors"]["V2_to_uncredentialed"] = v2

    # V3 self-transfer (sanity: same-party movement)
    rec["vectors"]["V3_self"] = try_transfer(rpc, token, sender, sender, amt)

    # V4 zero-amount transfer to uncredentialed (does the gate check before amount?)
    rec["vectors"]["V4_zero_to_uncredentialed"] = try_transfer(rpc, token, sender, NO_PASS, 0)

    # V5 — ask the Policy contract directly and cross-check the token's own answer.
    # A disagreement between the two is a finding, not noise.
    p_ok = policy_can_transfer(rpc, token, sender, recipient, amt)
    p_no = policy_can_transfer(rpc, token, sender, NO_PASS, amt)
    rec["vectors"]["V5_policy_allows_credentialed"] = p_ok
    rec["vectors"]["V6_policy_refuses_uncredentialed"] = p_no

    tok_says_no = v2["outcome"] == "REFUSED"
    pol_says_no = p_no["outcome"] == "REFUSED"
    if tok_says_no != pol_says_no:
        rec["notes"].append(
            f"DISCREPANCY: token says {'refuse' if tok_says_no else 'allow'} for an "
            f"uncredentialed recipient while Policy says "
            f"{'refuse' if pol_says_no else 'allow'} — the token and the policy "
            f"engine disagree")
        rec["token_policy_disagree"] = True

    # Credential context, read on-chain rather than from an API that is currently
    # returning HTTP 500 in production.
    rec["sender_credential"] = apass_data(rpc, sender)
    if rec["sender_credential"].get("kyc_hash_is_zero") and \
            rec["sender_credential"].get("present"):
        rec["notes"].append(
            "sender holds a credential with a ZERO KYC hash — credential existence "
            "is not credential substance")

    rec["verdict"] = "ENFORCING" if v2["outcome"] == "REFUSED" else "DECORATIVE"
    if v2["outcome"] != "REFUSED":
        rec["notes"].append(
            "positive control passed and an uncredentialed recipient was permitted")
    return rec


# ---------------------------------------------------------------- main
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--chain", default="monad")
    ap.add_argument("--rpc", default=None, help="override RPC (use a local fork)")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--out", default=None)
    ap.add_argument("--fabricate", action="store_true",
                    help="fabricate balances on a local fork so the positive control can run "
                         "on tokens no known credentialed holder holds (fork only)")
    a = ap.parse_args()

    rpc_url = a.rpc or DEFAULT_RPC.get(a.chain)
    if not rpc_url:
        print(f"no RPC known for chain '{a.chain}' — pass --rpc", file=sys.stderr)
        return 2
    rpc = Rpc(rpc_url)

    health = preflight(rpc)
    if health["state"] != "HEALTHY":
        print(f"  preflight: {health['state']} — {health.get('detail','')[:90]}",
              file=sys.stderr)

    # BUG GUARD: --fabricate only works on a fork. Fail loudly rather than silently
    # producing GATE_NOT_OBSERVABLE for every token and looking like a real result.
    if a.fabricate:
        probe_res = rpc.call("anvil_setStorageAt",
                             ["0x0000000000000000000000000000000000000001",
                              "0x" + "0" * 64, "0x" + "0" * 64])
        if "error" in probe_res:
            print("ERROR: --fabricate requires a local anvil fork; this endpoint does\n"
                  "       not support anvil_setStorageAt. Start one with:\n"
                  f"         anvil --fork-url {rpc_url} --port 8546 --silent &\n"
                  "       then re-run with --rpc http://127.0.0.1:8546",
                  file=sys.stderr)
            return 3

    toks = []
    with io.open(os.path.join(HERE, "results", "tokens.tsv"), encoding="utf-8") as f:
        next(f)
        for line in f:
            p = line.rstrip("\n").split("\t")
            if p[0] == a.chain and p[4] == "atoken":
                toks.append((p[2], p[3]))
    seen, uniq = set(), []
    for s, addr in toks:
        if addr.lower() not in seen:
            seen.add(addr.lower())
            uniq.append((s, addr))
    if a.limit:
        uniq = uniq[:a.limit]

    print(f"scanning {len(uniq)} A-Tokens on {a.chain} via {rpc_url}", file=sys.stderr)
    results = []
    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        futs = {ex.submit(scan_token, Rpc(rpc_url), a.chain, s, t, a.fabricate): s for s, t in uniq}
        for i, fu in enumerate(futs, 1):
            pass
        for fu in futs:
            try:
                results.append(fu.result())
            except Exception as e:
                results.append({"symbol": futs[fu], "verdict": "ERROR", "error": str(e)})

    counts, unknown = {}, {}
    for r in results:
        counts[r["verdict"]] = counts.get(r["verdict"], 0) + 1
        for v in r.get("vectors", {}).values():
            if v.get("selector") and v["refusal"].startswith("UNKNOWN"):
                unknown[v["selector"]] = unknown.get(v["selector"], 0) + 1

    # A partial run must never overwrite a full one — that is silent data loss.
    if a.out:
        out = a.out
    elif a.limit:
        out = os.path.join(HERE, "results", f"scan-{a.chain}-partial{a.limit}.json")
        print("\n  NOTE: --limit set — writing a PARTIAL file so the full scan "
              "is preserved", file=sys.stderr)
    else:
        out = os.path.join(HERE, "results", f"scan-{a.chain}.json")
    with io.open(out, "w", encoding="utf-8") as f:
        json.dump({"chain": a.chain, "rpc": rpc_url, "scanned": len(results),
                   "verdicts": counts, "unknown_selectors": unknown,
                   "results": sorted(results, key=lambda r: r.get("symbol", ""))},
                  f, indent=1)

    print(f"\n  {'VERDICT':<22} COUNT")
    for k, v in sorted(counts.items(), key=lambda x: -x[1]):
        print(f"  {k:<22} {v}")
    if unknown:
        print("\n  unknown selectors needing lexicon entries:")
        for s, n in sorted(unknown.items(), key=lambda x: -x[1]):
            print(f"    {s}  x{n}")
    print(f"\n  wrote {out}")

    # A dead endpoint yields UNREACHABLE for everything and would otherwise exit 0,
    # looking exactly like a completed scan. It is not a finding.
    unreachable = counts.get("UNREACHABLE", 0)
    if results and unreachable == len(results):
        st = health.get("state")
        if st == "DOWN":
            print("\nERROR: the endpoint does not answer at all. This is not a finding:\n"
                  "       every token reads UNREACHABLE because of the node, not the\n"
                  "       chain. Check --rpc.", file=sys.stderr)
        elif st == "RESTRICTED":
            print(f"\nERROR: the endpoint answers metadata (chain {health.get('chain_id')})\n"
                  "       but REJECTS eth_call — typical of a rate-limited or\n"
                  "       method-restricted public node. Every UNREACHABLE here is\n"
                  "       about the node. This says NOTHING about whether these\n"
                  "       contracts exist. Use a fork or a dedicated endpoint.",
                  file=sys.stderr)
        else:
            print(f"\nFINDING: the endpoint is HEALTHY (chain {health.get('chain_id')})\n"
                  "         and eth_call works, yet every token failed to answer\n"
                  "         totalSupply(). These contracts are absent at the listed\n"
                  "         addresses on this chain. That IS a finding.",
                  file=sys.stderr)
            return 0
        return 4
    if unreachable:
        print(f"  WARNING: {unreachable}/{len(results)} tokens unreachable — "
              f"coverage is incomplete", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
