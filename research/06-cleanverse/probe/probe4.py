import sys, io, json
src=open("probe_skills.py",encoding="utf-8").read().split("B = BASE_UAT")[0]
src=src.replace('sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")','')
exec(src)
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
CU="https://uatapi.cleanverse.com/api/cooperate"
CP="https://api.cleanverse.com/api/cooperate"
eps=["generate_apass","verify_apass","query_apass","query_deposit_address","query_deposit_atoken_list",
     "query_institution_whitelist","query_institution_txs","query_txs","download_travel_rule",
     "update_status","faucet","atoken/launch","atoken/launch_wrapped_atoken","atoken/rules",
     "atoken/set_paused","validator/rules","validator/verify","validator/is_register"]
print("========== COOPERATE UAT — no headers ==========")
for e in eps:
    show(f"COOP {e} (no api-id)", CU, e, {}, trunc=500)
print("\n========== COOPERATE UAT — bogus api-id ==========")
for e in eps:
    show(f"COOP {e} (api-id=test)", CU, e, {"data":"AAAA"}, headers={"api-id":"test"}, trunc=500)
print("\n========== COOPERATE PROD ==========")
for e in ["query_apass","atoken/launch"]:
    show(f"COOP PROD {e}", CP, e, {}, trunc=500)
print("\n========== nonexistent cooperate path ==========")
show("COOP bogus path", CU, "zzz_not_real", {}, trunc=400)
