import json,urllib.request,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8',errors='replace')
RPC="https://testnet-rpc.monad.xyz"
def rpc(m,p):
    d=json.dumps({"jsonrpc":"2.0","id":1,"method":m,"params":p}).encode()
    r=urllib.request.Request(RPC,data=d,headers={"Content-Type":"application/json"})
    j=json.load(urllib.request.urlopen(r,timeout=40)); return j.get("result"),j.get("error")
APASS="0xbA82D189540CaC9DC6FF46B6837CaC1BFdEC58B9"
POL="0x36489be45fa84f70a0c2bdb11d824be608cb12dd"
AUSDC="0xaC0893567D43C3E7e6e35a72803df05416C1f20D"
def pad(a): return a.lower().replace("0x","").rjust(64,"0")
def u(n): return hex(n)[2:].rjust(64,"0")
tests=["0x1111111111111111111111111111111111111111","0x2222222222222222222222222222222222222222",
 "0x0000000000000000000000000000000000000000","0xdeadbeefdeadbeefdeadbeefdeadbeefdeadbeef",
 "0x121C439ff356e806C3da108eE794c4Dd485984d3","0x050f11c22e323da6c06d832f5fade11f5813a59f"]
print("APass.balanceOf:")
for t in tests:
    r,e=rpc("eth_call",[{"to":APASS,"data":"0x70a08231"+pad(t)},"latest"])
    print(f"  {t} -> {r if r else e}")
print("\nAPass.ownerOf(tokenId):")
for i in [0,1,2,3,100]:
    r,e=rpc("eth_call",[{"to":APASS,"data":"0x6352211e"+u(i)},"latest"])
    print(f"  tokenId {i} -> {r if r else (e.get('message'),e.get('data'))}")
print("\nPolicy.canTransfer(aUSDC, from, to, amt) for pairs:")
for f in tests[:4]:
    r,e=rpc("eth_call",[{"to":POL,"data":"0x6d62a4fe"+pad(AUSDC)+pad(f)+pad(tests[1])+u(10**12)},"latest"])
    print(f"  from={f} -> {r if r else e}")
print("\nA-Pass total mint events (chunked):")
tot=0; start=0
head,_=rpc("eth_blockNumber",[])
hb=int(head,16); print("  head block",hb)
step=500000
b=0
while b<hb:
    lo=hex(b); hi=hex(min(b+step,hb))
    logs,e=rpc("eth_getLogs",[{"address":APASS,"fromBlock":lo,"toBlock":hi,
        "topics":["0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef",
                  "0x0000000000000000000000000000000000000000000000000000000000000000"]}])
    if isinstance(logs,list): tot+=len(logs)
    else: print("   err at",lo,e)
    b+=step
print("  APass mints on Monad testnet:",tot)
