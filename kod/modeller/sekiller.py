from heapq import heappop, heappush

from modeller.bulmacalar import Bulmaca


class Bloklar(Bulmaca):
    isim = "Blok Kaçışı"
    n = 6

    def hucre(self, i, p):
        yon, uz = self.boy[i]
        return {p + k * yon for k in range(uz)}

    def adimlar(self, durum):
        dolu = set().union(*(self.hucre(i, x) for i, x in enumerate(durum)))
        for i, x in enumerate(durum):
            yon, uz = self.boy[i]
            for k in [-1, 1]:
                y = x + yon * k
                son = y + (uz - 1) * yon
                if y < 0 or son >= 36 or (yon == 1 and y // 6 != son // 6):
                    continue
                if (y if k < 0 else son) not in dolu:
                    yield i, k, durum[:i] + (y,) + durum[i + 1 :]

    def coz(self):
        # Her engelin çıkış satırından uzaklaşması ve kırmızı bloğun
        # sağa ilerlemesi gerekiyor. Bu alt sınırla en kısa yolu ara.
        tablo = []
        for i, (yon, uz) in enumerate(self.boy):
            konumlar = {}
            for x in range(self.tahta[i] % yon, 36, yon):
                if yon == 1 and x // 6 != self.tahta[i] // 6:
                    continue
                son = x + (uz - 1) * yon
                if son >= 36 or (yon == 1 and son // 6 != x // 6):
                    continue
                maliyet = 0
                if i == 0:
                    maliyet = 16 - x
                elif yon == 6 and x % 6 > 1 and x // 6 <= 2 <= son // 6:
                    maliyet = min(3 - x // 6, son // 6 - 1) if uz == 2 else 3 - x // 6
                konumlar[x] = (sum(1 << j for j in self.hucre(i, x)), maliyet)
            tablo.append(konumlar)
        gecis = {}
        for i, konumlar in enumerate(tablo):
            for x, (maske, maliyet) in konumlar.items():
                gecis[i, x] = [
                    (k, y, m ^ maske, c - maliyet)
                    for k in (-1, 1)
                    if (y := x + k * self.boy[i][0]) in konumlar
                    for m, c in [konumlar[y]]
                ]
        ilk = [tablo[i][p] for i, p in enumerate(self.tahta)]
        kuyruk = [(sum(c for m, c in ilk), 0, self.tahta, sum(m for m, c in ilk), [])]
        gor = {self.tahta: 0}
        while kuyruk and len(gor) < 4000:
            f, _, durum, dolu, yol = heappop(kuyruk)
            if durum[0] == 16:
                return yol
            if len(yol) > gor[durum]:
                continue
            for i, x in enumerate(durum):
                for k, y, degisim, fark in gecis[i, x]:
                    if (dolu & degisim).bit_count() != 1:
                        continue
                    yeni = durum[:i] + (y,) + durum[i + 1 :]
                    n = len(yol) + 1
                    if gor.get(yeni, n + 1) <= n:
                        continue
                    gor[yeni] = n
                    heappush(kuyruk, (f + 1 + fark, -n, yeni, dolu ^ degisim, yol + [(i, k)]))
        return []

    def kur(self):
        self.sec = 0
        self.gecmis = []
        while True:
            self.boy = [(1, 2), (6, 3)]
            self.tahta = (12, self.rng.choice([3, 4, 9, 10]))
            dolu = self.hucre(0, 12) | self.hucre(1, self.tahta[1])
            for _ in range(70):
                if len(self.boy) >= 6 + 2 * self.seviye:
                    break
                i = len(self.boy)
                yon = self.rng.choice((1, 6))
                x = self.rng.randrange(36)
                self.boy.append((yon, self.rng.choice((2, 2, 3))))
                h = self.hucre(i, x)
                if (
                    h & dolu
                    or max(h) >= 36
                    or (yon == 1 and (x // 6 != max(h) // 6 or x // 6 == 2))
                ):
                    self.boy.pop()
                else:
                    dolu |= h
                    self.tahta += (x,)
            if len(self.boy) < 6 + 2 * self.seviye:
                continue
            self.cozum = self.coz()
            if len(self.cozum) >= (5, 7, 9)[self.seviye]:
                break

    def hamle_yap(self, i, k=0):
        if i == "geri":
            if self.gecmis:
                self.tahta = self.gecmis.pop()
        elif k == 0:
            self.sec = i
        else:
            for j, v, yeni in self.adimlar(self.tahta):
                if (j, v) == (i, k):
                    self.gecmis.append(self.tahta)
                    self.tahta = yeni
                    self.hamle += 1
                    self.ceza += 5
                    break

    def kazandi_mi(self):
        return self.tahta[0] == 16


PARCALAR = (
    ((0, 0), (4, 0), (2, 2)),
    ((0, 0), (2, 2), (0, 4)),
    ((2, 4), (4, 2), (4, 4)),
    ((1, 3), (2, 2), (3, 3), (2, 4)),
    ((0, 4), (2, 4), (1, 3)),
    ((2, 2), (3, 1), (3, 3)),
    ((4, 0), (4, 2), (3, 3), (3, 1)),
)


def bicim(noktalar, don=0, ayna=False):
    sonuc = []
    for x, y in noktalar:
        if ayna:
            x = -x
        for _ in range(don % 4):
            x, y = -y, x
        sonuc.append((x, y))
    a, b = min(x for x, y in sonuc), min(y for x, y in sonuc)
    return tuple((x - a, y - b) for x, y in sonuc)


class Tangram(Bulmaca):
    isim = "Tangram"

    def kur(self):
        d = self.rng.randrange(4)
        a = self.rng.choice([True, False])

        def don(x, y):
            if a:
                x = 4 - x
            for _ in range(d):
                x, y = 4 - y, x
            return x, y

        self.yuvalar = [tuple(don(x, y) for x, y in parca) for parca in PARCALAR]
        self.dolu = {i: i for i in self.rng.sample(range(7), (3, 1, 0)[self.seviye])}
        self.sira = self.rng.sample(range(7), 7)
        self.parca = [
            bicim(p, self.rng.randrange(4), self.seviye == 2 and self.rng.choice([True, False]))
            for p in self.yuvalar
        ]
        self.sec = next(i for i in self.sira if i not in self.dolu)
        self.mesaj = ""

    def hamle_yap(self, t, v=0):
        self.mesaj = ""
        if t == "sec":
            if v not in self.dolu.values():
                self.sec = v
        elif t == "don":
            self.parca[self.sec] = bicim(self.parca[self.sec], 1)
        elif t == "ayna":
            self.parca[self.sec] = bicim(self.parca[self.sec], 0, True)
        elif t == "koy" and v not in self.dolu:
            self.hamle += 1
            if set(self.parca[self.sec]) == set(bicim(self.yuvalar[v])):
                self.dolu[v] = self.sec
                self.sec = next((i for i in self.sira if i not in self.dolu.values()), 0)
            else:
                self.mesaj = "Bu yuvaya uymuyor."
                self.ceza += 10

    def kazandi_mi(self):
        return len(self.dolu) == 7
