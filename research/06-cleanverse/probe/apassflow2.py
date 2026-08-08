import urllib.request,urllib.error,json,sys,io,secrets
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8',errors='replace')
from eth_account import Account
from eth_account.messages import encode_defunct
B="https://test-magiclink.cleanverse.com"
UA={"Content-Type":"application/json","User-Agent":"Mozilla/5.0 Chrome/126.0","Origin":B,"Referer":B+"/"}
COOK={}
def go(p,body=None,method=None,extra=None):
    h=dict(UA); h.update(extra or {})
    if COOK: h["Cookie"]="; ".join(f"{k}={v}" for k,v in COOK.items())
    data=json.dumps(body).encode() if body is not None else None
    m=method or ("POST" if data is not None else "GET")
    try:
        r=urllib.request.Request(B+p,data=data,headers=h,method=m)
        with urllib.request.urlopen(r,timeout=40) as resp:
            for sc in resp.headers.get_all("Set-Cookie") or []:
                kv=sc.split(";")[0].split("=",1)
                if len(kv)==2: COOK[kv[0]]=kv[1]
            return resp.status, json.loads(resp.read()), dict(resp.headers)
    except urllib.error.HTTPError as e:
        for sc in e.headers.get_all("Set-Cookie") or []:
            kv=sc.split(";")[0].split("=",1)
            if len(kv)==2: COOK[kv[0]]=kv[1]
        try: return e.code, json.loads(e.read()), dict(e.headers)
        except Exception: return e.code, None, {}
    except Exception as e: return -1, str(e)[:150], {}

acct=Account.create(secrets.token_bytes(32))
print("Fresh throwaway wallet:", acct.address)
st,n,_=go("/api/auth/nonce?walletAddress="+acct.address)
print("1) nonce:",st, json.dumps(n)[:160])
nonce=n["data"]["nonce"]; tok=n["data"]["token"]
H={"x-cv-nonce":nonce,"x-cv-token":tok}
for body in [{"walletAddress":acct.address,"chain":"monad"},{"walletAddress":acct.address},
             {"walletAddress":acct.address,"chainId":10143}]:
    st,c,_=go("/api/auth/challenge",body,extra=H)
    print("2) challenge",json.dumps(body),"->",st,json.dumps(c)[:500])
    if st==200: break
if st==200:
    msg=(c.get("data") or {}).get("message") or (c.get("data") or {}).get("siweMessage") or json.dumps(c)
    print("\n   MESSAGE TO SIGN:\n"+("-"*60)+"\n"+str(msg)[:900]+"\n"+("-"*60))
    sig=Account.sign_message(encode_defunct(text=msg),private_key=acct.key).signature.hex()
    if not sig.startswith("0x"): sig="0x"+sig
    st2,n2,_=go("/api/auth/nonce?walletAddress="+acct.address)
    H2={"x-cv-nonce":n2["data"]["nonce"],"x-cv-token":n2["data"]["token"]}
    for vb in [{"walletAddress":acct.address,"message":msg,"signature":sig,"chain":"monad"},
               {"walletAddress":acct.address,"signature":sig,"message":msg}]:
        st3,v,hdrs=go("/api/auth/verify",vb,extra=H2)
        print("\n3) verify ->",st3,json.dumps(v)[:400])
        if st3==200:
            sess=hdrs.get("x-cleanverse-sdk-app-session")
            print("   session hdr:",str(sess)[:60])
            for reg in [{"chain":"monad","address":acct.address}]:
                st4,r4,_=go("/api/apass/evm/register",reg,extra={"x-cleanverse-sdk-app-session":sess} if sess else None)
                print("\n4) apass/evm/register ->",st4,json.dumps(r4)[:600])
            break
