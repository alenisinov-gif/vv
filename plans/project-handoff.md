# The Mind Blueprint: project handoff

Upload this file to the Claude Project so any chat in it starts with the full picture. Last updated 2026-12-08.

## The channel in one paragraph
"The Mind Blueprint · Explained" (handle `@mindblueprintexplained`): psychology explained simply for curious non-experts aged 18–35. The signature series is **Bit by Bit**: each episode opens with an everyday moment, breaks one concept into 3 "bits", recaps, gives one thing to try today, and ends with a not-therapy note. The look is a blueprint style: navy grid, cyan, mint, coral and amber, set in Inter and JetBrains Mono. The full plan is in `plans/the-mind-blueprint.md`. Its constraints are solo work, at most 9 hours a week, an iPhone 7 plus an external mic, and $150 a month at most (default $0).

## Ground rules (from the plan)
- **Accuracy first.** Every central claim gets an evidence log: source, who was studied, whether it shows cause, one limitation.
- **Wording.** Use "research suggests", never "science proves". Flag contested findings or avoid them; ego depletion and power posing are out.
- **Descriptions.** Every description carries citations, a corrections section and a not-therapy note.
- **No harm.** Never diagnose viewers, and no "dark psychology".

## What's finished

### Brand (`brand/`)
- `channel-setup-kit.md` has:
  - the handle check
  - the display name
  - bios for YouTube, Instagram and TikTok
  - the description template
  - the pinned comment, with crisis lines 988, Samaritans 116 123 and findahelpline.com
  - the setup checklist
- `out/` holds `avatar-800.png`, `youtube-banner-2560x1440.png` and a preview of the banner's safe area.

### Long-form episodes (ready to post, `videos/long-videos/`)
| # | Title | Length | Folder |
|---|---|---|---|
| 1 | The 3 A.M. Brain (why worries feel worse at night) | 4:26 | `videos/long-videos/ep01-3am-brain/` |
| 2 | The Spotlight Effect (why you think everyone noticed) | 4:11 | `videos/long-videos/ep02-spotlight-effect/` |
| 3 | Why You Procrastinate (it's not laziness) | 4:08 | `videos/long-videos/ep03-procrastination/` |

Each folder has:
- `tools/script.json`: the narration
- `research/evidence-log.md`
- `publish-kit.md`: 3 title options, the description with chapters and sources, hashtags and Short notes
- `thumbnail.png` and `captions.srt`

The MP4s are not in git. They were delivered in chat, so keep them on your computer or Drive.

### Short-form reels (vertical, `videos/hook-reels/`)
Each reel has a `cover.png` (1080×1920) to use as its cover image.
- **Hook reels:** `mind-blueprint-hooks/01–11`:
  - shower ideas
  - doorway forgetting
  - phantom buzz
  - earworms
  - spotlight effect
  - procrastination
  - déjà vu
  - frequency illusion
  - negativity bias
  - time flies
  - contagious yawns
- **Other reels:**
  - `mind-blueprint-hook-3am`
  - `mind-blueprint-5-shortcuts`
  - `mind-blueprint-phone-lever`
- Hook reels 05 and 06 tease episodes 2 and 3. Reel 05's line "They didn't." overstates the study, so use the softer caption in Episode 2's kit or re-voice it.

## How to post an episode
1. Upload the MP4 to YouTube.
2. Pick a title and paste the description from `publish-kit.md`. Check its chapter times against the video.
3. Upload `captions.srt` "with timing".
4. Set `thumbnail.png`.
5. Pin the comment from `brand/channel-setup-kit.md` §5.
6. A few days later, post the matching hook reel as a Short.

Suggested order: one episode a week (Ep 1 → 2 → 3), with Shorts in between, in line with the plan's 4-week cycle.

## How to make the next episode (in a Claude Code session on this repo)
1. **Pick a topic and research it.** Verify each study before writing, and fill in `research/evidence-log.md`.
2. **Write the script.** Use the same structure in `tools/script.json`:
   - hook scenes, ending with a scene called `same`
   - three bit cards
   - recap and lens
   - "try" and the tip
   - `note`, `outro` and `end`
   - about 650–700 words, which gives about 4 minutes
3. **Copy a folder.** Copy an episode folder (Ep 2 or 3 are simplest) and rename it in `package.json` and `meta.json`.
4. **Voice it.** Generate `audio_request.json` from the script, then run `bash .claude/skills/run-vv/driver.sh tts <folder>`.
5. **Draw the scenes.** Write `tools/build.py` using the shared builder `videos/_lib/bitkit.py`. Standard scenes are one line each; custom scenes are SVG with animations cued to words.
6. **Build and preview.** Run `python3 -I tools/build.py` and `python3 -I tools/sound.py assets/music_bed.wav <seconds>`. Then check the result with the driver's `check` and `snap` commands.
7. **Render.** Rendering takes about 1 hour per episode at 1080p.
8. **Finish the extras.** Write `publish-kit.md` and the thumbnail (`tools/thumbnail.py`), then commit.

The work is on the branch `claude/funny-cerf-m7y0xl` in `alenisinov-gif/vv`.

## Open decisions and known gaps
- **Voice.** The episodes use an AI narrator (Kokoro "af_heart"). The plan assumes your own voice. Re-recording from `tools/script.json` is supported, and the build re-times itself to the new audio.
- **Length.** The episodes run about 4 minutes against the plan's 5–8. Longer episodes need more research per topic, not padding.
- **Next topics.** Strong candidates, each already with a hook reel:
  - the negativity bias
  - the frequency illusion
  - why time speeds up with age
  - the doorway effect
- **Still to do:**
  - Claim the handles.
  - Work through the plan's step-2 checklist: YouTube Partner Program eligibility and verification.
  - Run the iPhone gear test.
  - Answer two older questions: which HyperFrames registry items to install, and whether to re-voice hook reel 05.
