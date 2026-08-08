import json,urllib.request,sys,io,re
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8',errors='replace')
RPC="https://testnet-rpc.monad.xyz"
def rpc(m,p):
    d=json.dumps({"jsonrpc":"2.0","id":1,"method":m,"params":p}).encode()
    r=urllib.request.Request(RPC,data=d,headers={"Content-Type":"application/json"})
    j=json.load(urllib.request.urlopen(r,timeout=40))
    return j.get("result"), j.get("error")
def call(to,data):
    return rpc("eth_call",[{"to":to,"data":data},"latest"])
AUSDC="0xaC0893567D43C3E7e6e35a72803df05416C1f20D"
AC="0x8F118338a1fa41E7Fa86Be19A4e8B99Ed58A6EcC"
APASS="0xbA82D189540CaC9DC6FF46B6837CaC1BFdEC58B9"
DG="0x8e084646080a35347B2D053Dd72F550f12245c8B"
for lbl,to,sig in [("aUSDC.policy()",AUSDC,"0x0505c8c9"),("aUSDC.name()",AUSDC,"0x06fdde03"),
                   ("aUSDC.symbol()",AUSDC,"0x95d89b41"),("aUSDC.decimals()",AUSDC,"0x313ce567"),
                   ("aUSDC.totalSupply()",AUSDC,"0x18160ddd"),("aUSDC.MINTER_ROLE()",AUSDC,"0xd5391393"),
                   ("aUSDC.DEFAULT_ADMIN_ROLE()",AUSDC,"0xa217fddf"),
                   ("APass.name()",APASS,"0x06fdde03"),("APass.symbol()",APASS,"0x95d89b41"),
                   ("APass.ISSUER_ROLE()",APASS,"0x82aefa24"),
                   ("AccessCore.owner()",AC,"0x8da5cb5b"),("AccessCore.pendingOwner()",AC,"0xe30c3978"),
                   ("DG.owner()",DG,"0x8da5cb5b"),("DG.getImplementation()",DG,"0xaaf10f42"),
                   ("AccessCore.UPGRADE_INTERFACE_VERSION()",AC,"0xad3cb1cc")]:
    r,e=call(to,sig)
    print(f"{lbl:<38} {r if r else e}")
