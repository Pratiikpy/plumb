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
    return None,{"exc":str(last)[:70]}
def pad(a): return a.lower().replace("0x","").rjust(64,"0")
def u(n): return hex(n)[2:].rjust(64,"0")
AUSDC_B="0xaC0893567D43C3E7e6e35a72803df05416C1f20D"
pol,_=rpc("eth_call",[{"to":AUSDC_B,"data":"0x0505c8c9"},"latest"]); POL="0x"+pol[-40:]
print("Base Policy:",POL)
A="0x121C439ff356e806C3da108eE794c4Dd485984d3"   # Skills API says tier "5", subTier 0, group "", subGroup ""
d,_=rpc("eth_call",[{"to":"0xbA82D189540CaC9DC6FF46B6837CaC1BFdEC58B9","data":"0x6a069f61"+pad(A)},"latest"])
if d:
    h=d[2:]; w=[h[i:i+64] for i in range(0,len(h),64)]
    print(f"on-chain A-Pass({A}): status={int(w[0],16)} tier={int(w[1],16)} subTier={int(w[2],16)} "
          f"group={bytes.fromhex(w[3][:4]).decode('latin1')!r} subGroup={bytes.fromhex(w[4][:4]).decode('latin1')!r} exp={int(w[5],16)}")
toks={"TTT (min_tier 0)":"0x08ffd44645d96161c53ed903cc84c9f0546477e8",
      "WAP77223 (min_tier 5)":"0xb154fF616EC1e31A169fe27650E87F766FdA9F8f",
      "WSEC (min_tier 10)":"0xaFE6091e88d0b18B5c8a08972bA984d7964395b9",
      "ATT34824 (min_tier 30)":"0xA6C72cEF5A72253603b30392c316DE20B6447CBe",
      "ATTT (rules minTier 0 AND 5)":"0x559e696bbd69a305aa44cea5220d91d82313de20",
      "NTK (group AB / subGroup XY, tier 0)":"0xd651dbFbB5A06447154194307FF0777bB9dE0C82"}
print("\ncanTransfer(token, A, A, 1):")
for lbl,t in toks.items():
    r,e=rpc("eth_call",[{"to":POL,"data":"0x6d62a4fe"+pad(t)+pad(A)+pad(A)+u(1)},"latest"])
    v = ("TRUE " if r and int(r,16)==1 else ("FALSE" if r else "REVERT"))
    extra = "" if r else f"  {e.get('data','')}"
    print(f"  {lbl:<40} -> {v}{extra}")
