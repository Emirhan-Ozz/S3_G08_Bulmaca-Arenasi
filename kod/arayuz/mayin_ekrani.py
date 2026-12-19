import customtkinter as ctk
from tkinter import messagebox

from modeller.mayin_tarlasi import MayinTarlasi


class HucreButonu(ctk.CTkButton):
    def __init__(self, master, ekran, satir, sutun):
        super().__init__(master, text="", width=36, height=36, font=("Arial", 16, "bold"), command=self.tiklandi)
        self.ekran = ekran
        self.satir = satir
        self.sutun = sutun
        self.bind("<Button-3>", self.sag_tiklandi)

    def tiklandi(self):
        self.ekran.hucre_tiklandi(self.satir, self.sutun)

    def sag_tiklandi(self, event):
        self.ekran.bayrak_tiklandi(self.satir, self.sutun)


class MayinEkrani(ctk.CTkFrame):
    def __init__(self, master, uygulama):
        super().__init__(master)
        self.uygulama = uygulama
        self.oyun = MayinTarlasi(self.uygulama.secili_zorluk, self.uygulama.aktif_kullanici.id)
        self.butonlar = []

        baslik = ctk.CTkLabel(self, text=f"Mayın Tarlası - {self.oyun.zorluk}", font=("Arial", 28, "bold"))
        baslik.pack(pady=(15, 5))

        bilgi = ctk.CTkFrame(self, fg_color="transparent")
        bilgi.pack(pady=(0, 5))
        self.sure_yazisi = ctk.CTkLabel(bilgi, text="Süre: 00:00", width=140)
        self.sure_yazisi.grid(row=0, column=0, padx=10)
        self.bayrak_yazisi = ctk.CTkLabel(bilgi, text=f"Kalan Bayrak: {self.oyun.mayin_sayisi}", width=140)
        self.bayrak_yazisi.grid(row=0, column=1, padx=10)

        tahta = ctk.CTkFrame(self, fg_color="transparent")
        tahta.pack()
        for satir in range(self.oyun.boyut):
            buton_satiri = []
            for sutun in range(self.oyun.boyut):
                buton = HucreButonu(tahta, self, satir, sutun)
                buton.grid(row=satir, column=sutun, padx=1, pady=1)
                buton_satiri.append(buton)
            self.butonlar.append(buton_satiri)

        menu_butonu = ctk.CTkButton(self, text="Menüye Dön", width=200, command=self.menuye_don)
        menu_butonu.pack(pady=10)

        self.oyun.baslat()
        self.sure_guncelle()

    def hucre_tiklandi(self, satir, sutun):
        if self.oyun.bitti:
            return
        self.oyun.hucre_ac(satir, sutun)
        self.tahtayi_guncelle()
        self.bitis_kontrol()

    def bayrak_tiklandi(self, satir, sutun):
        self.oyun.bayrak_koy(satir, sutun)
        self.tahtayi_guncelle()

    def tahtayi_guncelle(self):
        bayrak_sayisi = 0
        sayi_renkleri = {
            1: "#60a5fa",
            2: "#4ade80",
            3: "#f87171",
            4: "#c084fc",
            5: "#fb923c",
            6: "#2dd4bf",
            7: "#f9fafb",
            8: "#9ca3af"
        }
        for satir in range(self.oyun.boyut):
            for sutun in range(self.oyun.boyut):
                buton = self.butonlar[satir][sutun]
                if self.oyun.patladi and self.oyun.mayinlar[satir][sutun]:
                    buton.configure(text="*", fg_color="#b91c1c", text_color="white")
                elif self.oyun.acik[satir][sutun]:
                    sayi = self.oyun.komsu_mayin_sayisi(satir, sutun)
                    if sayi == 0:
                        buton.configure(text="", fg_color="gray25", hover_color="gray25")
                    else:
                        buton.configure(text=str(sayi), fg_color="gray25", hover_color="gray25", text_color=sayi_renkleri[sayi])
                elif self.oyun.bayraklar[satir][sutun]:
                    buton.configure(text="F", fg_color="#d97706", text_color="white")
                else:
                    buton.configure(text="", fg_color="#1f6aa5")
                if self.oyun.bayraklar[satir][sutun]:
                    bayrak_sayisi += 1
        kalan = self.oyun.mayin_sayisi - bayrak_sayisi
        self.bayrak_yazisi.configure(text=f"Kalan Bayrak: {kalan}")
        self.sure_yazisi.configure(text=f"Süre: {self.oyun.sure_yazisi()}")

    def sure_guncelle(self):
        if not self.winfo_exists():
            return
        if self.oyun.bitti:
            return
        self.sure_yazisi.configure(text=f"Süre: {self.oyun.sure_yazisi()}")
        self.after(1000, self.sure_guncelle)

    def bitis_kontrol(self):
        if not self.oyun.oyun_bitti_mi():
            return
        if not self.oyun.kazandi_mi():
            cevap = messagebox.askyesno("Oyun Bitti", f"Mayına bastınız!\nSüre: {self.oyun.sure_yazisi()}\n\nTekrar oynamak ister misiniz?")
            if cevap:
                self.uygulama.ekran_degistir("mayin")
            return
        puan = self.oyun.skor_hesapla()
        sure = self.oyun.gecen_sure()
        try:
            self.uygulama.veritabani.skor_ekle(self.oyun.kullanici_id, "Mayın Tarlası", self.oyun.zorluk, puan, sure)
        except Exception as hata:
            messagebox.showerror("Hata", f"Skor kaydedilemedi: {hata}")
        cevap = messagebox.askyesno("Tebrikler", f"Tüm mayınları buldunuz!\nSüre: {self.oyun.sure_yazisi()}\nPuan: {puan}\n\nTekrar oynamak ister misiniz?")
        if cevap:
            self.uygulama.ekran_degistir("mayin")

    def menuye_don(self):
        self.uygulama.ekran_degistir("menu")
