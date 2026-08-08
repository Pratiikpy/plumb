import json,urllib.request,sys,io
from Crypto.Hash import keccak
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8',errors='replace')
def sel(s):
    k=keccak.new(digest_bits=256);k.update(s.encode());return k.hexdigest()[:8]
RPC="https://testnet-rpc.monad.xyz"
def rpc(m,p):
    d=json.dumps({"jsonrpc":"2.0","id":1,"method":m,"params":p}).encode()
    r=urllib.request.Request(RPC,data=d,headers={"Content-Type":"application/json"})
    j=json.load(urllib.request.urlopen(r,timeout=40)); return j.get("result"),j.get("error")
POL="0x36489be45fa84f70a0c2bdb11d824be608cb12dd"; AUSDC="0xaC0893567D43C3E7e6e35a72803df05416C1f20D"
def pad(a): return a.lower().replace("0x","").rjust(64,"0")
def u(n): return hex(n)[2:].rjust(64,"0")
H="0x1111111111111111111111111111111111111111"   # has apass
N="0xdeadbeefdeadbeefdeadbeefdeadbeefdeadbeef"   # no apass
Z="0x0000000000000000000000000000000000000000"
for lbl,f,t in [("holder->holder",H,"0x2222222222222222222222222222222222222222"),
                ("holder->NOapass",H,N),("NOapass->holder",N,H),
                ("zero->holder (mint)",Z,H),("holder->zero (burn)",H,Z),
                ("zero->NOapass",Z,N)]:
    r,e=rpc("eth_call",[{"to":POL,"data":"0x6d62a4fe"+pad(AUSDC)+pad(f)+pad(t)+u(10**6)},"latest"])
    print(f"  canTransfer {lbl:<22} -> {r if r else e.get('data')}  {'' if r else e.get('message')}")
print("\nresolving custom error selectors:")
cands=["APassRequired(address)","NoAPass(address)","APassNotFound(address)","InvalidAPass(address)",
"NotEligible(address)","AccountNotEligible(address)","MissingAPass(address)","APassExpired(address)",
"APassFrozen(address)","UserNotVerified(address)","NotVerified(address)","Unauthorized(address)",
"TokenNotRegistered()","TokenAlreadyRegistered()","RuleNotFound(uint256)","InvalidRule()",
"TokenPaused(address)","Paused(address)","TokenIsPaused(address)","DuplicateRule()",
"NoApass(address)","ApassRequired(address)","InvalidTier(address)","TierTooLow(address)"]
for c in cands:
    s=sel(c)
    if s in ("a6725971","259ba1ad","91f5c32d","d99b8f6a","e1423617","c4a11628","b115b156","2a875269","3a7b5936","703e46dd","9996b315"):
        print(f"   MATCH 0x{s} = {c}")
print("   (searched)")
