import json,urllib.request,sys,io,time
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8',errors='replace')
RPCS=["https://sepolia.base.org","https://base-sepolia-rpc.publicnode.com"]
def rpc(m,p):
    last=None
    for u in RPCS:
        for _ in range(2):
            try:
                d=json.dumps({"jsonrpc":"2.0","id":1,"method":m,"params":p}).encode()
                r=urllib.request.Request(u,data=d,headers={"Content-Type":"application/json","User-Agent":"Mozilla/5.0"})
                j=json.load(urllib.request.urlopen(r,timeout=45)); return j.get("result"),j.get("error")
            except Exception as e: last=e; time.sleep(1)
    return None,{"exc":str(last)[:90]}
def pad(a): return a.lower().replace("0x","").rjust(64,"0")
cfg=json.load(io.open("chain_config.json",encoding="utf-8"))
base=[c for c in cfg["data"]["chains"] if c["chain"]=="base"][0]
atoks=[t for t in base["tokens"] if t["token_category"]=="atoken"]
print("base atokens:",len(atoks))
AUSDC_B="0xaC0893567D43C3E7e6e35a72803df05416C1f20D"
pol,e=rpc("eth_call",[{"to":AUSDC_B,"data":"0x0505c8c9"},"latest"])
print("base aUSDC.policy():",pol,e)
POL="0x"+pol[-40:] if pol else None
def rules(tok):
    r,e=rpc("eth_call",[{"to":POL,"data":"0x550363ec"+pad(tok)},"latest"])
    if not r: return None,e
    h=r[2:]; n=int(h[64:128],16) if len(h)>=128 else 0
    out=[]
    for i in range(n):
        b=128+i*256
        w=[h[b+j*64:b+(j+1)*64] for j in range(4)]
        out.append({"allowed_group":bytes.fromhex(w[0][:4]).decode('latin1').replace('\x00',''),
                    "allowed_sub_group":bytes.fromhex(w[1][:4]).decode('latin1').replace('\x00',''),
                    "min_tier":int(w[2],16),"min_sub_tier":int(w[3],16)})
    return out,None
nonempty=0
for t in atoks[:45]:
    rl,e=rules(t["token_address"])
    if rl is None: print(f"  {t['symbol']:<16} ERR {e}"); continue
    if rl:
        nonempty+=1
        print(f"  {t['symbol']:<16} {t['token_address']}  RULES={rl}")
print(f"\n=> {nonempty} of {min(45,len(atoks))} base A-Tokens sampled have >=1 on-chain rule")
