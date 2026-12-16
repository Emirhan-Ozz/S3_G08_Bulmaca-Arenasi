import sqlite3
from datetime import datetime

from modeller.skor import Skor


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

    def kullanici_ekle(self, kullanici_adi, sifre, ad_soyad):
        try:
            self.imlec.execute(
                "INSERT INTO kullanicilar (kullanici_adi, sifre, ad_soyad) VALUES (?, ?, ?)",
                (kullanici_adi, sifre, ad_soyad)
            )
            self.baglanti.commit()
        except sqlite3.IntegrityError:
            raise Exception("Bu kullanıcı adı alınmış")

    def kullanici_getir(self, kullanici_adi):
        self.imlec.execute(
            "SELECT * FROM kullanicilar WHERE kullanici_adi = ?",
            (kullanici_adi,)
        )
        return self.imlec.fetchone()

    def giris_kontrol(self, kullanici_adi, sifre):
        self.imlec.execute(
            "SELECT * FROM kullanicilar WHERE kullanici_adi = ? AND sifre = ?",
            (kullanici_adi, sifre)
        )
        return self.imlec.fetchone()

    def kullanici_guncelle(self, kullanici_id, ad_soyad, sifre):
        self.imlec.execute(
            "UPDATE kullanicilar SET ad_soyad = ?, sifre = ? WHERE id = ?",
            (ad_soyad, sifre, kullanici_id)
        )
        self.baglanti.commit()

    def kullanici_sil(self, kullanici_id):
        self.imlec.execute(
            "DELETE FROM kullanicilar WHERE id = ?",
            (kullanici_id,)
        )
        self.baglanti.commit()

    def oyun_id_getir(self, oyun_adi):
        self.imlec.execute("SELECT id FROM oyunlar WHERE ad = ?", (oyun_adi,))
        satir = self.imlec.fetchone()
        if satir is None:
            return None
        return satir[0]

    def skor_ekle(self, kullanici_id, oyun_adi, zorluk, puan, sure):
        oyun_id = self.oyun_id_getir(oyun_adi)
        if oyun_id is None:
            raise Exception("Oyun bulunamadı")
        tarih = datetime.now().strftime("%Y-%m-%d %H:%M")
        self.imlec.execute(
            "INSERT INTO skorlar (kullanici_id, oyun_id, zorluk, puan, sure, tarih) VALUES (?, ?, ?, ?, ?, ?)",
            (kullanici_id, oyun_id, zorluk, puan, sure, tarih)
        )
        self.baglanti.commit()

    def skorlari_listele(self, oyun_adi):
        self.imlec.execute(
            """
            SELECT kullanicilar.kullanici_adi, oyunlar.ad, skorlar.zorluk, skorlar.puan, skorlar.sure
            FROM skorlar
            JOIN kullanicilar ON skorlar.kullanici_id = kullanicilar.id
            JOIN oyunlar ON skorlar.oyun_id = oyunlar.id
            WHERE oyunlar.ad = ?
            ORDER BY skorlar.puan DESC
            LIMIT 10
            """,
            (oyun_adi,)
        )
        skorlar = []
        for satir in self.imlec.fetchall():
            skor = Skor(satir[0], satir[1], satir[2], satir[3], satir[4])
            skorlar.append(skor)
        return skorlar
