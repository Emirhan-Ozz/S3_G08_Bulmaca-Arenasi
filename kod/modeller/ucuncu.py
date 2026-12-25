"""Arena 3.0. Tahtaları geçerli bir çözümden üret, kurallara uyan diğer çözümleri de kabul et."""

from itertools import permutations
from math import prod

from modeller.bulmacalar import Bulmaca


def latin(n, rng):
    siralar, sutunlar, harfler = [rng.sample(range(n), n) for _ in range(3)]
    return [1 + harfler[(x + y) % n] for x in siralar for y in sutunlar]


def bolgeler(g, alan):
    kalan = set(alan)
    while kalan:
        parca = {kalan.pop()}
        isler = list(parca)
        while isler:
            for j in g.komsular(isler.pop()):
                if j in kalan:
                    isler.append(j)
                    kalan.remove(j)
                    parca.add(j)
        yield parca


class Tahta(Bulmaca):
    def kur(self):
        self.gecmis = []
        self.sabit = set()
        self.mesaj = ""
        self.sec = None
        self.n = 4 + self.seviye
        self.hazirla()
        self.ilk = self.tahta.copy()

    def hamle_yap(self, t, v=None):
        self.mesaj = ""
        if t == "geri":
            if self.gecmis:
                self.tahta = self.gecmis.pop()
            return
        if t == "sil":
            self.tahta = self.ilk.copy()
            self.gecmis.clear()
            return
        once = self.tahta.copy()
        self.degistir(t, v)
        if self.tahta != once:
            self.gecmis.append(once)
            self.gecmis = self.gecmis[-150:]
            self.hamle += 1
            self.ceza += 3
            self.mesaj = self.hata()

    def degistir(self, t, v):
        if t not in self.sabit:
            self.tahta[t] = 1 - self.tahta[t]

    def hata(self):
        return ""

    def ipucu(self):
        # Tahta farklı bir çözüm yolundaysa önce uyuşmayan dolu kareyi göster.
        for i in sorted(range(len(self.tahta)), key=lambda j: not self.tahta[j]):
            if self.tahta[i] != self.cozum[i]:
                return i, self.cozum[i]
        return None


class Latin(Tahta):
    def hazirla(self):
        self.n = n = 3 + self.seviye
        self.cozum = latin(n, self.rng)
        self.tahta = [0] * (n * n)
        self.hatlar = [list(range(j, j + n)) for j in range(0, n * n, n)] + [
            list(range(j, n * n, n)) for j in range(n)
        ]
        self.kural()
        for i in self.sabit:
            self.tahta[i] = self.cozum[i]
        self.sec = next(i for i in range(n * n) if i not in self.sabit)

    def degistir(self, t, v):
        if t == "gir" and 0 <= v <= self.n:
            self.tahta[self.sec] = v
        elif t not in self.sabit and isinstance(t, int):
            self.sec = t

    def hata(self):
        for hat in self.hatlar:
            say = [self.tahta[i] for i in hat if self.tahta[i]]
            if len(set(say)) != len(say):
                return "Aynı çizgide tekrar var."
        return self.kontrol()

    def kazandi_mi(self):
        return 0 not in self.tahta and not self.hata()


class Islem(Latin):
    isim = "İşlem Kareleri"

    def kural(self):
        kalan = set(range(self.n**2))
        self.kafes = []
        while kalan:
            ilk = min(kalan)
            kalan.remove(ilk)
            grup = [ilk]
            for _ in range(self.rng.choice([1, 1, 2])):
                sec = sorted({c for i in grup for c in self.komsular(i)} & kalan)
                if not sec:
                    break
                j = self.rng.choice(sec)
                grup.append(j)
                kalan.remove(j)
            if len(grup) == 1:
                self.sabit.add(ilk)
            op = (
                self.rng.choice(["+", "×"] + (["−"] if len(grup) == 2 else []))
                if len(grup) > 1
                else "="
            )
            self.kafes.append((grup, op, self.deger(self.cozum, grup, op)))

    @staticmethod
    def deger(d, g, op):
        a = [d[i] for i in g]
        if op == "−":
            return abs(a[0] - a[1])
        return prod(a) if op == "×" else sum(a)

    def kontrol(self):
        for grup, op, hedef in self.kafes:
            if all(self.tahta[i] for i in grup) and self.deger(self.tahta, grup, op) != hedef:
                return "Grubun işlemi hedefi vermiyor."
        return ""


class Esitsizlik(Latin):
    isim = "Futoshiki"

    def kural(self):
        self.sabit = set(self.rng.sample(range(self.n**2), self.n - 1))
        kenar = [
            (a, b)
            for a in range(self.n**2)
            for b in self.komsular(a)
            if self.cozum[a] < self.cozum[b]
        ]
        self.ok = self.rng.sample(kenar, self.n * 2)

    def kontrol(self):
        for a, b in self.ok:
            if self.tahta[b] and self.tahta[a] >= self.tahta[b]:
                return "Okun sivri ucu küçük sayıyı gösterir."
        return ""


class Kutu(Tahta):
    isim = "Kutu İtme"

    def hazirla(self):
        self.n = n = 6 + self.seviye
        alan = set(range(n * n))
        # Çözülmüş konumdan kutuları çekerek geriye git. Ters adımlar geçerli itişlerdir.
        while True:
            self.sabit = set(self.rng.sample(sorted(alan), self.seviye + 3))
            sec = self.rng.sample(sorted(alan - self.sabit), self.seviye + 3)
            self.hedef = set(sec[1:])
            yer = sec[0]
            kutu = self.hedef.copy()
            yol = []
            for _ in range(60 + 30 * self.seviye):
                aday = []
                for j in self.komsular(yer):
                    if j in kutu | self.sabit:
                        continue
                    arka = 2 * yer - j
                    cek = arka in kutu and arka in self.komsular(yer)
                    aday.extend([(j, arka if cek else None)] * (7 if cek else 1))
                if not aday:
                    break
                j, x = self.rng.choice(aday)
                if x is not None:
                    kutu.remove(x)
                    kutu.add(yer)
                yol.append(yer)
                yer = j
                if len(kutu - self.hedef) == len(kutu) and len(yol) > 9:
                    break
            if len(kutu - self.hedef) >= self.seviye + 1:
                break
        self.tahta = [int(i in kutu) for i in range(n * n)] + [yer]
        self.yol = yol[::-1]

    def degistir(self, t, v):
        p = self.tahta[-1]
        if t not in self.komsular(p) or t in self.sabit:
            return
        if self.tahta[t]:
            j = 2 * t - p
            if j not in self.komsular(t) or j in self.sabit or self.tahta[j]:
                self.mesaj = "Kutunun arkası boş olmalı."
                return
            self.tahta[t] = 0
            self.tahta[j] = 1
        self.tahta[-1] = t

    def kazandi_mi(self):
        return all(self.tahta[j] for j in self.hedef)

    def ipucu(self):
        if self.tahta == self.ilk:
            return self.yol[0], 1
        k = len(self.gecmis)
        if k < len(self.yol) and [s[-1] for s in self.gecmis[1:] + [self.tahta]] == self.yol[:k]:
            return self.yol[k], 1
        return None


class Hitori(Tahta):
    isim = "Hitori"

    def hazirla(self):
        n = self.n
        alan = set(range(n * n))
        self.sayi = latin(n, self.rng)
        sil = set()
        for i in self.rng.sample(sorted(alan), n * n):
            if (
                sil.intersection(self.komsular(i))
                or len(list(bolgeler(self, alan - sil - {i}))) != 1
            ):
                continue
            sil.add(i)
            if len(sil) >= n + self.seviye:
                break
        for i in sil:
            self.sayi[i] = self.sayi[self.rng.choice(self.komsular(i))]
        self.cozum = [int(i in sil) for i in range(n * n)]
        self.tahta = [0] * len(alan)

    def hata(self):
        if any(
            a and any(self.tahta[j] for j in self.komsular(i)) for i, a in enumerate(self.tahta)
        ):
            return "İki siyah kare kenardan birleşemez."
        if len(list(bolgeler(self, [i for i, v in enumerate(self.tahta) if not v]))) != 1:
            return "Beyaz alan tek parça kalmalı."
        return ""

    def kazandi_mi(self):
        gor = set()
        for i, s in enumerate(self.sayi):
            if self.tahta[i]:
                continue
            a, b = (i // self.n, s), (i % self.n + self.n, s)
            if a in gor or b in gor:
                return False
            gor.update((a, b))
        return not self.hata()


class Akari(Tahta):
    isim = "Akari"

    def hazirla(self):
        self.n += 1
        alan = set(range(self.n**2))
        self.sabit = set(self.rng.sample(sorted(alan), len(alan) // 4))
        self.isik = {}
        for i in alan - self.sabit:
            self.isik[i] = {i}
            for j in self.komsular(i):
                k = j
                while k in alan - self.sabit and k in self.komsular(k - (j - i)):
                    self.isik[i].add(k)
                    k += j - i
        bos = alan - self.sabit
        self.cozum = [0] * len(alan)
        while bos:
            i = self.rng.choice(sorted(bos))
            self.cozum[i] = 1
            bos -= self.isik[i]
        self.sayi = {i: sum(self.cozum[j] for j in self.komsular(i)) for i in self.sabit}
        self.tahta = [0] * len(alan)

    def aydinlik(self):
        return set().union(*(self.isik[i] for i in self.isik if self.tahta[i]))

    def hata(self):
        if any(self.tahta[i] and sum(self.tahta[j] for j in iz) > 1 for i, iz in self.isik.items()):
            return "İki lamba birbirini görüyor."
        if any(sum(self.tahta[j] for j in self.komsular(i)) > s for i, s in self.sayi.items()):
            return "Duvarın yanında fazla lamba var."
        return ""

    def kazandi_mi(self):
        return (
            len(self.aydinlik()) == len(self.isik)
            and not self.hata()
            and all(sum(self.tahta[j] for j in self.komsular(i)) == s for i, s in self.sayi.items())
        )


class Adalar(Tahta):
    isim = "Nurikabe"

    def hazirla(self):
        self.n = n = 5 + self.seviye
        alan = set(range(n * n))
        self.kare = [{i, i + 1, i + n, i + n + 1} for i in alan if i % n < n - 1 and i // n < n - 1]
        while True:
            deniz = alan.copy()
            for i in self.rng.sample(sorted(alan), len(alan)):
                if not any(i in k and k <= deniz for k in self.kare):
                    continue
                if len(list(bolgeler(self, deniz - {i}))) == 1:
                    deniz.remove(i)
            adalar = list(bolgeler(self, alan - deniz))
            if not any(k <= deniz for k in self.kare) and max(map(len, adalar)) <= 7:
                break
        self.sayi = {self.rng.choice(sorted(a)): len(a) for a in adalar}
        self.sabit = set(self.sayi)
        self.cozum = [int(i in deniz) for i in range(n * n)]
        self.tahta = [0] * (n * n)

    def hata(self):
        su = {i for i, v in enumerate(self.tahta) if v}
        if any(k <= su for k in self.kare):
            return "2 × 2 deniz alanı oluştu."
        for a in bolgeler(self, set(range(len(self.tahta))) - su):
            ip = a & self.sabit
            if len(ip) == 1 and len(a) < self.sayi[next(iter(ip))]:
                return "Bir adanın alanı çok küçük."
        return ""

    def kazandi_mi(self):
        su = {i for i, v in enumerate(self.tahta) if v}
        if len(list(bolgeler(self, su))) != 1 or any(k <= su for k in self.kare):
            return False
        return all(
            len(a & self.sabit) == 1 and self.sayi[next(iter(a & self.sabit))] == len(a)
            for a in bolgeler(self, set(range(len(self.tahta))) - su)
        )


class Lazer(Tahta):
    isim = "Lazer Aynaları"

    def hazirla(self):
        self.n = n = 5 + self.seviye
        sutun = sorted(self.rng.sample(range(n), 2 + self.seviye))
        satir = self.rng.sample(range(n), len(sutun) + 1)
        self.giris = satir[0] * n
        self.hedef = (satir[-1] + 1) * n - 1
        self.cozum = [0] * (n * n)
        yol = set()
        x = 0
        for a, b, c in zip(satir, satir[1:], sutun):
            yol.update(a * n + j for j in range(x, c + 1))
            yol.update(j * n + c for j in range(min(a, b), max(a, b) + 1))
            self.cozum[a * n + c] = self.cozum[b * n + c] = 1 if b > a else 2
            x = c
        yol.update(satir[-1] * n + j for j in range(x, n))
        for i in self.rng.sample(sorted(set(range(n * n)) - yol), self.seviye + 1):
            self.cozum[i] = self.rng.choice([1, 2])
        self.tahta = self.cozum.copy()
        for j, k in enumerate(self.tahta):
            if k and self.rng.randrange(2):
                self.tahta[j] = 3 - k
        if self.kazandi_mi():
            self.tahta = self.cozum.copy()
            i = satir[-1] * n + sutun[-1]
            self.tahta[i] = 3 - self.tahta[i]

    def izle(self):
        n = self.n
        i = self.giris
        yon = 1
        iz = []
        while (i, yon) not in iz:
            iz.append((i, yon))
            if self.tahta[i]:
                yon = {1: n, n: 1, -1: -n, -n: -1}[yon] * (1 if self.tahta[i] == 1 else -1)
            if i + yon not in self.komsular(i):
                return iz, yon
            i += yon
        return iz, 0

    def degistir(self, t, v):
        if self.tahta[t]:
            self.tahta[t] = 3 - self.tahta[t]

    def kazandi_mi(self):
        iz, y = self.izle()
        return iz[-1][0] == self.hedef and y == 1


class Piramit(Tahta):
    isim = "Sayı Piramidi"

    def hazirla(self):
        n = self.n
        self.cozum = self.rng.choices(range(1, 10), k=n)
        for s in range(n - 1, 0, -1):
            self.cozum = [self.cozum[i] + self.cozum[i + 1] for i in range(s)] + self.cozum
        self.tahta = self.cozum.copy()
        self.sabit = set(range(len(self.tahta)))
        for i in self.rng.sample(range(len(self.tahta) - n), n + self.seviye):
            self.sabit.remove(i)
            self.tahta[i] = 0
        self.sec = max(set(range(len(self.tahta))) - self.sabit)

    def degistir(self, t, v):
        if t == "gir":
            self.tahta[self.sec] = (self.tahta[self.sec] * 10 + v) % 1000
        elif t == "silgi":
            self.tahta[self.sec] //= 10
        elif isinstance(t, int) and t not in self.sabit:
            self.sec = t

    def hata(self):
        for r in range(self.n - 1):
            for i in range(r * (r + 1) // 2, (r + 1) * (r + 2) // 2):
                a, b, c = self.tahta[i], self.tahta[i + r + 1], self.tahta[i + r + 2]
                if a * b * c and a != b + c:
                    return "Üst taş altındaki ikisinin toplamı."
        return ""

    def kazandi_mi(self):
        return self.tahta == self.cozum


class Desen(Tahta):
    isim = "Desen Hafızası"

    def hazirla(self):
        self.n = 3 + self.seviye
        self.sira = self.rng.sample(range(self.n**2), 4 + self.seviye * 2)
        self.tahta = []
        self.izle = True
        self.hata_sayisi = 0

    def degistir(self, t, v):
        if t == "goster":
            self.tahta.clear()
            self.izle = True
            self.ceza += 25
        elif t == "basla":
            self.izle = False
        elif not self.izle:
            if t == self.sira[len(self.tahta)]:
                self.tahta.append(t)
            else:
                self.hata_sayisi += 1
                self.ceza += 20
                self.mesaj = "Sıra karıştı. Baştan dene."
                self.tahta.clear()

    def hata(self):
        return self.mesaj

    def kazandi_mi(self):
        return self.tahta == self.sira

    def ipucu(self):
        return self.sira[len(self.tahta)], 1


class Dedektif(Tahta):
    isim = "Mantık Dedektifi"

    def hazirla(self):
        self.n = n = 3 + self.seviye
        self.cozum = self.rng.sample(range(1, n + 1), n)
        self.tahta = [0] * n
        self.sec = 0
        aday = list(permutations(range(1, n + 1)))
        self.ip = []
        while len(aday) > 1:
            ops = []
            for i in range(n):
                for j in range(n):
                    if self.cozum[i] < self.cozum[j]:
                        ops.append((i, "<", j))
                    if self.cozum[i] != j + 1:
                        ops.append((i, "≠", j + 1))
            yarar = [(ip, [p for p in aday if self.uyar(p, ip)]) for ip in ops]
            yarar = [s for s in yarar if len(s[1]) < len(aday)]
            ip, aday = self.rng.choice(sorted(yarar, key=lambda s: len(s[1]))[:3])
            self.ip.append(ip)

    @staticmethod
    def uyar(p, ip):
        i, op, j = ip
        if op == "≠":
            return p[i] != j
        return not p[i] or not p[j] or p[i] < p[j]

    def degistir(self, t, v):
        self.tahta[t] = v if self.tahta[t] != v else 0

    def hata(self):
        a = [j for j in self.tahta if j]
        if len(a) != len(set(a)):
            return "Her kişi farklı bir sırada olmalı."
        if not all(self.uyar(self.tahta, ip) for ip in self.ip):
            return "Bir ipucuyla çelişiyor."
        return ""

    def kazandi_mi(self):
        return self.tahta == self.cozum
