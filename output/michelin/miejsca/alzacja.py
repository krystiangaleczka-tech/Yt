"""Alzacja, styczeń 2019: niska gospoda nad rzeką, wierzby w szronie i nitka, która zabiera trzecią gwiazdę. Bez żartów."""
import math

import rzeczy as RZ
import wspolne as W
from wspolne import A, K, KL, P, sl

PLENER = True


@KL.klocek
def gospoda(seed=3101):
    """Niska stara gospoda z muru pruskiego: szeroki dach pod śniegiem, okiennice, drzwi."""
    w, h = 900, 380
    bel = (94, 70, 56)
    parts = [(KL.R(30, 150, w - 30, h), (230, 226, 214), dict(edge=2)), (KL.R(30, 330, w - 30, h), (140, 136, 132), dict(edge=2))]
    for x in (30, 210, 390, 560, 720, 856):
        parts.append((KL.R(x, 150, x + 16, 332), bel, dict(edge=1, cien=0.2)))
    for y in (150, 236, 320):
        parts.append((KL.R(30, y, w - 30, y + 14), bel, dict(edge=1, cien=0.2)))
    for a, b in ((46, 210), (736, 856)):
        parts += [(KL.L([(a, 320), (b, 164)], 12), bel, dict(edge=1, cien=0.2))]
    for x in (250, 430, 600):
        parts += [(KL.R(x, 178, x + 84, 300), (150, 166, 172), dict(edge=2)), (KL.R(x + 38, 178, x + 46, 300), bel, dict(cien=0.1)), (KL.R(x, 234, x + 84, 241), bel, dict(cien=0.1)), (KL.R(x - 26, 174, x - 2, 304), (104, 120, 108), dict(edge=1)), (KL.R(x + 86, 174, x + 110, 304), (104, 120, 108), dict(edge=1))]
    parts += [(KL.P([(0, 164), (90, 20), (w - 90, 20), (w, 164)]), (120, 92, 80), dict(edge=3, shade=0.12)), (KL.P([(84, 28), (94, 8), (w - 94, 8), (w - 84, 28), (w - 60, 70), (w - 220, 58), (w - 400, 74), (300, 56), (62, 72)]), (238, 240, 240), dict(edge=2, kind="gladki")), (KL.R(660, -4, 716, 46), (130, 104, 92), dict(edge=2))]
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def wierzba(seed=3103):
    """Wierzba w szronie: krótki pień i zwisające białe witki."""
    w, h = 320, 460
    r = KL.random.Random(seed)
    parts = [(KL.P([(140, h), (150, 200), (130, 130), (190, 130), (176, 200), (192, h)]), (110, 100, 94), dict(edge=2, shade=0.16))]
    for i in range(34):
        a = r.uniform(-1.35, 1.35)
        x0, y0 = 160 + 40 * math.sin(a), 130
        x1 = 160 + 150 * math.sin(a)
        parts.append((KL.L([(x0, y0), ((x0 + x1) / 2, 60 + 30 * abs(a)), (x1, 120 + 40 * abs(a)), (x1 + r.uniform(-6, 6), r.uniform(230, 360))], r.uniform(3, 6)), KL.sh((206, 212, 212), r.uniform(0.86, 1.08)), dict(edge=0, cien=0.25)))
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def kladka(seed=3105):
    w, h = 460, 120
    k = (124, 104, 90)
    parts = [(KL.P([(4, 92), (110, 72), (350, 72), (456, 92), (456, 108), (350, 88), (110, 88), (4, 108)]), k, dict(edge=2))]
    parts += [(KL.R(x, 24, x + 10, 90), KL.sh(k, 0.85), dict(edge=1)) for x in (60, 140, 225, 310, 390)] + [(KL.P([(40, 34), (120, 20), (340, 20), (420, 34), (420, 44), (340, 30), (120, 30), (40, 44)]), KL.sh(k, 1.1), dict(edge=1))]
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def szyld_gospody(seed=3107):
    im = KL.sklej(260, 76, [(KL.R(3, 3, 257, 73), (94, 70, 56), dict(edge=2)), (KL.R(12, 12, 248, 64), (232, 224, 204), dict(edge=0, cien=0.2))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (130, 39), "AUBERGE", 38, (74, 56, 46), waga=900))


def s_pow_alzacja(st, w, t, T):
    tl, tf = sl("pow_alzacja", "lost"), sl("pow_alzacja", "fifty-one")
    A.kadr(st, t, T, "PS", na=(640, 412), ruch_="dojazd", seed=53, wejscie=(-46, 0, 1.0), drift=0.6)
    W.niebo_barwy(st, (186, 194, 190), (226, 224, 214), chmury=(206, 210, 206), t=t, seed=3109)
    W.pas(st, 420, P.gory, (176, 184, 180), amp=60, faza=0.8, okresy=1.4, trawa=False, seed=3111)
    W.pas(st, 486, P.droga, (206, 210, 208), amp=26, faza=2.0, okresy=1.0, trawa=False, snieg=True, seed=3113)
    W.rz(st, t, "wierzba lewa", wierzba(), 96, 620, h=430, p=P.droga + 0.02, rot=1.2 * math.sin(t * 0.8), rodzaj="dekoracja")
    W.rz(st, t, "gospoda", gospoda(), 690, 640, w=900, p=P.wzgorza, rodzaj="dekoracja")
    W.rz(st, t, "wierzba prawa", wierzba(seed=3104), 1230, 640, h=470, p=P.wzgorza + 0.006, rot=1.0 * math.sin(t * 0.9 + 1), rodzaj="dekoracja")
    # rzeka przed gospodą i kładka
    W.pas(st, 620, P.drzewa, (222, 224, 220), amp=12, faza=0.4, okresy=1.0, trawa=False, snieg=True, seed=3115)
    st.put(KL.spr("rzeka", KL.sklej(1700, 90, [(KL.P([(0, 12), (500, 4), (1100, 14), (1700, 6), (1700, 90), (0, 90)]), (132, 152, 154), dict(edge=2, kind="gladki"))] + [(KL.P([(x, 34 + 14 * (i % 3)), (x + 90, 30 + 14 * (i % 3)), (x + 180, 34 + 14 * (i % 3)), (x + 90, 38 + 14 * (i % 3))]), (170, 188, 190), dict(cien=0.0)) for i, x in enumerate(range(20, 1600, 130))], 3117)), 120 + 14 * math.sin(t * 0.7), 664, P.drzewa + 0.004, w=1300, anchor=(0.5, 0.0), shadow=None)
    W.rz(st, t, "kładka", kladka(), 170, 716, w=360, p=P.drzewa + 0.008, rodzaj="dekoracja")
    W.opona(st, t, "opona w cieniu gospody", 1032, 610, 112, p=P.wzgorza + 0.012, rot=-9)
    # szyld i trzy gwiazdy na nitkach; trzecią zabiera nitka w górę
    sx, sy = 640, 300
    ps = P.wzgorza + 0.014
    for s in (-1, 1):
        W.nitka(st, t, "łańcuszek szyldu", [(sx + s * 92, sy - 30), (sx + s * 92, sy + 6)], ps, width=2.4, color=(80, 66, 58))
    W.rz(st, t, "szyld gospody", szyld_gospody(), sx, sy, w=230, p=ps + 0.001, anchor=(0.5, 0.0), rodzaj="dekoracja")
    nap = A.gladko(A.okno(t, tl - 0.35, tl))
    for i in range(3):
        gx, gy = sx + (i - 1) * 66, sy + 100 + 2 * math.sin(t * 1.4 + i)
        if i == 2:
            q = max(0.0, t - tl)
            gy -= 5 * nap + 46 * q ** 1.7
            gx += 8 * math.sin(q * 1.3)
            W.gwiazda(st, t, "trzecia gwiazda", gx, gy, 54, p=ps + 0.004, rot=6 * math.sin(t * 1.8) * (1 - nap) + 4 * math.sin(q * 2), nitka_do=(sx + 74 + 14 * (1 - nap) * math.sin(t), -160))
        else:
            W.gwiazda(st, t, f"gwiazda {i + 1}", gx, gy, 54, p=ps + 0.003, rot=5 * math.sin(t * 1.5 + i), nitka_do=(gx, sy + 62))
    # rodzina: stoi, potem wszyscy patrzą w górę, najstarszy zdejmuje kapelusz
    pat = A.gladko(A.okno(t, tl + 0.3, tl + 1.0))
    zd = A.gladko(A.okno(t, tf + 0.3, tf + 0.9))
    si = A.gladko(A.okno(t, tf - 0.15, tf + 0.25))
    for i, (kto, x, h, f) in enumerate((("alz_matka", 520, 288, 1), ("alz_syn", 772, 300, -1), ("alz_corka", 866, 270, -1))):
        op = 0.12 * i
        pp = A.gladko(A.okno(t, tl + 0.3 + op, tl + 0.95 + op))
        K.lalka(st, t, kto, kto, x, h=h, flip=f, przod=(lambda s: (s["bark_przod"][0] + s["flip"] * 26, s["bark_przod"][1] + 78)), tyl=8, kiwa=-15 * pp, lean=-1.5 * pp, mina=[(0.0, "neutral"), (tl + 0.4, "zdziwienie"), (tl + 1.6, "neutral")], glebia=-0.2 * i)
    szk = K.lalka(st, t, "alz_dziadek", "alz_dziadek", 640, h=302, przod=(lambda s: (s["bark_przod"][0] + 28 + (s["bark_przod"][0] + 2 - s["bark_przod"][0] - 28) * si * (1 - zd), s["bark_przod"][1] + 70 - 152 * si * (1 - zd))), lokiec=("gora", "dol"), tyl=10, kiwa=-14 * pat + 16 * zd, mina=[(0.0, "neutral")])
    gx, gy = szk["punkt_g"](152, 92)
    if zd > 0:
        hx, hy = szk["przod"]["dlon"]
        gx, gy = gx + (hx + 8 - gx) * W.clamp(zd * 1.6), gy + (hy + 10 - gy) * W.clamp(zd * 1.6)
    W.rz(st, t, "kapelusz dziadka", RZ.kapelusz("kapelusz", 110, (92, 82, 76), (60, 54, 52)), gx, gy, w=66, p=szk["p"] + 0.0024, anchor=(0.5, 0.86), rot=-10 * pat * (1 - zd) + 8 * zd, z=0.1)
    W.platki(st, t, n=26, p=W.P_LALKI + 0.01, seed=11, v=(24, 50), wiatr=14.0, alpha=0.8)
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.0, extra=(0.97, 1.0, 1.02))
