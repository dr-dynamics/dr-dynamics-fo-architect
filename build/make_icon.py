#!/usr/bin/env python3
"""Draw the plugin icon (1024 px) from the Dr Dynamics logo geometry. Run: python3 build/make_icon.py"""
from pathlib import Path
from PIL import Image, ImageDraw
SS = 4                      # supersampling
N = 1024 * SS
C = N / 2
u = SS                      # 1 unit = 1 px at 1024
R1, R2, R3, R4, G = 125*u, 225*u, 275*u, 380*u, 25*u
ORANGE, GREEN, BLUE, YELLOW, BG = (248,104,44), (145,195,2), (1,179,243), (255,196,0), (51,51,51)

img = Image.new("RGB", (N, N), BG)
d = ImageDraw.Draw(img)

def rect(x0, y0, x1, y1, col):
    d.rectangle([C + x0, C + y0, C + x1, C + y1], fill=col)

# Left half: two square "rings" (L shapes), top orange, bottom blue (mirror)
for sign, col in ((-1, ORANGE), (1, BLUE)):
    def r(x0, ya, x1, yb):
        y0, y1 = sorted((sign * ya, sign * yb))
        rect(x0, y0, x1, y1, col)
    # outer L
    r(-R4, G, -R3, R4)          # vertical stroke
    r(-R4, R3, -G, R4)          # horizontal bar
    # inner L
    r(-R2, G, -R1, R2)
    r(-R2, R1, -G, R2)

# Right half: two quarter rings, top green, bottom yellow
ring = Image.new("L", (N, N), 0)
rd = ImageDraw.Draw(ring)
for ro, ri in ((R4, R3), (R2, R1)):
    rd.ellipse([C - ro, C - ro, C + ro, C + ro], fill=255)
    rd.ellipse([C - ri, C - ri, C + ri, C + ri], fill=0)
# keep right half only, cut the gap cross
rd.rectangle([0, 0, C + G, N], fill=0)
rd.rectangle([0, C - G, N, C + G], fill=0)
top = Image.new("L", (N, N), 0); ImageDraw.Draw(top).rectangle([0, 0, N, C], fill=255)
from PIL import ImageChops
img.paste(GREEN, mask=ImageChops.multiply(ring, top))
img.paste(YELLOW, mask=ImageChops.multiply(ring, ImageChops.invert(top)))

out = img.resize((1024, 1024), Image.LANCZOS)
out.save(str(Path(__file__).resolve().parent.parent / "plugin" / ".claude-plugin" / "icon.png"), optimize=True)
