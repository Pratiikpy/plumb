import urllib.request,urllib.error,json,sys,io,secrets,time
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8',errors='replace')
from eth_account import Account
from eth_account.messages import encode_defunct
B="https://test-magiclink.cleanverse.com"
UA={"Content-Type":"application/json","User-Agent":"Mozilla/5.0 Chrome/126.0","Origin":B,"Referer":B+"/"}
COOK={}
def go(p,body=None,extra=None):
    h=dict(UA); h.update(extra or {})
    if COOK: h["Cookie"]="; ".join(f"{k}={v}" for k,v in COOK.items())
    data=json.dumps(body).encode() if body is not None else None
    try:
        r=urllib.request.Request(B+p,data=data,headers=h,method="POST" if data is not None else "GET")
        with urllib.request.urlopen(r,timeout=45) as resp:
            for sc in resp.headers.get_all("Set-Cookie") or []:
                kv=sc.split(";")[0].split("=",1)
                if len(kv)==2: COOK[kv[0]]=kv[1]
            return resp.status,json.loads(resp.read()),dict(resp.headers)
    except urllib.error.HTTPError as e:
        for sc in e.headers.get_all("Set-Cookie") or []:
            kv=sc.split(";")[0].split("=",1)
            if len(kv)==2: COOK[kv[0]]=kv[1]
        try: return e.code,json.loads(e.read()),dict(e.headers)
        except Exception: return e.code,None,dict(e.headers)
    except Exception as e: return -1,str(e)[:150],{}
acct=Account.create(secrets.token_bytes(32))
A=acct.address
print("THROWAWAY WALLET:",A)
st,n,_=go("/api/auth/nonce?walletAddress="+A); print("1) nonce",st)
H={"x-cv-nonce":n["data"]["nonce"],"x-cv-token":n["data"]["token"]}
st,c,_=go("/api/auth/challenge",{"walletAddress":A,"chain":"base"},extra=H)
print("2) challenge",st)
d=c["data"]; print("   data keys:",list(d.keys()))
msg=d.get("message")
print("   --- SIWE MESSAGE ---"); print(msg); print("   --------------------")
sig=Account.sign_message(encode_defunct(text=msg),private_key=acct.key).signature.hex()
if not sig.startswith("0x"): sig="0x"+sig
st,n2,_=go("/api/auth/nonce?walletAddress="+A)
H2={"x-cv-nonce":n2["data"]["nonce"],"x-cv-token":n2["data"]["token"]}
SN=d.get("nonce")
print("   challenge nonce:",SN)
for vb in [{"walletAddress":A,"chain":"base","message":msg,"signature":sig,"nonce":SN},
           {"walletAddress":A,"message":msg,"signature":sig,"nonce":SN}]:
    st,v,hdrs=go("/api/auth/verify",vb,extra=H2)
    print("3) verify",st,json.dumps(v)[:300])
    if st==200: break
    st,n2,_=go("/api/auth/nonce?walletAddress="+A)
    H2={"x-cv-nonce":n2["data"]["nonce"],"x-cv-token":n2["data"]["token"]}
sess=hdrs.get("x-cleanverse-sdk-app-session")
print("   session:",str(sess)[:70],"cookies:",list(COOK))
st,r,_=go("/api/apass/evm/register",{"chain":"base","address":A},
          extra={"x-cleanverse-sdk-app-session":sess} if sess else None)
print("\n4) apass/evm/register ->",st,json.dumps(r)[:700])
time.sleep(3)
# verify via public Skills API
UA2={"Content-Type":"application/json","User-Agent":"Mozilla/5.0 Chrome/126.0"}
def skills(ep,b):
    rq=urllib.request.Request("https://uatapi.cleanverse.com/api/skills/"+ep,data=json.dumps(b).encode(),headers=UA2)
    try:
        with urllib.request.urlopen(rq,timeout=30) as x: return json.loads(x.read())
    except Exception as e: return str(e)
print("\n5) VERIFY via public Skills API:")
print("   base  :",json.dumps(skills("query_apass",{"chain":"base","address":A})))
print("   monad :",json.dumps(skills("query_apass",{"chain":"monad","address":A})))
print("   register_data base/usdc:",json.dumps(skills("register_data",{"chain":"base","symbol":"usdc","address":A})))
print("   query_user base/usdc   :",json.dumps(skills("query_user",{"chain":"base","symbol":"usdc","address":A})))
