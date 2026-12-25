"""Gerçek pencereyle kayıt, oyun sonu ve sıralama akışı. Yalnızca bellek içi veri."""

import sys
import time
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "kod"))
from main import Uygulama
from test_v2 import bitir
from test_yeni import tamamla


class Arayuz(unittest.TestCase):
    def test_tur(self):
        app = Uygulama(":memory:")
        app.efekt = False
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
        tik(146, 490)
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
            tik(146 + 218 * (i % 5), 490 + 213 * (i // 5))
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
        tik(1020, 766)
        self.assertEqual(app.oyun_filtre, -1)
        self.assertEqual(len(app.db.gecmis(app.uid)), 9)
        tik(595, 120)
        self.assertTrue(app.hiz)
        tik(305, 175)
        tik(680, 215)
        self.assertEqual(app.oyun_filtre, 2)
        self.assertEqual(hatalar, [])
        for i in range(9, 20):
            app.git("menu")
            if i > 9:
                tik(670, 766)
            j = i % 10
            tik(146 + 218 * (j % 5), 490 + 213 * (j // 5))
            self.assertEqual(app.i, i)
            bitir(i, app.oyun, app.yeni_hamle)
            self.assertEqual(app.durum, "son", app.oyun.ad)
            self.assertTrue(app.kaydedildi)
        app.git("istatistik")
        self.assertEqual(len(app.veri["rozet"]), 50)
        self.assertEqual(len(app.veri["rows"]), 20)
        for i in range(6):
            app.filtre("sekme", i)
        app.git("menu")
        app.favori(19)
        app.git("menu")
        self.assertIn(19, app.fav)
        app.git("rekabet")
        al(ad1="Ece")
        app.liste_ac("rekabet")
        app.oyun_sec(10)
        self.assertEqual(app.girdiler["ad1"].get(), "Ece")
        app.rekabet_basla()
        hedef = app.oyun.hedef
        bitir(10, app.oyun, app.yeni_hamle)
        tik(834, 545)
        self.assertEqual(app.sayfa, "devir")
        tik(633, 550)
        self.assertEqual(hedef, app.oyun.hedef)
        bitir(10, app.oyun, app.yeni_hamle)
        tik(834, 545)
        self.assertEqual(app.sayfa, "ozet")
        self.assertEqual(len(app.db.gecmis(app.uid)), 20)
        app.git("rekabet")
        app.rekabet_basla()
        app.dur()
        tik(826, 524)
        self.assertEqual(app.turlar[0][:2], (False, 0))
        app.git("rekabet")
        app.rekabet_sec("rmod", 1)
        app.rekabet_basla()
        app.oyun.baslangic -= 610
        self.assertTrue(app.sure_kontrol())
        self.assertFalse(app.kaydedildi)
        app.git("rekabet")
        app.rekabet_sec("rmod", 2)
        app.rekabet_basla()
        for i in range(9):
            self.assertEqual(app.i, i)
            app.atla()
            tik(840, 543)
        self.assertEqual(app.sayfa, "ozet")
        self.assertEqual(len(app.turlar), 9)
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
