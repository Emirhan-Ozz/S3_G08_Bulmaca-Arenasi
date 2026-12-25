from collections import Counter
from datetime import date, timedelta

from modeller.katalog import OYUNLAR

LIGLER = ("Bronz", "Gümüş", "Altın", "Elmas", "Usta")


def kazanilan(z, zafer, gunluk):
    return (
        (25 * {"Kolay": 1, "Orta": 2, "Zor": 3}.get(z, 1) + (20 if gunluk else 0)) if zafer else 5
    )


def lig_tablosu(db, bas, son):
    db.baglanti.create_function("tur_xp", 3, kazanilan)
    return db.baglanti.execute(
        """
        WITH puanlar AS (
            SELECT k.id, k.kullanici_adi AS ad, sum(tur_xp(s.zorluk,s.kazandi,s.gunluk)) AS xp
            FROM skorlar s JOIN kullanicilar k ON k.id=s.kullanici_id
            WHERE substr(tarih,1,10) BETWEEN ? AND ? GROUP BY k.id
        )
        SELECT ad, xp, rank() OVER (ORDER BY xp DESC) FROM puanlar ORDER BY xp DESC,id
    """,
        (bas.isoformat(), son.isoformat()),
    ).fetchall()


def ilerleme(db, uid):
    rows = db.baglanti.execute(
        "SELECT o.ad,s.* FROM skorlar s JOIN oyunlar o ON o.id=s.oyun_id WHERE s.kullanici_id=? ORDER BY tarih,s.id",
        (uid,),
    ).fetchall()
    xp = sum(kazanilan(r["zorluk"], r["kazandi"], r["gunluk"]) for r in rows)
    level = min(100, xp // 100 + 1)
    zafer = Counter(r["ad"] for r in rows if r["kazandi"])
    adet = Counter(r["ad"] for r in rows if r["kazandi"] is not None)
    gunler = Counter(str(r["tarih"])[:10] for r in rows)
    bugun = date.today()
    d = bugun if bugun.isoformat() in gunler else bugun - timedelta(days=1)
    seri = 0
    while d.isoformat() in gunler:
        seri += 1
        d -= timedelta(days=1)
    rekor = 0
    say = 0
    for key in sorted(gunler):
        try:
            t = date.fromisoformat(key)
        except ValueError:
            continue
        say = say + 1 if (t - timedelta(days=1)).isoformat() in gunler else 1
        rekor = max(say, rekor)
    rozet = [
        (ad, f"{hedef} zafer", zafer[ad], hedef, i)
        for hedef in (1, 10)
        for i, ad in enumerate(OYUNLAR)
    ]
    ek = [
        ("İlk adım", "Tur", len(rows), 1),
        ("Kaşif", "Farklı oyun", len({r["ad"] for r in rows}), 10),
        ("Koleksiyoncu", "Farklı oyun", len({r["ad"] for r in rows}), 20),
        ("Müdavim", "Tur", len(rows), 50),
        ("Usta", "Seviye", level, 81),
        ("Takipçi", "Günlük zafer", sum(bool(r["gunluk"] and r["kazandi"]) for r in rows), 5),
        ("İstikrar", "Günlük seri", rekor, 3),
        ("Hafta yıldızı", "Günlük seri", rekor, 7),
        (
            "Zorlu yol",
            "Zor zafer",
            sum(r["zorluk"] == "Zor" and bool(r["kazandi"]) for r in rows),
            10,
        ),
        (
            "Yıldırım",
            "60 sn altında zafer",
            sum(bool(r["kazandi"]) and r["sure"] is not None and r["sure"] < 60 for r in rows),
            1,
        ),
    ]
    rozet.extend((*r, i + 5) for i, r in enumerate(ek))
    return {
        "xp": xp,
        "level": level,
        "lig": LIGLER[(level - 1) // 20],
        "seri": seri,
        "rozet": rozet,
        "gunler": gunler,
        "zafer": zafer,
        "adet": adet,
        "rows": rows,
    }
