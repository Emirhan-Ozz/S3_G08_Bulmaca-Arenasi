import sqlite3
import time
from datetime import datetime
from tkinter import filedialog, messagebox

from modeller.katalog import KATALOG
from modeller.koc import adim, plan
from veritabani.oturum import geri_yukle, sakla, yedek, yukle
from veritabani.veritabani import ZORLUKLAR

from arayuz.guncelle import SURUM
from arayuz.tuval import INK


class Atolye:
    def normal(self):
        return self.mod == "normal" and not self.gunluk

    def ara_kayit(self):
        if self.sayfa != "oyun" or not self.normal() or self.oyun.bitti:
            return True
        ek = [self.notlar, getattr(self, "secim", None), self.kalem, self.bayrak, self.yardim]
        try:
            with self.db.baglanti as db:
                db.execute(
                    "INSERT OR REPLACE INTO oturumlar VALUES(?,?,?,?)",
                    (self.uid, self.i, sakla(self.oyun, ek), time.time()),
                )
            self.son_kayit = time.monotonic()
            return True
        except (sqlite3.Error, TypeError):
            self.son_kayit = time.monotonic()
            messagebox.showwarning(self.tr("Kayıt"), self.tr("Oyun kaydedilemedi."), parent=self)
            return False

    def ac_oyun(self, i):
        if i in self.yarim:
            self.devam_et(i)
        else:
            self.basla(i)

    def devam_et(self, i):
        try:
            s = self.db.baglanti.execute(
                "SELECT veri FROM oturumlar WHERE oyuncu=? AND oyun=?", (self.uid, i)
            ).fetchone()[0]
            oyun, ek = yukle(i, self.uid, s)
            self.notlar, self.secim, self.kalem, self.bayrak, self.yardim = ek
        except (ValueError, TypeError, KeyError, IndexError, sqlite3.Error):
            if messagebox.askyesno(
                self.tr("Kayıt"), self.tr("Kayıt açılamadı. Yeni tur başlasın mı?"), parent=self
            ):
                self.basla(i)
            return
        self.seviye = ZORLUKLAR.index(oyun.zorluk)
        self.i = i
        self.oyun = oyun
        self.mod = "normal"
        self.gunluk = self.seed = self.eski = None
        self.rekor = self.kaydedildi = False
        self.uyari = self.sonuc = self.sira_metni = ""
        self.durum = "oyna"
        self.son_kayit = time.monotonic()
        self.git("oyun")

    def koc(self):
        if not self.normal() or self.durum != "oyna":
            return
        self.oyun.duraklat()
        try:
            mesaj = self.tr(
                "Bir sonraki adımı görmek bu turu antrenmana çevirir. Puan ve XP kaydedilmez. Devam edilsin mi?"
            )
            if self.yardim or messagebox.askyesno(self.tr("Oyun koçu"), mesaj, parent=self):
                self.yardim = True
                self.ara_kayit()
                aciklama = self.tr(getattr(self.oyun, "mesaj", ""))
                if self.i >= 20:
                    aciklama = self.tr(self.oyun.hata() or self.oyun.mesaj)
                ip = adim(self.i, self.oyun, self.en)
                messagebox.showinfo(
                    self.tr("Örnek çözüm adımı"),
                    (aciklama + "\n\n" if aciklama else "") + ip,
                    parent=self,
                )
        finally:
            self.oyun.devam()
            self.ciz()

    def antrenman(self):
        self.yazi(60, 130, "Günlük antrenman", 30, b=2)
        self.buton(912, 109, 228, 45, "Oyunlara dön", lambda: self.git("menu"), icon="back")
        self.yazi(
            60, 189, "Son sekiz sonuca göre üç oyun ve uygun zorluk seviyeleri.", 18, self.muted
        )
        for j, (i, z, ok) in enumerate(plan(self.veri["rows"])):
            k = KATALOG[i]
            x = 60 + 365 * j
            self.kutu(x, 234, 348, 428, self.panel, 18, self.line)
            self.gorsel(f"world{i}", x + 1, 235, 346, 162, 16)
            self.gorsel(f"game{i}", x + 117, 256, 114, 114)
            self.yazi(
                x + 22,
                432,
                ("Tamamlandı" if ok else ["Pratik yap", "Yeni bir oyun dene", "Kendini zorla"][j]),
                16,
                self.mint,
                1,
            )
            self.yazi(x + 22, 482, k.ad, 23, b=2)
            self.yazi(x + 22, 533, ZORLUKLAR[z] + "  •  " + k.bilgi[z], 17, self.muted)
            self.buton(
                x + 21,
                582,
                306,
                52,
                "Devam et" if i in self.yarim else "Oyna",
                lambda i=i, z=z: (
                    self.devam_et(i) if i in self.yarim else self.basla(i, z=ZORLUKLAR[z])
                ),
                k.renk,
                "play",
                17,
                INK,
            )
        self.yazi(
            60,
            710,
            "Günlük ilerlemeyi kaydetmek için giriş yap."
            if not self.user
            else "Bir zaferle günün hedefini tamamla.",
            16,
            self.muted,
        )

    def veri_tus(self, geri=False):
        tercih = {"parent": self, "filetypes": [("Arena", "*.arena")]}
        p = (
            filedialog.askopenfilename(**tercih)
            if geri
            else filedialog.asksaveasfilename(
                **tercih,
                defaultextension=".arena",
                initialfile="Arena-" + datetime.now().strftime("%Y%m%d-%H%M%S") + ".arena",
            )
        )
        if not p:
            return
        try:
            if geri:
                if not messagebox.askyesno(
                    self.tr("Geri yükle"),
                    self.tr(
                        "Bu cihazdaki tüm profiller ve skorlar değişecek. Önce otomatik yedek alınacak. Yalnızca kendi yedeğini seç. Devam edilsin mi?"
                    ),
                    parent=self,
                ):
                    return
                yedek(
                    self.db.baglanti,
                    self.ayar.with_name(
                        "Arena-" + datetime.now().strftime("%Y%m%d-%H%M%S") + ".arena"
                    ),
                )
                geri_yukle(self.db.baglanti, p)
                self.cikis()
            else:
                yedek(self.db.baglanti, p)
            mesaj = "İşlem tamamlandı."
        except (OSError, ValueError, TypeError, KeyError, sqlite3.Error, IndexError):
            mesaj = "Dosya açılamadı. Yeni bir ad veya geçerli bir Arena yedeği seç."
        messagebox.showinfo("Arena", self.tr(mesaj), parent=self)

    def sistem(self):
        self.yazi(60, 130, "Sistem", 30, b=2)
        self.buton(930, 106, 210, 44, "Ayarlar", lambda: self.git("ayar"), icon="back")
        self.kutu(60, 179, 1080, 550, self.panel, 17, self.line)
        self.yazi(94, 229, "Dil ve erişilebilirlik", 21, b=1)
        self.secenek(
            94,
            267,
            476,
            50,
            ["Türkçe", "English"],
            int(self.en),
            lambda j: self.ayarla("en", bool(j)),
        )
        self.buton(
            600,
            267,
            496,
            50,
            "Yüksek kontrast   •   " + ("Açık" if self.kontrast else "Kapalı"),
            lambda: self.ayarla("kontrast", not self.kontrast),
        )
        self.yazi(
            94,
            361,
            "F1  Koç     F2  Antrenman     F11  Tam ekran     Tab  Seç     Enter  Onayla     Esc  Mola",
            17,
            self.muted,
        )
        self.cizgi(94, 400, 1096, 400)
        self.yazi(94, 442, "Yerel veriler", 21, b=1)
        self.buton(94, 481, 476, 49, "Tüm hesapları yedekle", self.veri_tus)
        self.buton(600, 481, 496, 49, "Geri yükle", lambda: self.veri_tus(True))
        self.yazi(
            94,
            575,
            self.guncel_bilgi or "Bulmaca Arenası " + ".".join(map(str, SURUM)),
            17,
            self.mint,
            1,
            width=990,
        )
        self.buton(
            94,
            622,
            476,
            49,
            "Otomatik güncelleme kontrolü   •   " + ("Açık" if self.otomatik else "Kapalı"),
            lambda: self.ayarla("otomatik", not self.otomatik),
        )
        self.buton(600, 622, 496, 49, "Güncellemeleri denetle", self.guncelle)
