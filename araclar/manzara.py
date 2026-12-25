"""Arena'nın özgün piksel manzaralarını ve oyun simgelerini oluşturur."""

import itertools
from math import cos, exp, pi, sin
from pathlib import Path
from random import Random

from PIL import Image, ImageColor, ImageDraw

OUT = Path(__file__).resolve().parents[1] / "kod" / "art"
OUT.mkdir(exist_ok=True)
rng = Random(31)
rand = rng.randint
pick = rng.choice


def mix(a, b, t):
    return tuple(
        round(x + (y - x) * min(1, max(0, t)))
        for x, y in zip(*[ImageColor.getrgb(c) if isinstance(c, str) else c for c in (a, b)])
    )


def sky(w, h, colors, sun):
    im = Image.new("RGB", (w, h))
    for y in range(h):
        for x in range(w):
            a = mix(colors[0], colors[1], y / h * 1.6)
            a = mix(a, colors[2], (y / h - 0.33) * 1.8)
            s = exp(-((x - sun[0]) ** 2 + (y - sun[1]) ** 2) / sun[2] ** 2)
            im.putpixel((x, y), mix(a, colors[3], s))
    return im


def spark(d, x, y, c, r=1):
    d.line((x - r, y, x + r, y), c)
    d.line((x, y - r, x, y + r), c)


def tree(d, x, y, h, c, t):
    d.line((x, y, x, y - h), c, max(1, h // 14))
    for i in range(3, h * 9 // 10):
        w = int((i + 2) * (0.15 + 0.08 * sin(i * 25 / h)) + rng.random() * 1.3)
        d.line((x - w, y - h + i, x + w, y - h + i), c)
        if rand(1, 4) == 1:
            d.line((x - w, y - h + i, x - w + rand(0, w), y - h + i), t)


def ridge(d, w, h, points, c, t):
    v = 0
    for (a, b), (e, f) in itertools.pairwise(points):
        for x in range(a, e):
            v = max(-3, min(3, v + rand(-1, 1)))
            y = round(b + (f - b) * (x - a) / (e - a) + v)
            d.line((x, y, x, h), c)
            if b > f:
                d.line((x, y, x, y + rand(0, 4) + int(3 * sin(x))), t)


def clouds(d, w, h, c):
    for _ in range(w // 11):
        x, y = rand(0, w), rand(2, h)
        for _ in range(rand(2, 6)):
            a = x + rand(-10, 10)
            d.rectangle((a, y, a + rand(4, 18), y + rand(0, 2)), pick(c))
            y += 1


def sprite(rows, palette, path):
    im = Image.new("RGBA", (max(map(len, rows)), len(rows)))
    for y, row in enumerate(rows):
        for x, k in enumerate(row):
            if k != ".":
                im.putpixel((x, y), ImageColor.getrgb(palette[k]) + (255,))
    im.save(OUT / (path + ".png"))
    return im


hero = sprite(
    [
        "...........kkk......",
        ".........kklllk.....",
        ".......kkllppplk....",
        "......klpppppplk....",
        ".....klpprrrrrplk...",
        "....klprrkkkkkrpk...",
        "....klrrkbbbbbkpk...",
        "....klrkbybbybkrk...",
        "....kprkbybbybkrk...",
        "....kprkbbbbbbkrk...",
        ".....krrkkkkkkk.kko.",
        "......koyyyyyykkoyyk",
        ".....koooooooooookk.",
        "......kkppppkk.kook.",
        ".....klkppppkpk.kko.",
        ".....kpkprrrkpk...kk",
        ".....kkkrrprkkk.....",
        "......krrrprrk......",
        "......kkkkrkkk......",
        ".....kbbkkkbbk......",
        ".....kkkk.kkkk......",
    ],
    {
        "k": "#181331",
        "b": "#251c45",
        "p": "#6256ba",
        "r": "#40327b",
        "l": "#b09afa",
        "o": "#ff703f",
        "y": "#ffe883",
    },
    "explorer",
)
for name, cs in enumerate(
    [
        ["#70ffe0", "#26d0aa", "#149c95"],
        ["#ffd375", "#ff883e", "#cb5156"],
        ["#e3b4ff", "#a673ec", "#6157ca"],
        ["#aff2ff", "#56b8ff", "#5167c7"],
        ["#ffb9d1", "#ff7396", "#d74b86"],
    ]
):
    icon = sprite(
        [
            "...l......l...",
            "....p....p....",
            "...llllllll...",
            "..lppppppppl..",
            ".lppppppppppl.",
            ".pppkkppkkppp.",
            "ppppkkppkkpppp",
            "psppppppppppsp",
            "p.spppppppps.p",
            "p.ssssssssss.p",
            "..ss......ss..",
            "...ss....ss...",
        ],
        dict(zip("lpsk", cs + ["#121932"])),
        f"avatar{name}",
    )
    if not name:
        logo = Image.new("RGBA", (64, 64), "#121728")
        logo.paste(icon.resize((56, 48), 0), (4, 8), icon.resize((56, 48), 0))
        logo.save(OUT / "arena.ico")


def banner():
    w, h = 560, 108
    im = sky(w, h, ["#453694", "#ac5ec3", "#ff9e77", "#ffb461"], (390, 64, 95))
    d = ImageDraw.Draw(im)
    for _ in range(140):
        x, y = rand(0, w), rand(0, 45)
        spark(d, x, y, pick(["#ffe6d3", "#baa1fb", "#ffbfd6"]), 1 if rand(0, 7) == 0 else 0)
    for r, co in [(28, "#ffaf69"), (24, "#ffcb71"), (22, "#fff1a3")]:
        d.ellipse((379 - r, 57 - r, 379 + r, 57 + r), co)
    clouds(d, w, 60, ["#fb97a0", "#ffb593", "#f48fad"])
    ridge(
        d,
        w,
        h,
        [
            (0, 52),
            (198, 66),
            (253, 34),
            (282, 68),
            (299, 53),
            (321, 73),
            (350, 64),
            (360, 79),
            (402, 61),
            (412, 69),
            (452, 26),
            (470, 48),
            (505, 14),
            (560, 48),
        ],
        "#9452a1",
        "#e8849f",
    )
    ridge(
        d,
        w,
        h,
        [
            (0, 44),
            (230, 65),
            (265, 49),
            (300, 80),
            (352, 70),
            (394, 93),
            (453, 51),
            (478, 66),
            (533, 31),
            (560, 44),
        ],
        "#654090",
        "#bc639e",
    )
    # Aydınlatılmış kuleler
    for x, y, b in [
        (305, 57, 4),
        (313, 47, 4),
        (319, 60, 6),
        (325, 38, 5),
        (335, 51, 3),
        (341, 61, 4),
    ]:
        d.rectangle((x - b, y, x + b, 81), "#493377")
        d.rectangle((x + b - 2, y, x + b, 78), "#ab538e")
        d.polygon([(x - b - 2, y), (x, y - 2 * b - 3), (x + b + 2, y)], "#352963")
        d.line((x, y - 2 * b - 3, x, y - 2 * b - 7), "#30255f")
        if x == 325:
            d.polygon([(325, 21), (334, 22), (325, 24)], "#ffdc74")
        for a in range(y + 3, 77, 6):
            d.line((x + 1, a, x + 1, a + 2), "#ffd379")
    ridge(
        d,
        w,
        h,
        [
            (0, 51),
            (253, 90),
            (280, 87),
            (306, 75),
            (330, 71),
            (347, 79),
            (371, 98),
            (432, 83),
            (495, 33),
            (560, 65),
        ],
        "#382969",
        "#543681",
    )
    for x in range(232, 560, 3):
        y = round(94 + 9 * sin(x / 18))
        tree(d, x, y, rand(5, 17), "#332460", "#553176")
    d.rectangle((227, 95, 440, h), "#cd6499")
    for _ in range(88):
        x, y = rand(250, 439), rand(95, 107)
        d.line(
            (x, y, x + rand(1, 15), y),
            pick(
                ["#883e91", "#ed8495", "#ffb078"] if abs(x - 378) < 22 else ["#89488d", "#a45192"]
            ),
        )
    for side in (0, 1):
        for x in range(0, 130, 3):
            a = 220 + x if not side else w - x
            tree(d, a, 119, int((130 - x) * 0.54) + rand(1, 19), "#1d1948", "#392569")
    d.polygon(
        [(398, 83), (449, 81), (497, 74), (560, 74), (560, 108), (424, 108), (416, 96), (403, 95)],
        "#181839",
    )
    for _ in range(180):
        x = rand(401, 555)
        y = int(84 - (x - 401) * 0.056)
        d.rectangle(
            (x, y, x + rand(1, 7), y + rand(1, 10)), pick(["#452557", "#302051", "#673363"])
        )
        d.line((x, y + 1, x + rand(-2, 3), y - rand(0, 4)), pick(["#db566f", "#ff9560", "#ac446d"]))
    for x in [542, 527, 556, 507, 519, 552]:
        tree(d, x, 86, rand(38, 87), "#141534", "#40245b")
    for x in range(395, 553):
        y = int(82 - (x - 401) * 0.056)
        d.line((x, y, x, y + rand(0, 2)), pick(["#fc8059", "#ffb85f", "#b14772"]))
    # Gezgini ve rüzgârda dalgalanan atkısını çiz
    im.paste(hero, (421, 60), hero)
    d.line([(437, 72), (446, 69), (451, 69), (456, 71), (462, 68)], "#ff7640", 3)
    d.line([(437, 71), (446, 68), (451, 68), (456, 70), (462, 67)], "#ffcc65", 1)
    for x, y in [(300, 26), (408, 11), (484, 32), (347, 45), (249, 13)]:
        spark(d, x, y, "#fff9ce", 2)
    for x in range(350):
        for y in range(h):
            im.putpixel((x, y), mix(im.getpixel((x, y)), "#211b4d", min(0.96, (347 - x) / 155)))
    for _ in range(65):
        x, y = rand(0, 258), rand(0, h - 2)
        d.point((x, y), pick(["#605393", "#544588"]))
    im.save(OUT / "arena.png")


def cards():
    for i, (colors, far, near, edge) in enumerate(
        [
            (["#2e277a", "#7751d3", "#ea96ea", "#c886ff"], "#6740b1", "#362574", "#9a5ade"),
            (["#093558", "#0b8291", "#65efbc", "#52ddcb"], "#11647c", "#0b3959", "#13a09c"),
            (["#762c56", "#de5a51", "#ffb860", "#ffaf51"], "#bc484d", "#6b2846", "#ee704d"),
            (["#153872", "#3976c0", "#7cf2ff", "#8de6f8"], "#315daa", "#142e6a", "#408fdd"),
            (["#73276b", "#c2488b", "#fd9bb7", "#ff9dcd"], "#a33582", "#561c63", "#dc5fb1"),
            (["#164935", "#4f9441", "#d6ed59", "#c3f05c"], "#417635", "#14423d", "#8ab746"),
            (["#144577", "#288dad", "#9efff6", "#75ddeb"], "#24599a", "#173567", "#2c8fb8"),
            (["#702551", "#df495c", "#ffb274", "#ff9c74"], "#b73763", "#651840", "#ec6671"),
            (["#6a3429", "#cb7a2b", "#ffdf75", "#ffd049"], "#be6220", "#692f36", "#f6a93e"),
        ]
    ):
        im = sky(180, 72, colors, (90, 38, 50))
        d = ImageDraw.Draw(im)
        for _ in range(45):
            x, y = rand(0, 179), rand(0, 44)
            d.point((x, y), mix(im.getpixel((x, y)), "#ffffff", 0.48))
        for x, y in [(44, 24), (55, 43), (125, 18), (139, 35), (30, 11), (154, 9)]:
            spark(d, x, y, "#fff6d0", pick([1, 2]))
        ridge(
            d,
            180,
            72,
            [
                (0, 30),
                (24, 44),
                (36, 35),
                (55, 54),
                (77, 43),
                (98, 51),
                (122, 45),
                (138, 53),
                (165, 30),
                (180, 38),
            ],
            far,
            edge,
        )
        ridge(
            d,
            180,
            72,
            [
                (0, 44),
                (14, 51),
                (30, 48),
                (48, 58),
                (89, 68),
                (115, 63),
                (148, 52),
                (165, 55),
                (180, 40),
            ],
            near,
            far,
        )
        for j in range(50):
            x = pick([rand(0, 54), rand(126, 179)])
            tree(d, x, 70, rand(7, 17) + abs(90 - x) // 4, near, far)
        for j in range(150):
            x = rand(0, 179)
            d.line((x, 71, x, 70 - rand(0, 4)), near)
        im.save(OUT / f"scene{i}.png")


def tiles():
    for i in [0, 1, 2]:
        im = Image.new("RGBA", (60, 60))
        d = ImageDraw.Draw(im)
        k = "#221536"
        if i == 0:
            d.rounded_rectangle((4, 4, 55, 57), 5, "#6242ad", k, 3)
            for n, v in enumerate("8 32  1 5"):
                x, y = 7 + 15 * (n % 3), 7 + 15 * (n // 3)
                if n == 4:
                    y -= 4
                d.rounded_rectangle((x, y, x + 14, y + 16), 2, "#a478df", "#342056", 1)
                d.rounded_rectangle(
                    (x, y, x + 14, y + 13),
                    2,
                    ("#ffcf56" if n == 4 else "#fff1d7" if v != " " else "#c6bafa"),
                    "#342056",
                )
                if v != " " or n == 4:
                    digits = {
                        "8": "111101111101111",
                        "3": "111001111001111",
                        "2": "111001111100111",
                        "1": "010110010010111",
                        "5": "111100111001111",
                        "9": "111101111001111",
                    }
                    for j, b in enumerate(digits["9" if n == 4 else v]):
                        if b == "1":
                            a, z = x + 4 + j % 3 * 2, y + 2 + j // 3 * 2
                            d.rectangle((a, z, a + 1, z + 1), "#3e2665")
        elif i == 1:
            for j in range(8):
                a = j * pi / 4
                x, y = round(30 + 24 * cos(a)), round(30 + 24 * sin(a))
                d.line((30, 30, x, y), k, 8)
                d.rectangle((x - 3, y - 3, x + 3, y + 3), k)
                d.rectangle((x - 2, y - 2, x + 1, y + 1), "#74769b")
            d.ellipse((9, 9, 51, 51), "#111229", k, 3)
            d.ellipse((11, 11, 48, 47), "#333651")
            d.ellipse((13, 12, 44, 41), "#515979")
            d.ellipse((18, 18, 46, 46), "#262941")
            d.rectangle((18, 18, 24, 21), "#d9f4ff")
            d.rectangle((16, 21, 19, 24), "#d9f4ff")
            for r, c in [(10, k), (8, "#b52146"), (6, "#ff5148"), (3, "#ffb967")]:
                d.ellipse((33 - r, 32 - r, 33 + r, 32 + r), c)
            d.rectangle((30, 27, 33, 29), "#fffacc")
        else:
            d.rounded_rectangle((3, 5, 56, 56), 7, "#b03928", k, 3)
            d.rounded_rectangle((6, 8, 53, 50), 5, "#fa8018")
            d.rounded_rectangle((6, 7, 53, 46), 4, "#ffce3a", "#fff5a5", 2)
            d.polygon([(9, 10), (36, 10), (9, 37)], "#ffe466")
            for n, v in enumerate(
                ["111101111101111", "101101111001001", "111101101101111", "111001111100111"]
            ):
                for j, b in enumerate(v):
                    if b == "1":
                        x = 49 - 10 * n - (2 - j % 3) * 3 - 2
                        y = 20 + j // 3 * 3
                        d.rectangle((x, y + 2, x + 2, y + 4), "#e07016")
                        d.rectangle((x, y, x + 2, y + 2), k)
        im.save(OUT / f"game{i}.png")


banner()
cards()
tiles()
sprite(
    [
        ".....y.....",
        "y...yyy...y",
        "yy.yyyyy.yy",
        "yyyyyyyyyyy",
        "ooooooooooo",
        "yyyyyyyyyyy",
        "ooooooooooo",
    ],
    {"y": "#ffda75", "o": "#f99a38"},
    "crown",
)


def oyun_simgeleri():
    koyu = "#171633"
    beyaz = "#fff7db"
    sari = "#ffcd44"
    pembe = "#fa497d"
    harfler = {
        "A": "010101111101101",
        "B": "110101110101110",
        "C": "111100100100111",
        "1": "010110010010111",
        "2": "111001111100111",
        "3": "111001111001111",
    }
    for i in range(3, 9):
        im = Image.new("RGBA", (60, 60))
        d = ImageDraw.Draw(im)

        def tas(x, y, w, h, c, d=d):
            d.rounded_rectangle((x, y, x + w, y + h + 2), 4, koyu)
            d.rounded_rectangle((x + 2, y + 2, x + w - 2, y + h), 2, mix(c, koyu, 0.35))
            d.rounded_rectangle((x + 2, y + 2, x + w - 2, y + h - 3), 2, c)
            d.line((x + 4, y + 3, x + w - 5, y + 3), mix(c, beyaz, 0.65), 2)

        def harf(h, x, y, carpan=3, d=d):
            for j, b in enumerate(harfler[h]):
                if b == "1":
                    a = x + j % 3 * carpan
                    z = y + j // 3 * carpan
                    d.rectangle((a, z, a + carpan - 1, z + carpan - 1), koyu)

        if i == 3:
            for h, x, y, c in [("A", 4, 5, beyaz), ("B", 31, 10, sari), ("C", 17, 30, "#75efff")]:
                tas(x, y, 24, 24, c)
                harf(h, x + 8, y + 4)
        if i == 4:
            for x, y, c in [(4, 15, "#b391ff"), (23, 4, beyaz)]:
                tas(x, y, 32, 39, c)
                for j, row in enumerate(
                    ["01100110", "11111111", "11111111", "01111110", "00111100", "00011000"]
                ):
                    for k, pixel in enumerate(row):
                        if pixel == "1":
                            a = x + 5 + k * 3
                            b = y + 10 + j * 3
                            d.rectangle((a, b, a + 2, b + 2), pembe if j < 4 else "#d42b65")
                d.rectangle((x + 8, y + 13, x + 10, y + 15), beyaz)
        if i == 5:
            tas(4, 4, 51, 50, "#265354")
            for row, m in enumerate(
                [
                    "110111111",
                    "100000001",
                    "101111101",
                    "101000101",
                    "111010101",
                    "000010001",
                    "101111101",
                    "100000001",
                    "111111011",
                ]
            ):
                for col, b in enumerate(m):
                    if b == "1":
                        x, y = 8 + col * 5, 7 + row * 5
                        d.rectangle((x, y, x + 4, y + 4), "#bcf378")
            d.line([(20, 7), (20, 14), (45, 14), (45, 44), (40, 44), (40, 51)], sari, 3)
            d.rectangle((36, 41, 43, 48), "#ff6636")
        if i == 6:
            tas(4, 4, 51, 50, beyaz)
            for j, row in enumerate(["01110", "10001", "10101", "10001", "01110"]):
                for k, b in enumerate(row):
                    x, y = 10 + k * 8, 9 + j * 8
                    d.rectangle(
                        (x, y, x + 6, y + 6),
                        ("#0f819c" if j != 2 or k != 2 else pembe) if b == "1" else "#cbcedf",
                    )
        if i == 7:
            tas(4, 4, 51, 50, "#612654")
            for j, c in enumerate([sari, "#ff8e67", "#75eeed"]):
                x, y = 7 + 22 * (j % 2), 6 + 22 * (j // 2)
                tas(x, y, 21, 21, c)
                harf("123"[j], x + 6, y + 3)
            d.line((33, 39, 46, 39), beyaz, 3)
            d.line([(40, 33), (46, 39), (40, 45)], beyaz, 3)
        if i == 8:
            for x, y, u, v in [
                (30, 0, 30, 6),
                (5, 9, 10, 14),
                (55, 9, 50, 14),
                (1, 28, 7, 28),
                (53, 28, 59, 28),
            ]:
                d.line((x, y, u, v), beyaz, 3)
            tas(21, 36, 18, 18, "#88a9ea")
            d.ellipse((11, 8, 49, 44), sari, koyu, 3)
            d.ellipse((15, 12, 43, 38), "#ffe571")
            d.line([(22, 33), (27, 39), (27, 45)], "#cf6a24", 3)
            d.line([(37, 33), (32, 39), (32, 45)], "#cf6a24", 3)
            d.line([(20, 24), (20, 20), (25, 16), (29, 16)], beyaz, 4)
            d.rectangle((23, 46, 37, 48), koyu)
        im.save(OUT / f"game{i}.png")
    sprite(
        [
            "..yyy........",
            "yyoooy.......",
            "yo...oy......",
            "yo...oyyyyyyy",
            "yo...oyyyyyyy",
            "yyoooy...y.y.",
            "..yyy....y.y.",
        ],
        {"y": sari, "o": "#e38137"},
        "key",
    )


oyun_simgeleri()
