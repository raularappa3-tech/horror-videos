for i in $(seq -w 0 29);do echo "file 'seg/$i.mp4'";done > l.txt
ffmpeg -y -v error -f concat -safe 0 -i l.txt -c copy v.mp4
L=$(ffmpeg -hide_banner -i mix.wav -af loudnorm=I=-14.5:TP=-1.2:LRA=14:print_format=json -f null - 2>&1 | tail -12)
g(){ echo "$L" | grep "\"$1\"" | grep -o '[-0-9.]*' | tail -1; }
ffmpeg -y -v error -i v.mp4 -i mix.wav -map 0:v -map 1:a -vf "ass=caps.ass" -af "loudnorm=I=-14.5:TP=-1.2:LRA=14:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true,aresample=48000" -c:v libx264 -preset slow -crf 17 -maxrate 11.6M -bufsize 20M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 256k -movflags +faststart "$1"
