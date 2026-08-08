import json,sys,io,itertools
from Crypto.Hash import keccak
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8',errors='replace')
def sel(s):
    k=keccak.new(digest_bits=256);k.update(s.encode());return k.hexdigest()[:8]
sels=json.load(open("selectors.json")); sels.update(json.load(open("policy_sel.json")))
target={s for v in sels.values() for s in v["selectors"]}
found=json.load(open("brutehits.json"))
verbs=["","get","query","read","fetch","view"]
nouns=["APass","APassInfo","APassData","APassRecord","Pass","PassInfo","Info","Record","User","UserInfo",
"Account","AccountInfo","Data","Attr","Attrs","Attributes","Meta","Metadata","Profile","Identity","Cred",
"Credential","Tier","SubTier","Group","SubGroup","Expiration","ExpirationTime","Expiry","KycHash","Status",
"State","Detail","Details","Entry","Item","Cert","Certificate"]
args=["address","uint256","","address,address","address,uint256"]
def cases(v,n):
    if not v: return [n[0].lower()+n[1:], n]
    return [v+n, (v+n)[0].lower()+(v+n)[1:]]
hits=[]
for v in verbs:
    for n in nouns:
        for nm in set(cases(v,n)):
            for a in args:
                s=sel(f"{nm}({a})")
                if s in target and s not in found:
                    found[s]=f"{nm}({a})"; hits.append((s,f"{nm}({a})"))
# also mutators & mint variants for APass
for nm in ["mint","issue","issueAPass","mintAPass","safeMint","register","registerAPass","create","createAPass",
           "setTier","setGroup","setSubTier","setSubGroup","setExpiration","setKycHash","update","updateAPass",
           "updateInfo","setInfo","setStatus","setAPass","batchMint","mintTo"]:
    for a in ["address","address,uint256","address,uint8","address,string","address,bytes32",
              "address,(bytes2,bytes2,uint8,uint8)","address,uint8,uint8,bytes2,bytes2,uint256,bytes32",
              "address,uint256,uint256","address,string,string,uint256","address,uint8,bytes2,uint256",
              "address,(uint8,uint8,bytes2,bytes2,uint256,bytes32)","address,(string,uint8,bytes2,bytes2,uint256,bytes32)"]:
        s=sel(f"{nm}({a})")
        if s in target and s not in found:
            found[s]=f"{nm}({a})"; hits.append((s,f"{nm}({a})"))
# struct-returning getters with struct arg patterns
for nm in ["apassOf","passOf","infoOf","recordOf","dataOf","tierOf","groupOf","statusOf","expiryOf","kycOf"]:
    for a in ["address"]:
        s=sel(f"{nm}({a})")
        if s in target and s not in found: found[s]=f"{nm}({a})"; hits.append((s,f"{nm}({a})"))
print(f"new hits: {len(hits)}")
for s,sig in hits: print(f"  0x{s}  {sig}")
json.dump(found,open("brutehits.json","w"),indent=1)
print("\n### remaining unknown per contract:")
k4=json.load(open("sigs4byte.json"))
for name,v in sels.items():
    unk=[s for s in v["selectors"] if s not in found and s not in k4]
    print(f"  {name}: {len(unk)} unknown of {len(v['selectors'])}")
