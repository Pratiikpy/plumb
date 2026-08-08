import urllib.request,json,time,sys,io,concurrent.futures as cf
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8',errors='replace')
UA={"Content-Type":"application/json","User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/126.0"}
U="https://uatapi.cleanverse.com/api/skills/query_apass"
B=json.dumps({"chain":"base","address":"0x121C439ff356e806C3da108eE794c4Dd485984d3"}).encode()
def one(i):
    t=time.time()
    try:
        r=urllib.request.Request(U,data=B,headers=UA,method="POST")
        with urllib.request.urlopen(r,timeout=30) as resp:
            return resp.status, json.loads(resp.read())["code"], round(time.time()-t,2)
    except Exception as e: return getattr(e,'code',-1), str(e)[:40], round(time.time()-t,2)
print("100 rapid sequential-ish requests (20 concurrent):")
with cf.ThreadPoolExecutor(20) as ex: res=list(ex.map(one,range(100)))
from collections import Counter
print(" status/code counts:",Counter((a,b) for a,b,_ in res))
lat=[c for _,_,c in res]; print(f" latency min/avg/max: {min(lat)} / {round(sum(lat)/len(lat),2)} / {max(lat)}")
