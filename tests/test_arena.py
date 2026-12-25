import sqlite3
import sys
import unittest
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kod"))
from modeller.kullanici import Kullanici
from modeller.mayin_tarlasi import MayinTarlasi
from modeller.oyun_2048 import Oyun2048
from modeller.sudoku import Sudoku
from modeller.sureli_oyun import SureliOyun
from veritabani.veritabani import ZORLUKLAR, VeriTabani


class Kurallar(unittest.TestCase):
    def test_sudoku(self):
        for z in ZORLUKLAR:
            for seed in range(12):
                g = Sudoku(z, 1, seed)
                self.assertTrue(g.tek_cozum())
                self.assertEqual(sum(row.count(0) for row in g.tahta), g.bos_sayisi)
                s, c = g.bos_hucreler[0]
                self.assertFalse(g.hamle_yap(s, c, g.cozum[s][c] % 9 + 1))
                self.assertEqual(g.hata_sayisi, 1)
                self.assertEqual(g.ipucu_al((s, c)), [s, c])
                for a, b in g.bos_hucreler[1:]:
                    g.hamle_yap(a, b, g.cozum[a][b])
                self.assertTrue(g.bitti)
                self.assertEqual(g.skor_hesapla(), 1430 * g.zorluk_carpani())

    def test_gunluk(self):
        for game in (Sudoku, Oyun2048):
            self.assertEqual(
                game("Orta", 1, "2026-01-01").tahta, game("Orta", 2, "2026-01-01").tahta
            )
        a, b = [MayinTarlasi("Orta", i, "2026-01-01") for i in range(2)]
        for g in [a, b]:
            g.hucre_ac(4, 4)
        self.assertEqual(a.mayinlar, b.mayinlar)

    def test_mayin(self):
        for z in ZORLUKLAR:
            for x, y in [(0, 0), (4, 4), (7, 7)]:
                g = MayinTarlasi(z, 1, 11)
                g.bayrak_koy(x, y)
                g.hucre_ac(x, y)
                self.assertTrue(g.ilk_tiklama)
                g.bayrak_koy(x, y)
                g.hucre_ac(x, y)
                self.assertFalse(g.patladi)
                self.assertEqual(g.komsu_mayin_sayisi(x, y), 0)
                self.assertEqual(sum(map(sum, g.mayinlar)), g.mayin_sayisi)
                for s, row in enumerate(g.mayinlar):
                    for c, bomba in enumerate(row):
                        if not bomba:
                            g.hucre_ac(s, c)
                self.assertTrue(g.bitti and g.kazandi_mi())

    def test_2048(self):
        g = Oyun2048("Kolay", 1)
        self.assertEqual(g.satiri_sola_kaydir([2, 2, 2, 2]), ([4, 4, 0, 0], 8))
        self.assertEqual(g.satiri_sola_kaydir([2, 2, 4, 0]), ([4, 4, 0, 0], 4))
        g.tahta = [[256, 256, 0, 0]] + [[0] * 4 for _ in range(3)]
        self.assertFalse(g.hamle_yap("yukari"))
        self.assertEqual(g.hamle_sayisi, 0)
        self.assertTrue(g.hamle_yap("sol"))
        self.assertTrue(g.oyun_bitti_mi())
        self.assertEqual(g.skor_hesapla(), 512)
        self.assertFalse(g.hamle_yap("sag"))

    def test_mola(self):
        with patch("modeller.sureli_oyun.time.monotonic", side_effect=[100, 110, 180, 192]):
            g = SureliOyun("Test", "Kolay", 1)
            g.baslat()
            g.duraklat()
            self.assertEqual(g.gecen_sure(), 10)
            g.devam()
            g.bitir()
            self.assertEqual(g.gecen_sure(), 22)

    def test_kullanici(self):
        for ad, sifre in [("x y", "12345678"), ("test", "test1"), ("test", "testtest")]:
            with self.assertRaises(ValueError):
                Kullanici(ad, sifre, "Deneme")


class Veri(unittest.TestCase):
    def setUp(self):
        self.db = VeriTabani(":memory:")
        self.addCleanup(self.db.baglanti.close)
        for i in range(1, 5):
            self.db.baglanti.execute(
                "INSERT INTO kullanicilar VALUES(?,?,?,'Ad',1)",
                (i, "test" + str(i), "test"),
            )
        self.db.baglanti.commit()

    def test_liderlik(self):
        for i, p, s, k in [
            (1, 130, 60, 1),
            (1, 120, 10, 1),
            (2, 130, 30, 1),
            (3, 130, None, None),
            (4, 0, 5, 0),
        ]:
            self.db.skor_ekle(i, "2048", "Kolay", p, s, kazandi=k)
        self.assertEqual([r["kullanici_id"] for r in self.db.siralama("2048")], [2, 1, 3])
        self.assertEqual([r["kullanici_id"] for r in self.db.siralama("2048", hiz=True)], [1, 2])
        self.assertFalse(self.db.siralama("2048", "Zor"))
        self.db.kullanici_sil(1)
        self.assertFalse(self.db.gecmis(1))

    def test_donem(self):
        bugun = date.today().isoformat()
        self.db.skor_ekle(1, "Sudoku", "Orta", 240, 302)
        self.db.baglanti.execute("UPDATE skorlar SET tarih='2000-01-01 12:30'")
        self.db.skor_ekle(1, "Sudoku", "Zor", 123, 40)
        self.db.skor_ekle(2, "Sudoku", "Orta", 103, 30, bugun, True)
        self.assertEqual(self.db.siralama("Sudoku")[0]["puan"], 240)
        for gun in [1, 7]:
            self.assertEqual(self.db.siralama("Sudoku", gun=gun)[0]["puan"], 123)
        self.assertEqual(self.db.siralama("Sudoku", gunluk=bugun)[0]["puan"], 103)

    def test_eski_veri(self):
        with TemporaryDirectory() as folder:
            db = Path(folder) / "eski.db"
            bag = sqlite3.connect(db)
            bag.executescript("""
              CREATE TABLE kullanicilar(id INTEGER PRIMARY KEY,kullanici_adi TEXT UNIQUE,sifre TEXT,ad_soyad TEXT);
              INSERT INTO kullanicilar VALUES(4,'test','abc1','Test');
              CREATE TABLE skorlar(id INTEGER PRIMARY KEY,kullanici_id INTEGER,oyun_id INTEGER,zorluk TEXT,puan INTEGER,sure INTEGER,tarih TEXT);
              INSERT INTO skorlar VALUES(1,4,1,'Kolay',100,NULL,NULL);
            """)
            bag.close()
            for _ in range(2):
                v = VeriTabani(db)
                self.assertTrue(v.giris_kontrol("test", "abc1"))
                self.assertFalse(v.giris_kontrol("test", "yanlis"))
                self.assertNotEqual(
                    v.baglanti.execute("SELECT sifre FROM kullanicilar").fetchone()[0],
                    "abc1",
                )
                self.assertEqual(v.siralama("Sudoku")[0]["puan"], 100)
                v.baglanti.close()
