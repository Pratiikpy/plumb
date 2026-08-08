import json,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8',errors='replace')
from Crypto.Hash import keccak
def sel(sig): 
    k=keccak.new(digest_bits=256); k.update(sig.encode()); return k.hexdigest()[:8]

CANDS = """
name() symbol() decimals() totalSupply() balanceOf(address) transfer(address,uint256)
transferFrom(address,address,uint256) approve(address,uint256) allowance(address,address)
mint(address,uint256) burn(address,uint256) burn(uint256) burnFrom(address,uint256)
owner() transferOwnership(address) renounceOwnership() acceptOwnership() pendingOwner()
hasRole(bytes32,address) getRoleAdmin(bytes32) grantRole(bytes32,address) revokeRole(bytes32,address)
renounceRole(bytes32,address) DEFAULT_ADMIN_ROLE() MINTER_ROLE() BURNER_ROLE() PAUSER_ROLE()
ADMIN_ROLE() OPERATOR_ROLE() REGISTER_ROLE() REGISTRAR_ROLE() UPGRADER_ROLE() ISSUER_ROLE()
COMPLIANCE_ROLE() GATEWAY_ROLE() supportsInterface(bytes4) proxiableUUID() UPGRADE_INTERFACE_VERSION()
upgradeToAndCall(address,bytes) upgradeTo(address) initialize() initialize(address)
initialize(address,address) initialize(string,string,uint8,address) implementation()
paused() pause() unpause() setPaused(bool) _paused()
tokenURI(uint256) ownerOf(uint256) getApproved(uint256) setApprovalForAll(address,bool)
isApprovedForAll(address,address) safeTransferFrom(address,address,uint256)
safeTransferFrom(address,address,uint256,bytes) approve(address,uint256)
withdraw(address,uint256,address) withdraw(address,uint256) deposit(address,uint256)
accessCore() apass() aPass() apassAddress() originToken() aToken() atoken()
verify(address) verify(address,address) isValid(address) isVerified(address)
tier(address) getTier(address) subTier(address) group(address) subGroup(address)
expirationTime(address) getApass(address) apassOf(address) tokenOfOwnerByIndex(address,uint256)
rules() getRules() rules(address) getRules(address) addRule(address,bytes) removeRule(address,uint256)
setRule(address,bytes) ruleCount(address) isRegister(address) isRegistered(address)
register(address) grant(address) setRules(address,bytes)
kycHash(address) currentKycHash(address) status(address) state(address)
addToBlacklist(address) removeFromBlacklist(address) isBlacklisted(address)
mintTo(address,uint256) burnFrom(address,uint256) clock() CLOCK_MODE()
nonces(address) DOMAIN_SEPARATOR() permit(address,address,uint256,uint256,uint8,bytes32,bytes32)
depositGateway() setDepositGateway(address) walletCore() operator() setOperator(address)
feeReceiver() setFeeReceiver(address) fee() setFee(uint256)
transferFromWithFee(address,address,uint256,uint256) forceTransfer(address,address,uint256)
freeze(address) unfreeze(address) isFrozen(address) frozen(address)
version() VERSION() setAccessCore(address) setApass(address)
""".split()
# multi-word signature lines above are space-separated; rebuild properly
CANDS = [c for c in CANDS if "(" in c]
m={}
for c in CANDS:
    m.setdefault(sel(c),[]).append(c)

# known selectors from OZ / ERC standards (hardcoded well-known)
WELL_KNOWN = {
 "01ffc9a7":"supportsInterface(bytes4)","06fdde03":"name()","095ea7b3":"approve(address,uint256)",
 "081812fc":"getApproved(uint256)","18160ddd":"totalSupply()","23b872dd":"transferFrom(address,address,uint256)",
 "42842e0e":"safeTransferFrom(address,address,uint256)","b88d4fde":"safeTransferFrom(address,address,uint256,bytes)",
 "6352211e":"ownerOf(uint256)","70a08231":"balanceOf(address)","95d89b41":"symbol()","a22cb465":"setApprovalForAll(address,bool)",
 "c87b56dd":"tokenURI(uint256)","e985e9c5":"isApprovedForAll(address,address)","a9059cbb":"transfer(address,uint256)",
 "313ce567":"decimals()","dd62ed3e":"allowance(address,address)","40c10f19":"mint(address,uint256)",
 "9dc29fac":"burn(address,uint256)","8da5cb5b":"owner()","f2fde38b":"transferOwnership(address)",
 "715018a6":"renounceOwnership()","79ba5097":"acceptOwnership()","e30c3978":"pendingOwner()",
 "118cdaa7":"OwnableUnauthorizedAccount(address) [error]","1e4fbdf7":"OwnableInvalidOwner(address) [error]",
 "91d14854":"hasRole(bytes32,address)","248a9ca3":"getRoleAdmin(bytes32)","2f2ff15d":"grantRole(bytes32,address)",
 "d547741f":"revokeRole(bytes32,address)","36568abe":"renounceRole(bytes32,address)","a217fddf":"DEFAULT_ADMIN_ROLE()",
 "334bd919":"AccessControlBadConfirmation() [error]","e2517d3f":"AccessControlUnauthorizedAccount(address,bytes32) [error]",
 "52d1902d":"proxiableUUID()","4f1ef286":"upgradeToAndCall(address,bytes)","ad3cb1cc":"UPGRADE_INTERFACE_VERSION()",
 "4c9c8ce3":"ERC1967InvalidImplementation(address) [error]","1afcd79f":"NotInitializing() [error]",
 "f92ee8a9":"InvalidInitialization() [error]","c4d66de8":"initialize(address)",
 "5274afe7":"AddressEmptyCode(address) [error]","4e487b71":"Panic(uint256) [solidity]",
 "7965db0b":"IAccessControl [iface] / supportsInterface tag","80ac58cd":"ERC721 interfaceId",
 "5b5e139f":"ERC721Metadata interfaceId","4a1406b1":"ERC20InvalidApprover(address) [error]",
 "ec442f05":"ERC20InvalidReceiver(address) [error]","e602df05":"ERC20InvalidSpender(address) [error]",
 "391434e3":"ERC20InsufficientBalance(address,uint256,uint256) [error]",
 "0505c8c9":"ERC20InvalidSender(address) [error]","d5391393":"ERC20InsufficientAllowance? [error]",
 "a9fbf51f":"ERC721InvalidOperator(address) [error]","177e802f":"ERC721InvalidApprover(address) [error]",
 "64a0ae92":"ERC721InvalidReceiver(address) [error]","7e273289":"ERC721InvalidReceiver? [error]",
 "89c62b64":"ERC721NonexistentToken(uint256) [error]","7a28eae6":"ERC721 error","3250574 9":"x",
 "a5f51602":"ERC721 error","c4a11628":"error","d6bda275":"error/const","b115b156":"error/const",
 "b398979f":"error/const","b5f03611":"error/const","9996b315":"error/const","703e46dd":"error/const",
 "3a7b5936":"error/const","2a875269":"error/const","4300081e":"solc 0.8.30 metadata tag (not a selector)",
}
sels=json.load(open("selectors.json"))
for name,v in sels.items():
    print(f"\n================ {name} impl={v['impl']} ================")
    for s in v["selectors"]:
        lbl = WELL_KNOWN.get(s) or (" | ".join(m[s]) if s in m else None)
        print(f"  0x{s}  {lbl if lbl else '??? UNKNOWN'}")
