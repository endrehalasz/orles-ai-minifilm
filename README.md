# ORLES – a 13 s AI mini-film made with a Blender previz

A test of how far a Blender previz (plus a storyboard) can reduce the number of paid AI generations, and how well video generation can follow a previz.

**Live page:** open `index.html` (GitHub Pages) – the full production log: process, shot plan, storyboard, sound, previz, base images, key frames, generations, costs and time.

- `ORLES_FINAL_v7.mp4` – the current, fixed film (v7 (final, with filmic layer): 13 s, 1080p, 24 fps, with sound); `ORLES_VEGLEGES_v6.mp4` – the original v6 cut
- Tab "Post-fix" on the page: sound, rotor (LTX-2.3 video inpaint) and tree canopy fixes made after v6, with before/after images
- `generalt/` – the generated video clips (Kling) and helper frames
- `kulcsok/`, `alapkepek/`, `kulcs_previz/` – approved key frames, base images, previz frames
- `previz/`, `DaVinci/` – Blender previz renders and the previz animatic with sound
- `source/` – generation and cut scripts, prompts (`source/prompts`), the page builder and its data (`project_data_en.json`)

Stack: Blender (previz), fal.ai (nano-banana/edit, Kling O3 / Kling 3.0 Pro, upscaler), ElevenLabs (sound effects), real recordings (Mixkit, Bigsoundbank CC0, OpenGameArt CC0), ffmpeg, DaVinci Resolve. Every step after the initial idea, including the cut, was done by Claude (Claude Code). Claude token use: roughly 700,000.

Sound library: the raw recordings are not redistributed (Mixkit license); only the finished film carries them. No API keys are in this repository.
