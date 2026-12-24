"""Miejsce: scena premiery Maca, 1984.

Czerń i biel sceny, jeden reflektor, wykres sprzedaży za sceną. Ujęcie: mac_spadek.
"""
import math

import rekwizyty as R
import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "premiera84"
BLAT = 584


@KL.klocek
def wykres(czesc=0, seed=1501):
    """Wykres sprzedaży (arkusz 420 × 250). 0 — cały, 1 — lewa część, 2 — prawa część ze strzałką (odłamuje się)."""
    parts = [(KL.R(0, 0, 420, 250), (238, 236, 230), dict(edge=2, shade=0.1))]
    for i in range(1, 5):
        parts.append((KL.R(14, i * 48, 406, i * 48 + 3), (200, 198, 194), dict(kind="gladki", cien=0.0, edge=0)))
    for i, h in enumerate((30, 52, 84, 126, 176)):
        parts.append((KL.R(34 + i * 70, 226 - h, 78 + i * 70, 226), (96, 98, 106) if i < 4 else (52, 52, 58), dict(edge=1)))
    parts.append((KL.L([(30, 184), (110, 160), (190, 128), (262, 90), (356, 34)], 9), (206, 44, 40), dict(edge=1)))
    parts.append((KL.P([(340, 20), (392, 12), (374, 60)]), (206, 44, 40), dict(edge=1)))
    im = KL.sklej(420, 250, parts, seed)
    if czesc:
        import numpy as np
        from PIL import Image
        a = np.asarray(im).copy()
        for y in range(a.shape[0]):
            x = 236 + int(16 * math.sin(y * 0.09) + 6 * math.sin(y * 0.31))
            if czesc == 1:
                a[y, x:, 3] = 0
            else:
                a[y, :x, 3] = 0
        im = Image.fromarray(a, "RGBA")
    return im


def s_mac_spadek(st, w, t, T):
    """PO: na „hot” z pudełek strzela para i klienci zabierają je jedno po drugim; na „collapsed” wykres łamie się i zsuwa, klienci
    odchodzą, nowe pudełka zasypują scenę; na „blame” spod stosu wystaje palec."""
    t_h, t_c, t_b = sl("mac_spadek", "hot"), sl("mac_spadek", "collapsed"), sl("mac_spadek", "blame")
    A.kadr(st, t, T, "PS", na=(640, 420), do=(660, 384), typ_do="PP", ruch_="przejazd", od=t_c - 0.1, przez=0.9, seed=61, wstrzas=[(t_c + 0.25, 7.0)])
    W.sciana(st, KL.sciana(W.SC_W, W.SC_H, (52, 50, 56), wzor="listwy", wzor_kolor=(42, 40, 46), cokol=(574, (28, 27, 32)), x0=W.SC_X0, y0=W.SC_Y0, seed=1503))
    W.podloga(st, KL.podloga(2400, 170, "deski", (176, 172, 166), seed=1505))
    zl = A.okno(t, t_c - 0.05, t_c + 0.75)
    W.deko(st, "wykres 1", wykres(1 if zl > 0 else 0), 640, 96, h=250, rot=-4 * A.gladko(zl), napisy=False)
    if zl > 0:
        st.put(KL.spr("wykres 2", wykres(2), crop=False), 640 + 60 * zl, 221 + 420 * zl ** 2, W.P_SC + 0.006, h=250, anchor=(0.5, 0.5), rot=46 * zl, shadow=(3, 6, 7, 0.4))
    st.put(KL.spr("snop premiery", KL.snop(360, 560, (255, 250, 236))), 640, -40, W.P.wzgorza, h=700, anchor=(0.5, 0.0), mode="add", alpha=0.42 * (1 - 0.55 * zl), shadow=None)
    # Mac na cokole
    W.mebel(st, t, "cokół", "pm_cokol", R.cokol(190, 126, (60, 58, 64), (232, 230, 226), seed=1507), 640, 124, rzad="lalki")
    W.na_meblu(st, t, "Mac", R.mac("swieci" if t < t_c else "ciemny"), "cokół", 0.5, 150)
    # pudełka: najpierw biorą je klienci, potem zasypują scenę
    pud = [("mac", (236, 234, 228)), ("mac", (206, 204, 200)), ("mac", (220, 214, 200))]

    def pudlo(nz, x, y, h, p, rot=0.0, i=0, **kw):
        W.rzecz(st, t, nz, R.pudelko("MACINTOSH", 170, 130, pud[i % 3][1], seed=1509 + i % 3), x, y, h, p, rot=rot, **kw)
    kl = [("klient1", 372, -1, 292), ("klient2", 906, 1, 290), ("klient3", 252, -1, 298), ("kawaler1", 1030, 1, 304)]
    for i, (key, xs, s_, h) in enumerate(kl):
        t_p = t_h + 0.1 + 0.28 * i  # chwila, gdy bierze pudełko
        ch = A.chod(t, (-0.3, xs - s_ * 30), (t_p, xs), (t_p + 0.15, xs), (max(t_c, t_p + 0.4) + 0.16 * (i < 2), xs + s_ * 40), (t_c + 1.5, xs + s_ * 620), krok=9, pochyl=4)
        ma = t >= t_p
        l = K.lalka(st, t, key, key, h=h, flip=-s_ if t < t_p + 0.15 else s_, przod=A.siega((xs - s_ * 57, 582), t, t_p - 0.3, t_p, kat0=20) if not ma else (lambda q: (q["x"] + q["flip"] * 54, q["yy"] - 168)),
                    tyl=16 if not ma else (lambda q: (q["x"] + q["flip"] * 36, q["yy"] - 156)), mina="radosc" if t < t_c else "neutral", rzad="lalki", glebia=0.3 * (i > 1), **ch)
        if ma:
            hx, hy = l["przod"]["dlon"]
            pudlo(f"pudło klienta {i}", hx, hy + 22, 66, W.P_LALKI + 0.006, i=i)
    # stos, który znika: po dwa słupki przy cokole
    for i, (key, xs, s_, h) in enumerate(kl):
        if t < t_h + 0.1 + 0.28 * i:
            pudlo(f"stos {i}", 640 + s_ * (170 + 26 * (i > 1)), 706 - 62 * (1 if i < 2 else 0), 66, W.P_PRZOD + 0.001 * (i < 2), i=i, rot=0.8 * math.sin(t * 20 + i))
    if t_h - 0.1 < t < t_c:
        for s_ in (-1, 1):
            W.SW.para(st, t, 640 + s_ * 186, 566, p=W.P_PRZOD + 0.01, n=5, wys=170, szer=60, alpha=0.6, seed=5 + s_, h=44)
    # lawina pudełek
    import random
    r = random.Random(1511)
    for i in range(46):
        rz = i // 12
        x1 = 60 + ((i * 5 + rz * 3) % 12) * 106 + (rz % 2) * 50 + r.uniform(-12, 12)
        y1 = 730 - rz * 58
        t0 = t_c + 0.35 + 0.042 * i
        if t < t0:
            continue
        q = min(1.0, (t - t0) / 0.42)
        x, y, rot = x1, -60 + (y1 + 60) * q * q, r.uniform(-16, 16) * (1 if q >= 1 else 4 * (1 - q) + 1)
        pudlo(f"lawina {i}", x, y + (0 if q < 1 else -5 * math.exp(-(t - t0 - 0.42) * 9)), 70, W.P_PRZOD + 0.012 + 0.0003 * (46 - i) + 0.004 * (3 - rz), rot=rot, i=i)
    # palec spod stosu
    k = A.ruch(A.okno(t, t_b - 0.1, t_b + 0.25), 0, 0.12)
    if k > 0:
        obr = 24 * math.sin((t - t_b) * 3.4)
        st.put(KL.spr("ręka spod pudeł", reka()), 800, 640 + 260 * (1 - k), W.P_PRZOD + 0.0195, h=300, anchor=(0.5, 0.98), rot=obr, shadow=(3, 5, 6, 0.45))
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.0 - 0.1 * zl, extra=(1.0, 1.0, 1.0))


@KL.klocek
def reka(seed=1513):
    """Rękaw białej koszuli i dłoń z wyciągniętym palcem (arkusz 80 × 200)."""
    sk = (238, 196, 158)
    return KL.sklej(80, 200, [(KL.P([(18, 78), (62, 78), (68, 200), (12, 200)]), (240, 238, 232), dict(edge=2, shade=0.2)), (KL.R(14, 70, 66, 88), (250, 248, 244), dict(edge=1)),
                              (KL.R(30, 4, 46, 50), sk, dict(edge=1)), (KL.P([(20, 40), (58, 38), (62, 74), (20, 76)]), sk, dict(edge=1)), (KL.L([(24, 52), (54, 50)], 3), KL.sh(sk, 0.78), dict(kind="gladki", cien=0)), (KL.L([(24, 62), (54, 60)], 3), KL.sh(sk, 0.78), dict(kind="gladki", cien=0))], seed)
