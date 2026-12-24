"""Generates index.html for The Mind Blueprint 3am hook reel from audio_meta.json timings."""
import json, sys, re
proj = sys.argv[1]
meta = json.load(open(f"{proj}/audio_meta.json"))
req = json.load(open(f"{proj}/audio_request.json"))
text = {l["id"]: l["text"] for l in req["lines"]}
GAP = 0.3
lines, t = [], GAP
for v in meta["voices"]:
    lines.append(dict(id=v["id"], start=round(t, 2), dur=round(v["duration_s"], 2), path=v["path"], text=text[v["id"]]))
    t += v["duration_s"] + GAP
TOTAL = round(t + 0.6, 2)
L = {l["id"]: l for l in lines}

# Scene windows: each scene spans its line(s) until the next scene starts.
scene_lines = [("s1", ["l1"]), ("s2", ["l2"]), ("s3", ["l3"]), ("s4", ["l4"]), ("s5", ["l5"]), ("s6", ["l6"]), ("s7", ["l7"])]
scenes = {}
for i, (sid, ids) in enumerate(scene_lines):
    start = 0 if i == 0 else L[ids[0]]["start"] - 0.15
    end = TOTAL if i == len(scene_lines) - 1 else L[scene_lines[i + 1][1][0]]["start"] - 0.15
    scenes[sid] = (round(start, 2), round(end - start, 2))

# Captions: split each line into chunks of <=4 words, timed by character share.
caps = []
for l in lines:
    words = l["text"].split()
    chunks, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) == 4 or re.search(r"[.,?!]$", w):
            chunks.append(" ".join(cur)); cur = []
    if cur: chunks.append(" ".join(cur))
    total_chars = sum(len(c) for c in chunks)
    s = l["start"]
    for c in chunks:
        d = l["dur"] * len(c) / total_chars
        caps.append((round(s, 2), round(d, 2), c)); s += d

def sc(sid):  # scene clip attrs
    s, d = scenes[sid]
    return f'class="clip scene" data-start="{s}" data-duration="{d}" data-track-index="1"'

cap_html = "\n".join(
    f'      <div id="cap{i}" class="clip cap" data-start="{s}" data-duration="{d}" data-track-index="3">{c}</div>'
    for i, (s, d, c) in enumerate(caps))
audio_html = "\n".join(
    f'    <audio id="vo_{l["id"]}" class="clip" src="{l["path"]}" data-start="{l["start"]}" data-duration="{l["dur"]}" data-track-index="4"></audio>'
    for l in lines)

st = {k: v[0] for k, v in scenes.items()}
html = f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      :root {{
        --ground: #071226;
        --grid: rgba(90, 209, 255, 0.10);
        --line: #5ad1ff;
        --ink: #f4f8ff;
        --dim: #8aa3c7;
        --hot: #ff5c7a;
        --calm: #7dffb2;
        --font-display: "Montserrat", sans-serif;
        --font-mono: "Space Mono", monospace;
      }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: var(--ground); }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; font-family: var(--font-display); color: var(--ink);
        background-color: var(--ground);
        background-image: linear-gradient(var(--grid) 2px, transparent 2px), linear-gradient(90deg, var(--grid) 2px, transparent 2px),
          linear-gradient(rgba(90,209,255,0.04) 1px, transparent 1px), linear-gradient(90deg, rgba(90,209,255,0.04) 1px, transparent 1px);
        background-size: 120px 120px, 120px 120px, 24px 24px, 24px 24px; }}
      #vignette {{ position: absolute; inset: 0; background: radial-gradient(ellipse at 47% 40%, transparent 35%, rgba(3,8,18,0.85) 100%); }}
      .scene {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }}
      .center {{ position: absolute; left: 120px; width: 660px; text-align: center; }}
      .kicker {{ font-family: var(--font-mono); font-size: 34px; letter-spacing: 0.12em; color: var(--line); text-transform: uppercase; }}
      .big {{ font-weight: 900; font-size: 92px; line-height: 1.0; letter-spacing: -0.02em; }}
      .mid {{ font-weight: 800; font-size: 74px; line-height: 1.08; }}
      .cap {{ position: absolute; left: 120px; width: 660px; top: 1130px; text-align: center; font-weight: 800; font-size: 50px; line-height: 1.15;
        color: #fff; text-shadow: 0 4px 18px rgba(0,0,0,0.9); }}
      /* s1 clock */
      #clock {{ top: 575px; font-family: var(--font-mono); font-weight: 700; font-size: 120px; color: var(--line); text-shadow: 0 0 40px rgba(90,209,255,0.55); }}
      #hookq {{ top: 730px; font-size: 80px; }}
      #bedroom {{ position: absolute; left: 120px; top: 290px; width: 660px; height: 280px; }}
      #shield {{ position: absolute; left: 330px; top: 300px; width: 240px; height: 280px; }}
      #sky {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }}
      #waves {{ position: absolute; left: 140px; top: 990px; width: 620px; height: 90px; }}
      #wm {{ position: absolute; left: 790px; top: 300px; width: 84px; height: 84px; }}
      #logoBig {{ position: absolute; left: 330px; top: 330px; width: 340px; height: 340px; }}
      #moon {{ position: absolute; left: 600px; top: 300px; width: 120px; height: 120px; border-radius: 50%; box-shadow: -26px 10px 0 0 #dfe9ff; }}
      /* s2 memory card */
      #brain2 {{ position: absolute; left: 200px; top: 330px; width: 500px; }}
      #memcard {{ top: 720px; left: 140px; width: 630px; padding: 34px 30px; border: 4px solid var(--hot); border-radius: 26px; background: rgba(255,92,122,0.12); }}
      #memcard .kicker {{ color: var(--hot); }}
      #cringe {{ font-size: 60px; font-weight: 800; margin-top: 12px; }}
      /* s3 */
      #s3a {{ top: 610px; }}
      #torture {{ position: relative; display: inline-block; color: var(--hot); }}
      #strike {{ position: absolute; left: -10px; right: -10px; top: 52%; height: 12px; background: var(--ink); transform-origin: left center; }}
      #s3b {{ top: 905px; color: var(--calm); }}
      /* s4 diagram */
      .node {{ position: absolute; left: 150px; width: 620px; padding: 26px; border: 3px solid var(--line); border-radius: 20px; text-align: center; background: rgba(7,18,38,0.85); }}
      .node .t {{ font-weight: 800; font-size: 58px; }}
      #n1 {{ top: 330px; }} #n2 {{ top: 690px; border-color: var(--hot); }}
      #arrow {{ position: absolute; left: 454px; top: 500px; width: 12px; height: 170px; background: var(--line); transform-origin: top center; }}
      #arrowhead {{ position: absolute; left: 436px; top: 650px; width: 0; height: 0; border-left: 24px solid transparent; border-right: 24px solid transparent; border-top: 34px solid var(--line); }}
      #memrow {{ position: absolute; left: 150px; top: 900px; width: 620px; display: flex; justify-content: space-between; }}
      .mem {{ width: 196px; height: 110px; border-radius: 16px; border: 3px solid var(--dim); opacity: 0.35; font-family: var(--font-mono); font-size: 30px; text-align: center; color: var(--dim); display: flex; align-items: center; justify-content: center; }}
      #memStrong {{ border-color: var(--hot); color: var(--hot); opacity: 1; }}
      /* s5 */
      #s5t {{ top: 330px; }}
      .float {{ position: absolute; width: 230px; height: 120px; border-radius: 18px; border: 3px solid var(--hot); background: rgba(255,92,122,0.10); font-family: var(--font-mono); font-size: 32px; color: var(--hot); display: flex; align-items: center; justify-content: center; }}
      #f1 {{ left: 150px; top: 900px; }} #f2 {{ left: 330px; top: 990px; }} #f3 {{ left: 520px; top: 760px; }}
      /* s6 */
      #s6k {{ top: 320px; }}
      #nameit {{ top: 380px; color: var(--calm); font-size: 124px; }}
      #bubble {{ top: 600px; left: 140px; width: 630px; padding: 30px; border-radius: 28px; border: 4px solid var(--calm); font-size: 50px; font-weight: 700; font-style: italic; line-height: 1.2; }}
      #meterbox {{ position: absolute; left: 160px; top: 880px; width: 600px; }}
      #meterlbl {{ font-family: var(--font-mono); font-size: 28px; color: var(--dim); margin-bottom: 14px; text-align: left; }}
      #meter {{ width: 600px; height: 46px; border-radius: 23px; border: 3px solid var(--dim); overflow: hidden; }}
      #meterfill {{ width: 100%; height: 100%; background: linear-gradient(90deg, var(--calm), var(--hot)); transform-origin: left center; }}
      /* s7 */
      #logoGrid {{ position: absolute; left: 286px; top: 360px; width: 328px; height: 328px; border: 6px solid var(--line); border-radius: 40px; }}
      #logoM {{ position: absolute; left: 286px; top: 430px; width: 328px; text-align: center; font-weight: 900; font-size: 160px; color: var(--line); line-height: 1; }}
      #brand {{ top: 730px; font-size: 76px; }}
      #tag {{ top: 920px; font-size: 28px; }}
      #follow {{ position: absolute; left: 250px; top: 1010px; width: 400px; padding: 22px; border-radius: 60px; background: var(--line); color: var(--ground); font-weight: 900; font-size: 44px; text-align: center; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      <div id="vignette"></div>

      <div id="s1" {sc('s1')} data-track-kind="graphics">
        <svg id="bedroom" viewBox="0 0 660 280" fill="none" stroke="#5ad1ff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">
          <rect x="400" y="10" width="200" height="160" rx="10"/><path d="M500 10 V170 M400 90 H600"/>
          <circle id="winmoon" cx="560" cy="50" r="22" fill="#dfe9ff" stroke="none"/><circle cx="550" cy="44" r="20" fill="#071226" stroke="none"/>
          <g id="ws1" class="twk" transform="translate(430 40) scale(0.8)"><path d="M0 -9 L2.6 -2.6 L9 0 L2.6 2.6 L0 9 L-2.6 2.6 L-9 0 L-2.6 -2.6 Z" fill="#dfe9ff"/></g><g id="ws2" class="twk" transform="translate(470 130) scale(0.6)"><path d="M0 -9 L2.6 -2.6 L9 0 L2.6 2.6 L0 9 L-2.6 2.6 L-9 0 L-2.6 -2.6 Z" fill="#dfe9ff"/></g><g id="ws3" class="twk" transform="translate(570 130) scale(0.7)"><path d="M0 -9 L2.6 -2.6 L9 0 L2.6 2.6 L0 9 L-2.6 2.6 L-9 0 L-2.6 -2.6 Z" fill="#dfe9ff"/></g>
          <path d="M40 250 V170 M40 200 H360 V250 M40 230 H360"/>
          <rect x="52" y="166" width="70" height="34" rx="14"/>
          <path d="M120 200 C150 165 200 160 250 172 C300 160 340 170 358 200"/>
          <circle cx="98" cy="150" r="22"/>
          <text id="z1" x="140" y="140" fill="#8aa3c7" stroke="none" font-family="Space Mono" font-size="34">z</text>
          <text id="z2" x="172" y="114" fill="#8aa3c7" stroke="none" font-family="Space Mono" font-size="44">z</text>
          <text id="z3" x="208" y="86" fill="#8aa3c7" stroke="none" font-family="Space Mono" font-size="54">z</text>
        </svg>
        <div id="clock" class="center">3:00</div>
        <div id="hookq" class="center big">Why does your brain replay <span style="color:var(--hot)">that</span> moment?</div>
      </div>

      <div id="s2" {sc('s2')} data-track-kind="graphics">
        <svg id="brain2" viewBox="0 0 200 160" fill="none" stroke="#5ad1ff" stroke-width="4" stroke-linecap="round">
          <path id="brainpath" d="M100 20 C70 5 35 20 35 50 C15 58 12 92 32 104 C30 130 60 145 82 134 C92 148 112 148 118 134 C140 146 170 130 166 104 C188 92 184 58 164 50 C164 20 130 5 100 20 Z M100 20 L100 140 M60 55 C75 60 80 75 70 88 M140 55 C125 60 120 75 130 88"/>
          <circle id="hotspot" cx="128" cy="96" r="12" fill="#ff5c7a" stroke="none"/>
        </svg>
        <div id="memcard" class="center"><div class="kicker">Memory replay · 2017</div><div id="cringe">Waiter: "Enjoy your meal."<br/>You: "You too!"</div></div>
      </div>

      <div id="s3" {sc('s3')} data-track-kind="graphics">
        <svg id="shield" viewBox="0 0 240 280" fill="none" stroke-linecap="round" stroke-linejoin="round">
          <path d="M120 12 L218 50 V130 C218 196 172 244 120 268 C68 244 22 196 22 130 V50 Z" stroke="#7dffb2" stroke-width="8" fill="rgba(125,255,178,0.08)"/>
          <g stroke="#5ad1ff" stroke-width="6"><path d="M120 92 C104 82 82 90 81 108 C69 112 67 132 77 140 C76 157 93 166 108 160 C112 169 128 169 132 160 C147 166 164 157 163 140 C173 132 171 112 159 108 C158 90 136 82 120 92 Z M120 92 V166"/></g>
        </svg>
        <div id="s3a" class="center big">It's not trying to <span id="torture">torture<span id="strike"></span></span> you.</div>
        <div id="s3b" class="center mid">It's trying to protect you.</div>
      </div>

      <div id="s4" {sc('s4')} data-track-kind="graphics">
        <div id="n1" class="node"><div class="kicker">Embarrassment</div><div class="t">= social threat</div></div>
        <div id="arrow"></div><div id="arrowhead"></div>
        <div id="n2" class="node"><div class="kicker" style="color:var(--hot)">Emotional memory</div><div class="t">stored stronger</div></div>
        <div id="memrow"><div class="mem">lunch</div><div id="memStrong" class="mem">THAT moment</div><div class="mem">commute</div></div>
      </div>

      <div id="s5" {sc('s5')} data-track-kind="graphics">
        <svg id="sky" viewBox="0 0 1080 1920"><g id="st1" class="twk2" transform="translate(160 330) scale(1.4)"><path d="M0 -9 L2.6 -2.6 L9 0 L2.6 2.6 L0 9 L-2.6 2.6 L-9 0 L-2.6 -2.6 Z" fill="#dfe9ff"/></g><g id="st2" class="twk2" transform="translate(760 360) scale(1.1)"><path d="M0 -9 L2.6 -2.6 L9 0 L2.6 2.6 L0 9 L-2.6 2.6 L-9 0 L-2.6 -2.6 Z" fill="#dfe9ff"/></g><g id="st3" class="twk2" transform="translate(260 560) scale(0.9)"><path d="M0 -9 L2.6 -2.6 L9 0 L2.6 2.6 L0 9 L-2.6 2.6 L-9 0 L-2.6 -2.6 Z" fill="#dfe9ff"/></g><g id="st4" class="twk2" transform="translate(700 620) scale(1.5)"><path d="M0 -9 L2.6 -2.6 L9 0 L2.6 2.6 L0 9 L-2.6 2.6 L-9 0 L-2.6 -2.6 Z" fill="#dfe9ff"/></g><g id="st5" class="twk2" transform="translate(180 800) scale(1.0)"><path d="M0 -9 L2.6 -2.6 L9 0 L2.6 2.6 L0 9 L-2.6 2.6 L-9 0 L-2.6 -2.6 Z" fill="#dfe9ff"/></g><g id="st6" class="twk2" transform="translate(760 860) scale(0.8)"><path d="M0 -9 L2.6 -2.6 L9 0 L2.6 2.6 L0 9 L-2.6 2.6 L-9 0 L-2.6 -2.6 Z" fill="#dfe9ff"/></g><g id="st7" class="twk2" transform="translate(470 700) scale(0.7)"><path d="M0 -9 L2.6 -2.6 L9 0 L2.6 2.6 L0 9 L-2.6 2.6 L-9 0 L-2.6 -2.6 Z" fill="#dfe9ff"/></g><g id="st8" class="twk2" transform="translate(330 450) scale(0.6)"><path d="M0 -9 L2.6 -2.6 L9 0 L2.6 2.6 L0 9 L-2.6 2.6 L-9 0 L-2.6 -2.6 Z" fill="#dfe9ff"/></g></svg>
        <div id="s5t" class="center mid">Quiet night.<br/>Nothing else to focus on.</div>
        <div id="f1" class="float">2017</div><div id="f2" class="float">"you too!"</div><div id="f3" class="float">that email</div>
      </div>

      <div id="s6" {sc('s6')} data-track-kind="graphics">
        <div id="s6k" class="center kicker">Try this next time</div>
        <div id="nameit" class="center big">Name it.</div>
        <div id="bubble" class="center">"That's just my brain flagging a threat."</div>
        <svg id="waves" data-layout-allow-overflow viewBox="0 0 620 90" fill="none" stroke="#7dffb2" stroke-width="5" stroke-linecap="round"><path id="wave1" d="M-200 30 Q-155 5 -110 30 T-20 30 T70 30 T160 30 T250 30 T340 30 T430 30 T520 30 T610 30 T700 30 T790 30"/><path id="wave2" d="M-200 65 Q-155 40 -110 65 T-20 65 T70 65 T160 65 T250 65 T340 65 T430 65 T520 65 T610 65 T700 65 T790 65" stroke-opacity="0.5"/></svg>
        <div id="meterbox"><div id="meterlbl">STING</div><div id="meter"><div id="meterfill"></div></div></div>
      </div>

      <div id="s7" {sc('s7')} data-track-kind="graphics">
        <img id="logoBig" src="assets/logo.svg" alt="The Mind Blueprint logo"/>
        <div id="brand" class="center big">The Mind Blueprint</div>
        <div id="tag" class="center kicker">Bit by bit</div>
        <div id="follow">Follow</div>
      </div>

      <img id="wm" class="clip" src="assets/logo.svg" alt="" data-start="0" data-duration="{st['s7']}" data-track-index="2"/>

      <div id="captions" data-track-kind="captions">
{cap_html}
      </div>
    </div>
{audio_html}
    <audio id="music" class="clip" src="assets/music_dreamy_pad.wav" data-start="0" data-duration="{TOTAL}" data-track-index="5" data-volume="0.32" data-fade-in="1" data-fade-out="2"></audio>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      // s1: hook already on screen at frame 0; clock ticks, gentle push
      tl.fromTo("#clock", {{ scale: 1.08 }}, {{ scale: 1, duration: 2.6, ease: "power2.out" }}, 0);
      tl.fromTo("#hookq", {{ y: 0 }}, {{ y: -16, duration: 2.8, ease: "sine.inOut" }}, 0);
      tl.fromTo(["#z1","#z2","#z3"], {{ opacity: 0, y: 10 }}, {{ opacity: 1, y: -10, duration: 0.8, stagger: 0.35, ease: "sine.out" }}, 0.2);
      tl.fromTo(".twk", {{ opacity: 0.3 }}, {{ opacity: 1, duration: 0.7, stagger: 0.25, yoyo: true, repeat: 3, ease: "sine.inOut" }}, 0);
      tl.fromTo("#bedroom", {{ y: 0 }}, {{ y: -8, duration: 2.8, ease: "sine.inOut" }}, 0);
      tl.fromTo("#shield", {{ opacity: 0, scale: 0.6, transformOrigin: "50% 50%" }}, {{ opacity: 1, scale: 1, duration: 0.5, ease: "back.out(2)" }}, {st['s3'] + 0.45});
      tl.fromTo(".twk2", {{ opacity: 0.15 }}, {{ opacity: 1, duration: 0.9, stagger: 0.3, yoyo: true, repeat: 3, ease: "sine.inOut" }}, {st['s5']});
      tl.fromTo(["#wave1","#wave2"], {{ x: 0 }}, {{ x: 180, duration: 8, ease: "none" }}, {st['s6']});
      tl.fromTo("#wm", {{ opacity: 0 }}, {{ opacity: 0.9, duration: 0.6 }}, 0.4);
      // s2: brain draws, hotspot pulses, memory card slams in with shake
      tl.fromTo("#brain2", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }}, {st['s2']});
      tl.fromTo("#hotspot", {{ scale: 0.4, transformOrigin: "50% 50%" }}, {{ scale: 1.6, duration: 0.6, ease: "power2.out", yoyo: true, repeat: 3 }}, {st['s2'] + 0.4});
      tl.fromTo("#memcard", {{ opacity: 0, scale: 0.7 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }}, {st['s2'] + 1.1});
      tl.to("#memcard", {{ x: 14, duration: 0.06, yoyo: true, repeat: 7, ease: "none" }}, {st['s2'] + 1.5});
      // s3: strike through "torture", then calm line
      tl.fromTo("#s3a", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }}, {st['s3']});
      tl.fromTo("#strike", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.35, ease: "power2.inOut" }}, {st['s3'] + 0.5});
      tl.fromTo("#s3b", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }}, {st['s3'] + 0.55});
      // s4: diagram builds
      tl.fromTo("#n1", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }}, {st['s4'] + 0.1});
      tl.fromTo("#arrow", {{ scaleY: 0 }}, {{ scaleY: 1, duration: 0.5, ease: "power2.inOut" }}, {st['s4'] + 2.0});
      tl.fromTo("#arrowhead", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, {st['s4'] + 2.4});
      tl.fromTo("#n2", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }}, {st['s4'] + 2.6});
      tl.fromTo("#memrow", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, {st['s4'] + 3.6});
      tl.fromTo("#memStrong", {{ scale: 1 }}, {{ scale: 1.18, duration: 0.5, ease: "back.out(3)" }}, {st['s4'] + 4.4});
      // s5: memories drift up out of the dark
      tl.fromTo("#s5t", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.6 }}, {st['s5']});
      tl.fromTo("#f1", {{ opacity: 0, y: 120 }}, {{ opacity: 1, y: -140, duration: 3.6, ease: "sine.out" }}, {st['s5'] + 0.8});
      tl.fromTo("#f2", {{ opacity: 0, y: 140 }}, {{ opacity: 1, y: -180, duration: 3.4, ease: "sine.out" }}, {st['s5'] + 1.3});
      tl.fromTo("#f3", {{ opacity: 0, y: 120 }}, {{ opacity: 1, y: -120, duration: 3.0, ease: "sine.out" }}, {st['s5'] + 1.8});
      // s6: name it, then the sting meter drains
      tl.fromTo("#nameit", {{ opacity: 0, scale: 1.08 }}, {{ opacity: 1, scale: 1, duration: 0.4, ease: "power3.out" }}, {st['s6'] + 0.1});
      tl.fromTo("#s6k", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {st['s6']});
      tl.fromTo("#bubble", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }}, {st['s6'] + 1.0});
      tl.fromTo("#meterbox", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {st['s6'] + 3.6});
      tl.fromTo("#meterfill", {{ scaleX: 1 }}, {{ scaleX: 0.35, duration: 2.2, ease: "power2.inOut" }}, {st['s6'] + 4.6});
      // s7: brand lockup
      tl.fromTo("#logoBig", {{ opacity: 0, rotation: -12, scale: 0.8 }}, {{ opacity: 1, rotation: 0, scale: 1, duration: 0.5, ease: "back.out(2)" }}, {st['s7']});
      tl.fromTo("#brand", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }}, {st['s7'] + 0.4});
      tl.fromTo("#tag", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, {st['s7'] + 0.9});
      tl.fromTo("#follow", {{ opacity: 0, scale: 0.8 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }}, {st['s7'] + 1.6});
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
"""
open(f"{proj}/index.html", "w").write(html)
print("total", TOTAL, "captions", len(caps), scenes)
