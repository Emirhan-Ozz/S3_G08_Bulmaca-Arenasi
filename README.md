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

## Sınıf Yapısı

Tüm sınıflar, özellikleri, metotları ve aralarındaki ilişkiler `sinif_diyagrami.png` ve `sinif_diyagrami.pdf` dosyalarındadır.

| Sınıf | Dosya | Görevi |
|---|---|---|
| `Oyun` | `modeller/oyun.py` | Tüm oyunların üst sınıfı. Zorluk ve skoru property ile kontrol eder, zorluk çarpanını verir. |
| `SureliOyun` | `modeller/sureli_oyun.py` | `Oyun`'dan türer. Oyunun süresini tutar (başlat, bitir, geçen süre). |
| `Sudoku` | `modeller/sudoku.py` | `SureliOyun`'dan türer. Tahtayı oluşturur, hamleleri ve ipuçlarını kontrol eder, skoru hesaplar. |
| `MayinTarlasi` | `modeller/mayin_tarlasi.py` | `SureliOyun`'dan türer. Mayınları yerleştirir, hücre açma ve bayrak koymayı yönetir, skoru hesaplar. |
| `Oyun2048` | `modeller/oyun_2048.py` | `Oyun`'dan türer. 4x4 tahtada kaydırma ve birleştirme yapar, hamle sayısını ve puanı tutar. |
| `Kullanici` | `modeller/kullanici.py` | Kullanıcı adı, şifre ve ad soyadı property ile doğrular, bilgileri günceller. |
| `Skor` | `modeller/skor.py` | Liderlik tablosundaki bir satırı tutar ve yazıya çevirir. |
| `VeriTabani` | `veritabani/veritabani.py` | SQLite bağlantısı. Kullanıcı ve skor ekleme, güncelleme, silme ve listeleme işlemleri. |
| `Uygulama` | `main.py` | Ana pencere. Veri tabanını, giriş yapan kullanıcıyı ve seçili zorluğu tutar, ekranlar arasında geçiş yapar. |
| `GirisEkrani`, `KayitEkrani` | `arayuz/` | Giriş yapma ve yeni hesap açma. |
| `MenuEkrani` | `arayuz/ana_menu.py` | Zorluk seçimi ve oyunlara, liderlik tablosuna, profile geçiş. |
| `ProfilEkrani` | `arayuz/profil_ekrani.py` | Ad soyad ve şifre güncelleme, hesap silme. |
| `LiderlikEkrani` | `arayuz/liderlik_ekrani.py` | Seçilen oyunun en yüksek 10 skorunu gösterir. |
| `SudokuEkrani`, `MayinEkrani`, `Oyun2048Ekrani` | `arayuz/` | Oyunların ekranları. Oyun bitince skoru veri tabanına kaydeder. |
| `HucreButonu`, `SayiButonu` | `arayuz/sudoku_ekrani.py`, `arayuz/mayin_ekrani.py` | Tahtadaki hücre ve sayı butonları, tıklanınca ekrana haber verir. |

## Kurulum ve çalıştırma

1. Projeyi PyCharm ile açın.
2. PyCharm'ın önerdiği "Install requirements" uyarısını kabul edin ya da terminalde `pip install -r kod/requirements.txt` yazın.
3. `kod/main.py` dosyasını çalıştırın.
4. İlk açılışta "Kayıt Ol" ile hesap açıp giriş yapın.

## GitHub

https://github.com/Emirhan-Ozz/S3_G08_Bulmaca-Arenasi

## Yapay Zekâ Kullanım Beyanı

Projede yapay zekâ aracı olarak yalnızca **Claude Opus 5.5** kullanıldı. Kullanımı yönergenin 4. bölümündeki katmanlara göre aşağıda belirttik. 

### 1. Arayüz (GUI) 

| Üye | Dosyalar | Kullanım |
|---|---|---|
| Emirhan Öz | `main.py`, `ana_menu.py`, `sudoku_ekrani.py` | Ekran kodu Claude yardımıyla yazıldı. |
| Derin Mühür | `mayin_ekrani.py` | Ekran kodu Claude yardımıyla yazıldı. |
| Turan Alp Doğan | `giris_ekrani.py`, `kayit_ekrani.py`, `profil_ekrani.py`, `liderlik_ekrani.py`, `oyun_2048_ekrani.py` | Ekran kodu Claude yardımıyla yazıldı. |

Pencere yerleşimi, renkler ve CustomTkinter kullanımı için öneri aldık.

### 2. Python OOP iş mantığı 

| Üye | Dosyalar |
|---|---|
| Emirhan Öz | `oyun.py`, `sureli_oyun.py`, `sudoku.py` |
| Derin Mühür | `skor.py`, `mayin_tarlasi.py` |
| Turan Alp Doğan | `kullanici.py`, `oyun_2048.py` |

Bu dosyalarda sınıf ve metot yapısını ve oyun kurallarını kendimiz planladık, kodunu da kendimiz yazdık. 

### 3. Veri tabanı 

| Üye | Dosyalar | Kullanım |
|---|---|---|
| Derin Mühür | `veritabani.py`, `veritabani.sql` | Tablo tasarımını, SQL sözdizimini ve sorguları kendim yazdım, hata aldığım ve zorlandığım kısımlarda Claude'dan destek aldım.

### 4. Dokümantasyon 

| Üye | İş |
|---|---|
| Emirhan Öz | README, sunum |
| Derin Mühür | README "Veri Tabanı" bölümü, ekran görüntüsü açıklamaları, sunum slaytları |
| Turan Alp Doğan | Sınıf diyagramı, README "Sınıf Yapısı" bölümü, sunum slaytları |

README metinlerini, sınıf diyagramını ve sunum slaytlarını Claude ile hazırladık, içeriklerini kodla karşılaştırıp kontrol ettik.

### 5. Sunuma hazırlık

Sunumdan önce herkes kendi kodu üzerinde çalıştı ve kendi sınıflarını sunumda anlatabilecek durumdadır.
