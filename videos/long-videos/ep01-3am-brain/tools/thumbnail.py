"""Renders thumbnail.png (1280x720) with Playwright."""
import json, pathlib, subprocess
brain = pathlib.Path("../../../brand/src/brain.svg.part").read_text()
html = f"""<html><body style="margin:0"><div style="width:1280px;height:720px;position:relative;overflow:hidden;font-family:Inter,sans-serif;
 background:#050f22;background-image:linear-gradient(rgba(90,209,255,.10) 2px,transparent 2px),linear-gradient(90deg,rgba(90,209,255,.10) 2px,transparent 2px);background-size:64px 64px">
 <div style="position:absolute;inset:0;background:radial-gradient(circle at 72% 45%,rgba(255,92,122,.28),transparent 45%)"></div>
 <div style="position:absolute;left:60px;top:70px;font-family:'JetBrains Mono';font-weight:800;font-size:210px;color:#5ad1ff;letter-spacing:-6px;
   text-shadow:0 0 40px rgba(90,209,255,.6)">3:00</div>
 <div style="position:absolute;left:66px;top:350px;font-weight:900;font-size:92px;line-height:1.02;color:#fff">WHY IT<br><span style="color:#ff5c7a">FEELS WORSE</span></div>
 <svg viewBox="0 0 240 240" style="position:absolute;left:790px;top:120px;width:460px;height:460px">
  <circle cx="120" cy="120" r="112" fill="#0b1f3f" stroke="#ff5c7a" stroke-width="6"/>{brain.replace('r="10"','r="16"')}</svg>
</div></body></html>"""
js = "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720}});await p.setContent(%s);await p.waitForTimeout(300);await p.screenshot({path:'thumbnail.png'});await b.close();})();" % json.dumps(html)
subprocess.run(["node", "-e", js], check=True)
