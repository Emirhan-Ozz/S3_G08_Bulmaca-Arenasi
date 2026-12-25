from datetime import date

from modeller.katalog import GRUPLAR, KATALOG, OYUNLAR
from veritabani.veritabani import ZORLUKLAR

from .liderlik_ekrani import esle
from .tuval import INK, puan


class MenuEkrani:
    def ust(self):
        self.cizgi(0, 76, 1200, 76)
        self.gorsel("logo", 56, 17, 42, 42)
        self.yazi(106, 36, "Bulmaca", 22, b=2)
        self.yazi(
            112 + self.font(self.px(22), 2).measure("Bulmaca") / self.oran,
            36,
            "Arenası",
            22,
            self.mint,
            2,
        )
        self.alan(54, 16, 250, 47, lambda: self.git("menu"))
        for x, w, ad, icon, page in [
            (320, 125, "Oyunlar", "game", "menu"),
            (454, 122, "Rekabet", "flag", "rekabet"),
            (592, 124, "Liderlik", "cup", "liderlik"),
            (729, 143, "Gelişim", "stat", "istatistik"),
        ]:
            secim = self.sayfa == page
            c = self.mint if secim else self.muted
            if secim:
                self.cizgi(x + 5, 75, x + w - 7, 75, c, 3)
            self.simge(icon, x + 20, 39, c, 21)
            self.yazi(x + 39, 38, ad, 16, c, 1)
            self.alan(
                x,
                16,
                w,
                48,
                lambda p=page: self.lider_ac(self.oyun_filtre) if p == "liderlik" else self.git(p),
            )
        self.kutu(890, 17, 45, 44, self.panel, 11, self.line)
        self.yazi(912, 37, "⚙", 24, self.muted, 0, "center")
        self.alan(890, 17, 45, 44, lambda: self.git("ayar"))
        self.kutu(949, 14, 191, 48, self.panel, 14, self.line)
        self.kutu(957, 20, 40, 36, self.alt, 10, self.cerceve())
        self.gorsel(self.avatar_resmi(), 964, 26, 26, 23)
        self.yazi(1007, 37, self.isim if self.user else "Giriş yap", 16, b=1, width=96)
        self.simge("down", 1118, 39, self.muted, 17)
        self.alan(949, 14, 191, 48, lambda: self.git("profil" if self.user else "giris"))

    def gun(self):
        bugun = date.today()
        return bugun.toordinal() % len(KATALOG), bugun.isoformat()

    def liste_ac(self, yer):
        self.donus = yer
        self.git("liste")

    def oyun_sec(self, i):
        if self.donus == "liderlik":
            self.lider_ac(i)
        else:
            self.sec_oyun = i
            self.git("rekabet")

    def liste(self):
        self.yazi(60, 127, "Oyun seç", 29, b=2)
        self.buton(961, 103, 179, 44, "Geri", lambda: self.git(self.donus), icon="back")
        self.sayfala(len(KATALOG), 16, 731)
        for i, k in enumerate(KATALOG):
            if i // 16 != self.no:
                continue
            x, y = 60 + i % 4 * 272, 173 + i % 16 // 4 * 128
            self.kutu(x, y, 260, 101, self.panel, 13, self.line)
            self.gorsel("game" + str(i), x + 9, y + 20, 61, 61)
            self.yazi(x + 81, y + 41, k.ad, 18, b=1, width=174)
            self.yazi(x + 81, y + 70, k.bilgi[self.seviye], 14, self.renk[i], 1)
            self.alan(x, y, 260, 101, lambda i=i: self.oyun_sec(i))

    def katalog_filtre(self, k, v):
        if getattr(self, k) != v:
            self.no = 0
            self.ayarla(k, v)

    def favori(self, i):
        self.fav.symmetric_difference_update([i])
        self.tercih_kaydet()
        self.ciz()

    def menu(self):
        i, gun = self.gun()
        best = {r["ad"]: r["rekor"] for r in self.db.ozet(self.uid)}
        tamam = any(r["gunluk"] == gun and r["kazandi"] for r in self.veri["rows"])
        self.yarim = {
            r[0]
            for r in self.db.baglanti.execute(
                "SELECT oyun FROM oturumlar WHERE oyuncu=?", (self.uid,)
            )
        }
        self.gorsel("arena", 60, 93, 524, 154, 17)
        self.kutu(598, 93, 260, 154, self.panel, 15, self.line)
        self.gorsel("game29", 785, 107, 52, 52)
        self.yazi(620, 124, "ANTRENMAN", 14, self.purple, 1)
        self.yazi(620, 163, "Günün 3 oyunu", 19, b=2)
        self.buton(
            618, 192, 219, 37, "Planımı aç    F2", lambda: self.git("antrenman"), icon="right"
        )
        self.simge("calendar", 91, 122, "#ffdb86", 17)
        self.yazi(109, 122, "GÜNLÜK MEYDAN OKUMA", 13, "#ffdb86", 1)
        self.yazi(82, 159, OYUNLAR[i], 29, "white", 2)
        self.buton(
            84,
            191,
            157,
            37,
            "Tekrar oyna" if tamam else "Meydan oku",
            lambda: self.basla(i, gun),
            "#ffe298",
            "play",
            15,
        )
        self.simge("cup", 263, 210, "#fff", 17)
        self.yazi(278, 209, "Günün liderleri", 14, "#ffffff", 1)
        self.alan(247, 190, 148, 39, lambda: self.lider_ac(i, gun))
        self.kutu(872, 93, 268, 154, self.panel, 16, self.line)
        self.simge("cup", 904, 125, self.gold, 22)
        self.yazi(925, 124, self.veri["lig"] + " ligi", 18, b=1)
        self.yazi(895, 161, f"Seviye {self.veri['level']}", 15, self.mint, 1)
        self.yazi(1118, 161, f"{self.veri['xp']} XP", 15, self.muted, 1, "e")
        self.ilerleme_cubugu(895, 180, 222)
        self.yazi(
            895,
            214,
            f"{self.veri['seri']} günlük seri" if self.user else "Skor kaydı için giriş yap",
            14,
            self.muted,
        )
        self.simge("right", 1107, 215, self.mint, 17)
        self.alan(872, 93, 268, 154, lambda: self.git("istatistik" if self.user else "giris"))
        self.secenek(
            60,
            264,
            504,
            41,
            [*GRUPLAR, "Favori"],
            self.grup,
            lambda j: self.katalog_filtre("grup", j),
        )
        self.simge("search", 594, 285, self.muted, 18)
        self.girdi(
            "bul", 610, 264, 214, 41, ilk=self.sorgu, ara=lambda s: self.katalog_filtre("sorgu", s)
        )
        self.secenek(839, 264, 301, 41, ZORLUKLAR, self.seviye, lambda j: self.ayarla("seviye", j))
        grup = list(GRUPLAR.values())[self.grup] if self.grup < len(GRUPLAR) else sorted(self.fav)
        liste = [j for j in grup if esle(self.sorgu.strip()) in esle(self.tr(OYUNLAR[j]))]
        self.no = min(self.no, max(0, (len(liste) - 1) // 10))
        for s, j in enumerate(liste[self.no * 10 : self.no * 10 + 10]):
            k = KATALOG[j]
            x, y = 60 + s % 5 * 218, 321 + s // 5 * 213
            self.kutu(x, y, 208, 201, self.panel, 15, self.line)
            self.gorsel(f"world{j}", x + 1, y + 1, 206, 98, 14)
            self.kutu(x + 1, y + 86, 206, 14, self.panel, 0)
            self.cizgi(x + 2, y + 86, x + 206, y + 86, k.renk, 2)
            self.gorsel(f"game{j}", x + 67, y + 7, 74, 74)
            self.yazi(x + 13, y + 106, k.ad, 17, b=2, width=184)
            self.yazi(x + 13, y + 133, k.bilgi[self.seviye], 14, self.muted)
            self.yazi(x + 191, y + 133, puan(best[k.ad]), 14, self.renk[j], 1, "e")
            self.alan(x + 1, y + 1, 206, 142, lambda j=j: self.ac_oyun(j), tab=False)
            self.kutu(x + 8, y + 8, 33, 26, INK, 8)
            self.yazi(x + 24, y + 20, f"{j + 1:02}", 13, k.renk, 1, "center")
            self.kutu(x + 168, y + 8, 31, 30, INK, 10)
            self.yazi(
                x + 183,
                y + 22,
                "★" if j in self.fav else "☆",
                19,
                "#ffe082" if j in self.fav else "#fff",
                0,
                "center",
            )
            self.alan(x + 166, y + 6, 35, 34, lambda j=j: self.favori(j))
            self.buton(
                x + 12,
                y + 153,
                135,
                36,
                "Devam et" if j in self.yarim else "Oyna",
                lambda j=j: self.ac_oyun(j),
                k.renk,
                "play",
                15,
                INK,
            )
            self.buton(x + 155, y + 153, 41, 36, "", lambda j=j: self.lider_ac(j))
            self.simge("cup", x + 175, y + 171, self.renk[j], 18)
        if not liste:
            self.yazi(
                600,
                495,
                "Bir oyunu favorilere eklemek için yıldızına tıkla."
                if self.grup == 5 and not self.sorgu
                else "Aramaya uygun oyun bulunamadı.",
                20,
                self.muted,
                1,
                "center",
            )
        self.sayfala(len(liste), 10, 766)
        self.yazi(
            60,
            766,
            f"{len(liste)} oyun    •    {ZORLUKLAR[self.seviye]}    ×{self.seviye + 1}",
            15,
            self.muted,
            1,
        )
        self.buton(
            957, 747, 183, 39, "Arena Kupası", lambda: self.lider_ac(-1), icon="cup", fg=self.gold
        )
