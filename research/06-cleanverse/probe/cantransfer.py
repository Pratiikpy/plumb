import json,urllib.request,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8',errors='replace')
RPC="https://testnet-rpc.monad.xyz"
def rpc(m,p):
    d=json.dumps({"jsonrpc":"2.0","id":1,"method":m,"params":p}).encode()
    r=urllib.request.Request(RPC,data=d,headers={"Content-Type":"application/json"})
    j=json.load(urllib.request.urlopen(r,timeout=40)); return j.get("result"),j.get("error")
POL="0x36489be45fa84f70a0c2bdb11d824be608cb12dd"
AUSDC="0xaC0893567D43C3E7e6e35a72803df05416C1f20D"
APASS="0xbA82D189540CaC9DC6FF46B6837CaC1BFdEC58B9"
def pad(a): return a.lower().replace("0x","").rjust(64,"0")
def u(n): return hex(n)[2:].rjust(64,"0")
RANDOM_A="0x1111111111111111111111111111111111111111"
RANDOM_B="0x2222222222222222222222222222222222222222"
# canTransfer(token, from, to, amount)
for lbl,args in [
  ("aUSDC random->random 1", [AUSDC,RANDOM_A,RANDOM_B]),
  ("mXAUt0 random->random 1", ["0x9E699BDaF6cEDeB7ca2417574a9F64CDeA4f3D1a",RANDOM_A,RANDOM_B]),
  ("unregistered token", ["0x0000000000000000000000000000000000000123",RANDOM_A,RANDOM_B]),
]:
    data="0x6d62a4fe"+pad(args[0])+pad(args[1])+pad(args[2])+u(1000000)
    r,e=rpc("eth_call",[{"to":POL,"data":data},"latest"])
    print(f"Policy.canTransfer {lbl:<30} -> {r if r else e}")
# also call canTransfer on the token itself
for lbl,tok in [("aUSDC",AUSDC)]:
    data="0x6d62a4fe"+pad(tok)+pad(RANDOM_A)+pad(RANDOM_B)+u(1000000)
    r,e=rpc("eth_call",[{"to":tok,"data":data},"latest"])
    print(f"{lbl}.canTransfer(self,..)  -> {r if r else e}")
# A-Pass supply / holders
print()
for lbl,addr,sig in [("APass.balanceOf(random)",APASS,"0x70a08231"+pad(RANDOM_A))]:
    r,e=rpc("eth_call",[{"to":addr,"data":sig},"latest"]); print(lbl,r if r else e)
# APass Transfer events (mint) count on monad
logs,e=rpc("eth_getLogs",[{"address":APASS,"fromBlock":"0x0","toBlock":"latest",
   "topics":["0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef",
             "0x0000000000000000000000000000000000000000000000000000000000000000"]}])
print("APass mint events on monad:", len(logs) if isinstance(logs,list) else (logs,e))
