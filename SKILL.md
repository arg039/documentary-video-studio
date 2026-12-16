---
name: documentary-video-studio
description: Make faceless, cinematic YouTube documentaries end to end with free, local, open-source tools - research, script, AI voice, captions, licensed footage, copyright-safe music, ducked mix, 4K render, two audio tracks, promo Short and safe upload.
---

# Documentary video studio (free and local)

A playbook for an AI assistant (or a person) making 8-15 minute narrated documentaries and their trailer Shorts on one PC
with free tools. It was distilled from a real solo channel's production of a dozen 4K documentaries in two languages.
Fill in the placeholders in `config.example.md` (copy it to `config.md`) before the first video.

## When to use
- "Make a documentary / explainer video about X", "turn this script into a video", "add an English audio track",
  "make captions", "make a promo Short", "check the music for claims", "render the final in 4K".

## Golden rules
1. **Zero copyright risk.** Only footage and music whose licence allows commercial use. No clips ripped from YouTube, TV or films,
   no game/film publisher media, no NC/ND licences, no AI-generated or CGI stock clips (your own 3D and graphics are fine).
   Test every music track on a PRIVATE upload before scheduling (see `references/copyright-safety.md`).
2. **Free and local first.** Prefer open-source tools on the PC; ask the owner before anything with a paid tier or any new install.
3. **Visuals follow the words.** Each shot literally matches what the narrator says at that moment. No clip twice. Stills at most ~4.5 s with a slow move.
4. **The voice must be heard.** Duck music AND sound effects 15-20 dB under narration; master at -14 LUFS, true peak -1.5 dBTP; measure, don't guess.
5. **One consistent voice.** Clone every narration chunk from one fixed reference take; log drift checks, re-voice only real faults.
6. **Final render once, at the target resolution** (4K: design at 1080p, render at scale 2). No throw-away intermediate versions.
7. **Never delete finished videos.** Old finals go to a `_v1 replaced` folder.
8. **Ask only for outward steps** (upload, publish, post, purchase, install). Do everyday steps (edit, render, copy) without waiting.

## Pipeline (details in references/pipeline.md)
1. Topic + title originality check on YouTube (exact title and close variants). Pick an angle nobody has done.
2. Research dossier from primary sources; flag uncertain facts; footage plan with licences.
3. Script: hook with the strongest image in 5-10 s, brand sting after the first payoff, a reveal every 30-45 s,
   one natural subscribe line at the end. Optional second-language script, line-parallel.
4. Voice with a local TTS (references/voice.md). Chunk by sentence, merge tiny chunks, one seed, retry only wrong words/glitches.
5. Transcribe each language with whisper.cpp: captions (.srt) and word timings.
6. Footage per line + own graphics (at least a third), logged in a footage library sheet.
7. Music: pick, download with licence proof, test privately for claims.
8. Edit in code (Remotion or HyperFrames) from an edit decision list built from the REAL voice lengths. With two languages,
   each block lasts max(language A, language B) so one picture fits both audio tracks.
9. Mix each language (references/mix-and-render.md).
10. Render 4K in chunks, concat, mux two audio tracks + captions.
11. QC: contact sheet, a 60 s phone clip, loudness numbers, copyright check file.
12. Package: thumbnail, title/description with chapters, credits, a real vertical promo Short.
13. Upload private -> checks -> re-check after 30+ min -> schedule. Shorts link the full video in description and pinned comment.

## Files in this skill
- `references/pipeline.md`: the full step-by-step with folder layout.
- `references/copyright-safety.md`: footage and music sources, what to avoid, claim-testing routine.
- `references/voice.md`: local TTS, reference-take cloning, consistency checks, pronunciation tricks.
- `references/mix-and-render.md`: ducking, loudness, GPU encoding, chunked 4K render, two-track mux.
- `references/tools.md`: the free tool stack and what each is for.
- `references/publishing.md`: YouTube/Facebook/Instagram posting rules that avoid limits and claims.
- `references/lessons.md`: mistakes that cost hours, so you don't repeat them.
- `scripts/`: small helpers (duck mix, two-track mux, chunked render, stock clip check, voice consistency check).
- `templates/`: copyright check, upload metadata, folder layout.
