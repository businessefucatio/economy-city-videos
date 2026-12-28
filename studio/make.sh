#!/bin/bash
# bash studio/make.sh N : sound, full render on 2 cores, join. Result: work/epN/final.mp4 and check.jpg. Takes 5 to 12 minutes: run in the foreground with a 600000 ms timeout; if it times out, run it again, it keeps finished clips.
set -e; H=$(cd "$(dirname "$0")" && pwd); cd $H/work/ep$1; python3 sound.py $1
todo=""; for i in 0 1 2 3 4 5; do [ -f clips/0$i.mp4 ] || todo="$todo $i"; done
if [ -n "$todo" ]; then L=$(echo $todo | tr ' ' ','); rm -f clips/*.tmp.mp4; for i in 0 1; do python3 film$1.py render $i $L > r$i.log 2>&1 & done; wait; fi
for i in 0 1 2 3 4 5; do [ -f clips/0$i.mp4 ] || { echo "clip $i missing"; tail -5 r0.log r1.log; exit 1; }; done
ls clips/0?.mp4 | sed "s/.*/file '&'/" > l.txt; ffmpeg -y -loglevel error -f concat -i l.txt -c copy v.mp4
ffmpeg -y -loglevel error -i v.mp4 -i mix_clean.wav -map 0:v -map 1:a -c:v libx264 -crf 23 -preset veryfast -pix_fmt yuv420p -af loudnorm=I=-14:TP=-1.5 -ar 48000 -c:a aac -b:a 160k -movflags +faststart final.mp4
ffmpeg -y -loglevel error -i final.mp4 -vf "fps=1/1.6,scale=190:-1,tile=10x4" -frames:v 1 check.jpg
ffprobe -v error -show_entries format=duration,size -of csv=p=0 final.mp4; echo done
