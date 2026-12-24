"""Builds index.html for 'Why you can't put your phone down' in the paper-metaphor style
(reference: Mind Decoded). A new visual metaphor every ~1.5 s, one serif word at a time."""
import json, re

meta = json.load(open("audio_meta.json"))
req = {l["id"]: l["text"] for l in json.load(open("audio_request.json"))["lines"]}
GAP = 0.3
L, t = {}, 0.25
for v in meta["voices"]:
    L[v["id"]] = dict(start=round(t, 3), dur=v["duration_s"], path=v["path"], text=req[v["id"]])
    t += v["duration_s"] + GAP
TOTAL = round(t + 0.5, 2)
ids = [f"l{i}" for i in range(1, 9)]

# word timings by character share (Kokoro gives no word stamps)
W = []
for lid in ids:
    l = L[lid]; words = l["text"].split(); wts = [len(w) + 1 for w in words]; tot = sum(wts); s = l["start"]
    for w in words:
        d = l["dur"] * (len(w) + 1) / tot; W.append((lid, w, round(s, 3), round(d, 3))); s += d

def wt(lid, needle, occ=0):
    return [s for l, w, s, d in W if l == lid and needle.lower() in w.lower()][occ]

# beats: (scene id, start, paper background?)
beats = [
    ("puppet", 0, False), ("badge", wt("l1", "accident") - 0.3, False),
    ("slot", L["l2"]["start"] - 0.1, False),
    ("title", L["l3"]["start"] - 0.1, True),
    ("box", L["l4"]["start"] - 0.1, False), ("radar", wt("l4", "brain"), False), ("dots", wt("l4", "next"), False),
    ("heart", L["l5"]["start"] - 0.1, False), ("chat", wt("l5", "message"), False), ("empty", wt("l5", "nothing"), False),
    ("tug", L["l6"]["start"] - 0.1, False),
    ("lab", L["l7"]["start"] - 0.1, True), ("bars", wt("l7", "pressing"), True),
    ("reach", L["l8"]["start"] - 0.1, False), ("choice", wt("l8", "Am"), False),
    ("puppet2", wt("l8", "lever") + 0.45, False),
]
B = []
for i, (sid, s, paper) in enumerate(beats):
    e = TOTAL if i == len(beats) - 1 else beats[i + 1][1]
    B.append(dict(id=sid, s=round(s, 2), d=round(e - s, 2), paper=paper))
bs = {b["id"]: b["s"] for b in B}
paper_at = lambda x: next((b["paper"] for b in reversed(B) if b["s"] <= x), False)

# one-word captions: every word, held until the next word
RED = {"slot", "machine.", "variable", "rewards.", "unpredictable,", "brain", "nothing", "uncertainty", "pulling.", "longest.", "lever?", "pulling", "checking?"}
STOP = {"the", "a", "it", "on", "as", "is", "of", "to", "that", "what", "you", "i", "am", "so", "or", "isn't", "when", "your", "one", "be", "might", "in", "at", "all.", "same", "for"}
KW = [(i, x) for i, x in enumerate(W) if i == 0 or x[1].lower() not in STOP]
caps = []
for k, (i, (lid, w, s, d)) in enumerate(KW):
    nxt = KW[k + 1][1] if k + 1 < len(KW) else None
    e = nxt[2] if nxt and nxt[0] == lid else L[lid]["start"] + L[lid]["dur"] + 0.15
    st0 = 0 if i == 0 else s
    col = "#D32F2F" if w.lower() in RED else ("#1A1B22" if paper_at(s + 0.01) else "#F4EFE8")
    caps.append((f"cw{i}", round(st0, 3), round(e - st0, 3), w.strip(".,?"), col))

def scene_clip(b):
    return f'id="b_{b["id"]}" class="clip scene{" paper" if b["paper"] else " dark"}" data-start="{b["s"]}" data-duration="{b["d"]}" data-track-index="1"'

INK, RED_, OLIVE, PAPER, BONE = "#1A1B22", "#D32F2F", "#5D6D4E", "#E2DCD5", "#F4EFE8"
pawn = lambda x, y, fill, cls="": f'<g class="{cls}" transform="translate({x} {y})"><circle cx="0" cy="-70" r="26" fill="{fill}"/><path d="M-18 -46 H18 L26 10 H-26 Z" fill="{fill}"/><rect x="-40" y="10" width="80" height="20" rx="8" fill="{fill}"/></g>'
phone = lambda x, y, s=1, extra="": f'<g transform="translate({x} {y}) scale({s})"><rect x="-80" y="-150" width="160" height="300" rx="26" fill="{BONE}"/><rect x="-66" y="-122" width="132" height="236" rx="10" fill="{INK}"/><rect x="-22" y="128" width="44" height="8" rx="4" fill="#B0B0B0"/>{extra}</g>'
hand = '<path d="M-60 -140 h120 v150 a14 14 0 0 1 -14 14 h-6 v40 a12 12 0 0 1 -24 0 v-40 h-8 v50 a12 12 0 0 1 -24 0 v-50 h-8 v44 a12 12 0 0 1 -24 0 v-44 h-4 a14 14 0 0 1 -14 -14 Z" fill="#D32F2F"/>'

def puppet(p):
    return f'''<svg class="art" viewBox="0 0 660 660"><g id="{p}hand" transform="translate(330 120)">{hand}</g>
      <g id="{p}str" stroke="{RED_}" stroke-width="4"><path d="M290 180 L270 420"/><path d="M330 190 L330 400"/><path d="M370 180 L390 420"/></g>
      <g id="{p}ph">{phone(330, 520, 0.85)}</g></svg>'''

reel = lambda x, cls: f'''<g transform="translate({x} 0)"><rect x="-62" y="210" width="124" height="190" rx="12" fill="{BONE}"/>
      <g clip-path="url(#win)" data-layout-allow-overflow><g class="{cls}" data-layout-ignore>{"".join(f'<text x="0" y="{280 + k * 110}" text-anchor="middle" font-size="76">{sym}</text>' for k, sym in enumerate(["♥", "✉", "★", "♥", "✉", "★", "♥"]))}</g></g></g>'''

ART = {
 "puppet": puppet("p1"),
 "badge": f'''<svg class="art" viewBox="0 0 660 660">{phone(330, 340, 1.25)}
      <g id="bdg" transform="translate(420 170)"><circle r="58" fill="{RED_}"/><text id="bdgN" y="20" text-anchor="middle" font-family="Inter" font-weight="900" font-size="56" fill="#fff">1</text></g></svg>''',
 "slot": f'''<svg class="art" viewBox="0 0 660 660"><defs><clipPath id="win"><rect x="-62" y="210" width="124" height="190"/></clipPath></defs>
      <rect x="70" y="120" width="460" height="400" rx="40" fill="{RED_}"/><rect x="100" y="180" width="400" height="250" rx="20" fill="{INK}"/>
      {reel(185, "strip s1")}{reel(300, "strip s2")}{reel(415, "strip s3")}
      <rect x="130" y="530" width="340" height="40" rx="12" fill="#8E1F1F"/>
      <g id="arm"><rect x="548" y="200" width="20" height="200" rx="10" fill="#B0B0B0"/><circle cx="558" cy="190" r="30" fill="{BONE}"/></g></svg>''',
 "title": f'''<svg class="art" viewBox="0 0 660 660"><g id="stamp"><rect x="70" y="200" width="520" height="260" rx="18" fill="none" stroke="{RED_}" stroke-width="10"/>
      <text x="330" y="300" text-anchor="middle" font-family="JetBrains Mono" font-weight="700" font-size="34" letter-spacing="6" fill="{RED_}">PSYCHOLOGY</text>
      <text x="330" y="390" text-anchor="middle" font-family="Playfair Display" font-weight="700" font-size="62" fill="{INK}">Variable rewards</text></g></svg>''',
 "box": f'''<svg class="art" viewBox="0 0 660 660"><rect x="170" y="300" width="320" height="240" rx="10" fill="{RED_}"/><rect x="310" y="300" width="40" height="240" fill="{BONE}"/>
      <g id="lid"><rect x="150" y="240" width="360" height="70" rx="10" fill="#B42525"/><rect x="310" y="240" width="40" height="70" fill="{BONE}"/></g>
      <text id="qm" x="330" y="200" text-anchor="middle" font-family="Playfair Display" font-weight="700" font-size="150" fill="{BONE}">?</text></svg>''',
 "radar": f'''<svg class="art" viewBox="0 0 660 660"><g fill="none" stroke="{RED_}" stroke-width="6"><circle class="ring" cx="330" cy="330" r="120"/><circle class="ring" cx="330" cy="330" r="120"/><circle class="ring" cx="330" cy="330" r="120"/></g>
      <path d="M330 230 C280 215 230 245 232 290 C205 302 203 352 230 368 C228 410 270 432 305 418 C315 440 345 440 355 418 C390 432 432 410 430 368 C457 352 455 302 428 290 C430 245 380 215 330 230 Z M330 230 V420" fill="{OLIVE}" stroke="{BONE}" stroke-width="8"/></svg>''',
 "dots": f'''<svg class="art" viewBox="0 0 660 660"><path id="tline" d="M40 330 H620" stroke="#B0B0B0" stroke-width="6"/>
      {"".join(f'<circle class="dt{" win" if k in (2, 3, 7) else ""}" cx="{70 + k * 65}" cy="330" r="{30 if k in (2, 3, 7) else 18}" fill="{RED_ if k in (2, 3, 7) else "#B0B0B0"}"/>' for k in range(9))}
      <text x="40" y="460" font-family="JetBrains Mono" font-size="30" fill="#B0B0B0">reward?</text></svg>''',
 "heart": f'<svg class="art" viewBox="0 0 660 660"><path id="hrt" d="M330 520 C130 380 160 190 270 190 C310 190 330 220 330 240 C330 220 350 190 390 190 C500 190 530 380 330 520 Z" fill="{RED_}"/></svg>',
 "chat": f'''<svg class="art" viewBox="0 0 660 660"><g id="bub"><path d="M120 190 H540 a30 30 0 0 1 30 30 V420 a30 30 0 0 1 -30 30 H240 L160 520 V450 H120 a30 30 0 0 1 -30 -30 V220 a30 30 0 0 1 30 -30 Z" fill="{BONE}"/>
      <rect x="150" y="260" width="300" height="26" rx="13" fill="#B0B0B0"/><rect x="150" y="330" width="220" height="26" rx="13" fill="#B0B0B0"/></g></svg>''',
 "empty": f'<svg class="art" viewBox="0 0 660 660"><circle id="ec" cx="330" cy="330" r="180" fill="none" stroke="#B0B0B0" stroke-width="10" stroke-dasharray="30 24"/></svg>',
 "tug": f'''<svg class="art" viewBox="0 0 660 660"><rect x="40" y="520" width="580" height="12" rx="6" fill="#3A3C46"/>
      <g id="lv"><rect x="480" y="300" width="22" height="220" rx="11" fill="#B0B0B0"/><circle cx="491" cy="296" r="30" fill="{RED_}"/></g>
      <path id="rope" d="M210 380 Q350 395 488 300" stroke="{BONE}" stroke-width="6" fill="none"/>
      <g id="tp">{pawn(180, 490, OLIVE)}</g></svg>''',
 "lab": f'''<svg class="art" viewBox="0 0 660 660"><rect x="140" y="160" width="380" height="380" rx="16" fill="{BONE}" stroke="{INK}" stroke-width="8"/>
      <rect x="190" y="210" width="120" height="70" rx="8" fill="{INK}"/><text id="cnt" x="250" y="258" text-anchor="middle" font-family="JetBrains Mono" font-weight="700" font-size="40" fill="{RED_}">0</text>
      <g id="lbar"><rect x="340" y="300" width="140" height="22" rx="8" fill="{INK}"/></g><rect x="398" y="322" width="24" height="120" fill="{INK}"/>
      <rect x="200" y="460" width="120" height="50" rx="8" fill="none" stroke="{INK}" stroke-width="6"/><text x="410" y="490" text-anchor="middle" font-family="JetBrains Mono" font-weight="700" font-size="30" fill="{INK}">LEVER</text><text x="260" y="496" text-anchor="middle" font-family="JetBrains Mono" font-weight="700" font-size="28" fill="{INK}">FOOD</text><text x="250" y="200" text-anchor="middle" font-family="JetBrains Mono" font-weight="700" font-size="28" fill="{INK}">PRESSES</text>
      {"".join(f'<circle class="pel" id="pel{k}" cx="{230 + k * 30}" cy="330" r="12" fill="{RED_}"/>' for k in range(3))}</svg>''',
 "bars": f'''<svg class="art" viewBox="0 0 660 660"><path d="M90 560 H570" stroke="{INK}" stroke-width="6"/>
      <rect id="bf" x="140" y="420" width="150" height="140" fill="#9A9488"/><rect id="bv" x="370" y="140" width="150" height="420" fill="{RED_}"/>
      <text x="215" y="610" text-anchor="middle" font-family="JetBrains Mono" font-weight="700" font-size="30" fill="{INK}">PREDICTABLE</text>
      <text x="445" y="610" text-anchor="middle" font-family="JetBrains Mono" font-weight="700" font-size="30" fill="{RED_}">RANDOM</text></svg>''',
 "reach": f'''<svg class="art" viewBox="0 0 660 660"><rect x="40" y="460" width="580" height="16" rx="8" fill="#3A3C46"/>
      <g transform="translate(250 400) rotate(90)"><rect x="-60" y="-110" width="120" height="220" rx="20" fill="{BONE}"/><rect x="-48" y="-90" width="96" height="174" rx="8" fill="{INK}"/></g>
      <g id="rh" transform="translate(560 300) rotate(-90)">{hand}</g></svg>''',
 "choice": f'''<svg class="art" viewBox="0 0 660 660">
      <g id="chA"><rect x="30" y="180" width="280" height="300" rx="24" fill="{BONE}"/><g transform="translate(170 290) scale(0.45)"><rect x="-80" y="-150" width="160" height="300" rx="26" fill="{INK}"/></g>
        <text x="170" y="440" text-anchor="middle" font-family="JetBrains Mono" font-weight="700" font-size="30" fill="{INK}">CHECKING</text></g>
      <g id="chB"><rect x="350" y="180" width="280" height="300" rx="24" fill="{BONE}" stroke="{RED_}" stroke-width="8"/><rect x="480" y="230" width="20" height="130" rx="10" fill="#9A9488"/><circle cx="490" cy="230" r="26" fill="{RED_}"/>
        <text x="490" y="440" text-anchor="middle" font-family="JetBrains Mono" font-weight="700" font-size="30" fill="{INK}">THE LEVER</text></g></svg>''',
 "puppet2": puppet("p2"),
}

def anim():
    a = []; s = bs
    A = a.append
    for p, at in (("p1", 0), ("p2", s["puppet2"])):
        A(f'tl.fromTo("#{p}ph", {{ rotation: -6, svgOrigin: "330 400" }}, {{ rotation: 6, svgOrigin: "330 400", duration: 0.7, yoyo: true, repeat: 5, ease: "sine.inOut" }}, {at});')
        A(f'tl.fromTo("#{p}hand", {{ y: 0 }}, {{ y: 16, duration: 0.7, yoyo: true, repeat: 5, ease: "sine.inOut" }}, {at});')
    A(f'tl.fromTo("#bdg", {{ scale: 0, svgOrigin: "420 170" }}, {{ scale: 1, svgOrigin: "420 170", duration: 0.3, ease: "back.out(3)" }}, {s["badge"]});')
    A(f'const bd = {{ v: 1 }}; tl.fromTo(bd, {{ v: 1 }}, {{ v: 99, duration: 1.2, ease: "power2.in", onUpdate: () => {{ document.getElementById("bdgN").textContent = Math.round(bd.v); }} }}, {s["badge"] + 0.1});')
    for k, st in enumerate(("s1", "s2", "s3")):
        A(f'tl.fromTo(".{st}", {{ y: 0 }}, {{ y: -440, duration: 0.35, repeat: {4 + 2 * k}, ease: "none" }}, {s["slot"]});')
        A(f'tl.to(".{st}", {{ y: -330, duration: 0.4, ease: "back.out(2)" }}, {round(s["slot"] + 0.35 * (5 + 2 * k), 2)});')
    A(f'tl.fromTo("#arm", {{ scaleY: 1, svgOrigin: "558 400" }}, {{ scaleY: -0.2, svgOrigin: "558 400", duration: 0.25, yoyo: true, repeat: 1, ease: "power2.in" }}, {round(wt("l2", "slot") - 0.3, 2)});')
    A(f'tl.fromTo("#stamp", {{ scale: 1.35, rotation: -6, opacity: 0, svgOrigin: "330 330" }}, {{ scale: 1, rotation: -3, opacity: 1, svgOrigin: "330 330", duration: 0.3, ease: "power4.in" }}, {s["title"]});')
    A(f'tl.fromTo("#lid", {{ rotation: -4, svgOrigin: "330 275" }}, {{ rotation: 4, svgOrigin: "330 275", duration: 0.12, yoyo: true, repeat: 9, ease: "sine.inOut" }}, {s["box"]});')
    A(f'tl.fromTo("#qm", {{ y: 0 }}, {{ y: -20, duration: 0.4, yoyo: true, repeat: 3, ease: "sine.inOut" }}, {s["box"]});')
    A(f'tl.fromTo(".ring", {{ scale: 0.8, opacity: 1, svgOrigin: "330 330" }}, {{ scale: 2.4, opacity: 0, svgOrigin: "330 330", duration: 1.1, stagger: 0.35, ease: "power1.out" }}, {s["radar"]});')
    A(f'tl.fromTo("#tline", {{ scaleX: 0, svgOrigin: "40 330" }}, {{ scaleX: 1, svgOrigin: "40 330", duration: 0.4 }}, {s["dots"]});')
    A(f'tl.fromTo(".dt", {{ scale: 0, transformOrigin: "50% 50%" }}, {{ scale: 1, transformOrigin: "50% 50%", duration: 0.2, stagger: 0.16, ease: "back.out(3)" }}, {s["dots"] + 0.2});')
    for sid, sel in (("heart", "#hrt"), ("chat", "#bub"), ("empty", "#ec")):
        A(f'tl.fromTo("{sel}", {{ scale: 0.4, transformOrigin: "50% 50%" }}, {{ scale: 1, transformOrigin: "50% 50%", duration: 0.35, ease: "back.out(2.6)" }}, {s[sid]});')
    A(f'tl.to("#ec", {{ rotation: 60, transformOrigin: "50% 50%", duration: 1.2, ease: "none" }}, {s["empty"] + 0.35});')
    A(f'tl.fromTo("#tp", {{ rotation: 0, svgOrigin: "180 520" }}, {{ rotation: -10, svgOrigin: "180 520", duration: 0.35, yoyo: true, repeat: 5, ease: "power2.inOut" }}, {s["tug"]});')
    A(f'tl.fromTo("#lv", {{ rotation: 0, svgOrigin: "491 520" }}, {{ rotation: -14, svgOrigin: "491 520", duration: 0.35, yoyo: true, repeat: 5, ease: "power2.inOut" }}, {s["tug"]});')
    A(f'tl.fromTo("#lbar", {{ y: 0 }}, {{ y: 26, duration: 0.18, yoyo: true, repeat: 11, ease: "power2.in" }}, {s["lab"] + 0.2});')
    for k, dt in enumerate((0.6, 1.5, 1.9)):
        A(f'tl.fromTo("#pel{k}", {{ y: -40, opacity: 0 }}, {{ y: 130, opacity: 1, duration: 0.35, ease: "bounce.out" }}, {round(s["lab"] + dt, 2)});')
    A(f'const pr = {{ v: 0 }}; tl.fromTo(pr, {{ v: 0 }}, {{ v: 312, duration: {round(s["bars"] - s["lab"], 2)}, ease: "power1.in", onUpdate: () => {{ document.getElementById("cnt").textContent = Math.round(pr.v); }} }}, {s["lab"] + 0.2});')
    A(f'tl.fromTo("#bf", {{ scaleY: 0, svgOrigin: "215 560" }}, {{ scaleY: 1, svgOrigin: "215 560", duration: 0.5, ease: "power2.out" }}, {s["bars"] + 0.1});')
    A(f'tl.fromTo("#bv", {{ scaleY: 0, svgOrigin: "445 560" }}, {{ scaleY: 1, svgOrigin: "445 560", duration: 1.4, ease: "power2.out" }}, {s["bars"] + 0.4});')
    A(f'tl.fromTo("#rh", {{ x: 200 }}, {{ x: 0, duration: 1.4, ease: "power2.out" }}, {s["reach"]});')
    A(f'tl.fromTo("#chA", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.3 }}, {s["choice"]});')
    A(f'tl.fromTo("#chB", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.3 }}, {wt("l8", "pulling") - 0.1});')
    A(f'tl.to("#chA", {{ opacity: 0.35, duration: 0.3 }}, {wt("l8", "pulling")});')
    A(f'tl.fromTo("#chB", {{ scale: 1, svgOrigin: "490 330" }}, {{ scale: 1.08, svgOrigin: "490 330", duration: 0.3, yoyo: true, repeat: 1 }}, {wt("l8", "lever") - 0.1});')
    # every beat: micro punch-in on the art (the reference's cut rhythm)
    for b in B:
        A(f'tl.fromTo("#b_{b["id"]} .art", {{ scale: 1.06 }}, {{ scale: 1, duration: 0.5, ease: "power3.out" }}, {b["s"]});')
    for c, s0, d, w, col in caps:
        A(f'tl.fromTo("#{c}", {{ scale: 0.82 }}, {{ scale: 1, duration: 0.16, ease: "back.out(3)" }}, {s0});')
    return "\n      ".join(a)

audio = [f'    <audio id="vo_{lid}" class="clip" src="{L[lid]["path"]}" data-start="{L[lid]["start"]}" data-duration="{round(L[lid]["dur"], 3)}" data-track-index="4"></audio>' for lid in ids]
n = [0]
def sfx(name, at, vol):
    n[0] += 1; d = {"click": 0.035, "whoosh": 0.4, "pop": 0.11, "snap": 0.12, "ding": 0.9, "tick": 0.02}[name]
    audio.append(f'    <audio id="fx{n[0]}" class="clip" src="assets/sfx_{name}.wav" data-start="{round(at, 2)}" data-duration="{d}" data-track-index="{6 + n[0] % 3}" data-volume="{vol}"></audio>')
for b in [b for b in B[1:] if b["id"] not in ("heart", "chat", "empty")]:
    sfx("whoosh" if b["paper"] or b["id"] in ("slot", "box", "tug", "reach") else "click", b["s"], 0.35)
for sid in ("heart", "chat", "empty"): sfx("pop", bs[sid], 0.5)
sfx("ding", bs["slot"] + 0.35 * 9 + 0.3, 0.35); sfx("snap", bs["title"], 0.5)
for k in range(9): sfx("tick", bs["dots"] + 0.2 + 0.16 * k, 0.4)

scenes = "\n".join(f'      <div {scene_clip(b)}>{ART[b["id"]]}</div>' for b in B)
cap_html = "\n".join(f'        <div id="{c}" class="clip cap" data-start="{s0}" data-duration="{d}" data-track-index="3" style="color:{col}">{w}</div>' for c, s0, d, w, col in caps)

html = f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ width:1080px; height:1920px; overflow:hidden; background:{INK}; }}
      #root {{ position:relative; width:1080px; height:1920px; overflow:hidden; font-family:"Playfair Display", serif; }}
      .scene {{ position:absolute; left:0; top:0; width:1080px; height:1920px; }}
      .dark {{ background-color:{INK}; background-image:radial-gradient(rgba(244,239,232,0.07) 3px, transparent 3px); background-size:44px 44px; }}
      .paper {{ background-color:{PAPER}; background-image:repeating-linear-gradient(90deg, rgba(26,27,34,0.035) 0 2px, transparent 2px 9px), radial-gradient(ellipse at 50% 40%, rgba(255,255,255,0.35), transparent 70%); }}
      .art {{ position:absolute; left:120px; top:340px; width:660px; height:660px; filter:drop-shadow(0 14px 0 rgba(0,0,0,0.28)); }}
      .paper .art {{ filter:drop-shadow(0 12px 0 rgba(26,27,34,0.16)); }}
      .cap {{ position:absolute; left:120px; top:1060px; width:660px; height:140px; display:flex; align-items:center; justify-content:center;
        font-weight:700; font-size:96px; letter-spacing:-0.01em; text-align:center; }}
      #wm {{ position:absolute; left:808px; top:296px; width:72px; height:72px; opacity:0.85; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
{scenes}
      <img id="wm" class="clip" src="assets/logo.svg" alt="The Mind Blueprint logo" data-start="0" data-duration="{TOTAL}" data-track-index="2"/>
      <div id="captions">
{cap_html}
      </div>
    </div>
{chr(10).join(audio)}
    <audio id="music" class="clip" src="assets/music_drone.wav" data-start="0" data-duration="{TOTAL}" data-track-index="5" data-volume="0.3" data-fade-in="0.6" data-fade-out="1.2"></audio>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      {anim()}
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
"""
open("index.html", "w").write(html)
print("TOTAL", TOTAL, "beats", [(b["id"], b["s"]) for b in B])
