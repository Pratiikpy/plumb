# Plumb — one command for everything.
#
#   make test      run every suite (155 checks). This is the gate.
#   make scan      probe every A-Token on a Monad fork
#   make archive   capture the claim archive
#   make demo      full loop: deploy -> scan -> publish -> serve UI
#   make clean     stop background processes, remove build artifacts
#
# Requires: python 3.9+, foundry (forge, cast, anvil). No pip dependencies.

SHELL       := /bin/bash
PY          ?= python
FORK_PORT   ?= 8546
UI_PORT     ?= 8800
MONAD_RPC   ?= https://testnet-rpc.monad.xyz
FORK        := http://127.0.0.1:$(FORK_PORT)
# Well-known anvil dev key. Local fork only — never used against a real network.
DEV_KEY     := 0xac0974bec39a17e36ba4a6b4d238ff944bacb478cbed5efcae784d7bf4f2ff80
export PYTHONIOENCODING := utf-8

.PHONY: help test test-probe test-archive test-contracts scan archive fork \
        deploy publish ui demo clean verify

help:
	@grep -E '^#   ' $(MAKEFILE_LIST) | sed 's/^#  //'

# ---------------------------------------------------------------- tests
test: test-probe test-archive test-contracts
	@echo
	@echo "  all suites passed"

test-probe:
	@echo "== probe: unit"
	@cd probe && $(PY) -W error::ResourceWarning -m unittest discover -s test
	@echo "== probe: user acceptance"
	@cd probe && ./test/user-acceptance.sh

test-archive:
	@echo "== archive: unit"
	@cd archive && $(PY) -W error::ResourceWarning -m unittest discover -s test
	@echo "== archive: user acceptance"
	@cd archive && ./test/user-acceptance.sh

test-contracts:
	@echo "== contracts: forge"
	@cd contracts && forge test

verify:
	@cd archive && $(PY) diff.py --verify

# ---------------------------------------------------------------- fork
fork:
	@pkill -f "anvil --fork-url" 2>/dev/null || true
	@sleep 1
	@nohup anvil --fork-url $(MONAD_RPC) --port $(FORK_PORT) --silent >/dev/null 2>&1 &
	@echo "  forking $(MONAD_RPC) on :$(FORK_PORT) …"
	@for i in $$(seq 1 40); do \
	   cast block-number --rpc-url $(FORK) >/dev/null 2>&1 && break || sleep 1; done
	@echo "  fork ready at block $$(cast block-number --rpc-url $(FORK))"

# ---------------------------------------------------------------- run
scan: fork
	@cd probe && $(PY) scan.py --chain monad --rpc $(FORK) --workers 4 --fabricate

archive:
	@cd archive && $(PY) capture.py --workers 6

deploy: fork
	@cd contracts && forge script script/Deploy.s.sol \
	  --rpc-url $(FORK) --broadcast --private-key $(DEV_KEY) 2>&1 \
	  | grep -E "deployed at|chain id|block:"

publish:
	@test -n "$(LEDGER)" || (echo "usage: make publish LEDGER=0x..."; exit 2)
	@cd probe && $(PY) publish.py --results results/scan-monad.json \
	  --ledger $(LEDGER) --rpc $(FORK) --private-key $(DEV_KEY) --block-seen 0

ui:
	@pkill -f "http.server $(UI_PORT)" 2>/dev/null || true
	@cd ui && nohup $(PY) -m http.server $(UI_PORT) --bind 127.0.0.1 >/dev/null 2>&1 &
	@sleep 2
	@echo "  UI at http://127.0.0.1:$(UI_PORT)/index.html"

# Full loop, end to end, on a local fork. Nothing is spent and nothing is broadcast
# to a real network.
demo: fork
	@cd contracts && forge script script/Deploy.s.sol --rpc-url $(FORK) --broadcast \
	  --private-key $(DEV_KEY) >/tmp/plumb-deploy.log 2>&1
	@LEDGER=$$(grep -oE "deployed at: 0x[0-9a-fA-F]{40}" /tmp/plumb-deploy.log \
	  | tail -1 | awk '{print $$3}'); \
	 echo "  ledger: $$LEDGER"; \
	 cd probe && $(PY) scan.py --chain monad --rpc $(FORK) --workers 4 --fabricate \
	   | tail -6; \
	 $(PY) publish.py --results results/scan-monad.json --ledger $$LEDGER \
	   --rpc $(FORK) --private-key $(DEV_KEY) --block-seen 0 | tail -3; \
	 echo; echo "  paste this address into the UI: $$LEDGER"
	@$(MAKE) --no-print-directory ui

clean:
	@pkill -f "anvil --fork-url" 2>/dev/null || true
	@pkill -f "http.server $(UI_PORT)" 2>/dev/null || true
	@rm -rf contracts/out contracts/cache contracts/broadcast
	@rm -f probe/results/scan-*-partial*.json
	@find . -name __pycache__ -type d -prune -exec rm -rf {} + 2>/dev/null || true
	@echo "  stopped background processes, removed build artifacts"
	@echo "  (archive/store and archive/index.jsonl are NEVER cleaned — that history"
	@echo "   cannot be regenerated)"
