import customtkinter as ctk


class MenuEkrani(ctk.CTkFrame):
    def __init__(self, master, uygulama):
        super().__init__(master)
        self.uygulama = uygulama

        baslik = ctk.CTkLabel(self, text="Bulmaca Arenası", font=("Arial", 28, "bold"))
        baslik.pack(pady=(40, 5))

        ad_soyad = self.uygulama.aktif_kullanici.ad_soyad
        hosgeldin = ctk.CTkLabel(self, text=f"Hoş geldin, {ad_soyad}", font=("Arial", 16))
        hosgeldin.pack(pady=(0, 25))

        zorluk_yazisi = ctk.CTkLabel(self, text="Zorluk seç")
        zorluk_yazisi.pack()

        self.zorluk_secimi = ctk.CTkSegmentedButton(self, values=["Kolay", "Orta", "Zor"], command=self.zorluk_secildi)
        self.zorluk_secimi.set(self.uygulama.secili_zorluk)
        self.zorluk_secimi.pack(pady=(5, 25))

        butonlar = [
            ["Sudoku", self.sudoku_ac],
            ["Mayın Tarlası", self.mayin_ac],
            ["2048", self.oyun_2048_ac],
            ["Liderlik Tablosu", self.liderlik_ac],
            ["Profil", self.profil_ac],
            ["Çıkış Yap", self.cikis_yap]
        ]
        for buton in butonlar:
            yeni_buton = ctk.CTkButton(self, text=buton[0], width=250, command=buton[1])
            yeni_buton.pack(pady=6)

    def zorluk_secildi(self, zorluk):
        self.uygulama.secili_zorluk = zorluk

    def sudoku_ac(self):
        self.uygulama.ekran_degistir("sudoku")

    def mayin_ac(self):
        self.uygulama.ekran_degistir("mayin")

    def oyun_2048_ac(self):
        self.uygulama.ekran_degistir("2048")

    def liderlik_ac(self):
        self.uygulama.ekran_degistir("liderlik")

    def profil_ac(self):
        self.uygulama.ekran_degistir("profil")

    def cikis_yap(self):
        self.uygulama.aktif_kullanici = None
        self.uygulama.ekran_degistir("giris")
