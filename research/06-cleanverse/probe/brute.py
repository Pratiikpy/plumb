import json,sys,io,itertools
from Crypto.Hash import keccak
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8',errors='replace')
def sel(s):
    k=keccak.new(digest_bits=256);k.update(s.encode());return k.hexdigest()[:8]
sels=json.load(open("selectors.json")); pol=json.load(open("policy_sel.json"))
sels.update(pol)
target={s for v in sels.values() for s in v["selectors"]}

names=["apass","aPass","APass","pass","user","account","info","userInfo","apassInfo","passInfo","record",
"tier","subTier","group","subGroup","expiration","expirationTime","expiry","kycHash","currentKycHash",
"status","state","frozen","isFrozen","isExpired","isValid","valid","verify","check","eligible","isEligible",
"rules","getRules","ruleCount","rule","addRule","removeRule","setRule","setRules","clearRules",
"policy","setPolicy","accessCore","setAccessCore","apassContract","setApass","factory","setFactory",
"registerToken","unregisterToken","isTokenRegistered","paused","isPaused","setPaused","tokenPaused",
"mint","burn","issue","revoke","freeze","unfreeze","renew","update","updateApass","setTier","setGroup",
"tokenIdOf","tokenOf","passOf","getPass","getApass","getUser","getInfo","balanceOfPass","hasPass","hasAPass",
"originToken","aToken","atoken","token","depositGateway","setDepositGateway","gateway","operator","addOperator",
"getTotalDeposited","totalDeposited","deposits","depositOf","accountOf","getAccount","createAccount",
"feeReceiver","fee","setFee","minAmount","maxAmount","limit","setLimit","whitelist","isWhitelisted",
"addWhitelist","removeWhitelist","blacklist","isBlacklisted","countries","allowedCountries","country",
"MINTER_ROLE","BURNER_ROLE","ISSUER_ROLE","FACTORY_ROLE","ADMIN_ROLE","OPERATOR_ROLE","PAUSER_ROLE",
"UPGRADER_ROLE","REGISTER_ROLE","COMPLIANCE_ROLE","GATEWAY_ROLE","POLICY_ROLE","VERSION","version"]
argsets=["","address","address,address","uint256","address,uint256","bytes32","bool","address,bool",
"address,address,address,uint256","string","address,uint256,address","address,address,uint256",
"string,string,address","address,address,address","uint8","address,uint8","bytes32,address",
"address,(string,string,uint256,uint256)","uint256,uint256","address,uint256,uint256"]
found={}
for n in names:
    for a in argsets:
        s=sel(f"{n}({a})")
        if s in target: found[s]=f"{n}({a})"
print(f"matched {len(found)} selectors")
for name,v in sels.items():
    hits=[(s,found[s]) for s in v["selectors"] if s in found]
    if hits:
        print(f"\n=== {name} ===")
        for s,sig in hits: print(f"  0x{s}  {sig}")
json.dump(found,open("brutehits.json","w"),indent=1)
