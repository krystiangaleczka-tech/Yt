"""Miejsce: frachtowiec na oceanie, plener (PLAN_MIEJSC: statek).

Znak rozpoznawczy: fale z listew. Paleta: granat i srebro fal w nocy, blady turkus w dzień, rdzawy kadłub.
Ujęcia: auto_morze (PO: cały statek na fali, skrzynie jadą po pokładzie, TO AMERICA), usa_rejs (PP: cztery miesiące, broda i gniazdo),
art_kod (PO: pudełko CODE BY IKEGAMI na dziobie).
"""
import math

import wspolne as W
from wspolne import A, K, KL, P, sl

MIEJSCE = "statek"
PLENER = True
RDZA, NADB = (150, 66, 52), (232, 226, 208)
FALE_NOC = ((58, 78, 120), (74, 98, 142), (92, 120, 162), (48, 64, 104))
FALE_DZIEN = ((120, 178, 184), (142, 198, 200), (166, 214, 212), (98, 158, 168))


@KL.klocek
def fala(kolor=(74, 98, 142), dl=230, amp=34, seed=7601):
    """Rząd fal wyciętych z listew (2760 × 190): grzbiety jak piła łagodnych łuków, jaśniejsza krawędź, słoje drewna."""
    w, h = 2760, 190
    n = int(w / dl)
    pts = [(0, h)]
    for i in range(n * 12 + 1):
        x = i * dl / 12
        f = (x % dl) / dl
        pts.append((x, amp + 6 - amp * (1 - abs(2 * f - 1)) ** 1.5))
    pts += [(w, h)]
    im = KL.sklej(w, h, [(KL.P(pts), KL.mix(kolor, (240, 246, 250), 0.55), dict(edge=2)), (KL.P([(x, min(h, y + 9)) if y < h else (x, h) for x, y in pts]), kolor, dict(edge=1, shade=0.12))], seed)

    def rys(d):
        for j in range(5):
            yy = [(x, y + 26 + 24 * j + 3 * math.sin(x / 90 + j)) for x, y in pts[1:-1]]
            d.line(yy, fill=KL.sh(kolor, 0.74 if j % 2 else 1.22) + (150,), width=3)
    return KL.warstwa(im, rys)


def fale(st, t, war, warstwy, v=60.0, rozst=0.0, przes=0.0):
    """warstwy: [(y, h, p, wariant barwy, prędkość ×, wysokość kołysania)]; v — bieg wody w lewo; rozst 0..1 — fale rozstępują się."""
    kol = FALE_NOC if war == "noc" else FALE_DZIEN
    for i, (y, h, p, k, vv, am) in enumerate(warstwy):
        amp = (22, 30, 38, 34)[k]
        dl = 230
        sk = h / 190
        x = -(((v * t + przes) * vv + 77 * i) % (dl * sk)) - 200
        yy = y + am * math.sin(t * 1.7 + i * 1.1) + 60 * rozst * (i % 2)
        st.put(KL.spr(f"fala {war} {k}", fala(kol[k], dl, amp, seed=7601 + k), rim=1, crop=False, pad=0), x, yy, p, w=2760 * sk, anchor=(0, 0), shadow=(0, -4, 8, 0.35))


@KL.klocek
def kadlub(seed=7611):
    """Frachtowiec z boku (arkusz 1200 × 430, linia pokładu y = 236): z lewej nadbudówka z kominem, dziób z prawej, rdzawy pas, bulaje."""
    parts = [(KL.R(120, 40, 186, 120), (204, 70, 56), dict(edge=2, shade=0.1)), (KL.R(120, 58, 186, 74), (250, 240, 220)), (KL.R(76, 104, 300, 240), NADB, dict(edge=2, shade=0.1)), (KL.R(96, 70, 262, 112), NADB, dict(edge=2, shade=0.08)),
             *[(KL.R(112 + 38 * i, 80, 138 + 38 * i, 102), (255, 222, 130), dict(edge=1)) for i in range(4)], *[(KL.E(110 + 44 * i, 168, 13, 13), (255, 222, 130), dict(edge=1)) for i in range(5)], (KL.R(70, 226, 306, 238), KL.sh(NADB, 0.8), dict(edge=1)),
             (KL.P([(20, 236), (1010, 236), (1110, 196), (1196, 190), (1080, 430), (70, 430)]), RDZA, dict(edge=3, shade=0.16)), (KL.P([(20, 236), (1010, 236), (1110, 196), (1196, 190), (1186, 214), (1112, 220), (1014, 258), (24, 258)]), (240, 230, 208), dict(edge=1)),
             *[(KL.E(140 + 74 * i, 300, 11, 11), (60, 44, 48), dict(edge=1)) for i in range(11)], (KL.E(1066, 292, 24, 24), (90, 80, 84), dict(edge=1)), (KL.E(1066, 292, 9, 9), (220, 214, 200)),
             (KL.R(982, 40, 994, 240), (120, 84, 60), dict(edge=1)), (KL.L([(988, 60), (720, 200)], 3), (206, 196, 176)), (KL.L([(988, 60), (1170, 190)], 3), (206, 196, 176))]
    return KL.sklej(1200, 430, parts, seed)


@KL.klocek
def tabliczka_ameryka(seed=7613):
    im = KL.sklej(230, 100, [(KL.L([(30, 34), (50, 2)], 4), (120, 90, 64)), (KL.L([(200, 34), (180, 2)], 4), (120, 90, 64)), (KL.R(3, 28, 227, 98), (250, 240, 214), dict(edge=2)), (KL.R(10, 35, 220, 91), (52, 86, 140), dict(edge=1))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (115, 64), "TO AMERICA", 31, (252, 246, 230), waga=900))


def niebo_noc(st, t):
    W.niebo(st, "noc", seed=7615, tint=(0.95, 1.0, 1.12))
    st.put(KL.spr("księżyc", W.arkusz(130, 130, [(KL.E(65, 65, 62, 62), (250, 244, 220), dict(edge=2)), (KL.E(48, 50, 10, 9), (226, 218, 192), dict(cien=0)), (KL.E(80, 84, 14, 12), (226, 218, 192), dict(cien=0))], 7617)), 1020, 130, W.P_WIDOK - 0.08, h=110, anchor=(0.5, 0.5), shadow=None)
    st.put(W.J.glow(), 1020, 130, W.P_WIDOK - 0.079, w=620, anchor=(0.5, 0.5), mode="add", alpha=0.34, shadow=None, tint=(0.8, 0.88, 1.0))


def s_auto_morze(st, w, t, T):
    """PO, najazd, noc: frachtowiec wspina się na falę z listew, skrzynie jadą po pokładzie w lewo; na „that warehouse” z jednej odskakuje deska
    i widać bok automatu; na „already” statek przechyla się i skrzynie jadą w prawo; na „America” na dziobie kołysze się TO AMERICA, statek płynie."""
    t_w, t_a, t_m = sl("auto_morze", "warehouse"), sl("auto_morze", "already"), sl("auto_morze", "America")
    rot = A.tor(t, (-0.4, -3), (0.9, -8), (t_a - 0.1, -6.5), (t_a + 0.7, 7), (t_m, 5), (T, -3))
    X = 560 + 26 * t + 120 * A.gladko(A.okno(t, t_m - 0.2, T))
    Y = 470 + 16 * math.sin(t * 1.7 + 0.6) - 26 * A.gladko(A.okno(t, 0, 0.9)) + 30 * A.gladko(A.okno(t, t_a, t_a + 0.8))
    A.kadr(st, t, T, "PO", na=A.tor(t, (0.0, (540, 420)), (t_w - 0.15, (540, 424)), (t_w + 0.2, (520, 418)), (t_w + 0.75, (536, 418)), (t_a + 0.4, (640, 420)), (t_m, (800, 416)), (T, (838, 404))), ruch_="stoi", seed=761, wejscie=(-90, 26, 0.7))
    W.zbliz(st, A.tor(t, (0.0, 1.0), (t_w - 0.15, 1.08), (t_w + 0.2, 1.75), (t_w + 0.75, 1.80), (t_a + 0.4, 1.08), (t_m, 1.10), (T, 1.16)))
    niebo_noc(st, t)
    fale(st, t, "noc", ((440, 150, 0.45, 3, 0.3, 5), (476, 170, 0.50, 0, 0.5, 8), (512, 190, 0.56, 1, 0.8, 11)), v=90)
    rr = math.radians(rot)
    loc = lambda u, v: (X + u * math.cos(rr) - v * math.sin(rr), Y + u * math.sin(rr) + v * math.cos(rr))  # noqa: E731  (0, 0) = środek pokładu
    sk = 0.86
    ps = 0.70
    st.put(KL.spr("frachtowiec", kadlub()), X, Y, ps, h=430 * sk, anchor=(0.5, 236 / 430), rot=rot, shadow=(3, 5, 9, 0.4))
    dx, dy = loc(-444 * sk, -196 * sk)
    W.para(st, t, dx, dy - 10, ps - 0.002, n=7, wys=130, szer=34, okres=2.0, h=44, alpha=0.75, seed=5, tint=(0.66, 0.68, 0.78))
    # skrzynie: ślizgają się w stronę przechyłu, zderzają się po kolei
    s = A.tor(t, (-0.3, 0.42), (0.55, 0.0), (t_a + 0.12, 0.0), (t_a + 0.85, 1.0), (t_m + 0.4, 0.94), (T, 0.6))
    SZ = (112, 128, 104, 120)
    lewo = -238
    prawo = 418 - sum(SZ)
    x0 = lewo
    x1 = prawo
    gdzie = []
    for i, sz in enumerate(SZ):
        op = A.gladko(min(1.0, max(0.0, s * 1.25 - 0.08 * (len(SZ) - 1 - i))))
        gdzie.append((x0 + sz / 2) * (1 - op) + (x1 + sz / 2) * op)
        x0 += sz
        x1 += sz
    for i, (u_, sz) in enumerate(zip(gdzie, SZ)):
        wys = (94, 118, 88, 104)[i]
        px, py = loc(u_ * sk, 2)
        if i == 1:  # w tej jest automat: gdy deska odskoczy, w otworze widać bok
            st.put(KL.spr("wnętrze skrzyni", W.arkusz(100, 100, [(KL.R(0, 0, 100, 100), (46, 34, 36), dict(cien=0))], 7619)), px, py, ps + 0.003, w=(sz - 14) * sk, anchor=(0.5, 1.0), rot=rot, sy=(wys - 8) / (sz - 14), shadow=None)
            st.put(KL.spr("automat w skrzyni", W.automat_tyl(3, folia=False, kabel=False)), *loc((u_ + 4) * sk, 0), ps + 0.0032, h=(wys - 10) * sk, anchor=(0.5, 1.0), rot=rot, shadow=None, tint=(1.25, 1.2, 1.1))
            od = t - t_w + 0.04
            st.put(KL.spr("skrzynia z dziurą", skrzynia_dziura()), px, py, ps + 0.0036, w=sz * sk, anchor=(0.5, 1.0), rot=rot, sy=1.0, shadow=(2, 3, 5, 0.4))
            q = max(0.0, od)
            bx, by = loc((u_ + 40 * q) * sk, (-wys * 0.5) * sk - 150 * q + 330 * q * q)
            if by < 720:
                st.put(KL.spr("deska", W.arkusz(76, 90, [(KL.R(0, 0, 76, 43), (176, 138, 90), dict(edge=1)), (KL.R(0, 46, 76, 90), (164, 126, 80), dict(edge=1))], 7621)), bx, by, ps + 0.0038 if q <= 0 else ps + 0.02, w=(sz * 0.84) * sk, anchor=(0.5, 0.5), rot=rot + 260 * q, shadow=(2, 3, 4, 0.35))
        else:
            st.put(KL.spr(f"skrzynia na pokładzie {i}", W.skrzynia(sz * 2, wys * 2, seed=7623 + i)), px, py, ps + 0.003, w=sz * sk, anchor=(0.5, 1.0), rot=rot, shadow=(2, 3, 5, 0.4))
    # tabliczka na dziobie
    tx, ty = loc(505 * sk, -44 * sk)
    W.deko(st, "tabliczka TO AMERICA", tabliczka_ameryka(), tx + 14, ty - 58, h=86, p=ps + 0.006, anchor=(0.5, 0.0), rot=-rot * 0.6 + 7 * math.sin(t * 3.4), napisy=t > t_m - 0.3)
    fale(st, t, "noc", ((560, 190, 0.76, 2, 1.1, 13), (612, 200, 0.84, 1, 1.5, 12), (668, 200, 0.90, 0, 2.0, 9)), v=110)
    for i in range(5):  # bryzgi przed dziobem
        q = (t * 1.1 + i * 0.21) % 1.0
        bx, by = loc(560 * sk, 120 * sk)
        st.put(KL.spr(f"obłoczek {i % 4}", W.obloczek(seed=51 + i % 4)), bx + 60 * q + 14 * i - 30, by - 90 * q + 130 * q * q, 0.755, h=30 + 24 * q, anchor=(0.5, 0.5), alpha=0.75 * (1 - q), shadow=None, tint=(0.85, 0.93, 1.05))
    W.swiatlo(st, w, t, dim=1.02, extra=(0.95, 1.0, 1.10))


@KL.klocek
def skrzynia_dziura(seed=7627):
    """Skrzynia (240 × 220) z otworem po dwóch deskach: w środku widać bok automatu."""
    im = W.skrzynia(240, 220, seed=seed)
    return KL.wytnij(im, [(26, 16, 214, 206)])


# ---------- pokład z bliska ----------

@KL.klocek
def reling(kolor=(232, 228, 212), seed=7631):
    """Reling (2400 × 170): słupki i trzy poręcze."""
    return KL.sklej(2400, 170, [*[(KL.R(0, y, 2400, y + 9), kolor, dict(edge=1)) for y in (6, 62, 114)], *[(KL.R(120 * i + 50, 0, 120 * i + 62, 170), KL.sh(kolor, 0.94), dict(edge=1)) for i in range(20)]], seed)


def poklad(st, t, war, bieg=60.0, kol=1.0, rozst=0.0, przes=0.0):
    """Morze za relingiem i deski pokładu; horyzont unosi się i opada (kołysze się statek, kamera stoi)."""
    un = 16 * kol * math.sin(t * 1.55)
    if war == "noc":
        niebo_noc(st, t)
    else:
        W.niebo(st, "dzien", seed=7633, tint=(0.86, 1.04, 1.04))
    fale(st, t, war, ((372 + un, 140, 0.445, 3, 0.3, 3), (412 + un * 1.2, 170, 0.47, 0, 0.6, 5), (462 + un * 1.5, 190, 0.50, 1, 1.0, 8), (520 + un * 1.8, 190, 0.54, 2, 1.5, 10)), v=bieg, rozst=rozst, przes=przes)
    st.put(KL.spr("reling", reling()), 640, W.POD_Y + 6, 0.60, w=2400, anchor=(0.5, 1.0), shadow=(2, 4, 5, 0.35), rot=0.35 * kol * math.sin(t * 1.55))
    W.podloga(st, KL.podloga(2600, 170, "deski", (168, 128, 88) if war != "noc" else (120, 96, 84), seed=7635))


@KL.klocek
def broda(seed=7637):
    """Broda marynarza (110 × 220), rośnie skalą od podbródka: falowane pasma, wąs u góry."""
    k = (128, 78, 46)
    im = KL.sklej(110, 220, [(KL.P([(8, 2), (30, 14), (55, 18), (80, 14), (102, 2), (98, 90), (82, 160), (56, 216), (30, 160), (12, 90)]), k, dict(edge=2, shade=0.18))], seed)
    return KL.warstwa(im, lambda d: [d.line([(20 + 14 * i + 5 * math.sin(y / 17 + i), y) for y in range(16, 200 - 16 * abs(i - 2.5).__int__() * 2, 8)], fill=KL.sh(k, 0.7) + (190,), width=3) for i in range(6)])


@KL.klocek
def mewa(rozlozone=False, seed=7641):
    if rozlozone:
        return KL.sklej(170, 100, [(KL.P([(70, 60), (20, 4), (4, 10), (46, 66)]), (214, 220, 226), dict(edge=2)), (KL.P([(84, 60), (128, 0), (150, 6), (112, 66)]), (214, 220, 226), dict(edge=2)), (KL.E(86, 66, 44, 19), (252, 250, 244), dict(edge=2)), (KL.E(134, 54, 17, 15), (252, 250, 244), dict(edge=2)), (KL.P([(148, 50), (169, 57), (148, 62)]), (240, 160, 50), dict(edge=1)), (KL.E(139, 50, 3, 3), (34, 30, 34))], seed)
    return KL.sklej(150, 110, [(KL.P([(6, 72), (44, 50), (52, 84)]), (80, 84, 92), dict(edge=1)), (KL.E(72, 66, 48, 28), (252, 250, 244), dict(edge=2)), (KL.P([(26, 58), (80, 42), (98, 70), (40, 80)]), (206, 212, 220), dict(edge=1)), (KL.E(112, 34, 20, 19), (252, 250, 244), dict(edge=2)), (KL.P([(128, 30), (149, 38), (128, 43)]), (240, 160, 50), dict(edge=1)), (KL.E(117, 30, 3, 3), (34, 30, 34))], seed + 1)


@KL.klocek
def gniazdo(seed=7643):
    import random
    r = random.Random(seed)
    parts = [(KL.E(75, 34, 72, 26), (120, 86, 54), dict(edge=2))]
    for i in range(26):
        x, y = r.uniform(8, 128), r.uniform(16, 50)
        parts.append((KL.L([(x, y), (x + r.uniform(12, 34), y + r.uniform(-9, 9))], 4), KL.sh((160, 120, 76), r.uniform(0.7, 1.2)), dict(edge=1, cien=0.3)))
    return KL.sklej(150, 62, parts, seed)


@KL.klocek
def jajko(stan=0, seed=7645):
    """Jajko: 0 — całe, 1 — pęknięte zygzakiem, 2 — dolna skorupka."""
    k = (240, 232, 206)
    if stan == 2:
        return KL.sklej(46, 58, [(KL.P([(3, 34), (10, 27), (17, 34), (24, 26), (31, 34), (38, 27), (43, 34), (40, 48), (30, 56), (16, 56), (6, 48)]), k, dict(edge=1))], seed)
    im = KL.sklej(46, 58, [(KL.E(23, 31, 20, 26), k, dict(edge=1, shade=0.12))], seed)
    return im if stan == 0 else KL.warstwa(im, lambda d: d.line([(4, 32), (12, 25), (19, 34), (26, 24), (33, 34), (42, 28)], fill=(90, 70, 60, 255), width=3))


@KL.klocek
def pisklak(leci=False, seed=7647):
    k = (250, 236, 190)
    p = [(KL.P([(20, 30), (4, 6), (16, 4), (34, 26)]), KL.sh(k, 0.9), dict(edge=1)), (KL.P([(38, 28), (52, 4), (62, 8), (50, 32)]), KL.sh(k, 0.9), dict(edge=1))] if leci else []
    return KL.sklej(70, 58, p + [(KL.E(34, 38, 20, 17), k, dict(edge=1)), (KL.E(48, 24, 13, 12), k, dict(edge=1)), (KL.P([(58, 22), (69, 26), (58, 30)]), (240, 150, 50), dict(edge=1)), (KL.E(51, 21, 2.4, 2.4), (30, 28, 32))], seed + leci)


@KL.klocek
def neon_brzeg(swieci=True, seed=7649):
    """Brzeg na horyzoncie (520 × 170): sylwetki domów i neon ARCADE; zgaszony — szare rurki."""
    k = (104, 132, 150)
    im = KL.sklej(520, 170, [(KL.P([(0, 170), (20, 140), (500, 140), (520, 170)]), KL.sh(k, 0.8), dict(edge=1)), *[(KL.R(24 + 60 * i, 140 - (44, 70, 36, 60, 52, 80, 40, 58)[i], 78 + 60 * i, 146), KL.sh(k, 0.9 + 0.08 * (i % 2)), dict(edge=1)) for i in range(8)],
                             (KL.R(120, 4, 400, 84), (50, 40, 62), dict(edge=2)), (KL.R(126, 10, 394, 78), (255, 120, 170) if swieci else (96, 96, 108), dict(cien=0)), (KL.R(132, 16, 388, 72), (44, 34, 56), dict(cien=0))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (260, 45), "ARCADE", 48, (255, 150, 190) if swieci else (112, 112, 124), waga=900))


@KL.klocek
def kartka_miesiac(n=1, seed=7651):
    im = KL.sklej(150, 130, [(KL.R(2, 6, 148, 128), (252, 248, 236), dict(edge=2, kind="gladki")), (KL.R(2, 2, 148, 34), (206, 72, 58), dict(edge=1))], seed + n)
    return KL.warstwa(im, lambda d: (KL.napis(d, (75, 19), "MONTH", 24, (252, 246, 230), waga=900), KL.napis(d, (75, 82), str(n), 74, (52, 60, 84), waga=900)))


def s_usa_rejs(st, w, t, T):
    """PP, kamera stoi, a statek się kołysze: marynarzowi opartemu o skrzynię rośnie broda; na „four months” MONTH 1–4 lecą z wiatrem, mewa siada
    na gnieździe na skrzyni; na „by then” pękają jajka; na „players had moved on” pisklęta odlatują, a na horyzoncie gaśnie neon ARCADE."""
    t_4, t_b, t_p = sl("usa_rejs", "four"), sl("usa_rejs", "then"), sl("usa_rejs", "players")
    A.kadr(st, t, T, "PP", na=(676, 420), ruch_="stoi", seed=762, wejscie=(-70, 22, 0.7))
    W.zbliz(st, 1.27)
    kol = math.sin(t * 1.55)
    poklad(st, t, "dzien", bieg=70)
    un = 16 * kol
    W.deko(st, "neon ARCADE", neon_brzeg(t < t_p + 0.55 and not (t_p + 0.3 < t < t_p + 0.38)), 1010, 392 + un, h=150, p=0.4452, anchor=(0.5, 1.0), rot=0, napisy=t < t_p)
    if t < t_p + 0.55:
        st.put(W.J.glow(), 1010, 296 + un, 0.4454, w=520, anchor=(0.5, 0.5), mode="add", alpha=0.45, shadow=None, tint=(1.0, 0.5, 0.7))
    # skrzynie
    X_S = 640
    for i, (x, sz, wy) in enumerate(((X_S, 280, 214), (X_S + 236, 190, 150))):
        W.deko(st, f"skrzynia {i}", W.skrzynia(sz, wy, seed=7655 + i), x, W.STOPY - 18, h=wy, p=W.P_LALKI - 0.02 + 0.004 * i, anchor=(0.5, 1.0), rot=0.7 * kol, napisy=False)
    YG = W.STOPY - 18 - 214 + 8
    XG = X_S + 40
    # gniazdo, jajka, pisklęta, mewa
    pek = t_b + 0.02
    W.deko(st, "gniazdo", gniazdo(), XG, YG + 6, h=56, p=W.P_LALKI - 0.012, anchor=(0.5, 1.0), rot=0.7 * kol, napisy=False)
    for i, dx in enumerate((-34, 0, 34)):
        tp = pek + 0.14 * i
        ty = t_p - 0.05 + 0.16 * i
        stan = 0 if t < tp else (1 if t < tp + 0.2 else 2)
        drg = 5 * math.sin(t * 40 + i) * (tp - 0.35 < t < tp + 0.2)
        if t > tp + 0.16:
            q = t - ty
            wych = A.ruch(A.okno(t, tp + 0.16, tp + 0.36), 0.0, 0.2)
            px, py = XG + dx, YG - 26 - 22 * wych
            if q > 0:
                px, py = px + 420 * q ** 1.3 * (1, 1.25, 1.5)[i], py - 260 * q + 40 * math.sin(q * 6 + i)
            if px < 1500:
                leci = q > 0
                st.put(KL.spr(f"pisklak {leci}", pisklak(leci)), px, py, W.P_LALKI - 0.0145 if not leci else W.P_LALKI + 0.03, h=(40 if not leci else 46), anchor=(0.5, 0.5), rot=drg + (10 * math.sin(t * 9 + i)), sy=1.0 if not leci else 0.75 + 0.25 * math.sin(t * 26 + i), shadow=(2, 3, 4, 0.3))
        st.put(KL.spr(f"jajko {stan}", jajko(stan)), XG + dx, YG - 24, W.P_LALKI - 0.013, h=52, anchor=(0.5, 0.8), rot=drg + 6 * (i - 1), shadow=(1, 2, 3, 0.3))
    st.put(KL.spr("gniazdo przód", W.arkusz(150, 30, [(KL.P([(4, 4), (40, 12), (75, 14), (110, 12), (146, 4), (128, 26), (75, 30), (22, 26)]), (140, 102, 64), dict(edge=2))], 7657)), XG, YG + 8, W.P_LALKI - 0.0118, w=140, anchor=(0.5, 1.0), rot=0.7 * kol, shadow=None)
    tm = t_4 - 0.05  # mewa ląduje, po pęknięciu jajek zrywa się
    if t < pek - 0.12:
        q = A.okno(t, tm - 0.6, tm + 0.35)
        if q > 0:
            leci = q < 1
            mx, my = XG - 6 - 760 * (1 - q), YG - 34 - 230 * (1 - q) ** 1.4
            st.put(KL.spr(f"mewa {leci}", mewa(leci)), mx, my, W.P_LALKI - 0.0112, h=84 if leci else 88, anchor=(0.5, 0.6), rot=-6 * (1 - q) + 0.7 * kol, sy=1.0 if not leci else 0.8 + 0.2 * math.sin(t * 18), shadow=(2, 4, 5, 0.3))
    else:
        q = t - pek + 0.12
        mx, my = XG - 6 + 260 * q ** 1.4, YG - 34 - 300 * q
        if my > -200:
            st.put(KL.spr("mewa True", mewa(True)), mx, my, W.P_LALKI - 0.0112, h=84, anchor=(0.5, 0.6), rot=-14, sy=0.8 + 0.2 * math.sin(t * 20), shadow=(2, 4, 5, 0.3))
    # marynarz oparty o skrzynię; broda rośnie całą scenę
    X_M = 452
    szk = K.lalka(st, t, "marynarz", "marynarz", X_M, h=326, flip=1.0, wejscie=False, przod=W.dosieg((X_S - 108, YG + 34)), tyl=A.tor(t, (0, 14), (t_p, 12), (t_p + 0.5, 60), (T, 54)), lean=6 + 1.6 * kol, mina=[(0.0, "neutral"), (t_4, "zdziwienie"), (t_4 + 0.7, "neutral"), (t_p + 0.5, "strach")],
                  kiwa=A.tor(t, (0, 2), (t_4 - 0.3, 0), (t_4 + 0.2, -8), (t_b, 6), (t_p, -4), (t_p + 0.6, -10), (T, -6)))
    if szk:
        ros = A.okno(t, 0.05, T - 0.7)
        dl = 10 + 178 * ros ** 1.1
        pt = szk.get("punkt_g") or szk["punkt"]
        bx, by = pt(157, 168)
        st.put(KL.spr("broda", broda()), bx, by, szk["p"] + 0.0035, h=dl, anchor=(0.5, 0.04), rot=-kol * 5 * ros + 2 * math.sin(t * 2.4), sx=(0.62 + 0.12 * ros) * 220 / max(dl, 60) * (0.55 + 0.45 * ros), shadow=(2, 3, 4, 0.35))
    # miesiące lecą z wiatrem
    for i in range(4):
        t0 = t_4 - 0.42 + 0.36 * i
        q = t - t0
        if 0 < q < 2.0:
            st.put(KL.spr(f"MONTH {i + 1}", kartka_miesiac(i + 1)), -40 + 830 * q, 226 + 34 * math.sin(q * 4.4 + i) - 30 * q, 0.852 + 0.0002 * i, h=132, anchor=(0.5, 0.5), rot=9 * math.sin(q * 5 + i), shadow=(3, 5, 6, 0.35))
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.02, extra=(0.98, 1.03, 1.0))


@KL.klocek
def skarb(seed=7661):
    """Pudełko z kodem (260 × 170, bez wieka): etykieta CODE BY IKEGAMI (krój własny), okute rogi."""
    k = (74, 96, 120)
    im = KL.sklej(260, 170, [(KL.R(4, 4, 256, 168), k, dict(edge=2, shade=0.12)), (KL.R(26, 40, 234, 146), (252, 246, 228), dict(edge=1, kind="gladki")), *[(KL.P(p), (214, 172, 90), dict(edge=1)) for p in ([(2, 136), (34, 170), (2, 170)], [(258, 136), (226, 170), (258, 170)])]], seed)
    return KL.warstwa(im, lambda d: (KL.napis(d, (130, 68), "CODE BY", 30, (74, 80, 96), waga=800), KL.napis(d, (130, 112), "IKEGAMI", 38, (170, 44, 40), waga=900)))


@KL.klocek
def wieko(seed=7663):
    k = (92, 116, 140)
    return KL.sklej(280, 46, [(KL.R(2, 10, 278, 44), k, dict(edge=2, shade=0.1)), (KL.R(8, 2, 272, 16), KL.sh(k, 1.15), dict(edge=1)), (KL.R(122, 0, 158, 46), (206, 66, 52), dict(edge=1))], seed)


@KL.klocek
def uklady(seed=7665):
    """Rząd układów scalonych (240 × 60) wystających z pudełka."""
    parts = [(KL.R(0, 30, 240, 60), (60, 130, 88), dict(edge=1))]
    for i in range(5):
        parts += [(KL.R(10 + 46 * i, 6, 46 + 46 * i, 50), (38, 38, 46), dict(edge=1)), *[(KL.R(13 + 46 * i + 8 * j, 48, 17 + 46 * i + 8 * j, 58), (214, 214, 206), dict(cien=0)) for j in range(4)], (KL.R(16 + 46 * i, 14, 40 + 46 * i, 18), (200, 204, 210), dict(cien=0))]
    return KL.sklej(240, 60, parts, seed)


@KL.klocek
def latarnia_dziob(seed=7667):
    k = (70, 66, 74)
    return KL.sklej(90, 330, [(KL.R(38, 90, 52, 330), k, dict(edge=1)), (KL.P([(12, 30), (78, 30), (70, 92), (20, 92)]), (255, 226, 140), dict(edge=1)), (KL.P([(6, 32), (45, 2), (84, 32)]), k, dict(edge=2)), (KL.R(14, 88, 76, 98), k, dict(edge=1)), (KL.R(42, 32, 48, 90), k)], seed)


@KL.klocek
def zwoj_liny(seed=7669):
    k = (196, 164, 112)
    return KL.sklej(150, 90, [(KL.E(75, 80 - 13 * i, 72 - 3 * i, 15), KL.sh(k, 0.86 + 0.07 * i), dict(edge=1)) for i in range(5)] + [(KL.E(75, 26, 26, 7), (70, 54, 44), dict(cien=0))], seed)


@KL.klocek
def dziob(seed=7671):
    """Burta schodząca się w dziób (420 × 330): biały nadburcie, słup z windą kotwiczną."""
    return KL.sklej(420, 330, [(KL.P([(0, 200), (300, 120), (414, 20), (414, 330), (0, 330)]), NADB, dict(edge=3, shade=0.12)), (KL.P([(0, 200), (300, 120), (414, 20), (418, 44), (306, 142), (0, 222)]), RDZA, dict(edge=1)), (KL.E(90, 262, 30, 30), (96, 92, 100), dict(edge=2)), (KL.E(90, 262, 12, 12), (180, 176, 170), dict(edge=1))], seed)


def s_art_kod(st, w, t, T):
    """PO, panorama wzdłuż pokładu ku dziobowi, noc: na „Ikegami” w świetle latarni pudełko przywiązane jak skarb, etykieta CODE BY IKEGAMI;
    na „parts” wieko podskakuje na fali, w środku rząd układów; na „America” fale rozstępują się i statek płynie w prawo."""
    t_i, t_p, t_a = sl("art_kod", "Ikegami"), sl("art_kod", "parts"), sl("art_kod", "America")
    plyn = A.gladko(A.okno(t, t_a - 0.2, t_a + 0.7))
    A.kadr(st, t, T, "PO", na=A.tor(t, (-0.35, (150, 430)), (t_i + 0.25, (790, 470)), (t_p - 0.2, (800, 476)), (t_p + 0.3, (806, 470)), (t_a, (840, 440)), (T, (880, 410))), ruch_="stoi", seed=763, wstrzas=[(t_p + 0.26, 5)])
    W.zbliz(st, A.tor(t, (0.0, 1.06), (t_i + 0.25, 1.42), (t_p - 0.2, 1.52), (t_p + 0.4, 1.62), (t_a - 0.1, 1.5), (t_a + 0.7, 1.02), (T, 1.0)))
    poklad(st, t, "noc", bieg=70, kol=1.2, rozst=0.5 * plyn, przes=260 * max(0.0, t - t_a + 0.2) ** 1.6)
    if plyn > 0:  # fale rozstępują się: bliższe pasma zjeżdżają na boki, biała smuga za rufą
        for s_ in (-1, 1):
            st.put(KL.spr("fala noc 1", fala(FALE_NOC[1], 230, 30, seed=7602), rim=1, crop=False, pad=0), 640 + s_ * (900 + 700 * plyn) * 1.0, 566 - 120 * plyn, 0.55, w=1700, anchor=(0.5, 0.0), rot=s_ * -9 * plyn, shadow=(0, -4, 8, 0.35))
    kol = math.sin(t * 1.55)
    for i, (n, img, x, h, pp) in enumerate((("zwój liny", zwoj_liny(), 236, 76, 0.80), ("pachołek", W.arkusz(90, 110, [(KL.R(22, 20, 68, 110), (66, 62, 72), dict(edge=2)), (KL.R(6, 4, 84, 30), (86, 82, 92), dict(edge=2))], 7673), 60, 96, 0.79), ("pachołek 2", W.arkusz(90, 110, [(KL.R(22, 20, 68, 110), (66, 62, 72), dict(edge=2)), (KL.R(6, 4, 84, 30), (86, 82, 92), dict(edge=2))], 7673), 470, 96, 0.79))):
        W.deko(st, n, img, x, W.STOPY - 26, h=h, p=pp, anchor=(0.5, 1.0), napisy=False, tint=(0.8, 0.84, 0.95))
    W.deko(st, "dziób", dziob(), 1190, W.STOPY - 10, h=330, p=0.775, anchor=(0.5, 1.0), napisy=False, tint=(0.82, 0.86, 0.98))
    W.deko(st, "latarnia na dziobie", latarnia_dziob(), 1010, W.STOPY - 26, h=360, p=0.782, anchor=(0.5, 1.0), rot=1.2 * kol, napisy=False)
    lx, ly = 1010 + 1.2 * 5 * kol, W.STOPY - 26 - 292
    st.put(W.J.glow(), lx, ly, 0.783, w=560, anchor=(0.5, 0.5), mode="add", alpha=0.62, shadow=None, tint=(1.0, 0.8, 0.44))
    st.put(W.J.glow(), 800, 600, 0.7795, w=760, anchor=(0.5, 0.5), mode="add", alpha=0.42, shadow=None, tint=(1.0, 0.78, 0.44))
    # skarb: pudełko na podwyższeniu, lina na krzyż, wieko
    XK, YK, HK = 800, W.STOPY - 60, 150
    W.deko(st, "paleta", W.skrzynia(300, 60, seed=7675), XK, W.STOPY - 22, h=52, p=0.792, anchor=(0.5, 1.0), napisy=False)
    sk = max(0.0, math.sin(math.pi * A.okno(t, t_p - 0.12, t_p + 0.28))) + 0.45 * max(0.0, math.sin(math.pi * A.okno(t, t_p + 0.28, t_p + 0.52)))
    pod = 7 * sk
    if t > t_p - 0.12:
        W.rzecz(st, t, "układy scalone", uklady(), XK, YK - HK - pod - 26 * A.gladko(A.okno(t, t_p - 0.1, t_p + 0.12)) + 30, 56, 0.7935, anchor=(0.5, 0.5))
        st.put(W.J.glow(), XK, YK - HK - 20, 0.7936, w=300, anchor=(0.5, 0.5), mode="add", alpha=0.5 * A.gladko(A.okno(t, t_p - 0.1, t_p + 0.15)), shadow=None, tint=(0.7, 1.0, 0.8))
    W.deko(st, "pudełko z kodem", skarb(), XK, YK - pod, h=HK, p=0.794, anchor=(0.5, 1.0), rot=0.8 * kol + 1.5 * sk, napisy=t > t_i)
    otw = A.gladko(A.okno(t, t_p - 0.12, t_p + 0.08))
    zam = 0.72 * otw  # wieko zostaje uchylone, oparte na linie
    W.rzecz(st, t, "wieko pudełka", wieko(), XK - 118, YK - HK - pod + 8 - 30 * sk, 40, 0.7945, anchor=(0.03, 0.9), rot=0.8 * kol - 34 * zam - 14 * sk)
    for a, b in (((XK - 150, W.STOPY - 40), (XK - 84, YK - HK * 0.98 - pod)), ((XK + 150, W.STOPY - 40), (XK + 84, YK - HK * 0.98 - pod))):
        W.kabel(st, [a, b], 0.7948, width=7, color=(206, 176, 124), zwis=3)
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.04, extra=(0.98, 1.0, 1.08))
