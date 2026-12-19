import customtkinter as ctk
from tkinter import messagebox


class ProfilEkrani(ctk.CTkFrame):
    def __init__(self, master, uygulama):
        super().__init__(master)
        self.uygulama = uygulama
        kullanici = self.uygulama.aktif_kullanici

        baslik = ctk.CTkLabel(self, text="Profil", font=("Arial", 28, "bold"))
        baslik.pack(pady=(40, 10))

        kullanici_adi_yazisi = ctk.CTkLabel(self, text=f"Kullanıcı adı: {kullanici.kullanici_adi}", font=("Arial", 16))
        kullanici_adi_yazisi.pack(pady=(0, 20))

        self.ad_soyad_girdi = ctk.CTkEntry(self, placeholder_text="Ad soyad", width=250)
        self.ad_soyad_girdi.insert(0, kullanici.ad_soyad)
        self.ad_soyad_girdi.pack(pady=10)

        self.sifre_girdi = ctk.CTkEntry(self, placeholder_text="Yeni şifre (boşsa değişmez)", show="*", width=250)
        self.sifre_girdi.pack(pady=10)

        self.sifre_tekrar_girdi = ctk.CTkEntry(self, placeholder_text="Yeni şifre tekrar", show="*", width=250)
        self.sifre_tekrar_girdi.pack(pady=10)

        guncelle_butonu = ctk.CTkButton(self, text="Bilgileri Güncelle", width=250, command=self.bilgileri_guncelle)
        guncelle_butonu.pack(pady=(20, 10))

        sil_butonu = ctk.CTkButton(self, text="Hesabı Sil", width=250, fg_color="#c0392b", hover_color="#962d22", command=self.hesabi_sil)
        sil_butonu.pack(pady=10)

        menu_butonu = ctk.CTkButton(self, text="Menüye Dön", width=250, command=self.menuye_don)
        menu_butonu.pack(pady=10)

    def bilgileri_guncelle(self):
        kullanici = self.uygulama.aktif_kullanici
        ad_soyad = self.ad_soyad_girdi.get()
        sifre = self.sifre_girdi.get()
        sifre_tekrar = self.sifre_tekrar_girdi.get()
        if sifre != sifre_tekrar:
            messagebox.showerror("Hata", "Şifreler aynı değil")
            return
        if sifre == "":
            sifre = kullanici.sifre
        try:
            kullanici.bilgileri_guncelle(ad_soyad, sifre)
            self.uygulama.veritabani.kullanici_guncelle(kullanici.id, kullanici.ad_soyad, kullanici.sifre)
        except Exception as hata:
            messagebox.showerror("Hata", str(hata))
            return
        self.sifre_girdi.delete(0, "end")
        self.sifre_tekrar_girdi.delete(0, "end")
        messagebox.showinfo("Bilgi", "Bilgileriniz güncellendi")

    def hesabi_sil(self):
        cevap = messagebox.askyesno("Hesabı Sil", "Hesabınız ve skorlarınız silinecek. Emin misiniz?")
        if not cevap:
            return
        try:
            self.uygulama.veritabani.kullanici_sil(self.uygulama.aktif_kullanici.id)
        except Exception as hata:
            messagebox.showerror("Hata", f"Hesap silinemedi: {hata}")
            return
        self.uygulama.aktif_kullanici = None
        messagebox.showinfo("Bilgi", "Hesabınız silindi")
        self.uygulama.ekran_degistir("giris")

    def menuye_don(self):
        self.uygulama.ekran_degistir("menu")
