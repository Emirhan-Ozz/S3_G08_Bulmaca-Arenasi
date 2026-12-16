import random

from modeller.oyun import Oyun


class Oyun2048(Oyun):
    def __init__(self, zorluk, kullanici_id):
        super().__init__("2048", zorluk, kullanici_id)
        self.toplanan_puan = 0
        self.hamle_sayisi = 0
        match self.zorluk:
            case "Kolay":
                self.hedef = 512
            case "Orta":
                self.hedef = 1024
            case "Zor":
                self.hedef = 2048
        self.tahta = []
        for satir in range(4):
            yeni_satir = []
            for sutun in range(4):
                yeni_satir.append(0)
            self.tahta.append(yeni_satir)
        self.yeni_sayi_ekle()
        self.yeni_sayi_ekle()

    def yeni_sayi_ekle(self):
        bos_hucreler = []
        for satir in range(4):
            for sutun in range(4):
                if self.tahta[satir][sutun] == 0:
                    bos_hucreler.append([satir, sutun])
        if len(bos_hucreler) == 0:
            return
        hucre = random.choice(bos_hucreler)
        if random.randint(1, 10) == 1:
            self.tahta[hucre[0]][hucre[1]] = 4
        else:
            self.tahta[hucre[0]][hucre[1]] = 2
