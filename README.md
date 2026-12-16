<div align="center">

# 🎬 documentary-video-studio

**Make faceless, cinematic YouTube documentaries with free, local, open-source tools, guided by your AI assistant.**

Research → script → AI voice → captions → licensed footage → copyright-safe music → ducked mix → 4K render → Shorts → safe upload.

![License: MIT](https://img.shields.io/badge/license-MIT-green)
![Claude Skill](https://img.shields.io/badge/Claude-Skill-d97757)
![Free and local](https://img.shields.io/badge/tools-free%20%26%20local-blue)
![4K](https://img.shields.io/badge/render-4K-purple)
![Two audio tracks](https://img.shields.io/badge/audio-multi--language-orange)

</div>

---

## Why this exists
Making a 10-minute documentary alone is mostly avoiding expensive mistakes: a music track that gets a Content ID claim *hours after* a clean check,
an AI narrator that slowly turns into a different voice, narration buried under sound effects, AI-generated "stock" clips sneaking into a real-footage film,
a render that eats all your RAM at 3 AM.

This skill is the playbook distilled from producing a dozen 8-15 minute 4K documentaries in two languages on one laptop with a 6 GB GPU,
with every one of those mistakes written down so you don't repeat them. Drop it into Claude (or paste it into any AI assistant) and it works the pipeline with you.

## What you get
| | |
|---|---|
| 🧭 **A full pipeline** | Idea and title check → research dossier → script structure that holds viewers → voice → captions → footage → music → edit → mix → 4K → package → upload |
| 🛡️ **Copyright safety** | Which footage/music sources are safe, which aren't, and a private-upload routine that catches delayed claims |
| 🎙️ **One consistent AI voice** | Reference-take cloning, the checks that matter, and the ones that waste hours |
| 🔊 **Broadcast-style mix** | Music *and* SFX ducked 15-20 dB under narration, -14 LUFS, measured |
| 🖥️ **4K on a laptop** | Chunked, resumable Remotion renders + GPU encoding + two-language audio tracks |
| 📱 **Shorts that work** | Real vertical edits that point back to the full video |
| 🧰 **Helper scripts** | Duck-mix, two-track mux, chunked render, stock-clip AI/CGI check, voice consistency log |

## Quick start
**Claude (claude.ai or Claude Code)**
```bash
git clone https://github.com/arg039/documentary-video-studio ~/.claude/skills/documentary-video-studio
cp ~/.claude/skills/documentary-video-studio/config.example.md ~/.claude/skills/documentary-video-studio/config.md   # fill in your channel
```
Or zip the folder and upload it as a skill in claude.ai. Then just ask: *"Make a 10-minute documentary about the deepest place on Earth."*

**Any other AI tool (ChatGPT, Gemini, Cursor, Codex...)**: paste `SKILL.md` as context and let it read `references/` as needed.

## The pipeline
```mermaid
flowchart LR
  A[Topic + title check] --> B[Research dossier]
  B --> C[Script: hook in 5 s, reveal every 30-45 s]
  C --> D[Local TTS voice<br/>one reference take]
  D --> E[whisper.cpp captions<br/>+ word timings]
  E --> F[Licensed footage<br/>+ own graphics/3D]
  F --> G[Music: test on a<br/>private upload]
  G --> H[Edit as code<br/>Remotion / HyperFrames]
  H --> I[Mix: duck 15-20 dB<br/>-14 LUFS]
  I --> J[4K chunked render<br/>+ 2 audio tracks]
  J --> K[QC + copyright check]
  K --> L[Upload private → check → schedule]
  L --> M[Vertical promo Short]
```

## Repository layout
```
SKILL.md                     the playbook the AI loads first
config.example.md            your channel settings (copy to config.md, git-ignored)
references/
  pipeline.md                step by step, with folder layout
  copyright-safety.md        sources, what to avoid, claim-testing routine
  voice.md                   consistent TTS narration
  mix-and-render.md          ducking, loudness, GPU encode, 4K, two-track mux
  tools.md                   the free tool stack and licences
  publishing.md              YouTube / Facebook / Instagram rules
  lessons.md                 hard-won lessons
scripts/
  duck_mix.sh                narration + ducked music + ducked SFX → -14 LUFS
  mux_two_tracks.sh          video + two language mixes → one mp4
  render_4k_chunks.sh        resumable Remotion 4K render + lossless concat
  check_pixabay_clip.py      keep only real filmed, non-AI stock clips
  voice_check.py             speaker distance / pitch / missing-word log
templates/                   copyright check, upload metadata, folder layout
```

## The free stack
FFmpeg · whisper.cpp · Remotion · HyperFrames · Blender + BlenderGIS · Manim · auto-editor · PySceneDetect · earshot · DeepFilterNet · Resemble Enhance · a local TTS model with a commercial-use licence. Details and licences in [references/tools.md](references/tools.md).

## Helper scripts at a glance
```bash
scripts/duck_mix.sh narration.wav music_bed.wav sfx_bed.wav mix.wav          # prints integrated loudness + peak
scripts/mux_two_tracks.sh video.mp4 mix_es.wav mix_en.wav final.mp4 spa Spanish eng English
scripts/render_4k_chunks.sh ./my-remotion-project Doc 21000 video_4k.mp4
PIXABAY_API_KEY=... python3 scripts/check_pixabay_clip.py 109146 120679
python3 scripts/voice_check.py reference.wav chunks/ --script script.tsv
```
`duck_mix.sh` and `mux_two_tracks.sh` are tested; the render, Pixabay and voice-check scripts are starting points to adapt to your setup.

## Ten rules worth stealing
1. Strongest image in the first 5-10 seconds; brand sting only after the first payoff.
2. Every shot literally matches the words being spoken.
3. No clip twice; stills under ~4.5 s with a slow move.
4. Clone every narration chunk from one reference take; no per-line style prompts.
5. Re-voice only wrong words and audible glitches; pitch statistics are not a reason.
6. Duck music *and* SFX under the voice; master at -14 LUFS; measure.
7. Never trust a "no Content ID" label: upload privately, check, wait 30+ minutes, check again.
8. One heavy job at a time; render in resumable chunks.
9. Real vertical edits for Shorts, linked to the full video in the description and a pinned comment.
10. Never delete a finished video; keep old finals in `_v1 replaced/`.

## Contributing
Issues and pull requests welcome, especially new safe sources, better checks, and lessons from your own channel. Please never include API keys, personal data or copyrighted media.

## Disclaimer
Not legal advice. Licences and platform policies change; verify them yourself and keep proof. Remotion has its own licence terms for companies (see remotion.dev/license).

## License
[MIT](LICENSE) © arg039
