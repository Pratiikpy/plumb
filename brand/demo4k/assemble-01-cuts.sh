#!/usr/bin/env bash
set -e
WEBM_RAW="C:/Users/prate/cleanverse/brand/demo4k/output/page@ad0f3b927137496fc25ed752b859ee20.webm"
WORK="C:/Users/prate/cleanverse/brand/demo4k/output/work"
OUT="C:/Users/prate/cleanverse/brand/demo4k/output"
DIR="C:/Users/prate/cleanverse/brand/demo4k"
WEBM="$WORK/source-30fps.mp4"

echo "=== normalizing source to 30fps (raw webm is native 25fps — zoompan fps=30 on a 25fps
     source silently shortens duration by declaring the wrong frame count/rate) ==="
ffmpeg -y -i "$WEBM_RAW" -r 30 -c:v libx264 -preset medium -crf 15 -pix_fmt yuv420p "$WEBM"

echo "=== cutting/zooming pieces ==="
ffmpeg -y -ss 0.800 -t 18.389 -i "$WEBM" -r 30 -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p "$WORK/piece-00.mp4"
ffmpeg -y -ss 19.189 -t 4.326 -i "$WEBM" -filter:v "zoompan=z='if(lte(on\,15)\,1+(2.0202020202020203-1)*on/15\,if(gte(on\,115)\,1+(2.0202020202020203-1)*(130-on)/15\,2.0202020202020203))':x='503-(iw/zoom/2)':y='229.3125-(ih/zoom/2)':d=1:s=1600x900:fps=30" -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p "$WORK/piece-01.mp4"
ffmpeg -y -ss 23.515 -t 34.119 -i "$WEBM" -r 30 -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p "$WORK/piece-02.mp4"
ffmpeg -y -ss 57.634 -t 4.202 -i "$WEBM" -filter:v "zoompan=z='if(lte(on\,15)\,1+(1.7204301075268817-1)*on/15\,if(gte(on\,111)\,1+(1.7204301075268817-1)*(126-on)/15\,1.7204301075268817))':x='1083.5-(iw/zoom/2)':y='567.578125-(ih/zoom/2)':d=1:s=1600x900:fps=30" -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p "$WORK/piece-03.mp4"
ffmpeg -y -ss 61.836 -t 5.885 -i "$WEBM" -r 30 -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p "$WORK/piece-04.mp4"
ffmpeg -y -ss 67.721 -t 4.018 -i "$WEBM" -filter:v "zoompan=z='if(lte(on\,15)\,1+(2.2-1)*on/15\,if(gte(on\,106)\,1+(2.2-1)*(121-on)/15\,2.2))':x='442.2421875-(iw/zoom/2)':y='380.21875-(ih/zoom/2)':d=1:s=1600x900:fps=30" -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p "$WORK/piece-05.mp4"
ffmpeg -y -ss 71.739 -t 21.361 -i "$WEBM" -r 30 -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p "$WORK/piece-06.mp4"
ffmpeg -y -ss 93.100 -t 4.208 -i "$WEBM" -filter:v "zoompan=z='if(lte(on\,15)\,1+(1.5069318866787222-1)*on/15\,if(gte(on\,111)\,1+(1.5069318866787222-1)*(126-on)/15\,1.5069318866787222))':x='433.44-(iw/zoom/2)':y='331.734375-(ih/zoom/2)':d=1:s=1600x900:fps=30" -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p "$WORK/piece-07.mp4"
ffmpeg -y -ss 97.308 -t 5.003 -i "$WEBM" -r 30 -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p "$WORK/piece-08.mp4"

echo "=== concat main pieces ==="
ffmpeg -y -f concat -safe 0 -i "$WORK/concat-main.txt" -c copy "$WORK/main-assembled.mp4"
