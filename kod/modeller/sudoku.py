import random

from modeller.sureli_oyun import SureliOyun


class Sudoku(SureliOyun):
    def __init__(self, zorluk, kullanici_id):
        super().__init__("Sudoku", zorluk, kullanici_id)
        match self.zorluk:
            case "Kolay":
                self.bos_sayisi = 30
            case "Orta":
                self.bos_sayisi = 40
            case "Zor":
                self.bos_sayisi = 50
        self.hata_sayisi = 0
        self.cozum = []
        self.tahta = []
        self.bos_hucreler = []
        self.tahta_olustur()

    def tahta_olustur(self):
        sayilar = [1, 2, 3, 4, 5, 6, 7, 8, 9]
        random.shuffle(sayilar)
        for satir in range(9):
            cozum_satiri = []
            tahta_satiri = []
            for sutun in range(9):
                sira = (satir * 3 + satir // 3 + sutun) % 9
                cozum_satiri.append(sayilar[sira])
                tahta_satiri.append(sayilar[sira])
            self.cozum.append(cozum_satiri)
            self.tahta.append(tahta_satiri)
        self.hucreleri_bosalt()

    def hucreleri_bosalt(self):
        while len(self.bos_hucreler) < self.bos_sayisi:
            satir = random.randint(0, 8)
            sutun = random.randint(0, 8)
            if self.tahta[satir][sutun] != 0:
                self.tahta[satir][sutun] = 0
                self.bos_hucreler.append([satir, sutun])
