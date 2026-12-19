import customtkinter as ctk
from tkinter import messagebox

from modeller.oyun_2048 import Oyun2048


class Oyun2048Ekrani(ctk.CTkFrame):
    def __init__(self, master, uygulama):
        super().__init__(master)
        self.uygulama = uygulama
        self.oyun = Oyun2048(self.uygulama.secili_zorluk, self.uygulama.aktif_kullanici.id)
        self.renkler = {
            0: "#3c3c3c",
            2: "#eee4da",
            4: "#ede0c8",
            8: "#f2b179",
            16: "#f59563",
            32: "#f67c5f",
            64: "#f65e3b",
            128: "#edcf72",
            256: "#edcc61",
            512: "#edc850",
            1024: "#edc53f",
            2048: "#edc22e"
        }
        self.hucreler = []

        baslik = ctk.CTkLabel(self, text=f"2048 - {self.oyun.zorluk}", font=("Arial", 28, "bold"))
        baslik.pack(pady=(15, 5))

        bilgi = ctk.CTkFrame(self, fg_color="transparent")
        bilgi.pack(pady=(0, 10))
        hedef_yazisi = ctk.CTkLabel(bilgi, text=f"Hedef: {self.oyun.hedef}", width=120)
        hedef_yazisi.grid(row=0, column=0, padx=10)
        self.puan_yazisi = ctk.CTkLabel(bilgi, text="Puan: 0", width=120)
        self.puan_yazisi.grid(row=0, column=1, padx=10)
        self.hamle_yazisi = ctk.CTkLabel(bilgi, text="Hamle: 0", width=120)
        self.hamle_yazisi.grid(row=0, column=2, padx=10)

        tahta = ctk.CTkFrame(self, fg_color="#2b2b2b")
        tahta.pack(pady=5)
        for satir in range(4):
            hucre_satiri = []
            for sutun in range(4):
                hucre = ctk.CTkLabel(tahta, text="", width=85, height=85, corner_radius=8, font=("Arial", 26, "bold"))
                hucre.grid(row=satir, column=sutun, padx=5, pady=5)
                hucre_satiri.append(hucre)
            self.hucreler.append(hucre_satiri)

        yonler = ctk.CTkFrame(self, fg_color="transparent")
        yonler.pack(pady=10)
        yukari_butonu = ctk.CTkButton(yonler, text="Yukarı", width=90, command=self.yukari)
        yukari_butonu.grid(row=0, column=1, padx=4, pady=4)
        sol_butonu = ctk.CTkButton(yonler, text="Sol", width=90, command=self.sol)
        sol_butonu.grid(row=1, column=0, padx=4, pady=4)
        asagi_butonu = ctk.CTkButton(yonler, text="Aşağı", width=90, command=self.asagi)
        asagi_butonu.grid(row=1, column=1, padx=4, pady=4)
        sag_butonu = ctk.CTkButton(yonler, text="Sağ", width=90, command=self.sag)
        sag_butonu.grid(row=1, column=2, padx=4, pady=4)

        menu_butonu = ctk.CTkButton(self, text="Menüye Dön", width=200, command=self.menuye_don)
        menu_butonu.pack(pady=5)

        self.uygulama.bind("<Left>", self.sol_tus)
        self.uygulama.bind("<Right>", self.sag_tus)
        self.uygulama.bind("<Up>", self.yukari_tus)
        self.uygulama.bind("<Down>", self.asagi_tus)

        self.tahtayi_guncelle()

    def tahtayi_guncelle(self):
        for satir in range(4):
            for sutun in range(4):
                sayi = self.oyun.tahta[satir][sutun]
                hucre = self.hucreler[satir][sutun]
                renk = "#3c3a32"
                if sayi in self.renkler:
                    renk = self.renkler[sayi]
                yazi_rengi = "#f9f6f2"
                if sayi == 2 or sayi == 4:
                    yazi_rengi = "#776e65"
                if sayi == 0:
                    hucre.configure(text="", fg_color=renk)
                else:
                    hucre.configure(text=str(sayi), fg_color=renk, text_color=yazi_rengi)
        self.puan_yazisi.configure(text=f"Puan: {self.oyun.toplanan_puan}")
        self.hamle_yazisi.configure(text=f"Hamle: {self.oyun.hamle_sayisi}")

    def hamle(self, yon):
        if self.oyun.hamle_yap(yon):
            self.tahtayi_guncelle()
            if self.oyun.oyun_bitti_mi():
                self.oyun_sonu()

    def oyun_sonu(self):
        self.tuslari_coz()
        skor = self.oyun.skor_hesapla()
        try:
            self.uygulama.veritabani.skor_ekle(self.oyun.kullanici_id, "2048", self.oyun.zorluk, skor, None)
        except Exception as hata:
            messagebox.showerror("Hata", f"Skor kaydedilemedi: {hata}")
        if self.oyun.kazandi_mi():
            mesaj = f"Tebrikler, hedefe ulaştınız\nPuanınız: {skor}"
        else:
            mesaj = f"Hamle kalmadı\nPuanınız: {skor}"
        cevap = messagebox.askyesno("Oyun Bitti", mesaj + "\n\nTekrar oynamak ister misiniz?")
        if cevap:
            self.uygulama.ekran_degistir("2048")

    def sol(self):
        self.hamle("sol")

    def sag(self):
        self.hamle("sag")

    def yukari(self):
        self.hamle("yukari")

    def asagi(self):
        self.hamle("asagi")

    def sol_tus(self, event):
        self.hamle("sol")

    def sag_tus(self, event):
        self.hamle("sag")

    def yukari_tus(self, event):
        self.hamle("yukari")

    def asagi_tus(self, event):
        self.hamle("asagi")

    def tuslari_coz(self):
        self.uygulama.unbind("<Left>")
        self.uygulama.unbind("<Right>")
        self.uygulama.unbind("<Up>")
        self.uygulama.unbind("<Down>")

    def menuye_don(self):
        self.tuslari_coz()
        self.uygulama.ekran_degistir("menu")
