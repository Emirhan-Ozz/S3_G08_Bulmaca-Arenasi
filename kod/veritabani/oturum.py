"""Düz veri olarak saklanan, oyuncuya özel yarım turlar ve SQLite yedekleri."""

import json
import random
import sqlite3
import time
from contextlib import closing
from pathlib import Path

from modeller.katalog import KATALOG


def kodla(v):
    if isinstance(v, random.Random):
        return {"r": kodla(v.getstate())}
    if isinstance(v, tuple):
        return {"t": [kodla(x) for x in v]}
    if isinstance(v, set):
        return {"s": [kodla(x) for x in v]}
    if isinstance(v, dict):
        return {"d": [[kodla(k), kodla(x)] for k, x in v.items()]}
    if isinstance(v, list):
        return [kodla(x) for x in v]
    return v


def coz(v):
    if isinstance(v, list):
        return [coz(x) for x in v]
    if not isinstance(v, dict):
        return v
    if "t" in v:
        return tuple(coz(v["t"]))
    if "s" in v:
        return set(coz(v["s"]))
    if "d" in v:
        return {coz(k): coz(x) for k, x in v["d"]}
    if "r" in v:
        rng = random.Random()
        rng.setstate(coz(v["r"]))
        return rng
    raise ValueError


def sakla(g, ek):
    d = vars(g).copy()
    d.pop("kapatma", None)
    if g.ad == "Hafıza" and len(g.acik) == 2:
        d["acik"] = []
    return json.dumps(kodla([d, g.gecen_sure(), ek]), ensure_ascii=False, separators=(",", ":"))


def yukle(i, uid, s):
    if not 0 <= i < len(KATALOG) or len(s) > 8000000:
        raise ValueError
    d, t, ek = coz(json.loads(s))
    if d["ad"] != KATALOG[i].ad or d["kullanici_id"] != uid or d["bitti"]:
        raise ValueError
    g = KATALOG[i].model(d["_zorluk"], uid, seed=32)
    if not set(d) <= set(vars(g)) | {"yeni", "patlama", "kapatma"}:
        raise ValueError
    vars(g).update(d)
    g.baslat()
    g.baslangic = time.monotonic() - int(t)
    return g, ek


def yedek(db, dosya):
    p = Path(dosya)
    if p.exists():
        raise FileExistsError
    with closing(sqlite3.connect(p)) as hedef:
        db.backup(hedef)


def geri_yukle(db, dosya):
    tablolar = ("kullanicilar", "oyunlar", "skorlar", "tercihler", "oturumlar")
    with closing(sqlite3.connect(Path(dosya).resolve().as_uri() + "?mode=ro", uri=True)) as eski:
        eski.execute("PRAGMA trusted_schema=OFF")
        if eski.execute("PRAGMA quick_check").fetchone()[0] != "ok":
            raise ValueError
        adlar = {r[0] for r in eski.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        if not set(tablolar) <= adlar:
            raise ValueError
        if {r[0] for r in eski.execute("SELECT ad FROM oyunlar")} != {k.ad for k in KATALOG}:
            raise ValueError
        with db:
            db.execute("BEGIN IMMEDIATE")
            for t in reversed(tablolar):
                db.execute(f"DELETE FROM {t}")
            for t in tablolar:
                alanlar = [r[1] for r in db.execute(f"PRAGMA table_info({t})")]
                kolon = ",".join(alanlar)
                yer = ",".join("?" for _ in alanlar)
                db.executemany(
                    f"INSERT INTO {t} ({kolon}) VALUES ({yer})",
                    eski.execute(f"SELECT {kolon} FROM {t}"),
                )
            if db.execute("PRAGMA foreign_key_check").fetchone():
                raise ValueError
            for i, uid, s in db.execute("SELECT oyun,oyuncu,veri FROM oturumlar"):
                yukle(i, uid, s)
