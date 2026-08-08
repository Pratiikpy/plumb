import json,urllib.request,sys,io,time
from Crypto.Hash import keccak
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8',errors='replace')
def sel(s):
    k=keccak.new(digest_bits=256);k.update(s.encode());return k.hexdigest()[:8]
for c in ["APassNotFound(address)","NoAPassFound(address)","APassNotExist(address)","APassDoesNotExist(address)",
"NotFound(address)","APassNotIssued(address)","InvalidAPass(address)","APassNotRegistered(address)",
"Soulbound()","NonTransferable()","TransferNotAllowed()","SoulboundToken()","TransferDisabled()"]:
    s=sel(c)
    if s in ("fb524a44","a6725971","259ba1ad","6a069f61"): print("MATCH 0x"+s,"=",c)
RPCS=["https://testnet-rpc.monad.xyz","https://monad-testnet.drpc.org"]
def rpc(m,p):
    last=None
    for u in RPCS:
        for _ in range(2):
            try:
                d=json.dumps({"jsonrpc":"2.0","id":1,"method":m,"params":p}).encode()
                r=urllib.request.Request(u,data=d,headers={"Content-Type":"application/json","User-Agent":"Mozilla/5.0"})
                j=json.load(urllib.request.urlopen(r,timeout=45)); return j.get("result"),j.get("error")
            except Exception as e: last=e; time.sleep(1.2)
    return None,{"exc":str(last)[:80]}
APASS="0xbA82D189540CaC9DC6FF46B6837CaC1BFdEC58B9"; AUSDC="0xaC0893567D43C3E7e6e35a72803df05416C1f20D"
def pad(a): return a.lower().replace("0x","").rjust(64,"0")
H="0x1111111111111111111111111111111111111111"; H2="0x2222222222222222222222222222222222222222"
tid=pad(H)
print("\n-- A-Pass transferability (eth_call from holder) --")
r,e=rpc("eth_call",[{"from":H,"to":APASS,"data":"0x23b872dd"+pad(H)+pad(H2)+tid},"latest"])
print("   transferFrom(H,H2,tokenId=H) ->", r if r else e)
r,e=rpc("eth_call",[{"from":H,"to":APASS,"data":"0x095ea7b3"+pad(H2)+tid},"latest"])
print("   approve(H2, tokenId) ->", r if r else e)
print("\n-- aUSDC transfer simulation --")
r,e=rpc("eth_call",[{"from":H,"to":AUSDC,"data":"0xa9059cbb"+pad(H2)+pad(hex(1)[2:])},"latest"])
print("   aUSDC.transfer(H2,1) from holder ->", r if r else e)
r,e=rpc("eth_call",[{"from":H,"to":AUSDC,"data":"0xa9059cbb"+pad("0xdeadbeefdeadbeefdeadbeefdeadbeefdeadbeef")+pad(hex(1)[2:])},"latest"])
print("   aUSDC.transfer(NO-APASS,1) from holder ->", r if r else e)
print("\n-- aUSDC balances --")
for w in [H,H2]:
    r,e=rpc("eth_call",[{"to":AUSDC,"data":"0x70a08231"+pad(w)},"latest"])
    print(f"   {w} -> {int(r,16) if r else e}")
