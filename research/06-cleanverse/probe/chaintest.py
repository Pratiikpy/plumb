import urllib.request,urllib.error,json,sys,io,secrets,time
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8',errors='replace')
from eth_account import Account
B="https://test-magiclink.cleanverse.com"
UA={"Content-Type":"application/json","User-Agent":"Mozilla/5.0 Chrome/126.0","Origin":B,"Referer":B+"/"}
def go(p,body=None,extra=None):
    h=dict(UA); h.update(extra or {})
    data=json.dumps(body).encode() if body is not None else None
    try:
        r=urllib.request.Request(B+p,data=data,headers=h,method="POST" if data is not None else "GET")
        with urllib.request.urlopen(r,timeout=40) as resp: return resp.status,json.loads(resp.read()),dict(resp.headers)
    except urllib.error.HTTPError as e:
        try: return e.code,json.loads(e.read()),dict(e.headers)
        except Exception: return e.code,None,{}
    except Exception as e: return -1,str(e)[:120],{}
acct=Account.create(secrets.token_bytes(32))
print("wallet",acct.address)
for ch in ["base","ethereum","polygon","bsc","monad","hashkey","platon","solana","arbitrum","avalanche"]:
    st,n,_=go("/api/auth/nonce?walletAddress="+acct.address)
    if st!=200: print(ch,"nonce fail",st,n); continue
    H={"x-cv-nonce":n["data"]["nonce"],"x-cv-token":n["data"]["token"]}
    st,c,_=go("/api/auth/challenge",{"walletAddress":acct.address,"chain":ch},extra=H)
    msg=""
    if st==200:
        d=c.get("data") or {}
        msg=str(d.get("message") or d)[:100].replace("\n"," | ")
    print(f"  {ch:<10} -> {st}  {msg if st==200 else json.dumps(c)[:130]}")
    time.sleep(0.3)
