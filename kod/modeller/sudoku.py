import random

from modeller.sureli_oyun import SureliOyun


class Sudoku(SureliOyun):
    def __init__(self, zorluk, kullanici_id, seed=None):
        self.rng = random.Random(seed)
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
        def karistir(seq):
            return self.rng.sample(seq, len(seq))

        def sira():
            return [3 * g + i for g in karistir(range(3)) for i in karistir(range(3))]

        while True:
            deger = karistir(range(1, 10))
            satir, sutun = sira(), sira()
            self.cozum = [[deger[(s * 3 + s // 3 + c) % 9] for c in sutun] for s in satir]
            self.tahta = [row[:] for row in self.cozum]
            self.bos_hucreler = []
            for n in karistir(range(81)):
                s, c = divmod(n, 9)
                self.tahta[s][c] = 0
                if self.tek_cozum():
                    self.bos_hucreler.append([s, c])
                    if len(self.bos_hucreler) == self.bos_sayisi:
                        return
                else:
                    self.tahta[s][c] = self.cozum[s][c]

    def tek_cozum(self):
        # En az adayı olan kareden başla, ikinci çözümde aramayı kes.
        satir, sutun, kutu = [[0] * 9 for _ in range(3)]
        bos = []
        for s, row in enumerate(self.tahta):
            for c, n in enumerate(row):
                k = s // 3 * 3 + c // 3
                if not n:
                    bos.append((s, c, k))
                    continue
                b = 1 << n
                if (satir[s] | sutun[c] | kutu[k]) & b:
                    return False
                satir[s] |= b
                sutun[c] |= b
                kutu[k] |= b

        def say(i):
            if i == len(bos):
                return 1
            en_az = 10
            for j in range(i, len(bos)):
                s, c, k = bos[j]
                aday = 1022 & ~(satir[s] | sutun[c] | kutu[k])
                if not aday:
                    return 0
                if aday.bit_count() < en_az:
                    en_az, secim, mask = aday.bit_count(), j, aday
                    if en_az == 1:
                        break
            bos[i], bos[secim] = bos[secim], bos[i]
            s, c, k = bos[i]
            toplam = 0
            while mask and toplam < 2:
                b = mask & -mask
                mask -= b
                satir[s] |= b
                sutun[c] |= b
                kutu[k] |= b
                toplam += say(i + 1)
                satir[s] ^= b
                sutun[c] ^= b
                kutu[k] ^= b
            bos[i], bos[secim] = bos[secim], bos[i]
            return toplam

        return say(0) == 1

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
            raise RuntimeError("Oyun bitti")
        if [satir, sutun] not in self.bos_hucreler:
            raise ValueError("Bu hücre değiştirilemez")
        if sayi == 0:
            self.tahta[satir][sutun] = 0
            return True
        if sayi < 1 or sayi > 9:
            raise ValueError("Sayı 1 ile 9 arasında olmalı")
        if self.cozum[satir][sutun] != sayi:
            self.hata_sayisi += 1
            return False
        self.tahta[satir][sutun] = sayi
        if self.oyun_bitti_mi():
            self.bitir()
        return True

    def ipucu_al(self, secim=None):
        if self.bitti:
            return None
        if self.ipucu_hakki == 0:
            raise ValueError("İpucu hakkınız kalmadı")
        for hucre in (
            [list(secim)] if secim and list(secim) in self.bos_hucreler else []
        ) + self.bos_hucreler:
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
        puan = max(puan, 100)
        self.skor = puan * self.zorluk_carpani()
        return self.skor
