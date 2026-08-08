import json,urllib.request,sys,io,time
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8',errors='replace')
sels=json.load(open("selectors.json"))
allsel=sorted({s for v in sels.values() for s in v["selectors"]})
res={}
UA={"User-Agent":"Mozilla/5.0"}
for s in allsel:
    url=f"https://www.4byte.directory/api/v1/signatures/?hex_signature=0x{s}"
    try:
        r=urllib.request.Request(url,headers=UA)
        d=json.load(urllib.request.urlopen(r,timeout=30))
        names=[x["text_signature"] for x in d.get("results",[])]
        if names: res[s]=names
    except Exception as e:
        pass
    time.sleep(0.05)
json.dump(res,open("sigs4byte.json","w"),indent=1)
print("resolved",len(res),"of",len(allsel))
for name,v in sels.items():
    print(f"\n=== {name} ===")
    for s in v["selectors"]:
        if s in res: print(f"  0x{s}  {' | '.join(res[s][:3])}")
