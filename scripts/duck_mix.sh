#!/usr/bin/env bash
# Mix one language: narration on top, music + SFX ducked under it, normalised to -14 LUFS / -1.5 dBTP.
# Usage: duck_mix.sh narration.wav music_bed.wav sfx_bed.wav out.wav [bed_gain_db=-4] [duck_ratio=8]
# music_bed / sfx_bed: full-length beds already placed on the timeline (use anullsrc silence if you have none).
set -euo pipefail
NAR=$1; MUS=$2; SFX=$3; OUT=$4; BED=${5:--4}; RATIO=${6:-8}
ffmpeg -hide_banner -y -i "$NAR" -i "$MUS" -i "$SFX" -filter_complex "
[0:a]aformat=sample_rates=48000:channel_layouts=stereo,asplit=3[v][sc1][sc2];
[1:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=${BED}dB[m];
[2:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=${BED}dB[s];
[m][sc1]sidechaincompress=threshold=0.02:ratio=${RATIO}:attack=60:release=700:makeup=1[md];
[s][sc2]sidechaincompress=threshold=0.02:ratio=${RATIO}:attack=30:release=500:makeup=1[sd];
[v][md][sd]amix=inputs=3:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[out]" \
 -map "[out]" -ar 48000 "$OUT"
echo "Loudness of $OUT:"; ffmpeg -hide_banner -i "$OUT" -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
