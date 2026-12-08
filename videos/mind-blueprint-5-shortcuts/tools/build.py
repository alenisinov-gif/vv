"""Builds index.html for 'The Mind Blueprint: 5 hidden shortcuts' from audio_meta.json timings.
Style follows a dark tech-listicle look: header + step counter, mono kicker, bold title, card diagrams,
caption pill with active-word highlight, segmented progress bar."""
import json, re
meta = json.load(open("audio_meta.json"))
req = {l["id"]: l["text"] for l in json.load(open("audio_request.json"))["lines"]}
GAP = 0.35
L, t = {}, 0.3
for v in meta["voices"]:
    L[v["id"]] = dict(start=round(t, 3), dur=v["duration_s"], path=v["path"], text=req[v["id"]])
    t += v["duration_s"] + GAP
TOTAL = round(t + 1.2, 2)
ids = [f"l{i}" for i in range(1, 9)]
# word timings by character share (Kokoro gives no word stamps)
W = {}
for lid in ids:
    l = L[lid]; words = l["text"].split(); weights = [len(w) + 1 for w in words]; tot = sum(weights); s = l["start"]; out = []
    for w, k in zip(words, weights):
        d = l["dur"] * k / tot; out.append((w, round(s, 3), round(d, 3))); s += d
    W[lid] = out
def wt(lid, needle, occ=0):
    hits = [s for w, s, d in W[lid] if needle.lower() in w.lower()]
    return round(hits[occ], 2)
# scenes
S = {}
for i, lid in enumerate(ids):
    s = 0 if i == 0 else L[lid]["start"] - 0.2
    e = TOTAL if i == 7 else L[ids[i + 1]]["start"] - 0.2
    S[i + 1] = (round(s, 2), round(e - s, 2))
st = {k: v[0] for k, v in S.items()}
def clip(k, extra=""):
    return f'class="clip scene" data-start="{S[k][0]}" data-duration="{S[k][1]}" data-track-index="1" {extra}'

# caption pill chunks (<=3 words) with per-word spans
caps, capjs = [], []
ci = 0
for lid in ids:
    chunk = []
    groups = []
    for w in W[lid]:
        chunk.append(w)
        if len(chunk) == 3 or re.search(r"[.,?!]$", w[0]): groups.append(chunk); chunk = []
    if chunk: groups.append(chunk)
    for g in groups:
        s0 = g[0][1]; e0 = g[-1][1] + g[-1][2]
        spans = " ".join(f'<span id="w{ci}_{j}" class="wd">{w}</span>' for j, (w, _, _) in enumerate(g))
        caps.append(f'        <div id="cap{ci}" class="clip cap" data-start="{s0}" data-duration="{round(e0 - s0, 3)}" data-track-index="3">{spans}</div>')
        for j, (_, ws, wd) in enumerate(g):
            capjs.append(f'tl.set("#w{ci}_{j}", {{ color: "#F4A582" }}, {ws}); tl.set("#w{ci}_{j}", {{ color: "#FFFFFF" }}, {round(ws + wd, 3)});')
        ci += 1

audio = [f'    <audio id="vo_{lid}" class="clip" src="{L[lid]["path"]}" data-start="{L[lid]["start"]}" data-duration="{round(L[lid]["dur"], 3)}" data-track-index="4"></audio>' for lid in ids]
sfx_n = [0]
def sfx(name, at, vol=0.5):
    sfx_n[0] += 1
    d = {"blip": 0.09, "whoosh": 0.45, "click": 0.03, "pop": 0.12}[name]
    audio.append(f'    <audio id="fx{sfx_n[0]}" class="clip" src="assets/sfx_{name}.wav" data-start="{round(at, 2)}" data-duration="{d}" data-track-index="{6 + sfx_n[0] % 3}" data-volume="{vol}"></audio>')
for k in range(2, 9): sfx("whoosh", st[k], 0.35)
sfx("pop", 1.2); sfx("pop", 3.1)
for i in range(5): sfx("blip", st[2] + 0.7 + 0.14 * i, 0.4)
sfx("pop", wt("l3", "really") + 0.6); sfx("click", wt("l4", "insult"), 0.6); sfx("pop", wt("l4", "threats"))
sfx("pop", wt("l5", "files")); sfx("blip", wt("l6", "suddenly"), 0.4); sfx("pop", wt("l7", "open", 1))
for n in range(1, 5): sfx("click", wt("l8", "Comment") + 0.15 * n, 0.6)
sfx("pop", wt("l8", "follow"))

progress = "".join(f'<div class="seg"><div id="segf{k}" class="segf"></div></div>' for k in range(1, 9))
counters = "\n".join(f'      <div id="cnt{k}" class="clip counter" data-start="{S[k][0]}" data-duration="{S[k][1]}" data-track-index="2">0{k-2} <span>/ 05</span></div>' for k in range(3, 8))

def header(k, kicker, title):
    return f'<div id="k{k}" class="kicker">{kicker}</div><div id="t{k}" class="title">{title}</div>'

person = lambda x, y, cls="": f'<g class="pp {cls}" transform="translate({x} {y})"><circle cx="0" cy="-22" r="13"/><path d="M-22 18 C-22 -4 22 -4 22 18 Z"/></g>'
crowd = "".join(person(60 + i * 77, 52, "hit" if i in (2, 5) else "") for i in range(8))

hub_nodes = [("01", "Spotlight", 330, 46), ("02", "Negativity", 110, 160), ("03", "Doorway", 550, 160), ("04", "Frequency", 165, 352), ("05", "Open loops", 495, 352)]
hub_lines = "".join(f'<path class="hl" d="M330 205 L{x} {y}"/>' for _, _, x, y in hub_nodes)
hub_chips = "".join(f'<div class="hnode" id="hn{i}" style="left:{x - 105}px; top:{y - 30}px"><span class="mono">{n}</span> {name}</div>' for i, (n, name, x, y) in enumerate(hub_nodes))
words = ["coffee", "BLUEPRINT", "tuesday", "orbit", "maple", "BLUEPRINT", "signal", "BLUEPRINT", "harbor", "velvet", "pixel", "BLUEPRINT"]
grid = "".join(f'<div class="wchip{" bp" if w == "BLUEPRINT" else ""}" id="wc{i}" style="left:{30 + (i % 3) * 205}px; top:{70 + (i // 3) * 80}px">{w.lower()}</div>' for i, w in enumerate(words))
todos = [("Reply to email", True), ("Gym", True), ("Groceries", True), ("Call the dentist", False)]
todo = "".join(f'<div class="todo{" open" if not d else ""}" id="td{i}"><div class="box">{"<svg viewBox=\'0 0 24 24\'><path d=\'M4 12 l5 5 l11 -11\'/></svg>" if d else ""}</div><div class="tt">{n}</div></div>' for i, (n, d) in enumerate(todos))

html = f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      :root {{ --bg0:#080C14; --bg1:#0D1524; --card:rgba(17,26,46,0.88); --stroke:rgba(122,139,158,0.28); --coral:#E07A5F; --peach:#F4A582; --cyan:#2DD4BF;
        --red:#F87171; --ink:#FFFFFF; --muted:#7A8B9E; --sans:"Inter", sans-serif; --mono:"JetBrains Mono", monospace; }}
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ width:1080px; height:1920px; overflow:hidden; background:var(--bg0); }}
      #root {{ position:relative; width:1080px; height:1920px; overflow:hidden; font-family:var(--sans); color:var(--ink);
        background:radial-gradient(ellipse 900px 1200px at 50% 45%, var(--bg1), var(--bg0)); }}
      #dots {{ position:absolute; inset:0; background-image:radial-gradient(rgba(122,139,158,0.16) 2px, transparent 2px); background-size:36px 36px; }}
      #glow {{ position:absolute; left:90px; top:560px; width:720px; height:560px; border-radius:50%; background:radial-gradient(closest-side, rgba(224,122,95,0.20), transparent); }}
      .scene {{ position:absolute; left:0; top:0; width:1080px; height:1920px; }}
      .mono {{ font-family:var(--mono); }}
      #brandlogo {{ position:absolute; left:120px; top:292px; width:64px; height:64px; }}
      #brandname {{ position:absolute; left:198px; top:310px; font-family:var(--mono); font-size:28px; letter-spacing:0.12em; color:var(--muted); }}
      .counter {{ position:absolute; left:700px; top:308px; width:188px; text-align:right; font-family:var(--mono); font-size:30px; font-weight:700; color:var(--coral); }}
      .counter span {{ color:var(--muted); font-weight:400; }}
      .kicker {{ position:absolute; left:120px; top:400px; width:760px; font-family:var(--mono); font-size:30px; letter-spacing:0.08em; color:var(--coral); text-transform:uppercase; }}
      .title {{ position:absolute; left:120px; top:446px; width:760px; font-weight:800; font-size:78px; line-height:1.04; letter-spacing:-0.025em; }}
      .canvas {{ position:absolute; left:120px; top:620px; width:660px; height:420px; }}
      .card {{ position:absolute; background:var(--card); border:2px solid var(--stroke); border-radius:22px; }}
      .lbl {{ font-family:var(--mono); font-size:28px; letter-spacing:0.08em; color:var(--muted); text-transform:uppercase; }}
      .tag {{ position:absolute; padding:10px 22px; border-radius:40px; font-family:var(--mono); font-size:28px; font-weight:700; letter-spacing:0.06em; }}
      .tag.red {{ background:rgba(248,113,113,0.16); color:var(--red); border:2px solid var(--red); }}
      .tag.cyan {{ background:rgba(45,212,191,0.14); color:var(--cyan); border:2px solid var(--cyan); }}
      .tag.coral {{ background:rgba(224,122,95,0.16); color:var(--peach); border:2px solid var(--coral); }}
      /* captions + progress */
      #pill {{ position:absolute; left:120px; top:1070px; width:660px; height:112px; border-radius:28px; background:rgba(8,12,20,0.82); border:2px solid var(--stroke); }}
      .cap {{ position:absolute; left:140px; top:1070px; width:620px; height:112px; display:flex; flex-wrap:wrap; align-content:center; align-items:center; justify-content:center; text-align:center;
        font-weight:800; font-size:46px; line-height:1.1; color:#fff; }}
      .wd {{ margin:0 7px; }}
      #prog {{ position:absolute; left:120px; top:1212px; width:660px; height:10px; display:flex; gap:10px; }}
      .seg {{ flex:1; height:10px; border-radius:5px; background:rgba(122,139,158,0.22); overflow:hidden; }}
      .segf {{ width:100%; height:100%; background:var(--coral); transform-origin:left center; transform:scaleX(0); }}
      /* s1 */
      .vs {{ top:0; width:315px; height:410px; padding:28px; }}
      #vsA {{ left:0; }} #vsB {{ left:345px; border-color:rgba(224,122,95,0.5); }}
      .vnum {{ font-weight:800; font-size:110px; letter-spacing:-0.03em; margin-top:18px; }}
      .vsub {{ font-family:var(--mono); font-size:28px; color:var(--muted); }}
      .track {{ position:absolute; left:28px; right:28px; top:278px; height:16px; border-radius:8px; background:rgba(122,139,158,0.2); overflow:hidden; }}
      .fill {{ width:100%; height:100%; transform-origin:left center; }}
      #fA {{ background:var(--cyan); }} #fB {{ background:var(--coral); }}
      #tagA {{ left:28px; top:322px; }} #tagB {{ left:16px; top:322px; padding:10px 12px; font-size:28px; letter-spacing:0; }}
      /* s2 hub */
      #hubsvg {{ position:absolute; left:0; top:0; width:660px; height:420px; }}
      .hl {{ stroke:var(--coral); stroke-width:3; stroke-dasharray:6 8; fill:none; }}
      #hubcore {{ position:absolute; left:262px; top:137px; width:136px; height:136px; }}
      .hnode {{ position:absolute; width:210px; height:60px; border-radius:16px; background:var(--card); border:2px solid var(--stroke); font-weight:700; font-size:28px;
        display:flex; align-items:center; justify-content:center; gap:10px; }}
      .hnode .mono {{ color:var(--coral); font-size:28px; }}
      /* s3 */
      #c3 {{ left:0; top:0; width:660px; height:420px; padding:24px 30px; }}
      #crowd {{ position:absolute; left:0; top:12px; width:660px; height:90px; }}
      .pp {{ fill:none; stroke:var(--muted); stroke-width:4; }}
      .brow {{ position:absolute; left:30px; width:600px; }}
      .brow .lbl {{ display:flex; justify-content:space-between; margin-bottom:12px; }}
      .brow .lbl b {{ color:#fff; font-size:34px; }}
      .bar {{ height:30px; border-radius:15px; background:rgba(122,139,158,0.18); overflow:hidden; }}
      .bfill {{ height:100%; border-radius:15px; transform-origin:left center; }}
      #br1 {{ top:120px; }} #br2 {{ top:228px; }}
      #bf1 {{ width:100%; background:var(--coral); }} #bf2 {{ width:50%; background:var(--cyan); }}
      #tag3 {{ left:30px; top:336px; }}
      /* s4 */
      #scale {{ position:absolute; left:30px; top:40px; width:600px; height:330px; }}
      #tag4 {{ left:210px; top:350px; }}
      /* s5 */
      .room {{ top:30px; width:250px; height:300px; padding:24px; }}
      #roomA {{ left:0; }} #roomB {{ left:410px; }}
      .room .rn {{ font-weight:800; font-size:44px; margin:10px 0 26px; }}
      .goal {{ padding:12px 14px; border-radius:14px; font-family:var(--mono); font-size:28px; font-weight:700; text-align:center; }}
      #goalA {{ background:rgba(45,212,191,0.14); color:var(--cyan); border:2px solid var(--cyan); }}
      #goalB {{ background:rgba(122,139,158,0.14); color:var(--muted); border:2px dashed var(--muted); }}
      #door {{ position:absolute; left:278px; top:90px; width:104px; height:180px; }}
      #you {{ position:absolute; left:110px; top:300px; width:34px; height:34px; border-radius:50%; background:var(--peach); box-shadow:0 0 24px var(--coral); }}
      #tag5 {{ left:200px; top:356px; }}
      /* s6 */
      #c6 {{ left:0; top:0; width:660px; height:420px; overflow:hidden; }}
      #seen {{ position:absolute; left:30px; top:18px; }}
      #seenN {{ position:absolute; left:420px; top:14px; width:210px; text-align:right; font-family:var(--mono); font-weight:700; font-size:34px; color:var(--peach); }}
      .wchip {{ position:absolute; width:190px; height:62px; border-radius:14px; border:2px solid var(--stroke); font-family:var(--mono); font-size:28px; color:var(--muted);
        display:flex; align-items:center; justify-content:center; }}
      #beam {{ position:absolute; left:0; top:60px; width:660px; height:6px; background:var(--cyan); box-shadow:0 0 30px 8px rgba(45,212,191,0.55); }}
      /* s7 */
      #c7 {{ left:0; top:0; width:660px; height:420px; padding:22px 30px; }}
      .todo {{ display:flex; align-items:center; gap:22px; height:72px; border-bottom:2px solid var(--stroke); }}
      .todo .box {{ width:44px; height:44px; border-radius:12px; border:3px solid var(--muted); display:flex; align-items:center; justify-content:center; }}
      .todo .box svg {{ width:30px; height:30px; fill:none; stroke:var(--cyan); stroke-width:4; stroke-linecap:round; stroke-linejoin:round; }}
      .todo .tt {{ font-size:38px; font-weight:600; }}
      .todo.open .box {{ border-color:var(--coral); }}
      .todo.open .tt {{ color:var(--peach); font-weight:800; }}
      #loop {{ position:absolute; left:560px; top:256px; width:64px; height:64px; }}
      #tag7 {{ left:30px; top:338px; }}
      /* s8 */
      #ring {{ position:absolute; left:255px; top:0; width:150px; height:150px; }}
      #mini {{ position:absolute; left:110px; top:-6px; width:440px; height:170px; }}
      #inbox {{ left:0; top:190px; width:660px; height:150px; padding:22px 30px; }}
      #typed {{ font-family:var(--mono); font-weight:800; font-size:72px; color:var(--peach); margin-top:6px; letter-spacing:0.06em; }}
      #caret {{ display:inline-block; width:8px; height:62px; background:var(--peach); vertical-align:-6px; margin-left:6px; }}
      #follow {{ position:absolute; left:400px; top:240px; padding:16px 26px; border-radius:40px; background:var(--coral); color:#0b0f18; font-weight:800; font-size:32px; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      <div id="dots"></div>
      <div id="glow"></div>
      <img id="brandlogo" src="assets/logo.svg" alt="The Mind Blueprint logo"/>
      <div id="brandname">THE MIND BLUEPRINT</div>
{counters}

      <div id="s1" {clip(1)}>
        {header(1, "Mistake replay", "Seconds? Or days?")}
        <div class="canvas">
          <div id="vsA" class="card vs"><div class="lbl">Them</div><div id="nA" class="vnum">1×</div><div class="vsub">replays</div><div class="track"><div id="fA" class="fill"></div></div><div id="tagA" class="tag cyan">MOVED ON</div></div>
          <div id="vsB" class="card vs"><div class="lbl" style="color:var(--peach)">You</div><div id="nB" class="vnum">1×</div><div class="vsub">replays</div><div class="track"><div id="fB" class="fill"></div></div><div id="tagB" class="tag red">STILL REPLAYING</div></div>
        </div>
      </div>

      <div id="s2" {clip(2)}>
        {header(2, "The blueprint", "5 hidden shortcuts")}
        <div class="canvas">
          <svg id="hubsvg" viewBox="0 0 660 420">{hub_lines}</svg>
          <img id="hubcore" src="assets/logo.svg" alt=""/>
          {hub_chips}
        </div>
      </div>

      <div id="s3" {clip(3)}>
        {header(3, "01 / Social perception", "Spotlight effect")}
        <div class="canvas">
          <div id="c3" class="card">
            <svg id="crowd" viewBox="0 0 660 90">{crowd}</svg>
            <div id="br1" class="brow"><div class="lbl">You guessed noticed <b>~50%</b></div><div class="bar"><div id="bf1" class="bfill"></div></div></div>
            <div id="br2" class="brow"><div class="lbl">Actually noticed <b>~25%</b></div><div class="bar"><div id="bf2" class="bfill"></div></div></div>
            <div id="tag3" class="tag coral">2× OVERESTIMATED</div>
          </div>
        </div>
      </div>

      <div id="s4" {clip(4)}>
        {header(4, "02 / Threat detection", "Negativity bias")}
        <div class="canvas">
          <div class="card" style="left:0;top:0;width:660px;height:420px"></div>
          <svg id="scale" data-layout-allow-overflow viewBox="0 0 600 330" font-family="JetBrains Mono" font-weight="700">
            <path d="M300 90 V300 M230 300 H370" stroke="#7A8B9E" stroke-width="8" stroke-linecap="round"/>
            <polygon points="300,70 286,96 314,96" fill="#7A8B9E"/>
            <g id="beamg">
              <path d="M80 90 H520" stroke="#FFFFFF" stroke-width="8" stroke-linecap="round"/>
              <g id="panL"><path d="M80 90 L40 190 H120 Z" fill="rgba(248,113,113,0.14)" stroke="#F87171" stroke-width="4"/><rect id="ins" x="30" y="196" width="100" height="80" rx="14" fill="rgba(248,113,113,0.30)" stroke="#F87171" stroke-width="4"/></g>
              <g id="panR"><path d="M520 90 L480 190 H560 Z" fill="rgba(45,212,191,0.12)" stroke="#2DD4BF" stroke-width="4"/>
                <g id="cps" fill="rgba(45,212,191,0.2)" stroke="#2DD4BF" stroke-width="3"><rect class="cp" x="468" y="198" width="104" height="26" rx="8"/><rect class="cp" x="468" y="228" width="104" height="26" rx="8"/><rect class="cp" x="468" y="258" width="104" height="26" rx="8"/><rect class="cp" x="468" y="288" width="104" height="26" rx="8"/></g></g>
            </g>
          </svg>
          <div class="lbl" style="position:absolute;left:30px;top:24px;color:var(--red)">1 insult</div><div class="lbl" style="position:absolute;left:330px;top:24px;width:300px;text-align:right;color:var(--cyan)">4 compliments</div><div id="tag4" class="tag red">THREAT FLAGGED</div>
        </div>
      </div>

      <div id="s5" {clip(5)}>
        {header(5, "03 / Memory", "Doorway effect")}
        <div class="canvas">
          <div id="roomA" class="card room"><div class="lbl">Room A</div><div class="rn">Kitchen</div><div id="goalA" class="goal">GOAL: KEYS</div></div>
          <svg id="door" viewBox="0 0 104 180" fill="none" stroke="#E07A5F" stroke-width="6" stroke-linejoin="round"><rect x="6" y="6" width="92" height="168" rx="6"/><path id="leaf" d="M6 6 L70 22 V174 L6 174 Z" fill="rgba(224,122,95,0.15)"/><circle cx="56" cy="100" r="5" fill="#E07A5F"/></svg>
          <div id="roomB" class="card room"><div class="lbl">Room B</div><div class="rn">Hallway</div><div id="goalB" class="goal">GOAL: ???</div></div>
          <div id="you"></div>
          <div id="tag5" class="tag coral">CONTEXT RESET</div>
        </div>
      </div>

      <div id="s6" {clip(6)}>
        {header(6, "04 / Attention", "Frequency illusion")}
        <div class="canvas">
          <div id="c6" class="card">
            <div id="seen" class="lbl">Scanning</div><div id="seenN">SEEN: 0</div>
            {grid}
            <div id="beam"></div>
          </div>
        </div>
      </div>

      <div id="s7" {clip(7)}>
        {header(7, "05 / Memory loops", "Open loops")}
        <div class="canvas">
          <div id="c7" class="card">{todo}
            <svg id="loop" viewBox="0 0 64 64" fill="none" stroke="#E07A5F" stroke-width="6" stroke-linecap="round"><path d="M52 32 A20 20 0 1 1 44 16"/><path d="M44 6 V18 H56"/></svg>
            <div id="tag7" class="tag coral">OPEN LOOP</div>
          </div>
        </div>
      </div>

      <div id="s8" {clip(8)}>
        {header(8, "Part two", "Want part two?")}
        <div class="canvas">
          <svg id="mini" viewBox="0 0 440 170" fill="none" stroke="#E07A5F" stroke-width="3" stroke-dasharray="5 7"><path d="M220 85 L40 30 M220 85 L400 30 M220 85 L60 150 M220 85 L380 150 M220 85 L220 8"/></svg>
          <img id="ring" src="assets/logo.svg" alt=""/>
          <div id="inbox" class="card"><div class="lbl">Comment</div><div id="typed"><span id="tch">MIND</span><span id="caret"></span></div></div>
          <div id="follow">FOLLOW ✓</div>
        </div>
      </div>

      <div id="pill"></div>
      <div id="captions">
{chr(10).join(caps)}
      </div>
      <div id="prog">{progress}</div>
    </div>
{chr(10).join(audio)}
    <audio id="music" class="clip" src="assets/music_bed.wav" data-start="0" data-duration="{TOTAL}" data-track-index="5" data-volume="0.22" data-fade-in="0.5" data-fade-out="1.5"></audio>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      const IN = (sel, at, d = 0.4) => tl.fromTo(sel, {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: d, ease: "power3.out" }}, at);
      const POP = (sel, at) => tl.fromTo(sel, {{ opacity: 0, scale: 0.7 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2.4)" }}, at);
      // progress bar + glow
      {"".join(f'tl.to("#segf{k}", {{ scaleX: 1, duration: {S[k][1]}, ease: "none" }}, {S[k][0]});' for k in range(1, 9))}
      tl.fromTo("#glow", {{ opacity: 0.6, scale: 0.95 }}, {{ opacity: 1, scale: 1.05, duration: 2, yoyo: true, repeat: {int(TOTAL / 2)}, ease: "sine.inOut" }}, 0);
      // headers slide up on every scene after the hook (hook title is on screen at frame 0)
      {"".join(f'IN("#k{k}", {st[k]}, 0.3); IN("#t{k}", {st[k] + 0.08}, 0.4);' for k in range(2, 9))}
      {"".join(f'IN("#cnt{k}", {st[k]}, 0.3);' for k in range(3, 8))}
      // s1 hook: counters race
      const a = {{ v: 1 }}, b = {{ v: 1 }};
      tl.fromTo("#t1", {{ scale: 1.04, transformOrigin: "left center" }}, {{ scale: 1, duration: 1.2, ease: "power2.out" }}, 0);
      tl.fromTo("#fA", {{ scaleX: 0 }}, {{ scaleX: 0.12, duration: 0.6, ease: "power2.out" }}, 0.3);
      POP("#tagA", 1.2);
      tl.fromTo(b, {{ v: 1 }}, {{ v: 47, duration: 3.2, ease: "power1.in", onUpdate: () => {{ document.getElementById("nB").textContent = Math.round(b.v) + "×"; }} }}, 0.3);
      tl.fromTo("#fB", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 3.2, ease: "power1.in" }}, 0.3);
      tl.to("#fB", {{ backgroundColor: "#F87171", duration: 0.2 }}, 3.0);
      tl.to("#vsB", {{ borderColor: "#F87171", duration: 0.2 }}, 3.0);
      POP("#tagB", 3.1);
      tl.to("#vsB", {{ x: 10, duration: 0.05, yoyo: true, repeat: 7, ease: "none" }}, 3.2);
      // s2 hub
      tl.fromTo(".hl", {{ strokeDashoffset: 300, opacity: 0 }}, {{ strokeDashoffset: 0, opacity: 1, duration: 0.6, stagger: 0.12, ease: "power2.out" }}, {st[2] + 0.4});
      POP("#hubcore", {st[2] + 0.2});
      tl.fromTo(".hnode", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.35, stagger: 0.14, ease: "back.out(2.4)" }}, {st[2] + 0.7});
      tl.to("#hubcore", {{ scale: 1.08, duration: 0.6, yoyo: true, repeat: 5, ease: "sine.inOut" }}, {st[2] + 0.6});
      // s3 spotlight
      IN("#c3", {st[3] + 0.2});
      tl.fromTo("#bf1", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.9, ease: "power2.out" }}, {wt("l3", "guessed")});
      tl.fromTo("#bf2", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.9, ease: "power2.out" }}, {wt("l3", "really")});
      tl.to(".pp.hit", {{ stroke: "#2DD4BF", duration: 0.25 }}, {wt("l3", "really")});
      POP("#tag3", {wt("l3", "really") + 0.6});
      // s4 negativity
      tl.fromTo("#ins", {{ opacity: 0, y: -80 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "bounce.out" }}, {wt("l4", "insult")});
      tl.fromTo(".cp", {{ opacity: 0, y: -80 }}, {{ opacity: 1, y: 0, duration: 0.35, stagger: 0.12, ease: "bounce.out" }}, {wt("l4", "several")});
      tl.fromTo("#beamg", {{ rotation: 0, svgOrigin: "300 90" }}, {{ rotation: -9, svgOrigin: "300 90", duration: 0.8, ease: "elastic.out(1, 0.5)" }}, {wt("l4", "outweigh")});
      tl.fromTo("#panL", {{ rotation: 0, svgOrigin: "80 90" }}, {{ rotation: 9, svgOrigin: "80 90", duration: 0.8, ease: "elastic.out(1, 0.5)" }}, {wt("l4", "outweigh")});
      tl.fromTo("#panR", {{ rotation: 0, svgOrigin: "520 90" }}, {{ rotation: 9, svgOrigin: "520 90", duration: 0.8, ease: "elastic.out(1, 0.5)" }}, {wt("l4", "outweigh")});
      POP("#tag4", {wt("l4", "threats")});
      // s5 doorway
      IN("#roomA", {st[5] + 0.2}); IN("#door", {st[5] + 0.35}); IN("#roomB", {st[5] + 0.5});
      tl.fromTo("#you", {{ x: 0, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.2 }}, {wt("l5", "Walking")});
      tl.to("#you", {{ x: 410, duration: 1.4, ease: "power2.inOut" }}, {wt("l5", "Walking") + 0.2});
      tl.fromTo("#leaf", {{ scaleX: 1, transformOrigin: "0% 50%" }}, {{ scaleX: 0.3, duration: 0.4 }}, {wt("l5", "Walking") + 0.6});
      tl.fromTo("#goalB", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {wt("l5", "forget")});
      tl.to("#goalB", {{ x: 8, duration: 0.05, yoyo: true, repeat: 5 }}, {wt("l5", "forget") + 0.3});
      POP("#tag5", {wt("l5", "files")});
      // s6 frequency
      IN("#c6", {st[6] + 0.2});
      tl.fromTo("#beam", {{ y: 0, opacity: 0 }}, {{ y: 340, opacity: 1, duration: 2.6, ease: "none" }}, {wt("l6", "suddenly")});
      {"".join(f'tl.to("#wc{i}", {{ borderColor: "#E07A5F", color: "#F4A582", backgroundColor: "rgba(224,122,95,0.16)", duration: 0.2 }}, {{T}});'.replace("{T}", str(round(0, 2))) if False else "" for i in [])}
      const seen = {{ v: 0 }};
      tl.fromTo(seen, {{ v: 0 }}, {{ v: 4, duration: 2.6, ease: "none", onUpdate: () => {{ document.getElementById("seenN").textContent = "SEEN: " + Math.floor(seen.v); }} }}, {wt("l6", "suddenly")});
      tl.to("#seen", {{ opacity: 0.4, duration: 0.3, yoyo: true, repeat: 5 }}, {wt("l6", "suddenly")});
      tl.set("#seen", {{ textContent: "Always there" }}, {wt("l6", "always")});
      tl.to("#seen", {{ color: "#2DD4BF", duration: 0.2 }}, {wt("l6", "always")});
      // s7 open loops
      IN("#c7", {st[7] + 0.2});
      tl.fromTo(".todo .box svg", {{ scale: 0 }}, {{ scale: 1, duration: 0.25, stagger: 0.25, ease: "back.out(3)" }}, {wt("l7", "Unfinished")});
      tl.to(["#td0", "#td1", "#td2"], {{ opacity: 0.45, duration: 0.3, stagger: 0.25 }}, {wt("l7", "Unfinished") + 0.3});
      tl.fromTo("#td3 .box", {{ scale: 1 }}, {{ scale: 1.2, duration: 0.4, yoyo: true, repeat: 7, ease: "sine.inOut" }}, {wt("l7", "stay")});
      tl.fromTo("#loop", {{ rotation: 0, opacity: 0 }}, {{ rotation: 720, opacity: 1, duration: 4, ease: "none" }}, {wt("l7", "stay")});
      POP("#tag7", {wt("l7", "open", 1)});
      // s8 CTA
      tl.fromTo("#mini path", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, {st[8] + 0.2});
      POP("#ring", {st[8] + 0.1});
      tl.to("#ring", {{ scale: 1.08, duration: 0.6, yoyo: true, repeat: 7, ease: "sine.inOut" }}, {st[8] + 0.5});
      IN("#inbox", {st[8] + 0.3});
      tl.set("#tch", {{ textContent: "" }}, 0);
      {"".join(f'tl.set("#tch", {{ textContent: "{"MIND"[:n]}" }}, {round(wt("l8", "Comment") + 0.15 * n, 2)});' for n in range(1, 5))}
      tl.fromTo("#caret", {{ opacity: 1 }}, {{ opacity: 0, duration: 0.4, yoyo: true, repeat: 9, ease: "steps(1)" }}, {st[8]});
      POP("#follow", {wt("l8", "follow")});
      // caption word highlights
      {chr(10).join("      " + c for c in capjs)}
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
"""
# frequency-chip highlights at beam crossing
bp = [i for i, w in enumerate(words) if w == "BLUEPRINT"]
t0 = wt("l6", "suddenly")
hl = "".join(f'tl.to("#wc{i}", {{ borderColor: "#E07A5F", color: "#F4A582", backgroundColor: "rgba(224,122,95,0.16)", duration: 0.2 }}, {round(t0 + 2.6 * ((70 + (i // 3) * 80 + 31 - 60) / 340), 2)});' for i in bp)
html = html.replace("const seen =", hl + "\n      const seen =")
open("index.html", "w").write(html)
# sfx on reveals
print("TOTAL", TOTAL, {k: v for k, v in S.items()})
