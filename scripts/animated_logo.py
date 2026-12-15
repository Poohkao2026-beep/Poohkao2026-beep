"""Builds .github/brand/logo-animated.svg from assets/poohkao-logo.svg.

GitHub shows README images as <img>, which loads no web fonts and runs no
scripts. So the wordmark is drawn as outlines from Plus Jakarta Sans, and the
motion is CSS inside the SVG: the ring and pulse line draw in, a light runs
along the line, and the cycle repeats. Readers who ask for reduced motion get
the still logo. Colours follow GitHub's light or dark theme.

Run: python3 scripts/animated_logo.py path/to/PlusJakartaSans.ttf
"""
import os, re, sys
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "assets", "poohkao-logo.svg")
OUT = os.path.join(ROOT, ".github", "brand", "logo-animated.svg")


def outline(font_path, wght, runs, x, y, size, spacing):
    f = instantiateVariableFont(TTFont(font_path), {"wght": wght})
    gs, cmap, upm = f.getGlyphSet(), f.getBestCmap(), f["head"].unitsPerEm
    k = size / upm
    out = []
    for text, cls in runs:
        pen = SVGPathPen(gs)
        for ch in text:
            g = cmap[ord(ch)]
            gs[g].draw(TransformPen(pen, (k, 0, 0, -k, x, y)))
            x += gs[g].width * k + spacing
        out.append(f'<path class="{cls}" d="{pen.getCommands()}"/>')
    return "".join(out)


STYLE = """<style>
.oo{fill:#0E9384}.t{fill:#1f2a28}.s{fill:#5f6f6b}
@media (prefers-color-scheme:dark){.oo{fill:#4FD1C5}.t{fill:#eff7f6}.s{fill:#acbfbe}}
.rg{fill:none;stroke-width:6;stroke-linecap:round;stroke-dasharray:1;animation:ring 9s cubic-bezier(.4,0,.2,1) infinite}
.rt{fill:none;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:1;animation:trace 9s cubic-bezier(.5,0,.2,1) infinite}
.pl{fill:none;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:.07 2;opacity:0;animation:pl 3s 1.8s ease-in-out infinite}
@keyframes ring{0%{stroke-dashoffset:1}16%,90%{stroke-dashoffset:0}100%{stroke-dashoffset:-1}}
@keyframes trace{0%,4%{stroke-dashoffset:1}22%,88%{stroke-dashoffset:0}100%{stroke-dashoffset:-1}}
@keyframes pl{0%{opacity:0;stroke-dashoffset:.07}10%{opacity:1}70%{opacity:1;stroke-dashoffset:-1}76%,100%{opacity:0;stroke-dashoffset:-1}}
@media (prefers-reduced-motion:reduce){.rg,.rt{animation:none;stroke-dashoffset:0}.pl{display:none}}
</style>"""


def main(font):
    s = open(SRC).read()
    s = re.sub(r"<metadata>[\s\S]*?</metadata>", "", s)
    body = s[s.index("</style>") + len("</style>"):s.rindex("</svg>")]
    body = re.sub(r"<text[\s\S]*?</text>", "", body)
    body = body.replace('class="l1"', "").replace('class="l2"', "")
    word = outline(font, 800, [("p", "t"), ("oo", "oo"), ("hkao", "t")], 220, 118, 72, -4.5)
    sub = outline(font, 500, [(".platforms", "s")], 224, 154, 26, -.6)
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 200" width="640" height="200" '
           'role="img" aria-label="poohkao.platforms">' + STYLE + body.strip() + word + sub + "</svg>")
    open(OUT, "w").write(svg)
    print(OUT, len(svg))


if __name__ == "__main__":
    main(sys.argv[1])
