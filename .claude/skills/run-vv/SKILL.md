---
name: run-vv
description: Build, voice, check, screenshot and render The Mind Blueprint reels (HyperFrames vertical videos) in this repo. Use to make a new hook reel or listicle reel, regenerate voice, rebuild after edits, take frames to look at, or render the MP4.
---

# Run the vv repo (The Mind Blueprint reels)

This repo holds HyperFrames video projects under `videos/`. Each project is HTML and GSAP that a Python generator writes from `audio_request.json` and the voice timings. There is no server to start. You drive a project with `.claude/skills/run-vv/driver.sh` (paths below are relative to the repo root): make the voice, build, check, look at frames, render. To make a new reel in one of the three existing styles, see `references.md` in this folder.

## Prerequisites (once per container)

The HyperFrames and media-use skills must be installed at `/root/.claude/skills/` (`scripts/install-skills.sh` does it). Then:

```bash
.claude/skills/run-vv/driver.sh setup        # pip install kokoro-onnx soundfile numpy
```

## Run (agent path)

```bash
D=.claude/skills/run-vv/driver.sh
P=videos/hook-reels/mind-blueprint-hooks/07-deja-vu     # any project dir
$D tts    $P              # Kokoro af_heart voice -> assets/voice/*.wav + audio_meta.json (~1 min)
$D build  $P              # regenerate index.html + music from the project's generator
$D check  $P              # prints "ok: True/False" + non-noise findings
$D snap   $P 0.5,4        # prints /tmp/vv-driver/snap-<name>.jpg - Read it
$D render $P              # renders/<name>.mp4, prints duration + h264/aac streams
$D frames $P/renders/07-deja-vu.mp4 0.3 5    # prints /tmp/vv-driver/frames.jpg - Read it
```

Order after changing words: `tts`, then `build`, then `check`, then `snap`, then `render`. After changing only the design in a generator: `build`, `check`, `snap`, `render`.

A new hook reel, verified end to end (11-contagious-yawn was made this way):

```bash
# 1. append an entry (slug, kicker, head, tease, l1, l2, icon SVG) to videos/hook-reels/mind-blueprint-hooks/tools/hooks.json
$D new-hook 11-contagious-yawn
P=videos/hook-reels/mind-blueprint-hooks/11-contagious-yawn
$D tts $P && $D build $P && $D check $P && $D render $P
cp $P/renders/11-contagious-yawn.mp4 videos/hook-reels/mind-blueprint-hooks/renders/hook-11-contagious-yawn.mp4
```

## Run (human path)

`cd <project> && npm run dev` opens HyperFrames Studio in a browser. It isn't useful headless. Use `npx hyperframes preview --background` if a person needs a link.

## Gotchas

- Generated files are outputs. Edit the generator (`tools/build.py`, `tools/build_hook.py`, or `videos/hook-reels/mind-blueprint-hooks/tools/build.py` with `hooks.json`), never `index.html`. A rebuild overwrites hand edits.
- The hook reels share one generator in `videos/hook-reels/mind-blueprint-hooks/tools/`. Each hook folder is its own HyperFrames project, because each needs its own `audio_meta.json`.
- Kokoro returns no word timestamps (`words: []`). Captions and the word-by-word highlight are timed by each word's share of characters, so they can drift slightly from the voice. Sync animations with the `wt(line, word)` helper in `5-shortcuts/tools/build.py`, not with fixed seconds.
- The audio engine takes `--hyperframes <dir>` (default `.`), not `--project`. The driver runs it inside the project dir.
- The voice is `af_heart` at speed 1.0 (1.05 for the listicle) with no echo or effects. The user chose it and rejected echo ("Nondreamy eco").
- `line_unread` warnings on captions can't be avoided for spoken-pace captions. The driver hides them along with other known noise. Real problems (`text_occluded`, `outside_safe_zone`, `text_below_floor`) still print.
- The safe zone for 1080×1920 is x 120–888 and y 288–1248, narrowing to x ≤ 780 below y 840. Reading text must be at least 28 px.
- Caption pills that use `display:flex` with word `<span>`s need `flex-wrap:wrap`. Without it, long chunks run outside the safe zone instead of wrapping.
- SVG `<text>` inside a filled SVG shape triggers `text_occluded`. Put labels in HTML instead.
- GSAP `svgOrigin` is per tween. Rotating two SVG groups with one tween pivots both around the same point.
- `snapshot` writes its contact sheet in parts and adds a final-frame PNG. The driver tiles the frames itself.
- Every render prints "BeginFrame did not run… Screenshot capture (slower)". It's harmless here; a render takes about 1–2 min for 50 s of video.
- Fonts in use (Inter, JetBrains Mono, Montserrat, Space Mono) are installed in the container, so the renders don't depend on the network for fonts.
- The shell blocks a bare `sleep N`. Wait on a condition instead.

## Troubleshooting

- `ModuleNotFoundError: kokoro_onnx` during tts: run `$D setup`.
- `check` prints `ok: False` with `text_occluded` on an SVG label: move the label to HTML (see Gotchas).
- `outside_safe_zone` on a caption word: add `flex-wrap:wrap` to the caption container.
- `text_below_floor`: raise that font to 28 px or more.
