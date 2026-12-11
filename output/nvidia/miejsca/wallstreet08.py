"""Miejsce: parkiet maklerski w krachu, jesień 2008 (PLAN_MIEJSC: wallstreet08).

Paleta: granat garniturów i ścian, czerwień spadków, czerń tablic. Granatowe panele, nad parkietem wielka tablica
NASDAQ · NVDA z wykresem kursu i pasek biegnących notowań; z tyłu biurka maklerów z monitorami, z prawej na przodzie
biurko z drukarką, z której wychodzi wydruk FORM 10-Q · NVIDIA CORP. Makler w żółtej marynarce i trzech analityków.
Ujęcia: bump_sec (detal wydruku: stempel −$196 MILLION), krach_80 (scena poważna: −80% na tablicy).
"""
import math

import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "wallstreet08"
GRANAT, CZERWIEN, BURSZTYN = (40, 50, 76), (226, 56, 48), (250, 186, 70)
TAB = (220, 96, 760, 230)  # tablica: x0, y0, szerokość, wysokość (arkusz = kadr)
WYKRES = (80, 34, 728, 204)  # pole wykresu na arkuszu tablicy
KURS = (36, 31, 34, 25, 22, 20, 21, 25, 19, 11, 11, 11, 9, 6)  # NVDA, zamknięcia miesięczne X 2007 – XI 2008 (ok.)
ZWYKLE = 6  # do tego punktu (IV 2008) wykres przed krachem; na „lost” spada do XI 2008
DRUK_X, DRUK_H = 1190, 130  # biurko z drukarką (przód), blat y 578
SZCZELINA_Y = 578 - 120  # szczelina drukarki (drukarka h 120)
KARTKA = (200, 262)
X_MAK, X_AN1, X_AN2, X_AN3 = 210, 430, 820, 1010


def _sciana():
    return KL.sciana(W.SC_W, W.SC_H, GRANAT, wzor="panele", wzor_kolor=KL.sh(GRANAT, 0.88), gzyms=(-6, KL.sh(GRANAT, 0.7)),
                     boazeria=(470, KL.sh(GRANAT, 0.75), "listwy"), cokol=(566, (30, 32, 40)), x0=W.SC_X0, y0=W.SC_Y0, seed=1801)


@KL.klocek
def tablica_nvda(czerwona=False, seed=1803):
    """Tablica NASDAQ · NVDA (arkusz 760 × 230): ramka, siatka, osie z cenami i miesiącami; czerwona — po krachu."""
    w, h = TAB[2], TAB[3]
    tlo = (58, 14, 16) if czerwona else (16, 20, 30)
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (30, 32, 40), dict(edge=3)), (KL.R(10, 10, w - 10, h - 10), tlo, dict(kind="gladki", contrast=0.3))], seed)
    x0, y0, x1, y1 = WYKRES
    kol = (250, 120, 110) if czerwona else BURSZTYN

    def rys(d):
        for i in range(5):
            y = y1 - (y1 - y0) * i / 4
            d.line([(x0, y), (x1, y)], fill=(90, 90, 110, 120), width=1)
            KL.napis(d, (x0 - 30, y), f"${10 * i}", 14, kol, waga=800)
        for i, txt in ((0, "OCT '07"), (6, "APR '08"), (13, "NOV '08")):
            KL.napis(d, (x0 + (x1 - x0) * i / 13, h - 14), txt, 12, kol, waga=800)
        KL.napis(d, (x0 + 120, 22), "NASDAQ · NVDA", 18, kol, waga=900)
    return KL.warstwa(im, rys)


def punkt_kursu(i):
    x0, y0, x1, y1 = WYKRES
    return TAB[0] + x0 + (x1 - x0) * i / (len(KURS) - 1), TAB[1] + y1 - (y1 - y0) * KURS[i] / 40.0


@KL.klocek
def pasek(czerwony=False, seed=1805):
    """Pasek biegnących notowań (arkusz 1400 × 28)."""
    w, h = 1400, 28
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (12, 12, 16), dict(kind="gladki"))], seed)
    wpisy = ("NVDA -12.4%", "AAPL -6.1%", "GOOG -5.3%", "INTC -4.8%", "AMD -9.7%", "MSFT -3.9%", "CSCO -4.4%")

    def rys(d):
        for i, txt in enumerate(wpisy * 2):
            KL.napis(d, (80 + i * 100, h / 2), txt, 14, CZERWIEN if (czerwony or i % 3 == 0) else (120, 220, 130), waga=800)
    return KL.warstwa(im, rys)


@KL.klocek
def ekran_wykres(czerwony=False, seed=1807):
    """Ekran monitora maklera (arkusz 140 × 90): wykres w dół."""
    w, h = 140, 90
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (14, 16, 24), dict(kind="gladki"))], seed)

    def rys(d):
        pts = [(8, 20), (30, 26), (50, 22), (70, 40), (90, 36), (110, 62), (132, 76)]
        d.line(pts, fill=(CZERWIEN if czerwony else (110, 220, 120)) + (255,), width=4)
    return KL.warstwa(im, rys)


@KL.klocek
def drukarka(seed=1809):
    """Drukarka laserowa od frontu (arkusz 260 × 120): szczelina na górze, panel z diodą."""
    w, h = 260, 120
    parts = [(KL.R(0, 10, w, h), (214, 214, 210), dict(edge=2, shade=0.15)), (KL.R(20, 0, w - 20, 14), (60, 62, 70), dict(edge=1)),
             (KL.R(20, 60, w - 20, 80), (190, 190, 186), dict(edge=1)), (KL.R(200, 26, 240, 44), (50, 54, 60), dict(edge=1)),
             (KL.E(214, 35, 4, 4), (120, 230, 120))]
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def kartka_10q(linie=9, seed=1811):
    """Wydruk FORM 10-Q (arkusz 200 × 262): nagłówek, NVIDIA CORP., linie tekstu; linijka LAPTOP REPAIRS z $ ???."""
    w, h = KARTKA
    parts = [(KL.R(0, 0, w, h), (248, 246, 238), dict(kind="gladki", edge=2))]
    for i in range(min(linie, 9)):
        y = 92 + i * 14
        if i == 6:
            continue
        parts.append((KL.R(16, y, 16 + (150 - 23 * (i % 4)), y + 5), (150, 152, 160)))
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        KL.napis(d, (w / 2, 22), "FORM 10-Q", 22, (30, 30, 36), waga=900)
        KL.napis(d, (w / 2, 46), "NVIDIA CORP.", 16, (30, 30, 36), waga=800)
        KL.napis(d, (w / 2, 66), "Q2 FISCAL 2009", 11, (90, 92, 100), waga=700)
        d.line([(16, 78), (w - 16, 78)], fill=(60, 60, 66, 255), width=2)
        if linie >= 7:
            KL.napis(d, (64, 92 + 6 * 14 + 3), "LAPTOP REPAIRS", 12, (30, 30, 36), waga=900)
            KL.napis(d, (164, 92 + 6 * 14 + 3), "$ ???", 12, (30, 30, 36), waga=900)
    return KL.warstwa(im, rys)


LINIA_LR = (16, 112, 92 + 6 * 14 + 15)  # podkreślenie LAPTOP REPAIRS na arkuszu kartki: u od, u do, v
STEMPEL_UV = (100, 216)  # środek odcisku stempla na arkuszu kartki


@KL.klocek
def odcisk(seed=1813):
    """Czerwony odcisk stempla −$196 MILLION (arkusz 220 × 64) z ramką."""
    w, h = 220, 64
    from PIL import Image, ImageDraw
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([3, 3, w - 3, h - 3], outline=CZERWIEN + (235,), width=5)
    KL.napis(d, (w / 2, h / 2), "−$196 MILLION", 22, CZERWIEN, waga=900)
    return im


@KL.klocek
def raport(seed=1837):
    """Raport analityka (arkusz 80 × 104): linie tekstu i mały wykres w dół."""
    w, h = 80, 104
    parts = [(KL.R(0, 0, w, h), (246, 244, 236), dict(kind="gladki", edge=2))]
    for i in range(5):
        parts.append((KL.R(8, 10 + i * 9, 8 + 60 - 9 * (i % 3), 14 + i * 9), (150, 152, 160)))
    im = KL.sklej(w, h, parts, seed)
    return KL.warstwa(im, lambda d: d.line([(10, 62), (30, 70), (46, 66), (70, 94)], fill=CZERWIEN + (255,), width=4))


@KL.klocek
def marker(seed=1815):
    """Czerwony marker (arkusz 26 × 110), końcówka na dole."""
    return KL.sklej(26, 110, [(KL.R(3, 0, 23, 40), CZERWIEN, dict(edge=1)), (KL.R(3, 40, 23, 92), (236, 236, 230), dict(edge=1)),
                              (KL.P([(6, 92), (20, 92), (15, 110), (11, 110)]), CZERWIEN)], seed)


@KL.klocek
def okulary(seed=1817):
    return KL.sklej(46, 16, [(KL.E(11, 8, 10, 7), (40, 40, 44), dict(edge=1)), (KL.E(11, 8, 7, 5), (200, 220, 230)),
                             (KL.E(35, 8, 10, 7), (40, 40, 44), dict(edge=1)), (KL.E(35, 8, 7, 5), (200, 220, 230)),
                             (KL.R(20, 6, 26, 9), (40, 40, 44))], seed)


def _na(st, t, nazwa, img, mebel, fu, h, sprawdz):
    """Rzecz na meblu; sprawdz=False — ujęcie nie pokazuje blatu (detal), rzecz stoi tam samo, bez kontroli „stoi na”."""
    if sprawdz:
        return W.na_meblu(st, t, nazwa, img, mebel, fu, h)
    u = K.uk(st, t)
    x, y = u.powierzchnia(mebel, "blat", fu)
    a = W.ark(nazwa, img)
    return u.rzecz(nazwa, a, x, y, u.obiekty[mebel]["p"] + 0.002, (a.srodek, a.dol), h)


def scena(st, w, t, czerw=0.0, kurs_do=ZWYKLE, lit80=0.0, kartka=None, ekrany_czerw=False, sprawdz=True):
    """Parkiet: tablica (czerw 0..1 — czerwienieje), wykres do punktu kurs_do (ułamek dozwolony), −80% (lit80),
    pasek notowań, biurka z monitorami, biurko z drukarką. kartka — None (bez wydruku) albo dict stanu wydruku."""
    W.sciana(st, _sciana())
    W.podloga(st, KL.podloga(2400, 170, "wykladzina", (70, 60, 70), (60, 52, 62), seed=1819))
    p_t = W.P_DEKO
    x0, y0, tw, th = TAB
    st.put(KL.spr("tablica NVDA", tablica_nvda(False)), x0, y0, p_t, w=tw, anchor=(0.0, 0.0), shadow=(3, 6, 8, 0.4))
    if czerw > 0:
        st.put(KL.spr("tablica NVDA czerwona", tablica_nvda(True)), x0, y0, p_t + 0.0005, w=tw, anchor=(0.0, 0.0), alpha=czerw, shadow=None)
    # wykres
    n = int(kurs_do)
    pts = [punkt_kursu(i) for i in range(n + 1)]
    fr = kurs_do - n
    if fr > 0 and n + 1 < len(KURS):
        a, b = punkt_kursu(n), punkt_kursu(n + 1)
        pts.append((a[0] + (b[0] - a[0]) * fr, a[1] + (b[1] - a[1]) * fr))
    kol = tuple(int(c1 + (c2 - c1) * czerw) for c1, c2 in zip((110, 230, 130), CZERWIEN))
    st.line(pts, p_t + 0.002, width=5, color=kol)
    if pts:
        st.put(W.J.glow(), pts[-1][0], pts[-1][1], p_t + 0.003, w=40, anchor=(0.5, 0.5), mode="add", alpha=0.6, shadow=None,
               tint=(1.0, 0.4, 0.3) if czerw > 0.5 else (0.5, 1.0, 0.5))
    if lit80 > 0:
        W.SW.tabliczka_akcent(st, "−80%", punkt_kursu(len(KURS) - 1)[0] - 70, TAB[1] + 70, styl="czerwony", h=58 * lit80 + 0.01,
                           p=p_t + 0.004)
    # pasek notowań
    off = (t * 90) % 700
    for k in (0, 1):
        st.put(KL.spr("pasek", pasek(czerw > 0.5)), x0 - off + k * 1400, y0 + th + 6, p_t, w=1400, anchor=(0.0, 0.0), shadow=None)
    # biurka maklerów z monitorami (przy ścianie)
    for j, xb in enumerate((330, 960)):
        W.mebel(st, t, f"biurko maklera {j}", f"ws_biurko_{j}", KL.biurko(320, 150, drewno=(70, 74, 86), styl="metal", seed=1821 + j), xb, 120,
                rzad="przy_scianie")
        for m, fu in enumerate((0.25, 0.75)):
            g = _na(st, t, f"monitor {j}{m}", KL.monitor(170, 150, obudowa=(40, 42, 48), styl="lcd", seed=1825 + 2 * j + m),
                    f"biurko maklera {j}", fu, 92, sprawdz)
            ex0, ey0, ex1, ey1 = KL.ekran_monitora(170, 150, "lcd")
            ex, ey = g((ex0 + ex1) / 2, (ey0 + ey1) / 2)
            st.put(KL.spr("ekran wykres", ekran_wykres(czerw > 0.5 or ekrany_czerw or (j + m) % 2 == 0)), ex, ey,
                   K.uk(st, t).obiekty[f"monitor {j}{m}"]["p"] + 0.001, w=(ex1 - ex0) * g.k, anchor=(0.5, 0.5), shadow=None)
    # biurko z drukarką (przód, z prawej)
    W.mebel(st, t, "biurko z drukarką", "ws_druk", KL.biurko(300, 150, drewno=(60, 64, 76), styl="metal", seed=1831), DRUK_X, DRUK_H,
            rzad="przod")
    p_d = K.uk(st, t).obiekty["biurko z drukarką"]["p"]
    if kartka is not None:
        wydruk(st, t, p_d, **kartka)
    _na(st, t, "drukarka", drukarka(), "biurko z drukarką", 0.5, 120, sprawdz)
    W.rampa(st)


def wydruk(st, t, p_d, wysun=1.0, linie=9, stempel=0.0, podkr=0.0, kolko=0.0):
    """Wydruk 10-Q nad drukarką: wysun 0..1 (ile wyszło ze szczeliny), odcisk stempla (0..1), podkreślenie i kółko markerem."""
    w_, h_ = KARTKA
    ukryte = 120 * (1 - wysun)  # dół kartki chowa korpus drukarki (120 px)
    y_dol = SZCZELINA_Y + ukryte
    p_k = p_d + 0.001
    st.put(KL.spr(f"kartka 10-Q {linie}", kartka_10q(linie)), DRUK_X, y_dol, p_k, w=w_, anchor=(0.5, 1.0), shadow=(2, 4, 4, 0.3))

    def kp(u, v):
        return DRUK_X - w_ / 2 + u, y_dol - h_ + v
    if stempel > 0:
        sx, sy = kp(*STEMPEL_UV)
        st.put(KL.spr("odcisk −$196M", odcisk()), sx, sy, p_k + 0.0004, w=180, anchor=(0.5, 0.5), rot=-6, alpha=min(1.0, stempel), shadow=None)
    if podkr > 0:
        u0, u1, v = LINIA_LR
        a, b = kp(u0, v), kp(u0 + (u1 - u0) * podkr, v)
        st.line([a, (b[0], b[1] + 1)], p_k + 0.0005, width=4, color=CZERWIEN)
    if kolko > 0:
        cx, cy = kp(*STEMPEL_UV)
        n = max(2, int(40 * kolko))
        pts = [(cx + 100 * math.cos(-0.5 + 2 * math.pi * 1.05 * kolko * i / (n - 1)), cy + 40 * math.sin(-0.5 + 2 * math.pi * 1.05 * kolko * i / (n - 1)))
               for i in range(n)]
        st.line(pts, p_k + 0.0005, width=4, color=CZERWIEN)
    return kp


def s_bump_sec(st, w, t, T):
    """D: wydruk FORM 10-Q · NVIDIA CORP. wychodzi z drukarki, linijka LAPTOP REPAIRS z $ ???; na „million” stempel
    −$196 MILLION uderza w kartkę (kamera szarpie); na „broken laptops” marker podkreśla LAPTOP REPAIRS, potem
    obrysowuje odcisk."""
    t_m, t_b = sl("bump_sec", "million"), sl("bump_sec", "broken")
    A.kadr(st, t, T, "D", na=(DRUK_X - 10, 330), ruch_="dojazd", seed=106, wstrzas=[(t_m, 10)])
    wysun = A.gladko(A.okno(t, 0.2, 2.2))
    linie = int(2 + 7 * A.okno(t, 0.4, 2.6))
    stempel = 1.0 if t >= t_m else 0.0
    podkr = A.gladko(A.okno(t, t_b, t_b + 0.5))
    t_k = t_b + 1.4
    kolko = A.gladko(A.okno(t, t_k, t_k + 0.8))
    scena(st, w, t, czerw=0.0, kurs_do=ZWYKLE, lit80=0.0, ekrany_czerw=True, sprawdz=False,  # sierpień 2008: tablica przed krachem
          kartka=dict(wysun=wysun, linie=linie, stempel=stempel, podkr=podkr, kolko=kolko))
    p_d = K.uk(st, t).obiekty["biurko z drukarką"]["p"]
    y_dol = SZCZELINA_Y
    kx, ky = DRUK_X - KARTKA[0] / 2 + STEMPEL_UV[0], y_dol - KARTKA[1] + STEMPEL_UV[1]
    # stempel: spada z góry na „million”, odbija i odlatuje
    t_s0 = t_m - 0.3
    if t_s0 <= t < t_m + 0.9:
        if t < t_m:
            q = A.gladko(A.okno(t, t_s0, t_m))
            y = -60 + (ky + 4 - (-60)) * q * q
        else:
            q = A.gladko(A.okno(t, t_m + 0.25, t_m + 0.9))
            y = ky + 4 - (ky + 120) * q
        st.put(KL.spr("pieczątka", W.pieczatka(150)), kx, y, p_d + 0.006, h=150, anchor=(0.5, 1.0), rot=-6, shadow=(4, 8, 8, 0.4))
        if t_m <= t < t_m + 0.2:
            st.put(W.J.glow(), kx, ky, p_d + 0.007, w=260, anchor=(0.5, 0.5), mode="add", alpha=0.5 * (1 - (t - t_m) / 0.2), shadow=None,
                   tint=(1.0, 0.5, 0.4))
    # marker: jedzie pod LAPTOP REPAIRS, potem po kółku wokół odcisku
    if t_b - 0.3 <= t < t_k + 1.2:
        u0, u1, v = LINIA_LR
        if t < t_k:
            q = A.okno(t, t_b, t_b + 0.5)
            mx, my = DRUK_X - KARTKA[0] / 2 + u0 + (u1 - u0) * q, y_dol - KARTKA[1] + v
            alpha = min(1.0, (t - t_b + 0.3) / 0.2) * (1 - A.okno(t, t_b + 0.8, t_b + 1.0)) + A.okno(t, t_k - 0.2, t_k)
            if t >= t_b + 1.0:
                mx, my = kx + 100 * math.cos(-0.5), ky + 40 * math.sin(-0.5)
        else:
            kk = A.gladko(A.okno(t, t_k, t_k + 0.8))
            a = -0.5 + 2 * math.pi * 1.05 * kk
            mx, my = kx + 100 * math.cos(a), ky + 40 * math.sin(a)
            alpha = 1 - A.okno(t, t_k + 0.9, t_k + 1.2)
        if alpha > 0.02:
            st.put(KL.spr("marker", marker()), mx, my, p_d + 0.006, h=100, anchor=(0.5, 1.0), rot=-18, alpha=alpha, shadow=(3, 6, 6, 0.35))
    W.swiatlo(st, w, t, dim=1.0, extra=(1.04, 0.96, 0.98))


def s_krach_80(st, w, t, T):
    """PP odjazd, scena poważna (kamera wchodzi w ruchu): od pierwszej klatki makler pokazuje tablicę i woła, analitycy przy biurkach; na „crash hit” tablica czerwienieje;
    na „lost” linia NVDA spada stromo, na „eighty percent” zapala się −80%; wszyscy nieruchomieją, analityk zdejmuje
    okulary; na tablicy 52-WEEK LOW."""
    t_cr, t_lo, t_80 = sl("krach_80", "crash"), sl("krach_80", "lost"), sl("krach_80", "eighty")
    A.kadr(st, t, T, "PP", na=(620, 400), ruch_="odjazd", seed=107, wejscie=(70, -35, 1.0))
    czerw = A.gladko(A.okno(t, t_cr, t_cr + 0.5))
    kurs = ZWYKLE - 1 + A.okno(t, 0.0, t_cr) + (len(KURS) - 1 - ZWYKLE) * A.gladko(A.okno(t, t_lo, t_80 + 0.1))
    lit = A.ruch(A.okno(t, t_80, t_80 + 0.35), 0.0, 0.1)
    scena(st, w, t, czerw=czerw, kurs_do=kurs, lit80=lit,
          kartka=dict(wysun=1.0, linie=9, stempel=1.0, podkr=1.0, kolko=1.0))
    stop = A.gladko(A.okno(t, t_80, t_80 + 0.4))  # zastygają
    piers = lambda s: (s["bark_przod"][0] + 40, s["bark_przod"][1] + 60)  # noqa: E731
    # makler: przed krachem pokazuje tablicę i coś woła, na „crash” opuszcza rękę, na −80% łapie się za potylicę
    if t < t_80 + 0.2:
        pm = A.wskazuje(t, -0.15, t_cr + 0.2, kat=125)
        tm = 8
    else:  # tylna dłoń na potylicę (przednia ręka zwisa — twarz odsłonięta)
        pm = 8
        tm = A.siega(lambda s: s["punkt"](124, 92), t, t_80 + 0.25, t_80 + 0.75, kat0=8, reka="tyl", luk=0)
    K.lalka(st, t, "makler", "makler", X_MAK, flip=1, przod=pm, tyl=tm, mowi=[(0.0, t_cr)],
            mina=[(0.0, "neutral"), (t_cr + 0.2, "zdziwienie")], kiwa=5 * stop)
    # analityk 1: czyta raport przy piersi, na „crash” podnosi wzrok, po −80% opuszcza raport
    czyta = lambda s: (s["bark_przod"][0] + 46, s["bark_przod"][1] + 44)  # noqa: E731
    if t < t_80 + 0.5:
        p1 = A.siega(czyta, t, -2, -1.9, kat0=8, luk=0)
    else:
        p1 = A.siega(czyta, t, -2, -1.9, t_80 + 0.5, t_80 + 1.3, kat0=8, luk=0)
    a1 = K.lalka(st, t, "analityk1", "analityk1", X_AN1, flip=1, przod=p1, tyl=8,
                 mina=[(0.0, "neutral"), (t_cr + 0.15, "zdziwienie")], kiwa=4 * (1 - A.okno(t, t_cr, t_cr + 0.3)) - 3 * stop)
    if a1 is not None:
        W.w_dloni(st, t, "raport", raport(), a1, (0.2, 0.7), 50, rot=-8, napis=False)
    # analityk 2: wskazuje tablicę przed krachem; po −80% zdejmuje okulary
    t_o0, t_o1 = t_80 + 0.6, t_80 + 1.2  # dłoń do okularów, zdjęte
    oko = lambda s: s["punkt"](176, 124)  # noqa: E731
    if t < t_cr + 0.4:
        p2 = A.wskazuje(t, 0.3, t_cr, kat=120)
    elif t < t_o1:
        p2 = A.siega(oko, t, t_o0 - 0.4, t_o0, kat0=8, luk=0)
    else:
        q = A.gladko(A.okno(t, t_o1, t_o1 + 0.8))

        def p2(s, q=q):
            a, b = oko(s), piers(s)
            return a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q
    klucz2 = "analityk2_bez" if t >= t_o1 else "analityk2"
    a2 = K.lalka(st, t, "analityk2", klucz2, X_AN2, flip=-1, przod=p2, tyl=8,
                 mina=[(0.0, "neutral"), (t_cr + 0.15, "zdziwienie"), (t_80 + 0.4, "neutral")], kiwa=6 * stop)
    if a2 is not None and t >= t_o1:
        W.w_dloni(st, t, "okulary", okulary(), a2, (0.5, 0.5), 18, napis=False)
    # analityk 3: ręce w kieszeniach, odwraca głowę ku tablicy i opuszcza ją
    K.lalka(st, t, "analityk3", "analityk3", X_AN3, flip=-1, przod=8, tyl=8,
            mina=[(0.0, "neutral"), (t_lo, "zdziwienie"), (t_80 + 0.6, "neutral")], kiwa=8 * stop)
    if t >= t_80 + 2.0:
        W.SW.tabliczka_akcent(st, "52-WEEK LOW", 470, TAB[1] + 178, styl="czerwony", h=40 * A.gladko(A.okno(t, t_80 + 2.0, t_80 + 2.4)) + 0.01,
                           p=W.P_DEKO + 0.004)
    W.swiatlo(st, w, t, dim=1.0 - 0.12 * stop, extra=(1.04, 0.96, 0.98))
