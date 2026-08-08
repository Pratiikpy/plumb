import json,urllib.request,urllib.parse,sys,io,time
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8',errors='replace')
sels=json.load(open("selectors.json"))
allsel=sorted({s for v in sels.values() for s in v["selectors"]})
print("total unique candidate selectors:",len(allsel))
res={}
UA={"User-Agent":"Mozilla/5.0"}
for i in range(0,len(allsel),50):
    chunk=allsel[i:i+50]
    q="&".join("function=0x"+s for s in chunk)
    url=f"https://api.openchain.xyz/signature-database/v1/lookup?{q}&filter=true"
    try:
        r=urllib.request.Request(url,headers=UA)
        d=json.load(urllib.request.urlopen(r,timeout=60))
        for k,v in (d.get("result",{}).get("function") or {}).items():
            if v: res[k[2:]]=[x["name"] for x in v]
    except Exception as e:
        print("ERR",e)
    time.sleep(0.4)
json.dump(res,open("sigs.json","w"),indent=1)
for name,v in sels.items():
    print(f"\n================ {name}  (impl {v['impl']}) ================")
    known=[]; unknown=[]
    for s in v["selectors"]:
        if s in res: known.append((s,res[s]))
        else: unknown.append(s)
    for s,n in known: print(f"  0x{s}  {' | '.join(n)}")
    print(f"  -- unresolved ({len(unknown)}): {' '.join('0x'+u for u in unknown)}")
