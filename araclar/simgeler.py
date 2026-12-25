"""İkinci oyun seçkisi için piksel simgeler."""

from pathlib import Path

from PIL import Image, ImageDraw

out = Path(__file__).resolve().parents[1] / "kod" / "art"
k = "#171335"
p = ["#ff687c", "#83cfff", "#ffda5f", "#68f2bc", "#bea3ff", "#fff1d1"]
for i in range(9, 20):
    im = Image.new("RGBA", (60, 60))
    d = ImageDraw.Draw(im)

    def kutu(x, y, w, h, c, d=d):
        d.rounded_rectangle((x, y, x + w, y + h + 2), 3, fill=k)
        d.rectangle((x + 2, y + 2, x + w - 2, y + h - 1), fill=p[c])
        d.line((x + 3, y + 3, x + w - 3, y + 3), "#fff7d1")

    def daire(x, y, r, c, d=d):
        d.ellipse((x - r, y - r, x + r, y + r), p[c], k, 2)
        d.rectangle((x - r // 2, y - r // 2, x - r // 2 + 3, y - r // 2 + 2), "white")

    if i in (9, 10):
        for j in range(9):
            x, y = 4 + j % 3 * 17, 4 + j // 3 * 17
            kutu(
                x,
                y,
                17,
                16,
                ([4, 4, 4, 4, 5, 5, 4, 5, 5] if i == 9 else [3, 2, 4, 5, 3, 2, 3, 3, 3])[j],
            )
            if i == 9 and j in (0, 1, 2, 3, 6):
                d.line((x + 3, y + 3, x + 14, y + 14), k, 2)
            else:
                glyph = (
                    ("111001111100111" if j % 2 else "010110010010111")
                    if i == 9
                    else ["010101111101101", "111010010010010", "010101101101010"][j % 3]
                )
                for n, b in enumerate(glyph):
                    if b == "1":
                        a = x + 6 + n % 3 * 2
                        z = y + 3 + n // 3 * 2
                        d.rectangle((a, z, a + 1, z + 1), k)
    if i == 11:
        for w, c in [(24, k), (18, p[1]), (8, p[3])]:
            d.line([(16, 51), (16, 19), (49, 19)], c, w)
        kutu(2, 39, 28, 12, 3)
        kutu(39, 5, 12, 28, 3)
    if i == 12:
        for pts, c in [
            ([(4, 4), (55, 4), (30, 30)], 2),
            ([(4, 4), (4, 55), (30, 30)], 1),
            ([(4, 55), (30, 30), (55, 55)], 0),
            ([(55, 4), (30, 30), (55, 55)], 3),
        ]:
            d.polygon(pts, p[c], k, 3)
        d.line((18, 42, 42, 42, 42, 18), k, 3)
    if i == 13:
        kutu(6, 4, 48, 49, 4)
        for j in range(6):
            daire(18 + 24 * (j % 2), 14 + j // 2 * 15, 7, [0, 3, 1, 5, 2, 0][j])
    if i == 14:
        for a in [(3, 4, 27, 14, 2), (33, 4, 21, 32, 1), (3, 21, 27, 15, 0), (3, 39, 51, 14, 3)]:
            kutu(*a)
    if i == 15:
        for w, c in [(12, k), (6, p[5])]:
            d.line([(13, 12), (47, 12), (47, 47), (13, 47)], c, w)
        for j in range(4):
            daire(13 + j % 2 * 34, 12 + j // 2 * 35, 11, j)
    if i == 16:
        for j in range(3):
            kutu(3 + j * 18, 8, 17, 43, 5)
            for n in range(3):
                daire(11 + j * 18, 18 + n * 13, 7, [0, 1, 3][(j + n) % 3])
    if i == 17:
        d.polygon([(6, 17), (22, 27), (30, 6), (39, 27), (54, 17), (48, 46), (11, 46)], p[5], k, 3)
        for x, y in [(6, 16), (30, 7), (54, 16)]:
            daire(x, y, 5, 2)
        kutu(9, 42, 42, 10, 2)
    if i == 18:
        kutu(26, 3, 9, 50, 5)
        for j in range(3):
            kutu(17 - 7 * j, 14 + j * 13, 26 + 14 * j, 12, j)
    if i == 19:
        for j in range(4):
            x, y = 5 + j % 2 * 26, 4 + j // 2 * 26
            kutu(x, y, 24, 23, j)
            if j in (0, 1, 3):
                d.line((x + 5, y + 12, x + 19, y + 12), k, 3)
            if j == 0:
                d.line((x + 12, y + 5, x + 12, y + 19), k, 3)
            if j == 2:
                for n in [6, 18]:
                    d.line((x + n, y + 6, x + 24 - n, y + 18), k, 3)
            if j == 3:
                for n in [6, 17]:
                    d.rectangle((x + 11, y + n, x + 13, y + n + 2), k)
    im.save(out / f"game{i}.png")
