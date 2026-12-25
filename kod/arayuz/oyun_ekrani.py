import sqlite3
import time

from modeller.ilerleme import kazanilan
from modeller.katalog import KATALOG
from veritabani.veritabani import ZORLUKLAR

from .ikinci import EkOyunlar
from .mayin_ekrani import MayinEkrani
from .oyun_2048_ekrani import Oyun2048Ekrani
from .sudoku_ekrani import SudokuEkrani
from .tuval import MINT, puan
from .ucuncu import YeniTahta
from .yeni_oyunlar import YeniOyunlar

YONLER = {
    "Left": "sol",
    "Right": "sag",
    "Up": "yukari",
    "Down": "asagi",
    "a": "sol",
    "d": "sag",
    "w": "yukari",
    "s": "asagi",
}


class OyunEkrani(SudokuEkrani, MayinEkrani, Oyun2048Ekrani, YeniOyunlar, EkOyunlar, YeniTahta):
    def basla(self, i, gun=None, z=None, mod="normal", seed=None):
        self.mod = mod
        self.yardim = False
        self.son_kayit = time.monotonic()
        self.seed = seed
        self.limit = (60, 180, 300, 600)[self.sinir]
        self.eski = None
        self.ses("basla")
        self.i = i
        self.gunluk = gun
        zorluk = "Orta" if gun else z or ZORLUKLAR[self.seviye]
        opt = (
            {"ingilizce": self.en and not gun and mod not in ("kod", "duello")}
            if i in (3, 10)
            else {}
        )
        self.oyun = KATALOG[i].model(zorluk, self.uid, seed or gun, **opt)
        self.bayrak = self.kalem = self.kaydedildi = self.rekor = False
        self.notlar = {}
        self.sira_metni = ""
        self.uyari = self.sonuc = ""
        self.durum = "oyna"
        self.oyun.baslat()
        if i == 0:
            self.secim = tuple(self.oyun.bos_hucreler[0])
        if i == 1 and (gun or seed):
            self.oyun.hucre_ac((self.oyun.boyut - 1) // 2, (self.oyun.boyut - 1) // 2)
        self.git("oyun")
        if self.oyun.bitti:
            self.kontrol()

    def dur(self):
        if self.durum == "oyna":
            if self.i == 4 and len(self.oyun.acik) == 2:
                self.oyun.acik.clear()
            self.yeni_seviye = ZORLUKLAR.index(self.oyun.zorluk)
            self.oyun.duraklat()
            self.ayarla("durum", "bekle")
        elif self.durum == "bekle":
            self.oyun.devam()
            self.ayarla("durum", "oyna")
        else:
            self.git("menu")

    def kaydet(self):
        g = self.oyun
        if self.yardim:
            self.sonuc = "Yardımlı tur • Antrenman"
            self.ciz()
            return
        if self.mod in ("duello", "kod"):
            self.sonuc = (
                "Antrenman"
                if self.mod == "kod"
                else f"{self.oyuncular[len(self.turlar) - 1]} • {g.sure_yazisi()}"
            )
            self.ciz()
            return
        if self.user and not self.kaydedildi:
            try:
                eski = next(r["rekor"] for r in self.db.ozet(self.uid) if r["ad"] == g.ad)
                self.db.skor_ekle(
                    self.uid, g.ad, g.zorluk, g.skor, g.gecen_sure(), self.gunluk, self.zafer
                )
                self.eski = eski
                self.rekor = g.skor > (eski or 0)
                self.kaydedildi = True
                self.sonuc = "Yeni kişisel rekor!" if self.rekor else "Sonucun kaydedildi."
                self.sonuc += f"   +{kazanilan(g.zorluk, self.zafer, self.gunluk)} XP"
                if g.skor:
                    rows = self.db.siralama(g.ad, gunluk=self.gunluk)
                    sira = next((r["sira"] for r in rows if r["kullanici_id"] == self.uid), None)
                    if sira:
                        self.sira_metni = (
                            "Günlük" if self.gunluk else "Genel"
                        ) + f" sıralaman   #{sira}   /   {len(rows)}"
            except sqlite3.Error:
                self.sonuc = "Kaydedilemedi. Tekrar dene."
        elif not self.user:
            self.sonuc = "Misafir oyunu kaydedilmedi."
        self.ciz()

    def kontrol(self):
        g = self.oyun
        if g.bitti and self.durum == "oyna":
            if self.normal():
                with self.db.baglanti as db:
                    db.execute(
                        "DELETE FROM oturumlar WHERE oyuncu=? AND oyun=?", (self.uid, self.i)
                    )
            self.durum = "son"
            self.zafer = self.i == 0 or g.kazandi_mi()
            g.skor_hesapla()
            if self.mod in ("duello", "maraton"):
                self.turlar.append((self.zafer, g.skor, g.gecen_sure()))
            self.ses("zafer" if self.zafer else "bitis")
            self.kaydet()
        else:
            self.ciz()

    def oyun_tusu(self, key):
        if key == "Escape":
            self.dur()
        elif self.durum == "oyna":
            if self.i >= 20:
                self.tus3(key)
            elif self.i >= 9:
                self.tuslar2(key)
            if self.i in (5, 7) and key in YONLER:
                self.yon_tusu(YONLER[key])
            elif self.i in (7, 8) and key in ("BackSpace", "u"):
                self.yeni_hamle("geri")
            if self.i == 2 and key in YONLER:
                self.kaydir(YONLER[key])
            if self.i == 0:
                if key in YONLER:
                    s, c = self.secim
                    a, b = {"sol": (0, -1), "sag": (0, 1), "yukari": (-1, 0), "asagi": (1, 0)}[
                        YONLER[key]
                    ]
                    self.sec(s + a, c + b)
                if key in ("Delete", "BackSpace"):
                    self.sayi(0)
                if key.removeprefix("KP_").isdigit():
                    self.sayi(int(key.removeprefix("KP_")))
                if key == "n":
                    self.ayarla("kalem", not self.kalem)

    def bilgiler(self, veri):
        for j, (k, v) in enumerate(veri):
            x = 792 + j * 128
            self.yazi(x, 233, k, 16, self.muted, 1, "center")
            self.yazi(x, 271, v, 24, self.renk[self.i], 1, "center")
        self.cizgi(735, 306, 1105, 306)

    def oyun_ciz(self):
        g = self.oyun
        self.gorsel("logo", 60, 20, 39, 39)
        self.cizgi(0, 79, 1200, 79, self.renk[self.i], 3)
        if self.normal() and self.durum == "oyna":
            self.buton(
                477,
                18,
                236,
                43,
                "Antrenman   •   F1" if self.yardim else "Oyun koçu   •   F1",
                self.koc,
                icon="game",
            )
        self.yazi(110, 39, "Bulmaca Arenası", 23, b=2)
        self.gorsel("game" + str(self.i), 60, 98, 52, 52)
        baslik = self.isim
        if self.mod == "duello":
            baslik = (
                "Düello   •   "
                + self.oyuncular[min(1, len(self.turlar) - int(self.durum == "son"))]
            )
        if self.mod == "maraton":
            baslik = f"Arena Maratonu   •   {self.i + 1} / 9"
        if self.mod == "kod":
            baslik = self.seed
        if self.mod == "sure":
            baslik = "Zamana karşı"
        self.yazi(1140, 40, baslik, 17, self.muted, 1, "e", 340)
        if self.mod == "maraton" and self.durum == "oyna":
            self.buton(514, 20, 168, 39, "Turu geç", self.atla)
        self.yazi(128, 124, g.ad, 28, b=2, width=320)
        self.yazi(
            657,
            127,
            ("Günlük   •   " if self.gunluk else "") + g.zorluk + "    ×" + str(g.zorluk_carpani()),
            18,
            self.renk[self.i],
            1,
            "e",
        )
        self.simge("clock", 733, 128, self.muted, 22)
        self.zaman_id = self.yazi(755, 126, self.zaman(), 23, b=1)
        if self.durum == "oyna":
            self.buton(928, 105, 212, 45, "Duraklat    Esc", self.dur, icon="pause")
        self.kutu(60, 162, 600, 600, self.panel, 19, self.renk[self.i])
        self.kutu(700, 162, 440, 600, self.panel, 19, self.line)
        if self.durum == "bekle":
            self.gorsel("arena", 90, 193, 540, 126, 15)
            self.yazi(360, 411, "Oyun duraklatıldı", 30, b=2, a="center")
            self.yazi(
                360, 463, "Süreyi durdurduk. Hazır olduğunda devam et.", 17, self.muted, a="center"
            )
        else:
            getattr(self, KATALOG[self.i].ekran)()
        if self.durum != "oyna":
            self.alanlar.clear()
            self.kutu(700, 162, 440, 600, self.panel, 19, self.line)
            if self.durum == "son":
                self.simge("cup" if self.zafer else "flag", 920, 239, self.gold, 48)
                self.yazi(
                    920,
                    314,
                    "Kazandın!"
                    if self.zafer
                    else (
                        "Süre doldu"
                        if self.sonuc == "Süre doldu."
                        else "Tur geçildi"
                        if self.sonuc == "Bu tur geçildi."
                        else "Mayına bastın"
                        if self.i == 1
                        else "Denemeler bitti"
                        if self.i in (10, 13)
                        else "Hamle kalmadı"
                    ),
                    29,
                    b=2,
                    a="center",
                )
                self.yazi(920, 370, puan(g.skor) + " puan", 30, self.mint, 2, "center")
                if not self.zafer and self.i in (10, 13) and self.sonuc != "Süre doldu.":
                    self.sira_metni = "Çözüm   " + (
                        g.hedef if self.i == 10 else " ".join(str(x + 1) for x in g.hedef)
                    )
                if self.eski is not None and self.mod != "maraton":
                    self.yazi(
                        920,
                        491,
                        f"Önceki rekor {self.eski}    •    {g.skor - self.eski:+} puan",
                        14,
                        self.muted,
                        1,
                        "center",
                    )
                self.yazi(920, 419, self.sonuc, 17, self.muted, 1, "center")
                self.yazi(920, 465, self.sira_metni, 17, self.gold, 1, "center")
                if self.user and not self.kaydedildi and self.sonuc.startswith("Kaydedilemedi"):
                    self.buton(765, 452, 310, 42, "Kaydetmeyi dene", self.kaydet)
                self.sonuc_tus()
                self.buton(
                    765,
                    582,
                    310,
                    49,
                    "Rekabete dön" if self.mod in ("duello", "maraton") else "Liderlik tablosu",
                    lambda: (
                        self.git("rekabet")
                        if self.mod in ("duello", "maraton")
                        else self.lider_ac(self.i, self.gunluk)
                    ),
                    icon="cup",
                )
            else:
                self.gorsel("game" + str(self.i), 864, 247, 112, 112)
                self.buton(765, 434, 310, 49, "Devam et", self.dur, MINT, "play")
                if self.normal():
                    self.secenek(
                        759,
                        500,
                        322,
                        38,
                        ZORLUKLAR,
                        self.yeni_seviye,
                        lambda j: self.ayarla("yeni_seviye", j),
                    )
                    self.buton(
                        765,
                        548,
                        310,
                        42,
                        "Yeniden başlat",
                        lambda: self.basla(self.i, z=ZORLUKLAR[self.yeni_seviye]),
                    )
                elif self.mod == "duello":
                    self.buton(765, 502, 310, 49, "Turu bırak", self.atla)
                else:
                    self.buton(
                        765,
                        502,
                        310,
                        49,
                        "Yeniden başlat",
                        lambda: self.basla(
                            self.i,
                            self.gunluk,
                            g.zorluk,
                            self.mod,
                            self.seed,
                        ),
                    )
                self.yazi(
                    920,
                    607,
                    "Menüye dönünce tur kaydedilir."
                    if self.normal()
                    else "Çıkarsan bu tur kaydedilmez.",
                    16,
                    self.muted,
                    a="center",
                )
            self.buton(765, 646, 310, 49, "Menüye dön", lambda: self.git("menu"), icon="back")
