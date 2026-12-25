# Bulmaca Arenası 3.0 teknik rehberi

## Sınıf diyagramı

```mermaid
classDiagram
  class Uygulama {
    git(sayfa)
    ciz()
    saat()
    kapat()
  }
  class Atolye {
    antrenman()
    koc()
    ara_kayit()
    devam_et(i)
  }
  class OyunEkrani {
    basla(i)
    kontrol()
    kaydet()
  }
  Uygulama --|> Tuval
  Uygulama --|> OyunEkrani
  Uygulama --|> Atolye
  Uygulama --|> Rekabet
  Uygulama --|> Gelisim
  Uygulama --|> Guncelle
  Uygulama *-- VeriTabani
  OyunEkrani ..> Kart : model seçer
  Uygulama o-- SureliOyun : etkin tur
  SureliOyun --|> Oyun
  Bulmaca --|> SureliOyun
  Sudoku --|> SureliOyun
  Tahta --|> Bulmaca
  Latin --|> Tahta
  Islem --|> Latin
  Esitsizlik --|> Latin
  Lazer --|> Tahta
  Desen --|> Tahta
  Dedektif --|> Tahta
```

Diyagram 30 oyundan örnek sınıfları gösterir. Katalog sırası kodlar, favoriler, çizimler ve yarım turlar için sabittir. Yeni oyunlar listenin sonuna eklenir. Türkçe veritabanı anahtarları her iki arayüzde ortaktır.

## Kayıt akışı

```mermaid
sequenceDiagram
    actor Oyuncu
    participant UI as Uygulama
    participant O as Oyun modeli
    participant DB as SQLite
    Oyuncu->>UI: Normal turu aç
    alt Yarım tur var
        UI->>DB: Oyuncu ve oyun anahtarıyla oku
        DB-->>UI: JSON durum ve geçen saniye
        UI->>O: Durumu yükle ve sayacı sürdür
    else Yeni tahta
        UI->>O: Katalogdan oyun oluştur
    end
    loop Tur devam ederken
        Oyuncu->>O: Hamle
        O-->>UI: Tahta ve sonuç
        UI->>DB: 5 saniyede bir veya çıkarken kaydet
    end
    UI->>DB: Yarım turu kaldır
    opt Hesap açık ve çözüm yardımı yok
        UI->>DB: Sonucu kaydet
    end
```

## Veri modeli

- `kullanicilar` yerel profil ve parola özetini saklar. `tercihler` bir hesaba en fazla bir görünüm ve favori kaydı bağlar.
- `oyunlar` ile `skorlar` arasında bire çok ilişki vardır. XP, rozet ve ligler skor geçmişinden hesaplanır.
- `oturumlar` tablosunda oyuncu ve oyun birlikte birincil anahtardır. Misafir kimliği −1’dir. Silinen kullanıcının yarım turları da temizlenir.
- JSON kaydı sayı, metin, liste, küme, demet, sözlük ve rastgele sayı üretecinin durumunu taşır. Süre uygulamanın kapalı kaldığı zamanı içermez.
- Geri yükleme ayrı bir salt okunur bağlantıda yedeği denetler. Bilinen tablolara veri aktarımı tek işlemle yapılır. Hata halinde geri alınır.

## Test ve dağıtım

Python 3.12 ortamında `python -m unittest discover -s tests -v` komutunu çalıştır. Grafik testleri masaüstü oturumu gerektirir. Testler gerçek profillerden bağımsız çalışır. Yeni oyun testleri çözüm adımlarını kolay, orta ve zor tahtalarda uygular. Yanıtı tekil olmayan bulmacalarda kural denetimi geçerli alternatifleri kabul eder.

Windows üzerinde `araclar/derle.ps1` önce oyunu, ardından oyun dosyasını taşıyan kurulum sihirbazını üretir. ZIP taşınabilir uygulamayı içerir. Kurulum seçilen klasörde yalnızca oyun EXE’sini yeniler. Kaldırmak için uygulama dosyasını silmeden önce kişisel kayıtları yedekle.

GitHub Actions ana dal ve çekme isteklerinde test ve derleme yapar. Sürüm yayımlamak için uygulamadaki sürüm sabitini güncelle ve sınanmış kayda v3.0.0 biçiminde bir etiket gönder. Yalnızca sürüm işinin içerik yazma izni vardır. Kurulum dosyası ve taşınabilir ZIP GitHub Releases sayfasına eklenir.
