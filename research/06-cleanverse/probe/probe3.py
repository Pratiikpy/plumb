import sys, io, json
src=open("probe_skills.py",encoding="utf-8").read().split("B = BASE_UAT")[0]
src=src.replace('sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")','')
exec(src)
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
B=BASE_UAT; P=BASE_PROD
TEST = "0x9f6bA1cC2A4E3D7B85F0e21C6a4D3b8E5c7A0F12"   # fresh random-ish addr, never used
# --- register_data: is it a real open write? ---
show("register_data fresh addr monad/usdc", B, "register_data", {"chain":"monad","symbol":"usdc","address":TEST})
show("query_user after register (monad)", B, "query_user", {"chain":"monad","symbol":"usdc","address":TEST})
show("register_data same addr again (idempotent?)", B, "register_data", {"chain":"monad","symbol":"usdc","address":TEST})
show("register_data missing address", B, "register_data", {"chain":"monad","symbol":"usdc"})
show("register_data bad chain", B, "register_data", {"chain":"zzz","symbol":"usdc","address":TEST})
show("register_data bogus symbol", B, "register_data", {"chain":"monad","symbol":"zzz","address":TEST})
show("register_data atoken symbol", B, "register_data", {"chain":"monad","symbol":"ausdc","address":TEST})
show("register_data garbage address", B, "register_data", {"chain":"monad","symbol":"usdc","address":"0xdeadbeef"})
show("query_apass fresh addr monad", B, "query_apass", {"chain":"monad","address":TEST})
# --- production base URL ---
show("PROD query_chain_config", P, "query_chain_config", method="GET", trunc=600)
show("PROD query_apass", P, "query_apass", {"chain":"base","address":"0x121C439ff356e806C3da108eE794c4Dd485984d3"})
show("PROD get_magiclink", P, "get_magiclink", {})
