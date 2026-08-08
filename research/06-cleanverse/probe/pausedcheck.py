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
            except Exception: time.sleep(1)
    return None,{"exc":"fail"}
def pad(a): return a.lower().replace("0x","").rjust(64,"0")
def u(n): return hex(n)[2:].rjust(64,"0")
POL="0x36489be45fa84f70a0c2bdb11d824be608cb12dd"
A="0x121C439ff356e806C3da108eE794c4Dd485984d3"
toks={"TTT":"0x08ffd44645d96161c53ed903cc84c9f0546477e8","WAP77223":"0xb154fF616EC1e31A169fe27650E87F766FdA9F8f",
      "WSEC":"0xaFE6091e88d0b18B5c8a08972bA984d7964395b9","ATT34824":"0xA6C72cEF5A72253603b30392c316DE20B6447CBe",
      "aUSDC-base":"0xaC0893567D43C3E7e6e35a72803df05416C1f20D"}
for l,t in toks.items():
    p,_=rpc("eth_call",[{"to":POL,"data":"0x5b14f183"+pad(t)},"latest"])
    reg,_=rpc("eth_call",[{"to":POL,"data":"0x26aa101f"+pad(t)},"latest"])
    fz,_=rpc("eth_call",[{"to":POL,"data":"0x46de0fb1"+pad(t)+pad(A)},"latest"])
    ct,e=rpc("eth_call",[{"to":POL,"data":"0x6d62a4fe"+pad(t)+pad(A)+pad(A)+u(1)},"latest"])
    print(f"{l:<12} registered={int(reg,16) if reg else '?'} paused={int(p,16) if p else '?'} isFrozen(tok,A)={int(fz,16) if fz else '?'}  canTransfer={ct if ct else e.get('data','')[:14]}")
# aUSDC base with a known holder pair? test A vs zero
print()
for l,t in [("aUSDC-base",toks["aUSDC-base"])]:
    for lbl,f,to in [("A->A",A,A),("0->A","0x0000000000000000000000000000000000000000",A)]:
        r,e=rpc("eth_call",[{"to":POL,"data":"0x6d62a4fe"+pad(t)+pad(f)+pad(to)+u(1)},"latest"])
        print(f"  {l} {lbl} -> {r if r else e.get('data','')[:14]}")
