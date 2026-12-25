"""Mapa: na ścianie, na stole, z góry i jako prawdziwe zbocze. Pinezka, opona-gumka, czerwona nić i kucharz w roli towaru.

Stałe: ten sam papierowy kraj (rzeki, lasy, płaskowyż), czerwona nić albo trasa, kartograf ze stemplem z opony.
"""
import math

import rzeczy as RZ
import wspolne as W
from wspolne import A, K, KL, P, U, sl


@KL.klocek
def mapa(w=1500, h=900, papier=(234, 220, 180), las=(150, 170, 124), woda=(132, 168, 178), drogi=(188, 132, 92), dom=None, seed=2101):
    """Zmyślona mapa kraju z góry: lasy z bibuły, rzeki, góry, drogi, miasteczka. dom — (x, y) ikony domu."""
    r = KL.random.Random(seed)
    parts = [(KL.R(3, 3, w - 3, h - 3), papier, dict(edge=3, contrast=0.6))]
    for i in range(int(w * h / 90000)):  # lasy
        x, y = r.uniform(60, w - 60), r.uniform(60, h - 60)
        parts.append((KL.M(*[KL.E(x + r.uniform(-46, 46), y + r.uniform(-24, 24), r.uniform(20, 40), r.uniform(14, 26)) for _ in range(4)]), KL.sh(las, r.uniform(0.92, 1.12)), dict(edge=1, cien=0.2)))
    for i in range(int(w / 300)):  # pasma gór
        x, y = r.uniform(80, w - 200), r.uniform(80, h - 90)
        for j in range(4):
            a, b = x + j * 30, y + 8 * math.sin(j * 2)
            parts += [(KL.P([(a, b), (a + 19, b - 34), (a + 38, b)]), KL.sh(papier, 0.74), dict(edge=1, cien=0.25)), (KL.P([(a + 19, b - 34), (a + 38, b), (a + 22, b)]), KL.sh(papier, 0.6), dict(cien=0.0))]
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        for i in range(max(2, int(w / 420))):  # rzeki
            y0 = h * (0.2 + 0.6 * r.random())
            f = r.uniform(0, 6)
            pts = [(w * k / 60, y0 + 60 * math.sin(k * 0.17 + f) + 22 * math.sin(k * 0.5 + f)) for k in range(61)]
            d.line(pts, fill=woda + (255,), width=9, joint="curve")
        m = [(r.uniform(50, w - 50), r.uniform(50, h - 50)) for _ in range(int(w * h / 60000))]
        for i, a in enumerate(m):  # drogi do dwóch najbliższych miasteczek
            for b in sorted(m, key=lambda q: math.hypot(q[0] - a[0], q[1] - a[1]))[1:3]:
                c = ((a[0] + b[0]) / 2 + r.uniform(-26, 26), (a[1] + b[1]) / 2 + r.uniform(-26, 26))
                pts = [((1 - u) ** 2 * a[0] + 2 * u * (1 - u) * c[0] + u * u * b[0], (1 - u) ** 2 * a[1] + 2 * u * (1 - u) * c[1] + u * u * b[1]) for u in [k / 12 for k in range(13)]]
                d.line(pts, fill=drogi + (230,), width=4, joint="curve")
        for x, y in m:
            d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=KL.sh(papier, 0.45) + (255,))
            d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=papier + (255,))
        for k in (0.2, 0.4, 0.6, 0.8):  # zagięcia
            d.line([(w * k, 6), (w * k, h - 6)], fill=KL.sh(papier, 0.86) + (150,), width=3)
        d.line([(6, h / 2), (w - 6, h / 2)], fill=KL.sh(papier, 0.86) + (150,), width=3)
    im = KL.warstwa(im, rys)
    if dom:
        im.alpha_composite(KL.sklej(60, 56, dom_parts(), 5), (int(dom[0] - 30), int(dom[1] - 40)))
    return im


def dom_parts():
    return [(KL.R(12, 26, 48, 54), (238, 226, 200), dict(edge=1)), (KL.P([(4, 30), (30, 4), (56, 30)]), (176, 74, 56), dict(edge=1)), (KL.R(26, 38, 36, 54), (96, 68, 48), dict(cien=0.1))]


@KL.klocek
def domek_ikona(seed=2103):
    return KL.sklej(60, 56, dom_parts(), seed)


@KL.klocek
def drabinka(seed=2105):
    w, h = 130, 420
    parts = [(KL.P([(24, h), (40, 4), (50, 4), (36, h)]), (150, 112, 74), dict(edge=1)), (KL.P([(w - 36, h), (w - 50, 4), (w - 40, 4), (w - 24, h)]), (150, 112, 74), dict(edge=1))]
    parts += [(KL.R(30 + (6 - i) * 2, 40 + i * 58, w - 30 - (6 - i) * 2, 50 + i * 58), (168, 126, 84), dict(edge=1)) for i in range(7)]
    return KL.sklej(w, h, parts, seed)


def pinezka(st, t, x, y, h=44, p=None, rot=18.0, nazwa="pinezka", cien=True):
    """Pinezka: (x, y) — ostrze."""
    W.rz(st, t, nazwa, RZ.pinezka(70), x, y, h=h, p=p or W.P_LALKI + 0.01, rot=rot)


def droga_pinezki(t, klucze):
    """[(chwila, (x, y)), …]: pinezka siedzi, a w ostatnich 0,3 s przed chwilą jest przenoszona."""
    poz = klucze[0][1]
    for (c, b) in klucze[1:]:
        if t < c - 0.34:
            return poz, 0.0
        if t < c:
            k = A.gladko((t - c + 0.34) / 0.34)
            return (poz[0] + (b[0] - poz[0]) * k, poz[1] + (b[1] - poz[1]) * k - 8 * math.sin(math.pi * k)), 1.0
        poz = b
    return poz, 0.0


# ---------- 12: ściana z mapą ----------

def s_f_dokad(st, w, t, T):
    t1, t2, t3 = sl("f_dokad", "somewhere"), sl("f_dokad", "farther"), sl("f_dokad", "better")
    A.kadr(st, t, T, "PS", na=(640, 414), ruch_="dojazd", seed=12, wejscie=(-40, 0, 0.8), wstrzas=[(0.16, 5), (t1, 4), (t2, 4), (t3, 9)])
    W.wnetrze(st, (150, 108, 58), wzor="pasy", wzor_kolor=(140, 100, 52), gzyms=(-20, (104, 74, 48)), boaz=(470, (112, 80, 50), "plyciny"), cokol=(570, (86, 60, 40)), podl=("deski", (132, 98, 66)), seed=2107)
    # mapa w ramie: cztery listwy, prawa jest celem ostatniej pinezki
    x0, y0, x1, y1 = 330, 146, 960, 502
    W.rz(st, t, "mapa", mapa(1100, 622, dom=(120, 300)), (x0 + x1) / 2, (y0 + y1) / 2, w=x1 - x0, p=W.P_DEKO, anchor=(0.5, 0.5), rodzaj="dekoracja")
    for nazwa, a in (("górna", (x0 - 18, y0 - 18, x1 + 18, y0)), ("dolna", (x0 - 18, y1, x1 + 18, y1 + 18)), ("lewa", (x0 - 18, y0, x0, y1)), ("prawa", (x1, y0, x1 + 18, y1))):
        ww, hh = a[2] - a[0], a[3] - a[1]
        W.rz(st, t, f"listwa {nazwa}", W.skl(int(ww), int(hh), [(KL.R(1, 1, ww - 1, hh - 1), (118, 78, 46), dict(edge=2))], 2109), a[0], a[1], w=ww, p=W.P_DEKO + 0.001, anchor=(0.0, 0.0), rodzaj="dekoracja", crop=False)
    W.lampa(st, t, 640, KL.lampa("klosz", (214, 150, 70)), h=96, y=-20, alpha=0.4, w_swiatla=700)
    buj = 3 * math.sin(t * 2.2) + 9 * math.sin((t - t3) * 16) * math.exp(-4 * max(0, t - t3)) * (t > t3)
    ox, oy = 652 + 56 * math.sin(math.radians(buj)), y1 + 14 + 40
    W.nitka(st, t, "sznurek obciążnika", [(652, y1 + 12), (ox, oy - 24)], W.P_DEKO + 0.002, width=3, color=(222, 208, 170))
    W.opona(st, t, "opona obciążnik", ox, oy, 62, p=W.P_DEKO + 0.003, rot=buj * 2)
    W.rz(st, t, "drabinka", drabinka(), 1070, 690, h=430, p=W.P_LALKI - 0.04, rot=-5, rodzaj="dekoracja")
    # pinezka i czerwona nić od domu
    dm = (x0 + 120 * 630 / 1100, y0 + 300 * 630 / 1100)
    poz, wrece = droga_pinezki(t, [(0.0, (462, 392)), (t1, (650, 372)), (t2, (842, 366)), (t3, (x1 + 9, 362))])
    wb = -10 * (1 - A.okno(t, 0.0, 0.16)) if t < 0.2 else 0
    px, py = poz[0], poz[1] + wb
    W.nitka(st, t, "czerwona nić", [dm, ((dm[0] + px) / 2, (dm[1] + py) / 2 + 8), (px, py)], W.P_DEKO + 0.005, width=3.2, color=(196, 58, 44), alpha=1.0)
    pinezka(st, t, px, py, h=46, p=W.P_DEKO + 0.006 if not wrece else W.P_LALKI - 0.001, rot=16 + (6 * math.sin((t - t3) * 30) * math.exp(-5 * (t - t3)) if t > t3 else 0))
    # Édouard: wbija, potem przebiega za brata i przekłada dalej, aż w ramę
    lap = lambda s, k: (s["bark_przod"][0] + 40 * s["flip"] + (px - 2 * s["flip"] - s["bark_przod"][0] - 40 * s["flip"]) * k, s["bark_przod"][1] + 66 + (py - 34 - s["bark_przod"][1] - 66) * k)  # noqa: E731
    ch = A.chod(t, (0.7, 410), (t1 + 0.15, 420), (t2 - 0.42, 616), (t2 - 0.04, 796), (t3 - 0.4, 812), (t3 - 0.02, 918), (T, 914))
    ke = max(1 - A.okno(t, 0.45, 0.8), A.gladko(A.okno(t, t2 - 0.6, t2 - 0.36)))
    if t > t3 + 0.25:
        ke = 1 - 0.75 * A.gladko(A.okno(t, t3 + 0.25, t3 + 0.6))
    K.lalka(st, t, "edouard", "edouard", ch["x"], h=346, hop=ch["hop"], lean=ch["lean"] + 4 * ke, przod=lambda s: lap(s, ke), tyl=20, kiwa=8 * A.okno(t, t3 + 0.05, t3 + 0.3), mina=[(0.0, "neutral"), (t2, "radosc"), (t3 + 0.05, "strach")], rzad="przod", glebia=-0.6)
    ka = A.gladko(A.okno(t, t1 - 0.62, t1 - 0.36)) * (1 - A.gladko(A.okno(t, t1 + 0.12, t1 + 0.45)))
    ob = 1 if t > t1 - 0.22 else -1
    xa = A.tor(t, (0.0, 586), (t1 - 0.4, 566), (t1, 586), (t3, 592))
    K.lalka(st, t, "andre", "andre", xa, h=350, flip=ob, przod=lambda s: lap(s, ka), tyl=16, kiwa=6 * A.puls(t, t2, 0.1, 0.4, 0.3), mina=[(0.0, "neutral"), (t1, "radosc"), (t3 + 0.1, "zdziwienie")])
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.05, extra=(1.05, 0.99, 0.88))


# ---------- stół z mapą (z boku) ----------

@KL.klocek
def front_stolu(w=1500, h=170, kolor=(118, 84, 56), seed=2111):
    return KL.sklej(w, h, [(KL.R(0, 0, w, 26), KL.sh(kolor, 1.2), dict(edge=2)), (KL.R(20, 24, w - 20, h), kolor, dict(edge=2, shade=0.16))], seed)


def stol_z_mapa(st, t, img, x=640, y=500, w=1240, wys=130, front=(118, 84, 56), p=None):
    """Mapa leży na stole widzianym lekko z góry: y — tylny brzeg, wys — widoczna głębokość blatu."""
    p = W.P_PRZOD if p is None else p
    st.put(KL.spr("mapa na stole", img, crop=False, pad=0), x, y, p, w=w, anchor=(0.5, 0.0), sy=wys / (w * img.size[1] / img.size[0]), shadow=(0, -2, 6, 0.4))
    W.rz(st, t, "front stołu", front_stolu(kolor=front), x, y + wys - 6, w=w + 40, p=p + 0.0006, anchor=(0.5, 0.0), rodzaj="mebel", crop=False)


@KL.klocek
def okruch(i=0, seed=2113):
    r = KL.random.Random(seed + i)
    return KL.sklej(24, 20, [(KL.P([(3 + r.uniform(0, 4), 10), (8, 3 + r.uniform(0, 3)), (17, 4), (21, 11 + r.uniform(-2, 3)), (13, 17), (6, 16)]), (54, 50, 52), dict(edge=1))], seed + i)


def okruszki(st, t, pkt, p, d=13, seed=1):
    """Okruszki gumy w punktach pkt = [(x, y, chwila)], po pojawieniu podskakują i leżą."""
    for i, (x, y, c) in enumerate(pkt):
        if t < c:
            continue
        r = KL.random.Random(seed * 71 + i)
        q = min(1.0, (t - c) / 0.3)
        W.rz(st, t, "okruszek gumy", okruch(i % 5), x + r.uniform(-9, 9), y + r.uniform(-7, 7) - 16 * math.sin(math.pi * q), w=d * r.uniform(0.7, 1.3), p=p, anchor=(0.5, 0.5), rot=r.uniform(0, 360) * q)


def s_h1_guma(st, w, t, T):
    tm, tr = sl("h1_guma", "mile"), sl("h1_guma", "rubber")
    A.kadr(st, t, T, "Z", na=(640, 430), ruch_="dojazd", seed=16, wejscie=(-30, 0, 0.6), drift=0.5)
    W.wnetrze(st, (206, 196, 166), wzor="pasy", wzor_kolor=(198, 188, 157), gzyms=(-20, (140, 112, 82)), boaz=(450, (150, 122, 90), "plyciny"), okna=[((330, 60, 560, 330), (140, 112, 82), (2, 2), KL.widok(300, 320, "wzgorza", "dzien", seed=2115))], podl=("deski", (140, 110, 78)), seed=2117)
    W.deko(st, "mapy na ścianie", KL.rama(200, 150, (118, 78, 46), "mapa", seed=2119), 730, 130, h=150, napisy=False)
    # André za stołem, pochylony nad toczącą się oponą
    koniec = tr + 0.05
    x0, x1 = 356, 736
    prog = W.clamp(t / koniec) ** 0.92
    x = x0 + (x1 - x0) * prog
    chd = A.okno(t, tm, tr)
    chd = (math.floor(chd * 5) + A.gladko(W.clamp((chd * 5) % 1 * 2.2))) / 5 if chd < 1 else 1.0
    d = 168 - 122 * chd
    chw = A.gladko(A.okno(t, tr - 0.25, tr + 0.08))
    wsu = A.gladko(A.okno(t, tr + 0.2, tr + 0.5))
    ys = 566  # linia, po której się toczy
    cel = lambda s: (s["bark_przod"][0] - 50 + (x1 + 22 - s["bark_przod"][0] + 50) * chw, s["bark_przod"][1] + 100 + (ys - 30 - 60 * wsu - s["bark_przod"][1] - 100) * chw)  # noqa: E731
    szk = K.lalka(st, t, "andre", "andre", 832, h=420, y=W.STOPY + 20, flip=-1, przod=cel, tyl=lambda s: (s["bark_tyl"][0] - 66, s["bark_tyl"][1] + 118 - 70 * wsu), kiwa=10 - 6 * wsu, lean=-3, mina=[(0.0, "neutral"), (tm + 0.8, "zdziwienie"), (tr + 0.35, "radosc")])
    stol_z_mapa(st, t, mapa(1500, 620, papier=(238, 226, 194), las=(168, 190, 158), seed=2121), y=506, wys=128)
    n = 34
    pkt = [(x0 + (x1 - x0) * i / n - 20, ys + 4, max(0.0, koniec * (i / n) ** (1 / 0.92))) for i in range(n)]
    okruszki(st, t, [q for q in pkt if q[2] > 0.0 or q[0] < x0], W.P_PRZOD + 0.003, d=15, seed=3)
    if t < tr + 0.02:
        W.opona(st, t, "opona", x, ys - d / 2, d, p=W.P_PRZOD + 0.006, droga=x - x0, zuzycie=0.75 * chd, felga="pusta" if d < 70 else "szprychy")
    else:  # została cienka obrączka: na palec
        hx, hy = szk["przod"]["dlon"]
        yo = ys - 24 + (hy - 8 - ys + 24) * wsu
        W.rz(st, t, "obrączka", RZ.opona(240, "pusta", zuzycie=0.75), x1 + (hx - 6 - x1) * wsu, yo, w=46 - 14 * wsu, p=szk["p"] + 0.02 if wsu < 1 else W.P_PRZOD + 0.006, anchor=(0.5, 0.5), sy=1 - 0.55 * wsu)
        if t > tr + 0.55:
            b = A.puls(t, tr + 0.55, 0.06, 0.06, 0.25)
            W.poswiata(st, hx - 6, hy - 10, 120, W.P_PRZOD + 0.01, 0.8 * b, (1.0, 0.95, 0.7))
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.04, extra=(1.02, 1.0, 0.95))


# ---------- mapa z góry ----------

def z_gory(st, img, x=640, y=360, w=2200, p=0.80, stol=(92, 74, 58)):
    """Pełny kadr: blat stołu, a na nim mapa (widok z góry)."""
    st.put(KL.spr("blat z góry", blat_z_gory(stol), rim=0, crop=False, pad=0), 640, 360, p - 0.012, w=3400, anchor=(0.5, 0.5), shadow=None)
    st.put(KL.spr("mapa z góry", img, crop=False, pad=0), x, y, p - 0.008, w=w, anchor=(0.5, 0.5), shadow=(4, 8, 12, 0.5))


@KL.klocek
def blat_z_gory(kolor=(92, 74, 58), seed=2125):
    w, h = 1700, 1000
    parts = [(KL.R(0, i * 125, w, i * 125 + 124), KL.sh(kolor, 0.94 + 0.05 * (i % 3)), dict(edge=1, cien=0.25)) for i in range(8)]
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def miarka(w=900, seed=2127):
    """Centymetr krawiecki: żółta taśma z podziałką."""
    h = 40
    im = KL.sklej(w, h, [(KL.R(2, 4, w - 2, h - 4), (238, 204, 104), dict(edge=2))], seed)

    def rys(d):
        for i in range(int(w / 15)):
            x = 10 + i * 15
            d.line([(x, 6), (x, 24 if i % 5 == 0 else 14)], fill=(70, 54, 40, 255), width=3)
    return KL.warstwa(im, rys)


@KL.klocek
def szpilki(seed=2129):
    return KL.sklej(100, 100, [(KL.E(50, 54, 42, 38), (170, 62, 58), dict(edge=2, shade=0.2)), (KL.L([(50, 54), (18, 34)], 3), (120, 40, 40), dict(cien=0.0)), (KL.L([(50, 54), (84, 40)], 3), (120, 40, 40), dict(cien=0.0)), (KL.L([(50, 54), (50, 90)], 3), (120, 40, 40), dict(cien=0.0))] + [(KL.E(x, y, 5, 5), k, dict(edge=0)) for x, y, k in ((34, 30, (250, 240, 200)), (60, 26, (120, 170, 190)), (74, 62, (240, 190, 90)), (30, 66, (240, 240, 236)))], seed)


def tasma_nici(st, t, pts, zwis, p, drg=0.0, szer=5.0):
    """Czerwona nić przez kolejne punkty; zwis — wygięcie luźnej nici (px), drg — drganie po napięciu."""
    for a, b in zip(pts, pts[1:]):
        L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
        nx, ny = -(b[1] - a[1]) / L, (b[0] - a[0]) / L
        lin = []
        for i in range(17):
            u = i / 16
            e = zwis * math.sin(2 * math.pi * u) * 0.8 + zwis * math.sin(math.pi * u) + drg * math.sin(math.pi * u)
            lin.append((a[0] + (b[0] - a[0]) * u + nx * e, a[1] + (b[1] - a[1]) * u + ny * e))
        W.nitka(st, t, "czerwona nić", lin, p, width=szer, color=(196, 54, 42), alpha=1.0)


def s_m_droga(st, w, t, T):
    t3, td = sl("m_droga", "three"), sl("m_droga", "drive")
    # szpulka z opony przy domu, trzy cele coraz dalej
    S0 = (250, 500)
    G = ((520, 330), (850, 470), (1220, 240))
    A.kadr(st, t, T, "PP", na=(480, 380), do=(790, 360), ruch_="panorama", seed=28, od=0.2, przez=2.9, wejscie=(-60, 20, 0.9))
    z_gory(st, mapa(1900, 1060, papier=(214, 203, 166), las=(140, 160, 142), seed=2131), 760, 380, w=2000)
    p = 0.80
    W.rz(st, t, "miarka", miarka(), 660, 640, w=820, p=p - 0.004, rot=-4, rodzaj="dekoracja")
    W.rz(st, t, "nożyce", RZ.nozyczki(170, 0.4), 1010, 660, h=150, p=p - 0.003, rot=70, rodzaj="dekoracja")
    W.rz(st, t, "poduszka na szpilki", szpilki(), 150, 230, w=110, p=p - 0.003, rodzaj="dekoracja")
    W.rz(st, t, "dom na mapie", domek_ikona(), S0[0] - 74, S0[1] + 10, w=74, p=p - 0.002)
    k1 = A.gladko(A.okno(t, -0.5, 0.95))
    k2 = A.gladko(A.okno(t, t3 - 0.15, t3 + 0.65))
    k3 = A.gladko(A.okno(t, t3 + 0.45, t3 + 1.5))
    g1 = (S0[0] + (G[0][0] - S0[0]) * k1, S0[1] + (G[0][1] - S0[1]) * k1 - 30 * math.sin(math.pi * k1))
    pts = [S0, g1]
    if k2 > 0:
        pts.append((g1[0] + (G[1][0] - g1[0]) * k2, g1[1] + (G[1][1] - g1[1]) * k2 + 40 * math.sin(math.pi * k2)))
    if k3 > 0:
        a = pts[-1]
        pts.append((a[0] + (G[2][0] - a[0]) * k3, a[1] + (G[2][1] - a[1]) * k3 - 40 * math.sin(math.pi * k3)))
    dl = sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:]))
    nap = A.gladko(A.okno(t, td - 0.12, td + 0.04))
    drg = 13 * math.sin((t - td) * 58) * math.exp(-3.4 * (t - td)) if t > td else 0.0
    tasma_nici(st, t, pts, 20 * (1 - nap) + 3 * math.sin(t * 5) * (1 - nap), p, drg)
    W.opona(st, t, "szpulka z opony", S0[0], S0[1], 116, p=p + 0.002, rot=dl * 0.9, felga="pelna")
    for i, q in enumerate(pts[1:]):
        rusza = (k1, k2, k3)[i] < 1
        W.gwiazda(st, t, f"gwiazda na nici {i + 1}", q[0], q[1], 84 + 6 * A.puls(t, td, 0.05, 0.05, 0.25), p=p + 0.004 + 0.001 * i, rot=(200 * (k1, k2, k3)[i] if rusza else 0) + 6 * math.sin(t * 3 + i))
    W.swiatlo(st, w, t, dim=1.04, extra=(1.03, 1.0, 0.94))


def trasa(u):
    """Długa trasa przez mapę (u 0..1)."""
    x = 150 + 1600 * u
    return x, 400 + 150 * math.sin(u * 7.5 + 0.4) * (0.5 + 0.6 * u) - 60 * u


def s_m_guma(st, w, t, T):
    tl, tb = sl("m_guma", "longer"), sl("m_guma", "behind")
    u = 0.05 + 0.90 * W.clamp(t / (T - 1.0)) ** 1.02
    x, y = trasa(u)
    kon = trasa(1.0)
    q = A.gladko(A.okno(t, tb, tb + 0.9))
    A.kadr(st, t, T, "Z", na=(x + 40 + (kon[0] - 150 - x - 40) * q, y - 8 + 40 * q), ruch_="odjazd", seed=32, drift=0.5)
    z_gory(st, mapa(2100, 1000, papier=(226, 188, 136), las=(150, 146, 100), woda=(134, 146, 150), drogi=(170, 118, 84), seed=2135), 920, 380, w=2300, stol=(80, 62, 52))
    p = 0.80
    # trasa rośnie przed kółkiem: jasna droga z przerywaną linią
    ro = 0.16 + 0.16 * W.clamp(t / tl) + 0.68 * A.gladko(A.okno(t, tl - 0.1, tl + 2.0))
    n = 90
    pts = [trasa(i / n * ro) for i in range(n + 1)]
    W.nitka(st, t, "trasa", pts, p - 0.004, width=22, color=(246, 232, 200), alpha=1.0)
    W.nitka(st, t, "trasa", pts, p - 0.0036, width=3, color=(178, 126, 88), alpha=0.9)
    czubek = trasa(ro)
    # widelec wbity na końcu trasy
    if ro > 0.995 or t > tl + 1.9:
        kw = A.ruch(A.okno(t, tl + 1.95, tl + 2.2), 0.0, 0.08)
    else:
        kw = 0.0
    if kw > 0:
        W.rz(st, t, "widelec", RZ.sztuciec("widelec", 130), kon[0] + 6, kon[1] + 8 - 90 * (1 - kw), h=170, p=p + 0.006, anchor=(0.5, 0.0), rot=196 + 5 * math.sin((t - tl - 2.2) * 24) * math.exp(-4 * max(0, t - tl - 2.2)))
        W.rz(st, t, "talerz na końcu", RZ.talerz_stoi(120), kon[0] + 78, kon[1] + 34, w=96, p=p + 0.002, anchor=(0.5, 0.5))
    # okruszki jak po gumce i kółko, które chudnie
    N = 110
    pk = []
    for i in range(N):
        ui = 0.02 + 0.93 * i / N
        a = trasa(ui)
        c = (ui - 0.05) / 0.90 * (T - 1.0)
        if ui < u - 0.004:
            pk.append((a[0], a[1] + 4, c))
    okruszki(st, t, pk, p, d=16, seed=7)
    chd = W.clamp((u - 0.05) / 0.9)
    d = 118 - 74 * chd
    W.opona(st, t, "czarne kółko", x, y - d * 0.30, d, p=p + 0.004, droga=1600 * u * 1.15, zuzycie=0.75 * chd, felga="szprychy" if d > 70 else "pusta")
    st.put(W.J.glow(), 1300, 200, p + 0.01, w=2200, anchor=(0.5, 0.5), mode="add", alpha=0.16, shadow=None, tint=(1.0, 0.72, 0.42))
    W.swiatlo(st, w, t, dim=1.0, extra=(1.06, 0.98, 0.88))


# ---------- 70 ----------

def _ark(m):
    """Arkusz mebla z klocków (niektóre klocki zwracają też powierzchnie)."""
    return m[0] if isinstance(m, tuple) else m


@KL.klocek
def stempel(seed=2141):
    """Pieczątka kartografa: drewniana rączka, a guma pod spodem to mała opona."""
    w, h = 90, 110
    return KL.sklej(w, h, [(KL.M(KL.E(45, 22, 17, 18), KL.R(36, 28, 54, 70)), (176, 118, 74), dict(edge=2, shade=0.2)), (KL.R(14, 66, 76, 82), (140, 92, 58), dict(edge=1)), (KL.M(KL.E(45, 92, 38, 14)), (52, 48, 50), dict(edge=2))] + [(KL.R(12 + i * 11, 88, 17 + i * 11, 101), (30, 28, 30), dict(cien=0.0)) for i in range(6)], seed)


@KL.klocek
def lupa(seed=2143):
    w, h = 120, 170
    im = KL.sklej(w, h, [(KL.R(52, 100, 68, 166), (96, 66, 46), dict(edge=2)), (KL.E(60, 56, 50, 50), (150, 150, 146), dict(edge=2)), (KL.E(60, 56, 40, 40), (206, 226, 230), dict(edge=1, kind="gladki"))], seed)
    return im


@KL.klocek
def metka(seed=2145):
    """Metka na sznurku: kreski kodu, bez ceny."""
    w, h = 110, 70
    parts = [(KL.P([(4, 35), (24, 8), (106, 8), (106, 62), (24, 62)]), (246, 236, 208), dict(edge=2)), (KL.E(22, 35, 5, 5), (150, 60, 48), dict(cien=0.0))]
    x = 40
    for ww in (4, 2, 6, 3, 2, 5, 3, 6, 2):
        parts.append((KL.R(x, 18, x + ww, 52), (56, 48, 46), dict(cien=0.0)))
        x += ww + 3
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def plaskowyz_mini(seed=2147):
    """Papierowy płaskowyż wyrastający z mapy: trzy warstwice i maleńki dom."""
    w, h = 360, 110
    return KL.sklej(w, h, [(KL.P([(4, h - 2), (40, 70), (110, 58), (250, 58), (322, 72), (w - 4, h - 2)]), (150, 172, 130), dict(edge=2)), (KL.P([(50, h - 26), (86, 50), (140, 40), (236, 40), (290, 54), (316, h - 26)]), (166, 186, 142), dict(edge=2)), (KL.P([(96, h - 48), (122, 30), (240, 30), (268, h - 48)]), (184, 200, 156), dict(edge=2)),
                           (KL.R(196, 14, 250, 32), (128, 120, 110), dict(edge=1)), (KL.R(190, 8, 256, 16), (92, 84, 80), dict(edge=1)), (KL.R(204, 18, 222, 28), (246, 206, 126), dict(cien=0.0))], seed)


def s_t_towar(st, w, t, T):
    tc, tp = sl("t_towar", "customer"), sl("t_towar", "pinned")
    A.kadr(st, t, T, "Z", na=(640, 410), ruch_="dojazd", seed=70, wejscie=(-50, 0, 0.9), wstrzas=[(tp, 8)])
    W.wnetrze(st, (196, 206, 202), wzor="gladka", gzyms=(-20, (130, 150, 144)), cokol=(570, (130, 150, 144)), podl=("kafle", (190, 200, 196), (172, 184, 180)), seed=2149)
    W.deko(st, "szafa z mapami", _ark(KL.szafka(260, 300, (130, 150, 144), seed=2151)), 930, 300, h=300, napisy=False)
    W.deko(st, "mapa na ścianie", KL.rama(230, 170, (110, 126, 122), "mapa", seed=2153), 860, 110, h=150, napisy=False)
    W.lampa(st, t, 650, KL.lampa("stozek", (226, 236, 232)), h=110, y=-10, swiatlo_=(0.86, 0.96, 1.0), alpha=0.32, w_swiatla=620)
    # tor małego Brasa: niesiony za fartuch, stawiany, potem przypięty i uniesiony o włos
    pl = (694, 486)
    niesie = A.gladko(A.okno(t, -0.3, tc - 0.05))
    bx = 640 + (pl[0] - 640) * niesie
    by = 440 - 30 * math.sin(math.pi * W.clamp(niesie)) + (pl[1] - 440) * niesie
    wisi = 1 - A.okno(t, tc - 0.06, tc)
    # kartograf za stołem
    kt = A.gladko(A.okno(t, tc + 0.12, tc + 0.45))
    zaw = A.gladko(A.okno(t, tc + 0.25, tc + 0.6)) * (1 - A.gladko(A.okno(t, tc + 0.95, tc + 1.2)))
    zam = A.puls(t, tp - 0.42, 0.26, 0.05, 0.1)
    pch = A.gladko(A.okno(t, tp - 0.5, tp - 0.2)) * (1 - A.gladko(A.okno(t, tp + 0.35, tp + 0.75)))
    ap = (pl[0] - 2, pl[1] - 58)  # pinezka w fartuchu
    def cel(s):  # noqa: E306
        sx, sy = s["bark_przod"]
        a = (bx - 8, by - 78) if t < tc + 0.1 else (sx + 60, sy + 96)
        if t >= tc + 0.1:
            a0 = (bx - 8, by - 78)
            a = (a0[0] + (a[0] - a0[0]) * kt, a0[1] + (a[1] - a0[1]) * kt)
            m = (pl[0] - 44, pl[1] - 92)
            a = (a[0] + (m[0] - a[0]) * zaw, a[1] + (m[1] - a[1]) * zaw)
            q = (ap[0] - 6 - 30 * zam, ap[1] - 30 - 34 * zam)
            a = (a[0] + (q[0] - a[0]) * pch, a[1] + (q[1] - a[1]) * pch)
        return a
    szk = K.lalka(st, t, "kartograf", "kartograf", 530, h=400, przod=cel, tyl=16, lean=6 + 3 * niesie, kiwa=8 + 5 * pch, mina=[(0.0, "neutral"), (tp + 0.2, "radosc")])
    stol_z_mapa(st, t, mapa(1500, 620, papier=(226, 230, 222), las=(147, 171, 162), woda=(150, 186, 196), drogi=(170, 140, 120), seed=2155), y=500, wys=124, front=(120, 140, 134))
    W.rz(st, t, "płaskowyż", plaskowyz_mini(), 716, 562, w=330, p=W.P_PRZOD + 0.002)
    p = W.P_PRZOD + 0.006
    W.rz(st, t, "lupa", lupa(), 410, 606, h=104, p=p, rot=64)
    W.rz(st, t, "stempel z opony", stempel(), 520, 606, h=88, p=p)
    for i in range(4):
        pinezka(st, t, 900 + 30 * i, 590 + 4 * (i % 2), h=34, p=p, rot=8 * (i - 1), nazwa=f"pinezka w rzędzie {i + 1}")
    # mały Bras z rondlem: miesza cały czas
    unos = 7 * A.gladko(A.okno(t, tp + 0.9, tp + 1.3))
    kop = 14 * math.sin(t * 9) * (wisi + 0.6 * (unos > 0))
    rot_ = 10 * math.sin(t * 5) * wisi
    K.RZEDY["na_mapie"] = W.P_PRZOD + 0.004
    mb = K.lalka(st, t, "mały Bras", "bras", bx, h=150, y=by - unos, rzad="na_mapie", lean=rot_ + 3 * math.sin(t * 6) * (unos > 0), przod=W.krag(t, bx + 26, by - unos - 84, 7, 3, 9.0), tyl=(lambda s: (s["bark_tyl"][0] + 34, s["bark_tyl"][1] + 32)), mina=[(0.0, "zdziwienie"), (tc, "neutral"), (tp, "strach"), (tp + 0.9, "neutral")], kiwa=4)
    rx, ry = mb["tyl"]["dlon"]
    W.rz(st, t, "rondelek", RZ.rondel(230, 80), rx + 8, ry + 8, w=62, p=W.P_PRZOD + 0.0052, anchor=(0.62, 0.5), z=0.1)
    mx, my = mb["przod"]["dlon"]
    W.rz(st, t, "mała chochla", RZ.chochla(200), mx, my, h=46, p=W.P_PRZOD + 0.005, anchor=(0.5, 0.15), rot=-10)
    km = A.gladko(A.okno(t, tc + 0.3, tc + 0.62))
    if km > 0:
        ax, ay = pl[0] - 30, pl[1] - 74 - unos
        sw = 14 * math.sin((t - tc - 0.6) * 8) * math.exp(-1.6 * max(0, t - tc - 0.6))
        W.nitka(st, t, "sznurek metki", [(bx - 8, by - 96 - unos), (ax, ay)], W.P_PRZOD + 0.0056, width=1.8, color=(150, 60, 48))
        W.rz(st, t, "metka", metka(), ax, ay, w=62 * km, p=W.P_PRZOD + 0.0058, anchor=(0.2, 0.5), rot=100 + sw)
    if t > tp - 0.45:
        wb = t >= tp
        hx, hy = szk["przod"]["dlon"]
        X, Y = (ap[0], ap[1] - unos) if wb else (hx + 6, hy + 30)
        pinezka(st, t, X, Y, h=40, p=W.P_PRZOD + 0.0066, rot=6 + (10 * math.sin((t - tp) * 34) * math.exp(-6 * (t - tp)) if wb else 0), nazwa="pinezka w fartuchu")
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.05, extra=(0.98, 1.01, 1.03))


# ---------- 77 ----------

@KL.klocek
def gora(seed=2161):
    """Góra z papieru mapy: zbocza w warstwicach, drogi i lasek z mapy przechodzą na nią."""
    w, h = 760, 460
    P_ = lambda s: [(w / 2 + (x - w / 2) * s, h - (h - y) * s) for x, y in ((4, h), (90, 330), (170, 250), (250, 120), (320, 66), (450, 66), (520, 130), (590, 240), (680, 330), (w - 4, h))]  # noqa: E731
    parts = [(KL.P(P_(1.0)), (128, 156, 100), dict(edge=3, shade=0.18)), (KL.P([(250, 120), (320, 66), (450, 66), (520, 130), (560, 190), (470, 160), (390, 210), (310, 160), (226, 186)]), (190, 176, 128), dict(edge=2)), (KL.P([(320, 66), (450, 66), (486, 98), (420, 104), (386, 128), (340, 100), (292, 90)]), (226, 214, 176), dict(edge=2))]
    parts += [(KL.L([(380, 104), (430, 170), (350, 230), (450, 300), (330, 370), (420, h - 2)], 12), (236, 222, 180), dict(edge=1))]
    r = KL.random.Random(seed)
    for x, y in ((180, 330), (560, 300), (620, 380), (120, 400), (250, 270)):
        parts.append((KL.M(*[KL.E(x + r.uniform(-30, 30), y + r.uniform(-12, 12), r.uniform(14, 26), r.uniform(10, 16)) for _ in range(4)]), (94, 128, 82), dict(edge=1, cien=0.25)))
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def fala(d=300, seed=2163):
    """Papierowy łuk echa."""
    w, h = d, int(d * 0.5)
    pts = [(w / 2 + (w / 2 - 8) * math.cos(a), h - 4 + (h - 12) * math.sin(a)) for a in [math.pi + math.pi * i / 24 for i in range(25)]]
    return KL.sklej(w, h, [(KL.L(pts, 9), (250, 240, 214), dict(edge=1))], seed)


def s_mia_gora(st, w, t, T):
    tr, tm, tp = sl("mia_gora", "resign"), sl("mia_gora", "mountain"), sl("mia_gora", "map")
    A.kadr(st, t, T, "PP", na=(660, 392), ruch_="odjazd", seed=77, wejscie=(0, 40, 1.0), wstrzas=[(tm, 7)])
    W.niebo_barwy(st, (181, 211, 226), (246, 230, 190), chmury=(252, 246, 230), t=t, seed=2165)
    W.pas(st, 450, P.gory, (170, 186, 150), amp=70, faza=0.7, okresy=1.3, trawa=False, seed=2167)
    W.pas(st, 500, P.droga, (150, 172, 124), amp=46, faza=2.6, okresy=1.0, trawa=False, seed=2169)
    # mapa jak ziemia: papier z drogami leży aż po dolinę
    img = mapa(1900, 700, papier=(236, 218, 170), las=(140, 164, 108), seed=2171)
    st.put(KL.spr("mapa jak ziemia", img, crop=False, pad=0), 640, 540, W.P_LALKI - 0.05, w=2300, anchor=(0.5, 0.0), sy=0.3, shadow=(0, -3, 6, 0.35))
    # góra wypiętrza się od pierwszej klatki
    ro = 0.34 + 0.66 * A.ruch(A.okno(t, -0.3, 1.5), 0.0, 0.05)
    wz = A.puls(t, tp - 0.05, 0.3, 0.1, 0.35)
    odd = 1 + 0.012 * math.sin(t * 2.0)
    H = 400 * ro * odd * (1 + 0.05 * A.puls(t, tp - 0.45, 0.3, 0.05, 0.1) - 0.10 * wz)
    gx, gy = 780, 664
    drz = 2.5 * math.sin(t * 40) * (t < 1.2)
    img = gora()
    pg = W.P_LALKI - 0.03
    W.rz(st, t, "góra", img, gx + drz, gy, w=660 * (1 + 0.04 * wz), p=pg, sy=H / (660 * 460 / 760), rodzaj="dekoracja", crop=False)
    v = lambda u, q: (gx + (u - 0.5) * 660, gy - H * (1 - q))  # noqa: E731 — punkt na górze (ułamki arkusza)
    dx, dy = v(0.5, 0.15)
    hop = 16 * math.sin(math.pi * A.okno(t, tp + 0.12, tp + 0.5))
    W.rz(st, t, "dom na szczycie", RZ.dom(560, 190), dx, dy + 6 - hop, w=190, p=pg + 0.002, rot=3 * math.sin(t * 9) * (hop > 0.5), rodzaj="dekoracja")
    # oczy góry: otwarte, potem przymknięte z rezygnacją
    zam = t > tp - 0.4 and t < tp + 0.7
    for s in (-1, 1):
        ex, ey = v(0.5 + 0.055 * s, 0.33)
        W.rz(st, t, f"oko góry {s}", W.kropla((60, 48, 40)), ex - 5, ey, h=17 if not zam else 4, p=pg + 0.003, anchor=(0.5, 0.5))
    # ramię góry (droga z mapy) podaje wypowiedzenie
    pod = A.gladko(A.okno(t, tr - 0.35, tr + 0.35))
    wzi = A.gladko(A.okno(t, tr + 1.0, tr + 1.35))
    kl = (430, 470)
    b0 = v(0.2, 0.52)
    dl = (b0[0] + (kl[0] + 46 - b0[0]) * pod * (1 - 0.75 * wzi), b0[1] + (kl[1] + 6 - b0[1]) * pod * (1 - 0.75 * wzi) + 30 * wzi)
    if pod > 0:
        sr = ((b0[0] + dl[0]) / 2, (b0[1] + dl[1]) / 2 + 30)
        lin = [((1 - u) ** 2 * b0[0] + 2 * u * (1 - u) * sr[0] + u * u * dl[0], (1 - u) ** 2 * b0[1] + 2 * u * (1 - u) * sr[1] + u * u * dl[1]) for u in [i / 12 for i in range(13)]]
        W.nitka(st, t, "ramię góry", lin, pg + 0.004, width=17, color=(214, 198, 150), alpha=1.0)
        W.rz(st, t, "dłoń góry", W.kropla((214, 198, 150)), dl[0], dl[1], h=26, p=pg + 0.0045, anchor=(0.5, 0.5))
    # kartograf: bierze, czyta, przybija do zbocza
    cel_k = v(0.33, 0.62)
    kr = A.chod(t, (tr + 1.6, 330), (tm - 0.3, 562), (T, 564))
    zamach = A.puls(t, tm - 0.4, 0.25, 0.04, 0.08)
    prz = A.gladko(A.okno(t, tm - 0.6, tm - 0.25))
    odj = A.gladko(A.okno(t, tm + 0.5, tm + 0.9))
    siega = A.gladko(A.okno(t, tr + 0.5, tr + 1.0))
    def cel(s):  # noqa: E306
        sx, sy = s["bark_przod"]
        a = (sx + 34, sy + 60)
        a = (a[0] + (kl[0] - 16 - a[0]) * siega * (1 - wzi) + 30 * wzi, a[1] + (kl[1] - a[1]) * siega * (1 - wzi) - 30 * wzi)
        q = (cel_k[0] - 8 - 40 * zamach, cel_k[1] - 34 - 12 * zamach)
        a = (a[0] + (q[0] - a[0]) * prz, a[1] + (q[1] - a[1]) * prz)
        return a[0] + (sx + 26 - a[0]) * odj, a[1] + (sy + 84 - a[1]) * odj
    szk = K.lalka(st, t, "kartograf", "kartograf", kr["x"], h=316, hop=kr["hop"], lean=kr["lean"] + 6 * prz * (1 - odj), przod=cel, tyl=18, kiwa=8 * wzi * (1 - prz) - 6 * odj, mina=[(0.0, "zdziwienie"), (tr + 1.4, "neutral"), (tm + 0.2, "radosc")])
    kart = RZ.kartka(150, 120, linie=(("I RESIGN", 0.42, 30, (150, 48, 40), 900),), pasy=0)
    if t < tm:
        if t < tr + 1.0:
            kx, ky = dl[0] - 6, dl[1] - 4
        else:
            hx, hy = szk["przod"]["dlon"]
            m = A.gladko(A.okno(t, tr + 1.0, tr + 1.2))
            kx, ky = dl[0] - 6 + (hx + 12 - dl[0] + 6) * m, dl[1] - 4 + (hy - 4 - dl[1] + 4) * m
        if pod > 0.02:
            W.rz(st, t, "wypowiedzenie", kart, kx, ky, w=112 * min(1.0, 0.3 + pod), p=szk["p"] + 0.003, anchor=(0.5, 0.5), rot=-6 + 4 * math.sin(t * 4), napisy=t > tr + 1.4 and t < tm - 0.7)
    else:
        W.rz(st, t, "wypowiedzenie", kart, cel_k[0] + 26, cel_k[1] + 24, w=112, p=pg + 0.006, anchor=(0.5, 0.5), rot=-4 + 5 * math.sin((t - tm) * 14) * math.exp(-4 * (t - tm)))
        pinezka(st, t, cel_k[0] + 22, cel_k[1] - 8, h=40, p=pg + 0.008, rot=12)
        for i in range(3):  # echo pinezki idzie po dolinie
            q = W.clamp((t - tm - 0.1 - 0.35 * i) / 1.6) if t < tp else W.clamp((t - tp - 0.35 - 0.3 * i) / 1.6)
            if 0 < q < 1:
                W.rz(st, t, f"echo {i + 1}", fala(), cel_k[0] + 22, cel_k[1] + 20, w=120 + 900 * q, p=P.droga + 0.01, alpha=0.6 * (1 - q), rodzaj="dekoracja")
    W.rz(st, t, "stempel z opony", stempel(), 212, 690, h=104, p=W.P_LALKI + 0.004)
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.05, extra=(1.04, 1.0, 0.93))


K.RZEDY["na_mapie"] = W.P_PRZOD + 0.004
