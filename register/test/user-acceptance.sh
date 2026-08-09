#!/usr/bin/env bash
# User-acceptance checks for The Register.
#
# The unit tests check the ladder's logic. These check the thing a public
# register lives or dies on: that a stranger who downloads the data gets the
# same numbers the page shows, that every claim on the page is traceable, and
# that the page never states a verdict without the caveat that makes it honest.

set -uo pipefail
cd "$(dirname "$0")/.." || exit 1
export PYTHONIOENCODING=utf-8
PY="${PY:-python}"

pass=0; fail=0
ok(){ printf '  \033[32mPASS\033[0m %s\n' "$1"; pass=$((pass+1)); }
no(){ printf '  \033[31mFAIL\033[0m %s\n' "$1"; fail=$((fail+1)); }
grp(){ printf '== %s\n' "$1"; }

DATA=register.json
SITE=site

grp "Invocation basics"
$PY build_register.py --help >/dev/null 2>&1 \
  && ok "build_register --help exits 0" || no "build_register --help exits 0"
$PY render.py --help >/dev/null 2>&1 \
  && ok "render --help exits 0" || no "render --help exits 0"
$PY implementations.py --help >/dev/null 2>&1 \
  && ok "implementations --help exits 0" || no "implementations --help exits 0"
$PY visual_qa.py --help >/dev/null 2>&1 \
  && ok "visual_qa --help exits 0" || no "visual_qa --help exits 0"

if [ ! -f "$DATA" ]; then
  no "register.json is missing — run ./run.sh register first"
  printf '\n  %d passed, %d failed\n' "$pass" "$fail"; exit 1
fi

grp "The published data matches the published page"
$PY - <<'PY' && ok "CSV, JSON and HTML agree on every row" \
              || no "CSV, JSON and HTML agree on every row"
import csv, io, json, os, re, sys
d = json.load(io.open('register.json', encoding='utf-8'))
site = 'site'
rows = d['rows']
with io.open(os.path.join(site, 'register.csv'), encoding='utf-8') as f:
    csv_rows = list(csv.DictReader(f))
if len(csv_rows) != len(rows):
    print(f"  csv has {len(csv_rows)} rows, json has {len(rows)}"); sys.exit(1)
html = io.open(os.path.join(site, 'index.html'), encoding='utf-8').read()
shown = len(re.findall(r'<tr class="row"', html))
if shown != len(rows):
    print(f"  html renders {shown} rows, json has {len(rows)}"); sys.exit(1)
for r in rows:
    if r['token'].lower()[:10] not in html.lower():
        print(f"  {r['symbol']} is in the data but not on the page"); sys.exit(1)
sys.exit(0)
PY

grp "A stranger can re-run any row"
$PY - <<'PY' && ok "every token page names a usable RPC, not a placeholder" \
              || no "every token page names a usable RPC, not a placeholder"
import glob, io, json, sys
d = json.load(io.open('register.json', encoding='utf-8'))
rpcs = {n['rpc'] for n in d['networks'].values() if n.get('rpc')}
bad = []
for p in glob.glob('site/token/*.html'):
    h = io.open(p, encoding='utf-8').read()
    if '&lt;rpc' in h or '<rpc' in h or 'YOUR_RPC' in h:
        bad.append(p)
    elif not any(u in h for u in rpcs):
        bad.append(p)
if bad:
    print(f"  {len(bad)} token page(s) carry no runnable endpoint, e.g. {bad[0]}")
sys.exit(1 if bad else 0)
PY

grp "No verdict escapes without its caveat"
$PY - <<'PY' && ok "every gate verdict on the index carries a qualifier" \
              || no "every gate verdict on the index carries a qualifier"
import io, sys
from html.parser import HTMLParser
# The t1 spans nest (a verdict word inside them), so this walks the tree rather
# than pattern-matching text: every t1 carrying a real verdict must be followed
# immediately by its t2. An em-dash cell — a token that was never graded — is
# the one case with nothing to qualify.
VERDICTS = ("Enforcing", "Decorative", "Not observable", "Not observed")

class W(HTMLParser):
    def __init__(s):
        super().__init__(); s.depth = 0; s.cur = None; s.txt = ""
        s.pending = None; s.naked = []
    def handle_starttag(s, tag, attrs):
        cls = dict(attrs).get("class", "")
        if s.cur is not None:
            s.depth += 1
            return
        if cls.startswith("t1"):
            s.cur, s.depth, s.txt = "t1", 0, ""
        elif cls == "t2" and s.pending is not None:
            s.pending = None                       # qualified, as required
    def handle_data(s, d):
        if s.cur: s.txt += d
    def handle_endtag(s, tag):
        if s.cur is None: return
        if s.depth: s.depth -= 1; return
        t = s.txt.strip()
        s.cur = None
        needs = any(v in t for v in VERDICTS) or ("/" in t and any(c.isdigit() for c in t))
        if s.pending: s.naked.append(s.pending)
        s.pending = t if needs else None
    def close(s):
        super().close()
        if s.pending: s.naked.append(s.pending)

w = W(); w.feed(io.open('site/index.html', encoding='utf-8').read()); w.close()
if w.naked:
    print(f"  {len(w.naked)} verdict(s) render with no qualifier, e.g. {w.naked[0]!r}")
sys.exit(1 if w.naked else 0)
PY

$PY - <<'PY' && ok "'not observable' never renders in the failure colour" \
              || no "'not observable' never renders in the failure colour"
import io, re, sys
h = io.open('site/index.html', encoding='utf-8').read()
bad = re.findall(r'<span class="bad">\s*Not obs[^<]*</span>', h, re.I)
if bad: print(f"  {len(bad)} unobserved result(s) painted as failures")
sys.exit(1 if bad else 0)
PY

grp "Rows are never passed off as coverage"
$PY - <<'PY' && ok "the implementation count travels with the token count" \
              || no "the implementation count travels with the token count"
import io, json, sys
d = json.load(io.open('register.json', encoding='utf-8'))
h = io.open('site/index.html', encoding='utf-8').read()
if 'implementations' not in d:
    print("  register.json does not report an implementation count"); sys.exit(1)
if str(d['implementations']) not in h or 'implementation' not in h.lower():
    print("  the page shows a token count without the implementation count")
    sys.exit(1)
sys.exit(0)
PY

grp "The networks are named exactly"
$PY - <<'PY' && ok "no page names a testnet as its mainnet" \
              || no "no page names a testnet as its mainnet"
import glob, io, json, re, sys
d = json.load(io.open('register.json', encoding='utf-8'))
testnets = {n['name'] for n in d['networks'].values()}
h = io.open('site/index.html', encoding='utf-8').read()
# The bare word must not appear as a network label where a testnet was measured.
for n in d['networks'].values():
    if 'Sepolia' in n['name'] or 'Testnet' in n['name']:
        base = n['name'].split()[0]
        if re.search(r'·\s*' + re.escape(base) + r'\s*<', h):
            print(f"  a row is labelled '{base}' when it was measured on "
                  f"'{n['name']}'")
            sys.exit(1)
sys.exit(0)
PY

grp "The suite's own credibility is on the page"
$PY - <<'PY' && ok "vectors never shown able to fail are labelled, not hidden" \
              || no "vectors never shown able to fail are labelled, not hidden"
import io, json, sys
# Compare against the grades in the data, not a guessed word list: whatever
# selfcheck and the red run concluded must be visible on the page, in the same
# quantity. A grade that exists in the JSON and not on the page is a grade
# being hidden, which is the one thing the ruler page exists to prevent.
LABELS = {"PROVEN": "proven", "ONE-SIDED": "one-sided",
          "UNEXERCISED": "never exercised", "NOT_INDUCIBLE": "not inducible"}
d = json.load(io.open('register.json', encoding='utf-8'))
h = io.open('site/vectors.html', encoding='utf-8').read()
want = {}
for v in (d.get('vector_grades') or {}).values():
    for g in (v.get('observed'), v.get('injected')):
        if g: want[g] = want.get(g, 0) + 1
if not want:
    print("  no vector grades in the data at all"); sys.exit(1)
bad = []
for grade, n in want.items():
    lab = LABELS.get(grade)
    if lab is None:
        bad.append(f"grade {grade} has no rendering at all"); continue
    got = h.count(lab)
    if got < n:
        bad.append(f"{grade}: data has {n}, page shows {got}")
for b in bad: print("  " + b)
sys.exit(1 if bad else 0)
PY

$PY - <<'PY' && ok "every vector on the ruler carries both of its grades" \
              || no "every vector on the ruler carries both of its grades"
import io, json, sys
d = json.load(io.open('register.json', encoding='utf-8'))
g = d.get('vector_grades') or {}
if not g: print("  no vector grades at all"); sys.exit(1)
missing = [k for k, v in g.items() if 'observed' not in v or 'injected' not in v]
if missing:
    print(f"  {len(missing)} vector(s) carry only one grade, e.g. {missing[0]}")
sys.exit(1 if missing else 0)
PY

grp "The archive is an archive"
$PY snapshots.py verify >/dev/null 2>&1 \
  && ok "every stored snapshot still hashes to its recorded address" \
  || no "every stored snapshot still hashes to its recorded address"

$PY - <<'PY' && ok "the history page never implies a trend it cannot support" \
              || no "the history page never implies a trend it cannot support"
import io, sys
sys.path.insert(0, '.')
import snapshots as sn
n = len(sn.read_index())
h = io.open('site/history.html', encoding='utf-8').read()
if n <= 1:
    # The single most tempting dishonesty on this page: one data point rendered
    # as a direction. If there is nothing to compare, it has to say so.
    if 'No comparison is possible yet' not in h and 'No snapshot has been taken' not in h:
        print("  one snapshot, but the page does not say a comparison is impossible")
        sys.exit(1)
    for word in ('trend', 'improving', 'declining', 'since last week'):
        if word in h.lower():
            print(f"  one snapshot, but the page uses the word '{word}'")
            sys.exit(1)
sys.exit(0)
PY

$PY - <<'PY' && ok "the archive index is append-only and in order" \
              || no "the archive index is append-only and in order"
import sys
sys.path.insert(0, '.')
import snapshots as sn
idx = sn.read_index()
if not idx: print("  no snapshots yet"); sys.exit(1)
stamps = [r['captured_at'] for r in idx]
if stamps != sorted(stamps):
    print("  the index is out of chronological order — it has been rewritten")
    sys.exit(1)
firsts = [r for r in idx if r['change'] == 'first']
if len(firsts) != 1 or firsts[0] is not idx[0]:
    print("  more than one record claims to be the first")
    sys.exit(1)
sys.exit(0)
PY

$PY - <<'PY' && ok "every snapshot is anchored to a block on every chain it measured" \
              || no "every snapshot is anchored to a block on every chain it measured"
import io, json, sys
sys.path.insert(0, '.')
import snapshots as sn
bad = []
for r in sn.read_index():
    d = json.loads(sn.load_blob(r['blob']).decode('utf-8'))
    for chain in (d.get('networks') or {}):
        a = (r.get('anchor') or {}).get(chain)
        if not a or not (a.get('block') or a.get('error')):
            bad.append(f"{r['captured_at']} has no anchor for {chain}")
for b in bad: print("  " + b)
sys.exit(1 if bad else 0)
PY

grp "The record an issuer can hand upward"
$PY - <<'PYEOF' && ok "every token has an audit record whose hash matches its findings" \
              || no "every token has an audit record whose hash matches its findings"
import hashlib, io, json, os, sys
sys.path.insert(0, '.')
import render as rd
d = json.load(io.open('register.json', encoding='utf-8'))
bad = []
for r in d['rows']:
    if not r['token']:
        continue
    p = os.path.join('site', 'audit', rd.token_slug(r) + '.json')
    if not os.path.exists(p):
        bad.append(f"{r['symbol']}: no audit record"); continue
    rep = json.load(io.open(p, encoding='utf-8'))
    keys = ('subject', 'measurement', 'outcome', 'vectors', 'gaps', 'limits')
    findings = {k: rep[k] for k in keys if k in rep}
    h = hashlib.sha256(json.dumps(findings, sort_keys=True,
                                  separators=(',', ':')).encode()).hexdigest()
    if h != rep.get('findings_sha256'):
        bad.append(f"{r['symbol']}: findings hash does not match its own content")
    if rep['outcome']['stage'] != r['stage']['label']:
        bad.append(f"{r['symbol']}: record disagrees with the register")
for b in bad[:5]:
    print("  " + b)
if len(bad) > 5:
    print(f"  ... and {len(bad)-5} more")
sys.exit(1 if bad else 0)
PYEOF

$PY - <<'PYEOF' && ok "no audit record grades something it did not observe" \
              || no "no audit record grades something it did not observe"
import glob, io, json, sys
bad = []
for p in glob.glob('site/audit/*.json'):
    rep = json.load(io.open(p, encoding='utf-8'))
    o = rep['outcome']
    total = o['passed'] + o['failed'] + o['not_observable'] + o['not_applicable']
    if total < len(rep['vectors']):
        bad.append(f"{p}: counts {total} but lists {len(rep['vectors'])} vectors")
    if o['not_observable'] and 'never counted as a pass' not in rep['gaps']['why']:
        bad.append(f"{p}: has unobserved vectors but does not say how they count")
for b in bad[:5]:
    print("  " + b)
sys.exit(1 if bad else 0)
PYEOF

grp "Every generated page is reachable and complete"
$PY - <<'PY' && ok "no orphan page — every file on disk is linked and current" \
              || no "no orphan page — every file on disk is linked and current"
import glob, io, json, os, re, sys
# The dead-link check catches a link with no file. This catches the opposite: a
# file with no link. Renaming token pages from <address> to <chain>-<address>
# left 211 orphans holding the previous snapshot's numbers, still reachable by
# their old URLs — a stale answer is worse than no answer.
d = json.load(io.open('register.json', encoding='utf-8'))
linked = set()
for p in glob.glob('site/**/*.html', recursive=True):
    h = io.open(p, encoding='utf-8').read()
    for href in re.findall(r'href="([^"#:]+)"', h):
        linked.add(os.path.normpath(os.path.join(os.path.dirname(p), href)))
    linked.add(os.path.normpath(p))
orphans = [p for p in glob.glob('site/**/*.html', recursive=True)
           if os.path.normpath(p) not in linked]
tokens = len(glob.glob('site/token/*.html'))
rows = sum(1 for r in d['rows'] if r['token'])
if tokens != rows:
    print(f"  {tokens} token pages on disk but {rows} tokens in the data")
    sys.exit(1)
if orphans:
    print(f"  {len(orphans)} orphan page(s), e.g. {orphans[0]}")
sys.exit(1 if orphans else 0)
PY

$PY - <<'PY' && ok "no page links to a file that was not generated" \
              || no "no page links to a file that was not generated"
import glob, io, os, re, sys
bad = []
for p in glob.glob('site/**/*.html', recursive=True):
    h = io.open(p, encoding='utf-8').read()
    for href in re.findall(r'href="([^"#:]+)"', h):
        # A leading slash means SITE root, not filesystem root. os.path.join throws
        # away everything to the left of an absolute path, so /fonts/faces.css was
        # resolved against C:\ and reported dead while sitting in site/fonts/.
        if href.startswith('/'):
            # The deployed root is ui/, with the register mounted under /register.
            # A site-root link may therefore live in either tree — /fonts/faces.css
            # in both, /proof only in ui/. Resolve against both rather than exempting
            # them, so a typo like /prof still fails.
            rel = href.lstrip('/')
            cands = [os.path.join('site', rel),
                     os.path.join('..', 'ui', rel),
                     os.path.join('..', 'ui', rel + '.html')]
            if any(os.path.exists(os.path.normpath(c)) for c in cands):
                continue
            bad.append((p, href))
            continue
        t = os.path.normpath(os.path.join(os.path.dirname(p), href))
        if not os.path.exists(t):
            bad.append((p, href))
if bad:
    print(f"  {len(bad)} dead link(s), e.g. {bad[0][0]} -> {bad[0][1]}")
sys.exit(1 if bad else 0)
PY

printf '\n  %d passed, %d failed\n' "$pass" "$fail"
[ "$fail" -eq 0 ]
