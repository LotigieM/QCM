"""Génère les icônes de l'application (PNG) dans icones/."""
import sys
from PIL import Image, ImageDraw, ImageFont
out = sys.argv[1]
def icone(taille, masquable=False):
    s = 4 * taille
    im = Image.new("RGB", (s, s), "#2f4f8f")
    d = ImageDraw.Draw(im)
    m = int(s * (0.2 if masquable else 0.12))
    # carte blanche avec trois cases, la 2e cochée
    x0, y0, x1, y1 = m, m, s - m, s - m
    d.rounded_rectangle((x0, y0, x1, y1), radius=int(s * 0.08), fill="#ffffff")
    h = (y1 - y0)
    for k in range(3):
        cy = y0 + h * (0.25 + 0.25 * k)
        c = int(h * 0.075)
        bx = x0 + int((x1 - x0) * 0.16)
        d.rounded_rectangle((bx - c, cy - c, bx + c, cy + c), radius=c // 3, outline="#2f4f8f", width=max(2, c // 3),
                            fill="#2f4f8f" if k == 1 else None)
        if k == 1:
            w = max(3, c // 3)
            d.line([(bx - c * 0.55, cy), (bx - c * 0.1, cy + c * 0.5), (bx + c * 0.6, cy - c * 0.5)], fill="white", width=w, joint="curve")
        lx = bx + int(c * 2.2)
        d.rounded_rectangle((lx, cy - c * 0.35, x1 - int((x1 - x0) * 0.12) - (k == 2) * int((x1 - x0) * 0.18), cy + c * 0.35), radius=int(c * 0.35), fill="#c9d3e8" if k != 1 else "#2f4f8f")
    return im.resize((taille, taille), Image.LANCZOS)
for t in (180, 192, 512):
    icone(t).save(f"{out}/icone-{t}.png")
icone(512, True).save(f"{out}/icone-512-maskable.png")
