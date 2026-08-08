import sys, io, json, urllib.request, urllib.error, concurrent.futures as cf
UA={"Content-Type":"application/json","User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"}
def probe(base,path):
    req=urllib.request.Request(f"{base}/{path}",data=b"{}",headers=UA,method="POST")
    try:
        with urllib.request.urlopen(req,timeout=25) as r: return r.status, r.read()[:200].decode('utf-8','replace')
    except urllib.error.HTTPError as e: return e.code, e.read()[:200].decode('utf-8','replace')
    except Exception as e: return -1, str(e)[:120]

words = """generate_apass verify_apass query_apass update_apass revoke_apass freeze_apass unfreeze_apass renew_apass
query_deposit_address query_deposit_atoken_list query_deposit_institutions query_institution_whitelist query_institution_txs
query_txs query_tx query_transaction download_travel_rule upload_travel_rule travel_rule update_status faucet
query_user register_data query_chain_config get_magiclink query_balance query_atoken_list query_atoken
query_org query_orgs query_institution query_institutions whitelist blacklist query_blacklist add_blacklist
transfer withdraw deposit mint burn settle settlement payment pay query_kyc kyc submit_kyc
query_rules rules validator atoken wallet query_wallet create_wallet
notify callback webhook query_fee query_limit query_config query_account
atoken/launch atoken/launch_wrapped_atoken atoken/rules atoken/set_paused atoken/list atoken/query atoken/info
atoken/update atoken/burn atoken/mint atoken/pause atoken/unpause atoken/set_rules atoken/get_rules
atoken/transfer atoken/holders atoken/supply atoken/delete atoken/config atoken/whitelist atoken/blacklist
atoken/freeze atoken/set_frozen atoken/allowlist atoken/set_operator atoken/metadata
validator/rules validator/verify validator/is_register validator/register validator/list validator/query
validator/set_rules validator/get_rules validator/unregister validator/check validator/status
apass/query apass/generate apass/verify apass/update apass/list
org/query org/list org/create institution/query institution/list institution/txs institution/whitelist
tx/query txs/query travel_rule/download travel_rule/query report/query report/download
""".split()
words=[w.strip() for w in words if w.strip()]
BASE="https://uatapi.cleanverse.com/api/cooperate"
res={}
with cf.ThreadPoolExecutor(20) as ex:
    fut={ex.submit(probe,BASE,w):w for w in words}
    for f in cf.as_completed(fut):
        w=fut[f]; res[w]=f.result()
exists=[w for w in words if res[w][0]!=404]
missing=[w for w in words if res[w][0]==404]
print("=== EXISTS (non-404) on /api/cooperate ===")
for w in exists: print(f"  {res[w][0]:>4}  {w}   {res[w][1][:90]}")
print(f"\n=== 404 (does not exist): {len(missing)} ===")
print("  "+", ".join(missing))
