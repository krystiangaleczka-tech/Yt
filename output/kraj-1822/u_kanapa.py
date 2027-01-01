"""Miejsce „salon” po powrocie: bruk składa się w kanapę, telefon pokazuje reklamę raju (kanapa, klamra)."""
import math

import ruch as M
import rysunki_kraj as D
import rzeczy as RZ
import u_final as FN
import u_salon as US
import u_wybrzeze as WY
from PIL import ImageDraw
from rysunki_kraj import ATRAMENT, CZERW, KREM, ZLOTO, kawalek, klej, napis, nowy, pr_, px, wytnij
from wspolne import Kamera, arkusz, back, bohater, clamp, drga, ease, klad, koniec, krzywa, lerp, mrugniecie, plotno, pr, sh, szum, tor, wej, winieta, wyh, zrob

RY = arkusz()
HX, PASY, SB = 380, 762, 0.62  # Chris na kanapie: środek, wysokość pasa, skala
TK = 0.50  # skala telefonu
EKW, EKH = 208, 376  # ekran telefonu w jego jednostkach


# ---------- telefon z reklamą ----------
@RY
def obudowa(jasny):
    """Telefon ekranem do widza; ekran wypełnia reklama kładziona osobno. Kotwica: środek."""
    w, h, cx, cy = 280, 460, 140, 230
    q = [(20, 34), (38, 14), (w - 38, 14), (w - 20, 34), (w - 20, h - 34), (w - 38, h - 14), (38, h - 14), (20, h - 34)]
    im = kawalek(w, h, krzywa(q, 5), (38, 36, 48), 11, "gladki", edge=2)
    im = klej(im, kawalek(w, h, pr_(cx - EKW / 2, cy - EKH / 2, cx + EKW / 2, cy + EKH / 2), (150, 208, 226) if jasny else (24, 26, 40), 12, "gladki", edge=1), 0.1)
    ImageDraw.Draw(im).ellipse([px(cx - 7), px(20), px(cx + 7), px(34)], fill=(70, 68, 84, 255))
    return zrob(im, (cx, cy), 1.0, kontur=2.6)[0]


@RY
def obrazek(dziura):
    """Papierowa reklama: niebo, morze, plaża; w miejscu pałacu dziura, przez którą widać dżunglę. Kotwica: środek ekranu."""
    w, h, cx, cy = EKW + 20, EKH + 20, EKW / 2 + 10, EKH / 2 + 10
    im = kawalek(w, h, pr_(10, 10, w - 10, h - 10), (146, 206, 222), 21, "gladki", edge=2)
    im = klej(im, kawalek(w, h, RZ.elipsa_(cx + 62, 106, 24, 24), (252, 214, 110), 22, "gladki", edge=2), 0.2)
    im = klej(im, kawalek(w, h, krzywa([(10, 206), (60, 200), (110, 208), (160, 200), (w - 10, 206), (w - 10, 300), (10, 300)], 4), (92, 176, 190), 23, "gladki", edge=2), 0.2)
    im = klej(im, kawalek(w, h, krzywa([(10, 252), (70, 240), (140, 250), (w - 10, 238), (w - 10, h - 10), (10, h - 10)], 5), (240, 214, 150), 24, "gladki", edge=2), 0.3)
    napis(im, "PARADISE", cx, 44, 42, (178, 52, 46))
    if dziura:
        wytnij(im, [(cx + x * 0.60, cy + 8 + y * 0.60) for x, y in D.DZIURA])
    return zrob(im, (cx, cy), 1.0, kontur=1.6, cien_=False)[0]


@RY
def cenowka():
    """Papierowa metka, taka sama jak przy mapie w pierwszym ujęciu: 1 ACRE i cena. Kotwica: środek."""
    w, h = 150, 128
    im = kawalek(w, h, [(34, 8), (116, 8), (142, 36), (142, 120), (8, 120), (8, 36)], KREM, 31, "gladki", edge=3)
    im = klej(im, kawalek(w, h, [(75 + 6 * math.cos(a * math.pi / 5), 22 + 6 * math.sin(a * math.pi / 5)) for a in range(10)], (70, 50, 46), 32, "gladki", edge=0), 0.0)
    napis(im, "1 ACRE", 75, 56, 30, (48, 28, 22))
    napis(im, "$49", 75, 94, 42, CZERW)
    return zrob(im, (75, 64), 1.0, kontur=2.2)[0]


@RY
def kup(w_=0):
    """Przycisk BUY. Kotwica: środek."""
    im = kawalek(190, 70, krzywa([(40, 8), (150, 8), (164, 35), (150, 62), (40, 62), (26, 35)], 6), (92, 128, 108), 41, "gladki", edge=3)
    napis(im, "BUY", 95, 36, 34, KREM)
    return zrob(im, (95, 35), 1.0, kontur=2.2)[0]


@RY
def palec():
    """Wyprostowany palec wskazujący; nasada chowa się pod pięścią. Kotwica: nasada."""
    im = kawalek(40, 90, krzywa([(9, 84), (8, 40), (10, 16), (20, 6), (30, 16), (32, 40), (31, 84)], 6), (246, 196, 156), 51, "gladki", edge=1)
    RZ.kr(im, [((13, 44), (27, 43)), ((14, 49), (26, 48))], (196, 130, 100), 0.8, 2)
    return zrob(im, (20, 78), 1.0, kontur=2.2)[0]


def telefon(can, t, kam, x, y, rot, od, kat=6.0, par=1.0, oczy=0.0):
    """Telefon z reklamą. od: słownik chwil (obraz, palmy, palac, cena, kup), w których elementy wskakują na ekran; kat: obrót pałacu na zawiasie; oczy: 0–1 ślepia w dziurze."""
    r = math.radians(rot)

    def e(spr, u, w, s=1.0, sy=None, ro=0.0):
        klad(can, spr, x + TK * (u * math.cos(r) - w * math.sin(r)), y + TK * (u * math.sin(r) + w * math.cos(r)), kam, par, rot + ro, TK * s, TK * (s if sy is None else sy))
    wst = lambda k: back(pr(t, od[k], 0.24), 2.0)
    e(obudowa(t > od["obraz"]), 0, 0)
    if t <= od["obraz"]:
        return
    otw = kat < -14
    if otw:  # za obrazkiem ta sama dżungla co w mapie
        e(D.dzungla(), 0, 8, 0.50)
        for a, b, s in ((-26, 12, 0.62), (22, -10, 0.48)):
            if oczy > 0:
                e(D.oczy(), a, b, s, s * oczy)
    e(obrazek(otw), 0, 0)
    for u, w, s, v in ((-74, 116, 0.30, 0), (76, 124, 0.33, 1)):
        q = wst("palmy")
        if q > 0.02:
            e(WY.palma(v), u, w, s, s * q, 2.4 * math.sin(t * 2.0 + u))
    q = wst("palac")
    if q > 0.02:
        z = (0.60 * D.ZAWIAS[0], 8 + 0.60 * D.ZAWIAS[1])
        e(D.palac()[int(t * 8) % 3], z[0], z[1], 0.60 * q, None, kat)
    q = wst("kup")
    if q > 0.02:
        e(kup(), 0, 154, q * (1 + 0.03 * math.sin(t * 6)))
    q = wst("cena")
    if q > 0.02:
        e(cenowka(), 66, -112, 0.72 * q, None, 8 * math.sin(t * 3))


# ---------- kanapa ----------
# słowa lektora: You wake up 0,0–0,3 · couch 1,1–1,5 · Your phone 1,9–2,3 · an ad 3,8–4,2 · A piece of paradise 4,6–5,7 · a great price 6,5–7,3
SKLAD, SPADL, TEL, REKL, PALMY, PALAC_, CENA_, KUP_ = 0.26, 0.62, 2.10, 3.52, 4.62, 5.36, 6.62, 7.36
OD = dict(obraz=REKL, palmy=PALMY, palac=PALAC_, cena=CENA_, kup=KUP_)
CHW = (-58, 58)  # chwyt: lewy dolny róg telefonu
TX, TY = HX - 140, 566  # telefon w lewej dłoni


def kam_kanapa(t):
    k = FN.kam_pogrzeb(11.36)
    p0 = M.wprost((k.x - (FN.KTX - 10 - 400), k.y, k.z), (400, 590, 0.98))
    x, y, z = M.kam_tor(t, [(0, p0), (SKLAD + 0.1, p0), (0.9, (400, 590, 0.98), ease), (TEL - 0.2, (392, 584, 1.10)), (TEL + 0.3, (360, 570, 1.42), ease), (REKL - 0.1, (340, 560, 1.50)), (REKL + 0.5, (HX - 100, 556, 2.20), ease), (CENA_ - 0.34, (HX - 104, 556, 2.30)), (CENA_ - 0.02, (TX + 14, TY - 8, 3.30), ease), (KUP_ + 0.42, (TX + 12, TY + 4, 3.38)), (KUP_ + 0.80, (HX - 116, 562, 2.44), ease), (9.1, (HX - 116, 562, 2.50))])
    d = 9 * math.exp(-8 * (t - SPADL)) * (t > SPADL)
    return Kamera(x, y, z, M.SPOKOJ * d * math.sin(t * 71), M.SPOKOJ * d * math.cos(t * 59))


def pokoj_k(can, t, kam, q=1.0, ks=1.0):
    """Salon: połówki pokoju rozkładają się od brzegów (q), kanapa staje (ks)."""
    for z in (-1, 1):
        klad(can, RZ.odcien(US.pokoj(z), (lerp(0.55, 1, q),) * 3), 400 + z * 940, 1028, kam, 1, z * 5 * (1 - q), max(0.01, q), 1 + 0.08 * (1 - q))
    if ks > 0.02:
        klad(can, US.kanapa(), 388, 974, kam, 1, 0, 1 + 0.10 * (1 - ks), ks)


def kanapa(t):
    """Bruk placu zawija się do środka i zamyka jak kartka · otwiera się salon, wstaje kanapa, Chris spada na nią z góry i podskakuje · rozgląda się, klepie siedzenie · telefon spada mu prosto w dłoń ·
    ekran się zapala: palmy, pałac, papierowa metka 1 ACRE $49, przycisk BUY · uśmiecha się do reklamy."""
    kam = kam_kanapa(t)
    v = int(t * 8 + 1e-6) % 3
    can = plotno((236, 214, 170), 31)
    if t < SKLAD:  # plac zamyka się jak książka
        k2 = Kamera(kam.x + FN.KTX - 410, kam.y, kam.z, kam.dx, kam.dy)
        klad(can, RZ.odcien(WY.slonce(), (1.0, 0.98, 0.94)), 860, 300, k2, 0.3, (t + 11.4) * 4, 0.8, 0.8)
        FN.plac(can, t + 11.4, k2, 1)
        FN.katedry(can, t + 11.4, k2)
        FN.kataf(can, t + 11.4, v, k2)
        FN.zwin(can, kam, lerp(0.34, 1.0, wej(pr(t, 0, SKLAD - 0.02))), 400)
    else:  # i otwiera na salonie
        pokoj_k(can, t, kam, 1, back(pr(t, SKLAD + 0.12, 0.30), 1.4) if t > SKLAD + 0.12 else 0)
    chris_k(can, t, v, kam)
    if t >= SKLAD:
        FN.zwin(can, kam, 1 - ease(pr(t, SKLAD, 0.40)), 400)
    winieta(can, (16, 20, 34), 150)
    im = koniec(can, kam)
    return M.smuga(im, kam_kanapa(t - 1 / 24), kam) if t > 0.05 else im


def chris_k(can, t, v, kam, klam=None):
    """Chris na kanapie. klam: czas ujęcia „klamra” albo None."""
    c = klam
    x = HX
    if c is None and t < 0.20:
        return
    y = PASY if c is not None or t > SPADL else lerp(-420, PASY, wej(pr(t, 0.20, SPADL - 0.20)))
    odb = -54 * abs(math.sin(math.pi * (t - SPADL) / 0.34)) * math.exp(-3.6 * (t - SPADL)) if c is None and t > SPADL else 0
    y += odb
    p = dict(s=SB, nogi="siedzi", sq=0.010 * math.sin(t * 2.4) + (-0.10 * math.exp(-7 * (t - SPADL)) * (t > SPADL) if c is None else 0))
    ld, pd = (TX + CHW[0], TY + CHW[1]), (HX + 118, y + 20)
    if c is not None or t > TEL - 0.05:
        p["zza"] = "L"  # przedramię za telefonem, na wierzchu pięść na jego brzegu
    if c is None:
        wst = t < 1.0
        p["mina"] = "zdziwienie" if t < 1.05 else "neutral" if t < PALAC_ + 0.3 else "radosc" if t < PALAC_ + 1.1 else "neutral" if t < KUP_ + 0.62 else "zdziwienie" if t < KUP_ + 1.12 else "neutral"
        p["wz"] = (0, 6) if t < SPADL else (-7, 0) if t < 1.0 else (7, 0) if t < 1.32 else (6, 7) if t < 1.76 else (0.01, 0) if t < TEL - 0.24 else (-5, -7) if t < TEL else (-7, 4)
        p["grot"] = tor(t, [(0, 0), (SPADL, 0), (SPADL + 0.1, 9, wyh), (1.0, -7, ease), (1.3, 8, ease), (1.8, 0, ease), (TEL - 0.1, -6, ease), (TEL + 0.3, -9, ease), (PALMY - 0.02, -9), (PALMY + 0.14, -14, wyh), (PALMY + 0.6, -9, ease), (PALAC_ + 0.26, -9), (PALAC_ + 0.42, -3, wyh), (PALAC_ + 1.0, -9, ease), (KUP_ + 0.54, -9), (KUP_ + 0.68, -15, wyh), (KUP_ + 1.2, -8, ease), (9, -8)])
        p["mrug"] = p["mina"] == "neutral" and mrugniecie(t, 1.30, 1.90, 2.9, 4.0, 6.9, 8.3)
        if t < SPADL:  # leci z góry, ręce do góry
            n = 16 * math.sin(t * 38)
            p["L"], p["P"] = ((x - 140, y - 250 + n),), ((x + 140, y - 250 - n),)
            p["dP"] = p["dL"] = "otwarta"
        else:
            kl = 26 * abs(math.sin((t - 1.36) * 12)) if 1.36 < t < 1.80 else 0  # klepie siedzenie: prawdziwa kanapa
            sp = ease(pr(t, SPADL + 0.1, 0.3))
            pd = (lerp(x + 140, HX + 122, sp), lerp(y - 210, PASY + 20 - kl, sp))
            un = ease(pr(t, TEL - 0.34, 0.26))
            l0 = (lerp(x - 140, HX - 122, sp), lerp(y - 210, PASY + 20, sp))
            ug = drga(t, TEL, 26, 3.2, 5) if t > TEL else 0
            ld = (lerp(l0[0], ld[0], un), lerp(l0[1], ld[1], un) + ug)
            p["P"], p["L"] = (pd,), (ld,)
            p["dP"] = "otwarta" if t < 1.9 else "piesc"
        if t > KUP_ + 0.5:
            u = ease(pr(t, KUP_ + 0.5, 0.9))
            p["P"], p["dP"] = ((lerp(HX + 122, HX + 40, u), lerp(PASY + 20, TY + 150, u)),), "piesc"
    else:
        p["mina"] = "neutral" if c < ODP + 0.12 else "zdziwienie" if c < ODP + 0.9 else "neutral"
        p["wz"] = (-7, 4) if c < SPOJ else (0.01, 0)
        p["grot"] = tor(c, [(0, -8), (ODP, -8), (ODP + 0.14, -13, wyh), (SPOJ - 0.1, -11), (SPOJ + 0.4, 0, ease), (9, 0)])
        p["mrug"] = p["mina"] == "neutral" and mrugniecie(c, 0.5, SPOJ + 0.02, 4.35)
        p["L"] = (ld,)
        u = ease(pr(c, KCI, 0.42))
        a = lerp(HX + 40, TX + 64, u)
        b = lerp(TY + 150, TY + 112, u) + 3 * math.sin(c * 5) * u
        od = ease(pr(c, ODP + 0.05, 0.16)) * 16
        p["P"], p["dP"] = ((a + od, b + od * 0.6),), "piesc"

    def cz(cn, info):
        d = info["rece"]["L"]["dlon"]
        if c is not None:
            telefon(cn, t, kam, d[0] - CHW[0], d[1] - CHW[1], -3 + 0.6 * math.sin(t * 1.6), OD, kat_t(c), 1.0, back(pr(c, ODP + 0.5, 0.14), 2) * (0.1 if ODP + 1.0 < c < ODP + 1.08 else 1) if c > ODP + 0.5 else 0)
        elif t > TEL:
            telefon(cn, t, kam, d[0] - CHW[0], d[1] - CHW[1], -3 + 0.6 * math.sin(t * 1.6) + drga(t, TEL, 10, 3, 5), OD)
        elif t > TEL - 0.42:  # spada z góry, prosto w dłoń
            q = wej(pr(t, TEL - 0.42, 0.42))
            telefon(cn, t, kam, TX, lerp(-260, TY, q), -200 * (1 - q) - 3, OD)
        if c is not None:  # palec wyciąga się do BUY, potem cofa się pod pięść
            wy = ease(pr(c, KCI + 0.2, 0.25)) * (1 - ease(pr(c, SPOJ + 0.1, 0.4)))
            g = info["rece"]["P"]["dlon"]
            if wy > 0.03:
                klad(cn, palec(), g[0] - 6, g[1] - 4, kam, 1, -52, 0.62, 0.62 * wy)
    bohater(can, t, v, kam, x, y, p, cz)


def dz_kanapa(S_):
    from dzwieki import papier, pop, stuk, swist, ton
    S_.dodaj(papier(0.34), 0.02, 0.40, 400)
    S_.dodaj(papier(0.3), SKLAD, 0.34, 400)
    S_.dodaj(swist(0.3, 300, 1500), 0.30, 0.22, 380)
    S_.dodaj(stuk(80, 0.26), SPADL, 0.70, 380)
    S_.dodaj(stuk(110, 0.16), SPADL + 0.34, 0.30, 380)
    for a in (1.44, 1.70):
        S_.dodaj(stuk(130, 0.09), a, 0.26, 500)
    S_.dodaj(stuk(260, 0.07), TEL, 0.36, 240)
    for j, a in enumerate((REKL, REKL + 0.12)):
        S_.dodaj(ton(880 + 294 * j, 880 + 294 * j, 0.22, 9, 0.003), a, 0.16, 240)
    for j, a in enumerate((PALMY, PALAC_, CENA_, KUP_)):
        S_.dodaj(pop(430 + 60 * j), a, 0.34, 240)


# ---------- klamra ----------
# słowa lektora: beautiful drawings 0,3–0,7 · But no photographs 1,1–1,9; potem cisza
KCI, ODP, SPOJ = 0.70, 1.84, 3.10


def kat_t(c):
    """Pałac na ekranie: wisi krzywo jak na stoisku, potem odpada na zawiasie."""
    return (6 if c < ODP else lerp(6, -100, wej(pr(c, ODP, 0.18)))) + (drga(c, ODP + 0.18, 24, 2.4, 2.8) if c > ODP + 0.18 else 0)


def kam_klamra(t):
    k = kam_kanapa(9.06)
    p0 = M.wprost((k.x, k.y, k.z), (HX - 60, 540, 1.9))
    x, y, z = M.kam_tor(t, [(0, p0), (0.62, (TX + 6, TY + 4, 3.10), ease), (ODP + 0.60, (TX + 8, TY + 6, 3.24)), (SPOJ - 0.05, (HX - 66, 540, 1.98), ease), (5.2, (HX - 30, 520, 2.24), ease)])
    return Kamera(x, y, z)


def klamra(t):
    """Najazd na ekran: palmy, pałac, wszystko rysowane · palec zbliża się do BUY · na „no photographs” pałac odpada jak na stoisku, za nim dżungla i ślepia · odjazd: Chris podnosi wzrok na nas · z telefonu wylatuje komar · cisza."""
    kam = kam_klamra(t)
    T_ = t + 9.1
    v = int(T_ * 8 + 1e-6) % 3
    can = plotno((70, 88, 118), 31)
    pokoj_k(can, T_, kam)
    chris_k(can, T_, v, kam, t)
    if t > ODP + 0.9:  # komar: z dziury, nad telefonem, obok nosa, w kadr
        u = pr(t, ODP + 0.9, 2.3)
        if u < 1:
            klad(can, D.komar(int(t * 24) % 2), tor(u, [(0, TX), (0.3, TX + 60), (0.6, HX + 60), (1, HX + 420)]) + 12 * math.sin(t * 9), tor(u, [(0, TY), (0.3, TY - 120), (0.6, TY - 150), (1, TY - 330)]) + 14 * math.sin(t * 7), kam, 1.04, 0, 0.42 + 0.2 * u, 0.42 + 0.2 * u)
    winieta(can, (16, 20, 34), 165)
    im = koniec(can, kam)
    return M.smuga(im, kam_klamra(t - 1 / 24), kam) if t > 0.05 else im


def dz_klamra(S_):
    from dzwieki import komar, skrzyp, stuk
    S_.dodaj(skrzyp(330, 0.12), ODP, 0.26, 240)
    S_.dodaj(stuk(210, 0.09), ODP + 0.18, 0.34, 240)
    S_.dodaj(komar(2.3), ODP + 0.9, 0.12, 420)


UJECIA = {"kanapa": (kanapa, dz_kanapa), "klamra": (klamra, dz_klamra)}
