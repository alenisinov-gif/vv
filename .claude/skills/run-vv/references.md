# Reel style references

There are three proven styles in this repo. To make another reel, copy the closest project and change its words and generator. Every style uses the `af_heart` voice, the logo at `assets/logo.svg`, and 1080×1920.

## 1. Narrative explainer: `videos/hook-reels/mind-blueprint-hook-3am` (33 s)
- Look: navy blueprint grid (`#071226`), cyan lines (`#5ad1ff`), hot pink (`#ff5c7a`) for the problem, mint (`#7dffb2`) for the fix. Montserrat 900 and Space Mono.
- Structure: 7 scenes, one per voice line: hook question, then the moment, reframe, mechanism diagram, why at night, try this, follow card.
- Motion: an SVG illustration per scene (bedroom, brain hotspot, shield, star sky, waves), a card shake on the cringe moment, a strike-through, a meter that drains.
- Sound: dreamy pad (`tools/pad.py`).
- Generator: `tools/build_hook.py`. Scene markup is hand-written per topic, so a new topic means editing the scene HTML.

## 2. Hook only: `videos/hook-reels/mind-blueprint-hooks/<NN-slug>` (6–9 s)
- Same palette as style 1. Layout: line icon at the top, mono kicker, a 3–4 line headline with one hot word, then a short mint tease line when the second voice line starts.
- The headline is on screen at frame 0. There is no payoff; it ends on the tease.
- Data-driven: add an entry to `tools/hooks.json`, then `driver.sh new-hook <slug>`. This is the cheapest way to make many reels.
- Topics so far: 01 shower ideas, 02 doorway effect, 03 phantom buzz, 04 earworms, 05 spotlight effect, 06 procrastination, 07 déjà vu, 08 frequency illusion, 09 negativity bias, 10 time flies, 11 contagious yawning.

## 3. Tech-listicle: `videos/hook-reels/mind-blueprint-5-shortcuts` (53 s)
- Modelled on the reference reel the user shared, a dark "5 free Claude Code plugins" listicle (instagram.com/reel/DgpqZfcg9sH).
- Look: `#080C14`→`#0D1524` radial background, dot grid, coral glow. Coral `#E07A5F` and peach `#F4A582` accents, teal `#2DD4BF`, red `#F87171`. Inter 800 titles, JetBrains Mono labels.
- Fixed chrome: logo and "THE MIND BLUEPRINT" top left, `0N / 05` counter top right, caption pill with the spoken word highlighted in peach, 8-segment progress bar.
- Structure: comparison-card hook (Them 1× vs You 47×), a hub with 5 nodes, then 5 numbered sections, each a card diagram (bars, scale, rooms and door, scanning grid, to-do list), then a CTA (typed "MIND" and a FOLLOW pill).
- Sound: an electronic bed at 104 BPM plus whoosh, blip, pop and click effects (`tools/sound.py`), all synthesized, so there are no licensing issues.
- Generator: `tools/build.py`. Use `wt("l4", "outweigh")` to fire an animation on a spoken word. For a part two, change the 8 lines in `audio_request.json` and the 5 section diagrams.

## Analysing a new reference reel
`mcp__vidIQ__vidiq_watch_shortform_content` with the reel URL and a motion-designer prompt (timeline, layout, palette hex values, type, text animation, SFX, transcript) costs 10 credits. Poll `vidiq_job_poll` until it completes (1–3 min). Write the findings up here as style 4.

## 4. Paper metaphor: `videos/hook-reels/mind-blueprint-phone-lever` (33 s)
- Reference: @minddecoded.official0 on TikTok, the account most similar to The Mind Blueprint that vidIQ account and outlier search found (faceless 2D motion-graphic psychology). Its outlier "manipulator vs overthinker" reel got 889K views, about 1,659× its median.
- Look: dark charcoal `#1A1B22` with a dot grid, alternating with beige paper `#E2DCD5` with vertical grain. Flat paper-cut shapes with a hard drop shadow. Crimson `#D32F2F`, olive `#5D6D4E` for "you", bone `#F4EFE8`.
- Rhythm: a new visual metaphor every ~1.5 s (16 scenes in 33 s), with a micro punch-in (scale 1.06→1) on every cut.
- Captions: one keyword at a time, Playfair Display 700 at 96 px, centred under the art. Filler words are skipped (STOP set) and key words turn crimson.
- Metaphors used: puppet hand on strings, notification badge climbing, slot machine, stamped title card, mystery box, radar rings around a brain, random-reward dots, heart / message / empty circle, pawn pulling a lever, lab press counter, predictable vs random bars, two-card choice. It ends on the puppet again so it loops.
- Sound: low synthesized drone plus click, whoosh, pop, snap, ding and tick (`tools/sound.py`).
- Generator: `tools/build.py`. Scenes are a `beats` list keyed to spoken words with `wt(line, word)`. Each scene's SVG lives in the `ART` dict, its motion in `anim()`.
