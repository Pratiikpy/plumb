#!/usr/bin/env python3
"""
holders.py — find real credentialed holders, so a gate can actually be observed.

WHY THIS EXISTS
    The Register reported "could not be observed" for 243 of 259 permissioned
    tokens. That was honest, but the cause was embarrassing: we knew only three
    holder addresses in the entire universe. A transfer-control gate cannot be
    driven without someone who holds a balance and someone who can receive, so
    almost every row said nothing — not because the tokens were opaque, but
    because we had not looked hard enough for the actors.

    Holders are discoverable. Every A-Token emits Transfer, so the addresses that
    have ever touched it are in the logs. This reads those logs, keeps the
    addresses that still hold a balance, and asks Cleanverse's own API which of
    them carry a valid A-Pass.

WHAT IT PRODUCES
    For each token: funded holders, and which of those are credentialed, with the
    credential's substance — tier, subTier, KYC hash presence, expiry, status.
    That is what turns an unobservable gate into a measurable one, and it is also
    a finding in its own right: an expired A-Pass on a funded holder is a live
    compliance gap that no on-chain read alone would surface.

HONEST LIMITS, STATED HERE AND CARRIED INTO THE OUTPUT
  - Only two of Cleanverse's ~40 documented endpoints answer to hackathon
    credentials: query_apass and query_chain_config. Everything here is built
    from those two plus public RPC, because that is what we actually have.
  - Log scanning is windowed. A holder whose only Transfer predates the window is
    missed, so "holders found" is a lower bound and is labelled as one. It is
    never reported as the holder set.
  - A node that refuses a log range is recorded as a gap for that token, not
    silently treated as "no holders".

Usage:
    python cleanverse/holders.py --chain monad
    python cleanverse/holders.py --chain monad --window 200000 --max-tokens 10
"""

from __future__ import annotations
import argparse, io, json, os, sys, time
import urllib.error, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

TRANSFER = "0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"
ZERO = "0x0000000000000000000000000000000000000000"
OUT = os.path.join(HERE, "holders.json")


class Rpc:
    def __init__(self, url, timeout=45):
        self.url, self.timeout, self.n = url, timeout, 0

    def call(self, method, params):
        self.n += 1
        body = json.dumps({"jsonrpc": "2.0", "id": self.n,
                           "method": method, "params": params}).encode()
        req = urllib.request.Request(
            self.url, body, {"Content-Type": "application/json",
                             "User-Agent": "plumb/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as r:
                d = json.load(r)
        except urllib.error.HTTPError as e:
            # The body says WHY. An HTTP status alone turned "eth_getLogs is
            # limited to a 100 range" into 96 indistinguishable "413" gaps.
            try:
                body = json.loads(e.read().decode("utf-8", "replace"))
                return None, str(body.get("error", {}).get("message")
                                 or f"HTTP {e.code}")[:160]
            except Exception:
                return None, f"HTTP {e.code}"
        except (urllib.error.URLError, OSError, ValueError) as e:
            return None, f"{type(e).__name__}: {str(e)[:80]}"
        if "error" in d:
            return None, str(d["error"].get("message", "rpc error"))[:120]
        return d.get("result"), None


def topic_to_addr(t):
    return "0x" + t[-40:]


def discover(rpc, token, from_block, to_block, chunk):
    """Addresses that appear in this token's Transfer logs. Returns
    (addresses, gaps) — a refused range is a named gap, never an empty result."""
    found, gaps = set(), []
    start = from_block
    while start <= to_block:
        end = min(start + chunk - 1, to_block)
        logs, err = rpc.call("eth_getLogs", [{
            "address": token, "topics": [TRANSFER],
            "fromBlock": hex(start), "toBlock": hex(end)}])
        if err:
            # Halve once on a range complaint; a node that still refuses is a gap.
            if chunk > 2000:
                chunk //= 4
                continue
            gaps.append({"from": start, "to": end, "why": err})
            start = end + 1
            continue
        for lg in logs or []:
            tp = lg.get("topics") or []
            for t in tp[1:3]:
                a = topic_to_addr(t)
                if a.lower() != ZERO:
                    found.add(a.lower())
        start = end + 1
    return found, gaps


def has_apass(rpc, registry, addr):
    """One eth_call. Cheaper than the API and available without credentials."""
    data = "0x70a08231" + "0" * 24 + addr[2:].lower()
    res, err = rpc.call("eth_call", [{"to": registry, "data": data}, "latest"])
    if err or not res or res == "0x":
        return None
    try:
        return int(res, 16) > 0
    except ValueError:
        return None


def probe_log_limit(rpc, token, head):
    """Find the widest eth_getLogs range this node will serve. A limit is a fact
    about our access and belongs in the output, not in a retry loop nobody sees."""
    for span in (100_000, 10_000, 1_000, 500, 100, 50):
        _, err = rpc.call("eth_getLogs", [{
            "address": token, "topics": [TRANSFER],
            "fromBlock": hex(max(0, head - span)), "toBlock": hex(head)}])
        if not err:
            return span, None
        last = err
    return None, last


def balance_of(rpc, token, addr):
    data = "0x70a08231" + "0" * 24 + addr[2:].lower()
    res, err = rpc.call("eth_call", [{"to": token, "data": data}, "latest"])
    if err or not res or res == "0x":
        return None
    try:
        return int(res, 16)
    except ValueError:
        return None


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Find credentialed holders.")
    p.add_argument("--chain", default="monad")
    p.add_argument("--window", type=int, default=400_000,
                   help="blocks back from head to scan for Transfer logs")
    p.add_argument("--chunk", type=int, default=50_000)
    p.add_argument("--max-tokens", type=int, default=0)
    p.add_argument("--max-candidates", type=int, default=40,
                   help="addresses per token to check a balance for")
    p.add_argument("--out", default=OUT)
    a = p.parse_args(argv)

    with io.open(os.path.join(HERE, "universe.json"), encoding="utf-8") as f:
        uni = json.load(f)
    chain = uni["chains"].get(a.chain)
    if not chain or not chain["measurable"]:
        sys.stderr.write(f"ERROR: chain '{a.chain}' is not measurable "
                         f"({(chain or {}).get('why_not_measurable')}).\n")
        return 2

    from client import Cleanverse
    cv = Cleanverse()
    rpc = Rpc(chain["rpc"])
    head, err = rpc.call("eth_blockNumber", [])
    if err:
        sys.stderr.write(f"ERROR: RPC unusable: {err}\n")
        return 4
    head = int(head, 16)
    frm = max(0, head - a.window)

    tokens = [t for t in uni["tokens"]
              if t["chain"] == a.chain and t["measurable"]
              and t["category"] == "atoken"]
    if a.max_tokens:
        tokens = tokens[:a.max_tokens]

    apass_cache, out = {}, []
    print(f"\n  HOLDER DISCOVERY — {chain['chain_name'] or a.chain} "
          f"(chain {chain['chain_id']})")
    print(f"  blocks {frm:,} … {head:,} ({a.window:,} deep) · {len(tokens)} A-Tokens")
    print("  " + "-" * 66)

    for i, t in enumerate(tokens, 1):
        addrs, gaps = discover(rpc, t["address"], frm, head, a.chunk)
        funded, credentialed = [], []
        for addr in list(addrs)[:a.max_candidates]:
            bal = balance_of(rpc, t["address"], addr)
            if not bal:
                continue
            funded.append({"address": addr, "balance": str(bal)})
            if addr not in apass_cache:
                ok, payload, _ = cv.call("query_apass",
                                         {"address": addr, "chain": a.chain})
                d = (payload or {}).get("data") if ok else None
                apass_cache[addr] = d if (d and d.get("status") is not None) else None
                time.sleep(0.05)          # be a good citizen of someone else's API
            ap = apass_cache[addr]
            if ap:
                credentialed.append({
                    "address": addr, "balance": str(bal),
                    "tier": ap.get("tier"), "subTier": ap.get("subTier"),
                    "group": ap.get("group"), "subGroup": ap.get("subGroup"),
                    "countries": ap.get("countries"),
                    "status": ap.get("status"),
                    "expires": ap.get("expirationTime"),
                    "expired": bool(ap.get("expirationTime")
                                    and ap["expirationTime"] < time.time()),
                    "has_kyc_hash": bool(ap.get("currentKycHash")
                                         and int(ap["currentKycHash"], 16) != 0),
                })
        out.append({
            "chain": a.chain, "token": t["address"], "symbol": t["symbol"],
            "addresses_seen": len(addrs), "funded": funded,
            "credentialed": credentialed,
            "log_gaps": gaps,
            "observable": len(credentialed) >= 2,
            "why_not_observable": (
                None if len(credentialed) >= 2 else
                ("no Transfer log in the scanned window — the holder set is a "
                 "lower bound, not a finding" if not addrs else
                 "no funded holder found" if not funded else
                 "only one credentialed holder found; a transfer needs two")),
        })
        mark = "OK " if len(credentialed) >= 2 else "   "
        print(f"  {mark}{i:>3}/{len(tokens)} {t['symbol'][:16]:<17} "
              f"seen {len(addrs):>3}  funded {len(funded):>2}  "
              f"credentialed {len(credentialed):>2}"
              + (f"  [{len(gaps)} log gap(s)]" if gaps else ""))

    obs = sum(1 for r in out if r["observable"])
    expired = sum(1 for r in out for c in r["credentialed"] if c["expired"])
    nokyc = sum(1 for r in out for c in r["credentialed"] if not c["has_kyc_hash"])
    result = {
        "chain": a.chain, "chain_id": chain["chain_id"], "rpc": chain["rpc"],
        "scanned": {"from_block": frm, "to_block": head, "window": a.window},
        "tokens": out,
        "summary": {
            "tokens": len(out), "observable": obs,
            "distinct_addresses": len(apass_cache),
            "credentialed_addresses": sum(1 for v in apass_cache.values() if v),
            "expired_credentials_on_funded_holders": expired,
            "credentials_without_kyc_hash": nokyc,
        },
        "honesty": {
            "lower_bound": "Holders are discovered from a windowed log scan, so "
                           "the count is a lower bound. A token with no holder "
                           "found is not a token with no holders.",
            "two_endpoints": "Only query_apass and query_chain_config answer to "
                             "hackathon credentials, so credential substance is "
                             "read from those two plus public RPC and nothing is "
                             "inferred from endpoints we cannot call.",
            "gaps_are_recorded": "A log range the node refused is recorded per "
                                 "token rather than folded into 'no holders'.",
        },
    }
    with io.open(a.out, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)

    s = result["summary"]
    print("\n  " + "-" * 66)
    print(f"    {s['observable']:>4} of {s['tokens']} tokens now have two "
          f"credentialed holders — a gate that can be driven")
    print(f"    {s['distinct_addresses']:>4} distinct addresses checked, "
          f"{s['credentialed_addresses']} hold an A-Pass")
    if s["expired_credentials_on_funded_holders"]:
        print(f"    {s['expired_credentials_on_funded_holders']:>4} funded holders "
              f"carry an EXPIRED A-Pass")
    if s["credentials_without_kyc_hash"]:
        print(f"    {s['credentials_without_kyc_hash']:>4} A-Passes carry no KYC hash")
    print(f"\n  wrote {os.path.relpath(a.out, ROOT)}  ({rpc.n} RPC calls)\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
