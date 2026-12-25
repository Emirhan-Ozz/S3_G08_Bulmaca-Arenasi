from collections import Counter
from datetime import date, timedelta

from modeller.ilerleme import ilerleme, kazanilan, lig_tablosu
from modeller.katalog import OYUNLAR

from .tuval import MINT, puan


class Gelisim:
    def tercih_oku(self):
        self.veri = ilerleme(self.db, self.uid)
        r = self.db.baglanti.execute(
            "SELECT avatar,cerceve,favori FROM tercihler WHERE oyuncu=?", (self.uid,)
        ).fetchone()
        self.ikon, self.halka = (r[0], r[1]) if r else (0, 0)
        self.fav = (
            set(map(int, r[2].split())) if r else self.misafir_fav if not self.user else set()
        )

    def tercih_kaydet(self):
        if self.user:
            with self.db.baglanti as db:
                db.execute(
                    "INSERT OR REPLACE INTO tercihler VALUES(?,?,?,?)",
                    (self.uid, self.ikon, self.halka, " ".join(map(str, sorted(self.fav)))),
                )

    def avatar_resmi(self):
        return "avatar" + str(self.avatar) if not self.ikon else "game" + str(self.ikon - 1)

    def cerceve(self):
        return [self.line, self.mint, self.purple, self.gold, self.red][self.halka]

    def ilerleme_cubugu(self, x, y, w):
        self.kutu(x, y, w, 8, self.alt, 4)
        pct = self.veri["xp"] % 100 if self.veri["level"] < 100 else 100
        if pct:
            self.kutu(x, y, max(8, w * pct / 100), 8, self.mint, 4)

    def gelisim(self):
        d = self.veri
        self.yazi(60, 119, "Gelişim", 29, b=2)
        self.yazi(
            1140,
            119,
            f"{self.isim}    •    {d['lig']}    •    Seviye {d['level']}    •    {d['xp']} XP",
            17,
            self.mint,
            1,
            "e",
            700,
        )
        self.secenek(
            60,
            151,
            1080,
            44,
            ["Özet", "Oyunlar", "Geçmiş", "Rozetler", "Görünüm", "Ligler"],
            self.sekme,
            lambda i: self.filtre("sekme", i),
        )
        if not self.user and self.sekme != 5:
            self.gorsel("arena", 60, 222, 1080, 211, 18)
            self.yazi(90, 292, "Kendi ligini keşfet", 30, "#fff", 2)
            self.yazi(90, 345, "Skor, rozet ve XP için bir hesap aç.", 18, "#eee")
            self.buton(394, 506, 198, 48, "Giriş yap", lambda: self.git("giris"), MINT)
            self.buton(608, 506, 198, 48, "Kayıt ol", lambda: self.git("kayit"))
            return
        [self.analiz, self.oyun_ozeti, self.gecmis_ciz, self.rozetler, self.gorunum, self.ligler][
            self.sekme
        ]()

    def analiz(self):
        d = self.veri
        rows = d["rows"]
        n = sum(d["adet"].values())
        wins = sum(d["zafer"].values())
        for j, (ad, s) in enumerate(
            [
                ("Toplam oyun", len(rows)),
                ("Galibiyet", wins),
                ("Kazanma", f"%{round(100 * wins / n)}" if n else "—"),
                ("Günlük seri", d["seri"]),
                ("Rozet", str(sum(a >= b for _, _, a, b, _ in d["rozet"])) + " / 70"),
            ]
        ):
            x = 60 + j * 218
            self.kutu(x, 219, 208, 95, self.panel, 15, self.line)
            self.yazi(x + 18, 245, ad, 15, self.muted, 1)
            self.yazi(x + 18, 284, s, 25, self.renk[j], 2)
        self.kutu(60, 334, 565, 244, self.panel, 14, self.line)
        self.yazi(84, 366, "Günlük XP   •   Son 7 gün", 18, b=1)
        bugun = date.today()
        xp = Counter()
        for r in rows:
            xp[str(r["tarih"])[:10]] += kazanilan(r["zorluk"], r["kazandi"], r["gunluk"])
        tarih = [bugun - timedelta(days=6 - i) for i in range(7)]
        tavan = max(1, max(xp[t.isoformat()] for t in tarih))
        for j, t in enumerate(tarih):
            x = 105 + j * 77
            a = xp[t.isoformat()]
            h = max(4, 99 * a / tavan)
            self.kutu(x - 17, 527 - h, 34, h, self.mint if a else self.line, 6)
            self.yazi(x, 510 - h, a, 13, self.muted, 1, "center")
            self.yazi(x, 550, t.strftime("%d.%m"), 13, self.muted, 0, "center")
        self.kutu(640, 334, 500, 244, self.panel, 14, self.line)
        self.yazi(661, 366, "Etkinlik   •   Son 12 hafta", 18, b=1)
        for j in range(84):
            t = bugun - timedelta(days=83 - j)
            say = d["gunler"][t.isoformat()]
            self.kutu(
                663 + j // 7 * 38,
                397 + j % 7 * 21,
                30,
                17,
                self.alt if not say else self.mint if say >= 3 else self.purple,
                4,
            )
        self.yazi(663, 557, "Mor  1–2 tur       Yeşil  3+ tur       Sağ alt  Bugün", 14, self.muted)
        sira = sorted(
            d["adet"], key=lambda ad: (d["zafer"][ad] / d["adet"][ad], d["adet"][ad]), reverse=True
        )
        self.kutu(60, 599, 1080, 146, self.panel, 14, self.line)
        for j, (ad, v) in enumerate(
            [
                ("En yüksek başarı", sira[0] if sira else "—"),
                ("Gelişim alanı", sira[-1] if len(sira) > 1 else "—"),
            ]
        ):
            self.yazi(85 + 324 * j, 635, ad, 16, self.muted, 1)
            self.yazi(85 + 324 * j, 676, v, 21, b=1)
            if v != "—":
                self.yazi(
                    85 + j * 324, 714, f"{d['zafer'][v]} zafer / {d['adet'][v]} tur", 15, self.muted
                )
        seviye = 0 if n < 3 or wins / n < 0.45 else 2 if wins / n >= 0.8 else 1
        self.yazi(760, 635, "Önerilen zorluk", 16, self.muted, 1)
        self.buton(
            760,
            666,
            328,
            46,
            ("Kolay", "Orta", "Zor")[seviye] + " ile oyna",
            lambda: self.oneri(seviye),
            MINT,
        )

    def oneri(self, i):
        self.seviye = i
        self.git("menu")

    def oyun_ozeti(self):
        ozet = {r["ad"]: r for r in self.db.ozet(self.uid)}
        self.sayfala(len(OYUNLAR), 16, 718)
        for i, ad in enumerate(OYUNLAR):
            if i // 16 != self.no:
                continue
            x = 60 + i % 4 * 272
            y = 220 + i % 16 // 4 * 115
            r = ozet[ad]
            self.kutu(x, y, 259, 96, self.panel, 13, self.line)
            self.gorsel("game" + str(i), x + 9, y + 19, 56, 56)
            self.yazi(x + 75, y + 21, ad, 17, b=1)
            self.yazi(x + 75, y + 48, f"{r['adet']} tur   •   {r['zafer']} zafer", 14, self.muted)
            self.yazi(x + 75, y + 73, "Rekor   " + puan(r["rekor"]), 14, self.renk[i], 1)
            self.alan(x, y, 259, 96, lambda i=i: self.lider_ac(i))

    def rozetler(self):
        liste = self.veri["rozet"]
        for i, (ad, alt, deger, hedef, ikon) in enumerate(liste[self.no * 10 : self.no * 10 + 10]):
            x, y = 60 + i % 2 * 547, 221 + i // 2 * 103
            self.kutu(x, y, 532, 93, self.panel, 13, self.mint if deger >= hedef else self.line)
            self.gorsel("game" + str(ikon), x + 19, y + 18, 56, 56)
            self.yazi(x + 95, y + 28, ad, 18, b=1)
            self.yazi(x + 95, y + 60, alt, 15, self.muted)
            self.yazi(
                x + 505,
                y + 46,
                "Kazanıldı" if deger >= hedef else f"{deger} / {hedef}",
                16,
                self.mint if deger >= hedef else self.muted,
                1,
                "e",
            )
        self.sayfala(len(liste), 10, 761)

    def giy(self, k, i):
        setattr(self, k, i)
        self.tercih_kaydet()
        self.ciz()

    def gorunum(self):
        self.yazi(60, 237, "Avatarlar", 22, b=1)
        level = self.veri["level"]
        for i in range(31):
            x = 60 + i % 8 * 136
            y = 269 + i // 8 * 89
            self.kutu(x, y, 127, 82, self.panel, 12, self.mint if self.ikon == i else self.line)
            self.gorsel(
                "game" + str(i - 1) if i else "avatar" + str(self.avatar), x + 40, y + 4, 47, 47
            )
            acik = level >= i
            self.yazi(
                x + 63,
                y + 65,
                "Seçili" if self.ikon == i else "Seç" if acik else f"Seviye {i}",
                14,
                self.mint if acik else self.muted,
                1,
                "center",
            )
            if acik:
                self.alan(x, y, 127, 82, lambda i=i: self.giy("ikon", i))
        self.yazi(60, 646, "Çerçeveler", 22, b=1)
        for i, c in enumerate([self.muted, self.mint, self.purple, self.gold, self.red]):
            x = 60 + i * 218
            self.kutu(x, 688, 201, 54, self.panel, 12, c)
            self.yazi(
                x + 100,
                715,
                "Seçili" if self.halka == i else "Seç" if level >= 5 * i else f"Seviye {i * 5}",
                16,
                c,
                1,
                "center",
            )
            if level >= 5 * i:
                self.alan(x, 688, 201, 54, lambda i=i: self.giy("halka", i))

    def ligler(self):
        self.secenek(
            60,
            219,
            390,
            44,
            ["Bu hafta", "Bu ay"],
            self.donem_lig,
            lambda i: self.filtre("donem_lig", i),
        )
        self.yazi(
            1140,
            242,
            "Her zafer 25 / 50 / 75 XP    •    Günlük zafer +20 XP",
            16,
            self.muted,
            1,
            "e",
        )
        t = date.today()
        bas = t.replace(day=1) if self.donem_lig else t - timedelta(days=t.weekday())
        rows = lig_tablosu(self.db, bas, t)
        if not rows:
            self.yazi(
                600, 480, "Bu dönemde henüz bir tur kaydedilmedi.", 20, self.muted, 1, "center"
            )
        for j, r in enumerate(rows[self.no * 7 : self.no * 7 + 7]):
            y = 289 + j * 64
            self.kutu(60, y, 1080, 56, self.panel, 10, self.line)
            self.yazi(86, y + 28, f"#{r[2]}", 17, self.gold, 1)
            self.yazi(170, y + 28, r[0], 17, b=1)
            self.yazi(1107, y + 28, f"{r[1]} XP", 18, self.mint, 1, "e")
        self.sayfala(len(rows), 7, 760)
