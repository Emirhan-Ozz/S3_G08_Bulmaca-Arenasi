import customtkinter as ctk
from tkinter import messagebox

from modeller.kullanici import Kullanici


class GirisEkrani(ctk.CTkFrame):
    def __init__(self, master, uygulama):
        super().__init__(master)
        self.uygulama = uygulama

        baslik = ctk.CTkLabel(self, text="Bulmaca Arenası", font=("Arial", 32, "bold"))
        baslik.pack(pady=(60, 5))

        alt_baslik = ctk.CTkLabel(self, text="Sudoku  ·  Mayın Tarlası  ·  2048", text_color="gray55")
        alt_baslik.pack(pady=(0, 25))

        kart = ctk.CTkFrame(self, corner_radius=15)
        kart.pack()

        kart_basligi = ctk.CTkLabel(kart, text="Giriş Yap", font=("Arial", 20, "bold"))
        kart_basligi.pack(padx=40, pady=(25, 15))

        self.kullanici_adi_girdi = ctk.CTkEntry(kart, placeholder_text="Kullanıcı adı", width=260, height=36)
        self.kullanici_adi_girdi.pack(padx=40, pady=8)

        self.sifre_girdi = ctk.CTkEntry(kart, placeholder_text="Şifre", show="*", width=260, height=36)
        self.sifre_girdi.pack(padx=40, pady=8)

        giris_butonu = ctk.CTkButton(kart, text="Giriş Yap", width=260, height=36, command=self.giris_yap)
        giris_butonu.pack(padx=40, pady=(18, 8))

        kayit_butonu = ctk.CTkButton(kart, text="Hesabın yok mu? Kayıt Ol", width=260, height=36, fg_color="transparent", border_width=1, text_color=("gray20", "gray85"), command=self.kayit_ekranina_git)
        kayit_butonu.pack(padx=40, pady=(8, 25))

        self.kullanici_adi_girdi.bind("<Return>", self.giris_yap)
        self.sifre_girdi.bind("<Return>", self.giris_yap)

    def giris_yap(self, event=None):
        kullanici_adi = self.kullanici_adi_girdi.get().strip()
        sifre = self.sifre_girdi.get()
        if kullanici_adi == "" or sifre == "":
            messagebox.showerror("Hata", "Kullanıcı adı ve şifre boş bırakılamaz")
            return
        satir = self.uygulama.veritabani.giris_kontrol(kullanici_adi, sifre)
        if satir is None:
            messagebox.showerror("Hata", "Kullanıcı adı veya şifre hatalı")
            return
        self.uygulama.aktif_kullanici = Kullanici(satir[1], satir[2], satir[3], satir[0])
        self.temizle()
        self.uygulama.ekran_degistir("menu")

    def temizle(self):
        self.kullanici_adi_girdi.delete(0, "end")
        self.sifre_girdi.delete(0, "end")

    def kayit_ekranina_git(self):
        self.uygulama.ekran_degistir("kayit")
