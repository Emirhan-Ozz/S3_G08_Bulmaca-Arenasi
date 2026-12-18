import customtkinter as ctk


class LiderlikEkrani(ctk.CTkFrame):
    def __init__(self, master, uygulama):
        super().__init__(master)
        self.uygulama = uygulama
        self.satirlar = []

        baslik = ctk.CTkLabel(self, text="Liderlik Tablosu", font=("Arial", 28, "bold"))
        baslik.pack(pady=(40, 20))

        self.oyun_secimi = ctk.CTkSegmentedButton(self, values=["Sudoku", "Mayın Tarlası", "2048"], command=self.oyun_secildi)
        self.oyun_secimi.set("Sudoku")
        self.oyun_secimi.pack(pady=(0, 20))

        self.liste_alani = ctk.CTkFrame(self, width=500)
        self.liste_alani.pack(pady=10, padx=20)

        menu_butonu = ctk.CTkButton(self, text="Menüye Dön", width=250, command=self.menuye_don)
        menu_butonu.pack(pady=20)

        self.oyun_secildi("Sudoku")

    def oyun_secildi(self, oyun_adi):
        for satir in self.satirlar:
            satir.destroy()
        self.satirlar = []
        skorlar = self.uygulama.veritabani.skorlari_listele(oyun_adi)
        if len(skorlar) == 0:
            yazi = ctk.CTkLabel(self.liste_alani, text="Henüz skor yok", font=("Arial", 16))
            yazi.pack(padx=20, pady=10)
            self.satirlar.append(yazi)
            return
        for sira, skor in enumerate(skorlar, start=1):
            yazi = ctk.CTkLabel(self.liste_alani, text=skor.tablo_satiri(sira), font=("Arial", 16), anchor="w")
            yazi.pack(fill="x", padx=20, pady=4)
            self.satirlar.append(yazi)

    def menuye_don(self):
        self.uygulama.ekran_degistir("menu")
