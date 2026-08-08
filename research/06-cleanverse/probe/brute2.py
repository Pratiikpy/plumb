import json,sys,io
from Crypto.Hash import keccak
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8',errors='replace')
def sel(s):
    k=keccak.new(digest_bits=256);k.update(s.encode());return k.hexdigest()[:8]
sels=json.load(open("selectors.json")); sels.update(json.load(open("policy_sel.json")))
target={s for v in sels.values() for s in v["selectors"]}
found=json.load(open("brutehits.json"))
# rule struct candidates
structs=[]
gs=["string","bytes2","bytes32","uint8","uint16"]
ts=["uint8","uint16","uint256","uint64","uint32"]
for g in gs:
    for t in ts:
        structs.append(f"({g},{g},{t},{t})")
        structs.append(f"({t},{t},{g},{g})")
for g in gs:
    for t in ts:
        structs.append(f"({g},{g},{t},{t},bool)")
        structs.append(f"({g},{g},{t},{t},string[])")
        structs.append(f"({g},{g},{t},{t},string[],bool)")
        structs.append(f"({g},{g},{t},{t},bytes2[],bool)")
        structs.append(f"({g},{g},{t},{t},uint256)")
names=["addRule","setRule","setRules","addRules","updateRule","rules","getRules","getRule","ruleAt","ruleCount",
"canTransfer","checkTransfer","validate","evaluate","matchRule","registerToken","register","setApass","setFactory"]
for n in names:
    for st in structs:
        for pre in ["address,","",]:
            for post in ["","uint256"]:
                sig=f"{n}({pre}{st}{(','+post) if post else ''})"
                s=sel(sig)
                if s in target and s not in found: found[s]=sig; print("HIT",("0x"+s),sig)
# apass info getters returning tuples - just names/args
extra=[]
for n in ["apassInfo","getApassInfo","userInfo","getUserInfo","infoOf","getInfo","passInfo","apassOf",
          "getTier","tierOf","getGroup","groupOf","getSubTier","getSubGroup","expirationOf","getExpiration",
          "kycHashOf","getKycHash","statusOf","getStatus","isExpired","isActive","isFrozen","frozenOf",
          "tokenIdOf","getTokenId","passIdOf","apassId","getApassId","attributes","getAttributes",
          "meta","metadata","getMeta","data","getData","recordOf","getRecord","cvRecordId"]:
    for a in ["address","address,address","uint256",""]:
        s=sel(f"{n}({a})")
        if s in target and s not in found: found[s]=f"{n}({a})"; print("HIT","0x"+s,f"{n}({a})")
# roles
for r in ["MINTER_ROLE","BURNER_ROLE","ISSUER_ROLE","FACTORY_ROLE","ADMIN_ROLE","OPERATOR_ROLE","PAUSER_ROLE",
"UPGRADER_ROLE","REGISTER_ROLE","REGISTRAR_ROLE","COMPLIANCE_ROLE","GATEWAY_ROLE","POLICY_ROLE","MANAGER_ROLE",
"CONTROLLER_ROLE","FREEZER_ROLE","RULE_ROLE","TOKEN_ROLE","ACCESS_ROLE","VALIDATOR_ROLE"]:
    s=sel(f"{r}()")
    if s in target and s not in found: found[s]=f"{r}()"; print("HIT","0x"+s,f"{r}()")
json.dump(found,open("brutehits.json","w"),indent=1)
print("\n--- consolidated ---")
for name,v in sels.items():
    print(f"\n=== {name} ===")
    for s in v["selectors"]:
        if s in found: print(f"  0x{s}  {found[s]}")
