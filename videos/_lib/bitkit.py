"""Shared builder for "Bit by Bit" long-form episodes (16:9, blueprint style).

An episode's tools/build.py does:
    import sys; sys.path.insert(0, "../../_lib"); from bitkit import *
    ep = Ep(title="...", num=2, hook_end="same", sections={...})
    ep.art["scene"] = "<svg markup>"          # one entry per scene in tools/script.json
    ep.fin(".x", ep.wt("h1", "word"))          # animations, cued to words
    ep.build()
Timing comes from audio_meta.json (per-line voice files); writes index.html, captions.srt and
tools/scene_times.json. Standard scenes (title, bit cards, recap, try, note, end) have helpers.
"""
import json, math

W, H = 1920, 1080
NAVY, DEEP, CY, MINT, CORAL, TXT, MUT, AMBER, PAPER, INK = "#0b1f3f", "#06142b", "#5ad1ff", "#7dffb2", "#ff5c7a", "#eaf6ff", "#9fc0dd", "#ffc46b", "#f4f0e6", "#14233d"
PANEL, LINE = "#10294f", "#2a4a78"
MONO, SANS = "JetBrains Mono", "Inter"


def tx(x, y, s, size=40, fill=TXT, weight=700, font=SANS, anchor="middle", cls="", ls_=0, extra=""):
    c = f' class="{cls}"' if cls else ""
    return f'<text{c} x="{x}" y="{y}" font-family="{font}" font-weight="{weight}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" letter-spacing="{ls_}" {extra}>{s}</text>'


def card(x, y, w, h, fill=PANEL, stroke=CY, rx=22, cls="", sw=4):
    c = f' class="{cls}"' if cls else ""
    return f'<rect{c} x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def g(cls, inner, extra=""):
    return f'<g class="{cls}" {extra}>{inner}</g>'


def person(x, y, s=1, col=PAPER, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<g{c}><g transform="translate({x} {y}) scale({s})" fill="{col}"><circle cx="0" cy="-70" r="34"/><path d="M-56 40 V-6 a56 56 0 0 1 112 0 V40 Z"/></g></g>'


def study(x, y, w, kicker, cite, venue, line=None, h=None):
    h = h or (300 if line else 240)
    out = card(x, y, w, h) + tx(x + 40, y + 70, kicker, 30, MINT, 700, MONO, "start", ls_=4) + tx(x + 40, y + 140, cite, 50, TXT, 800, anchor="start") + tx(x + 40, y + 192, venue, 34, MUT, 600, anchor="start")
    if line:
        out += tx(x + 40, y + 256, line, 34, TXT, 600, anchor="start")
    return out


def stamp(cx, cy, text, col=CORAL, w=620, size=70, rot=-6):
    return f'<g transform="translate({cx} {cy}) rotate({rot})"><rect x="{-w / 2}" y="-62" width="{w}" height="124" rx="16" fill="none" stroke="{col}" stroke-width="10"/>{tx(0, size * 0.36, text, size, col, 800, MONO, ls_=6)}</g>'


def pill(cx, cy, text, col=MINT, w=420, filled=True, size=34):
    fill = col if filled else "none"
    return f'<rect x="{cx - w / 2}" y="{cy - 38}" width="{w}" height="76" rx="38" fill="{fill}" stroke="{col}" stroke-width="4"/>' + tx(cx, cy + size * 0.36, text, size, DEEP if filled else col, 800, MONO)


class Ep:
    def __init__(self, title, num, hook_end, sections, end_line="o4"):
        self.S = json.load(open("tools/script.json"))
        meta = {v["id"]: v for v in json.load(open("audio_meta.json"))["voices"]}
        self.title, self.num, self.sections, self.end_line = title, num, sections, end_line
        GAP_LINE, GAP_SCENE, TITLE_LEN, END_HOLD = 0.35, 0.8, 3.4, 4.5
        self.L, order, t, prev = {}, [], 0.4, None
        for x in self.S:
            if prev and x["scene"] != prev:
                t += GAP_SCENE - GAP_LINE
                if prev == hook_end:
                    t += TITLE_LEN
            if x["scene"] != prev:
                order.append((x["scene"], round(t - (0 if prev is None else 0.3), 2)))
            d = meta[x["id"]]["duration_s"]
            self.L[x["id"]] = dict(start=round(t, 3), dur=d, text=x["text"], scene=x["scene"], path=meta[x["id"]]["path"])
            t += d + GAP_LINE
            prev = x["scene"]
        self.TOTAL = round(t + END_HOLD, 2)
        last_hook = [k for k, v in self.L.items() if v["scene"] == hook_end][-1]
        title_at = round(self.L[last_hook]["start"] + self.L[last_hook]["dur"] + 0.45, 2)
        names = [s for s, _ in order]
        order.insert(names.index(hook_end) + 1, ("title", title_at))
        order[0] = (order[0][0], 0)
        self.SC = {}
        for i, (sid, s) in enumerate(order):
            e = self.TOTAL if i == len(order) - 1 else order[i + 1][1]
            self.SC[sid] = dict(s=s, d=round(e - s, 2))
        self.art, self.a, self.fx, self.dark = {}, [], [], set()

    # ---- timing ----
    def st(self, sid):
        return self.SC[sid]["s"]

    def ls(self, lid):
        return self.L[lid]["start"]

    def le(self, lid):
        return self.L[lid]["start"] + self.L[lid]["dur"]

    def wt(self, lid, needle, occ=0):
        l = self.L[lid]; words = l["text"].split(); tot = sum(len(w) + 1 for w in words); s = l["start"]; hits = []
        for w in words:
            if needle.lower() in w.lower():
                hits.append(round(s, 2))
            s += l["dur"] * (len(w) + 1) / tot
        if len(hits) <= occ:
            raise KeyError(f"{needle!r} not in {lid}: {l['text']}")
        return hits[occ]

    def sec(self, sid):
        return self.SC[sid]["d"]

    # ---- animation ----
    def A(self, js):
        self.a.append(js)

    def fin(self, sel, at, dy=40, d=0.5):
        self.A(f'tl.fromTo("{sel}", {{ opacity: 0, y: {dy} }}, {{ opacity: 1, y: 0, duration: {d}, ease: "power3.out" }}, {round(at, 2)});')

    def fx_in(self, sel, at, dx=-60, d=0.5):
        self.A(f'tl.fromTo("{sel}", {{ opacity: 0, x: {dx} }}, {{ opacity: 1, x: 0, duration: {d}, ease: "power3.out" }}, {round(at, 2)});')

    def pop(self, sel, at, d=0.45, sound=False):
        self.A(f'tl.fromTo("{sel}", {{ scale: 0, opacity: 0, transformOrigin: "50% 50%" }}, {{ scale: 1, opacity: 1, transformOrigin: "50% 50%", duration: {d}, ease: "back.out(2.2)" }}, {round(at, 2)});')
        if sound:
            self.sfx("pop", at, 0.4)

    def slam(self, sel, at):
        self.A(f'tl.fromTo("{sel}", {{ scale: 2.2, opacity: 0, transformOrigin: "50% 50%" }}, {{ scale: 1, opacity: 1, transformOrigin: "50% 50%", duration: 0.3, ease: "power4.in" }}, {round(at, 2)});')
        self.sfx("snap", at + 0.25, 0.4)

    def draw(self, sel, at, d=1.0, ease="power1.inOut"):
        self.A(f'tl.fromTo("{sel}", {{ strokeDashoffset: 1 }}, {{ strokeDashoffset: 0, duration: {d}, ease: "{ease}" }}, {round(at, 2)});')

    def grow(self, sel, at, d=0.7, axis="Y", origin="50% 100%"):
        self.A(f'tl.fromTo("{sel}", {{ scale{axis}: 0, transformOrigin: "{origin}" }}, {{ scale{axis}: 1, transformOrigin: "{origin}", duration: {d}, ease: "power2.out" }}, {round(at, 2)});')

    def dim(self, sel, at, to=0.25, d=0.4):
        self.A(f'tl.to("{sel}", {{ opacity: {to}, duration: {d} }}, {round(at, 2)});')

    def count(self, el_id, at, v0, v1, d, suffix="", prefix=""):
        n = len(self.a)
        self.A(f'const c{n} = {{ v: {v0} }}; tl.fromTo(c{n}, {{ v: {v0} }}, {{ v: {v1}, duration: {d}, ease: "power2.out", onUpdate: () => {{ document.getElementById("{el_id}").textContent = "{prefix}" + Math.round(c{n}.v) + "{suffix}"; }} }}, {round(at, 2)});')

    # ---- sound ----
    FXD = {"click": 0.035, "whoosh": 0.4, "pop": 0.11, "snap": 0.12, "ding": 0.9, "tick": 0.02}

    def sfx(self, name, at, vol):
        self.fx.append((name, round(at, 2), vol))

    # ---- standard scenes ----
    def std_title(self):
        self.art["title"] = f'''<g class="tLogo"><image href="assets/logo.svg" x="810" y="190" width="300" height="300"/></g>
  <g class="tName">{tx(960, 640, self.title, 130, TXT, 800, ls_=-3)}</g>
  <g class="tSub">{tx(960, 730, f"BIT BY BIT  ·  EPISODE {self.num}", 40, MINT, 700, MONO, ls_=8)}</g>
  <path class="tRule" d="M560 790 H1360" stroke="{CY}" stroke-width="4" pathLength="1" stroke-dasharray="1"/>'''
        s = self.st("title")
        self.pop("#s_title .tLogo", s + 0.1, 0.6); self.fin("#s_title .tName", s + 0.5); self.fin("#s_title .tSub", s + 0.9); self.draw("#s_title .tRule", s + 1.0, 0.8)
        self.sfx("ding", s + 0.15, 0.3)

    def std_bitcard(self, sid, n, line1, line2, lid):
        self.art[sid] = f'''<g class="kN">{tx(960, 430, f"BIT {n:02d}", 150, CY, 800, MONO, ls_=10)}</g>
  <path class="kRule" d="M520 500 H1400 M520 480 V520 M1400 480 V520" stroke="{MINT}" stroke-width="5" fill="none" pathLength="1" stroke-dasharray="1"/>
  <g class="kT1">{tx(960, 640, line1, 80, TXT, 800)}</g><g class="kT2">{tx(960, 750, line2, 80, CY, 800)}</g>'''
        s = self.st(sid)
        self.pop(f"#s_{sid} .kN", s + 0.1, 0.5); self.draw(f"#s_{sid} .kRule", s + 0.3, 0.7)
        self.fin(f"#s_{sid} .kT1", self.ls(lid) + 0.8); self.fin(f"#s_{sid} .kT2", self.ls(lid) + self.L[lid]["dur"] * 0.6)
        self.sfx("snap", s + 0.42, 0.35)

    def std_recap(self, items, lid, cues):
        self.art["recap"] = "".join(f'<g class="rc{i}"><circle cx="300" cy="{330 + i * 200}" r="56" fill="{c}"/>{tx(300, 352 + i * 200, str(i + 1), 56, DEEP, 800, MONO)}{tx(400, 350 + i * 200, s, 58, TXT, 800, anchor="start")}</g>' for i, (s, c) in enumerate(items))
        for i, w in enumerate(cues):
            self.fin(f"#s_recap .rc{i}", self.wt(lid, w) - 0.2, 0)

    def std_try(self, lid="t1"):
        self.art["try"] = f'''<g class="tyA">{tx(960, 470, "ONE THING", 150, MINT, 800, MONO, ls_=6)}</g><g class="tyB">{tx(960, 640, "to try today", 110, TXT, 800)}</g>'''
        self.pop("#s_try .tyA", self.st("try") + 0.15); self.fin("#s_try .tyB", self.wt(lid, "try"))

    def std_note(self, lines, cue_lid):
        """lines: two short lines shown under the header after cue_lid starts."""
        self.art["note"] = f'''<g class="nt">{card(260, 200, 1400, 700, PANEL, AMBER)}
  {tx(960, 310, "ONE HONEST NOTE", 44, AMBER, 800, MONO, ls_=6)}{tx(960, 420, "This is education,", 72, TXT, 800)}{tx(960, 510, "not therapy.", 72, TXT, 800)}</g>
  <g class="nt2">{tx(960, 640, lines[0], 46, TXT, 700)}{tx(960, 710, lines[1], 46, MINT, 800)}{tx(960, 820, "Links &amp; crisis lines in the description ↓", 36, MUT, 600)}</g>'''
        self.fin("#s_note .nt", self.st("note") + 0.2); self.fin("#s_note .nt2", self.ls(cue_lid))

    def std_end(self):
        self.art["end"] = f'''<g class="eL"><image href="assets/logo.svg" x="810" y="170" width="300" height="300"/></g>
  <g class="eN">{tx(960, 600, "The Mind Blueprint", 110, TXT, 800, ls_=-2)}{tx(960, 680, "Psychology, explained bit by bit.", 46, MINT, 600)}</g>
  <g class="eS">{tx(960, 820, "Sources in the description", 40, MUT, 700, MONO)}</g>'''
        self.pop("#s_end .eL", self.st("end") + 0.1, 0.6); self.fin("#s_end .eN", self.st("end") + 0.5); self.fin("#s_end .eS", self.wt(self.end_line, "Sources"))

    # ---- output ----
    def header(self, sec):
        pills = ""
        if sec:
            for i in (1, 2, 3):
                on = sec == i; done = sec > i
                fill = CY if on else (MINT if done else "none"); col = DEEP if (on or done) else MUT
                pills += f'<g transform="translate({1500 + (i - 1) * 118} 74)"><rect x="-50" y="-26" width="100" height="52" rx="26" fill="{fill}" stroke="{CY if on else (MINT if done else MUT)}" stroke-width="3"/>{tx(0, 11, f"BIT {i}", 28, col, 700, MONO)}</g>'
        return f'''<svg class="hdr" viewBox="0 0 {W} 150"><image href="assets/logo.svg" x="90" y="38" width="72" height="72"/>
      {tx(184, 86, "THE MIND BLUEPRINT", 28, MUT, 700, MONO, "start", ls_=4)}{pills}</svg>'''

    def build(self):
        missing = [s for s in self.SC if s not in self.art]
        assert not missing, f"scenes without art: {missing}"
        DEFS = f'''<defs><linearGradient id="dawn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#16325c"/><stop offset="0.65" stop-color="#7a5a7a"/><stop offset="1" stop-color="#e59a5c"/></linearGradient>
  <radialGradient id="spot" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#fff6d8" stop-opacity="0.55"/><stop offset="1" stop-color="#fff6d8" stop-opacity="0"/></radialGradient></defs>'''
        intro = []
        for sid in self.SC:  # every scene eases in, then slowly pushes in
            intro.append(f'tl.fromTo("#s_{sid} .stage", {{ opacity: 0, scale: 1.03, transformOrigin: "50% 50%" }}, {{ opacity: 1, scale: 1, duration: 0.45, ease: "power2.out" }}, {self.st(sid)});')
            intro.append(f'tl.to("#s_{sid} .stage", {{ scale: 1.045, transformOrigin: "50% 55%", duration: {round(self.sec(sid) - 0.45, 2)}, ease: "none" }}, {round(self.st(sid) + 0.45, 2)});')
        audio = [f'    <audio id="vo_{k}" class="clip" src="{v["path"]}" data-start="{v["start"]}" data-duration="{round(v["dur"], 3)}" data-track-index="4"></audio>' for k, v in self.L.items()]
        fx = [("whoosh", max(0, s["s"] - 0.05), 0.22) for s in self.SC.values() if s["s"] > 0] + self.fx
        used = set()
        for i, (name, at, vol) in enumerate(sorted(fx, key=lambda f: f[1])):
            while (name, at) in used:
                at = round(at + 0.07, 2)
            used.add((name, at))
            audio.append(f'    <audio id="fx{i}" class="clip" src="assets/sfx_{name}.wav" data-start="{at}" data-duration="{self.FXD[name]}" data-track-index="{6 + i % 3}" data-volume="{vol}"></audio>')

        def scene_div(sid):
            s = self.SC[sid]
            return f'''      <div id="s_{sid}" class="clip scene{" darkbg" if sid in self.dark else ""}" data-start="{s["s"]}" data-duration="{s["d"]}" data-track-index="1">
        {self.header(self.sections.get(sid, 0))}
        <svg class="stage" viewBox="0 0 {W} {H}">{DEFS}{self.art[sid]}</svg>
      </div>'''
        js = "\n".join("      " + x for x in intro + self.a).lstrip()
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
    <div id="root" data-composition-id="main" data-start="0" data-duration="{self.TOTAL}" data-width="{W}" data-height="{H}">
{chr(10).join(scene_div(s) for s in self.SC)}
    </div>
{chr(10).join(audio)}
    <audio id="music" class="clip" src="assets/music_bed.wav" data-start="0" data-duration="{self.TOTAL}" data-track-index="5" data-volume="0.16" data-fade-in="1.0" data-fade-out="3.0"></audio>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      {js}
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
"""
        open("index.html", "w").write(html)

        def ts(x):
            h, r = divmod(x, 3600); m, s = divmod(r, 60)
            return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s % 1) * 1000)) % 1000:03d}"
        with open("captions.srt", "w") as f:
            for i, (k, v) in enumerate(self.L.items(), 1):
                f.write(f"{i}\n{ts(v['start'])} --> {ts(v['start'] + v['dur'])}\n{v['text']}\n\n")
        json.dump({k: v["s"] for k, v in self.SC.items()}, open("tools/scene_times.json", "w"), indent=1)
        print("TOTAL", self.TOTAL, "scenes", len(self.SC))
