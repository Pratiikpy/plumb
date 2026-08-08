import json,urllib.request,re,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8',errors='replace')
RPC="https://testnet-rpc.monad.xyz"
def rpc(m,p):
    d=json.dumps({"jsonrpc":"2.0","id":1,"method":m,"params":p}).encode()
    r=urllib.request.Request(RPC,data=d,headers={"Content-Type":"application/json"})
    return json.load(urllib.request.urlopen(r,timeout=40))["result"]
impls={
 "AccessCore":("0x8F118338a1fa41E7Fa86Be19A4e8B99Ed58A6EcC","0xb099f7049517a9f886fdbc60cf4a9db33ff02f9a"),
 "APass":("0xbA82D189540CaC9DC6FF46B6837CaC1BFdEC58B9","0x9406f5d46268ee6617f7ab28ed8ae0767d3415a3"),
 "aUSDC":("0xaC0893567D43C3E7e6e35a72803df05416C1f20D","0x5a520e9992d30416c33e2dcdc2d8f3befce426da"),
 "DepositGateway":("0x8e084646080a35347B2D053Dd72F550f12245c8B","0x56b7ae83aa9dd37e6e465d195c5a88b4da081cde"),
}
out={}
for name,(proxy,impl) in impls.items():
    code=rpc("eth_getCode",[impl,"latest"])
    # selectors appear as PUSH4 <sel> in the dispatcher
    sels=sorted(set(m for m in re.findall(r'63([0-9a-f]{8})', code)))
    out[name]={"proxy":proxy,"impl":impl,"codesize":(len(code)-2)//2,"selectors":sels}
    print(f"{name}: proxy={proxy} impl={impl} implCodeSize={(len(code)-2)//2} candidateSelectors={len(sels)}")
json.dump(out,open("selectors.json","w"),indent=1)
