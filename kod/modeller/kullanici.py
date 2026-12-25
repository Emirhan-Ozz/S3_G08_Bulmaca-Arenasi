class Kullanici:
    def __init__(self, kullanici_adi, sifre, ad_soyad, id=None):
        self.id = id
        self.kullanici_adi = kullanici_adi
        self.sifre = sifre
        self.ad_soyad = ad_soyad

    @property
    def kullanici_adi(self):
        return self._kullanici_adi

    @kullanici_adi.setter
    def kullanici_adi(self, deger):
        deger = deger.strip()
        if len(deger) < 3 or len(deger) > 15:
            raise ValueError("Kullanıcı adı 3 ile 15 karakter arasında olmalı")
        if any(x.isspace() for x in deger):
            raise ValueError("Kullanıcı adında boşluk olamaz")
        self._kullanici_adi = deger

    @property
    def sifre(self):
        return self._sifre

    @sifre.setter
    def sifre(self, deger):
        if len(deger) < 8:
            raise ValueError("Şifre en az 8 karakter olmalı")
        rakam_var = False
        for karakter in deger:
            if karakter.isdigit():
                rakam_var = True
                break
        if not rakam_var:
            raise ValueError("Şifrede en az bir rakam olmalı")
        self._sifre = deger

    @property
    def ad_soyad(self):
        return self._ad_soyad

    @ad_soyad.setter
    def ad_soyad(self, deger):
        self._ad_soyad = self.ad_kontrol(deger)

    @staticmethod
    def ad_kontrol(deger):
        deger = " ".join(deger.split())
        if len(deger) > 48:
            raise ValueError("Ad soyad en fazla 48 karakter olmalı")
        if deger == "":
            raise ValueError("Ad soyad boş olamaz")
        return deger

    def sifre_dogru_mu(self, sifre):
        return self.sifre == sifre

    def bilgileri_guncelle(self, ad_soyad, sifre):
        self.ad_soyad = ad_soyad
        self.sifre = sifre
