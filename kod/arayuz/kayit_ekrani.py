from modeller.kullanici import Kullanici


class KayitEkrani:
    def kayit(self, ad, sifre, data):
        if sifre != data["again"]:
            raise ValueError("Şifreler eşleşmiyor.")
        u = Kullanici(ad, sifre, data["name"])
        return self.db.kullanici_ekle(u.kullanici_adi, u.sifre, u.ad_soyad)
