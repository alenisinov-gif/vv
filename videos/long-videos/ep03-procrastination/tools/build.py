"""Builds index.html for Episode 3, "Why You Procrastinate" (16:9 long-form, blueprint style)."""
import sys
sys.path.insert(0, "../../_lib")
from bitkit import *

SECTION = {}
for k in ("card1", "feel", "relief", "loop", "calendar"): SECTION[k] = 1
for k in ("card2", "bill", "tice", "caveat"): SECTION[k] = 2
for k in ("card3", "guilt", "wohl", "link"): SECTION[k] = 3
for k in ("recap", "lens", "try", "tiny", "ifthen", "review", "slip", "note", "outro", "end"): SECTION[k] = 4
ep = Ep(title="Why You Procrastinate", num=3, hook_end="same", sections=SECTION)
art, st, wt, ls = ep.art, ep.st, ep.wt, ep.ls
fin, pop, draw, grow, dim, slam = ep.fin, ep.pop, ep.draw, ep.grow, ep.dim, ep.slam
ep.dark.add("late")


def clockface(cx, cy, r, hh, mm, cls="cf"):
    ha, ma = (hh % 12 + mm / 60) * 30, mm * 6
    ticks = "".join(f'<line x1="0" y1="{-r + 10}" x2="0" y2="{-r + 34}" stroke="{MUT}" stroke-width="6" transform="rotate({k * 30})"/>' for k in range(12))
    return f'''<g class="{cls}"><g transform="translate({cx} {cy})"><circle r="{r}" fill="#071a33" stroke="{CY}" stroke-width="10"/>{ticks}
      <line class="{cls}H" x1="0" y1="0" x2="0" y2="{-r * 0.5}" stroke="{TXT}" stroke-width="14" stroke-linecap="round" transform="rotate({ha})"/>
      <line class="{cls}M" x1="0" y1="0" x2="0" y2="{-r * 0.78}" stroke="{CY}" stroke-width="9" stroke-linecap="round" transform="rotate({ma})"/><circle r="14" fill="{CY}"/></g></g>'''


def doc(x, y, s=1, title=True):
    t = tx(0, -90, "Essay.docx", 26, INK, 800, MONO) if title else ""
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-110 -150 H60 L110 -100 V150 H-110 Z" fill="{PAPER}"/><path d="M60 -150 V-100 H110" fill="#d8d1bf"/>{t}{"".join(f"<line x1=\"-80\" x2=\"80\" y1=\"{-40 + k * 40}\" y2=\"{-40 + k * 40}\" stroke=\"#c9c2b0\" stroke-width=\"8\"/>" for k in range(5))}</g>'


# ---------- hook ----------
art["task"] = f'''<g class="tkC">{card(300, 300, 900, 480, PAPER, PAPER)}{tx(380, 400, "TODAY", 40, INK, 800, MONO, "start", ls_=4)}
   <rect x="380" y="500" width="64" height="64" rx="10" fill="none" stroke="{INK}" stroke-width="7"/>{tx(480, 552, "The Important Thing", 62, INK, 800, anchor="start")}
   {tx(380, 690, "(just this one)", 40, "#5b6b84", 600, anchor="start")}</g>
  {clockface(1460, 540, 190, 9, 0)}{tx(1460, 820, "9:00 AM", 50, CY, 800, MONO)}'''
fin("#s_task .tkC", st("task") + 0.1, 40, 0.6); pop("#s_task .cf", wt("h1", "important"))

TILES = [("CLEAN THE KITCHEN", "kitchen"), ("REORGANIZE THE DESK", "reorganize"), ("PRODUCTIVITY VIDEOS", "eleven")]
def tile_icon(i, x):
    if i == 0:
        return f'<g transform="translate({x} 520)"><rect x="-90" y="-50" width="180" height="100" rx="20" fill="{AMBER}"/><rect x="-90" y="-50" width="180" height="36" rx="18" fill="{MINT}"/>{"".join(f"<circle cx=\"{dx}\" cy=\"{dy}\" r=\"12\" fill=\"{PAPER}\"/>" for dx, dy in ((-100, -100), (60, -120), (120, -70)))}</g>'
    if i == 1:
        return f'<g transform="translate({x} 520)">{"".join(f"<rect x=\"{-100 + k * 70}\" y=\"{-20 - k * 40}\" width=\"130\" height=\"90\" rx=\"10\" fill=\"{(CY, MINT, AMBER)[k]}\"/>" for k in range(3))}</g>'
    return f'<g transform="translate({x} 520)"><rect x="-120" y="-80" width="240" height="160" rx="24" fill="{CORAL}"/><path d="M-30 -45 L50 0 L-30 45 Z" fill="{PAPER}"/></g>'
art["busy"] = "".join(f'<g class="bz{i}">{card(150 + i * 560, 300, 500, 520, PANEL, LINE)}{tile_icon(i, 400 + i * 560)}{tx(400 + i * 560, 760, lab, 36, TXT, 800, MONO)}</g>' for i, (lab, _) in enumerate(TILES)) + \
    f'''<g class="bzN"><circle cx="1610" cy="360" r="70" fill="{AMBER}"/><text id="vidn" x="1610" y="384" font-family="{MONO}" font-weight="800" font-size="62" fill="{DEEP}" text-anchor="middle">×1</text></g>
  <g class="bzT">{tx(960, 950, "the important thing: still not started", 44, CORAL, 800)}</g>'''
for i, (_, w) in enumerate(TILES):
    fin(f"#s_busy .bz{i}", wt("h2", w) - 0.2, 40); ep.sfx("pop", wt("h2", w), 0.3)
pop("#s_busy .bzN", wt("h2", "eleven")); ep.count("vidn", wt("h2", "eleven"), 1, 11, 1.2, "", "×")
fin("#s_busy .bzT", ep.le("h2") - 0.4)

art["late"] = f'''{clockface(560, 540, 230, 23, 0, "cl")}{tx(560, 860, "11:00 PM", 60, CORAL, 800, MONO)}
  <g class="lp"><rect x="1100" y="560" width="440" height="270" rx="16" fill="#1a2547" stroke="{MUT}" stroke-width="6"/><rect x="1130" y="590" width="380" height="210" rx="6" fill="{CY}" opacity="0.35"/>
   <rect x="1040" y="830" width="560" height="26" rx="10" fill="{MUT}"/></g>
  <g class="lT">{tx(1320, 400, "finally starting…", 60, TXT, 800)}</g><g class="lT2">{tx(1320, 990, "…and feeling terrible", 52, CORAL, 800)}</g>'''
pop("#s_late .cl", st("late") + 0.1); fin("#s_late .lp", wt("h3", "start")); fin("#s_late .lT", wt("h3", "finally")); fin("#s_late .lT2", wt("h3", "terrible"))

art["same"] = f'''<g class="smA">{card(220, 260, 640, 420, "#2a1530", CORAL)}{tx(540, 500, "LAZY", 130, CORAL, 900, MONO)}
   <path class="smX" d="M300 330 L780 620 M780 330 L300 620" stroke="{TXT}" stroke-width="18" stroke-linecap="round" pathLength="1" stroke-dasharray="1"/></g>
  <g class="smB">{card(1060, 260, 640, 420, PANEL, MINT)}{tx(1380, 360, "BUSY ALL DAY", 46, MINT, 800, MONO)}
   {"".join(tx(1140, 450 + k * 64, "✓ " + s, 40, TXT, 700, anchor="start") for k, s in enumerate(("kitchen", "desk", "11 videos", "…everything else")))}</g>
  <g class="smQ">{tx(960, 860, "So what's really going on?", 76, TXT, 800)}</g>'''
fin("#s_same .smA", ls("h4")); draw("#s_same .smX", wt("h4", "lazy"), 0.5); fin("#s_same .smB", wt("h4", "busy")); fin("#s_same .smQ", ls("h5"))

ep.std_title()
ep.std_bitcard("card1", 1, "It's a mood problem,", "not a time problem.", "a1")
ep.std_bitcard("card2", 2, "Future you", "pays the bill.", "b1")
ep.std_bitcard("card3", 3, "Guilt makes", "it worse.", "c1")

# ---------- bit 1 ----------
FEEL = [("boredom", 560, 380, "Boredom"), ("anxiety", 1360, 380, "anxiety"), ("where do I start?", 560, 800, "start"), ("what if it's bad?", 1360, 800, "badly")]
art["feel"] = f'''<g class="fC">{study(420, 190, 1080, "THE IDEA", "Sirois &amp; Pychyl", "Social and Personality Psychology Compass, 2013")}</g>
  <g class="fT"><rect x="810" y="520" width="300" height="180" rx="20" fill="{PAPER}"/>{tx(960, 630, "TASK", 70, INK, 900, MONO)}</g>
  {"".join(f'<g class="fb{i}"><circle cx="{x}" cy="{y}" r="16" fill="{CORAL}"/><rect x="{x - 200}" y="{y - 50}" width="400" height="100" rx="50" fill="#2a1530" stroke="{CORAL}" stroke-width="4"/>{tx(x, y + 14, lab, 40, TXT, 700)}</g>' for i, (lab, x, y, _) in enumerate(FEEL))}
  <g class="fM">{tx(960, 1000, "managing a feeling", 46, AMBER, 800, MONO)}</g>'''
fin("#s_feel .fC", st("feel") + 0.2); fin("#s_feel .fM", wt("a2", "feelings"))
dim("#s_feel .fC", ls("a3"), 0); pop("#s_feel .fT", ls("a3"))
for i, (_, _, _, w) in enumerate(FEEL):
    pop(f"#s_feel .fb{i}", wt("a3", w), sound=True)

art["relief"] = f'''{tx(560, 280, "UNPLEASANT FEELING", 40, CORAL, 800, MONO, ls_=3)}
  <rect x="460" y="320" width="200" height="560" rx="24" fill="none" stroke="{MUT}" stroke-width="6"/><rect class="rlBar" x="472" y="332" width="176" height="536" rx="16" fill="{CORAL}"/>
  <g class="rlA"><path d="M760 600 H1160" stroke="{MINT}" stroke-width="14" stroke-linecap="round"/><path d="M1150 570 L1200 600 L1150 630 Z" fill="{MINT}"/>{tx(960, 560, "put it off", 46, MINT, 800)}</g>
  <g class="rlR">{pill(1460, 600, "RELIEF", MINT, 380, True, 60)}{tx(1460, 720, "instantly", 46, TXT, 700)}</g>'''
fin("#s_relief .rlA", wt("a4", "off")); ep.A(f'tl.to("#s_relief .rlBar", {{ scaleY: 0.04, transformOrigin: "50% 100%", duration: 0.6, ease: "power3.in" }}, {wt("a4", "away")});')
pop("#s_relief .rlR", wt("a4", "Instantly"), sound=True)

NODES = [(960, 300, "TASK", PAPER), (1460, 560, "BAD FEELING", CORAL), (960, 820, "AVOID", AMBER), (460, 560, "RELIEF = REWARD", MINT)]
ARCS = ["M1190 320 Q1440 340 1460 490", "M1460 630 Q1440 800 1190 820", "M730 820 Q480 800 460 630", "M460 490 Q480 340 730 320"]
art["loop"] = "".join(f'<g class="ln{i}">{card(x - 240, y - 60, 480, 120, PANEL, c)}{tx(x, y + 14, lab, 38, TXT, 800, MONO)}</g>' for i, (x, y, lab, c) in enumerate(NODES)) + \
    "".join(f'<path class="la la{i}" d="{d}" fill="none" stroke="{MUT}" stroke-width="8" stroke-linecap="round" pathLength="1" stroke-dasharray="1"/>' for i, d in enumerate(ARCS)) + \
    f'<g class="lF">{tx(960, 580, "…a little faster", 50, AMBER, 800)}{tx(960, 640, "each time", 40, MUT, 700)}</g>'
for i in range(4):
    pop(f"#s_loop .ln{i}", st("loop") + 0.2 + i * 0.35)
    draw(f"#s_loop .la{i}", wt("a5", "reward") + i * 0.5, 0.45)
ep.A(f'tl.to("#s_loop .la", {{ stroke: "{AMBER}", duration: 0.25, stagger: 0.25, repeat: 3, yoyo: true }}, {wt("a5", "repeated")});')
fin("#s_loop .lF", wt("a5", "faster"))

cal = "".join(f'<rect x="{360 + (k % 7) * 110}" y="{420 + (k // 7) * 100}" width="90" height="80" rx="10" fill="{LINE}"/>' for k in range(28))
art["calendar"] = f'''<g class="caC">{card(320, 300, 840, 560, PANEL, CY)}<rect x="320" y="300" width="840" height="90" rx="22" fill="{CY}"/>{tx(740, 362, "A BETTER CALENDAR", 40, DEEP, 800, MONO)}{cal}</g>
  {clockface(1500, 470, 150, 10, 10, "cc")}
  <g class="caS">{stamp(1420, 800, "NOT A TIME PROBLEM", CORAL, 640, 44, -5)}</g>'''
fin("#s_calendar .caC", wt("a6", "calendar")); pop("#s_calendar .cc", wt("a6", "clock")); slam("#s_calendar .caS", wt("a6", "never"))

# ---------- bit 2 ----------
art["bill"] = f'''<g class="biA">{person(520, 720, 1.5, MINT)}{tx(520, 860, "YOU, NOW", 40, MINT, 800, MONO)}
   <rect x="320" y="330" width="400" height="90" rx="45" fill="#123a35" stroke="{MINT}" stroke-width="4"/>{tx(520, 390, "feels better ✓", 40, TXT, 700)}</g>
  <g class="biB">{person(1400, 720, 1.5, CORAL)}{tx(1400, 860, "FUTURE YOU", 40, CORAL, 800, MONO)}</g>
  <g class="biR"><rect x="1250" y="260" width="300" height="300" rx="8" fill="{PAPER}"/>{tx(1400, 320, "THE BILL", 34, INK, 800, MONO)}
   {"".join(f'<line x1="1290" x2="1510" y1="{370 + k * 40}" y2="{370 + k * 40}" stroke="#c9c2b0" stroke-width="8"/>' for k in range(4))}</g>
  <g class="biAr"><path d="M760 520 H1180" stroke="{AMBER}" stroke-width="12" stroke-dasharray="26 18"/><path d="M1170 492 L1220 520 L1170 548 Z" fill="{AMBER}"/></g>'''
fin("#s_bill .biA", wt("b2", "feel")); fin("#s_bill .biB", wt("b2", "future")); fin("#s_bill .biAr", wt("b2", "future"), 0)
ep.A(f'tl.fromTo("#s_bill .biR", {{ y: -300, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.6, ease: "bounce.out" }}, {wt("b2", "deal")});')

# stress over the semester (illustrative shape of the reported pattern)
GX0, GX1, GY0, GY1 = 1000, 1760, 880, 420
art["tice"] = f'''<g class="tiC">{study(140, 210, 780, "THE CLASSIC", "Tice &amp; Baumeister", "Psychological Science, 1997", "college students · one semester")}</g>
  <g class="tiG">{tx(GX0, 380, "STRESS &amp; ILLNESS", 32, MUT, 700, MONO, "start", ls_=2)}<path d="M{GX0} {GY1 - 20} V{GY0} H{GX1}" fill="none" stroke="{MUT}" stroke-width="5"/>
   {tx(GX0 + 60, 930, "EARLY", 30, MUT, 700, MONO)}{tx(GX1 - 80, 930, "END OF TERM", 30, MUT, 700, MONO)}</g>
  <path class="tiO" d="M{GX0 + 20} 700 C1250 690 1450 660 {GX1 - 20} 610" fill="none" stroke="{CY}" stroke-width="9" pathLength="1" stroke-dasharray="1"/>
  <path class="tiP" d="M{GX0 + 20} 800 C1250 790 1450 640 {GX1 - 20} 460" fill="none" stroke="{CORAL}" stroke-width="9" pathLength="1" stroke-dasharray="1"/>
  <g class="tiL1">{tx(1240, 840, "procrastinators: lower early", 30, CORAL, 800)}</g>
  <g class="tiL2">{tx(GX1 - 20, 440, "higher later", 34, CORAL, 800, anchor="end")}</g>
  <g class="tiK">{pill(530, 650, "GRADES: LOWER", CORAL, 460, False, 34)}</g>
  <g class="tiF">{pill(530, 770, "COST MORE THAN IT SAVED", AMBER, 620, True, 30)}</g>
  {tx(1780, 1040, "illustrative shape", 28, MUT, 500, MONO, "end")}'''
fin("#s_tice .tiC", st("tice") + 0.2); fin("#s_tice .tiG", wt("b3", "followed"), 0)
draw("#s_tice .tiO", wt("b4", "Early"), 1.4); draw("#s_tice .tiP", wt("b4", "Early"), 1.4, "none")
ep.A(f'tl.set("#s_tice .tiP", {{ strokeDasharray: "1 1" }}, {st("tice")});')
fin("#s_tice .tiL1", wt("b4", "Less"))
pop("#s_tice .tiL2", wt("b5", "flipped"), sound=True)
pop("#s_tice .tiF", wt("b5", "cost")); pop("#s_tice .tiK", wt("b5", "grades"))

art["caveat"] = f'''<g class="cv0">{card(200, 240, 700, 200, PANEL, LINE)}{tx(550, 330, "one group of students", 48, TXT, 800)}{tx(550, 390, "one semester", 36, MUT, 600)}</g>
  <g class="cv1">{card(1020, 240, 700, 200, PANEL, LINE)}{tx(1370, 330, "a pattern ≠ proof", 48, TXT, 800)}{tx(1370, 390, "of cause and effect", 36, MUT, 600)}</g>
  <g class="cvS">{tx(960, 680, "CHEAP NOW.", 110, MINT, 900, MONO, ls_=4)}</g><g class="cvS2">{tx(960, 830, "EXPENSIVE LATER.", 110, CORAL, 900, MONO, ls_=4)}</g>'''
fin("#s_caveat .cv0", wt("b6", "group")); fin("#s_caveat .cv1", wt("b6", "pattern"))
slam("#s_caveat .cvS", wt("b7", "Cheap")); slam("#s_caveat .cvS2", wt("b7", "expensive"))

# ---------- bit 3 ----------
art["guilt"] = f'''<g class="guA"><circle cx="500" cy="560" r="150" fill="{CORAL}" opacity="0.85"/>{tx(500, 545, "bad feeling", 40, DEEP, 800)}{tx(500, 595, "about the task", 32, DEEP, 700)}</g>
  <g class="guP">{tx(745, 580, "+", 110, TXT, 800)}</g>
  <g class="guB"><circle cx="960" cy="560" r="110" fill="{AMBER}"/>{tx(960, 575, "guilt", 48, DEEP, 800)}</g>
  <g class="guE">{tx(1160, 580, "=", 110, TXT, 800)}</g>
  <g class="guC"><circle cx="1420" cy="560" r="210" fill="{CORAL}"/>{tx(1420, 545, "TASK FEELS", 44, DEEP, 900, MONO)}{tx(1420, 600, "EVEN WORSE", 44, DEEP, 900, MONO)}</g>
  <g class="guT">{tx(960, 290, "beating yourself up ≠ motivation", 54, TXT, 800)}</g>'''
fin("#s_guilt .guT", wt("c2", "beating")); fin("#s_guilt .guA", wt("c3", "bad"))
pop("#s_guilt .guP", wt("c3", "guilt") - 0.2); pop("#s_guilt .guB", wt("c3", "guilt"))
pop("#s_guilt .guE", wt("c3", "worse") - 0.4); pop("#s_guilt .guC", wt("c3", "worse"), 0.6, sound=True)

art["wohl"] = f'''<g class="woC">{study(140, 200, 1000, "THE STUDY", "Wohl, Pychyl &amp; Bennett", "Personality and Individual Differences, 2010")}</g>
  <g class="woT"><path d="M240 640 H1680" stroke="{MUT}" stroke-width="6"/>
   <g transform="translate(400 640)"><circle r="34" fill="{CY}"/>{tx(0, 90, "EXAM 1", 36, CY, 800, MONO)}</g>
   <g transform="translate(1520 640)"><circle r="34" fill="{CY}"/>{tx(0, 90, "EXAM 2", 36, CY, 800, MONO)}</g></g>
  <g class="woF">{pill(960, 560, "forgave themselves more", MINT, 600, True, 34)}</g>
  <g class="woR">{card(1220, 790, 600, 150, PANEL, MINT)}{tx(1520, 865, "procrastinated less", 48, MINT, 800)}{tx(1520, 915, "before the next exam", 30, MUT, 600)}</g>'''
fin("#s_wohl .woC", st("wohl") + 0.2); fin("#s_wohl .woT", wt("c4", "first"), 0)
pop("#s_wohl .woF", wt("c5", "forgave")); fin("#s_wohl .woR", wt("c5", "less"), 30); ep.sfx("pop", wt("c5", "less"), 0.35)

art["link"] = f'''<g class="lkS">{stamp(960, 380, "A LINK, NOT PROOF", AMBER, 900, 72, -4)}</g>
  <g class="lkW">{tx(960, 560, "one study · forgiveness was measured, not assigned", 38, MUT, 700)}</g>
  <g class="lkA">{card(260, 650, 600, 200, PANEL, MINT)}{tx(560, 765, "kinder to yourself", 52, TXT, 800)}</g>
  <g class="lkAr"><path d="M900 750 H1020" stroke="{MINT}" stroke-width="12"/><path d="M1010 722 L1060 750 L1010 778 Z" fill="{MINT}"/></g>
  <g class="lkB">{card(1080, 650, 600, 200, PANEL, MINT)}{tx(1380, 765, "easier to start", 52, MINT, 800)}</g>'''
slam("#s_link .lkS", wt("c6", "link")); fin("#s_link .lkW", wt("c6", "measured"))
fin("#s_link .lkA", wt("c7", "kinder")); fin("#s_link .lkAr", wt("c7", "easier") - 0.3, 0); fin("#s_link .lkB", wt("c7", "easier"))

# ---------- payoff ----------
ep.std_recap([("It's about avoiding a feeling", MINT), ("Relief now, the bill later", CY), ("Guilt adds to the feeling", CORAL)], "r1", ("avoiding", "relief", "guilt"))

art["lens"] = f'''<g class="lnA">{clockface(560, 520, 180, 3, 0, "lc")}<path d="M380 340 L740 700" stroke="{CORAL}" stroke-width="20" stroke-linecap="round"/></g>
  <g class="lnB"><path d="M1360 700 C1180 580 1140 420 1260 360 C1320 330 1360 370 1360 400 C1360 370 1400 330 1460 360 C1580 420 1540 580 1360 700 Z" fill="{MINT}"/></g>
  <g class="lnT1">{tx(960, 860, "You're not bad with time.", 72, TXT, 800)}</g><g class="lnT2">{tx(960, 970, "You're trying to feel better, fast.", 72, MINT, 800)}</g>'''
fin("#s_lens .lnA", ls("r2")); fin("#s_lens .lnT1", ls("r2")); pop("#s_lens .lnB", wt("r2", "feel")); fin("#s_lens .lnT2", wt("r2", "trying"))

ep.std_try()
art["tiny"] = f'''<g class="tyBig">{card(200, 300, 760, 300, "#2a1530", CORAL)}{tx(580, 430, "WRITE THE ESSAY", 60, CORAL, 900, MONO)}{tx(580, 510, "(too big to start)", 38, MUT, 600)}</g>
  <g class="tyX"><path d="M220 320 L940 580" stroke="{TXT}" stroke-width="14" stroke-linecap="round"/></g>
  <g class="tyS">{card(1080, 300, 640, 300, PANEL, MINT)}{tx(1400, 410, "open the doc,", 52, TXT, 800)}{tx(1400, 480, "type the title", 52, MINT, 800)}{tx(1400, 550, "(almost silly)", 34, MUT, 600)}</g>
  <g class="tyD">{doc(960, 820, 0.85)}</g>'''
fin("#s_tiny .tyBig", wt("t2", "shrink")); fin("#s_tiny .tyX", wt("t2", "write") + 0.6, 0, 0.3)
fin("#s_tiny .tyS", wt("t2", "open")); pop("#s_tiny .tyD", wt("t2", "title"), sound=True)

art["ifthen"] = f'''<g class="ifA">{card(220, 300, 1480, 200, PANEL, CY)}{tx(300, 425, "IF", 80, CY, 900, MONO, "start")}{tx(470, 422, "it's 9 a.m. and I've made my coffee,", 56, TXT, 800, anchor="start")}</g>
  <g class="ifB">{card(220, 560, 1480, 200, PANEL, MINT)}{tx(300, 685, "THEN", 80, MINT, 900, MONO, "start")}{tx(570, 682, "I open the document.", 56, TXT, 800, anchor="start")}</g>
  <g class="ifL">{tx(960, 880, "a moment you can't miss → a step you can't fail", 44, AMBER, 800)}</g>'''
fin("#s_ifthen .ifA", wt("t3", "If", 1)); fin("#s_ifthen .ifB", wt("t3", "then")); fin("#s_ifthen .ifL", ep.le("t3") - 0.3)

dots = "".join(f'<circle class="rvd" cx="{1130 + (k % 12) * 58}" cy="{330 + (k // 12) * 58}" r="20" fill="{CY}"/>' for k in range(94))
art["review"] = f'''<g class="rvC">{study(120, 220, 920, "THE BIG REVIEW", "Gollwitzer &amp; Sheeran", "Advances in Experimental Social Psychology, 2006", "implementation intentions")}</g>
  {dots}{tx(1450, 830, "94 independent tests", 40, MUT, 700, MONO)}
  <g class="rvE">{pill(580, 650, "MEDIUM-TO-LARGE EFFECT", MINT, 640, True, 32)}</g>
  <g class="rvN">{tx(550, 800, "not magic: makes starting", 44, TXT, 800)}{tx(550, 860, "more automatic", 44, MINT, 800)}</g>'''
fin("#s_review .rvC", st("review") + 0.2)
ep.A(f'tl.fromTo("#s_review .rvd", {{ scale: 0, transformOrigin: "50% 50%" }}, {{ scale: 1, transformOrigin: "50% 50%", duration: 0.2, stagger: 0.015 }}, {wt("t4", "review")});')
pop("#s_review .rvE", wt("t4", "medium"), sound=True); fin("#s_review .rvN", wt("t5", "magic"))

SLIP = [("1", "notice the feeling", "Notice"), ("2", "forgive yourself", "forgive"), ("3", "next tiny step", "tiny")]
art["slip"] = f'''{tx(960, 270, "WHEN YOU SLIP", 50, AMBER, 800, MONO, ls_=6)}<g class="slL">{tx(960, 340, "skip the lecture", 40, MUT, 700)}</g>''' + \
    "".join(f'<g class="sl{i}">{card(160 + i * 560, 420, 480, 380, PANEL, MINT)}<circle cx="{400 + i * 560}" cy="{540}" r="60" fill="{MINT}"/>{tx(400 + i * 560, 562, n, 60, DEEP, 900, MONO)}{tx(400 + i * 560, 700, s, 42, TXT, 800)}</g>' for i, (n, s, _) in enumerate(SLIP))
fin("#s_slip .slL", wt("t6", "lecture"))
for i, (_, _, w) in enumerate(SLIP):
    fin(f"#s_slip .sl{i}", wt("t6", w) - 0.2)

ep.std_note(("Constant anxiety, low mood, or attention problems?", "Talk to a doctor or therapist."), "o2")

art["outro"] = f'''<g class="ouA">{tile_icon(0, 520)}{tx(520, 700, "the kitchen", 44, MUT, 700)}</g>
  <g class="ouB">{doc(1400, 520, 1)}{tx(1400, 740, "the thing", 44, TXT, 700)}</g>
  <g class="ouQ">{card(360, 800, 1200, 140, PANEL, MINT)}{tx(960, 890, "“What feeling am I avoiding?”", 56, MINT, 800)}</g>'''
fin("#s_outro .ouA", wt("o3", "kitchen")); fin("#s_outro .ouB", wt("o3", "thing")); fin("#s_outro .ouQ", wt("o3", "Ask"))
ep.std_end()
ep.build()
