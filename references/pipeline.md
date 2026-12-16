# Pipeline: from idea to scheduled upload

## Folder layout per video
```
<PROJECT_ROOT>/long-form/<Video name>/
  final/          <Video> (4K).mp4, <Video> - <LANG>.srt (one per language), <Video> - <LANG2> audio.m4a,
                  thumbnail.jpg, promo reel (9x16).mp4, upload-metadata.txt, Copyright check.md, phone review (60 s).mp4,
                  _v1 replaced/   (older finals; never delete)
  working files/  script/ voice/ captions/ footage/ (+SOURCES.csv) music/ (+credits.txt) sfx/ stills/ 3d/ edit/ (tools, edit project, render chunks)
```
Keep top-level folders few and flat. One footage library sheet for the whole channel (Sources, Clips, Audio tabs).

## 1. Topic and title
- Search YouTube for the exact title and close variants. A title someone used last week makes you look like a copycat.
- Use a keyword tool's free tier (volume, competition, outlier videos) if you have one.
- Choose an angle you can own (a local angle, new evidence, a question nobody answered). Never reuse another creator's script or phrasing.

## 2. Research dossier
Primary sources (agency pages, papers, official statements), each fact with date and link. Mark what's uncertain and what changes over time;
re-check those before the final render. Add a footage plan and licence notes per source.

## 3. Script
- Speaking rates to plan with: ~3.3 words/s for a brisk narrator, ~2.4 words/s for a slow documentary voice.
- 0-10 s: the strongest image or payoff. Brand sting (5-7 s) after the first payoff (~0:45), never before.
- A reveal or open question every 30-45 s; teaser lines carry viewers into the next section.
- Long videos end with one natural "subscribe for more" line + branded end card. Shorts never ask to follow.
- No episode numbers or dates on screen if videos should stand alone and age well.
- Two languages: write them line-parallel so blocks align. Keep numbers and units in one language per phrase.

## 4. Voice  -> see voice.md

## 5. Captions and word timings
`whisper-cli -m ggml-large-v3-turbo.bin -l <lang> -ml 42 -sow -osrt -oj -of out -f narration_16k.wav`
(`ffmpeg -i in.wav -ar 16000 -ac 1 narration_16k.wav` first). Use JSON word times to pop cards and cut shots on their spoken word.
Retime captions to the final timeline after editing. Don't burn full captions into a video with two audio tracks; show keywords only.

## 6. Footage and graphics
- Per script line, a shot that literally matches the words. Location must match (a city named = that city).
- At least a third own graphics: maps, diagrams (Manim), 3D (Blender), kinetic type.
- Crop out agency logo bugs, timecodes, burned captions, intro/title cards; check frames at 5/30/60/95 % of each cut.
- No clip used twice. Stills max ~4.5 s with a Ken Burns move. Real photos for named people when licensed.
- Log every clip: link, licence, attribution, resolution, in-point, where used.

## 7. Music -> see copyright-safety.md

## 8. Edit
- Build an edit decision list (EDL) from the real voice lengths, not from a plan file.
- Two languages: block length = max(A, B); the shorter language gets music-only space, never silence.
- Text never clipped or hidden behind cards; lower thirds on a dark backing; on-screen language consistent.
- Code-based editors (Remotion, HyperFrames) make every fix a re-render instead of a re-edit.

## 9-10. Mix and render -> see mix-and-render.md

## 11. QC before anyone sees it
- Contact sheet of frames; watch the hook and every section start.
- Loudness numbers per track; narration audible over music and SFX everywhere.
- A plain 16:9 60 s phone clip (~20 MB) for the owner. Don't send vertical crops of a 16:9 video.
- `Copyright check.md`: every clip, image, track and SFX with source page, licence, check date.

## 12. Package
Thumbnail (own render or design, no third-party logos), title, description with chapters and required credits,
tags, a real vertical promo Short (reframed graphics, 40-60 s), Short title/description.

## 13. Upload -> see publishing.md

## Fixing review notes
Patch only the flagged spots straight into the final; keep the previous final in `_v1 replaced/`. Audio-only fixes: remux, don't re-render.
Update chapters and the promo if timing changed.
