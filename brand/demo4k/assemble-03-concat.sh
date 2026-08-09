#!/usr/bin/env bash
set -e
cd "C:/Users/prate/cleanverse/brand/demo4k/output/work"
echo "=== concat title + main + closing ==="
printf "file 'card-title.mp4'\nfile 'main-captioned.mp4'\nfile 'card-closing.mp4'\n" > concat-final.txt
ffmpeg -y -f concat -safe 0 -i concat-final.txt -c copy assembled-silent.mp4
ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 assembled-silent.mp4
