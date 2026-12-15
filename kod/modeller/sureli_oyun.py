import time

from modeller.oyun import Oyun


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
