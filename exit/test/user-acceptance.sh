#!/usr/bin/env bash
# User-acceptance checks for reach.py.
#
# The unit tests check the logic. These check what a person actually encounters:
# the CLI contract, whether the docs describe the real tool, and — the important
# one — whether the output can be misread as a liquidity claim.
#
# Runs entirely offline except where marked. Nothing is broadcast.

set -uo pipefail
cd "$(dirname "$0")/.." || exit 1
export PYTHONIOENCODING=utf-8
PY="${PY:-python}"

pass=0; fail=0
ok(){   printf '  \033[32mPASS\033[0m %s\n' "$1"; pass=$((pass+1)); }
no(){   printf '  \033[31mFAIL\033[0m %s\n' "$1"; fail=$((fail+1)); }
grp(){  printf '== %s\n' "$1"; }

# Runs reach.py, captures stdout+stderr and the exit code.
run(){ OUT=$($PY reach.py "$@" 2>&1); RC=$?; }

TOKEN=0xaC0893567D43C3E7e6e35a72803df05416C1f20D   # live A-Token, Monad
HOLDER=0x03681955065AF6EA51660dd63e7634fd0dE4d0a8  # live tier-20 holder
DEAD=http://127.0.0.1:9

grp "Invocation basics"
run --help
[ $RC -eq 0 ] && ok "--help exits 0" || no "--help exits 0 (got $RC)"
echo "$OUT" | grep -q -- "--require-bids" && ok "--help documents --require-bids" \
                                          || no "--help documents --require-bids"
echo "$OUT" | grep -qi "not liquidity" && ok "--help says reach is not liquidity" \
                                       || no "--help says reach is not liquidity"

run --token 0xnope --holder "$HOLDER"
[ $RC -eq 2 ] && ok "malformed token exits 2" || no "malformed token exits 2 (got $RC)"
run --token "$TOKEN"
[ $RC -eq 2 ] && ok "missing --holder exits 2" || no "missing --holder exits 2 (got $RC)"

grp "Guards that protect the user"
run --token "$TOKEN" --holder "$HOLDER" --rpc "$DEAD"
[ $RC -eq 4 ] && ok "dead RPC exits 4" || no "dead RPC exits 4 (got $RC)"
echo "$OUT" | grep -qi "node, not the asset" \
  && ok "dead RPC says the result would be about the node" \
  || no "dead RPC says the result would be about the node"

printf '# only a comment\n' > /tmp/reach-empty.$$.txt
run --token "$TOKEN" --holder "$HOLDER" --counterparties /tmp/reach-empty.$$.txt
[ $RC -eq 2 ] && ok "empty counterparty file exits 2" || no "empty counterparty file exits 2 (got $RC)"
echo "$OUT" | grep -qi "coverage gap" && ok "empty set is called a coverage gap, not 0 reach" \
                                      || no "empty set is called a coverage gap, not 0 reach"
rm -f /tmp/reach-empty.$$.txt

grp "The claim this tool must never make"
# A reach number appearing WITHOUT the bid-depth caveat is the failure mode that
# would repeat the industry's eight-year error. Checked against a real run.
run --token "$TOKEN" --holder "$HOLDER" --size 1000000
if [ $RC -eq 0 ]; then
  ok "live run against Monad completed"
  echo "$OUT" | grep -q "ELIGIBILITY REACH" && ok "output labels the number ELIGIBILITY REACH" \
                                            || no "output labels the number ELIGIBILITY REACH"
  echo "$OUT" | grep -q "BID DEPTH" && ok "output always carries a BID DEPTH section" \
                                    || no "output always carries a BID DEPTH section"
  echo "$OUT" | grep -q "NOT_MEASURED" && ok "bid depth is NOT_MEASURED, not silently 0" \
                                       || no "bid depth is NOT_MEASURED, not silently 0"
  echo "$OUT" | grep -q "LOWER BOUND" && ok "reach is labelled a lower bound" \
                                      || no "reach is labelled a lower bound"
  echo "$OUT" | grep -qi "negative control" && ok "the negative control is shown to the reader" \
                                            || no "the negative control is shown to the reader"
  echo "$OUT" | grep -qi "correctly refused" && ok "negative control was refused on live state" \
                                             || no "negative control was refused on live state"
  # The word 'liquidity' must never appear as a description of our own output.
  if echo "$OUT" | grep -qi "liquidity"; then
    no "output uses the word 'liquidity' about its own number"
  else
    ok "output never calls its own number liquidity"
  fi
else
  no "live run against Monad completed (exit $RC) — network required for this group"
fi

grp "--require-bids refuses to let reach stand in for an exit"
run --token "$TOKEN" --holder "$HOLDER" --require-bids
[ $RC -eq 5 ] && ok "--require-bids exits 5 when no bid was measured" \
              || no "--require-bids exits 5 when no bid was measured (got $RC)"

grp "JSON output contract"
run --token "$TOKEN" --holder "$HOLDER" --json
if [ $RC -eq 0 ]; then
  echo "$OUT" | $PY -c "
import json,sys
d=json.load(sys.stdin)
need=['token','holder','reach','bid_depth','verdict','verdict_plain',
      'negative_control','counterparties','measures','blocked_by_rule']
missing=[k for k in need if k not in d]
assert not missing, 'missing keys: %s' % missing
assert d['reach']['checked'] >= 0
assert 'ELIGIBILITY REACH ONLY' in d['measures']
assert d['bid_depth']['state'] != 'MEASURED'
" 2>/dev/null && ok "JSON carries every documented key" || no "JSON carries every documented key"
else
  no "JSON run completed (exit $RC)"
fi

grp "README describes the real tool"
if [ -f README.md ]; then
  ok "exit/README.md exists"
  grep -q "reach.py" README.md && ok "README names reach.py" || no "README names reach.py"
  # Every exit code the README documents must be one the CLI can actually return.
  for code in 0 2 4 5; do
    grep -qE "^\| \`$code\`" README.md && ok "README documents exit code $code" \
                                       || no "README documents exit code $code"
  done
  grep -qi "not liquidity" README.md && ok "README states reach is not liquidity" \
                                     || no "README states reach is not liquidity"
else
  no "exit/README.md exists"
fi

grp "Reuse, not re-derivation"
# Two independent revert decoders would eventually disagree about what a selector
# means, and the whole product rests on that decoding being right exactly once.
grep -q "from scan import" reach.py && ok "reach.py reuses the prober's decoder" \
                                    || no "reach.py reuses the prober's decoder"
grep -q "decode_refusal" reach.py && ok "refusals go through the shared lexicon" \
                                  || no "refusals go through the shared lexicon"

printf '\n== RESULT\n  %d passed, %d failed\n' "$pass" "$fail"
[ "$fail" -eq 0 ]
