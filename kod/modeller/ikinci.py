"""Arena 2.0 bulmacaları. Hamlelerin tamamı arayüzden bağımsızdır."""

from collections import Counter

from modeller.bulmacalar import Bulmaca


class Kakuro(Bulmaca):
    isim = "Kakuro"

    def kur(self):
        self.n = n = self.seviye + 2
        rakam = self.rng.sample(range(1, 10), 9)
        sat = self.rng.sample(range(9), n)
        sut = self.rng.sample(range(9), n)
        self.cozum = [rakam[(a + b) % 9] for a in sat for b in sut]
        self.hatlar = [list(range(i * n, i * n + n)) for i in range(n)] + [
            list(range(i, n * n, n)) for i in range(n)
        ]
        self.toplam = [sum(self.cozum[i] for i in h) for h in self.hatlar]
        self.tahta = [0] * (n * n)
        self.sec = 0

    def uygun(self, i):
        d = [self.tahta[j] for j in self.hatlar[i] if self.tahta[j]]
        if sum(d) > self.toplam[i] or len(set(d)) != len(d):
            return -1
        if len(d) == self.n:
            return 1 if sum(d) == self.toplam[i] else -1
        return 0

    def hamle_yap(self, t, v):
        if t == "sec":
            self.sec = v
        elif 0 <= v <= 9:
            self.tahta[self.sec] = v
            self.hamle += 1
            if v and -1 in (self.uygun(self.sec // self.n), self.uygun(self.n + self.sec % self.n)):
                self.ceza += 8

    def kazandi_mi(self):
        return all(self.uygun(i) == 1 for i in range(self.n * 2))


HARFLER = "ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZ"
HAVUZ = (
    """
KALE DERE MASA KAYA İNCİ GECE YOLU İPEK GRİP SARI OYUN KEDİ ELMA KAPI KULE GEMİ AYNA KURT KÖŞE DENK ÇATI MAVİ ÇİFT IŞIK BİNA HALI BROŞ
""",
    """ARMUT KİTAP KALEM DEFNE SINIF BAHÇE DENİZ GÜNEŞ KUZEY ÇİÇEK ORMAN YUNUS LEVHA RADYO YÜZÜK SAKIZ KUMRU NEHİR ÖRDEK HAYAL KİRAZ BALIK KÖPRÜ İNCİR SİMİT BULUT BİBER KASIM MARTI ÇANTA ŞEHİR PAMUK
""",
    """YILDIZ BAŞARI PUSULA DEFTER TAVŞAN KARTAL YAPRAK KUMSAL GEZGİN SÜRAHİ MANTAR PORTRE MERCAN KİRPİK PEYNİR YÜKSÜK KAVŞAK İSKELE DOKTOR GÖZLÜK KESTİR KIRMIZI KAPTAN KAPLAN ORKİDE BAHÇEM PERDE TAKVİM TOPRAK YILDIZ ŞİMŞEK TURUNCU
""",
)


EN_POOL = (
    "WAVE BEAR BLUE KING LAKE TREE DOOR MOON BOOK LION BIRD MOSS KITE FISH ROSE WIND FROG PEAR RAIN ROCK",
    "CROWN HORSE HOUSE RIVER FIELD CLOUD APPLE STONE WATER TIGER BEACH PAPER BRUSH PLANT GHOST PEACH TRAIN NIGHT QUEEN",
    "CASTLE SUNSET GARDEN PENCIL PLANET FOREST TURTLE ISLAND BRIDGE ROCKET ORANGE RABBIT FLOWER WINTER SPRING BREEZE",
)


class Tahmin(Bulmaca):
    isim = "Kelime Tahmini"

    def kur(self):
        self.n = self.seviye + 4
        self.harfler = "ABCDEFGHIJKLMNOPQRSTUVWXYZ" if self.ingilizce else HARFLER
        self.hedef = self.rng.choice(
            [
                k
                for k in (EN_POOL if self.ingilizce else HAVUZ)[self.seviye].split()
                if len(k) == self.n
            ]
        )
        self.yazi = ""
        self.gecmis = []
        self.mesaj = ""
        self.limit = 6

    def hamle_yap(self, t):
        self.mesaj = ""
        if t == "sil":
            self.yazi = self.yazi[:-1]
        elif t == "dene":
            if len(self.yazi) != self.n:
                self.mesaj = f"{self.n} harf girmelisin."
                return
            durum = [2 if a == b else 0 for a, b in zip(self.yazi, self.hedef)]
            kalan = Counter(h for i, h in enumerate(self.hedef) if not durum[i])
            for i, h in enumerate(self.yazi):
                if not durum[i] and kalan[h]:
                    durum[i] = 1
                    kalan[h] -= 1
            self.gecmis.append((self.yazi, durum))
            self.hamle += 1
            self.ceza += 65 * int(self.yazi != self.hedef)
            self.yazi = ""
            if self.hamle == self.limit:
                self.bitir()
        elif len(t) == 1 and t in self.harfler and len(self.yazi) < self.n:
            self.yazi += t

    def kazandi_mi(self):
        return bool(self.gecmis and self.gecmis[-1][0] == self.hedef)


class RenkKodu(Bulmaca):
    isim = "Renk Kodu"

    def kur(self):
        self.n = 3 + self.seviye
        self.renk = self.n + 2
        self.hedef = [self.rng.randrange(self.renk) for _ in range(self.n)]
        self.girdi = []
        self.gecmis = []
        self.limit = 9

    def hamle_yap(self, v):
        if v == "sil":
            self.girdi = self.girdi[:-1]
        elif v == "dene":
            if len(self.girdi) != self.n:
                return
            tam = sum(a == b for a, b in zip(self.girdi, self.hedef))
            ortak = sum((Counter(self.girdi) & Counter(self.hedef)).values())
            self.gecmis.append((self.girdi, tam, ortak - tam))
            self.girdi = []
            self.hamle += 1
            if tam != self.n:
                self.ceza += 40
            if self.hamle == self.limit:
                self.bitir()
        elif len(self.girdi) < self.n:
            self.girdi.append(v)

    def kazandi_mi(self):
        return bool(self.gecmis and self.gecmis[-1][1] == self.n)


class Boru(Bulmaca):
    isim = "Boru Hattı"

    def kur(self):
        self.n = n = 4 + self.seviye
        # Ağaç biçimindeki tesisatı kur, sonra parçaları bağımsız döndür.
        self.cozum = [set() for _ in range(n * n)]
        self.yon = (-n, 1, n, -1)
        yol = [0]
        gor = {0}
        while yol:
            a = self.rng.choice(yol)
            sec = [i for i in self.komsular(a) if i not in gor]
            if not sec:
                yol.remove(a)
                continue
            b = self.rng.choice(sec)
            d = self.yon.index(b - a)
            self.cozum[a].add(d)
            self.cozum[b].add((d + 2) % 4)
            yol.append(b)
            gor.add(b)
        self.tahta = [
            {(x + k) % 4 for x in r}
            for r, k in zip(self.cozum, self.rng.choices(range(4), k=n * n))
        ]
        if self.kazandi_mi():
            self.hamle_yap(0)

    def bagli(self):
        gor = {0}
        yigin = [0]
        while yigin:
            i = yigin.pop()
            for d in self.tahta[i]:
                j = i + self.yon[d]
                if j in self.komsular(i) and j not in gor and (d + 2) % 4 in self.tahta[j]:
                    yigin.append(j)
                    gor.add(j)
        return gor

    def hamle_yap(self, i, k=1):
        self.tahta[i] = {(d + k) % 4 for d in self.tahta[i]}
        self.hamle += 1
        self.ceza += 3

    def kazandi_mi(self):
        return len(self.bagli()) == self.n * self.n


class Kopru(Bulmaca):
    isim = "Köprüler"

    def kur(self):
        self.n = n = self.seviye + 3
        self.kenar = [(a, b) for a in range(n * n) for b in self.komsular(a) if a < b]
        # Tüm adaları birbirine bağlayan bir ağaç ve birkaç ek köprü.
        gor = {0}
        self.cozum = {}
        while len(gor) < n * n:
            e = self.rng.choice([(a, b) for a, b in self.kenar if (a in gor) != (b in gor)])
            gor.update(e)
            self.cozum[e] = self.rng.randint(1, 2)
        for e in self.kenar:
            if e not in self.cozum:
                self.cozum[e] = self.rng.choice([0, 0, 1])
        self.hedef = self.say(self.cozum)
        self.tahta = dict.fromkeys(self.kenar, 0)

    def say(self, d):
        toplam = [0] * (self.n**2)
        for (a, b), v in d.items():
            toplam[a] += v
            toplam[b] += v
        return toplam

    def hamle_yap(self, e, v=1):
        self.tahta[e] = (self.tahta[e] + v) % 3
        self.hamle += 1
        self.ceza += 2

    def kazandi_mi(self):
        if self.say(self.tahta) != self.hedef:
            return False
        gor = {0}
        while True:
            once = len(gor)
            for e, k in self.tahta.items():
                if k and gor.intersection(e):
                    gor.update(e)
            if once == len(gor):
                return once == self.n**2


class Aktarma(Bulmaca):
    def secim(self, i):
        if i == "geri":
            if self.gecmis:
                self.tahta = self.gecmis.pop()
                self.ceza += 4
            self.sec = None
            return
        if self.sec is None:
            if self.tahta[i]:
                self.sec = i
            return
        a = self.sec
        self.sec = None
        if a != i and self.uygun(a, i):
            self.gecmis.append([d[:] for d in self.tahta])
            self.tahta[i].append(self.tahta[a].pop())
            self.hamle += 1
            self.ceza += 2

    def hamle_yap(self, i):
        self.secim(i)


class Hanoi(Aktarma):
    isim = "Hanoi"

    def kur(self):
        self.n = (3, 4, 5)[self.seviye]
        self.tahta = [list(range(self.n, 0, -1)), [], []]
        self.sec = None
        self.gecmis = []

    def uygun(self, a, b):
        return not self.tahta[b] or self.tahta[b][-1] > self.tahta[a][-1]

    def kazandi_mi(self):
        return len(self.tahta[-1]) == self.n


class Siralama(Aktarma):
    isim = "Renk Sıralama"

    def kur(self):
        self.n = (4, 6, 8)[self.seviye]
        self.gecmis = []
        self.sec = None
        while True:
            self.tahta = [[i] * 4 for i in range(self.n)] + [[], []]
            self.ters = []
            # Ters yönde yalnızca geri alınabilen aktarmaları uygula.
            for _ in range(15 * self.n):
                aday = [
                    (i, j)
                    for i, a in enumerate(self.tahta)
                    if a and (len(a) == 1 or a[-2] == a[-1])
                    for j, b in enumerate(self.tahta)
                    if i != j and len(b) < 4 and (not b or b[-1] != a[-1])
                ]
                if not aday:
                    break
                i, j = self.rng.choice(aday)
                self.tahta[j].append(self.tahta[i].pop())
                self.ters.append((j, i))
            if sum(len(set(a)) > 1 for a in self.tahta) >= self.n - 1:
                break

    def uygun(self, a, b):
        return len(self.tahta[b]) < 4 and (
            not self.tahta[b] or self.tahta[b][-1] == self.tahta[a][-1]
        )

    def kazandi_mi(self):
        return all(not a or (len(a) == 4 and len(set(a)) == 1) for a in self.tahta)


class SayiHedefi(Bulmaca):
    isim = "Sayı Hedefi"

    def kur(self):
        self.n = (4, 5, 6)[self.seviye]
        self.gecmis = []
        self.sec = self.islem = None
        self.mesaj = ""
        while True:
            self.tahta = self.rng.choices(range(2, 11), k=self.n)
            a = self.tahta[0]
            self.cozum = []
            for b in self.tahta[1:]:
                op = self.rng.choice(["+", "×"] + (["−"] if a > b else []))
                a = self.hesap(a, b, op)
                self.cozum.append(op)
            if (15, 35, 75)[self.seviye] <= a <= (60, 170, 600)[self.seviye]:
                self.hedef = a
                break

    @staticmethod
    def hesap(a, b, op):
        if op == "+":
            return a + b
        if op == "×":
            return a * b
        if op == "−" and a > b:
            return a - b
        if op == "÷" and b and a % b == 0:
            return a // b
        return None

    def hamle_yap(self, t):
        self.mesaj = ""
        if t == "geri":
            if self.gecmis:
                self.tahta = self.gecmis.pop()[0]
            self.sec = self.islem = None
        elif isinstance(t, str):
            self.islem = t
        elif self.sec is None or self.islem is None or t == self.sec:
            self.sec = t
        else:
            a, b = self.tahta[self.sec], self.tahta[t]
            v = self.hesap(a, b, self.islem)
            if v is None:
                self.mesaj = "Pozitif tam sayı elde etmelisin."
                return
            self.gecmis.append((self.tahta[:], f"{a} {self.islem} {b} = {v}"))
            self.tahta[self.sec] = v
            self.tahta.pop(t)
            self.hamle += 1
            self.ceza += 5
            self.sec = self.islem = None

    def kazandi_mi(self):
        return self.hedef in self.tahta
