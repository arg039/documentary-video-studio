#!/usr/bin/env bash
# Render a Remotion composition at 4K in chunks, then join them without re-encoding.
# Usage: render_4k_chunks.sh <remotion project dir> <CompositionId> <total_frames> <out.mp4> [chunk=2400] [concurrency=4]
set -euo pipefail
DIR=$1; COMP=$2; TOTAL=$3; OUT=$4; CH=${5:-2400}; CONC=${6:-4}
cd "$DIR"
[ -d build ] || npx remotion bundle --out-dir build
mkdir -p chunks; : > chunks/list.txt
for ((s=0; s<TOTAL; s+=CH)); do
  e=$(( s+CH-1 < TOTAL-1 ? s+CH-1 : TOTAL-1 )); f=$(printf "chunks/part_%06d.mp4" "$s")
  [ -s "$f" ] || npx remotion render build "$COMP" "$f" --frames=$s-$e --scale=2 --muted --concurrency=$CONC --codec=h264 --crf=16
  echo "file '$(basename "$f")'" >> chunks/list.txt
done
ffmpeg -hide_banner -y -f concat -safe 0 -i chunks/list.txt -c copy "$OUT"
echo "Done: $OUT  (one render at a time; resume by re-running, finished chunks are skipped)"
