# Mix and render

## Mix targets
- Narration on top. Music beds and SFX sidechain-ducked 15-20 dB under the voice while it speaks (a documentary that worked:
  beds at -4 dB, duck depth -20 dB). Duck SFX loops too, not only music.
- The opening/hook may be louder; the body quieter. No dead air: music-only stretches are fine, silence is not.
- Master: integrated -14 LUFS, true peak -1.5 dBTP (`loudnorm=I=-14:TP=-1.5:LRA=11`). Measure each language track.
- `scripts/duck_mix.sh` builds one language's mix with FFmpeg (sidechaincompress + loudnorm).

Measure: `ffmpeg -i mix.wav -af ebur128=peak=true -f null - 2>&1 | tail -12`

## Encoding with the GPU
- NVIDIA: `-c:v h264_nvenc -preset p7 -cq 16` (or hevc_nvenc). AMD: `h264_amf`. Intel: `h264_qsv`. Benchmark a 20 s clip; on one laptop NVENC
  beat x264 and AMF was slowest. Decode with `-hwaccel auto`.

## 4K with Remotion
- Design compositions at 1920x1080, render with `--scale=2` (3840x2160).
- Bundle once (`npx remotion bundle`), render chunks of ~2400 frames: `npx remotion render <bundle> <Comp> out_000.mp4 --frames=0-2399 --scale=2 --muted --concurrency=<cores/2>`.
- Link big footage folders into `public/` (symlink/junction), never copy them per chunk.
- Copy brand fonts into the project (otherwise titles fall back silently).
- Concat: `ffmpeg -f concat -safe 0 -i list.txt -c copy video.mp4`. See `scripts/render_4k_chunks.sh`.
- One render at a time (two at once ran out of memory). A 4-core cloud box did ~0.55 s per 4K frame; a 16-thread laptop ~6-7 fps.

## Two audio tracks + captions
`scripts/mux_two_tracks.sh video.mp4 mix_A.wav mix_B.wav out.mp4 <langA> <titleA> <langB> <titleB>`
Track 1 is default. Upload the second language as an extra audio track on YouTube. Upload one caption file per language.

## Review clip
A plain 16:9 60 s clip around 20 MB: `ffmpeg -ss 0 -t 60 -i final.mp4 -vf scale=1920:-2 -c:v h264_nvenc -cq 28 -c:a aac -b:a 128k review.mp4`.

## Audio-only fixes
Remux with `-c:v copy` and the new audio; copy untouched tracks from the CURRENT final (not old mix files).
