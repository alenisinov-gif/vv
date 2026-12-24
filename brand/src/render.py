"""Render brand assets (avatar, banner) from HTML to PNG with Playwright.
Usage: python3 render.py  -> writes ../out/*.png"""
import pathlib, subprocess, json
here = pathlib.Path(__file__).parent
brain = (here / "brain.svg.part").read_text()
GRID = """background-color:#0b1f3f;
 background-image:linear-gradient(rgba(90,209,255,.16) 2px,transparent 2px),linear-gradient(90deg,rgba(90,209,255,.16) 2px,transparent 2px),
 linear-gradient(rgba(90,209,255,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(90,209,255,.07) 1px,transparent 1px);
 background-size:{big}px {big}px,{big}px {big}px,{small}px {small}px,{small}px {small}px;"""
FONT = "font-family:'Inter',sans-serif;"

avatar = f"""<html><body style="margin:0"><div style="width:800px;height:800px;{GRID.format(big=100,small=25)}
 position:relative;overflow:hidden">
 <div style="position:absolute;inset:0;background:radial-gradient(circle at 50% 50%,rgba(90,209,255,.18),transparent 60%)"></div>
 <svg viewBox="0 0 240 240" style="position:absolute;left:130px;top:110px;width:540px;height:540px">{brain}</svg>
</div></body></html>"""

banner = f"""<html><body style="margin:0"><div style="width:2560px;height:1440px;{GRID.format(big=128,small=32)}
 position:relative;overflow:hidden;{FONT}">
 <div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 50%,rgba(90,209,255,.16),transparent 55%)"></div>
 <!-- decorative dimension lines outside the safe area (shown only on TV) -->
 <svg width="2560" height="1440" style="position:absolute;inset:0" stroke="#5ad1ff" stroke-opacity=".35" stroke-width="3" fill="none">
  <path d="M507 440 V1000 M2053 440 V1000"/><path d="M507 470 H2053" stroke-dasharray="14 12"/>
  <circle cx="300" cy="300" r="120"/><path d="M180 300 H420 M300 180 V420"/>
  <rect x="2120" y="1040" width="260" height="180" rx="12"/><path d="M2120 1130 H2380"/>
 </svg>
 <!-- safe area 1546x423 centred: x 507-2053, y 508-931 -->
 <div style="position:absolute;left:507px;top:508px;width:1546px;height:423px;display:flex;align-items:center;justify-content:center;gap:56px">
  <svg viewBox="0 0 240 240" style="width:300px;height:300px;flex:none">
   <rect x="6" y="6" width="228" height="228" rx="48" fill="#0b1f3f" stroke="#5ad1ff" stroke-width="8"/>{brain}</svg>
  <div style="color:#eaf6ff">
   <div style="font-size:118px;font-weight:800;letter-spacing:-3px;line-height:1;white-space:nowrap">The Mind <span style="color:#5ad1ff">Blueprint</span></div>
   <div style="font-size:60px;font-weight:500;margin-top:30px;color:#b9d6ee">Psychology, explained <span style="color:#7dffb2">bit by bit.</span></div>
  </div>
 </div>
</div></body></html>"""

out = here.parent / "out"
pages = {"avatar-800.png": (avatar, 800, 800), "youtube-banner-2560x1440.png": (banner, 2560, 1440)}
# safe-area preview: banner with the mobile crop marked
preview = banner.replace("</div></body>", '<div style="position:absolute;left:507px;top:508px;width:1546px;height:423px;outline:6px dashed #ff5c7a"></div></div></body>', 1)
pages["banner-safe-area-preview.png"] = (preview, 2560, 1440)
js = "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();for(const [f,h,w,ht] of %s){const p=await b.newPage({viewport:{width:w,height:ht}});await p.setContent(h);await p.waitForTimeout(300);await p.screenshot({path:f});await p.close();}await b.close();})();" % json.dumps([[str(out/f), h, w, ht] for f,(h,w,ht) in pages.items()])
subprocess.run(["node", "-e", js], check=True)
print("wrote", list(pages))
