#!/usr/bin/env bash
set -e
WORK="C:/Users/prate/cleanverse/brand/demo4k/output/work"
CARDS="C:/Users/prate/cleanverse/brand/demo4k/cards"

echo "=== title card (4.0s, subtle scale-in + fade-in) ==="
ffmpeg -y -loop 1 -i "$CARDS/title.png" -t 4.0 -r 30 \
  -vf "scale=1600:900,zoompan=z='min(1.0+0.03*on/30\,1.03)':d=1:s=1600x900:fps=30,fade=t=in:st=0:d=0.5:alpha=0,fade=t=out:st=3.5:d=0.5:alpha=0" \
  -c:v libx264 -preset medium -crf 15 -pix_fmt yuv420p "$WORK/card-title.mp4"

echo "=== closing card (4.5s, subtle scale-in + fade-in, hold, fade-out) ==="
ffmpeg -y -loop 1 -i "$CARDS/closing.png" -t 4.5 -r 30 \
  -vf "scale=1600:900,zoompan=z='min(1.0+0.025*on/30\,1.025)':d=1:s=1600x900:fps=30,fade=t=in:st=0:d=0.5:alpha=0,fade=t=out:st=3.9:d=0.6:alpha=0" \
  -c:v libx264 -preset medium -crf 15 -pix_fmt yuv420p "$WORK/card-closing.mp4"

ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 "$WORK/card-title.mp4"
ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 "$WORK/card-closing.mp4"
