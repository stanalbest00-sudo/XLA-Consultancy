"""Build the print-ready XLA Consultancy business card (vector PDF, 2 pages: front, back).

- Trim size 90 x 55 mm, 3 mm bleed on every side (page is 96 x 61 mm; TrimBox/BleedBox are set).
- All text is live, embedded Montserrat (SIL OFL, see brand/fonts).
- Logo comes from brand/xla-logo.svg (traced vector). House line art is drawn as vector lines.
- Colours are RGB; the print shop converts to CMYK (orange #f58222, charcoal #131e22).

Run: python3 brand/business-card/build_card.py
"""
import re
from pathlib import Path
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor

HERE = Path(__file__).resolve().parent
BRAND = HERE.parent
OUT = HERE / "xla-business-card-print.pdf"

TRIM_W, TRIM_H, BLEED = 90.0, 55.0, 3.0
PAGE_W, PAGE_H = TRIM_W + 2 * BLEED, TRIM_H + 2 * BLEED

IVORY_BG = HexColor("#f9f2e8")
CHARCOAL = HexColor("#131e22")
INK = HexColor("#121b1d")
ORANGE = HexColor("#f58222")
TEXT_ON_DARK = HexColor("#f7f3ea")
MUTED_ON_DARK = HexColor("#d9d6cf")

for name, f in {"Mont": "400-normal", "Mont-Med": "500-normal", "Mont-Semi": "600-normal",
                "Mont-Bold": "700-normal", "Mont-Ital": "500-italic"}.items():
    pdfmetrics.registerFont(TTFont(name, str(BRAND / "fonts" / f"Montserrat-{f}.ttf")))


def fit(font, text, width_mm):
    """Font size (pt) at which `text` is `width_mm` wide."""
    return width_mm * mm / pdfmetrics.stringWidth(text, font, 1)


# ---------------------------------------------------------------- logo
def load_logo():
    svg = (BRAND / "xla-logo.svg").read_text()
    vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', svg).group(1).split()]
    paths = {m.group(1): m.group(2) for m in re.finditer(r'<path id="([^"]+)"[^>]*? d="([^"]+)"', svg)}
    return vb[2], vb[3], paths


def build_path(c, d):
    p = c.beginPath()
    for cmd, args in re.findall(r"([MLCZ])([^MLCZ]*)", d):
        n = [float(v) for v in re.findall(r"-?\d+\.?\d*", args)]
        if cmd == "M":
            p.moveTo(*n)
        elif cmd == "L":
            p.lineTo(*n)
        elif cmd == "C":
            p.curveTo(*n)
        else:
            p.close()
    return p


def draw_logo(c, x_mm, top_mm, width_mm):
    """Draw the logo with its left edge at x_mm and its top at top_mm (card coordinates, top-left origin)."""
    lw, lh, paths = load_logo()
    k = width_mm * mm / lw
    c.saveState()
    c.translate((BLEED + x_mm) * mm, (PAGE_H - BLEED - top_mm) * mm)
    c.scale(k, -k)
    c.setFillColor(ORANGE)
    c.drawPath(build_path(c, paths["orange"]), stroke=0, fill=1, fillMode=1)
    # glass panes: even-odd clip + diagonal gradient
    c.saveState()
    c.clipPath(build_path(c, paths["glass-panes"]), stroke=0, fill=0, fillMode=1)
    c.linearGradient(lw * .34, 0, lw * .42, lh * .5,
                     (HexColor("#8d9395"), HexColor("#dcdfdf"), HexColor("#a7acac")), (0, .55, 1))
    c.restoreState()
    c.setFillColor(INK)
    c.drawPath(build_path(c, paths["ink"]), stroke=0, fill=1, fillMode=1)
    c.restoreState()
    return width_mm * lh / lw


# ---------------------------------------------------------------- helpers
def Y(top_mm):
    """Card top-left y (mm) -> PDF y (points)."""
    return (PAGE_H - BLEED - top_mm) * mm


def X(left_mm):
    return (BLEED + left_mm) * mm


def text(c, font, size, x_mm, base_mm, s, color=TEXT_ON_DARK):
    c.setFont(font, size)
    c.setFillColor(color)
    c.drawString(X(x_mm), Y(base_mm), s)


def marks(c):
    c.setTrimBox((BLEED * mm, BLEED * mm, (BLEED + TRIM_W) * mm, (BLEED + TRIM_H) * mm))
    c.setBleedBox((0, 0, PAGE_W * mm, PAGE_H * mm))
    c.setCropBox((0, 0, PAGE_W * mm, PAGE_H * mm))


# ---------------------------------------------------------------- front
def front(c):
    c.setFillColor(IVORY_BG)
    c.rect(0, 0, PAGE_W * mm, PAGE_H * mm, stroke=0, fill=1)
    logo_w = 67.0
    logo_h = logo_w * 367 / 1224
    tag = "Clarity at every stage."
    tag_size = fit("Mont-Ital", tag, 42.0)
    gap = 5.2
    block = logo_h + gap + tag_size * 0.72 / mm   # logo + gap + cap-height of tagline
    top = (TRIM_H - block) / 2 - 0.4
    draw_logo(c, (TRIM_W - logo_w) / 2, top, logo_w)
    tw = pdfmetrics.stringWidth(tag, "Mont-Ital", tag_size) / mm
    text(c, "Mont-Ital", tag_size, (TRIM_W - tw) / 2, top + logo_h + gap + tag_size * 0.72 / mm, tag, INK)
    marks(c)


# ---------------------------------------------------------------- back
# House line art, measured from the approved card (crop coordinates), converted to card mm.
_NATIVE_PX_PER_MM, _CARD_LEFT, _CARD_TOP, _CARD_H_SRC = 10.93, 26.5, 656.0, 51.0


def _mm(cx, cy):
    nx, ny = 825 + cx / 3, 677 + cy / 3
    return (nx - _CARD_LEFT) / _NATIVE_PX_PER_MM, (ny - _CARD_TOP) / _NATIVE_PX_PER_MM * (TRIM_H / _CARD_H_SRC)


def house_lines(c):
    R, B = 556, 1608   # right trim edge and bottom trim edge in crop coordinates
    segs = [
        ((70, 385), (R, 68)),     # roof top edge
        ((70, 385), (70, 470)),   # roof end
        ((70, 470), (220, 517)),  # roof soffit
        ((70, 470), (R, 195)),    # roof underside
        ((222, 395), (222, 745)), # column
        ((248, 415), (R, 243)),   # window head
        ((248, 415), (248, 735)), # inner frame
        ((348, 362), (348, 690)), # mullion
        ((480, 290), (480, 637)), # mullion
        ((187, 760), (R, 612)),   # slab top
        ((190, 845), (R, 712)),   # slab underside
        ((187, 760), (187, B)),   # wall edge
        ((278, 870), (R, 930)),   # door head
        ((278, 870), (278, B)),   # door jamb
    ]
    c.saveState()
    c.setStrokeColor(TEXT_ON_DARK)
    c.setLineWidth(0.5)
    c.setLineCap(1)
    c.setLineJoin(1)
    for (ax, ay), (bx, by) in segs:
        x1, y1 = _mm(ax, ay)
        x2, y2 = _mm(bx, by)
        if bx == R and ax != bx:            # run on into the bleed
            slope = (y2 - y1) / (x2 - x1)
            x2, y2 = x2 + BLEED, y2 + slope * BLEED
        if by == B and ay != by:
            y2 += BLEED
        c.line(X(x1), Y(y1), X(x2), Y(y2))
    c.restoreState()


def back(c):
    c.setFillColor(CHARCOAL)
    c.rect(0, 0, PAGE_W * mm, PAGE_H * mm, stroke=0, fill=1)
    house_lines(c)
    x = 5.8
    s = "XLA Consultancy"
    text(c, "Mont-Semi", fit("Mont-Semi", s, 49.5), x, 8.6, s)
    s = "Construction & property consultancy"
    text(c, "Mont", fit("Mont", s, 55.0), x, 12.6, s, MUTED_ON_DARK)
    services = ["Bill of Quantities", "Contract Agreement", "Property Evaluation",
                "Project Supervision", "Procurement Management"]
    size = fit("Mont-Semi", "Procurement Management", 41.5)
    for i, s in enumerate(services):
        text(c, "Mont-Semi", size, x, 18.0 + i * 3.75, s)
    c.setStrokeColor(ORANGE)
    c.setLineWidth(0.9)
    c.line(X(5.6), Y(37.3), X(70.5), Y(37.3))
    s = "+248 2546838"
    text(c, "Mont-Bold", fit("Mont-Bold", s, 31.0), x, 43.0, s)
    s = "xla.consultancy@yahoo.com"
    text(c, "Mont-Semi", fit("Mont-Semi", s, 51.5), x, 47.3, s)
    s = "Seychelles"
    text(c, "Mont", fit("Mont", s, 15.5), x, 51.0, s, MUTED_ON_DARK)
    marks(c)


def main():
    c = canvas.Canvas(str(OUT), pagesize=(PAGE_W * mm, PAGE_H * mm), initialFontName="Mont")
    c.setTitle("XLA Consultancy business card (print-ready, 90 x 55 mm + 3 mm bleed)")
    c.setAuthor("XLA Consultancy")
    front(c)
    c.showPage()
    back(c)
    c.showPage()
    c.save()
    print("wrote", OUT)


if __name__ == "__main__":
    main()
