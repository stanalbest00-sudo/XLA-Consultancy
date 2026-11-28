"""Trace the high-resolution XLA logo into a clean vector SVG (brand/xla-logo.svg).

Source: handoff/generated_images/exec-*.png (2171x724 RGBA). Output layers:
orange crossbar, grey glass panes (gradient), black artwork (even-odd).
Run: python3 brand/trace_logo.py
"""
import glob
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter
import potrace

ROOT = Path(__file__).resolve().parent.parent
SRC = glob.glob(str(ROOT / "handoff/generated_images/exec-*.png"))[0]
UP = 2  # trace at 2x for smoother curves

im = Image.open(SRC).convert("RGBA")
bbox = im.getchannel("A").point(lambda v: 255 if v > 40 else 0).getbbox()
im = im.crop(bbox)
W, H = im.size
im = im.resize((W * UP, H * UP), Image.LANCZOS)
a = np.asarray(im).astype(float)
rgb, alpha = a[..., :3], a[..., 3] / 255
lum = rgb @ np.array([.299, .587, .114])

orange = (rgb[..., 0] > 190) & (rgb[..., 1] > 80) & (rgb[..., 1] < 190) & (rgb[..., 2] < 120) & (alpha > .5)
ink = (1 - lum / 255) * alpha            # 1 = black
ink = np.asarray(Image.fromarray((ink * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(2.2))) / 255
dark = (ink > .5) & ~orange
grey_raw = (alpha > .5) & (lum > 115) & (lum < 245) & ~orange
g = Image.fromarray((grey_raw * 255).astype("uint8"))
g = g.filter(ImageFilter.MinFilter(9)).filter(ImageFilter.MaxFilter(9))   # open: drop thin anti-alias rings
g = g.filter(ImageFilter.MaxFilter(7))                                   # tuck under the black frame
grey = np.asarray(g) > 127
o = Image.fromarray((orange * 255).astype("uint8")).filter(ImageFilter.MaxFilter(5))
orange = np.asarray(o) > 127


def trace(mask, turd=40):
    bm = potrace.Bitmap(~mask)  # potracer traces the False pixels
    return bm.trace(turdsize=turd, turnpolicy=potrace.POTRACE_TURNPOLICY_MINORITY,
                    alphamax=0.55, opticurve=True, opttolerance=1.2)


def svg_d(plist):
    s = 1 / UP
    out = []
    for c in plist:
        p = c.start_point
        out.append(f"M{p.x*s:.2f},{p.y*s:.2f}")
        for seg in c.segments:
            if seg.is_corner:
                out.append(f"L{seg.c.x*s:.2f},{seg.c.y*s:.2f}L{seg.end_point.x*s:.2f},{seg.end_point.y*s:.2f}")
            else:
                out.append(f"C{seg.c1.x*s:.2f},{seg.c1.y*s:.2f},{seg.c2.x*s:.2f},{seg.c2.y*s:.2f},{seg.end_point.x*s:.2f},{seg.end_point.y*s:.2f}")
        out.append("Z")
    return "".join(out)


d_dark, d_grey, d_orange = svg_d(trace(dark)), svg_d(trace(grey, 400)), svg_d(trace(orange, 20))
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="XLA Consultancy">
<defs><linearGradient id="glass" gradientUnits="userSpaceOnUse" x1="{W*.34:.0f}" y1="0" x2="{W*.42:.0f}" y2="{H*.5:.0f}">
<stop offset="0" stop-color="#8d9395"/><stop offset=".55" stop-color="#dcdfdf"/><stop offset="1" stop-color="#a7acac"/></linearGradient></defs>
<path id="orange" fill="#f58222" fill-rule="evenodd" d="{d_orange}"/>
<path id="glass-panes" fill="url(#glass)" fill-rule="evenodd" d="{d_grey}"/>
<path id="ink" fill="#121b1d" fill-rule="evenodd" d="{d_dark}"/>
</svg>
'''
(ROOT / "brand/xla-logo.svg").write_text(svg)
print("logo size", W, H, "bytes", len(svg), "dark curves", d_dark.count("M"), "grey", d_grey.count("M"), "orange", d_orange.count("M"))
