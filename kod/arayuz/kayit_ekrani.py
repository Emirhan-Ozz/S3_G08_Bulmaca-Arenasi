import customtkinter as ctk
from tkinter import messagebox

from modeller.kullanici import Kullanici


class KayitEkrani(ctk.CTkFrame):
    def __init__(self, master, uygulama):
        super().__init__(master)
        self.uygulama = uygulama

        baslik = ctk.CTkLabel(self, text="Kayıt Ol", font=("Arial", 28, "bold"))
        baslik.pack(pady=(40, 30))

        self.ad_soyad_girdi = ctk.CTkEntry(self, placeholder_text="Ad soyad", width=250)
        self.ad_soyad_girdi.pack(pady=10)

        self.kullanici_adi_girdi = ctk.CTkEntry(self, placeholder_text="Kullanıcı adı", width=250)
        self.kullanici_adi_girdi.pack(pady=10)

        self.sifre_girdi = ctk.CTkEntry(self, placeholder_text="Şifre", show="*", width=250)
        self.sifre_girdi.pack(pady=10)

        self.sifre_tekrar_girdi = ctk.CTkEntry(self, placeholder_text="Şifre tekrar", show="*", width=250)
        self.sifre_tekrar_girdi.pack(pady=10)

        kayit_butonu = ctk.CTkButton(self, text="Kayıt Ol", width=250, command=self.kayit_ol)
        kayit_butonu.pack(pady=(20, 10))

        geri_butonu = ctk.CTkButton(self, text="Girişe Dön", width=250, command=self.girise_don)
        geri_butonu.pack(pady=10)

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
