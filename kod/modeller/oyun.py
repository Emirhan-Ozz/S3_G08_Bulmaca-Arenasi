class Oyun:
    def __init__(self, ad, zorluk, kullanici_id):
        self.ad = ad
        self.zorluk = zorluk
        self.kullanici_id = kullanici_id
        self.skor = 0
        self.bitti = False

    @property
    def zorluk(self):
        return self._zorluk

    @zorluk.setter
    def zorluk(self, deger):
        deger = deger.strip().title()
        if deger not in ["Kolay", "Orta", "Zor"]:
            raise ValueError("Zorluk Kolay, Orta veya Zor olmalı")
        self._zorluk = deger

    @property
    def skor(self):
        return self._skor

    @skor.setter
    def skor(self, deger):
        if not isinstance(deger, int):
            raise TypeError("Skor tam sayı olmalı")
        deger = max(deger, 0)
        self._skor = deger

    def zorluk_carpani(self):
        match self.zorluk:
            case "Kolay":
                return 1
            case "Orta":
                return 2
            case "Zor":
                return 3

    def oyun_bitti_mi(self):
        raise NotImplementedError("Bu metot alt sınıfta yazılmalı")

    def skor_hesapla(self):
        raise NotImplementedError("Bu metot alt sınıfta yazılmalı")
