"""Renders thumbnail.png (1280x720) with Playwright."""
import json, subprocess
person = lambda x, y, s, c: f'<g transform="translate({x} {y}) scale({s})" fill="{c}"><circle cx="0" cy="-70" r="34"/><path d="M-56 40 V-6 a56 56 0 0 1 112 0 V40 Z"/></g>'
crowd = "".join(person(700 + i * 95, 690, 0.62, "#3a5a82") for i in range(6))
html = f"""<html><body style="margin:0"><div style="width:1280px;height:720px;position:relative;overflow:hidden;font-family:Inter,sans-serif;
 background:#050f22;background-image:linear-gradient(rgba(90,209,255,.10) 2px,transparent 2px),linear-gradient(90deg,rgba(90,209,255,.10) 2px,transparent 2px);background-size:64px 64px">
 <svg viewBox="0 0 1280 720" style="position:absolute;inset:0"><defs><radialGradient id="s" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff6d8" stop-opacity=".75"/><stop offset="1" stop-color="#fff6d8" stop-opacity="0"/></radialGradient>
 <linearGradient id="c" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff6d8" stop-opacity=".55"/><stop offset="1" stop-color="#fff6d8" stop-opacity=".05"/></linearGradient></defs>
 <path d="M950 -20 L790 640 H1110 Z" fill="url(#c)"/><ellipse cx="950" cy="630" rx="180" ry="36" fill="url(#s)"/>
 {person(950, 600, 2.1, "#ff5c7a")}{crowd}</svg>
 <div style="position:absolute;left:60px;top:90px;font-weight:900;font-size:118px;line-height:1.0;color:#fff">NOBODY<br>NOTICED<span style="color:#ffc46b">?</span></div>
 <div style="position:absolute;left:66px;top:400px;font-family:'JetBrains Mono';font-weight:800;font-size:64px;color:#7dffb2">46% → 23%</div>
 <div style="position:absolute;left:66px;top:490px;font-weight:800;font-size:40px;color:#9fc0dd">the spotlight effect</div>
</div></body></html>"""
js = "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720}});await p.setContent(%s);await p.waitForTimeout(300);await p.screenshot({path:'thumbnail.png'});await b.close();})();" % json.dumps(html)
subprocess.run(["node", "-e", js], check=True)
