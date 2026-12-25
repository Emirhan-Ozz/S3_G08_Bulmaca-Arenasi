"""On yeni oyunun ölçeklenebilir tahta ve kontrol çizimleri."""

from arayuz.tuval import GOLD, INK, MINT, PURPLE

ADLAR = ["Ada", "Efe", "Mira", "Can", "Lara"]
KURALLAR = [
    (
        "Grupları çöz",
        "Her satır ve sütunda 1’den başlayarak",
        "sayıları birer kez kullan. Çerçevedeki",
        "işlemin sonucu hedefle eşleşmeli.",
    ),
    (
        "Kutuları taşı",
        "Oklarla veya komşu kareye tıklayarak",
        "kutuları yıldızlara it. Kutuları çekemez",
        "ve iki kutuyu birlikte itemezsin.",
    ),
    (
        "Sıralamayı bul",
        "Sayıları satır ve sütunda tekrarlama.",
        "İşaretin sivri ucu küçük sayıyı gösterir.",
    ),
    (
        "Tekrarları sil",
        "Satır ve sütunlarda tekrarlanan sayıları",
        "karart. Siyahlar yan yana gelemez.",
        "Beyaz alan tek parça kalmalı.",
    ),
    (
        "Her yeri aydınlat",
        "Sayılar duvara bitişik lamba sayısını",
        "verir. Lambalar birbirini görmemeli.",
        "Kareye tıklayarak lamba ekle veya sil.",
    ),
    (
        "Adaları ayır",
        "Denizi boyamak için tıkla. Her adada",
        "alanı kadar tek bir sayı olmalı. Deniz",
        "bitişik olmalı ve 2 × 2 kare içermemeli.",
    ),
    (
        "Işığa yön ver",
        "Aynaları tıklayarak ışını soldaki",
        "kaynaktan sağdaki yıldızın üzerine",
        "yönlendir.",
    ),
    ("Piramidi tamamla", "Her taş altındaki iki taşın toplamıdır.", "Boş taşı seç, toplamı yaz."),
    (
        "Deseni hatırla",
        "Numaraları sırayla ezberle. Gizle ve",
        "ilk kareden sonuncuya kadar aynı",
        "sırayla tıkla.",
    ),
    (
        "Yarış sırasını bul",
        "Her kişinin derecesine tıkla. Küçük",
        "sayı daha erken bitirdiğini gösterir.",
    ),
]


class YeniTahta:
    def tus3(self, key):
        g = self.oyun
        key = key.removeprefix("KP_")
        if key == "BackSpace" and self.i == 27:
            self.yeni_hamle("silgi")
        elif key in ("u", "BackSpace"):
            self.yeni_hamle("geri")
        elif self.i in (20, 22, 27) and key.isdigit():
            self.yeni_hamle("gir", int(key))
        elif self.i == 21 and key in ("Up", "Left", "Down", "Right", "w", "a", "s", "d"):
            self.yeni_hamle(
                g.tahta[-1]
                + (-g.n, -1, g.n, 1)[
                    ("Up", "Left", "Down", "Right", "w", "a", "s", "d").index(key) % 4
                ]
            )

    def yeni_tahta(self):
        g = self.oyun
        n = g.n
        r = self.i
        w = 524 / n

        def xy(j):
            return 98 + (j % n + 0.5) * w, 200 + (j // n + 0.5) * w

        if r == 27:
            for s in range(n):
                for k in range(s + 1):
                    j = s * (s + 1) // 2 + k
                    x = 360 + (k - s / 2) * w
                    y = 200 + (s + 0.5) * w
                    self.kutu(
                        x - w / 2 + 3,
                        y - w * 0.4,
                        w - 6,
                        0.8 * w,
                        PURPLE if j == g.sec else self.alt,
                        10,
                    )
                    self.yazi(
                        x,
                        y,
                        g.tahta[j] or "?",
                        24,
                        INK if j == g.sec else self.mint if j in g.sabit else self.fg,
                        1,
                        "center",
                    )
                    self.alan(x - w / 2, y - w / 2, w, w, lambda j=j: self.yeni_hamle(j))
        elif r == 29:
            w = 416 / n
            for j in range(n):
                self.yazi(210 + (j + 0.5) * w, 248, j + 1, 24, self.gold, 1, "center")
                self.yazi(104, 280 + (j + 0.5) * w, ADLAR[j], 19, b=1)
                for k in range(n):
                    x, y = 210 + k * w, 280 + j * w
                    self.kutu(
                        x + 3, y + 3, w - 6, w - 6, MINT if g.tahta[j] == k + 1 else self.alt, 11
                    )
                    if g.tahta[j] == k + 1:
                        self.yazi(x + w / 2, y + w / 2, "✓", 30, INK, 1, "center")
                    self.alan(x, y, w, w, lambda j=j, k=k: self.yeni_hamle(j, k + 1))
        else:
            isik = g.aydinlik() if r == 24 else set()
            for j in range(n * n):
                x, y = xy(j)
                c = self.alt
                fg = self.fg
                label = ""
                if r in (20, 22):
                    if j == g.sec:
                        c, fg = PURPLE, INK
                    elif j in g.sabit:
                        fg = self.mint
                    label = g.tahta[j] or ""
                if r == 21:
                    if j in g.sabit:
                        c = self.line
                    elif g.tahta[j]:
                        c, fg, label = (MINT if j in g.hedef else GOLD), INK, "◈"
                    elif j in g.hedef:
                        label, fg = "★", self.gold
                if r == 23:
                    label = g.sayi[j]
                    if g.tahta[j]:
                        c, fg = "#060818", "#636d87"
                if r == 24:
                    if j in g.sabit:
                        c, fg, label = ("#090e22", "#ffffff", g.sayi[j])
                    elif g.tahta[j]:
                        c, fg, label = GOLD, INK, "☀"
                    elif j in isik:
                        c, fg, label = "#635237", "#ffea98", "·"
                if r == 25:
                    if g.tahta[j]:
                        c, fg, label = "#225582", "#a4e4ff", "≈"
                    else:
                        c, fg, label = "#ebf4df", INK, g.sayi.get(j, "")
                if r == 28:
                    if g.izle and j in g.sira:
                        c, fg, label = PURPLE, INK, g.sira.index(j) + 1
                    elif j in g.tahta:
                        c, fg, label = MINT, INK, g.tahta.index(j) + 1
                pad = 10 if r == 22 else 3
                self.kutu(x - w / 2 + pad, y - w / 2 + pad, w - 2 * pad, w - 2 * pad, c, 8)
                if r == 21 and j == g.tahta[-1]:
                    self.gorsel("explorer", x - w * 0.35, y - w * 0.35, w * 0.7, w * 0.7)
                if r == 26 and g.tahta[j]:
                    d = w * 0.32 * (1 if g.tahta[j] == 1 else -1)
                    self.cizgi(x - w * 0.32, y - d, x + w * 0.32, y + d, self.fg, 5)
                if label != "":
                    self.yazi(
                        x, y + (7 if r == 20 else 0), label, min(36, int(w * 0.4)), fg, 1, "center"
                    )
                self.alan(x - w / 2, y - w / 2, w, w, lambda j=j: self.yeni_hamle(j))
            if r == 20:
                for idx, (gr, op, total) in enumerate(g.kafes):
                    c = self.renk[(idx * 7 + 2) % 30]
                    for j in gr:
                        x, y = xy(j)
                        h = w / 2 - 2
                        for dx, dy in [(0, -1), (1, 0), (0, 1), (-1, 0)]:
                            if j + dx + dy * n not in set(g.komsular(j)) & set(gr):
                                self.cizgi(
                                    x + (dx + dy) * h,
                                    y + (dy - dx) * h,
                                    x + (dx - dy) * h,
                                    y + (dy + dx) * h,
                                    c,
                                    3,
                                )
                    x, y = xy(gr[0])
                    self.yazi(
                        x - w / 2 + 10,
                        y - w / 2 + 18,
                        str(total) + op,
                        16,
                        self.fg if gr[0] != g.sec else INK,
                        1,
                    )
            if r == 22:
                for a, b in g.ok:
                    x, y = xy(a)
                    u, v = xy(b)
                    self.yazi(
                        (x + u) / 2,
                        (y + v) / 2,
                        {1: "<", -1: ">", n: "∧", -n: "∨"}[b - a],
                        21,
                        self.gold,
                        1,
                        "center",
                    )
            if r == 26:
                iz, d = g.izle()
                x, y = xy(g.giris)
                self.yazi(82, y, "▶", 21, self.red, 1, "center")
                self.yazi(638, xy(g.hedef)[1], "★", 25, self.gold, 1, "center")
                start = (93, y)
                for j, _ in iz:
                    end = xy(j)
                    self.cizgi(*start, *end, "#ff557c", 4)
                    start = end
                if d:
                    x, y = start
                    self.cizgi(
                        x,
                        y,
                        x + (d if abs(d) == 1 else 0) * w / 2,
                        y + (d / n if abs(d) > 1 else 0) * w / 2,
                        "#ff557c",
                        4,
                    )
        self.bilgiler([("Hamle", g.hamle), ("Ceza", g.ceza), ("Boyut", n)])
        self.rehber(351, *KURALLAR[r - 20])
        if r in (20, 22):
            for k in range(n):
                self.eylem(740 + k * 72, 510, 65, 53, str(k + 1), "gir", k + 1)
            self.eylem(740, 576, 360, 43, "Sil", "gir", 0)
        if r == 27:
            for k in range(10):
                self.eylem(740 + k % 5 * 72, 479 + k // 5 * 49, 65, 43, str(k), "gir", k)
            self.eylem(740, 579, 357, 40, "Sil", "silgi")
        if r == 21:
            for k, d in enumerate([-1, -n, n, 1]):
                self.eylem(740 + k * 91, 519, 84, 56, "←↑↓→"[k], g.tahta[-1] + d)
        if r == 28:
            self.eylem(
                740,
                515,
                360,
                52,
                "Gizle ve başla" if g.izle else "Tekrar göster  +25",
                "basla" if g.izle else "goster",
                c=MINT,
            )
        elif r == 29:
            for k, (a, op, b) in enumerate(g.ip):
                s = ADLAR[a] + " " + op + " " + (ADLAR[b] if op == "<" else str(b))
                self.yazi(
                    740 + (k % 2) * 185,
                    478 + 26 * (k // 2),
                    s,
                    16,
                    self.mint if g.uyar(g.tahta, (a, op, b)) else self.red,
                    1,
                )
        if r != 28:
            self.eylem(740, 681, 174, 45, "Geri al", "geri")
            self.eylem(924, 681, 176, 45, "Sıfırla", "sil")
        self.yazi(740, 648, g.mesaj, 16, self.red, 1, width=366)
