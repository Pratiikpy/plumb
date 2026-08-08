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
APASS="0xbA82D189540CaC9DC6FF46B6837CaC1BFdEC58B9"; POL="0x36489be45fa84f70a0c2bdb11d824be608cb12dd"
cands=["0x1111111111111111111111111111111111111111","0x2222222222222222222222222222222222222222",
       "0x121C439ff356e806C3da108eE794c4Dd485984d3","0x888895E314BF33CEeBCF5320279061aed3a5E2bd",
       "0x543b96420d072BF587B63C41C0B0922762E986Ce","0x5702b24116718DCF49314231222A33403e88Aff8",
       "0x83C130ed9fb92830F09ea2b30E49009EF03065Bb"]
holders=[]
print("=== A-Pass records on BASE sepolia ===")
for a in cands:
    d,e=rpc("eth_call",[{"to":APASS,"data":"0x6a069f61"+pad(a)},"latest"])
    if not d: print(f"  {a} -> no A-Pass"); continue
    h=d[2:]; w=[h[i:i+64] for i in range(0,len(h),64)]
    rec=dict(status=int(w[0],16),tier=int(w[1],16),subTier=int(w[2],16),
             group=bytes.fromhex(w[3][:4]).decode('latin1').replace('\x00',''),
             subGroup=bytes.fromhex(w[4][:4]).decode('latin1').replace('\x00',''),
             exp=int(w[5],16))
    holders.append((a,rec)); print(f"  {a} -> {rec}")
toks={"TTT rules=[{'','',0,0}]":"0x08ffd44645d96161c53ed903cc84c9f0546477e8",
      "WAP77223 rules=[{'','',5,0}]":"0xb154fF616EC1e31A169fe27650E87F766FdA9F8f",
      "ATT34824 rules=[{'','',30,0}]":"0xA6C72cEF5A72253603b30392c316DE20B6447CBe",
      "NTK rules=[{'AB','XY',0,0}]":"0xd651dbFbB5A06447154194307FF0777bB9dE0C82",
      "aUSDC rules=[]":"0xaC0893567D43C3E7e6e35a72803df05416C1f20D"}
print("\n=== canTransfer(token, holder, holder, 1) ===")
for a,rec in holders:
    print(f"\n holder {a}  tier={rec['tier']} subTier={rec['subTier']} grp={rec['group']!r} sub={rec['subGroup']!r} exp={rec['exp']}")
    for l,t in toks.items():
        r,e=rpc("eth_call",[{"to":POL,"data":"0x6d62a4fe"+pad(t)+pad(a)+pad(a)+u(1)},"latest"])
        v="TRUE" if r and int(r,16)==1 else ("FALSE" if r else "ComplianceFailed" if e.get('data','').startswith('0x8a4e1859') else e.get('data','')[:12])
        print(f"    {l:<32} -> {v}")
