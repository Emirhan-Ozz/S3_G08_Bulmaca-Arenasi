from functools import lru_cache
from itertools import groupby, product

from modeller.bulmacalar import Bulmaca


def gruplar(dizi):
    return tuple(len(list(grup)) for deger, grup in groupby(dizi) if deger == 1) or (0,)


@lru_cache(3)
def secenekler(n):
    sonuc = {}
    for satir in product((0, 1), repeat=n):
        sonuc.setdefault(gruplar(satir), []).append(satir)
    return sonuc


class Nonogram(Bulmaca):
    isim = "Nonogram"

    def kur(self):
        self.n = (5, 7, 9)[self.seviye]
        n = self.n
        self.tahta = [0] * (n * n)
        self.carpilar = False
        self.cizgiler = [list(range(i * n, i * n + n)) for i in range(n)] + [
            list(range(i, n * n, n)) for i in range(n)
        ]
        while True:
            self.cozum = [int(self.rng.random() < 0.57) for _ in range(n * n)]
            self.ipuclari = [gruplar(self.cozum[x] for x in satir) for satir in self.cizgiler]
            if self.mantikla_cozulur() and sum(self.cozum) > n:
                break

    def mantikla_cozulur(self):
        # Her satırda tüm adayların uzlaştığı kareler kesindir. Tahmin gerekirse tahtayı ele.
        kalan = [secenekler(self.n)[k] for k in self.ipuclari]
        bilinen = {}
        while True:
            once = len(bilinen)
            for j, iz in enumerate(self.cizgiler):
                sabit = [(i, bilinen[x]) for i, x in enumerate(iz) if x in bilinen]
                kalan[j] = [r for r in kalan[j] if all(r[i] == v for i, v in sabit)]
                for x, alan in zip(iz, zip(*kalan[j])):
                    if x not in bilinen and len(set(alan)) == 1:
                        bilinen[x] = alan[0]
            if len(bilinen) == self.n**2:
                return True
            if once == len(bilinen):
                return False

    def hamle_yap(self, x, carpi=False):
        v = -1 if carpi else 1
        if self.tahta[x] == v:
            self.tahta[x] = 0
        else:
            self.tahta[x] = v
            if (v == 1) != bool(self.cozum[x]):
                self.ceza += 12
        self.hamle += 1

    def kazandi_mi(self):
        return all((v == 1) == bool(b) for v, b in zip(self.tahta, self.cozum))
