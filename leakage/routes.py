#!/usr/bin/env python3
"""
routes.py — the leakage map. Is there a way around the gate?

The issuer blocks 22 jurisdictions with KYC/KYB and professional-investor proof.
The venue trading those exact tokens asks for nothing. Compliance is enforced at
issuance and evaporates at secondary — and of 21 products torn down, only
Centrifuge acknowledges the two-tier structure.

A leakage route is machine-detectable. It is a holder that is BOTH:

    (a) a contract holding a balance of the gated token, and
    (b) the issuer of a claim that is itself transferable

Because then the gated exposure is obtainable by acquiring the wrapper, and the
wrapper does not ask who you are.

------------------------------------------------------------------------------
WHAT THIS PUBLISHES, AND WHAT IT REFUSES TO (enforced in code):

    PUBLISHED : "a route exists, and here is each hop"
    REFUSED   : "the exposure is acquirable"

A route that exists is not a route that is usable. Usable requires a live bid on
the wrapper at a size that matters, and bid depth is not measured here — the
`exit/` tool exists precisely because that is a separate, harder question. So a
found route is reported as STRUCTURAL, and `acquirable` is always null with the
reason attached. Route COUNT is deliberately not the headline, because counting
routes nobody can trade is how this measurement becomes marketing.

Every hop is verified, never inferred: the wrapper must actually hold a non-zero
balance, must actually have code, and its own transferability is TESTED by
simulating a transfer to an address holding no credential.

Method: read-only eth_call, fork-safe. No key, no permission, nothing held.

Usage:
    python routes.py --token 0x... --rpc http://127.0.0.1:8546
    python routes.py --token 0x... --candidates holders.txt --json

Exit codes:
    0  completed, no structural route found
    2  bad arguments
    4  RPC unusable
    9  at least one structural route found (so CI can fail on it)
"""

from __future__ import annotations
import argparse, io, json, os, sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "probe"))

from scan import (  # noqa: E402
    Rpc, SEL, preflight, enc_addr, enc_uint, revert_data, decode_refusal,
    KNOWN_HOLDERS, NO_PASS, DEFAULT_RPC,
)

UNIVERSE = os.path.join(ROOT, "probe", "results", "tokens.tsv")

# An address that provably holds no credential. If a wrapper will transfer to
# THIS, the wrapper is ungated and the route is real.
UNCREDENTIALED = NO_PASS


def load_candidates(chain: str, path: str | None) -> tuple[list[str], str]:
    """Who might be holding the gated token? Every candidate is checked; the
    denominator is reported so a null result is never mistaken for completeness."""
    if path:
        with io.open(path, encoding="utf-8") as f:
            addrs = [ln.strip() for ln in f
                     if ln.strip() and not ln.strip().startswith("#")]
        bad = [a for a in addrs if not (a.startswith("0x") and len(a) == 42)]
        if bad:
            raise ValueError(f"not an address: {bad[0]}")
        return addrs, f"supplied by the caller in {os.path.basename(path)}"

    addrs = list(KNOWN_HOLDERS)
    try:
        with io.open(UNIVERSE, encoding="utf-8") as f:
            header = f.readline().rstrip("\n").split("\t")
            for line in f:
                parts = line.rstrip("\n").split("\t")
                if len(parts) < 4:
                    continue
                rec = dict(zip(header, parts))
                if rec.get("chain") != chain:
                    continue
                for key in ("address", "access_core"):
                    v = (rec.get(key) or "").strip()
                    if v.startswith("0x") and len(v) == 42:
                        addrs.append(v)
    except OSError:
        pass
    seen, out = set(), []
    for a in addrs:
        if a.lower() not in seen:
            seen.add(a.lower())
            out.append(a)
    return out, ("every token and access-core contract on this chain, plus known "
                 "A-Pass holders. NOT an exhaustive holder set — a wrapper we do "
                 "not know about cannot appear here.")


def has_code(rpc: Rpc, addr: str) -> bool:
    r = rpc.call("eth_getCode", [addr, "latest"])
    return "result" in r and r["result"] not in ("0x", "")


def balance_of(rpc: Rpc, token: str, holder: str) -> int | None:
    r = rpc.eth_call(token, SEL["balanceOf"] + enc_addr(holder))
    if "result" not in r or r["result"] in ("0x", "", None):
        return None
    try:
        return int(r["result"], 16)
    except ValueError:
        return None


def is_transferable_to_uncredentialed(rpc: Rpc, wrapper: str,
                                      from_addr: str) -> dict:
    """TEST it, do not assume it. Simulate the wrapper moving to an address that
    holds no credential. If that is permitted, the wrapper is not gated and the
    route is real."""
    data = SEL["transfer"] + enc_addr(UNCREDENTIALED) + enc_uint(1)
    r = rpc.eth_call(wrapper, data, from_addr)
    if "result" in r:
        res = r["result"]
        if res in ("0x", "", None):
            return {"transferable": True, "note": "no returndata; treated as success"}
        try:
            return {"transferable": int(res, 16) == 1}
        except ValueError:
            return {"transferable": True, "note": "unparseable returndata"}
    msg = ((r.get("error") or {}).get("message", "")).lower()
    if "unreachable" in msg:
        return {"transferable": None, "note": "the node did not answer"}
    rd = revert_data(r)
    sel, human = decode_refusal(rd)
    return {"transferable": False, "selector": sel, "refusal": human}


def examine(rpc_url: str, token: str, candidate: str) -> dict | None:
    """One candidate. Returns a route record only when every hop is VERIFIED."""
    rpc = Rpc(rpc_url)

    bal = balance_of(rpc, token, candidate)
    if bal is None:
        return {"candidate": candidate, "state": "UNREADABLE",
                "detail": "balance could not be read; this pair is unexamined, "
                          "not clear"}
    if bal == 0:
        return None  # holds nothing: not a route, and not worth reporting

    if not has_code(rpc, candidate):
        # An EOA holding the token is a holder, not a wrapper. It issues no claim,
        # so there is nothing to acquire.
        return {"candidate": candidate, "state": "EOA_HOLDER", "balance": bal,
                "detail": "holds a balance but has no code, so it issues no "
                          "transferable claim. Not a leakage route."}

    # It is a contract holding gated exposure. Does it issue a claim of its own,
    # and will that claim move to someone with no credential?
    supply = rpc.eth_call(candidate, SEL["totalSupply"])
    issues_claim = "result" in supply and supply["result"] not in ("0x", "", None)
    if not issues_claim:
        return {"candidate": candidate, "state": "CONTRACT_NO_CLAIM", "balance": bal,
                "detail": "a contract holds gated exposure but exposes no "
                          "totalSupply, so there is no wrapper claim to acquire."}

    try:
        wrapper_supply = int(supply["result"], 16)
    except ValueError:
        wrapper_supply = 0

    t = is_transferable_to_uncredentialed(rpc, candidate, candidate)
    if t["transferable"] is None:
        return {"candidate": candidate, "state": "UNREADABLE", "balance": bal,
                "detail": "the wrapper's transferability could not be tested"}
    if not t["transferable"]:
        return {"candidate": candidate, "state": "WRAPPER_ALSO_GATED",
                "balance": bal, "wrapper_supply": wrapper_supply,
                "refusal": t.get("refusal"),
                "detail": "a contract holds gated exposure and issues a claim, but "
                          "the claim is itself gated. The control survives the hop."}

    return {
        "candidate": candidate, "state": "ROUTE", "balance": bal,
        "wrapper_supply": wrapper_supply,
        "detail": ("this contract holds the gated token AND issues a claim that "
                   "transfers to an address with no credential. The exposure is "
                   "reachable without passing the gate."),
        "hops": [
            {"hop": 1, "what": "acquire the wrapper claim",
             "from": "any holder", "to": "an uncredentialed party",
             "verified": "simulated transfer to an address with no A-Pass succeeded"},
            {"hop": 2, "what": "the wrapper holds the gated token",
             "amount": bal,
             "verified": "balanceOf read directly from the gated token"},
        ],
        # THE LINE THIS TOOL DOES NOT CROSS.
        "acquirable": None,
        "acquirable_note": (
            "Whether this exposure can actually be BOUGHT is not measured here. "
            "That needs a live bid on the wrapper at a size that matters, which is "
            "the separate question exit/reach.py exists for. A route that exists is "
            "not a route that is usable."
        ),
    }


def main(argv=None) -> int:
    p = argparse.ArgumentParser(
        description="Leakage map: is the gated exposure reachable through a wrapper "
                    "that does not ask who you are?",
        epilog="Reports STRUCTURAL routes only. Whether the exposure is acquirable "
               "is NOT measured here: that needs a live bid on the wrapper, which is "
               "what exit/reach.py is for. A route that exists is not a route that "
               "is usable.")
    p.add_argument("--token", required=True)
    p.add_argument("--chain", default="monad")
    p.add_argument("--rpc")
    p.add_argument("--candidates", help="file of candidate holder addresses")
    p.add_argument("--workers", type=int, default=8)
    p.add_argument("--out")
    p.add_argument("--json", action="store_true")
    a = p.parse_args(argv)

    if not (a.token.startswith("0x") and len(a.token) == 42):
        sys.stderr.write(f"ERROR: --token is not a 20-byte address: {a.token}\n")
        return 2

    rpc_url = a.rpc or DEFAULT_RPC.get(a.chain)
    if not rpc_url:
        sys.stderr.write(f"ERROR: no RPC known for '{a.chain}'. Pass --rpc.\n")
        return 2

    try:
        candidates, provenance = load_candidates(a.chain, a.candidates)
    except (OSError, ValueError) as e:
        sys.stderr.write(f"ERROR: could not read --candidates: {e}\n")
        return 2
    candidates = [c for c in candidates if c.lower() != a.token.lower()]
    if not candidates:
        sys.stderr.write("ERROR: no candidate holders. An empty candidate set would "
                         "report 'no routes', which is a coverage gap, not a finding.\n")
        return 2

    rpc = Rpc(rpc_url)
    pf = preflight(rpc)
    if pf["state"] != "HEALTHY":
        sys.stderr.write(f"ERROR: RPC is {pf['state']} ({pf.get('detail','')}).\n"
                         "Refusing to guess.\n")
        return 4

    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        raw = list(ex.map(lambda c: examine(rpc_url, a.token, c), candidates))
    findings = [r for r in raw if r]

    routes = [r for r in findings if r["state"] == "ROUTE"]
    gated = [r for r in findings if r["state"] == "WRAPPER_ALSO_GATED"]
    unreadable = [r for r in findings if r["state"] == "UNREADABLE"]

    out = {
        "token": a.token, "chain": a.chain, "chain_id": pf.get("chain_id"),
        "rpc": rpc_url,
        "candidates_examined": len(candidates),
        "candidate_provenance": provenance,
        "holders_found": len([r for r in findings if r.get("balance")]),
        "routes": routes,
        "wrapper_also_gated": gated,
        "unreadable": unreadable,
        "findings": findings,
        "measures": ("STRUCTURAL routes only. Whether the exposure can be bought is "
                     "NOT measured — see acquirable_note on each route."),
    }

    if unreadable:
        out["coverage_note"] = (
            f"{len(unreadable)} candidate(s) could not be read. A route through one "
            "of them would not appear here."
        )

    if routes:
        out["verdict"] = "STRUCTURAL_ROUTE_FOUND"
        out["verdict_plain"] = (
            f"{len(routes)} contract(s) hold this gated token AND issue a claim that "
            "moves to an uncredentialed address. Each hop was verified by simulation. "
            "Whether anyone can actually buy that claim is a separate question this "
            "tool does not answer."
        )
    else:
        out["verdict"] = "NO_ROUTE_AMONG_CANDIDATES"
        out["verdict_plain"] = (
            f"No route among the {len(candidates)} candidates examined"
            + (f" ({len(gated)} wrapper(s) were themselves gated)" if gated else "")
            + ". This is bounded by the candidate set, NOT a claim that no route "
              "exists — a wrapper we do not know about cannot appear here."
        )

    if a.out:
        try:
            with io.open(a.out, "w", encoding="utf-8") as f:
                json.dump(out, f, indent=2)
        except OSError as e:
            sys.stderr.write(f"ERROR: could not write --out: {e}\n")
            return 1

    if a.json:
        print(json.dumps(out, indent=2))
    else:
        print()
        print(f"  LEAKAGE MAP — {a.token}")
        print("  " + "-" * 66)
        print(f"  chain               {a.chain} ({pf.get('chain_id')})")
        print(f"  candidates examined {len(candidates)}")
        print(f"  holders found       {out['holders_found']}")
        print()
        for r in findings:
            if r["state"] == "ROUTE":
                print(f"  ROUTE  {r['candidate']}  holds {r['balance']}")
                for h in r["hops"]:
                    print(f"           hop {h['hop']}: {h['what']}")
                    print(f"                  verified: {h['verified']}")
                print(f"           acquirable: {r['acquirable']} — not measured here")
            elif r["state"] == "WRAPPER_ALSO_GATED":
                print(f"  gated  {r['candidate']}  holds {r['balance']} — "
                      f"wrapper refused: {r.get('refusal')}")
            elif r["state"] == "EOA_HOLDER":
                print(f"  eoa    {r['candidate']}  holds {r['balance']} — no claim issued")
            elif r["state"] == "CONTRACT_NO_CLAIM":
                print(f"  plain  {r['candidate']}  holds {r['balance']} — issues no claim")
            else:
                print(f"  ?      {r['candidate']}  {r['detail']}")
        if not findings:
            print("  no candidate holds a balance of this token")
        print()
        print(f"  VERDICT  {out['verdict']}")
        for line in _wrap(out["verdict_plain"], 66):
            print(f"           {line}")
        print(f"  scope: {provenance}")
        print()

    return 9 if routes else 0


def _wrap(s: str, w: int) -> list[str]:
    words, res, cur = s.split(), [], ""
    for word in words:
        if len(cur) + len(word) + 1 > w:
            res.append(cur)
            cur = word
        else:
            cur = (cur + " " + word).strip()
    if cur:
        res.append(cur)
    return res


if __name__ == "__main__":
    sys.exit(main())
