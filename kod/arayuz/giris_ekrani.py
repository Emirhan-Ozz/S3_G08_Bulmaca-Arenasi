import customtkinter as ctk
from tkinter import messagebox

from modeller.kullanici import Kullanici


class GirisEkrani(ctk.CTkFrame):
    def __init__(self, master, uygulama):
        super().__init__(master)
        self.uygulama = uygulama

        baslik = ctk.CTkLabel(self, text="Bulmaca Arenası", font=("Arial", 28, "bold"))
        baslik.pack(pady=(40, 30))

        self.kullanici_adi_girdi = ctk.CTkEntry(self, placeholder_text="Kullanıcı adı", width=250)
        self.kullanici_adi_girdi.pack(pady=10)

        self.sifre_girdi = ctk.CTkEntry(self, placeholder_text="Şifre", show="*", width=250)
        self.sifre_girdi.pack(pady=10)

        giris_butonu = ctk.CTkButton(self, text="Giriş Yap", width=250, command=self.giris_yap)
        giris_butonu.pack(pady=(20, 10))

        kayit_butonu = ctk.CTkButton(self, text="Kayıt Ol", width=250, command=self.kayit_ekranina_git)
        kayit_butonu.pack(pady=10)

    def giris_yap(self):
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
