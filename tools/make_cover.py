#!/usr/bin/env python3
"""Reel cover (1080x1920 JPEG) for @si_dunyosi.

Usage:
  python3 tools/make_cover.py OUT.jpg --lesson 02 --line1 "Instagramni" --line2 "Claude'ga ulash" [--accent 2] [--tag "3 qadam"]

--accent  which title line (1 or 2) gets the cyan-green gradient (default 2).
Text stays inside the centre 3:4 area (y 240-1680), which is what the profile grid shows.
Needs: rsvg-convert, Pillow.
"""
import argparse, html, subprocess, tempfile, os
from PIL import Image

p = argparse.ArgumentParser()
p.add_argument("out"); p.add_argument("--lesson", required=True)
p.add_argument("--line1", required=True); p.add_argument("--line2", default="")
p.add_argument("--accent", type=int, default=2); p.add_argument("--tag", default="")
a = p.parse_args()
e = lambda s: html.escape(s, quote=False)

def size_for(txt):  # keep each line inside ~880px
    return max(84, min(150, int(880 / (0.64 * max(1, len(txt))))))

lines = [l for l in (a.line1, a.line2) if l]
s1 = min(size_for(l) for l in lines)
y0 = 960 - (len(lines) - 1) * s1 * 0.6
tspans = ""
for i, l in enumerate(lines):
    fill = "url(#ac)" if (i + 1) == a.accent else "#FFFFFF"
    tspans += f'<text x="90" y="{y0 + i * s1 * 1.12:.0f}" font-family="Montserrat" font-weight="800" font-size="{s1}" letter-spacing="-2" fill="{fill}">{e(l)}</text>'
tag = ""
if a.tag:
    tag = (f'<rect x="90" y="{y0 + len(lines) * s1 * 1.12 + 10:.0f}" width="{60 + len(a.tag) * 26}" height="86" rx="43" fill="rgba(255,255,255,.10)" stroke="rgba(255,255,255,.2)" stroke-width="2"/>'
           f'<text x="{90 + 30}" y="{y0 + len(lines) * s1 * 1.12 + 68:.0f}" font-family="Inter" font-weight="700" font-size="40" fill="#fff">{e(a.tag)}</text>')
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">
<defs>
<linearGradient id="ac" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#22D3EE"/><stop offset="1" stop-color="#34D399"/></linearGradient>
<radialGradient id="g1" cx="25%" cy="22%" r="70%"><stop offset="0" stop-color="#7C5CFF" stop-opacity=".55"/><stop offset="1" stop-color="#7C5CFF" stop-opacity="0"/></radialGradient>
<radialGradient id="g2" cx="85%" cy="78%" r="65%"><stop offset="0" stop-color="#22D3EE" stop-opacity=".38"/><stop offset="1" stop-color="#22D3EE" stop-opacity="0"/></radialGradient>
<pattern id="dots" width="54" height="54" patternUnits="userSpaceOnUse"><circle cx="27" cy="27" r="2.2" fill="#fff" fill-opacity=".08"/></pattern>
</defs>
<rect width="1080" height="1920" fill="#070A18"/><rect width="1080" height="1920" fill="url(#g1)"/><rect width="1080" height="1920" fill="url(#g2)"/>
<rect width="1080" height="1920" fill="url(#dots)"/>
<rect x="90" y="330" width="150" height="150" rx="44" fill="url(#ac)"/>
<text x="165" y="430" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="52" fill="#04222b">&lt;/&gt;</text>
<text x="270" y="385" font-family="Inter" font-weight="700" font-size="34" letter-spacing="6" fill="rgba(255,255,255,.6)">IT DUNYOSI</text>
<text x="270" y="442" font-family="Montserrat" font-weight="800" font-size="52" fill="#fff">{e(a.lesson)}-DARS</text>
{tspans}{tag}
</svg>'''
d = tempfile.mkdtemp()
svgp, pngp = os.path.join(d, "c.svg"), os.path.join(d, "c.png")
open(svgp, "w").write(svg)
subprocess.run(["rsvg-convert", "-w", "1080", "-h", "1920", svgp, "-o", pngp], check=True)
Image.open(pngp).convert("RGB").save(a.out, "JPEG", quality=93)
print("saved", a.out)
