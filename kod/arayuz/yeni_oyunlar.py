from modeller.nonogram import gruplar

from .tuval import GOLD, INK, MINT

KARTLAR = tuple(f"game{i}" for i in range(9)) + ("avatar0", "crown", "explorer")


class YeniOyunlar:
    def yeni_hamle(self, *args):
        if self.durum != "oyna":
            return
        g = self.oyun
        g.oyna(*args)
        self.kontrol()
        if self.i == 4 and len(g.acik) == 2:

            def kapat():
                if (
                    self.sayfa == "oyun"
                    and self.oyun is g
                    and len(g.acik) == 2
                    and g.kapatma == zamanlayici
                ):
                    g.acik.clear()
                    self.ciz()

            zamanlayici = self.after(720, kapat)
            g.kapatma = zamanlayici

    def yon_tusu(self, yon):
        g = self.oyun
        x = g.yer if self.i == 5 else g.bos
        delta = {"sol": -1, "sag": 1, "yukari": -g.n, "asagi": g.n}[yon]
        if x + delta in g.komsular(x):
            self.yeni_hamle(x + delta)

    def rehber(self, y, baslik, *satirlar):
        self.yazi(740, y, baslik, 21, b=1)
        for i, s in enumerate(satirlar):
            self.yazi(740, y + 44 + 28 * i, s, 16, self.muted)

    def kelimeler(self):
        g = self.oyun
        w = 540 / g.n
        bulunan = {p for iz in g.bulunan.values() for p in iz}
        for i, h in enumerate(g.tahta):
            x, y = 90 + (i % g.n) * w, 192 + (i // g.n) * w
            c = GOLD if g.bas == i else MINT if i in bulunan else self.alt
            self.kutu(x + 2, y + 2, w - 4, w - 4, c, 8)
            self.yazi(
                x + w / 2,
                y + w / 2 - 1,
                h,
                min(28, w * 0.41),
                INK if c != self.alt else self.fg,
                1,
                "center",
            )
            self.alan(x, y, w, w, lambda i=i: self.yeni_hamle(i), tab=False)
        self.bilgiler(
            [
                ("Bulunan", f"{len(g.bulunan)}/{len(g.yerler)}"),
                ("Deneme", g.hamle),
                ("İpucu", g.ipucu),
            ]
        )
        self.yazi(740, 338, "Gizli kelimeler", 20, b=1)
        for i, k in enumerate(sorted(g.yerler)):
            x, y = 741 + (i % 2) * 186, 380 + 32 * (i // 2)
            if k in g.bulunan:
                self.simge("check", x + 7, y, self.mint, 16)
            self.yazi(x + 21, y, k, 16, self.mint if k in g.bulunan else self.fg, 1)
        self.yazi(
            740,
            552,
            g.mesaj
            or ("Son harfi seç." if g.bas is not None else "İlk ve son harfe sırayla tıkla."),
            16,
            self.renk[self.i],
            1,
        )
        self.yazi(
            740,
            585,
            ("Yatay ve dikey ara.", "Çapraz kelimeler de var.", "Her yöne bak, ters de olabilir.")[
                g.seviye
            ],
            16,
            self.muted,
        )
        self.buton(
            740,
            638,
            360,
            49,
            "İpucu al   −50" if g.ipucu else "İpucu kalmadı",
            lambda: self.yeni_hamle("ipucu"),
            MINT if g.ipucu else None,
        )

    def hafiza(self):
        g = self.oyun
        w = 540 / g.n
        h = 540 / (len(g.kartlar) // g.n)
        for i, k in enumerate(g.kartlar):
            x, y = 90 + i % g.n * w, 192 + i // g.n * h
            es = g.eslesen
            acik = i in g.acik or i in es
            c = (
                self.mint
                if i in es
                else self.red
                if len(g.acik) == 2 and i in g.acik
                else self.line
            )
            self.kutu(x + 4, y + 4, w - 8, h - 8, self.alt if acik else "#463575", 12, c)
            if acik:
                boy = min(w, h) * 0.69
                self.gorsel(KARTLAR[k], x + (w - boy) / 2, y + (h - boy) / 2, boy, boy)
            else:
                self.kutu(x + 11, y + 11, w - 22, h - 22, "#493979", 10, "#70579d")
                self.yazi(x + w / 2, y + h / 2 - 2, "?", w * 0.42, "#cfafff", 2, "center")
                if len(g.acik) < 2:
                    self.alan(x, y, w, h, lambda i=i: self.yeni_hamle(i))
        self.bilgiler(
            [
                ("Eşleşen", f"{len(g.eslesen) // 2}/{g.cift}"),
                ("Deneme", g.hamle),
                ("Hata", g.ceza // 15),
            ]
        )
        self.gorsel("game4", 870, 350, 100, 100)
        self.rehber(
            498,
            "Çiftleri bul",
            "İki kart aç. Aynı simgeyi taşıyan",
            "kartlar açık kalır. Diğerleri kısa",
            "bir süre sonra tekrar kapanır.",
            "",
            "Her yanlış eşleşme 15 puan götürür.",
        )

    def labirent(self):
        g = self.oyun
        w = 540 / g.n
        self.kutu(90, 192, 540, 540, self.alt, 0)
        for i, yollar in enumerate(g.yollar):
            x, y = 90 + i % g.n * w, 192 + i // g.n * w
            if i in g.iz and i != g.yer:
                self.kutu(x + w * 0.43, y + w * 0.43, w * 0.14, w * 0.14, self.mint, w * 0.07)
            if i + 1 not in yollar:
                self.cizgi(x + w, y, x + w, y + w, self.muted, 3)
            if i + g.n not in yollar:
                self.cizgi(x, y + w, x + w, y + w, self.muted, 3)
            if i == g.cikis:
                self.simge(
                    "flag",
                    x + w / 2,
                    y + w / 2,
                    self.mint if g.anahtar is None else self.red,
                    w * 0.65,
                )
            if i == g.anahtar:
                self.gorsel("key", x + w * 0.12, y + w * 0.3, w * 0.76, w * 0.41)
            if i in g.yollar[g.yer]:
                self.alan(x, y, w, w, lambda i=i: self.yeni_hamle(i), tab=False)
        self.cizgi(90, 192, 630, 192, self.muted, 3)
        self.cizgi(90, 192, 90, 732, self.muted, 3)
        self.gorsel("explorer", 90 + g.yer % g.n * w, 192 + g.yer // g.n * w, w * 0.93, w * 0.93)
        self.bilgiler(
            [
                ("Adım", g.hamle),
                ("Anahtar", "1 / 1" if g.anahtar is None else "0 / 1"),
                ("Geri adım", g.ceza // 3),
            ]
        )
        self.yazi(
            920,
            359,
            "Bayrağa ulaş!" if g.anahtar is None else "Önce anahtarı bul",
            21,
            self.renk[self.i],
            1,
            "center",
        )
        self.yazi(920, 401, "Ok tuşları veya WASD ile ilerle.", 17, self.muted, a="center")
        for i, (yon, ok) in enumerate(zip(["sol", "asagi", "sag", "yukari"], ["←", "↓", "→", "↑"])):
            self.buton(
                788 + (i % 3 if i < 3 else 1) * 92,
                524 if i < 3 else 457,
                81,
                57,
                ok,
                lambda d=yon: self.yon_tusu(d),
                MINT,
                n=26,
            )
        self.yazi(
            920, 637, "Komşu kareye tıklayarak da yürüyebilirsin.", 16, self.muted, a="center"
        )
        self.yazi(920, 670, "Noktalar geçtiğin yolu gösterir.", 16, self.muted, a="center")

    def nonogram(self):
        g = self.oyun
        w = 435 / g.n
        tamam = 0
        for j, iz in enumerate(g.cizgiler):
            ipucu = g.ipuclari[j]
            uygun = gruplar(g.tahta[i] for i in iz) == ipucu
            tamam += int(uygun)
            for k, deger in enumerate(reversed(ipucu)):
                a, b = 195 + (j % g.n + 0.5) * w, 297 + (j % g.n + 0.5) * w
                x, y = (178 - 20 * k, b) if j < g.n else (a, 280 - 20 * k)
                self.yazi(x, y, deger, 17, self.mint if uygun else self.fg, 1, "center")
        for i, v in enumerate(g.tahta):
            x, y = 195 + (i % g.n) * w, 297 + (i // g.n) * w
            self.kutu(x + 1, y + 1, w - 2, w - 2, self.renk[self.i] if v == 1 else self.alt, 4)
            if v == -1:
                self.simge("close", x + w / 2, y + w / 2, self.muted, w * 0.6)
            self.alan(
                x,
                y,
                w,
                w,
                lambda i=i: self.yeni_hamle(i, g.carpilar),
                lambda i=i: self.yeni_hamle(i, True),
                False,
            )
        self.bilgiler(
            [("Çizgi", f"{tamam}/{2 * g.n}"), ("Dolu", g.tahta.count(1)), ("Hamle", g.hamle)]
        )
        self.secenek(740, 340, 360, 49, ["Doldur", "Çarpı koy"], int(g.carpilar), self.kalem_sec)
        self.rehber(
            449,
            "Deseni ortaya çıkar",
            "Sayılar, sırayla boyanacak bitişik",
            "kare gruplarının uzunluğunu verir.",
            "Örneğin 2 ve 1 için iki kare boya,",
            "en az bir boşluk bırak, bir kare boya.",
            "",
            "Boş kalacak yerlere sağ tıkla.",
            "Silmek için aynı işlemle tekrar tıkla.",
        )

    def kalem_sec(self, i):
        self.oyun.carpilar = bool(i)
        self.ciz()

    def kaydirmaca(self):
        g = self.oyun
        w = 540 / g.n
        for i, n in enumerate(g.tahta):
            x, y = 90 + (i % g.n) * w, 192 + (i // g.n) * w
            self.kutu(
                x + 4,
                y + 4,
                w - 8,
                w - 8,
                self.bg if not n else MINT if n == i + 1 else "#ffac96",
                12,
            )
            if n:
                self.yazi(x + w / 2, y + w / 2 - 3, n, w * 0.35, INK, 2, "center")
            if i in g.komsular(g.bos):
                self.alan(x, y, w, w, lambda i=i: self.yeni_hamle(i))
        dogru = sum(n == i + 1 for i, n in enumerate(g.tahta))
        self.bilgiler([("Hamle", g.hamle), ("Doğru", dogru), ("Hedef", g.n * g.n - 1)])
        self.rehber(
            357,
            "Sayıları sırala",
            "Boşluğun yanındaki taşa tıkla ya da",
            "ok tuşlarıyla boşluğu hareket ettir.",
            "",
            "Soldan sağa, yukarıdan aşağıya",
            "sırala. Boşluk sağ altta kalmalı.",
            "",
            "Yeşil taşlar doğru konumda.",
        )
        self.buton(740, 636, 360, 49, "Geri al", lambda: self.yeni_hamle("geri"), icon="back")

    def isiklar(self):
        g = self.oyun
        w = 540 / g.n
        for i in range(g.n**2):
            x, y = 90 + i % g.n * w, 192 + i // g.n * w
            acik = i in g.yanan
            self.kutu(x + 5, y + 5, w - 10, w - 10, "#ffd563" if acik else self.alt, 14)
            self.simge(
                "sun" if acik else "moon",
                x + w / 2,
                y + w / 2,
                "#82451d" if acik else self.muted,
                w * 0.40,
            )
            self.alan(x, y, w, w, lambda i=i: self.yeni_hamle(i))
        self.bilgiler([("Yanıyor", len(g.yanan)), ("Hamle", g.hamle), ("Hedef", 0)])
        self.gorsel("game8", 884, 342, 72, 72)
        self.rehber(
            455,
            "Işıkları söndür",
            "Bir kareye dokununca kendisi ve",
            "yatay, dikey komşuları durum",
            "değiştirir. Çaprazlar etkilenmez.",
            "",
            "Tüm kareleri karanlıkta bırak.",
        )
        self.buton(740, 646, 360, 49, "Geri al", lambda: self.yeni_hamle("geri"), icon="back")
