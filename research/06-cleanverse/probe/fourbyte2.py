import json,urllib.request,sys,io,concurrent.futures as cf
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8',errors='replace')
sels=json.load(open("selectors.json"))
allsel=sorted({s for v in sels.values() for s in v["selectors"]})
UA={"User-Agent":"Mozilla/5.0"}
def look(s):
    try:
        r=urllib.request.Request(f"https://www.4byte.directory/api/v1/signatures/?hex_signature=0x{s}",headers=UA)
        d=json.load(urllib.request.urlopen(r,timeout=25))
        return s,[x["text_signature"] for x in d.get("results",[])]
    except Exception: return s,[]
res={}
with cf.ThreadPoolExecutor(16) as ex:
    for s,n in ex.map(look,allsel):
        if n: res[s]=n
json.dump(res,open("sigs4byte.json","w"),indent=1)
print("resolved",len(res),"of",len(allsel))
