"""Build the profile README SVG assets (banner, static banner, pipeline).

All text is converted to vector paths with fontTools, so the SVGs render
identically everywhere and need no web fonts. Run from the repo root:

    python scripts/build_assets.py
"""
import glob
import io
import math
import os
import sys
import urllib.request
import zipfile

from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "assets")
CACHE = os.path.join(os.path.expanduser("~"), ".cache", "inter-font")
INTER_ZIP = "https://github.com/rsms/inter/releases/download/v4.1/Inter-4.1.zip"
NEEDED = ["Inter-SemiBold", "Inter-Medium", "Inter-Regular"]
os.makedirs(OUT, exist_ok=True)


def find_static_inter():
    """Return {name: path} for static Inter weights, downloading Inter if needed."""
    search = [CACHE, "/usr/share/fonts", "/usr/local/share/fonts",
              os.path.expanduser("~/.local/share/fonts"), os.path.expanduser("~/.fonts")]
    found = {}
    for name in NEEDED:
        for base in search:
            hits = [p for ext in ("otf", "ttf")
                    for p in glob.glob(os.path.join(base, "**", f"{name}.{ext}"), recursive=True)]
            if hits:
                found[name] = sorted(hits)[0]
                break
    if len(found) == len(NEEDED):
        return found
    print("Static Inter fonts not found locally; downloading Inter 4.1 ...", file=sys.stderr)
    os.makedirs(CACHE, exist_ok=True)
    data = urllib.request.urlopen(INTER_ZIP, timeout=60).read()
    with zipfile.ZipFile(io.BytesIO(data)) as zf:
        for member in zf.namelist():
            base = os.path.basename(member)
            if any(base in (f"{n}.otf", f"{n}.ttf") for n in NEEDED):
                with open(os.path.join(CACHE, base), "wb") as fh:
                    fh.write(zf.read(member))
    return find_static_inter_cache_only()


def find_static_inter_cache_only():
    found = {}
    for name in NEEDED:
        hits = glob.glob(os.path.join(CACHE, f"{name}.otf")) + glob.glob(os.path.join(CACHE, f"{name}.ttf"))
        if not hits:
            sys.exit(f"Could not find {name} after download; install Inter (static OTF/TTF) and retry.")
        found[name] = sorted(hits)[0]
    return found


FONTS = find_static_inter()

# Palette: Modern Engineering
NAVY_0 = "#0A1424"
NAVY_1 = "#0E1C33"
PANEL = "#112440"
BORDER = "#1F3A5F"
BLUE = "#77B7FF"
WHITE = "#F2F6FB"
GREY = "#A9B6C8"
MUTED = "#5F7189"


def _ntos(v):
    s = f"{v:.1f}"
    return s[:-2] if s.endswith(".0") else s


class Font:
    def __init__(self, name):
        self.f = TTFont(FONTS[name])
        self.gs = self.f.getGlyphSet()
        self.cmap = self.f.getBestCmap()
        self.upm = self.f["head"].unitsPerEm
        self.hmtx = self.f["hmtx"]

    def width(self, text, size, tracking=0.0):
        s = size / self.upm
        w = sum(self.hmtx[self.cmap[ord(c)]][0] * s for c in text)
        return w + tracking * max(len(text) - 1, 0)

    def path(self, text, x, y, size, tracking=0.0):
        """Return an SVG path 'd' for text with baseline at (x, y)."""
        s = size / self.upm
        pen = SVGPathPen(self.gs, ntos=_ntos)
        cx = x
        for c in text:
            g = self.cmap[ord(c)]
            tp = TransformPen(pen, (s, 0, 0, -s, cx, y))
            self.gs[g].draw(tp)
            cx += self.hmtx[g][0] * s + tracking
        return pen.getCommands()


SEMI = Font("Inter-SemiBold")
MED = Font("Inter-Medium")
REG = Font("Inter-Regular")

# ---------------------------------------------------------------- banner
W, H = 1200, 64
SIZE, TRACK = 19, 3.6
ITEMS = ["SOFTWARE DEVELOPMENT", "CLOUD & DEVOPS", "CYBERSECURITY", "DATA ENGINEERING"]
GAP = 30  # space either side of each arrow
BASE = H / 2 + SIZE * 0.36  # visually centred baseline for caps


def sequence(x0, with_trailing_arrow=True, size=None, track=None, gap=None):
    size = size or SIZE
    track = TRACK if track is None else track
    gap = gap or GAP
    base = H / 2 + size * 0.36
    """Lay out the word/arrow sequence from x0. Returns (word_d, arrow_d, end_x)."""
    words, arrows = [], []
    x = x0
    for i, item in enumerate(ITEMS):
        words.append(SEMI.path(item, x, base, size, track))
        x += SEMI.width(item, size, track)
        last = i == len(ITEMS) - 1
        if not last or with_trailing_arrow:
            x += gap
            arrows.append(SEMI.path("→", x, base, size, 0))
            x += SEMI.width("→", size) + gap
    return " ".join(words), " ".join(arrows), x


frame = f"""  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{NAVY_0}"/>
      <stop offset="1" stop-color="{NAVY_1}"/>
    </linearGradient>
    <linearGradient id="fade" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#fff" stop-opacity="0"/>
      <stop offset="0.06" stop-color="#fff" stop-opacity="1"/>
      <stop offset="0.94" stop-color="#fff" stop-opacity="1"/>
      <stop offset="1" stop-color="#fff" stop-opacity="0"/>
    </linearGradient>
    <mask id="edges" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">
      <rect width="{W}" height="{H}" fill="url(#fade)"/>
    </mask>
    <clipPath id="card"><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="12"/></clipPath>
  </defs>
  <rect x="1" y="1" width="{W-2}" height="{H-2}" rx="12" fill="url(#bg)"/>
  <rect x="1" y="1" width="{W-2}" height="{H-2}" rx="12" fill="none" stroke="{BORDER}" stroke-width="1.5"/>
  <rect x="24" y="1" width="{W-48}" height="1.5" fill="{BLUE}" opacity="0.35"/>"""

# Animated version: one sequence as a symbol, repeated enough to cover the width twice over.
w_d, a_d, seq_w = sequence(0)
seq_w = round(seq_w, 2)
copies = math.ceil(W / seq_w) + 2
speed = 38  # px per second, slow and calm
dur = round(seq_w / speed, 2)
uses = "\n".join(
    f'      <use xlink:href="#seq" x="{round(i * seq_w, 2)}"/>' for i in range(copies)
)
banner = f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t">
  <title id="t">Software Development, Cloud &amp; DevOps, Cybersecurity, Data Engineering</title>
  <style>
    .track {{ animation: scroll {dur}s linear infinite; }}
    @keyframes scroll {{ from {{ transform: translateX(0); }} to {{ transform: translateX(-{seq_w}px); }} }}
    @media (prefers-reduced-motion: reduce) {{ .track {{ animation: none; }} }}
  </style>
{frame}
  <defs>
    <g id="seq">
      <path fill="{WHITE}" d="{w_d}"/>
      <path fill="{BLUE}" d="{a_d}"/>
    </g>
  </defs>
  <g clip-path="url(#card)">
    <g mask="url(#edges)">
      <g transform="translate(64 0)">
        <g class="track">
{uses}
        </g>
      </g>
    </g>
  </g>
</svg>
"""
with open(os.path.join(OUT, "banner.svg"), "w") as fh:
    fh.write(banner)

# Static fallback: centred, no trailing arrow, no animation.
ST = dict(with_trailing_arrow=False, size=16, track=2.6, gap=22)
_, _, static_w = sequence(0, **ST)
w_d, a_d, _ = sequence((W - static_w) / 2, **ST)
static = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t">
  <title id="t">Software Development, Cloud &amp; DevOps, Cybersecurity, Data Engineering</title>
{frame}
  <path fill="{WHITE}" d="{w_d}"/>
  <path fill="{BLUE}" d="{a_d}"/>
</svg>
"""
with open(os.path.join(OUT, "banner-static.svg"), "w") as fh:
    fh.write(static)
print(f"banner: sequence {seq_w}px, {copies} copies, {dur}s loop; static width {static_w:.0f}px of {W}")

# ---------------------------------------------------------------- pipeline
PW, PH = 900, 352
CW, CH, GX = 180, 104, 34  # card size, horizontal gap
MX = (PW - (4 * CW + 3 * GX)) / 2
ROW_Y = [46, 208]
STAGES = [
    ("01", "CODE & TEST", ["FastAPI · PostgreSQL", "Ruff · pytest"]),
    ("02", "SECURITY SCAN", ["Trivy image scan", "Gitleaks secrets"]),
    ("03", "BUILD", ["Docker", "Amazon ECR"]),
    ("04", "PROVISION", ["Terraform", "VPC · EC2 · IAM · S3"]),
    ("05", "DEPLOY", ["GitHub OIDC · SSM", "Helm on k3s"]),
    ("06", "OBSERVE", ["Prometheus · Grafana", "Alertmanager → Discord"]),
    ("07", "RECOVER", ["Helm auto-rollback", "S3 backup + restore"]),
    ("08", "PRACTISE FAILURE", ["Failure simulations", "Documented drills"]),
]
# Row 1 left->right (01-04); row 2 right->left (05-08) so the flow snakes.
pos = []
for i in range(4):
    pos.append((MX + i * (CW + GX), ROW_Y[0]))
for i in range(4):
    pos.append((MX + (3 - i) * (CW + GX), ROW_Y[1]))

cards, texts_white, texts_grey, texts_blue = [], [], [], []
for (num, title, lines), (x, y) in zip(STAGES, pos):
    cards.append(
        f'  <rect x="{x:.1f}" y="{y}" width="{CW}" height="{CH}" rx="10" fill="{PANEL}" stroke="{BORDER}" stroke-width="1.2"/>'
    )
    px = x + 16
    texts_blue.append(MED.path(num, px, y + 26, 11.5, 1.2))
    texts_white.append(SEMI.path(title, px, y + 48, 13, 0.8))
    assert SEMI.width(title, 13, 0.8) < CW - 28, title
    for ln in lines: assert REG.width(ln, 12.5, 0.1) < CW - 28, ln
    for j, ln in enumerate(lines):
        texts_grey.append(REG.path(ln, px, y + 70 + j * 18, 12.5, 0.1))

connectors = []
# Horizontal connectors within each row.
for a, b in [(0, 1), (1, 2), (2, 3)]:
    x1, y1 = pos[a][0] + CW, pos[a][1] + CH / 2
    x2 = pos[b][0]
    connectors.append(f"M{x1 + 6:.1f} {y1} H{x2 - 8:.1f}")
for a, b in [(4, 5), (5, 6), (6, 7)]:
    x1, y1 = pos[a][0], pos[a][1] + CH / 2
    x2 = pos[b][0] + CW
    connectors.append(f"M{x1 - 6:.1f} {y1} H{x2 + 8:.1f}")
# Turn from 04 down to 05 (same column).
x = pos[3][0] + CW / 2
connectors.append(f"M{x:.1f} {ROW_Y[0] + CH + 6} V{ROW_Y[1] - 8}")
# Feedback loop from 08 back up to 01 (same column, dashed separately).
fx = pos[0][0] + CW / 2
feedback = f"M{fx:.1f} {ROW_Y[1] - 6} V{ROW_Y[0] + CH + 8}"


def arrowhead(x, y, direction):
    s = 5.5
    if direction == "right":
        return f"M{x - s:.1f} {y - s} L{x:.1f} {y} L{x - s:.1f} {y + s}"
    if direction == "left":
        return f"M{x + s:.1f} {y - s} L{x:.1f} {y} L{x + s:.1f} {y + s}"
    if direction == "down":
        return f"M{x - s:.1f} {y - s} L{x:.1f} {y} L{x + s:.1f} {y - s}"
    return f"M{x - s:.1f} {y + s} L{x:.1f} {y} L{x + s:.1f} {y + s}"


heads = []
for a, b in [(0, 1), (1, 2), (2, 3)]:
    heads.append(arrowhead(pos[b][0] - 7, pos[b][1] + CH / 2, "right"))
for a, b in [(4, 5), (5, 6), (6, 7)]:
    heads.append(arrowhead(pos[b][0] + CW + 7, pos[b][1] + CH / 2, "left"))
heads.append(arrowhead(pos[3][0] + CW / 2, ROW_Y[1] - 7, "down"))
fb_head = arrowhead(fx, ROW_Y[0] + CH + 7, "up")

mid_y = (ROW_Y[0] + CH + ROW_Y[1]) / 2
fb_label = REG.path("feedback loop", fx + 12, mid_y + 4, 11.5, 0.6)
row_labels = [
    MED.path("SHIP", MX, ROW_Y[0] - 12, 10.5, 2.4),
    MED.path("RUN", MX, ROW_Y[1] + CH + 22, 10.5, 2.4),
]

pipeline = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {PW} {PH}" width="{PW}" height="{PH}" role="img" aria-labelledby="pt">
  <title id="pt">Delivery loop: code and test, security scan, build, provision, deploy, observe, recover, practise failure, then feed back into code.</title>
  <style>
    .flow {{ stroke-dasharray: 4 6; animation: flow 1.6s linear infinite; }}
    @keyframes flow {{ to {{ stroke-dashoffset: -20; }} }}
    @media (prefers-reduced-motion: reduce) {{ .flow {{ animation: none; }} }}
  </style>
  <defs>
    <linearGradient id="pbg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{NAVY_0}"/>
      <stop offset="1" stop-color="{NAVY_1}"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="{PW-2}" height="{PH-2}" rx="14" fill="url(#pbg)" stroke="{BORDER}" stroke-width="1.5"/>
  <path fill="{MUTED}" d="{' '.join(row_labels)}"/>
  <path d="{' '.join(connectors)}" fill="none" stroke="{BLUE}" stroke-opacity="0.55" stroke-width="1.6"/>
  <path class="flow" d="{' '.join(connectors)}" fill="none" stroke="{BLUE}" stroke-width="1.6"/>
  <path d="{' '.join(heads)}" fill="none" stroke="{BLUE}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="{feedback}" fill="none" stroke="{MUTED}" stroke-width="1.4" stroke-dasharray="3 5"/>
  <path d="{fb_head}" fill="none" stroke="{MUTED}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/>
  <path fill="{MUTED}" d="{fb_label}"/>
{chr(10).join(cards)}
  <path fill="{BLUE}" d="{' '.join(texts_blue)}"/>
  <path fill="{WHITE}" d="{' '.join(texts_white)}"/>
  <path fill="{GREY}" d="{' '.join(texts_grey)}"/>
</svg>
"""
with open(os.path.join(OUT, "pipeline.svg"), "w") as fh:
    fh.write(pipeline)

for n in ("banner.svg", "banner-static.svg", "pipeline.svg"):
    print(n, os.path.getsize(os.path.join(OUT, n)) // 1024, "KB")
