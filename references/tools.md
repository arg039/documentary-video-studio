# Free tool stack

| Job | Tool | Licence | Notes |
|---|---|---|---|
| Edit as code (main) | Remotion | Free for individuals/small teams (company licence above a size; check remotion.dev/license) | React compositions, 4K via --scale=2, @remotion/three for 3D |
| Motion graphics as HTML | HyperFrames (heygen-com/hyperframes) | Open source | Run locally with npx |
| Transcribe / captions / word timings | whisper.cpp + ggml-large-v3-turbo | MIT | Use the CUDA build on NVIDIA |
| Local TTS with cloning | e.g. VoxCPM2 or another commercial-use model | Check model licence | See voice.md |
| Voice clean-up | DeepFilterNet 3, Resemble Enhance | MIT/Apache | For self-recorded voice |
| Sound effects from text | earshot | MIT | Procedural, no model |
| Editing rules, silence/mistake cuts, short-form | Herk Edit Kit | MIT | Use only the free parts; leave paid API keys empty |
| Silence cutting | auto-editor | Unlicense | `--export resolve` for a DaVinci timeline |
| Shot detection | PySceneDetect | BSD | split footage into shots |
| Diagrams / math animation | Manim Community | MIT | Text() works without LaTeX |
| 3D shots, maps | Blender + BlenderGIS | GPL | OSM maps need credit; Poly Haven HDRIs (CC0) |
| Lip sync for cartoons | Rhubarb Lip Sync | MIT | |
| Everything audio/video | FFmpeg | LGPL/GPL | GPU encoders |
| Manual edit (optional) | DaVinci Resolve (free) | Free | |
| Research | a YouTube keyword tool's free tier | | Never spend credits without asking |

Deliberately avoided: YouTube downloaders (no rips), tools whose core needs a paid API key, non-commercial models or effects packs.

Install each Python tool in its own virtual environment inside a `Tools/` folder, and keep a one-page "TOOLS - how to use.txt" with the exact command per tool.
