import sys
import unittest
from collections import deque
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kod"))
from arayuz.liderlik_ekrani import kupa_hesapla
from modeller.katalog import KATALOG
from veritabani.veritabani import ZORLUKLAR, VeriTabani


def yol(g, hedef):
    kuyruk = deque([(g.yer, [])])
    gorulen = {g.yer}
    while kuyruk:
        x, adim = kuyruk.popleft()
        if x == hedef:
            return adim
        for komsu in g.yollar[x] - gorulen:
            gorulen.add(komsu)
            kuyruk.append((komsu, adim + [komsu]))
    raise AssertionError("Çıkışa yol yok")


def tamamla(i, g, oyna):
    if i == 3:
        for k, iz in g.yerler.items():
            assert k == "".join(g.tahta[x] for x in iz)
            oyna(iz[-1])
            oyna(iz[0])
    elif i == 4:
        for j in range(g.cift):
            for x, v in enumerate(g.kartlar):
                if j == v:
                    oyna(x)
    elif i == 5:
        for hedef in [g.anahtar, g.cikis]:
            for x in yol(g, hedef):
                oyna(x)
    elif i == 6:
        assert g.mantikla_cozulur()
        for x, v in enumerate(g.cozum):
            if v:
                oyna(x)
    elif i == 7:
        for x in reversed(g.karisim):
            if g.bitti:
                break
            oyna(x)
    elif i == 8:
        for x in sorted(g.cozum):
            if g.bitti:
                break
            oyna(x)


class YeniOyunTesti(unittest.TestCase):
    def test_uretim_ve_bitis(self):
        for i, kart in enumerate(KATALOG[3:9], 3):
            for z in ZORLUKLAR:
                for seed in range(16):
                    with self.subTest(oyun=kart.ad, zorluk=z, seed=seed):
                        g = kart.model(z, 1, seed)
                        self.assertFalse(g.kazandi_mi())
                        self.assertEqual(g.skor_hesapla(), 0)
                        g.baslat()
                        tamamla(i, g, g.oyna)
                        self.assertTrue(g.oyun_bitti_mi())
                        self.assertGreater(g.skor_hesapla(), 0)

    def test_ayni_gun(self):
        for kart, alan in zip(
            KATALOG[3:], ["tahta", "kartlar", "yollar", "cozum", "tahta", "yanan"]
        ):
            a, b = [kart.model("Orta", i, "2026-12-25") for i in range(2)]
            self.assertEqual(getattr(a, alan), getattr(b, alan))
            self.assertEqual(a.ad, kart.ad)

    def test_geri_al(self):
        for i in (7, 8):
            g = KATALOG[i].model("Orta", 2, "1")
            g.baslat()
            ilk = (g.tahta if i == 7 else g.yanan).copy()
            g.oyna(g.komsular(g.bos)[0] if i == 7 else 0)
            g.oyna("geri")
            self.assertEqual(g.tahta if i == 7 else g.yanan, ilk)
            self.assertEqual(g.hamle, 2)

    def test_hafiza(self):
        g = KATALOG[4].model("Orta", 2, 1)
        g.baslat()
        g.oyna(0)
        g.oyna(0)
        self.assertEqual(len(g.acik), 1)
        g.oyna(next(i for i, n in enumerate(g.kartlar) if n != g.kartlar[0]))
        self.assertEqual(g.ceza, 15)
        g.oyna(3)
        self.assertEqual(len(g.acik), 2)
        g.acik.clear()
        g.duraklat()
        g.oyna(3)
        self.assertFalse(g.acik)

    def test_kupa(self):
        db = VeriTabani(":memory:")
        self.addCleanup(db.baglanti.close)
        for i in range(1, 4):
            db.baglanti.execute(
                "INSERT INTO kullanicilar VALUES(?,?,?,'Test',1)", (i, "test" + str(i), "test")
            )
        db.skor_ekle(1, "2048", "Zor", 99999, 211)
        db.skor_ekle(2, "2048", "Zor", 222, 100)
        db.skor_ekle(2, "2048", "Orta", 22, 100)
        db.skor_ekle(2, "Hafıza", "Orta", 111, 155)
        db.skor_ekle(3, "Hafıza", "Kolay", 50, 29)
        sonuc = kupa_hesapla(db.siralama(k.ad) for k in KATALOG)
        self.assertEqual(
            [(r["kullanici_id"], r["puan"]) for r in sonuc], [(2, 19), (1, 10), (3, 9)]
        )

    def test_eski_kayit(self):
        db = VeriTabani(":memory:")
        self.addCleanup(db.baglanti.close)
        db.baglanti.execute("DELETE FROM oyunlar WHERE id>3")
        db.baglanti.execute("INSERT INTO kullanicilar VALUES(1,'test','test','Test',1)")
        db.skor_ekle(1, "Sudoku", "Kolay", 1000, 15)
        db.tablolari_olustur()
        db.tablolari_olustur()
        self.assertEqual(len(db.ozet(1)), 20)
        self.assertEqual(db.siralama("Sudoku")[0]["puan"], 1000)
