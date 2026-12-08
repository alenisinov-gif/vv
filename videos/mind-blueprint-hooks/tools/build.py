"""Builds one hook reel's index.html from hooks.json + its audio_meta.json. Usage: build.py <hooks.json> <slug> <projdir>"""
import json, sys, re
H = {h["slug"]: h for h in json.load(open(sys.argv[1]))}[sys.argv[2]]
proj = sys.argv[3]
meta = json.load(open(f"{proj}/audio_meta.json"))
req = {l["id"]: l["text"] for l in json.load(open(f"{proj}/audio_request.json"))["lines"]}
GAP, t, lines = 0.25, 0.25, []
for v in meta["voices"]:
    lines.append(dict(id=v["id"], start=round(t, 2), dur=round(v["duration_s"], 2), path=v["path"], text=req[v["id"]]))
    t += v["duration_s"] + GAP
TOTAL = round(t + 0.7, 2)
s2 = round(lines[1]["start"] - 0.1, 2)
caps = []
for l in lines:
    chunks, cur = [], []
    for w in l["text"].split():
        cur.append(w)
        if len(cur) == 4 or re.search(r"[.,?!]$", w): chunks.append(" ".join(cur)); cur = []
    if cur: chunks.append(" ".join(cur))
    tc, s = sum(map(len, chunks)), l["start"]
    for c in chunks:
        d = l["dur"] * len(c) / tc; caps.append((round(s, 2), round(d, 2), c)); s += d
cap_html = "\n".join(f'        <div id="cap{i}" class="clip cap" data-start="{s}" data-duration="{d}" data-track-index="3">{c}</div>' for i, (s, d, c) in enumerate(caps))
audio_html = "\n".join(f'    <audio id="vo_{l["id"]}" class="clip" src="{l["path"]}" data-start="{l["start"]}" data-duration="{l["dur"]}" data-track-index="4"></audio>' for l in lines)
HS = 68 if max(len(w) for w in re.sub("<[^>]+>", "", H["head"]).split()) > 12 else 84
html = f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      :root {{ --ground:#071226; --grid:rgba(90,209,255,0.10); --line:#5ad1ff; --ink:#f4f8ff; --dim:#8aa3c7; --hot:#ff5c7a; --calm:#7dffb2;
        --font-display:"Montserrat", sans-serif; --font-mono:"Space Mono", monospace; }}
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ width:1080px; height:1920px; overflow:hidden; background:var(--ground); }}
      #root {{ position:relative; width:1080px; height:1920px; overflow:hidden; font-family:var(--font-display); color:var(--ink); background-color:var(--ground);
        background-image:linear-gradient(var(--grid) 2px, transparent 2px), linear-gradient(90deg, var(--grid) 2px, transparent 2px),
          linear-gradient(rgba(90,209,255,0.04) 1px, transparent 1px), linear-gradient(90deg, rgba(90,209,255,0.04) 1px, transparent 1px);
        background-size:120px 120px, 120px 120px, 24px 24px, 24px 24px; }}
      #vignette {{ position:absolute; inset:0; background:radial-gradient(ellipse at 47% 40%, transparent 35%, rgba(3,8,18,0.85) 100%); }}
      .scene {{ position:absolute; left:0; top:0; width:1080px; height:1920px; }}
      .center {{ position:absolute; left:120px; width:660px; text-align:center; }}
      #icon {{ position:absolute; left:245px; top:300px; width:410px; height:280px; }}
      #kicker {{ top:610px; font-family:var(--font-mono); font-size:34px; letter-spacing:0.12em; color:var(--line); text-transform:uppercase; }}
      #head {{ top:680px; font-weight:900; font-size:{HS}px; line-height:1.02; letter-spacing:-0.02em; }}
      #head em {{ font-style:normal; color:var(--hot); }}
      #tease {{ top:720px; font-weight:900; font-size:96px; line-height:1.02; color:var(--calm); }}
      .cap {{ position:absolute; left:120px; width:660px; top:1130px; text-align:center; font-weight:800; font-size:50px; line-height:1.15; color:#fff; text-shadow:0 4px 18px rgba(0,0,0,0.9); }}
      #wm {{ position:absolute; left:790px; top:300px; width:84px; height:84px; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      <div id="vignette"></div>
      <div id="base" class="clip scene" data-start="0" data-duration="{TOTAL}" data-track-index="1">
        <svg id="icon" viewBox="0 0 410 280" fill="none" stroke="#5ad1ff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round">{H['icon']}</svg>
        <div id="kicker" class="center">{H['kicker']}</div>
      </div>
      <div id="sA" class="clip scene" data-start="0" data-duration="{s2}" data-track-index="2">
        <div id="head" class="center">{H['head']}</div>
      </div>
      <div id="sB" class="clip scene" data-start="{s2}" data-duration="{round(TOTAL - s2, 2)}" data-track-index="2">
        <div id="tease" class="center">{H['tease']}</div>
      </div>
      <img id="wm" class="clip" src="assets/logo.svg" alt="" data-start="0" data-duration="{TOTAL}" data-track-index="5"/>
      <div id="captions">
{cap_html}
      </div>
    </div>
{audio_html}
    <audio id="music" class="clip" src="assets/music.wav" data-start="0" data-duration="{TOTAL}" data-track-index="6" data-volume="0.32" data-fade-in="0.5" data-fade-out="1"></audio>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      tl.fromTo("#icon", {{ scale: 1.06, y: 0 }}, {{ scale: 1, y: -10, duration: {TOTAL}, ease: "sine.out" }}, 0);
      tl.fromTo("#icon [class]", {{ opacity: 0.3 }}, {{ opacity: 1, duration: 0.45, stagger: 0.12, yoyo: true, repeat: {int(TOTAL / 0.9)}, ease: "sine.inOut" }}, 0);
      tl.fromTo("#head", {{ scale: 1.05 }}, {{ scale: 1, duration: 1.2, ease: "power2.out" }}, 0);
      tl.fromTo("#head em", {{ opacity: 0.6 }}, {{ opacity: 1, duration: 0.3, yoyo: true, repeat: 3 }}, 0.3);
      tl.fromTo("#tease", {{ opacity: 0, y: 40, scale: 0.94 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.4, ease: "back.out(2)" }}, {s2});
      tl.fromTo("#wm", {{ opacity: 0 }}, {{ opacity: 0.9, duration: 0.5 }}, 0.3);
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
"""
open(f"{proj}/index.html", "w").write(html)
print(sys.argv[2], "total", TOTAL)
