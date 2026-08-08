import json,urllib.request,sys,io,time
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8',errors='replace')
RPCS=["https://testnet-rpc.monad.xyz","https://monad-testnet.drpc.org","https://rpc.ankr.com/monad_testnet"]
def rpc(m,p):
    last=None
    for u in RPCS:
        for _ in range(3):
            try:
                d=json.dumps({"jsonrpc":"2.0","id":1,"method":m,"params":p}).encode()
                r=urllib.request.Request(u,data=d,headers={"Content-Type":"application/json","User-Agent":"Mozilla/5.0"})
                j=json.load(urllib.request.urlopen(r,timeout=45)); return j.get("result"),j.get("error")
            except Exception as e: last=e; time.sleep(1.5)
    return None,{"exc":str(last)}
APASS="0xbA82D189540CaC9DC6FF46B6837CaC1BFdEC58B9"
def pad(a): return a.lower().replace("0x","").rjust(64,"0")
for who in ["0x1111111111111111111111111111111111111111","0x2222222222222222222222222222222222222222",
            "0xdeadbeefdeadbeefdeadbeefdeadbeefdeadbeef"]:
    r,e=rpc("eth_call",[{"to":APASS,"data":"0x6a069f61"+pad(who)},"latest"])
    print(f"\ngetAPassData({who}):")
    if not r: print("   ",e); continue
    h=r[2:]
    for i in range(0,len(h),64):
        w=h[i:i+64]
        try: asc=bytes.fromhex(w).decode('utf-8','ignore').replace('\x00','')
        except: asc=''
        print(f"   [{i//64:>2}] {w}  int={int(w,16)}  ascii={asc!r}")
