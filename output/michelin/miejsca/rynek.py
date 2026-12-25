"""Rynek o różowym poranku 1926: pięć bistr, fontanna, garaż na rogu i deszcz małych gwiazd."""
import math

import rzeczy as RZ
import wspolne as W
from wspolne import A, K, KL, P, sl

PLENER = True
S = 232 / 300  # skala kamieniczek
P_F = P.wzgorza
K.RZEDY["w_drzwiach"] = P_F - 0.006
BIS = ((292, "AU COQ", (214, 164, 140), "gladka", (146, 72, 66), "spadzisty", "kucharz_bistro"), (524, "LE POIVRE", (170, 180, 160), "bloki", (74, 104, 98), "plaski", "karczmarz"), (756, "MARGOT", (232, 206, 164), "gladka", (196, 104, 62), "spadzisty", "ojciec"),
       (988, "L'OIGNON", (190, 156, 170), "cegla", (110, 66, 92), "plaski", "kelner"), (1220, "CHEZ PAUL", (160, 188, 190), "panele", (58, 94, 112), "spadzisty", "bras"))


@KL.klocek
def dom_bistra(nazwa, kolor, wzor, akcent, dach, seed=2401):
    """Kamieniczka z bistrem: szyld, okno, otwarte drzwi (wycięte), okiennice na piętrze."""
    w, h = 300, 470
    im = KL.fasada(w, h, kolor, wzor=wzor, okna=[(36, 292, 150, 396)], drzwi=[(190, 280, 262, 470)], dach=dach, dach_kol=KL.sh(akcent, 0.8), opaska=KL.sh(kolor, 1.2), cokol=(430, KL.sh(kolor, 0.7)), seed=seed)
    parts = [(KL.R(20, 218, 280, 262), akcent, dict(edge=2))]
    for x in (60, 190):
        parts += [(KL.R(x, 110, x + 50, 176), (104, 92, 104), dict(edge=1)), (KL.R(x - 20, 108, x - 2, 178), KL.sh(akcent, 1.15), dict(edge=1)), (KL.R(x + 52, 108, x + 70, 178), KL.sh(akcent, 1.15), dict(edge=1))]
    im.alpha_composite(KL.sklej(w, h, parts, seed + 3))
    return KL.warstwa(im, lambda d: KL.napis(d, (150, 240), nazwa, min(27, 250 / len(nazwa) * 1.4), (250, 236, 200), waga=900))


@KL.klocek
def szlafrok(kolor=(120, 78, 110), seed=2411):
    w, h = 130, 220
    return KL.sklej(w, h, [(KL.P([(34, 4), (62, 30), (56, h - 4), (6, h - 6), (18, 26)]), kolor, dict(edge=2, shade=0.14)), (KL.P([(96, 4), (68, 30), (74, h - 4), (124, h - 6), (112, 26)]), kolor, dict(edge=2, shade=0.14)), (KL.P([(34, 4), (44, 2), (68, 40), (60, 92)]), KL.sh(kolor, 1.3), dict(edge=1)), (KL.P([(96, 4), (86, 2), (62, 40), (70, 92)]), KL.sh(kolor, 1.3), dict(edge=1)),
                           (KL.R(12, 96, 118, 108), KL.sh(kolor, 1.45), dict(edge=1)), (KL.L([(66, 104), (58, 146)], 6), KL.sh(kolor, 1.45), dict(edge=1)), (KL.L([(68, 104), (78, 140)], 6), KL.sh(kolor, 1.45), dict(edge=1))], seed)


@KL.klocek
def fontanna(seed=2413):
    w, h = 320, 200
    k = (196, 188, 178)
    return KL.sklej(w, h, [(KL.R(146, 40, 174, 150), KL.sh(k, 0.9), dict(edge=2)), (KL.P([(98, 34), (222, 34), (196, 60), (124, 60)]), k, dict(edge=2)), (KL.E(160, 32, 62, 9), (150, 190, 204), dict(edge=1)), (KL.E(160, 16, 12, 14), KL.sh(k, 1.05), dict(edge=1)), (KL.P([(14, 128), (306, 128), (288, 196), (32, 196)]), k, dict(edge=2, shade=0.14)), (KL.E(160, 128, 146, 15), KL.sh(k, 1.1), dict(edge=2)), (KL.E(160, 128, 128, 10), (150, 190, 204), dict(edge=1))], seed)


@KL.klocek
def garaz_rog(seed=2415):
    w, h = 300, 420
    im = KL.fasada(w, h, (150, 146, 150), wzor="blacha", okna=(), drzwi=(), dach="plaski", dach_kol=(92, 84, 96), opaska=(180, 176, 180), cokol=(390, (110, 104, 110)), seed=seed)
    im.alpha_composite(KL.sklej(w, h, [(KL.R(30, 170, 270, 420), (96, 104, 116), dict(edge=2))] + [(KL.R(36, 182 + i * 34, 264, 208 + i * 34), (112, 122, 134), dict(edge=0, cien=0.3)) for i in range(7)] + [(KL.R(50, 96, 250, 146), (236, 190, 92), dict(edge=2))], seed))
    return KL.warstwa(im, lambda d: KL.napis(d, (150, 121), "GARAGE", 34, (64, 50, 46), waga=900))


def s_h2_gwiazdka(st, w, t, T):
    ts, t46 = sl("h2_gwiazdka", "star"), sl("h2_gwiazdka", "forty-six")
    A.kadr(st, t, T, "PP", na=(560, 400), do=(680, 384), typ_do="PO", ruch_="przejazd", od=ts + 0.2, przez=1.8, pf=P_F, seed=27, wejscie=(0, -40, 1.0))
    W.niebo_barwy(st, (236, 190, 176), (250, 226, 180), chmury=(255, 240, 224), t=t, seed=2417)
    for i in range(8):
        W.rz(st, t, f"dachy w głębi {i}", dachy(i % 3), -260 + 260 * i, 470, w=300, p=P.miasto + 0.001 * i, rodzaj="dekoracja")
    y0 = 604
    # ludzie w drzwiach i kamieniczki
    wyj = [ts + 0.05, t46 + 0.15, t46 + 0.35, t46 + 0.5, t46 + 0.75]
    kol_ = (2, 0, 3, 1, 4)
    for i, (x, naz, kol, wz, ak, da, kto) in enumerate(BIS):
        dx = x + 76 * S
        st.put(KL.spr("sień bistra", KL.sklej(90, 200, [(KL.R(0, 0, 90, 200), (92, 66, 58), dict(kind="gladki"))], 2419)), dx, y0 - 194 * S, P_F - 0.012, w=86 * S, anchor=(0.5, 0.0), shadow=None)
        c = wyj[{1: 0, 0: 1, 2: 2, 4: 3, 3: 4}[i]]
        k = A.gladko(A.okno(t, c, c + 0.35))
        if k > 0:
            f = 1 if i % 2 else -1
            klucz = W.goly(kto) if kto in ("kucharz_bistro", "bras") else kto
            szk = K.lalka(st, t, f"kucharz {i + 1}", klucz, dx - f * 36 * (1 - k), h=142, y=y0 + 6, flip=f, rzad="w_drzwiach", przod=(lambda s: (s["bark_przod"][0] + s["flip"] * 17, s["bark_przod"][1] - 23 + 3 * math.sin(t * 5))) if t > c + 0.5 else 14, tyl=10, kiwa=-12 * A.okno(t, c + 0.3, c + 0.6), mina=[(0.0, "neutral"), (c + 0.4, "zdziwienie"), (c + 1.5, "radosc")], twarz_zakryta=True)
            a = szk["punkt"](168, 206)
            W.rz(st, t, f"szlafrok {i + 1}", szlafrok(((120, 78, 110), (74, 104, 98), (176, 96, 70), (92, 92, 130), (150, 70, 74))[i]), a[0], a[1], w=51, p=szk["p"] + 0.002, anchor=(0.5, 0.0))
        W.rz(st, t, f"bistro {naz}", dom_bistra(naz, kol, wz, ak, da, seed=2401 + i), x, y0, w=300 * S, p=P_F, crop=False, rodzaj="dekoracja")
        # skrzydło drzwi otwarte na zewnątrz
        otw = k
        W.rz(st, t, f"skrzydło {i + 1}", KL.sklej(72, 190, [(KL.R(2, 2, 70, 188), KL.sh(ak, 0.9), dict(edge=2)), (KL.R(14, 18, 58, 90), (196, 206, 206), dict(edge=1)), (KL.E(62, 104, 4, 4), (226, 190, 110), dict(cien=0.1))], 2421 + i), dx - 36 * S, y0, w=72 * S, p=P_F + 0.002, anchor=(0.0, 1.0), sx=1 - 0.88 * otw, rodzaj="dekoracja", crop=False)
    W.rz(st, t, "garaż na rogu", garaz_rog(), 60, y0, w=300 * S, p=P_F, crop=False, rodzaj="dekoracja")
    st.put(KL.spr("bruk rynku", KL.podloga(3200, 220, "beton", (206, 178, 160), seed=2423)), 640, 596, P.drzewa, w=3200, anchor=(0.5, 0.0), shadow=None)
    W.opona(st, t, "opona przed garażem", 60, 622, 128, p=W.P_LALKI - 0.02, rot=-6)
    W.rz(st, t, "stojak opony", KL.sklej(150, 34, [(KL.P([(6, 30), (30, 6), (120, 6), (144, 30)]), (110, 92, 84), dict(edge=2))], 2425), 60, 698, w=140, p=W.P_LALKI - 0.019)
    W.rz(st, t, "fontanna", fontanna(), 760, 704, w=300, p=W.P_LALKI - 0.01, rodzaj="dekoracja")
    for i in range(5):
        q = (t * 0.9 + i / 5) % 1
        for s in (-1, 1):
            W.rz(st, t, "woda fontanny", W.kropla((170, 208, 220)), 760 + s * 62 * q, 544 - 26 * math.sin(math.pi * q * 0.8) + 80 * q * q, h=11, p=W.P_LALKI - 0.009, anchor=(0.5, 0.5))
    # pierwsza gwiazda: spada na szyld AU... środkowego lewego bistra, reszta sypie się od „forty-six”
    X1, Y1 = 524 - 10, y0 - 470 * S + 214 * S
    y = W.upadek(t, ts - 1.55, Y1 - 230, Y1, dl=1.55, odb=0.09, dl_odb=0.3)
    W.gwiazda(st, t, "pierwsza gwiazda", X1, y, 46, p=P_F + 0.006, rot=(200 * (1 - A.okno(t, 0, ts))) if t < ts else 6 * math.sin((t - ts) * 14) * math.exp(-4 * (t - ts)))
    r = KL.random.Random(46)
    for i in range(45):
        c = t46 - 0.1 + 2.6 * i / 45 + r.uniform(0, 0.1)
        x = r.uniform(-120, 1400)
        rod = i % 3
        cel = {0: y0 - 470 * S + S * r.choice((214, 60, 210)), 1: 660 + r.uniform(0, 34), 2: 640 + r.uniform(0, 40)}[rod]
        if rod == 0:
            b = BIS[i % 5]
            x = b[0] + r.uniform(-90, 90)
        if t < c:
            continue
        yy = W.upadek(t, c, -140, cel, dl=0.75, odb=0.06, dl_odb=0.22)
        p = P_F + 0.006 if rod == 0 else W.P_LALKI - 0.006 + 0.012 * r.random()
        W.gwiazda(st, t, f"gwiazdka {i + 2}", x, yy, r.uniform(28, 40), p=p, rot=r.uniform(-30, 30) + 300 * (1 - A.okno(t, c, c + 0.75)), sx=1.0)
    W.zawieszka_czas(st, t, "1926", t0=0.1, trwanie=2.4, x=330, y=110)
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.04, extra=(1.05, 0.99, 0.97))


@KL.klocek
def dachy(i=0, seed=2431):
    w, h = 300, 210
    k = ((206, 150, 140), (190, 140, 144), (214, 164, 140))[i]
    return KL.sklej(w, h, [(KL.R(16, 90 + 12 * i, w - 16, h), k, dict(edge=2, kind="gladki")), (KL.P([(4, 94 + 12 * i), (w / 2 + 24 * (i - 1), 22 + 8 * i), (w - 4, 94 + 12 * i)]), KL.sh(k, 0.82), dict(edge=2)), (KL.R(70, 34, 92, 96), KL.sh(k, 0.75), dict(edge=1))], seed + i)
