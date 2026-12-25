import time

from modeller.oyun import Oyun


def sure_yazisi_yap(sure):
    return "—" if sure is None else f"{sure // 60:02d}:{sure % 60:02d}"


class SureliOyun(Oyun):
    def __init__(self, ad, zorluk, kullanici_id):
        super().__init__(ad, zorluk, kullanici_id)
        self.baslangic = self.duraklama = self.bitis = None

    def baslat(self):
        self.baslangic = time.monotonic()
        self.duraklama = self.bitis = None
        self.bitti = False

    def duraklat(self):
        if not self.bitti and self.duraklama is None:
            self.duraklama = time.monotonic()

    def devam(self):
        if self.duraklama is not None and self.baslangic is not None:
            self.baslangic += time.monotonic() - self.duraklama
            self.duraklama = None

    def bitir(self):
        if self.bitis is None:
            self.bitis = self.duraklama or time.monotonic()
        self.bitti = True

    def gecen_sure(self):
        if self.baslangic is None:
            return 0
        return int((self.bitis or self.duraklama or time.monotonic()) - self.baslangic)

    def sure_yazisi(self):
        return sure_yazisi_yap(self.gecen_sure())
