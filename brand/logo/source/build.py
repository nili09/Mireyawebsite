"""Builds concept SVGs (icon, horizontal lockup, stacked lockup, favicon) and the preview page."""
import os, sys, base64
sys.path.insert(0, "/home/claude/logo")
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from marks import CONCEPTS, GOLD, BLACK

FONTS = {w: TTFont(f"/home/claude/logo/fonts/nr{w}.ttf") for w in (300, 400)}


def text_path(s, size, tracking=0.0, weight=400, italic=False):
    """Return (d, width) for text outlined, baseline at y=0, origin x=0. tracking in em."""
    f = FONTS[weight]
    gs, cmap, hmtx = f.getGlyphSet(), f.getBestCmap(), f["hmtx"]
    upm = f["head"].unitsPerEm
    k = size / upm
    pen = SVGPathPen(gs, ntos=lambda v: f"{v:.2f}".rstrip("0").rstrip("."))
    x = 0.0
    for i, ch in enumerate(s):
        gn = cmap.get(ord(ch))
        adv = hmtx[gn][0] * k
        tp = TransformPen(pen, (k, 0, 0, -k, x, 0))
        gs[gn].draw(tp)
        x += adv + (tracking * size if i < len(s) - 1 else 0)
    return pen.getCommands(), x


NAME = "MIREYA SANYA"
TAG = "COUTURE  ·  MUMBAI"


def lockup_h(inner):
    d, w = text_path(NAME, 44, 0.16, 400)
    W = 200 + 30 + w + 20
    return W, 200, f'''<g>{inner}</g>
<path transform="translate(230,112)" d="{d}" fill="{GOLD}"/>
<path transform="translate(230,{112+26})" d="{text_path(TAG, 13, 0.32, 300)[0]}" fill="{GOLD}" opacity=".75"/>'''


def lockup_v(inner):
    d, w = text_path(NAME, 40, 0.16, 400)
    t, tw = text_path(TAG, 12, 0.34, 300)
    W = max(w, 200) + 60
    return W, 330, f'''<g transform="translate({(W-200)/2},0)">{inner}</g>
<path transform="translate({(W-w)/2},262)" d="{d}" fill="{GOLD}"/>
<rect x="{W/2-20}" y="282" width="40" height="0.8" fill="{GOLD}" opacity=".6"/>
<path transform="translate({(W-tw)/2},308)" d="{t}" fill="{GOLD}" opacity=".75"/>'''


def doc(w, h, body, bg=None):
    b = f'<rect width="{w:.0f}" height="{h}" fill="{bg}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h}">{b}{body}</svg>\n'


def favicon(key, inner):
    # favicon: black rounded tile so marks with thin rings still read; drop thin outer rings
    simplified = "\n".join(l for l in inner.split("\n") if 'stroke-width="1.' not in l and 'opacity=".5"' not in l).replace('stroke-width="3.2"', 'stroke-width="7"')
    return doc(200, 200, f'<rect width="200" height="200" rx="36" fill="{BLACK}"/>'
               f'<g transform="translate(100,100) scale(1.0) translate(-100,-100)">{simplified}</g>')


def main(out):
    os.makedirs(out, exist_ok=True)
    files = {}
    for key, title, blurb, fn in CONCEPTS:
        inner = fn().replace('id="ec"', f'id="ec-{key}"').replace("url(#ec)", f"url(#ec-{key})")
        files[key] = {
            "icon": doc(200, 200, inner),
            "lockup-horizontal": doc(*lockup_h(inner)),
            "lockup-stacked": doc(*lockup_v(inner)),
            "favicon": favicon(key, inner),
        }
        for kind, svg in files[key].items():
            open(f"{out}/{key}-{kind}.svg", "w").write(svg)
    return files


if __name__ == "__main__":
    main(sys.argv[1])
