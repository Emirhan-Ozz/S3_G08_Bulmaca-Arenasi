import customtkinter as ctk
from tkinter import messagebox

from modeller.kullanici import Kullanici


class KayitEkrani(ctk.CTkFrame):
    def __init__(self, master, uygulama):
        super().__init__(master)
        self.uygulama = uygulama

        baslik = ctk.CTkLabel(self, text="Kayıt Ol", font=("Arial", 32, "bold"))
        baslik.pack(pady=(45, 5))

        alt_baslik = ctk.CTkLabel(self, text="Kullanıcı adı 3-15 karakter, şifrede en az bir rakam olmalı", text_color="gray55")
        alt_baslik.pack(pady=(0, 20))

        kart = ctk.CTkFrame(self, corner_radius=15)
        kart.pack()

        self.ad_soyad_girdi = ctk.CTkEntry(kart, placeholder_text="Ad soyad", width=260, height=36)
        self.ad_soyad_girdi.pack(padx=40, pady=(25, 8))

        self.kullanici_adi_girdi = ctk.CTkEntry(kart, placeholder_text="Kullanıcı adı", width=260, height=36)
        self.kullanici_adi_girdi.pack(padx=40, pady=8)

        self.sifre_girdi = ctk.CTkEntry(kart, placeholder_text="Şifre", show="*", width=260, height=36)
        self.sifre_girdi.pack(padx=40, pady=8)

        self.sifre_tekrar_girdi = ctk.CTkEntry(kart, placeholder_text="Şifre tekrar", show="*", width=260, height=36)
        self.sifre_tekrar_girdi.pack(padx=40, pady=8)

        kayit_butonu = ctk.CTkButton(kart, text="Kayıt Ol", width=260, height=36, command=self.kayit_ol)
        kayit_butonu.pack(padx=40, pady=(18, 8))

        geri_butonu = ctk.CTkButton(kart, text="Girişe Dön", width=260, height=36, fg_color="transparent", border_width=1, text_color=("gray20", "gray85"), command=self.girise_don)
        geri_butonu.pack(padx=40, pady=(8, 25))

    def kayit_ol(self):
        ad_soyad = self.ad_soyad_girdi.get()
        kullanici_adi = self.kullanici_adi_girdi.get()
        sifre = self.sifre_girdi.get()
        sifre_tekrar = self.sifre_tekrar_girdi.get()
        if sifre != sifre_tekrar:
            messagebox.showerror("Hata", "Şifreler aynı değil")
            return
        try:
            kullanici = Kullanici(kullanici_adi, sifre, ad_soyad)
            self.uygulama.veritabani.kullanici_ekle(kullanici.kullanici_adi, kullanici.sifre, kullanici.ad_soyad)
        except Exception as hata:
            messagebox.showerror("Hata", str(hata))
            return
        messagebox.showinfo("Bilgi", "Kayıt başarılı, giriş yapabilirsiniz")
        self.temizle()
        self.uygulama.ekran_degistir("giris")

    def temizle(self):
        self.ad_soyad_girdi.delete(0, "end")
        self.kullanici_adi_girdi.delete(0, "end")
        self.sifre_girdi.delete(0, "end")
        self.sifre_tekrar_girdi.delete(0, "end")

    def girise_don(self):
        self.uygulama.ekran_degistir("giris")
