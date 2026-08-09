#!/usr/bin/env bash
set -e
cd "C:/Users/prate/cleanverse/brand/demo4k/output/work"
echo "=== burning in captions ==="
ffmpeg -y -i main-assembled.mp4 -filter_complex_script captions.filter -map "[out]" -c:v libx264 -preset medium -crf 15 -pix_fmt yuv420p main-captioned.mp4
ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 main-captioned.mp4
