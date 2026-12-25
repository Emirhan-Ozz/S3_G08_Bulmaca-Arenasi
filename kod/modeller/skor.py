from modeller.sureli_oyun import sure_yazisi_yap


class Skor:
    def __init__(self, kullanici_adi, oyun_adi, zorluk, puan, sure):
        self.kullanici_adi = kullanici_adi
        self.oyun_adi = oyun_adi
        self.zorluk = zorluk
        self.puan = puan
        self.sure = sure

    @property
    def puan(self):
        return self._puan

    @puan.setter
    def puan(self, deger):
        if not isinstance(deger, int):
            raise TypeError("Puan tam sayı olmalı")
        if deger < 0:
            raise ValueError("Puan negatif olamaz")
        self._puan = deger

    def sure_yazisi(self):
        if self.sure is None:
            return "-"
        return sure_yazisi_yap(self.sure)

    def tablo_satiri(self, sira):
        return f"{sira}. {self.kullanici_adi} | {self.zorluk} | {self.puan} puan | {self.sure_yazisi()}"
