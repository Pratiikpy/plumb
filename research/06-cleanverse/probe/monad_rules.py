import json,urllib.request,sys,io,time
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8',errors='replace')
RPCS=["https://testnet-rpc.monad.xyz","https://monad-testnet.drpc.org"]
def rpc(m,p):
    last=None
    for u in RPCS:
        for _ in range(2):
            try:
                d=json.dumps({"jsonrpc":"2.0","id":1,"method":m,"params":p}).encode()
                r=urllib.request.Request(u,data=d,headers={"Content-Type":"application/json","User-Agent":"Mozilla/5.0"})
                j=json.load(urllib.request.urlopen(r,timeout=45)); return j.get("result"),j.get("error")
            except Exception as e: last=e; time.sleep(1)
    return None,{"exc":str(last)[:80]}
def pad(a): return a.lower().replace("0x","").rjust(64,"0")
POL="0x36489be45fa84f70a0c2bdb11d824be608cb12dd"
cfg=json.load(io.open("chain_config.json",encoding="utf-8"))
mon=[c for c in cfg["data"]["chains"] if c["chain"]=="monad"][0]
atoks=[t for t in mon["tokens"] if t["token_category"]=="atoken"]
print("monad atokens:",len(atoks))
withrules=0; err=0
for t in atoks:
    r,e=rpc("eth_call",[{"to":POL,"data":"0x550363ec"+pad(t["token_address"])},"latest"])
    if not r: print(f"  {t['symbol']:<14} ERR {e}"); err+=1; continue
    h=r[2:]; n=int(h[64:128],16) if len(h)>=128 else 0
    if n:
        withrules+=1
        rl=[]
        for i in range(n):
            b=128+i*256; w=[h[b+j*64:b+(j+1)*64] for j in range(4)]
            rl.append((bytes.fromhex(w[0][:4]).decode('latin1').replace('\x00',''),
                       bytes.fromhex(w[1][:4]).decode('latin1').replace('\x00',''),int(w[2],16),int(w[3],16)))
        print(f"  {t['symbol']:<14} {t['token_address']} RULES={rl}")
    else:
        print(f"  {t['symbol']:<14} {t['token_address']} rules=0")
print(f"\n=> monad: {withrules}/{len(atoks)} A-Tokens have >=1 on-chain rule ({err} errors)")
