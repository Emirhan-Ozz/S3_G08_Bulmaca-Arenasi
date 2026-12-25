from .tuval import INK, MINT, PURPLE


class SudokuEkrani:
    def sayi(self, n):
        g = self.oyun
        s, c = self.secim
        if [s, c] not in g.bos_hucreler:
            self.uyari = "Boş bir kare seç."
        elif self.kalem and n and not g.tahta[s][c]:
            self.notlar.setdefault((s, c), set()).symmetric_difference_update({n})
            self.uyari = ""
        elif not g.hamle_yap(s, c, n):
            self.uyari = "Yanlış sayı.   −20 puan"
        else:
            self.notlar.pop((s, c), None)
            self.uyari = ""
            if n:
                for (a, b), degerler in self.notlar.items():
                    if a == s or b == c or (a // 3, b // 3) == (s // 3, c // 3):
                        degerler.discard(n)
        self.kontrol()

    def ipucu(self):
        if self.oyun.ipucu_hakki:
            hucre = self.oyun.ipucu_al(self.secim)
            if hucre:
                self.secim = tuple(hucre)
                self.notlar.pop(self.secim, None)
                self.uyari = "İpucu kullanıldı.   −50 puan"
            self.kontrol()

    def sec(self, s, c):
        self.uyari = ""
        self.ayarla("secim", (s % 9, c % 9))

    def sudoku(self):
        g = self.oyun
        a, b = self.secim
        for s, row in enumerate(g.tahta):
            for c, n in enumerate(row):
                x, y = 90 + c * 60, 192 + s * 60
                secili = (s, c) == self.secim
                arka = self.panel
                if a == s or b == c or (s // 3, c // 3) == (a // 3, b // 3):
                    arka = self.alt
                if n and g.tahta[a][b] == n:
                    arka = "#544379" if not self.acik else "#d6c3fc"
                self.kutu(x, y, 60, 60, PURPLE if secili else arka, 0)
                renk = INK if secili else self.mint if [s, c] in g.bos_hucreler else self.fg
                if n:
                    self.yazi(x + 30, y + 29, n, 27, renk, 1, "center")
                else:
                    for z in self.notlar.get((s, c), ()):
                        self.yazi(
                            x + 10 + (z - 1) % 3 * 20,
                            y + 10 + (z - 1) // 3 * 20,
                            z,
                            14,
                            renk,
                            1,
                            "center",
                        )
                self.alan(x, y, 60, 60, lambda s=s, c=c: self.sec(s, c), tab=False)
        for i in range(10):
            w = 3 if i % 3 == 0 else 1
            c = self.muted if i % 3 == 0 else self.line
            self.cizgi(90, 192 + i * 60, 630, 192 + i * 60, c, w)
            self.cizgi(90 + i * 60, 192, 90 + i * 60, 732, c, w)
        self.bilgiler(
            [
                ("Kalan", sum(r.count(0) for r in g.tahta)),
                ("Hata", g.hata_sayisi),
                ("İpucu", g.ipucu_hakki),
            ]
        )
        for i in range(9):
            self.buton(
                740 + i % 3 * 124,
                331 + i // 3 * 67,
                112,
                55,
                str(i + 1),
                lambda i=i: self.sayi(i + 1),
                n=21,
            )
        self.buton(740, 540, 112, 45, "Sil", lambda: self.sayi(0))
        self.buton(
            864,
            540,
            112,
            45,
            "Notlar",
            lambda: self.ayarla("kalem", not self.kalem),
            MINT if self.kalem else None,
        )
        self.buton(988, 540, 112, 45, "İpucu", self.ipucu, PURPLE if g.ipucu_hakki else None)
        self.yazi(
            740,
            618,
            self.uyari
            or ("Not modu açık" if self.kalem else "Bir kare seç ve 1–9 arası sayı gir."),
            16,
            self.gold if self.uyari else self.muted,
            1,
        )
        self.yazi(740, 659, "Her satır, sütun ve 3 × 3 kutuda her", 16, self.muted)
        self.yazi(740, 685, "sayı yalnızca bir kez bulunmalı.", 16, self.muted)
