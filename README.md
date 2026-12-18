# Bulmaca Arenası

MBP 207 Görsel Programlama dönem sonu projesi (S3 - G08)

Kullanıcıların Sudoku, Mayın Tarlası ve 2048 oyunlarını zorluk seviyesi seçip süreli olarak oynayabildiği, skorları her oyun için ayrı liderlik tablosunda tutan masaüstü uygulaması.

## Grup üyeleri

| Ad Soyad | Öğrenci No | GitHub |
|---|---|---|
| Emirhan Öz | 20252425222 | Emirhan-Ozz |
| Turan Alp Doğan | 20252425232 | alpdogan1 |
| Derin Mühür | 20252425204 | d098768 |

## Görev dağılımı

| Üye | Model sınıfları | Ekranlar | Diğer |
|---|---|---|---|
| Emirhan Öz | `Oyun`, `SureliOyun`, `Sudoku` | Ana menü, Sudoku ekranı, `main.py` (`Uygulama`) | Proje iskeleti, README, sunum, teslim |
| Derin Mühür | `VeriTabani`, `Skor`, `MayinTarlasi` | Mayın Tarlası ekranı | `veritabani.sql`, ekran görüntüleri |
| Turan Alp Doğan | `Kullanici`, `Oyun2048` | Giriş, kayıt, profil, liderlik, 2048 ekranı | Sınıf diyagramı |

## Projenin amacı

Kullanıcılar hesap açıp giriş yapar, ana menüden zorluk seçer ve üç bulmaca oyunundan birini oynar. Oyun bitince puan ve süre veri tabanına kaydedilir. Liderlik tablosunda her oyunun en yüksek 10 skoru görünür. Profil ekranından ad soyad ve şifre değiştirilebilir, hesap silinebilir.

- Sudoku: zorluğa göre 30/40/50 boş hücre, 5/4/3 ipucu hakkı
- Mayın Tarlası: zorluğa göre 8x8, 10x10, 12x12 tahta
- 2048: zorluğa göre 512, 1024, 2048 hedef

## Kullanılanlar

- Python 3.10 veya üstü (`match/case` kullanıldığı için)
- Arayüz: CustomTkinter
- Veri tabanı: SQLite (`bulmaca_arenasi.db`, ilk çalıştırmada kendisi oluşur)

## Veri Tabanı

Veri tabanında 3 tablo var. Tabloların SQL kodu, örnek veriler ve uygulamanın kullandığı sorgular `veritabani.sql` dosyasındadır.

| Tablo | Alanlar | Açıklama |
|---|---|---|
| `kullanicilar` | `id` (PK), `kullanici_adi` (benzersiz), `sifre`, `ad_soyad` | Kayıtlı kullanıcılar |
| `oyunlar` | `id` (PK), `ad` (benzersiz) | Sudoku, Mayın Tarlası, 2048 |
| `skorlar` | `id` (PK), `kullanici_id` (FK), `oyun_id` (FK), `zorluk`, `puan`, `sure`, `tarih` | Bitirilen oyunların skorları |

İlişkiler:

- `skorlar.kullanici_id` → `kullanicilar.id`: bir kullanıcının birden çok skoru olabilir. Kullanıcı silinince skorları da silinir (`ON DELETE CASCADE`).
- `skorlar.oyun_id` → `oyunlar.id`: bir oyunun birden çok skoru olabilir.

## Kurulum ve çalıştırma

1. Projeyi PyCharm ile açın.
2. PyCharm'ın önerdiği "Install requirements" uyarısını kabul edin ya da terminalde `pip install -r kod/requirements.txt` yazın.
3. `kod/main.py` dosyasını çalıştırın.
4. İlk açılışta "Kayıt Ol" ile hesap açıp giriş yapın.

## GitHub

https://github.com/Emirhan-Ozz/S3_G08_Bulmaca-Arenasi
