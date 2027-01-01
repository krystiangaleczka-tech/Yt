"""Krótkie ujęcia wstawione w długie kwestie, część 2: namiot, podpisy, powoz, globus, rzad. Wnętrze z cieniem, stół z góry, jazda z boku, rzecz na cały kadr, szereg w głąb."""
import math
import random

import dzwieki as DZ
import ludzie as LD
import numpy as np
import ruch as M
import rysunki_kraj as D
import rzeczy as RZ
import tlum as T
import u_brzeg as BR
import u_nowe as N1
import u_paryz as PA
import u_pracownia as PR
import u_sala as SA
import u_stoisko as US
import u_szary as SZ
import wspolne as C
from PIL import Image, ImageDraw
from rysunki_kraj import ATRAMENT, CZERW, KREM, ZLOTO, hat, kawalek, klej, napis, nowy, pr_, px
from u_nowe import kamera
from wspolne import Kamera, Spr, arkusz, back, clamp, drga, ease, klad, koniec, krzywa, lerp, mrugniecie, plotno, pr, sh, sznur, szum, tor, warstwa, wej, winieta, wyh, zrob

RY = arkusz()


# ---------- namiot: cień opery na płótnie ----------
@RY
def plotno_n(co):
    """Wnętrze namiotu: "tyl" (trójkątna ściana, na której widać cień) albo "bok" (lewa połać, prawa to odbicie). Kotwica: środek dołu / prawy dolny róg."""
    if co == "tyl":
        w, h = 1120, 940
        im = kawalek(w, h, krzywa([(560, 10), (760, 330), (930, 640), (1110, 930), (560, 934), (10, 930), (190, 640), (360, 330)], 4), (236, 196, 132), 811, edge=4)
        RZ.kr(im, [((560 + z_ * 14, 60), (560 + z_ * a, 926)) for z_ in (-1, 1) for a in (130, 320)], (190, 142, 92), 0.7, 4)
        RZ.kr(im, [((560 + 46 * j - 230, 930), (560 + 46 * j - 226, 912)) for j in range(11)], (150, 108, 70), 0.7, 3)
        return zrob(im, (560, 930), 1.0, kontur=3)[0]
    w, h = 760, 1010
    im = kawalek(w, h, krzywa([(750, 10), (600, 300), (400, 640), (196, 1000), (4, 1004), (4, 4), (400, 4)], 3), (176, 128, 92), 812, edge=4)
    RZ.kr(im, [((740 - 60 * j, 20 + 30 * j), (190 - 70 * j, 990)) for j in range(1, 4)], (132, 92, 68), 0.7, 4)
    return zrob(im, (190, 1000), 1.0, kontur=3)[0]


@RY
def cien_opery():
    """Cień papierowej opery na płótnie. Kotwica: środek dołu."""
    o = PR.opera(0)
    from PIL import ImageChops, ImageFilter
    okna = o.im.convert("RGB").split()[1].point(lambda q: 255 if q > 84 else 70)  # przez wycięte okna przechodzi światło
    a = ImageChops.multiply(o.im.getchannel("A"), okna)
    a = a.filter(ImageFilter.GaussianBlur(2.2 * o.ppu)).point(lambda q: int(q * 0.66))
    im = Image.new("RGBA", o.im.size, (70, 36, 40, 255))
    im.putalpha(a)
    return Spr(im, o.ppu, o.ax, o.ay)


@RY
def kropla():
    im = kawalek(30, 56, krzywa([(15, 4), (24, 32), (15, 50), (6, 32)], 6), (176, 206, 226), 821, "gladki", edge=1)
    return zrob(im, (15, 40), 1.0, kontur=1.8)[0]


NZ = 960
DZX, DZS = 206, 0.74  # dziecko
SWX, SWY = 452, 984  # świeca na ziemi
KAP = [(0.95, 1.30, 640, 372), (1.28, 1.62, DZX + 156, 642), (1.60, 2.0, 120, 520)]  # krople: start, lądowanie, x, skąd


def kam_namiot(t):
    u = pr(t, -0.3, 2.6)  # oddalenie od zabawki i jej cienia do całej rodziny
    u = u * u * (3 - 2 * u)
    return Kamera(lerp(330, 400, u), lerp(690, 592, u), math.exp(lerp(math.log(1.62), 0, u)))


def namiot_w(t):
    """Wnętrze namiotu przy świecy: dziecko trzyma papierową operę przed płomieniem, na płótnie rośnie jej wielki cień, rodzice patrzą na niego z nadzieją. Pierwsza kropla spada z płótna, dziecko podnosi wzrok."""
    kam = kam_namiot(t)
    v = int(t * 8 + 1e-6) % 3
    can = plotno((74, 52, 58), 65)
    klad(can, plotno_n("tyl"), 400, 900, kam, 0.97)
    mig = 1 + 0.035 * math.sin(t * 17) + 0.03 * math.sin(t * 29)
    klad(can, BR.poswiata(), 430, 620, kam, 0.97, 0, 3.1 * mig, 2.6 * mig, 0.75)
    u = ease(pr(t, 0.0, 1.0))
    drz = 1.6 * math.sin(t * 2.1) + 0.5 * math.sin(t * 17)
    klad(can, cien_opery(), 420 + 10 * math.sin(t * 1.9), 760, kam, 0.97, 0.5 * drz, lerp(0.95, 1.34, u) * (1 + 0.012 * math.sin(t * 17)), lerp(0.95, 1.34, u) * (1 + 0.02 * math.sin(t * 13)))
    for z in (-1, 1):
        klad(can, plotno_n("bok"), 400 + z * 596, 1000, kam, 1.0, 0.25 * math.sin(t * 2.3 + z), -1.14 * z, 1)
    klad(can, RZ.odcien(BR.mokry(), (0.62, 0.50, 0.44)), 400, 906, kam, 1.0, 0, 1.3, 1.5)
    # rodzice na walizkach, patrzą na cień
    for i, (kto, x, s) in enumerate((("ojciec", 700, 0.78), ("matka", 900, 0.76))):
        klad(can, RZ.odcien(RZ.walizka(i % 2), (0.94, 0.76, 0.62)), x, 858, kam, 1.0, 0, 1.0, 1.0)
        p = dict(s=s, mina="radosc" if i and t < 1.3 else "neutral", wz=(-7, -5), grot=-6 + 1.5 * math.sin(t * 1.4 + i), lean=-3, sq=0.008 * math.sin(t * 2.2 + i), kuc=118 * s / 0.6, stopy=((-52, 0), (52, 0)), mrug=mrugniecie(t + 0.5 * i, 0.9))
        q = warstwa(can)
        M.cala(q, t, v, kam, kto, x, NZ + 20, p)
        can.alpha_composite(ton_(q, (1.02, 0.84, 0.70)))
    # dziecko z papierową operą
    g = ease(pr(t, 1.48, 0.16))
    x, s = DZX, DZS
    p = dict(s=s, mina="zdziwienie" if g > 0.5 else "radosc", wz=(5, -7) if g < 0.5 else (2, -9), grot=lerp(4, -5, g) + math.sin(t * 2), lean=3, sq=0.008 * math.sin(t * 2.6), kuc=150 * s / 0.6, stopy=((-70, 0), (70, 0)), wP=(206, -132 + 5 * math.sin(t * 2.1)), dP="piesc")

    def trzyma(c, info):
        d_ = info["rece"]["P"]["dlon"]
        klad(c, RZ.odcien(PR.opera(0), (1.05, 0.9, 0.74)), d_[0] + 34, d_[1] - 16, kam, 1.0, drz + 4, 0.40, 0.40)
    q = warstwa(can)
    M.cala(q, t, v, kam, "dziecko", x, NZ + 30, p, trzyma)
    can.alpha_composite(ton_(q, (1.06, 0.88, 0.72)))
    # świeca
    klad(can, BR.swieca(), SWX, SWY, kam, 1.02, 0, 1.25, 1.25)
    klad(can, BR.plomyk(), SWX, SWY - 62, kam, 1.02, 4 * math.sin(t * 9), 1.35 * mig, 1.5 * mig)
    klad(can, BR.poswiata(), SWX, SWY - 90, kam, 1.02, 0, 0.9 * mig, 0.9 * mig, 0.6)
    for a, b, kx, y0 in KAP:
        if t > a:
            w = pr(t, a, b - a)
            y1 = NZ + 10 if kx != DZX + 156 else 700
            if w < 1:
                klad(can, kropla(), kx, lerp(y0, y1, wej(w)), kam, 1.02, 0, 0.8, 0.8 + 0.5 * w)
            elif t < b + 0.3:
                klad(can, RZ.odcien(RZ.chlap(0), (0.9, 0.86, 0.9)), kx, y1 + 4, kam, 1.02, 0, 0.13, 0.15 * math.sin(math.pi * pr(t, b, 0.3)) + 0.001)
    winieta(can, (34, 14, 24), 215)
    return kamera(kam_namiot)(t, koniec(can, kam))


def ton_(w, m):
    r, g, b, a = w.split()
    return Image.merge("RGBA", (*(c.point([min(255, int(i * f)) for i in range(256)]) for c, f in zip((r, g, b), m)), a))


def dz_namiot(S_):
    S_.dodaj(DZ.fale(S_.T), 0, 0.05, 400)
    S_.dodaj(DZ.papier(0.3), 0.1, 0.14, 300)
    for a, b, x, _ in KAP:
        S_.dodaj(DZ.pop(900, 0.07), b, 0.24, x)
    S_.dodaj(DZ.deszcz(S_.T), 0, 0.03, 400)


# ---------- podpisy: sześć głów z góry ----------
@RY
def zgory(kto):
    """Osoba widziana z góry: barki i nakrycie głowy, przodem w górę. Kotwica: środek głowy."""
    fr, cz, kol, typ = {"oc_mlody": ((112, 128, 112), (92, 88, 70), None, "kaszkiet"), "matka": ((70, 104, 150), (244, 232, 204), (150, 84, 52), "czepek"), "ojciec": ((92, 84, 66), (96, 82, 62), None, "kaszkiet"),
                       "oc_stary": ((96, 104, 104), (82, 88, 96), None, "kaszkiet"), "oc_wdowa": ((74, 78, 98), (240, 230, 206), (70, 54, 48), "czepek"), "oc_kowal": ((120, 84, 60), (40, 32, 34), (232, 180, 146), "lysy")}[kto]
    w, h, cx, cy = 420, 300, 210, 130
    im = nowy(w, h)
    sz_ = {"oc_kowal": 196, "matka": 158, "oc_wdowa": 156}.get(kto, 172)
    im = klej(im, kawalek(w, h, krzywa([(cx - sz_, 190), (cx - sz_ + 26, 120), (cx - 70, 92), (cx, 84), (cx + 70, 92), (cx + sz_ - 26, 120), (cx + sz_, 190), (cx + sz_ - 40, 250), (cx, 270), (cx - sz_ + 40, 250)], 6), fr, 831 + len(kto), edge=4))
    RZ.kr(im, [((cx + z * (sz_ - 40), 120), (cx + z * (sz_ - 60), 246)) for z in (-1, 1)], sh(fr, 0.55), 0.8, 4)
    for z in (-1, 1):
        hat(im, cx + z * (sz_ - 30), 160, 8, 0, 9, 12, -5, sh(fr, 0.5), 0.6, 2)
    if typ == "kaszkiet":
        im = klej(im, kawalek(w, h, krzywa([(cx - 66, 84), (cx, 32), (cx + 66, 84), (cx + 40, 104), (cx - 40, 104)], 6), sh(cz, 0.66), 841, edge=3))  # daszek
        im = klej(im, kawalek(w, h, RZ.elipsa_(cx, cy, 80, 72), cz, 842, edge=4))
        RZ.kr(im, [((cx, cy), (cx + 74 * math.cos(a), cy + 66 * math.sin(a))) for a in (0.5, 1.6, 2.7, 3.7, 5.7)], sh(cz, 0.6), 0.7, 3)
        im = klej(im, kawalek(w, h, RZ.elipsa_(cx, cy, 10, 9), sh(cz, 1.2), 843, edge=1))
    elif typ == "czepek":
        im = klej(im, kawalek(w, h, krzywa([(cx - 84, 110), (cx - 58, 52), (cx, 34), (cx + 58, 52), (cx + 84, 110), (cx + 66, 180), (cx, 206), (cx - 66, 180)], 7), cz, 844, edge=5))
        im = klej(im, kawalek(w, h, krzywa([(cx - 50, 60), (cx, 40), (cx + 50, 60), (cx, 74)], 6), kol, 845, edge=2))
        RZ.kr(im, [((cx + 20 * j, 196 - 3 * j * j), (cx + 12 * j, 120)) for j in range(-3, 4)], sh(cz, 0.66), 0.7, 3)
    else:
        im = klej(im, kawalek(w, h, RZ.elipsa_(cx, cy, 72, 78), cz, 846, edge=5))
        im = klej(im, kawalek(w, h, RZ.elipsa_(cx, cy - 8, 52, 54), kol, 847, "gladki", edge=3))
        hat(im, cx + 30, cy - 30, 5, 0, 8, 12, -5, sh(kol, 0.7), 0.5, 2)
    return zrob(im, (cx, cy), 1.0, kontur=3)[0]


@RY
def rekaw(kto):
    """Ręka widziana z góry, 300 długości, z dłonią trzymającą pióro; dłoń w prawo. Kotwica: bark."""
    fr = {"oc_mlody": (112, 128, 112), "matka": (70, 104, 150), "ojciec": (92, 84, 66), "oc_stary": (96, 104, 104), "oc_wdowa": (74, 78, 98), "oc_kowal": (232, 222, 200)}[kto]
    w, h, cy = 360, 110, 55
    im = nowy(w, h)
    im = klej(im, kawalek(w, h, krzywa([(262, cy - 18), (300, cy - 24), (326, cy - 8), (322, cy + 16), (290, cy + 24), (262, cy + 18)], 6), (238, 186, 152), 851, "gladki", edge=3))
    RZ.kr(im, [((304, cy - 20), (324, cy - 12)), ((308, cy - 6), (328, cy - 2)), ((304, cy + 8), (322, cy + 10))], (150, 96, 76), 0.9, 3)
    im = klej(im, kawalek(w, h, krzywa([(8, cy - 40), (130, cy - 36), (264, cy - 26), (268, cy + 26), (130, cy + 38), (8, cy + 40)], 4), fr, 852, edge=4))
    im = klej(im, kawalek(w, h, pr_(256, cy - 25, 274, cy + 25), (250, 244, 228), 853, "gladki", edge=2))
    hat(im, 70, cy + 20, 9, 18, -1, 10, -6, sh(fr, 0.5), 0.6, 2.2)
    return zrob(im, (20, cy), 1.0, kontur=2.8)[0]


PSK, PSY = 1.20, 560  # arkusz: skala i środek
PODP = [0.10 + 0.27 * i for i in range(6)]
GL = [("oc_mlody", -46, 1), ("matka", 130, -1), ("ojciec", 330, 1), ("oc_stary", 480, -1), ("oc_wdowa", 700, 1), ("oc_kowal", 850, -1)]  # x głowy; 1 = stoi na dole, −1 = z góry kadru


def kam_podpisy(t):
    u = pr(t, -0.3, 2.7)  # oddalenie od pierwszego podpisu do całego stołu
    u = u * u * (3 - 2 * u)
    return Kamera(lerp(250, 400, u), lerp(650, 592, u), math.exp(lerp(math.log(1.66), 0, u)))


def podpisy(t):
    """Stół widziany z góry: sześć osób dookoła jednego arkusza STATEMENT. Jedna po drugiej sięgają po papier i zostawiają podpis, na koniec wszystkie ręce się cofają, podpisów jest sześć."""
    kam = kam_podpisy(t)
    can = plotno((112, 94, 88), 66)
    for x, z in ((-470, 0), (400, 1)):
        klad(can, RZ.odcien(N1.deski_g(z), (0.82, 0.90, 0.96)), x, 86, kam)
    n = sum(t > a + 0.15 for a in PODP)
    klad(can, SZ.pismo(n), 400, PSY, kam, 1, -0.6, PSK, PSK)
    from u_szary import pioro
    kol = sorted(range(6), key=lambda i: PODP[i])
    for i in kol:
        kto, hx, z = GL[i]
        y = PSY + z * 338
        a = PODP[i]
        bx, by = hx + z * 118, y - z * 40  # prawy bark
        sx = 400 + (28 + 122 * i + 8 - 390) * PSK
        q = ease(pr(t, a - 0.30, 0.26)) * (1 - ease(pr(t, a + 0.24, 0.26)))
        pis = pr(t, a, 0.20)
        cx, cy = lerp(bx - z * 24, sx + 134 * pis, q), lerp(by - z * 120, PSY + 92 * PSK + 9 * math.sin(pis * 21) * (0 < pis < 1), q)
        r = math.degrees(math.atan2(cy - by, cx - bx))
        dl = math.hypot(cx - bx, cy - by)
        for lx in (-1,):  # druga ręka leży na blacie
            klad(can, rekaw(kto), hx - z * 118, y - z * 40, kam, 1.0, -90 * z + 10, 0.42, 0.8)
        klad(can, rekaw(kto), bx, by, kam, 1.0, r, dl / 300, 0.86)
        if q > 0.02:
            klad(can, pioro(), cx, cy, kam, 1.01, 18 + 6 * math.sin(t * 40) * (0 < pis < 1), 0.95, 0.95)
        klad(can, zgory(kto), hx, y + z * 10 - z * 12 * q, kam, 1.02, (0 if z > 0 else 180) + 2 * math.sin(t * 1.7 + i), 0.98, 0.98)
    winieta(can, (30, 32, 42), 170)
    return kamera(kam_podpisy)(t, koniec(can, kam))


def dz_podpisy(S_):
    for i, a in enumerate(PODP):
        S_.dodaj(DZ.pisz(0.24), a, 0.30, 100 + 120 * i)
    S_.dodaj(DZ.papier(0.2), 1.75, 0.16, 400)


# ---------- powóz: z Londynu do Paryża ----------
@RY
def powoz_(co):
    """Powóz: "pudlo" z oknem na wylot (kotwica: środek dołu), "kolo" (oś), "stragan" złożony na dachu (środek dołu)."""
    if co == "kolo":
        w, c = 360, 180
        im = kawalek(w, w, RZ.elipsa_(c, c, 170, 170), (150, 44, 44), 861, edge=3)
        D.wytnij(im, RZ.elipsa_(c, c, 142, 142))
        for j in range(5):
            a = j * math.pi / 5
            q = [(c + 150 * math.cos(a) + 9 * k * math.sin(a), c + 150 * math.sin(a) - 9 * k * math.cos(a)) for k in (-1, 1)] + [(c - 150 * math.cos(a) + 9 * k * math.sin(a), c - 150 * math.sin(a) - 9 * k * math.cos(a)) for k in (1, -1)]
            im = klej(im, kawalek(w, w, q, (222, 170, 72), 862 + j, edge=2), 0.4)
        im = klej(im, kawalek(w, w, RZ.elipsa_(c, c, 30, 30), (150, 44, 44), 868, edge=2))
        return zrob(im, (c, c), 1.0, kontur=3)[0]
    if co == "stragan":
        w, h = 700, 170
        im = nowy(w, h)
        for j, y in enumerate((150, 128)):
            im = klej(im, kawalek(w, h, pr_(20 + 24 * j, y - 12, 680 - 20 * j, y + 10), (164, 108, 62), 871 + j, edge=3))
        for j in range(9):  # zwinięta markiza
            x = 60 + 64 * j
            im = klej(im, kawalek(w, h, krzywa([(x, 62), (x + 34, 52), (x + 66, 62), (x + 66, 112), (x + 34, 120), (x, 112)], 5), (CZERW, KREM)[j % 2], 874 + j, "gladki", edge=3))
        for x in (150, 530):
            im = klej(im, kawalek(w, h, pr_(x - 9, 44, x + 9, 164), (120, 84, 54), 885 + x, edge=2))
        return zrob(im, (w / 2, 162), 1.0, kontur=3)[0]
    w, h = 940, 620
    k = (40, 62, 92)
    im = kawalek(w, h, krzywa([(60, 60), (470, 34), (880, 60), (892, 300), (820, 520), (700, 590), (240, 590), (120, 520), (48, 300)], 6), k, 891, edge=5)
    im = klej(im, kawalek(w, h, pr_(30, 34, 910, 78), sh(k, 0.66), 892, edge=4))
    im = klej(im, kawalek(w, h, krzywa([(262, 110), (470, 96), (678, 110), (684, 394), (256, 394)], 3), ZLOTO, 893, edge=4))
    D.wytnij(im, krzywa([(288, 134), (470, 122), (652, 134), (656, 370), (284, 370)], 3))
    im = klej(im, kawalek(w, h, pr_(250, 404, 690, 424), ZLOTO, 894, edge=2))
    for x in (150, 790):
        im = klej(im, kawalek(w, h, krzywa([(x - 56, 130), (x, 120), (x + 56, 130), (x + 54, 380), (x, 394), (x - 54, 380)], 4), sh(k, 1.28), 895 + x, edge=3))
    im = klej(im, kawalek(w, h, RZ.elipsa_(470, 500, 40, 46), ZLOTO, 897, edge=2))  # herb
    im = klej(im, kawalek(w, h, RZ.elipsa_(470, 500, 28, 33), (64, 118, 84), 898, edge=2))
    hat(im, 760, 440, 12, 10, 4, 12, -6, sh(k, 0.5), 0.6, 2.2)
    return zrob(im, (470, 590), 1.0, kontur=3.2)[0]


PWX = 400
JAZDA = lambda t: 1500 * t
GRAN = 1180  # gdzie w świecie kończy się Londyn


def kam_powoz(t):
    u = pr(t, -0.3, 2.6)  # oddalenie od twarzy w oknie do całego powozu i szyldu
    u = u * u * (3 - 2 * u)
    return Kamera(400, lerp(590, 560, u), math.exp(lerp(math.log(1.74), 0, u)))


def powoz(t):
    """Powóz pędzi: w oknie MacGregor w kapeluszu z piórami, dłoń na sercu jak u ojca przed chwilą. Na dachu złożone stoisko. Za nim Londyn zmienia się w jasny Paryż, a szyld na dachu obraca się z COUNTRY FOR SALE na PAYS À VENDRE."""
    kam = kam_powoz(t)
    v = int(t * 8 + 1e-6) % 3
    x0 = JAZDA(t)
    k = ease(pr(t, 0.75, 0.55))  # niebo jaśnieje
    can = Image.blend(plotno((150, 158, 170), 71), plotno((178, 206, 214), 31), k)
    r = random.Random(8)
    x = -900.0
    for i in range(30):
        s, n = r.uniform(0.92, 1.1), (i * 7) % 4
        X = x - 0.62 * x0 + 400
        if -1100 < X < 1900:
            par = x > GRAN * 0.62 + 300
            klad(can, RZ.odcien(D.dom(n), ((1.95, 2.2, 1.5), (2.05, 2.1, 1.4), (1.8, 2.2, 1.62))[i % 3] if par else (0.80, 0.84, 0.92)), X, 880, kam, 0.9, 0, s, s)
        x += 236 * s
    X = 1900 - 0.5 * x0 + 300
    klad(can, PA.wiatrak(), X, 330, kam, 0.8, 0, 1.0, 1.0)
    klad(can, PA.smigla(), X, 330, kam, 0.8, t * 60, 0.86, 0.86)
    for j in range(-1, 4):
        X = j * 1870 - (x0 % 1870)
        klad(can, RZ.odcien(RZ.bruk((168, 158, 140)), tuple(lerp(a, b, k) for a, b in zip((0.62, 0.68, 0.76), (1.0, 1.0, 0.98)))) if k in (0, 1) else RZ.odcien(RZ.bruk((168, 158, 140)), (0.8, 0.84, 0.88)), X, 868, kam, 1, 0, 1.0, 1)
    b = 9 * math.sin(t * 21) + 5 * math.sin(t * 33)
    rot = 0.9 * math.sin(t * 17)
    # dyszel i lejce: konie są już za prawym brzegiem kadru
    for dy in (0, 40):
        sznur(can, kam, (PWX + 430, 760 + dy + b), (1500, 700 + dy + 6 * math.sin(t * 19 + dy)), 7, (120, 74, 44))
    # MacGregor w oknie
    p = dict(s=0.62, mina="neutral", wz=(3, 0) if t < 1.05 else (5, -6), grot=3 * math.sin(t * 4), lean=2 * math.sin(t * 5), mrug=mrugniecie(t, 0.7), P=((PWX - 6, 700 + b),), L=((PWX - 130, 860 + b),), kap=True)
    w = warstwa(can)
    klad(w, N1.belka_p(420, 320, 5), PWX, 560 + b, kam, 1.0, 0, 1, 1)
    w = ton_(w, (0.42, 0.42, 0.56))
    can.alpha_composite(w)
    info = LD.osoba(can, v, kam, "macgregor", PWX, 850 + b, p)
    T.na_glowie(can, kam, info, 0.62, rot=p["lean"] + p["grot"], sk=0.86)
    klad(can, powoz_("pudlo"), PWX, 920 + b, kam, 1.0, rot, 1, 1)
    # stoisko na dachu
    klad(can, powoz_("stragan"), PWX, 380 + b * 1.3, kam, 1.0, rot * 1.5, 1, 1)
    fl = pr(t, 1.00, 0.34)
    c = math.cos(math.pi * ease(fl))
    klad(can, D.szyld()[v] if c > 0 else PA.szyld_fr(), PWX, 170 + b * 1.5, kam, 1.01, rot * 2 + drga(t, 1.34, 4, 4, 4), 1.0, max(0.05, abs(c)))
    for z in (-1, 1):
        klad(can, powoz_("kolo"), PWX + z * 300, 850 + 3 * math.sin(t * 21 + z), kam, 1.02, math.degrees(x0 / 170), 0.92, 0.92)
    for j in range(5):  # kurz spod kół
        u = (t * 2.6 + j / 5) % 1
        klad(can, M.kurz(j % 2), PWX - 380 - 420 * u, 990 - 40 * u, kam, 1.03, 0, 0.5 + 0.6 * u, 0.5 + 0.6 * u, 0.8 * (1 - u))
    winieta(can, (40, 38, 48), 140)
    return koniec(can, kam)


def dz_powoz(S_):
    # kopyta i koła: nagranie powozu (nagrania.DODATKI)
    S_.dodaj(DZ.skrzyp(240, 0.24), 0.6, 0.08, 400)
    S_.dodaj(DZ.swist(0.3, 300, 1800), 1.0, 0.22, 400)
    S_.dodaj(DZ.stuk(240, 0.1), 1.34, 0.34, 400)


# ---------- globus na cały kadr ----------
LADY = {  # długość, szerokość geograficzna
    "ampn": [(-168, 66), (-140, 70), (-110, 70), (-82, 72), (-64, 60), (-56, 52), (-66, 45), (-76, 36), (-81, 30), (-81, 25), (-84, 30), (-96, 29), (-97, 21), (-91, 18.5), (-87, 21), (-88, 16), (-83.5, 15), (-83.5, 11), (-79, 9), (-83, 8), (-88, 13), (-97, 16), (-106, 22), (-112, 30), (-122, 36), (-125, 48), (-136, 58), (-155, 58)],
    "ampd": [(-79, 9), (-72, 12), (-61, 10), (-51, 4), (-35, -6), (-39, -17), (-48, -27), (-58, -38), (-66, -46), (-68, -54), (-74, -48), (-73, -36), (-70, -18), (-80, -6), (-78, 3)],
    "afryka": [(-17, 15), (-9, 32), (10, 37), (32, 31), (43, 12), (51, 11), (40, -5), (35, -22), (19, -34), (12, -16), (9, 4), (-8, 5)],
    "europa": [(-9, 37), (-9, 43), (2, 50), (8, 56), (6, 62), (26, 71), (60, 68), (60, 50), (40, 42), (26, 38), (16, 40), (4, 43)],
    "azja": [(60, 68), (100, 76), (170, 68), (140, 54), (122, 38), (121, 28), (108, 18), (103, 2), (98, 16), (88, 22), (78, 8), (72, 20), (58, 25), (44, 14), (36, 32), (40, 42), (60, 50)],
    "australia": [(114, -22), (131, -12), (143, -11), (153, -27), (146, -39), (132, -32), (116, -34)],
    "kuba": [(-85, 22), (-79, 23), (-74, 20), (-78, 20.5)], "hisp": [(-74, 19.5), (-69, 19.5), (-69, 18), (-74, 18)], "gren": [(-52, 60), (-20, 70), (-22, 82), (-60, 82), (-54, 70)],
}
TXW, TXH = 2400, 1200


@RY
def swiat_():
    """Mapa świata w siatce walcowej, z papieru. Kotwica: lewy górny róg. Punkt: x = (długość + 180) / 360 · 2400."""
    im = kawalek(TXW, TXH, pr_(-4, -4, TXW + 4, TXH + 4), (116, 176, 194), 901, "gladki", edge=0)
    X = lambda q: [((a + 180) / 360 * TXW, (90 - b) / 180 * TXH) for a, b in q]
    RZ.kr(im, [((0, 200 * j), (TXW, 200 * j)) for j in range(1, 6)] + [((200 * j, 0), (200 * j, TXH)) for j in range(13)], (78, 130, 150), 0.6, 3)
    for j, (n, q) in enumerate(LADY.items()):
        im = klej(im, kawalek(TXW, TXH, krzywa(X(q), 3), ((226, 192, 126), (214, 176, 112), (234, 204, 144))[j % 3], 902 + j, "gladki", edge=3), 0.5)
    return zrob(im, (0, 0), 1.0, kontur=0, cien_=False)[0]


@RY
def stojak_g():
    """Mosiężny łuk globusa. Kotwica: środek kuli."""
    w = 1080
    c = w / 2
    im = kawalek(w, w, RZ.elipsa_(c, c, 524, 524), (176, 122, 62), 921, edge=4)
    D.wytnij(im, RZ.elipsa_(c, c, 478, 478))
    D.wytnij(im, [(c - 20, -10), (-10, -10), (-10, w + 10), (c - 20, w + 10)])
    return zrob(im, (c, c), 1.0, kontur=3)[0]


GR_, GOX, GOY = 462, 400, 592
STOP_G = 0.78
CEL_L, CEL_F = -84.0, 13.0  # Wybrzeże Moskitów na środku kadru
ODL = 1.34  # komar odlatuje
dlug = lambda t: CEL_L + tor(t, [(0, -250), (STOP_G, 0, lambda u: 1 - (1 - u) ** 2.2), (STOP_G + 0.16, 5, ease), (STOP_G + 0.36, 0, ease), (9, 0)])


def kula(can, kam, t):
    """Kula z mapą nałożoną na jej powierzchnię (rzut ortogonalny, oś lekko pochylona ku nam)."""
    if C.SUCHO is not None:
        swiat_()
        return
    sp = swiat_()
    tx = np.asarray(sp.im.convert("RGB"))
    X, Y = kam.pkt(GOX, GOY)
    R_ = GR_ * kam.zp(1) * C.Q
    W_, H_ = can.size
    yy, xx = np.mgrid[0:H_, 0:W_]
    a, b = (xx - X) / R_, -(yy - Y) / R_
    rr = a * a + b * b
    m = rr < 1
    c = np.sqrt(np.clip(1 - rr, 0, 1))
    f0 = math.radians(CEL_F)
    fi = np.arcsin(np.clip(b * math.cos(f0) + c * math.sin(f0), -1, 1))
    la = np.arctan2(a, c * math.cos(f0) - b * math.sin(f0)) + math.radians(dlug(t))
    u = ((np.degrees(la) + 180) % 360) / 360 * TXW * sp.ppu
    v = (90 - np.degrees(fi)) / 180 * TXH * sp.ppu
    u, v = np.clip(u.astype(int), 0, tx.shape[1] - 1), np.clip(v.astype(int), 0, tx.shape[0] - 1)
    o = np.asarray(can.convert("RGB")).astype(np.float32).copy()
    sw = np.clip(0.52 + 0.56 * (c * 0.86 - a * 0.26 + b * 0.30), 0.34, 1.12)[..., None]
    br = np.clip((1 - np.sqrt(rr)) * R_ / (3.4 * C.Q), 0, 1)[..., None]  # ciemny kontur
    o[m] = (tx[v[m], u[m]] * sw[m]) * br[m] + np.array((34, 22, 34)) * (1 - br[m])
    can.paste(Image.fromarray(np.clip(o, 0, 255).astype(np.uint8)), (0, 0))


def kam_globus(t):
    return Kamera(tor(t, [(0, 400), (2.1, 400)]), 592, tor(t, [(0, 0.96), (1.72, 2.0, ease), (2.1, 2.0)]))


@RY
def etykieta():
    """Podpis na globusie: MOSQUITO COAST. Kotwica: lewy środek."""
    w, h = 330, 56
    im = kawalek(w, h, pr_(4, 4, w - 4, h - 4), (250, 243, 222), 931, "gladki", edge=3)
    napis(im, "MOSQUITO COAST", w / 2, h / 2 + 1, 31, ATRAMENT)
    return zrob(im, (4, h / 2), 1.0, kontur=2.2)[0]


def globus_w(t):
    """Globus na cały kadr pędzi i staje na Ameryce Środkowej. Tam, gdzie w paszporcie jest kraj, siedzi komar; dojazd, komar odlatuje i nie zostaje nic, tylko brzeg z podpisem MOSQUITO COAST."""
    kam = kam_globus(t)
    can = plotno((96, 72, 58), 67)
    for x in (-700, 400, 1500):  # półki urzędu w tle, nieostre i ciemne
        klad(can, RZ.odcien(PR.sciana_p(), (0.62, 0.54, 0.52)), x - 650, 1100, kam, 0.5)
    kula(can, kam, t)
    klad(can, stojak_g(), GOX, GOY, kam, 1, 12 + drga(t, STOP_G, 1.4, 3, 4), 0.98, 0.98)
    if t > STOP_G + 0.16:
        # brzeg leży na środku kuli; podpis wyrasta na morzu obok
        k = back(pr(t, STOP_G + 0.16, 0.22), 1.3)
        klad(can, etykieta(), GOX + 26, GOY + 34, kam, 1.0, -2, 0.64 * k, 0.64)
    if t < ODL:
        x, y = (GOX - 2, GOY - 14)
        if t > STOP_G - 0.3:
            klad(can, D.komar(int(t * 24) % 2 if t > ODL - 0.16 else 1), x, y, kam, 1.01, 0, 0.86, 0.86)
    else:
        u = t - ODL
        klad(can, D.komar(int(t * 24) % 2), GOX - 2 - 520 * u + 40 * math.sin(u * 15), GOY - 14 - 430 * u - 30 * math.sin(u * 11), kam, 1.02, -14, 0.86 + 0.9 * u, 0.86 + 0.9 * u)
    winieta(can, (30, 18, 22), 190)
    return koniec(can, kam)


def dz_globus(S_):
    for j in range(7):
        S_.dodaj(DZ.skrzyp(330 - 18 * j, 0.07), 0.02 + 0.10 * j * (1 + 0.05 * j), 0.10, 400)
    S_.dodaj(DZ.swist(0.7, 200, 1400), 0, 0.18, 400)
    S_.dodaj(DZ.stuk(150, 0.14), STOP_G, 0.4, 400)
    S_.dodaj(DZ.komar(0.6), ODL - 0.14, 0.09, 300)


# ---------- rzad: każdy pokazuje na następnego ----------
RZ_N = 6
RZ_K = ("bankier0", "bankier2", "bankier1", "kupiec", "lekarz", "bankier0")
RZ_T = ((1, 1, 1), (1, 1, 1), (1, 1, 1), (1.05, 0.98, 0.92), (1, 1, 1), (0.9, 1.06, 1.12))
RXS = [400 + 326 * i for i in range(RZ_N)]  # trzej pierwsi stoją jak przy stoisku
ZR = 972
JAZ = lambda t: tor(t, [(0, 760), (0.20, 760), (2.16, RXS[-1] + 190, ease), (9, RXS[-1] + 190)])
GDZIE = lambda i: 0.30 + 1.86 * clamp((RXS[i] - 560) / (RXS[-1] + 190 - 660)) ** 0.5 * 0.86


def kam_rzad(t):
    return Kamera(JAZ(t), 590, tor(t, [(0, 1.34), (2.8, 0.94, lambda u: u * u * (3 - 2 * u))]))  # oddalenie: cały rząd, a na końcu puste krzesło


def rzad(t):
    """Szereg panów w cylindrach bez końca: pierwszy opuszcza lupę i kciukiem pokazuje na sąsiada, ten na następnego i tak dalej, kamera jedzie z gestem; ostatni pokazuje puste krzesło, na którym leży lupa."""
    kam = kam_rzad(t)
    v = int(t * 8 + 1e-6) % 3
    can = plotno((60, 74, 96), 68)
    for x in range(-900, 4200, 1300):
        klad(can, RZ.odcien(SA.sciana_b(), (1.15, 0.86, 1.36)), x, 900, kam, 0.9)
    for x in (400, 2000, 3600):
        klad(can, RZ.odcien(SA.posadzka(), (1.0, 0.9, 1.12)), x, 846, kam, 1)
    xk = RXS[-1] + 330
    klad(can, SA.krzeslo(), xk, ZR - 4, kam, 1, 0, 1.12, 1.12)
    M.lupa_(can, kam, xk - 10, ZR - 142, 62, 0.62)
    for i in range(RZ_N - 1, -1, -1):
        kto, x = RZ_K[i], RXS[i]
        a = GDZIE(i)
        s = 0.66 + 0.03 * (i % 3 == 1)
        k = ease(pr(t, a, 0.20))
        k2 = back(pr(t, a + 0.06, 0.2), 1.6) if t > a + 0.06 else 0
        wb = LD.OSOBY[kto]["w"]
        p = dict(s=s, mina="neutral" if k < 0.5 else "radosc" if i % 3 == 1 else "neutral", wz=(0.01, 0) if k < 0.3 else (6, 0) if t < a + 0.5 else (0.01, 0), grot=7 * k2 * (t < a + 0.5) + 1.2 * math.sin(t * 2 + i), lean=3 * k, sq=0.008 * math.sin(t * 2.4 + i), mrug=mrugniecie(t + 0.31 * i, 0.5, 1.6))
        p["wP"] = (lerp(wb * 0.9 + 46, wb * 0.9 + 292, k), lerp(-30, -236, k))
        p["dP"] = "otwarta" if k > 0.5 else "piesc"
        q = warstwa(can)
        M.cala(q, t, v, kam, kto, x, ZR + 4 * (i % 2), p)
        can.alpha_composite(ton_(q, RZ_T[i]) if RZ_T[i] != (1, 1, 1) else q)
    winieta(can, (26, 16, 40), 170)
    return koniec(can, kam)  # jazda wzdłuż szeregu bez smugi


def dz_rzad(S_):
    for i in range(RZ_N):
        S_.dodaj(DZ.pop(360 + 40 * i), GDZIE(i) + 0.06, 0.22, 300)
        S_.dodaj(DZ.swist(0.10), GDZIE(i), 0.10, 300)
    S_.dodaj(DZ.dzwon(660, 0.9, 5), GDZIE(RZ_N - 1) + 0.34, 0.12, 500)


UJECIA = {"namiot": (namiot_w, dz_namiot), "podpisy": (podpisy, dz_podpisy), "powoz": (powoz, dz_powoz), "globus": (globus_w, dz_globus), "rzad": (rzad, dz_rzad)}
