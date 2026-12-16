# Your studio config (copy to config.md and fill in; keep config.md private, it is git-ignored)

- Brand / channel name: <YOUR_BRAND>
- How the brand is spoken: <e.g. letters "A-B-C studio">
- Narration languages: <PRIMARY_LANGUAGE> (default audio track) + <SECOND_LANGUAGE> (extra track, optional)
- On-screen text language: <e.g. English only>
- Time zone and upload slot: <TZ>, <e.g. 7 PM>, <one long video a week>
- Project root on disk: <PROJECT_ROOT>  (e.g. D:\Studio or ~/studio)
- Voice references: <PROJECT_ROOT>/voice-references/<primary>.wav + .txt, <secondary>.wav + .txt
- TTS server: <e.g. http://localhost:PORT> (engine, GPU)
- whisper.cpp binary + model: <path>/whisper-cli, <path>/ggml-large-v3-turbo.bin
- GPU encoder: <h264_nvenc | h264_amf | h264_qsv | libx264>
- Footage library sheet: <PROJECT_ROOT>/footage-library.xlsx
- Brand sting / end card files: <paths>
- Fonts: <brand fonts, copied into each edit project>
- Music sources allowed: <e.g. NCS first, Pixabay for SFX>
- Banned tracks/artists (got claims): <keep a running list>
- Things never shown on screen: <bookmarks bar, emails, account names, keys, notifications, personal paths>
- API keys: NEVER here. Use environment variables (e.g. PIXABAY_API_KEY) or a password manager.
