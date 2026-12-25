"""Kullanıcı kapsamlı, taşınabilir Windows kurulum sihirbazı."""

import os
import shutil
import sys
import tempfile
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox

AD = "Bulmaca Arenası.exe"


def kur(kaynak, dizin):
    dizin.mkdir(parents=True, exist_ok=True)
    hedef = dizin / AD
    with tempfile.NamedTemporaryFile(dir=dizin, delete=False) as f:
        tmp = Path(f.name)
    try:
        shutil.copyfile(kaynak, tmp)
        tmp.replace(hedef)
    finally:
        tmp.unlink(missing_ok=True)
    return hedef


def sihirbaz():
    root = tk.Tk()
    root.title("Bulmaca Arenası 3.0 • Kurulum")
    root.geometry("650x400")
    root.configure(bg="#101328")
    root.resizable(False, False)
    folder = Path(__file__).resolve().parent
    src = folder / AD
    root.iconbitmap(str(folder / "arena.ico"))
    default = Path(os.environ["LOCALAPPDATA"]) / "Programs" / "Bulmaca Arenası"
    if len(sys.argv) == 2 and (Path(sys.argv[1]) / AD).is_file():
        default = Path(sys.argv[1])
    yol = tk.StringVar(value=str(default))

    def yaz(x, y, ad, size, c="#f1f3ff"):
        tk.Label(root, text=ad, font=("Segoe UI", size, "bold"), fg=c, bg="#101328").place(x=x, y=y)

    def tus(x, y, w, ad, fn):
        tk.Button(
            root,
            text=ad,
            command=fn,
            bg="#6ef2cb",
            fg="#101328",
            font=("Segoe UI", 11, "bold"),
            borderwidth=0,
            cursor="hand2",
        ).place(x=x, y=y, width=w, height=42)

    def sec():
        d = filedialog.askdirectory(parent=root)
        if d:
            yol.set(d)

    def kapat():
        root.destroy()

    def uygula():
        d = Path(yol.get())
        if not d.is_absolute():
            messagebox.showwarning("Arena", "Geçerli bir klasör seç.", parent=root)
            return
        if (d / AD).exists() and not messagebox.askyesno(
            "Arena", "Mevcut uygulama güncellensin mi? Hesaplar ve kayıtlar korunur.", parent=root
        ):
            return
        try:
            hedef = kur(src, d)
        except OSError:
            messagebox.showerror(
                "Arena", "Oyunu kapatıp tekrar dene veya yazılabilir bir klasör seç.", parent=root
            )
            return
        for w in root.winfo_children():
            w.destroy()
        yaz(40, 47, "Kurulum tamamlandı", 24)
        yaz(40, 123, "Bulmaca Arenası 3.0 oynamaya hazır.", 14, "#78f4d8")
        tus(40, 292, 184, "Klasörü aç", lambda: os.startfile(d))
        tus(240, 292, 175, "Kapat", kapat)
        tus(430, 292, 178, "Oyunu aç", lambda: (os.startfile(hedef), kapat()))

    yaz(38, 35, "BULMACA ARENASI     /     3.0", 12, "#78f4d8")
    yaz(38, 78, "Kurulum klasörünü seç", 23)
    yaz(38, 147, "Oyunu ve yerel kayıtlarını bu klasörde tutabilirsin.", 12)
    tk.Entry(root, textvariable=yol, font=("Segoe UI", 11), relief="flat").place(
        x=40, y=198, width=460, height=42
    )
    tus(510, 198, 100, "Gözat", sec)
    yaz(38, 258, "Güncellemek için oyunun bulunduğu klasörü seç.", 11, "#a9b6d9")
    tus(268, 320, 150, "Vazgeç", kapat)
    tus(437, 320, 173, "Kur", uygula)
    root.mainloop()


if __name__ == "__main__":
    sihirbaz()
