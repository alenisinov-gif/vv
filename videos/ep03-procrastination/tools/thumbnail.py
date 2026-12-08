"""Renders thumbnail.png (1280x720) with Playwright."""
import json, subprocess
html = """<html><body style="margin:0"><div style="width:1280px;height:720px;position:relative;overflow:hidden;font-family:Inter,sans-serif;
 background:#050f22;background-image:linear-gradient(rgba(90,209,255,.10) 2px,transparent 2px),linear-gradient(90deg,rgba(90,209,255,.10) 2px,transparent 2px);background-size:64px 64px">
 <div style="position:absolute;inset:0;background:radial-gradient(circle at 76% 50%,rgba(125,255,178,.22),transparent 45%)"></div>
 <div style="position:absolute;left:60px;top:80px;font-weight:900;font-size:150px;line-height:1;color:#ff5c7a;letter-spacing:-3px">
   <span style="position:relative">LAZY<span style="position:absolute;left:-10px;right:-10px;top:50%;height:18px;background:#fff;transform:rotate(-8deg)"></span></span></div>
 <div style="position:absolute;left:66px;top:270px;font-weight:900;font-size:86px;line-height:1.05;color:#fff">IT'S A<br><span style="color:#7dffb2">FEELING.</span></div>
 <div style="position:absolute;left:66px;top:520px;font-family:'JetBrains Mono';font-weight:800;font-size:40px;color:#9fc0dd">why you procrastinate</div>
 <svg viewBox="0 0 400 400" style="position:absolute;left:800px;top:150px;width:420px;height:420px">
  <path d="M90 40 H260 L320 100 V370 H90 Z" fill="#f4f0e6"/><path d="M260 40 V100 H320" fill="#d8d1bf"/>
  <g stroke="#c9c2b0" stroke-width="12"><line x1="120" x2="290" y1="170" y2="170"/><line x1="120" x2="290" y1="220" y2="220"/><line x1="120" x2="240" y1="270" y2="270"/></g>
  <text x="205" y="130" font-family="JetBrains Mono" font-weight="800" font-size="30" fill="#14233d" text-anchor="middle">TODO</text>
  <circle cx="300" cy="330" r="70" fill="#ff5c7a"/><text x="300" y="345" font-family="JetBrains Mono" font-weight="900" font-size="44" fill="#06142b" text-anchor="middle">11PM</text></svg>
</div></body></html>"""
js = "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720}});await p.setContent(%s);await p.waitForTimeout(300);await p.screenshot({path:'thumbnail.png'});await b.close();})();" % json.dumps(html)
subprocess.run(["node", "-e", js], check=True)
