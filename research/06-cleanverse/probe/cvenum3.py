import urllib.request, urllib.error, concurrent.futures as cf
UA={"Content-Type":"application/json","User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0 Safari/537.36"}
def probe(url):
    req=urllib.request.Request(url,data=b"{}",headers=UA,method="POST")
    try:
        with urllib.request.urlopen(req,timeout=25) as r: return r.status
    except urllib.error.HTTPError as e: return e.code
    except Exception: return -1
w="""atoken/set_rule atoken/set_rules atoken/get_rule atoken/rules_list atoken/query_rules
validator/get_rule validator/rules_list validator/query_rules validator/del_rule validator/delete_rule
validator/remove validator/deregister validator/is_verify validator/verify_list
query_txs_list query_tx_list query_institution_txs_list query_institution_tx
generate_apass_list verify_apass_list query_user_list query_deposit_address_list
update_apass_status update_user_status update_tx_status set_status
download_travel_rule_list travel_rule_report
atoken/launch_wrapped atoken/wrapped_atoken atoken/launch_wrap
faucet_atoken faucet_token faucet/atoken
query_deposit_atoken_list_v2 query_apass_v2
set_paused set_pause pause unpause is_paused query_paused
query_chain query_chains query_token query_tokens query_symbol
is_register is_registered register verify rules launch
apass_generate apass_verify apass_query""".split()
BASE="https://uatapi.cleanverse.com/api/cooperate"
res={}
with cf.ThreadPoolExecutor(20) as ex:
    fut={ex.submit(probe,f"{BASE}/{x}"):x for x in w}
    for f in cf.as_completed(fut): res[fut[f]]=f.result()
print("non-404:")
for x in w:
    if res[x]!=404: print(f"  {res[x]} {x}")
