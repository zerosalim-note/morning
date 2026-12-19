#!/usr/bin/env python3
"""Generate the app icons (warm smiling sun) for あさルーティン."""
import math
from PIL import Image, ImageDraw

S = 1024
BG = "#FFF1DC"
RAY = "#F7B25C"
SUN = "#FFD37A"
SUN_LINE = "#F9BE6B"
INK = "#5A4638"
BLUSH = (255, 169, 169, 170)


def make(scale=1.0):
    img = Image.new("RGB", (S, S), BG)
    d = ImageDraw.Draw(img, "RGBA")
    cx = cy = S // 2
    sun_r = int(220 * scale)
    ray_w = int(34 * scale)

    # rays
    r1 = int(292 * scale)
    r2 = int(370 * scale)
    for i in range(12):
        a = math.radians(i * 30)
        x1, y1 = cx + r1 * math.sin(a), cy - r1 * math.cos(a)
        x2, y2 = cx + r2 * math.sin(a), cy - r2 * math.cos(a)
        d.line([(x1, y1), (x2, y2)], fill=RAY, width=ray_w)
        cap = ray_w / 2
        for (px, py) in ((x1, y1), (x2, y2)):
            d.ellipse([px - cap, py - cap, px + cap, py + cap], fill=RAY)

    # sun body
    d.ellipse([cx - sun_r, cy - sun_r, cx + sun_r, cy + sun_r], fill=SUN,
              outline=SUN_LINE, width=int(14 * scale))

    # eyes
    e_r = int(22 * scale)
    for ex in (cx - int(72 * scale), cx + int(72 * scale)):
        ey = cy - int(28 * scale)
        d.ellipse([ex - e_r, ey - e_r, ex + e_r, ey + e_r], fill=INK)

    # blush
    b_r = int(30 * scale)
    for bx in (cx - int(122 * scale), cx + int(122 * scale)):
        by = cy + int(30 * scale)
        d.ellipse([bx - b_r, by - b_r, bx + b_r, by + b_r], fill=BLUSH)

    # smile (arc)
    mw = int(22 * scale)
    box = [cx - int(62 * scale), cy + int(4 * scale), cx + int(62 * scale), cy + int(92 * scale)]
    d.arc(box, start=18, end=162, fill=INK, width=mw)
    for ang in (18, 162):
        a = math.radians(ang)
        rxm = (box[2] - box[0]) / 2
        rym = (box[3] - box[1]) / 2
        mx = (box[0] + box[2]) / 2 + rxm * math.cos(a)
        my = (box[1] + box[3]) / 2 + rym * math.sin(a)
        cap = mw / 2
        d.ellipse([mx - cap, my - cap, mx + cap, my + cap], fill=INK)
    return img


def main():
    base = make(1.0).resize((512, 512), Image.LANCZOS)
    base.save("icon-512.png")
    base.resize((192, 192), Image.LANCZOS).save("icon-192.png")
    base.resize((180, 180), Image.LANCZOS).save("icon-180.png")
    make(0.74).resize((512, 512), Image.LANCZOS).save("icon-512-maskable.png")
    print("icons written")


if __name__ == "__main__":
    main()
