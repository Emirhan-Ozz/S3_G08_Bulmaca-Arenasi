PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS kullanicilar (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    kullanici_adi TEXT NOT NULL UNIQUE,
    sifre TEXT NOT NULL,
    ad_soyad TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS oyunlar (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ad TEXT NOT NULL UNIQUE
);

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
);

INSERT INTO oyunlar (ad) VALUES ('Sudoku');
INSERT INTO oyunlar (ad) VALUES ('Mayın Tarlası');
INSERT INTO oyunlar (ad) VALUES ('2048');

INSERT INTO kullanicilar (kullanici_adi, sifre, ad_soyad) VALUES ('ali01', 'ali123', 'Ali Yılmaz');
INSERT INTO kullanicilar (kullanici_adi, sifre, ad_soyad) VALUES ('ayse02', 'ayse456', 'Ayşe Kaya');
INSERT INTO kullanicilar (kullanici_adi, sifre, ad_soyad) VALUES ('mehmet03', 'mehmet789', 'Mehmet Demir');

INSERT INTO skorlar (kullanici_id, oyun_id, zorluk, puan, sure, tarih) VALUES (1, 1, 'Kolay', 850, 300, '2026-12-10 14:20');
INSERT INTO skorlar (kullanici_id, oyun_id, zorluk, puan, sure, tarih) VALUES (2, 1, 'Orta', 1400, 420, '2026-12-11 10:05');
INSERT INTO skorlar (kullanici_id, oyun_id, zorluk, puan, sure, tarih) VALUES (1, 2, 'Kolay', 920, 80, '2026-12-12 16:40');
INSERT INTO skorlar (kullanici_id, oyun_id, zorluk, puan, sure, tarih) VALUES (3, 2, 'Zor', 2700, 100, '2026-12-13 19:15');
INSERT INTO skorlar (kullanici_id, oyun_id, zorluk, puan, sure, tarih) VALUES (2, 2, 'Orta', 1760, 120, '2026-12-14 11:30');
INSERT INTO skorlar (kullanici_id, oyun_id, zorluk, puan, sure, tarih) VALUES (3, 3, 'Kolay', 1024, 240, '2026-12-15 20:00');
INSERT INTO skorlar (kullanici_id, oyun_id, zorluk, puan, sure, tarih) VALUES (1, 3, 'Orta', 2048, 360, '2026-12-16 09:45');

SELECT * FROM kullanicilar WHERE kullanici_adi = 'ali01' AND sifre = 'ali123';

SELECT * FROM kullanicilar WHERE kullanici_adi = 'ali01';

INSERT INTO kullanicilar (kullanici_adi, sifre, ad_soyad) VALUES ('zeynep04', 'zey111', 'Zeynep Çelik');

UPDATE kullanicilar SET ad_soyad = 'Zeynep Çelik Ak', sifre = 'zey222' WHERE id = 4;

INSERT INTO skorlar (kullanici_id, oyun_id, zorluk, puan, sure, tarih) VALUES (4, 2, 'Kolay', 900, 100, '2026-12-17 15:10');

DELETE FROM kullanicilar WHERE id = 4;

SELECT id FROM oyunlar WHERE ad = 'Mayın Tarlası';

SELECT kullanicilar.kullanici_adi, oyunlar.ad, skorlar.zorluk, skorlar.puan, skorlar.sure
FROM skorlar
JOIN kullanicilar ON skorlar.kullanici_id = kullanicilar.id
JOIN oyunlar ON skorlar.oyun_id = oyunlar.id
WHERE oyunlar.ad = 'Mayın Tarlası'
ORDER BY skorlar.puan DESC
LIMIT 10;
