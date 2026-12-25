"""Gerçek pencereyle kayıt, oyun sonu ve sıralama akışı. Yalnızca bellek içi veri."""

import sys
import time
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kod"))
from main import Uygulama
from test_yeni import tamamla


class Arayuz(unittest.TestCase):
    def test_tur(self):
        app = Uygulama(":memory:")
        hatalar = []
        app.report_callback_exception = lambda *e: hatalar.append(e)
        app.update()
        time.sleep(0.12)
        app.update()

        def tik(x, y):
            app.cv.event_generate("<Button-1>", x=app.x(x), y=app.y(y))
            app.update()
            self.assertEqual(hatalar, [])

        def al(**veri):
            for k, v in veri.items():
                app.girdiler[k].insert(0, v)

        tik(1040, 40)
        self.assertEqual(app.sayfa, "giris")
        tik(750, 610)
        self.assertEqual(app.sayfa, "kayit")
        al(name="Ayşe Test", id="test1", pw="ornek123", again="ornek123")
        tik(740, 646)
        self.assertEqual(app.isim, "test1")
        tik(260, 430)
        self.assertEqual(app.i, 0)
        app.oyun_tusu("Escape")
        self.assertEqual(app.durum, "bekle")
        app.oyun_tusu("Escape")
        g = app.oyun
        for s, c in g.bos_hucreler:
            app.secim = (s, c)
            app.oyun_tusu(str(g.cozum[s][c]))
        self.assertTrue(app.kaydedildi)
        app.kontrol()
        self.assertEqual(len(app.db.gecmis(app.uid)), 1)
        tik(882, 600)
        self.assertEqual(app.sayfa, "liderlik")
        tik(592, 120)
        self.assertTrue(app.hiz)
        tik(1020, 119)
        self.assertTrue(app.demo)
        app.ara("nova")
        self.assertEqual(len(app.db.gecmis(app.uid)), 1)
        app.basla(1, "2026-01-01")
        g = app.oyun
        s, c = next((s, c) for s, row in enumerate(g.mayinlar) for c, m in enumerate(row) if m)
        app.ac(s, c)
        self.assertTrue(g.patladi)
        self.assertTrue(app.kaydedildi)
        app.basla(2)
        app.oyun.tahta = [[256, 256, 0, 0]] + [[0] * 4 for _ in range(3)]
        app.oyun_tusu("Left")
        self.assertTrue(app.kaydedildi)
        app.git("istatistik")
        self.assertEqual(len(app.db.gecmis(app.uid)), 3)
        for i in range(3, 9):
            app.git("menu")
            tik(265 + 365 * (i % 3), 430 + 143 * (i // 3))
            self.assertEqual(app.i, i)
            app.oyun_tusu("Escape")
            app.oyun_tusu("Escape")
            g = app.oyun
            if i == 4:
                tik(140, 265)
                self.assertEqual(g.acik, [0])
                farkli = next(j for j, v in enumerate(g.kartlar) if v != g.kartlar[0])
                app.yeni_hamle(farkli)
                self.assertEqual(len(g.acik), 2)
                app.update()
                time.sleep(0.8)
                app.update()
                self.assertFalse(g.acik)
                self.assertEqual(hatalar, [])
            tamamla(i, g, app.yeni_hamle)
            self.assertTrue(app.kaydedildi, g.ad)
            self.assertEqual(app.durum, "son")
            self.assertEqual(len(app.db.siralama(g.ad, hiz=True)), 1)
            app.lider_ac(i)
            app.update()
        app.git("menu")
        tik(300, 290)
        self.assertEqual(app.oyun_filtre, -1)
        self.assertEqual(len(app.db.gecmis(app.uid)), 9)
        tik(595, 120)
        self.assertTrue(app.hiz)
        tik(305, 175)
        self.assertEqual(app.oyun_filtre, 2)
        self.assertEqual(hatalar, [])
        app.tema()
        app.git("profil")
        al(pw="ornek123", new="degisti5")
        app.gonder()
        app.cikis()
        app.git("giris")
        al(id="test1", pw="degisti5")
        app.gonder()
        self.assertEqual(app.isim, "test1")
        app.git("sil")
        al(pw="degisti5")
        app.gonder()
        self.assertIsNone(app.user)
        self.assertFalse(app.db.siralama("Sudoku"))
        app.update()
        app.kapat()
        self.assertEqual(hatalar, [])
