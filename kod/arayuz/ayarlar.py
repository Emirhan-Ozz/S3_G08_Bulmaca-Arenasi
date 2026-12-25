import math
import time
from pathlib import Path
from tkinter import filedialog

from .tuval import MINT


class Ayarlar:
    def ses(self, olay):
        if not self.efekt:
            return
        try:
            import winsound

            ad = {
                "basla": "SystemDefault",
                "zafer": "SystemAsterisk",
                "bitis": "SystemExclamation",
                "test": "SystemDefault",
            }[olay]
            winsound.PlaySound(ad, winsound.SND_ALIAS | winsound.SND_ASYNC)
        except (ImportError, RuntimeError):
            pass

    def muzik_sec(self):
        path = filedialog.askopenfilename(
            parent=self, title="Yerel müzik seç", filetypes=[("Ses", "*.wav *.mp3")]
        )
        if path:
            self.muzik_dur()
            self.parca = path
            self.muzik_baslat()
            self.ciz()

    def muzik_baslat(self):
        if not self.parca:
            return
        self.ses_hata = ""
        path = Path(self.parca)
        if not path.is_file() or path.suffix.lower() not in (".wav", ".mp3"):
            self.ses_hata = "Dosya bulunamadı. Başka bir parça seç."
            return
        try:
            import pygame
        except ImportError:
            self.ses_hata = "Müzik için pygame-ce paketini kur."
            return
        try:
            pygame.mixer.init()
            pygame.mixer.music.load(str(path))
            pygame.mixer.music.set_volume(self.ses_duzeyi / 100)
            pygame.mixer.music.play(-1)
            self.caliyor = True
        except (pygame.error, OSError):
            self.ses_hata = "Bu ses dosyası oynatılamadı. Ses çıkışını ve dosyayı kontrol et."

    def muzik_dur(self):
        if self.caliyor:
            from pygame import mixer

            mixer.music.stop()
            mixer.music.unload()
        self.caliyor = False

    def ses_degistir(self, fark):
        self.ses_duzeyi = max(0, min(100, self.ses_duzeyi + fark))
        if self.caliyor:
            from pygame import mixer

            mixer.music.set_volume(self.ses_duzeyi / 100)
        self.ciz()

    def muzik_tus(self):
        if self.caliyor:
            self.muzik_dur()
        elif self.parca:
            self.muzik_baslat()
        else:
            self.muzik_sec()
        self.ciz()

    def ekran_tus(self):
        self.attributes("-fullscreen", not self.attributes("-fullscreen"))

    def stil_sec(self, i):
        self.acik = i == 5
        self.stil = i % 5
        self.ciz()

    def ayarlar(self):
        self.yazi(60, 129, "Ayarlar", 30, b=2)
        self.buton(920, 108, 220, 43, "Oyunlara dön", lambda: self.git("menu"), icon="back")
        self.kutu(60, 185, 1080, 237, self.panel, 16, self.line)
        self.yazi(88, 223, "Görünüm", 21, b=1)
        self.secenek(
            85,
            257,
            1026,
            52,
            ["Gece", "Neon", "Retro", "Okyanus", "Orman", "Açık"],
            5 if self.acik else self.stil,
            self.stil_sec,
        )
        self.buton(86, 343, 480, 49, "Tam ekranı değiştir   •   F11", self.ekran_tus)
        self.buton(
            586,
            343,
            525,
            49,
            "Animasyonlar   •   " + ("Açık" if self.hareket else "Kapalı"),
            lambda: self.ayarla("hareket", not self.hareket),
        )
        self.kutu(60, 446, 1080, 293, self.panel, 16, self.line)
        self.yazi(88, 484, "Ses ve müzik", 21, b=1)
        self.buton(
            86,
            524,
            480,
            48,
            "Windows efektleri   •   " + ("Açık" if self.efekt else "Kapalı"),
            lambda: self.ayarla("efekt", not self.efekt),
        )
        self.buton(586, 524, 525, 48, "Efekti dene", lambda: self.ses("test"))
        self.yazi(
            86,
            611,
            self.ses_hata
            or (
                Path(self.parca).name
                if self.parca
                else "Arka plan için bilgisayarından bir MP3 veya WAV dosyası seç."
            ),
            17,
            self.muted,
            width=987,
        )
        self.buton(86, 652, 310, 49, "Müzik seç", self.muzik_sec)
        self.buton(412, 652, 294, 49, "Durdur" if self.caliyor else "Çal", self.muzik_tus, MINT)

        self.buton(740, 652, 64, 49, "−", lambda: self.ses_degistir(-10))
        self.yazi(923, 675, f"Müzik   %{self.ses_duzeyi}", 17, b=1, a="center")
        self.buton(1047, 652, 64, 49, "+", lambda: self.ses_degistir(10))

    def canlandir(self):
        self.cv.delete("efekt")
        if self.hareket and self.winfo_ismapped():
            t = time.monotonic()
            if self.sayfa == "menu":
                for i in range(15):
                    x = 511 + (i * 37 + t * 4) % 303
                    y = 118 + ((i * 47 - t * 10) % 99)
                    r = 1.1 + 0.8 * math.sin(3 * t + i)
                    self.cv.create_rectangle(
                        self.x(x - r),
                        self.y(y - r),
                        self.x(x + r),
                        self.y(y + r),
                        fill="#ffeba9",
                        outline="",
                        tags="efekt",
                    )
            if self.sayfa == "oyun" and self.durum == "son" and self.zafer:
                for i in range(28):
                    x = 720 + (i * 137) % 388
                    y = 176 + (i * 31 + t * 64) % 111
                    if 886 < x < 954:
                        continue
                    self.cv.create_rectangle(
                        self.x(x),
                        self.y(y),
                        self.x(x + 4),
                        self.y(y + 8),
                        fill=self.renk[i % len(self.renk)],
                        outline="",
                        tags="efekt",
                    )
            dt = t - self.gecis
            if dt < 0.2 and not self.girdiler:
                self.cv.create_rectangle(
                    self.x(0),
                    self.y(0),
                    self.x(1200),
                    self.y(800),
                    fill=self.bg,
                    stipple="gray50" if dt < 0.06 else "gray12",
                    outline="",
                    tags="efekt",
                )
        self.after(63, self.canlandir)
