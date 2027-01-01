"""Rekwizyty i nogi obsady wspólne dla wielu ujęć."""
import math

import ludzie as LD
from rysunki_kraj import CZERW, KREM, hat, kawalek, klej, napis, nowy, pr_, px
from wspolne import B3, Q, SK3, Arkusz, Image, ImageDraw, arkusz, cien, elipsa, klad, krzywa, obrys, sh, warstwa, wklej, zrob

RY = arkusz()


@RY
def noga(kto):
    """Jedna noga stojącej postaci. Kotwica: biodro."""
    A = Arkusz(150, 330, 60, 30)
    kol = sh(LD.OSOBY[kto]["kol"], 0.72)
    m = A.wyc([(-26, -16), (24, -16), (20, 120), (19, 246), (-19, 246), (-24, 120)], kol, 2.4, 3, "gnieciony")
    A.kreski([[(20, 10 + j * 15), (3, 17 + j * 15)] for j in range(15)], 2.2, sh(kol, 0.4), m, 210)
    A.wyc(krzywa([(-22, 242), (16, 240), (46, 262), (48, 280), (-24, 280)], 6), (70, 50, 42), 2.4, 2)
    return zrob(A.im, (A.ox, A.oy), SK3, kontur=0, cien_=False)[0]


@RY
def spodnica(kto):
    """Spódnica do ziemi. Kotwica: pas."""
    A = Arkusz(330, 330, 165, 30)
    kol = sh(LD.OSOBY[kto]["kol"], 0.9)
    m = A.wyc(krzywa([(-58, -20), (58, -20), (104, 130), (128, 268), (60, 280), (0, 274), (-60, 280), (-128, 268), (-104, 130)], 6), kol, 2.6, 3, "gnieciony")
    A.kreski([[(x * 0.45, 20 + abs(x) * 0.2), (x, 258)] for x in range(-100, 101, 25)], 2.4, sh(kol, 0.5), m, 200)
    return zrob(A.im, (A.ox, A.oy), SK3, kontur=0, cien_=False)[0]


def stoi(can, v, kam, kto, x, ziemia, p, krok=None, pomiedzy=None):
    """Cała postać na nogach; ziemia = wysokość podłogi, krok = faza chodu (rad) albo None. Zwraca info lalki."""
    s = p.get("s", 1.0)
    y = ziemia - 280 * SK3 * s
    w = warstwa(can)
    if LD.OSOBY[kto]["typ"] == "szal" and kto != "dziecko":
        klad(w, spodnica(kto), x, y + p.get("dy", 0), kam, 1, 0 if krok is None else 3 * math.sin(krok), s, s)
    else:
        for z in (1, -1):
            klad(w, noga(kto), x + z * 24 * s, y + p.get("dy", 0), kam, 1, 0 if krok is None else 20 * z * math.sin(krok), -s if p.get("odb") else s, s)
    can.alpha_composite(cien(obrys(w, 2.2 * Q * s, v), (8 * Q * s, 12 * Q * s), 8 * Q * s, 0.36))
    return LD.osoba(can, v, kam, kto, x, y, p, pomiedzy)


@RY
def walizka(v):
    """Kotwica: rączka."""
    kol = ((150, 92, 56), (106, 74, 86), (178, 132, 72))[v]
    im = nowy(200, 170)
    d = ImageDraw.Draw(im)
    d.arc([px(78), px(6), px(122), px(50)], 180, 360, fill=sh(kol, 0.5) + (255,), width=px(8))
    im = klej(im, kawalek(200, 170, pr_(10, 32, 190, 160), kol, 10 + v, edge=4))
    for x in (40, 146):
        im = klej(im, kawalek(200, 170, pr_(x, 30, x + 14, 162), sh(kol, 0.62), 20 + x, "gladki", edge=2))
    hat(im, 168, 44, 11, 0, 10, 14, -6, sh(kol, 0.4), 0.6, 1.8)
    return zrob(im, (100, 10), 0.9, kontur=2.6)[0]


@RY
def kartka_kal(txt, v=0):
    """Kartka z kalendarza na sznurku. Kotwica: góra."""
    w, h = 260, 190
    im = kawalek(w, h, pr_(8, 14, w - 8, h - 8), (250, 243, 222), 31 + v, "gladki", edge=4)
    im = klej(im, kawalek(w, h, pr_(8, 14, w - 8, 66), CZERW if v == 0 else (92, 146, 84), 33 + v, "gladki", edge=3))
    for x in (60, w - 60):
        ImageDraw.Draw(im).ellipse([px(x - 6), px(24), px(x + 6), px(36)], fill=(70, 44, 34, 255))
    napis(im, txt, w / 2, 122, 48 if len(txt) < 8 else 44)
    return zrob(im, (w / 2, 14), 1.0, kontur=2.8)[0]


@RY
def tabliczka(txt, r=40, kol=KREM, farba=(48, 28, 22), rama=(120, 74, 44)):
    """Drewniana tabliczka z napisem. Kotwica: środek góry."""
    from rysunki_kraj import font
    w = int(font(300).getlength(txt) / 300 * r + 80)
    h = r + 52
    im = kawalek(w, h, pr_(6, 6, w - 6, h - 6), rama, 41, edge=4)
    im = klej(im, kawalek(w, h, pr_(15, 15, w - 15, h - 15), kol, 42, "gladki", edge=3))
    napis(im, txt, w / 2, h / 2 + 1, r, farba)
    return zrob(im, (w / 2, 6), 1.0, kontur=2.8)[0]


@RY
def dymek(txt, r=54, kol=KREM):
    """Wycięta litera albo znak (Zzz, ?!). Kotwica: środek."""
    from rysunki_kraj import font
    w = int(font(300).getlength(txt) / 300 * r + 60)
    im = kawalek(w, r + 44, krzywa([(8, 30), (w / 2, 6), (w - 8, 28), (w - 10, r + 18), (w / 2, r + 38), (10, r + 20)], 6), kol, len(txt) * 5 + r, "gladki", edge=3)
    napis(im, txt, w / 2, (r + 44) / 2, r)
    return zrob(im, (w / 2, (r + 44) / 2), 1.0, kontur=2.6)[0]


@RY
def mgla(v):
    """Kłąb mgły z papieru. Kotwica: środek."""
    w, h = 620, 230
    q = [(10, 170), (60, 96), (150, 104), (214, 40), (320, 26), (400, 76), (500, 66), (600, 150), (560, 206), (330, 216), (90, 212)]
    im = kawalek(w, h, krzywa(q if v else [(w - x, y) for x, y in q], 9), ((226, 230, 226), (240, 240, 232))[v], 51 + v, "gladki", edge=5)
    return zrob(im, (w / 2, h / 2), 1.0, kontur=0)[0]


# ---------- dołożone przy haku: tonowanie, bruk, deszcz, mapa ręczna, statek ----------
_ton = {}


def odcien(s, m):
    """Ten sam wycinek w świetle innego miejsca: barwy razy (r, g, b)."""
    if s is None or s.im.size == (4, 4):
        return s
    k = (id(s), m)
    if k not in _ton:
        from silnik import Spr
        r, g, b, a = s.im.split()
        q = [c.point([min(255, int(v * f)) for v in range(256)]) for c, f in zip((r, g, b), m)]
        _ton[k] = (s, Spr(Image.merge("RGBA", (*q, a)), s.ppu, s.ax, s.ay))
    return _ton[k][1]


def deszcz(can, t, n=70, sila=1.0, kol=(206, 226, 236)):
    """Krople jako cienkie paski papieru, ukośnie, w dwóch planach."""
    import random
    w = warstwa(can)
    d = ImageDraw.Draw(w)
    for i in range(n):
        r = random.Random(i)
        v, dl, a = r.uniform(1.5, 2.3), r.uniform(26, 58), r.uniform(70, 150) * sila
        u = (t * v + r.random()) % 1
        x, y = (r.uniform(-0.05, 1.15) - 0.10 * u) * can.size[0], (u * 1.15 - 0.1) * can.size[1]
        d.line([(x, y), (x - dl * 0.14 * Q, y + dl * Q)], fill=kol + (int(a),), width=max(1, round((1.2 + 1.3 * (i % 3 == 0)) * Q)))
    can.alpha_composite(w)


@RY
def bruk(kol=(84, 98, 108), v=0):
    """Mokry bruk na całą szerokość. Kotwica: środek tylnej krawędzi."""
    import random
    w, h = 1900, 300
    im = kawalek(w, h, pr_(-6, 4, w + 6, h + 6), sh(kol, 0.62), 61 + v, edge=0)
    r = random.Random(3 + v)
    y, j = 8, 0
    while y < h:
        hh, x = 20 + j * 7, -r.uniform(0, 60)
        while x < w:
            ww = (46 + j * 13) * r.uniform(0.8, 1.2)
            W_, H_ = ww + 4, hh + 4
            im = wklej(im, kawalek(W_, H_, krzywa([(3, 4), (ww / 2, 1), (ww - 3, 4), (ww - 2, hh - 5), (ww / 2, hh - 2), (3, hh - 5)], 3), sh(kol, r.uniform(0.86, 1.18)), 500 + int(x) + j, "gladki", edge=1), x, y, 0.35)
            x += ww
        y += hh
        j += 1
    return zrob(im, (w / 2, 4), 1.0, kontur=2.2)[0]


@RY
def kaluza(v=0):
    """Kałuża z odbiciem światła. Kotwica: środek."""
    w, h = 340, 90
    im = kawalek(w, h, krzywa([(14, 48), (60, 20), (140, 26), (200, 10), (290, 22), (326, 50), (270, 74), (170, 68), (90, 80)], 7), (118, 158, 178), 71 + v, "gladki", edge=3, contrast=0.5)
    im = klej(im, kawalek(w, h, krzywa([(90, 44), (160, 36), (236, 40), (200, 52), (120, 54)], 6), (196, 218, 222), 72 + v, "gladki", edge=0), 0.0)
    return zrob(im, (w / 2, h / 2), 1.0, kontur=2.0, cien_=False)[0]


@RY
def chlap(v):
    """Rozprysk wody przy upadku: języki na boki i krople. Kotwica: środek dołu."""
    w, h, cx = 460, 190, 230
    im = nowy(w, h)
    for j, (a, dl) in enumerate(((-78, 96), (-60, 150), (-40, 120), (-20, 150), (4, 104), (24, 146), (44, 124), (62, 156), (80, 100))):
        dl *= (0.92, 1.05)[(j + v) % 2]
        r = math.radians(a + 5 * v)
        c, z = math.sin(r) * 1.25, -math.cos(r)
        x0 = cx + a * 1.5
        q = [(x0 - 24, 184), (x0 + c * dl * 0.5 - 13, 184 + z * dl * 0.55), (x0 + c * dl, 184 + z * dl), (x0 + c * dl * 0.5 + 13, 184 + z * dl * 0.5), (x0 + 24, 184)]
        im = klej(im, kawalek(w, h, krzywa(q, 6), ((166, 204, 218), (196, 224, 232))[j % 2], 81 + j, "gladki", edge=2), 0.15)
        im = klej(im, kawalek(w, h, elipsa_(x0 + c * dl * 1.18, 184 + z * dl * 1.14, 7, 9), (214, 234, 240), 95 + j, "gladki", edge=1), 0.15)
    return zrob(im, (cx, 182), 1.0, kontur=2.2, cien_=False)[0]


def elipsa_(cx, cy, rx, ry):
    return [(cx + rx * math.cos(2 * math.pi * j / 24), cy + ry * math.sin(2 * math.pi * j / 24)) for j in range(24)]


@RY
def mapa_reczna():
    """Składana mapa Poyais z dziurą w kształcie pałacu w środku. Kotwica: środek dziury (300, 200)."""
    import rysunki_kraj as D
    w, h, cx, cy = 600, 480, 300, 200
    im = kawalek(w, h, pr_(8, 8, w - 8, h - 8), (240, 224, 182), 141, edge=5)
    im = klej(im, kawalek(w, h, krzywa([(14, 14), (w - 14, 14), (w - 14, 130), (500, 112), (440, 72), (350, 44), (240, 48), (150, 80), (80, 92), (14, 118)], 6), (126, 184, 184), 142, "gladki", edge=5), 0.3)
    for j in range(12):
        x, y = 34 + (j * 97) % 480, 34 + (j * 17) % 34
        kr(im, [((x, y), (x + 8, y - 5)), ((x + 8, y - 5), (x + 16, y)), ((x + 16, y), (x + 24, y - 5))], (52, 104, 112), 0.6, 2)
    for x, y in ((58, 220), (88, 200), (512, 200), (546, 226)):
        im = klej(im, kawalek(w, h, [(x - 28, y + 24), (x, y - 24), (x + 28, y + 24)], (196, 160, 104), int(x), "gladki", edge=2), 0.25)
        hat(im, x + 4, y - 12, 5, 2, 6, 10, 10, (110, 74, 44), 0.6, 1.6)
    for x, y in ((60, 390), (110, 410), (490, 390), (540, 412)):
        kr(im, [((x, y + 24), (x + 4, y))], (120, 76, 44), 1, 4)
        kr(im, [((x + 4, y), (x + 4 + 18 * math.cos(a), y - 8 + 12 * math.sin(a))) for a in (-2.9, -2.2, -1.2, -0.4, 0.3, 2.8)], (70, 122, 70), 1, 4)
    napis(im, "POYAIS", cx, 412, 64, D.ATRAMENT)
    for x in (w / 3, 2 * w / 3):  # zagięcia
        kr(im, [((x, 10), (x, h - 10))], (120, 92, 60), 0.55, 2.4)
    kr(im, [((10, h / 2), (w - 10, h / 2))], (120, 92, 60), 0.45, 2.2)
    D.wytnij(im, [(cx + x * 1.40, cy + 14 + y * 1.40) for x, y in D.DZIURA])
    return zrob(im, (cx, cy), 1.0, kontur=2.8)[0]


def kr(im, linie, kol, a, gr):
    from rysunki_kraj import kreski
    kreski(im, linie, kol, a, gr)


@RY
def statek(v=0):
    """Trójmasztowiec z boku, dziób w prawo. Kotwica: środek linii wody."""
    w, h, kad = 760, 700, ((92, 60, 44), (60, 54, 72))[v]
    im = nowy(w, h)
    for x, a in ((210, 80), (380, 20), (540, 96)):
        im = klej(im, kawalek(w, h, pr_(x - 6, a, x + 6, 560), (126, 84, 52), 100 + x, edge=1))
        for j, (yy, sz, hh) in enumerate(((a + 24, 62, 90), (a + 122, 82, 120), (a + 252, 98, 150))):
            if yy + hh < 520:
                im = klej(im, kawalek(w, h, krzywa([(x - sz, yy), (x + sz, yy), (x + sz + 16, yy + hh * 0.55), (x + sz + 4, yy + hh), (x, yy + hh - 12), (x - sz + 4, yy + hh), (x - sz + 16, yy + hh * 0.55)], 5), (248, 238, 214), 110 + x + j, "gladki", edge=4))
                hat(im, x + sz - 14, yy + 14, int(hh / 14), 1, 12, 14, -5, (150, 124, 92), 0.6, 1.8)
    kr(im, [((380, 22), (120, 520)), ((380, 22), (700, 470)), ((210, 84), (110, 520)), ((540, 98), (720, 462))], (70, 50, 40), 0.9, 3)
    im = klej(im, kawalek(w, h, [(560, 500), (742, 446), (738, 458), (574, 522)], (126, 84, 52), 131, edge=1))
    k = krzywa([(66, 474), (120, 486), (120, 516), (610, 524), (690, 486), (676, 560), (640, 640), (600, 660), (130, 660), (92, 600)], 5)
    m = klej(im, kawalek(w, h, k, kad, 132, edge=4))
    im = klej(m, kawalek(w, h, krzywa([(80, 548), (640, 558), (662, 556), (656, 586), (92, 580)], 4), (238, 206, 130), 133, "gladki", edge=2))
    for x in range(140, 620, 62):
        im = klej(im, kawalek(w, h, pr_(x, 556, x + 26, 578), (52, 34, 36), x, "gladki", edge=1), 0.2)
    kr(im, [((96 + j * 3, 598 + j * 14), (636 - j * 8, 602 + j * 14)) for j in range(4)], sh(kad, 0.5), 0.7, 2)
    return zrob(im, (370, 646), 1.0, kontur=2.8)[0]


@RY
def worek(v=0):
    """Worek pieniędzy z £. Kotwica: środek dołu."""
    w, h = 150, 170
    kol = ((214, 178, 116), (196, 158, 102))[v]
    im = kawalek(w, h, krzywa([(60, 34), (90, 34), (104, 60), (136, 104), (134, 150), (104, 164), (46, 164), (16, 150), (14, 104), (46, 60)], 7), kol, 141 + v, "gnieciony", edge=4)
    im = klej(im, kawalek(w, h, krzywa([(56, 36), (44, 12), (62, 18), (75, 8), (90, 18), (106, 12), (94, 36)], 5), sh(kol, 1.1), 143, "gladki", edge=3))
    kr(im, [((50, 42), (100, 42))], (150, 52, 46), 1, 8)
    hat(im, 112, 78, 9, 0.6, 9, 12, -5, sh(kol, 0.45), 0.7, 1.9)
    napis(im, "£", 72, 112, 74, (70, 44, 34))
    return zrob(im, (w / 2, 162), 1.0, kontur=2.6)[0]


@RY
def flaga(napis_=True):
    """Flaga Poyais: biała z zielonym krzyżem, na drzewcu. Kotwica: dół drzewca (szpic)."""
    w, h = 250, 250
    im = kawalek(w, h, [(16, 6), (28, 6), (26, 226), (22, 246), (18, 226)], (150, 100, 62), 151, edge=2)
    im = klej(im, kawalek(w, h, krzywa([(26, 16), (90, 8), (160, 24), (240, 12), (236, 132), (160, 144), (90, 126), (26, 136)], 6), (250, 246, 232), 152, "gladki", edge=4))
    im = klej(im, kawalek(w, h, krzywa([(26, 62), (90, 52), (160, 68), (238, 56), (237, 86), (160, 98), (90, 82), (26, 92)], 6), (64, 148, 84), 153, "gladki", edge=2), 0.25)
    im = klej(im, kawalek(w, h, [(116, 12), (146, 18), (146, 138), (116, 132)], (64, 148, 84), 154, "gladki", edge=2), 0.25)
    return zrob(im, (22, 244), 1.0, kontur=2.6)[0]


@RY
def fala(v=0, kol=(96, 164, 178), konce=False):
    """Pas morza z falami; dwa warianty przesunięte; konce: oba końce opadają falą, gdy widać je w kadrze. Kotwica: środek góry."""
    w, h = 1900, 210
    q = [(-6, 40)]
    for j in range(20):
        x = j * 100 + 50 * v
        q += [(x, 34), (x + 34, 10), (x + 62, 16), (x + 56, 32), (x + 84, 40)]
    if konce:
        q = [(4, h - 2), (70, 172), (120, 128), (200, 122), (240, 78), (320, 74)] + [p for p in q if 350 < p[0] < w - 350]
        q += [(w - 320, 74), (w - 240, 78), (w - 200, 122), (w - 120, 128), (w - 70, 172), (w - 4, h - 2)]
        im = kawalek(w, h, krzywa(q, 3), sh(kol, 1 - 0.16 * v), 161 + v, "gladki", edge=5)
    else:
        im = kawalek(w, h, [(-6, h + 6)] + krzywa(q + [(w + 6, 34)], 3)[:-3] + [(w + 6, h + 6)], sh(kol, 1 - 0.16 * v), 161 + v, "gladki", edge=5)
    kr(im, [((40 + j * 88, 74 + (j * 37) % 90), (84 + j * 88, 74 + (j * 37) % 90)) for j in range(21)], sh(kol, 1.5), 0.7, 3)
    return zrob(im, (w / 2, 30), 1.0, kontur=2.4)[0]


@RY
def zalew(kol=(112, 172, 188)):
    """Jedna fala na cały kadr: grzbiet u góry, niżej sama woda. Zakrywa cięcie z plaży na mapę (ruch.zalew). Kotwica: środek grzbietu."""
    w, h = 1960, 1130
    q = [(-6, 74)]
    for j in range(10):
        x = j * 200 - 20
        q += [(x, 66), (x + 72, 16), (x + 130, 26), (x + 118, 58), (x + 170, 76)]
    im = kawalek(w, h, [(-6, h + 6)] + krzywa(q + [(w + 6, 66)], 4)[:-4] + [(w + 6, h + 6)], kol, 167, "gladki", edge=6)
    kr(im, [((20 + (j * 173) % 1900, 130 + j * 21), (20 + (j * 173) % 1900 + 78, 130 + j * 21)) for j in range(46)], sh(kol, 1.5), 0.7, 3.6)
    return zrob(im, (w / 2, 60), 1.0, kontur=3.0)[0]


@RY
def bank(napis_="BANK"):
    """Fasada banku: kolumny, tympanon, schody, ciemne wejście. Kotwica: środek dołu."""
    w, h, cx, k = 780, 800, 390, (222, 216, 190)
    im = nowy(w, h)
    im = klej(im, kawalek(w, h, pr_(60, 210, w - 60, 720), sh(k, 0.72), 171, edge=4))
    im = klej(im, kawalek(w, h, pr_(cx - 78, 330, cx + 78, 720), (40, 60, 52), 172, edge=2))
    for z in (-1, 1):
        im = klej(im, kawalek(w, h, pr_(cx + z * 190 - 34, 360, cx + z * 190 + 34, 560), (58, 84, 78), 173 + z, edge=2))
        kr(im, [((cx + z * 190, 360), (cx + z * 190, 560)), ((cx + z * 190 - 34, 430), (cx + z * 190 + 34, 430)), ((cx + z * 190 - 34, 495), (cx + z * 190 + 34, 495))], sh(k, 0.95), 1, 5)
    for i, x in enumerate((96, 272, 508, 684)):
        im = klej(im, kawalek(w, h, [(x - 30, 292), (x + 30, 292), (x + 35, 706), (x - 35, 706)], k, 176 + i, edge=4))
        kr(im, [((x + a, 304), (x + a * 1.15, 698)) for a in (-17, -4, 9, 20)], sh(k, 0.6), 0.6, 2.6)
        for y in (276, 700):
            im = klej(im, kawalek(w, h, pr_(x - 46, y, x + 46, y + 22), sh(k, 1.06), 180 + i, edge=3))
    im = klej(im, kawalek(w, h, pr_(36, 200, w - 36, 280), k, 185, edge=5))
    im = klej(im, kawalek(w, h, [(16, 206), (cx, 40), (w - 16, 206)], sh(k, 1.05), 186, edge=5))
    im = klej(im, kawalek(w, h, [(110, 188), (cx, 76), (w - 110, 188)], sh(k, 0.8), 187, edge=3))
    im = klej(im, kawalek(w, h, elipsa_(cx, 146, 33, 33), (224, 176, 74), 188, "gladki", edge=3))
    napis(im, "£", cx, 146, 48, (96, 62, 24))
    napis(im, napis_, cx, 241, 62, (48, 62, 54))
    for j in range(3):
        im = klej(im, kawalek(w, h, pr_(44 - j * 18, 720 + j * 24, w - 44 + j * 18, 746 + j * 24), sh(k, 0.92 - 0.06 * j), 190 + j, edge=3))
    hat(im, w - 74, 300, 28, 0, 14, 12, -6, sh(k, 0.4), 0.5, 2)
    return zrob(im, (cx, 790), 1.0, kontur=3.0)[0]


# ---------- bohater na nogach, papiery, drzwi (rozdział 1) ----------
@RY
def noga_b():
    """Noga stojącego bohatera. Kotwica: biodro."""
    A = Arkusz(170, 340, 66, 30)
    m = A.wyc([(-28, -18), (26, -18), (22, 120), (20, 238), (-20, 238), (-25, 120)], B3.CZARNE, 2.4, 3, "gnieciony")
    A.kreski([[(22, 10 + j * 15), (4, 17 + j * 15)] for j in range(14)], 2.2, sh(B3.CZARNE, 0.4), m, 210)
    A.wyc(krzywa([(-24, 236), (18, 232), (52, 256), (56, 280), (-26, 280)], 6), B3.BUT, 2.4, 3)
    A.linia([(-22, 270), (52, 270)], 2.4, sh(B3.BUT, 0.55))
    return zrob(A.im, (A.ox, A.oy), SK3, kontur=0, cien_=False)[0]


def stoi_b(can, t, v, kam, x, ziemia, p, krok=None, pomiedzy=None):
    """Bohater w całości; ziemia = podłoga, krok = faza chodu albo None, p["lewo"]: idzie w lewo."""
    from wspolne import bohater
    s = p.get("s", 1.0)
    y = ziemia - 280 * SK3 * s
    w = warstwa(can)
    for z in (1, -1):
        klad(w, noga_b(), x + z * 24 * s, y + p.get("dy", 0), kam, 1, 0 if krok is None else 22 * z * math.sin(krok), -s if p.get("lewo") else s, s)
    can.alpha_composite(cien(obrys(w, 2.4 * Q * s, v), (8 * Q * s, 12 * Q * s), 8 * Q * s, 0.36))
    return bohater(can, t, v, kam, x, y, p, pomiedzy)


@RY
def kieszen():
    """Wywrócona podszewka pustej kieszeni. Kotwica: góra."""
    im = kawalek(70, 90, krzywa([(18, 6), (52, 6), (58, 40), (50, 76), (34, 84), (18, 74), (12, 40)], 6), (246, 238, 214), 201, "gladki", edge=3)
    kr(im, [((26, 14), (24, 70)), ((44, 14), (46, 68))], (150, 130, 100), 0.6, 2)
    return zrob(im, (35, 8), 1.0, kontur=2.4)[0]


@RY
def cma(v):
    """Ćma z pustej kieszeni. Kotwica: tułów."""
    im = nowy(90, 70)
    for z in (-1, 1):
        q = [(45, 34), (45 + z * 22, 8 + 10 * v), (45 + z * 40, 14 + 18 * v), (45 + z * 34, 40 + 6 * v), (45 + z * 12, 46)]
        im = klej(im, kawalek(90, 70, krzywa(q, 6), (212, 190, 150), 211 + z, "gladki", edge=2), 0.2)
    im = klej(im, kawalek(90, 70, elipsa_(45, 38, 5, 15), (120, 92, 66), 213, "gladki", edge=1), 0.2)
    return zrob(im, (45, 38), 1.0, kontur=2.2, cien_=False)[0]


@RY
def pieczec(r=90):
    """Lakowa pieczęć. Kotwica: środek."""
    w = 2 * r + 60
    c = w / 2
    q = [(c + (r + 9 * math.sin(j * 2.6)) * math.cos(j * 0.3), c + (r + 9 * math.cos(j * 1.9)) * math.sin(j * 0.3)) for j in range(21)]
    im = kawalek(w, w, krzywa(q, 5), (186, 44, 40), 221, "gladki", edge=6)
    im = klej(im, kawalek(w, w, elipsa_(c, c, r * 0.72, r * 0.72), (206, 62, 52), 222, "gladki", edge=5))
    im = klej(im, kawalek(w, w, [(c - r * 0.42, c + r * 0.26), (c - r * 0.48, c - r * 0.26), (c - r * 0.2, c), (c, c - r * 0.42), (c + r * 0.2, c), (c + r * 0.48, c - r * 0.26), (c + r * 0.42, c + r * 0.26)], (232, 110, 86), 223, "gladki", edge=3))
    return zrob(im, (c, c), 1.0, kontur=2.8)[0]


@RY
def bruk_piasek():
    """Piaszczysty brzeg na całą szerokość. Kotwica: środek góry."""
    import random
    w, h, r = 1900, 420, random.Random(2)
    im = kawalek(w, h, krzywa([(-20, 60), (300, 26), (700, 44), (1100, 16), (1500, 40), (w + 20, 24), (w + 20, h + 10), (-20, h + 10)], 6), (222, 192, 128), 231, edge=5)
    kr(im, [((x, y), (x + 34, y + 5)) for x, y in ((r.uniform(0, w), r.uniform(80, h)) for _ in range(70))], (160, 122, 70), 0.5, 2.6)
    return zrob(im, (w / 2, 34), 1.0, kontur=2.4)[0]


@RY
def babel_blota():
    im = kawalek(70, 60, elipsa_(35, 34, 24, 21), (158, 144, 86), 241, "gladki", edge=3)
    kr(im, [((22, 28), (30, 20))], (236, 226, 180), 0.9, 4)
    return zrob(im, (35, 40), 1.0, kontur=2.2, cien_=False)[0]
