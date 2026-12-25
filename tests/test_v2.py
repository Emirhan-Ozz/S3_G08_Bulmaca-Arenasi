import sys
import unittest
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kod"))
from arayuz.rekabet import kod_oku
from modeller.ilerleme import ilerleme, lig_tablosu
from modeller.katalog import KATALOG
from modeller.satranc import beyaz, uygun
from modeller.sekiller import bicim
from veritabani.veritabani import ZORLUKLAR, VeriTabani


def bitir(i, g, oyna):
    if i == 9:
        for j, n in enumerate(g.cozum):
            oyna("sec", j)
            oyna("gir", n)
    elif i == 10:
        for k in g.hedef:
            oyna(k)
        oyna("dene")
    elif i == 11:
        for j, parca in enumerate(g.cozum):
            for _ in range(4):
                if g.tahta[j] == parca or g.bitti:
                    break
                oyna(j)
    elif i == 12:
        for j in range(7):
            if j in g.dolu:
                continue
            oyna("sec", j)
            for t in range(8):
                if set(g.parca[j]) == set(bicim(g.yuvalar[j])):
                    break
                oyna("don")
                if t == 3:
                    oyna("ayna")
            oyna("koy", j)
    elif i == 13:
        for a in g.hedef:
            oyna(a)
        oyna("dene")
    elif i == 14:
        for j, k in g.cozum:
            oyna(j, k)
    elif i == 15:
        for e, k in g.cozum.items():
            for _ in range(k):
                oyna(e)
    elif i == 16:
        for a, b in reversed(g.ters):
            if g.bitti:
                break
            oyna(a)
            oyna(b)
    elif i == 17:
        for _ in range(g.seviye + 1):
            if g.mat:
                break
            p = next(t for t in beyaz(g.durum) if uygun(t, g.kalan))
            j = int(g.durum[0] == p[0])
            oyna(g.durum[j])
            oyna(p[j])
    elif i == 18:

        def aktar(n, a, b, c):
            if n:
                aktar(n - 1, a, c, b)
                oyna(a)
                oyna(b)
                aktar(n - 1, c, b, a)

        aktar(g.n, 0, 2, 1)
    elif i == 19:
        for op in g.cozum:
            if g.bitti:
                break
            oyna(0)
            oyna(op)
            oyna(1)


class ArenaIki(unittest.TestCase):
    def test_yeni_tahtalar(self):
        self.assertEqual(len(KATALOG), 30)
        for i, k in enumerate(KATALOG[9:20], 9):
            for z in ZORLUKLAR:
                for seed in range(3):
                    with self.subTest(ad=k.ad, z=z, seed=seed):
                        g = k.model(z, 1, seed)
                        self.assertFalse(g.kazandi_mi())
                        g.baslat()
                        bitir(i, g, g.oyna)
                        self.assertTrue(g.bitti and g.kazandi_mi())
                        self.assertGreater(g.skor_hesapla(), 0)

    def test_gelisim_ve_lig(self):
        db = VeriTabani(":memory:")
        self.addCleanup(db.baglanti.close)
        bugun = date.today()
        for isim in ("Deniz", "Can"):
            uid = db.kullanici_ekle(isim, "test1234", isim)["id"]
            db.skor_ekle(uid, "Kakuro", "Zor", 1234, 48, bugun.isoformat(), True)
            db.skor_ekle(uid, "2048", "Kolay", 8, 35, None, False)
            d = ilerleme(db, uid)
            self.assertEqual((d["xp"], d["level"], d["seri"]), (100, 2, 1))
        self.assertEqual(
            [tuple(r) for r in lig_tablosu(db, bugun, bugun)], [("Deniz", 100, 1), ("Can", 100, 1)]
        )
        self.assertFalse(lig_tablosu(db, bugun - timedelta(days=8), bugun - timedelta(days=1)))
        for _ in range(140):
            db.skor_ekle(uid, "Kakuro", "Zor", 1240, 48, None, True)
        d = ilerleme(db, uid)
        self.assertEqual((d["level"], d["lig"]), (100, "Usta"))

    def test_kod(self):
        self.assertEqual(kod_oku("ba2-20-3-00s1gn"), (19, 2, "BA2-20-3-00S1GN"))
        for s in ["BA2-31-1-AAAAAA", "BA2-00-3-123456", "BA2-01-9-123456", ""]:
            with self.assertRaises(ValueError):
                kod_oku(s)

    def test_tekrarli_renk(self):
        g = KATALOG[13].model("Kolay", 1)
        g.hedef = [0, 1, 0]
        for n in [0, 0, 0, "dene"]:
            g.oyna(n)
        self.assertEqual(g.gecmis[-1][1:], (2, 0))

    def test_kayip(self):
        for i in (10, 13):
            g = KATALOG[i].model("Orta", 1)
            for _ in range(g.limit):
                for _ in range(g.n):
                    g.oyna("A" if i == 10 else (g.hedef[0] + 1) % g.renk)
                g.oyna("dene")
            self.assertTrue(g.bitti and not g.kazandi_mi())
            self.assertEqual(g.skor_hesapla(), 0)
