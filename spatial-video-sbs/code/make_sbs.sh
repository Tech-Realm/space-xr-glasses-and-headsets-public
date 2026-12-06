#!/usr/bin/env bash
# usage: make_sbs.sh left.mp4 right.mp4 out.mp4 [full|half]
set -euo pipefail
L=$1; R=$2; OUT=$3; MODE=${4:-full}
IFS=x read W H < <(ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=p=0:s=x "$L")
FPS=$(ffprobe -v error -select_streams v:0 -show_entries stream=r_frame_rate -of csv=p=0 "$L")
if [ "$MODE" = half ]; then EW=$((W/2)); else EW=$W; fi
ffmpeg -hide_banner -loglevel error -y -i "$L" -i "$R" -filter_complex \
  "[0:v]fps=$FPS,scale=${EW}:${H},setsar=1[l];[1:v]fps=$FPS,scale=${EW}:${H},setsar=1[r];[l][r]hstack=inputs=2[v]" \
  -map "[v]" -map 0:a? -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -shortest "$OUT"
echo "SBS $MODE $(ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=p=0 "$OUT")"
