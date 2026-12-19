import customtkinter as ctk


class LiderlikEkrani(ctk.CTkFrame):
    def __init__(self, master, uygulama):
        super().__init__(master)
        self.uygulama = uygulama
        self.satirlar = []

        baslik = ctk.CTkLabel(self, text="Liderlik Tablosu", font=("Arial", 32, "bold"))
        baslik.pack(pady=(40, 20))

        self.oyun_secimi = ctk.CTkSegmentedButton(self, values=["Sudoku", "Mayın Tarlası", "2048"], command=self.oyun_secildi)
        self.oyun_secimi.set("Sudoku")
        self.oyun_secimi.pack(pady=(0, 20))

        self.liste_alani = ctk.CTkFrame(self, corner_radius=15)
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
            yazi = ctk.CTkLabel(self.liste_alani, text="Henüz skor yok", font=("Arial", 16), width=470)
            yazi.grid(row=0, column=0, padx=20, pady=20)
            self.satirlar.append(yazi)
            return
        basliklar = ["#", "Kullanıcı", "Zorluk", "Puan", "Süre"]
        genislikler = [40, 160, 90, 100, 80]
        for sutun, baslik in enumerate(basliklar):
            yazi = ctk.CTkLabel(self.liste_alani, text=baslik, width=genislikler[sutun], font=("Arial", 14, "bold"), text_color="gray55")
            yazi.grid(row=0, column=sutun, padx=4, pady=(12, 6))
            self.satirlar.append(yazi)
        madalya_renkleri = {1: ("#b7860b", "#f2c94c"), 2: ("#6b7280", "#c0c7cf"), 3: ("#a0522d", "#e39b5b")}
        for sira, skor in enumerate(skorlar, start=1):
            degerler = [str(sira), skor.kullanici_adi, skor.zorluk, str(skor.puan), skor.sure_yazisi()]
            renk = ("gray14", "gray84")
            kalinlik = "normal"
            if sira in madalya_renkleri:
                renk = madalya_renkleri[sira]
                kalinlik = "bold"
            for sutun, deger in enumerate(degerler):
                yazi = ctk.CTkLabel(self.liste_alani, text=deger, width=genislikler[sutun], font=("Arial", 15, kalinlik), text_color=renk)
                yazi.grid(row=sira, column=sutun, padx=4, pady=3)
                self.satirlar.append(yazi)
        bosluk = ctk.CTkLabel(self.liste_alani, text="", height=6)
        bosluk.grid(row=len(skorlar) + 1, column=0)
        self.satirlar.append(bosluk)

    def menuye_don(self):
        self.uygulama.ekran_degistir("menu")
