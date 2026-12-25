"""Çevrimdışı, kural tabanlı antrenör."""

from datetime import date
from random import Random

from modeller.katalog import OYUNLAR


def plan(rows, bugun=None):
    gun = (bugun or date.today()).isoformat()
    rng = Random(gun)
    son = {ad: [] for ad in OYUNLAR}
    bitti = set()
    for r in rows:
        if r["ad"] not in son or r["kazandi"] is None:
            continue
        if r["tarih"] and r["tarih"][:10] == gun:
            if r["kazandi"]:
                bitti.add(r["ad"])
        else:
            son[r["ad"]].append(r["kazandi"])

    def oran(i):
        v = son[OYUNLAR[i]][-8:]
        return sum(v) / len(v) if v else 0.5

    liste = list(range(len(OYUNLAR)))
    rng.shuffle(liste)
    ilk = min(liste, key=oran)
    liste.remove(ilk)
    yeni = min(liste, key=lambda i: len(son[OYUNLAR[i]]))
    liste.remove(yeni)
    iyi = max(liste, key=oran)
    return [
        (
            j,
            0 if len(son[OYUNLAR[j]]) < 3 or oran(j) < 0.45 else 2 if oran(j) >= 0.8 else 1,
            OYUNLAR[j] in bitti,
        )
        for j in (ilk, yeni, iyi)
    ]


def adim(i, g, en=False):
    def t(a, b):
        return b if en else a

    def kare(j, n=None):
        r, c = divmod(j, n or g.n)
        return t(f"{r + 1}. satır, {c + 1}. sütun", f"Row {r + 1}, column {c + 1}")

    if i == 0:
        for a, b in g.bos_hucreler:
            if g.tahta[a][b] != g.cozum[a][b]:
                return f"{kare(a * 9 + b, 9)}   →   {g.cozum[a][b]}"
    if i == 1:
        if not any(map(any, g.acik)):
            return t(
                "İlk tıklama güvenli. Ortadan aç.", "Your first click is safe. Start in the centre."
            )
        for a, row in enumerate(g.mayinlar):
            for b, m in enumerate(row):
                if not m and not g.acik[a][b]:
                    return kare(a * g.boyut + b, g.boyut) + t(" güvenli.", " is safe.")
    if i == 2:
        buyuk = max(map(max, g.tahta))
        return t(
            f"{buyuk} taşını bir köşede koru. Eşit taşları yan yana getir.",
            f"Keep {buyuk} in a corner. Line up equal tiles.",
        )
    if i == 3:
        for k, v in g.yerler.items():
            if k not in g.bulunan:
                return f"{k}   {kare(v[0])} → {kare(v[-1])}"
    if i == 4:
        for a, x in enumerate(g.kartlar):
            if a not in g.eslesen:
                b = g.kartlar.index(x, a + 1)
                return f"{kare(a)} + {kare(b)}"
    if i == 5:
        q = [[g.yer]]
        gor = {g.yer}
        for yol in q:
            if yol[-1] == (g.cikis if g.anahtar is None else g.anahtar):
                return kare(yol[1])
            for x in g.yollar[yol[-1]] - gor:
                gor.add(x)
                q.append(yol + [x])
    if i in (6, 9, 11):
        for j, v in enumerate(g.cozum):
            if i == 6 and (g.tahta[j] == 1) == bool(v):
                continue
            if g.tahta[j] != v:
                if i == 11:
                    k = next(k for k in range(4) if {(a + k) % 4 for a in g.tahta[j]} == v)
                    return f"{kare(j)}   ↻ × {k}"
                return f"{kare(j)}   →   {v if i == 9 else '■' if v else '×'}"
    if i == 7:
        # Eşleşen ileri ve geri adımları sadeleştir.
        yol = g.karisim + g.gecmis + [g.bos]
        kalan = []
        for yer in yol:
            if len(kalan) > 1 and yer == kalan[-2]:
                kalan.pop()
            else:
                kalan.append(yer)
        if len(kalan) > 1:
            return kare(kalan[-2]) + t(" taşını kaydır.", " → slide this tile.")
        return kare(g.gecmis[-1] if g.gecmis else g.karisim[-1]) + t(
            " taşını kaydır.", " → slide this tile."
        )
    if i == 8 and g.cozum:
        return kare(min(g.cozum))
    if i in (10, 13):
        k = min(g.hamle, g.n - 1)
        return (
            t("Doğru dizide", "In the solution")
            + f"   #{k + 1}   →   "
            + str(g.hedef[k] if i == 10 else g.hedef[k] + 1)
        )
    if i == 12:
        return (
            t(
                "Önce şu boş yuvanın kenarlarını eşleştir",
                "Match the edges of this empty slot first",
            )
            + f"   #{min(set(range(7)) - set(g.dolu)) + 1}"
        )
    if i == 14:
        yol = g.coz()
        if yol:
            j, k = yol[0]
            return (
                kare(g.tahta[j]) + (" →" if k > 0 else " ←")
                if g.boy[j][0] == 1
                else kare(g.tahta[j]) + (" ↓" if k > 0 else " ↑")
            )
    if i == 15:
        for e, k in g.cozum.items():
            if g.tahta[e] != k:
                return f"{kare(e[0])} ↔ {kare(e[1])}   × {k}"
    if i == 16:
        aday = [
            (j, k)
            for j, a in enumerate(g.tahta)
            if a
            for k, b in enumerate(g.tahta)
            if b and k != j and g.uygun(j, k) and len(set(a)) > 1
        ]
        if aday:
            return (
                t("Üst renkler eşleşiyor", "Matching top colours")
                + f"   {aday[0][0] + 1} → {aday[0][1] + 1}"
            )
    if i == 17:
        from modeller.satranc import beyaz, uygun

        for yeni in beyaz(g.durum):
            if uygun(yeni, g.kalan):
                j = int(yeni[0] == g.durum[0])
                return kare(g.durum[j], 8) + " → " + kare(yeni[j], 8)
    if i == 18:

        def tasi(k, h):
            a = next(j for j, s in enumerate(g.tahta) if k in s)
            if a == h:
                return tasi(k - 1, h)
            if g.tahta[a][-1] == k and g.uygun(a, h):
                return f"{k}   •   {a + 1} → {h + 1}"
            return tasi(k - 1, 3 - a - h)

        return tasi(g.n, 2)
    if i == 19:
        return (
            t(
                "Başlangıçtan itibaren soldan sağa işlemler",
                "From the starting row, work left to right",
            )
            + "   "
            + "  ".join(g.cozum)
        )
    if i == 27:
        # Önce iki alt taşı da belli olan en alttaki yanlış/boş kareyi açıkla.
        for s in reversed(range(g.n - 1)):
            for j in range(s * (s + 1) // 2, (s + 1) * (s + 2) // 2):
                if g.tahta[j] != g.cozum[j]:
                    a, b = g.tahta[j + s + 1 : j + s + 3]
                    k = j - s * (s + 1) // 2 + 1
                    return (
                        t(f"Üstten {s + 1}. sıra, {k}. taş", f"Row {s + 1}, tile {k}")
                        + f"   {a} + {b} = {a + b}"
                    )
    if i == 26:
        iz, _ = g.izle()
        for j, _ in iz:
            if g.tahta[j] != g.cozum[j]:
                return kare(j) + t(
                    " aynasını çevir. Işının buradan sonraki yönü değişir.",
                    " → flip this mirror to redirect the beam.",
                )
    if i >= 20:
        ip = g.ipucu()
        if ip:
            j, v = ip
            if i == 29:
                return ["Ada", "Efe", "Mira", "Can", "Lara"][j] + f"   →   {v}"
            return kare(j) + (
                f"   →   {v}" if i in (20, 22) else t(" karesine tıkla.", " → click here.")
            )
    return t(
        "Son hamleni geri al veya başlangıç düzenine dön.",
        "Undo the last move or return to the starting board.",
    )
