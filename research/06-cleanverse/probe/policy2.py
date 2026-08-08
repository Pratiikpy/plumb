import json,urllib.request,sys,io,re,concurrent.futures as cf
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8',errors='replace')
RPC="https://testnet-rpc.monad.xyz"
def rpc(m,p):
    d=json.dumps({"jsonrpc":"2.0","id":1,"method":m,"params":p}).encode()
    r=urllib.request.Request(RPC,data=d,headers={"Content-Type":"application/json"})
    j=json.load(urllib.request.urlopen(r,timeout=40)); return j.get("result"),j.get("error")
POL="0x36489be45fa84f70a0c2bdb11d824be608cb12dd"
code,_=rpc("eth_getCode",[POL,"latest"])
print("Policy codesize:",(len(code)-2)//2)
print("Policy code:",code[:200])
impl,_=rpc("eth_getStorageAt",[POL,"0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc","latest"])
print("Policy impl slot:",impl)
target=POL
if impl and int(impl,16)!=0:
    target="0x"+impl[-40:]
    code,_=rpc("eth_getCode",[target,"latest"])
    print("Policy IMPL:",target,"size",(len(code)-2)//2)
sels=sorted(set(re.findall(r'63([0-9a-f]{8})',code)))
print("candidate selectors:",len(sels))
json.dump({"Policy":{"proxy":POL,"impl":target,"selectors":sels}},open("policy_sel.json","w"),indent=1)
UA={"User-Agent":"Mozilla/5.0"}
def look(s):
    try:
        r=urllib.request.Request(f"https://www.4byte.directory/api/v1/signatures/?hex_signature=0x{s}",headers=UA)
        d=json.load(urllib.request.urlopen(r,timeout=25))
        return s,[x["text_signature"] for x in d.get("results",[])]
    except Exception: return s,[]
with cf.ThreadPoolExecutor(16) as ex:
    for s,n in ex.map(look,sels):
        if n: print(f"  0x{s}  {' | '.join(n[:3])}")
        else: print(f"  0x{s}  ???")
