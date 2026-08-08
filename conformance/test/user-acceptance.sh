#!/usr/bin/env bash
# User-acceptance checks for conform.py.
#
# The unit tests check the logic against a scripted node. These check the thing a
# conformance suite lives or dies on: that its published claims are traceable to the
# standard, and that a vector it could not run never renders as a pass.

set -uo pipefail
cd "$(dirname "$0")/.." || exit 1
export PYTHONIOENCODING=utf-8
PY="${PY:-python}"

pass=0; fail=0
ok(){ printf '  \033[32mPASS\033[0m %s\n' "$1"; pass=$((pass+1)); }
no(){ printf '  \033[31mFAIL\033[0m %s\n' "$1"; fail=$((fail+1)); }
grp(){ printf '== %s\n' "$1"; }

run(){ OUT=$($PY conform.py "$@" 2>&1); RC=$?; }

TOKEN=0xaC0893567D43C3E7e6e35a72803df05416C1f20D    # live Cleanverse A-Token, Monad
HOLDER=0x03681955065AF6EA51660dd63e7634fd0dE4d0a8   # live tier-20 holder
RECV=0xBe58C5eE13bE6a4aD8C9735c10a2967ED528CfBB     # live tier-20 holder

grp "Invocation basics"
run --help
[ $RC -eq 0 ] && ok "--help exits 0" || no "--help exits 0 (got $RC)"
echo "$OUT" | grep -q -- "--receiver" && ok "--help documents --receiver" \
                                      || no "--help documents --receiver"

run --token 0xnope
[ $RC -eq 2 ] && ok "malformed token exits 2" || no "malformed token exits 2 (got $RC)"
run --token "$TOKEN" --amount 0
[ $RC -eq 2 ] && ok "--amount 0 exits 2" || no "--amount 0 exits 2 (got $RC)"
run --token "$TOKEN" --rpc http://127.0.0.1:9
[ $RC -eq 4 ] && ok "dead RPC exits 4" || no "dead RPC exits 4 (got $RC)"
echo "$OUT" | grep -qi "node, not the token" && ok "dead RPC blames the node, not the token" \
                                             || no "dead RPC blames the node, not the token"

grp "The vector set is the product"
$PY -c "
import json,io,sys
d=json.load(io.open('vectors.json',encoding='utf-8'))
assert d['spec']['standard']=='ERC-3643'
assert 'eips.ethereum.org' in d['spec']['url']
assert d['spec']['retrieved']
ids=[v['id'] for v in d['vectors']]
assert len(ids)==len(set(ids)), 'duplicate vector ids'
for v in d['vectors']:
    assert v.get('spec_clause'), v['id']+' cites no clause'
    assert v['class'] in ('interface','wiring','behaviour','control'), v['id']
print(len(ids))
" >/tmp/conf-vecs.$$ 2>/dev/null \
  && ok "every vector is unique, classed, and cites an ERC-3643 clause" \
  || no "every vector is unique, classed, and cites an ERC-3643 clause"
if [ -s /tmp/conf-vecs.$$ ]; then
  N=$(cat /tmp/conf-vecs.$$)
  [ "$N" -ge 20 ] && ok "the suite carries $N vectors" || no "the suite carries only $N vectors"
fi
rm -f /tmp/conf-vecs.$$

grep -q "1.0.0" vectors.json && ok "the suite is versioned" || no "the suite is versioned"

grp "Live run against a real permissioned token"
run --token "$TOKEN" --holder "$HOLDER" --receiver "$RECV"
if [ $RC -eq 0 ] || [ $RC -eq 1 ]; then
  ok "live run completed (exit $RC)"
  echo "$OUT" | grep -q "not observable" && ok "unrunnable vectors are shown as not observable" \
                                         || no "unrunnable vectors are shown as not observable"
  echo "$OUT" | grep -q "controls: positive=PASS" && ok "the positive control passed on live state" \
                                                  || no "the positive control passed on live state"
  echo "$OUT" | grep -q "negative=PASS" && ok "the negative control passed on live state" \
                                        || no "the negative control passed on live state"
  echo "$OUT" | grep -qE "[0-9]+ of [0-9]+ vectors were executable" \
    && ok "coverage states how many vectors actually ran" \
    || no "coverage states how many vectors actually ran"
  # A FAIL must always be accompanied by the clause it derives from.
  if echo "$OUT" | grep -q "\[FAIL\]"; then
    echo "$OUT" | grep -q "spec:" && ok "every failure cites its ERC-3643 clause" \
                                  || no "every failure cites its ERC-3643 clause"
  else
    ok "no failures to cite on this token"
  fi
else
  no "live run completed (exit $RC) — network required for this group"
fi

grp "A suite that cannot run must not report conformance"
# Pointing at an address with no contract: nothing answers, so nothing may be blamed.
run --token 0x000000000000000000000000000000000000dEaD --holder "$HOLDER"
if [ $RC -eq 0 ] || [ $RC -eq 1 ] || [ $RC -eq 6 ]; then
  echo "$OUT" | grep -qE "NOTHING_OBSERVED|INCONCLUSIVE" \
    && ok "an unreachable token yields NOTHING_OBSERVED/INCONCLUSIVE, not a verdict" \
    || no "an unreachable token yields NOTHING_OBSERVED/INCONCLUSIVE, not a verdict"
  echo "$OUT" | grep -q "NON_CONFORMANT" \
    && no "an unreachable token was called non-conformant" \
    || ok "an unreachable token was NOT called non-conformant"
else
  no "empty-address run completed (exit $RC)"
fi

grp "JSON artifact is reproducible"
run --token "$TOKEN" --holder "$HOLDER" --receiver "$RECV" --json
if [ $RC -eq 0 ] || [ $RC -eq 1 ]; then
  echo "$OUT" | $PY -c "
import json,sys
d=json.load(sys.stdin)
need=['suite','suite_version','spec','token','results','tally','verdict',
      'verdict_plain','controls','controls_detail','coverage','chain_id','rpc']
missing=[k for k in need if k not in d]
assert not missing, 'missing %s' % missing
# everything needed to re-run must be in the artifact
assert d['chain_id'] and d['rpc'] and d['suite_version']
for r in d['results']:
    assert r['status'] in ('PASS','FAIL','NOT_OBSERVABLE','NOT_APPLICABLE'), r
    assert r['spec_clause']
" 2>/dev/null && ok "artifact carries everything needed to re-run and check it" \
              || no "artifact carries everything needed to re-run and check it"
else
  no "JSON run completed (exit $RC)"
fi

grp "README describes the real tool"
if [ -f README.md ]; then
  ok "conformance/README.md exists"
  grep -q "conform.py" README.md && ok "README names conform.py" || no "README names conform.py"
  grep -q "ERC-3643" README.md && ok "README names the standard" || no "README names the standard"
  for code in 0 1 2 4 6; do
    grep -qE "^\| \`$code\`" README.md && ok "README documents exit code $code" \
                                       || no "README documents exit code $code"
  done
  grep -qi "NOT_OBSERVABLE" README.md && ok "README explains NOT_OBSERVABLE" \
                                      || no "README explains NOT_OBSERVABLE"
else
  no "conformance/README.md exists"
fi

printf '\n== RESULT\n  %d passed, %d failed\n' "$pass" "$fail"
[ "$fail" -eq 0 ]
