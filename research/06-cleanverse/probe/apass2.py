import json,urllib.request,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8',errors='replace')
RPC="https://testnet-rpc.monad.xyz"
def rpc(m,p):
    d=json.dumps({"jsonrpc":"2.0","id":1,"method":m,"params":p}).encode()
    r=urllib.request.Request(RPC,data=d,headers={"Content-Type":"application/json"})
    j=json.load(urllib.request.urlopen(r,timeout=40)); return j.get("result"),j.get("error")
APASS="0xbA82D189540CaC9DC6FF46B6837CaC1BFdEC58B9"; POL="0x36489be45fa84f70a0c2bdb11d824be608cb12dd"
AUSDC="0xaC0893567D43C3E7e6e35a72803df05416C1f20D"
def pad(a): return a.lower().replace("0x","").rjust(64,"0")
def u(n): return hex(n)[2:].rjust(64,"0")
def dstr(h):
    h=h[2:]
    try:
        off=int(h[0:64],16)*2; ln=int(h[off:off+64],16)*2
        return bytes.fromhex(h[off+64:off+64+ln]).decode('utf-8','replace')
    except Exception: return None
H="0x1111111111111111111111111111111111111111"
print("hasAPass(H) via APass:", rpc("eth_call",[{"to":APASS,"data":"0x7a28eae6"+pad(H)},"latest"]))
print("hasAPass(H) via Policy:", rpc("eth_call",[{"to":POL,"data":"0x7a28eae6"+pad(H)},"latest"]))
tid,_=rpc("eth_call",[{"to":APASS,"data":"0xf1537686"+pad(H)},"latest"])
print("getTokenId(H):",tid, int(tid,16) if tid else None)
if tid:
    uri,e=rpc("eth_call",[{"to":APASS,"data":"0xc87b56dd"+tid[2:]},"latest"])
    print("tokenURI:", dstr(uri) if uri else e)
print("Policy.isFrozen(aUSDC,H):", rpc("eth_call",[{"to":POL,"data":"0x46de0fb1"+pad(AUSDC)+pad(H)},"latest"]))
print("Policy.isPaused(aUSDC):", rpc("eth_call",[{"to":POL,"data":"0x5b14f183"+pad(AUSDC)},"latest"]))
print("Policy.apass():", rpc("eth_call",[{"to":POL,"data":"0x8eecfafa"},"latest"]))
print("Policy.FACTORY_ROLE():", rpc("eth_call",[{"to":POL,"data":"0x04a0fb17"},"latest"]))
print("AccessCore.getTotalDeposited(aUSDC):", rpc("eth_call",[{"to":"0x8F118338a1fa41E7Fa86Be19A4e8B99Ed58A6EcC","data":"0x0c9c31bd"+pad(AUSDC)},"latest"]))
print("DG.getAccount(H):", rpc("eth_call",[{"to":"0x8e084646080a35347B2D053Dd72F550f12245c8B","data":"0xfbcbc0f1"+pad(H)},"latest"]))
# mint count, small chunks near recent blocks
head,_=rpc("eth_blockNumber",[]); hb=int(head,16); print("head",hb)
tot=0; ok=0
b=0; step=100000
while b<hb:
    logs,e=rpc("eth_getLogs",[{"address":APASS,"fromBlock":hex(b),"toBlock":hex(min(b+step,hb)),
      "topics":["0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef",
                "0x0000000000000000000000000000000000000000000000000000000000000000"]}])
    if isinstance(logs,list): tot+=len(logs); ok+=1
    b+=step
print(f"APass mints on Monad: {tot} (scanned {ok} windows)")
