import hashlib
import hmac
import os
import sqlite3
from datetime import datetime, timedelta

from modeller.katalog import OYUNLAR
from modeller.skor import Skor

ZORLUKLAR = ("Kolay", "Orta", "Zor")


def sifre_ozeti(sifre, tuz=None):
    tuz = tuz or os.urandom(16)
    ozet = hashlib.scrypt(sifre.encode(), salt=tuz, n=2**15, r=8, p=3, maxmem=64 * 1024**2)
    return tuz.hex() + "$" + ozet.hex()


class VeriTabani:
    def __init__(self, dosya_adi="bulmaca_arenasi.db"):
        self.baglanti = sqlite3.connect(dosya_adi)
        self.baglanti.row_factory = sqlite3.Row
        self.baglanti.execute("PRAGMA foreign_keys = ON")
        self.tablolari_olustur()

    def tablolari_olustur(self):
        with self.baglanti as db:
            db.execute("BEGIN IMMEDIATE")
            db.execute(
                "CREATE TABLE IF NOT EXISTS oturumlar (oyuncu INTEGER NOT NULL, oyun INTEGER NOT NULL, veri TEXT NOT NULL, tarih REAL NOT NULL, PRIMARY KEY (oyuncu, oyun))"
            )
            db.execute("""CREATE TABLE IF NOT EXISTS kullanicilar (
                id INTEGER PRIMARY KEY AUTOINCREMENT, kullanici_adi TEXT NOT NULL UNIQUE,
                sifre TEXT NOT NULL, ad_soyad TEXT NOT NULL, ozetli INTEGER NOT NULL DEFAULT 1)""")
            db.execute("""CREATE TABLE IF NOT EXISTS oyunlar (
                id INTEGER PRIMARY KEY AUTOINCREMENT, ad TEXT NOT NULL UNIQUE)""")
            db.execute("""CREATE TABLE IF NOT EXISTS skorlar (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                kullanici_id INTEGER NOT NULL REFERENCES kullanicilar(id) ON DELETE CASCADE,
                oyun_id INTEGER NOT NULL REFERENCES oyunlar(id),
                zorluk TEXT NOT NULL, puan INTEGER NOT NULL, sure INTEGER, tarih TEXT,
                gunluk TEXT, kazandi INTEGER)""")
            db.execute("""CREATE TABLE IF NOT EXISTS tercihler (
        oyuncu INTEGER PRIMARY KEY REFERENCES kullanicilar(id) ON DELETE CASCADE,
        avatar INTEGER NOT NULL, cerceve INTEGER NOT NULL, favori TEXT NOT NULL)""")
            for tablo, alan, tip in [
                ("kullanicilar", "ozetli", "INTEGER NOT NULL DEFAULT 0"),
                ("skorlar", "gunluk", "TEXT"),
                ("skorlar", "kazandi", "INTEGER"),
            ]:
                if alan not in [r[1] for r in db.execute(f"PRAGMA table_info({tablo})")]:
                    db.execute(f"ALTER TABLE {tablo} ADD COLUMN {alan} {tip}")
            for uid, sifre in db.execute(
                "SELECT id,sifre FROM kullanicilar WHERE ozetli=0"
            ).fetchall():
                db.execute(
                    "UPDATE kullanicilar SET sifre=?,ozetli=1 WHERE id=?", (sifre_ozeti(sifre), uid)
                )
            for ad in OYUNLAR:
                db.execute(
                    "INSERT INTO oyunlar(ad) SELECT ? WHERE NOT EXISTS "
                    "(SELECT 1 FROM oyunlar WHERE ad=?)",
                    (ad, ad),
                )
            db.execute(
                "CREATE INDEX IF NOT EXISTS oyuncu_gecmisi ON skorlar(kullanici_id, tarih DESC)"
            )
            db.execute(
                "CREATE INDEX IF NOT EXISTS oyun_puani ON skorlar(oyun_id, zorluk, puan DESC)"
            )

    def kullanici_ekle(self, kullanici_adi, sifre, ad_soyad):
        try:
            with self.baglanti as db:
                db.execute(
                    "INSERT INTO kullanicilar(kullanici_adi,sifre,ad_soyad,ozetli) VALUES (?,?,?,1)",
                    (kullanici_adi, sifre_ozeti(sifre), ad_soyad),
                )
        except sqlite3.IntegrityError as e:
            raise ValueError("Bu kullanıcı adı alınmış.") from e
        return self.kullanici_getir(kullanici_adi)

    def kullanici_getir(self, kullanici_adi):
        return self.baglanti.execute(
            "SELECT id,kullanici_adi,ad_soyad FROM kullanicilar WHERE kullanici_adi=?",
            (kullanici_adi,),
        ).fetchone()

    def giris_kontrol(self, kullanici_adi, sifre):
        satir = self.baglanti.execute(
            "SELECT sifre FROM kullanicilar WHERE kullanici_adi=?", (kullanici_adi,)
        ).fetchone()
        if satir:
            tuz = bytes.fromhex(satir[0].split("$")[0])
            if hmac.compare_digest(sifre_ozeti(sifre, tuz), satir[0]):
                return self.kullanici_getir(kullanici_adi)

    def kullanici_guncelle(self, kullanici_id, ad_soyad, sifre=None):
        with self.baglanti as db:
            db.execute("UPDATE kullanicilar SET ad_soyad=? WHERE id=?", (ad_soyad, kullanici_id))
            if sifre:
                db.execute(
                    "UPDATE kullanicilar SET sifre=?,ozetli=1 WHERE id=?",
                    (sifre_ozeti(sifre), kullanici_id),
                )

    def kullanici_sil(self, kullanici_id):
        with self.baglanti as db:
            db.execute("DELETE FROM oturumlar WHERE oyuncu=?", (kullanici_id,))
            db.execute("DELETE FROM kullanicilar WHERE id=?", (kullanici_id,))

    def oyun_id_getir(self, oyun_adi):
        row = self.baglanti.execute("SELECT id FROM oyunlar WHERE ad=?", (oyun_adi,)).fetchone()
        if row:
            return row[0]
        raise ValueError("Oyun bulunamadı.")

    def skor_ekle(self, kullanici_id, oyun_adi, zorluk, puan, sure, gunluk=None, kazandi=None):
        if zorluk not in ZORLUKLAR or puan < 0 or (sure is not None and sure < 0):
            raise ValueError("Geçersiz oyun sonucu.")
        with self.baglanti as db:
            db.execute(
                """INSERT INTO skorlar(kullanici_id,oyun_id,zorluk,puan,sure,tarih,gunluk,kazandi)
                       VALUES (?,?,?,?,?,?,?,?)""",
                (
                    kullanici_id,
                    self.oyun_id_getir(oyun_adi),
                    zorluk,
                    puan,
                    sure,
                    datetime.now().isoformat(" ", "seconds"),
                    gunluk,
                    kazandi,
                ),
            )

    def siralama(self, oyun, zorluk=None, gun=0, gunluk=None, hiz=False):
        # İki sabit sıralama ifadesi, tabloya dışarıdan SQL alınmaz.
        kural = "sure, puan DESC, tarih" if hiz else "puan DESC, sure IS NULL, sure, tarih"
        kosul = "kazandi=1 AND sure IS NOT NULL" if hiz else "puan>0"
        baslangic = (datetime.now() - timedelta(days=gun - 1)).date().isoformat() if gun else None
        return self.baglanti.execute(
            f"""
            WITH sonuclar AS (
                SELECT s.*, k.kullanici_adi,
                ROW_NUMBER() OVER (PARTITION BY kullanici_id ORDER BY
                    {kural}, s.id) AS tercih
                FROM skorlar s JOIN kullanicilar k ON k.id=s.kullanici_id
                WHERE oyun_id=? AND {kosul} AND (? IS NULL OR zorluk=?)
                AND (? IS NULL OR (tarih>=? AND tarih<date('now','localtime','+1 day'))) AND (? IS NULL OR gunluk=?)
            )
            SELECT *, ROW_NUMBER() OVER (ORDER BY {kural}, id) AS sira
            FROM sonuclar WHERE tercih=1 ORDER BY sira
            """,
            (self.oyun_id_getir(oyun), zorluk, zorluk, baslangic, baslangic, gunluk, gunluk),
        ).fetchall()

    def skorlari_listele(self, oyun_adi):
        return [
            Skor(r["kullanici_adi"], oyun_adi, r["zorluk"], r["puan"], r["sure"])
            for r in self.siralama(oyun_adi)[:10]
        ]

    def ozet(self, uid):
        return self.baglanti.execute(
            """
            SELECT o.ad, count(s.id) adet, sum(coalesce(s.kazandi,0)) zafer,
                   max(s.puan) rekor, sum(coalesce(s.sure,0)) sure
            FROM oyunlar o LEFT JOIN skorlar s ON o.id=s.oyun_id AND s.kullanici_id=?
            GROUP BY o.id""",
            (uid,),
        ).fetchall()

    def gecmis(self, uid):
        return self.baglanti.execute(
            """SELECT s.*,o.ad FROM skorlar s JOIN oyunlar o ON s.oyun_id=o.id
            WHERE kullanici_id=? ORDER BY tarih DESC,s.id DESC LIMIT 50""",
            (uid,),
        ).fetchall()
