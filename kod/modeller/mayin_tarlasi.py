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
        self.ilk_tiklama = True
        self.mayinlari_yerlestir()

    def mayinlari_yerlestir(self):
        yerlesen = 0
        while yerlesen < self.mayin_sayisi:
            satir = random.randint(0, self.boyut - 1)
            sutun = random.randint(0, self.boyut - 1)
            if not self.mayinlar[satir][sutun]:
                self.mayinlar[satir][sutun] = True
                yerlesen += 1

    def mayini_tasi(self, satir, sutun):
        while True:
            yeni_satir = random.randint(0, self.boyut - 1)
            yeni_sutun = random.randint(0, self.boyut - 1)
            if not self.mayinlar[yeni_satir][yeni_sutun]:
                self.mayinlar[yeni_satir][yeni_sutun] = True
                self.mayinlar[satir][sutun] = False
                return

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

    def hucre_ac(self, satir, sutun):
        if self.bitti or self.acik[satir][sutun] or self.bayraklar[satir][sutun]:
            return
        if self.ilk_tiklama:
            self.ilk_tiklama = False
            if self.mayinlar[satir][sutun]:
                self.mayini_tasi(satir, sutun)
        if self.mayinlar[satir][sutun]:
            self.acik[satir][sutun] = True
            self.patladi = True
            self.bitir()
            return
        acilacaklar = [[satir, sutun]]
        while len(acilacaklar) > 0:
            hucre = acilacaklar.pop()
            s = hucre[0]
            c = hucre[1]
            if self.acik[s][c] or self.bayraklar[s][c]:
                continue
            self.acik[s][c] = True
            if self.komsu_mayin_sayisi(s, c) == 0:
                for ks in range(s - 1, s + 2):
                    for kc in range(c - 1, c + 2):
                        if ks >= 0 and ks < self.boyut and kc >= 0 and kc < self.boyut:
                            acilacaklar.append([ks, kc])
        if self.kazandi_mi():
            self.bitir()

    def bayrak_koy(self, satir, sutun):
        if self.bitti or self.acik[satir][sutun]:
            return
        if self.bayraklar[satir][sutun]:
            self.bayraklar[satir][sutun] = False
        else:
            self.bayraklar[satir][sutun] = True

    def kazandi_mi(self):
        if self.patladi:
            return False
        for satir in range(self.boyut):
            for sutun in range(self.boyut):
                if not self.mayinlar[satir][sutun] and not self.acik[satir][sutun]:
                    return False
        return True

    def oyun_bitti_mi(self):
        if self.patladi or self.kazandi_mi():
            return True
        return False

    def skor_hesapla(self):
        if self.kazandi_mi():
            puan = (1000 - self.gecen_sure()) * self.zorluk_carpani()
            if puan < 100:
                puan = 100
        else:
            puan = 0
        self.skor = puan
        return self.skor
