"""Miejsce: przed budynkiem NeXT, 1986.

Kalifornijskie słońce, biały budynek, trawnik, palmy, reporterzy z mikrofonami. Ujęcie: next_odmowa.
"""
import math

import rekwizyty as R
import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "next_zewn"
PLENER = True
FX, FY, FW, FH = 380, 236, 620, 370
OKNA = [(40, 60, 230, 200), (390, 60, 580, 200)]
XD = FX + 310


@KL.klocek
def kurtynka(seed=2301):
    """Mała kurtynka teatralna na drążku (arkusz 170 × 190)."""
    k = (176, 40, 44)
    parts = [(KL.R(0, 0, 170, 12), (206, 166, 88), dict(edge=1)), (KL.E(4, 6, 6, 8), (206, 166, 88)), (KL.E(166, 6, 6, 8), (206, 166, 88)), (KL.R(8, 10, 162, 176), k, dict(edge=2, shade=0.2))]
    for i in range(6):
        parts.append((KL.P([(14 + i * 25, 12), (26 + i * 25, 12), (30 + i * 25, 176), (12 + i * 25, 176)]), KL.sh(k, 1.2 if i % 2 else 0.86), dict(edge=0, cien=0.3)))
    parts.append((KL.R(8, 28, 162, 40), (214, 176, 96), dict(edge=1)))
    for i in range(12):
        parts.append((KL.R(10 + i * 13, 174, 18 + i * 13, 188), (214, 176, 96), dict(edge=1)))
    return KL.sklej(170, 190, parts, seed)


@KL.klocek
def znak(txt, kolor, seed=2303):
    im = KL.sklej(60, 60, [(KL.P([(30, 1), (38, 20), (59, 20), (43, 34), (50, 57), (30, 44), (10, 57), (17, 34), (1, 20), (22, 20)]), kolor, dict(edge=1))] if txt == "*" else [(KL.R(4, 4, 56, 56), (250, 244, 228), dict(edge=1))], seed)
    return im if txt == "*" else KL.warstwa(im, lambda d: KL.napis(d, (30, 31), txt, 42, kolor, waga=900))


@KL.klocek
def kapelusz(k=(126, 98, 70), seed=2305):
    return KL.sklej(90, 46, [(KL.P([(24, 32), (28, 6), (44, 10), (62, 5), (66, 32)]), k, dict(edge=1)), (KL.R(24, 24, 66, 33), KL.sh(k, 0.6)), (KL.E(45, 36, 44, 9), k, dict(edge=1))], seed)


def s_next_odmowa(st, w, t, T):
    """PP: Gates wychodzi z zerwaną nitką w dłoni; na „asked” podtykają mu mikrofony; na „answer” nabiera powietrza; na „show” mała
    kurtynka teatralna spada mu na twarz, zza niej lecą gwiazdki i znaki #!%, a reporterom spadają kapelusze."""
    t_a, t_o, t_s = sl("next_odmowa", "asked"), sl("next_odmowa", "answer"), sl("next_odmowa", "show")
    A.kadr(st, t, T, "PP", na=(640, 384), do=(640, 420), typ_do="PB", ruch_="przejazd", od=t_a, przez=t_o - t_a, seed=95, wstrzas=[(t_s + 0.18, 5.0)])
    W.niebo(st, "dzien", seed=2307)
    st.put(KL.spr("wzgórza", KL.sklej(1400, 160, [(KL.P([(0, 160), (0, 90), (240, 30), (520, 84), (820, 16), (1120, 80), (1400, 40), (1400, 160)]), (196, 176, 104), dict(edge=2))], 2309)), 640, 606, W.P_WIDOK - 0.05, w=2300, anchor=(0.5, 1.0), shadow=None)
    for x, h in ((150, 520), (1130, 560), (1290, 430)):
        st.put(KL.spr("palma", KL.drzewo(560, "palma", seed=2311)), x, 616, W.P_WIDOK + 0.01, h=h, anchor=(0.5, 1.0), rot=1.2 * math.sin(t * 1.2 + x), shadow=None)
    for x0, y0, x1, y1 in OKNA:
        st.put(KL.spr("wnętrze NeXT", KL.wnetrze_za_oknem(200, 150, (214, 224, 230), sufit=False, meble=False, seed=2313)), FX + (x0 + x1) / 2, FY + (y0 + y1) / 2, W.P_ZA_FASADA, w=200, anchor=(0.5, 0.5), shadow=None)
    otw = A.gladko(A.okno(t, -0.3, 0.1)) * (1 - A.gladko(A.okno(t, 1.4, 1.9)))
    st.put(KL.spr("ciemne wejście", KL.sklej(120, 180, [(KL.R(0, 0, 120, 180), (60, 62, 70), dict(kind="gladki"))], 2315)), XD, FY + FH, W.P_ZA_FASADA, w=108, anchor=(0.5, 1.0), shadow=None)
    st.put(KL.spr("budynek NeXT", KL.fasada(FW, FH, (240, 240, 236), wzor="gladka", okna=OKNA, drzwi=[(260, 200, 360, 370)], dach="plaski", dach_kol=(60, 60, 66), opaska=(60, 60, 66), cokol=(346, (90, 92, 100)), seed=2317), rim=2), FX, FY, W.P_SC, w=FW, anchor=(0.0, 0.0), shadow=(3, 6, 8, 0.35))
    st.put(KL.spr("drzwi NeXT", KL.drzwi(150, 256, (60, 60, 66), styl="szyba", seed=2319)), XD - 50, FY + FH, W.P_SC + 0.003, w=100 * max(0.12, 1 - 0.88 * otw), h=170, anchor=(0.0, 1.0), shadow=None)
    W.deko(st, "szyld NeXT", KL.szyld(200, 60, "NeXT", tlo=(44, 44, 50), kolor=(250, 250, 246), seed=2321), XD, FY + 108, h=58)
    st.put(KL.spr("trawnik", KL.sklej(1400, 60, [(KL.R(0, 0, 1400, 60), (110, 160, 82), dict(edge=2))], 2323)), 640, 598, W.P_SC + 0.004, w=2500, anchor=(0.5, 0.0), shadow=None)
    W.podloga(st, KL.podloga(2600, 170, "beton", (222, 208, 180), seed=2325), y=626)
    # Gates
    kur = A.okno(t, t_s - 0.02, t_s + 0.16)
    wd = A.gladko(A.okno(t, t_o - 0.05, t_s))
    ch = A.chod(t, (-0.4, XD - 40), (0.75, 640), krok=7, pochyl=2)
    g = K.lalka(st, t, "gates81", "gates95", flip=1, przod=lambda s: s["punkt"](226, 330), tyl=14 + 20 * wd, lift=9 * wd, h=312 + 8 * wd, mina=[(0, "zlosc"), (t_a + 0.2, "zdziwienie"), (t_o, "zlosc")], oczy="zamkniete" if t_o + 0.1 < t < t_s else None, kiwa=-7 * wd, **ch)
    hx, hy = g["przod"]["dlon"]
    R.nitka_pts(st, [(hx, hy), (hx + 10 + 4 * math.sin(t * 5), hy + 40), (hx - 6, hy + 84), (hx + 16 + 8 * math.sin(t * 4), hy + 126)], W.P_LALKI + 0.01)
    if kur > 0:
        X, Y = g["punkt"](150, 40)
        kk = 1 - (1 - kur) ** 2
        gy = Y - 26 - 330 * (1 - kk)
        for s_ in (-1, 1):
            st.line([(X + s_ * 52, gy), (X + s_ * 52, -80)], W.P_LALKI + 0.013, width=2, color=(206, 170, 104))
        st.put(KL.spr("kurtynka", kurtynka()), X, gy, W.P_LALKI + 0.014, h=136, anchor=(0.5, 0.0), rot=3 * math.exp(-3 * max(0, t - t_s - 0.16)) * math.sin((t - t_s) * 22), shadow=(3, 6, 7, 0.45))
        for i in range(16):
            t0 = t_s + 0.2 + 0.07 * i
            d = t - t0
            if d < 0 or d > 1.1:
                continue
            a = math.radians(-90 + ((i * 53) % 200) - 100)
            v = 250 + (i * 37) % 90
            tx = ("#", "*", "!", "%", "*", "?!")[i % 6]
            st.put(KL.spr(f"znak {tx} {i % 3}", znak(tx, ((206, 44, 40), (226, 160, 40), (60, 90, 150))[i % 3], seed=2327)), X + v * d * math.cos(a), Y + 40 + v * d * math.sin(a) + 190 * d * d, W.P_LALKI + (0.0135 if d < 0.1 else 0.016), h=40, anchor=(0.5, 0.5), rot=200 * d * (1 if i % 2 else -1), shadow=(2, 4, 4, 0.3))
    # reporterzy
    for i, (key, x, f, h) in enumerate((("reporter", 432, 1, 306), ("reporterka", 330, 1, 292), ("klient2", 862, -1, 296), ("czlonek", 966, -1, 304))):
        q = A.gladko(A.okno(t, t_a - 0.25 + 0.06 * i, t_a + 0.15 + 0.06 * i))
        s = K.lalka(st, t, f"rep {key}", key, x + f * 34 * q, h=h, flip=f, rzad="lalki", glebia=0.8 + 0.4 * (i % 2), przod=lambda s, q=q: s["punkt"](214 + 50 * q, 300 - 90 * q), tyl=16, mina=[(0, "neutral"), (t_a, "zdziwienie"), (t_s + 0.25, "strach")], lean=6 * q - 12 * A.okno(t, t_s + 0.2, t_s + 0.45))
        W.w_dloni(st, t, f"mikrofon {i}", R.mikrofon(), s, (0.5, 0.72), 58, rot=24 * f * q)
        hx, hy = s["punkt"](150, 62)
        d = max(0, t - (t_s + 0.28 + 0.05 * i))
        if d == 0:
            st.put(KL.spr(f"kapelusz {i}", kapelusz(seed=2329 + i % 2)), hx, hy + 6, W.P_LALKI + 0.012, h=34, anchor=(0.5, 1.0), rot=4 * f, shadow=(2, 3, 3, 0.4))
        else:
            y = min(700, hy - 170 * d + 560 * d * d)
            st.put(KL.spr(f"kapelusz {i}", kapelusz(seed=2329 + i % 2)), hx - f * 90 * min(d, 0.7), y, W.P_LALKI + 0.012, h=34, anchor=(0.5, 0.6), rot=-f * 300 * min(d, 0.6), shadow=(2, 4, 4, 0.4))
    W.swiatlo(st, w, t, dim=1.03, extra=(1.05, 1.01, 0.93))
