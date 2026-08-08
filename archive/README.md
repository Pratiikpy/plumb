# The claim archive

**Captures what every RWA issuer claims, at the moment they claim it — hashed,
timestamped, and anchored to on-chain state at that same instant.**

## Why this exists

21 of ~22 documented RWA failures happened **off-chain**, and every one was detectable
from public record before or during the failure. But claims are ephemeral. Issuers edit
their sites. Aggregators silently correct their numbers. By the time a failure is
investigated, the evidence has already been rewritten.

Three things this archive was built to preserve, all live right now:

- **Anchored's docs still carry Ondo's URL slugs** (`#what-is-ondo-global-markets`) —
  their documentation is a find-and-replace of a competitor's. Gone the day they notice.
- **rwa.xyz reports $419.71B "Represented" value** that is 90.4% a single repo-turnover
  figure sitting in an asset-value field. It will be corrected.
- **DefiLlama showed Goldfinch's $56.1M borrowed drop to $0** the day *after* the
  wind-down vote — a reclassification the whole market read as repayment. That
  transition is already invisible.

## The one property that matters

**An archive cannot be backfilled.**

Today is the earliest possible start date and every day not captured is lost
permanently. We proved the gap ourselves: looking for historical Chainlink feed data,
Wayback had usable snapshots for Ethereum only — **one snapshot for every other chain**.

Nothing else here is urgent. That is.

## Design rules

1. **Append only.** Nothing is ever rewritten or deleted. Corrections are new records.
   Enforced by `test_index_is_append_only`.
2. **Content-addressed.** Bodies stored under `sha256(content)`, so daily capture of an
   unchanged page costs nothing. 50 records currently occupy 27 blobs.
3. **Anchored.** Every capture records the chain head at capture time, so a claim can be
   placed against the on-chain state that was true when it was made.
4. **Honest about failure.** A failed capture is itself a record, with the reason. **A
   gap in the archive must never be indistinguishable from a gap in reality.**
5. **No credentials, no permission.** Public pages and public APIs only.

## Usage

```bash
python capture.py                      # capture every enabled target
python capture.py --tag cleanverse     # only targets with this tag
python capture.py --dry-run            # fetch and hash, write nothing
python capture.py --list               # show targets

python diff.py --timeline              # capture history per target
python diff.py --changes               # only what has moved
python diff.py --show <target>         # the actual textual diff
python diff.py --coverage              # what the archive CANNOT support
python diff.py --verify                # every blob matches its hash

python -m unittest discover -s test    # 19 unit tests
./test/user-acceptance.sh              # 35 acceptance checks
```

## Concurrency

Multiple capture runs can share one index. Each run writes its records as a **single
write call** followed by `fsync`, which shrinks the interleaving window to the smallest
the filesystem offers and makes history survive a crash mid-run.

Verified against **five concurrent runs**: exactly the expected number of records
appended, every line still valid JSON, integrity intact. Covered permanently by
`test/user-acceptance.sh`.

No dependencies. Standard library only. Jina Reader handles pages whose content only
exists after JS runs; `mode: "rendered"` in `targets.json` selects it, and a direct
fetch that 403s falls back to it automatically.

## Exit codes

| Code | Meaning |
|---|---|
| `0` | capture completed |
| `2` | bad targets file, or a filter matched nothing — **not an empty archive** |
| `3` | archive damaged (missing or corrupt blob). Do not publish from it |
| `4` | every target failed — a network problem, **not a finding** |

## Targets

25 tracked, each stating **why** it is watched — a target without a reason becomes
noise nobody prunes, and `test_every_real_target_states_why_it_is_watched` enforces it.

| Group | Watching for |
|---|---|
| Cleanverse | the chain/token config that exists nowhere else in versioned form; **the day production stops returning HTTP 500** |
| Anchored / Monday Trade | the $41M-advertised vs $1.04M-live gap; the copied Ondo docs; a venue with no eligibility check |
| rwa.xyz | the $419.71B figure; treasury concentration; tokenized real estate declining |
| ERC-3643 / GL1 | the free standard's $32B claim; Cleanverse's membership; the MAS reference architecture |
| Chainlink ACE | the sentence admitting it indexes only successful transactions; whether Monad ever appears |
| Pharos / Notabene | the closest funded competitor's proof band; the incumbent's positioning |
| DefiLlama | Goldfinch, Maple, Centrifuge — the series behind the reclassification and the inflated AUM |

Add targets freely. **Never delete one** — set `enabled: false` so the history stays
interpretable.

## What it already caught

Two captures 87 seconds apart, and change detection fired on two targets:

- **`monday-trade-app`** +3,469 bytes
- **`pharos-home`** −1,511 bytes — the diff preserves their *"Digital ID, zk-KYC, and
  programmable AML at the protocol layer"* claim, which is company-stated and
  independently unverified. Now dated.

## The limit, stated plainly

This archive measures **what was claimed**, never whether the claim was true. It is the
evidence layer beneath reconciliation, not a substitute for it. A page saying a property
is occupied is preserved faithfully whether or not anyone lives there — the county
records answer that, and they live in a different track.
