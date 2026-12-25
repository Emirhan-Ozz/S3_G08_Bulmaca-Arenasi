# Bulmaca Arenası 3.0

**MBP 207 Görsel Programlama · S3 G08**  
Emirhan Öz, Turan Alp Doğan ve Derin Mühür

30 bulmaca, üç zorluk seviyesi ve günlük meydan okumalar tek bir Windows uygulamasında. Farklı hesaplarla aynı bilgisayarda oynayabilir, kendi rekorlarını takip edebilir ve Arena Kupası'nda yarışabilirsin.

[Windows kurulumu](https://github.com/Emirhan-Ozz/S3_G08_Bulmaca-Arenasi/releases/latest/download/Bulmaca-Arenasi-Kurulum.exe) · [Taşınabilir ZIP](https://github.com/Emirhan-Ozz/S3_G08_Bulmaca-Arenasi/releases/latest/download/Bulmaca-Arenasi-Tasinabilir.zip) · [Proje sunumu](belgeler/Bulmaca-Arenasi-3.pptx) · [Teknik rehber ve UML](belgeler/mimari.md) · [English UI](belgeler/english.png)

![Oyunlar, kişisel antrenman ve liderlik turu](belgeler/tur.gif)

## İlk tur

Windows kurulum sihirbazında hedef klasörü seç veya taşınabilir paketi yazılabilir bir klasöre çıkar. Mevcut oyunu güncellemek için aynı klasörü seç. Windows paketindeki **Bulmaca Arenası.exe** dosyasına çift tıkla. Uygulama misafir olarak açılır. Sonuçlarını kaydetmek için sağ üstten **Giriş yap** düğmesini, ardından **Kayıt ol** seçeneğini kullan. Uygulama her açılışta misafir modunda başlar. Hesaplar ve skorlar bu bilgisayarda, proje klasöründeki SQLite dosyasında kalır.

Ana menüde zorluk seçip bir oyuna gir. **Esc** ile duraklat, tekrar basarak devam et. Başka bir oyuna geçmek için duraklatma ekranından menüye dön. Normal turlar her 5 saniyede, menüye dönerken ve uygulamayı kapatırken otomatik kaydedilir. Oyunun kartında **Devam et** ile aç. Yeni zorluk veya tahta için Esc tuşuna basıp bir seviye seç ve **Yeniden başlat** düğmesini kullan. Menüdeki üç sayfa arasında oklarla veya fare tekerleğiyle gez. Büyütecin yanına oyun adı yazabilir, kategorilere göre süzebilir ve kartların üzerindeki yıldızlara basarak favori listeni oluşturabilirsin.

**Ayarlar** ekranını dişli simgesiyle aç. Altı temadan birini seç, animasyonları veya Windows ses efektlerini açıp kapat. F11 ile tam ekrana geç. Efektler Windows ses düzenini kullanır. Arka plan müziği için bilgisayarından MP3 veya WAV seç. Parça tekrar eder ve ses düzeyi ayarlanabilir. Dosya yolu hatırlanır, sonraki açılışta çalmak için **Çal** düğmesine bas. Paket müzik dosyası içermez.

![İkinci oyun sayfası](belgeler/oyunlar2.png)

## Koç ve antrenman

![Günlük plan](belgeler/antrenman.png)

**F2** ana menüden antrenman planını açar. Oyun başına bugünden önceki son sekiz sonuca göre bir pratik, bir keşif ve bir güçlü alan önerisi alırsın. Üçten az sonuçta veya %45 altı başarıda kolay, %80 ve üstünde zor, arada orta seviye seçilir. Normal bir turda **F1** yerel oyun koçunu açar. Koç kurallara göre bir örnek hamle veya strateji önerir. Bazı bulmacaların birden fazla çözümü vardır. Yardımı kabul ettiğin tur antrenmana dönüşür ve puan veya XP kazandırmaz.

**Ayarlar → Dil / Language** ekranından Türkçe veya İngilizce arayüzü seç. English users can choose **Settings → Language → English**. Normal kelime oyunlarında dil seçimi kelime havuzunu da değiştirir. Ortak günlük, kodlu ve düello turlarında herkes için Türkçe kelime havuzu kullanılır. Yüksek kontrastı açabilir, hareketi kapatabilir ve Tab, Shift+Tab, Enter ile düğmeleri kullanabilirsin.

## Oyunlar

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
| Kakuro | 2×2 / 3×3 / 4×4 | Satır ve sütunlarda 1–9 arasındaki rakamları tekrarlamadan okların gösterdiği toplamları tuttur. |
| Kelime Tahmini | 4 / 5 / 6 harf | Altı denemede kelimeyi bul. Yeşil doğru konumu, sarı yanlış konumdaki doğru harfi gösterir. |
| Boru Hattı | 4×4 / 5×5 / 6×6 | Sol ve sağ tıkla boruları çevir. Suyu bütün parçalara ulaştır. |
| Tangram | 4 / 6 / 7 eksik parça | Parçayı seç, döndür veya yansıt. Uygun yuvanın numarasına tıkla. |
| Renk Kodu | 3 / 4 / 5 hane | Renk dizisini tahmin et. Tam, doğru yerdeki rengi ve yakın, farklı yerdeki rengi sayar. |
| Blok Kaçışı | 6 / 8 / 10 blok | Bloğu seçip oklarla kaydır. Kırmızı bloğu sağdaki çıkışa getir. |
| Köprüler | 9 / 16 / 25 ada | Komşu adaların arasına tıklayarak sıfır, bir veya iki köprü kur. Sayıları tuttur ve tüm adaları bağla. |
| Renk Sıralama | 4 / 6 / 8 renk | Kaynağa, ardından hedef tüpe tıkla. Üstteki parçayı boş tüpe veya aynı rengin üstüne taşı. |
| Satranç | 1 / 2 / 3 hamlede mat | Beyaz şah veya veziri seçip hedefe tıkla. Siyah otomatik yanıt verir. |
| Hanoi | 3 / 4 / 5 disk | Önce kaynak sonra hedef çubuğu seç. Küçüğün üzerine büyük koymadan kuleyi sağa taşı. |
| Sayı Hedefi | 4 / 5 / 6 sayı | Sayı, işlem ve ikinci sayıyı seç. Pozitif tam sayı sonuçları kullanarak hedefi elde et. |
| [İşlem Kareleri](belgeler/islem.png) | 3×3 / 4×4 / 5×5 | Her satır ve sütunda 1’den tahta boyuna kadar sayıları birer kez kullan. Renkli gruplarda toplam, çarpım veya mutlak fark hedefini tuttur. |
| Kutu İtme | 6×6 / 7×7 / 8×8 | Oklarla yürüyerek kutuları yıldızlara it. Tek itişte bir kutu hareket eder. |
| Futoshiki | 3×3 / 4×4 / 5×5 | Sayıları tekrarlamadan eşitsizlikleri sağla. |
| Hitori | 4×4 / 5×5 / 6×6 | Tekrarları karart. Siyah kareler kenardan birleşemez, açık alan bütün kalır. |
| Akari | 5×5 / 6×6 / 7×7 | Duvar sayılarına uyarak boş alanları aydınlat. İki lamba birbirini görmemeli. |
| [Nurikabe](belgeler/nuri.png) | 5×5 / 6×6 / 7×7 | Denizi tıklayarak boya. Her adada bir sayı olsun. Denizde 2×2 alan bırakma. |
| [Lazer Aynaları](belgeler/lazer.png) | 5×5 / 6×6 / 7×7 | Aynaları tıklayarak ışını sağdaki yıldıza yönelt. |
| Sayı Piramidi | 4 / 5 / 6 kat | Alt iki taşın toplamını boş taşa yaz. |
| Desen Hafızası | 4 / 6 / 8 adım | Sırayı ezberle, gizle ve aynı sırayla tıkla. |
| Mantık Dedektifi | 3 / 4 / 5 kişi | İpuçlarından yarış sırasını çıkar. Her kişi için bir sütun seç. |

![Yeni oyunlar](belgeler/oyunlar3.png)

Kaydırmaca ve Işıklar oyunlarında **Geri al**, U veya Backspace son hareketi geri çevirir. Bu da bir hamle sayılır.

**Günlük meydan okuma** her gün yerel tarihe göre değişir. Aynı sürümde aynı gün giren oyuncular aynı orta seviye bulmacayla başlar. Mayın Tarlası'nda ilk hamle ortadan otomatik yapılır. Günlük sonuçlar hem o günün özel tablosunda hem genel sıralamada yarışır.

## Rekabet

![Yerel düello](belgeler/duello.png)

- **Düello** aynı cihazda iki oyuncuya aynı başlangıç düzenini verir. Her oyuncu kendi turunu tamamlar veya duraklatıp bırakır. Önce zafer, sonra puan ve kısa süre üstünlük sağlar. Sonuçlar profillere yazılmaz.
- **Zamana karşı** modunda 1, 3, 5 veya 10 dakika seç. Süre dolarsa tur sıfır puanla kapanır ve kaydedilmez.
- **Arena Maratonu** ilk dokuz oyunu Sudoku'dan Işıklar'a kadar sırayla açar. Tamamlanan turların puanları toplanır. Atlanan turlar sıfır puandır. Menüye dönmek maratonu bitirir.
- **Bulmaca kodu** aynı sürümde aynı oyun, zorluk ve başlangıç düzenini açar. Kodu kopyala ve arkadaşına gönder. Kodlu turlar antrenmandır. Sonuçları kendiniz karşılaştırırsınız. Uygulama çevrimdışı çalışır.

## Gelişim ve ligler

![Örnek hesapla gelişim ekranı](belgeler/gelisim.png)

Kayıtlı galibiyetler kolayda 25, ortada 50, zorda 75 XP kazandırır. Günlük galibiyet için 20 XP daha alırsın. Diğer kayıtlar 5 XP değerindedir. Her 100 XP bir seviye kazandırır. Bronz, Gümüş, Altın, Elmas ve Usta ligleri sırasıyla 1, 21, 41, 61 ve 81. seviyede başlar. Seviye üst sınırı 100'dür.

**Gelişim** ekranında yedi günlük XP grafiği, 12 haftalık etkinlik takvimi, oyun serisi, kazanma oranı, oyun bazlı rekorlar ve zorluk önerisi bulunur. **Rozetler** sekmesinde 70 hedefi takip et. **Görünüm** sekmesinden açılan avatarları ve çerçeveleri seç. **Ligler** aynı cihazdaki hesapları pazartesiden veya ayın ilk gününden itibaren kazanılan XP'ye göre sıralar. Aynı XP'ye sahip hesaplar aynı sıradadır.

![Avatarlar ve çerçeveler](belgeler/gorunum.png)

## Arena Kupası

![Örnek kupa tablosu](belgeler/kupa.png)

Ana menüden **Arena Kupası** düğmesine bas. En yüksek puan veya en hızlı zafer sıralamasını seç. Zorluk ve dönem filtreleri 30 oyuna birlikte uygulanır. Her oyunda en iyi derecen bir kez sayılır. Birinci 10, ikinci 9, üçüncü 8 puan kazanır. Bu değer onunculuğa kadar birer azalır. Onuncu ve sonrakiler 1 puan alır. Sıralamaya girmediğin oyunlar 0 puandır. Toplamda en çok 300 puan kazanabilirsin. Eşit puanlarda önce birincilik sayısı, sonra podyum sayısı karşılaştırılır. Bunlar da eşitse oyuncular aynı sırayı paylaşır.

## Liderlik ve puanlama

![Örnek liderlik tablosu](belgeler/liderlik.png)

- **En yüksek puan** her oyuncunun en yüksek pozitif puanını gösterir. Eşitlikte kayıtlı kısa süre, ardından erken tarih ve düşük kayıt numarası öne geçer. 2048'de hedefe ulaşmadan biten turların da puanı olabilir.
- **En hızlı zafer** süresi ve galibiyeti belli turları karşılaştırır. Eşit sürede yüksek puan kazanır.
- Zorluk, oyun ve dönem filtreleri kişisel rekorlar seçilmeden önce uygulanır. Son yedi gün bugünü kapsar. Arama oyuncuyu bulur ve asıl sıra numarasını korur.
- **Örnek tabloyu gör** yalnızca önizlemedir. Gerçek hesaplara örnek sonuç eklemez.
- **Gelişim** tüm maçların toplamını, kayıtlı zaferleri, rekorları ve son 50 sonucu gösterir.

Zorluk çarpanı kolayda 1, ortada 2, zorda 3. Süre saniyedir. Mola süreleri hesaba katılmaz.

| Oyun | Puan |
| --- | --- |
| Sudoku | max(100, 1500 − süre − 20 × hata − 50 × ipucu) × çarpan |
| Mayın Tarlası | Zaferde max(100, (1000 − süre) × çarpan), yenilgide 0 |
| 2048 | Birleşen taşlardan elde edilen toplam × çarpan |

Kalan 27 bulmacada zafer puanı, **max(100, 1500 − süre − ceza) × çarpan** ile hesaplanır.

| Oyun | Ceza |
| --- | --- |
| Kelime Avı | Her ipucu için 50, listede olmayan bir kelime denemesi için 5 |
| Hafıza | Yanlış eşleşme başına 15 |
| Labirent | Daha önce geçtiğin kareye her dönüşte 3 |
| Nonogram | Hatalı boyama veya hatalı çarpı başına 12 |
| Kaydırmaca | Hamle başına 2 |
| Işıklar | Hamle başına 10 |
| Kakuro | Hatalı satır veya sütun oluşturan rakam girişi başına 8 |
| Kelime Tahmini / Renk Kodu | Yanlış deneme başına sırasıyla 65 / 40 |
| Boru Hattı / Blok Kaçışı / Köprüler | Hamle başına sırasıyla 3 / 5 / 2 |
| Tangram | Uyumsuz yerleştirme başına 10 |
| Renk Sıralama / Hanoi | Taşıma başına 2, geri alma başına 4 |
| Satranç | Matı kaçıran hamle başına 35 |
| Sayı Hedefi | İşlem başına 5 |

Son on oyunda tahtayı değiştiren hamle başına 3 ceza puanı alınır. Desen Hafızası’nda ayrıca hatalı sıra 20, tekrar gösterme 25 puan götürür.

## Kayıt ve güncelleme

Aynı oyunun her hesap için bir normal tur kaydı ve ortak bir misafir kaydı vardır. Günlük ve rekabet turları kaldığın yerden devam etme özelliğinin dışındadır. Sistem ekranında **Tüm hesapları yedekle** ile profilleri, puanları, yarım turları ve görünüm tercihlerini tek bir .arena dosyasına al. Yedekler hesap verisi içerir. Paylaşma. **Geri yükle** tüm yerel hesapları değiştirir, önce mevcut veritabanının bir kopyasını programın yanına yazar. Yalnızca kendi 3.0 yedeklerini kullan. Ses ve dil gibi cihaz tercihleri ayarlar.json içinde ayrı tutulur.

Güncelleme denetimi varsayılan olarak kapalıdır. Sistem ekranından tek seferlik kontrol et veya her açılışta kontrolü aç. Uygulama GitHub Releases ile sürümü karşılaştırır. Yeni kurulum dosyasını kullanıcı onayıyla indirir, GitHub’ın SHA-256 özetiyle karşılaştırır ve kurulumu başlatmadan önce tekrar sorar.

## Veriler ve eski sürüm

3, 9 veya 20 oyunlu sürümün veritabanı açıldığında eksik oyunlar otomatik olarak eklenir. Önceki skorlar aynı oyuncularda kalır. İlk açılışta programın yanında **bulmaca_arenasi.db** oluşur. Kök klasörde dosya yoksa kod klasöründeki aynı adlı eski dosya da tanınır. Eski sürümden taşıyacaksan ilk çalıştırmadan önce eski veritabanının bir **kopyasını** uygulamanın yanına koy. Mevcut iki dosya otomatik birleştirilmez. Dosyayı paylaşırken hesaplarını, skorları ve kişisel ayarları dışarıda bırak.

Eski veritabanı açıldığında yeni alanlar tek işlemde eklenir ve düz metin parolalar rastgele tuzla scrypt özetine dönüştürülür. Eski kayıtlar galibiyet bilgisi içermediğinden hız sıralamasına katılmaz. Yeni şifre en az 8 karakter ve en az bir rakam içermeli. Ad veya şifre değişikliği ve hesap silme için mevcut şifre gereklidir. Silinen hesabın skorları da silinir.

## Geliştirme

Windows üzerinde Python 3.12, Tk, CustomTkinter, Pillow ve pygame-ce ile test edildi. Terminali proje kökünde aç.

~~~powershell
python -m pip install -r kod/requirements.txt
python kod/main.py
python -m unittest discover -s tests -v
~~~

Testler gerçek kullanıcı verisini kullanmaz. Pencere testi grafik oturumu gerektirir. Oyun listesini **kod/modeller/katalog.py** yönetir. Oyun mantığı **kod/modeller**, ortak çizim ve sayfalar **kod/arayuz**, SQLite işlemleri **kod/veritabani** altında. **veritabani.sql** güncel şemayı ve örnek sıralama sorgusunu içerir. Program başlangıçta şemayı kendisi kurar.

Piksel çizimlerini yeniden üretmek ve Windows paketini derlemek için aşağıdaki komutları çalıştır.

~~~powershell
python araclar/manzara.py
python araclar/simgeler.py
python araclar/dunya.py
python -m pip install pyinstaller
./araclar/derle.ps1
~~~

## Proje geçmişi ve katkı

[Kaynak depo](https://github.com/Emirhan-Ozz/S3_G08_Bulmaca-Arenasi) · [İlk sürümün görev dağılımı ve beyanı](belgeler/ilk-surum/README.md)

Bu yerel sürüm, kaynak deponun 3fffcf6 sürümünden geliştirilmiştir. **belgeler/ilk-surum** içindeki sunum, ekran görüntüleri, sınıf diyagramı ve beyan ilk teslimi anlatır. Bu sürümde arayüz, piksel çizimleri, liderlik sorguları, oyun modelleri, hesap işlemleri, testler ve belgeler OpenAI Codex yardımıyla değiştirildi. İlk sürümün yapay zekâ kullanım beyanı yalnızca o sürüme aittir.
