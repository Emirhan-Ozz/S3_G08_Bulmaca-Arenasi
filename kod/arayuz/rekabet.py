import random
import re

from modeller.katalog import OYUNLAR
from modeller.sureli_oyun import sure_yazisi_yap
from veritabani.veritabani import ZORLUKLAR

from .tuval import MINT, puan


def kod_oku(s):
    m = re.fullmatch(r"BA2-(\d{2})-([123])-([0-9A-Z]{6})", s.strip().upper(), re.ASCII)
    if not m or not 1 <= int(m[1]) <= len(OYUNLAR):
        raise ValueError("Geçersiz kod. Örnek biçim BA2-01-2-ABC123")
    return int(m[1]) - 1, int(m[2]) - 1, m[0]


class Rekabet:
    def kod_yap(self):
        self.paylas = f"BA2-{self.sec_oyun + 1:02}-{self.seviye + 1}-" + "".join(
            random.choices("ABCDEFGHJKLMNPQRSTUVWXYZ23456789", k=6)
        )
        self.hata = ""

    def kod_kopyala(self):
        self.clipboard_clear()
        self.clipboard_append(self.paylas)
        self.hata = "Kod kopyalandı."
        self.ciz()

    def kod_basla(self):
        try:
            i, z, kod = kod_oku(self.girdiler["kod"].get())
        except ValueError as e:
            self.hata = str(e)
            self.ciz()
            return
        self.basla(i, z=ZORLUKLAR[z], mod="kod", seed=kod)

    def rekabet_sec(self, k, i):
        setattr(self, k, i)
        self.kod_yap()
        self.ciz()

    def rekabet(self):
        self.yazi(60, 125, "Rekabet", 32, b=2)
        self.buton(900, 104, 240, 43, "Haftalık ve aylık ligler", self.lig_ac, icon="cup")
        self.secenek(
            60,
            171,
            1080,
            49,
            ["Düello", "Zamana karşı", "Arena Maratonu", "Bulmaca kodu"],
            self.rmod,
            lambda i: self.rekabet_sec("rmod", i),
        )
        self.kutu(60, 249, 515, 490, self.panel, 17, self.line)
        self.gorsel("arena", 77, 266, 481, 135, 14)
        self.yazi(
            96,
            308,
            ["İki oyuncu", "Zamana karşı", "Dokuz durak", "Aynı bulmaca"][self.rmod],
            26,
            "white",
            2,
        )
        self.yazi(
            96,
            355,
            [
                "Aynı cihaz • Sırayla",
                "Tek tur • Geri sayım",
                "9 oyun • Toplam puan",
                "Kodu paylaş ve karşılaştır",
            ][self.rmod],
            16,
            "white",
            1,
        )
        aciklama = [
            [
                "İkiniz de aynı tahtada sırayla oynarsınız.",
                "İlk oyuncu turu bitirince ekranı devreder.",
                "Önce zafer, sonra puan ve süre karşılaştırılır.",
                "Düello sonuçları profillere yazılmaz.",
            ],
            [
                "Süre dolmadan bulmacayı çöz.",
                "Süre biterse o tur 0 puanla kapanır.",
                "Yalnızca tamamladığın oyunlar kaydedilir.",
            ],
            [
                "İlk dokuz oyunu sırayla oyna. Her turun",
                "skoru toplamına eklenir. Bir turu geçersen",
                "o turdan puan alamazsın. Menüye dönmek",
                "maratonu sonlandırır.",
            ],
            [
                "Kodu bir arkadaşına gönder. Aynı sürümde",
                "aynı kod, oyun ve zorluğu da belirler.",
                "Kodu aşağıya yazarak aynı tahtayı aç.",
                "Kodlu turlar antrenmandır, skor kaydedilmez.",
            ],
        ][self.rmod]
        for j, line in enumerate(aciklama):
            self.yazi(93, 457 + j * 37, line, 17, self.muted)
        self.yazi(93, 666, "Çevrimdışı   •   Bulmaca Arenası 3.0", 15, self.mint, 1)
        self.kutu(594, 249, 546, 490, self.panel, 17, self.line)
        i = self.sec_oyun
        self.gorsel("game" + str(i if self.rmod != 2 else 0), 624, 276, 72, 72)
        self.yazi(714, 311, OYUNLAR[i] if self.rmod != 2 else "Sudoku ile başla", 22, b=1)
        if self.rmod != 2:
            self.buton(954, 289, 152, 45, "Oyun seç", lambda: self.liste_ac("rekabet"), icon="game")
        self.secenek(
            626, 367, 480, 47, ZORLUKLAR, self.seviye, lambda j: self.rekabet_sec("seviye", j)
        )
        if self.rmod == 3:
            self.yazi(627, 458, self.paylas, 20, self.mint, 1)
            self.buton(925, 438, 181, 43, "Kodu kopyala", self.kod_kopyala)
            self.yazi(627, 506, "Arkadaşının kodu", 15, self.muted, 1)
            self.girdi("kod", 626, 529, 480, 45)
            self.yazi(627, 596, self.hata, 15, self.gold, 1)
            self.buton(
                626,
                641,
                230,
                53,
                "Kendi kodumla oyna",
                lambda: self.basla(i, mod="kod", seed=self.paylas),
                MINT,
            )
            self.buton(869, 641, 237, 53, "Girilen kodla oyna", self.kod_basla)
        else:
            if self.rmod == 0:
                for j, ad in enumerate(("Oyuncu 1", "Oyuncu 2")):
                    self.yazi(630, 452 + j * 83, ad, 16, self.muted)
                    self.girdi(
                        "ad" + str(j),
                        626,
                        470 + j * 83,
                        480,
                        44,
                        ilk=self.adlar[j]
                        if self.adlar
                        else self.isim
                        if not j and self.user
                        else "",
                    )
            if self.rmod == 1:
                self.yazi(627, 475, "Süre sınırı", 18, b=1)
                self.secenek(
                    626,
                    515,
                    480,
                    50,
                    ["1 dk", "3 dk", "5 dk", "10 dk"],
                    self.sinir,
                    lambda j: self.ayarla("sinir", j),
                )
            if self.rmod == 2:
                for j in range(9):
                    self.gorsel("game" + str(j), 628 + j * 53, 502, 47, 47)
            self.buton(626, 642, 480, 54, "Başlat", self.rekabet_basla, MINT, "play", 18)

    def lig_ac(self):
        self.sekme = 5
        self.git("istatistik")

    def rekabet_basla(self):
        self.turlar = []
        if self.rmod == 0:
            self.oyuncular = [
                self.girdiler["ad" + str(j)].get().strip()[:18] or f"Oyuncu {j + 1}"
                for j in range(2)
            ]
            self.basla(self.sec_oyun, mod="duello", seed=str(random.getrandbits(60)))
        elif self.rmod == 1:
            self.basla(self.sec_oyun, mod="sure")
        else:
            self.basla(0, mod="maraton")

    def zaman(self):
        if self.mod == "sure":
            return sure_yazisi_yap(max(0, self.limit - self.oyun.gecen_sure()))
        return self.oyun.sure_yazisi()

    def sure_kontrol(self):
        if self.mod == "sure" and self.durum == "oyna" and self.oyun.gecen_sure() >= self.limit:
            self.atla()
            return True
        return False

    def atla(self):
        self.oyun.bitir()
        self.oyun.skor = 0
        self.zafer = False
        self.durum = "son"
        self.sonuc = "Süre doldu." if self.mod == "sure" else "Bu tur geçildi."
        if self.mod in ("maraton", "duello"):
            self.turlar.append((False, 0, self.oyun.gecen_sure()))
        self.ses("bitis")
        self.ciz()

    def sonraki(self):
        if self.mod == "duello":
            self.basla(self.i, mod="duello", seed=self.seed)
        elif self.mod == "maraton":
            self.basla(self.i + 1, mod="maraton")
        elif self.mod in ("kod", "sure"):
            self.basla(self.i, z=self.oyun.zorluk, mod=self.mod, seed=self.seed)
        else:
            self.basla(self.i, self.gunluk, self.oyun.zorluk)

    def sonuc_tus(self):
        if self.mod == "maraton":
            self.yazi(
                920,
                490,
                "Toplam   " + puan(sum(t[1] for t in self.turlar)) + " puan",
                16,
                self.mint,
                1,
                "center",
            )
            if self.i == 8:
                self.buton(765, 518, 310, 49, "Maraton özeti", lambda: self.git("ozet"), MINT)
                return
        if self.mod == "duello":
            if len(self.turlar) == 2:
                self.buton(765, 518, 310, 49, "Düello sonucu", lambda: self.git("ozet"), MINT)
            else:
                self.buton(765, 518, 310, 49, "Ekranı devret", lambda: self.git("devir"), MINT)
            return
        self.buton(
            765,
            518,
            310,
            49,
            "Sonraki oyun" if self.mod == "maraton" else "Tekrar oyna",
            self.sonraki,
            MINT,
            "play",
        )

    def devir(self):
        self.gorsel("arena", 60, 128, 1080, 210, 18)
        self.yazi(104, 216, "Sıra sende", 33, "#fff", 2)
        self.yazi(600, 444, self.oyuncular[1], 28, self.mint, 1, "center")
        self.buton(439, 529, 322, 54, "İkinci turu başlat", self.sonraki, MINT, "play")

    def tur_ozeti(self):
        baslik = "Maraton tamamlandı"
        if self.mod == "duello":
            a, b = [(w, s, -t) for w, s, t in self.turlar]
            baslik = "Berabere" if a == b else self.oyuncular[int(b > a)] + " kazandı!"
        self.yazi(60, 130, baslik, 30, b=2)
        if self.mod == "maraton":
            self.yazi(
                1140, 130, puan(sum(t[1] for t in self.turlar)) + " puan", 22, self.mint, 1, "e"
            )
        for j, (z, s, t) in enumerate(self.turlar):
            y = 178 + j * 55
            self.kutu(60, y, 1080, 49, self.panel, 11)
            self.yazi(
                86, y + 24, OYUNLAR[j] if self.mod == "maraton" else self.oyuncular[j], 17, b=1
            )
            self.yazi(
                477, y + 24, "Zafer" if z else "Tamamlanmadı", 16, self.mint if z else self.muted
            )
            self.yazi(830, y + 24, sure_yazisi_yap(t), 16)
            self.yazi(1114, y + 24, puan(s) + " puan", 17, b=1, a="e")
        self.buton(440, 700, 320, 49, "Rekabete dön", lambda: self.git("rekabet"), MINT)
