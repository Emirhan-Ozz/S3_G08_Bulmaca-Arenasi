"""Bulmaca Arenası • Yerel masaüstü uygulaması."""

import json
import sys
import tkinter as tk
from pathlib import Path
from tkinter import messagebox

import customtkinter as ctk
from arayuz.ana_menu import MenuEkrani
from arayuz.liderlik_ekrani import LiderlikEkrani
from arayuz.oyun_ekrani import OyunEkrani
from arayuz.profil_ekrani import ProfilEkrani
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


class Uygulama(Tuval, MenuEkrani, ProfilEkrani, LiderlikEkrani, OyunEkrani, ctk.CTk):
    def __init__(self, path=None):
        super().__init__()
        self.title("Bulmaca Arenası")
        self.db = VeriTabani(path or dosya())
        self.ayar = Path(path or dosya()).with_name("ayarlar.json") if path != ":memory:" else None
        self.seviye = 0
        self.acik = False
        if self.ayar and self.ayar.is_file():
            try:
                data = json.loads(self.ayar.read_text(encoding="utf8"))
                self.acik = bool(data["acik"])
                self.seviye = int(data["seviye"]) % 3
            except (OSError, ValueError, KeyError, TypeError):
                pass
        self.configure(fg_color="#0d1020")
        self.user = None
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
        for e in self.girdiler.values():
            e.destroy()
        self.girdiler.clear()
        self.cv.focus_set()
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
        if self.sayfa == "oyun":
            self.oyun_ciz()
        else:
            self.ust()
            {"menu": self.menu, "liderlik": self.liderlik, "istatistik": self.istatistik}.get(
                self.sayfa, self.form
            )()
        self.bitir_cizim()

    def tus(self, e):
        if e.keysym == "Escape" and self.sayfa != "oyun":
            self.git("menu")
        elif isinstance(e.widget, tk.Entry):
            if e.keysym == "Return" and self.sayfa != "liderlik":
                self.gonder()
        elif e.keysym in ("Return", "space") and self.odak >= 0:
            self.alanlar[self.odak][4]()
        elif self.sayfa == "oyun":
            self.oyun_tusu(e.keysym)

    def teker(self, e):
        if self.sayfa in ("liderlik", "istatistik") and self.max_no:
            self.ayarla("no", max(0, min(self.max_no, self.no + (-1 if e.delta > 0 else 1))))

    def saat(self):
        if self.sayfa == "menu" and self.gun()[1] != getattr(self, "son_gun", None):
            self.son_gun = self.gun()[1]
            self.ciz()
        if self.sayfa == "oyun" and self.durum == "oyna":
            self.cv.itemconfigure(self.zaman_id, text=self.oyun.sure_yazisi())
        self.after(250, self.saat)

    def kapat(self):
        if self.sayfa == "oyun" and self.durum != "son":
            if self.durum == "oyna":
                self.dur()
            if not messagebox.askyesno(
                "Çıkış", "Bu tur kaydedilmeyecek. Çıkmak istiyor musun?", parent=self
            ):
                return
        if self.ayar:
            try:
                self.ayar.write_text(
                    json.dumps({"acik": self.acik, "seviye": self.seviye}), encoding="utf8"
                )
            except OSError:
                pass
        self.db.baglanti.close()
        self.font.cache_clear()
        from arayuz.tuval import resim

        resim.cache_clear()
        self.destroy()


if __name__ == "__main__":
    Uygulama().mainloop()
