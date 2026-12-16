#!/usr/bin/env bash
# Put a rendered video together with two language mixes (track 1 = default).
# Usage: mux_two_tracks.sh video.mp4 mixA.wav mixB.wav out.mp4 spa Spanish eng English
set -euo pipefail
V=$1; A=$2; B=$3; OUT=$4; LA=${5:-und}; TA=${6:-Track1}; LB=${7:-eng}; TB=${8:-English}
ffmpeg -hide_banner -y -i "$V" -i "$A" -i "$B" -map 0:v:0 -map 1:a:0 -map 2:a:0 -c:v copy -c:a aac -b:a 320k \
  -metadata:s:a:0 language="$LA" -metadata:s:a:0 title="$TA" -disposition:a:0 default \
  -metadata:s:a:1 language="$LB" -metadata:s:a:1 title="$TB" -disposition:a:1 0 \
  -shortest -movflags +faststart "$OUT"
