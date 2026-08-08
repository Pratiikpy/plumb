#!/usr/bin/env bash
# Copy scan output into the app so it is a self-contained static site.
# Static hosts do not serve `..`, so the app must own its data.
set -e
cd "$(dirname "$0")"
cp ../probe/results/scan-monad.json ../probe/results/scan-base.json data/
echo "synced $(ls -1 data/*.json | wc -l) scan files into app/data/"
