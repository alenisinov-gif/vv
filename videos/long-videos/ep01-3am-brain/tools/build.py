"""Builds index.html for Episode 1, "The 3 a.m. Brain" (16:9 long-form, blueprint style).
Timing comes from per-line Kokoro voice files (audio_meta.json); scenes come from tools/script.json.
Also writes captions.srt (sentence-level) for YouTube."""
import json

S = json.load(open("tools/script.json"))
meta = {v["id"]: v for v in json.load(open("audio_meta.json"))["voices"]}
W, H = 1920, 1080
NAVY, DEEP, CY, MINT, CORAL, TXT, MUT, AMBER, PAPER, INK = "#0b1f3f", "#06142b", "#5ad1ff", "#7dffb2", "#ff5c7a", "#eaf6ff", "#9fc0dd", "#ffc46b", "#f4f0e6", "#14233d"
MONO, SANS = "JetBrains Mono", "Inter"

# ---------- timeline ----------
GAP_LINE, GAP_SCENE, TITLE_LEN, END_HOLD = 0.35, 0.8, 3.4, 4.5
L, order, t = {}, [], 0.4
prev = None
for x in S:
    if prev and x["scene"] != prev:
        t += GAP_SCENE - GAP_LINE
        if prev == "same": t += TITLE_LEN  # title sting after the hook
    if x["scene"] != prev: order.append((x["scene"], round(t - (0 if prev is None else 0.3), 2)))
    d = meta[x["id"]]["duration_s"]
    L[x["id"]] = dict(start=round(t, 3), dur=d, text=x["text"], scene=x["scene"], path=meta[x["id"]]["path"])
    t += d + GAP_LINE; prev = x["scene"]
TOTAL = round(t + END_HOLD, 2)
title_at = round(L["h7"]["start"] + L["h7"]["dur"] + 0.45, 2)
order.insert([s for s, _ in order].index("card1"), ("title", title_at))
order[0] = (order[0][0], 0)
SC = {}
for i, (sid, s) in enumerate(order):
    e = TOTAL if i == len(order) - 1 else order[i + 1][1]
    SC[sid] = dict(s=s, d=round(e - s, 2))
st = lambda sid: SC[sid]["s"]

def wt(lid, needle, occ=0):
    l = L[lid]; words = l["text"].split(); tot = sum(len(w) + 1 for w in words); s = l["start"]; hits = []
    for w in words:
        if needle.lower() in w.lower(): hits.append(round(s, 2))
        s += l["dur"] * (len(w) + 1) / tot
    return hits[occ]
ls = lambda lid: L[lid]["start"]

SECTION = {k: 0 for k in ("night", "morning", "same", "title")}
for k in ("card1", "hypno", "memory", "hypno2"): SECTION[k] = 1
for k in ("card2", "brain", "study", "caveat", "clock", "midnight"): SECTION[k] = 2
for k in ("card3", "day", "nightbox", "loop", "loop2"): SECTION[k] = 3
for k in ("recap", "lens", "try", "todo", "scullin", "small", "getup", "note", "daylight", "end"): SECTION[k] = 4

# ---------- drawing helpers ----------
def tx(x, y, s, size=40, fill=TXT, weight=700, font=SANS, anchor="middle", cls="", ls_=0, extra=""):
    c = f' class="{cls}"' if cls else ""
    return f'<text{c} x="{x}" y="{y}" font-family="{font}" font-weight="{weight}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" letter-spacing="{ls_}" {extra}>{s}</text>'

def header(sec):
    pills = ""
    if sec:
        for i in (1, 2, 3):
            on = sec == i; done = sec > i
            fill = CY if on else (MINT if done else "none"); col = DEEP if (on or done) else MUT
            pills += f'<g transform="translate({1500 + (i - 1) * 118} 74)"><rect x="-50" y="-26" width="100" height="52" rx="26" fill="{fill}" stroke="{CY if on else (MINT if done else MUT)}" stroke-width="3"/>{tx(0, 11, f"BIT {i}", 28, col, 700, MONO)}</g>'
    return f'''<svg class="hdr" viewBox="0 0 {W} 150"><image href="assets/logo.svg" x="90" y="38" width="72" height="72"/>
      {tx(184, 86, "THE MIND BLUEPRINT", 28, MUT, 700, MONO, "start", ls_=4)}{pills}</svg>'''

def card(x, y, w, h, fill="#10294f", stroke=CY, rx=22, cls="", sw=4):
    return f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'

def bubble(cls, x, y, w, label, col=CORAL):
    return f'''<g class="{cls}"><rect x="{x}" y="{y}" width="{w}" height="96" rx="48" fill="#1a2547" stroke="{col}" stroke-width="4"/>
      <circle cx="{x + 40}" cy="{y + 128}" r="14" fill="#1a2547" stroke="{col}" stroke-width="4"/>{tx(x + w / 2, y + 62, label, 40, TXT, 700)}</g>'''

def mug(x, y, s=1, cls="mug"):
    return f'''<g class="{cls}" transform="translate({x} {y}) scale({s})"><path d="M-80 -60 H80 V60 a40 40 0 0 1 -40 40 H-40 a40 40 0 0 1 -40 -40 Z" fill="{PAPER}"/>
      <path d="M80 -30 a40 40 0 0 1 0 80" fill="none" stroke="{PAPER}" stroke-width="18"/>
      <g class="steam" fill="none" stroke="{PAPER}" stroke-width="8" stroke-linecap="round" opacity="0.8"><path d="M-30 -90 c-20 -30 20 -50 0 -80"/><path d="M10 -90 c-20 -30 20 -50 0 -80"/><path d="M50 -90 c-20 -30 20 -50 0 -80"/></g></g>'''

BRAIN = "M640 560 C600 420 720 300 880 300 C980 270 1120 290 1200 350 C1300 370 1340 480 1310 560 C1330 640 1260 700 1180 700 C1140 760 1040 770 980 740 C900 780 760 760 720 700 C650 690 610 630 640 560 Z"
GYRI = '<g fill="none" stroke="#3a6b98" stroke-width="7" stroke-linecap="round"><path d="M760 420 C820 400 860 440 900 420"/><path d="M960 360 C990 420 1060 400 1080 440"/><path d="M1150 420 C1180 470 1240 470 1250 520"/><path d="M780 560 C840 520 900 580 960 540"/><path d="M1040 560 C1080 600 1140 580 1190 620"/><path d="M850 660 C900 640 940 690 1000 670"/></g>'

def bell(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 20 C-30 -20 -22 -40 0 -40 C22 -40 30 -20 30 20 L40 30 H-40 Z" fill="{CORAL}"/><circle cx="0" cy="40" r="9" fill="{CORAL}"/></g>'
def pencil(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s}) rotate(-40)"><rect x="-12" y="-50" width="24" height="80" fill="{CY}"/><path d="M-12 30 L0 56 L12 30 Z" fill="{PAPER}"/><rect x="-12" y="-62" width="24" height="12" fill="{CORAL}"/></g>'

# hypnogram
HX0, HX1 = 330, 1700
SY = {"A": 330, "R": 440, "L": 560, "D": 690}
HYP = [(0, "A"), (0.15, "L"), (0.5, "D"), (1.1, "L"), (1.3, "R"), (1.5, "A"), (1.56, "L"), (1.9, "D"), (2.55, "L"), (2.75, "R"), (3.0, "A"), (3.06, "L"), (3.45, "D"), (3.75, "L"), (4.05, "R"), (4.5, "A"), (4.56, "L"), (5.25, "R"), (6.0, "A"), (6.06, "L"), (6.45, "R"), (7.3, "A"), (7.36, "L"), (7.6, "R"), (8.0, "A")]
hx = lambda h: round(HX0 + (HX1 - HX0) * h / 8, 1)
def hyp_path():
    d = f"M{hx(0)} {SY['A']}"
    for (h, s), (h2, _) in zip(HYP, HYP[1:] + [(8, "A")]):
        d += f" V{SY[s]} H{hx(h2)}"
    return d
def hypno(pfx, late=False):
    axis = "".join(f'<line x1="{HX0}" x2="{HX1}" y1="{y}" y2="{y}" stroke="#2a4a78" stroke-width="2" stroke-dasharray="6 10"/>{tx(HX0 - 30, y + 12, n, 30, MUT, 700, MONO, "end")}' for n, y in (("AWAKE", 330), ("REM", 440), ("LIGHT", 560), ("DEEP", 690)))
    hours = "".join(tx(hx(i), 770, lab, 30, MUT, 600, MONO) for i, lab in enumerate(["11PM", "12AM", "1AM", "2AM", "3AM", "4AM", "5AM", "6AM", "7AM"]))
    rem = ""
    if late:
        rem = "".join(f'<rect class="{pfx}rem" x="{hx(a)}" y="415" width="{hx(b) - hx(a)}" height="50" rx="8" fill="{MINT}" opacity="0.85"/>' for a, b in ((4.05, 4.5), (5.25, 6.0), (6.45, 7.3)))
    wakes = "".join(f'<circle class="{pfx}wk" cx="{hx(h)}" cy="330" r="16" fill="{CORAL}"/>' for h in (1.5, 3.0, 4.5, 6.0, 7.3))
    cyc = f'<g class="{pfx}cyc"><path d="M{hx(0.05)} 250 V230 H{hx(1.5)} V250" fill="none" stroke="{CY}" stroke-width="4"/>{tx((hx(0.05) + hx(1.5)) / 2, 212, "≈ 90 MIN", 32, CY, 700, MONO)}</g>'
    return f'''{axis}{hours}{rem}<path class="{pfx}line" d="{hyp_path()}" pathLength="1" stroke-dasharray="1" fill="none" stroke="{CY}" stroke-width="7" stroke-linejoin="round"/>{wakes}{cyc}'''

def lamp(x, y):
    return f'<g transform="translate({x} {y})"><path d="M-50 -20 L50 -20 L30 -90 L-30 -90 Z" fill="{AMBER}" opacity="0.9"/><rect x="-6" y="-20" width="12" height="80" fill="{MUT}"/><rect x="-40" y="60" width="80" height="12" rx="6" fill="{MUT}"/></g>'
def bed(x, y, s=1, person=True):
    p = f'<circle cx="-110" cy="-30" r="30" fill="{TXT}"/>' if person else ""
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-200" y="0" width="400" height="30" rx="10" fill="{MUT}"/><rect x="-200" y="-80" width="20" height="130" rx="8" fill="{MUT}"/><rect x="180" y="-40" width="20" height="90" rx="8" fill="{MUT}"/><rect x="-170" y="-40" width="110" height="40" rx="18" fill="{PAPER}"/>{p}<path d="M-90 0 C-60 -60 120 -60 180 -10 V0 Z" fill="#3a6b98"/></g>'
def book(x, y):
    return f'<g transform="translate({x} {y})"><path d="M-70 -40 Q0 -60 0 -40 Q0 -60 70 -40 V50 Q0 30 0 50 Q0 30 -70 50 Z" fill="{PAPER}" stroke="{INK}" stroke-width="4"/><line x1="0" y1="-40" x2="0" y2="50" stroke="{INK}" stroke-width="4"/></g>'
def door(x, y):
    return f'<g transform="translate({x} {y})"><rect x="-55" y="-90" width="110" height="180" rx="8" fill="none" stroke="{MUT}" stroke-width="8"/><circle cx="30" cy="0" r="8" fill="{MUT}"/></g>'
def envelope(x, y):
    return f'<g transform="translate({x} {y})"><rect x="-60" y="-40" width="120" height="80" rx="8" fill="{PAPER}"/><path d="M-60 -36 L0 8 L60 -36" fill="none" stroke="{INK}" stroke-width="6"/></g>'
def friends(x, y):
    return f'<g transform="translate({x} {y})" fill="{PAPER}"><circle cx="-30" cy="-30" r="24"/><path d="M-70 40 a40 40 0 0 1 80 0 Z"/><circle cx="34" cy="-24" r="22"/><path d="M0 44 a36 36 0 0 1 72 0 Z"/></g>'
def phone(x, y):
    return f'<g transform="translate({x} {y})"><rect x="-38" y="-66" width="76" height="132" rx="14" fill="{PAPER}"/><rect x="-28" y="-50" width="56" height="92" rx="4" fill="{INK}"/></g>'
def notepad(x, y, w=620, h=560, cls="pad"):
    lines = "".join(f'<line x1="{x + 50}" x2="{x + w - 40}" y1="{y + 150 + k * 90}" y2="{y + 150 + k * 90}" stroke="#c9c2b0" stroke-width="3"/>' for k in range(5))
    rings = "".join(f'<circle cx="{x + 70 + k * 80}" cy="{y + 20}" r="12" fill="{NAVY}"/>' for k in range(int((w - 80) / 80)))
    return f'<g class="{cls}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="20" fill="{PAPER}"/>{lines}{rings}</g>'

# ---------- scenes ----------
ART = {}
ART["night"] = f'''<rect x="0" y="0" width="{W}" height="{H}" fill="#020a18" opacity="0.55"/>
  <g class="clk" data-layout-allow-overlap><rect x="560" y="200" width="800" height="300" rx="40" fill="#071a33" stroke="#1f3f6a" stroke-width="6"/>
  <g class="glow">{tx(960, 425, "3:00", 230, CY, 800, MONO)}</g>
  {tx(1280, 270, "AM", 40, MUT, 700, MONO)}</g>
  {bed(960, 860, 1.3)}
  {bubble("bb1", 190, 560, 620, "that thing you said in 2021")}
  {bubble("bb2", 1160, 520, 560, "bank account: disaster")}
  {bubble("bb3", 1240, 680, 470, "future: doomed")}'''
ART["morning"] = f'''<rect class="dawn" x="0" y="0" width="{W}" height="{H}" fill="url(#dawn)"/>
  <circle data-layout-allow-overflow class="sun" cx="960" cy="1000" r="230" fill="{AMBER}"/>
  <rect x="0" y="880" width="{W}" height="200" fill="#0b1f3f" opacity="0.6"/>
  {mug(960, 640, 1.6)}
  <g class="fine">{tx(960, 330, "…it's fine.", 120, TXT, 800)}</g>'''
ART["same"] = f'''<g class="sA">{card(260, 220, 600, 420, "#071a33", "#1f3f6a")}{tx(560, 300, "3 AM", 48, MUT, 700, MONO)}
   <rect x="420" y="360" width="280" height="200" rx="16" fill="{CORAL}"/>{tx(560, 475, "PROBLEM", 44, DEEP, 800, MONO)}</g>
  <g class="sB">{card(1060, 220, 600, 420, "#1a3355", AMBER)}{tx(1360, 300, "8 AM", 48, AMBER, 700, MONO)}
   <rect x="1220" y="360" width="280" height="200" rx="16" fill="{CORAL}"/>{tx(1360, 475, "PROBLEM", 44, DEEP, 800, MONO)}</g>
  <g class="sEq">{tx(960, 460, "=", 110, TXT, 800)}</g>
  <g class="sT1">{tx(960, 790, "It wasn't the problem.", 76, TXT, 800)}</g>
  <g class="sT2">{tx(960, 900, "It was the brain looking at it.", 76, CY, 800)}</g>'''
ART["title"] = f'''<g class="tLogo"><image href="assets/logo.svg" x="810" y="190" width="300" height="300"/></g>
  <g class="tName">{tx(960, 640, "The 3 A.M. Brain", 130, TXT, 800, ls_=-3)}</g>
  <g class="tSub">{tx(960, 730, "BIT BY BIT  ·  EPISODE 1", 40, MINT, 700, MONO, ls_=8)}</g>
  <path class="tRule" d="M560 790 H1360" stroke="{CY}" stroke-width="4" pathLength="1" stroke-dasharray="1"/>'''
def bitcard(n, line1, line2):
    return f'''<g class="kN">{tx(960, 430, f"BIT {n:02d}", 150, CY, 800, MONO, ls_=10)}</g>
  <path class="kRule" d="M520 500 H1400 M520 480 V520 M1400 480 V520" stroke="{MINT}" stroke-width="5" fill="none" pathLength="1" stroke-dasharray="1"/>
  <g class="kT1">{tx(960, 640, line1, 80, TXT, 800)}</g><g class="kT2">{tx(960, 750, line2, 80, CY, 800)}</g>'''
ART["card1"] = bitcard(1, "You were always", "going to wake up.")
ART["card2"] = bitcard(2, "Your alarm is loud.", "Your editor is tired.")
ART["card3"] = bitcard(3, "At 3 A.M., there's", "nothing to do.")
ART["hypno"] = f'''{hypno("h")}<g class="hWkL">{tx(1010, 900, "~5 brief awakenings a night: usually forgotten", 40, CORAL, 700)}</g>'''
ART["memory"] = f'''<g class="mW"><circle cx="560" cy="560" r="230" fill="#071a33" stroke="#1f3f6a" stroke-width="10"/>
   <circle class="mRing" cx="560" cy="560" r="230" fill="none" stroke="{CY}" stroke-width="18" pathLength="1" stroke-dasharray="1" transform="rotate(-90 560 560)"/>
   <rect x="535" y="290" width="50" height="40" rx="6" fill="#1f3f6a"/>{tx(560, 600, "5:00", 110, TXT, 800, MONO)}{tx(560, 680, "MIN AWAKE", 32, MUT, 700, MONO)}</g>
  <g class="mR1">{card(940, 330, 780, 140, "#10294f", "#2a4a78")}{tx(980, 418, "under ~5 min → forgotten", 48, MUT, 700, anchor="start")}</g>
  <g class="mR2">{card(940, 510, 780, 140, "#10294f", CY)}{tx(980, 598, "over ~5 min → you remember", 48, TXT, 700, anchor="start")}</g>
  <g class="mTag"><rect x="940" y="700" width="380" height="60" rx="30" fill="none" stroke="{MINT}" stroke-width="3"/>{tx(1130, 742, "RULE OF THUMB", 30, MINT, 700, MONO, ls_=3)}</g>'''
ART["hypno2"] = f'''{hypno("g", late=True)}
  <g class="g3"><line x1="{hx(4)}" x2="{hx(4)}" y1="280" y2="730" stroke="{AMBER}" stroke-width="5" stroke-dasharray="14 10"/>
   <rect x="{hx(4) - 85}" y="205" width="170" height="56" rx="28" fill="{AMBER}"/>{tx(hx(4), 245, "3 AM", 32, DEEP, 800, MONO)}</g>
  <g class="gLab">{tx(1010, 890, "Later cycles: lighter sleep, more dreaming (REM)", 40, MINT, 700)}</g>
  <g class="gOk"><rect x="760" y="925" width="500" height="80" rx="40" fill="{MINT}"/>{tx(1010, 980, "NORMAL, NOT BROKEN", 38, DEEP, 800, MONO)}</g>'''
ART["brain"] = f'''<defs><clipPath id="bclip"><path d="{BRAIN}"/></clipPath></defs>
  <g class="br"><path d="M1060 730 C1070 800 1080 840 1100 900" stroke="#3a6b98" stroke-width="44" stroke-linecap="round" fill="none"/>
   <path d="M1150 690 C1230 690 1290 740 1260 790 C1220 830 1140 800 1130 760 Z" fill="#163a66" stroke="#3a6b98" stroke-width="6"/>
   <path d="{BRAIN}" fill="#163a66" stroke="{CY}" stroke-width="8"/>{GYRI}</g>
  <g class="pfc" clip-path="url(#bclip)"><circle cx="690" cy="470" r="230" fill="{CY}" opacity="0.45"/></g>
  <g class="amy"><circle cx="960" cy="610" r="40" fill="{CORAL}"/><circle class="amyRing" cx="960" cy="610" r="40" fill="none" stroke="{CORAL}" stroke-width="6"/></g>
  <g class="amyL"><path d="M1000 620 L1420 760" stroke="{CORAL}" stroke-width="4"/>{bell(1480, 760, 1.1)}{tx(1540, 742, "AMYGDALA", 40, CORAL, 800, MONO, "start")}{tx(1540, 790, "= the alarm", 38, TXT, 600, anchor="start")}</g>
  <g class="pfcL"><path d="M640 420 L380 300" stroke="{CY}" stroke-width="4"/>{pencil(300, 270, 1.1)}{tx(140, 380, "PREFRONTAL", 40, CY, 800, MONO, "start")}{tx(140, 428, "CORTEX", 40, CY, 800, MONO, "start")}{tx(140, 476, "= the editor", 38, TXT, 600, anchor="start")}</g>
  <g class="edit">{card(420, 860, 1080, 110, "#10294f", "#2a4a78")}{tx(960, 932, "“Awkward email.  Not a disaster.”", 46, TXT, 700)}</g>
  {tx(1820, 1040, "simplified", 28, MUT, 500, MONO, "end")}'''
ART["study"] = f'''<g class="yC">{card(160, 200, 700, 300)}{tx(200, 270, "THE STUDY", 30, MINT, 700, MONO, "start", ls_=4)}
   {tx(200, 340, "Yoo et al., 2007", 50, TXT, 800, anchor="start")}{tx(200, 392, "Current Biology", 36, MUT, 600, anchor="start")}
   {tx(200, 460, "~35 hours awake → upsetting images", 34, TXT, 600, anchor="start")}</g>
  <g class="yAx"><path d="M1040 760 H1760" stroke="{MUT}" stroke-width="5"/></g>
  <rect class="yB1" x="1110" y="520" width="220" height="240" fill="#3a6b98"/>
  <rect class="yB2" x="1450" y="376" width="220" height="384" fill="{CORAL}"/>
  {tx(1220, 810, "SLEPT", 32, MUT, 700, MONO)}{tx(1560, 810, "NO SLEEP", 32, CORAL, 700, MONO)}
  <g class="yP">{tx(1560, 350, "≈ +60%", 60, CORAL, 800)}</g>
  {tx(1400, 880, "amygdala reaction", 34, MUT, 600)}
  <g class="yLink"><circle cx="300" cy="760" r="56" fill="{CY}" opacity="0.6"/>{tx(300, 860, "EDITOR", 30, CY, 700, MONO)}
   <circle cx="720" cy="760" r="56" fill="{CORAL}"/>{tx(720, 860, "ALARM", 30, CORAL, 700, MONO)}
   <path class="yWire" d="M356 760 H664" stroke="{TXT}" stroke-width="10" stroke-dasharray="26 18"/>{tx(510, 720, "weaker link", 34, TXT, 700)}</g>'''
def knob(x, y, label, col, cls):
    ticks = "".join(f'<line x1="0" y1="-150" x2="0" y2="-130" stroke="{MUT}" stroke-width="5" transform="rotate({a})"/>' for a in range(-135, 136, 27))
    return f'''<g transform="translate({x} {y})">{ticks}<circle r="115" fill="#10294f" stroke="{col}" stroke-width="8"/>
      <g class="{cls}"><line x1="0" y1="0" x2="0" y2="-90" stroke="{col}" stroke-width="16" stroke-linecap="round"/></g><circle r="20" fill="{col}"/>
      {tx(0, 220, label, 44, col, 800, MONO)}</g>'''
ART["caveat"] = f'''<g class="cv1">{card(200, 200, 620, 220, "#10294f", "#2a4a78")}{tx(510, 290, "~35 hours", 64, TXT, 800)}{tx(510, 360, "without sleep", 40, MUT, 600)}</g>
  <g class="cvNe">{tx(960, 340, "≠", 120, CORAL, 800)}</g>
  <g class="cv2">{card(1100, 200, 620, 220, "#10294f", "#2a4a78")}{tx(1410, 290, "one wake-up", 64, TXT, 800)}{tx(1410, 360, "at 3 a.m.", 40, MUT, 600)}</g>
  <g class="cvK">{knob(700, 700, "ALARM", CORAL, "kA")}{knob(1220, 700, "EDITOR", CY, "kE")}</g>'''
def dial():
    ticks = "".join(f'<line x1="0" y1="-250" x2="0" y2="{-226 if h % 6 else -205}" stroke="{MUT}" stroke-width="{4 if h % 6 else 7}" transform="rotate({h * 15})"/>' for h in range(24))
    labs = "".join(tx(round(165 * __import__("math").sin(__import__("math").radians(h * 15)), 1), round(-165 * __import__("math").cos(__import__("math").radians(h * 15)) + 14, 1), n, 34, MUT, 700, MONO) for h, n in ((0, "12AM"), (6, "6AM"), (12, "12PM"), (18, "6PM")))
    return f'''<g transform="translate(560 580)"><circle r="270" fill="#071a33" stroke="#1f3f6a" stroke-width="8"/>{ticks}{labs}
      <path class="dArc" d="M {round(250 * __import__("math").sin(__import__("math").radians(-15)), 1)} {round(-250 * __import__("math").cos(__import__("math").radians(-15)), 1)} A 250 250 0 0 1 {round(250 * __import__("math").sin(__import__("math").radians(105)), 1)} {round(-250 * __import__("math").cos(__import__("math").radians(105)), 1)}" fill="none" stroke="#3a6b98" stroke-width="40" pathLength="1" stroke-dasharray="1" opacity="0.9"/>
      <g class="dNeedle"><line x1="0" y1="0" x2="0" y2="-210" stroke="{AMBER}" stroke-width="12" stroke-linecap="round"/></g><circle r="22" fill="{AMBER}"/></g>
      {tx(560, 940, "body clock: “should be asleep”", 38, MUT, 600)}'''
ART["clock"] = f'''{dial()}
  <g class="aG">{tx(1000, 300, "ALERTNESS", 32, MUT, 700, MONO, "start", ls_=3)}<path d="M1000 760 H1780" stroke="{MUT}" stroke-width="4"/>
   {"".join(tx(1000 + i * 130, 810, n, 28, MUT, 600, MONO) for i, n in enumerate(["6PM", "9PM", "12AM", "3AM", "6AM", "9AM", "12PM"]))}
   <path class="aCurve" d="M1000 380 C1100 400 1180 470 1260 560 C1330 650 1370 700 1410 705 C1460 708 1500 680 1560 560 C1620 440 1700 380 1780 370" fill="none" stroke="{CY}" stroke-width="8" pathLength="1" stroke-dasharray="1"/>
   <g class="aLow"><circle cx="1410" cy="705" r="20" fill="{CORAL}"/>{tx(1440, 690, "lowest stretch", 36, CORAL, 800, anchor="start")}</g></g>'''
ART["midnight"] = f'''<g class="mn"><circle cx="960" cy="330" r="120" fill="{PAPER}"/><circle cx="1010" cy="300" r="110" fill="{NAVY}"/></g>
  <g class="mnT">{tx(960, 590, "“The Mind After Midnight”", 84, TXT, 800)}{tx(960, 670, "Tubbs, Fernandez, Grandner, Perlis & Klerman, 2022", 38, MUT, 600)}</g>
  <g class="mnS" transform="translate(960 830) rotate(-6)"><rect x="-300" y="-62" width="600" height="124" rx="16" fill="none" stroke="{CORAL}" stroke-width="10"/>{tx(0, 26, "HYPOTHESIS", 76, CORAL, 800, MONO, ls_=10)}</g>'''
def worry(x, y, r=110, cls="wb"):
    return f'<g class="{cls}"><circle cx="{x}" cy="{y}" r="{r}" fill="{CORAL}"/>{tx(x, y + 16, "WORRY", 44, DEEP, 800, MONO)}</g>'
ART["day"] = f'''{worry(960, 560)}
  <g class="dE1"><path d="M1060 500 L1360 330" stroke="{MINT}" stroke-width="10" stroke-linecap="round"/>{envelope(1460, 300)}{tx(1460, 410, "send the email", 38, TXT, 700)}</g>
  <g class="dE2"><path d="M1060 620 L1360 790" stroke="{MINT}" stroke-width="10" stroke-linecap="round"/>{friends(1460, 790)}{tx(1460, 900, "ask a friend", 38, TXT, 700)}</g>
  <g class="dE3"><path d="M850 560 L560 560" stroke="{MINT}" stroke-width="10" stroke-linecap="round"/>{phone(450, 560)}{tx(450, 690, "get distracted", 38, TXT, 700)}</g>
  <g class="dLab">{tx(960, 250, "DAYTIME: A WORRY HAS EXITS", 40, MINT, 700, MONO, ls_=3)}</g>'''
ART["nightbox"] = f'''<rect class="nDim" x="0" y="0" width="{W}" height="{H}" fill="#020a18"/>
  <rect x="560" y="260" width="800" height="600" rx="30" fill="none" stroke="#3a6b98" stroke-width="10"/>
    <g class="nA">{"".join(f'<g><path d="M960 560 L{x} {y}" stroke="{MUT}" stroke-width="8" stroke-linecap="round"/><g transform="translate({x} {y})"><path d="M-22 -22 L22 22 M22 -22 L-22 22" stroke="{CORAL}" stroke-width="10" stroke-linecap="round"/></g></g>' for x, y in ((1330, 380), (1330, 740), (590, 560)))}</g>
  {worry(960, 560, 100)}
  <g class="nLab">{tx(960, 200, "NIGHT: NOWHERE TO GO", 40, CORAL, 700, MONO, ls_=3)}</g>'''
ART["loop"] = f'''{worry(960, 560, 90)}
  <g class="lp"><path d="M960 290 A270 270 0 1 1 690 560" fill="none" stroke="{CY}" stroke-width="16" stroke-linecap="round"/><path d="M660 600 L690 540 L728 600 Z" fill="{CY}"/></g>
  <g class="lpLab">{tx(960, 210, "RUMINATION", 70, CY, 800, MONO, ls_=8)}</g>
  <g class="lpN">{tx(1420, 560, "lap", 40, MUT, 700, MONO, "start")}<text id="lapN" x="1420" y="650" font-family="{MONO}" font-weight="800" font-size="90" fill="{TXT}">1</text></g>
  <g class="lp1">{tx(560, 960, "feels like thinking", 50, TXT, 700)}</g><g class="lp2">{tx(1360, 960, "≠ problem solving", 50, CORAL, 800)}</g>'''
NODES = [(960, 280, "WORRY", CORAL), (1420, 560, "BODY ON ALERT", AMBER), (960, 840, "CAN'T SLEEP", CY), (500, 560, "“I'M NOT SLEEPING!”", CORAL)]
ART["loop2"] = "".join(f'<g class="ln{i}">{card(x - 230, y - 60, 460, 120, "#10294f", c)}{tx(x, y + 14, lab, 38, TXT, 800, MONO)}</g>' for i, (x, y, lab, c) in enumerate(NODES)) + \
    "".join(f'<path class="la{i}" d="{d}" fill="none" stroke="{MUT}" stroke-width="8" stroke-linecap="round" pathLength="1" stroke-dasharray="1"/>' for i, d in enumerate(["M1190 300 Q1400 330 1420 490", "M1420 630 Q1400 800 1190 830", "M730 830 Q520 800 500 630", "M500 490 Q520 330 730 300"]))
REC = [("1", "Waking up at night is normal", MINT), ("2", "Alarm loud, editor tired", CY), ("3", "Nothing to do, so the worry loops", CORAL)]
ART["recap"] = "".join(f'<g class="rc{i}"><circle cx="420" cy="{330 + i * 200}" r="56" fill="{c}"/>{tx(420, 352 + i * 200, n, 56, DEEP, 800, MONO)}{tx(520, 350 + i * 200, s, 62, TXT, 800, anchor="start")}</g>' for i, (n, s, c) in enumerate(REC))
ART["lens"] = f'''<rect class="lsBox" x="900" y="440" width="120" height="80" rx="10" fill="{CORAL}"/>
  <g class="lsG"><circle cx="0" cy="0" r="190" fill="#10294f" stroke="{TXT}" stroke-width="22"/><g transform="scale(2.6)"><rect x="-60" y="-40" width="120" height="80" rx="10" fill="{CORAL}"/></g>
   <line x1="134" y1="134" x2="300" y2="300" stroke="{TXT}" stroke-width="40" stroke-linecap="round"/></g>
  <g class="lsT1">{tx(960, 870, "The problem didn't get bigger.", 72, TXT, 800)}</g><g class="lsT2">{tx(960, 970, "The lens did.", 72, CY, 800)}</g>'''
ART["try"] = f'''<g class="tyA">{tx(960, 470, "ONE THING", 150, MINT, 800, MONO, ls_=6)}</g><g class="tyB">{tx(960, 640, "to try today", 110, TXT, 800)}</g>'''
TODO = ["Email Sam about Friday's deadline", "Pay phone bill by Tuesday", "Book dentist (call at 9)", "Buy printer ink"]
ART["todo"] = f'''{notepad(240, 230, 900, 640)}{tx(300, 340, "TO-DO · NEXT FEW DAYS", 34, INK, 800, MONO, "start")}
  {"".join(f'<g class="td{i}">{tx(300, 420 + i * 90 - 18, "☐  " + s, 44, INK, 700, anchor="start")}</g>' for i, s in enumerate(TODO))}
  <g class="tdT"><circle cx="1500" cy="500" r="170" fill="#071a33" stroke="{MINT}" stroke-width="12"/>{tx(1500, 520, "5 MIN", 70, MINT, 800, MONO)}{tx(1500, 580, "before bed", 34, MUT, 600)}</g>
  <g class="tdS">{tx(1500, 780, "be specific", 52, AMBER, 800)}</g>'''
ART["scullin"] = f'''<g class="scC">{card(560, 170, 800, 170)}{tx(960, 240, "Scullin et al., 2018", 52, TXT, 800)}{tx(960, 300, "Journal of Experimental Psychology: General", 34, MUT, 600)}</g>
  <g class="scA">{card(200, 400, 680, 360, "#10294f", MINT)}{tx(540, 480, "TO-DO LIST", 48, MINT, 800, MONO)}{tx(540, 580, "fell asleep", 50, TXT, 700)}{tx(540, 650, "faster", 70, MINT, 800)}</g>
  <g class="scB">{card(1040, 400, 680, 360, "#10294f", "#2a4a78")}{tx(1380, 480, "“WHAT I DID” LIST", 44, MUT, 800, MONO)}{tx(1380, 600, "slower", 60, MUT, 700)}</g>
  <g class="scS"><rect x="360" y="850" width="1200" height="30" rx="15" fill="url(#spec)"/>{tx(360, 940, "vague", 34, MUT, 700, MONO, "start")}{tx(1560, 940, "specific → faster", 34, MINT, 700, MONO, "end")}</g>'''
ART["small"] = f'''<g class="smN">{tx(560, 520, "n = 57", 160, TXT, 800, MONO)}{tx(560, 610, "young adults · one sleep lab", 38, MUT, 600)}</g>
  <g class="smS" transform="translate(560 790) rotate(-4)"><rect x="-380" y="-60" width="760" height="120" rx="16" fill="none" stroke="{AMBER}" stroke-width="8"/>{tx(0, 22, "PROMISING, NOT MAGIC", 52, AMBER, 800, MONO)}</g>
  <g class="smH">{tx(1400, 300, "open loops", 44, CORAL, 800, MONO)}</g>
  {"".join(f'<circle class="ol ol{k}" cx="{1300 + (k % 3) * 100}" cy="{390 + (k // 3) * 90}" r="30" fill="none" stroke="{CORAL}" stroke-width="8"/>' for k in range(6))}
  {notepad(1210, 620, 380, 340, "smP")}{tx(1400, 1010, "→ on paper, not in your head", 34, MINT, 700)}'''
STEPS = [("~20 min awake", bed), ("get up", door), ("dim light", lamp), ("something calm", book), ("back when sleepy", bed)]
def step_icon(f, x, y):
    return f(x, y, 0.55, False) if f is bed else f(x, y)
ART["getup"] = "".join(f'<g class="gu{i}">{card(110 + i * 350, 330, 300, 360, "#10294f", "#2a4a78")}{step_icon(f, 260 + i * 350, 480)}{tx(260 + i * 350, 640, lab, 34, TXT, 700)}</g>' + (f'<g class="gq{i}"><path d="M{415 + i * 350} 510 H{445 + i * 350}" stroke="{MINT}" stroke-width="8"/><path d="M{440 + i * 350} 496 L{458 + i * 350} 510 L{440 + i * 350} 524 Z" fill="{MINT}"/></g>' if i < 4 else "") for i, (lab, f) in enumerate(STEPS)) + \
    f'''<g class="guC">{tx(960, 820, "CBT-I", 70, MINT, 800, MONO, ls_=6)}{tx(960, 890, "Cognitive Behavioral Therapy for Insomnia", 40, MUT, 600)}</g>'''
ART["note"] = f'''<g class="nt">{card(260, 200, 1400, 700, "#10294f", AMBER)}
  {tx(960, 310, "ONE HONEST NOTE", 44, AMBER, 800, MONO, ls_=6)}{tx(960, 420, "This is education,", 72, TXT, 800)}{tx(960, 510, "not medical advice.", 72, TXT, 800)}</g>
  <g class="nt2">{tx(960, 640, "Most nights? Dark or hopeless thoughts?", 46, TXT, 700)}{tx(960, 710, "Talk to a doctor or someone you trust.", 46, MINT, 800)}{tx(960, 820, "Links & crisis lines in the description ↓", 36, MUT, 600)}</g>'''
ART["daylight"] = f'''<rect class="dl" x="0" y="0" width="{W}" height="{H}" fill="url(#dawn)"/><circle data-layout-allow-overflow class="dlSun" cx="1500" cy="900" r="200" fill="{AMBER}"/>
  <g class="dlT1">{tx(200, 420, "Tired lens.", 96, TXT, 800, anchor="start")}</g><g class="dlT2">{tx(200, 540, "Write it down.", 96, MINT, 800, anchor="start")}</g><g class="dlT3">{tx(200, 660, "Deal with it in daylight.", 96, AMBER, 800, anchor="start")}</g>'''
ART["end"] = f'''<g class="eL"><image href="assets/logo.svg" x="810" y="170" width="300" height="300"/></g>
  <g class="eN">{tx(960, 600, "The Mind Blueprint", 110, TXT, 800, ls_=-2)}{tx(960, 680, "Psychology, explained bit by bit.", 46, MINT, 600)}</g>
  <g class="eS">{tx(960, 820, "Sources in the description", 40, MUT, 700, MONO)}</g>'''

DEFS = f'''<defs><linearGradient id="dawn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#16325c"/><stop offset="0.65" stop-color="#7a5a7a"/><stop offset="1" stop-color="#e59a5c"/></linearGradient>
  <linearGradient id="spec" x1="0" x2="1"><stop offset="0" stop-color="#2a4a78"/><stop offset="1" stop-color="{MINT}"/></linearGradient></defs>'''

# ---------- animation ----------
a = []
A = a.append
def fin(sel, at, dy=40, d=0.5):
    A(f'tl.fromTo("{sel}", {{ opacity: 0, y: {dy} }}, {{ opacity: 1, y: 0, duration: {d}, ease: "power3.out" }}, {round(at, 2)});')
def pop(sel, at, d=0.45):
    A(f'tl.fromTo("{sel}", {{ scale: 0, opacity: 0, transformOrigin: "50% 50%" }}, {{ scale: 1, opacity: 1, transformOrigin: "50% 50%", duration: {d}, ease: "back.out(2.2)" }}, {round(at, 2)});')
def draw(sel, at, d=1.0, ease="power1.inOut"):
    A(f'tl.fromTo("{sel}", {{ strokeDashoffset: 1 }}, {{ strokeDashoffset: 0, duration: {d}, ease: "{ease}" }}, {round(at, 2)});')
def fade(sel, at, to=0, d=0.5):
    A(f'tl.to("{sel}", {{ opacity: {to}, duration: {d} }}, {round(at, 2)});')

for sid in SC:  # every scene's content eases in
    A(f'tl.fromTo("#s_{sid} .stage", {{ opacity: 0, scale: 1.03, transformOrigin: "50% 50%" }}, {{ opacity: 1, scale: 1, duration: 0.45, ease: "power2.out" }}, {st(sid)});')
    A(f'tl.to("#s_{sid} .stage", {{ scale: 1.045, transformOrigin: "50% 55%", duration: {round(SC[sid]["d"] - 0.45, 2)}, ease: "none" }}, {round(st(sid) + 0.45, 2)});')
# hook
A(f'tl.fromTo("#s_night .glow", {{ opacity: 1 }}, {{ opacity: 0.55, duration: 1.0, yoyo: true, repeat: {int(SC["night"]["d"])}, ease: "sine.inOut" }}, 0);')
pop("#s_night .clk", 0.2, 0.6)
pop("#s_night .bb1", wt("h2", "replaying")); pop("#s_night .bb2", wt("h3", "bank")); pop("#s_night .bb3", wt("h3", "future"))
fin("#s_morning .sun", st("morning"), 260, 2.2); pop("#s_morning .mug", wt("h4", "coffee")); fin("#s_morning .fine", wt("h4", "fine"))
A(f'tl.fromTo("#s_morning .steam", {{ y: 0, opacity: 0.8 }}, {{ y: -26, opacity: 0.3, duration: 1.2, yoyo: true, repeat: 3, ease: "sine.inOut" }}, {st("morning") + 0.5});')
fin("#s_same .sA", ls("h5")); fin("#s_same .sB", wt("h5", "you.")); pop("#s_same .sEq", wt("h5", "you.") + 0.3)
fin("#s_same .sT1", ls("h6")); fin("#s_same .sT2", wt("h6", "brain"))
A(f'tl.to("#s_same .sA, #s_same .sB, #s_same .sEq", {{ opacity: 0.25, duration: 0.4 }}, {ls("h6")});')
# title sting
pop("#s_title .tLogo", st("title") + 0.1, 0.6); fin("#s_title .tName", st("title") + 0.5); fin("#s_title .tSub", st("title") + 0.9); draw("#s_title .tRule", st("title") + 1.0, 0.8)
for c, lid in (("card1", "a1"), ("card2", "b1"), ("card3", "c1")):
    pop(f"#s_{c} .kN", st(c) + 0.1, 0.5); draw(f"#s_{c} .kRule", st(c) + 0.3, 0.7); fin(f"#s_{c} .kT1", ls(lid) + 0.8); fin(f"#s_{c} .kT2", ls(lid) + L[lid]["dur"] * 0.6)
# hypnogram
draw("#s_hypno .hline", st("hypno") + 0.3, L["a2"]["dur"] + 0.6); pop("#s_hypno .hcyc", wt("a2", "ninety"))
A(f'tl.fromTo("#s_hypno .hwk", {{ scale: 0, transformOrigin: "50% 50%" }}, {{ scale: 1, transformOrigin: "50% 50%", duration: 0.35, stagger: 0.25, ease: "back.out(3)" }}, {wt("a3", "surface")});')
fin("#s_hypno .hWkL", wt("a3", "five"))
A(f'tl.fromTo("#s_memory .mRing", {{ strokeDashoffset: 1 }}, {{ strokeDashoffset: 0, duration: {round(L["a4"]["dur"] * 0.8, 2)}, ease: "none" }}, {st("memory") + 0.4});')
fin("#s_memory .mR1", wt("a4", "rule")); fin("#s_memory .mR2", wt("a4", "remember", 1)); pop("#s_memory .mTag", wt("a4", "thumb"))
A(f'tl.set("#s_hypno2 .gline", {{ strokeDashoffset: 0 }}, {st("hypno2")});')
A(f'tl.fromTo("#s_hypno2 .grem", {{ scaleY: 0, opacity: 0, transformOrigin: "50% 50%" }}, {{ scaleY: 1, opacity: 0.85, transformOrigin: "50% 50%", duration: 0.4, stagger: 0.2 }}, {wt("a5", "longer")});')
fin("#s_hypno2 .gLab", wt("a5", "dreaming")); fin("#s_hypno2 .g3", wt("a6", "three"), -30); pop("#s_hypno2 .gOk", wt("a6", "broken"))
A(f'tl.set("#s_hypno2 .gwk, #s_hypno2 .gcyc", {{ opacity: 0.35 }}, {st("hypno2")});')
# brain
fin("#s_brain .br", st("brain") + 0.2, 30, 0.7)
pop("#s_brain .amy", wt("b3", "amygdala")); fin("#s_brain .amyL", wt("b3", "alarm"), 0)
A(f'tl.fromTo("#s_brain .amyRing", {{ scale: 1, opacity: 1, transformOrigin: "50% 50%" }}, {{ scale: 2.6, opacity: 0, transformOrigin: "50% 50%", duration: 0.8, repeat: 3, ease: "power1.out" }}, {wt("b3", "flags")});')
fin("#s_brain .pfc", wt("b4", "prefrontal"), 0, 0.8); fin("#s_brain .pfcL", wt("b4", "editor"), 0); fin("#s_brain .edit", wt("b4", "Okay"))
# study
fin("#s_study .yC", st("study") + 0.2); fin("#s_study .yAx", wt("b5", "showed"), 0)
A(f'tl.fromTo("#s_study .yB1", {{ scaleY: 0, transformOrigin: "50% 100%" }}, {{ scaleY: 1, transformOrigin: "50% 100%", duration: 0.6, ease: "power2.out" }}, {wt("b6", "reacted")});')
A(f'tl.fromTo("#s_study .yB2", {{ scaleY: 0, transformOrigin: "50% 100%" }}, {{ scaleY: 1, transformOrigin: "50% 100%", duration: 1.0, ease: "power2.out" }}, {wt("b6", "sixty") - 0.2});')
pop("#s_study .yP", wt("b6", "percent")); fin("#s_study .yLink", wt("b6", "connected"))
A(f'tl.fromTo("#s_study .yWire", {{ opacity: 1 }}, {{ opacity: 0.25, duration: 0.6, yoyo: true, repeat: 3 }}, {wt("b6", "less") + 0.3});')
# caveat
fin("#s_caveat .cv1", st("caveat") + 0.2); pop("#s_caveat .cvNe", wt("b7", "not")); fin("#s_caveat .cv2", wt("b7", "wake-up"))
fin("#s_caveat .cvK", ls("b8"))
A(f'tl.fromTo("#s_caveat .kA", {{ rotation: -60, svgOrigin: "0 0" }}, {{ rotation: 120, svgOrigin: "0 0", duration: 1.0, ease: "power2.inOut" }}, {wt("b8", "alarm")});')
A(f'tl.fromTo("#s_caveat .kE", {{ rotation: 60, svgOrigin: "0 0" }}, {{ rotation: -120, svgOrigin: "0 0", duration: 1.0, ease: "power2.inOut" }}, {wt("b8", "editor")});')
# clock
draw("#s_clock .dArc", st("clock") + 0.3, 1.2)
A(f'tl.fromTo("#s_clock .dNeedle", {{ rotation: 180, svgOrigin: "0 0" }}, {{ rotation: 45, svgOrigin: "0 0", duration: 1.4, ease: "power2.inOut" }}, {st("clock") + 0.3});')
fin("#s_clock .aG", wt("b9", "alertness") - 0.6, 0); draw("#s_clock .aCurve", wt("b9", "alertness") - 0.4, 1.4); pop("#s_clock .aLow", wt("b9", "lowest"))
# midnight
fin("#s_midnight .mn", st("midnight") + 0.2); fin("#s_midnight .mnT", wt("b10", "call"))
A(f'tl.fromTo("#s_midnight .mnS", {{ scale: 2.2, opacity: 0, transformOrigin: "50% 50%" }}, {{ scale: 1, opacity: 1, transformOrigin: "50% 50%", duration: 0.3, ease: "power4.in" }}, {wt("b11", "hypothesis")});')
# day / night box / loops
pop("#s_day .wb", st("day") + 0.2); fin("#s_day .dLab", wt("c2", "exit"))
fin("#s_day .dE1", wt("c2", "email"), 0); fin("#s_day .dE2", wt("c2", "friend"), 0); fin("#s_day .dE3", wt("c2", "distracted"), 0)
A(f'tl.fromTo("#s_nightbox .nDim", {{ opacity: 0 }}, {{ opacity: 0.6, duration: 1.0 }}, {st("nightbox")});')
fin("#s_nightbox .nA", wt("c3", "can't"), 0); fin("#s_nightbox .nLab", wt("c3", "nowhere"))
A(f'tl.fromTo("#s_loop .lp", {{ rotation: 0, svgOrigin: "960 560" }}, {{ rotation: 1440, svgOrigin: "960 560", duration: {round(SC["loop"]["d"] - 0.3, 2)}, ease: "none" }}, {st("loop")});')
fin("#s_loop .lpLab", wt("c4", "rumination")); fin("#s_loop .lpN", wt("c4", "again"), 0)
A(f'const lap = {{ v: 1 }}; tl.fromTo(lap, {{ v: 1 }}, {{ v: 9, duration: {round(SC["loop"]["d"] - (wt("c4", "again") - st("loop")), 2)}, ease: "none", onUpdate: () => {{ document.getElementById("lapN").textContent = Math.floor(lap.v); }} }}, {wt("c4", "again")});')
fin("#s_loop .lp1", wt("c5", "feels")); fin("#s_loop .lp2", wt("c5", "isn't"))
for i in range(4):
    pop(f"#s_loop2 .ln{i}", st("loop2") + 0.2 + i * 0.35)
    draw(f"#s_loop2 .la{i}", wt("c6", "worrying") + i * 0.55, 0.5)
A(f'tl.to("#s_loop2 .la0, #s_loop2 .la1, #s_loop2 .la2, #s_loop2 .la3", {{ stroke: "{CORAL}", duration: 0.3, stagger: 0.3, repeat: 2, yoyo: true }}, {wt("c6", "more")});')
# recap / lens / try
for i, w in enumerate(("wake", "alarm", "nothing")): fin(f"#s_recap .rc{i}", wt("r1", w) - 0.2, 0)
A(f'tl.fromTo("#s_lens .lsG", {{ x: 1500, y: 300, opacity: 0 }}, {{ x: 960, y: 480, opacity: 1, duration: 1.0, ease: "power3.out" }}, {st("lens") + 0.2});')
fin("#s_lens .lsT1", ls("r2")); fin("#s_lens .lsT2", wt("r2", "lens"))
pop("#s_try .tyA", st("try") + 0.15); fin("#s_try .tyB", wt("t1", "try"))
# todo / study / small
fin("#s_todo .pad", st("todo") + 0.1, 30); pop("#s_todo .tdT", wt("t2", "five"))
for i in range(4): fin(f"#s_todo .td{i}", wt("t2", "list") + i * 0.55, 0, 0.3)
pop("#s_todo .tdS", wt("t2", "specific"))
fin("#s_scullin .scC", st("scullin") + 0.2); fin("#s_scullin .scA", wt("t3", "to-do")); fin("#s_scullin .scB", wt("t3", "already")); fin("#s_scullin .scS", ls("t4"))
fin("#s_small .smN", st("small") + 0.2); A(f'tl.fromTo("#s_small .smS", {{ scale: 2, opacity: 0, transformOrigin: "50% 50%" }}, {{ scale: 1, opacity: 1, transformOrigin: "50% 50%", duration: 0.3, ease: "power4.in" }}, {wt("t5", "promising")});')
fin("#s_small .smH", ls("t6")); fin("#s_small .smP", ls("t6"), 30)
A(f'tl.fromTo("#s_small .ol", {{ x: 0, y: 0, opacity: 1 }}, {{ x: 0, y: 360, scale: 0.3, transformOrigin: "50% 50%", opacity: 0, duration: 0.8, stagger: 0.2, ease: "power2.in" }}, {wt("t6", "somewhere")});')
# get up / note / end
for i, w in enumerate((("t7", "twenty"), ("t7", "getting"), ("t8", "dim"), ("t8", "calm"), ("t8", "back"))):
    fin(f"#s_getup .gu{i}", wt(*w) - 0.2, 30)
    if i: fin(f"#s_getup .gq{i - 1}", wt(*w) - 0.3, 0, 0.3)
fin("#s_getup .guC", wt("t9", "insomnia"))
fin("#s_note .nt", st("note") + 0.2); fin("#s_note .nt2", ls("o2"))
fin("#s_daylight .dlSun", st("daylight"), 200, 2.0); fin("#s_daylight .dlT1", wt("o3", "tired")); fin("#s_daylight .dlT2", wt("o3", "Write")); fin("#s_daylight .dlT3", wt("o3", "daylight"))
pop("#s_end .eL", st("end") + 0.1, 0.6); fin("#s_end .eN", st("end") + 0.5); fin("#s_end .eS", wt("o4", "Sources"))

# ---------- audio ----------
audio = [f'    <audio id="vo_{k}" class="clip" src="{v["path"]}" data-start="{v["start"]}" data-duration="{round(v["dur"], 3)}" data-track-index="4"></audio>' for k, v in L.items()]
FXD = {"click": 0.035, "whoosh": 0.4, "pop": 0.11, "snap": 0.12, "ding": 0.9, "tick": 0.02}
nfx = [0]
def sfx(name, at, vol):
    nfx[0] += 1
    audio.append(f'    <audio id="fx{nfx[0]}" class="clip" src="assets/sfx_{name}.wav" data-start="{round(at, 2)}" data-duration="{FXD[name]}" data-track-index="{6 + nfx[0] % 3}" data-volume="{vol}"></audio>')
for sid, s in SC.items():
    if s["s"] > 0: sfx("whoosh", max(0, s["s"] - 0.05), 0.22)
sfx("ding", st("title") + 0.15, 0.3)
for c in ("card1", "card2", "card3"): sfx("snap", st(c) + 0.42, 0.35)
for t_ in (wt("h2", "replaying"), wt("h3", "bank"), wt("h3", "future"), wt("b6", "percent"), wt("a6", "broken")): sfx("pop", t_, 0.4)
for t_ in (wt("b11", "hypothesis"), wt("t5", "promising")): sfx("snap", t_ + 0.25, 0.4)

# ---------- html ----------
def scene_div(sid):
    s = SC[sid]; dark = sid in ("night", "nightbox")
    return f'''      <div id="s_{sid}" class="clip scene{" darkbg" if dark else ""}" data-start="{s["s"]}" data-duration="{s["d"]}" data-track-index="1">
        {header(SECTION[sid])}
        <svg class="stage" viewBox="0 0 {W} {H}">{DEFS}{ART[sid]}</svg>
      </div>'''

html = f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ width:{W}px; height:{H}px; overflow:hidden; background:{NAVY}; }}
      #root {{ position:relative; width:{W}px; height:{H}px; overflow:hidden; font-family:{SANS}, sans-serif; }}
      .scene {{ position:absolute; left:0; top:0; width:{W}px; height:{H}px; background-color:{NAVY};
        background-image:radial-gradient(ellipse at 50% 50%, rgba(90,209,255,0.10), transparent 60%),
          linear-gradient(rgba(90,209,255,.12) 2px,transparent 2px),linear-gradient(90deg,rgba(90,209,255,.12) 2px,transparent 2px),
          linear-gradient(rgba(90,209,255,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(90,209,255,.05) 1px,transparent 1px);
        background-size:100% 100%,96px 96px,96px 96px,24px 24px,24px 24px; }}
      .darkbg {{ background-color:#040d1d; }}
      .stage {{ position:absolute; left:0; top:0; width:{W}px; height:{H}px; }}
      .hdr {{ position:absolute; left:0; top:0; width:{W}px; height:150px; z-index:2; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{H}">
{chr(10).join(scene_div(s) for s in SC)}
    </div>
{chr(10).join(audio)}
    <audio id="music" class="clip" src="assets/music_bed.wav" data-start="0" data-duration="{TOTAL}" data-track-index="5" data-volume="0.16" data-fade-in="1.0" data-fade-out="3.0"></audio>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      {chr(10).join("      " + x for x in a).lstrip()}
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
"""
open("index.html", "w").write(html)

# sentence-level captions for YouTube
def ts(x):
    h, r = divmod(x, 3600); m, s = divmod(r, 60); return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s % 1) * 1000)) % 1000:03d}"
with open("captions.srt", "w") as f:
    for i, (k, v) in enumerate(L.items(), 1):
        f.write(f"{i}\n{ts(v['start'])} --> {ts(v['start'] + v['dur'])}\n{v['text'].replace('C B T I', 'CBT-I')}\n\n")
json.dump({k: v["s"] for k, v in SC.items()}, open("tools/scene_times.json", "w"), indent=1)
print("TOTAL", TOTAL, "scenes", len(SC))
