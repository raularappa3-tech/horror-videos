#!/bin/bash
# full film: key pictures -> frames -> sound -> captions -> out.mp4   (needs vo.wav = the voice, timed)
set -e; cd "$(dirname "$0")"; mkdir -p k
python3 - <<'P' > order.txt
from shots import SH,key
seen=[]
for a,b,s,k in SH:
    for _,t,w in k:
        if (s,t,w) not in [x[:3] for x in seen]: seen.append((s,t,w,'810 1440' if len(k)<5 else '720 1280'))
for s,t,w,z in seen: print(s,key(s,t,w),t,w,z)
P
while read s n t w a b; do [ -f k/${n}_k.png ] || { ./rend $s k/$n $a $b $t 2 $w && python3 conv.py k/$n; }; done < order.txt
N=$(python3 -c "from shots import SH;print(int(round(SH[-1][1]*30)))"); M=$((N/2))
python3 edit.py 0 $M a_tmp.mp4 & python3 edit.py $M $N b_tmp.mp4 & wait
printf 'file a_tmp.mp4\nfile b_tmp.mp4\n' > l.txt; ffmpeg -v error -y -f concat -i l.txt -c copy v.mp4
python3 sound.py; python3 capt.py
ffmpeg -v error -y -i v.mp4 -i mix.wav -map 0:v -map 1:a -vf ass=caps.ass -af loudnorm=I=-15:TP=-1.5 -ar 44100 -c:v libx264 -preset medium -crf 18 -maxrate 9M -bufsize 18M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart out.mp4; echo out.mp4
