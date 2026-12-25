# Bulmaca Arenası

**MBP 207 Görsel Programlama · S3 G08**  
Emirhan Öz, Turan Alp Doğan ve Derin Mühür

Dokuz bulmaca, üç zorluk seviyesi ve günlük meydan okumalar tek bir Windows uygulamasında. Farklı hesaplarla aynı bilgisayarda oynayabilir, kendi rekorlarını takip edebilir ve Arena Kupası'nda yarışabilirsin.

![Ana menü](belgeler/ana-menu.png)

## İlk tur

Windows paketindeki **Bulmaca Arenası.exe** dosyasına çift tıkla. Uygulama misafir olarak açılır. Sonuçlarını kaydetmek için sağ üstten **Misafir** düğmesini, ardından **Kayıt ol** seçeneğini kullan. Uygulama her açılışta misafir modunda başlar. Hesaplar ve skorlar bu bilgisayarda, proje klasöründeki SQLite dosyasında kalır.

Ana menüde zorluk seçip bir oyuna gir. **Esc** ile duraklat, tekrar basarak devam et. Başka bir oyuna geçmek için duraklatma ekranından menüye dön. Yarım bıraktığın turlar kaydedilmez. Güneş ve ay simgeleri arasında geçiş yaparak temayı değiştirebilirsin.

| Oyun | Kolay / Orta / Zor | Kontroller |
| --- | --- | --- |
| [Sudoku](belgeler/sudoku.png) | 30 / 40 / 50 boş hücre, 5 / 4 / 3 ipucu | Fare veya yön tuşlarıyla kare seç. Sayı gir, N ile not al, Delete ile sil. |
| [Mayın Tarlası](belgeler/mayin.png) | 8×8 / 10×10 / 12×12, 10 / 15 / 25 mayın | Sol tıkla aç, sağ tıkla bayrak koy. İlk karenin çevresi güvenli. Tek tuşlu farede bayrak modunu aç. |
| [2048](belgeler/2048.png) | 512 / 1024 / 2048 hedefi | Ok tuşları, WASD veya ekrandaki oklarla kaydır. Yeni taş köşesindeki noktayla işaretlenir. |
| [Kelime Avı](belgeler/kelime.png) | 5 / 7 / 9 kelime | İlk ve son harfe tıkla. Orta seviyede çapraz, zorda tersten de ara. Üç ipucun var. |
| [Hafıza](belgeler/hafiza.png) | 6 / 8 / 12 çift | İki kart çevir. Aynı simgeye sahip kartları eşleştir. |
| [Labirent](belgeler/labirent.png) | 7×7 / 10×10 / 14×14 | Ok tuşları, WASD veya fare ile ilerle. Önce anahtarı al, sonra bayrağa ulaş. |
| [Nonogram](belgeler/nonogram.png) | 5×5 / 7×7 / 9×9 | Sol tıkla boya, sağ tıkla boş kareyi işaretle. Sayılar, aralarında en az bir boşluk bulunan dolu kare gruplarının uzunluklarıdır. |
| [Kaydırmaca](belgeler/kaydirmaca.png) | 8 / 15 / 24 taş | Boşluğun yanındaki taşa tıkla. Ok tuşları boşluğu hareket ettirir. Sayıları artan sıraya diz. |
| [Işıklar](belgeler/isiklar.png) | 3×3 / 4×4 / 5×5 | Bir kareye tıklayarak onu ve dört yöndeki komşularını değiştir. Bütün ışıkları söndür. |

Kaydırmaca ve Işıklar oyunlarında **Geri al**, U veya Backspace son hareketi geri çevirir. Bu da bir hamle sayılır.

**Günlük meydan okuma** her gün yerel tarihe göre değişir. Aynı sürümde aynı gün giren oyuncular aynı orta seviye bulmacayla başlar. Mayın Tarlası'nda ilk hamle ortadan otomatik yapılır. Günlük sonuçlar hem o günün özel tablosunda hem genel sıralamada yarışır.

## Arena Kupası

![Örnek kupa tablosu](belgeler/kupa.png)

Ana menüden **Arena Kupası** düğmesine bas. En yüksek puan veya en hızlı zafer sıralamasını seç. Zorluk ve dönem filtreleri dokuz oyuna birlikte uygulanır. Her oyunda en iyi derecen bir kez sayılır. Birinci 10, ikinci 9, üçüncü 8 puan kazanır. Bu değer onunculuğa kadar birer azalır. Onuncu ve sonrakiler 1 puan alır. Sıralamaya girmediğin oyunlar 0 puandır. Toplamda en çok 90 puan kazanabilirsin. Eşit puanlarda önce birincilik sayısı, sonra podyum sayısı karşılaştırılır. Bunlar da eşitse oyuncular aynı sırayı paylaşır.

## Liderlik ve puanlama

![Örnek liderlik tablosu](belgeler/liderlik.png)

- **En yüksek puan** her oyuncunun en yüksek pozitif puanını gösterir. Eşitlikte kayıtlı kısa süre, ardından erken tarih ve düşük kayıt numarası öne geçer. 2048'de hedefe ulaşmadan biten turların da puanı olabilir.
- **En hızlı zafer** süresi ve galibiyeti belli turları karşılaştırır. Eşit sürede yüksek puan kazanır.
- Zorluk, oyun ve dönem filtreleri kişisel rekorlar seçilmeden önce uygulanır. Son yedi gün bugünü kapsar. Arama oyuncuyu bulur ve asıl sıra numarasını korur.
- **Örnek tabloyu gör** yalnızca önizlemedir. Gerçek hesaplara örnek sonuç eklemez.
- **İstatistikler** tüm maçların toplamını, kayıtlı zaferleri, rekorları ve son 50 sonucu gösterir.

Zorluk çarpanı kolayda 1, ortada 2, zorda 3. Süre saniyedir. Mola süreleri hesaba katılmaz.

| Oyun | Puan |
| --- | --- |
| Sudoku | max(100, 1500 − süre − 20 × hata − 50 × ipucu) × çarpan |
| Mayın Tarlası | Zaferde max(100, (1000 − süre) × çarpan), yenilgide 0 |
| 2048 | Birleşen taşlardan elde edilen toplam × çarpan |

Altı yeni bulmacada puan, **max(100, 1500 − süre − ceza) × çarpan** ile hesaplanır.

| Oyun | Ceza |
| --- | --- |
| Kelime Avı | Her ipucu için 50, listede olmayan bir kelime denemesi için 5 |
| Hafıza | Yanlış eşleşme başına 15 |
| Labirent | Daha önce geçtiğin kareye her dönüşte 3 |
| Nonogram | Hatalı boyama veya hatalı çarpı başına 12 |
| Kaydırmaca | Hamle başına 2 |
| Işıklar | Hamle başına 10 |

## Veriler ve eski sürüm

Üç oyunlu sürümün mevcut veritabanı açıldığında altı yeni oyun otomatik olarak eklenir. Önceki skorlar aynı oyuncularda kalır. İlk açılışta programın yanında **bulmaca_arenasi.db** oluşur. Kök klasörde dosya yoksa kod klasöründeki aynı adlı eski dosya da tanınır. Eski sürümden taşıyacaksan ilk çalıştırmadan önce eski veritabanının bir **kopyasını** uygulamanın yanına koy. Mevcut iki dosya otomatik birleştirilmez. Dosyayı paylaşırken hesaplarını, skorları ve kişisel ayarları dışarıda bırak.

Eski veritabanı açıldığında yeni alanlar tek işlemde eklenir ve düz metin parolalar rastgele tuzla scrypt özetine dönüştürülür. Eski kayıtlar galibiyet bilgisi içermediğinden hız sıralamasına katılmaz. Yeni şifre en az 8 karakter ve en az bir rakam içermeli. Ad veya şifre değişikliği ve hesap silme için mevcut şifre gereklidir. Silinen hesabın skorları da silinir.

## Geliştirme

Windows üzerinde Python 3.12, Tk, CustomTkinter ve Pillow ile test edildi. Terminali proje kökünde aç.

~~~powershell
python -m pip install -r kod/requirements.txt
python kod/main.py
python -m unittest discover -s tests -v
~~~

Testler gerçek kullanıcı verisini kullanmaz. Pencere testi grafik oturumu gerektirir. Oyun listesini **kod/modeller/katalog.py** yönetir. Oyun mantığı **kod/modeller**, ortak çizim ve sayfalar **kod/arayuz**, SQLite işlemleri **kod/veritabani** altında. **veritabani.sql** güncel şemayı ve örnek sıralama sorgusunu içerir. Program başlangıçta şemayı kendisi kurar.

Piksel çizimlerini yeniden üretmek ve Windows paketini derlemek için aşağıdaki komutları çalıştır.

~~~powershell
python araclar/manzara.py
python -m pip install pyinstaller
python -m PyInstaller "Bulmaca Arenası.spec"
~~~

## Proje geçmişi ve katkı

[Kaynak depo](https://github.com/Emirhan-Ozz/S3_G08_Bulmaca-Arenasi) · [İlk sürümün görev dağılımı ve beyanı](belgeler/ilk-surum/README.md)

Bu yerel sürüm, kaynak deponun 3fffcf6 sürümünden geliştirilmiştir. **belgeler/ilk-surum** içindeki sunum, ekran görüntüleri, sınıf diyagramı ve beyan ilk teslimi anlatır. Bu sürümde arayüz, piksel çizimleri, liderlik sorguları, oyun modelleri, hesap işlemleri, testler ve belgeler OpenAI Codex yardımıyla değiştirildi. İlk sürümün yapay zekâ kullanım beyanı yalnızca o sürüme aittir.
