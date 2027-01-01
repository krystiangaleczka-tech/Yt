"""Miejsce „londyn_szary”: Londyn po powrocie (bronia, wstyd). Ten sam mur z portretem i ten sam stół, w „wstyd” kamera tylko podchodzi bliżej."""
import math

import ruch as M
import rysunki_kraj as D
import rzeczy as RZ
import tlum as T
from PIL import Image
from rysunki_kraj import ATRAMENT, CZERW, KREM, ZLOTO, hat, kawalek, klej, napis, nowy, pr_, px
from wspolne import Kamera, arkusz, back, clamp, drga, ease, klad, koniec, krzywa, lerp, mrugniecie, plotno, pr, sh, sznur, szum, tor, wej, winieta, wyh, zrob

RY = arkusz()
SZ = (0.66, 0.70, 0.78)  # szarość domów
LU = (0.90, 0.92, 0.98)
ZIE, SK = 966, 0.54
PX_, PY_ = 410, 352  # środek portretu
SZESC = [("oc_mlody", 52, 0.53), ("matka", 188, 0.53), ("ojciec", 326, 0.55), ("oc_stary", 494, 0.54), ("oc_wdowa", 630, 0.52), ("oc_kowal", 772, 0.55)]


@RY
def mur():
    """Drewniany parkan na ogłoszenia. Kotwica: środek dołu."""
    w, h = 1240, 560
    im = nowy(w, h)
    for j in range(16):
        x = 12 + j * 76
        im = klej(im, kawalek(w, h, [(x, 26 + 6 * (j % 3)), (x + 73, 22 + 5 * ((j + 1) % 3)), (x + 73, 552), (x, 552)], ((112, 104, 104), (122, 114, 112), (104, 98, 100))[j % 3], 11 + j, edge=3), 0.4)
        RZ.kr(im, [((x + 20 + 9 * (j % 3), 60), (x + 22 + 9 * (j % 3), 520))], (70, 66, 72), 0.5, 2)
    for y in (70, 470):
        im = klej(im, kawalek(w, h, pr_(6, y, w - 6, y + 26), (92, 86, 90), 41 + y, edge=3))
    return zrob(im, (w / 2, 552), 1.0, kontur=2.8)[0]


@RY
def portret():
    """Portret generała w ramie. Kotwica: środek."""
    w, h = 270, 330
    im = kawalek(w, h, pr_(8, 8, w - 8, h - 8), (150, 112, 60), 51, edge=4)
    im = klej(im, kawalek(w, h, pr_(22, 22, w - 22, h - 22), (222, 208, 176), 52, "gladki", edge=3))
    s = T.osoba("macgregor")
    k = 0.60  # jednostek ramy na jednostkę lalki
    f = 3.0 * k / s.ppu
    q = s.im.resize((round(s.im.size[0] * f), round(s.im.size[1] * f)), Image.LANCZOS)
    m = Image.new("RGBA", im.size, (0, 0, 0, 0))
    m.paste(q, (round(px(w / 2) - s.ax * f), round(px(h - 24 + 560 * k) - s.ay * f)), q)
    c = T.kapelusz()
    g = 3.0 * k * 0.92 / c.ppu
    q = c.im.resize((round(c.im.size[0] * g), round(c.im.size[1] * g)), Image.LANCZOS)
    m.alpha_composite(q, (round(px(w / 2) - c.ax * g), round(px(h - 24 + 560 * k - (313.6 - 4 + 300 + 206) * k) - c.ay * g)))
    box = (px(24), px(24), px(w - 24), px(h - 24))
    im.alpha_composite(m.crop(box), box[:2])
    im = klej(im, kawalek(w, h, pr_(46, h - 40, w - 46, h - 6), KREM, 53, "gladki", edge=2), 0.3)
    napis(im, "MACGREGOR", w / 2, h - 23, 25, ATRAMENT)
    return zrob(im, (w / 2, h / 2), 1.0, kontur=2.8)[0]


@RY
def gazeta(txt):
    """Gazeta z jednym nagłówkiem. Kotwica: środek."""
    w, h = 260, 190
    im = kawalek(w, h, pr_(8, 8, w - 8, h - 8), (232, 228, 214), 61 + len(txt), "gladki", edge=4)
    napis(im, "LONDON NEWS", w / 2, 32, 24, (70, 66, 70))
    RZ.kr(im, [((20, 48), (w - 20, 48)), ((20, 106), (w - 20, 106))], ATRAMENT, 0.8, 2.4)
    napis(im, txt, w / 2, 78, 50 if len(txt) < 7 else 42, (150, 34, 32))
    RZ.kr(im, [((22 + 76 * c, 120 + 13 * j), (84 + 76 * c, 120 + 13 * j)) for c in range(3) for j in range(4)], (110, 106, 108), 0.8, 3.4)
    return zrob(im, (w / 2, h / 2), 1.0, kontur=2.4)[0]


@RY
def stol():
    """Stół do podpisywania. Kotwica: środek tylnej krawędzi blatu."""
    w, h = 960, 230
    im = nowy(w, h)
    im = klej(im, kawalek(w, h, pr_(30, 34, w - 30, h - 6), (92, 78, 78), 71, edge=4))
    RZ.kr(im, [((x, 46), (x + 1, h - 10)) for x in range(110, w - 40, 104)], (54, 46, 52), 0.8, 3)
    im = klej(im, kawalek(w, h, [(26, 4), (w - 26, 4), (w - 4, 46), (4, 46)], (150, 122, 104), 72, edge=4))
    return zrob(im, (w / 2, 6), 1.0, kontur=2.8)[0]


@RY
def pismo(n):
    """Oświadczenie: jeden długi arkusz, n podpisów z sześciu. Kotwica: środek."""
    w, h = 780, 270
    im = kawalek(w, h, krzywa([(10, 14), (260, 8), (520, 14), (770, 8), (772, 140), (768, 262), (510, 256), (250, 264), (8, 258), (12, 130)], 3), (250, 242, 220), 81, "gladki", edge=4)
    napis(im, "STATEMENT", w / 2, 44, 40, ATRAMENT)
    napis(im, "MACGREGOR WAS CHEATED", w / 2, 110, 52, CZERW)
    RZ.kr(im, [((40, 150), (w - 40, 150))], (150, 140, 124), 0.6, 2)
    for i in range(6):
        x = 28 + 122 * i
        RZ.kr(im, [((x + 8, 232), (x + 108, 232))], (150, 140, 124), 0.9, 2.4)
        if i < n:
            q = [(x + 12 + 2.4 * j, 206 + (15 * math.sin(j * (0.72 + 0.07 * i) + i) + 8 * math.sin(j * 0.31 + 2 * i)) * (1 - 0.4 * j / 38)) for j in range(39 + 2 * (i % 2))]
            RZ.kr(im, list(zip(q, q[1:])), (40, 52, 104), 1.0, 4.4)
    return zrob(im, (w / 2, h / 2), 1.0, kontur=2.6)[0]


@RY
def pioro():
    """Gęsie pióro. Kotwica: stalówka."""
    im = kawalek(70, 190, krzywa([(16, 176), (20, 120), (14, 60), (34, 10), (56, 40), (44, 110), (24, 150)], 6), (244, 242, 234), 91, "gladki", edge=3)
    RZ.kr(im, [((15, 178), (24, 120)), ((24, 120), (34, 24))], (120, 114, 112), 1, 3)
    return zrob(im, (15, 180), 1.0, kontur=2.2)[0]


# ---------- bronia ----------
# słowa lektora: survivors 0,3–0,7 · home 1,1–1,5 · six 1,9 · sign 2,7–3,0 · statement 3,4–3,8 · It says 4,2–4,6 · MacGregor 5,0 · the one 6,1 · cheated 6,9–7,3
DOBIJA, IDA, SZESC_, PODPIS, WGORE, UDERZA, SIEGA = 0.60, 0.20, 1.92, [2.60, 2.82, 3.04, 3.26, 3.48, 3.70], 4.24, (5.10, 5.96, 6.82), 8.10
STX, STY = -640, 806
TB = 9.10


def kam_bronia(t):
    import u_ameryka as AM
    f = AM.szlak(AM.flota_u(4, 6.76))
    p0 = M.kadr_za(AM.kam_flota(6.76), (f[0], f[1] - 30), (STX, STY - 78), 0.309 / 0.118)
    p0 = M.wprost(p0, (410, 596, 1.04))
    x, y, z = M.kam_tor(t, [(0, p0), (0.35, (STX + 60, 610, 1.02)), (1.75, (410, 600, 1.06), ease), (2.35, (410, 604, 1.08)), (PODPIS[0] + 0.1, (410, 742, 1.62), ease), (PODPIS[-1] + 0.2, (430, 742, 1.68)), (WGORE + 0.55, (410, 590, 1.12), ease), (7.6, (410, 590, 1.16)), (TB, (330, 640, 1.52), ease)])
    return Kamera(x, y, z)


def tlo_sz(can, t, kam):
    """Szary Londyn: Tamiza po lewej, domy, parkan z portretem i gazetami."""
    klad(can, RZ.odcien(D.katedra(), SZ), -160, 900, kam, 0.42, 0, 1.12, 1.12)
    for i, (n, x, s) in enumerate(((2, -900, 0.9), (0, -640, 0.86), (1, -390, 0.9), (3, -150, 1.0), (0, 90, 0.92), (2, 330, 1.02), (1, 560, 0.94), (0, 790, 0.9), (3, 1020, 1.0), (2, 1250, 0.98), (1, 1480, 1.0))):
        klad(can, RZ.odcien(D.dom(n), SZ), x, 880, kam, 0.72, 0, s, s)
    for j, (x, y, s) in enumerate(((-500, 420, 1.2), (300, 300, 1.4), (1050, 380, 1.3))):
        klad(can, RZ.odcien(RZ.mgla(j % 2), (0.78, 0.80, 0.86)), x + 30 * math.sin(t * 0.5 + j), y, kam, 0.75, 0, s, s * 0.7, 0.75)
    for zz, y in ((1, 796), (0, 846)):  # Tamiza za nabrzeżem
        klad(can, RZ.odcien(RZ.fala(zz, (112, 128, 142)), (0.92, 0.94, 1.0)), -1180 + 14 * math.sin(t * 1.0 + y), y + 3 * math.sin(t * 1.4 + y), kam, 1.0, 0, 1.0, 1.0)
        if y == 796:
            k = ease(pr(t, 0, DOBIJA))
            klad(can, RZ.odcien(RZ.statek(0), LU), STX + 34 * k, STY + 26 + 3 * math.sin(t * 1.5), kam, 1.0, 1.0 * math.sin(t * 1.3), 0.309, 0.309)
    for x in (-1200, 680, 2560):
        klad(can, RZ.odcien(RZ.bruk((112, 116, 124)), (0.94, 0.95, 1.0)), x, 884, kam, 1.0, 0, 1.0, 1.0)
    klad(can, mur(), 410, 900, kam, 0.98, 0, 1.0, 1.22)
    klad(can, portret(), PX_, PY_, kam, 0.99, 0.5 * math.sin(t * 1.1), 0.80, 0.80)
    for x, y, txt, r in ((96, 330, "FRAUD!", -7), (712, 350, "HOAX!", 6), (-60, 470, "HOAX!", 5), (884, 500, "FRAUD!", -6)):
        klad(can, gazeta(txt), x, y, kam, 0.99, r + 0.8 * math.sin(t * 1.7 + x), 0.92, 0.92)


def arkusz_y(t):
    """Oświadczenie: 0 leży na stole, 1 zasłania portret."""
    return back(pr(t, WGORE, 0.62), 0.9)


def szostka(can, t, v, kam, bez=()):
    u = arkusz_y(t)
    traf = sum(drga(t, a, 1, 4, 5) for a in UDERZA if t > a)
    for i, (kto, x, s) in enumerate(SZESC):
        if kto in bez:
            continue
        od = 0.10 * (5 - i)
        d = 1.66 - 0.06 * (5 - i)
        q = pr(t, od, d)
        p = dict(s=s, wz=1, mina="neutral", mrug=mrugniecie(t + 0.29 * i, 2.2, 4.0, 5.6, 7.7, 10.6, 12.9), sq=0.008 * math.sin(t * 2.4 + i), grot=2.5 * math.sin(t * 1.0 + i))
        xx = lerp(x - 480, x, 1 - (1 - q) ** 1.3)
        if q < 1:
            p.update(chod=(t + 0.13 * i) * 1.9, dlk=92, wys=50, kier=1)
        else:
            a = PODPIS[i]
            wst = back(pr(t, SZESC_ + 0.05 * i, 0.16), 1.6) * (1 - ease(pr(t, SZESC_ + 0.36, 0.2)))  # „six of them”
            p["skok"] = 26 * math.sin(math.pi * pr(t, SZESC_ + 0.06 * i, 0.26))
            p["wP"] = (lerp(130, 206, wst), lerp(24, -440, wst))
            if u <= 0 and a - 0.24 < t < a + 0.34:  # podpisuje się przed sobą
                k = ease(pr(t, a - 0.24, 0.2)) * (1 - ease(pr(t, a + 0.16, 0.18)))
                p["wP"] = (lerp(130, 108 + 16 * math.sin(t * 34), k), lerp(24, -22 + 7 * math.sin(t * 47), k))
                p.update(lean=5 * k, grot=8 * k, wz=(0, 7))
            if u > 0:  # razem unoszą arkusz nad głowy
                k = clamp(u)
                a_, b_ = tor(k, [(0, (128, 0)), (0.5, (232, -300)), (1, (168, -552))])
                p["wP"], p["wL"] = (a_, b_ + 10 * traf), (-a_, b_ + 10 * traf)
                p["sq"] = 0.03 * math.sin(math.pi * k) + 0.02 * traf
                p["mina"] = "neutral"
                p["wz"] = 1 if t < UDERZA[0] else (-6, -4) if (i < 3) else (6, -4)

        def z_piorem(c, info, i=i, a=PODPIS[i]):
            if a - 0.24 < t < a + 0.34 and q >= 1:
                d_ = info["rece"]["P"]["dlon"]
                klad(c, pioro(), d_[0] - 8, d_[1] + 26, kam, 1.0, 12 + 6 * math.sin(t * 34), 0.62, 0.62)
        M.cala(can, t, v, kam, kto, xx, ZIE, p, z_piorem)


def stol_i_pismo(can, t, kam):
    klad(can, stol(), 410, 800, kam, 1.0, 0, 1.0, 0.86)
    u = arkusz_y(t)
    n = sum(t > a + 0.12 for a in PODPIS)
    traf = sum(drga(t, a, 1, 4, 5) for a in UDERZA if t > a)
    sy = lerp(0.20, 1.0, clamp(u))
    klad(can, pismo(n), PX_, lerp(822, 362, u) + 5 * traf, kam, 1.0, 1.6 * traf + 0.4 * math.sin(t * 1.4) * u, lerp(1.0, 0.98, u), sy * (1 - 0.03 * traf))


def gazety_leca(can, t, kam):
    """Gazety lecą w portret, odbijają się od arkusza i spadają za ludzi."""
    for i, (a, txt, x0) in enumerate(zip(UDERZA, ("FRAUD!", "HOAX!", "FRAUD!"), (-700, 1500, -700))):
        cx, cy = PX_ + (-120, 130, 10)[i], 352 + (0, -14, 10)[i]
        if a - 0.34 < t < a:
            q = pr(t, a - 0.34, 0.34)
            klad(can, gazeta(txt), lerp(x0, cx, q), lerp(200, cy, q) - 60 * math.sin(math.pi * q), kam, 1.02, 500 * (1 - q) * (1 if i % 2 else -1), 0.9, 0.9 * (0.4 + 0.6 * abs(math.cos(q * 8))))
        elif a <= t < a + 0.8:
            q = (t - a) / 0.8
            klad(can, gazeta(txt), cx + (-90, 100, -150)[i] * q, cy + 40 * q + 900 * q * q, kam, 1.02, (-40, 46, -60)[i] * q, 0.9, 0.9 * (1 - 0.3 * math.sin(math.pi * q)))


def bronia(t):
    """Statek dobija do szarego Londynu, wysiada sześcioro · na murze portret MacGregora, dookoła gazety FRAUD! i HOAX! · każde z sześciorga podpisuje się pod jednym arkuszem ·
    razem unoszą arkusz i zasłaniają nim portret, gazety odbijają się i spadają · ojciec opuszcza rękę i sięga do kieszeni."""
    kam = kam_bronia(t)
    v = int(t * 8 + 1e-6) % 3
    can = plotno((158, 164, 172), 71)
    tlo_sz(can, t, kam)
    szostka(can, t, v, kam, bez=("ojciec",) if t > SIEGA else ())
    if t > SIEGA:
        ojciec_w(can, t - TB, v, kam)
    stol_i_pismo(can, t, kam)
    gazety_leca(can, t, kam)
    winieta(can, (30, 32, 42), 150)
    im = koniec(can, kam)
    return M.smuga(im, kam_bronia(t - 1 / 24), kam) if t > 0.05 else im


def dz_bronia(S_):
    from dzwieki import fale, krok, papier, pisz, stuk, swist
    S_.dodaj(fale(1.8), 0, 0.20)
    for j in range(7):
        S_.dodaj(krok(130, 0.09), IDA + 0.1 + 0.20 * j, 0.16, -300 + 100 * j)
    for i, a in enumerate(PODPIS):
        S_.dodaj(pisz(0.22), a - 0.02, 0.26, SZESC[i][1])
    S_.dodaj(papier(0.5), WGORE, 0.30, 410)
    for i, a in enumerate(UDERZA):
        S_.dodaj(swist(0.30, 400, 1700), a - 0.32, 0.18, 410)
        S_.dodaj(papier(0.16), a, 0.34, 410)


# ---------- wstyd ----------
# słowa lektora: Maybe -0,4 · hurts 0,35–0,7 · unlucky 1,9–2,3 · fooled 3,4–3,8
SPOJRZ, ZLOZY, SERCE = 1.78, 3.40, 4.06
OJ = SZESC[2]


def kam_wstyd(t):
    p0 = M.wprost(tuple((lambda k: (k.x, k.y, k.z))(kam_bronia(TB - 1 / 24))), (OJ[1], 650, 1.5))
    x, y, z = M.kam_tor(t, [(0, p0), (1.3, (OJ[1] + 6, 668, 2.05), ease), (ZLOZY + 0.3, (OJ[1] + 6, 664, 2.16)), (6.5, (420, 600, 1.10), ease)])  # oddalenie: nie on jeden, wszyscy trzymają to oświadczenie
    return Kamera(x, y, z)


@RY
def banknot(k):
    """Banknot Poyais po deszczu: pofalowany, farba lekko spłynęła; k = 1: złożony na pół. Kotwica: środek."""
    w, h = 250, 150
    im = kawalek(w, h, krzywa([(8, 12), (80, 6), (160, 14), (242, 8), (240, 70), (244, 138), (170, 132), (90, 140), (10, 132), (6, 70)], 4), (222, 212, 186) if not k else (206, 196, 172), 95, "gladki", edge=4)
    if not k:
        napis(im, "BANK OF POYAIS", w / 2, 38, 25, (70, 98, 82))
        napis(im, "ONE DOLLAR", w / 2, 84, 34, (70, 98, 82))
        for j in range(5):
            RZ.kr(im, [((40 + 42 * j, 56 + (j * 17) % 30), (42 + 42 * j, 82 + (j * 17) % 30))], (70, 98, 82), 0.5, 4)
        RZ.kr(im, [((w / 2, 10), (w / 2 + 1, 138))], (140, 128, 104), 0.7, 2.4)
    return zrob(im, (w / 2, h / 2), 1.0, kontur=2.4)[0]


def ojciec_w(can, t, v, kam):
    """Ojciec: opuszcza rękę, wyjmuje banknot, patrzy na niego, odwraca wzrok, składa go i chowa przy sercu. t liczone od początku „wstyd” (w „bronia” ujemne)."""
    kto, x, s = OJ
    p = dict(s=s, sq=0.010 * math.sin(t * 2.2), mina="neutral" if t < 0.9 else "smutek" if t < SERCE + 0.5 else "neutral", mrug=mrugniecie(t, 0.3, 1.66, 3.0, 4.5, 5.4))
    p["wz"] = (0, 7) if t < SPOJRZ else (6, -3) if t < ZLOZY - 0.4 else (0, 7) if t < SERCE + 0.5 else (0, 0)
    p["grot"] = tor(t, [(-1, 0), (-0.5, 5, ease), (0.6, 9, ease), (SPOJRZ, 9), (SPOJRZ + 0.5, -8, ease), (ZLOZY - 0.4, -8), (ZLOZY, 8, ease), (SERCE + 0.4, 8), (SERCE + 1.0, 0, ease), (9, 0)]) + szum(t, 4, 0.8)
    od = tor(t, [(-1.0, (168, -552)), (-0.62, (222, -330), ease), (-0.24, (150, 0), ease), (0.10, (150, -6)), (0.50, (212, -110), ease), (0.90, (122, -196), ease), (ZLOZY, (122, -196)), (ZLOZY + 0.34, (44, -190), ease), (SERCE, (70, -196)), (SERCE + 0.36, (58, -214), ease), (9, (58, -214))])
    ol = tor(t, [(-1.0, (-168, -552)), (0.30, (-168, -552)), (0.66, (-250, -330), ease), (1.0, (-122, -196), ease), (ZLOZY, (-122, -196)), (ZLOZY + 0.34, (-44, -190), ease), (SERCE, (-60, -180)), (SERCE + 0.5, (-150, 10), ease), (9, (-150, 10))])
    p["wP"], p["wL"] = od, ol

    def nota(c, info):
        a, b = info["rece"]["P"]["dlon"], info["rece"]["L"]["dlon"]
        if t < 0.0:
            return
        if t < 1.0:  # w prawej dłoni, potem lewa chwyta drugi brzeg
            q = ease(pr(t, 0.6, 0.4))
            klad(c, banknot(0), lerp(a[0], (a[0] + b[0]) / 2, q), lerp(a[1] - 20, (a[1] + b[1]) / 2 - 4, q), kam, 1.0, lerp(60, 0, q), 0.62 * ease(pr(t, 0.02, 0.3)), 0.62)
        elif t < SERCE:
            q = ease(pr(t, ZLOZY, 0.34))
            klad(c, banknot(int(q > 0.5)), (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 4 + 1.2 * math.sin(t * 5), kam, 1.0, 1.2 * math.sin(t * 1.7), 0.62 * lerp(1, 0.44, q), 0.62)
        elif t < SERCE + 0.62:  # pod klapę, za dłonią
            q = ease(pr(t, SERCE + 0.20, 0.42))
            klad(c, banknot(1), a[0] - 16, a[1] + 4, kam, 1.0, 14 * q, 0.273, 0.62 * (1 - q))
    M.cala(can, t + TB, v, kam, kto, x, ZIE, p, nota)


def wstyd(t):
    """Ten sam mur, bliżej: ojciec wyjmuje banknot Poyais · patrzy na niego · odwraca wzrok · składa go na pół i chowa przy sercu, dłoń zostaje na piersi."""
    kam = kam_wstyd(t)
    v = int((t + TB) * 8 + 1e-6) % 3
    can = plotno((158, 164, 172), 71)
    tlo_sz(can, t + TB, kam)
    szostka(can, t + TB, v, kam, bez=("ojciec",))
    ojciec_w(can, t, v, kam)
    stol_i_pismo(can, t + TB, kam)
    winieta(can, (30, 32, 42), 165)
    im = koniec(can, kam)
    return M.smuga(im, kam_wstyd(t - 1 / 24), kam) if t > 0.05 else im


def dz_wstyd(S_):
    from dzwieki import papier
    S_.dodaj(papier(0.24), 0.36, 0.18, 330)
    S_.dodaj(papier(0.3), ZLOZY, 0.24, 330)
    S_.dodaj(papier(0.2), SERCE + 0.2, 0.12, 330)


UJECIA = {"bronia": (bronia, dz_bronia), "wstyd": (wstyd, dz_wstyd)}
