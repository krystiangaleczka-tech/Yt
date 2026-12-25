"""Pokój księgowego nocą: zielona lampa, fotel z opon, rachunek długi jak dywan i strzałka, która nie zatrzymuje się na biurku."""
import math

import rzeczy as RZ
import wspolne as W
from trakt import klab
from wspolne import A, K, KL, sl


@KL.klocek
def fotel_opona(seed=3301):
    """Fotel księgowego: oparcie z opony, siedzisko z drugiej, nóżka na kółkach."""
    w, h = 260, 340
    op = RZ.opona(240, "pusta")
    im = KL.sklej(w, h, [(KL.E(130, 116, 74, 74), (92, 122, 96), dict(edge=2, shade=0.12)), (KL.R(122, 262, 138, 316), (90, 92, 94), dict(edge=1)), (KL.P([(60, 330), (130, 306), (200, 330), (200, 338), (60, 338)]), (90, 92, 94), dict(edge=1))], seed)
    im.alpha_composite(op.resize((226, 226), KL.Image.LANCZOS), (17, 3))
    im.alpha_composite(RZ.opona_lezy(230, 80, siedzisko=(92, 122, 96)), (15, 200))
    return im


@KL.klocek
def pas_rachunku(w=600, pion=False, seed=3303):
    """Kawałek rachunku-dywanu: kremowa taśma z rządkami pozycji i kwot."""
    h = 84
    im = KL.sklej(w, h, [(KL.R(0, 4, w, h - 4), (244, 236, 214), dict(edge=2, kind="gladki"))], seed)

    def rys(d):
        r = KL.random.Random(seed)
        for x in range(16, w - 30, 26):
            d.line([(x, 14), (x, 14 + r.uniform(20, 34))], fill=(150, 138, 120, 255), width=5)
            d.line([(x, 58), (x, 72)], fill=(178, 60, 44, 255), width=6)
    return KL.warstwa(im, rys)


@KL.klocek
def zwoj_rachunku(i=0, seed=3305):
    """Jeden zwój rachunku wokół lalki."""
    w, h = 190, 46
    im = KL.sklej(w, h, [(KL.P([(4, 12), (60, 4), (130, 4), (186, 12), (182, 38), (130, 43), (60, 43), (8, 38)]), KL.sh((244, 236, 214), 1.0 - 0.04 * (i % 2)), dict(edge=2, shade=0.2))], seed + i)
    return KL.warstwa(im, lambda d: [d.line([(x, 12 + 2 * math.sin(x)), (x, 32)], fill=((150, 138, 120, 255) if (x // 14) % 4 else (178, 60, 44, 255)), width=4) for x in range(22, 172, 14)])


@KL.klocek
def maszyna_liczaca(seed=3307):
    w, h = 120, 90
    return KL.sklej(w, h, [(KL.P([(14, 34), (106, 34), (118, 86), (2, 86)]), (104, 122, 108), dict(edge=2, shade=0.14)), (KL.R(26, 12, 94, 40), (70, 82, 76), dict(edge=2)), (KL.R(34, 4, 86, 20), (244, 238, 222), dict(edge=1))] + [(KL.E(28 + 16 * i, 52 + 14 * j, 5, 4), (240, 230, 206), dict(cien=0.2)) for i in range(5) for j in range(2)], seed)


def pokoj(st, t, drzwi_x=230, seed=3309):
    DR = (drzwi_x - 100, 166, drzwi_x + 100, 604)
    W.wnetrze(st, (52, 74, 64), wzor="pasy", wzor_kolor=(46, 67, 57), gzyms=(-20, (112, 86, 58)), boaz=(476, (106, 82, 56), "plyciny"), cokol=(572, (84, 64, 46)), drzwi_=[DR], opaska=(120, 92, 62), podl=("deski", (112, 88, 64)), seed=seed)
    st.put(KL.spr("jasny korytarz", W.skl(210, 450, [(KL.R(0, 0, 210, 450), (236, 214, 160), dict(kind="gladki"))], 3311)), drzwi_x, 160, W.P_KOR, w=210, anchor=(0.5, 0.0), shadow=None)
    W.plama_swiatla(st, drzwi_x + 30, 640, 420, 90, kolor=(255, 230, 170), alpha=0.4)
    return DR


def s_kasa_rachunek(st, w, t, T):
    tc, tb = sl("kasa_rachunek", "company"), sl("kasa_rachunek", "bill")
    A.kadr(st, t, T, "PS", na=(640, 430), ruch_="dojazd", seed=59, wejscie=(-50, 0, 0.9))
    pokoj(st, t)
    W.deko(st, "szafa z segregatorami", KL.szafka(200, 340, (104, 122, 108), szuflady=4, seed=3313)[0], 1080, 262, h=320, napisy=False)
    W.deko(st, "wykres na ścianie", KL.rama(230, 170, (150, 116, 74), "wykres", seed=3315), 560, 110, h=150, napisy=False)
    W.rz(st, t, "biurko", KL.biurko(460, 230, (138, 104, 72), "szuflady", seed=3317)[0], 940, 700, w=330, p=W.P_LALKI - 0.02, rodzaj="mebel")
    W.rz(st, t, "lampka", KL.lampka(150, (70, 122, 86), seed=3319), 1024, 546, h=118, p=W.P_LALKI - 0.018)
    W.poswiata(st, 1000, 470, 460, W.P_LALKI - 0.016, 0.4, (0.8, 1.0, 0.7))
    W.rz(st, t, "maszyna licząca", maszyna_liczaca(), 878, 546, w=92, p=W.P_LALKI - 0.018)
    # księgowy w fotelu z opon
    kx = 700
    W.rz(st, t, "fotel z opon", fotel_opona(), kx, 704, h=350, p=W.P_LALKI - 0.008, rodzaj="mebel")
    lap = A.gladko(A.okno(t, tc - 0.4, tc))
    ow = W.clamp((t - tb + 0.55) / 0.95)
    kon = A.gladko(A.okno(t, -0.6, tc - 0.05))
    front = 90 + (kx - 62 - 90) * kon
    fal = lambda x: 684 - 7 * math.sin(x * 0.026 - t * 7) * (1 - A.okno(t, tb, tb + 0.6)) - 3  # noqa: E731
    szk = K.lalka(st, t, "księgowy", "ksiegowy", kx, h=344, y=W.y_siedzi("ksiegowy", 344, 622), siedzi=True, flip=-1, przod=(lambda s: (s["bark_przod"][0] - 46 + (kx - 74 - s["bark_przod"][0] + 46) * lap, s["bark_przod"][1] + 74 + (548 - s["bark_przod"][1] - 74) * lap)), tyl=(lambda s: (s["bark_tyl"][0] - 34 - 20 * lap, s["bark_tyl"][1] + 82 - 14 * lap)), kiwa=6 + 7 * lap * (1 - ow) - 10 * ow, lean=-4 * lap * (1 - ow), mina=[(0.0, "neutral"), (0.8, "zdziwienie"), (tc + 0.4, "strach"), (tb + 0.3, "zdziwienie")])
    # rachunek jak dywan: wjeżdża z korytarza przez drzwi i całą podłogę
    p = W.P_LALKI + 0.006
    n = 26
    x0 = 150
    pts = [(x0 - 260 + (front - x0 + 260) * i / n, fal(x0 - 260 + (front - x0 + 260) * i / n)) for i in range(n + 1)]
    ciagnie = 420 * ow
    W.nitka(st, t, "rachunek dywan", [(x, y + 14) for x, y in pts], p, width=48, color=(196, 184, 158), alpha=1.0)
    W.nitka(st, t, "rachunek dywan", pts, p + 0.0002, width=44, color=(244, 236, 214), alpha=1.0)
    sk = (front + ciagnie) % 26
    for i in range(int((front + 120) / 26) + 1):
        x = -120 + 26 * i + sk
        if x < front - 8:
            y = fal(x)
            W.nitka(st, t, "rachunek dywan", [(x, y - 16), (x, y + 2)], p + 0.0004, width=4, color=(150, 138, 120), alpha=1.0)
            W.nitka(st, t, "rachunek dywan", [(x, y + 9), (x, y + 17)], p + 0.0004, width=5, color=(178, 60, 44), alpha=1.0)
    if lap > 0:  # koniec rachunku w dłoni księgowego
        hx, hy = szk["przod"]["dlon"]
        g = (front, fal(front))
        k_ = lap
        kr = [(g[0], g[1]), (g[0] + 30 * k_, g[1] - 60 * k_), (g[0] + (hx - g[0]) * k_, g[1] + (hy - g[1]) * k_)]
        W.nitka(st, t, "rachunek dywan", kr, p + 0.0006, width=40, color=(244, 236, 214), alpha=1.0)
        W.rz(st, t, "nagłówek rachunku", naglowek(), kr[-1][0] - 26 * ow, kr[-1][1] + 6 + 34 * ow, w=92, p=szk["p"] + 0.0145, anchor=(0.5, 0.5), rot=-6 + 3 * math.sin(t * 5), alpha=min(1.0, lap * 3))
    for i in range(5):  # owija go po szyję
        k = A.ruch(W.clamp(ow * 5 - i), 0.0, 0.1)
        if k > 0:
            W.rz(st, t, f"zwój {i + 1}", zwoj_rachunku(i), kx - 4 + (5 if i % 2 else -5) - 160 * (1 - k), 652 - 31 * i + 46 * (1 - k), w=164 - 5 * i, p=szk["p"] + 0.015 + 0.0004 * i, anchor=(0.5, 0.5), rot=(3, -4, 2, -3, 4)[i] + 40 * (1 - k))
    W.rampa(st)
    st.spot = (760, 520, W.P_LALKI, 520, 0.4)
    W.swiatlo(st, w, t, dim=1.08, extra=(0.98, 1.03, 0.92))


@KL.klocek
def naglowek(seed=3321):
    im = KL.sklej(150, 90, [(KL.R(3, 3, 147, 87), (250, 244, 226), dict(edge=2, kind="gladki")), (KL.R(16, 56, 134, 61), (160, 148, 130), dict(cien=0.0)), (KL.R(16, 68, 104, 73), (160, 148, 130), dict(cien=0.0))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (75, 30), "BILL", 38, (178, 60, 44), waga=900))


@KL.klocek
def grot(seed=3331):
    return KL.sklej(90, 90, [(KL.P([(45, 86), (6, 30), (30, 34), (30, 4), (60, 4), (60, 34), (84, 30)]), (192, 57, 43), dict(edge=2, shade=0.1))], seed)


@KL.klocek
def dziura(seed=3333):
    w, h = 170, 60
    r = KL.random.Random(seed)
    pts = [(w / 2 + (w / 2 - 6) * math.cos(a) * r.uniform(0.7, 1.0), h / 2 + (h / 2 - 4) * math.sin(a) * r.uniform(0.7, 1.0)) for a in [i * math.pi / 9 for i in range(18)]]
    return KL.sklej(w, h, [(KL.P(pts), (26, 20, 18), dict(edge=1, cien=0.0))], seed)


@KL.klocek
def drzazga(i=0, seed=3335):
    return KL.sklej(50, 18, [(KL.P([(2, 9), (18, 3), (48, 7), (30, 15)]), KL.sh((150, 114, 78), 0.9 + 0.12 * i), dict(edge=1))], seed + i)


def s_kasa_strata(st, w, t, T):
    t15, t11 = sl("kasa_strata", "fifteen"), sl("kasa_strata", "2011")
    cy = A.tor(t, (0.0, 330), (t15 - 0.1, 420), (t15 + 0.5, 440), (t11 - 0.3, 452), (t11 + 0.3, 486), (T, 490))
    A.kadr(st, t, T, "Z", na=(640, cy), ruch_="dojazd", seed=60, wejscie=(0, -30, 0.7), wstrzas=[(t15, 9), (t11, 12)])
    pokoj(st, t, drzwi_x=150)
    W.deko(st, "szafa z segregatorami", KL.szafka(200, 340, (104, 122, 108), szuflady=4, seed=3313)[0], 1010, 262, h=320, napisy=False)
    # wykres na nitkach: siatka i czerwona linia, która zjeżdża w dół
    W.rz(st, t, "tablica wykresu", siatka(), 560, 150, w=400, p=W.P_SC + 0.012, anchor=(0.5, 0.0), rot=0.6 * math.sin(t * 1.4), rodzaj="dekoracja")
    for s in (-1, 1):
        W.nitka(st, t, "nitki wykresu", [(560 + s * 160, -120), (560 + s * 170, 156)], W.P_SC + 0.011, width=2.4, color=(214, 200, 166))
    bx, by = 640, 548  # miejsce przebicia blatu
    fy = 668  # podłoga
    TR = [(400, 196), (450, 226), (486, 214), (536, 276), (572, 262), (612, 356), (bx, by)]
    k1 = W.clamp(t / t15) ** 1.35 * 0.86 + 0.14
    L = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(TR, TR[1:])]
    s_ = sum(L) * min(1.0, k1)
    lin = [TR[0]]
    for a, b, l in zip(TR, TR[1:], L):
        if s_ <= 0:
            break
        f = min(1.0, s_ / l)
        lin.append((a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f))
        s_ -= l
    # pod blatem: strzałka tkwi, drży i na „2011” idzie w podłogę
    k2 = A.okno(t, t15, t15 + 0.10)
    k3 = A.okno(t, t11 - 0.10, t11 + 0.04) ** 1.6
    czub = lin[-1]
    if t >= t15:
        czub = (bx + 6 * k2, by + 58 * k2 + (fy + 34 - by - 58) * k3 + 2.5 * math.sin(t * 40) * math.exp(-5 * (t - t15)))
    P0 = W.P_LALKI + 0.004
    # biurko z przebitym blatem, za nim księgowy w fotelu z opon
    kx = 852
    W.rz(st, t, "fotel z opon", fotel_opona(), kx, 690, h=330, p=W.P_LALKI - 0.03, rodzaj="mebel")
    sk = A.puls(t, t15, 0.05, 0.25, 0.3) + 1.2 * A.puls(t, t11, 0.05, 0.3, 0.4)
    K.lalka(st, t, "księgowy", "ksiegowy", kx, h=326, y=W.y_siedzi("ksiegowy", 326, 612), siedzi=True, flip=-1, glebia=-0.8, lift=14 * sk, lean=4 * sk, przod=(lambda s: (s["bark_przod"][0] - 40, s["bark_przod"][1] + 60 - 96 * W.clamp(sk))), tyl=(lambda s: (s["bark_tyl"][0] - 20, s["bark_tyl"][1] + 70 - 100 * W.clamp(sk))), kiwa=5 + 10 * A.okno(t, 0.3, t15) - 14 * W.clamp(sk), mina=[(0.0, "neutral"), (0.7, "zdziwienie"), (t15, "strach")])
    drg = 4 * math.sin((t - t15) * 34) * math.exp(-6 * max(0, t - t15)) * (t > t15)
    W.rz(st, t, "biurko metalowe", stolik_ks(), 640, 690 + drg * 0.3, w=440, p=W.P_LALKI, rodzaj="mebel", crop=False)
    W.rz(st, t, "lampka", KL.lampka(150, (70, 122, 86), seed=3319), 480, by + 2 + drg, h=108, p=W.P_LALKI + 0.002)
    W.poswiata(st, 490, 500, 380, W.P_LALKI + 0.003, 0.34, (0.8, 1.0, 0.7))
    if t >= t15:
        W.rz(st, t, "dziura w blacie", dziura(), bx, by + 3, w=84, p=W.P_LALKI + 0.0022, anchor=(0.5, 0.5), sy=0.5, rodzaj="rzecz")
        W.krople(st, t, t15, bx, by - 6, n=12, vx=170, vy=-300, kolor=(170, 130, 90), p=P0 + 0.004, d=(8, 16), dl=0.7, seed=4, nazwa="drzazgi")
    if t >= t11:
        W.rz(st, t, "dziura w podłodze", dziura(seed=3334), bx + 6, fy - 2, w=170, p=W.P.droga + 0.03, anchor=(0.5, 0.5), sy=0.7, rodzaj="rzecz")
        for i in range(12):
            r = KL.random.Random(80 + i)
            q = (t - t11 - 0.02 * i) / 1.35
            if 0 < q < 1:
                st.put(KL.spr("kłąb pyłu", klab((206, 190, 160))), bx + r.uniform(-150, 150) * q ** 0.6, fy - 6 - r.uniform(40, 190) * q ** 0.6, P0 + 0.005 + 0.0002 * i, w=46 + 120 * q ** 0.5, anchor=(0.5, 0.5), rot=r.uniform(0, 90), alpha=0.9 * (1 - q) ** 0.8, shadow=(1, 2, 3, 0.2))
    linia = lin if t < t15 else TR[:-1] + [(bx, by)]
    W.nitka(st, t, "linia strat", linia, W.P_LALKI + 0.0026, width=9, color=(192, 57, 43), alpha=1.0)
    if t >= t15:
        W.nitka(st, t, "linia strat", [(bx, by), (czub[0], czub[1] - 26)], W.P_LALKI - 0.002, width=9, color=(192, 57, 43), alpha=1.0)
    a = TR[-2] if len(lin) < 2 else lin[-2]
    kat = math.degrees(math.atan2(czub[0] - a[0], czub[1] - a[1])) if t < t15 else 0
    W.rz(st, t, "strzałka", grot(), czub[0], czub[1], w=52, p=W.P_LALKI + 0.0028 if t < t15 else W.P_LALKI + 0.0021, anchor=(0.5, 0.92), rot=-kat)
    # tabliczka z kwotą spada i zawisa na linii
    if t > t15 + 0.02:
        y = W.upadek(t, t15 + 0.02, 120, 402, dl=0.34, odb=0.07, dl_odb=0.2)
        W.rz(st, t, "tabliczka straty", RZ.tabliczka(260, 104, "−€15M", tlo=(246, 236, 212), kolor=(192, 57, 43), ramka=(110, 84, 60)), 702, y + 5 * math.sin((t - t15) * 9) * math.exp(-2 * (t - t15)), w=158, p=P0 + 0.003, anchor=(0.5, 0.5), rot=-5 + 5 * math.sin((t - t15) * 7) * math.exp(-1.5 * (t - t15)), napisy=t > t15 + 0.8)
        W.nitka(st, t, "nitka tabliczki", [(702, -120), (702, y - 30)], P0 + 0.002, width=2.4, color=(214, 200, 166))
    W.rampa(st)
    st.spot = (640, 480, W.P_LALKI, 460, 0.36)
    W.swiatlo(st, w, t, dim=1.08, extra=(0.98, 1.03, 0.92))


@KL.klocek
def siatka(seed=3341):
    w, h = 460, 300
    im = KL.sklej(w, h, [(KL.R(3, 3, w - 3, h - 3), (233, 224, 210), dict(edge=3, kind="gladki"))], seed)

    def rys(d):
        for x in range(30, w, 50):
            d.line([(x, 14), (x, h - 14)], fill=(190, 180, 160, 255), width=2)
        for y in range(30, h, 40):
            d.line([(14, y), (w - 14, y)], fill=(190, 180, 160, 255), width=2)
    return KL.warstwa(im, rys)


@KL.klocek
def stolik_ks(seed=3343):
    """Biurko na nogach: pod blatem widać podłogę (strzałka przelatuje na wylot)."""
    w, h = 460, 150
    k = (138, 104, 72)
    return KL.sklej(w, h, [(KL.R(16, 20, 40, h), KL.sh(k, 0.8), dict(edge=2)), (KL.R(w - 40, 20, w - 16, h), KL.sh(k, 0.8), dict(edge=2)), (KL.R(2, 2, w - 2, 26), KL.sh(k, 1.1), dict(edge=2))], seed)
