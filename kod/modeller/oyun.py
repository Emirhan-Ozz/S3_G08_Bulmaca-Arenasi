from abc import ABC, abstractmethod


class Oyun(ABC):
    """Tüm oyunların türediği soyut temel sınıf."""

    GECERLI_ZORLUKLAR = ("Kolay", "Orta", "Zor")

    DEVAM_EDIYOR = "devam ediyor"
    KAZANILDI = "kazanıldı"
    KAYBEDILDI = "kaybedildi"

    def __init__(self, ad, zorluk, kullanici):
        self.ad = ad
        self.zorluk = zorluk
        self.kullanici = kullanici
        self.skor = 0
        self.durum = Oyun.DEVAM_EDIYOR

    @property
    def skor(self):
        return self._skor

    @skor.setter
    def skor(self, deger):
        if deger < 0:
            raise ValueError("Skor 0'ın altında bir değer olamaz.")
        self._skor = deger

    @property
    def zorluk(self):
        return self._zorluk

    @zorluk.setter
    def zorluk(self, deger):
        if deger not in Oyun.GECERLI_ZORLUKLAR:
            raise ValueError("Zorluk 'Kolay', 'Orta' ya da 'Zor' olarak seçilmelidir.")
        self._zorluk = deger

    @abstractmethod
    def oyun_bitti_mi(self):
        pass

    @abstractmethod
    def skor_hesapla(self):
        pass