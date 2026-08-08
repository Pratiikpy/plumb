import urllib.request,urllib.error,json,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8',errors='replace')
B="https://test-magiclink.cleanverse.com"
UA={"Content-Type":"application/json","User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/126.0"}
def go(p,body=None,method=None):
    data=json.dumps(body).encode() if body is not None else None
    m=method or ("POST" if data is not None else "GET")
    try:
        r=urllib.request.Request(B+p,data=data,headers=UA,method=m)
        with urllib.request.urlopen(r,timeout=30) as resp: return resp.status, resp.read()[:400].decode('utf-8','replace')
    except urllib.error.HTTPError as e: return e.code, e.read()[:400].decode('utf-8','replace')
    except Exception as e: return -1, str(e)[:120]
tests=[("/api/v1/chain/chain-config",None,"GET"),
 ("/api/auth/nonce",{"address":"0x121C439ff356e806C3da108eE794c4Dd485984d3"},None),
 ("/api/auth/nonce",None,"GET"),
 ("/api/auth/challenge",{"address":"0x121C439ff356e806C3da108eE794c4Dd485984d3","chain":"monad"},None),
 ("/api/auth/verify",{},None),
 ("/api/apass/evm/register",{},None),
 ("/api/apass/evm/register",{"address":"0x121C439ff356e806C3da108eE794c4Dd485984d3","chain":"monad"},None),
 ("/api/apass/solana/prepare",{},None),
 ("/api/auth/wallet/link/v2",{},None),
 ("/api/sdk/workflows/bootstrap",{},None),
]
for p,b,m in tests:
    st,txt=go(p,b,m)
    print(f"\n{(m or ('POST' if b is not None else 'GET')):<5} {p}")
    print(f"   body={json.dumps(b) if b is not None else '-'}")
    print(f"   {st}  {txt[:320]}")
