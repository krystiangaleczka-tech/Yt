"""Miejsce: sala sądowa w San Francisco, 1989.

Dąb, marmur, zielone lampy; wysoka ława sędziego pośrodku, dwa stoły stron. Ujęcia: sad_pozew, sad_kat.
"""
import math

import rekwizyty as R
import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "sad89"
MARM, DAB, ZIEL = (206, 200, 186), (150, 104, 62), (70, 120, 92)
DRZWI = (1072, 262, 1228, 598)
XS = 640
LAWA_Y = 520  # blat wysokiej ławy
XL, XP, BLAT = 316, 950, 586


@KL.klocek
def lawa_sedziego(seed=1901):
    """Wysoka ława (arkusz 420 × 240)."""
    parts = [(KL.R(14, 20, 406, 240), DAB, dict(edge=2, shade=0.2)), (KL.R(0, 0, 420, 24), KL.sh(DAB, 1.24), dict(edge=2))]
    for i in range(3):
        parts.append((KL.R(38 + i * 120, 46, 142 + i * 120, 216), KL.sh(DAB, 0.86), dict(edge=2)))
        parts.append((KL.R(50 + i * 120, 58, 130 + i * 120, 204), KL.sh(DAB, 1.08), dict(edge=1)))
    return KL.sklej(420, 240, parts, seed)


@KL.klocek
def liczydlo(ile=0, seed=1903):
    """Liczydło: `ile` koralików z 12 przesuniętych na prawo (arkusz 150 × 110)."""
    parts = [(KL.R(0, 0, 150, 110), KL.sh(DAB, 0.7), dict(edge=2)), (KL.R(10, 10, 140, 100), (60, 48, 42), dict(kind="gladki"))]
    for r in range(3):
        y = 28 + r * 27
        parts.append((KL.R(10, y - 1, 140, y + 2), (206, 200, 186)))
        n = max(0, min(4, ile - 4 * r))
        for i in range(4):
            x = 126 - 15 * i if i < n else 24 + 15 * (i - n)
            parts.append((KL.E(x, y, 7, 11), ((206, 60, 46), (236, 186, 84), (70, 128, 122))[r], dict(edge=1)))
    return KL.sklej(150, 110, parts, seed)


@KL.klocek
def licznik(n, zielony=False, seed=1905):
    im = KL.sklej(200, 100, [(KL.R(0, 0, 200, 100), (84, 60, 44), dict(edge=2)), (KL.R(12, 12, 188, 88), (246, 240, 224), dict(kind="gladki", edge=1)), (KL.R(69, 12, 72, 88), (190, 180, 160)), (KL.R(128, 12, 131, 88), (190, 180, 160))], seed)
    return KL.warstwa(im, lambda d: [KL.napis(d, (41 + 59 * i, 51), c, 62, (176, 44, 40) if not zielony else (40, 110, 70), waga=900) for i, c in enumerate(f"{n:03d}")])


@KL.klocek
def pieczec(seed=1907):
    parts = [(KL.E(90, 90, 88, 88), KL.sh(DAB, 0.8), dict(edge=2)), (KL.E(90, 90, 74, 74), (214, 182, 104), dict(edge=1))]
    parts += [(KL.R(86, 40, 94, 130), KL.sh(DAB, 0.7)), (KL.R(44, 54, 136, 62), KL.sh(DAB, 0.7)), (KL.P([(28, 100), (68, 100), (60, 114), (36, 114)]), KL.sh(DAB, 0.7)), (KL.P([(112, 100), (152, 100), (144, 114), (120, 114)]), KL.sh(DAB, 0.7)),
              (KL.L([(48, 58), (30, 100)], 2), KL.sh(DAB, 0.7)), (KL.L([(48, 58), (66, 100)], 2), KL.sh(DAB, 0.7)), (KL.L([(132, 58), (114, 100)], 2), KL.sh(DAB, 0.7)), (KL.L([(132, 58), (150, 100)], 2), KL.sh(DAB, 0.7)), (KL.R(66, 128, 114, 138), KL.sh(DAB, 0.7))]
    return KL.sklej(180, 180, parts, seed)


def scena(st, w, t, drzwi=0.0):
    W.drzwi(st, DRZWI, KL.drzwi(156, 336, DAB, styl="plyciny", seed=1909), KL.sciana(300, 380, (222, 196, 150), wzor="gladka", boazeria=(260, (170, 128, 88), "gladka"), seed=1911), drzwi)
    W.sciana(st, KL.sciana(W.SC_W, W.SC_H, MARM, wzor="kafle", wzor_kolor=(190, 184, 170), boazeria=(400, DAB, "plyciny"), gzyms=(-20, DAB), cokol=(574, (92, 62, 40)), otwory=[("drzwi", DRZWI)], opaska=(178, 128, 80), x0=W.SC_X0, y0=W.SC_Y0, seed=1913))
    W.deko(st, "pieczęć", pieczec(), XS, 120, h=150, napisy=False)
    for x in (270, 1010):
        W.deko(st, f"pilaster {x}", KL.sklej(70, 460, [(KL.R(8, 20, 62, 440), KL.sh(MARM, 1.12), dict(edge=2, shade=0.14)), (KL.R(0, 0, 70, 26), KL.sh(MARM, 1.2), dict(edge=2)), (KL.R(0, 436, 70, 460), KL.sh(MARM, 1.0), dict(edge=2))], 1915), x, -50, h=460, napisy=False)
    W.podloga(st, KL.podloga(2400, 170, "szachownica", (200, 192, 176), kolor2=(150, 132, 112), seed=1917))
    W.mebel(st, t, "ława sędziego", "sd_lawa", (lawa_sedziego(), {}), XS, 230, rzad="przy_scianie", glebia=0.0, y=LAWA_Y + 226)
    for s_ in (-1, 1):
        W.rzecz(st, t, f"lampa ławy {s_}", KL.lampka(150, ZIEL, seed=1919), XS + s_ * 160, LAWA_Y + 5, 84, W.P.wzgorza + 0.03)
    W.rampa(st)


def sedzia(st, t, **kw):
    """Sędzia siedzi wysoko za ławą: widać go od pasa."""
    return K.lalka(st, t, "sedzia", "sedzia", XS, h=300, y=LAWA_Y + 164, rzad="przy_scianie", glebia=-1.4, **kw)


def stos(st, t, x, n, nz, kosz=0.0):
    """Stos okienek i ikon na stole."""
    for i in range(n):
        rz, k = i // 4, i % 4
        r = ("okno", "teczka", "okno", "kosz", "okno", "dysk", "okno", "kartka")[(i * 3) % 8]
        im = R.okno_ui(120, 90, kafle=(2, 1), kolor=((104, 150, 168), (222, 112, 60), (70, 128, 122))[i % 3], seed=1921 + i % 3) if r == "okno" else R.ikona(r)
        W.rzecz(st, t, f"{nz} {r} {i % 3}", im, x - 63 + 42 * k + (rz % 2) * 12, BLAT + 2 - rz * 30, 38, W.P_PRZOD + 0.003 + 0.0002 * rz, rot=((i * 47) % 17) - 8)


def stoly(st, t):
    for nz, x, sd in (("stół Apple", XL, 1923), ("stół Microsoftu", XP, 1925)):
        W.mebel(st, t, nz, "sd_stol", KL.stol(300, 150, blat=(168, 118, 72), nogi=(110, 74, 46), seed=1923), x, 122, rzad="przod")


def s_sad_pozew(st, w, t, T):
    """PP: sędzia liczy na liczydle; na „counted” okienka przeskakują z lewego stosu na prawy; na „189” licznik staje na 189; na „179”
    młotek przybija 179 i prawie cały stos zsuwa się na stronę Gatesa."""
    t_c, t_1, t_7 = sl("sad_pozew", "counted"), sl("sad_pozew", "189"), sl("sad_pozew", "179")
    if t_7 <= t_1 + 0.3:
        t_7 = min(T - 1.3, t_1 + 3.0)
    A.kadr(st, t, T, "PP", na=(640, 380), do=(700, 384), typ_do="PS", ruch_="dojazd", seed=81, wstrzas=[(t_7 + 0.05, 8.0)], wejscie=(-100, 0, 1.0))
    scena(st, w, t)
    stoly(st, t)
    N = 24
    # ile okienek po prawej: skaczą po jednym od „counted”, przy młotku zjeżdża reszta
    dt = max(0.12, (t_7 - t_c - 0.4) / 11)
    ile = 0 if t < t_c else min(10, int((t - t_c) / dt) + 1)
    zjazd = A.okno(t, t_7 + 0.15, t_7 + 0.75)
    praw = ile if zjazd < 1 else N - 2
    lew = N - ile if zjazd <= 0 else 2
    stos(st, t, XL, lew, "stos lewy")
    stos(st, t, XP, praw, "stos prawy")
    if t_c <= t < t_c + dt * 10:
        u = ((t - t_c) % dt) / dt
        i = ile - 1
        x, y, rot = R.lot(u, 0, 1, (XL + 40, BLAT - 90), (XP - 30, BLAT - 40), 210, 360)
        st.put(KL.spr(f"skacze {i % 3}", R.okno_ui(120, 90, kafle=(2, 1), kolor=((104, 150, 168), (222, 112, 60), (70, 128, 122))[i % 3], seed=1921 + i % 3)), x, y, W.P_PRZOD + 0.01, h=42, anchor=(0.5, 0.5), rot=rot, shadow=(3, 5, 5, 0.35))
    if 0 < zjazd < 1:
        for i in range(12):
            u = min(1, max(0, zjazd * 1.5 - 0.04 * i))
            x, y, rot = R.lot(u, 0, 1, (XL - 60 + 11 * i, BLAT - 30 - 28 * (i % 4)), (XP - 60 + 11 * i, BLAT - 60 - 26 * (i % 4)), 150 + 20 * (i % 3), 300 + 40 * i)
            st.put(KL.spr(f"skacze {i % 3}", R.okno_ui(120, 90, kafle=(2, 1), kolor=((104, 150, 168), (222, 112, 60), (70, 128, 122))[i % 3], seed=1921 + i % 3)), x, y, W.P_PRZOD + 0.01, h=40, anchor=(0.5, 0.5), rot=rot, shadow=(3, 5, 5, 0.35))
    # licznik nad ławą
    if t < t_c:
        n = int(6 * t / max(0.1, t_c))
    elif t < t_1:
        n = int(6 + 183 * A.okno(t, t_c, t_1))
    else:
        n = 189
    przyb = t >= t_7
    W.deko(st, "licznik", licznik(179 if przyb else n, przyb), XS, 296, h=74, p=W.P_SC + 0.02, rot=0 if not przyb else 3 * math.exp(-(t - t_7) * 5) * math.sin((t - t_7) * 40), napisy=False)
    # sędzia: liczydło, młotek
    ud = A.puls(t, t_7 - 0.32, 0.22, 0.02, 0.08)
    li = int(t * 5) % 13 if t < t_1 else 12
    W.rzecz(st, t, "liczydło", liczydlo(li), XS + 66, LAWA_Y + 4, 58, W.P.wzgorza + 0.032)
    if t < t_7 - 0.5:
        s = sedzia(st, t, flip=1, przod=lambda q: (XS + 60 + 26 * math.sin(t * 15) * (t < t_1), LAWA_Y - 26 + 12 * math.sin(t * 7.5)), tyl=22, mina="neutral", kiwa=5 * math.sin(t * 5))
    else:
        s = sedzia(st, t, flip=-1, przod=lambda q: q["punkt"](262, 250 - 200 * ud), tyl=14, mina=[(0, "neutral"), (t_7, "zlosc")], lean=4 * ud)
        W.w_dloni(st, t, "młotek", R.mlotek(), s, (0.2, 0.5), 40, rot=-62 + 60 * ud, napis=False)
    # strony
    K.lalka(st, t, "adwokatka", "adwokatka", 178, flip=1, przod=A.siega(lambda q: q["punkt"](238, 330), t, t_7 + 0.2, t_7 + 0.5, kat0=30), tyl=18, mina=[(0, "radosc"), (t_c + 0.4, "zdziwienie"), (t_7 + 0.2, "strach")], kiwa=4 * math.sin(t * 3))
    K.lalka(st, t, "gates95", "gates95", 1108, flip=-1, przod=20 + 60 * A.gladko(A.okno(t, t_7 + 0.3, t_7 + 0.6)), tyl=16 + 50 * A.gladko(A.okno(t, t_7 + 0.3, t_7 + 0.6)), mina=[(0, "neutral"), (t_7 + 0.2, "zdziwienie"), (t_7 + 0.6, "radosc")], lean=4 * math.sin(t * 2.4))
    W.zawieszka_czas(st, t, "COURT, 1989", t0=0.1, trwanie=2.2, x=330, y=88)
    W.swiatlo(st, w, t, extra=(1.02, 1.0, 0.95))


def s_sad_kat(st, w, t, T):
    """PŚ: Gates zdejmuje maskę włamywacza i oddaje ją sędziemu; na „nothing” maska ląduje na ławie; na „signed” adwokat Apple wyciąga
    podpisany papier i chowa za nim twarz; na „door” kamera pokazuje w głębi uchylone drzwi i pusty fotel z tabliczką S. JOBS."""
    import zarzad85 as Z
    t_n, t_s, t_d = sl("sad_kat", "nothing"), sl("sad_kat", "signed"), sl("sad_kat", "door")
    A.kadr(st, t, T, "PS", na=(560, 420), do=(840, 408), typ_do="PS", ruch_="panorama", od=t_d - 1.3, przez=1.1, seed=83, wejscie=(100, 0, 1.0))
    scena(st, w, t, drzwi=0.5 + 0.35 * A.gladko(A.okno(t, t_d - 0.7, t_d + 0.1)))
    # pusty fotel w głębi, w otwartych drzwiach
    st.put(KL.spr("fotel w głębi", KL.fotel(200, 300, (60, 50, 54), nogi=(60, 44, 34), seed=1621)[0]), 1176, 606, W.P_KOR + 0.004, h=190, anchor=(0.5, 1.0), shadow=(3, 5, 6, 0.4))
    st.put(KL.spr("tabliczka S. JOBS", R.tabliczka("S. JOBS", 130, 44, kolor=(214, 182, 104), seed=1627)), 1176, 470, W.P_KOR + 0.006, h=30, anchor=(0.5, 0.5), shadow=(1, 2, 2, 0.4))
    lit = A.okno(t, t_d - 0.3, t_d + 0.2)
    st.put(W.J.glow(), 1176, 500, W.P_KOR + 0.007, w=300, anchor=(0.5, 0.5), mode="add", alpha=0.55 * lit, shadow=None, tint=(1.0, 0.9, 0.7))
    stoly(st, t)
    stos(st, t, XP, 20, "stos prawy")
    stos(st, t, XL, 2, "stos lewy")
    zd = t_n - 0.75
    ma = t < zd  # maska jeszcze na twarzy
    leci = zd <= t < t_n
    g = K.lalka(st, t, "gates89", "gates89_maska" if ma else "gates95", 470, flip=1, przod=A.siega(lambda q: q["punkt"](214, 150), t, 0.0, 0.32, kat0=30) if ma else (A.siega((XS - 118, LAWA_Y - 14), t, zd, t_n, t_n + 0.2, t_n + 0.6, kat0=70 if t < t_n else 18)), tyl=16,
                mina=[(0, "neutral"), (t_n, "radosc")], kiwa=4 * math.sin(t * 2))
    if leci:
        hx, hy = g["przod"]["dlon"]
        st.put(KL.spr("maska", R.maska_w()), hx + 6, hy, W.P_LALKI + 0.006, h=26, anchor=(0.5, 0.5), rot=-12, shadow=(2, 3, 3, 0.35))
    elif not ma:
        W.rzecz(st, t, "maska na ławie", R.maska_w(), XS - 100, LAWA_Y + 6, 26, W.P.wzgorza + 0.032)
    sedzia(st, t, flip=-1, przod=A.siega((XS - 74, LAWA_Y - 8), t, t_n + 0.1, t_n + 0.5, t_s, t_s + 0.4, kat0=20), tyl=18, mina=[(0, "neutral"), (t_n + 0.1, "zdziwienie"), (t_s, "neutral")], kiwa=5 * A.puls(t, t_n + 0.4, 0.2, 0.3, 0.3))
    # adwokat Apple z papierem
    ad = K.lalka(st, t, "adwokat", "adwokat", 246, flip=1, rzad="lalki", przod=A.siega(lambda q: q["punkt"](216, 176), t, t_s - 0.2, t_s + 0.25, kat0=20), tyl=A.siega(lambda q: q["punkt"](196, 220), t, t_s - 0.1, t_s + 0.3, kat0=14, reka="tyl"),
                 mina=[(0, "zlosc"), (t_n, "zdziwienie"), (t_s, "strach")], lean=-4 * A.okno(t, t_s, t_s + 0.4))
    if t > t_s - 0.15:
        x, y = ad["punkt"](186, 210)
        k = A.gladko(A.okno(t, t_s - 0.15, t_s + 0.25))
        x0, y0 = ad["punkt"](200, 330)
        st.put(KL.spr("umowa", Z.umowa()), x0 + (x - x0) * k, y0 + (y - y0) * k, W.P_LALKI + 0.007, h=96, anchor=(0.5, 0.55), rot=2 * math.sin(t * 5), shadow=(3, 5, 5, 0.35))
    W.swiatlo(st, w, t, dim=1.0 - 0.12 * lit, extra=(1.02, 1.0, 0.95))
