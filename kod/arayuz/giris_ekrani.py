class GirisEkrani:
    def dogrula(self, ad, sifre):
        if not self.db.giris_kontrol(ad, sifre):
            raise ValueError("Kullanıcı adı veya şifre hatalı.")
