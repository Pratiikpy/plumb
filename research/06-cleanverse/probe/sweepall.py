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
            except Exception: time.sleep(0.8)
    return None,{"exc":"fail"}
def pad(a): return a.lower().replace("0x","").rjust(64,"0")
def u(n): return hex(n)[2:].rjust(64,"0")
POL="0x36489be45fa84f70a0c2bdb11d824be608cb12dd"
H="0x1111111111111111111111111111111111111111"  # tier 50 subTier 10 grp '' exp 2027
cfg=json.load(io.open("chain_config.json",encoding="utf-8"))
base=[c for c in cfg["data"]["chains"] if c["chain"]=="base"][0]
atoks=[t for t in base["tokens"] if t["token_category"]=="atoken"]
norule_pass=norule_fail=rule_pass=rule_fail=0
examples=[]
for t in atoks:
    a=t["token_address"]
    r,_=rpc("eth_call",[{"to":POL,"data":"0x550363ec"+pad(a)},"latest"])
    if not r: continue
    h=r[2:]; n=int(h[64:128],16) if len(h)>=128 else 0
    ct,e=rpc("eth_call",[{"to":POL,"data":"0x6d62a4fe"+pad(a)+pad(H)+pad(H)+u(1)},"latest"])
    ok = bool(ct) and int(ct,16)==1
    if n==0:
        if ok: norule_pass+=1
        else: norule_fail+=1; examples.append(("NORULE-FAIL",t["symbol"],e.get("data","")[:10]))
    else:
        if ok: rule_pass+=1; examples.append(("RULE-PASS",t["symbol"],""))
        else: rule_fail+=1
print(f"Base Sepolia, holder {H} (tier 50, subTier 10, group '', exp 2027):")
print(f"  A-Tokens with ZERO rules : PASS={norule_pass}  FAIL={norule_fail}")
print(f"  A-Tokens WITH rules      : PASS={rule_pass}  FAIL={rule_fail}")
print("  anomalies:",examples[:12])
