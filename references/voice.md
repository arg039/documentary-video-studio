# Voice: local TTS that stays one speaker for 15 minutes

## Engine
Any local, free-for-commercial-use TTS with voice cloning works (the source workflow used VoxCPM2 behind a small local web app on a 6 GB laptop GPU).
Check the model licence: skip non-commercial (CC-BY-NC) models. Speed on a 6 GB laptop GPU was ~3.5 s of narration per minute of work,
so a 10-minute video takes hours per language: plan it, and give honest finish times.

## Make the voice consistent
1. Design or record ONE reference take (10-20 s, clean, the energy you want). Save `<name>.wav` + its exact transcript `<name>.txt`.
2. Clone EVERY chunk from that same reference (ref audio + ref text), same seed. Don't clone from previous chunks (drift accumulates).
3. Don't add style/instruction text per chunk: it changes the speaker mid-video.
4. Chunk by sentence; merge chunks shorter than ~45 characters / ~3 s with a neighbour (tiny chunks drift), then cut them apart if needed.
5. Generate at the model's normal speed. Avoid time-stretching; if pace must change, use a pitch-preserving stretch and keep it small.

## Checks (log them; act only on real faults)
- Transcribe each chunk with whisper and diff against the script: catches wrong, skipped or doubled words. **Re-voice these.**
- Listen for glitches (clicks, mumbles, a different-sounding speaker). **Re-voice these.**
- Speaker embedding distance to the reference (e.g. ECAPA via SpeechBrain; < ~0.25 is the same speaker) and median pitch vs the reference: **log only**.
  In practice about half of good takes fall outside a ±12 % pitch band and nobody can hear it; re-voicing on these flags wastes hours.
- Retries: 1 seed by default, at most 2-3 for real faults; then keep the best take and flag it for a human listen.
`scripts/voice_check.py` does the transcript diff + embedding + pitch logging.

## Pronunciation
- Write words the way they should sound for this model, not the dictionary spelling. Test 10-20 spellings of a hard name, transcribe each,
  pick the one that is stable across seeds.
- Never mix languages inside one number phrase ("thirteen years" or the full phrase in the other language).
- Brand names spoken as letters: write them as letters.

## Two languages
Second-language tracks use their own reference voice. They run at a different length (one language may be ~25 % shorter): let the edit
take max(A, B) per block. Check the second track's loudness separately (it came out 7 dB quieter once).

## Own voice instead of TTS
Clean a home recording with DeepFilterNet 3 (noise) and Resemble Enhance (denoise/enhance), both MIT. Record against a script with target lengths per block.

## Housekeeping
Close the TTS app/engine as soon as voicing ends so the render gets RAM and GPU. Run one heavy GPU job at a time.
