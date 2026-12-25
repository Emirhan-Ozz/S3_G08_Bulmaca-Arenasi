import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kod"))
from modeller.katalog import KATALOG
from veritabani.veritabani import ZORLUKLAR


def tamam(i, g, oyna):
    if i == 21:
        for x in g.yol:
            if g.bitti:
                break
            oyna(x)
    elif i == 28:
        oyna("basla")
        for x in g.sira:
            oyna(x)
    else:
        for x, v in enumerate(g.cozum):
            if g.bitti:
                break
            if g.tahta[x] == v:
                continue
            if i in (20, 22, 27):
                oyna(x)
                for d in str(v):
                    oyna("gir", int(d))
            elif i == 29:
                oyna(x, v)
            else:
                oyna(x)


class UcTest(unittest.TestCase):
    def test_tahta(self):
        for i in range(20, 30):
            for z in ZORLUKLAR:
                for k in range(12):
                    with self.subTest(i=i, z=z, k=k):
                        g = KATALOG[i].model(z, 1, seed=k)
                        self.assertFalse(g.kazandi_mi())
                        g.baslat()
                        tamam(i, g, g.oyna)
                        self.assertTrue(g.kazandi_mi() and g.bitti)

    def test_koç_ve_ara_kayit(self):
        from modeller.koc import adim, plan
        from veritabani.oturum import sakla, yukle

        self.assertEqual(len({j for j, z, ok in plan([])}), 3)
        for i, k in enumerate(KATALOG):
            with self.subTest(i=i):
                g = k.model("Kolay", 1, "ornek")
                g.baslat()
                g.baslangic -= 72
                for en in (True, False):
                    self.assertTrue(adim(i, g, en))
                s = sakla(g, [{(1, 2): {1, 2}}])
                yeni, ek = yukle(i, 1, s)
                self.assertEqual(ek, [{(1, 2): {1, 2}}])
                self.assertGreaterEqual(yeni.gecen_sure(), 72)
                self.assertEqual(yeni.rng.random(), g.rng.random())
                self.assertEqual(yeni.ad, k.ad)
                with self.assertRaises(ValueError):
                    yukle(i, 2, s)

    def test_yedek(self):
        import tempfile

        from veritabani.oturum import geri_yukle, yedek
        from veritabani.veritabani import VeriTabani

        db = VeriTabani(":memory:")
        self.addCleanup(db.baglanti.close)
        uid = db.kullanici_ekle("Deniz", "deneme123", "Deniz")["id"]
        db.skor_ekle(uid, "Akari", "Orta", 457, 89, None, True)
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "ornek.arena"
            yedek(db.baglanti, p)
            db.kullanici_sil(uid)
            geri_yukle(db.baglanti, p)
            self.assertEqual(len(db.gecmis(uid)), 1)
            with self.assertRaises(FileExistsError):
                yedek(db.baglanti, p)
            with self.assertRaises(ValueError):
                import sqlite3

                invalid = Path(tmp) / "bos.arena"
                sqlite3.connect(invalid).close()
                geri_yukle(db.baglanti, invalid)
            self.assertEqual(len(db.gecmis(uid)), 1)

    def test_ekran(self):
        from main import Uygulama

        app = Uygulama(":memory:")
        app.hareket = app.efekt = False
        app.update()
        app.en = True
        app.git("menu")
        app.git("antrenman")
        app.git("sistem")
        app.git("menu")
        app.kontrast = True
        app.game_errors = []
        app.report_callback_exception = lambda *s: app.game_errors.append(s)
        for i in range(20, 30):
            app.ayarla("no", 2)
            app.basla(i, seed="ekran")
            g = app.oyun
            app.git("menu")
            self.assertIn(i, app.yarim)
            app.ac_oyun(i)
            self.assertEqual(app.oyun.tahta, g.tahta)
            tamam(i, app.oyun, app.yeni_hamle)
            self.assertEqual(app.durum, "son")
            app.git("menu")
            self.assertNotIn(i, app.yarim)
        app.update()
        self.assertFalse(app.game_errors)
        app.kapat()

    def test_guncelleme(self):
        import json
        from io import BytesIO
        from unittest.mock import patch

        from arayuz import guncelle

        url = f"https://github.com/{guncelle.DEPO}/releases/download/v3.0.2/{guncelle.DOSYA}"
        veri = {
            "tag_name": "v3.0.2",
            "assets": [{"browser_download_url": url, "digest": "sha256:" + "a" * 64}],
        }
        with patch.object(guncelle, "urlopen", return_value=BytesIO(json.dumps(veri).encode())):
            self.assertEqual(guncelle.kontrol()[0], "v3.0.2")
        veri["assets"][0]["browser_download_url"] = "https://example.org/file"
        with (
            patch.object(guncelle, "urlopen", return_value=BytesIO(json.dumps(veri).encode())),
            self.assertRaises(ValueError),
        ):
            guncelle.kontrol()

    def test_kurulum(self):
        import tempfile

        from araclar.kurulum import kur

        with tempfile.TemporaryDirectory() as d:
            p = Path(d)
            kaynak = p / "oyun"
            kaynak.write_bytes(b"test")
            yer = p / "Arena"
            uygulama = kur(kaynak, yer)
            db = yer / "bulmaca_arenasi.db"
            db.write_bytes(b"kayit")
            kaynak.write_bytes(b"test2")
            kur(kaynak, yer)
            self.assertEqual(db.read_bytes(), b"kayit")
            self.assertEqual(uygulama.read_bytes(), b"test2")

    def test_piramit_aciklama(self):
        from modeller.koc import adim

        for seed in range(20):
            g = KATALOG[27].model("Zor", 1, seed)
            self.assertIn(" + ", adim(27, g))
            self.assertIn(" = ", adim(27, g, True))
