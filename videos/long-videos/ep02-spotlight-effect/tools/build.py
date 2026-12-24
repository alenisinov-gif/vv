"""Builds index.html for Episode 2, "The Spotlight Effect" (16:9 long-form, blueprint style)."""
import sys
sys.path.insert(0, "../../_lib")
from bitkit import *

SECTION = {}
for k in ("card1", "shirt", "room", "guess", "anchor"): SECTION[k] = 1
for k in ("card2", "scale", "zoom", "liking"): SECTION[k] = 2
for k in ("card3", "glass", "told", "caveat"): SECTION[k] = 3
for k in ("recap", "lens", "try", "half", "remind", "note", "outro", "end"): SECTION[k] = 4
ep = Ep(title="The Spotlight Effect", num=2, hook_end="same", sections=SECTION)
art, st, wt, ls = ep.art, ep.st, ep.wt, ep.ls
fin, pop, draw, grow, dim, slam = ep.fin, ep.pop, ep.draw, ep.grow, ep.dim, ep.slam


def crowd(x0, y, n, gap=130, s=0.7, col=MUT, cls="cr"):
    return "".join(person(x0 + i * gap, y, s, col, f"{cls} {cls}{i}") for i in range(n))


def shirt(x, y, s=1, cls="shirt"):
    return f'''<g class="{cls}" transform="translate({x} {y}) scale({s})"><path d="M-150 -170 L-60 -200 Q0 -160 60 -200 L150 -170 L220 -60 L140 -20 L130 -40 V200 H-130 V-40 L-140 -20 L-220 -60 Z" fill="{PAPER}"/>
      <circle cx="0" cy="40" r="95" fill="#d9b48f"/><path d="M-95 20 Q-90 -70 0 -70 Q90 -70 95 20 Q70 -30 0 -30 Q-70 -30 -95 20 Z" fill="#c99a4a"/>
      <circle cx="-32" cy="35" r="9" fill="{INK}"/><circle cx="32" cy="35" r="9" fill="{INK}"/><path d="M-30 85 Q0 105 30 85" stroke="{INK}" stroke-width="7" fill="none" stroke-linecap="round"/>
      <path d="M0 40 L-10 70 H8" stroke="{INK}" stroke-width="5" fill="none"/></g>'''


def bubble(x, y, w, label, col=CORAL, size=40, tail="left"):
    tx_ = x + 50 if tail == "left" else x + w - 50
    return f'<rect x="{x}" y="{y}" width="{w}" height="96" rx="48" fill="#1a2547" stroke="{col}" stroke-width="4"/><circle cx="{tx_}" cy="{y + 128}" r="14" fill="#1a2547" stroke="{col}" stroke-width="4"/>' + tx(x + w / 2, y + 62, label, size, TXT, 700)


# ---------- hook ----------
STAIRS = "M300 900 H560 V800 H760 V700 H960 V600 H1160 V500 H1420"
art["trip"] = f'''<path class="stairs" d="{STAIRS}" fill="none" stroke="{CY}" stroke-width="10" stroke-linejoin="round" pathLength="1" stroke-dasharray="1"/>
  <g class="cone"><path d="M960 160 L760 720 H1160 Z" fill="url(#spot)"/><ellipse cx="960" cy="700" rx="200" ry="34" fill="#fff6d8" opacity="0.25"/></g>
  <g class="you" transform="rotate(-24 960 600)">{person(960, 560, 1.1, CORAL)}</g>
  <g class="heat" stroke="{AMBER}" stroke-width="8" stroke-linecap="round" fill="none"><path d="M1060 380 l40 -30"/><path d="M1080 430 l55 -5"/><path d="M1050 330 l20 -45"/></g>
  {g("crowd", crowd(180, 1040, 13, 130, 0.62, MUT))}
  <g class="saw">{tx(960, 290, "EVERYONE SAW IT.", 84, TXT, 800, MONO, ls_=4)}</g>'''
fin("#s_trip .stairs", 0, 0, 0.01); draw("#s_trip .stairs", 0.1, 1.2)
pop("#s_trip .you", wt("h1", "trip"), sound=True)
ep.A(f'tl.fromTo("#s_trip .cr", {{ opacity: 0, y: 60 }}, {{ opacity: 1, y: 0, duration: 0.4, stagger: 0.06, ease: "power2.out" }}, {wt("h1", "crowd")});')
fin("#s_trip .cone", wt("h2", "face"), 0, 0.6); pop("#s_trip .heat", wt("h2", "hot")); fin("#s_trip .saw", wt("h2", "sure"))

art["friend"] = f'''{person(620, 760, 1.5, CORAL, "pA")}{person(1300, 760, 1.5, CY, "pB")}
  <g class="bA">{bubble(180, 330, 720, "“that was SO embarrassing”", CORAL, 42)}</g>
  <g class="bB">{bubble(1040, 330, 560, "“…what stairs?”", CY, 46, "right")}</g>
  {tx(620, 900, "YOU", 36, CORAL, 800, MONO)}{tx(1300, 900, "WAS RIGHT THERE", 36, CY, 800, MONO)}'''
fin("#s_friend .pA", st("friend") + 0.1); fin("#s_friend .pB", st("friend") + 0.3)
pop("#s_friend .bA", wt("h3", "bring")); pop("#s_friend .bB", wt("h3", "idea"), sound=True)

art["same"] = f'''<g class="sA">{card(240, 230, 640, 420, "#2a1530", CORAL)}{tx(560, 310, "YOUR VERSION", 40, CORAL, 700, MONO, ls_=3)}{tx(560, 470, "everyone", 80, TXT, 800)}{tx(560, 560, "saw it", 80, TXT, 800)}</g>
  <g class="sB">{card(1040, 230, 640, 420, PANEL, CY)}{tx(1360, 310, "THEIR VERSION", 40, CY, 700, MONO, ls_=3)}{tx(1360, 510, "huh?", 110, TXT, 800)}</g>
  <g class="sQ">{tx(960, 470, "?", 120, AMBER, 800)}</g>
  <g class="sT">{tx(960, 800, "Most of the time, they're right.", 76, TXT, 800)}</g>
  <g class="sU">{pill(960, 910, "THERE'S A NAME FOR THIS", MINT, 640, True, 34)}</g>'''
fin("#s_same .sA", ls("h4")); fin("#s_same .sB", wt("h4", "them")); pop("#s_same .sQ", wt("h4", "them") + 0.4)
fin("#s_same .sT", ls("h5")); pop("#s_same .sU", wt("h5", "name")); dim("#s_same .sA", ls("h5"), 0.35)

ep.std_title()
ep.std_bitcard("card1", 1, "You're the center", "of your own world.", "a1")
ep.std_bitcard("card2", 2, "People judge you less", "harshly than you think.", "b1")
ep.std_bitcard("card3", 3, "Your nerves are less", "visible than they feel.", "c1")

# ---------- bit 1 ----------
art["shirt"] = f'''<g class="shC">{study(140, 230, 820, "THE STUDY", "Gilovich, Medvec &amp; Savitsky", "J. Personality &amp; Social Psychology, 2000", "Cornell University · college students")}</g>
  {shirt(1400, 560, 1.15)}
  <g class="shL">{tx(1400, 900, "a Barry Manilow T-shirt", 44, TXT, 700)}{tx(1400, 950, "(to them: mortifying)", 36, AMBER, 700)}</g>
  <g class="shB">{pill(550, 650, "“SLIGHTLY CRUEL”", CORAL, 520, False, 36)}</g>'''
fin("#s_shirt .shC", st("shirt") + 0.2); pop("#s_shirt .shB", wt("a2", "cruel"))
pop("#s_shirt .shirt", wt("a3", "T-shirt"), sound=True); fin("#s_shirt .shL", wt("a3", "Manilow"));
ep.A(f'tl.fromTo("#s_shirt .shL text:last-child", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, {wt("a3", "embarrassing")});')

DOORX = 300
art["room"] = f'''<rect x="200" y="300" width="1520" height="620" rx="24" fill="none" stroke="{LINE}" stroke-width="6"/>
  <g transform="translate({DOORX} 700)"><rect x="-70" y="-160" width="140" height="220" rx="8" fill="{DEEP}" stroke="{MUT}" stroke-width="6"/></g>
  {g("peers", crowd(700, 640, 7, 150, 0.75, MUT, "pr"))}
  <g class="walker">{shirt(0, 0, 0.32, "mini")}<g transform="translate(0 150)">{person(0, 0, 0.9, PAPER)}</g></g>
  <g class="rl">{tx(960, 1000, "walk in  ·  stay a moment  ·  leave", 44, MINT, 700, MONO)}</g>'''
ep.A(f'tl.fromTo("#s_room .pr", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.4, stagger: 0.08 }}, {st("room") + 0.2});')
ep.A(f'tl.fromTo("#s_room .walker", {{ x: {DOORX}, y: 560, opacity: 0 }}, {{ x: 560, y: 560, opacity: 1, duration: 1.0, ease: "power2.out" }}, {wt("a4", "walked")});')
ep.A(f'tl.to("#s_room .walker", {{ x: {DOORX}, opacity: 0, duration: 0.9, ease: "power2.in" }}, {wt("a4", "left") - 0.2});')
fin("#s_room .rl", wt("a4", "walked"), 20)

art["guess"] = f'''<path d="M600 840 H1500" stroke="{MUT}" stroke-width="5"/>
  <rect class="gB1" x="700" y="380" width="260" height="460" rx="10" fill="{CORAL}"/>
  <rect class="gB2" x="1140" y="610" width="260" height="230" rx="10" fill="{MINT}"/>
  {tx(830, 900, "THEY GUESSED", 34, CORAL, 800, MONO)}{tx(1270, 900, "ACTUALLY NOTICED", 34, MINT, 800, MONO)}
  <g class="gN1"><text id="gn1" x="830" y="350" font-family="{MONO}" font-weight="800" font-size="80" fill="{TXT}" text-anchor="middle">0%</text></g>
  <g class="gN2"><text id="gn2" x="1270" y="580" font-family="{MONO}" font-weight="800" font-size="80" fill="{TXT}" text-anchor="middle">0%</text></g>
  <g class="gX"><circle cx="1600" cy="420" r="110" fill="none" stroke="{AMBER}" stroke-width="10"/>{tx(1600, 450, "×2", 90, AMBER, 800, MONO)}{tx(1600, 580, "overestimate", 34, AMBER, 700)}</g>
  {tx(300, 470, "% of the room", 36, MUT, 600)}{tx(300, 520, "who noticed", 36, MUT, 600)}{tx(300, 640, "≈ 46% vs 23%", 40, TXT, 800, MONO)}'''
grow("#s_guess .gB1", wt("a5", "guessed"), 1.0); fin("#s_guess .gN1", wt("a5", "guessed"), 0, 0.3); ep.count("gn1", wt("a5", "guessed"), 0, 46, 1.0, "%")
grow("#s_guess .gB2", wt("a6", "real"), 0.8); fin("#s_guess .gN2", wt("a6", "real"), 0, 0.3); ep.count("gn2", wt("a6", "real"), 0, 23, 0.8, "%")
pop("#s_guess .gX", wt("a6", "factor"), sound=True)

art["anchor"] = f'''<g class="anH"><circle cx="460" cy="540" r="250" fill="#1a2547" stroke="{CORAL}" stroke-width="10"/>{tx(460, 520, "how I look", 50, TXT, 800)}{tx(460, 590, "how I feel", 50, TXT, 800)}
   <path d="M460 790 V860 M410 860 H510" stroke="{MUT}" stroke-width="10"/></g>
  <g class="anS"><path d="M900 640 H1720" stroke="{LINE}" stroke-width="20" stroke-linecap="round"/>
   {tx(900, 720, "MY VIEW", 34, CORAL, 800, MONO, "start")}{tx(1720, 720, "THEIR VIEW", 34, CY, 800, MONO, "end")}
   <circle cx="1720" cy="640" r="22" fill="none" stroke="{CY}" stroke-width="6"/></g>
  <g class="anM"><circle cx="900" cy="640" r="34" fill="{AMBER}"/></g>
  <g class="anT1">{tx(1310, 420, "1. anchor on your own experience", 46, TXT, 800)}</g>
  <g class="anT2">{tx(1310, 860, "2. adjust… but not enough", 46, AMBER, 800)}</g>'''
fin("#s_anchor .anH", st("anchor") + 0.2); fin("#s_anchor .anS", wt("a7", "assume"), 20)
fin("#s_anchor .anT1", wt("a8", "anchoring")); fin("#s_anchor .anT2", wt("a8", "adjusting"))
ep.A(f'tl.fromTo("#s_anchor .anM", {{ x: 0 }}, {{ x: 300, duration: 1.4, ease: "power3.out" }}, {wt("a8", "adjusting")});')

# ---------- bit 2 ----------
art["scale"] = f'''<g class="scC">{study(140, 220, 820, "FOLLOW-UP", "Savitsky, Epley &amp; Gilovich", "J. Personality &amp; Social Psychology, 2001", "failures · blunders · embarrassing stories")}</g>
  {tx(1080, 640, "HOW HARSHLY YOU'LL BE JUDGED", 34, MUT, 700, MONO, "start", ls_=2)}
  <g class="scE">{tx(1080, 720, "expected", 40, CORAL, 800, anchor="start")}<rect class="scEb" x="1300" y="686" width="480" height="48" rx="24" fill="{CORAL}"/></g>
  <g class="scA">{tx(1080, 820, "actual", 40, MINT, 800, anchor="start")}<rect class="scAb" x="1300" y="786" width="250" height="48" rx="24" fill="{MINT}"/></g>
  <g class="scI" fill="{PAPER}">{''.join(f'<g><g transform="translate({250 + i * 230} 720)"><rect x="-70" y="-60" width="140" height="120" rx="16" fill="#1a2547" stroke="{CORAL}" stroke-width="4"/>{tx(0, 18, ic, 54, TXT, 800)}</g></g>' for i, ic in enumerate(("✗", "!?", "…")))}</g>'''
fin("#s_scale .scC", st("scale") + 0.2)
ep.A(f'tl.fromTo("#s_scale .scI > g", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.4, stagger: 0.3 }}, {wt("b2", "Failing")});')
fin("#s_scale .scE", wt("b3", "expected"), 0, 0.3); grow("#s_scale .scEb", wt("b3", "expected"), 0.8, "X", "0% 50%")
fin("#s_scale .scA", wt("b3", "actually"), 0, 0.3); grow("#s_scale .scAb", wt("b3", "actually"), 0.8, "X", "0% 50%")

tiles = "".join(f'<rect x="{1080 + (i % 8) * 80}" y="{330 + (i // 8) * 80}" width="64" height="64" rx="10" fill="{CORAL if i == 19 else LINE}"/>' for i in range(40))
art["zoom"] = f'''<g class="zA">{card(160, 260, 700, 520, "#2a1530", CORAL)}{tx(510, 340, "YOU SEE", 40, CORAL, 800, MONO, ls_=3)}{tx(510, 560, "OOPS", 190, CORAL, 900, MONO)}{tx(510, 700, "the one mistake", 40, TXT, 700)}</g>
  <g class="zB">{card(1040, 260, 720, 520, PANEL, CY)}{tx(1400, 310, "THEY SEE", 40, CY, 800, MONO, ls_=3)}{tiles}{tx(1400, 740, "the whole picture", 40, TXT, 700)}</g>
  <g class="zC">{"".join(person(440 + i * 260, 990, 0.55, MUT) for i in range(5))}
   {"".join(f'<g transform="translate({440 + i * 260} 860)"><rect x="-122" y="-40" width="244" height="60" rx="30" fill="#1a2547" stroke="{MUT}" stroke-width="3"/>{tx(0, 0, "how do I look?", 28, TXT, 700)}</g>' for i in range(5))}</g>'''
fin("#s_zoom .zA", wt("b4", "zoom")); fin("#s_zoom .zB", wt("b4", "watching"))
ep.A(f'tl.fromTo("#s_zoom .zB rect:nth-of-type(21)", {{ scale: 1.6, transformOrigin: "50% 50%" }}, {{ scale: 1, transformOrigin: "50% 50%", duration: 0.6, repeat: 2, yoyo: true }}, {wt("b4", "picture")});')
dim("#s_zoom .zA, #s_zoom .zB", wt("b5", "busy"), 0.35); fin("#s_zoom .zC", wt("b5", "busy"), 30)

art["liking"] = f'''<g class="lkC">{study(120, 200, 960, "THE LIKING GAP", "Boothby, Cooney, Sandstrom &amp; Clark", "Psychological Science, 2018")}</g>
  <g class="lkG">{tx(1200, 300, "how much they liked you", 34, MUT, 700, MONO, "start")}
   <path d="M1140 760 H1760" stroke="{MUT}" stroke-width="5"/>
   <rect class="lkB1" x="1200" y="540" width="200" height="220" rx="10" fill="{CORAL}"/><rect class="lkB2" x="1500" y="400" width="200" height="360" rx="10" fill="{MINT}"/>
   {tx(1300, 810, "YOUR GUESS", 30, CORAL, 800, MONO)}{tx(1600, 810, "REALITY", 30, MINT, 800, MONO)}</g>
  <g class="lkGap"><path d="M1440 400 H1480 M1440 540 H1480 M1460 400 V540" stroke="{AMBER}" stroke-width="6"/>{tx(1600, 375, "GAP", 40, AMBER, 800, MONO)}</g>
  <g class="lkP">{"".join(f'<g>{pill(300 + i * 260, 640, t_, c, 230, False, 30)}</g>' for i, (t_, c) in enumerate((("LAB", CY), ("DORMS", CY), ("WORKSHOP", CY))))}</g>
  <g class="lkM">{pill(560, 790, "LASTED FOR MONTHS", AMBER, 560, True, 32)}</g>
  {tx(1780, 1040, "illustrative", 28, MUT, 500, MONO, "end")}'''
fin("#s_liking .lkC", st("liking") + 0.2); fin("#s_liking .lkG", wt("b6", "chatting"), 0)
grow("#s_liking .lkB1", wt("b6", "underestimated"), 0.7); grow("#s_liking .lkB2", wt("b6", "liked"), 0.9)
pop("#s_liking .lkGap", wt("b7", "gap"), sound=True)
ep.A(f'tl.fromTo("#s_liking .lkP > g", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.4, stagger: 0.45 }}, {wt("b7", "lab")});')
pop("#s_liking .lkM", wt("b7", "months"))

# ---------- bit 3 ----------
def speaker(x, col, shake_cls):
    return f'''<g transform="translate({x} 0)"><rect x="-120" y="700" width="240" height="200" rx="12" fill="{LINE}"/><path d="M0 700 V640" stroke="{MUT}" stroke-width="8"/><circle cx="0" cy="630" r="16" fill="{MUT}"/>
      <g class="{shake_cls}">{person(0, 600, 1.3, col)}</g></g>'''
art["glass"] = f'''<g class="glT">{tx(960, 200, "the illusion of transparency", 64, CY, 800)}</g>
  <g class="glA">{tx(500, 270, "HOW IT FEELS", 38, CORAL, 800, MONO, ls_=3)}{speaker(500, CORAL, "shk")}
   <g class="glW">{bubble(170, 300, 660, "“they can SEE I'm nervous”", CORAL, 36)}</g></g>
  <g class="glB">{tx(1420, 270, "WHAT THEY SEE", 38, CY, 800, MONO, ls_=3)}{speaker(1420, PAPER, "calm")}
   <g class="glC">{tx(1420, 980, "mostly can't tell", 44, MINT, 800)}</g></g>'''
fin("#s_glass .glT", wt("c2", "illusion")); fin("#s_glass .glA", wt("c2", "feeling"))
pop("#s_glass .glW", wt("c2", "nervousness"))
ep.A(f'tl.fromTo("#s_glass .shk", {{ x: -6 }}, {{ x: 6, duration: 0.08, repeat: 40, yoyo: true, ease: "none" }}, {wt("c2", "nervousness")});')
fin("#s_glass .glB", wt("c3", "audience")); pop("#s_glass .glC", wt("c3", "couldn't"))

art["told"] = f'''<g class="toC">{study(140, 210, 900, "THE USEFUL PART", "Savitsky &amp; Gilovich", "J. Experimental Social Psychology, 2003", "speakers told about the illusion first")}</g>
  {"".join(f'<g class="to{i}">{card(260, 560 + i * 140, 1400, 110, PANEL, MINT)}<circle cx="330" cy="{615 + i * 140}" r="30" fill="{MINT}"/>{tx(330, 630 + i * 140, "✓", 40, DEEP, 900)}{tx(400, 632 + i * 140, s, 46, TXT, 700, anchor="start")}</g>' for i, s in enumerate(("felt less anxious", "rated their own speech higher", "the audience rated those speeches better too")))}'''
fin("#s_told .toC", st("told") + 0.2)
for i, w in enumerate(("anxious", "rated", "watching")):
    fin(f"#s_told .to{i}", wt("c5", w) - 0.2, 30); ep.sfx("pop", wt("c5", w), 0.3)

art["caveat"] = f'''{tx(960, 250, "BEFORE YOU OVER-APPLY IT", 40, AMBER, 800, MONO, ls_=4)}
  {"".join(f'<g class="cv{i}">{card(160 + i * 540, 320, 500, 200, PANEL, LINE)}{tx(410 + i * 540, 410, a_, 46, TXT, 800)}{tx(410 + i * 540, 470, b_, 36, MUT, 600)}</g>' for i, (a_, b_) in enumerate((("college students", "mostly"), ("short lab settings", "not real life, exactly"), ("effect size varies", "study to study"))))}
  <g class="cvT1">{tx(960, 700, "Not: nobody notices.", 70, MUT, 800)}</g>
  <g class="cvT2">{tx(960, 820, "Fewer notice, and they judge more gently", 60, MINT, 800)}{tx(960, 900, "than your brain predicts.", 60, MINT, 800)}</g>'''
for i, w in enumerate(("college", "short", "varies")):
    fin(f"#s_caveat .cv{i}", wt("c6", w) - 0.2)
fin("#s_caveat .cvT1", wt("c7", "nobody")); fin("#s_caveat .cvT2", wt("c7", "fewer"))

# ---------- payoff ----------
ep.std_recap([("You're the center of your own world", MINT), ("People judge you less harshly", CY), ("Your nerves are less visible", CORAL)], "r1", ("center", "judge", "nerves"))

art["lens"] = f'''<g class="lnH"><path d="M760 820 C640 820 600 700 620 600 C560 560 580 470 640 450 C640 330 760 240 900 240 C1080 240 1200 360 1190 520 C1250 560 1240 640 1180 650 L1170 820 Z" fill="#1a2547" stroke="{CY}" stroke-width="8"/></g>
  <g class="lnS"><path d="M900 380 L760 720 H1040 Z" fill="url(#spot)"/><circle cx="900" cy="380" r="22" fill="{AMBER}"/></g>
  <g class="lnT1">{tx(960, 920, "The spotlight is real.", 72, TXT, 800)}</g><g class="lnT2">{tx(960, 1010, "It just lives inside your own head.", 64, CY, 800)}</g>'''
fin("#s_lens .lnH", st("lens") + 0.2, 30); fin("#s_lens .lnS", wt("r2", "spotlight"), 0, 0.6); fin("#s_lens .lnT1", ls("r2")); fin("#s_lens .lnT2", wt("r2", "lives"))

ep.std_try()
art["half"] = f'''<g class="hfG">{tx(520, 300, "YOUR GUESS", 40, CORAL, 800, MONO, ls_=3)}<text id="hfn" x="520" y="560" font-family="{MONO}" font-weight="800" font-size="240" fill="{TXT}" text-anchor="middle">50%</text>{tx(520, 640, "of people saw it", 40, MUT, 600)}</g>
  <g class="hfD">{tx(1030, 520, "÷2", 150, AMBER, 800, MONO)}</g>
  <g class="hfR">{tx(1500, 300, "CLOSER TO REALITY", 40, MINT, 800, MONO, ls_=3)}<text id="hfr" x="1500" y="560" font-family="{MONO}" font-weight="800" font-size="240" fill="{MINT}" text-anchor="middle">25%</text></g>
  <g class="hfS">{tx(960, 860, "T-shirt study: guessed ≈ 46%, actual ≈ 23%", 44, TXT, 700)}</g>'''
fin("#s_half .hfG", wt("t2", "guess")); pop("#s_half .hfD", wt("t3", "half"), sound=True); fin("#s_half .hfR", wt("t3", "half") + 0.4)
fin("#s_half .hfS", wt("t3", "T-shirt"))

art["remind"] = f'''<g class="rmI">{speaker(400, PAPER, "rmP")}</g>
  <g class="rmQ">{card(760, 330, 1000, 360, PANEL, MINT)}{tx(1260, 450, "“My nerves are less visible", 56, TXT, 800)}{tx(1260, 530, "than they feel.”", 56, TXT, 800)}{tx(1260, 630, "say it before you walk in", 36, MINT, 700, MONO)}</g>
  <g class="rmS">{pill(1260, 820, "IT HELPED IN THE 2003 STUDY", AMBER, 760, False, 32)}</g>'''
fin("#s_remind .rmI", wt("t4", "presentation")); fin("#s_remind .rmQ", wt("t4", "nerves")); pop("#s_remind .rmS", wt("t5", "helped"))

ep.std_note(("Avoiding work, school or people out of fear?", "Talk to a doctor or therapist. It's very treatable."), "o2")

art["outro"] = "".join(f'<g class="ou{i}"><path d="M{260 + i * 280} 380 L{170 + i * 280} 860 H{350 + i * 280} Z" fill="url(#spot)"/>{person(260 + i * 280, 820, 0.95, (CORAL, CY, MINT, AMBER, PAPER, CY)[i])}</g>' for i in range(6)) + \
    f'''<g class="ouT">{tx(960, 280, "Everyone's under their own spotlight.", 66, TXT, 800)}</g>'''
ep.A(f'tl.fromTo("#s_outro [class^=ou]:not(.ouT)", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.5, stagger: 0.25 }}, {st("outro") + 0.2});')
fin("#s_outro .ouT", wt("o3", "busy"))
ep.std_end()
ep.build()
