#!/usr/bin/env bash
# user-acceptance.sh — exercise the CLI exactly as a user would, including the
# ways users hold it wrong. Every check asserts an OBSERVABLE outcome, not just
# "it didn't crash".
#
# Run from probe/:   ./test/user-acceptance.sh
set -uo pipefail
export PYTHONIOENCODING=utf-8
cd "$(dirname "$0")/.." || exit 1

PASS=0; FAIL=0; TMP="${TMPDIR:-/tmp}/uat.$$"; mkdir -p "$TMP"
trap 'rm -rf "$TMP"' EXIT

ok(){ PASS=$((PASS+1)); printf '  \033[32mPASS\033[0m %s\n' "$1"; }
no(){ FAIL=$((FAIL+1)); printf '  \033[31mFAIL\033[0m %s\n' "$1"; [ -n "${2:-}" ] && printf '       %s\n' "$2"; }
sec(){ printf '\n== %s\n' "$1"; }

exit_is(){ # label, want, cmd...
  local label="$1" want="$2"; shift 2
  "$@" >"$TMP/o" 2>"$TMP/e"; local got=$?
  [ "$got" = "$want" ] && ok "$label (exit $got)" || no "$label" "wanted exit $want, got $got: $(tail -1 "$TMP/e")"
}

# ---------------------------------------------------------------- basics
sec "Invocation basics"
exit_is "--help exits 0"            0 python scan.py --help
grep -q -- "--fabricate" "$TMP/o" && ok "--help documents --fabricate" || no "--help documents --fabricate"
grep -q -- "--limit" "$TMP/o"      && ok "--help documents --limit"     || no "--help documents --limit"

exit_is "unknown chain exits 2"     2 python scan.py --chain nosuchchain
grep -qi "pass --rpc" "$TMP/e" && ok "unknown chain tells user how to fix it" || no "unknown chain gives actionable message"

exit_is "unknown flag exits 2"      2 python scan.py --chain monad --bogus

# ---------------------------------------------------------------- guards
sec "Guards that protect the user"
exit_is "--fabricate w/o fork exits 3" 3 python scan.py --chain monad --limit 1 --fabricate
grep -qi "anvil --fork-url" "$TMP/e" && ok "fabricate error prints the exact fix command" || no "fabricate error is actionable"

exit_is "dead RPC exits 4" 4 python scan.py --chain monad --rpc http://127.0.0.1:9 --limit 1 --out "$TMP/dead.json"
grep -qi "not a finding\|not usable" "$TMP/e" && ok "dead RPC warns the result is unusable" || no "dead RPC warns result is unusable"

# the bug that silently destroyed a full scan
sec "Partial runs must not destroy full ones"
FULL="results/scan-monad.json"
if [ -f "$FULL" ]; then
  before=$(python -c "import json,io;print(json.load(io.open('$FULL',encoding='utf-8'))['scanned'])")
  python scan.py --chain monad --limit 2 >/dev/null 2>&1
  after=$(python -c "import json,io;print(json.load(io.open('$FULL',encoding='utf-8'))['scanned'])")
  [ "$before" = "$after" ] && ok "full scan preserved ($before tokens) when --limit used" \
                           || no "--limit CLOBBERED the full scan" "was $before, now $after"
  [ -f "results/scan-monad-partial2.json" ] && ok "partial run wrote its own file" || no "partial file not created"
else
  no "no full scan on disk to protect" "run a full scan first"
fi

# ---------------------------------------------------------------- output
sec "Output contract"
python scan.py --chain monad --limit 2 --out "$TMP/out.json" >/dev/null 2>&1
python - "$TMP/out.json" <<'PY' && ok "output is valid JSON with the documented keys" || no "output shape wrong"
import json,io,sys
d=json.load(io.open(sys.argv[1],encoding='utf-8'))
for k in ("chain","rpc","scanned","verdicts","unknown_selectors","results"): assert k in d, k
assert isinstance(d["results"],list) and d["results"]
r=d["results"][0]
for k in ("chain","symbol","token","verdict"): assert k in r, k
assert r["verdict"] in {"ENFORCING","DECORATIVE","GATE_NOT_OBSERVABLE","NO_SUPPLY","UNREACHABLE","ERROR"}, r["verdict"]
PY

python - "$TMP/out.json" <<'PY' && ok "no DECORATIVE verdict without a passing positive control" || no "INVARIANT VIOLATED in real output"
import json,io,sys
d=json.load(io.open(sys.argv[1],encoding='utf-8'))
for r in d["results"]:
    if r["verdict"]=="DECORATIVE":
        assert r["vectors"]["V1_positive_control"]["outcome"]=="ALLOWED", r["symbol"]
PY

exit_is "--out to an unwritable path fails loudly" 1 \
  python scan.py --chain monad --limit 1 --out "$TMP/nodir/deep/x.json"

# ---------------------------------------------------------------- data files
sec "Data-file failure modes"
cp lexicon.json "$TMP/lex.bak"
echo '{ this is not json' > lexicon.json
python scan.py --chain monad --limit 1 --out "$TMP/x.json" >/dev/null 2>"$TMP/e"; rc=$?
cp "$TMP/lex.bak" lexicon.json
[ "$rc" != "0" ] && ok "corrupt lexicon.json fails loudly (exit $rc)" \
                 || no "corrupt lexicon.json was swallowed silently"

cp results/tokens.tsv "$TMP/tok.bak"
: > results/tokens.tsv
python scan.py --chain monad --limit 1 --out "$TMP/y.json" >"$TMP/o" 2>&1; rc=$?
cp "$TMP/tok.bak" results/tokens.tsv
grep -qi "scanning 0" "$TMP/o" && no "empty token list reported as a successful scan of 0" \
                               || ok "empty token list did not masquerade as a real scan (exit $rc)"

# ---------------------------------------------------------------- shell probe
sec "sentinel-probe.sh"
[ -x sentinel-probe.sh ] && ok "sentinel-probe.sh is executable" || no "sentinel-probe.sh not executable"
head -1 sentinel-probe.sh | grep -q '^#!' && ok "has a shebang" || no "missing shebang"
grep -q "set -" sentinel-probe.sh && ok "sets shell safety flags" || no "no set -euo"
grep -q "trap .*kill" sentinel-probe.sh && ok "cleans up its anvil on exit" || no "leaks an anvil process"
grep -q "POSITIVE CONTROL" sentinel-probe.sh && ok "documents the positive-control rule" || no "positive-control rule undocumented"
grep -qi "never a broadcast\|never the issuer" sentinel-probe.sh && ok "states the fork-local safety rule" || no "safety rule not stated"

# ---------------------------------------------------------------- docs truth
sec "README commands actually exist"
grep -q "python scan.py --chain monad" README.md && ok "README quick-start references a real command" || no "README command missing"
for f in sentinel-probe.sh scan.py lexicon.json test/test_scan.py README.md; do
  [ -f "$f" ] && ok "README lists $f and it exists" || no "README lists $f but it is missing"
done
python - <<'PY' && ok "every lexicon selector in README matches lexicon.json" || no "README lexicon table drifted from lexicon.json"
import json,io,re
lex=json.load(io.open('lexicon.json',encoding='utf-8'))
rd=io.open('README.md',encoding='utf-8').read()
for sel in [k for k in lex if k.startswith('0x')]:
    assert sel in rd, sel
    sig = lex[sel].get('signature')
    if sig:
        assert sig in rd, sel
    else:
        # An unidentified selector must be listed AND visibly unnamed in both
        # files. Silence in either one would let a real refusal look translated.
        assert lex[sel].get('kind') == 'unidentified', sel
        assert 'unidentified' in lex[sel].get('meaning','').lower(), sel
        row = [l for l in rd.splitlines() if sel in l and l.startswith('|')]
        assert row and 'unidentified' in row[0].lower(), sel
PY

# ---------------------------------------------------------------- fresh clone
sec "Fresh-clone simulation"
FRESH="$TMP/fresh"; mkdir -p "$FRESH"
cp -r scan.py lexicon.json sentinel-probe.sh test results "$FRESH"/ 2>/dev/null
( cd "$FRESH" && python -m unittest discover -s test >/dev/null 2>&1 ) \
  && ok "unit tests pass from a fresh copy" || no "tests fail outside the original directory"
( cd "$FRESH" && python scan.py --chain monad --limit 1 --out "$TMP/fresh.json" >/dev/null 2>&1 ) \
  && ok "scan runs from a fresh copy" || no "scan breaks outside the original directory"

sec "RESULT"
printf '  %d passed, %d failed\n\n' "$PASS" "$FAIL"
[ "$FAIL" -eq 0 ]
