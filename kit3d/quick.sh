#!/bin/bash
# quick look at chosen seconds before any full render:  ./quick.sh look.jpg 1.3 24.5 33.9
cd "$(dirname "$0")"; mkdir -p kq; out=$1; shift
python3 - "$@" <<'P' > /tmp/q.txt
import sys;from shots import SH,key
for a in map(float,sys.argv[1:]):
    s,k=next((s,k) for x,y,s,k in SH if x<=a<y);_,t,w=k[-1];print(s,key(s,t,w),t,w)
P
while read s n t w; do ./rend $s kq/$n 405 720 $t 2 $w; for l in k r f e m; do [ -f kq/${n}_$l.ppm ]; done; done < /tmp/q.txt
python3 qk.py $out "$@"
