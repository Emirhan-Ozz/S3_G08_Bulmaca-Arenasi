import random

from modeller.sureli_oyun import SureliOyun


class Oyun2048(SureliOyun):
    def __init__(self, zorluk, kullanici_id, seed=None):
        self.rng = random.Random(seed)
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
        hucre = self.rng.choice(bos_hucreler)
        self.yeni = tuple(hucre)
        if self.rng.randint(1, 10) == 1:
            self.tahta[hucre[0]][hucre[1]] = 4
        else:
            self.tahta[hucre[0]][hucre[1]] = 2

    def satiri_sola_kaydir(self, satir):
        sayilar = []
        for sayi in satir:
            if sayi != 0:
                sayilar.append(sayi)
        yeni_satir = []
        puan = 0
        i = 0
        while i < len(sayilar):
            if i + 1 < len(sayilar) and sayilar[i] == sayilar[i + 1]:
                yeni_satir.append(sayilar[i] * 2)
                puan += sayilar[i] * 2
                i += 2
            else:
                yeni_satir.append(sayilar[i])
                i += 1
        while len(yeni_satir) < 4:
            yeni_satir.append(0)
        return yeni_satir, puan

    def hucre_konumu(self, yon, i, j):
        match yon:
            case "sol":
                return [i, j]
            case "sag":
                return [i, 3 - j]
            case "yukari":
                return [j, i]
            case "asagi":
                return [3 - j, i]

    def hamle_yap(self, yon):
        if yon not in ["sol", "sag", "yukari", "asagi"]:
            raise ValueError("Yön sol, sag, yukari veya asagi olmalı")
        if self.bitti:
            return False
        degisti = False
        kazanilan = 0
        for i in range(4):
            satir = []
            for j in range(4):
                konum = self.hucre_konumu(yon, i, j)
                satir.append(self.tahta[konum[0]][konum[1]])
            yeni_satir, puan = self.satiri_sola_kaydir(satir)
            kazanilan += puan
            for j in range(4):
                konum = self.hucre_konumu(yon, i, j)
                if self.tahta[konum[0]][konum[1]] != yeni_satir[j]:
                    degisti = True
                self.tahta[konum[0]][konum[1]] = yeni_satir[j]
        if not degisti:
            return False
        self.toplanan_puan += kazanilan
        self.hamle_sayisi += 1
        self.yeni_sayi_ekle()
        return True

    def hamle_var_mi(self):
        for satir in range(4):
            for sutun in range(4):
                if self.tahta[satir][sutun] == 0:
                    return True
                if sutun < 3 and self.tahta[satir][sutun] == self.tahta[satir][sutun + 1]:
                    return True
                if satir < 3 and self.tahta[satir][sutun] == self.tahta[satir + 1][sutun]:
                    return True
        return False

    def en_buyuk_sayi(self):
        en_buyuk = 0
        for satir in self.tahta:
            for sayi in satir:
                en_buyuk = max(en_buyuk, sayi)
        return en_buyuk

    def kazandi_mi(self):
        return self.en_buyuk_sayi() >= self.hedef

    def oyun_bitti_mi(self):
        if self.kazandi_mi() or not self.hamle_var_mi():
            self.bitir()
        return self.bitti

    def skor_hesapla(self):
        self.skor = self.toplanan_puan * self.zorluk_carpani()
        return self.skor
