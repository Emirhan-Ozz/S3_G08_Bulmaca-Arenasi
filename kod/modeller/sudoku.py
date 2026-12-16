import random

from modeller.sureli_oyun import SureliOyun


class Sudoku(SureliOyun):
    def __init__(self, zorluk, kullanici_id):
        super().__init__("Sudoku", zorluk, kullanici_id)
        match self.zorluk:
            case "Kolay":
                self.bos_sayisi = 30
                self.ipucu_hakki = 5
            case "Orta":
                self.bos_sayisi = 40
                self.ipucu_hakki = 4
            case "Zor":
                self.bos_sayisi = 50
                self.ipucu_hakki = 3
        self.kullanilan_ipucu = 0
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

    def kural_uygun_mu(self, satir, sutun, sayi):
        for i in range(9):
            if self.tahta[satir][i] == sayi and i != sutun:
                return False
            if self.tahta[i][sutun] == sayi and i != satir:
                return False
        kutu_satir = satir // 3 * 3
        kutu_sutun = sutun // 3 * 3
        for s in range(kutu_satir, kutu_satir + 3):
            for c in range(kutu_sutun, kutu_sutun + 3):
                if self.tahta[s][c] == sayi and (s != satir or c != sutun):
                    return False
        return True

    def hamle_yap(self, satir, sutun, sayi):
        if self.bitti:
            raise Exception("Oyun bitti")
        if [satir, sutun] not in self.bos_hucreler:
            raise Exception("Bu hücre değiştirilemez")
        if sayi == 0:
            self.tahta[satir][sutun] = 0
            return True
        if sayi < 1 or sayi > 9:
            raise Exception("Sayı 1 ile 9 arasında olmalı")
        if not self.kural_uygun_mu(satir, sutun, sayi):
            self.hata_sayisi += 1
            return False
        self.tahta[satir][sutun] = sayi
        if self.oyun_bitti_mi():
            self.bitir()
        return True

    def ipucu_al(self):
        if self.ipucu_hakki == 0:
            raise Exception("İpucu hakkınız kalmadı")
        for hucre in self.bos_hucreler:
            satir = hucre[0]
            sutun = hucre[1]
            if self.tahta[satir][sutun] != self.cozum[satir][sutun]:
                self.tahta[satir][sutun] = self.cozum[satir][sutun]
                self.ipucu_hakki -= 1
                self.kullanilan_ipucu += 1
                if self.oyun_bitti_mi():
                    self.bitir()
                return hucre
        return None

    def oyun_bitti_mi(self):
        for satir in range(9):
            for sutun in range(9):
                sayi = self.tahta[satir][sutun]
                if sayi == 0 or not self.kural_uygun_mu(satir, sutun, sayi):
                    return False
        return True

    def skor_hesapla(self):
        if not self.oyun_bitti_mi():
            self.skor = 0
            return 0
        puan = 1500 - self.gecen_sure() - self.hata_sayisi * 20 - self.kullanilan_ipucu * 50
        if puan < 100:
            puan = 100
        self.skor = puan * self.zorluk_carpani()
        return self.skor
