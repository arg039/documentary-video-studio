# Lessons that cost hours

- Per-chunk style instructions made the TTS voice change speaker mid-video. Clone from one reference, no style text.
- Re-voicing on pitch flags alone cost a whole day; listeners heard no difference. Fix only wrong words, glitches, wrong speaker.
- Narration was inaudible because SFX weren't ducked. Duck everything under the voice and measure.
- A mix without loudness normalisation came out at -18 LUFS. Always normalise.
- A "no Content ID" note on a stock-music page meant nothing: several tracks were claimed, one hours after checks passed.
- Thumbnail-only review let CGI clips into a "real footage" video. Use API metadata and watch each clip.
- A shot captioned as one city was another city. A file labelled as a person was a photo of a museum wall. Verify.
- Agency clips carry logo bugs and title cards: crop/trim and check frames.
- Two renders at once ran out of memory; copying footage per render chunk took 40 minutes each. Bundle once, link footage, one job at a time.
- Missing fonts in the render project silently changed every title.
- Desktop screen capture recorded the wrong window while a browser extension drove another. Capture the window you need, check a frame at 100 %.
- Screen recordings must hide bookmarks bars, emails, account names, notifications, file paths.
- A planned title had been used by another channel days earlier. Search first.
- Vertical crops of a 16:9 video chopped titles; letterboxed versions looked cheap. Make real vertical edits.
- Cloud sandboxes that restart between turns kill background renders: render on the local machine or in short foreground chunks.
- OS auto-restarts and sleep killed overnight jobs: set active hours / no auto-restart and keep the network on while the screen is off.
- Clips that only loosely matched the narration felt random to viewers. Match the words literally.
- Calm melodic music undercut a crime story; drones felt like noise. Match music to genre (suspense for crime, calm for science, uplifting for brand).
