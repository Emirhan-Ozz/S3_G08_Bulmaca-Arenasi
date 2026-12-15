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
            raise Exception("Kullanıcı adı 3 ile 15 karakter arasında olmalı")
        if " " in deger:
            raise Exception("Kullanıcı adında boşluk olamaz")
        self._kullanici_adi = deger

    @property
    def sifre(self):
        return self._sifre

    @sifre.setter
    def sifre(self, deger):
        if len(deger) < 4:
            raise Exception("Şifre en az 4 karakter olmalı")
        rakam_var = False
        for karakter in deger:
            if karakter.isdigit():
                rakam_var = True
                break
        if not rakam_var:
            raise Exception("Şifrede en az bir rakam olmalı")
        self._sifre = deger

    @property
    def ad_soyad(self):
        return self._ad_soyad

    @ad_soyad.setter
    def ad_soyad(self, deger):
        deger = deger.strip().title()
        if deger == "":
            raise Exception("Ad soyad boş olamaz")
        self._ad_soyad = deger

    def sifre_dogru_mu(self, sifre):
        return self.sifre == sifre

    def bilgileri_guncelle(self, ad_soyad, sifre):
        self.ad_soyad = ad_soyad
        self.sifre = sifre
