"""Bulmaca Arenası • Yerel masaüstü uygulaması."""

import json
import sys
import time
import tkinter as tk
from pathlib import Path
from tkinter import messagebox

import customtkinter as ctk
from arayuz.ana_menu import MenuEkrani
from arayuz.atolye import Atolye
from arayuz.ayarlar import Ayarlar
from arayuz.gelisim import Gelisim
from arayuz.guncelle import Guncelle
from arayuz.liderlik_ekrani import LiderlikEkrani
from arayuz.oyun_ekrani import OyunEkrani
from arayuz.profil_ekrani import ProfilEkrani
from arayuz.rekabet import Rekabet
from arayuz.tuval import ART, H, Tuval, W
from veritabani.veritabani import VeriTabani


def dosya():
    root = (
        Path(sys.executable).parent
        if getattr(sys, "frozen", False)
        else Path(__file__).resolve().parents[1]
    )
    db = root / "bulmaca_arenasi.db"
    eski = root / "kod" / "bulmaca_arenasi.db"
    return eski if not db.exists() and eski.exists() else db


class Uygulama(
    Tuval,
    Atolye,
    Guncelle,
    MenuEkrani,
    ProfilEkrani,
    LiderlikEkrani,
    OyunEkrani,
    Gelisim,
    Ayarlar,
    Rekabet,
    ctk.CTk,
):
    def __init__(self, path=None):
        super().__init__()
        self.title("Bulmaca Arenası 3.0")
        self.yarim = set()
        self.en = self.kontrast = self.otomatik = self.mesgul = False
        self.guncel_bilgi = ""
        self.son_kayit = time.monotonic()
        self.acilis = path is None
        self.ilk_an = time.monotonic()
        self.db = VeriTabani(path or dosya())
        self.ayar = Path(path or dosya()).with_name("ayarlar.json") if path != ":memory:" else None
        self.stil = self.grup = self.sekme = self.rmod = self.donem_lig = 0
        self.sinir = 1
        self.turlar = []
        self.adlar = None
        self.ses_duzeyi = 30
        self.sec_oyun = 3
        self.parca = self.ses_hata = self.sorgu = ""
        self.caliyor = False
        self.efekt = self.hareket = True
        self.gecis = 0
        self.misafir_fav = set()
        self.seviye = 0
        self.acik = False
        if self.ayar and self.ayar.is_file():
            try:
                data = json.loads(self.ayar.read_text(encoding="utf8"))
                self.en = bool(data.get("en"))
                self.kontrast = bool(data.get("kontrast"))
                self.otomatik = bool(data.get("otomatik"))
                self.acik = bool(data["acik"])
                self.ses_duzeyi = max(0, min(100, int(data.get("ses_duzeyi", 30))))
                self.stil = int(data.get("stil", 0)) % 5
                self.hareket = bool(data.get("hareket", True))
                self.efekt = bool(data.get("efekt", True))
                self.parca = str(data.get("parca", ""))
                self.misafir_fav = {
                    int(i) for i in data.get("fav", []) if str(i).isdigit() and 0 <= int(i) < 30
                }
                self.seviye = int(data["seviye"]) % 3
            except (OSError, ValueError, KeyError, TypeError):
                pass
        self.configure(fg_color="#0d1020")
        self.user = None
        self.tercih_oku()
        self.kod_yap()
        self.sayfa = "menu"
        self.son_gun = self.gun()[1]
        self.gunluk_filtre = None
        self.oyun_filtre = self.z_filtre = self.donem = self.max_no = self.no = 0
        self.arama = self.hata = ""
        self.hiz = 0
        self.demo = False
        self.tuval_kur()
        self.protocol("WM_DELETE_WINDOW", self.kapat)
        self.after(280, lambda: self.iconbitmap(str(ART / "arena.ico")))
        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        f = min(1.1, (sw - 48) / W, (sh - 110) / H)
        w, h = int(W * f), int(H * f)
        # Canvas zaten ekran piksellerine göre ölçeklendiğinden ikinci ölçeklemeyi atla.
        tk.Wm.wm_geometry(self, f"{w}x{h}+{(sw - w) // 2}+{max(10, (sh - h) // 2 - 35)}")
        tk.Wm.wm_minsize(self, min(840, w), min(560, h))
        self.after(250, self.saat)
        if self.otomatik:
            self.after(2100, self.guncelle)
        if self.acilis:
            self.after(950 if self.hareket else 50, self.hazir)
        self.after(100, self.canlandir)
        self.bind("<F11>", lambda e: self.ekran_tus())

    def hazir(self):
        self.acilis = False
        self.ciz()

    @property
    def uid(self):
        return self.user["id"] if self.user else -1

    @property
    def isim(self):
        return self.user["kullanici_adi"] if self.user else "Misafir"

    @property
    def avatar(self):
        return self.uid % 5 if self.user else 0

    def tema(self):
        self.ayarla("acik", not self.acik)

    def ayarla(self, k, v):
        setattr(self, k, v)
        self.ciz()

    def git(self, s):
        self.acilis = False
        if self.sayfa == "oyun" and s != "oyun" and not self.ara_kayit():
            return
        if self.sayfa == "rekabet" and s == "liste" and "ad0" in self.girdiler:
            self.adlar = [self.girdiler["ad" + str(j)].get() for j in range(2)]
        elif s != "rekabet" or self.sayfa != "liste":
            self.adlar = None
        for e in self.girdiler.values():
            e.destroy()
        self.girdiler.clear()
        self.cv.focus_set()
        self.gecis = time.monotonic()
        if s in ("menu", "istatistik", "profil", "liderlik"):
            self.tercih_oku()
        if s == "rekabet":
            self.kod_yap()
        if s == "menu":
            self.sorgu = ""
            self.grup = 0
        self.sayfa = s
        self.no = self.max_no = 0
        self.hiz = 0
        self.demo = False
        self.hata = self.arama = ""
        if s != "liderlik":
            self.gunluk_filtre = None
        self.ciz()

    def ciz(self):
        self.temizle()
        self.max_no = 0
        if self.acilis:
            self.gorsel("arena", 0, 0, 1200, 800)
            self.kutu(330, 253, 540, 294, "#101329", 28, "#7567ac")
            self.gorsel("logo", 557, 278, 86, 86)
            self.yazi(600, 415, "Bulmaca Arenası", 38, "white", 2, "center")
            self.yazi(600, 481, "3.0    /    30 oyun", 18, "#69ebd6", 1, "center")
        elif self.sayfa == "oyun":
            self.oyun_ciz()
        else:
            self.ust()
            {
                "menu": self.menu,
                "sistem": self.sistem,
                "antrenman": self.antrenman,
                "liderlik": self.liderlik,
                "istatistik": self.gelisim,
                "rekabet": self.rekabet,
                "liste": self.liste,
                "ayar": self.ayarlar,
                "devir": self.devir,
                "ozet": self.tur_ozeti,
            }.get(self.sayfa, self.form)()
        self.bitir_cizim()

    def tus(self, e):
        if self.acilis:
            self.hazir()
            return
        if self.sayfa == "oyun" and self.sure_kontrol():
            return
        if e.keysym == "F1" and self.sayfa == "oyun":
            self.koc()
            return
        if e.keysym == "F2" and self.sayfa == "menu":
            self.git("antrenman")
            return
        if e.keysym == "Escape" and self.sayfa != "oyun":
            self.git("menu")
        elif isinstance(e.widget, tk.Entry):
            if e.keysym == "Return" and self.sayfa == "rekabet" and self.rmod == 3:
                self.kod_basla()
            if e.keysym == "Return" and self.sayfa in ("giris", "kayit", "profil", "sil"):
                self.gonder()
        elif e.keysym in ("Return", "space") and self.odak >= 0:
            self.alanlar[self.odak][4]()
        elif self.sayfa == "oyun":
            key = e.char if self.i == 10 and e.char.isalpha() else e.keysym
            self.oyun_tusu(key)

    def teker(self, e):
        if self.sayfa in ("menu", "liderlik", "istatistik", "liste") and self.max_no:
            self.ayarla("no", max(0, min(self.max_no, self.no + (-1 if e.delta > 0 else 1))))

    def saat(self):
        if self.sayfa == "menu" and self.gun()[1] != getattr(self, "son_gun", None):
            self.son_gun = self.gun()[1]
            self.ciz()
        if self.sayfa == "oyun" and self.durum == "oyna" and not self.sure_kontrol():
            self.cv.itemconfigure(self.zaman_id, text=self.zaman())
            if self.normal() and time.monotonic() - self.son_kayit >= 5:
                self.ara_kayit()
        self.after(250, self.saat)

    def kapat(self):
        if self.sayfa == "oyun" and self.durum != "son":
            if self.durum == "oyna":
                self.dur()
            if self.normal() and not self.ara_kayit():
                return
            if not self.normal() and not messagebox.askyesno(
                self.tr("Çıkış"),
                self.tr("Bu tur kaydedilmeyecek. Çıkmak istiyor musun?"),
                parent=self,
            ):
                return
        if self.ayar:
            try:
                self.ayar.write_text(
                    json.dumps(
                        {
                            "acik": self.acik,
                            "en": self.en,
                            "kontrast": self.kontrast,
                            "otomatik": self.otomatik,
                            "seviye": self.seviye,
                            "stil": self.stil,
                            "hareket": self.hareket,
                            "efekt": self.efekt,
                            "ses_duzeyi": self.ses_duzeyi,
                            "parca": self.parca,
                            "fav": sorted(self.misafir_fav),
                        }
                    ),
                    encoding="utf8",
                )
            except OSError:
                pass
        self.muzik_dur()
        self.db.baglanti.close()
        self.font.cache_clear()
        from arayuz.tuval import resim

        resim.cache_clear()
        # Bu pencereye ait saat ve animasyonlar yeni bir Tk oturumuna taşınmasın.
        for job in self.tk.splitlist(self.tk.call("after", "info")):
            self.after_cancel(job)
        self.destroy()


if __name__ == "__main__":
    Uygulama().mainloop()
