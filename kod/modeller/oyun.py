class Oyun:
    def __init__(self, ad, zorluk, kullanici_id):
        self.ad = ad
        self.zorluk = zorluk
        self.kullanici_id = kullanici_id
        self.skor = 0
        self.bitti = False

    def oyun_bitti_mi(self):
        raise Exception("Bu metot alt sınıfta yazılmalı")

    def skor_hesapla(self):
        raise Exception("Bu metot alt sınıfta yazılmalı")
