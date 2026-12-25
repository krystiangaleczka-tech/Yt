"""Scena teatru: reflektory pokazują opony ukryte w całym filmie, gwiazda rzuca cień opony, opony się kłaniają."""
import math

import rzeczy as RZ
import wspolne as W
from drukarnia import prasa
from rachunki import fotel_opona
from sala import tafla
from trakt import slup
from wspolne import A, K, KL, sl

CIEMNO = 0.17


def kurtyna_tyl(st, t, tint=(1.0, 1.0, 1.0), p=None):
    """Zasłonięta kurtyna w głębi sceny (te same fałdy co między aktami)."""
    p = W.P_SC if p is None else p
    for s in (-1, 1):
        for i in range(2):
            K.uk(st, t).put("kurtyna", W.Z0.kurtyna(s), 640 + s * (-14 + 700 * i), -110, p - 0.0004 * i, w=740, anchor=(1.0 if s < 0 else 0.0, 0.0), rot=0.25 * W.noise(t, 300 + s, 0.5), shadow=None, tint=tint)


@KL.klocek
def deski_sceny(seed=3701):
    return KL.podloga(2600, 260, "deski", (84, 58, 46), seed=seed)


@KL.klocek
def reflektor(seed=3703):
    w, h = 110, 120
    return KL.sklej(w, h, [(KL.R(48, 0, 62, 30), (70, 66, 68), dict(edge=1)), (KL.P([(30, 26), (80, 26), (94, 92), (16, 92)]), (58, 56, 62), dict(edge=2, shade=0.18)), (KL.E(55, 92, 40, 14), (96, 92, 92), dict(edge=1)), (KL.E(55, 93, 31, 9), (206, 196, 160), dict(edge=0, cien=0.1)), (KL.L([(18, 30), (18, 62)], 6), (70, 66, 68), dict(edge=1)), (KL.L([(92, 30), (92, 62)], 6), (70, 66, 68), dict(edge=1))], seed)


def s_pay_swiatla(st, w, t, T):
    C = [sl("pay_swiatla", s) for s in ("tire", "hiding", "sight", "every", "scene")]
    A.kadr(st, t, T, "Z", na=(560, 470), do=(640, 396), typ_do="PO", ruch_="przejazd", od=-0.3, przez=1.9, pf=W.P_LALKI, seed=81)
    kurtyna_tyl(st, t, tint=(0.30, 0.26, 0.30))
    W.podloga(st, deski_sceny(), y=566)
    XS = [152, 356, 736, 936, 1146]
    J_ = [A.gladko(A.okno(t, c - 0.03, c + 0.06)) for c in C]
    blysk = [math.exp(-7 * max(0, t - c)) * (t >= c) for c in C]
    ton = lambda i: (lambda k: (k, k, k * (1.0 if k > 0.9 else 1.12)))(CIEMNO + (1 - CIEMNO) * J_[i])  # noqa: E731
    # sztankiet z reflektorami
    W.rz(st, t, "sztankiet", W.skl(1400, 20, [(KL.R(0, 4, 1400, 16), (60, 58, 62), dict(edge=1))], 3705), 640, 34, w=1500, p=W.P_LALKI - 0.055, anchor=(0.5, 0.5), rodzaj="dekoracja")
    for i, x in enumerate(XS):
        W.rz(st, t, f"reflektor {i + 1}", reflektor(), x, 34, h=88, p=W.P_LALKI - 0.054, anchor=(0.5, 0.0), rot=(8, 4, -2, -5, -8)[i] * 0.5, rodzaj="dekoracja")
        if J_[i] > 0:
            W.snop(st, x, 104, 600, w=300 + 60 * blysk[i], p=W.P_LALKI - 0.05, alpha=(0.30 + 0.3 * blysk[i]) * J_[i], kolor=(255, 236, 190))
            W.poswiata(st, x, 108, 130 + 120 * blysk[i], W.P_LALKI - 0.049, 0.8 * J_[i], (1.0, 0.92, 0.7))
            W.plama_swiatla(st, x, 694, 330, 70, p=W.P.droga + 0.02, alpha=0.55 * J_[i])
    # 1: taboret Brasa
    W.rz(st, t, "opona taboret", RZ.opona_lezy(200, 104, siedzisko=(150, 60, 50)), XS[0], 702, w=188, p=W.P_LALKI - 0.006, tint=ton(0))
    K.lalka(st, t, "Bras", "bras", XS[0], h=306, y=W.y_siedzi("bras", 306, 616), siedzi=True, przod=(lambda s: (s["bark_przod"][0] + 34, s["bark_przod"][1] + 74)), tyl=20, tint=ton(0), kiwa=16 * A.okno(t, C[0] + 0.1, C[0] + 0.4) * (1 - A.okno(t, C[1], C[1] + 0.4)) - 6 * A.okno(t, C[2], C[2] + 0.4), mina=[(0.0, "neutral"), (C[0] + 0.1, "zdziwienie")])
    # 2: rama lustra
    a = 2.0 * math.sin(t * 1.5) + 4 * blysk[1] * math.sin(t * 20)
    W.nitka(st, t, "sznur lustra", [(XS[1], 40), (XS[1], 246)], W.P_LALKI - 0.03, width=3, color=tuple(int(c * ton(1)[0]) for c in (214, 196, 150)), alpha=1.0)
    W.rz(st, t, "tafla lustra", tafla(), XS[1], 330, w=122, p=W.P_LALKI - 0.0296, anchor=(0.5, 0.5), tint=ton(1))
    W.opona(st, t, "opona rama lustra", XS[1], 330, 180, p=W.P_LALKI - 0.029, felga="pusta", rot=a, tint=ton(1))
    # 0: drogowskaz z poprzedniego ujęcia, od którego odjeżdża kamera
    dg = (0.62, 0.56, 0.56)
    W.rz(st, t, "słup drogowskazu", slup(), 560, 700, h=300, p=W.P_LALKI - 0.02, rodzaj="dekoracja", tint=dg)
    W.rz(st, t, "drogowskaz", RZ.drogowskaz(230, 90, "600 KM", 0, 1, strzalka=True), 572, 478, w=236, p=W.P_LALKI - 0.019, anchor=(0.5, 0.5), rot=-2 + 6 * math.sin(t * 5) * math.exp(-1.4 * t), tint=dg)
    # 3: huśtawka
    an = math.radians(9 * math.sin(t * 2.0 + 0.4))
    hx, hy = XS[2] + 320 * math.sin(an), 40 + 320 * math.cos(an)
    W.nitka(st, t, "sznur huśtawki", [(XS[2], 40), (hx, hy - 62)], W.P_LALKI - 0.016, width=4, color=tuple(int(c * ton(2)[0]) for c in (214, 196, 150)), alpha=1.0)
    W.opona(st, t, "opona huśtawka", hx, hy, 140, p=W.P_LALKI - 0.0155, felga="pusta", rot=math.degrees(an), tint=ton(2))
    # 4: fotel księgowego, 5: koło prasy
    W.rz(st, t, "opona fotel", fotel_opona(), XS[3], 704, h=292, p=W.P_LALKI - 0.012, rodzaj="mebel", tint=ton(3), rot=0.8 * math.sin(t * 24) * blysk[3])
    hp = 330
    W.rz(st, t, "prasa", prasa(), XS[4], 700, h=hp, p=W.P_LALKI - 0.02, rodzaj="mebel", tint=ton(4), crop=False)
    wp = hp * 460 / 380
    W.opona(st, t, "opona koło prasy", XS[4] + (0.24 - 0.5) * wp, 700 - hp * 0.5, 156, p=W.P_LALKI - 0.0194, rot=60 * max(0.0, t - C[4] + 0.05) * J_[4], tint=ton(4))
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.06, extra=(1.02, 0.99, 0.97))


# ---------- 82 ----------

@KL.klocek
def cien_gwiazdy(k=0, seed=3711):
    """Cień: k = 0 gwiazda, k = 24 opona (bieżnik, pierścień, pięć szprych). Miękki, do położenia na kurtynie."""
    S = 520
    c, R = S / 2, S / 2 - 22
    u = k / 24
    pt = RZ.pts_gwiazdy(0, 0, R)
    kat = sorted((math.atan2(y, x) % (2 * math.pi), math.hypot(x, y)) for x, y in pt)
    kat = [(kat[-1][0] - 2 * math.pi, kat[-1][1])] + kat + [(kat[0][0] + 2 * math.pi, kat[0][1])]

    def r_gw(a):
        for (a0, r0), (a1, r1) in zip(kat, kat[1:]):
            if a0 <= a <= a1:
                x0, y0, x1, y1 = r0 * math.cos(a0), r0 * math.sin(a0), r1 * math.cos(a1), r1 * math.sin(a1)
                dx, dy = x1 - x0, y1 - y0
                m = math.cos(a) * dy - math.sin(a) * dx
                return (x0 * dy - y0 * dx) / m if abs(m) > 1e-6 else r0
        return R
    m = KL.Image.new("L", (S, S), 0)
    d = KL.ImageDraw.Draw(m)
    n = 360
    zeb = W.clamp((u - 0.6) / 0.4)
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        kol = R * (1 - 0.055 * zeb * ((i // 5) % 2))
        r = r_gw(a) * (1 - u) + kol * u
        pts.append((c + r * math.cos(a), c + r * math.sin(a)))
    d.polygon(pts, fill=255)
    otw = 0.64 * R * W.clamp((u - 0.35) / 0.65)
    if otw > 4:
        d.ellipse([c - otw, c - otw, c + otw, c + otw], fill=0)
        r2 = 0.64 * R + 3
        d.polygon([(c + x, c + y) for x, y in RZ.pts_gwiazdy(0, 0, r2)], fill=255)
    m = m.filter(KL.ImageFilter.GaussianBlur(4)) if hasattr(KL, "ImageFilter") else m
    im = KL.Image.new("RGBA", (S, S), (34, 6, 12, 0))
    im.putalpha(m)
    return im


def s_pay_reklama(st, w, t, T):
    tb, tn = sl("pay_reklama", "best"), sl("pay_reklama", "never")
    A.kadr(st, t, T, "PP", na=(640, 372), ruch_="dojazd", seed=82, drift=0.5)
    z = A.gladko(A.okno(t, tb - 0.03, tb + 0.05))
    bl = math.exp(-6 * max(0, t - tb)) * (t >= tb)
    k0 = 0.42 + 0.58 * z
    kurtyna_tyl(st, t, tint=(k0, k0 * 0.96, k0 * 0.98))
    W.podloga(st, deski_sceny(), y=600)
    # gwiazda zjeżdża na nitce
    y = A.tor(t, (-0.7, -150.0), (1.0, 316.0), przestrzal=0.05)
    a = 9 * math.sin(t * 2.2) * math.exp(-0.35 * max(0, t - 0.9))
    x = 600 + 14 * math.sin(t * 1.6)
    ros = A.gladko(A.okno(t, tn - 0.15, tn + 1.05))
    k = int(round(24 * A.gladko(A.okno(t, tn, tn + 1.0))))
    if z > 0:
        W.poswiata(st, 660, 350, 1000 + 160 * bl, W.P_SC + 0.004, 0.42 * z + 0.2 * bl, (1.0, 0.86, 0.6))
        dd = 236 + 252 * ros
        K.uk(st, t).put("cień gwiazdy", KL.spr("cień gwiazdy", cien_gwiazdy(k), rim=0, crop=False, pad=0), x + 84 + 40 * ros, y + 46 + 4 * ros, W.P_SC + 0.006, "rzecz", w=dd * 1.09, anchor=(0.5, 0.5), rot=a * (1 - ros) + 20 * ros + 7 * max(0.0, t - tn - 0.6), alpha=0.72 * z, shadow=None)
    W.gwiazda(st, t, "gwiazda", x, y, 196, p=W.P_LALKI, rot=a, nitka_do=(x + 4, -160))
    if z > 0:
        W.poswiata(st, x, y, 330, W.P_LALKI + 0.002, 0.22 * z, (1.0, 0.9, 0.6))
        W.plama_swiatla(st, 640, 660, 760, 90, p=W.P.droga + 0.02, alpha=0.5 * z)
    W.rampa(st)
    if z > 0:
        st.spot = (650, 360, W.P_SC, 520, 0.42 * z)
    W.swiatlo(st, w, t, dim=1.06, extra=(1.03, 0.99, 0.95))


# ---------- 84 ----------

@KL.klocek
def obrocona(felga="stal", kat=0, seed=3721):
    return RZ.opona(240, felga).rotate(-kat, resample=KL.Image.BICUBIC)


def s_uklon_opon(st, w, t, T):
    A.kadr(st, t, T, "PO", na=(640, 386), ruch_="dojazd", seed=84, drift=0.35, truck=0.0)
    kurtyna_tyl(st, t, tint=(0.36, 0.33, 0.36))
    W.podloga(st, deski_sceny(), y=560)
    FELGI = ("stal", "szprychy", "pusta", "szprychy", "stal", "szprychy", "pelna", "stal")
    D = (116, 126, 118, 132, 124, 130, 114, 122)
    for i in range(8):
        s = -1 if i < 4 else 1
        j = 3 - i if i < 4 else i - 4  # 0 — najbliżej środka, wtacza się pierwsza
        x1 = 640 + s * (76 + 148 * j)
        dr = 640 + 60 * j
        t1 = 1.75 + 0.27 * j
        q = W.clamp((t + 0.75) / (t1 + 0.75))
        q = 1 - (1 - q) ** 2.1
        x = x1 + s * dr * (1 - q)
        x += s * 7 * math.sin((t - t1) * 9) * math.exp(-4.5 * (t - t1)) if t > t1 else 0
        kol = 5 * math.sin(t * 1.7 + i * 0.8) * A.gladko(A.okno(t, 4.4, 5.4))
        x += kol
        uk = A.ruch(A.okno(t, 3.05 + 0.02 * j, 3.55 + 0.02 * j), 0.06, 0.05) * (1 - A.ruch(A.okno(t, 3.95, 4.45), 0.0, 0.08))
        d = D[i]
        yb = 684
        st.put(KL.spr("cień pod oponą", KL.plama(420, 90, (0, 0, 0))), x, yb - 2, W.P_LALKI - 0.002, w=d * 1.15, anchor=(0.5, 0.5), alpha=0.5, shadow=None)
        sy = 1 - 0.40 * uk
        dg = 17 * i + math.degrees((x - x1) / (d / 2))
        if uk < 0.004:
            W.opona(st, t, f"opona {i + 1}", x, yb - d / 2, d, p=W.P_LALKI + 0.0004 * j, felga=FELGI[i], rot=dg)
        else:  # ukłon: arkusz już obrócony, spłaszcza się tylko w pionie
            W.rz(st, t, f"opona {i + 1}", obrocona(FELGI[i], int(round(dg / 2)) * 2 % 360), x, yb - d / 2 * sy, w=d * (1 + 0.05 * uk), p=W.P_LALKI + 0.0004 * j, anchor=(0.5, 0.5), sy=sy, crop=False)
    W.plama_swiatla(st, 640, 676, 1500, 130, p=W.P.droga + 0.02, alpha=0.42)
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.05, extra=(1.02, 0.99, 0.95))
