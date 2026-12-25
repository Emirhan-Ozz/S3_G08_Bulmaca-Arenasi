"""Şah ve vezire karşı yalnız şah. Kareler satır öncelikli 0..63."""

from functools import lru_cache

from modeller.bulmacalar import Bulmaca

YON = [(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b]
KOMSU = [
    {i + 8 * a + b for a, b in YON if 0 <= i // 8 + a < 8 and 0 <= i % 8 + b < 8} for i in range(64)
]


@lru_cache(8192)
def vezir(q, w):
    sonuc = set()
    for a, b in YON:
        x, y = divmod(q, 8)
        while True:
            x += a
            y += b
            if not (0 <= x < 8 and 0 <= y < 8) or 8 * x + y == w:
                break
            sonuc.add(x * 8 + y)
    return sonuc


def beyaz(p):
    w, q, b = p
    for j in sorted(KOMSU[w] - KOMSU[b] - {q, b}):
        yield (j, q, b)
    for j in sorted(vezir(q, w) - {b}):
        yield (w, j, b)


def cevap(p):
    w, q, b = p
    # Vezirin yenmesi durumunda mat artık mümkün değil.
    return [(w, q, j) for j in sorted(KOMSU[b] - KOMSU[w] - {w} - vezir(q, w))]


@lru_cache(50000)
def uygun(p, n):
    w, q, b = p
    yanit = cevap(p)
    if not yanit:
        return b in vezir(q, w)
    if n == 1 or any(r[1] == r[2] for r in yanit):
        return False
    return all(any(uygun(h, n - 1) for h in beyaz(r)) for r in yanit)


class Satranc(Bulmaca):
    isim = "Satranç"

    def kur(self):
        self.kalan = self.seviye + 1
        self.sec = None
        self.mat = False
        self.mesaj = ""
        self.durum = self.rng.choice(KONUMLAR[self.seviye])
        for _ in range(self.rng.randrange(4)):
            self.durum = tuple((x % 8) * 8 + 7 - x // 8 for x in self.durum)
        if self.rng.choice([True, False]):
            self.durum = tuple(x // 8 * 8 + 7 - x % 8 for x in self.durum)

    def hedefler(self):
        if self.sec is None:
            return {}
        return {p[self.sec]: p for p in beyaz(self.durum) if p[self.sec] != self.durum[self.sec]}

    def hamle_yap(self, x):
        w, q, _b = self.durum
        if x in (w, q):
            self.sec = int(x == q)
            self.mesaj = ""
            return
        p = self.hedefler().get(x)
        if p is None:
            return
        self.hamle += 1
        if not uygun(p, self.kalan):
            self.ceza += 35
            self.mesaj = "Bu hamle matı kaçırıyor. Tekrar dene."
            return
        yanit = cevap(p)
        self.sec = None
        self.durum = p
        self.kalan -= 1
        self.mat = not yanit
        if yanit:
            self.durum = self.rng.choice(yanit)
            self.mesaj = "Siyah oynadı. Sıra sende."

    def kazandi_mi(self):
        return self.mat


KONUMLAR = [
    [
        (17, 29, 1),
        (18, 63, 2),
        (20, 41, 3),
        (20, 38, 4),
        (22, 58, 7),
        (17, 27, 1),
        (16, 62, 0),
        (21, 42, 5),
        (22, 17, 7),
        (18, 37, 2),
    ],
    [
        (26, 14, 4),
        (19, 25, 2),
        (18, 59, 1),
        (25, 20, 1),
        (28, 57, 2),
        (21, 26, 3),
        (20, 25, 2),
        (21, 17, 6),
        (21, 61, 4),
        (19, 57, 0),
    ],
    [
        (32, 13, 2),
        (30, 63, 5),
        (28, 17, 5),
        (31, 48, 7),
        (23, 42, 4),
        (19, 44, 1),
        (29, 61, 4),
        (26, 40, 3),
        (27, 62, 4),
        (31, 59, 5),
    ],
]
