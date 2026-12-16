import random

from modeller.sureli_oyun import SureliOyun


class MayinTarlasi(SureliOyun):
    def __init__(self, zorluk, kullanici_id):
        super().__init__("Mayın Tarlası", zorluk, kullanici_id)
        match self.zorluk:
            case "Kolay":
                self.boyut = 8
                self.mayin_sayisi = 10
            case "Orta":
                self.boyut = 10
                self.mayin_sayisi = 15
            case "Zor":
                self.boyut = 12
                self.mayin_sayisi = 25
        self.mayinlar = []
        self.acik = []
        self.bayraklar = []
        for satir in range(self.boyut):
            mayin_satiri = []
            acik_satiri = []
            bayrak_satiri = []
            for sutun in range(self.boyut):
                mayin_satiri.append(False)
                acik_satiri.append(False)
                bayrak_satiri.append(False)
            self.mayinlar.append(mayin_satiri)
            self.acik.append(acik_satiri)
            self.bayraklar.append(bayrak_satiri)
        self.patladi = False
        self.mayinlari_yerlestir()

    def mayinlari_yerlestir(self):
        yerlesen = 0
        while yerlesen < self.mayin_sayisi:
            satir = random.randint(0, self.boyut - 1)
            sutun = random.randint(0, self.boyut - 1)
            if not self.mayinlar[satir][sutun]:
                self.mayinlar[satir][sutun] = True
                yerlesen += 1

    def komsu_mayin_sayisi(self, satir, sutun):
        sayi = 0
        for s in range(satir - 1, satir + 2):
            for c in range(sutun - 1, sutun + 2):
                if s < 0 or s >= self.boyut or c < 0 or c >= self.boyut:
                    continue
                if s == satir and c == sutun:
                    continue
                if self.mayinlar[s][c]:
                    sayi += 1
        return sayi
