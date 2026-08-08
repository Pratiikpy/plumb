import urllib.request,urllib.error,json,sys,io,secrets
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8',errors='replace')
from eth_account import Account
from eth_account.messages import encode_defunct
B="https://test-magiclink.cleanverse.com"
UA={"Content-Type":"application/json","User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/126.0","Origin":B,"Referer":B+"/"}
def go(p,body=None,method=None,extra=None):
    h=dict(UA); h.update(extra or {})
    data=json.dumps(body).encode() if body is not None else None
    m=method or ("POST" if data is not None else "GET")
    try:
        r=urllib.request.Request(B+p,data=data,headers=h,method=m)
        with urllib.request.urlopen(r,timeout=40) as resp: return resp.status, json.loads(resp.read())
    except urllib.error.HTTPError as e:
        try: return e.code, json.loads(e.read())
        except Exception: return e.code, None
    except Exception as e: return -1, str(e)[:150]

acct=Account.create(secrets.token_bytes(32))
print("Fresh wallet:", acct.address)
print("PrivKey (throwaway):", acct.key.hex())

st,n=go("/api/auth/nonce")
print("\n1) nonce:",st,json.dumps(n)[:200])
tok=n["data"]["token"]; nonce=n["data"]["nonce"]

for hdr in [{"x-ui-token":tok},{"Authorization":"Bearer "+tok},{"x-nonce-token":tok}]:
    st,c=go("/api/auth/challenge",{"address":acct.address,"chain":"monad","nonce":nonce,"token":tok},extra=hdr)
    print(f"\n2) challenge hdr={list(hdr)[0]}:",st,json.dumps(c)[:400])
    if st==200: break
# try body-only
if st!=200:
    st,c=go("/api/auth/challenge",{"address":acct.address,"chain":"monad","nonce":nonce,"token":tok})
    print("\n2b) challenge body-only:",st,json.dumps(c)[:400])
