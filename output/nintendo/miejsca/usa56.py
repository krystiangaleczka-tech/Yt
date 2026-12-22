"""Miejsce: USA, 1956 — największa fabryka kart świata (PLAN_MIEJSC: usa56, plener, jedno ujęcie).

Znak rozpoznawczy: szyld WORLD'S BIGGEST na budyneczku, któremu drzwi sięgają prezesowi do kolan. Paleta: czerwona cegła,
ostre słońce, błękit bez chmur. Skala jest żartem: Yamauchi i fabryka stoją na tej samej trawie, w tej samej odległości.
Ujęcia: d_mala (PO: z bliska szyld wygląda jak szyld, odjazd pokazuje całą fabrykę).
"""
import math

import wspolne as W
from wspolne import A, K, KL, P, sl

MIEJSCE = "usa56"
PLENER = True
CEGLA, TRAWA = (186, 74, 54), (126, 168, 76)
FX, FW, FH = 900, 430, 196  # fabryka: środek, szerokość, wysokość z dachem
Y_GR = W.STOPY - 8  # próg fabryki na trawie


@KL.klocek
def fabryka(seed=6301):
    """Fabryka kart (arkusz 860 × 392, w kadrze dwa razy mniejsza): czerwona cegła, dwa rzędy okienek, brama, dach z attyką."""
    w, h = 860, 392
    okna = [(56 + 116 * i, 104, 104 + 116 * i, 168) for i in range(7)] + [(56 + 116 * i, 226, 104 + 116 * i, 290) for i in range(7) if i != 3]
    im = KL.fasada(w, h, CEGLA, wzor="cegla", okna=okna, drzwi=[(384, 226, 476, h)], dach="plaski", dach_kol=(120, 60, 52), opaska=KL.sh(CEGLA, 0.82), cokol=(h - 26, (150, 140, 130)), gzyms=(196, (226, 206, 176)), seed=seed)

    def rys(d):
        for i, y in enumerate(range(34, h - 28, 13)):
            for x in range(0 if i % 2 else 15, w, 30):
                if im.getpixel((min(w - 1, x), y))[3] > 200:
                    d.line([(x, y), (x, y + 12)], fill=(120, 42, 34, 90), width=2)
    return KL.warstwa(im, rys)


@KL.klocek
def szyby_fabryki(seed=6303):
    """Szyby i wnętrze za otworami fabryki: błękit odbitego nieba, w bramie ciepłe światło."""
    im = KL.sklej(860, 392, [(KL.R(10, 40, 850, 386), (150, 196, 222), dict(kind="gladki", cien=0)), (KL.R(360, 210, 500, 386), (250, 214, 140), dict(kind="gladki", cien=0))], seed)

    def rys(d):
        for i in range(7):
            x = 56 + 116 * i
            for y in (104, 226):
                d.line([(x + 24, y), (x + 24, y + 64)], fill=(238, 226, 200, 255), width=5)
                d.line([(x, y + 30), (x + 48, y + 30)], fill=(238, 226, 200, 255), width=5)
    return KL.warstwa(im, rys)


@KL.klocek
def skrzydlo(seed=6305):
    b = (54, 92, 74)
    return KL.sklej(44, 166, [(KL.R(0, 0, 44, 166), b, dict(edge=2, shade=0.1)), (KL.R(8, 10, 36, 66), KL.sh(b, 1.3), dict(edge=1)), (KL.R(8, 82, 36, 154), KL.sh(b, 0.8), dict(edge=1)), (KL.E(36, 84, 4, 4), (226, 190, 90))], seed)


@KL.klocek
def szyld(seed=6307):
    """Szyld na dachu (arkusz 760 × 200): WORLD'S BIGGEST na białej tablicy z żarówkami, na kratownicy."""
    w, h = 760, 210
    parts = [(KL.L([(x, 130), (x, h)], 10), (92, 92, 98), dict(edge=1)) for x in (90, 260, 500, 670)] + [(KL.L([(x, 140), (x + 160, h)], 6), (110, 110, 116)) for x in (90, 500)]
    parts += [(KL.R(4, 4, w - 4, 150), (206, 52, 44), dict(edge=3)), (KL.R(18, 18, w - 18, 136), (252, 244, 220), dict(edge=2, kind="gladki"))]
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        KL.napis(d, (w / 2, 78), "WORLD'S BIGGEST", 74, (36, 52, 96), waga=900)
        for i in range(24):
            for y in (11, 143):
                d.ellipse([22 + 31 * i, y - 4, 30 + 31 * i, y + 4], fill=(255, 232, 140, 255))
    return KL.warstwa(im, rys)


@KL.klocek
def walizka(seed=6309):
    k = (150, 92, 52)
    return KL.sklej(120, 96, [(KL.L([(42, 18), (42, 4), (78, 4), (78, 18)], 7), KL.sh(k, 0.6), dict(edge=1)), (KL.R(2, 16, 118, 94), k, dict(edge=2, shade=0.15)), (KL.R(20, 16, 30, 94), KL.sh(k, 0.62), dict(edge=1)), (KL.R(90, 16, 100, 94), KL.sh(k, 0.62), dict(edge=1)),
                               (KL.R(44, 40, 78, 66), (240, 226, 190), dict(edge=1)), (KL.E(61, 53, 8, 8), (206, 60, 50))], seed)


@KL.klocek
def lornetka(seed=6311):
    """Lornetka z boku (arkusz 90 × 56), okular z lewej."""
    c = (46, 48, 56)
    return KL.sklej(90, 56, [(KL.R(4, 14, 24, 40), c, dict(edge=1)), (KL.P([(20, 10), (66, 4), (66, 50), (20, 44)]), KL.sh(c, 1.3), dict(edge=2, shade=0.2)), (KL.R(64, 1, 86, 53), c, dict(edge=1)), (KL.R(82, 5, 88, 49), (150, 200, 226), dict(edge=1)), (KL.R(34, 6, 40, 48), (214, 172, 84))], seed)


@KL.klocek
def ciezarowka(seed=6313):
    """Dostawcza ciężarówka fabryki (arkusz 170 × 90)."""
    k = (246, 236, 208)
    return KL.sklej(170, 90, [(KL.R(2, 6, 112, 68), k, dict(edge=2, shade=0.1)), (KL.P([(112, 24), (146, 24), (164, 44), (166, 68), (112, 68)]), (58, 104, 150), dict(edge=2)), (KL.P([(122, 30), (142, 30), (154, 44), (122, 44)]), (190, 222, 236), dict(edge=1)),
                               (KL.R(24, 18, 46, 52), (206, 52, 44), dict(edge=1)), (KL.R(56, 18, 78, 52), (40, 44, 60), dict(edge=1)), (KL.E(34, 72, 15, 15), (40, 38, 42), dict(edge=1)), (KL.E(140, 72, 15, 15), (40, 38, 42), dict(edge=1)), (KL.E(34, 72, 6, 6), (200, 200, 204)), (KL.E(140, 72, 6, 6), (200, 200, 204))], seed)


@KL.klocek
def trawnik(w=2600, h=330, seed=6315):
    im = KL.sklej(w, h, [(KL.R(0, 6, w, h), TRAWA, dict(kind="gladki", contrast=0.9, shade=0.1))], seed)

    def rys(d):
        import random
        r = random.Random(seed)
        for _ in range(900):
            x, y = r.uniform(0, w), r.uniform(12, h)
            d.line([(x, y), (x + r.uniform(-3, 3), y - r.uniform(5, 12))], fill=KL.sh(TRAWA, r.choice((0.74, 0.84, 1.2))) + (200,), width=2)
    return KL.warstwa(im, rys)


@KL.klocek
def flaga(faza=0, seed=6317):
    """Proporzec (arkusz 150 × 80) z falą: czerwono-białe pasy i granatowe pole bez znaków."""
    pts = lambda y: [(4 + 14 * i, y + 5 * math.sin(i * 0.9 + faza * math.pi / 3) * i / 10) for i in range(11)]  # noqa: E731
    parts = []
    for i in range(6):
        a, b = pts(6 + 11 * i), pts(6 + 11 * (i + 1))
        parts.append((KL.P(a + b[::-1]), (206, 56, 48) if i % 2 == 0 else (250, 244, 230), dict(cien=0.1)))
    a, b = pts(6)[:5], pts(39)[:5]
    parts.append((KL.P(a + b[::-1]), (44, 60, 110), dict(edge=1)))
    return KL.sklej(150, 84, parts, seed)


def scena(st, w, t):
    W.niebo(st, "dzien", seed=6321, chmury=False, tint=(0.78, 0.98, 1.16))
    ps = W.P_WIDOK - 0.09
    st.put(W.J.glow(), 380, 236, ps, w=420, anchor=(0.5, 0.5), mode="add", alpha=0.75, shadow=None, tint=(1.0, 0.95, 0.7))
    st.put(KL.spr("słońce", W.arkusz(110, 110, [(KL.E(55, 55, 50, 50), (255, 240, 170), dict(edge=2, kind="gladki", cien=0))], 6323)), 380, 236, ps + 0.002, w=96, anchor=(0.5, 0.5), shadow=None)
    for i, (x, h_) in enumerate(((-260, 150), (-60, 190), (150, 160), (420, 210), (610, 150), (1230, 200), (1440, 170), (1640, 210))):  # drzewa na horyzoncie
        st.put(KL.spr(f"drzewo {i % 3}", KL.drzewo(300, "lisciaste", (96 + 10 * (i % 3), 142, 74), seed=6325 + i % 3)), x, W.POD_Y + 14, 0.52, h=h_, anchor=(0.5, 1.0), shadow=None, tint=(0.94, 1.0, 1.02))
    st.put(KL.spr("trawnik", trawnik(), rim=0, crop=False, pad=0), 640, W.POD_Y, 0.66, w=2600, anchor=(0.5, 0.0), shadow=None)
    pf = W.P_LALKI - 0.03
    # maszt z proporcem przy fabryce: w skali fabryki
    st.put(KL.spr("maszt", W.arkusz(12, 330, [(KL.R(3, 6, 9, 330), (214, 214, 220), dict(edge=1)), (KL.E(6, 6, 6, 6), (226, 190, 90), dict(edge=1))], 6327)), 1168, Y_GR, pf, h=250, anchor=(0.5, 1.0))
    st.put(KL.spr("proporzec", flaga(int(t * 9) % 6)), 1172, Y_GR - 244, pf + 0.001, w=78, anchor=(0.0, 0.0), shadow=None)
    dach = Y_GR - FH
    st.put(KL.spr("szyby fabryki", szyby_fabryki(), rim=0, crop=False, pad=0), FX, Y_GR, pf - 0.002, w=FW, anchor=(0.5, 1.0), shadow=None)
    for s in (-1, 1):
        st.put(KL.spr("skrzydło bramy", skrzydlo()), FX + s * 23, Y_GR, pf + 0.002, h=84, anchor=(1.0 if s < 0 else 0.0, 1.0), sx=s * -0.5)
    W.deko(st, "fabryka", fabryka(), FX, Y_GR, w=FW, p=pf, anchor=(0.5, 1.0), rim=1, napisy=False, cien=(4, 4, 6, 0.4))
    W.deko(st, "szyld WORLD'S BIGGEST", szyld(), FX, dach + 18, w=350, p=pf + 0.003, anchor=(0.5, 1.0), oprocz=("lornetka",))
    # komin i para
    st.put(KL.spr("komin", W.arkusz(40, 110, [(KL.R(6, 8, 34, 110), KL.sh(CEGLA, 0.9), dict(edge=1, shade=0.2)), (KL.R(2, 2, 38, 14), (236, 220, 190), dict(edge=1))], 6329)), FX + 172, dach + 16, pf - 0.003, h=96, anchor=(0.5, 1.0))
    W.para(st, t, FX + 172, dach - 76, pf - 0.004, n=6, wys=110, szer=16, okres=1.7, h=26, alpha=0.9, seed=6331)
    # alejka do bramy i ciężarówka wielkości buta
    st.put(KL.spr("alejka", W.arkusz(300, 40, [(KL.P([(110, 0), (190, 0), (290, 40), (10, 40)]), (222, 204, 164), dict(edge=1, kind="gladki"))], 6333)), FX, Y_GR - 2, pf + 0.001, w=190, anchor=(0.5, 0.0), shadow=None)
    W.rampa(st)


def s_d_mala(st, w, t, T):
    """PO, odjazd: ostre słońce, zawieszka USA, 1956. Yamauchi z walizką i lornetką maszeruje w prawo ku szyldowi WORLD'S BIGGEST; na „Hiroshi
    Yamauchi” podpis HIROSHI YAMAUCHI · PRESIDENT; na „biggest” przykłada lornetkę do oczu i kamera zaczyna odjazd; na „small” widać całą
    fabrykę: drzwi sięgają mu do kolan, więc opuszcza lornetkę."""
    t_h, t_b, t_s = sl("d_mala", "Hiroshi"), sl("d_mala", "biggest"), sl("d_mala", "small")
    odj = A.gladko(A.okno(t, t_b + 0.1, t_s + 0.05))
    A.kadr(st, t, T, "PO", na=A.tor(t, (0.0, (500, 392)), (t_b, (700, 392)), (t_b + 0.1, (700, 392)), (t_s + 0.05, (790, 440))), ruch_="stoi", seed=660, wejscie=(-80, 0, 0.8))
    W.zbliz(st, 1.72 - 0.52 * odj)
    scena(st, w, t)
    X_K = 604
    ch = A.chod(t, (-0.6, 236), (t_b - 0.2, X_K))
    pod = A.okno(t, t_b - 0.12, t_b + 0.2) * (1 - A.okno(t, t_s - 0.05, t_s + 0.3))
    oko = lambda s: (s["punkt"](196, 104)[0] + 16, s["punkt"](196, 104)[1] + 8)  # noqa: E731
    pas = lambda s: s["punkt"](206, 330)  # noqa: E731
    szk = K.lalka(st, t, "yamauchi", "yamauchi_mlody", h=322, flip=1.0, wejscie=False, przod=W.dosieg(lambda s: W.mix(pas(s), oko(s), A.gladko(pod))), tyl=-10 + 5 * math.sin(t * 7.4) * (t < t_b - 0.2), twarz_zakryta=pod > 0.2,
                  x=ch["x"], hop=ch["hop"], lean=-ch["lean"] + A.tor(t, (t_b, 0), (t_b + 0.4, 3), (t_s - 0.1, 4), (t_s + 0.3, -2)), mina=[(0.0, "radosc"), (t_b, "neutral"), (t_s + 0.1, "zdziwienie"), (t_s + 0.5, "zlosc")],
                  kiwa=A.tor(t, (t_b, 0), (t_s - 0.7, 6), (t_s - 0.1, 13), (t_s + 0.4, 17)))
    hx, hy = szk["przod"]["dlon"]
    W.rzecz(st, t, "lornetka", lornetka(), hx, hy, 34, szk["p"] + 0.004, anchor=(0.45, 0.62), rot=A.tor(t, (t_b - 0.12, 40), (t_b + 0.2, 0), (t_s - 0.6, 10), (t_s, 16), (t_s + 0.3, 50)), z=0.06)
    bx, by = szk["tyl"]["dlon"]
    W.rzecz(st, t, "walizka", walizka(), bx, by - 2, 74, szk["p"] - 0.002, anchor=(0.5, 0.06), rot=5 * math.sin(t * 7.4) * (t < t_b - 0.2) + 1.5 * math.sin(t * 3), z=-0.05)
    # ciężarówka wyjeżdża z bramy i mija jego buty
    q = A.okno(t, t_b + 0.5, T + 0.6)
    if t > t_b + 0.5:
        W.rzecz(st, t, "ciężarówka", ciezarowka(), FX - 30 + 380 * q, W.STOPY - 2 - abs(math.sin(t * 19)), 40, W.P_LALKI + 0.004)
    W.zawieszka_czas(st, t, "USA, 1956", t0=-0.35, trwanie=1.7, x=300, y=92)
    W.podpis(st, t, "HIROSHI YAMAUCHI · PRESIDENT", 760, 96, t0=t_h - 0.1, trwanie=1.75)
    W.swiatlo(st, w, t, dim=1.06, extra=(1.05, 1.03, 0.96))
