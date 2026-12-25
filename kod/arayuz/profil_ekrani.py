import sqlite3

from modeller.kullanici import Kullanici
from modeller.sureli_oyun import sure_yazisi_yap as saat
from veritabani.veritabani import OYUNLAR

from .giris_ekrani import GirisEkrani
from .kayit_ekrani import KayitEkrani
from .tuval import MINT, puan


class ProfilEkrani(GirisEkrani, KayitEkrani):
    def form(self):
        p = self.sayfa
        baslik = {
            "giris": "Giriş yap",
            "kayit": "Hesap oluştur",
            "profil": "Profilim",
            "sil": "Hesabı sil",
        }[p]
        self.gorsel("arena", 60, 103, 1080, 149, 20)
        self.kutu(60, 242, 1080, 515, self.panel, 20, self.line)
        self.yazi(108, 303, baslik, 32, b=2)
        self.yazi(
            108,
            349,
            "@" + self.isim if self.user else "Skorlarını kaydet, sıralamada yerini al.",
            17,
            self.muted,
            width=380,
        )
        self.gorsel("avatar" + str(self.avatar), 111, 397, 112, 96)
        self.buton(108, 641, 302, 47, "Oyunlara dön", lambda: self.git("menu"), icon="back")
        self.cizgi(483, 292, 483, 705)
        alanlar = {
            "giris": [("id", "Kullanıcı adı"), ("pw", "Şifre")],
            "kayit": [
                ("name", "Ad soyad"),
                ("id", "Kullanıcı adı"),
                ("pw", "Şifre  ·  En az 8 karakter ve bir rakam"),
                ("again", "Şifre tekrarı"),
            ],
            "profil": [
                ("name", "Ad soyad"),
                ("pw", "Mevcut şifre"),
                ("new", "Yeni şifre  ·  Değiştirmeyeceksen boş bırak"),
            ],
            "sil": [("pw", "Silmek için mevcut şifreni gir")],
        }[p]
        if p == "sil":
            self.yazi(
                551, 315, "Tüm skorların ve hesabın kalıcı olarak silinecek.", 18, self.red, 1
            )
        if p == "profil":
            self.buton(108, 520, 302, 43, "Çıkış yap", self.cikis)
            self.buton(108, 575, 302, 43, "Hesabı sil", lambda: self.git("sil"), fg=self.red)
        y = {"giris": 339, "kayit": 276, "profil": 307, "sil": 397}[p]
        for k, etiket in alanlar:
            self.yazi(551, y, etiket, 15, self.muted, 1)
            self.girdi(
                k,
                550,
                y + 17,
                514,
                44,
                k not in ["name", "id"],
                self.user["ad_soyad"] if self.user and k == "name" else "",
            )
            y += 80
        self.yazi(551, y + 6, self.hata, 15, self.red, 1, width=523)
        self.buton(
            550,
            y + 32,
            514,
            48,
            "Değişiklikleri kaydet" if p == "profil" else baslik,
            self.gonder,
            "#ff8a99" if p == "sil" else MINT,
            fg="#12162a",
        )
        if p != "profil":
            ad, hedef = {
                "giris": ("Hesabın yok mu?   Kayıt ol", "kayit"),
                "kayit": ("Zaten üye misin?   Giriş yap", "giris"),
                "sil": ("Vazgeç", "profil"),
            }[p]
            self.buton(550, y + 92, 514, 45, ad, lambda: self.git(hedef))

    def gonder(self):
        data = {k: e.get() for k, e in self.girdiler.items()}
        ad = data.get("id", self.isim).strip()
        pw = data["pw"]
        try:
            if self.sayfa == "kayit":
                self.user = self.kayit(ad, pw, data)
            else:
                self.dogrula(ad, pw)
                if self.sayfa == "sil":
                    self.db.kullanici_sil(self.uid)
                    self.cikis()
                    return
                if self.sayfa == "profil":
                    yeni = data["new"]
                    isim = Kullanici.ad_kontrol(data["name"])
                    if yeni:
                        Kullanici(ad, yeni, isim)
                    self.db.kullanici_guncelle(self.uid, isim, yeni)
                self.user = self.db.kullanici_getir(ad)
            self.git("menu")
        except sqlite3.Error:
            self.hata = "Veritabanına erişilemedi. Yeniden dene."
            self.ciz()
        except ValueError as e:
            self.hata = str(e)
            self.ciz()

    def cikis(self):
        self.user = None
        self.git("menu")

    def istatistik(self):
        self.yazi(60, 132, "İstatistikler", 32, b=2)
        self.yazi(1140, 132, "@" + self.isim, 18, self.mint, 1, "e")
        ozet = {r["ad"]: r for r in self.db.ozet(self.uid)}
        for i, ad in enumerate(OYUNLAR):
            x = 60 + (i % 3) * 365
            y = 166 + (i // 3) * 76
            r = ozet[ad]
            self.kutu(x, y, 350, 67, self.panel, 12, self.line)
            self.gorsel("game" + str(i), x + 9, y + 8, 50, 50)
            self.yazi(x + 68, y + 19, ad, 17, b=1)
            self.yazi(x + 68, y + 45, f"{r['adet']} oyun   •   {r['zafer']} zafer", 14, self.muted)
            self.yazi(x + 330, y + 19, "Rekor", 13, self.muted, 1, "e")
            self.yazi(x + 330, y + 44, puan(r["rekor"]), 17, self.renk[i], 1, "e")
            self.alan(x, y, 350, 67, lambda i=i: self.lider_ac(i))
        self.yazi(60, 413, "Son oyunlar", 24, b=1)
        self.yazi(
            1140,
            413,
            "Toplam süre    " + saat(sum(r["sure"] for r in ozet.values())),
            16,
            self.muted,
            1,
            "e",
        )
        self.kutu(60, 454, 1080, 285, self.panel, 16, self.line)
        rows = self.db.gecmis(self.uid)
        if not rows:
            self.yazi(
                600,
                559,
                "Oyun geçmişin burada görünecek."
                if self.user
                else "Oyun geçmişini tutmak için giriş yap.",
                20,
                b=1,
                a="center",
            )
            self.buton(
                490,
                609,
                220,
                44,
                "Oyunlara dön" if self.user else "Giriş yap",
                lambda: self.git("menu" if self.user else "giris"),
                MINT,
            )
            return
        for i, row in enumerate(rows[self.no * 5 : self.no * 5 + 5]):
            y = 483 + i * 56
            if i:
                self.cizgi(83, y - 28, 1117, y - 28)
            self.gorsel("game" + str(OYUNLAR.index(row["ad"])), 84, y - 18, 36, 36)
            self.yazi(135, y, row["ad"], 17, b=1)
            self.yazi(
                335, y, row["zorluk"] + ("   •   Günlük" if row["gunluk"] else ""), 16, self.muted
            )
            self.yazi(
                519,
                y,
                {1: "Zafer", 0: "Yenilgi", None: "Eski kayıt"}[row["kazandi"]],
                16,
                self.mint if row["kazandi"] else self.muted,
            )
            self.yazi(660, y, saat(row["sure"]), 16, self.muted)
            self.yazi(806, y, puan(row["puan"]) + " puan", 16, b=1, a="e")
            self.yazi(1110, y, (row["tarih"] or "—")[:16], 16, self.muted, a="e")
        self.sayfala(len(rows), 5, 765)
