#!/usr/bin/env bash
# Plumb — one command for everything.
#
# The primary entry point. A Makefile exists too, but `make` is not installed
# everywhere (it is absent on this development machine), and a runner that only works
# on some machines is not a runner.
#
#   ./run.sh test      every suite. This is the gate.
#   ./run.sh scan      probe every A-Token on a Monad fork
#   ./run.sh reach     eligibility-reach analysis for a holder on a Monad fork
#   ./run.sh conform   run the ERC-3643 conformance suite over every A-Token
#   ./run.sh dig       refusal archaeology: has a compliance control ever fired?
#   ./run.sh watch     dead-man indexer: take one observation, then report
#   ./run.sh cycles    circularity: is a backstop denominated in what it backstops?
#   ./run.sh rights    sentinel: at what position size does each holder right switch on?
#   ./run.sh leak      leakage map: is there a route around the gate?
#   ./run.sh depth     claim-graph depth (Base only; Monad cannot support it)
#   ./run.sh archive   capture the claim archive
#   ./run.sh register  join every tool's output into The Register and render it
#   ./run.sh register-snapshot  append one immutable, chain-anchored snapshot
#   ./run.sh register-daily     the whole chain: sweep -> build -> snapshot -> publish
#   ./run.sh register-serve     serve The Register locally
#   ./run.sh demo      full loop: deploy -> scan -> publish -> serve UI
#   ./run.sh ui        serve the UI
#   ./run.sh verify    check archive integrity
#   ./run.sh preflight check every deploy precondition (never broadcasts)
#   ./run.sh deploy    preflight, then broadcast to Monad testnet if funded
#   ./run.sh clean     stop background processes, remove build artifacts
#
# Requires: python 3.9+, foundry (forge, cast, anvil). No pip dependencies for
# anything that produces evidence. The Register's visual QA additionally needs
# playwright; without it that one check is reported as a skipped gap, never as a
# pass, because "we could not look" is the one thing this project never grades.

set -uo pipefail
cd "$(dirname "$0")" || exit 1

PY="${PY:-python}"
FORK_PORT="${FORK_PORT:-8546}"
UI_PORT="${UI_PORT:-8800}"
REGISTER_PORT="${REGISTER_PORT:-8802}"
REGISTER_QA_PORT="${REGISTER_QA_PORT:-8803}"
PLUMB_ALIAS="${PLUMB_ALIAS:-plumb.vercel.app}"
MONAD_RPC="${MONAD_RPC:-https://testnet-rpc.monad.xyz}"
FORK="http://127.0.0.1:${FORK_PORT}"
# Well-known anvil dev key. LOCAL FORK ONLY — never used against a real network.
DEV_KEY="0xac0974bec39a17e36ba4a6b4d238ff944bacb478cbed5efcae784d7bf4f2ff80"
export PYTHONIOENCODING=utf-8

for p in /c/Users/prate/tools/foundry "$HOME/.foundry/bin"; do
  [ -d "$p" ] && case ":$PATH:" in *":$p:"*) ;; *) PATH="$PATH:$p" ;; esac
done
export PATH

say(){ printf '\n\033[1m== %s\033[0m\n' "$1"; }
die(){ printf '\033[31mERROR: %s\033[0m\n' "$1" >&2; exit 1; }


# pkill does not exist in Git Bash on Windows, so every `pkill` in this file was a
# silent no-op — which meant `cmd_fork` never replaced a stale anvil and hours of
# measurement ran against a fork taken at an old block. Kill by image name via
# taskkill where available, and fall back to pkill on a real POSIX shell.
kill_proc(){
  if command -v pkill >/dev/null 2>&1; then
    pkill -f "$1" 2>/dev/null
  elif command -v taskkill >/dev/null 2>&1; then
    taskkill //F //IM "$2" >/dev/null 2>&1
  fi
  return 0
}

need(){ command -v "$1" >/dev/null 2>&1 || die "$1 not found. Install foundry: https://getfoundry.sh"; }

# ------------------------------------------------------------------ tests
_run_suites(){
  local fail=0
  # A run id, printed at the start and again at the end. gate_totals requires exactly
  # one matching pair, which a truncated log cannot have and two interleaved runs
  # cannot fake. Counting sections against results does not work: cut a log short and
  # both numbers shrink together and stay consistent, which is how a partial log once
  # recorded 63 unit tests across 2 suites as a complete, passing run.
  local runid="$$-$(date +%s 2>/dev/null || echo nodate)"
  printf 'GATE-BEGIN %s\n' "$runid"
  say "probe — unit"
  ( cd probe && $PY -W error::ResourceWarning -m unittest discover -s test ) || fail=1
  say "probe — user acceptance"
  ( cd probe && ./test/user-acceptance.sh ) || fail=1
  say "archive — unit"
  ( cd archive && $PY -W error::ResourceWarning -m unittest discover -s test ) || fail=1
  say "archive — user acceptance"
  ( cd archive && ./test/user-acceptance.sh ) || fail=1
  say "exit — unit"
  ( cd exit && $PY -W error::ResourceWarning -m unittest discover -s test ) || fail=1
  say "exit — user acceptance"
  ( cd exit && ./test/user-acceptance.sh ) || fail=1
  say "conformance — unit"
  ( cd conformance && $PY -W error::ResourceWarning -m unittest discover -s test ) || fail=1
  say "conformance — user acceptance"
  ( cd conformance && ./test/user-acceptance.sh ) || fail=1
  say "archaeology — unit"
  ( cd archaeology && $PY -W error::ResourceWarning -m unittest discover -s test ) || fail=1
  say "heartbeat — unit"
  ( cd heartbeat && $PY -W error::ResourceWarning -m unittest discover -s test ) || fail=1
  say "circularity — unit"
  ( cd circularity && $PY -W error::ResourceWarning -m unittest discover -s test ) || fail=1
  say "sentinel — unit"
  ( cd sentinel && $PY -W error::ResourceWarning -m unittest discover -s test ) || fail=1
  say "leakage — unit"
  ( cd leakage && $PY -W error::ResourceWarning -m unittest discover -s test ) || fail=1
  say "depth — unit"
  ( cd depth && $PY -W error::ResourceWarning -m unittest discover -s test ) || fail=1
  # The client had no tests, and it is the module that produced BOTH retracted
  # findings — a wrong base path, then a wrong body format. Its tests are offline
  # and check that we ask correctly, including that the encrypted-endpoint set
  # still matches the v5.6 reference rather than a memory of it.
  say "cleanverse — unit"
  ( cd cleanverse && $PY -W error::ResourceWarning -m unittest discover -s test ) || fail=1
  say "cleanverse — crypto selftest"
  ( $PY cleanverse/crypto.py selftest ) || fail=1
  say "register — unit"
  ( cd register && $PY -W error::ResourceWarning -m unittest discover -s test ) || fail=1
  say "register — user acceptance"
  ( cd register && ./test/user-acceptance.sh ) || fail=1
  # The Register is the only surface a stranger reads, so a functional pass is
  # not enough: it has to survive being looked at. This drives every page at two
  # widths in both themes and fails on overflow, collision, contrast, undersized
  # tap targets and broken interaction. It needs a served copy of the site.
  if [ -d register/site ]; then
    say "register — visual"
    # A dedicated port, so a register-serve left running from earlier does not
    # get torn down by the test run, and a stale server from an older build can
    # never be the thing that gets graded.
    ( cd register || exit 1
      $PY -m http.server "$REGISTER_QA_PORT" --directory site >/dev/null 2>&1 &
      srv=$!
      trap 'kill "$srv" 2>/dev/null' EXIT
      for _ in 1 2 3 4 5 6 7 8 9 10; do
        $PY -c "import socket,sys; s=socket.socket();
sys.exit(0 if s.connect_ex(('127.0.0.1',$REGISTER_QA_PORT))==0 else 1)" && break
        sleep 1
      done
      $PY visual_qa.py --base "http://127.0.0.1:$REGISTER_QA_PORT" ) || fail=1
  else
    printf '\n  SKIPPED register visual QA: register/site not built '
    printf '(run ./run.sh register) — this is a gap, not a pass\n'
    fail=1
  fi
  # The deck is a judge-facing artifact and was never in the gate. It fitted its
  # pages and cleared contrast while its headline slide read 218 tokens / 185
  # permissioned / 44 implementations / 16 at Stage 0 against a register that had
  # moved to 292 / 259 / 48 / 24 — the most prominent numbers in the deck were the
  # only ones nothing checked. And the PDF, which is what actually gets sent, had
  # drifted a day behind deck.html.
  # Rendering is not working. Visual QA passed every page while the flagship feature
  # was broken for everyone but us: the index shipped an RPC default of
  # 127.0.0.1:8546 and a ledger address that was never deployed, so a visitor's first
  # click hit their own localhost and the table said "No decisions recorded" — an
  # unanswered question dressed as an answer, on the one project that exists to say
  # those are different. This drives the live product as a judge does.
  say "qa — judge walkthrough of the live product"
  $PY qa/judge.py || fail=1

  say "brand — deck fit, contrast and figures"
  $PY brand/check_deck.py || fail=1
  $PY brand/build_deck.py --check || fail=1

  if command -v forge >/dev/null 2>&1; then
    say "contracts — forge"
    ( cd contracts && forge test ) || fail=1

    # The fork suite is the only place anything is checked against the LIVE
    # Cleanverse registry; every other contract test runs against a mock we wrote
    # and therefore only proves we are self-consistent. Without --fork-url it
    # calls vm.skip and forge exits 0, so for a long time the gate printed a green
    # line while an entire file tested nothing. When it was finally run, 4 of 13
    # tests failed: the credential the suite hardcoded as "the hole" had been
    # edited in place on chain.
    #
    # So it runs here, with the fork, and a skip is a gap rather than a pass.
    # Matched by CONTRACT name, not file name: the second fork suite lives in
    # Eligibility.t.sol, so a path match covered one of the two and the other went
    # on reporting vacuous passes.
    say "contracts — forge, forked against live Cleanverse"
    local fout
    fout=$( cd contracts && forge test --match-contract 'Fork' \
              --fork-url "$MONAD_RPC" 2>&1 )
    printf '%s\n' "$fout"
    if printf '%s' "$fout" | grep -qE "[1-9][0-9]* skipped"; then
      printf '\n  SKIPPED the live fork suite — it reports a skip, which means it\n'
      printf '  measured nothing. That is a gap, not a pass.\n'
      fail=1
    elif ! printf '%s' "$fout" | grep -q "0 failed"; then
      fail=1
    fi
  else
    printf '\n  SKIPPED contracts: forge not installed (this is a gap, not a pass)\n'
    fail=1
  fi
  echo
  printf 'GATE-END %s\n' "$runid"
  [ $fail -eq 0 ] && printf '\033[32m  ALL SUITES PASSED\033[0m\n' \
                  || printf '\033[31m  SOMETHING FAILED — do not publish from this build\033[0m\n'
  return $fail
}

# The gate records what it ran. Test totals used to be typed into the README,
# SUBMISSION.md and the proof deck's builder independently, and they disagreed —
# the proof deck advertised "405 checks passing / 134 tokens measured" for two days
# after the register had moved to 292 tokens, because a number typed into a builder
# cannot notice that the thing it describes has changed.
#
# Totals are recorded only from a log that says ALL SUITES PASSED, so a green count
# can never come from a red run.
cmd_test(){
  # A per-run log. Two gates once wrote .gate.log simultaneously and the totals
  # recorder read the interleaved result as a complete run: 63 unit tests across 2
  # suites instead of 324 across 12, stamped as passing because the success banner
  # was in the tail. .gate.log is still written as a stable path for humans, but the
  # totals are read from the private copy that only this run touched.
  local log=".gate-$$.log"
  _run_suites 2>&1 | tee "$log"
  local st=${PIPESTATUS[0]}
  cp -f "$log" .gate.log 2>/dev/null
  if [ "$st" -eq 0 ]; then
    $PY tools/gate_totals.py "$log" || { rm -f "$log"; return 1; }
  fi
  rm -f "$log"
  return "$st"
}

# ------------------------------------------------------------------ fork
cmd_fork(){
  need anvil; need cast
  kill_proc "anvil --fork-url" anvil.exe; sleep 2
  nohup anvil --fork-url "$MONAD_RPC" --port "$FORK_PORT" --silent >/dev/null 2>&1 &
  printf '  forking %s on :%s …\n' "$MONAD_RPC" "$FORK_PORT"
  for _ in $(seq 1 45); do
    cast block-number --rpc-url "$FORK" >/dev/null 2>&1 && break
    sleep 1
  done
  cast block-number --rpc-url "$FORK" >/dev/null 2>&1 \
    || die "fork never came up — check network access to $MONAD_RPC"
  printf '  fork ready at block %s\n' "$(cast block-number --rpc-url "$FORK")"
}

cmd_scan(){ cmd_fork; say "scan"
  ( cd probe && $PY scan.py --chain monad --rpc "$FORK" --workers 4 --fabricate ); }

# Eligibility reach for a holder. Defaults to the live A-Token and a known tier-20
# holder so the command is runnable with no arguments; override with REACH_TOKEN /
# REACH_HOLDER / REACH_SIZE.
cmd_reach(){ cmd_fork; say "exit reach"
  ( cd exit && $PY reach.py \
      --token  "${REACH_TOKEN:-0xaC0893567D43C3E7e6e35a72803df05416C1f20D}" \
      --holder "${REACH_HOLDER:-0x03681955065AF6EA51660dd63e7634fd0dE4d0a8}" \
      --size   "${REACH_SIZE:-1000000}" \
      --rpc    "$FORK" ); }

cmd_conform(){ cmd_fork; say "ERC-3643 conformance — every A-Token"
  ( cd conformance && $PY sweep.py --chain monad --rpc "$FORK" ); }

# Full history where the chain serves it. Monad serves no historical state and caps
# eth_getLogs at 100 blocks, so it gets a bounded window and the tool refuses the
# zero claim there — which is the correct output, not a failure.
cmd_dig(){ say "refusal archaeology"
  ( cd archaeology && $PY dig.py --chain "${DIG_CHAIN:-base}"       --rpc "${DIG_RPC:-https://sepolia.base.org}" --workers 12       --out "dig-${DIG_CHAIN:-base}.json" ); }

cmd_watch(){ say "dead-man indexer"
  ( cd heartbeat && $PY watch.py --chain "${WATCH_CHAIN:-monad}" --observe --report ); }

cmd_cycles(){ say "circularity"
  ( cd circularity && $PY cycles.py --chain "${CYC_CHAIN:-monad}" --workers 10       --out "cycles-${CYC_CHAIN:-monad}.json" ); }

# Needs the fork: fabricating balance is what lets sizes ABOVE the real holding be
# probed, and without that no ceiling above it is discoverable.
cmd_rights(){ cmd_fork; say "sentinel — holder rights by size"
  ( cd sentinel && $PY rights.py       --token  "${RIGHTS_TOKEN:-0xaC0893567D43C3E7e6e35a72803df05416C1f20D}"       --holder "${RIGHTS_HOLDER:-0x03681955065AF6EA51660dd63e7634fd0dE4d0a8}"       --receiver "${RIGHTS_RECV:-0xBe58C5eE13bE6a4aD8C9735c10a2967ED528CfBB}"       --rpc "$FORK" --fabricate --out rights-latest.json ); }

# Read-only, so it runs against the live node: fork state can carry fabricated
# balances from an earlier run and those must never reach a published holding.
cmd_leak(){ say "leakage map"
  ( cd leakage && $PY routes.py       --token "${LEAK_TOKEN:-0xaC0893567D43C3E7e6e35a72803df05416C1f20D}"       --chain "${LEAK_CHAIN:-monad}" --out routes-latest.json ); }

# Base only, deliberately: depth needs the holder set, the holder set needs Transfer
# history, and Monad serves none. The tool exits 5 there rather than guess.
cmd_depth(){ say "claim-graph depth"
  ( cd depth && $PY graph.py --chain "${DEPTH_CHAIN:-base}"       --rpc "${DEPTH_RPC:-https://sepolia.base.org}" --workers 8       --out "depth-${DEPTH_CHAIN:-base}.json" ); }

cmd_archive(){ say "archive capture"; ( cd archive && $PY capture.py --workers 6 ); }

cmd_verify(){ say "archive integrity"; ( cd archive && $PY diff.py --verify ); }

cmd_ui(){
  kill_proc "http.server $UI_PORT" python.exe; sleep 1
  # One source of truth for the refusal lexicon. Copied, never hand-maintained, so
  # the UI cannot drift from what the prober and the contracts mean by a selector.
  cp probe/lexicon.json ui/lexicon.json
  ( cd ui && nohup $PY -m http.server "$UI_PORT" --bind 127.0.0.1 >/dev/null 2>&1 & )
  sleep 2
  printf '  UI at http://127.0.0.1:%s/index.html\n' "$UI_PORT"
}

# Full loop on a LOCAL FORK. Nothing is spent, nothing is broadcast to a real network.
cmd_demo(){
  need forge; cmd_fork
  say "deploy RefusalLedger"
  ( cd contracts && forge script script/Deploy.s.sol --rpc-url "$FORK" \
      --broadcast --private-key "$DEV_KEY" ) >/tmp/plumb-deploy.log 2>&1
  local ledger
  ledger=$(grep -oE "deployed at: 0x[0-9a-fA-F]{40}" /tmp/plumb-deploy.log | tail -1 | awk '{print $3}')
  [ -n "$ledger" ] || { tail -20 /tmp/plumb-deploy.log; die "deploy failed"; }
  printf '  ledger: %s\n' "$ledger"

  say "scan"
  ( cd probe && $PY scan.py --chain monad --rpc "$FORK" --workers 4 --fabricate | tail -7 )

  say "publish decisions on-chain (allows AND refusals)"
  ( cd probe && $PY publish.py --results results/scan-monad.json --ledger "$ledger" \
      --rpc "$FORK" --private-key "$DEV_KEY" --block-seen 0 | tail -4 )

  say "read it back"
  printf '  total on-chain decisions : %s\n' "$(cast call "$ledger" "total()(uint256)" --rpc-url "$FORK")"
  printf '  refused for NoAPass      : %s\n' \
    "$(cast call "$ledger" "idsBySelector(bytes4)(uint256[])" 0xa6725971 --rpc-url "$FORK" | tr -d '\n' | head -c 90)"

  cmd_ui
  printf '\n  paste this ledger address into the UI: \033[1m%s\033[0m\n' "$ledger"
}

cmd_preflight(){ ( cd contracts && ./script/preflight.sh ); }
cmd_deploy(){    ( cd contracts && ./script/preflight.sh --deploy ); }

cmd_clean(){
  kill_proc "anvil --fork-url" anvil.exe
  kill_proc "http.server $UI_PORT" python.exe
  rm -rf contracts/out contracts/cache contracts/broadcast
  rm -f probe/results/scan-*-partial*.json
  find . -name __pycache__ -type d -prune -exec rm -rf {} + 2>/dev/null
  echo "  stopped background processes, removed build artifacts"
  echo "  archive/store and archive/index.jsonl are NEVER cleaned — that history"
  echo "  cannot be regenerated"
}

# ------------------------------------------------------------- the register
# Every tool's output joined into one table, graded on the stage ladder, and
# rendered to a static site. Order matters: implementations must be grouped
# before the register is built, or every row reports its coverage as unknown.
cmd_register(){
  say "grouping tokens by implementation"
  $PY register/implementations.py --out register/implementations.json || return 1
  say "assembling the register"
  $PY register/build_register.py --out register/register.json || return 1
  say "rendering the site"
  $PY register/render.py --data register/register.json --out register/site || return 1
  say "generating audit records"
  $PY register/audit.py --data register/register.json --out register/site || return 1
  say "rendering the one-page summary"
  # This also verifies every headline figure against register.json. The organisers
  # said judges score primarily on the one-pager, so a stale number in it is the
  # most expensive stale number in the project.
  $PY register/summary.py --out register/site || return 1
  echo
  echo "  serve it with:  ./run.sh register-serve"
}

# One immutable, chain-anchored record of the register as it is right now.
# Deliberately separate from `register`: rebuilding is cheap and repeatable,
# but appending to an append-only archive is not undoable, so it never happens
# as a side effect of a build.
cmd_register_snapshot(){
  $PY register/snapshots.py take "$@" || return 1
  $PY register/snapshots.py verify
}

# The whole chain, in the order the data actually depends on. This is what a
# scheduler runs: measure, group, assemble, record, render, publish, verify.
# Nothing here is interactive and every step fails loudly.
cmd_register_daily(){
  say "sweeping every chain"
  ( cd conformance && $PY sweep.py --chain monad --out results-monad.json ) || return 1
  ( cd conformance && $PY sweep.py --chain base  --out results-base.json )  || return 1
  say "grading the ruler against live data"
  $PY conformance/selfcheck.py --out conformance/selfcheck.json || return 1
  cmd_register || return 1
  # --only-if-changed keeps the archive meaningful: a day where nothing moved
  # adds no record, so "changed" never has to compete with 300 identical rows.
  cmd_register_snapshot --only-if-changed || return 1
  say "re-rendering with the new snapshot in the history"
  $PY register/render.py --data register/register.json --out register/site || return 1
  cmd_register_publish
}

cmd_register_serve(){
  [ -d register/site ] || { echo "  register/site not built — run ./run.sh register"; return 1; }
  echo "  http://127.0.0.1:$REGISTER_PORT"
  $PY -m http.server "$REGISTER_PORT" --directory register/site
}

# The deployed site is served from ui/, so The Register is copied in as ui/register.
# It is generated, never edited there, and never committed — the source of truth is
# register/site, which is itself generated from register.json.
cmd_register_publish(){
  [ -d register/site ] || { echo "  register/site not built — run ./run.sh register"; return 1; }

  # A build that failed its own figure check must not reach the public URL.
  # `register` returned 1 on a stale number and `register-publish` shipped the
  # site anyway, because publishing never asked whether the build was good — the
  # exact gap that lets a known-bad artifact go live.
  say "re-checking the build before publishing"
  $PY register/summary.py --check >/dev/null 2>&1 || {
    printf '[31m  REFUSING to publish: the one-page summary carries a figure
'
    printf '  that no longer matches register.json. Run:
'
    printf '    python register/summary.py --check[0m
'
    return 1
  }
  $PY register/audit.py --data register/register.json --out register/site >/dev/null || return 1

  # The proof deck is linked from the README and served from ui/, and its figures
  # come from register.json and the gate's own totals. It shipped "405 checks
  # passing / 134 tokens measured" for two days after the register reached 292,
  # because the builder wrote proof/ and the internet served a hand-made copy in
  # ui/. It is rebuilt here so the deployed copy cannot lag its source.
  #
  # It cannot live in `test`: its check counts come FROM that run, so the gate
  # would have to finish before the page it validates could be built.
  say "rebuilding the proof deck from register.json and the gate totals"
  $PY proof/build.py >/dev/null || return 1

  # "Every flow, proven" — the page that replaces the video. It re-reads every
  # transaction receipt from chain and refuses to build if one is missing or is not
  # status 0x1, so it cannot publish a claim it could not verify a moment earlier.
  say "rebuilding the flow-proof page and re-confirming every receipt"
  $PY proof/build_flows.py >/dev/null || return 1

  say "syncing register into the deployed tree"
  rm -rf ui/register
  cp -r register/site ui/register
  local n; n=$(find ui/register -name '*.html' | wc -l | tr -d ' ')
  echo "  ui/register — $n pages"

  say "deploying"
  # The CLI writes progress to stderr and a JSON result to stdout, so the URL
  # has to be parsed out rather than tailed off the last line.
  local out url
  out=$( cd ui && vercel --prod --yes 2>/dev/null )
  url=$(printf '%s' "$out" | $PY -c '
import json,re,sys
raw = sys.stdin.read()
try:
    d = json.loads(raw)
    print(d.get("deployment", {}).get("url") or d.get("url") or "")
except ValueError:
    m = re.findall(r"https://[a-z0-9.-]+\.vercel\.app", raw)
    print(m[-1] if m else "")
')
  case "$url" in
    https://*) echo "  $url" ;;
    *.vercel.app) url="https://$url"; echo "  $url" ;;
    *) echo "  deploy returned no URL — not aliasing"; printf '%s\n' "$out" | tail -5
       return 1 ;;
  esac

  # PLUMB_ALIAS was assigned by hand and does not follow new deployments the way
  # the project's own *-olive alias does. Re-pointing it is part of publishing,
  # not a separate thing to remember: forgetting it leaves the public URL
  # serving an older build while every local check passes.
  say "pointing $PLUMB_ALIAS at this deployment"
  ( cd ui && vercel alias set "$url" "$PLUMB_ALIAS" ) || return 1

  say "verifying the live site"
  $PY register/verify_live.py --base "https://$PLUMB_ALIAS"
}

case "${1:-help}" in
  test)    cmd_test ;;
  register)          cmd_register ;;
  register-serve)    cmd_register_serve ;;
  register-publish)  cmd_register_publish ;;
  register-snapshot) shift; cmd_register_snapshot "$@" ;;
  register-daily)    cmd_register_daily ;;
  scan)    cmd_scan ;;
  reach)   cmd_reach ;;
  conform) cmd_conform ;;
  dig)     cmd_dig ;;
  watch)   cmd_watch ;;
  cycles)  cmd_cycles ;;
  rights)  cmd_rights ;;
  leak)    cmd_leak ;;
  depth)   cmd_depth ;;
  archive) cmd_archive ;;
  verify)  cmd_verify ;;
  fork)    cmd_fork ;;
  ui)      cmd_ui ;;
  demo)    cmd_demo ;;
  preflight) cmd_preflight ;;
  deploy)    cmd_deploy ;;
  clean)   cmd_clean ;;
  help|*)  sed -n '3,20p' "$0" | sed 's/^# \{0,1\}//' ;;
esac
