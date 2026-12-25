-- Bulmaca Arenası / Yeni kurulum şeması
-- Eski veritabanını taşımak için uygulamayı kullanın.
PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS oturumlar (oyuncu INTEGER NOT NULL, oyun INTEGER NOT NULL, veri TEXT NOT NULL, tarih REAL NOT NULL, PRIMARY KEY (oyuncu, oyun));

CREATE TABLE IF NOT EXISTS kullanicilar (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    kullanici_adi TEXT NOT NULL UNIQUE,
    sifre TEXT NOT NULL, -- rastgele tuz ve scrypt özeti
    ad_soyad TEXT NOT NULL,
    ozetli INTEGER NOT NULL DEFAULT 1
);
CREATE TABLE IF NOT EXISTS oyunlar (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ad TEXT NOT NULL UNIQUE
);
CREATE TABLE IF NOT EXISTS skorlar (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    kullanici_id INTEGER NOT NULL REFERENCES kullanicilar(id) ON DELETE CASCADE,
    oyun_id INTEGER NOT NULL REFERENCES oyunlar(id),
    zorluk TEXT NOT NULL,
    puan INTEGER NOT NULL,
    sure INTEGER,
    tarih TEXT,
    gunluk TEXT,
    kazandi INTEGER
);
CREATE INDEX IF NOT EXISTS oyuncu_gecmisi ON skorlar(kullanici_id, tarih DESC);
CREATE INDEX IF NOT EXISTS oyun_puani ON skorlar(oyun_id, zorluk, puan DESC);

INSERT OR IGNORE INTO oyunlar(ad) VALUES ('Sudoku'), ('Mayın Tarlası'), ('2048'), ('Kelime Avı'), ('Hafıza'), ('Labirent'), ('Nonogram'), ('Kaydırmaca'), ('Işıklar'), ('Kakuro'), ('Kelime Tahmini'), ('Boru Hattı'), ('Tangram'), ('Renk Kodu'), ('Blok Kaçışı'), ('Köprüler'), ('Renk Sıralama'), ('Satranç'), ('Hanoi'), ('Sayı Hedefi'), ('İşlem Kareleri'), ('Kutu İtme'), ('Futoshiki'), ('Hitori'), ('Akari'), ('Nurikabe'), ('Lazer Aynaları'), ('Sayı Piramidi'), ('Desen Hafızası'), ('Mantık Dedektifi');

-- Örnek sorgu. Her oyuncunun en iyi Sudoku sonucu
WITH adaylar AS (
    SELECT s.*, k.kullanici_adi,
           ROW_NUMBER() OVER (
               PARTITION BY kullanici_id
               ORDER BY puan DESC, sure IS NULL, sure, tarih, s.id
           ) AS tercih
    FROM skorlar s
    JOIN kullanicilar k ON k.id = s.kullanici_id
    JOIN oyunlar o ON o.id = s.oyun_id
    WHERE o.ad = 'Sudoku' AND puan > 0
)
SELECT kullanici_adi, zorluk, puan, sure, tarih
FROM adaylar WHERE tercih = 1
ORDER BY puan DESC, sure IS NULL, sure, tarih, id;

CREATE TABLE IF NOT EXISTS tercihler (
        oyuncu INTEGER PRIMARY KEY REFERENCES kullanicilar(id) ON DELETE CASCADE,
        avatar INTEGER NOT NULL, cerceve INTEGER NOT NULL, favori TEXT NOT NULL);
