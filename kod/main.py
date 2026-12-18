import customtkinter as ctk
from tkinter import messagebox

from veritabani.veritabani import VeriTabani
from arayuz.giris_ekrani import GirisEkrani
from arayuz.kayit_ekrani import KayitEkrani
from arayuz.ana_menu import MenuEkrani
from arayuz.sudoku_ekrani import SudokuEkrani
from arayuz.mayin_ekrani import MayinEkrani
from arayuz.oyun_2048_ekrani import Oyun2048Ekrani
from arayuz.liderlik_ekrani import LiderlikEkrani
from arayuz.profil_ekrani import ProfilEkrani


class Uygulama(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Bulmaca Arenası")
        self.geometry("900x650")
        self.resizable(False, False)
        self.veritabani = VeriTabani()
        self.aktif_kullanici = None
        self.secili_zorluk = "Kolay"
        self.ekran = None
        self.protocol("WM_DELETE_WINDOW", self.kapat)
        self.ekran_degistir("giris")

    def ekran_degistir(self, ekran_adi):
        yeni_ekran = None
        match ekran_adi:
            case "giris":
                yeni_ekran = GirisEkrani(self, self)
            case "kayit":
                yeni_ekran = KayitEkrani(self, self)
            case "menu":
                yeni_ekran = MenuEkrani(self, self)
            case "sudoku":
                yeni_ekran = SudokuEkrani(self, self)
            case "mayin":
                yeni_ekran = MayinEkrani(self, self)
            case "2048":
                yeni_ekran = Oyun2048Ekrani(self, self)
            case "liderlik":
                yeni_ekran = LiderlikEkrani(self, self)
            case "profil":
                yeni_ekran = ProfilEkrani(self, self)
        if yeni_ekran is None:
            messagebox.showinfo("Bilgi", "Bu ekran henüz hazır değil")
            return
        if self.ekran is not None:
            self.ekran.destroy()
        self.ekran = yeni_ekran
        self.ekran.pack(fill="both", expand=True)

    def kapat(self):
        self.veritabani.baglanti.close()
        self.destroy()


def main():
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")
    uygulama = Uygulama()
    uygulama.mainloop()


main()
