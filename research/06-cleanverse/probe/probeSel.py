import json,urllib.request,sys,io,concurrent.futures as cf
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8',errors='replace')
RPC="https://testnet-rpc.monad.xyz"
def rpc(m,p):
    d=json.dumps({"jsonrpc":"2.0","id":1,"method":m,"params":p}).encode()
    r=urllib.request.Request(RPC,data=d,headers={"Content-Type":"application/json"})
    j=json.load(urllib.request.urlopen(r,timeout=40)); return j.get("result"),j.get("error")
sels=json.load(open("selectors.json")); sels.update(json.load(open("policy_sel.json")))
known=set(json.load(open("brutehits.json")))|set(json.load(open("sigs4byte.json")))
H="0x1111111111111111111111111111111111111111"
AUSDC="0xaC0893567D43C3E7e6e35a72803df05416C1f20D"
def pad(a): return a.lower().replace("0x","").rjust(64,"0")
def try_call(to,s,args):
    r,e=rpc("eth_call",[{"to":to,"data":"0x"+s+args},"latest"])
    return r,e
for name,v in sels.items():
    to=v["proxy"]
    unk=[s for s in v["selectors"] if s not in known and s!="ffffffff" and s!="4300081e"]
    print(f"\n===== {name} ({to}) — probing {len(unk)} unknown selectors =====")
    def work(s):
        out=[]
        for lbl,args in [("()",""),("(addr)",pad(H)),("(token)",pad(AUSDC)),("(token,addr)",pad(AUSDC)+pad(H))]:
            r,e=try_call(to,s,args)
            if r and r!="0x": out.append(f"{lbl} -> {r[:90]}")
        return s,out
    with cf.ThreadPoolExecutor(8) as ex:
        for s,out in ex.map(work,unk):
            if out: print(f"  0x{s}: "+" ; ".join(out))
