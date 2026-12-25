from modeller.bulmacalar import Bulmaca

SOZLUK = [
    "ARMUT",
    "ELMA",
    "BAHÇE",
    "FINDIK",
    "ERİK",
    "ÜZÜM",
    "KİRAZ",
    "YAPRAK",
    "ÇİÇEK",
    "BİBER",
    "LİMON",
    "BULUT",
    "RÜZGÂR",
    "GÜNEŞ",
    "TOPRAK",
    "KAYA",
    "DALGA",
    "DENİZ",
    "YAĞMUR",
    "GEZEGEN",
    "ORMAN",
    "NEHİR",
    "IRMAK",
    "KARTAL",
    "SERÇE",
    "YUNUS",
    "KAPLAN",
    "TAVŞAN",
    "BALIK",
    "TİLKİ",
    "GEYİK",
    "KEDİ",
    "KÖPEK",
    "LEYLEK",
    "KELEBEK",
    "SİNCAP",
    "AYNA",
    "YILDIZ",
    "KUZEY",
    "KUTUP",
    "KUMSAL",
    "ŞEHİR",
    "PAMUK",
    "UÇURTMA",
    "KİTAP",
    "KALEM",
    "DEFTER",
    "MÜZİK",
    "OYUN",
    "YÜZÜK",
    "KÖPRÜ",
    "YOLCU",
    "KULE",
    "KALE",
    "PUSULA",
    "GEMİ",
    "ROKET",
    "UZAY",
    "IŞIK",
    "FENER",
    "TAHTA",
    "İNCİ",
    "ÇINAR",
    "KUMRU",
    "SUCUK",
    "YAYLA",
    "DAİRE",
    "ÇANTA",
    "SAAT",
    "SAKSI",
    "ÇORAP",
    "KAŞIK",
    "MERCAN",
    "KÜREK",
    "BAHAR",
    "SONBAHAR",
    "KIŞLIK",
    "GÖLGE",
    "ARABA",
    "ŞİMŞEK",
    "DÜNYA",
    "BİSİKLET",
]
HARFLER = "ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZ"


WORDS = [
    "DAWN",
    "FERN",
    "FOX",
    "WAVE",
    "BEAR",
    "BLUE",
    "CASTLE",
    "CROWN",
    "DIAMOND",
    "HORSE",
    "SPARK",
    "STAR",
    "OCEAN",
    "SUNSET",
    "GLOW",
    "MOON",
    "COMET",
    "RIVER",
    "PAPER",
    "PENCIL",
    "BRUSH",
    "PAINT",
    "STONE",
    "FIELD",
    "GARDEN",
    "CITY",
    "ROAD",
    "APPLE",
    "PLUM",
    "PEAR",
    "ORANGE",
    "BIRD",
    "FROST",
    "KITE",
    "WIND",
    "RAIN",
    "FOREST",
    "FLOWER",
    "MEADOW",
    "LAKE",
    "SKY",
    "LION",
    "TREE",
    "WOLF",
    "KITTY",
    "TIGER",
    "MOUSE",
    "RABBIT",
    "WHALE",
    "DOLPHIN",
    "TURTLE",
    "SHELL",
    "DREAM",
    "CORAL",
    "ISLAND",
    "CLOUD",
    "SNOW",
    "BREEZE",
    "PLANET",
    "MAPLE",
]


class KelimeAvi(Bulmaca):
    isim = "Kelime Avı"

    def kur(self):
        self.n = (7, 9, 11)[self.seviye]
        adet = (5, 7, 9)[self.seviye]
        yonler = ((0, 1), (1, 0), (1, 1), (1, -1), (0, -1), (-1, 0), (-1, -1), (-1, 1))[
            : (2, 4, 8)[self.seviye]
        ]
        uygun = [s for s in (WORDS if self.ingilizce else SOZLUK) if len(s) <= self.n]
        self.bulunan = {}
        self.bas = None
        self.ipucu = 3
        self.mesaj = ""
        while True:
            self.tahta = [""] * (self.n**2)
            self.yerler = {}
            for kelime in sorted(self.rng.sample(uygun, adet), key=len, reverse=True):
                aday = []
                for ds, dc in yonler:
                    for s in range(self.n):
                        for c in range(self.n):
                            if not (
                                0 <= s + ds * (len(kelime) - 1) < self.n
                                and 0 <= c + dc * (len(kelime) - 1) < self.n
                            ):
                                continue
                            iz = [(s + k * ds) * self.n + c + k * dc for k in range(len(kelime))]
                            if all(self.tahta[x] in ("", h) for x, h in zip(iz, kelime)):
                                aday.append(iz)
                if not aday:
                    break
                iz = self.rng.choice(aday)
                self.yerler[kelime] = iz
                for x, h in zip(iz, kelime):
                    self.tahta[x] = h
            if len(self.yerler) == adet:
                break
        self.tahta = [
            h or self.rng.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ" if self.ingilizce else HARFLER)
            for h in self.tahta
        ]

    def hamle_yap(self, x):
        self.mesaj = ""
        if x == "ipucu":
            if self.ipucu:
                k = next(k for k in self.yerler if k not in self.bulunan)
                self.bas = self.yerler[k][0]
                self.mesaj = k + " burada başlıyor."
                self.ipucu -= 1
                self.ceza += 50
            return
        if self.bas is None:
            self.bas = x
            return
        a = self.bas
        self.bas = None
        if a == x:
            return
        ds = x // self.n - a // self.n
        dc = x % self.n - a % self.n
        n = max(abs(ds), abs(dc))
        if abs(ds) not in (0, n) or abs(dc) not in (0, n):
            self.mesaj = "Düz bir çizgi seç."
            return
        iz = [a + i * ((ds // n) * self.n + dc // n) for i in range(n + 1)]
        s = "".join(self.tahta[i] for i in iz)
        self.hamle += 1
        for kelime in (s, s[::-1]):
            if kelime in self.yerler:
                self.bulunan[kelime] = iz
                self.mesaj = kelime + " bulundu!"
                return
        self.mesaj = "Listede yok. Tekrar dene."
        self.ceza += 5

    def kazandi_mi(self):
        return len(self.bulunan) == len(self.yerler)
