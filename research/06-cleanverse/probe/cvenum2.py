import sys, io, urllib.request, urllib.error, concurrent.futures as cf
UA={"Content-Type":"application/json","User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0 Safari/537.36"}
def probe(url):
    req=urllib.request.Request(url,data=b"{}",headers=UA,method="POST")
    try:
        with urllib.request.urlopen(req,timeout=25) as r: return r.status, r.read()[:160].decode('utf-8','replace')
    except urllib.error.HTTPError as e: return e.code, e.read()[:160].decode('utf-8','replace')
    except Exception as e: return -1, str(e)[:100]

# deeper cooperate wordlist
w2="""query_atoken_rules set_atoken_rules get_atoken_rules query_validator_rules
atoken/query_rules atoken/update_rules atoken/set_rule atoken/rule atoken/paused atoken/set_pause
atoken/wrapped atoken/wrap atoken/unwrap atoken/launch_atoken atoken/create atoken/deploy atoken/issue
validator/rule validator/set_rule validator/is_registered validator/verify_apass validator/apass
generate_apass_batch batch_generate_apass query_apass_list query_apass_batch apass_list
query_deposit_atoken query_atoken_deposit query_withdraw query_withdraws query_deposits query_deposit
query_travel_rule get_travel_rule travel_rule_download update_tx_status update_transaction_status
query_institution query_member query_members member_list whitelist_institutions
faucet/claim faucet/request mint_test_token airdrop
query_org_info query_partner query_api_key rotate_key
query_settlement query_settlements query_order query_orders create_order
sign verify_signature attest attestation proof zk
query_country country_rules query_countries
query_tier tier_rules query_group query_groups""".split()
BASE="https://uatapi.cleanverse.com/api/cooperate"
res={}
with cf.ThreadPoolExecutor(20) as ex:
    fut={ex.submit(probe,f"{BASE}/{w}"):w for w in w2}
    for f in cf.as_completed(fut): res[fut[f]]=f.result()
print("=== cooperate deeper: non-404 ===")
for w in w2:
    if res[w][0]!=404: print(f"  {res[w][0]} {w}  {res[w][1][:80]}")
print("(everything else 404)")

# top-level /api/* namespaces
ns="""skills cooperate app admin user public open v1 v2 openapi partner merchant institution
member org auth oauth token pay payment wallet kyc travel core access apass atoken agent mcp
docs doc swagger actuator health system common config"""
ns=ns.split()
res2={}
with cf.ThreadPoolExecutor(20) as ex:
    fut={ex.submit(probe,f"https://uatapi.cleanverse.com/api/{n}/query_apass"):n for n in ns}
    for f in cf.as_completed(fut): res2[fut[f]]=f.result()
print("\n=== /api/<ns>/query_apass : non-404 namespaces ===")
for n in ns:
    if res2[n][0]!=404: print(f"  {res2[n][0]} /api/{n}/  {res2[n][1][:80]}")
