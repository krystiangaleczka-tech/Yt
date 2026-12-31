"""Obsada filmu „Kraj 1822” obok bohatera: ta sama kreska co „ostra karykatura” (wycinek z tuszem, kreskowanie), oczy bez białek.

Lalka: tułów z kotwicą w pasie, głowa z kotwicą w szyi, ramię i przedramię jak u bohatera. python3 ludzie.py → build/obsada.png
"""
import math

from wspolne import B3, LF, LU, Q, SK3, Arkusz, Image, arkusz, cien, elipsa, klad, krzywa, obrys, reka_ik, sh, warstwa, zrob

ZL, BIEL, CZER = (224, 176, 74), (246, 240, 226), (178, 44, 40)
CIAL = (240, 198, 164)
# w: pół szerokości barków, b: brzuch; twarz, nos, wlosy, zarost, czapka
OSOBY = {
    "blazen0": dict(skora=(244, 200, 166), kol=(196, 58, 52), kol2=(238, 190, 70), typ="blazen", w=78, b=4, twarz="okragla", nos="kulka", wlosy=None, czapka="blazen"),
    "blazen1": dict(skora=(236, 190, 150), kol=(62, 120, 134), kol2=(236, 224, 196), typ="blazen", w=88, b=26, twarz="gruszka", nos="kulka", wlosy=None, czapka="blazen"),
    "blazen2": dict(skora=(246, 208, 180), kol=(110, 72, 138), kol2=(150, 190, 84), typ="blazen", w=70, b=-6, twarz="waska", nos="ostry", wlosy=None, czapka="blazen"),
    "bankier0": dict(skora=(246, 194, 166), kol=(48, 60, 66), kol2=(150, 60, 56), typ="frak", w=104, b=42, twarz="gruszka", nos="kulka", wlosy=(148, 86, 44), zarost="boki", czapka="cylinder", monokl=True),
    "bankier1": dict(skora=(238, 200, 170), kol=(66, 54, 78), kol2=(210, 180, 96), typ="frak", w=78, b=-8, twarz="waska", nos="duzy", wlosy=(60, 46, 42), zarost="boki", czapka="cylinder"),
    "bankier2": dict(skora=(244, 206, 184), kol=(74, 70, 52), kol2=(92, 128, 116), typ="frak", w=86, b=10, twarz="kwadrat", nos="ostry", wlosy=(214, 208, 198), zarost="boki", czapka=None, okulary=True),
    "krol": dict(skora=(122, 78, 54), kol=(38, 52, 104), kol2=(190, 44, 44), typ="mundur", w=98, b=4, twarz="kwadrat", nos="szeroki", wlosy=(28, 22, 24), czapka=None),
    "szewc": dict(skora=(242, 190, 158), kol=(214, 200, 172), kol2=(122, 78, 50), typ="fartuch", w=92, b=26, twarz="okragla", nos="kulka", wlosy=(152, 142, 134), zarost="wasy", czapka=None, okulary=True),
    "ojciec": dict(skora=(240, 196, 162), kol=(96, 82, 62), kol2=(168, 84, 62), typ="frak", w=88, b=4, twarz="kwadrat", nos="ostry", wlosy=(128, 72, 40), czapka="kaszkiet"),
    "matka": dict(skora=(246, 208, 180), kol=(92, 116, 140), kol2=(216, 186, 140), typ="szal", w=74, b=6, twarz="okragla", nos="maly", wlosy=(150, 88, 48), czapka="czepek"),
    "dziecko": dict(skora=(248, 212, 184), kol=(170, 92, 74), kol2=(236, 220, 186), typ="szal", w=62, b=2, twarz="okragla", nos="maly", wlosy=(170, 104, 54), czapka="kaszkiet"),
    # rozdziały 3–6: kolejka, prawdziwy MacGregor, urzędnicy, sąd, ocaleni
    "kupiec": dict(skora=(240, 190, 156), kol=(128, 82, 56), kol2=(196, 158, 74), typ="frak", w=98, b=34, twarz="okragla", nos="kulka", wlosy=(96, 62, 40), zarost="wasy", czapka="cylinder"),
    "dama": dict(skora=(248, 212, 188), kol=(150, 58, 76), kol2=(228, 184, 120), typ="szal", w=74, b=8, twarz="waska", nos="ostry", wlosy=(60, 40, 38), czapka="czepek"),
    "lekarz": dict(skora=(238, 196, 166), kol=(60, 84, 104), kol2=(200, 196, 176), typ="frak", w=80, b=0, twarz="kwadrat", nos="duzy", wlosy=(168, 164, 158), zarost="boki", czapka="cylinder", okulary=True),
    "macgregor": dict(skora=(244, 194, 162), kol=(166, 42, 44), kol2=(240, 228, 196), typ="mundur", w=100, b=8, twarz="kwadrat", nos="duzy", wlosy=(176, 88, 38), zarost="boki", czapka=None, rekaw=(250, 246, 236), czub=True),
    "macgregor_st": dict(skora=(236, 190, 162), kol=(148, 40, 44), kol2=(240, 228, 196), typ="mundur", w=100, b=14, twarz="kwadrat", nos="duzy", wlosy=(206, 200, 192), zarost="boki", czapka=None, czub=True, rekaw=(246, 244, 238)),
    "zolnierz": dict(skora=(206, 154, 118), kol=(44, 62, 112), kol2=(214, 60, 52), typ="mundur", w=88, b=2, twarz="kwadrat", nos="szeroki", wlosy=(38, 30, 30), zarost="wasy", czapka="toczek"),
    "bennet": dict(skora=(226, 168, 130), kol=(226, 214, 184), kol2=(96, 122, 132), typ="frak", w=88, b=6, twarz="waska", nos="ostry", wlosy=(104, 74, 50), zarost="wasy", czapka=None, czub=True),
    "paryzanin": dict(skora=(242, 202, 174), kol=(44, 58, 104), kol2=(200, 60, 54), typ="frak", w=80, b=2, twarz="waska", nos="duzy", wlosy=(40, 34, 36), zarost="wasy", czapka="kaszkiet", okulary=True),
    "paryzanka": dict(skora=(248, 210, 184), kol=(116, 82, 138), kol2=(238, 200, 122), typ="szal", w=74, b=6, twarz="okragla", nos="ostry", wlosy=(120, 66, 40), czapka="czepek"),
    "malarz": dict(skora=(242, 198, 168), kol=(74, 116, 150), kol2=(232, 226, 206), typ="fartuch", w=78, b=-4, twarz="waska", nos="kulka", wlosy=(70, 46, 36), zarost="wasy", czapka="beret"),
    "kucharz": dict(skora=(246, 196, 164), kol=(214, 206, 190), kol2=(248, 244, 232), typ="fartuch", w=106, b=34, twarz="okragla", nos="kulka", wlosy=(60, 44, 38), zarost="wasy", czapka="kucharska"),
    "urzednik": dict(skora=(240, 196, 166), kol=(52, 74, 70), kol2=(208, 176, 96), typ="frak", w=88, b=12, twarz="gruszka", nos="ostry", wlosy=(120, 108, 100), zarost="boki", czapka=None, czub=True, monokl=True),
    "sedzia": dict(skora=(240, 194, 168), kol=(44, 38, 48), kol2=(150, 36, 40), typ="toga", w=104, b=30, twarz="gruszka", nos="kulka", wlosy=(222, 218, 210), zarost="boki", czapka="toczek"),
    "oc_stary": dict(skora=(226, 176, 146), kol=(96, 104, 104), kol2=(150, 138, 116), typ="frak", w=82, b=-4, twarz="waska", nos="kulka", wlosy=(196, 190, 182), zarost="wasy", czapka="kaszkiet"),
    "oc_mlody": dict(skora=(236, 190, 158), kol=(108, 96, 82), kol2=(120, 130, 120), typ="fartuch", w=80, b=-6, twarz="kwadrat", nos="maly", wlosy=(92, 62, 42), czapka="kaszkiet"),
    "oc_wdowa": dict(skora=(240, 200, 174), kol=(72, 74, 88), kol2=(136, 132, 128), typ="szal", w=72, b=4, twarz="waska", nos="maly", wlosy=(84, 66, 56), czapka="czepek"),
    "oc_kowal": dict(skora=(214, 162, 126), kol=(88, 78, 74), kol2=(116, 84, 60), typ="fartuch", w=104, b=12, twarz="gruszka", nos="szeroki", wlosy=(56, 44, 40), zarost="wasy", czapka=None),
}
TWARZE = {
    "okragla": krzywa([(0, -76), (52, -62), (74, -8), (62, 52), (0, 84), (-62, 52), (-74, -8), (-52, -62)], 7),
    "gruszka": krzywa([(-44, -76), (44, -78), (58, -18), (84, 38), (62, 88), (0, 102), (-64, 86), (-84, 36), (-58, -20)], 7),
    "waska": [(-46, -92), (44, -95), (50, -18), (42, 58), (14, 108), (-16, 106), (-44, 56), (-52, -16)],
    "kwadrat": [(-60, -76), (60, -78), (66, -4), (60, 56), (34, 90), (-34, 92), (-62, 54), (-66, -6)],
}

RY = arkusz(repr((OSOBY, TWARZE)))


@RY
def tors(kto):
    o = OSOBY[kto]
    w, b, k1, k2 = o["w"], o["b"], o["kol"], o["kol2"]
    A = Arkusz(460, 520, 230, 470)
    A.wyc([(-26, -372), (26, -372), (30, -296), (-30, -296)], sh(o["skora"], 0.84), 2, 0)
    q = [(-w * 0.55, -318), (w * 0.55, -318), (w + 12, -284), (w + 4 + b * 0.8, -150), (w - 8 + b, 20), (-w + 8 - b, 20), (-w - 4 - b * 0.8, -150), (-w - 12, -284)]
    m = A.wyc(krzywa(q, 5) if b > 20 else q, k1, 2.6, 3, "gnieciony", contrast=0.9)
    if o["typ"] == "blazen":
        A.wyc([(0, -318), (w * 0.55, -318), (w + 12, -284), (w + 4 + b * 0.8, -150), (w - 8 + b, 20), (0, 20)], k2, 2, 2, klip=m)
        for j in range(5):
            A.wyc(elipsa(0, -230 + j * 48, 8, 8), ZL, 1.8, 0)
        z = [(-w * 0.9 + j * w * 0.3, -286 + (44 if j % 2 else 0)) for j in range(7)]
        A.wyc([(-w * 0.6, -326), (w * 0.6, -326)] + z[::-1], k2, 2.2, 2)
        for x, y in z[1::2]:
            A.wyc(elipsa(x, y + 4, 8, 8), ZL, 1.8, 0)
    elif o["typ"] == "fartuch":
        A.wyc([(-34, -322), (34, -322), (4, -240), (-4, -240)], sh(o["skora"], 0.95), 2, 0)
        A.wyc([(-46, -250), (46, -250), (w + b - 14, -120), (w + b - 14, 20), (-w - b + 14, 20), (-w - b + 14, -120)], k2, 2.4, 3, "gnieciony")
        A.kreski([[(-46, -250), (-60, -318)], [(46, -250), (60, -318)]], 9, k2, None, 255)
        A.wyc([(-44, -104), (44, -104), (40, -30), (-40, -30)], sh(k2, 1.15), 2, 2)
    elif o["typ"] == "toga":
        for z in (-1, 1):
            A.wyc([(z * 8, -318), (z * 40, -314), (z * (46 + b * 0.5), 16), (z * (14 + b * 0.3), 18)], k2, 2.2, 2, klip=m)
        A.wyc(krzywa([(-30, -326), (30, -326), (34, -230), (18, -190), (0, -204), (-18, -190), (-34, -230)], 5), BIEL, 2.2, 1)
        A.kreski([[(x, -306), (x * 0.9, -206)] for x in (-16, 0, 16)], 2.2, sh(BIEL, 0.6), None, 170)
    elif o["typ"] == "szal":
        A.wyc([(-w - 6, -300), (w + 6, -300), (w + 20, -210), (0, -120), (-w - 20, -210)], k2, 2.6, 3, "gnieciony")
        A.kreski([[(-w + 6 + j * w / 5, -290), (-w * 0.55 + j * w / 9, -196)] for j in range(10)], 2.2, sh(k2, 0.55), None, 150)
        A.wyc([(-26, -324), (26, -324), (0, -268)], sh(o["skora"], 0.92), 2, 0)
    else:
        A.wyc([(-36, -322), (36, -322), (26, -170), (-26, -170)], BIEL, 2, 1)
        if o["typ"] == "mundur":
            A.wyc([(-46, -326), (46, -326), (52, -290), (-52, -290)], k2, 2.2, 2)
            A.wyc([(-52, -292), (52, -292), (46, -20), (-46, -20)], sh(k1, 1.18), 2.2, 2, klip=m)
            for j in range(5):
                for z in (-1, 1):
                    A.linia([(z * 8, -262 + j * 44), (z * 44, -270 + j * 44)], 6, ZL, m)
                    A.wyc(elipsa(z * 44, -270 + j * 44, 6, 6), ZL, 1.6, 0)
            for z in (-1, 1):
                A.wyc(krzywa([(z * (w - 34), -304), (z * (w + 6), -302), (z * (w + 24), -280), (z * (w - 10), -272), (z * (w - 38), -282)], 6), ZL, 2.2, 2)
                A.kreski([[(z * (w - 28 + j * 9), -280), (z * (w - 25 + j * 10), -252)] for j in range(6)], 4.5, ZL, None, 255)
        else:
            A.wyc([(-w * 0.5, -240), (w * 0.5, -240), (w * 0.42 + b * 0.6, -20), (-w * 0.42 - b * 0.6, -20)], k2, 2.2, 2, klip=m)
            for j in range(4):
                A.wyc(elipsa(0, -196 + j * 46, 5, 5), ZL, 1.6, 0)
            for z in (-1, 1):
                A.wyc([(z * 30, -322), (z * w * 0.62, -312), (z * w * 0.72, -230), (z * w * 0.5, -210), (z * (12 + b * 0.5), -100)], sh(k1, 1.2), 2.4, 2, "gnieciony")
            A.wyc(krzywa([(-34, -330), (34, -330), (38, -300), (16, -282), (22, -240), (0, -228), (-22, -240), (-16, -282), (-38, -300)], 5), BIEL, 2.2, 1)
    A.kreski([[(w - 4 + b * 0.5 - j * 1.2, -250 + j * 14), (w - 26 + b * 0.5 - j, -241 + j * 14)] for j in range(18)], 2.3, sh(k1, 0.4), m, 210)
    return zrob(A.im, (A.ox, A.oy), SK3, kontur=0, cien_=False)[0]


@RY
def glowa(kto, mina="neutral", mrug=False, wz=0):
    o = OSOBY[kto]
    A = Arkusz(380, 460, 190, 330)
    sk, y0, wl = o["skora"], -92, o.get("wlosy")
    tw = [(x, y + y0) for x, y in TWARZE[o["twarz"]]]
    szer = max(x for x, y in tw if abs(y - y0 + 6) < 30)
    if o["czapka"] == "czepek":
        A.wyc(krzywa([(0, y0 - 116), (72, y0 - 92), (104, y0 - 20), (86, y0 + 62), (0, y0 + 88), (-86, y0 + 62), (-104, y0 - 20), (-72, y0 - 92)], 7), (240, 226, 196), 2.4, 3)
        A.kreski([[(math.cos(a) * 78, y0 - 8 + math.sin(a) * 82), (math.cos(a) * 98, y0 - 8 + math.sin(a) * 102)] for a in (j * 0.35 + 3.0 for j in range(20))], 2, (150, 128, 96), None, 150)
    for z in (-1, 1):
        if o["czapka"] not in ("czepek",):
            A.wyc(elipsa(z * (szer + 4), y0 + 2, 14, 19), sh(sk, 0.93), 2.2, 1)
    f = A.wyc(tw, sk, 2.6, 2)
    A.kreski([[(szer - 4 - j * 0.7, y0 + 6 + j * 10), (szer - 26 - j, y0 + 13 + j * 10)] for j in range(7)], 2.2, sh(sk, 0.62), f, 190)
    A.rumieniec(-34, y0 + 26, 17, f)
    A.rumieniec(34, y0 + 26, 17, f)
    if wl and o["czapka"] != "cylinder":
        if kto == "krol":
            A.wyc(krzywa([(-66, y0 - 34), (-70, y0 - 86), (-36, y0 - 116), (0, y0 - 122), (38, y0 - 116), (70, y0 - 86), (66, y0 - 34), (46, y0 - 62), (0, y0 - 70), (-46, y0 - 62)], 6), wl, 2.4, 2, contrast=1.2)
        elif o["typ"] in ("szal",) or o["czapka"] == "kaszkiet":
            A.wyc(krzywa([(-szer - 2, y0 + 4), (-szer + 2, y0 - 60), (-20, y0 - 84), (0, y0 - 60), (24, y0 - 84), (szer - 2, y0 - 60), (szer + 2, y0 + 4), (szer - 12, y0 - 30), (0, y0 - 46), (-szer + 12, y0 - 30)], 5), wl, 2.2, 2, contrast=1.2)
        else:
            if o.get("czub"):
                A.wyc(krzywa([(-szer - 4, y0 - 34), (-szer - 6, y0 - 78), (-szer * 0.6, y0 - 104), (0, y0 - 112), (szer * 0.6, y0 - 104), (szer + 6, y0 - 78), (szer + 4, y0 - 34), (szer * 0.5, y0 - 62), (-szer * 0.2, y0 - 54), (-szer * 0.7, y0 - 66)], 6), wl, 2.4, 2, contrast=1.2)
            for z in (-1, 1):
                A.wyc(krzywa([(z * (szer - 10), y0 - 52), (z * (szer + 18), y0 - 44), (z * (szer + 26), y0 - 8), (z * (szer + 8), y0 + 16), (z * (szer - 6), y0 - 10)], 6), wl, 2.2, 2, contrast=1.2)
    # usta, nos, zarost
    yu = y0 + 52
    if mina == "smutek":
        A.linia([(-22, yu + 10), (-8, yu + 1), (10, yu + 1), (24, yu + 11)], 3.6)
    else:
        B3.usta(A, mina, 0, yu + (6 if mina == "zdziwienie" else 2), 0.86)
    if o.get("zarost") == "boki":
        for z in (-1, 1):
            m = A.wyc([(z * (szer + 2), y0 - 40), (z * (szer - 16), y0 - 34), (z * (szer - 20), y0 + 24), (z * (szer - 34), y0 + 54), (z * (szer - 12), y0 + 78), (z * (szer + 18), y0 + 40), (z * (szer + 12), y0 - 6)], wl, 2.2, 2, contrast=1.2)
            A.kreski([[(z * (szer + 6 - j * 4), y0 - 26 + j * 12), (z * (szer - 14 - j * 3), y0 - 12 + j * 13)] for j in range(7)], 2.2, sh(wl, 0.5), m, 200)
    elif o.get("zarost") == "wasy":
        m = A.wyc(krzywa([(0, y0 + 26), (24, y0 + 22), (56, y0 + 40), (74, y0 + 66), (40, y0 + 58), (0, y0 + 46), (-40, y0 + 58), (-74, y0 + 66), (-56, y0 + 40), (-24, y0 + 22)], 6), wl, 2.2, 2, contrast=1.2)
        A.kreski([[(x, y0 + 28), (x * 1.3, y0 + 54)] for x in range(-44, 45, 8)], 2, sh(wl, 0.5), m, 200)
    ns = {"kulka": elipsa(0, y0 + 12, 20, 17), "maly": elipsa(0, y0 + 14, 10, 8), "ostry": [(-4, y0 - 24), (8, y0 - 20), (26, y0 + 22), (18, y0 + 32), (-12, y0 + 30), (-12, y0 + 20)],
          "duzy": [(-4, y0 - 34), (9, y0 - 28), (36, y0 + 22), (30, y0 + 40), (-12, y0 + 38), (-14, y0 + 24)], "szeroki": krzywa([(-7, y0 - 22), (7, y0 - 22), (12, y0 + 8), (27, y0 + 20), (20, y0 + 32), (0, y0 + 35), (-20, y0 + 32), (-27, y0 + 20), (-12, y0 + 8)], 5)}[o["nos"]]
    A.wyc(ns, sh(sk, 1.04) if o["nos"] != "kulka" else (232, 138, 112), 2.2, 1)
    # oczy: kreska powieki i źrenica prosto na skórze; wz: −1 / 1 w bok albo para (w bok, w dół) jak u bohatera
    ox, oy = wz if isinstance(wz, tuple) else (wz * 6, 0)
    for z in (-1, 1):
        x, y = z * 30, y0 - 22
        if mina == "radosc":
            A.linia(B3.luk(x, y + 6, 14, 14), 5)
        elif mrug:
            A.linia([(x - 13, y + 2), (x, y + 6), (x + 13, y + 2)], 4)
        else:
            r = 9 if mina == "zdziwienie" else 7
            A.plama(elipsa(x + ox, y + 2 + oy, r, r * 1.3))
            A.plama(elipsa(x + ox + 2, y - 2 + oy, 2.2, 2.6), (255, 250, 236))
            if mina != "zdziwienie":
                A.linia([(x - 15, y - 7), (x, y - 11), (x + 15, y - 7)], 3.2)
        if o.get("okulary"):
            e = elipsa(x, y + 2, 23, 19)
            A.linia(e + e[:2], 4, ZL)
        d = {"neutral": 0, "radosc": -6, "zdziwienie": -16, "smutek": -3}[mina]
        kb = {"smutek": -14, "zdziwienie": 8}.get(mina, 5) * z
        A.wyc(B3.obrot([(-19, -4), (0, -8), (19, -4), (17, 4), (0, 0), (-17, 4)], kb, x, y - 27 + d), sh(wl, 0.8) if wl else (92, 58, 40), 1.2, 0, cien=0.2)
    if o.get("okulary"):
        A.linia([(-8, y0 - 21), (8, y0 - 21)], 4, ZL)
    if o.get("monokl"):
        e = elipsa(30, y0 - 20, 24, 24)
        A.linia(e + e[:2], 5, ZL)
        A.linia([(52, y0 - 10), (62, y0 + 40), (54, y0 + 110)], 2.4, ZL)
    # nakrycia głowy
    if o["czapka"] == "cylinder":
        kap = sh(o["kol"], 0.8)
        A.wyc([(-62, y0 - 200), (62, y0 - 204), (54, y0 - 66), (-54, y0 - 64)], kap, 2.6, 3, "gnieciony")
        A.wyc([(-56, y0 - 94), (56, y0 - 96), (54, y0 - 66), (-54, y0 - 64)], o["kol2"], 2, 1)
        m = A.wyc(krzywa([(-92, y0 - 70), (-50, y0 - 62), (0, y0 - 58), (50, y0 - 63), (92, y0 - 72), (84, y0 - 50), (0, y0 - 40), (-84, y0 - 48)], 6), sh(kap, 1.2), 2.6, 3)
        A.kreski([[(40 - j * 0.6, y0 - 190 + j * 12), (54 - j * 0.6, y0 - 196 + j * 12)] for j in range(8)], 2.4, sh(kap, 0.4), None, 220)
    elif o["czapka"] == "kaszkiet":
        kap = sh(o["kol"], 0.75)
        A.wyc(krzywa([(-szer - 12, y0 - 52), (-szer - 8, y0 - 98), (0, y0 - 118), (szer + 8, y0 - 98), (szer + 12, y0 - 52), (0, y0 - 62)], 7), kap, 2.6, 3, "gnieciony")
        A.wyc(krzywa([(-szer + 4, y0 - 62), (0, y0 - 70), (szer - 4, y0 - 62), (szer - 14, y0 - 44), (0, y0 - 38), (-szer + 14, y0 - 44)], 6), sh(kap, 1.25), 2.4, 2)
    elif o["czapka"] == "toczek":
        A.wyc([(-szer - 6, y0 - 124), (szer + 6, y0 - 126), (szer + 10, y0 - 50), (-szer - 10, y0 - 48)], sh(o["kol"], 1.1), 2.6, 3, "gnieciony")
        A.wyc([(-szer - 9, y0 - 72), (szer + 9, y0 - 74), (szer + 10, y0 - 50), (-szer - 10, y0 - 48)], ZL, 2, 1)
    elif o["czapka"] == "beret":
        A.wyc(krzywa([(-szer - 26, y0 - 66), (-szer - 34, y0 - 96), (-20, y0 - 132), (szer + 8, y0 - 116), (szer + 10, y0 - 60), (0, y0 - 56)], 7), (150, 44, 46), 2.6, 3, "gnieciony")
        A.linia([(-14, y0 - 128), (-20, y0 - 148)], 5)
    elif o["czapka"] == "kucharska":
        A.wyc(krzywa([(-szer - 14, y0 - 110), (-szer - 30, y0 - 170), (-szer + 6, y0 - 208), (0, y0 - 196), (szer - 6, y0 - 212), (szer + 30, y0 - 168), (szer + 12, y0 - 108), (0, y0 - 100)], 7), (250, 248, 240), 2.6, 3, "gnieciony")
        A.wyc([(-szer - 6, y0 - 118), (szer + 6, y0 - 118), (szer + 6, y0 - 56), (-szer - 6, y0 - 54)], (236, 232, 220), 2.4, 2)
    elif o["czapka"] == "blazen":
        for z, k in ((-1, o["kol"]), (1, o["kol2"])):
            A.wyc(krzywa([(0, y0 - 60), (z * (szer + 6), y0 - 44), (z * (szer + 34), y0 - 96), (z * (szer + 78), y0 - 86), (z * (szer + 92), y0 - 52), (z * (szer + 74), y0 - 128), (z * (szer + 14), y0 - 156), (0, y0 - 130)], 7), k, 2.6, 3, "gnieciony")
            A.wyc(elipsa(z * (szer + 92), y0 - 40, 13, 13), ZL, 2.2, 0)
            A.linia([(z * (szer + 92) - 7, y0 - 37), (z * (szer + 92) + 7, y0 - 37)], 2.4)
        A.wyc([(-szer - 8, y0 - 62), (szer + 8, y0 - 62), (szer + 6, y0 - 38), (-szer - 6, y0 - 38)], BIEL, 2.2, 2)
    return zrob(A.im, (A.ox, A.oy), SK3, kontur=0, cien_=False)[0]


@RY
def reka(kto, co, dlon="piesc"):
    """co: "ramie" albo "przed"; wymiary jak u bohatera, kolor rękawa tej osoby."""
    o = OSOBY[kto]
    kol = o["kol2"] if o["typ"] == "blazen" and co == "przed" else o["kol"]
    if co == "ramie":
        A = Arkusz(140, 290, 70, 45)
        d, w0, w1 = B3.LU3, 48, 42
    else:
        A = Arkusz(170, 310, 85, 45)
        d, w0, w1 = B3.LF3 - 34, 43, 34
        if dlon == "piesc":
            B3.piesc(A, 0, B3.LF3 + 2, 180, 1.25, o.get("rekaw", o["skora"]))
        else:
            B3.otwarta(A, 0, B3.LF3 - 4, 0, 1.25, o.get("rekaw", o["skora"]), n=4)
    q = krzywa([(-w0 / 2, 0), (-w0 * 0.36, -w0 * 0.4), (0, -w0 / 2), (w0 * 0.36, -w0 * 0.4), (w0 / 2, 0), ((w0 + w1) / 4, d / 2), (w1 / 2, d)]
               + ([(w1 * 0.36, d + w1 * 0.36), (0, d + w1 / 2), (-w1 * 0.36, d + w1 * 0.36)] if co == "ramie" else []) + [(-w1 / 2, d), (-(w0 + w1) / 4, d / 2)], 8)
    m = A.wyc(q, sh(kol, 0.97), 2.4, 3, "gnieciony", bez=(0, d + 4, 34) if co == "ramie" else (0, 0, 36))
    A.kreski([[(w0 * 0.42 - j * 0.4, 34 + j * 11), (w0 * 0.10 - j * 0.3, 41 + j * 11)] for j in range(7)], 2.2, sh(kol, 0.4), m, 200)
    if co == "przed":
        A.wyc([(-21, d - 8), (21, d - 8), (20, d + 12), (-20, d + 12)], ZL if o["typ"] == "mundur" else BIEL if o["typ"] in ("frak", "szal", "toga") else sh(kol, 0.75), 2.2, 1)
    return zrob(A.im, (A.ox, A.oy), SK3, kontur=0, cien_=False)[0]


def osoba(can, v, kam, kto, x, y, p, pomiedzy=None):
    """Lalka z pasem w (x, y); p jak u bohatera (dy, sq, lean, grot, mina, mrug, wz, P, L, dP, dL, s, odb = lustro)."""
    dy, sq, lean, grot, s = (p.get(k, d) for k, d in (("dy", 0), ("sq", 0), ("lean", 0), ("grot", 0), ("s", 1.0)))
    y += dy
    sx, sy, r, wb = s * (1 - 0.7 * sq), s * (1 + sq), math.radians(lean), OSOBY[kto]["w"] * SK3

    def pk(u, w):
        a, b = u * sx, w * sy
        return x + a * math.cos(r) - b * math.sin(r), y + a * math.sin(r) + b * math.cos(r)

    w, rece, szy, odb = warstwa(can), {}, pk(0, -366), -1 if p.get("odb") else 1
    wp = warstwa(can)
    klad(w, tors(kto), x, y, kam, 1, lean, sx, sy)
    for znak, kl in ((1, "P"), (-1, "L")):
        bark = pk(znak * wb, -296)
        cel = (p.get(kl) or ((x + znak * (wb + 22) * s, y + 42 * s),))[0]
        lok, dlon, k1, k2 = reka_ik(kto, bark, cel, LU * s, LF * s, znak)
        przod = bool(p.get(kl)) and kl not in p.get("tyl", "")
        klad(w, reka(kto, "ramie"), *bark, kam, 1, k1, znak * s, s)
        klad(wp if przod else w, reka(kto, "przed", p.get("d" + kl, "piesc")), *lok, kam, 1, k2, znak * s, s)
        rece[kl] = dict(lok=lok, dlon=dlon, kat=k2)
    klad(w, glowa(kto, p.get("mina", "neutral"), p.get("mrug", False), p.get("wz", 0)), *szy, kam, 1, lean + grot, odb * s * (1 - 0.5 * sq), s * (1 + 0.9 * sq))
    can.alpha_composite(cien(obrys(w, 2.4 * Q * s, v), (8 * Q * s, 12 * Q * s), 8 * Q * s, 0.38))
    info = dict(rece=rece, szyja=szy)
    if pomiedzy:
        pomiedzy(can, info)
    if wp.getbbox():
        can.alpha_composite(cien(obrys(wp, 2.0 * Q * s, v), (6 * Q * s, 9 * Q * s), 6 * Q * s, 0.30))
    return info


if __name__ == "__main__":
    from silnik import Kamera
    import wspolne as C
    can = C.plotno((150, 160, 150), 3)
    kam = Kamera(400, 592, 0.9)
    for i, (kto, mina) in enumerate(zip(OSOBY, ("neutral", "radosc", "zdziwienie", "neutral", "radosc", "zdziwienie", "neutral", "neutral", "smutek", "radosc", "zdziwienie"))):
        x, y = -290 + (i % 6) * 276, (545, 990)[i // 6]
        osoba(can, 0, kam, kto, x, y, dict(mina=mina, s=0.62, P=((x + 104, y - 236),) if i in (1, 3, 5, 7, 9) else None, dP="otwarta" if i % 4 == 1 else "piesc"))
    C.bohater(can, 0, 0, kam, 1090, 990, dict(s=0.62))
    can.convert("RGB").save(C.HERE / "build/obsada.png")
