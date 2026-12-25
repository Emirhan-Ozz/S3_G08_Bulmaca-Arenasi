"""Veritabanı isimleri ve görseller için sabit oyun sırası."""

from dataclasses import dataclass

from modeller.bulmacalar import Hafiza, Isiklar, Kaydirmaca, Labirent
from modeller.kelime import KelimeAvi
from modeller.mayin_tarlasi import MayinTarlasi
from modeller.nonogram import Nonogram
from modeller.oyun_2048 import Oyun2048
from modeller.sudoku import Sudoku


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
)
OYUNLAR = tuple(k.ad for k in KATALOG)
