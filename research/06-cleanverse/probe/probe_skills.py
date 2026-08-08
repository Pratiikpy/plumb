import json, urllib.request, urllib.error, io, sys

BASE_UAT = "https://uatapi.cleanverse.com/api/skills"
BASE_PROD = "https://api.cleanverse.com/api/skills"

def call(base, path, body=None, method=None, headers=None, raw=None):
    url = f"{base}/{path}"
    data = None
    hdrs = {"Content-Type": "application/json", "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36", "Accept": "*/*"}
    if headers:
        hdrs.update(headers)
    if raw is not None:
        data = raw.encode() if isinstance(raw, str) else raw
    elif body is not None:
        data = json.dumps(body).encode()
    m = method or ("POST" if data is not None else "GET")
    req = urllib.request.Request(url, data=data, headers=hdrs, method=m)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            txt = r.read().decode("utf-8", "replace")
            return r.status, txt
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")
    except Exception as e:
        return -1, f"EXC {type(e).__name__}: {e}"

def show(label, base, path, body=None, method=None, headers=None, raw=None, trunc=1400):
    st, txt = call(base, path, body, method, headers, raw)
    if len(txt) > trunc:
        txt = txt[:trunc] + f"...<TRUNCATED total {len(txt)}>"
    print(f"\n### {label}")
    print(f"  {method or ('POST' if (body is not None or raw is not None) else 'GET')} {base}/{path}")
    if body is not None:
        print(f"  body: {json.dumps(body)}")
    if raw is not None:
        print(f"  raw: {raw!r}")
    print(f"  HTTP {st}")
    print(f"  -> {txt}")

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

ADDR = "0x121C439ff356e806C3da108eE794c4Dd485984d3"   # doc example, has A-Pass tier 4
ADDR2 = "0x543b96420d072BF587B63C41C0B0922762E986Ce"  # doc example registered on base
EMPTY = "0x0000000000000000000000000000000000000001"

B = BASE_UAT
# --- happy paths ---
show("query_apass doc example (base)", B, "query_apass", {"chain":"base","address":ADDR})
show("query_apass monad same addr", B, "query_apass", {"chain":"monad","address":ADDR})
show("query_apass unknown addr", B, "query_apass", {"chain":"base","address":EMPTY})
show("query_apass with symbol", B, "query_apass", {"chain":"base","address":ADDR,"symbol":"usdc"})
show("query_apass uppercase addr", B, "query_apass", {"chain":"base","address":ADDR.upper()})
show("query_apass uppercase chain", B, "query_apass", {"chain":"BASE","address":ADDR})
show("query_apass missing address", B, "query_apass", {"chain":"base"})
show("query_apass missing chain", B, "query_apass", {"address":ADDR})
show("query_apass empty body", B, "query_apass", {})
show("query_apass bogus chain", B, "query_apass", {"chain":"nonexistentchain","address":ADDR})
show("query_apass malformed addr", B, "query_apass", {"chain":"base","address":"notanaddress"})
show("query_apass GET", B, "query_apass", method="GET")
show("query_apass raw not json", B, "query_apass", raw="notjson")
show("query_apass extra fields", B, "query_apass", {"chain":"base","address":ADDR,"orgId":"123","foo":"bar"})
