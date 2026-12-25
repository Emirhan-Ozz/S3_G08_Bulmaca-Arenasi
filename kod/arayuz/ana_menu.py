from datetime import date

from modeller.katalog import KATALOG
from veritabani.veritabani import OYUNLAR, ZORLUKLAR

from .tuval import INK, puan


class MenuEkrani:
    def ust(self):
        self.kutu(0, 0, 1200, 80, self.bg, 0)
        self.cizgi(0, 79, 1200, 79)
        self.gorsel("avatar0", 60, 25, 36, 31)
        self.yazi(108, 39, "Bulmaca", 23, b=2)
        self.yazi(
            114 + self.font(self.px(23), 2).measure("Bulmaca") / self.oran,
            39,
            "Arenası",
            23,
            self.mint,
            2,
        )
        self.alan(54, 16, 258, 47, lambda: self.git("menu"))
        for x, w, ad, icon, page in [
            (379, 132, "Oyunlar", "game", "menu"),
            (529, 135, "Liderlik", "cup", "liderlik"),
            (680, 163, "İstatistikler", "stat", "istatistik"),
        ]:
            secim = self.sayfa == page
            c = self.mint if secim else self.muted
            if secim:
                self.cizgi(x + 8, 78, x + w - 8, 78, c, 3)
            self.simge(icon, x + 23, 40, c, 22)
            self.yazi(x + 43, 39, ad, 17, c, 1)
            self.alan(
                x,
                16,
                w,
                49,
                lambda p=page: self.lider_ac(self.oyun_filtre) if p == "liderlik" else self.git(p),
            )
        self.kutu(900, 19, 42, 42, self.panel, 12, self.line)
        self.simge("moon" if self.acik else "sun", 921, 40, self.muted, 21)
        self.alan(900, 19, 42, 42, self.tema)
        self.kutu(956, 16, 184, 48, self.panel, 14, self.line)
        self.gorsel("avatar" + str(self.avatar), 970, 28, 28, 24)
        self.yazi(1011, 39, self.isim, 16, b=1, width=92)
        self.simge("down", 1118, 41, self.muted, 17)
        self.alan(956, 16, 184, 48, lambda: self.git("profil" if self.user else "giris"))

    def gun(self):
        bugun = date.today()
        return bugun.toordinal() % len(KATALOG), bugun.isoformat()

    def menu(self):
        i, gun = self.gun()
        best = {r["ad"]: r["rekor"] for r in self.db.ozet(self.uid)}
        tamam = bool(
            self.db.baglanti.execute(
                "SELECT 1 FROM skorlar WHERE kullanici_id=? AND gunluk=? AND kazandi=1",
                (self.uid, gun),
            ).fetchone()
        )
        self.gorsel("arena", 60, 97, 1080, 158, 19)
        self.simge("calendar", 95, 130, "#ffdb86", 18)
        self.yazi(115, 129, "GÜNLÜK MEYDAN OKUMA", 14, "#ffdb86", 1)
        self.yazi(83, 170, OYUNLAR[i], 33, "white", 2)
        self.yazi(86, 216, "Orta   •   " + KATALOG[i].hedef, 16, "#f0ecff")
        self.buton(
            407,
            127,
            166,
            43,
            "Tekrar oyna" if tamam else "Meydan oku",
            lambda: self.basla(i, gun),
            "#ffe298",
            "play",
            16,
        )
        self.simge("cup", 429, 202, "#ffffff", 18)
        self.yazi(445, 201, "Günün liderleri", 15, "#ffffff", 1)
        self.alan(407, 181, 166, 41, lambda: self.lider_ac(i, gun))
        self.yazi(60, 293, "Tüm oyunlar", 26, b=2)
        self.buton(
            249, 273, 173, 41, "Arena Kupası", lambda: self.lider_ac(-1), icon="cup", fg=self.gold
        )
        self.yazi(765, 293, "Zorluk", 16, self.muted, 1)
        self.secenek(838, 272, 302, 43, ZORLUKLAR, self.seviye, lambda j: self.ayarla("seviye", j))
        for j, k in enumerate(KATALOG):
            x = 60 + (j % 3) * 365
            y = 331 + (j // 3) * 143
            self.kutu(x, y, 350, 129, self.panel, 16, self.line)
            self.gorsel(f"scene{j}", x + 8, y + 8, 111, 113, 11)
            self.gorsel(f"game{j}", x + 21, y + 21, 85, 85)
            self.yazi(x + 135, y + 28, k.ad, 21, b=2)
            self.yazi(x + 135, y + 58, k.bilgi[self.seviye], 14, self.muted, 1)
            self.simge("cup", x + 249, y + 58, self.gold, 16)
            self.yazi(x + 264, y + 57, puan(best[k.ad]), 14, self.muted, 1, width=76)
            self.alan(x + 3, y + 3, 344, 123, lambda j=j: self.basla(j), tab=False)
            self.buton(
                x + 134, y + 80, 145, 36, "Oyna", lambda j=j: self.basla(j), k.renk, "play", 15, INK
            )
            self.buton(x + 287, y + 80, 46, 36, "", lambda j=j: self.lider_ac(j))
            self.simge("cup", x + 310, y + 98, self.renk[j], 18)
        if not self.user:
            self.yazi(60, 772, "Misafir oyunları kaydedilmez.", 14, self.muted)
            self.yazi(280, 772, "Giriş yap", 14, self.mint, 1)
            self.alan(270, 755, 88, 32, lambda: self.git("giris"))
        else:
            self.yazi(60, 772, "Skorların bu cihazda saklanır.", 14, self.muted)
        self.yazi(1140, 772, "Puan çarpanı   ×" + str(self.seviye + 1), 14, self.muted, 1, "e")
