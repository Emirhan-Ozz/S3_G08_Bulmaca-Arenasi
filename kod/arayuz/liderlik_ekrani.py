from datetime import datetime, timedelta

from modeller.sureli_oyun import sure_yazisi_yap as saat
from veritabani.veritabani import OYUNLAR, ZORLUKLAR

from .tuval import MINT, puan


def esle(s):
    return s.casefold().replace("ı", "i").replace(chr(775), "")


def ornekler(oyun, zorluk, gun, gunluk, hiz):
    # Salt okunur önizleme. SQLite bağlantısına erişmez.
    oyuncular = [
        "Nova",
        "Piksella",
        "Arda",
        "Kuzey",
        "Elif",
        "Atlas",
        "Mira",
        "Berk",
        "Ece",
        "Deniz",
        "Luna",
        "Mert",
        "Defne",
        "Yaman",
        "Can",
    ]
    rows = []
    for i, ad in enumerate(oyuncular):
        fark = 0 if gunluk else i % 10
        z = 1 if gunluk else (i + oyun) % 3
        if (gun and fark >= gun) or (zorluk and ZORLUKLAR[z] != zorluk):
            continue
        sure = 42 + i * 25 + oyun * 13
        skor = (
            [1500 - sure, 1000 - sure, 4012 - i * 140][oyun] if oyun < 3 else 1500 - sure - i * 12
        ) * (z + 1)
        rows.append(
            {
                "kullanici_id": -i - 50,
                "kullanici_adi": ad,
                "puan": skor,
                "sure": sure,
                "tarih": str((datetime.now() - timedelta(days=fark)).date()),
                "zorluk": ZORLUKLAR[z],
            }
        )
    rows.sort(key=lambda r: r["sure"] if hiz else -r["puan"])
    for i, r in enumerate(rows):
        r["sira"] = i + 1
    return rows


def kupa_hesapla(tablolar):
    """Her oyundan tek derece al. Eşitlikte daha çok galibiyet, sonra podyum sayısı öncelikli."""
    ozet = {}
    for tablo in tablolar:
        for oyuncu in tablo:
            uid = oyuncu["kullanici_id"]
            r = ozet.setdefault(
                uid,
                {
                    "kullanici_id": uid,
                    "kullanici_adi": oyuncu["kullanici_adi"],
                    "puan": 0,
                    "oyun": 0,
                    "birinci": 0,
                    "podyum": 0,
                },
            )
            r["oyun"] += 1
            r["puan"] += max(1, 11 - oyuncu["sira"])
            r["birinci"] += int(oyuncu["sira"] == 1)
            r["podyum"] += int(oyuncu["sira"] <= 3)

    def derece(r):
        return r["puan"], r["birinci"], r["podyum"]

    rows = sorted(ozet.values(), key=derece, reverse=True)
    for j, r in enumerate(rows):
        r["sira"] = rows[j - 1]["sira"] if j and derece(r) == derece(rows[j - 1]) else j + 1
    return rows


class LiderlikEkrani:
    def lider_ac(self, i, gun=None):
        self.oyun_filtre = i
        self.z_filtre = self.donem = 0
        self.gunluk_filtre = gun
        self.git("liderlik")

    def filtre(self, k, i):
        self.no = 0
        self.ayarla(k, i)

    def ara(self, s):
        if s != self.arama:
            self.arama = s
            self.no = 0
            self.ciz()

    def sayfala(self, adet, n, y):
        self.max_no = max(0, (adet - 1) // n)
        if self.max_no:
            self.yazi(600, y, f"{self.no + 1}   /   {self.max_no + 1}", 15, self.muted, 1, "center")
            for d, x, icon in [(-1, 510, "back"), (1, 653, "right")]:
                aktif = 0 <= self.no + d <= self.max_no
                if aktif:
                    self.kutu(x, y - 15, 37, 31, self.alt, 8)
                    self.alan(x, y - 15, 37, 31, lambda d=d: self.ayarla("no", self.no + d))
                self.simge(icon, x + 18, y, self.fg if aktif else self.line, 16)

    def oyuncu_simgesi(self, uid):
        ikon = self.simgeler.get(uid, 0)
        return f"game{ikon - 1}" if 1 <= ikon <= len(OYUNLAR) else f"avatar{abs(uid) % 5}"

    def podyum(self, rows):
        for yer, x in [(1, 60), (2, 798), (0, 429)]:
            c = ["#ffda75", "#d8e3ff", "#ffaf7d"][yer]
            y = 254 if not yer else 269
            h = 399 - y
            self.kutu(x, y, 342, h, ["#352d34", "#202b43", "#382337"][yer], 16, c)
            derece = rows[yer]["sira"] - 1 if yer < len(rows) else yer
            self.yazi(x + 25, y + 28, ["ŞAMPİYON", "İKİNCİ", "ÜÇÜNCÜ"][derece], 13, c, 1)
            self.simge("cup", x + 311, y + 28, c, 22)
            self.yazi(
                x + 303,
                y + h - 43,
                "0" + str(derece + 1),
                47,
                ["#615039", "#394868", "#623948"][yer],
                2,
                "e",
            )
            if yer >= len(rows):
                self.yazi(x + 25, y + h - 48, "Yerini al", 20, "#ddd9ef", 1)
                continue
            row = rows[yer]
            v = y + h - 55
            self.gorsel(self.oyuncu_simgesi(row["kullanici_id"]), x + 23, v - 24, 56, 48)
            self.yazi(x + 95, v - 17, row["kullanici_adi"], 18, "#ffffff", 1, width=150)
            if yer == 0:
                self.tac = self.gorsel("crown", x + 32, v - 51, 40, 24)
                self.tac_y = v - 51
            self.yazi(
                x + 95,
                v + 16,
                saat(row["sure"]) if self.hiz and self.oyun_filtre != -1 else puan(row["puan"]),
                24,
                c,
                2,
            )

    def liderlik(self):
        daily = self.gunluk_filtre
        i = self.oyun_filtre
        kupa = i == -1
        self.yazi(
            60,
            125,
            "Arena Kupası" if kupa else "Günün liderleri" if daily else "Liderlik tablosu",
            31,
            b=2,
        )
        self.secenek(
            391,
            104,
            274,
            43,
            ["En yüksek puan", "En hızlı zafer"],
            self.hiz,
            lambda j: self.filtre("hiz", j),
        )
        self.buton(
            923,
            105,
            217,
            41,
            "Gerçek skorlara dön" if self.demo else "Örnek tabloyu gör",
            lambda: self.filtre("demo", not self.demo),
            fg=self.gold if self.demo else self.muted,
        )
        self.yazi(
            893,
            125,
            "ÖRNEK VERİ" if self.demo else "Bu cihazdaki oyuncular",
            15,
            self.gold if self.demo else self.muted,
            1,
            "e",
        )
        if daily:
            self.buton(
                60, 170, 232, 45, "Genel sıralamaya dön", lambda: self.lider_ac(i), icon="back"
            )
            self.yazi(320, 192, f"{OYUNLAR[i]}    •    Orta    •    {daily}", 18, self.mint, 1)
        else:
            self.buton(
                550,
                202,
                202,
                40,
                "Arena Kupası",
                lambda: self.filtre("oyun_filtre", -1),
                "#ffe298" if kupa else None,
                "cup",
            )
            self.buton(
                60,
                153,
                1080,
                40,
                (OYUNLAR[i] + "    •    Oyun değiştir")
                if not kupa
                else "Tüm oyunlar    •    Oyun seç",
                lambda: self.liste_ac("liderlik"),
                icon="game",
            )
            self.secenek(
                60,
                202,
                465,
                40,
                ["Tümü", *ZORLUKLAR],
                self.z_filtre,
                lambda j: self.filtre("z_filtre", j),
            )
            self.secenek(
                777,
                202,
                363,
                40,
                ["Tümü", "30 gün", "7 gün", "Bugün"],
                self.donem,
                lambda j: self.filtre("donem", j),
            )
        z = ZORLUKLAR[self.z_filtre - 1] if self.z_filtre else None
        gun = [0, 30, 7, 1][self.donem]

        def tablo(indeks):
            if self.demo:
                return ornekler(indeks, z, gun, daily, self.hiz)
            return self.db.siralama(OYUNLAR[indeks], z, gun, daily, self.hiz)

        self.simgeler = dict(self.db.baglanti.execute("SELECT oyuncu,avatar FROM tercihler"))
        rows = kupa_hesapla(tablo(j) for j in range(len(OYUNLAR))) if kupa else tablo(i)
        if not rows:
            self.gorsel("arena", 60, 269, 1080, 211, 20)
            self.simge("cup", 118, 331, "#ffdb86", 44)
            self.yazi(94, 389, "İlk sırayı sen al", 31, "white", 2)
            self.yazi(95, 432, "Bu seçimde henüz sonuç yok.", 17, "#dedaf7")
            self.yazi(
                600,
                530,
                "Otuz oyundaki derecelerini bir araya getir."
                if kupa
                else "Her oyuncunun en hızlı galibiyeti listelenir."
                if self.hiz
                else "Her oyuncunun en yüksek puanı listelenir.",
                22,
                b=1,
                a="center",
            )
            self.yazi(
                600,
                573,
                "Her oyunda birincilik 10, ikincilik 9 puan kazandırır. Onuncu ve sonrakiler 1 puan alır."
                if kupa
                else "Yalnızca süresi ve galibiyeti kayıtlı turlar yarışır."
                if self.hiz
                else "Eşit puanlarda kısa süre, ardından daha erken kaydedilen skor öne geçer.",
                17,
                self.muted,
                a="center",
            )
            if kupa:
                self.buton(
                    470,
                    625,
                    260,
                    48,
                    "Oyunlara dön" if self.user else "Giriş yap",
                    lambda: self.git("menu" if self.user else "giris"),
                    MINT,
                    "game",
                )
            elif self.user:
                self.buton(470, 625, 260, 48, "Oyna", lambda: self.basla(i, daily, z), MINT, "play")
            else:
                self.buton(470, 625, 260, 48, "Giriş yap", lambda: self.git("giris"), MINT, "user")
            self.max_no = 0
            return
        self.podyum(rows)
        me = next((r for r in rows if r["kullanici_id"] == self.uid), None)
        self.yazi(60, 432, f"{len(rows)} oyuncu", 21, b=1)
        metin = (
            "Örnek sonuçlar kaydedilmez."
            if self.demo
            else (
                "Sıran   #"
                + str(me["sira"])
                + "     •     "
                + (saat(me["sure"]) if self.hiz and not kupa else puan(me["puan"]) + " puan")
                if me
                else "Bu sıralamada henüz skorun yok."
            )
        )
        self.yazi(261, 432, metin, 16, self.mint if me else self.muted, 1)
        self.simge("search", 759, 433, self.muted, 19)
        self.yazi(778, 432, "Oyuncu ara", 15, self.muted)
        self.girdi("ara", 873, 413, 267, 40, ilk=self.arama, ara=self.ara)
        rows = [r for r in rows if esle(self.arama.strip()) in esle(r["kullanici_adi"])]
        self.kutu(60, 463, 1080, 276, self.panel, 16, self.line)
        for x, ad in [
            (96, "SIRA"),
            (192, "OYUNCU"),
            (522, "OYUN" if kupa else "ZORLUK"),
            (677, "BİRİNCİLİK" if kupa else "SÜRE"),
            (827, "PODYUM" if kupa else "TARİH"),
            (1040, "PUAN"),
        ]:
            self.yazi(x, 486, ad, 13, self.muted, 1)
        if not rows:
            self.yazi(600, 605, "Oyuncu bulunamadı.", 18, self.muted, 1, "center")
        for j, r in enumerate(rows[self.no * 5 : self.no * 5 + 5]):
            y = 530 + j * 45
            self.cizgi(80, y - 23, 1120, y - 23)
            ben = r["kullanici_id"] == self.uid
            if ben:
                self.kutu(69, y - 21, 1062, 42, self.alt, 8)
            c = self.mint if ben else self.fg
            self.yazi(97, y, "#" + str(r["sira"]), 16, c, 1)
            self.gorsel(self.oyuncu_simgesi(r["kullanici_id"]), 192, y - 12, 28, 24)
            self.yazi(235, y, r["kullanici_adi"] + ("   (sen)" if ben else ""), 16, c, 1, width=257)
            if kupa:
                self.yazi(522, y, f"{r['oyun']} / 30", 16, c, 1)
                self.yazi(677, y, r["birinci"], 16, self.gold, 1)
                self.yazi(827, y, r["podyum"], 16, c)
                self.yazi(1084, y, puan(r["puan"]), 18, self.mint, 1, "e")
                continue
            self.yazi(
                522,
                y,
                r["zorluk"],
                16,
                dict(zip(ZORLUKLAR, [self.mint, self.gold, self.red])).get(r["zorluk"]),
                1,
            )
            self.yazi(677, y, saat(r["sure"]), 17, self.mint if self.hiz else self.fg, self.hiz)
            self.yazi(827, y, ".".join((r["tarih"] or "—")[:10].split("-")[::-1]), 16, self.muted)
            self.yazi(1084, y, puan(r["puan"]), 18, c, 1, "e")
        self.sayfala(len(rows), 5, 767)
        if kupa:
            self.yazi(60, 766, "Her oyun için 10, 9, 8 … en az 1 puan.", 14, self.muted)
            self.yazi(
                1140, 766, "Eşitlikte önce birincilik, sonra podyum sayısı.", 14, self.muted, a="e"
            )
            return
        self.yazi(
            60,
            766,
            "Oyuncu başına en hızlı zafer" if self.hiz else "Oyuncu başına en iyi skor",
            14,
            self.muted,
        )
        self.yazi(
            1140,
            766,
            "Eşit sürede yüksek puan kazanır."
            if self.hiz
            else "Eşit puanda daha kısa süre kazanır.",
            14,
            self.muted,
            a="e",
        )
