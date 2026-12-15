import sqlite3


class VeriTabani:
    def __init__(self, dosya_adi="bulmaca_arenasi.db"):
        self.baglanti = sqlite3.connect(dosya_adi)
        self.imlec = self.baglanti.cursor()
        self.imlec.execute("PRAGMA foreign_keys = ON")
        self.tablolari_olustur()

    def tablolari_olustur(self):
        self.imlec.execute("""
            CREATE TABLE IF NOT EXISTS kullanicilar (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                kullanici_adi TEXT NOT NULL UNIQUE,
                sifre TEXT NOT NULL,
                ad_soyad TEXT NOT NULL
            )
        """)

        self.imlec.execute("""
            CREATE TABLE IF NOT EXISTS oyunlar (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ad TEXT NOT NULL UNIQUE
            )
        """)

        self.imlec.execute("""
            CREATE TABLE IF NOT EXISTS skorlar (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                kullanici_id INTEGER NOT NULL,
                oyun_id INTEGER NOT NULL,
                zorluk TEXT NOT NULL,
                puan INTEGER NOT NULL,
                sure INTEGER,
                tarih TEXT,
                FOREIGN KEY(kullanici_id) REFERENCES kullanicilar(id) ON DELETE CASCADE,
                FOREIGN KEY(oyun_id) REFERENCES oyunlar(id)
            )
        """)

        self.imlec.execute("SELECT COUNT(*) FROM oyunlar")
        sayi = self.imlec.fetchone()[0]
        if sayi == 0:
            for oyun_adi in ["Sudoku", "Mayın Tarlası", "2048"]:
                self.imlec.execute("INSERT INTO oyunlar (ad) VALUES (?)", (oyun_adi,))

        self.baglanti.commit()
