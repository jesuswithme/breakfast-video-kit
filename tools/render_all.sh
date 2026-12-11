#!/usr/bin/env bash
# 사용법: bash render_all.sh MMDD  → 3분할 병렬 렌더 + 믹스 + 합치기 + 점검 격자(check.jpg)
set -e
N=$(python3 -c "import json,math;print(math.ceil(json.load(open('tl.json'))[-1]['end']*30))"); A=$((N/3)); B=$((2*N/3))
(nohup python3 render.py 0 $A part1.mp4 > r1.log 2>&1 &); (nohup python3 render.py $A $B part2.mp4 > r2.log 2>&1 &); (nohup python3 render.py $B $N part3.mp4 > r3.log 2>&1 &)
python3 mix.py; sleep 5
for i in $(seq 1 60); do n=$(ps aux | grep -c "[r]ender.py"); [ "$n" = "0" ] && break; sleep 15; done
OUT="아침잔치_감사영상_$1.mp4"; printf "file part1.mp4\nfile part2.mp4\nfile part3.mp4\n" > list.txt
ffmpeg -y -v error -f concat -safe 0 -i list.txt -i mix.m4a -map 0:v -map 1:a -c copy -shortest -movflags +faststart tmp_out.mp4 && mv tmp_out.mp4 "$OUT"
END=$(ffprobe -v 0 -show_entries format=duration -of csv=p=0 "$OUT"); echo "$OUT $END"
rm -f chk_*.jpg; for t in $(python3 -c "e=$END;print(' '.join(str(round(e*k/12,1)) for k in range(12)))"); do ffmpeg -v error -y -ss $t -i "$OUT" -frames:v 1 -vf scale=480:270 chk_$(printf %05.1f $t).jpg; done
ffmpeg -v error -y -pattern_type glob -i 'chk_*.jpg' -vf tile=4x3 check.jpg; echo check.jpg
