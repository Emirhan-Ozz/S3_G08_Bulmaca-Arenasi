"""Ölçeklenebilir çizim araçları ve klavye/fare odak yönetimi."""

import tkinter as tk
from functools import lru_cache
from pathlib import Path
from tkinter import font

from PIL import Image, ImageDraw, ImageTk

ART = Path(__file__).resolve().parents[1] / "art"
W, H = 1200, 800
DARK = [
    "#0d1020",
    "#171c30",
    "#222941",
    "#303953",
    "#f6f7ff",
    "#abb6d2",
    "#6ef2cb",
    "#b89aff",
    "#ffb16f",
    "#ff8096",
]
LIGHT = [
    "#eef1fa",
    "#ffffff",
    "#e5e9f6",
    "#ced5e8",
    "#161932",
    "#525e78",
    "#00765d",
    "#7147be",
    "#ad4404",
    "#bd2249",
]
MINT, PURPLE, GOLD = "#70f1c7", "#ba9aff", "#ffba79"
INK = "#10162a"


def puan(n):
    return "—" if n is None else f"{n:,}".replace(",", ".")


@lru_cache(256)
def resim(ad, w, h, radius=0, fill=None, outline=None, border=1):
    if ad:
        img = (
            Image.open(ART / (ad + ".png")).convert("RGBA").resize((w, h), Image.Resampling.NEAREST)
        )
    else:
        img = Image.new("RGBA", (w, h), fill)
    if radius:
        mask = Image.new("L", (w * 3, h * 3))
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, w * 3 - 1, h * 3 - 1), 3 * radius, fill=255)
        if outline:
            ic = Image.new("L", mask.size)
            b = 3 * border
            ImageDraw.Draw(ic).rounded_rectangle(
                (b, b, w * 3 - b - 1, h * 3 - b - 1), max(0, 3 * radius - b), fill=255
            )
            img = Image.composite(img, Image.new("RGBA", (w, h), outline), ic.resize((w, h), 1))
        img.putalpha(mask.resize((w, h), 1))
    return ImageTk.PhotoImage(img)


class Tuval:
    def tuval_kur(self):
        self.cv = tk.Canvas(self, highlightthickness=0, bd=0)
        self.cv.pack(fill="both", expand=True)
        self.cv.bind("<Configure>", self.boyut)
        self.cv.bind("<Motion>", self.imlec)
        self.cv.bind("<Leave>", lambda e: self.cv.delete("odak"))
        self.cv.bind("<Button-1>", self.tik)
        self.cv.bind("<Button-3>", lambda e: self.tik(e, True))
        self.bind("<KeyPress>", self.tus)
        self.bind("<Tab>", self.tab)
        self.bind("<Shift-Tab>", self.tab)
        self.bind("<MouseWheel>", self.teker)
        self.alanlar = []
        self.girdiler = {}
        self.odak = -1
        self.bekle = None
        self.font = lru_cache(128)(self._font)
        self.animasyon = None
        self.oran = 1
        self.dx = self.dy = 0

    def boyut(self, e):
        if self.bekle:
            self.after_cancel(self.bekle)
        self.bekle = self.after(55, self.yerlestir)

    def yerlestir(self):
        self.bekle = None
        w, h = self.cv.winfo_width(), self.cv.winfo_height()
        if self.oran != min(w / W, h / H):
            resim.cache_clear()
        self.oran = min(w / W, h / H)
        self.dx, self.dy = (w - W * self.oran) / 2, (h - H * self.oran) / 2
        self.ciz()

    def x(self, n):
        return round(self.dx + n * self.oran)

    def y(self, n):
        return round(self.dy + n * self.oran)

    def px(self, n):
        return max(1, round(n * self.oran))

    def tr(self, s):
        if not self.en or not isinstance(s, str) or not s:
            return s
        if self.user and s in (self.isim, self.user["ad_soyad"]):
            return s
        from .dil import cevir

        return cevir(s)

    def temizle(self):
        if self.animasyon:
            self.after_cancel(self.animasyon)
            self.animasyon = None
        renk = list(LIGHT if self.acik else DARK)
        paletler = [
            ("#0d1020", "#171c30", "#222941", "#303953", "#6ef2cb"),
            ("#130d25", "#211338", "#352153", "#513370", "#ff94ef"),
            ("#221923", "#302330", "#473441", "#65505a", "#ffbf7b"),
            ("#06182b", "#0a253e", "#123857", "#1f5374", "#66e0ff"),
            ("#091d1b", "#112e29", "#1e4139", "#32584e", "#ade37b"),
        ]
        if not self.acik:
            tema = paletler[self.stil]
            renk[:4] = tema[:4]
            renk[6] = tema[4]
        (
            self.bg,
            self.panel,
            self.alt,
            self.line,
            self.fg,
            self.muted,
            self.mint,
            self.purple,
            self.gold,
            self.red,
        ) = renk
        from modeller.katalog import KATALOG

        self.renk = (
            [k.renk for k in KATALOG]
            if not self.acik
            else [
                self.purple,
                self.mint,
                self.gold,
                "#186caa",
                "#ae336f",
                "#417309",
                "#086a7c",
                "#b43f23",
                "#916100",
                *[
                    "#7150aa",
                    "#17714e",
                    "#126fa5",
                    "#956700",
                    "#953873",
                    "#b73a2b",
                    "#0c6179",
                    "#6240b2",
                    "#3c5591",
                    "#a94c1e",
                    "#38631e",
                ],
            ]
        )
        if self.acik:
            self.renk += self.renk[:10]
        if self.kontrast:
            (
                self.bg,
                self.panel,
                self.alt,
                self.line,
                self.fg,
                self.muted,
                self.mint,
                self.gold,
                self.red,
                self.purple,
            ) = (
                "#000000",
                "#0b0b12",
                "#212137",
                "#ffffff",
                "#ffffff",
                "#ffffff",
                "#69ffcc",
                "#ffe876",
                "#ff8099",
                "#e0caff",
            )
            self.renk = [k.renk for k in KATALOG]
        self.cv.configure(bg=self.bg)
        self.cv.delete("all")
        self.alanlar = []
        self.resimler = []
        self.aktif_girdiler = set()
        self.odak = -1

    def bitir_cizim(self):
        for k in set(self.girdiler) - self.aktif_girdiler:
            self.girdiler.pop(k).destroy()
        if (
            self.girdiler
            and self.focus_get() not in self.girdiler.values()
            and self.sayfa in ("giris", "profil", "sil", "kayit")
        ):
            next(iter(self.girdiler.values())).focus_set()
        self.cv.configure(cursor="")

    def gorsel(self, ad, x, y, w, h, r=0, c=None, kenar=None):
        img = resim(
            ad,
            self.x(x + w) - self.x(x),
            self.y(y + h) - self.y(y),
            self.px(r) if r else 0,
            c,
            kenar,
            self.px(1),
        )
        self.resimler.append(img)
        return self.cv.create_image(self.x(x), self.y(y), anchor="nw", image=img)

    def kutu(self, x, y, w, h, c=None, r=12, kenar=None):
        return self.gorsel(None, x, y, w, h, r, c or self.panel, kenar)

    def _font(self, size, bold):
        return font.Font(
            self,
            family="Segoe UI" if bold != 2 else "Segoe UI Black",
            size=-size,
            weight="bold" if bold else "normal",
        )

    def yazi(self, x, y, s, n=16, c=None, b=0, a="w", width=None, **kw):
        f = self.font(self.px(n), b)
        s = self.tr(str(s))
        if width and f.measure(s) > self.px(width):
            while s and f.measure(s + "…") > self.px(width):
                s = s[:-1]
            s += "…"
        return self.cv.create_text(
            self.x(x), self.y(y), text=s, fill=c or self.fg, font=f, anchor=a, **kw
        )

    def cizgi(self, x, y, u, v, c=None, w=1):
        self.cv.create_line(
            self.x(x), self.y(y), self.x(u), self.y(v), fill=c or self.line, width=self.px(w)
        )

    def simge(self, t, x, y, c=None, size=20):
        # Basit çizgi simgeleri, 24 birimlik grid.
        c = c or self.fg

        def p(a, b):
            return self.x(x + (a - 12) * size / 24), self.y(y + (b - 12) * size / 24)

        def l(*ps):
            self.cv.create_line(
                *[k for pair in zip(ps[::2], ps[1::2]) for k in p(*pair)],
                fill=c,
                width=self.px(size / 10),
                capstyle="round",
                joinstyle="round",
            )

        def o(a, b, r, solid=False):
            self.cv.create_oval(
                *p(a - r, b - r),
                *p(a + r, b + r),
                outline=c,
                fill=c if solid else "",
                width=self.px(size / 11),
            )

        if t == "cup":
            l(6, 3, 18, 3, 18, 10, 16, 14, 12, 16, 8, 14, 6, 10, 6, 3)
            l(6, 5, 2, 5, 2, 9, 4, 11, 6, 11)
            l(18, 5, 22, 5, 22, 9, 20, 11, 18, 11)
            l(12, 16, 12, 21)
            l(7, 21, 17, 21)
        elif t == "game":
            l(
                7,
                5,
                17,
                5,
                20,
                7,
                23,
                17,
                21,
                20,
                18,
                19,
                15,
                15,
                9,
                15,
                6,
                19,
                3,
                20,
                1,
                17,
                4,
                7,
                7,
                5,
            )
            l(6, 10, 10, 10)
            l(8, 8, 8, 12)
            o(15, 11, 0.6, True)
            o(18, 9, 0.6, True)
        elif t == "stat":
            for i, h in enumerate((12, 4, 8)):
                l(5 + i * 7, 20, 5 + i * 7, h)
        elif t == "sun":
            o(12, 12, 5)
            for a, b in [
                (0, 1),
                (1, 0),
                (0, -1),
                (-1, 0),
                (0.7, 0.7),
                (-0.7, 0.7),
                (0.7, -0.7),
                (-0.7, -0.7),
            ]:
                l(12 + a * 9, 12 + b * 9, 12 + a * 11, 12 + b * 11)
        elif t == "moon":
            l(10, 2, 6, 4, 3, 8, 3, 15, 6, 19, 11, 21, 16, 20, 21, 15, 16, 15, 11, 12, 9, 7, 10, 2)
        elif t == "clock":
            o(12, 12, 9)
            l(12, 7, 12, 12, 16, 14)
        elif t == "play":
            self.cv.create_polygon(*p(6, 3), *p(21, 12), *p(6, 21), fill=c)
        elif t == "pause":
            l(8, 5, 8, 19)
            l(16, 5, 16, 19)
        elif t == "right":
            l(4, 12, 20, 12, 13, 5)
            l(20, 12, 13, 19)
        elif t == "back":
            l(20, 12, 4, 12, 11, 5)
            l(4, 12, 11, 19)
        elif t == "flag":
            l(5, 22, 5, 4, 10, 3, 16, 5, 21, 4, 21, 14, 16, 15, 10, 13, 5, 14)
        elif t == "down":
            l(6, 9, 12, 15, 18, 9)
        elif t == "search":
            o(10, 10, 7)
            l(15, 15, 21, 21)
        elif t == "calendar":
            l(3, 5, 21, 5, 21, 21, 3, 21, 3, 5)
            l(3, 10, 21, 10)
            l(8, 2, 8, 7)
            l(16, 2, 16, 7)
        elif t == "user":
            o(12, 7, 4)
            l(4, 21, 4, 18, 7, 15, 17, 15, 20, 18, 20, 21)
        elif t == "close":
            l(6, 6, 18, 18)
            l(18, 6, 6, 18)
        elif t == "check":
            l(4, 12, 10, 18, 20, 6)

    def alan(self, x, y, w, h, fn, sag=None, tab=True):
        self.alanlar.append((x, y, w, h, fn, sag, tab))

    def buton(self, x, y, w, h, ad, fn, renk=None, icon=None, n=15, fg=None):
        self.kutu(x, y, w, h, renk or self.alt, 10)
        c = fg or (INK if renk in [MINT, PURPLE, GOLD, "#ffe298"] else self.fg)
        if icon:
            tw = self.font(self.px(n), 1).measure(self.tr(ad)) / self.oran
            self.simge(icon, x + w / 2 - tw / 2 - 5, y + h / 2, c, 17)
        self.yazi(x + w / 2 + (12 if icon else 0), y + h / 2 - 1, ad, n, c, 1, "center", w - 12)
        self.alan(x, y, w, h, fn)

    def secenek(self, x, y, w, h, adlar, aktif, fn):
        self.kutu(x, y, w, h, self.panel, 12, self.line)
        a = (w - 8) / len(adlar)
        for i, ad in enumerate(adlar):
            u = x + 4 + i * a
            if i == aktif:
                self.kutu(u, y + 4, a, h - 8, self.alt, 9)
            self.yazi(
                u + a / 2,
                y + h / 2 - 1,
                ad,
                15,
                self.mint if i == aktif else self.muted,
                1,
                "center",
            )
            self.alan(u, y + 4, a, h - 8, lambda i=i: fn(i))

    def girdi(self, k, x, y, w, h, gizli=False, ilk="", ara=None):
        self.aktif_girdiler.add(k)
        self.kutu(x, y, w, h, self.bg, 10, self.line)
        if k not in self.girdiler:
            e = tk.Entry(self.cv, bd=0, relief="flat", highlightthickness=0)
            e.insert(0, ilk)
            if ara:
                e.bind("<KeyRelease>", lambda ev: ara(e.get()))
            self.girdiler[k] = e
        e = self.girdiler[k]
        e.configure(
            font=self.font(self.px(17), 0),
            bg=self.bg,
            fg=self.fg,
            insertbackground=self.fg,
            show="•" if gizli else "",
        )
        e.place(x=self.x(x + 12), y=self.y(y + 5), width=self.px(w - 24), height=self.px(h - 10))
        e.lift()

    def hedef(self, e):
        for i in reversed(range(len(self.alanlar))):
            x, y, w, h, *_ = self.alanlar[i]
            if self.x(x) <= e.x < self.x(x + w) and self.y(y) <= e.y < self.y(y + h):
                return i
        return -1

    def odakla(self, i):
        self.cv.delete("odak")
        if i != -1:
            x, y, w, h, *_ = self.alanlar[i]
            # Yuvarlatılmış odak halkası
            a, b, u, v = self.x(x + 1), self.y(y + 1), self.x(x + w - 1), self.y(y + h - 1)
            r = min((u - a) // 3, (v - b) // 3, self.px(12))
            self.cv.create_polygon(
                a + r,
                b,
                u - r,
                b,
                u,
                b,
                u,
                b + r,
                u,
                v - r,
                u,
                v,
                u - r,
                v,
                a + r,
                v,
                a,
                v,
                a,
                v - r,
                a,
                b + r,
                a,
                b,
                smooth=True,
                fill="",
                outline=self.mint,
                width=self.px(2),
                tags="odak",
            )

    def imlec(self, e):
        i = self.hedef(e)
        self.cv.configure(cursor="hand2" if i >= 0 else "")
        self.odakla(i)

    def tab(self, e):
        if isinstance(e.widget, tk.Entry):
            return
        if self.girdiler and self.sayfa in ("giris", "profil", "sil", "kayit"):
            next(iter(self.girdiler.values())).focus_set()
            return "break"
        for _ in self.alanlar:
            self.odak = (self.odak + (-1 if e.state & 1 else 1)) % len(self.alanlar)
            if self.alanlar[self.odak][-1]:
                self.odakla(self.odak)
                break
        return "break"

    def tik(self, e, sag=False):
        if self.sayfa == "oyun" and self.durum == "oyna" and self.sure_kontrol():
            return
        i = self.hedef(e)
        if i >= 0:
            fn = self.alanlar[i][5 if sag else 4]
            if fn:
                self.cv.focus_set()
                fn()
