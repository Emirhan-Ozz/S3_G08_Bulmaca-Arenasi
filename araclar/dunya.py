"""Arena 3 için piksel amblemi, oyun taşları ve 30 ayrı manzara."""

import sys
from pathlib import Path
from random import Random

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "kod"))
from modeller.katalog import KATALOG

OUT = ROOT / "kod/art"
ink = "#110f29"
cream = "#fff4c2"
mint = "#61f5ca"
gold = "#ffce58"
violet = "#9e77ff"
red = "#ff597c"


def badge(i):
    im = Image.new("RGBA", (64, 64))
    d = ImageDraw.Draw(im)

    def box(x, y, a, b, c):
        d.rectangle((x, y, a, b), c, ink, 2)
        d.line((x + 3, y + 3, a - 3, y + 3), cream, 2)

    if i in (20, 22, 23, 28):
        for j in range(9):
            x, y = 5 + j % 3 * 18, 5 + j // 3 * 18
            color = [gold, mint, violet][(j + j // 3) % 3]
            if i == 23:
                color = ink if j in (1, 3, 8) else cream
            if i == 28:
                color = red if j in (1, 2, 4, 6, 8) else "#554096"
            box(x, y, x + 17, y + 17, color)
            if i == 20:
                d.line((x + 5, y + 10, x + 12, y + 10), ink, 2)
                if j % 2:
                    d.line((x + 9, y + 7, x + 9, y + 13), ink, 2)
            if i == 22:
                d.line((x + 6, y + 6, x + 11, y + 10, x + 6, y + 13), ink, 2)
            if i == 23:
                d.rectangle((x + 7, y + 7, x + 10, y + 13), ink)
    elif i == 21:
        for x, y in [(17, 4), (3, 30), (31, 30)]:
            box(x, y, x + 28, y + 28, gold)
            for a in (6, 22):
                d.line((x + a, y + 6, x + 28 - a, y + 22), "#ac501f", 4)
    elif i == 24:
        for j in range(3):
            box(23, 40 + 5 * j, 42, 46 + 5 * j, violet)
        d.ellipse((11, 3, 54, 45), gold, ink, 3)
        d.arc((18, 10, 47, 39), 180, 270, cream, 4)
        d.line((29, 44, 25, 27, 32, 32, 40, 27, 36, 44), ink, 3)
    elif i == 25:
        for j in range(3):
            d.ellipse((4, 23 - j * 6, 60, 57 - j * 6), ["#2997db", gold, mint][j], ink, 2)
        box(30, 8, 34, 32, cream)
        box(32, 4, 51, 17, red)
    elif i == 26:
        d.line((4, 50, 46, 50, 46, 10, 7, 10), ink, 10)
        d.line((4, 50, 46, 50, 46, 10, 7, 10), red, 6)
        for x, y, k in [(46, 50, -1), (46, 10, 1)]:
            d.line((x - 10, y - k * 9, x + 10, y + k * 9), ink, 9)
            d.line((x - 10, y - k * 9, x + 10, y + k * 9), mint, 4)
    elif i == 27:
        for r in range(3):
            for j in range(r + 1):
                x, y = 23 + 18 * j - 9 * r, 6 + 17 * r
                box(x, y, x + 18, y + 17, [gold, red, violet][r])
    elif i == 29:
        d.line((33, 34, 55, 56), ink, 14)
        d.line((33, 34, 55, 56), gold, 8)
        d.ellipse((5, 3, 47, 45), mint, ink, 3)
        d.ellipse((12, 10, 40, 38), "#2e346b", ink, 2)
        d.arc((17, 15, 35, 33), 180, 285, cream, 3)
    return im


def logo():
    im = Image.new("RGBA", (32, 32))
    d = ImageDraw.Draw(im)
    for j, c in enumerate([mint, violet, gold, red]):
        x, y = 2 + 14 * (j % 2), 2 + j // 2 * 14
        d.rounded_rectangle((x, y, x + 13, y + 13), 3, fill=c, outline=ink)
        d.line((x + 3, y + 2, x + 10, y + 2), cream)
    d.polygon([(16, 5), (19, 13), (27, 16), (19, 19), (16, 27), (13, 19), (5, 16), (13, 13)], ink)
    d.polygon(
        [(16, 10), (18, 14), (22, 16), (18, 18), (16, 22), (14, 18), (10, 16), (14, 14)], cream
    )
    im.save(OUT / "logo.png")
    im.resize((256, 256), 0).save(
        OUT / "arena.ico", sizes=[(s, s) for s in (16, 32, 48, 64, 128, 256)]
    )


def dunya(i):
    r = Random(1942 + i)
    w, h = 186, 74
    col = bytes.fromhex(KATALOG[i].renk[1:])

    def c(v):
        return tuple(int(a * v) for a in col)

    im = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(im)
    for j in range(h):
        d.line((0, j, w, j), c(0.18 + 0.63 * j / h))
    x = r.choice([39, 144])
    d.ellipse((x - 16, 14, x + 16, 46), c(0.9))
    for j in range(54):
        a, b = r.randrange(w), r.randrange(40)
        d.point((a, b), cream)
        if not j % 13:
            d.line((a - 2, b, a + 2, b), cream)
            d.line((a, b - 2, a, b + 2), cream)
    for level in range(2):
        for j in range(-15, w, 18):
            top = r.randint(26, 48) + level * 13
            if i % 3 == 0:
                d.polygon([(j - 24, h), (j, top), (j + 36, h)], c(0.38 - level * 0.2))
                d.polygon([(j, top), (j + 36, h), (j + 5, h)], c(0.27 - level * 0.17))
            elif i % 3 == 1:
                d.rectangle((j, top, j + 17, h), c(0.38 - level * 0.2))
                for yy in range(top + 4, h, 6):
                    for xx in range(j + 3, j + 16, 5):
                        if r.random() < 0.3:
                            d.rectangle((xx, yy, xx + 1, yy + 2), c(0.84))
            else:
                for b in range(4):
                    t = top + b * 7
                    d.polygon(
                        [(j, t), (j - 10 - b, t + 14), (j + 10 + b, t + 14)], c(0.43 - level * 0.24)
                    )
    d.rectangle((0, 66, w, 74), c(0.12))
    for j in range(16):
        x = r.randrange(w)
        d.rectangle((x, 65 - r.randrange(12), x + 5, 73), c(0.12))
    im.save(OUT / f"world{i}.png")


if __name__ == "__main__":
    logo()
    for j in range(30):
        dunya(j)
        if j >= 20:
            badge(j).save(OUT / f"game{j}.png")
