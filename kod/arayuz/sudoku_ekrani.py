import customtkinter as ctk
from tkinter import messagebox

from modeller.sudoku import Sudoku


class HucreButonu(ctk.CTkButton):
    def __init__(self, master, ekran, satir, sutun):
        super().__init__(master, text="", width=42, height=42, font=("Arial", 18), command=self.tiklandi)
        self.ekran = ekran
        self.satir = satir
        self.sutun = sutun

    def tiklandi(self):
        self.ekran.hucre_sec(self.satir, self.sutun)


class SayiButonu(ctk.CTkButton):
    def __init__(self, master, ekran, sayi, yazi):
        super().__init__(master, text=yazi, width=42, height=36, command=self.tiklandi)
        self.ekran = ekran
        self.sayi = sayi

    def tiklandi(self):
        self.ekran.sayi_yaz(self.sayi)


class SudokuEkrani(ctk.CTkFrame):
    def __init__(self, master, uygulama):
        super().__init__(master)
        self.uygulama = uygulama
        self.oyun = Sudoku(self.uygulama.secili_zorluk, self.uygulama.aktif_kullanici.id)
        self.secili = None
        self.butonlar = []

        baslik = ctk.CTkLabel(self, text=f"Sudoku - {self.oyun.zorluk}", font=("Arial", 28, "bold"))
        baslik.pack(pady=(15, 5))

        bilgi = ctk.CTkFrame(self, fg_color="transparent")
        bilgi.pack(pady=(0, 5))
        self.sure_yazisi = ctk.CTkLabel(bilgi, text="Süre: 00:00", width=140)
        self.sure_yazisi.grid(row=0, column=0, padx=10)
        self.hata_yazisi = ctk.CTkLabel(bilgi, text="Hata: 0", width=260)
        self.hata_yazisi.grid(row=0, column=1, padx=10)
        self.ipucu_butonu = ctk.CTkButton(bilgi, text=f"İpucu ({self.oyun.ipucu_hakki})", width=120, command=self.ipucu_al)
        self.ipucu_butonu.grid(row=0, column=2, padx=10)

        tahta = ctk.CTkFrame(self, fg_color="transparent")
        tahta.pack()
        for satir in range(9):
            buton_satiri = []
            for sutun in range(9):
                buton = HucreButonu(tahta, self, satir, sutun)
                ust = 1
                sol = 1
                if satir % 3 == 0:
                    ust = 5
                if sutun % 3 == 0:
                    sol = 5
                buton.grid(row=satir, column=sutun, padx=(sol, 1), pady=(ust, 1))
                buton_satiri.append(buton)
            self.butonlar.append(buton_satiri)

        sayilar = ctk.CTkFrame(self, fg_color="transparent")
        sayilar.pack(pady=10)
        for sayi in range(1, 10):
            sayi_butonu = SayiButonu(sayilar, self, sayi, str(sayi))
            sayi_butonu.grid(row=0, column=sayi - 1, padx=2)
        sil_butonu = SayiButonu(sayilar, self, 0, "Sil")
        sil_butonu.grid(row=0, column=9, padx=2)

        menu_butonu = ctk.CTkButton(self, text="Menüye Dön", width=200, command=self.menuye_don)
        menu_butonu.pack(pady=5)

        self.tahtayi_guncelle()
        self.oyun.baslat()
        self.sure_guncelle()

    def tahtayi_guncelle(self):
        for satir in range(9):
            for sutun in range(9):
                buton = self.butonlar[satir][sutun]
                sayi = self.oyun.tahta[satir][sutun]
                if sayi == 0:
                    buton.configure(text="")
                else:
                    buton.configure(text=str(sayi))
                ayni_bolge = False
                if self.secili is not None:
                    secili_satir = self.secili[0]
                    secili_sutun = self.secili[1]
                    if satir == secili_satir or sutun == secili_sutun:
                        ayni_bolge = True
                    if satir // 3 == secili_satir // 3 and sutun // 3 == secili_sutun // 3:
                        ayni_bolge = True
                if [satir, sutun] not in self.oyun.bos_hucreler:
                    if ayni_bolge:
                        buton.configure(fg_color="gray35")
                    else:
                        buton.configure(fg_color="gray25")
                elif self.secili == [satir, sutun]:
                    buton.configure(fg_color="#d97706")
                elif ayni_bolge:
                    buton.configure(fg_color="#3b8ed0")
                else:
                    buton.configure(fg_color="#1f6aa5")

    def hucre_sec(self, satir, sutun):
        if [satir, sutun] not in self.oyun.bos_hucreler:
            return
        self.secili = [satir, sutun]
        self.tahtayi_guncelle()

    def sayi_yaz(self, sayi):
        if self.secili is None:
            messagebox.showinfo("Bilgi", "Önce bir hücre seçin")
            return
        try:
            sonuc = self.oyun.hamle_yap(self.secili[0], self.secili[1], sayi)
        except Exception as hata:
            messagebox.showerror("Hata", str(hata))
            return
        if not sonuc:
            self.hata_yazisi.configure(text=f"Hata: {self.oyun.hata_sayisi}  ·  {sayi} buraya uymuyor", text_color="#ef4444")
        else:
            self.hata_yazisi.configure(text=f"Hata: {self.oyun.hata_sayisi}", text_color=("gray14", "gray84"))
        self.tahtayi_guncelle()
        self.bitis_kontrol()

    def ipucu_al(self):
        try:
            hucre = self.oyun.ipucu_al()
        except Exception as hata:
            messagebox.showerror("Hata", str(hata))
            return
        if hucre is None:
            return
        self.secili = None
        self.ipucu_butonu.configure(text=f"İpucu ({self.oyun.ipucu_hakki})")
        self.tahtayi_guncelle()
        self.bitis_kontrol()

    def sure_guncelle(self):
        if not self.winfo_exists() or self.oyun.bitti:
            return
        self.sure_yazisi.configure(text=f"Süre: {self.oyun.sure_yazisi()}")
        self.after(1000, self.sure_guncelle)

    def bitis_kontrol(self):
        if not self.oyun.bitti:
            return
        puan = self.oyun.skor_hesapla()
        sure = self.oyun.gecen_sure()
        self.sure_yazisi.configure(text=f"Süre: {self.oyun.sure_yazisi()}")
        try:
            self.uygulama.veritabani.skor_ekle(self.oyun.kullanici_id, "Sudoku", self.oyun.zorluk, puan, sure)
        except Exception as hata:
            messagebox.showerror("Hata", f"Skor kaydedilemedi: {hata}")
        cevap = messagebox.askyesno("Tebrikler", f"Sudoku'yu çözdünüz!\nSüre: {self.oyun.sure_yazisi()}\nPuan: {puan}\n\nTekrar oynamak ister misiniz?")
        if cevap:
            self.uygulama.ekran_degistir("sudoku")

    def menuye_don(self):
        self.uygulama.ekran_degistir("menu")
