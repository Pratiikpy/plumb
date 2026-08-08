import json,urllib.request,sys,io,time
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8',errors='replace')
RPCS=["https://sepolia.base.org","https://base-sepolia-rpc.publicnode.com"]
def rpc(m,p):
    for u in RPCS:
        for _ in range(2):
            try:
                d=json.dumps({"jsonrpc":"2.0","id":1,"method":m,"params":p}).encode()
                r=urllib.request.Request(u,data=d,headers={"Content-Type":"application/json","User-Agent":"Mozilla/5.0"})
                j=json.load(urllib.request.urlopen(r,timeout=45)); return j.get("result"),j.get("error")
            except Exception: time.sleep(0.6)
    return None,{"exc":"fail"}
def pad(a): return a.lower().replace("0x","").rjust(64,"0")
def u(n): return hex(n)[2:].rjust(64,"0")
H="0x1111111111111111111111111111111111111111"   # base: tier 50, subTier 10, grp '', exp 2027
cfg=json.load(io.open("chain_config.json",encoding="utf-8"))
base=[c for c in cfg["data"]["chains"] if c["chain"]=="base"][0]
atoks=[t for t in base["tokens"] if t["token_category"]=="atoken"]
pols={}; rows=[]
for t in atoks[:60]:
    a=t["token_address"]
    p,_=rpc("eth_call",[{"to":a,"data":"0x0505c8c9"},"latest"])       # policy()
    if not p: rows.append((t["symbol"],None,None,None,"no policy()")); continue
    P="0x"+p[-40:]; pols[P]=pols.get(P,0)+1
    r,_=rpc("eth_call",[{"to":P,"data":"0x550363ec"+pad(a)},"latest"]) # getRules
    n=None
    if r:
        h=r[2:]; n=int(h[64:128],16) if len(h)>=128 else 0
    ct,e=rpc("eth_call",[{"to":P,"data":"0x6d62a4fe"+pad(a)+pad(H)+pad(H)+u(1)},"latest"])
    res = "TRUE" if (ct and int(ct,16)==1) else ("FALSE" if ct else (e.get("data","")[:10] or "err"))
    rows.append((t["symbol"],P,n,res,""))
print("distinct policy contracts seen:",{k:v for k,v in pols.items()})
from collections import Counter
c=Counter()
for sym,P,n,res,note in rows:
    if n is None: c[("?",res)]+=1
    else: c[("rules>0" if n else "rules=0", res)]+=1
print("\n(rule-state, canTransfer result) counts, using EACH TOKEN'S OWN policy:")
for k,v in sorted(c.items()): print(f"   {k} -> {v}")
print("\nsample rows:")
for row in rows[:20]: print("   ",row)
