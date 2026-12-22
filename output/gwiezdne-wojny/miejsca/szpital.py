"""Sala szpitalna nocą (`szpital`): łóżko, okno z firanką, szafka, zegar i dużo pustej ściany. Scena poważna: bez gagu (`szpital`)."""
from wspolne import *  # noqa: F401,F403
from wspolne import A, CX, GL, GL2, KL, P_BLAT, P_LALKI, P_PRZOD, P_SC, POD_Y, RECE, STOPY, TLO, Image, ImageDraw, math, np

GRANAT_N, POSCIEL, SELEDYN, KSIEZYC = (24, 35, 59), (233, 237, 240), (157, 185, 173), (201, 214, 230)
OX = (300, 170, 500, 430)  # okno


@KL.klocek
def _sciana_s(w=2300, h=1000, seed=1501):
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (92, 116, 128), TLO), (KL.R(0, 700, w, h), KL.sh((92, 116, 128), 0.80), dict(kind="gladki", contrast=0.6)), (KL.R(0, 694, w, 706), KL.sh(SELEDYN, 0.9), GL)], seed)
    x0, y0, x1, y1 = OX
    KL._przyklej(im, KL.sklej(w, h, [(KL.R(x0 + 510 - 16, y0 + 300 - 16, x1 + 510 + 16, y1 + 300 + 14), (206, 214, 216), GL2), (KL.R(x0 + 510 - 26, y1 + 312, x1 + 510 + 26, y1 + 328), (222, 228, 228), GL2)], seed + 1), 0, 0)
    return KL.wytnij(im, [(x0 + 510, y0 + 300, x1 + 510, y1 + 300)])


@KL.klocek
def _noc(w=300, h=340, seed=1503):
    """Noc za oknem: księżyc i daleki dach z jednym światłem."""
    return KL.sklej(w, h, [(KL.R(0, 0, w, h), (34, 50, 84), TLO), (KL.E(w * 0.60, h * 0.30, 34, 34), (236, 240, 236), GL), (KL.E(w * 0.60 - 10, h * 0.28, 7, 6), (214, 220, 220), GL), (KL.P([(0, h * 0.78), (w * 0.4, h * 0.70), (w, h * 0.80), (w, h), (0, h)]), (22, 30, 50), GL), (KL.R(w * 0.24, h * 0.82, w * 0.29, h * 0.87), (246, 214, 132), GL)], seed)


@KL.klocek
def _firana(w=130, h=330, seed=1505):
    im = KL.sklej(w, h, [(KL.P([(4, 2), (w - 4, 2), (w - 14, h - 4), (w * 0.72, h - 12), (w * 0.5, h - 2), (w * 0.28, h - 12), (10, h - 3)]), (222, 230, 236), dict(kind="gladki", edge=1, contrast=0.6))], seed)
    return KL.warstwa(im, lambda d: [d.line([(x, 6), (x + (x - w / 2) * 0.05, h - 10)], fill=(170, 184, 200, 170), width=5) for x in range(18, w - 8, 22)])


@KL.klocek
def _lozko_sz(w=560, h=290, seed=1507):
    """Szpitalne łóżko z boku: metalowa rama, materac, koc seledynowy, poduszka z prawej, karta choroby pod ramą."""
    m = (196, 206, 212)
    par = [(KL.R(20, 92, 32, h - 14), m, GL), (KL.R(w - 34, 20, w - 20, h - 14), m, GL), (KL.E(26, h - 10, 11, 9), (70, 74, 82), GL), (KL.E(w - 27, h - 10, 11, 9), (70, 74, 82), GL), (KL.L([(26, 96), (26, 60), (60, 60)], 9), m, GL), (KL.R(w - 60, 20, w - 14, 32), m, GL), (KL.R(w - 60, 60, w - 20, 70), m, GL),
           (KL.R(18, 150, w - 18, 172), KL.sh(m, 0.8), GL2), (KL.P([(24, 104), (w - 34, 104), (w - 34, 154), (24, 154)]), POSCIEL, dict(edge=2, shade=0.12)), (KL.P([(20, 100), (w * 0.62, 98), (w * 0.60, 186), (w * 0.4, 178), (w * 0.2, 190), (18, 180)]), SELEDYN, dict(edge=2, shade=0.15)), (KL.P([(w * 0.62, 98), (w * 0.68, 98), (w * 0.66, 184), (w * 0.60, 186)]), POSCIEL, GL),
           (KL.M(KL.E(w - 112, 88, 66, 26)), (246, 248, 248), GL2)]
    return KL.sklej(w, h, par, seed)


@KL.klocek
def _szafka_sz(w=150, h=210, seed=1509):
    k = (206, 214, 212)
    return KL.sklej(w, h, [(KL.R(8, 10, w - 8, h - 14), k, dict(edge=2)), (KL.R(0, 2, w, 18), KL.sh(k, 1.1), GL2), (KL.R(18, 30, w - 18, 74), KL.sh(k, 1.08), GL2), (KL.E(w / 2, 52, 7, 5), (120, 128, 134), GL), (KL.R(18, 86, w - 18, h - 26), KL.sh(k, 1.08), GL2), (KL.E(w - 34, 130, 5, 7), (120, 128, 134), GL), (KL.R(14, h - 14, 26, h - 2), (120, 128, 134), GL), (KL.R(w - 26, h - 14, w - 14, h - 2), (120, 128, 134), GL)], seed)


@KL.klocek
def _szklanka(w=40, h=58, seed=1511):
    im = KL.sklej(w, h, [(KL.P([(4, 3), (w - 4, 3), (w - 8, h - 3), (8, h - 3)]), (190, 210, 222), dict(kind="gladki", edge=1, shade=0.3)), (KL.P([(6, h * 0.42), (w - 6, h * 0.42), (w - 9, h - 5), (9, h - 5)]), (150, 182, 206), GL)], seed)
    return im


def cz_szpital():
    return dict(piers=sl("szpital", "chest") + 0.02, banknot=koniec_kw("szpital") + 0.12)


def s_szpital(st, w, t, T):
    """Lucas siedzi na brzegu łóżka, kładzie dłoń na piersi; w ciszy wyjmuje z kieszeni jedyny banknot i kładzie go na szafce."""
    cz = cz_szpital()
    pi, ba = cz["piers"], cz["banknot"]
    kadr(st, t, T, "PO", na=(612, 424), ruch_="stoi", pf=P_LALKI, seed=30, drift=0.25, mnoznik=1.42, wejscie=(0, 10, 0.5))
    u = uk(st, t)
    x0, y0, x1, y1 = OX
    with u.obiekt("noc za oknem", "dekoracja", rzad="korytarz", p=0.47):
        st.put(KL.spr("noc za oknem", _noc(), rim=0, crop=False, pad=0), (x0 + x1) / 2, (y0 + y1) / 2, 0.47, w=290, anchor=(0.5, 0.5), shadow=None)
    tlo(st, _sciana_s())
    podloga(st, KL.podloga(2300, 200, "wykladzina", (96, 124, 122)), y=POD_Y)
    for x in (x0 + 100,):
        st.line([(x, y0), (x, y1)], P_SC + 0.002, width=7, color=(206, 214, 216), alpha=1.0)
    dych = math.sin(t * 1.5)
    klad(st, "firanka lewa", _firana(), x0 + 2, 142, P_SC + 0.006, h=320, rodzaj="dekoracja", anchor=(0.5, 0.0), rot=2.5 + 3.5 * dych, sx=1 + 0.10 * dych, blur=0)
    klad(st, "firanka prawa", _firana(seed=1506), x1 + 8, 142, P_SC + 0.006, h=320, rodzaj="dekoracja", anchor=(0.5, 0.0), rot=-2 + 2.6 * math.sin(t * 1.5 + 0.7), sx=1 + 0.08 * dych, blur=0)
    st.line([(x0 - 50, 144), (x1 + 50, 144)], P_SC + 0.007, width=6, color=(170, 180, 188), alpha=1.0)
    # zegar: sekundnik co sekundę przeskakuje
    ZX_, ZY_ = 742, 250
    klad(st, "zegar", KL.zegar_tarcza(110, (120, 130, 138), (226, 232, 230)), ZX_, ZY_, P_SC + 0.004, w=92, rodzaj="dekoracja", anchor=(0.5, 0.5), blur=0)
    sek = math.floor(t + 0.2) + A.ruch(min(1.0, ((t + 0.2) % 1.0) / 0.12), 0.0, 0.25)
    for a, dl, gr, kol in ((-60, 20, 5, (40, 44, 56)), (72, 31, 4, (40, 44, 56)), (sek * 6 - 90 + 200, 34, 2, (170, 60, 56))):
        q = math.radians(a)
        st.line([(ZX_, ZY_), (ZX_ + dl * math.cos(q), ZY_ + dl * math.sin(q))], P_SC + 0.005, width=gr, color=kol, alpha=1.0)
    # łóżko i szafka
    LX_, SIE = 700, 604
    klad(st, "łóżko", _lozko_sz(), LX_ + 40, 700, P_LALKI - 0.004, w=560, sy=0.72, rodzaj="mebel", rzad="lalki")
    SZX, SZY = 392, 700 - 152
    klad(st, "szafka", _szafka_sz(), SZX, 700, P_LALKI - 0.003, w=110, rodzaj="mebel", rzad="lalki")
    klad(st, "szklanka wody", _szklanka(), SZX + 34, SZY + 6, P_LALKI - 0.0028, h=44, cien=(3, 4, 4, 0.4))
    # Lucas
    wst = A.gladko(A.okno(t, pi - 0.12, pi + 0.35))
    wyj = A.gladko(A.okno(t, ba - 0.35, ba))
    kl = A.gladko(A.okno(t, ba, ba + 0.5))
    wr = A.gladko(A.okno(t, ba + 0.62, ba + 1.0))
    sia = A.ruch(A.okno(t, -0.05, 0.75), 0.0, 0.05)  # osiada na brzegu łóżka
    X = 566

    def tyl(s):  # ręka od strony szafki: z kolana do kieszeni i na blat
        a, k, b = s["punkt"](236, 330), s["punkt"](196, 330), (SZX + 6, SZY - 8)
        x, y = a[0] + (k[0] - a[0]) * wyj, a[1] + (k[1] - a[1]) * wyj
        x, y = x + (b[0] - x) * kl, y + (b[1] - y) * kl - 26 * math.sin(math.pi * kl)
        return x + (a[0] - x) * wr, y + (a[1] - y) * wr

    def przod(s):
        a, b = s["punkt"](214, 336), s["punkt"](190, 226)
        k = wst
        return a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k + 2.0 * math.sin(t * 2.4) * k
    L = u.lalka("Lucas", "lucas_szpital", X, 372, y=y_siedzi("lucas_szpital", 372, SIE) - 26 * (1 - sia), flip=-1.0, siedzi=True, nogi=STOPY - 8, lean=9 * (1 - wst) + 9 * (1 - sia) + 5 * kl * (1 - wr) + 0.8 * dych, tyl=blisko(przod, "tyl"), przod=blisko(tyl), rece=RECE,
                mina=[(0, "zmeczenie"), (pi, "strach"), (ba - 0.3, "zmeczenie")], wejscie=False, kiwa=10 * (1 - wst) + 6 * kl * (1 - 0.4 * wr) + 1.5 * dych)
    hx, hy = L["przod"]["dlon"]
    if t > ba - 0.12:
        lezy = t > ba + 0.5
        bx, by = (SZX - 6, SZY + 5) if lezy else (hx - 6, hy + 6)
        klad(st, "banknot", banknot(), bx, by, L["p"] + (RECE + 0.0006 if not lezy else 0.0008), w=84, anchor=(0.5, 0.6), rot=-3, sy=0.34 + 0.66 * (1 - kl) if not lezy else 0.34, z=0.04, cien=(3, 4, 4, 0.4))
    swieci(st, 560, 560, 760, P_LALKI + 0.004, alpha=0.14, barwa=(0.72, 0.84, 1.0), sy=0.7)
    rampa(st)
    swiatlo(st, w, t, barwa=(0.90, 0.95, 1.06), dim=1.14, reflektor=(560, 450, P_LALKI, 460, 0.26))
