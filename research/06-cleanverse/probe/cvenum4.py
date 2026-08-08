import urllib.request, urllib.error, concurrent.futures as cf
UA={"Content-Type":"application/json","User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0 Safari/537.36"}
def probe(url,method="POST"):
    req=urllib.request.Request(url,data=b"{}" if method=="POST" else None,headers=UA,method=method)
    try:
        with urllib.request.urlopen(req,timeout=25) as r: return r.status
    except urllib.error.HTTPError as e: return e.code
    except Exception: return -1
w=["generate_apass","update_status","query_apass","verify_apass","query_apass_list",
"query_deposit_address","query_deposit_atoken_list","query_institution_white_list","query_institution_whitelist",
"query_institution_txs","query_txs","download_travel_rule","faucet","blacklist/add","blacklist/remove","blacklist/query",
"atoken/launch","atoken/register_atoken","atoken/launch_wrapped_atoken","atoken/register_wrapped_atoken",
"atoken/add_rule","atoken/rules","atoken/remove_rule","atoken/is_paused","atoken/set_paused",
"atoken/add_whitelist_for_institutional","atoken/remove_whitelist_for_institutional","atoken/query_apply_status",
"validator/grant","validator/register","validator/is_register","validator/set_rule","validator/add_rule",
"validator/remove_rule","validator/rules","validator/verify","validator/set_paused","validator/is_paused"]
res={}
B="https://uatapi.cleanverse.com/api/cooperate"
with cf.ThreadPoolExecutor(15) as ex:
    fut={ex.submit(probe,f"{B}/{x}"):x for x in w}
    for f in cf.as_completed(fut): res[fut[f]]=f.result()
print("POST probe (404 = absent):")
for x in w: print(f"  {res[x]:>4}  {x}")
print()
for m in ["GET"]:
    for p in ["atoken/query_apply_status/IA20260407153906803586","atoken/query_apply_status"]:
        print(f"  {m} {p} -> {probe(f'{B}/{p}',m)}")
