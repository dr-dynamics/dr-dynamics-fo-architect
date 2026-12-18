#!/usr/bin/env python3
"""Draw the icons from the Dr Dynamics logo geometry.

    python3 build/make_icon.py            plugin icon, 1024 px (plugin/.claude-plugin/icon.png)
    python3 build/make_icon.py --copilot  Microsoft 365 app icons (copilot/color.png, copilot/outline.png)

color.png: 192 x 192, full-bleed dark background, the logo inside the 120 x 120 safe area.
outline.png: 32 x 32, the logo in white on a transparent background.
"""
import sys
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
SS = 4                                  # supersampling
SPAN = 760                              # logo width and height in logo units (2 x R4)
R1, R2, R3, R4, G = 125, 225, 275, 380, 25
ORANGE, GREEN, BLUE, YELLOW, BG = (248, 104, 44), (145, 195, 2), (1, 179, 243), (255, 196, 0), (51, 51, 51)


def draw(size, span, bg, colours):
    """size: output px; span: logo width in output px; bg: RGBA background;
    colours: (top-left, bottom-left, top-right, bottom-right)."""
    n = size * SS
    c = n / 2
    u = span * SS / SPAN                # 1 logo unit in supersampled px
    img = Image.new("RGBA", (n, n), bg)
    d = ImageDraw.Draw(img)

    # Left half: two square "rings" (L shapes), top and bottom mirrored
    for sign, col in ((-1, colours[0]), (1, colours[1])):
        def r(x0, ya, x1, yb):
            y0, y1 = sorted((sign * ya, sign * yb))
            d.rectangle([c + x0 * u, c + y0 * u, c + x1 * u, c + y1 * u], fill=col)
        r(-R4, G, -R3, R4)              # outer L: vertical stroke
        r(-R4, R3, -G, R4)              # outer L: horizontal bar
        r(-R2, G, -R1, R2)              # inner L
        r(-R2, R1, -G, R2)

    # Right half: two quarter rings
    ring = Image.new("L", (n, n), 0)
    rd = ImageDraw.Draw(ring)
    for ro, ri in ((R4, R3), (R2, R1)):
        rd.ellipse([c - ro * u, c - ro * u, c + ro * u, c + ro * u], fill=255)
        rd.ellipse([c - ri * u, c - ri * u, c + ri * u, c + ri * u], fill=0)
    rd.rectangle([0, 0, c + G * u, n], fill=0)        # keep the right half, cut the gap cross
    rd.rectangle([0, c - G * u, n, c + G * u], fill=0)
    top = Image.new("L", (n, n), 0)
    ImageDraw.Draw(top).rectangle([0, 0, n, c], fill=255)
    img.paste(colours[2], mask=ImageChops.multiply(ring, top))
    img.paste(colours[3], mask=ImageChops.multiply(ring, ImageChops.invert(top)))
    return img.resize((size, size), Image.LANCZOS)


def main():
    brand = (ORANGE, BLUE, GREEN, YELLOW)
    if "--copilot" in sys.argv[1:]:
        out = ROOT / "copilot"
        draw(192, 120, BG + (255,), brand).convert("RGB").save(out / "color.png", optimize=True)
        white = ((255, 255, 255, 255),) * 4
        draw(32, 30, (255, 255, 255, 0), white).save(out / "outline.png", optimize=True)
        print("wrote copilot/color.png and copilot/outline.png")
    else:
        draw(1024, 760, BG + (255,), brand).convert("RGB").save(
            ROOT / "plugin" / ".claude-plugin" / "icon.png", optimize=True)


if __name__ == "__main__":
    main()
