# The Mind Blueprint: channel setup kit

Plan steps 1–2 (`plans/the-mind-blueprint.md`). Nothing here has been posted or created anywhere. You set up the accounts yourself.

## 1. Name and handle check (checked 2026-12-08 with vidIQ lookups)

| Handle | YouTube | Instagram | TikTok |
|---|---|---|---|
| `themindblueprint` | **Taken** (small dark-psych Shorts channel) | **Taken** (empty account, 0 posts) | **Taken** (empty account, 0 videos) |
| `themindblueprinthq` | no profile found | no profile found | **Taken** (active "The Mind Blueprint" mindset account) |
| `mindblueprintexplained` | no profile found | no profile found | no profile found |

**Name crowding:** at least 6 YouTube channels already use the display name "The Mind Blueprint", and several of them are 2026 psychology or dark-psychology channels.

**Recommendation:**
- **Handle:** `@mindblueprintexplained` everywhere. It's 22 characters, within the limits on all three platforms.
- **Display name:** "The Mind Blueprint · Explained". The extra word separates you in search from the other channels with the same name, and it matches the "psychology explained" pitch.
- **Backup handles,** if the first one is gone by sign-up time: `mindblueprint.bitbybit` (Instagram only, since YouTube and TikTok don't allow dots in this form) or `mindblueprintbitbybit`.

"No profile found" means no public profile showed up in the lookup. It is not a guarantee. A handle can still be reserved, banned or private, so claim it on all three platforms the same day.

## 2. Visual assets (`brand/out/`)

| File | Use | Size |
|---|---|---|
| `avatar-800.png` | Profile picture on YouTube, Instagram and TikTok. Platforms crop it to a circle, and the brain sits safely inside that circle. | 800×800 |
| `youtube-banner-2560x1440.png` | YouTube banner. The logo, name and tagline sit inside the 1546×423 area that shows on every device; the blueprint lines outside it only show on TV. | 2560×1440 |
| `banner-safe-area-preview.png` | For checking only. It shows the mobile crop as a red dashed box. **Don't upload this one.** | 2560×1440 |

Re-render after edits: `python3 brand/src/render.py` (uses HTML and Playwright).

Colours:
- Navy `#0b1f3f`
- Cyan `#5ad1ff`
- Mint `#7dffb2`
- Coral dot `#ff5c7a`

Font: Inter.

## 3. Bios

**YouTube channel description** (about 900 characters, under the 1,000 limit):
```
Why does your brain replay one awkward moment at 3am? Why can't you stop checking your phone?

The Mind Blueprint explains psychology bit by bit: one idea per video, drawn as a simple blueprint, backed by research you can check yourself.

What you'll get:
• Short, clear explainers on memory, habits, emotions, attention and social behaviour
• Sources linked in every description
• Corrections posted openly when we get something wrong

What this channel is NOT: therapy, diagnosis or "dark psychology" manipulation tricks. It's education. If you're struggling, please talk to a professional. Crisis resources are linked in every video's pinned comment.

New explainers every couple of weeks, plus Shorts in between.
Subscribe and learn how your mind is built, one bit at a time.
```

**Instagram bio** (150-character limit):
```
Psychology, explained bit by bit 🧠
One idea per reel · sources in captions
Education, not therapy
↓ Full explainers on YouTube
```

**TikTok bio** (80-character limit):
```
Psychology, explained bit by bit 🧠 Sources in captions. Not therapy.
```

## 4. Video description template (YouTube long-form)

```
{One-sentence hook restating the question the video answers.}

In this video:
00:00 {Hook}
00:{xx} {Section 1}
0{x}:{xx} {Section 2}
0{x}:{xx} {Takeaway}

📚 SOURCES
1. {Author(s)} ({Year}). {Title}. {Journal}. {DOI or link}
2. …
Simplifications: {one line on what was simplified, e.g. "Effect sizes vary between studies; the 3am example is illustrative."}

✏️ CORRECTIONS
{None yet. If an error is found, it's listed here with the date: "YYYY-MM-DD: we said X; the study actually found Y."}

⚠️ This video is educational and is not medical or psychological advice, diagnosis or therapy. If you're struggling, please contact a qualified professional. Crisis lines are in the pinned comment.

#psychology #mindblueprint #{topic}
```

**Shorts and Reels caption template:**
```
{Hook line} 🧠
Source: {Author, Year}, link in the YouTube description / {DOI}
Education, not therapy. #psychology #{topic}
```

## 5. Pinned comment template

```
📌 Quick note from The Mind Blueprint:
This channel explains psychology research; it isn't therapy and can't diagnose anyone.
If this topic hit close to home, talking to a GP, counsellor or psychologist can really help.
If you're in crisis or thinking about harming yourself, please reach out now:
• US: call or text 988 (Suicide & Crisis Lifeline)
• UK & Ireland: Samaritans, 116 123
• Elsewhere: findahelpline.com lists free local lines
Sources and any corrections are in the description. Spotted a mistake? Reply here and we'll check it.
```

Check these numbers again before your first upload. The plan's accuracy workflow says to verify, not assume.

## 6. Account setup checklist (plan step 2)

- [ ] Claim `@mindblueprintexplained` on YouTube, Instagram and TikTok on the same day.
- [ ] Turn on 2-step verification for the Google account, Instagram and TikTok.
- [ ] YouTube: verify the phone number in Studio → Settings → Channel → Feature eligibility. This unlocks custom thumbnails and videos over 15 minutes.
- [ ] Check that your country is listed for the YouTube Partner Program (YouTube Help: "YouTube Partner Program availability").
- [ ] Upload the avatar and banner, and paste in the description. Then check the banner on a phone.
- [ ] Studio → Settings → Upload defaults: paste the video description template so every upload starts from it.
- [ ] Instagram: switch to a Creator account and paste the bio. TikTok: paste the bio.
- [ ] Add links: YouTube links to Instagram and TikTok, and the Instagram and TikTok bios link to the YouTube channel.
