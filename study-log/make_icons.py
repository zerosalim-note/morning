#!/usr/bin/env python3
"""Generate app icons (a little bookshelf with finished drill books) for おうち学習・終わったドリル図書館."""
from PIL import Image, ImageDraw

S = 1024
BG = "#E8CDA1"
BOARD = "#BC8649"
BOARD_EDGE = "#ECCF9F"
LABEL = "#FFF7E4"
LABEL_INK = "#C9A87A"
BOOKS = [
    # (x0, y0, x1, y1, cover, label_inset)
    (238, 318, 392, 742, "#2E63A8"),
    (420, 268, 592, 742, "#B9452F"),
    (620, 356, 760, 742, "#23705F"),
]
STAR = "#B87408"


def draw_scene(scale=1.0, bg_full=True):
    img = Image.new("RGB", (S, S), BG)
    d = ImageDraw.Draw(img)

    def P(v):
        # scale around the centre
        return int(S / 2 + (v - S / 2) * scale)

    def R(x0, y0, x1, y1, **kw):
        d.rounded_rectangle([P(x0), P(y0), P(x1), P(y1)], **kw)

    # shelf board
    d.rectangle([P(196), P(742), P(828), P(792)], fill=BOARD)
    d.rectangle([P(196), P(742), P(828), P(754)], fill=BOARD_EDGE)

    for (x0, y0, x1, y1, cover) in BOOKS:
        # body
        R(x0, y0, x1, y1, radius=P(18) - 10, fill=cover)
        # spine stripe on the left
        d.rectangle([P(x0), P(y0 + 12), P(x0 + 26), P(y1 - 6)], fill=cover)
        d.rounded_rectangle([P(x0), P(y0), P(x0 + 30), P(y1)], radius=P(14) - 8, fill=tuple(max(0, c - 28) for c in tuple(int(cover[i:i + 2], 16) for i in (1, 3, 5))))
        # paper label
        lx0, lx1 = x0 + 52, x1 - 26
        ly0, ly1 = y0 + 52, y0 + 232 if y1 - y0 > 420 else y0 + 200
        R(lx0, ly0, lx1, ly1, radius=P(14) - 8, fill=LABEL)
        # lines on label
        lw = int((lx1 - lx0) * 0.62)
        for i, yy in enumerate((ly0 + 54, ly0 + 98, ly0 + 142)):
            if yy < ly1 - 26:
                d.rounded_rectangle([P(lx0 + 22), P(yy), P(lx0 + 22 + (lw if i < 2 else lw * 0.6)), P(yy + 16)],
                                    radius=P(8) - 4, fill=LABEL_INK)
        # little star on the second book
        if cover == "#B9452F":
            cx, cy, r = P((lx0 + lx1) / 2 + 10), P(y1 - 110), P(48) - 24
            pts = []
            import math
            for k in range(10):
                ang = -math.pi / 2 + k * math.pi / 5
                rr = r if k % 2 == 0 else r * 0.45
                pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
            d.polygon(pts, fill=STAR)
    return img


def main():
    base = draw_scene(1.0)
    base.resize((512, 512), Image.LANCZOS).save("icon-512.png")
    base.resize((192, 192), Image.LANCZOS).save("icon-192.png")
    base.resize((180, 180), Image.LANCZOS).save("icon-180.png")
    draw_scene(0.76).resize((512, 512), Image.LANCZOS).save("icon-512-maskable.png")
    print("icons written")


if __name__ == "__main__":
    main()
