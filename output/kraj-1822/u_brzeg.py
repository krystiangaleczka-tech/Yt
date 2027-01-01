"""Miejsce „brzeg i obóz”: ten sam brzeg w czterech porach (brzeg, czekaja, prawda, ofiary). Bez gagów, spokojna kamera (Wytyczne 1.42: ujęcia poważne)."""
import math

import ludzie as LD
import ruch as M
import rysunki_kraj as D
import rzeczy as RZ
import tlum as T
import u_wybrzeze as WY
from PIL import Image, ImageDraw
from rysunki_kraj import ATRAMENT, KREM, hat, kawalek, klej, napis, nowy, pr_, px, wytnij
from wspolne import Kamera, Spr, arkusz, back, clamp, drga, ease, klad, koniec, krzywa, lerp, mrugniecie, plotno, pr, sh, sznur, szum, tor, wej, winieta, wyh, zrob

RY = arkusz()
S, ZIE = 0.533, 966
RODZ = [("ojciec", 0, 0.533), ("matka", 118, 0.516), ("dziecko", 236, 0.396)]

# barwy pory dnia: niebo, mnożnik morza, piasku, zieleni i ludzi
PORY = {
    "dzien": ((214, 218, 200), (0.94, 1.0, 0.98), (1.0, 0.98, 0.98), (0.92, 0.94, 0.90), (1.0, 1.0, 0.98)),
    "zmierzch": ((196, 146, 140), (0.92, 0.70, 0.84), (0.86, 0.72, 0.80), (0.62, 0.58, 0.68), (0.92, 0.82, 0.88)),
    "deszcz": ((74, 88, 112), (0.50, 0.54, 0.70), (0.50, 0.52, 0.68), (0.40, 0.46, 0.56), (0.66, 0.70, 0.84)),
    "wiosna": ((206, 220, 218), (0.92, 1.0, 1.06), (0.96, 0.98, 1.02), (0.84, 0.96, 0.92), (0.96, 0.98, 1.0)),
    "pusto": ((226, 222, 214), (0.98, 0.98, 1.04), (1.02, 1.0, 1.04), (0.88, 0.92, 0.94), (1, 1, 1)),
}


def mieszaj(a, b, u):
    """Pora między dwiema porami, w 12 krokach, żeby wycinki dało się zapamiętać."""
    u = round(clamp(u) * 12) / 12
    return tuple(tuple((round(lerp(p, q, u)) if i == 0 else round(lerp(p, q, u), 3)) for p, q in zip(x, y)) for i, (x, y) in enumerate(zip(PORY[a], PORY[b])))


@RY
def piana(v=0):
    """Pas piany na granicy wody i piasku. Kotwica: środek."""
    w, h = 1900, 70
    q = []
    for j in range(39):
        q.append((j * 50, 40 + 14 * math.sin(j * 1.7 + v * 2) + 8 * math.sin(j * 0.6 + v)))
    g = [(x, y - 20 - 6 * math.sin(x / 90 + v)) for x, y in q]
    im = kawalek(w, h, krzywa(g + q[::-1], 3), (246, 248, 240), 11 + v, "gladki", edge=3)
    return zrob(im, (w / 2, 34), 1.0, kontur=0, cien_=False)[0]


@RY
def mokry():
    """Mokry piasek pod falą. Kotwica: środek góry."""
    w, h = 1900, 130
    im = kawalek(w, h, krzywa([(-20, 10), (500, 6), (1000, 14), (1500, 6), (w + 20, 12), (w + 20, 80), (1400, 104), (900, 84), (400, 110), (-20, 86)], 6), (176, 150, 108), 21, edge=3)
    return zrob(im, (w / 2, 10), 1.0, kontur=0, cien_=False)[0]


def plaza(can, t, kam, pora, fala=None, statki=(), na_piasku=None, brzeg_y=846):
    """Niebo, morze, brzeg z przypływem, piasek. fala: jak daleko woda wchodzi na piasek (0–1, wielka fala do 3); statki: [(x, y, skala, v, przezroczystość)]; na_piasku(): rzeczy, które woda przykrywa."""
    niebo, mo, pi, zi, lu = pora
    can.paste(plotno(niebo, 61), (0, 0))
    f = 0.5 + 0.5 * math.sin(t * 0.95) if fala is None else fala
    for z, (y, par) in enumerate(((716, 0.45), (756, 0.6), (796, 0.75))):
        if z == 1:
            for x, yy, s, v, a in statki:
                klad(can, RZ.odcien(RZ.statek(v), tuple(min(1.1, c + 0.12) for c in lu)), x, yy + 3 * math.sin(t * 1.1 + x), kam, 0.55, 0.9 * math.sin(t * 0.9 + x), s, abs(s), a)
        for x in (-1350, 500, 2350):
            klad(can, RZ.odcien(RZ.fala(z % 2, (126, 170, 172)), mo), x + 18 * math.sin(t * 0.8 + z * 1.7), y + 4 * math.sin(t * 1.2 + z), kam, par, 0, 1.02, 0.9)
    for x in (-1300, 500, 2300):
        klad(can, RZ.odcien(RZ.bruk_piasek(), pi), x, brzeg_y, kam, 1.0, 0, 1.0, 1.0)
        klad(can, RZ.odcien(mokry(), pi), x, brzeg_y + 6, kam, 1.0, 0, 1.02, 0.9)
    if na_piasku:
        na_piasku()
    for j in range(1, math.ceil(58 * f / 62) if f > 1 else 1):  # wielka fala: woda sięga dalej, więc kładzie się kilkoma pasami
        for x in (-1300, 500, 2300):
            klad(can, RZ.odcien(RZ.fala(j % 2, (134, 176, 176)), mo), x + 12 * math.sin(t * 0.8 + j), brzeg_y - 96 + 62 * j, kam, 1.0, 0, 1.02, 0.52)
    for x in (-1300, 500, 2300):
        klad(can, RZ.odcien(RZ.fala(0, (146, 186, 184)), mo), x + 10 * math.sin(t * 0.7), brzeg_y - 96 + 58 * f, kam, 1.0, 0, 1.02, 0.52)
        klad(can, RZ.odcien(piana(int(t * 3) % 2), lu), x + 10 * math.sin(t * 0.7), brzeg_y + 8 + 58 * f, kam, 1.0, 0, 1.0, 0.8)


# ---------- brzeg ----------
# słowa lektora: when they land 0,3 · no city 1,1–1,9 · No opera house 2,3–3,0 · Only trees 3,0–3,8 · the rubble 4,6–5,0 · old settlement 6,1–6,5
MIASTO, OPERA_, DRZEWA, GRUZ, STAW = 1.20, 2.10, 3.00, 4.66, 6.50
X0 = 330  # ojciec na plaży
DZX, DZY, DZS = 470, 446, 5.0  # środek dziury w odwrotnej stronie mapy i skala


@RY
def odwrocie():
    """Odwrotna strona mapy z dziurą po pałacu: patrzymy z dżungli. Kotwica: środek dziury. Jednostka rysunku = 2 jednostki sceny."""
    w, h, cx, cy = 1500, 840, 750, 400
    im = kawalek(w, h, pr_(6, 6, w - 6, h - 6), (206, 188, 150), 31, edge=4)
    RZ.kr(im, [((w * j / 5, 10), (w * j / 5, h - 10)) for j in range(1, 5)] + [((10, h * j / 3), (w - 10, h * j / 3)) for j in (1, 2)], (140, 114, 80), 0.6, 3)
    q = [(cx + (x * -0.93) * DZS / 2, cy + (5 + (y - 5) * 0.93) * DZS / 2) for x, y in D.PALAC]
    b = krzywa([(x * 1.0, y) for x, y in q], 1)
    im = klej(im, kawalek(w, h, [(cx + (x - cx) * 1.035, cy + (y - cy) * 1.035) for x, y in b], (244, 234, 206), 32, "gladki", edge=5), 0.2)
    wytnij(im, b)
    return zrob(im, (cx, cy), 2.0, kontur=2.4)[0]


@RY
def gruz(v):
    """Omszałe kamienie po dawnej osadzie. Kotwica: środek dołu."""
    w, h = 620, 330
    im = nowy(w, h)
    bl = [((20, 190, 190, 320), 0), ((170, 210, 330, 322), 1), ((310, 180, 470, 320), 2), ((450, 220, 600, 324), 0), ((70, 90, 230, 200), 1), ((220, 110, 370, 216), 2)] if v == 0 else [((30, 220, 230, 322), 1), ((210, 200, 380, 322), 0), ((370, 230, 590, 324), 2), ((120, 120, 290, 226), 2)]
    for j, ((x0, y0, x1, y1), k) in enumerate(bl):
        kol = ((150, 148, 136), (128, 130, 122), (166, 160, 144))[k]
        im = klej(im, kawalek(w, h, krzywa([(x0 + 8, y0 + 6), ((x0 + x1) / 2, y0 - 4), (x1 - 8, y0 + 8), (x1, (y0 + y1) / 2), (x1 - 6, y1 - 4), ((x0 + x1) / 2, y1), (x0 + 6, y1 - 6), (x0, (y0 + y1) / 2)], 4), kol, 41 + j + 10 * v, edge=6))
        hat(im, x1 - 26, y0 + 22, 6, 1, 12, 16, -6, sh(kol, 0.45), 0.6, 2.2)
        im = klej(im, kawalek(w, h, krzywa([(x0 + 4, y0 + 14), (x0 + 20, y0 - 10), ((x0 + x1) / 2, y0 - 12), (x1 - 16, y0 - 6), (x1 - 4, y0 + 16), ((x0 + x1) / 2 + 20, y0 + 22), ((x0 + x1) / 2 - 24, y0 + 12)], 5), (98, 136, 80), 61 + j + 10 * v, "gladki", edge=3), 0.25)
    return zrob(im, (w / 2, 322), 1.0, kontur=2.8)[0]


def _start_br():
    """Rodzina na plaży dokładnie tam, gdzie stała na pokładzie w ostatniej klatce „macgregor”."""
    import u_nabrzeze as NB
    t = 9.66
    k = NB.kam_macgregor(t)
    xs = NB.SX0 + NB.odplyw_m(t)
    return M.wprost(M.kadr_za(k, (xs + 600, NB.POKLAD + 66 + 5 * math.sin(t * 1.3)), (X0, ZIE)), (DZX, 506, 0.72))


def kam_brzeg(t):
    p0 = _start_br()
    x, y, z = M.kam_tor(t, [(0, p0), (0.15, p0), (DRZEWA - 0.1, (X0 + 110, 640, 1.42), ease), (DRZEWA + 1.5, (DZX, 506, 0.72), ease), (GRUZ + 0.4, (DZX, 506, 0.72)), (GRUZ + 1.9, (DZX + 60, 690, 1.02), ease), (9, (DZX + 60, 690, 1.05))])
    return Kamera(x, y, z)


def brzeg(t):
    """Rodzina z walizkami, już na piasku; uśmiechy gasną · dziecko podnosi papierową operę i szuka jej w krajobrazie, opuszcza · odjazd: stoją w dziurze mapy, patrzymy na nich z dżungli ·
    w dole omszałe kamienie dawnej osady · ojciec stawia walizkę."""
    import u_pracownia as PR
    kam = kam_brzeg(t)
    v = int(t * 8 + 1e-6) % 3
    can = plotno((214, 218, 200), 61)
    pora = PORY["dzien"]
    plaza(can, t, kam, pora, statki=((1020, 742, 0.62, 0, 1),))
    lu = pora[4]
    for i, (kto, x, s) in enumerate((("lekarz", 60, 0.50), ("dama", 780, 0.48), ("kupiec", 930, 0.50), ("oc_mlody", -60, 0.48), ("oc_wdowa", 180, 0.47))):  # reszta pasażerów, dalej od nas
        wz = 1 if (t + i * 0.7) % 3 < 1.5 else -1
        T.stoi(can, kam, kto, x, ZIE - 34, s, 1 if x < DZX else -1, "smutek" if t > GRUZ + 0.5 + 0.2 * i else "neutral" if t > MIASTO + 0.15 * i else "radosc", "walizka", wz=wz, ton=(0.94, 0.95, 0.93), mrug=mrugniecie(t + i * 0.8, 2.0, 4.2, 6.1))
    for i, (kto, dx, s) in enumerate(RODZ):
        gas = MIASTO + 0.22 * i
        rad = t < gas
        p = dict(s=s, mina="radosc" if rad else "neutral" if t < GRUZ + 0.3 * i else "smutek", wz=1 if t < 2.0 + 0.3 * i or 4.0 < t < 5.4 else -1, grot=5 * math.sin(t * 0.9 + i), sq=0.008 * math.sin(t * 2.4 + i), mrug=not rad and mrugniecie(t, 1.9 + 0.3 * i, 3.6 + 0.2 * i, 5.6 + 0.3 * i, 7.4))
        wal = [ease(pr(t, STAW + 0.3 * i, 0.5)), 1, 1][i] if i == 0 else 0  # ojciec odstawia walizkę
        if i == 0:
            c = ease(pr(t, 1.6, 0.4)) * (1 - ease(pr(t, 4.2, 0.4)))
            a, b = tor(c, [(0, (-128, 24)), (0.5, (-262, -200)), (1, (-150, -474))])
            p["wL"], p["dL"] = (a, b), "otwarta" if c > 0.4 else "piesc"
            p["wP"] = (134, 34 + 26 * wal)
            p["kuc"] = 26 * math.sin(math.pi * pr(t, STAW, 0.7))
        elif i == 1:
            p["wP"] = (124, 34)
        else:
            c = ease(pr(t, OPERA_, 0.34)) * (1 - ease(pr(t, DRZEWA + 0.5, 0.6)))
            a, b = tor(c, [(0, (108, 30)), (0.5, (236, -190)), (1, (176, -500))])
            p["wP"], p["wL"] = (a, b), (-108, 34)
            p["grot"] = lerp(p["grot"], 8, c)

        def trzyma(cn, info, i=i, s=s, wal=wal):
            d = info["rece"]["P"]["dlon"]
            l = info["rece"]["L"]["dlon"]
            k = (0.93, 0.89, 0.62)[i]
            if i == 2:
                klad(cn, RZ.walizka(2), *l, kam, 1.0, 2 * math.sin(t), k, k)
                klad(cn, PR.opera(False), d[0], d[1] - 4, kam, 1.0, 3 * math.sin(t * 1.4), 0.34, 0.34)
            elif i == 0 and wal >= 1:
                klad(cn, RZ.walizka(0), x_od(0) + 74, ZIE - 150 * k + 6, kam, 1.0, 0, k, k)
            else:
                klad(cn, RZ.walizka(i), *d, kam, 1.0, 2 * math.sin(t + i), k, k)
        if i == 0 and wal >= 1:
            p["wP"] = (134, 34 + 26 * (1 - ease(pr(t, STAW + 0.5, 0.4))))
        M.cala(can, t, v, kam, kto, X0 + dx, ZIE, p, trzyma)
    # po naszej stronie: odwrotna strona mapy, dżungla, kamienie
    klad(can, odwrocie(), DZX, DZY, kam, 1.0)
    for i, (x, y, s, rot) in enumerate(((-690, 1010, 1.2, 0), (1640, 1010, 1.2, 0), (-420, 1010, 0.8, 0), (1390, 1010, 0.86, 0))):
        klad(can, RZ.odcien(WY.pien(i % 2), (0.52, 0.62, 0.54)), x, y, kam, 1.06, rot, s, 1.3)
    klad(can, RZ.odcien(gruz(0), (0.82, 0.88, 0.84)), 130, 1072, kam, 1.08, 0, 0.92, 0.80)
    klad(can, RZ.odcien(gruz(1), (0.82, 0.88, 0.84)), 850, 1076, kam, 1.08, 0, 0.92, 0.80)
    for i in range(9):
        klad(can, RZ.odcien(WY.kepa(i % 2), (0.56, 0.68, 0.58)), -900 + 330 * i, 1130 + 24 * (i % 2), kam, 1.12, 1.6 * math.sin(t * 1.2 + i), 0.86, 0.72)
    for i, (x, y, rot, s, vv) in enumerate(((-420, 120, 30, 2.2, 0), (-560, 380, -6, 2.4, 1), (1420, 90, 150, 2.2, 2), (1540, 400, 186, 2.4, 0), (-180, -20, 64, 1.9, 1), (1150, -30, 118, 1.9, 0), (800, -150, 100, 1.7, 2))):  # liście przed obiektywem
        klad(can, RZ.odcien(D.lisc(vv), (0.48, 0.60, 0.52)), x, y, kam, 1.16, rot + 3 * math.sin(t * 1.1 + i), s, s)
    winieta(can, (12, 24, 16), 150)
    im = koniec(can, kam)
    return M.smuga(im, kam_brzeg(t - 1 / 24), kam) if t > 0.05 else im


x_od = lambda i: X0 + RODZ[i][1]


def dz_brzeg(S_):
    from dzwieki import cykady, fale, papier, stuk
    S_.dodaj(fale(S_.T), 0, 0.26)
    S_.dodaj(cykady(S_.T - DRZEWA), DRZEWA, 0.12)
    S_.dodaj(papier(0.16), OPERA_ + 0.1, 0.16, 560)
    S_.dodaj(papier(0.3), DRZEWA + 0.4, 0.12)
    S_.dodaj(stuk(110, 0.2), STAW + 0.5, 0.34, 330)


# ---------- czekaja ----------
# słowa lektora: a mistake 1,1 · camp 2,3–2,7 · shore 3,0–3,4 · wait 3,8–4,2 · government 5,0–5,4 · The rain 5,7–6,1 · finds them first 6,1–7,3 · the fever 8,0–8,4
NAM, ZMRK, SWIECE, DESZCZ, NOTY, WROC, GASNA = (2.10, 2.50, 2.90, 3.30), 3.3, (4.30, 4.56, 4.82, 5.08), 5.60, 6.06, 7.56, (8.30, 8.92, 9.52)
NX = [-250, 150, 640, 1050]


@RY
def namiot(co):
    """Namiot z żagla: "plotno" z rozchylonym wejściem albo "wnetrze" (to, co widać w wejściu). Kotwica: środek dołu."""
    w, h, cx = 460, 400, 230
    if co == "wnetrze":
        im = kawalek(w, h, [(cx, 110), (cx + 92, 388), (cx - 92, 388)], (150, 134, 120), 71, edge=0)
        return zrob(im, (cx, 388), 1.0, kontur=0)[0]
    im = kawalek(w, h, pr_(cx - 6, 4, cx + 6, 70), (126, 88, 58), 72, edge=1)
    im = klej(im, kawalek(w, h, krzywa([(cx, 26), (cx + 60, 130), (cx + 130, 270), (cx + 214, 392), (cx, 396), (cx - 214, 392), (cx - 130, 270), (cx - 60, 130)], 4), (236, 226, 202), 73, edge=6))
    RZ.kr(im, [((cx + z * 12, 60), (cx + z * a, 384)) for z in (-1, 1) for a in (110, 160)], (168, 150, 122), 0.7, 3)
    wytnij(im, [(cx, 120), (cx + 84, 398), (cx - 84, 398)])
    for z in (-1, 1):
        im = klej(im, kawalek(w, h, krzywa([(cx + z * 2, 112), (cx + z * 40, 230), (cx + z * 96, 392), (cx + z * 62, 392), (cx + z * 20, 250)], 5), (250, 242, 222), 75 + z, "gladki", edge=4))
    return zrob(im, (cx, 392), 1.0, kontur=2.8)[0]


@RY
def swieca():
    """Ogarek świecy na kamieniu. Kotwica: środek dołu."""
    im = kawalek(80, 90, pr_(29, 30, 51, 78), (246, 236, 208), 81, "gladki", edge=3)
    im = klej(im, kawalek(80, 90, krzywa([(10, 84), (22, 68), (58, 68), (70, 84)], 5), (140, 134, 126), 82, "gladki", edge=2))
    return zrob(im, (40, 84), 1.0, kontur=2.2)[0]


@RY
def plomyk():
    im = kawalek(40, 60, krzywa([(20, 6), (30, 30), (26, 50), (14, 50), (10, 30)], 6), (255, 214, 110), 83, "gladki", edge=1)
    im = klej(im, kawalek(40, 60, krzywa([(20, 26), (25, 40), (20, 50), (15, 40)], 6), (255, 244, 200), 84, "gladki", edge=0), 0.0)
    return zrob(im, (20, 50), 1.0, kontur=0, cien_=False)[0]


@RY
def poswiata():
    """Ciepłe światło w namiocie. Kotwica: środek."""
    import numpy as np
    w = 260
    y, x = np.mgrid[0:2 * w, 0:2 * w]
    r = np.hypot(x - w, y - w) / w
    im = Image.new("RGBA", (2 * w, 2 * w), (255, 196, 96, 0))
    im.putalpha(Image.fromarray((np.clip(1 - r, 0, 1) ** 1.5 * 215).astype(np.uint8)))
    return Spr(im, 2.0, w, w)


@RY
def cien_spi(v):
    """Cień leżącego człowieka na płótnie. Kotwica: środek dołu."""
    im = Image.new("RGBA", (px(200), px(90)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.polygon([(px(a), px(b)) for a, b in krzywa([(30, 84), (36, 58), (70, 46 + 6 * v), (120, 50), (180, 70), (186, 84)], 6)], fill=(84, 52, 44, 210))
    d.ellipse([px(12), px(44), px(48), px(80)], fill=(84, 52, 44, 210))
    return Spr(im, px(1000) / 1000, px(100), px(84))


def oboz_namiot(can, t, kam, x, y, stoi, swieci, pora, ziarno=0, zlozony=0.0, kto=True):
    """Namiot stojący na tyle, ile `stoi` (0–1); swieci 0–1 = świeca w środku."""
    if stoi <= 0:
        return
    sk = 0.90
    klad(can, RZ.odcien(namiot("wnetrze"), tuple(lerp(c * 0.62, 1.1, swieci) for c in pora[4])), x, y, kam, 1.0, 0, sk, sk * stoi)
    if swieci > 0:
        mig = 1 + 0.05 * math.sin(t * 17 + ziarno) + 0.04 * math.sin(t * 29 + 2 * ziarno)
        klad(can, poswiata(), x, y - 90, kam, 1.0, 0, 1.0 * mig, 1.1 * mig, 0.9 * swieci)
        if kto:
            klad(can, cien_spi(ziarno % 2), x + 14, y - 6, kam, 1.0, 0, 0.56, 0.56 * (1 + 0.03 * math.sin(t * 2.2 + ziarno)), swieci)
        klad(can, swieca(), x - 34, y - 4, kam, 1.0, 0, 0.60, 0.60)
        klad(can, plomyk(), x - 34, y - 34, kam, 1.0, 4 * math.sin(t * 9 + ziarno), 0.62 * mig * swieci, 0.7 * mig * swieci)
    klad(can, RZ.odcien(namiot("plotno"), pora[4]), x, y, kam, 1.0, 0.5 * math.sin(t * 1.5 + ziarno), sk, sk * stoi)
    if swieci > 0:
        klad(can, poswiata(), x, y - 110, kam, 1.0, 0, 0.9, 1.3, 0.34 * swieci)


@RY
def banknot_mokry(k):
    """Banknot Poyais rozmiękły w deszczu, k = 0–4: farba spływa, papier się rwie. Kotwica: środek."""
    w, h = 210, 150
    q = [(6 + 3 * k, 8 + 2 * k), (70, 6 + 6 * k * (k > 2)), (140, 8), (204 - 4 * k, 10 + 3 * k), (202 - 6 * k, 60), (204 - 3 * k, 112 - 2 * k), (150, 114), (92, 112 - 9 * k * (k > 2)), (40, 114), (8 + 2 * k, 110 - 3 * k), (10 + 5 * k * (k > 1), 60)]
    kol = tuple(round(lerp(a, b, k / 4)) for a, b in zip((244, 234, 206), (178, 170, 156)))
    f = tuple(round(lerp(a, b, k / 5)) for a, b in zip((48, 84, 62), (120, 134, 124)))
    im = kawalek(w, h, krzywa(q, 4), kol, 91, "gladki", edge=3)
    if k < 4:
        napis(im, "BANK OF POYAIS", 105, 34, 20, f)
        napis(im, "ONE DOLLAR", 105, 70, 28, f)
    for j in range(3 * k):  # zacieki
        x = 30 + (j * 53) % 150
        RZ.kr(im, [((x, 40 + (j * 17) % 34), (x + 3, 62 + (j * 17) % 34 + 9 * k))], f, 0.5, 4 + k)
    m = Image.new("RGBA", im.size, (0, 0, 0, 0))
    m.paste(im, (0, 0))
    return zrob(m, (105, 60), 1.0, kontur=2.2)[0]


def kam_czekaja(t):
    x, y, z = M.kam_tor(t, [(0, (400, 600, 1.34)), (1.7, (400, 600, 1.40)), (2.5, (400, 590, 1.0), ease), (5.5, (400, 590, 1.03)), (NOTY, (400, 600, 1.06)), (NOTY + 0.74, (330, 890, 2.3), ease), (WROC - 0.2, (330, 892, 2.4)), (10.7, (400, 600, 0.86), ease)])  # oddalenie: ostatnie światła w wielkiej nocy
    return Kamera(x, y, z)


def czekaja(t):
    """Rodzina na tym samym brzegu ogląda przewodnik z każdej strony · stają cztery namioty z żagla · zapada zmierzch, siadają na walizkach i patrzą w morze, w namiotach zapalają się świece ·
    deszcz, wchodzą do środka · banknoty Poyais rozmiękają na piasku · świece gasną, jedna po drugiej, zostaje ostatnia."""
    kam = kam_czekaja(t)
    v = int(t * 8 + 1e-6) % 3
    zm = pr(t, ZMRK, 1.7)
    noc = pr(t, DESZCZ - 0.1, 0.9)
    pora = mieszaj("dzien", "zmierzch", zm) if noc <= 0 else mieszaj("zmierzch", "deszcz", noc)
    can = plotno((214, 218, 200), 61)
    plaza(can, t, kam, pora)
    for i, x in enumerate(NX):
        stoi = ease(pr(t, NAM[i], 0.7)) * (1 + 0.02 * drga(t, NAM[i] + 0.6, 1, 2, 4))
        sw = pr(t, SWIECE[i], 0.25)
        kol = [2, 0, 3]  # kolejność gaśnięcia, zostaje namiot rodziny (1)
        if i in kol:
            a = GASNA[kol.index(i)]
            sw *= 1 - pr(t, a, 0.45) if t > a - 0.3 else 1
            if a - 0.3 < t < a:
                sw *= 0.7 + 0.3 * math.sin(t * 40)
        oboz_namiot(can, t, kam, x, 958 - 10 * (i % 2), stoi, sw, pora, i, kto=t > WROC)
        if i in kol:  # smużka dymu po zgaszonej świecy
            u = (t - GASNA[kol.index(i)] - 0.2) / 1.4
            if 0 < u < 1:
                for j in range(3):
                    klad(can, RZ.odcien(D.dym(j % 2), (0.9, 0.95, 1.05)), x - 20 + 26 * u + 10 * math.sin(3 * u + j), 850 - (90 + 40 * j) * u, kam, 1.0, 20 * u, 0.18 + 0.2 * u, 0.18 + 0.2 * u, 0.5 * (1 - u))
    ludzie_ob(can, t, v, kam, pora)
    # banknoty na piasku
    for j in range(7):
        x, y = 60 + (j * 173) % 640, 930 + (j * 37) % 66
        k = int(clamp((t - NOTY - 0.45 - 0.04 * j) / 0.21, 0, 4)) if t > DESZCZ else 0
        spada = ease(pr(t, 1.5 + 0.12 * j, 0.5))
        if spada > 0:
            klad(can, RZ.odcien(banknot_mokry(k), pora[4]), x, lerp(y - 260, y, spada), kam, 1.02, (j * 67) % 90 - 45 + 90 * (1 - spada), 0.52, (0.40 - 0.02 * k))
    if t > DESZCZ:
        s = pr(t, DESZCZ, 0.8)
        RZ.deszcz(can, t, int(190 * s), 1.0 * s, (170, 190, 214))
        for j in range(12):  # rozpryski na piasku
            u = (t * 2.1 + j * 0.37) % 1
            klad(can, RZ.odcien(RZ.chlap(j % 2), pora[1]), -260 + (j * 197 + int(t * 2.1 + j * 0.37) * 71) % 1400, 936 + (j * 23) % 60, kam, 1.03, 0, 0.09, 0.10 * math.sin(math.pi * u) * s + 0.001)
    winieta(can, (20, 20, 40), int(130 + 70 * noc))
    im = koniec(can, kam)
    return M.smuga(im, kam_czekaja(t - 1 / 24), kam) if t > 0.05 else im


OB = [("ojciec", 330, 0.56), ("matka", 470, 0.54), ("dziecko", 580, 0.42), ("lekarz", 60, 0.52), ("oc_mlody", -90, 0.52), ("oc_wdowa", 800, 0.50), ("kupiec", 930, 0.52)]
DOM = [1, 1, 1, 0, 0, 2, 3]  # do którego namiotu wchodzi


def ludzie_ob(can, t, v, kam, pora):
    ton = pora[4]
    for i in (3, 4, 5, 6, 0, 1, 2):
        kto, x, s = OB[i]
        nx = NX[DOM[i]] + (10 * (i % 3) - 10)
        wst = DESZCZ + 0.14 + 0.06 * (i % 4)  # wstaje i idzie do wejścia; do środka wchodzi, kiedy kamera patrzy nisko, na banknoty
        wch = NOTY + 0.74 + 0.05 * (i % 4)
        if t > wst + 0.30:
            u, g = pr(t, wst + 0.30, wch - wst - 0.30), pr(t, wch, 0.55)
            if g >= 1:
                continue
            T.idzie(can, t, kam, kto, lerp(x, nx, ease(u)), lerp(ZIE + 8, 962, u) - 10 * g, s * lerp(1, 0.70, ease(pr(u, 0.45, 0.55))) * lerp(1, 0.72, g), 1 if nx > x else -1, 1.5, 0.2 * i, "neutral", "", ton=tuple(c * lerp(1, 0.5, g) for c in ton))
            if g > 0:  # już w wejściu: płachta jest przed nim
                klad(can, RZ.odcien(namiot("plotno"), ton), NX[DOM[i]], 958 - 10 * (DOM[i] % 2), kam, 1.0, 0.5 * math.sin(t * 1.5 + DOM[i]), 0.90, 0.90)
            continue
        siad = ease(pr(t, 3.9 + 0.08 * i, 0.5)) * (1 - ease(pr(t, wst, 0.30)))
        mina = "neutral" if t < 5 or i % 2 else "smutek"
        p = dict(s=s, mina=mina, wz=1, grot=3 * math.sin(t * 0.8 + i), sq=0.008 * math.sin(t * 2.2 + i), mrug=mrugniecie(t + 0.37 * i, 1.0, 2.9, 4.7), kuc=118 * s * siad / 0.6 * 1.0)
        if siad > 0:
            p["stopy"] = ((-52 * siad - 30 * (1 - siad), 0), (52 * siad + 30 * (1 - siad), 0))
        if i == 0 and t < 2.0:  # przewodnik obracany w dłoniach
            p["wP"], p["wL"] = (86, -190), (-86, -190)
        elif NAM[1] < t < 3.7 and i in (0, 4):  # stawiają maszt
            p["wL"], p["dL"] = (-206, -420), "piesc"
        elif i == 0 and siad >= 1:
            c = ease(pr(t, 4.5, 0.4))
            a, b = tor(c, [(0, (128, 24)), (0.5, (262, -200)), (1, (150, -474))])
            p["wP"], p["dP"] = (a, b), "otwarta" if c > 0.4 else "piesc"
        if siad > 0.05 and i != 2:
            klad(can, RZ.odcien(RZ.walizka(i % 2), ton), x, 852 + 12, kam, 1.0, 0, 0.80, 0.80)

        def mapa_(c, info, i=i, s=s):
            if i == 0 and t < 2.0:
                a, b = info["rece"]["L"]["dlon"], info["rece"]["P"]["dlon"]
                klad(c, RZ.odcien(RZ.mapa_reczna(), ton), (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 2, kam, 1.0, tor(t, [(0, 0), (0.7, 0), (1.05, 90, ease), (1.4, 90), (1.75, 180, ease)]), 0.30, 0.30)
        M.cala(can, t, v, kam, kto, x, ZIE + 8, p, mapa_)
        if i != 2 and siad < 0.05:
            klad(can, RZ.odcien(RZ.walizka(i % 2), ton), x + 74, 852 + 14, kam, 1.02, 0, 0.80, 0.80)


def dz_czekaja(S_):
    from dzwieki import deszcz, fale, papier, rzecz, stuk, swist
    S_.dodaj(fale(S_.T), 0, 0.22)
    for a in (0.72, 1.42):
        S_.dodaj(papier(0.24), a, 0.22, 330)
    for i, a in enumerate(NAM):
        S_.dodaj(rzecz("tkanina", swist(0.5)), a, 0.16, NX[i])
        for j in range(3):
            S_.dodaj(rzecz("szewc", stuk(260, 0.1)), a + 0.3 + 0.16 * j, 0.16, NX[i])
    for i, a in enumerate(SWIECE):
        S_.dodaj(rzecz("pioro", swist(0.2)), a, 0.10, NX[i])
    if S_.T > DESZCZ:  # w pierwszej części kwestii („czekaja”) deszcz jeszcze nie pada
        S_.dodaj(deszcz(S_.T - DESZCZ), DESZCZ, 0.34)
    for i, a in enumerate(GASNA):
        S_.dodaj(rzecz("dmuch", swist(0.4)), a, 0.20, NX[[2, 0, 3][i]])


# ---------- walizki na brzegu (prawda, ofiary) ----------
# 25 walizek na 250 osób; po fali zostaje siedem: tyle z dwudziestu pięciu, ile ocalało
WAL = [(-352 + 196 * i + 14 * math.sin(i * 2.3), 926, 0.52, i % 3, 3 * math.sin(i * 1.7)) for i in range(8)] + [(-420 + 194 * i + 16 * math.sin(i * 1.9 + 1), 992, 0.60, (i + 1) % 3, 4 * math.sin(i * 2.9)) for i in range(9)] + [(-330 + 206 * i + 14 * math.sin(i * 2.7 + 2), 1064, 0.68, (i * 2) % 3, 3 * math.sin(i * 1.3)) for i in range(8)]
ZOST = (2, 6, 9, 13, 15, 19, 22)  # numery walizek, które zostają
PAN = 19  # przy tej leży pantofelek


def walizki(can, kam, ton, ktore):
    for i in ktore:
        x, y, k, v, r = WAL[i]
        klad(can, RZ.odcien(RZ.walizka(v), ton), x, y - 150 * k, kam, 1.0, r, k, k)


# ---------- prawda ----------
# słowa lektora: a ship 0,35–0,7 · finds them 1,1–1,5 · An official 1,5–1,9 · Belize 2,7–3,0 · has to tell them 3,0–4,2 · no such country 5,0–6,1
STAT, WSTAJ, OFIC, OTW, POKAZ, ZLOZ, OPU = 0.02, 0.30, 1.30, 2.76, 3.40, 5.06, 6.10
BX, BS, BM = 806, 0.60, 0.50  # urzędnik i skala mapy
PRZ = [("oc_mlody", -96, 0.52), ("oc_wdowa", 104, 0.50), ("ojciec", 330, 0.56), ("matka", 470, 0.54), ("dziecko", 592, 0.42)]


@RY
def pol(z, co):
    """Połowa składanej mapy: z = -1 lewa, 1 prawa; co: "mapa", "opera" (z papierową operą na zgięciu) albo "okladka" (pusty papier z zewnątrz). Kotwica: zgięcie, środek dziury."""
    import u_pracownia as PR
    m = RZ.mapa_reczna()
    im = m.im.copy()
    if co == "opera":
        o = PR.opera(False)
        k = 0.62 * m.ppu / o.ppu
        q = o.im.resize((round(o.im.size[0] * k), round(o.im.size[1] * k)), Image.LANCZOS)
        im.alpha_composite(q, (round(m.ax - o.ax * k), round(m.ay + 96 * m.ppu - o.ay * k)))
    if co == "okladka":
        k = kawalek(600, 480, pr_(8, 8, 592, 472), (222, 204, 160), 143, edge=5)
        return pol_wytnij(zrob(k, (300, 200), 1.0, kontur=2.8)[0], z)
    return pol_wytnij(Spr(im, m.ppu, m.ax, m.ay), z)


def pol_wytnij(m, z):
    c = round(m.ax)
    if z < 0:
        return Spr(m.im.crop((0, 0, c, m.im.size[1])), m.ppu, c, m.ay)
    return Spr(m.im.crop((c, 0) + m.im.size), m.ppu, 0, m.ay)


def kam_prawda(t):
    p0 = M.wprost(M.kadr_za(kam_czekaja(10.15), (400, 850), (400, 850)), (400, 592, 1.02))
    my = 966 - (M.BIODRO - 4) * BS - 150 * BS
    x, y, z = M.kam_tor(t, [(0, p0), (0.15, p0), (1.9, (560, 616, 1.10), ease), (OTW - 0.1, (610, 630, 1.16)), (POKAZ, (BX - 60, my - 34, 1.86), ease), (OPU, (BX - 50, my - 40, 2.04)), (7.7, (400, 650, 1.02), ease), (9, (400, 650, 1.02))])
    return Kamera(x, y, z)


def prawda(t):
    """Wiosna, ten sam obóz: dwa miejsca przy walizkach są puste · na horyzoncie żagiel, dziecko wskazuje, wstają · wchodzi urzędnik z Belize, rozkłada mapę · dziecko przystawia papierową operę do dziury po pałacu ·
    urzędnik składa mapę na pół, opera znika w zgięciu, z zewnątrz papier jest pusty · nikt się nie rusza, odjazd."""
    kam = kam_prawda(t)
    v = int(t * 8 + 1e-6) % 3
    pora = PORY["wiosna"]
    ton = pora[4]
    can = plotno(pora[0], 61)
    u = ease(pr(t, STAT, 1.9))
    plaza(can, t, kam, pora, statki=((lerp(1700, 1010, u), 742, -lerp(0.30, 0.60, u), 0, 1),))
    for i, x in enumerate(NX):  # namioty po zimie: trzy przysiadły
        klad(can, RZ.odcien(namiot("wnetrze"), tuple(c * 0.58 for c in ton)), x, 958 - 10 * (i % 2), kam, 1.0, 0, 0.90, 0.90 * (0.80, 1, 0.74, 0.84)[i])
        klad(can, RZ.odcien(namiot("plotno"), tuple(c * 0.95 for c in ton)), x, 958 - 10 * (i % 2), kam, 1.0, (-5, 0, 6, -4)[i] + 0.5 * math.sin(t * 1.5 + i), 0.90, 0.90 * (0.80, 1, 0.74, 0.84)[i])
    for x, vv in ((-10, 1), (690, 0)):  # miejsca lekarza i kupca: same walizki
        klad(can, RZ.odcien(RZ.walizka(vv), ton), x, 852, kam, 1.0, 0, 0.72, 0.72)
    my = 966 - (M.BIODRO - 4) * BS - 150 * BS
    # urzędnik z Belize
    if t > OFIC:
        w = pr(t, OFIC, 1.26)
        bx = lerp(1560, BX, 1 - (1 - w) ** 1.4)
        roz = ease(pr(t, OTW, 0.42)) * (1 - ease(pr(t, ZLOZ, 0.86)))  # 1 = mapa otwarta
        opad = ease(pr(t, OPU + 0.5, 0.8))
        hw = lerp(34, 262 * BM, roz) / BS
        hy = lerp(-150, -92, opad)
        p = dict(s=BS, mina="neutral" if t < OPU else "smutek", wz=-1 if t < 6.4 else 2, mrug=mrugniecie(t, 2.4, 4.6, 6.3, 7.6), sq=0.008 * math.sin(t * 2.6),
                 grot=tor(t, [(0, 0), (ZLOZ + 0.2, 0), (ZLOZ + 0.5, -5, ease), (ZLOZ + 0.9, 5, ease), (OPU + 0.3, -3, ease), (OPU + 0.7, 6, ease), (9, 7)]))
        if w < 1:
            p.update(chod=t * 1.7, dlk=88, wys=54, kier=-1)
        p["wP"], p["wL"], p["dP"], p["dL"] = (hw, hy), (-hw, hy), "piesc", "piesc"

        def mapa_(c, info):
            a, b = info["rece"]["L"]["dlon"], info["rece"]["P"]["dlon"]
            mx, y = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 8
            if roz > 0.03:
                co = "opera" if t > POKAZ + 0.86 else "mapa"
                for zz in (-1, 1):
                    klad(c, RZ.odcien(pol(zz, co), tuple(q * lerp(0.72 if zz > 0 else 0.86, 1, roz) for q in ton)), mx, y, kam, 1.0, 0, BM * max(0.02, roz), BM)
            okl = 1 - roz if t > ZLOZ else 1 - ease(pr(t, OTW - 0.1, 0.2))
            if t < OTW or t > ZLOZ + 0.60:
                klad(c, RZ.odcien(pol(1, "okladka"), ton), mx - 75 * okl, y, kam, 1.0, 0, BM * okl, BM)
        M.cala(can, t, v, kam, "bennet", bx, ZIE, p, mapa_)
    for i, (kto, x, s) in enumerate(PRZ):
        wst = WSTAJ + (0.55, 0.62, 0.34, 0.44, 0.0)[i]
        siad = 1 - ease(pr(t, wst, 0.42))
        p = dict(s=s, mina="smutek" if t < wst + 0.1 or t > ZLOZ + 0.9 + 0.12 * i else "radosc" if kto == "dziecko" and t < 2.2 else "neutral", wz=1, grot=3 * math.sin(t * 0.8 + i) + (6 * ease(pr(t, OPU + 0.2 + 0.1 * i, 0.9))), sq=0.008 * math.sin(t * 2.2 + i), mrug=mrugniecie(t + 0.31 * i, 0.4, 2.2, 4.4, 7.1), kuc=118 * s * siad / 0.6)
        if siad > 0:
            p["stopy"] = ((-52 * siad - 30 * (1 - siad), 0), (52 * siad + 30 * (1 - siad), 0))
        dx = 0
        if kto == "dziecko":
            kr_ = pr(t, POKAZ - 0.30, 0.45)
            dx = 74 * ease(kr_)
            if 0 < kr_ < 1:
                p.update(chod=t * 2.2, dlk=70, wys=50, kier=1)
            wsk = ease(pr(t, WSTAJ, 0.26)) * (1 - ease(pr(t, 1.7, 0.4)))
            pok = ease(pr(t, POKAZ + 0.10, 0.60)) * (1 - ease(pr(t, POKAZ + 1.06, 0.5)))
            a, b = tor(wsk, [(0, (118, 30)), (1, (272, -330))])
            a, b = lerp(a, 262, pok), lerp(b, -244, pok)
            p["wP"], p["dP"] = (a, b), "wskazuje" if wsk > 0.5 else "piesc"
        elif kto == "ojciec":
            wsk = ease(pr(t, 0.98, 0.4)) * (1 - ease(pr(t, 2.3, 0.5)))
            a, b = tor(wsk, [(0, (-128, 24)), (0.5, (-262, -200)), (1, (-150, -474))])
            p["wL"], p["dL"] = (a, b), "otwarta" if wsk > 0.4 else "piesc"
        if siad > 0.05 and kto != "dziecko":
            klad(can, RZ.odcien(RZ.walizka(i % 2), ton), x, 864, kam, 1.0, 0, 0.80, 0.80)

        def niesie(c, info, kto=kto):
            if kto == "dziecko" and t <= POKAZ + 0.86:  # opera w dłoni; od przystawienia należy do mapy
                import u_pracownia as PR
                d = info["rece"]["P"]["dlon"]
                q = ease(pr(t, POKAZ + 0.10, 0.70))
                klad(c, RZ.odcien(PR.opera(False), ton), lerp(d[0], BX, q ** 3), lerp(d[1] + 30, my - 8 + 48, q ** 3), kam, 1.0, 5 * math.sin(t * 2) * (1 - q), 0.31, 0.31)
        M.cala(can, t, v, kam, kto, x + dx, ZIE + 8, p, niesie)
    walizki(can, kam, ton, (17, 18, 19, 20, 22, 23))
    winieta(can, (30, 34, 40), 130)
    im = koniec(can, kam)
    return M.smuga(im, kam_prawda(t - 1 / 24), kam) if t > 0.05 else im


def dz_prawda(S_):
    from dzwieki import fale, krok, papier, stuk, swist
    S_.dodaj(fale(S_.T), 0, 0.26)
    for a in (0.50, 0.86):
        S_.dodaj(swist(0.26, 1500, 2700), a, 0.07, 1200)
    for j in range(4):
        S_.dodaj(krok(120, 0.10), OFIC + 0.12 + 0.30 * j, 0.16, 1300 - 140 * j)
    S_.dodaj(papier(0.34), OTW, 0.26, BX)
    S_.dodaj(papier(0.16), POKAZ + 0.8, 0.18, BX)
    S_.dodaj(papier(0.7), ZLOZ + 0.1, 0.34, BX)


# ---------- ofiary ----------
# słowa lektora: two hundred and fifty 0,0–1,1 · sailed 1,9 · two ships 3,0–3,4 · At least 3,8–4,2 · a hundred and eighty 5,0–5,7 · died 6,1; potem cisza
FALA_, SZCZYT, COFA = 4.30, 5.70, 6.30
CIECIE = 8.80  # koniec ujęcia (film.WYCINEK)


def woda(t):
    """Jak daleko sięga woda: spokojny przypływ, a na „a hundred and eighty died” jedna fala przez całą plażę."""
    spok = 0.45 + 0.35 * math.sin(t * 0.95 - 0.6)
    w = ease(pr(t, FALA_, SZCZYT - FALA_)) * (1 - ease(pr(t, COFA, 1.7)))
    return lerp(spok, 4.05, w)


@RY
def slad():
    """Odcisk buta w piasku. Kotwica: środek."""
    im = Image.new("RGBA", (px(60), px(40)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([px(4), px(8), px(38), px(30)], fill=(120, 92, 60, 150))
    d.ellipse([px(40), px(11), px(56), px(28)], fill=(120, 92, 60, 150))
    return Spr(im, px(1000) / 1000, px(30), px(20))


def kam_ofiary(t):
    x0, y0, _, r0, k0 = WAL[PAN][0], WAL[PAN][1], 0, 0, 0
    x, y, z = M.kam_tor(t, [(0, (x0 + 34, y0 - 60, 2.1)), (1.3, (x0 + 34, y0 - 60, 2.1)), (4.1, (410, 690, 0.98), ease), (COFA + 0.2, (430, 726, 1.04)), (8.8, (x0 + 34, y0 - 110, 1.70), ease)])
    return Kamera(x, y, z)


def ofiary(t):
    """Ten sam brzeg, pusty: dwadzieścia pięć walizek, ślady butów, na horyzoncie odpływają dwa statki · jedna fala przechodzi przez całą plażę i cofa się · zostaje siedem walizek, śladów nie ma · cisza, najazd na niedokończony pantofelek · jedna fala podnosi się na cały kadr i zakrywa cięcie."""
    kam = kam_ofiary(t)
    pora = PORY["pusto"]
    ton = pora[4]
    can = plotno(pora[0], 61)
    po = t > (SZCZYT + COFA) / 2  # woda przykrywa wtedy wszystko
    stat = [(lerp(860, 1330, pr(t, 0, 9.4)), 744, 0.30, 0, 1), (lerp(560, 990, pr(t, 0, 9.4)), 742, 0.27, 1, 1)]

    def rzeczy():
        if not po:
            for r in range(5):
                for j in range(9):
                    x = -300 + 330 * r + 30 * math.sin(r * 2 + j) + 16 * (-1) ** j
                    klad(can, slad(), x + 14 * j, 880 + 25 * j, kam, 1.0, 62 + 10 * math.sin(r + j), 0.62, 0.62)
        for i in sorted(range(25), key=lambda i: WAL[i][1]):
            if po and i not in ZOST:
                continue
            walizki(can, kam, ton, (i,))
            if i == PAN:
                klad(can, RZ.odcien(pantof(), ton), WAL[i][0] + 84, WAL[i][1] - 20, kam, 1.0, -6, 0.46, 0.46)
    plaza(can, t, kam, pora, fala=woda(t), statki=stat, na_piasku=rzeczy)
    winieta(can, (30, 30, 40), 140)
    M.zalew(can, t - CIECIE)  # fala zakrywa plażę i cięcie na mapę
    return koniec(can, kam)


def pantof():
    import u_pracownia as PR
    return PR.pantofelek()


def dz_ofiary(S_):
    from dzwieki import fale, rzecz, swist, zalew
    S_.dodaj(fale(S_.T), 0, 0.24)
    S_.dodaj(rzecz("fala", swist(3.8), d=5.0), FALA_ - 0.7, 0.34)
    S_.dodaj(zalew(M.ZAL_W + M.ZAL_Z), CIECIE - M.ZAL_W, 0.34)


UJECIA = {"brzeg": (brzeg, dz_brzeg), "czekaja": (czekaja, dz_czekaja), "prawda": (prawda, dz_prawda), "ofiary": (ofiary, dz_ofiary)}
