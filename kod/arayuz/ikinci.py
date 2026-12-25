from modeller.ikinci import HARFLER

from .tuval import GOLD, INK, MINT, PURPLE

PALET = ["#ff808c", "#79caff", "#ffda77", "#71edca", "#b799fc", "#ffab6a", "#d9ed86", "#ff9dea"]


class EkOyunlar:
    def tuslar2(self, key):
        g = self.oyun
        if self.i == 10:
            if key == "Return":
                self.yeni_hamle("dene")
            elif key == "BackSpace":
                self.yeni_hamle("sil")
            elif len(key) == 1:
                self.yeni_hamle(key.replace("i", "İ").upper())
        elif self.i == 9 and key in "0123456789" and len(key) == 1:
            self.yeni_hamle("gir", int(key))
        elif self.i == 14 and key in ("Left", "Right", "Up", "Down"):
            if (g.boy[g.sec][0] == 1) == (key in ("Left", "Right")):
                self.yeni_hamle(g.sec, -1 if key in ("Left", "Up") else 1)
        elif self.i in (14, 16, 18, 19) and key == "BackSpace":
            self.yeni_hamle("geri")

    def eylem(self, x, y, w, h, ad, *args, c=None, n=17):
        self.buton(x, y, w, h, ad, lambda: self.yeni_hamle(*args), c, n=n, fg=INK if c else None)

    def kakuro(self):
        g = self.oyun
        w = 530 / (g.n + 1)
        for i, v in enumerate(g.toplam):
            a, b = (0, i + 1) if i < g.n else (i - g.n + 1, 0)
            x, y = 95 + w * a, 197 + w * b
            self.kutu(x + 3, y + 3, w - 6, w - 6, self.bg, 10)
            self.yazi(
                x + w / 2,
                y + w / 2,
                ("→ " if i < g.n else "↓ ") + str(v),
                24,
                [self.muted, self.mint, self.red][g.uygun(i)],
                1,
                "center",
            )
        for i, v in enumerate(g.tahta):
            x, y = 95 + (i % g.n + 1) * w, 197 + (i // g.n + 1) * w
            self.kutu(x + 3, y + 3, w - 6, w - 6, PURPLE if i == g.sec else self.alt, 10)
            self.yazi(
                x + w / 2, y + w / 2, v or "", 36, INK if i == g.sec else self.fg, 1, "center"
            )
            self.alan(x, y, w, w, lambda i=i: self.yeni_hamle("sec", i))
        self.bilgiler([("Kalan", g.tahta.count(0)), ("Hamle", g.hamle), ("Ceza", g.ceza)])
        for j in range(9):
            self.eylem(740 + j % 3 * 123, 345 + j // 3 * 65, 114, 56, str(j + 1), "gir", j + 1)
        self.eylem(740, 546, 360, 45, "Sil", "gir", 0)
        self.rehber(
            622,
            "Toplamı tuttur",
            "Her satır ve sütunda rakamları tekrar",
            "etmeden okun gösterdiği toplamı bul.",
        )

    def tahmin(self):
        g = self.oyun
        w = 84
        for i in range(6):
            s, d = g.gecmis[i] if i < g.hamle else (g.yazi if i == g.hamle else "", [])
            for j in range(g.n):
                x, y = 360 - g.n * w / 2 + j * w, 210 + i * w
                c = [self.alt, GOLD, MINT][d[j]] if d else self.alt
                self.kutu(
                    x + 3, y + 3, w - 6, w - 6, c, 10, self.mint if i == g.hamle else self.line
                )
                self.yazi(
                    x + w / 2,
                    y + w / 2,
                    s[j : j + 1],
                    29,
                    self.fg if c == self.alt else INK,
                    1,
                    "center",
                )
        self.bilgiler([("Harf", g.n), ("Deneme", g.hamle), ("Kalan", g.limit - g.hamle)])
        for j, h in enumerate(HARFLER):
            self.eylem(735 + j % 6 * 62, 330 + j // 6 * 48, 55, 42, h, h)
        self.eylem(735, 578, 103, 44, "Sil", "sil")
        self.eylem(848, 578, 250, 44, "Tahmin et", "dene", c=MINT)
        self.yazi(735, 657, g.mesaj or "Yeşil harf doğru yerde.", 16, self.mint, 1)
        self.yazi(735, 689, "Sarı harf kelimede başka bir yerde.", 16, self.muted)

    def boru(self):
        g = self.oyun
        w = 540 / g.n
        bagli = g.bagli()
        for i, parca in enumerate(g.tahta):
            x, y = 90 + i % g.n * w, 192 + i // g.n * w
            a, b = x + w / 2, y + w / 2
            self.kutu(x + 1, y + 1, w - 2, w - 2, self.alt, 7)
            c = self.mint if i in bagli else self.muted
            for d in parca:
                self.cizgi(
                    a, b, a + [0, 1, 0, -1][d] * w / 2, b + [-1, 0, 1, 0][d] * w / 2, c, w * 0.14
                )
            self.kutu(a - 10, b - 10, 20, 20, GOLD if not i else c, 10)
            self.alan(
                x, y, w, w, lambda i=i: self.yeni_hamle(i), lambda i=i: self.yeni_hamle(i, -1)
            )
        self.bilgiler([("Bağlı", len(bagli)), ("Toplam", g.n**2), ("Hamle", g.hamle)])
        self.rehber(
            382,
            "Suyu her yere ulaştır",
            "Sarı kaynak sol üstte. Ona bağlanan",
            "borular renk değiştirir.",
            "",
            "Sol tıkla saat yönünde, sağ tıkla",
            "tersine döndür. Tüm parçaları tek",
            "bir ağda birleştir.",
        )

    def poligon(self, points, c):
        self.cv.create_polygon(
            *[k for a, b in points for k in (self.x(a), self.y(b))],
            fill=c,
            outline=self.bg,
            width=self.px(3),
        )

    def tangram(self):
        g = self.oyun
        for j, p in enumerate(g.yuvalar):
            self.poligon(
                [(110 + x * 125, 209 + y * 125) for x, y in p],
                PALET[g.dolu[j]] if j in g.dolu else self.alt,
            )
            x = 110 + 125 * sum(a for a, b in p) / len(p)
            y = 209 + 125 * sum(b for a, b in p) / len(p)
            if j not in g.dolu:
                self.yazi(x, y, j + 1, 20, self.muted, 1, "center")
                self.alan(x - 29, y - 29, 58, 58, lambda j=j: self.yeni_hamle("koy", j))
        self.yazi(740, 213, f"Parçalar    {len(g.dolu)} / 7", 21, b=1)
        for j, i in enumerate(g.sira):
            x, y = 737 + j % 4 * 94, 260 + j // 4 * 98
            self.kutu(x, y, 86, 86, self.alt, 11, self.mint if i == g.sec else self.line)
            if i in g.dolu.values():
                self.simge("check", x + 43, y + 43, self.mint, 25)
                continue
            p = g.parca[i]
            u, v = max(a for a, b in p), max(b for a, b in p)
            self.poligon(
                [(x + 43 + (a - u / 2) * 17, y + 43 + (b - v / 2) * 17) for a, b in p], PALET[i]
            )
            self.alan(x, y, 86, 86, lambda i=i: self.yeni_hamle("sec", i))
        self.eylem(737, 470, 177, 46, "Döndür", "don", c=PURPLE)
        self.eylem(924, 470, 177, 46, "Yansıt", "ayna")
        self.rehber(
            563,
            "Kareyi tamamla",
            "Parçayı seç, yönünü ayarla. Ardından",
            "solda uygun yuvanın numarasına tıkla.",
        )
        self.yazi(740, 683, g.mesaj, 16, self.red, 1)

    def renk_kodu(self):
        g = self.oyun
        for i in range(g.limit):
            y = 203 + i * 58
            r, t, k = g.gecmis[i] if i < g.hamle else (g.girdi if i == g.hamle else [], None, None)
            self.yazi(103, y + 22, i + 1, 16, self.muted, 1)
            for j in range(g.n):
                x = 145 + j * 61
                self.kutu(x, y, 46, 46, PALET[r[j]] if j < len(r) else self.alt, 23, self.line)
                if j < len(r):
                    self.yazi(x + 23, y + 22, r[j] + 1, 17, INK, 1, "center")
            if t is not None:
                self.yazi(475, y + 22, f"{t} tam", 15, self.mint, 1)
                self.yazi(550, y + 22, f"{k} yakın", 15, self.gold, 1)
        self.bilgiler([("Hane", g.n), ("Renk", g.renk), ("Kalan", g.limit - g.hamle)])
        for i in range(g.renk):
            self.eylem(740 + i % 4 * 92, 348 + i // 4 * 66, 80, 55, str(i + 1), i, c=PALET[i])
        self.eylem(740, 503, 98, 44, "Sil", "sil")
        self.eylem(848, 503, 250, 44, "Kontrol et", "dene", c=MINT)
        self.rehber(
            591,
            "Renk dizisini bul",
            "Tam, doğru yerdeki renk sayısıdır.",
            "Yakın, yeri yanlış olanları gösterir.",
            "Bir renk birden fazla kez bulunabilir.",
        )

    def bloklar(self):
        g = self.oyun
        for i in range(36):
            self.kutu(92 + i % 6 * 88, 199 + i // 6 * 88, 85, 85, self.alt, 8)
        for i, p in enumerate(g.tahta):
            d, n = g.boy[i]
            x, y = 92 + p % 6 * 88, 199 + p // 6 * 88
            w, h = (88 * n - 3, 85) if d == 1 else (85, 88 * n - 3)
            c = "#ff5768" if not i else PALET[1 + i % 7]
            self.kutu(x, y, w, h, c, 10, INK)
            if g.sec == i:
                self.kutu(x + 7, y + 7, w - 14, h - 14, c, 8, INK)
            self.yazi(x + w / 2, y + h / 2, "↔" if d == 1 else "↕", 26, INK, 1, "center")
            self.alan(x, y, w, h, lambda i=i: self.yeni_hamle(i))
        self.simge("right", 638, 417, self.red, 24)
        self.bilgiler([("Blok", len(g.boy)), ("Hamle", g.hamle), ("Ceza", g.ceza)])
        self.rehber(
            362,
            "Kırmızı bloğa yol aç",
            "Blok seçip oklarla hareket ettir.",
            "Kırmızı bloğu sağdaki çıkışa ulaştır.",
        )
        for j, v in enumerate(["←", "→"] if g.boy[g.sec][0] == 1 else ["↑", "↓"]):
            self.eylem(740 + j * 185, 504, 170, 59, v, g.sec, 2 * j - 1, c=MINT, n=25)
        self.eylem(740, 610, 355, 46, "Geri al", "geri")

    def kopru(self):
        g = self.oyun
        w = 460 / (g.n - 1)

        def nokta(i):
            return 130 + i % g.n * w, 232 + i // g.n * w

        for (a, b), v in g.tahta.items():
            x, y = nokta(a)
            u, t = nokta(b)
            for k in [-5, 5] if v == 2 else [0]:
                self.cizgi(
                    x + (y != t) * k,
                    y + (x != u) * k,
                    u + (y != t) * k,
                    t + (x != u) * k,
                    self.mint if v else self.line,
                    5 if v else 2,
                )
            self.alan(
                (x + u) / 2 - 27,
                (y + t) / 2 - 27,
                54,
                54,
                lambda e=(a, b): self.yeni_hamle(e),
                lambda e=(a, b): self.yeni_hamle(e, -1),
            )
        say = g.say(g.tahta)
        for i, n in enumerate(g.hedef):
            x, y = nokta(i)
            c = MINT if say[i] == n else "#ff8a8a" if say[i] > n else "#d0d6ff"
            self.kutu(x - 26, y - 26, 52, 52, c, 26)
            self.yazi(x, y, n, 21, INK, 1, "center")
        self.bilgiler(
            [
                ("Ada", len(say)),
                ("Tamam", sum(x == y for x, y in zip(say, g.hedef))),
                ("Hamle", g.hamle),
            ]
        )
        self.rehber(
            360,
            "Adaları birbirine bağla",
            "İki ada arasındaki çizginin ortasına",
            "tıkla. Her tıkla köprü sayısı değişir.",
            "Sırasıyla bir, iki ve sıfır köprü olur.",
            "",
            "Her adaya üzerindeki sayı kadar",
            "köprü bağla. Tüm adalara tek bir",
            "ağ üzerinden ulaşılabilmeli.",
        )

    def siralama(self):
        g = self.oyun
        n = (len(g.tahta) + 1) // 2
        w = 540 / n
        for i, r in enumerate(g.tahta):
            x, y = 90 + (i % n + 0.5) * w, 211 + i // n * 260
            self.kutu(x - 39, y, 78, 224, self.alt, 19, self.mint if g.sec == i else self.line)
            for j, v in enumerate(r):
                self.kutu(x - 31, y + 165 - j * 51, 62, 47, PALET[v], 12)
                self.yazi(x, y + 188 - j * 51, v + 1, 16, INK, 1, "center")
            self.alan(x - 39, y, 78, 224, lambda i=i: self.yeni_hamle(i))
        self.bilgiler([("Renk", g.n), ("Tüp", g.n + 2), ("Hamle", g.hamle)])
        self.rehber(
            370,
            "Renkleri ayır",
            "Önce kaynak tüpe, sonra hedefe",
            "tıkla. Üstteki tek parça taşınır.",
            "",
            "Boş tüpe veya aynı rengin üstüne",
            "koyabilirsin. Her rengi kendi tüpünde",
            "dörderli olarak topla.",
        )
        self.eylem(740, 635, 360, 46, "Geri al", "geri")

    def satranc(self):
        g = self.oyun
        hedef = g.hedefler()
        for i in range(64):
            x, y = 96 + i % 8 * 66, 195 + i // 8 * 66
            c = "#91b5b3" if (i // 8 + i % 8) % 2 else "#e6dfc7"
            if g.sec is not None and g.durum[g.sec] == i:
                c = GOLD
            self.kutu(x, y, 66, 66, c, 0)
            if i in g.durum:
                j = g.durum.index(i)
                self.kutu(x + 7, y + 7, 52, 52, "#202440" if j == 2 else "white", 26)
                self.yazi(
                    x + 33, y + 32, ["♚", "♛", "♚"][j], 36, "white" if j == 2 else INK, 0, "center"
                )
            elif i in hedef:
                self.kutu(x + 26, y + 26, 14, 14, "#19695b", 7)
            self.alan(x, y, 66, 66, lambda i=i: self.yeni_hamle(i), tab=False)
        self.bilgiler([("Mat", g.seviye + 1), ("Kalan", g.kalan), ("Ceza", g.ceza)])
        self.rehber(
            372,
            "Beyaz oynar",
            "Beyaz dairedeki şahı veya veziri seç.",
            "Noktalar geçerli hamleleri gösterir.",
            "",
            "Siyah şahın kaçacak yeri kalmadan",
            "şah çek. Pat, mat sayılmaz.",
            "Yanlış denemede 35 puan düşer.",
        )
        self.yazi(740, 659, g.mesaj, 16, self.gold, 1)

    def hanoi(self):
        g = self.oyun
        for i, r in enumerate(g.tahta):
            x = 185 + i * 175
            self.kutu(x - 6, 302, 12, 318, self.line, 6)
            self.kutu(x - 83, 613, 166, 12, self.mint if i == 2 else self.muted, 5)
            for j, k in enumerate(r):
                w = 46 + 22 * k
                self.kutu(x - w / 2, 559 - j * 54, w, 50, PALET[k], 11)
                self.yazi(x, 584 - j * 54, k, 17, INK, 1, "center")
            self.yazi(
                x,
                662,
                ["Başlangıç", "Ara", "Hedef"][i],
                17,
                self.mint if g.sec == i else self.muted,
                1,
                "center",
            )
            if g.sec == i:
                self.simge("down", x, 264, self.mint, 36)
            self.alan(x - 81, 254, 162, 434, lambda i=i: self.yeni_hamle(i))
        self.bilgiler([("Disk", g.n), ("Hamle", g.hamle), ("En az", 2**g.n - 1)])
        self.rehber(
            381,
            "Kuleyi sağa taşı",
            "İlk tıkla bir çubuk seç. İkinci tıkla",
            "üstteki diski diğer çubuğa taşı.",
            "",
            "Büyük bir disk küçük olanın üstüne",
            "konamaz.",
        )
        self.eylem(740, 624, 360, 46, "Geri al", "geri")

    def sayi_hedefi(self):
        g = self.oyun
        self.yazi(360, 265, "HEDEF", 17, self.muted, 1, "center")
        self.yazi(360, 336, g.hedef, 62, self.gold, 2, "center")
        for i, v in enumerate(g.tahta):
            self.eylem(
                111 + i % 3 * 169,
                428 + i // 3 * 104,
                158,
                92,
                str(v),
                i,
                c=MINT if g.sec == i else "#d4deff",
                n=28,
            )
        self.bilgiler([("Sayı", len(g.tahta)), ("Hamle", g.hamle), ("Ceza", g.ceza)])
        for j, op in enumerate("+-×÷".replace("-", "−")):
            self.eylem(740 + 92 * j, 339, 82, 58, op, op, c=GOLD if g.islem == op else None, n=25)
        self.yazi(740, 437, "Sayı, işlem ve ikinci sayıyı seç.", 16, self.muted)
        for j, (_, islem) in enumerate(g.gecmis):
            self.yazi(740, 475 + 27 * j, islem, 17, b=1)
        self.yazi(740, 609, g.mesaj, 15, self.red, 1)
        self.eylem(740, 647, 360, 46, "Geri al", "geri")
