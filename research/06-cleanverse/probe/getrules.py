import json,urllib.request,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8',errors='replace')
RPC="https://testnet-rpc.monad.xyz"
def rpc(m,p):
    d=json.dumps({"jsonrpc":"2.0","id":1,"method":m,"params":p}).encode()
    r=urllib.request.Request(RPC,data=d,headers={"Content-Type":"application/json"})
    j=json.load(urllib.request.urlopen(r,timeout=40)); return j.get("result"),j.get("error")
POL="0x36489be45fa84f70a0c2bdb11d824be608cb12dd"
def pad(a): return a.lower().replace("0x","").rjust(64,"0")
toks={
 "aUSDC":"0xaC0893567D43C3E7e6e35a72803df05416C1f20D",
 "mXAUt0":"0x9E699BDaF6cEDeB7ca2417574a9F64CDeA4f3D1a",
 "MUBOND":"0xf0973BA19952236feAfbDc5291fE08f751354254",
 "LGCPROP1":"0x42FB845De7BBED181819Af1747BB36f5850Cfcb3",
 "mCETES":"0x267c086E387a0fC9835A6A372F27795fF3aF5b83",
 "ASSAYUSD":"0x9262C5fDA15665d02DaC9D8b6DF02903Be77375F",
 "CWRS01":"0x56bc7D32d09E52E8091edE433DbAAb554401AcE6",
 "TLNB":"0xbAE642890988C3EF56e77Fb041aFD847A6131d64",
}
for n,a in toks.items():
    reg,_=rpc("eth_call",[{"to":POL,"data":"0x26aa101f"+pad(a)},"latest"])
    r,e=rpc("eth_call",[{"to":POL,"data":"0x550363ec"+pad(a)},"latest"])
    print(f"\n### {n} {a}  registered={reg}")
    if e: print("   ERR",e); continue
    h=r[2:]
    print("   raw len",len(h)//64,"words")
    for i in range(0,len(h),64):
        w=h[i:i+64]
        print(f"     [{i//64:>2}] {w}   int={int(w,16)}")
