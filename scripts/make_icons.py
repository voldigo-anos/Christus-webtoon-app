#!/usr/bin/env python3
"""Dekline le logo en icônes Android (launcher, round, foreground adaptatif)."""
from PIL import Image, ImageDraw, ImageOps
import os

SRC = "/home/z/my-project/work/logo_raw.png"
RES = "/home/z/my-project/work/apk_decoded/res"

im = Image.open(SRC).convert("RGBA")
# recadrage carré déterminé par histogramme (l'auto-bbox est trompé par l'ombre douce)
icon = im.crop((114, 121, 911, 904))
side = min(icon.size)
icon = icon.resize((side, side), Image.LANCZOS)
print("icon:", icon.size)

# rayon des coins du carré arrondi (~22%)
def rounded_mask(size, radius_ratio):
    m = Image.new("L", (size, size), 0)
    d = ImageDraw.Draw(m)
    r = int(size * radius_ratio)
    d.rounded_rectangle([0, 0, size - 1, size - 1], radius=r, fill=255)
    return m

def circle_fill(icon, size):
    """Icône dans un disque : coins remplis avec la couleur du bord (bleu marine)."""
    out = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    edge = icon.resize((size, size), Image.LANCZOS)
    px = edge.getpixel((size // 2, int(size * 0.02)))
    base = Image.new("RGBA", (size, size), (px[0], px[1], px[2], 255))
    base.paste(edge, (0, 0), edge)
    mask = Image.new("L", (size, size), 0)
    d = ImageDraw.Draw(mask)
    d.ellipse([0, 0, size - 1, size - 1], fill=255)
    out.paste(base, (0, 0), mask)
    return out

DENSITIES = {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}
FG = {"mdpi": 108, "hdpi": 162, "xhdpi": 216, "xxhdpi": 324, "xxxhdpi": 432}

for dpi, size in DENSITIES.items():
    d = f"{RES}/mipmap-{dpi}"
    # launcher (carré arrondi, coins transparents)
    sq = icon.resize((size, size), Image.LANCZOS)
    sq.putalpha(rounded_mask(size, 0.22))
    sq.save(f"{d}/ic_launcher.webp", "WEBP", lossless=True)
    # round (disque)
    circle_fill(icon, size).save(f"{d}/ic_launcher_round.webp", "WEBP", lossless=True)

for dpi, size in FG.items():
    d = f"{RES}/mipmap-{dpi}"
    canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    inner = int(size * 0.66)
    fg = icon.resize((inner, inner), Image.LANCZOS)
    fg.putalpha(rounded_mask(inner, 0.22))
    off = (size - inner) // 2
    canvas.paste(fg, (off, off), fg)
    canvas.save(f"{d}/ic_launcher_foreground.webp", "WEBP", lossless=True)

print("Icônes écrites.")
for dpi in DENSITIES:
    for f in ["ic_launcher", "ic_launcher_round", "ic_launcher_foreground"]:
        p = f"{RES}/mipmap-{dpi}/{f}.webp"
        im2 = Image.open(p)
        assert im2.size[0] > 0
print("Vérification OK.")
