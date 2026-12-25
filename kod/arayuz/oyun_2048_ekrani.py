import time

from .tuval import GOLD, INK, puan


class Oyun2048Ekrani:
    def kaydir(self, yon):
        g = self.oyun
        onceki = [row[:] for row in g.tahta]
        if not g.hamle_yap(yon):
            return
        g.oyun_bitti_mi()
        self.kontrol()
        if not g.bitti and self.hareket:
            self.kayma(onceki, yon)

    def kayma(self, onceki, yon):
        # Eski taşları hedef konumlarına taşı. Yeni hamle veya sayfa değişikliği
        # bu kısa geçişi iptal eder. Oyun durumu her zaman son hamleye aittir.
        hareket = []
        self.kutu(90, 192, 540, 540, self.panel, 0)
        for i in range(4):
            for j in range(4):
                self.kutu(95 + 135 * i, 197 + 135 * j, 125, 125, self.alt, 14)
        for i in range(4):
            hedef = 0
            son = None
            for j in range(4):
                s, c = self.oyun.hucre_konumu(yon, i, j)
                n = onceki[s][c]
                if not n:
                    continue
                birles = son == n
                a, b = self.oyun.hucre_konumu(yon, i, hedef - int(birles))
                son = None if birles else n
                hedef += int(not birles)
                x, y = 90 + 135 * c, 192 + 135 * s
                tas = self.kutu(x + 5, y + 5, 125, 125, self.palet()[n.bit_length() - 1], 14)
                yazi = self.yazi(x + 67, y + 65, n, 44 if n < 1000 else 37, INK, 2, "center")
                for item in (tas, yazi):
                    hareket.append(
                        (
                            item,
                            *self.cv.coords(item),
                            135 * (b - c) * self.oran,
                            135 * (a - s) * self.oran,
                        )
                    )
        bas = time.perf_counter()

        def kare():
            t = min(1, (time.perf_counter() - bas) / 0.11)
            if t >= 1:
                self.animasyon = None
                self.ciz()
                return
            oran = 1 - (1 - t) ** 3
            for item, x, y, dx, dy in hareket:
                self.cv.coords(item, x + dx * oran, y + dy * oran)
            self.animasyon = self.after(14, kare)

        kare()

    def palet(self):
        return [
            self.alt,
            "#dbe5ff",
            "#adc9ff",
            "#74e4cf",
            "#68ddb2",
            "#ffda80",
            "#ffb46d",
            "#ff907e",
            "#ff7dac",
            "#cf9aff",
            "#b3a2ff",
            "#ffdb49",
        ]

    def taslar(self):
        g = self.oyun
        renk = self.palet()
        for s, row in enumerate(g.tahta):
            for c, n in enumerate(row):
                x, y = 90 + c * 135, 192 + s * 135
                son = g.hamle_sayisi and g.yeni == (s, c)
                self.kutu(x + 5, y + 5, 125, 125, renk[n.bit_length() - 1] if n else self.alt, 14)
                if son:
                    self.kutu(x + 105, y + 15, 13, 13, INK, 7)
                if n:
                    self.yazi(x + 67, y + 65, n, 44 if n < 1000 else 37, INK, 2, "center")
        self.bilgiler(
            [("Hedef", g.hedef), ("Hamle", g.hamle_sayisi), ("Puan", puan(g.skor_hesapla()))]
        )
        self.yazi(920, 361, "En büyük taş", 17, self.muted, 1, "center")
        self.yazi(920, 410, g.en_buyuk_sayi(), 39, self.gold, 2, "center")
        for i, (yon, ok) in enumerate(zip(["sol", "asagi", "sag", "yukari"], ["←", "↓", "→", "↑"])):
            self.buton(
                788 + (i % 3 if i < 3 else 1) * 92,
                546 if i < 3 else 479,
                81,
                57,
                ok,
                lambda d=yon: self.kaydir(d),
                GOLD,
                n=26,
            )
        self.yazi(920, 655, "Ok tuşları veya WASD ile kaydır.", 17, self.muted, a="center")
        self.yazi(920, 684, "Aynı sayıları birleştir, hedefe ulaş.", 17, self.muted, a="center")
