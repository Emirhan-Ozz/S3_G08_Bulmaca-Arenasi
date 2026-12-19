import time

from modeller.oyun import Oyun


def sure_yazisi_yap(sure):
    dakika = sure // 60
    saniye = sure % 60
    return f"{dakika:02d}:{saniye:02d}"


class SureliOyun(Oyun):
    def __init__(self, ad, zorluk, kullanici_id):
        super().__init__(ad, zorluk, kullanici_id)
        self.baslangic = 0
        self.bitis = 0

    def baslat(self):
        self.baslangic = time.time()
        self.bitis = 0
        self.bitti = False

    def bitir(self):
        self.bitis = time.time()
        self.bitti = True

    def gecen_sure(self):
        if self.baslangic == 0:
            return 0
        if self.bitis == 0:
            return int(time.time() - self.baslangic)
        return int(self.bitis - self.baslangic)

    def sure_yazisi(self):
        return sure_yazisi_yap(self.gecen_sure())
