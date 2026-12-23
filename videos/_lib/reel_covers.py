"""Renders a 1080x1920 cover (cover.png) for every reel, in the channel's look.
Text sits in the middle 1080x1350 so it survives the profile-grid crop.
Run from the repo root:  python3 -I videos/_lib/reel_covers.py
"""
import json, subprocess, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
CORAL, MINT, SKY, GOLD = "#ff5c7a", "#7dffb2", "#5ad1ff", "#ffd166"

# folder, kicker, headline lines ([text, highlight?]), accent, big glyph
REELS = [
    ("hook-reels/mind-blueprint-hook-3am", "the 3 a.m. brain", [("Why your brain", 0), ("replays THAT", 1), ("moment at 3am", 0)], SKY, "3AM"),
    ("hook-reels/mind-blueprint-5-shortcuts", "5 hidden shortcuts", [("Why you replay", 0), ("mistakes", 1), ("for days", 0)], MINT, "5"),
    ("hook-reels/mind-blueprint-phone-lever", "variable rewards", [("Your phone works", 0), ("like a slot", 1), ("machine", 1)], GOLD, "777"),
    ("hook-reels/mind-blueprint-hooks/01-shower-ideas", "shower ideas", [("Why your best", 0), ("ideas", 1), ("come in the shower", 0)], SKY, "💡"),
    ("hook-reels/mind-blueprint-hooks/02-doorway-forget", "the doorway effect", [("Walked in and", 0), ("forgot why?", 1), ("Blame the door", 0)], MINT, "🚪"),
    ("hook-reels/mind-blueprint-hooks/03-phantom-buzz", "phantom vibration", [("Felt your phone", 0), ("buzz?", 1), ("It didn't.", 0)], CORAL, "📳"),
    ("hook-reels/mind-blueprint-hooks/04-earworm", "earworms", [("Why that song", 0), ("won't leave", 1), ("your head", 0)], GOLD, "🎵"),
    ("hook-reels/mind-blueprint-hooks/05-spotlight-effect", "the spotlight effect", [("They noticed", 0), ("less", 1), ("than you think", 0)], GOLD, "🔦"),
    ("hook-reels/mind-blueprint-hooks/06-procrastination", "procrastination", [("It's not", 0), ("laziness.", 1), ("It's a feeling.", 0)], CORAL, "⏰"),
    ("hook-reels/mind-blueprint-hooks/07-deja-vu", "déjà vu", [("Déjà vu might be", 0), ("your memory", 1), ("fact-checking", 0)], SKY, "🔁"),
    ("hook-reels/mind-blueprint-hooks/08-frequency-illusion", "frequency illusion", [("Now you see it", 0), ("everywhere", 1), ("Here's why", 0)], MINT, "👀"),
    ("hook-reels/mind-blueprint-hooks/09-negativity-bias", "negativity bias", [("1 insult", 1), ("beats", 0), ("10 compliments", 0)], CORAL, "1:10"),
    ("hook-reels/mind-blueprint-hooks/10-time-flies", "time perception", [("Why the years", 0), ("speed up", 1), ("as you age", 0)], GOLD, "⏳"),
    ("hook-reels/mind-blueprint-hooks/11-contagious-yawn", "contagious yawns", [("Why yawns are", 0), ("contagious", 1), ("", 0)], SKY, "🥱"),
]


def page(kicker, lines, accent, glyph):
    rows = "".join(
        f'<div style="color:{accent if hi else "#fff"}">{t}</div>' for t, hi in lines if t)
    longest = max(len(t) for t, _ in lines)
    size = 132 if longest <= 11 else 112 if longest <= 15 else 96
    is_text = all(c.isascii() for c in glyph)
    g_style = ("font-family:'JetBrains Mono',monospace;font-weight:900;font-size:%dpx;color:%s;"
               "opacity:.95" % (230 if len(glyph) <= 2 else 170, accent)) if is_text else \
              "font-size:220px;font-family:'Noto Color Emoji',sans-serif"
    return f"""<html><body style="margin:0"><div style="width:1080px;height:1920px;position:relative;overflow:hidden;
 font-family:Inter,sans-serif;background:#050f22;
 background-image:linear-gradient(rgba(90,209,255,.09) 2px,transparent 2px),linear-gradient(90deg,rgba(90,209,255,.09) 2px,transparent 2px);background-size:72px 72px">
 <div style="position:absolute;inset:0;background:radial-gradient(circle at 50% 40%,{accent}33,transparent 55%)"></div>
 <div style="position:absolute;left:0;right:0;top:330px;text-align:center;{g_style}">{glyph}</div>
 <div style="position:absolute;left:70px;right:70px;top:760px;text-align:center">
   <div style="display:inline-block;padding:14px 34px;border:4px solid {accent};border-radius:60px;color:{accent};
     font-family:'JetBrains Mono',monospace;font-weight:800;font-size:40px;text-transform:uppercase;letter-spacing:2px">{kicker}</div>
   <div style="margin-top:44px;font-weight:900;font-size:{size}px;line-height:1.04;letter-spacing:-2px">{rows}</div>
 </div>
 <div style="position:absolute;left:0;right:0;top:1520px;text-align:center;font-family:'JetBrains Mono',monospace;
   font-weight:700;font-size:36px;color:#9fc0dd">THE MIND BLUEPRINT · EXPLAINED</div>
</div></body></html>"""


jobs = []
for folder, kicker, lines, accent, glyph in REELS:
    out = ROOT / folder / "cover.png"
    jobs.append({"path": str(out), "html": page(kicker, lines, accent, glyph)})

js = """const {chromium}=require('playwright');const jobs=%s;(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const j of jobs){await p.setContent(j.html);await p.waitForTimeout(250);await p.screenshot({path:j.path});console.log(j.path);}
await b.close();})();""" % json.dumps(jobs)
subprocess.run(["node", "-e", js], check=True)
