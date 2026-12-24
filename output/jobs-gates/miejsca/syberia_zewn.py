"""Miejsce: pusty budynek „Siberia” po drugiej stronie ulicy, 1985. Poważnie, bez gagów.

Szary świt (syb_budynek), potem wrzesień z żółtymi liśćmi (syb_odejscie). Ujęcia: syb_budynek, syb_odejscie.
"""
import math

import rekwizyty as R
import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "syberia_zewn"
PLENER = True
FX, FY, FW, FH = 470, 326, 700, 278
OKNA = [(40 + i * 92, y, 40 + i * 92 + 64, y + 66) for y in (34, 142) for i in range(7)]
JEDNO = OKNA[6]  # zapala się tylko to, w rogu
DRZWI = (316, 142, 384, 278)
OKNA = [o for i, o in enumerate(OKNA) if i != 10]


@KL.klocek
def budynek(kolor, seed=1701):
    return KL.fasada(FW, FH, kolor, wzor="cegla", okna=OKNA, drzwi=[DRZWI], dach="plaski", dach_kol=(70, 72, 80), opaska=(176, 180, 186), cokol=(258, KL.sh(kolor, 0.7)), seed=seed)


@KL.klocek
def szron(w=64, h=66, seed=1703):
    parts = [(KL.R(0, 0, w, h), (214, 228, 238), dict(kind="gladki", edge=0, cien=0))]
    import random
    r = random.Random(seed)
    for i in range(12):
        x, y = r.uniform(0, w), r.uniform(0, h)
        for a in (0, 60, 120):
            dx, dy = 9 * math.cos(math.radians(a)), 9 * math.sin(math.radians(a))
            parts.append((KL.L([(x - dx, y - dy), (x + dx, y + dy)], 1.6), (250, 253, 255), dict(kind="gladki", cien=0)))
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def biurowce(swieci, seed=1709):
    """Trzy biurowce w oddali (arkusz 640 × 260), bez nieba; w oknach światło."""
    import random
    r = random.Random(seed)
    parts, okna = [], []
    for i, (x, ww, hh) in enumerate(((0, 170, 170), (150, 150, 250), (290, 190, 140), (470, 165, 200))):
        k = (86, 94, 118) if swieci else (172, 176, 178)
        parts.append((KL.R(x, 260 - hh, x + ww, 260), KL.sh(k, 1.0 + 0.06 * (i % 2)), dict(edge=2, shade=0.1)))
        for a in range(int(ww // 26) - 1):
            for b in range(int(hh // 30) - 1):
                okna.append((KL.R(x + 16 + a * 26, 260 - hh + 16 + b * 30, x + 30 + a * 26, 260 - hh + 34 + b * 30), (246, 214, 140) if swieci and r.random() < 0.72 else KL.sh(k, 0.72), dict(kind="gladki", edge=0, cien=0.1)))
    return KL.sklej(640, 260, parts + okna, seed)


def scena(st, w, t, swit, swieci=0.0, fx=FX):
    """swit — szary świt na wiosnę; inaczej wrzesień. fx — lewy brzeg budynku."""
    W.niebo(st, "dzien" if not swit else "zmierzch", seed=1705)
    st.put(KL.spr("szare niebo", KL.sklej(400, 260, [(KL.R(0, 0, 400, 260), (150, 158, 172) if swit else (206, 206, 196), dict(kind="gladki"))], 1707)), 640, -80, W.P_WIDOK - 0.1, w=2600, anchor=(0.5, 0.0), shadow=None, alpha=0.86 if swit else 0.5)
    # daleko świecące biurowce Apple
    st.put(KL.spr("biurowce Apple", biurowce(swit)), 170 if fx > 300 else 1110, 610, W.P_WIDOK - 0.05, w=560, anchor=(0.5, 1.0), shadow=None)
    for i, x in enumerate((fx - 50, fx + FW + 60)):
        st.put(KL.spr(f"drzewo {swit} {i}", KL.drzewo(420, "nagie" if swit else "lisciaste", kolor=None if swit else (214, 164, 60), seed=1711 + i)), x, 612, W.P_WIDOK + 0.01, h=360 + 40 * i, anchor=(0.5, 1.0), rot=0.8 * math.sin(t * 1.1 + i), shadow=None)
    kol = (126, 132, 146) if swit else (150, 142, 134)
    for i, (x0, y0, x1, y1) in enumerate(OKNA):
        st.put(KL.spr("ciemne okno", KL.sklej(70, 72, [(KL.R(0, 0, 70, 72), (40, 46, 62) if swit else (70, 78, 92), dict(kind="gladki"))], 1713)), fx + (x0 + x1) / 2, FY + (y0 + y1) / 2, W.P_ZA_FASADA - 0.004, w=70, anchor=(0.5, 0.5), shadow=None)
    x0, y0, x1, y1 = JEDNO
    cx, cy = fx + (x0 + x1) / 2, FY + (y0 + y1) / 2
    if swieci > 0:
        st.put(KL.spr("jedno okno", KL.wnetrze_za_oknem(140, 144, (240, 200, 120), sufit=False, meble=False, seed=1715)), cx, cy, W.P_ZA_FASADA - 0.003, w=70, anchor=(0.5, 0.5), shadow=None, alpha=swieci)
    st.put(KL.spr(f"budynek {swit}", budynek(kol), rim=2), fx, FY, W.P_SC, w=FW, anchor=(0.0, 0.0), shadow=(3, 6, 8, 0.4))
    if swieci > 0:
        st.put(W.J.glow(), cx, cy, W.P_SC + 0.006, w=230, anchor=(0.5, 0.5), mode="add", alpha=0.5 * swieci, shadow=None, tint=(1.0, 0.82, 0.5))
    W.podloga(st, KL.ulica(2800, 200, chodnik=0.36, asfalt=(74, 78, 90) if swit else (96, 92, 92), plyty=(150, 154, 162) if swit else (190, 182, 166), linie="pasy", seed=1717))
    return cx, cy


def s_syb_budynek(st, w, t, T):
    """PO, poważnie: Jobs idzie przez ulicę z kartonem; na „empty” zapala się jedno okno w rogu; na „Siberia” staje w nim mała sylwetka,
    a na szybie osiada szron."""
    t_e, t_s = sl("syb_budynek", "empty"), sl("syb_budynek", "Siberia")
    A.kadr(st, t, T, "PP", na=(660, 420), do=(690, 372), typ_do="PO", ruch_="odjazd", seed=71)
    cx, cy = scena(st, w, t, True, swieci=A.okno(t, t_e, t_e + 0.12) * (0.4 if t_e + 0.16 < t < t_e + 0.24 else 1.0))
    # drzwi budynku i Jobs
    do = A.gladko(A.okno(t, t_s - 1.7, t_s - 1.3)) * (1 - A.gladko(A.okno(t, t_s - 0.75, t_s - 0.35)))
    xd = FX + 350
    st.put(KL.spr("wnętrze wejścia", KL.sklej(80, 150, [(KL.R(0, 0, 80, 150), (34, 38, 50), dict(kind="gladki"))], 1719)), xd, FY + FH, W.P_ZA_FASADA - 0.002, w=78, anchor=(0.5, 1.0), shadow=None)
    st.put(KL.spr("skrzydło", KL.drzwi(136, 272, (96, 102, 114), styl="szyba", seed=1721)), xd - 34, FY + FH, W.P_SC + 0.004, w=68 * max(0.12, 1 - 0.85 * do), h=136, anchor=(0.0, 1.0), shadow=None)
    if t < t_s - 0.1:
        ch = A.chod(t, (-0.4, 236), (t_s - 1.2, xd - 30), (t_s - 0.6, xd + 4), (t_s - 0.1, xd + 90), krok=6, pochyl=6)
        wsz = t > t_s - 0.6  # próg: dalej idzie już za ścianą
        gl = A.okno(t, t_s - 1.4, t_s - 0.9)
        h = 296 - 158 * A.gladko(A.okno(t, -0.4, t_s - 1.2))
        y = 716 - 106 * A.gladko(A.okno(t, -0.4, t_s - 1.2))
        j = K.lalka(st, t, "jobs83", "jobs83", h=h, y=y, flip=1, **(W.w_drzwiach() if wsz else dict(rzad="lalki" if gl < 0.5 else "przy_scianie")), przod=lambda s: (s["x"] + 0.2 * h, s["yy"] - 0.56 * h), tyl=lambda s: (s["x"] + 0.14 * h, s["yy"] - 0.52 * h), mina="neutral", **ch)
        W.rzecz(st, t, "karton", KL.karton(160, 120, seed=1723), j["przod"]["dlon"][0] + 0.02 * h, j["przod"]["dlon"][1] + 0.08 * h, 0.22 * h, W.P_ZA_FASADA + 0.0045 if wsz else W.P_LALKI + 0.006 if gl < 0.5 else W.P_SC + 0.012)
    k = A.okno(t, t_s - 0.05, t_s + 0.35)
    if k > 0:
        st.put(KL.spr("sylwetka w oknie", KL.sylwetka(120, (60, 52, 60), "stoi", seed=1725)), cx + 8 * (1 - k), cy + 60, W.P_ZA_FASADA - 0.002, h=86, anchor=(0.5, 1.0), shadow=None, alpha=k)
        st.put(KL.spr("szron", szron()), cx, cy, W.P_SC + 0.004, w=64, anchor=(0.5, 0.5), shadow=None, alpha=0.62 * A.okno(t, t_s + 0.25, t_s + 1.2))
    W.snieg(st, t, (0, -20, 1280, 700), n=12, szyb=0.5, seed=5) if t > t_s else None
    W.swiatlo(st, w, t, dim=0.95, extra=(0.94, 0.98, 1.06))


def s_syb_odejscie(st, w, t, T):
    """PP, poważnie: ta sama ulica we wrześniu, żółte liście; Jobs wychodzi z budynku z kartonem w prawo; na „walked” mija tabliczkę
    APPLE COMPUTER; na „founded” przystaje, ogląda się raz i idzie dalej; za nim drzwi się domykają, a liście zasypują ślad."""
    t_w, t_f = sl("syb_odejscie", "walked"), sl("syb_odejscie", "founded")
    fx = 130
    xd = fx + 350
    A.kadr(st, t, T, "PP", na=(560, 420), do=(690, 372), typ_do="PO", ruch_="przejazd", od=0.0, przez=t_f, seed=73, wejscie=(-110, 0, 1.1))
    scena(st, w, t, False, fx=fx)
    do = 1 - A.gladko(A.okno(t, t_w - 1.6, t_w - 0.2))
    st.put(KL.spr("wnętrze wejścia", KL.sklej(80, 150, [(KL.R(0, 0, 80, 150), (44, 42, 48), dict(kind="gladki"))], 1727)), xd, FY + FH, W.P_ZA_FASADA - 0.002, w=78, anchor=(0.5, 1.0), shadow=None)
    st.put(KL.spr("skrzydło", KL.drzwi(136, 272, (96, 102, 114), styl="szyba", seed=1721)), xd - 34, FY + FH, W.P_SC + 0.004, w=68 * max(0.12, 1 - 0.85 * do), h=136, anchor=(0.0, 1.0), shadow=None)
    W.rzecz(st, t, "tablica firmy", tablica_firmy(), 720, 646, 134, W.P_SC + 0.02)
    # Jobs: od progu w prawo i ku nam, rośnie w miarę jak się zbliża
    k = A.gladko(A.okno(t, -0.6, t_w - 0.3))
    h, y = 150 + 162 * k, 608 + 100 * k
    ch = A.chod(t, (-0.6, xd + 6), (t_w - 0.3, 700), (t_f - 0.05, 890), (t_f + 0.8, 890), (T + 0.5, 1080), krok=6, pochyl=4)
    f = A.zwrot(t, t_f, 1, -1, 0.2) if t < t_f + 0.45 else A.zwrot(t, t_f + 0.6, -1, 1, 0.2)
    j = K.lalka(st, t, "jobs83", "jobs83", h=h, y=y, flip=f, rzad="lalki", przod=lambda s: (s["x"] + s["flip"] * 0.21 * h, s["yy"] - 0.55 * h), tyl=lambda s: (s["x"] + s["flip"] * 0.14 * h, s["yy"] - 0.515 * h), mina="neutral", **ch)
    W.rzecz(st, t, "karton", KL.karton(160, 120, seed=1723), j["x"] + 0.19 * h * f, j["yy"] - 0.47 * h, 0.21 * h, W.P_LALKI + 0.006)
    # liście: spadają zygzakiem, leżą i przybywa ich na śladzie
    for i in range(34):
        t0 = -3.0 + 0.24 * i
        if t < t0:
            continue
        x0 = 120 + (i * 337) % 1150
        x, y, r = R.opada(t, t0, x0, -20, 648 + (i * 29) % 58, v=150, bujanie=46, seed=i)
        st.put(KL.spr(f"liść {i % 3}", lisc(i % 3)), x, y, W.P_LALKI + (0.012 if i % 4 == 0 else -0.004), h=19, anchor=(0.5, 0.5), rot=r, shadow=(1, 2, 2, 0.3))
    W.swiatlo(st, w, t, dim=0.99, extra=(1.05, 0.99, 0.9))


@KL.klocek
def lisc(i, seed=1729):
    c = ((226, 176, 62), (210, 138, 52), (196, 156, 80))[i]
    return KL.sklej(44, 30, [(KL.P([(1, 16), (14, 3), (32, 4), (43, 14), (30, 26), (12, 27)]), c, dict(edge=1)), (KL.L([(2, 16), (40, 14)], 2), KL.sh(c, 0.7), dict(kind="gladki", cien=0))], seed + i)


@KL.klocek
def tablica_firmy(seed=1731):
    im = KL.sklej(300, 170, [(KL.R(40, 90, 56, 170), (96, 90, 88), dict(edge=1)), (KL.R(244, 90, 260, 170), (96, 90, 88), dict(edge=1)), (KL.R(4, 4, 296, 104), (236, 232, 222), dict(edge=2, shade=0.12))], seed)

    def rys(d):
        KL.napis(d, (150, 38), "APPLE", 44, (52, 50, 56), waga=900)
        KL.napis(d, (150, 78), "COMPUTER", 30, (120, 114, 110), waga=800)
    return KL.warstwa(im, rys)
