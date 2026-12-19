import customtkinter as ctk
from tkinter import messagebox


class ProfilEkrani(ctk.CTkFrame):
    def __init__(self, master, uygulama):
        super().__init__(master)
        self.uygulama = uygulama
        kullanici = self.uygulama.aktif_kullanici

        baslik = ctk.CTkLabel(self, text="Profil", font=("Arial", 32, "bold"))
        baslik.pack(pady=(40, 5))

        kullanici_adi_yazisi = ctk.CTkLabel(self, text=f"Kullanıcı adı: {kullanici.kullanici_adi}", font=("Arial", 15), text_color="gray55")
        kullanici_adi_yazisi.pack(pady=(0, 20))

        kart = ctk.CTkFrame(self, corner_radius=15)
        kart.pack()

        ad_soyad_yazisi = ctk.CTkLabel(kart, text="Ad soyad", anchor="w")
        ad_soyad_yazisi.pack(fill="x", padx=40, pady=(20, 0))

        self.ad_soyad_girdi = ctk.CTkEntry(kart, placeholder_text="Ad soyad", width=260, height=36)
        self.ad_soyad_girdi.insert(0, kullanici.ad_soyad)
        self.ad_soyad_girdi.pack(padx=40, pady=(2, 8))

        sifre_yazisi = ctk.CTkLabel(kart, text="Yeni şifre", anchor="w")
        sifre_yazisi.pack(fill="x", padx=40, pady=(4, 0))

        self.sifre_girdi = ctk.CTkEntry(kart, placeholder_text="Boş bırakırsan değişmez", show="*", width=260, height=36)
        self.sifre_girdi.pack(padx=40, pady=(2, 8))

        self.sifre_tekrar_girdi = ctk.CTkEntry(kart, placeholder_text="Yeni şifre tekrar", show="*", width=260, height=36)
        self.sifre_tekrar_girdi.pack(padx=40, pady=8)

        guncelle_butonu = ctk.CTkButton(kart, text="Bilgileri Güncelle", width=260, height=36, command=self.bilgileri_guncelle)
        guncelle_butonu.pack(padx=40, pady=(16, 8))

        sil_butonu = ctk.CTkButton(kart, text="Hesabı Sil", width=260, height=36, fg_color="#c0392b", hover_color="#962d22", command=self.hesabi_sil)
        sil_butonu.pack(padx=40, pady=(8, 22))

        menu_butonu = ctk.CTkButton(self, text="Menüye Dön", width=200, fg_color="transparent", border_width=1, text_color=("gray20", "gray85"), command=self.menuye_don)
        menu_butonu.pack(pady=18)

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
