"""Tek kişilik oyunlar için ortak sayaç, puan ve kurallar."""

import random

from modeller.sureli_oyun import SureliOyun

YON = ((-1, 0), (1, 0), (0, -1), (0, 1))


class Bulmaca(SureliOyun):
    def __init__(self, zorluk, kullanici_id, seed=None, *, ingilizce=False):
        self.ingilizce = ingilizce
        super().__init__(self.isim, zorluk, kullanici_id)
        self.rng = random.Random(seed)
        self.seviye = self.zorluk_carpani() - 1
        self.hamle = self.ceza = 0
        self.kur()

    def oyna(self, *args):
        if self.bitti or self.duraklama is not None:
            return
        self.hamle_yap(*args)
        if self.kazandi_mi():
            self.bitir()

    def oyun_bitti_mi(self):
        return self.bitti

    def skor_hesapla(self):
        self.skor = (
            max(100, 1500 - self.gecen_sure() - self.ceza) * self.zorluk_carpani()
            if self.kazandi_mi()
            else 0
        )
        return self.skor

    def komsular(self, x):
        s, c = divmod(x, self.n)
        return [
            (s + a) * self.n + c + b for a, b in YON if 0 <= s + a < self.n and 0 <= c + b < self.n
        ]


class Hafiza(Bulmaca):
    isim = "Hafıza"

    def kur(self):
        self.n = (4, 4, 6)[self.seviye]
        self.cift = (6, 8, 12)[self.seviye]
        self.kartlar = list(range(self.cift)) * 2
        self.rng.shuffle(self.kartlar)
        self.acik = []
        self.eslesen = set()

    def hamle_yap(self, x):
        if len(self.acik) == 2 or x in self.eslesen or x in self.acik:
            return
        self.acik.append(x)
        if len(self.acik) == 2:
            self.hamle += 1
            a, b = self.acik
            if self.kartlar[a] == self.kartlar[b]:
                self.eslesen.update(self.acik)
                self.acik.clear()
            else:
                self.ceza += 15

    def kazandi_mi(self):
        return len(self.eslesen) == len(self.kartlar)


class Kaydirmaca(Bulmaca):
    isim = "Kaydırmaca"

    def kur(self):
        self.n = (3, 4, 5)[self.seviye]
        self.hedef = list(range(1, self.n**2)) + [0]
        # Yalnızca geçerli hamleler kullanarak çözülebilen bir tahta üret.
        while True:
            self.tahta = self.hedef.copy()
            self.bos = self.n**2 - 1
            self.karisim = []
            for _ in range((18, 45, 85)[self.seviye]):
                aday = self.komsular(self.bos)
                if self.karisim:
                    aday.remove(self.karisim[-1])
                self.karisim.append(self.bos)
                self.tasi(self.rng.choice(aday))
            if sum(a != b for a, b in zip(self.tahta, self.hedef)) >= self.n + 1:
                break
        self.gecmis = []

    def tasi(self, x):
        self.tahta[x], self.tahta[self.bos] = self.tahta[self.bos], self.tahta[x]
        self.bos = x

    def hamle_yap(self, x):
        if x == "geri":
            if not self.gecmis:
                return
            x = self.gecmis.pop()
        elif x in self.komsular(self.bos):
            self.gecmis.append(self.bos)
        else:
            return
        self.tasi(x)
        self.hamle += 1
        self.ceza += 2

    def kazandi_mi(self):
        return self.tahta == self.hedef


class Isiklar(Bulmaca):
    isim = "Işıklar"

    def kur(self):
        self.n = (3, 4, 5)[self.seviye]
        self.yanan = set()
        self.gecmis = []
        while len(self.yanan) < self.n:
            self.yanan.clear()
            self.cozum = set(self.rng.sample(range(self.n**2), (3, 6, 10)[self.seviye]))
            for x in self.cozum:
                self.degistir(x)

    def degistir(self, x):
        self.yanan.symmetric_difference_update([x, *self.komsular(x)])

    def hamle_yap(self, x):
        if x == "geri":
            if not self.gecmis:
                return
            x = self.gecmis.pop()
        else:
            self.gecmis.append(x)
        self.degistir(x)
        self.cozum.symmetric_difference_update([x])
        self.hamle += 1
        self.ceza += 10

    def kazandi_mi(self):
        return not self.yanan


class Labirent(Bulmaca):
    isim = "Labirent"

    def kur(self):
        self.n = (7, 10, 14)[self.seviye]
        self.yer = 0
        self.iz = {0}
        self.yollar = [set() for _ in range(self.n**2)]
        # Derinlik öncelikli kazı her odaya tek bir yol açar.
        yol = [0]
        gorulen = {0}
        uzaklik = {0: 0}
        while yol:
            x = yol[-1]
            aday = [y for y in self.komsular(x) if y not in gorulen]
            if not aday:
                yol.pop()
                continue
            y = self.rng.choice(aday)
            self.yollar[x].add(y)
            self.yollar[y].add(x)
            gorulen.add(y)
            uzaklik[y] = len(yol)
            yol.append(y)
        self.cikis = max(uzaklik, key=uzaklik.get)
        self.anahtar = self.rng.choice(
            [
                x
                for x in uzaklik
                if x not in (0, self.cikis) and uzaklik[x] >= uzaklik[self.cikis] // 3
            ]
        )

    def hamle_yap(self, x):
        if x not in self.yollar[self.yer]:
            return
        self.yer = x
        self.hamle += 1
        if x in self.iz:
            self.ceza += 3
        self.iz.add(x)
        if x == self.anahtar:
            self.anahtar = None

    def kazandi_mi(self):
        return self.yer == self.cikis and self.anahtar is None
