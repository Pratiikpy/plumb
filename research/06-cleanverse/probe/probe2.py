import sys, io, json
sys.path.insert(0, ".")
src=open("probe_skills.py",encoding="utf-8").read().split("B = BASE_UAT")[0]
src=src.replace('sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")','')
exec(src)
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
B = BASE_UAT
ADDR = "0x121C439ff356e806C3da108eE794c4Dd485984d3"
ADDR2 = "0x543b96420d072BF587B63C41C0B0922762E986Ce"
LOW = ADDR.lower()
EMPTY = "0x0000000000000000000000000000000000000001"

# -------- lowercase address behaviour --------
show("query_apass lowercase addr (base)", B, "query_apass", {"chain":"base","address":LOW})

# -------- get_magiclink --------
show("get_magiclink POST empty", B, "get_magiclink", {})
show("get_magiclink POST no body", B, "get_magiclink", raw="")
show("get_magiclink GET", B, "get_magiclink", method="GET")
show("get_magiclink with chain", B, "get_magiclink", {"chain":"monad"})

# -------- query_chain_config --------
show("query_chain_config POST", B, "query_chain_config", {}, trunc=300)
show("query_chain_config GET w/ chain filter", B, "query_chain_config?chain=monad", method="GET", trunc=300)
show("query_chain_config POST chain filter", B, "query_chain_config", {"chain":"monad"}, trunc=300)

# -------- query_deposit_address --------
show("query_deposit_address base doc addr", B, "query_deposit_address", {"chain":"base","address":ADDR})
show("query_deposit_address base ADDR2", B, "query_deposit_address", {"chain":"base","address":ADDR2})
show("query_deposit_address monad ADDR", B, "query_deposit_address", {"chain":"monad","address":ADDR})
show("query_deposit_address w/symbol usdc", B, "query_deposit_address", {"chain":"base","address":ADDR,"symbol":"usdc"})
show("query_deposit_address unknown", B, "query_deposit_address", {"chain":"base","address":EMPTY})
show("query_deposit_address missing chain", B, "query_deposit_address", {"address":ADDR})
show("query_deposit_address bad chain", B, "query_deposit_address", {"chain":"zzz","address":ADDR})

# -------- query_deposit_institutions --------
show("query_deposit_institutions base/usdc", B, "query_deposit_institutions", {"chain":"base","symbol":"usdc"}, trunc=4000)
show("query_deposit_institutions monad/usdc", B, "query_deposit_institutions", {"chain":"monad","symbol":"usdc"}, trunc=4000)
show("query_deposit_institutions base/usdt", B, "query_deposit_institutions", {"chain":"base","symbol":"usdt"}, trunc=2500)
show("query_deposit_institutions monad/mXAUt0", B, "query_deposit_institutions", {"chain":"monad","symbol":"mXAUt0"}, trunc=2500)
show("query_deposit_institutions monad/ausdc", B, "query_deposit_institutions", {"chain":"monad","symbol":"ausdc"}, trunc=2500)
show("query_deposit_institutions missing symbol", B, "query_deposit_institutions", {"chain":"base"})
show("query_deposit_institutions bogus symbol", B, "query_deposit_institutions", {"chain":"base","symbol":"zzzz"})
show("query_deposit_institutions no chain", B, "query_deposit_institutions", {"symbol":"usdc"}, trunc=2500)

# -------- query_user --------
show("query_user base/usdc/ADDR2", B, "query_user", {"chain":"base","symbol":"usdc","address":ADDR2})
show("query_user base/usdc/ADDR", B, "query_user", {"chain":"base","symbol":"usdc","address":ADDR})
show("query_user monad/usdc/ADDR", B, "query_user", {"chain":"monad","symbol":"usdc","address":ADDR})
show("query_user unregistered", B, "query_user", {"chain":"base","symbol":"usdc","address":EMPTY})
show("query_user missing symbol", B, "query_user", {"chain":"base","address":ADDR2})
show("query_user bogus symbol", B, "query_user", {"chain":"base","symbol":"zzz","address":ADDR2})

# -------- undocumented probes --------
for p in ["query_atoken_list","query_txs","query_balance","query_institution_whitelist",
          "verify_apass","generate_apass","atoken/rules","validator/verify","faucet",
          "query_deposit_atoken_list","health","version"]:
    show(f"UNDOCUMENTED skills/{p}", B, p, {}, trunc=400)
