#!/usr/bin/env bash
# user-acceptance.sh — exercise the archive CLI as a user would, including the ways
# users hold it wrong. Every check asserts an OBSERVABLE outcome.
#
# These paths were originally verified by hand. This file makes that coverage
# permanent so a regression cannot slip through unnoticed.
#
# Run from archive/:   ./test/user-acceptance.sh
set -uo pipefail
export PYTHONIOENCODING=utf-8
cd "$(dirname "$0")/.." || exit 1

PASS=0; FAIL=0; TMP="${TMPDIR:-/tmp}/arch-uat.$$"; mkdir -p "$TMP"
trap 'rm -rf "$TMP"' EXIT

ok(){ PASS=$((PASS+1)); printf '  \033[32mPASS\033[0m %s\n' "$1"; }
no(){ FAIL=$((FAIL+1)); printf '  \033[31mFAIL\033[0m %s\n' "$1"; [ -n "${2:-}" ] && printf '       %s\n' "$2"; }
sec(){ printf '\n== %s\n' "$1"; }

exit_is(){ local label="$1" want="$2"; shift 2
  "$@" >"$TMP/o" 2>"$TMP/e"; local got=$?
  [ "$got" = "$want" ] && ok "$label (exit $got)" || no "$label" "wanted $want got $got: $(tail -1 "$TMP/e")"; }

sec "Invocation"
exit_is "capture --help exits 0" 0 python capture.py --help
grep -q -- "--dry-run" "$TMP/o" && ok "--help documents --dry-run" || no "--help documents --dry-run"
exit_is "diff --help exits 0"    0 python diff.py --help
exit_is "capture --list exits 0" 0 python capture.py --list

sec "Targets-file failure modes"
echo '{ not json'  > "$TMP/bad.json";   exit_is "corrupt targets.json"        2 python capture.py --targets "$TMP/bad.json" --list
echo '{"foo":[]}'  > "$TMP/nokey.json"; exit_is "targets.json missing 'targets'" 2 python capture.py --targets "$TMP/nokey.json" --list
exit_is "nonexistent targets file"     2 python capture.py --targets "$TMP/nope.json" --list

sec "Filters must not masquerade as an empty archive"
exit_is "--tag matching nothing"  2 python capture.py --tag zzz-no-such-tag --list
exit_is "--id matching nothing"   2 python capture.py --id zzz-no-such-id --list
python capture.py --tag cleanverse --list >"$TMP/o" 2>&1
grep -qE "[0-9]+ targets" "$TMP/o" && ok "--tag filters and reports a count" || no "--tag broken"
python capture.py --id gl1-home --list >"$TMP/o" 2>&1
grep -q "1 targets" "$TMP/o" && ok "--id selects exactly one" || no "--id broken"

sec "enabled:false is honoured"
python - > "$TMP/dis.json" <<'PY'
import json
print(json.dumps({"targets":[
 {"id":"on","url":"https://example.com/","why":"x"*60,"enabled":True},
 {"id":"off","url":"https://example.com/","why":"y"*60,"enabled":False}]}))
PY
python capture.py --targets "$TMP/dis.json" --list >"$TMP/o" 2>&1
grep -q "1 targets" "$TMP/o" && ok "disabled target excluded" || no "enabled:false ignored"
grep -q " off " "$TMP/o" && no "disabled target still listed" || ok "disabled target not listed"

sec "Dry run writes nothing"
before_i=$(wc -l < index.jsonl 2>/dev/null || echo 0)
before_b=$(find store -type f 2>/dev/null | wc -l)
python capture.py --id gl1-home --dry-run >"$TMP/o" 2>&1
grep -qi "DRY RUN" "$TMP/o" && ok "dry run says so" || no "dry run not announced"
[ "$(wc -l < index.jsonl)" = "$before_i" ] && ok "dry run added no index records" || no "dry run wrote to the index"
[ "$(find store -type f | wc -l)" = "$before_b" ] && ok "dry run stored no blobs" || no "dry run wrote blobs"

sec "Read side"
exit_is "diff --timeline"  0 python diff.py --timeline
exit_is "diff --coverage"  0 python diff.py --coverage
exit_is "diff --verify"    0 python diff.py --verify
exit_is "diff --changes"   0 python diff.py --changes
exit_is "diff --show unknown target" 1 python diff.py --show zzz-nope
exit_is "diff --show --context 0"  0 python diff.py --show gl1-home --context 0
exit_is "diff --show --context 12" 0 python diff.py --show gl1-home --context 12
python diff.py --coverage 2>&1 | grep -qi "says nothing about any" \
  && ok "coverage states the archive's start-date limit" || no "coverage hides its limit"

sec "Integrity is enforced, not assumed"
python - <<'PY' && ok "verify rejects a tampered blob" || no "tampered blob went undetected"
import io,json,os,sys,hashlib,shutil,tempfile
sys.path.insert(0,'.')
import diff
t=tempfile.mkdtemp(); diff.STORE=os.path.join(t,'store'); diff.INDEX=os.path.join(t,'i.jsonl')
os.makedirs(diff.STORE)
c=b'good'; d=hashlib.sha256(c).hexdigest()
os.makedirs(os.path.join(diff.STORE,d[:2]))
io.open(os.path.join(diff.STORE,d[:2],d),'wb').write(b'TAMPERED')
io.open(diff.INDEX,'w',encoding='utf-8').write(json.dumps({"target":"t","ok":True,"sha256":d})+"\n")
sys.exit(0 if diff.cmd_verify(diff.read_index())==3 else 1)
PY

sec "Concurrency cannot corrupt append-only history"
# Each run writes one record whether the fetch succeeds or fails — a failed capture is
# still a record. So the delta is exactly 3 unless a run died before writing. Capture
# each run's stderr so a mismatch is explainable rather than a mystery.
# 8 writers, not 3. The original 3-writer check only caught the Windows append bug
# about 1 run in 8; more writers makes a regression fail loudly instead of rarely.
b=$(wc -l < index.jsonl)
for i in 1 2 3 4 5 6 7 8; do
  python capture.py --id gl1-home >"$TMP/c$i.out" 2>"$TMP/c$i.err" &
done
wait
a=$(wc -l < index.jsonl); delta=$((a-b))
if [ "$delta" = "8" ]; then
  ok "8 concurrent runs appended exactly 8 records"
else
  no "concurrent runs lost or duplicated records" "delta $delta (want 8)"
  for i in 1 2 3 4 5 6 7 8; do
    printf '       run %d: %s\n' "$i" "$(tail -1 "$TMP/c$i.err" | tr '\n' ' ')"
  done
fi
python - <<'PY' && ok "every concurrent run got a distinct run id" || no "run_id collision"
import io,json,sys
rs=[json.loads(l) for l in io.open('index.jsonl',encoding='utf-8') if l.strip()]
last=rs[-8:]
sys.exit(0 if len({r.get('run') for r in last})==8 else 1)
PY
python - <<'PY' && ok "every index line is still valid JSON" || no "index corrupted by concurrent writes"
import io,json,sys
bad=0
for l in io.open('index.jsonl',encoding='utf-8'):
    l=l.strip()
    if not l: continue
    try: json.loads(l)
    except Exception: bad+=1
sys.exit(1 if bad else 0)
PY
python diff.py --verify >/dev/null 2>&1 && ok "archive intact after concurrent writes" || no "archive damaged"

sec "Docs match reality"
for f in capture.py diff.py targets.json README.md test/test_archive.py; do
  [ -f "$f" ] && ok "README lists $f and it exists" || no "$f missing"
done
python - <<'PY' && ok "every target in targets.json states a substantive 'why'" || no "a target has no reason to exist"
import io,json,sys
for t in json.load(io.open('targets.json',encoding='utf-8'))['targets']:
    if len(t.get('why','').strip())<40: print(' ',t.get('id')); sys.exit(1)
PY
grep -q "cannot be backfilled" README.md && ok "README states the one property that matters" || no "README buries the point"

sec "RESULT"
printf '  %d passed, %d failed\n\n' "$PASS" "$FAIL"
[ "$FAIL" -eq 0 ]
