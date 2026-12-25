"""Veritabanı isimleri ve görseller için sabit oyun sırası."""

from dataclasses import dataclass

from modeller.bulmacalar import Hafiza, Isiklar, Kaydirmaca, Labirent
from modeller.ikinci import (
    Boru,
    Hanoi,
    Kakuro,
    Kopru,
    RenkKodu,
    SayiHedefi,
    Siralama,
    Tahmin,
)
from modeller.kelime import KelimeAvi
from modeller.mayin_tarlasi import MayinTarlasi
from modeller.nonogram import Nonogram
from modeller.oyun_2048 import Oyun2048
from modeller.satranc import Satranc
from modeller.sekiller import Bloklar, Tangram
from modeller.sudoku import Sudoku
from modeller.ucuncu import (
    Adalar,
    Akari,
    Dedektif,
    Desen,
    Esitsizlik,
    Hitori,
    Islem,
    Kutu,
    Lazer,
    Piramit,
)


@dataclass(frozen=True)
class Kart:
    model: type
    ad: str
    ekran: str
    bilgi: tuple
    renk: str
    hedef: str


KATALOG = (
    Kart(
        Sudoku,
        "Sudoku",
        "sudoku",
        ("30 boş kare", "40 boş kare", "50 boş kare"),
        "#b99aff",
        "40 boş kareyi doldur",
    ),
    Kart(
        MayinTarlasi,
        "Mayın Tarlası",
        "mayin",
        ("10 mayın", "15 mayın", "25 mayın"),
        "#71edca",
        "Güvenli kareleri aç",
    ),
    Kart(
        Oyun2048,
        "2048",
        "taslar",
        ("Hedef 512", "Hedef 1024", "Hedef 2048"),
        "#ffb678",
        "1024 taşına ulaş",
    ),
    Kart(
        KelimeAvi,
        KelimeAvi.isim,
        "kelimeler",
        ("5 kelime", "7 kelime", "9 kelime"),
        "#89caff",
        "7 gizli kelimeyi bul",
    ),
    Kart(
        Hafiza,
        Hafiza.isim,
        "hafiza",
        ("6 çift", "8 çift", "12 çift"),
        "#ff99bd",
        "8 kart çiftini eşleştir",
    ),
    Kart(
        Labirent,
        Labirent.isim,
        "labirent",
        ("7 × 7", "10 × 10", "14 × 14"),
        "#b6e980",
        "Anahtarı bul ve çıkışa ulaş",
    ),
    Kart(
        Nonogram,
        Nonogram.isim,
        "nonogram",
        ("5 × 5", "7 × 7", "9 × 9"),
        "#8be1f1",
        "Sayılarla deseni ortaya çıkar",
    ),
    Kart(
        Kaydirmaca,
        Kaydirmaca.isim,
        "kaydirmaca",
        ("8 taş", "15 taş", "24 taş"),
        "#ff9f8e",
        "15 taşı sıraya diz",
    ),
    Kart(
        Isiklar,
        Isiklar.isim,
        "isiklar",
        ("3 × 3", "4 × 4", "5 × 5"),
        "#ffdb75",
        "Bütün ışıkları söndür",
    ),
    Kart(
        Kakuro,
        Kakuro.isim,
        "kakuro",
        ("2 × 2", "3 × 3", "4 × 4"),
        "#d79fff",
        "Satır ve sütun toplamlarını bul",
    ),
    Kart(
        Tahmin,
        Tahmin.isim,
        "tahmin",
        ("4 harf", "5 harf", "6 harf"),
        "#6ce4aa",
        "Gizli kelimeyi altı denemede bul",
    ),
    Kart(
        Boru, Boru.isim, "boru", ("4 × 4", "5 × 5", "6 × 6"), "#70cafa", "Tüm borulara suyu ulaştır"
    ),
    Kart(
        Tangram,
        Tangram.isim,
        "tangram",
        ("4 parça", "6 parça", "7 parça"),
        "#ffd774",
        "Geometrik parçaları birleştir",
    ),
    Kart(
        RenkKodu,
        RenkKodu.isim,
        "renk_kodu",
        ("3 hane", "4 hane", "5 hane"),
        "#eb9ecb",
        "Gizli renk dizisini bul",
    ),
    Kart(
        Bloklar,
        Bloklar.isim,
        "bloklar",
        ("6 blok", "8 blok", "10 blok"),
        "#ff9689",
        "Kırmızı bloğa yol aç",
    ),
    Kart(
        Kopru,
        Kopru.isim,
        "kopru",
        ("9 ada", "16 ada", "25 ada"),
        "#8adae6",
        "Tüm adaları birbirine bağla",
    ),
    Kart(
        Siralama,
        Siralama.isim,
        "siralama",
        ("4 renk", "6 renk", "8 renk"),
        "#b7a2ff",
        "Renkleri tüplere ayır",
    ),
    Kart(
        Satranc,
        Satranc.isim,
        "satranc",
        ("1 hamle", "2 hamle", "3 hamle"),
        "#c7d1ef",
        "İki hamlede mat et",
    ),
    Kart(Hanoi, Hanoi.isim, "hanoi", ("3 disk", "4 disk", "5 disk"), "#ffa96f", "Kuleyi sağa taşı"),
    Kart(
        SayiHedefi,
        SayiHedefi.isim,
        "sayi_hedefi",
        ("4 sayı", "5 sayı", "6 sayı"),
        "#9ce484",
        "Dört işlemle hedefi bul",
    ),
    Kart(Islem, Islem.isim, "yeni_tahta", ("3 × 3", "4 × 4", "5 × 5"), "#ffcd72", "İşlem Kareleri"),
    Kart(Kutu, Kutu.isim, "yeni_tahta", ("6 × 6", "7 × 7", "8 × 8"), "#72dfcd", "Kutu İtme"),
    Kart(
        Esitsizlik,
        Esitsizlik.isim,
        "yeni_tahta",
        ("3 × 3", "4 × 4", "5 × 5"),
        "#c8acff",
        "Futoshiki",
    ),
    Kart(Hitori, Hitori.isim, "yeni_tahta", ("4 × 4", "5 × 5", "6 × 6"), "#ff9794", "Hitori"),
    Kart(Akari, Akari.isim, "yeni_tahta", ("5 × 5", "6 × 6", "7 × 7"), "#ffe282", "Akari"),
    Kart(Adalar, Adalar.isim, "yeni_tahta", ("5 × 5", "6 × 6", "7 × 7"), "#73c5fc", "Nurikabe"),
    Kart(Lazer, Lazer.isim, "yeni_tahta", ("5 × 5", "6 × 6", "7 × 7"), "#f584b0", "Lazer Aynaları"),
    Kart(
        Piramit, Piramit.isim, "yeni_tahta", ("4 kat", "5 kat", "6 kat"), "#a1e493", "Sayı Piramidi"
    ),
    Kart(Desen, Desen.isim, "yeni_tahta", ("3 × 3", "4 × 4", "5 × 5"), "#b6acff", "Desen Hafızası"),
    Kart(
        Dedektif,
        Dedektif.isim,
        "yeni_tahta",
        ("3 kişi", "4 kişi", "5 kişi"),
        "#ffb385",
        "Mantık Dedektifi",
    ),
)
GRUPLAR = {
    "Tümü": list(range(len(KATALOG))),
    "Sayı": [0, 2, 7, 9, 19, 20, 22, 27],
    "Mantık": [1, 6, 8, 13, 15, 17, 23, 24, 25, 29],
    "Kelime": [3, 10],
    "Görsel": [4, 5, 11, 12, 14, 16, 18, 21, 26, 28],
}
OYUNLAR = tuple(k.ad for k in KATALOG)
