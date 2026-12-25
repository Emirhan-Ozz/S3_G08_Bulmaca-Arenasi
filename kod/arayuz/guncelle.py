"""GitHub sürüm bildirimi ve kullanıcı onaylı Windows güncellemesi."""

import hashlib
import json
import os
import queue
import re
import sys
import tempfile
import threading
from pathlib import Path
from tkinter import messagebox
from urllib.request import Request, urlopen

DEPO = "Emirhan-Ozz/S3_G08_Bulmaca-Arenasi"
API = "https://api.github.com/repos/" + DEPO + "/releases/latest"
SURUM = (3, 0, 0)
DOSYA = "Bulmaca-Arenasi-Kurulum.exe"


def kontrol():
    with urlopen(Request(API, headers={"User-Agent": "Bulmaca-Arenasi"}), timeout=10) as r:
        data = json.loads(r.read(1000000))
    tag = data["tag_name"]
    if not re.fullmatch(r"v[0-9]+\.[0-9]+\.[0-9]+", tag):
        raise ValueError
    if tuple(map(int, tag[1:].split("."))) <= SURUM:
        return None
    url = f"https://github.com/{DEPO}/releases/download/{tag}/{DOSYA}"
    for item in data["assets"]:
        if item["browser_download_url"] == url and re.fullmatch(
            r"sha256:[0-9a-f]{64}", item.get("digest") or ""
        ):
            return tag, url, item["digest"][7:]
    raise ValueError


def indir(veri):
    _, url, ozet = veri
    hedef = Path(tempfile.mkdtemp(prefix="Arena-")) / DOSYA
    with urlopen(url, timeout=25) as cevap:
        payload = cevap.read(90000000)
    if hashlib.sha256(payload).hexdigest() != ozet:
        raise ValueError
    hedef.write_bytes(payload)
    return hedef


class Guncelle:
    def guncelle(self):
        if self.mesgul:
            return
        self.mesgul = True
        self.guncel_bilgi = "Denetleniyor…"
        if self.sayfa == "sistem":
            self.ciz()
        q = queue.Queue()

        def islem(fn):
            try:
                q.put(fn())
            except (OSError, ValueError, KeyError, TypeError):
                q.put(False)

        def bak():
            if q.empty():
                self.after(250, bak)
                return
            sonuc = q.get()
            self.mesgul = False
            self.guncel_bilgi = (
                "Güncelleme denetlenemedi." if sonuc is False else "En yeni sürümü kullanıyorsun."
            )
            if isinstance(sonuc, tuple):
                self.guncel_bilgi = sonuc[0] + " • " + self.tr("Yeni sürüm var.")
                if self.sayfa in ("menu", "sistem", "ayar") and messagebox.askyesno(
                    "Arena",
                    self.guncel_bilgi + " " + self.tr("Kurulum dosyası indirilsin mi?"),
                    parent=self,
                ):
                    self.mesgul = True
                    self.guncel_bilgi = "İndiriliyor…"
                    threading.Thread(
                        target=islem, args=(lambda: indir(sonuc),), daemon=True
                    ).start()
                    self.after(250, bak)
            if isinstance(sonuc, Path):
                self.guncel_bilgi = "İndirme tamamlandı."
                if self.sayfa != "oyun" and messagebox.askyesno(
                    "Arena", self.tr("Uygulama kapanıp kurulum başlasın mı?"), parent=self
                ):
                    try:
                        opts = {}
                        if getattr(sys, "frozen", False):
                            opts["arguments"] = '"' + str(Path(sys.executable).parent) + '"'
                        os.startfile(sonuc, **opts)
                    except OSError:
                        self.guncel_bilgi = "Güncelleme denetlenemedi."
                        if self.sayfa == "sistem":
                            self.ciz()
                        return
                    self.kapat()
                    return
            if self.sayfa == "sistem":
                self.ciz()

        threading.Thread(target=islem, args=(kontrol,), daemon=True).start()
        self.after(250, bak)
