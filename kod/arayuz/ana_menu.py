import customtkinter as ctk


class MenuEkrani(ctk.CTkFrame):
    def __init__(self, master, uygulama):
        super().__init__(master)
        self.uygulama = uygulama

        baslik = ctk.CTkLabel(self, text="Bulmaca Arenası", font=("Arial", 32, "bold"))
        baslik.pack(pady=(70, 2))

        ad_soyad = self.uygulama.aktif_kullanici.ad_soyad
        hosgeldin = ctk.CTkLabel(self, text=f"Hoş geldin, {ad_soyad}", font=("Arial", 16), text_color="gray55")
        hosgeldin.pack(pady=(0, 30))

        ayarlar = ctk.CTkFrame(self, fg_color="transparent")
        ayarlar.pack(pady=(0, 35))

        zorluk_yazisi = ctk.CTkLabel(ayarlar, text="Zorluk")
        zorluk_yazisi.grid(row=0, column=0, padx=(0, 8))
        self.zorluk_secimi = ctk.CTkSegmentedButton(ayarlar, values=["Kolay", "Orta", "Zor"], command=self.zorluk_secildi)
        self.zorluk_secimi.set(self.uygulama.secili_zorluk)
        self.zorluk_secimi.grid(row=0, column=1, padx=(0, 40))

        tema_yazisi = ctk.CTkLabel(ayarlar, text="Tema")
        tema_yazisi.grid(row=0, column=2, padx=(0, 8))
        tema_secimi = ctk.CTkSegmentedButton(ayarlar, values=["Koyu", "Açık"], command=self.tema_secildi)
        if ctk.get_appearance_mode() == "Light":
            tema_secimi.set("Açık")
        else:
            tema_secimi.set("Koyu")
        tema_secimi.grid(row=0, column=3)

        oyun_alani = ctk.CTkFrame(self, fg_color="transparent")
        oyun_alani.pack(pady=(0, 40))

        oyunlar = [
            ["Sudoku", "9x9 tahtayı satır, sütun ve kutu kuralına göre doldur", self.sudoku_ac],
            ["Mayın Tarlası", "Mayınlara basmadan bütün güvenli hücreleri aç", self.mayin_ac],
            ["2048", "Aynı sayıları birleştirip hedef sayıya ulaş", self.oyun_2048_ac]
        ]
        for sira, oyun in enumerate(oyunlar):
            kart = ctk.CTkFrame(oyun_alani, corner_radius=15)
            kart.grid(row=0, column=sira, padx=10)
            oyun_butonu = ctk.CTkButton(kart, text=oyun[0], width=200, height=100, font=("Arial", 22, "bold"), command=oyun[2])
            oyun_butonu.pack(padx=15, pady=(15, 8))
            aciklama = ctk.CTkLabel(kart, text=oyun[1], wraplength=190, text_color="gray55", height=40)
            aciklama.pack(padx=15, pady=(0, 15))

        alt_butonlar = ctk.CTkFrame(self, fg_color="transparent")
        alt_butonlar.pack()

        liderlik_butonu = ctk.CTkButton(alt_butonlar, text="Liderlik Tablosu", width=170, height=36, command=self.liderlik_ac)
        liderlik_butonu.grid(row=0, column=0, padx=8)
        profil_butonu = ctk.CTkButton(alt_butonlar, text="Profil", width=170, height=36, command=self.profil_ac)
        profil_butonu.grid(row=0, column=1, padx=8)
        cikis_butonu = ctk.CTkButton(alt_butonlar, text="Çıkış Yap", width=170, height=36, fg_color="transparent", border_width=1, text_color=("gray20", "gray85"), command=self.cikis_yap)
        cikis_butonu.grid(row=0, column=2, padx=8)

    def zorluk_secildi(self, zorluk):
        self.uygulama.secili_zorluk = zorluk

    def tema_secildi(self, tema):
        if tema == "Açık":
            ctk.set_appearance_mode("light")
        else:
            ctk.set_appearance_mode("dark")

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
