from .tuval import MINT


class MayinEkrani:
    def ac(self, s, c, bayrak=False):
        g = self.oyun
        if bayrak:
            g.bayrak_koy(s, c)
        else:
            g.hucre_ac(s, c)
        self.kontrol()

    def mayin(self):
        g = self.oyun
        w = 540 / g.boyut
        renk = [
            None,
            self.mint,
            self.purple,
            self.gold,
            self.red,
            self.fg,
            self.muted,
            self.fg,
            self.fg,
        ]
        for s in range(g.boyut):
            for c in range(g.boyut):
                x, y = 90 + w * c, 192 + w * s
                acik = g.acik[s][c]
                bomb = g.bitti and g.mayinlar[s][c]
                arka = self.bg if acik else self.alt
                self.kutu(
                    x + 2,
                    y + 2,
                    w - 4,
                    w - 4,
                    self.red if bomb and acik else arka,
                    7,
                    None if acik else self.line,
                )
                if bomb:
                    self.gorsel("game1", x + 6, y + 6, w - 12, w - 12)
                elif acik:
                    n = g.komsu_mayin_sayisi(s, c)
                    if n:
                        self.yazi(x + w / 2, y + w / 2, n, w * 0.4, renk[n], 1, "center")
                elif g.bayraklar[s][c]:
                    self.simge("flag", x + w / 2, y + w / 2, self.gold, w * 0.52)
                if not acik and not g.bitti:
                    self.alan(
                        x,
                        y,
                        w,
                        w,
                        lambda s=s, c=c: self.ac(s, c, self.bayrak),
                        lambda s=s, c=c: self.ac(s, c, True),
                        False,
                    )
        self.bilgiler(
            [
                ("Mayın", g.mayin_sayisi),
                ("Bayrak", g.mayin_sayisi - sum(map(sum, g.bayraklar))),
                ("Açık", sum(map(sum, g.acik)) - int(g.patladi)),
            ]
        )
        self.buton(
            740,
            335,
            360,
            54,
            "Bayrak modu   •   " + ("Açık" if self.bayrak else "Kapalı"),
            lambda: self.ayarla("bayrak", not self.bayrak),
            MINT if self.bayrak else None,
            "flag",
            17,
        )
        self.yazi(740, 449, "Nasıl oynanır?", 20, b=1)
        for j, ad in enumerate(
            [
                "Sol tıkla bir kare aç. Sağ tıkla mayın",
                "olduğunu düşündüğün kareyi işaretle.",
                "",
                "Her sayı, çevresindeki sekiz karede",
                "bulunan mayın sayısını gösterir.",
                "",
                "Tüm güvenli kareleri açarak kazan.",
            ]
        ):
            self.yazi(740, 498 + 27 * j, ad, 17, self.muted)
