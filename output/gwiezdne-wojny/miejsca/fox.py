"""Gabinet wytwórni (`fox`): musztardowe zasłony od podłogi do sufitu, portrety bez twarzy, stół dłuższy niż scena.

Warianty w jednym pliku: A — stół w poprzek, słońce przez zasłony, 1973 (`ladd_tak`, `prawa_zabawki`), B — zmierzch i ciemność
(`fox_efekty`), C — zarząd na końcu stołu, błękit lodu, 1975 (`fox_stop`, `d_budzet`), D — prezes z bliska, 1977 (`fox_nie`),
E — narożnik stołu, różowy wieczór i konfetti (`fox_drugi`).
"""
from wspolne import *  # noqa: F401,F403
from wspolne import A, CX, GL, GL2, KL, P_BLAT, P_LALKI, P_SC, POD_Y, RECE, STOPY, TLO, Image, ImageChops, ImageDraw, math, np
from brama import _reczna_pieczec, _skrypt

MUSZT, ORZECH, KREM, LOD = (201, 152, 43), (90, 58, 34), (239, 224, 189), (169, 212, 230)
BLAT_Y0, BLAT_Y1 = 516, 584  # daleka i bliska krawędź blatu


@KL.klocek
def _sciana_f(w=2300, h=1000, seed=1001, ton=1.0):
    """Ściana w kremie z listwami, okna zasłonięte musztardowymi zasłonami (osobne wycinki), portrety bez twarzy."""
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), KL.sh((214, 194, 152), ton), TLO), (KL.R(0, 700, w, h), KL.sh(ORZECH, 1.15 * ton), dict(TLO, edge=1)), (KL.R(-4, 688, w + 4, 708), KL.sh(ORZECH, 1.5 * ton), GL2), (KL.R(-4, 868, w + 4, 902), KL.sh(ORZECH, 0.8 * ton), GL2)]
                  + [(KL.R(x, 726, x + 190, 850), KL.sh(ORZECH, 1.32 * ton), GL2) for x in range(-40, w, 222)], seed)
    for i, x in enumerate((640, 1040, 1440)):
        r = _portret(seed=1005 + i, wariant=i)
        im.alpha_composite(r, (x + 510 - 510, 440))
    return im


@KL.klocek
def _portret(w=150, h=190, seed=1005, wariant=0):
    """Portret prezesa bez twarzy w złotej ramie."""
    g, tl = (60, 62, 74), ((104, 84, 66), (76, 92, 84), (110, 72, 70))[wariant % 3]
    return KL.sklej(w, h, [(KL.R(3, 3, w - 3, h - 3), (188, 142, 66), dict(edge=2)), (KL.R(17, 17, w - 17, h - 17), tl, GL), (KL.P([(26, h - 18), (36, h * 0.66), (w / 2, h * 0.58), (w - 36, h * 0.66), (w - 26, h - 18)]), KL.sh(g, 0.9 + 0.1 * wariant), GL), (KL.P([(w / 2 - 9, h * 0.6), (w / 2 + 9, h * 0.6), (w / 2, h * 0.82)]), (240, 234, 220), GL),
                           (KL.E(w / 2, h * 0.40, 25, 31), (222, 186, 150), GL), (KL.P([(w / 2 - 27, h * 0.36), (w / 2 - 20, h * 0.22), (w / 2 + 18, h * 0.21), (w / 2 + 27, h * 0.36), (w / 2 + 8, h * 0.29), (w / 2 - 12, h * 0.29)]), ((70, 52, 42), (150, 146, 140), (40, 36, 36))[wariant % 3], GL)], seed)


@KL.klocek
def zaslona_m(w=300, h=860, seed=1011, kol=MUSZT):
    """Zasłona w fałdach od sufitu do podłogi."""
    return kurtyna(w, h, kol, 34, False, seed)


@KL.klocek
def _stol_f(w=2100, seed=1015, kol=ORZECH):
    """Długi stół konferencyjny: blat w skrócie (widać go z góry), listwa i cokół z płycinami."""
    h = 208
    im = KL.sklej(w, h, [(KL.R(0, 62, w, h), KL.sh(kol, 0.72), dict(TLO, edge=1, shade=0.2)), (KL.R(0, 2, w, 70), KL.sh(kol, 1.35), dict(kind="gladki", contrast=1.1, edge=2)), (KL.R(0, 66, w, 86), KL.sh(kol, 1.05), GL2)] + [(KL.R(x, 104, x + 250, 190), KL.sh(kol, 0.9), GL2) for x in range(20, w, 280)], seed)

    def rys(d):
        r = np.random.default_rng(seed)
        for _ in range(46):
            x, y = r.uniform(0, w), r.uniform(8, 60)
            d.line([(x, y), (x + r.uniform(80, 260), y + r.uniform(-2, 2))], fill=KL.sh(kol, 1.1) + (130,), width=2)
    return KL.warstwa(im, rys)


@KL.klocek
def _fotel_f(w=230, h=330, seed=1019):
    """Wysokie skórzane oparcie fotela (przodem)."""
    k = (112, 50, 40)
    im = KL.sklej(w, h, [(KL.P([(26, h), (12, 60), (40, 14), (w / 2, 4), (w - 40, 14), (w - 12, 60), (w - 26, h)]), k, dict(edge=3, shade=0.15)), (KL.P([(44, h), (34, 74), (56, 36), (w / 2, 26), (w - 56, 36), (w - 34, 74), (w - 44, h)]), KL.sh(k, 1.2), GL2)], seed)
    return KL.warstwa(im, lambda d: [d.ellipse([w / 2 + a * 44 - 6, 80 + b * 62, w / 2 + a * 44 + 6, 92 + b * 62], fill=(70, 28, 24, 255)) for a in (-1, 0, 1) for b in range(4)])


@KL.klocek
def kosz(w=150, h=130, seed=1023, przod=False):
    """Wiklinowy kosz na papier: tył z otworem albo sama przednia ścianka (rzeczy wpadają między nie)."""
    k = (176, 128, 76)
    if not przod:
        return KL.sklej(w, h, [(KL.P([(10, 18), (w - 10, 18), (w - 26, h - 4), (26, h - 4)]), KL.sh(k, 0.6), GL), (KL.E(w / 2, 18, w / 2 - 4, 15), KL.sh(k, 0.42), GL)], seed)
    im = KL.sklej(w, h, [(KL.P([(5, 20), (w * 0.25, 29), (w / 2, 32), (w * 0.75, 29), (w - 5, 20), (w - 24, h - 6), (w * 0.7, h - 1), (w * 0.3, h - 1), (24, h - 6)]), k, dict(kind="gladki", edge=2, contrast=1.1))], seed)

    def rys(d):
        for j in range(6):
            for i in range(9):
                x, y = 20 + i * 14 + (j % 2) * 7, 40 + j * 14
                if 12 + (y - 20) * 0.17 < x < w - 24 - (y - 20) * 0.17:
                    d.arc([x, y - 5, x + 14, y + 7], 180, 360, fill=KL.sh(k, 0.66) + (255,), width=3)
    return KL.warstwa(im, rys)


@KL.klocek
def _strona(w=122, h=70, seed=1027):
    """Strona maszynopisu leżąca na blacie (w skrócie)."""
    im = KL.sklej(w, h, [(KL.P([(8, 3), (w - 6, 3), (w - 2, h - 4), (2, h - 3)]), (246, 240, 224), dict(kind="gladki", edge=1, contrast=0.5))], seed)
    return KL.warstwa(im, lambda d: [d.line([(14, y), (w - 14 - 13 * (y % 3), y)], fill=(80, 74, 80, 170), width=3) for y in range(14, h - 8, 9)])


@KL.klocek
def _okladka_lez(ile=2, tak=False, w=200, h=132, seed=1029):
    """Zamknięty maszynopis na blacie: dwa odciski REJECTED z alei, na wierzchu ewentualnie YES."""
    im = KL.sklej(w, h, [(KL.P([(14 - i, 10 + 3 * i), (w - 14 + i, 10 + 3 * i), (w - 3, h - 22 + 3 * i), (3, h - 22 + 3 * i)]), KL.sh((244, 238, 222), 0.8 + 0.05 * i), dict(kind="gladki", edge=1, contrast=0.5)) for i in (4, 3, 2, 1, 0)], seed)
    if not tak:
        for i, (x, y, r_) in enumerate(((0.36, 0.30, -9), (0.60, 0.58, 7))[:ile]):
            o = odcisk(w=112, seed=7 + i, tlo=True)
            o = o.resize((o.size[0], int(o.size[1] * 0.75))).rotate(-r_, resample=Image.BICUBIC, expand=True)
            im.alpha_composite(o, (int(w * x - o.size[0] / 2), int(h * y - o.size[1] / 2)))
    else:
        for i, (x, y, r_) in enumerate(((0.36, 0.30, -9), (0.60, 0.58, 7))[:ile]):
            o = odcisk(w=112, seed=7 + i, tlo=True)
            o = o.resize((o.size[0], int(o.size[1] * 0.75))).rotate(-r_, resample=Image.BICUBIC, expand=True)
            im.alpha_composite(o, (int(w * x - o.size[0] / 2), int(h * y - o.size[1] / 2)))
        o = odcisk("YES", w=128, kol=(38, 122, 74), seed=11, tlo=True).rotate(-4, resample=Image.BICUBIC, expand=True)
        im.alpha_composite(o, (int(w * 0.5 - o.size[0] / 2), int(h * 0.45 - o.size[1] / 2)))
    return im


def scena_a(st, t, stol_x=None, zaslony=(-40, 330, 900, 1270)):
    """Ściana, zasłony ze słońcem, parkiet; stol_x — lewy koniec stołu (None: stół dłuższy niż scena)."""
    tlo(st, _sciana_f())
    podloga(st, KL.podloga(2300, 200, "parkiet", (150, 104, 62)), y=POD_Y)
    for i, x in enumerate(zaslony):
        klad(st, f"zasłona {i}", zaslona_m(), x, 606, P_SC + 0.02 + 0.001 * i, w=250, rodzaj="dekoracja", rot=0.25 * math.sin(t * 0.9 + i), blur=None, sx=1 if i % 2 else -1, cien=(8, 6, 12, 0.35))
        klad(st, f"słońce {i}", KL.snop(300, 620), x + 30, 60, P_SC + 0.03, w=330, rodzaj="dekoracja", anchor=(0.5, 0.0), rot=8, cien=None, mode="add", alpha=0.26)
    u = uk(st, t)
    x0 = -420 if stol_x is None else stol_x
    with u.obiekt("stół", "mebel", rzad="lalki", p=P_BLAT):
        im = _stol_f()
        if stol_x is not None:
            im = _stol_koniec()
        st.put(KL.spr(f"stół {id(im)}", im, crop=False, pad=0), x0, BLAT_Y0 - 2, P_BLAT, w=im.size[0], anchor=(0.0, 0.0), shadow=(6, 12, 14, 0.45), blur=0)


@KL.klocek
def _stol_koniec(w=1500):
    """Ten sam stół z widocznym lewym końcem."""
    im = _stol_f().crop((300, 0, 300 + w, 208)).copy()
    d = ImageDraw.Draw(im)
    d.polygon([(0, 0), (30, 0), (0, 68)], fill=(0, 0, 0, 0))
    d.polygon([(0, 88), (34, 88), (44, 208), (0, 208)], fill=(0, 0, 0, 0))
    d.line([(29, 2), (1, 66)], fill=(236, 214, 176, 255), width=3)
    return im


def cz_ladd_tak():
    ge, be = sl("ladd_tak", "get"), sl("ladd_tak", "believed")
    return dict(kartki=[0.02, 0.62, 1.22, 1.78], zamyka=ge + 0.02, patrzy=be - 0.05, tak=be + 0.62)


def s_ladd_tak(st, w, t, T):
    """Ladd przerzuca kartki, marszczy czoło, zamyka maszynopis, patrzy na Lucasa i stawia YES."""
    cz = cz_ladd_tak()
    zam, pat, tak = cz["zamyka"], cz["patrzy"], cz["tak"]
    kadr(st, t, T, "PO", na=(640, 430), ruch_="stoi", pf=P_LALKI, seed=14, drift=0.5, mnoznik=1.32 + 0.08 * A.gladko(A.okno(t, 0, pat)), wejscie=(-80, 0, 0.5), wstrzas=[(tak, 6)])
    najazd(st, t, pat - 0.02, (772, 446), P_LALKI, m=1.70, dl=0.3)
    u = uk(st, t)
    for i, x in enumerate((430, 852)):
        klad(st, f"fotel {i}", _fotel_f(), x, 640, P_LALKI - 0.006, w=226, rodzaj="mebel", rzad="lalki", blur=0)
    scena_a(st, t)
    H_ = 392
    SX, SY = 742, BLAT_Y1 - 6  # maszynopis na blacie (dolna krawędź)
    # maszynopis: otwarty z przerzucanymi kartkami, od „get” zamknięty
    p = P_BLAT
    zk = A.gladko(A.okno(t, zam - 0.16, zam + 0.10))
    if zk < 1:
        for str_ in (-1, 1):
            klad(st, f"strona {'lewa' if str_ < 0 else 'prawa'}", _strona(seed=1027 + str_), SX + (0 if str_ < 0 else 0), SY, p + 0.0002, w=108 * (1 if str_ > 0 else 1 - zk), rodzaj="rzecz", anchor=(1.0 if str_ < 0 else 0.0, 1.0), cien=(3, 4, 4, 0.35))
        for i, k0 in enumerate(cz["kartki"]):
            q = A.okno(t, k0, k0 + 0.34)
            if 0 < q < 1:  # kartka przelatuje z prawej na lewą
                a = math.cos(math.pi * q)
                klad(st, f"przerzucana {i}", _strona(seed=1031 + i), SX, SY - 30 * math.sin(math.pi * q), p + 0.0004, w=106 * max(0.08, abs(a)), anchor=(0.0 if a > 0 else 1.0, 1.0), sy=1.0 + 0.5 * math.sin(math.pi * q), cien=(3, 8, 6, 0.35))
    else:
        klad(st, "maszynopis", _okladka_lez(tak=t >= tak), SX + 26, SY + 4, p + 0.0002, w=170, cien=(4, 5, 5, 0.4))
        if t > tak + 0.35:
            u.napis("maszynopis", (0.24, 0.16, 0.76, 0.74), "YES")
    # Lucas z lewej w kapeluszu ze stemplem
    L = u.lalka("Lucas", "lucas71", 446, H_, y=y_siedzi("lucas71", H_, 606), flip=1.0, siedzi=True, rece=RECE, lean=3 + 2 * A.okno(t, zam, zam + 0.3), przod=(566, 556 + 2.5 * abs(math.sin(t * 7)) * (t < zam)), tyl=(520, 564), mina=[(0, "neutral"), (zam + 0.1, "strach"), (pat + 0.35, "zdziwienie"), (tak + 0.12, "radosc")], wejscie=False, kiwa=3 * math.sin(t * 2.2))
    kapelusz_na(st, t, L, stempel_=True)
    # Ladd z prawej
    def prawa(szk):
        a = (SX + 74, SY - 26)
        if t < zam - 0.2:  # ręka idzie za kartką
            z = max((A.puls(t, k0 - 0.04, 0.16, 0.06, 0.2) for k0 in cz["kartki"]), default=0)
            return a[0] - 66 * z, a[1] - 26 * z
        if t < zam + 0.5:
            z = A.puls(t, zam - 0.2, 0.18, 0.2, 0.3)
            return a[0] - 40 * z, a[1] - 20 * z
        z0 = A.gladko(A.okno(t, pat + 0.02, pat + 0.32))  # po pieczątkę i w górę
        ud = A.okno(t, tak - 0.12, tak) ** 1.6 * (1 - A.gladko(A.okno(t, tak + 0.12, tak + 0.45)))
        g = (a[0] + 12, a[1] - 70)
        b = (a[0] + (g[0] - a[0]) * z0, a[1] + (g[1] - a[1]) * z0)
        od_ = A.gladko(A.okno(t, tak + 0.2, tak + 0.6))
        b = (b[0] + 66 * od_, b[1] - 6 * od_)
        c = (SX + 30, SY - 88)
        return b[0] + (c[0] - b[0]) * ud, b[1] + (c[1] - b[1]) * ud
    R = u.lalka("Ladd", "ladd", 868, H_ + 6, y=y_siedzi("ladd", H_ + 6, 606), flip=-1.0, siedzi=True, rece=RECE, lean=3 * (t < pat), przod=prawa, tyl=(SX + 122, SY - 12), mina=[(0, "neutral"), (zam - 0.45, "zlosc"), (pat, "neutral"), (pat + 0.3, "radosc")],
                wejscie=False, kiwa=12 * (1 - A.gladko(A.okno(t, pat - 0.12, pat + 0.12))))
    if t > pat + 0.1:
        ax, ay = R["przod"]["dlon"]
        klad(st, "pieczątka YES", _reczna_pieczec(kol=(38, 122, 74)), ax, ay + 58, P_LALKI + 0.0024, w=70, anchor=(0.5, 1.0), z=0.06, cien=(4, 8, 6, 0.4))
    kreski(st, t, tak, SX + 28, SY - 30, P_LALKI + 0.004, r=92, ile=10, trwa=0.2)
    podpis(st, t, "ALAN LADD JR.", 868, 254, t0=0.12, trwanie=2.5)
    rampa(st)
    swiatlo(st, w, t, barwa=(1.05, 1.0, 0.9), dim=1.05)


@KL.klocek
def _teczka(w=250, h=150, seed=1035, przod=False):
    """Otwarta skórzana teczka na blacie: tył z klapą albo przednia ścianka."""
    k = (120, 70, 42)
    if not przod:
        return KL.sklej(w, h, [(KL.P([(14, 70), (30, 4), (w - 30, 4), (w - 14, 70)]), KL.sh(k, 0.8), dict(edge=2)), (KL.R(10, 64, w - 10, h - 6), KL.sh(k, 0.5), GL)], seed)
    return KL.sklej(w, h, [(KL.R(6, 76, w - 6, h - 2), k, dict(edge=2, shade=0.1)), (KL.R(w / 2 - 14, 72, w / 2 + 14, 96), (214, 170, 84), GL)], seed)


def cz_prawa_zabawki():
    se, sm = sl("prawa_zabawki", "sequel"), sl("prawa_zabawki", "seemed")
    return dict(zgarnia=[0.0, 1.25], chwieje=se, zmiata=sm + 0.06, wpada=sm + 0.62, kapelusz=sm + 1.12, wychodzi=sm + 1.35)


def s_prawa_zabawki(st, w, t, T):
    """Urzędnik zgarnia umowy do teczki, SEQUEL RIGHTS zostaje na krawędzi, zmieciona wpada do kosza; Lucas nakrywa kosz kapeluszem i wychodzi."""
    cz = cz_prawa_zabawki()
    ch, zm, wp, kp, wy = cz["chwieje"], cz["zmiata"], cz["wpada"], cz["kapelusz"], cz["wychodzi"]
    STX = 496
    kadr(st, t, T, "PO", na=(566 - 66 * A.gladko(A.okno(t, 0.2, zm)), 420 + 14 * A.okno(t, zm, wp)), ruch_="stoi", pf=P_LALKI, seed=15, drift=0.5, mnoznik=1.36, wejscie=(60, 0, 0.45))
    najazd(st, t, ch - 0.06, (520, 486), P_LALKI, m=1.86, dl=0.3, t1=zm - 0.32, dl1=0.3)
    u = uk(st, t)
    scena_a(st, t, stol_x=STX, zaslony=(-150, 180, 880, 1240))
    dx = -52 * max(0, t - wy)
    LX = A.tor(t, (0.0, 384), (0.55, 284)) + dx
    ni = A.gladko(A.okno(t, wy - 0.16, wy + 0.14))  # Lucas podnosi kosz razem z kapeluszem i niesie go przed sobą
    KX, KY = 394 + (LX - 4 - 394) * ni, 706 - 92 * ni
    # teczka i zgarniane umowy
    klad(st, "teczka (tył)", _teczka(), 966, BLAT_Y1 - 8, P_BLAT + 0.0001, w=236, rodzaj="rzecz", cien=(5, 6, 8, 0.4))
    q = A.tor(t, (0.0, 0.0), (0.55, 0.42), (0.66, 0.42), (1.25, 1.0))
    r = np.random.default_rng(3)
    for i in range(9):
        px = 596 + 26 * i + (930 - 596 - 26 * i) * min(1, q * (1.1 + 0.05 * i))
        py = BLAT_Y1 - 14 - 20 * (i % 3)
        w_t = q >= 0.98
        klad(st, f"umowa {i}", _strona(seed=1040 + i % 4), px + (30 + 4 * i if w_t else 0), py + (-16 if w_t else 0) - 26 * math.sin(math.pi * min(1, max(0, q * 1.2 - 0.02 * i))), P_BLAT + 0.0002 + 0.00001 * i, w=104, rot=float(r.uniform(-16, 16)) + 40 * q * math.sin(i), cien=(3, 4, 4, 0.35))
    klad(st, "teczka", _teczka(przod=True), 966, BLAT_Y1 - 4, P_BLAT + 0.0006, w=236, rodzaj="rzecz", cien=(5, 6, 8, 0.4))
    # kosz pod końcem stołu (tył, kartka, przód, kapelusz)
    klad(st, "kosz (tył)", kosz(), KX, KY, P_LALKI + 0.0014, w=132, rodzaj="rzecz", cien=(6, 6, 9, 0.45))
    # SEQUEL RIGHTS: na krawędzi blatu, potem powoli w dół do kosza
    if t < zm:
        chw = A.okno(t, ch - 0.1, ch + 0.1)
        a, b, rr, sy = STX + 38, BLAT_Y0 + 34, 7 * math.sin((t - ch) * 7) * chw + 2 * math.sin(t * 30) * (t < 1.25), 1.0
        szer, wz = 170, P_BLAT + 0.0003
    else:
        q = A.okno(t, zm, wp)
        a = STX + 38 + (394 - STX - 38) * A.gladko(q) + 26 * math.sin(q * 8) * (1 - q)
        b = BLAT_Y0 + 34 + (KY - 86 - BLAT_Y0 - 34) * q ** 1.4 - 50 * math.sin(math.pi * q)
        rr, sy, szer, wz = 30 * math.sin(q * 9) * (1 - q) - 74 * q, 1.0, 170 - 40 * q, P_LALKI + 0.0016
    if t < wp + 0.3:
        klad(st, "SEQUEL RIGHTS", kartka_praw(), a, b, wz, w=szer, anchor=(0.5, 0.5), rot=rr, sy=sy, cien=(4, 6, 6, 0.4), oprocz=())
        if ch + 0.4 < t < zm - 0.5:
            u.napis("SEQUEL RIGHTS", (0.1, 0.12, 0.9, 0.9), "SEQUEL RIGHTS")
        if ch < t < zm + 0.3:
            u.w_kadrze("SEQUEL RIGHTS", "kartka SEQUEL RIGHTS w kadrze")
    klad(st, "kosz", kosz(przod=True), KX, KY, P_LALKI + 0.0018, w=132, rodzaj="rzecz", cien=None)
    # urzędnik za stołem: przedramieniem do teczki, potem zmiata ostatnią kartkę
    UX = A.tor(t, (0.0, 706), (1.25, 776), (ch, 776), (zm - 0.2, 716), (zm + 0.5, 730))
    H_ = 394

    q0 = A.tor(t, (0.0, 0.0), (0.55, 0.42), (0.66, 0.42), (1.25, 1.0))
    obr = A.okno(t, 1.5, 1.7)                                  # odwraca się od teczki do Lucasa
    zz = A.gladko(A.okno(t, zm - 0.5, zm - 0.16)) * (1 - A.gladko(A.okno(t, zm + 0.2, zm + 0.6)))
    ud = A.okno(t, zm - 0.16, zm + 0.05)

    def swoja(szk, reka, dx, y):
        """Dłoń po stronie własnego barku, łokieć na zewnątrz (reżyser 25.12: „ma obie ręce do środka, a nie normalnie”)."""
        b = szk["bark_" + reka]
        return b[0] + dx * (1 if b[0] > szk["punkt"](150, 260)[0] else -1), y

    def przod(szk):
        x, y = swoja(szk, "przod", 82, BLAT_Y0 + 44)
        if t < 1.5:                                            # pcha umowy do teczki
            pc = math.sin(math.pi * min(1.0, q0 * 1.02)) ** 0.5
            return x + 58 * pc, y - 10 * pc
        gx, gy = 668 - 76 * ud, BLAT_Y0 + 8 + 26 * ud          # zamach nad kartką i zmiecenie jej z blatu
        return x + (gx - x) * zz, y + (gy - y) * zz

    def tyl(szk):
        return swoja(szk, "tyl", 78, BLAT_Y0 + 50)
    u.lalka("urzędnik Foxa", "urzednik3", UX, H_, y=y_siedzi("urzednik3", H_, 606), flip=1.0 if t < 1.5 else A.tor(t, (1.5, 1.0), (1.7, -1.0)), siedzi=True, rece=RECE, przod=blisko(przod), tyl=blisko(tyl, "tyl"), lokiec=("przod", "tyl"),
            mina=[(0, "neutral"), (ch, "zdziwienie"), (zm - 0.3, "neutral"), (zm + 0.3, "radosc")], wejscie=False, kiwa=6)
    if t < 0.62:  # Ladd wstał i wychodzi w prawo
        lx = A.tor(t, (0.0, 932), (0.62, 1340))
        u.lalka("Ladd", "ladd", lx, 398, y=STOPY - 20, flip=1.0, hop=6, przod=30, tyl=-20, wejscie=False, twarz_zakryta=True, glebia=-0.6)
    # Lucas: stoi przy koszu, zdejmuje kapelusz, nakrywa kosz i wolno wychodzi w lewo
    fl = 1.0 if t < wy - 0.02 else A.tor(t, (wy - 0.02, 1.0), (wy + 0.16, -1.0))
    zd = A.gladko(A.okno(t, wp + 0.02, wp + 0.22))
    kl_ = A.okno(t, wp + 0.22, kp)
    nk = (KX - 40, KY - 150)

    def l_przod(szk):
        a = A.dlon_z_kata(szk, 20)
        g = szk["punkt"](214, 78)
        x, y = a[0] + (g[0] - a[0]) * zd, a[1] + (g[1] - a[1]) * zd
        e = A.gladko(kl_)
        return x + (nk[0] - x) * e, y + (nk[1] - y) * e - 20 * math.sin(math.pi * e)
    L = u.lalka("Lucas", "lucas71", LX, 392, y=STOPY, flip=fl, hop=3 if t > wy else 0, lean=2 * (t < wy) + 9 * A.puls(t, kp, 0.2, 0.1, 0.2), przod=blisko(l_przod) if t < wy - 0.16 else blisko((KX - 48, KY - 74)), tyl=14 if t < wy - 0.16 else blisko((KX + 48, KY - 74), "tyl"),
                mina=[(0, "neutral"), (zm, "strach"), (wp, "zdziwienie"), (kp + 0.05, "radosc")], wejscie=False, kiwa=10 * A.okno(t, zm, wp) * (1 - A.okno(t, wy, wy + 0.2)))
    if zd < 0.6 and kl_ <= 0:
        kapelusz_na(st, t, L, stempel_=True)
    else:
        hx, hy = L["przod"]["dlon"]
        e = A.gladko(kl_)
        kx, ky = (hx - 8, hy + 34) if t < kp else (KX, KY - 92)
        kx = kx + (KX - kx) * e
        ky = ky + (KY - 92 - ky) * e
        klad(st, "kapelusz", kapelusz(True), kx, ky, P_LALKI + 0.0022, w=158, rot=-8 * (1 - e), z=0.12)
        kurz(st, t, kp, KX, KY - 100, P_LALKI + 0.0026, sila=0.6, ile=5, seed=2)
    zaslona(st, t, T, 2)
    rampa(st)
    swiatlo(st, w, t, barwa=(1.05, 1.0, 0.9), dim=1.05)


# ---------- wariant B: zmierzch, potem ciemność; karton EFFECTS wyjeżdża za drzwi (fox_efekty) ----------
DRZ = (980, 232, 1150, 604)  # otwór drzwi w rogu gabinetu (sięga podłogi)


@KL.klocek
def _sciana_fb(w=2300, h=1000):
    """Ta sama ściana o zmierzchu, z wyciętym otworem drzwi i futryną."""
    im = _sciana_f(ton=0.86).copy()
    x0, y0, x1, y1 = DRZ
    KL._przyklej(im, KL.sklej(w, h, [(KL.R(x0 + 510 - 18, y0 + 300 - 18, x1 + 510 + 18, h), KL.sh(ORZECH, 1.6), GL2)], 1051), 0, 0)
    return KL.wytnij(im, [(x0 + 510, y0 + 300, x1 + 510, h)])


@KL.klocek
def _korytarz_f(w=520, h=520, seed=1053):
    """Jasny korytarz za drzwiami: kremowa ściana, lampka, dywan."""
    return KL.sklej(w, h, [(KL.R(0, 0, w, h), (246, 222, 168), TLO), (KL.R(0, 300, w, 372), (198, 150, 96), GL), (KL.R(0, 372, w, h), (156, 70, 58), GL), (KL.R(w * 0.62 - 9, 116, w * 0.62 + 9, 170), (150, 106, 62), GL), (KL.P([(w * 0.62 - 22, 66), (w * 0.62 + 22, 66), (w * 0.62 + 36, 124), (w * 0.62 - 36, 124)]), (255, 246, 214), GL2)], seed)


@KL.klocek
def _skrzydlo(w=70, h=390, seed=1055):
    """Skrzydło drzwi otwarte do gabinetu (w skrócie)."""
    k = KL.sh(ORZECH, 1.3)
    return KL.sklej(w, h, [(KL.P([(2, 8), (w - 2, 26), (w - 2, h - 34), (2, h - 4)]), k, dict(edge=2, shade=0.2)), (KL.P([(14, 50), (w - 12, 62), (w - 12, 170), (14, 166)]), KL.sh(k, 0.8), GL), (KL.P([(14, 200), (w - 12, 202), (w - 12, h - 74), (14, h - 56)]), KL.sh(k, 0.8), GL), (KL.E(w - 14, h * 0.5, 5, 7), (214, 170, 84), GL)], seed)


@KL.klocek
def karton_fx(w=210, h=170, seed=1057):
    """Otwarty karton EFFECTS: klapy na boki, w środku wystają małe rekwizyty bez kształtów z filmu (rolka, szpulka, reflektorek)."""
    k = (196, 154, 104)
    parts = [(KL.R(w * 0.2, 6, w * 0.34, 60), (92, 100, 112), GL), (KL.E(w * 0.27, 14, 22, 12), (206, 208, 206), GL), (KL.E(w * 0.55, 34, 27, 27), (64, 62, 70), GL), (KL.E(w * 0.55, 34, 10, 10), (196, 190, 176), GL), (KL.R(w * 0.7, 18, w * 0.76, 60), (206, 92, 62), GL),
             (KL.P([(8, 52), (30, 40), (w * 0.4, 52)]), KL.sh(k, 0.8), GL), (KL.P([(10, 50), (w - 10, 50), (w - 14, h - 3), (14, h - 3)]), k, dict(edge=2, shade=0.1)), (KL.P([(10, 50), (w - 10, 50), (w - 11, 62), (11, 62)]), KL.sh(k, 1.18), GL), (KL.P([(1, 60), (12, 49), (14, 92), (3, 98)]), KL.sh(k, 0.88), GL), (KL.P([(w - 1, 60), (w - 12, 49), (w - 14, 92), (w - 3, 98)]), KL.sh(k, 0.84), GL)]
    im = KL.sklej(w, h, parts, seed)
    KL.napis(ImageDraw.Draw(im), (w / 2, 116), "EFFECTS", 38, (64, 40, 28), waga=900)
    return im


def cz_fox_efekty():
    wh, no = sl("fox_efekty", "whole"), sl("fox_efekty", "nobody")
    return dict(pcha=0.0, wklada=1.05, zjezdza=wh, za_drzwi=wh + 0.55, gasi=no + 0.05)


def s_fox_efekty(st, w, t, T):
    """Karton EFFECTS jedzie po długim stole i spada za drzwi, specjalista idzie za nim z lampką i z przyzwyczajenia gasi światło."""
    cz = cz_fox_efekty()
    zj, za, ga = cz["zjezdza"], cz["za_drzwi"], cz["gasi"]
    KON = 838  # koniec stołu
    KXx = A.tor(t, (0.0, 420), (zj - 0.35, 742), (zj, KON - 40))
    kadr(st, t, T, "PO", na=(560 + 200 * A.gladko(A.okno(t, 0.1, zj + 0.3)), 432), ruch_="stoi", pf=P_LALKI, seed=21, drift=0.5, mnoznik=1.30 + 0.05 * A.okno(t, zj, ga), wejscie=(-60, 0, 0.5))
    u = uk(st, t)
    x0, y0, x1, y1 = DRZ
    with u.obiekt("korytarz", "dekoracja", rzad="korytarz", p=0.47):
        st.put(KL.spr("korytarz", _korytarz_f(), rim=0, crop=False, pad=0), (x0 + x1) / 2, y1 + 46, 0.47, w=420, anchor=(0.5, 1.0), shadow=None)
    tlo(st, _sciana_fb())
    podloga(st, KL.podloga(2300, 200, "parkiet", (150, 104, 62)), y=POD_Y)
    klad(st, "skrzydło drzwi", _skrzydlo(), x1 + 6, y1 + 22, P_SC + 0.012, h=398, rodzaj="dekoracja", anchor=(0.0, 1.0), blur=0)
    for i, x in enumerate((60, 420, 800)):
        klad(st, f"zasłona {i}", zaslona_m(), x, 606, P_SC + 0.02 + 0.001 * i, w=250, rodzaj="dekoracja", rot=0.25 * math.sin(t * 0.9 + i), blur=None, sx=1 if i % 2 else -1, cien=(8, 6, 12, 0.35))
    im = _stol_koniec().transpose(Image.FLIP_LEFT_RIGHT)
    with u.obiekt("stół", "mebel", rzad="lalki", p=P_BLAT):
        st.put(KL.spr("stół prawy koniec", im, crop=False, pad=0), KON + 40, BLAT_Y0 - 2, P_BLAT, w=im.size[0], anchor=(1.0, 0.0), shadow=(6, 12, 14, 0.45), blur=0)
    # karton: po blacie, przez próg do korytarza
    if t < zj:
        klad(st, "karton EFFECTS", karton_fx(), KXx, BLAT_Y1 - 14, P_BLAT + 0.0004, w=168, rot=1.2 * math.sin(t * 17), cien=(8, 5, 8, 0.45))
        if 0.3 < t < zj - 0.3:
            u.napis("karton EFFECTS", (0.12, 0.56, 0.88, 0.82), "EFFECTS")
    else:
        q = A.okno(t, zj, za)
        x = KON - 40 + (1066 - KON + 40) * q
        y = BLAT_Y1 - 14 - 56 * math.sin(math.pi * min(1, q * 1.15)) + 40 * q ** 2
        pp = P_BLAT + 0.0004 if q < 0.62 else 0.476
        klad(st, "karton EFFECTS", karton_fx(), x, y, pp, w=168 if q < 0.62 else 150, rot=26 * q if q < 1 else 6 * math.exp(-6 * (t - za)), cien=(8, 5, 8, 0.45), blur=0)
        kurz(st, t, za, 1066, y1 + 14, 0.477, sila=0.8, ile=6, seed=4)
    # urzędnik pcha karton, potem prostuje się, otrzepuje ręce i odchodzi w lewo
    UX = min(KXx - 138, 640)
    koniec = A.gladko(A.okno(t, zj - 0.05, zj + 0.35))
    od = zj + 0.45
    r = A.chod(t, (od, UX), (od + 1.15, 60)) if t > od else dict(x=UX, hop=0, lean=0)

    def pcha(s):
        a = (KXx - 78, BLAT_Y1 - 66)
        b = s["punkt"](206, 330 + 14 * math.sin(t * 22))
        return a[0] + (b[0] - a[0]) * koniec, a[1] + (b[1] - a[1]) * koniec
    if r["x"] > 90:
        u.lalka("urzędnik Foxa", "urzednik3", r["x"], 394, y=y_siedzi("urzednik3", 394, 606 - 14 * A.gladko(A.okno(t, od - 0.1, od + 0.2))), flip=1.0 if t < od else -1.0, siedzi=True, rece=RECE, hop=r["hop"], lean=7 * (1 - koniec) + r["lean"], przod=blisko(pcha), tyl=blisko(lambda s: (pcha(s)[0] - 8, pcha(s)[1] + 26), "tyl"),
                mina=[(0, "neutral"), (zj + 0.1, "radosc")], wejscie=False, kiwa=4)
    # specjalista: idzie za stołem obok kartonu, próbuje włożyć lampkę; w progu gasi światło i wychodzi na korytarz
    prog = 1016
    r = A.chod(t, (0.0, 520), (zj - 0.35, 842), (zj + 0.55, 960), (ga - 0.45, prog))
    lx = r["x"] + 250 * A.gladko(A.okno(t, ga + 0.32, ga + 1.7))
    gleb = A.okno(t, ga + 0.32, ga + 0.62)
    wkl = A.puls(t, cz["wklada"], 0.25, 0.35, 0.3) + A.puls(t, 0.05, 0.2, 0.25, 0.3)
    sieg = A.gladko(A.okno(t, ga - 0.32, ga - 0.02)) * (1 - A.gladko(A.okno(t, ga + 0.12, ga + 0.4)))
    wyl = (x0 - 34, 420)
    fl = 1.0 if t < ga - 0.42 or t > ga + 0.3 else -1.0
    przy = t < zj  # przy kartonie patrzy na niego, potem w stronę drzwi

    def przod(s):
        a = s["punkt"](236, 300)
        c = (KXx + 34, BLAT_Y1 - 128)
        return a[0] + (c[0] - a[0]) * wkl, a[1] + (c[1] - a[1]) * wkl

    def gasi(s):
        a = A.dlon_z_kata(s, 12)
        return a[0] + (wyl[0] - a[0]) * sieg, a[1] + (wyl[1] - a[1]) * sieg
    if lx < 1250:
        fl_ = -1.0 if przy else fl
        S_ = u.lalka("specjalista od efektów", "efekciarz", lx, 392, y=STOPY - 20 - 20 * A.gladko(A.okno(t, zj, zj + 0.5)), flip=fl_, hop=r["hop"], lean=r["lean"], przod=blisko(przod) if t < ga - 0.42 else blisko(gasi) if fl < 0 else 12,
                     tyl=lambda s: s["punkt"](170, 320), rece=RECE if przy else 0.0, mina=[(0, "strach"), (zj, "zdziwienie"), (zj + 0.6, "zmeczenie")], wejscie=False, kiwa=6 * wkl, rzad="lalki" if gleb <= 0 else ("lalki", "korytarz", A.gladko(gleb)), twarz_zakryta=t > ga)
        hx, hy = S_["przod"]["dlon"] if t < ga - 0.42 else S_["punkt"](170, 318)
        klad(st, "lampka specjalisty", KL.lampka(150, (196, 92, 62)), hx + 2, hy + 34, S_["p"] + (RECE if przy else 0) + 0.0008, h=92, rot=-10 + 22 * wkl, z=0.05)
    klad(st, "wyłącznik", _wylacznik(), wyl[0], wyl[1], P_SC + 0.004, h=34, rodzaj="dekoracja", anchor=(0.5, 0.5), blur=0)
    rampa(st)
    if t < ga:
        swiatlo(st, w, t, barwa=(1.02, 0.96, 0.92), dim=0.98)
    else:
        with u.obiekt("smuga z korytarza", "dekoracja", p=P.droga + 0.002):
            st.put(KL.spr("smuga", _smuga(), rim=0, crop=False, pad=0), x1 + 2, y1 - 4, P.droga + 0.002, w=560, anchor=(1.0, 0.0), mode="add", alpha=0.6, shadow=None, blur=0)
        swiatlo(st, w, t, barwa=(0.86, 0.88, 1.0), dim=0.92, reflektor=((x0 + x1) / 2 - 60, 500, P_SC, 330, 0.66))


@KL.klocek
def _smuga(w=560, h=150):
    """Smuga światła z korytarza na podłodze: wąska przy progu, szeroka przy widzu."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).polygon([(w - 172, 0), (w - 4, 0), (w - 30, h), (20, h)], fill=(255, 220, 150, 235))
    return im


@KL.klocek
def _wylacznik(w=30, h=44, seed=1059):
    return KL.sklej(w, h, [(KL.R(1, 1, w - 1, h - 1), (232, 220, 190), GL2), (KL.R(w * 0.36, h * 0.28, w * 0.64, h * 0.72), (120, 92, 62), GL)], seed)


# ---------- wariant C: stół w głąb, zarząd na końcu, lód (fox_stop, d_budzet) ----------
ZX, ZY = 640, 618  # maszynopis: środek i dół, stoi na bliższym końcu stołu


@KL.klocek
def _stol_glab(w=1120, h=330, seed=1061):
    """Stół widziany wzdłuż: wąski daleki koniec, szeroki bliski, jasny połysk pośrodku."""
    im = KL.sklej(w, h, [(KL.P([(w * 0.30, 4), (w * 0.70, 4), (w - 6, h - 74), (6, h - 74)]), KL.sh(ORZECH, 1.35), dict(kind="gladki", contrast=1.1, edge=3)), (KL.R(4, h - 78, w - 4, h - 52), KL.sh(ORZECH, 1.7), GL2), (KL.R(20, h - 54, w - 20, h - 2), KL.sh(ORZECH, 0.8), GL)], seed)

    def rys(d):
        for i in range(15):
            u = 0.32 + 0.36 * i / 14
            d.line([(w * u, 8), (w * (0.5 + (u - 0.5) * 2.7), h - 82)], fill=KL.sh(ORZECH, 1.12) + (120,), width=2)
    return KL.warstwa(im, rys)


@KL.klocek
def _szron(k=1.0, w=1120, h=330, seed=1063):
    """Szron biegnie po blacie od maszynopisu (dół) do zarządu (góra): jasne igły i płatki. k — ile stołu już pokrył."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    if k <= 0.01:
        return im
    r = np.random.default_rng(seed)
    d = ImageDraw.Draw(im)
    gr = (h - 80) * (1 - k)
    for i in range(520):
        v = r.uniform(0, 1)
        y = 6 + (h - 86) * v
        if y < gr + 16 * math.sin(i):
            continue
        pol = w * (0.20 + 0.29 * v)
        x = w / 2 + r.uniform(-pol, pol)
        s = r.uniform(5, 17) * (0.5 + 0.6 * v)
        a0 = r.uniform(0, 3.14)
        for j in range(3):
            a = a0 + j * math.pi / 3
            d.line([(x - s * math.cos(a), y - 0.5 * s * math.sin(a)), (x + s * math.cos(a), y + 0.5 * s * math.sin(a))], fill=(232, 246, 252, 235), width=2)
    pod = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    y0 = max(6, gr)
    p0 = w * (0.20 + 0.29 * (y0 - 6) / (h - 86))
    brz = [(w / 2 - p0 + 2 * p0 * i / 24, y0 + (14 if i % 2 else -10) + r.uniform(-6, 6)) for i in range(25)]
    ImageDraw.Draw(pod).polygon(brz + [(w - 14, h - 80), (14, h - 80)], fill=(186, 222, 238, 165))
    pod.alpha_composite(im)
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).polygon([(w * 0.30, 5), (w * 0.70, 5), (w - 8, h - 76), (8, h - 76)], fill=255)
    pod.putalpha(ImageChops.multiply(pod.getchannel("A"), m))
    return pod


@KL.klocek
def _sople(w=1500, h=230, seed=1065, gestosc=34):
    """Sople rosnące z sufitu (góra arkusza = sufit)."""
    r = np.random.default_rng(seed)
    parts = []
    for i in range(gestosc):
        x = w * (i + 0.5) / gestosc + r.uniform(-12, 12)
        L, b = r.uniform(0.35, 1.0) * h, r.uniform(12, 24)
        parts.append((KL.P([(x - b, 0), (x + b, 0), (x + 3, L * 0.6), (x, L), (x - 4, L * 0.55)]), KL.sh(LOD, r.uniform(0.92, 1.16)), dict(kind="gladki", edge=1, shade=0.2)))
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def _bryla(w=250, h=260, seed=1067, tyl=False):
    """Bryła lodu: tylna ściana albo półprzezroczysty przód z refleksami."""
    im = KL.sklej(w, h, [(KL.P([(14, 26), (w * 0.3, 6), (w - 22, 12), (w - 5, 44), (w - 10, h - 8), (w * 0.6, h - 3), (10, h - 10), (4, h * 0.5)]), LOD if tyl else (206, 234, 246), dict(kind="gladki", edge=3, contrast=0.8))], seed)
    if tyl:
        return im
    a = im.getchannel("A").point(lambda q: int(q * 0.46))
    im.putalpha(a)
    return KL.warstwa(im, lambda d: (d.line([(30, 40), (22, h - 40)], fill=(255, 255, 255, 230), width=7), d.line([(48, 34), (44, h * 0.42)], fill=(255, 255, 255, 190), width=4), d.line([(w - 36, 60), (w - 30, h - 34)], fill=(140, 190, 214, 210), width=5),
                                     d.polygon([(14, 26), (w * 0.3, 6), (w - 22, 12), (w - 5, 44), (w * 0.7, 50), (20, 52)], fill=(240, 250, 254, 150)), d.line([(20, 52), (w * 0.7, 50), (w - 5, 44)], fill=(255, 255, 255, 230), width=3),
                                     d.line([(w * 0.62, h * 0.55), (w * 0.72, h * 0.68), (w * 0.66, h * 0.8)], fill=(255, 255, 255, 170), width=3)))


@KL.klocek
def _szalik(w=280, h=66, seed=1069):
    """Wełniany szalik w pasy (pas owijający bryłę)."""
    a, b = (190, 62, 56), (240, 220, 180)
    parts = [(KL.P([(2, 8), (w * 0.5, 14), (w - 2, 6), (w - 3, h - 12), (w * 0.5, h - 3), (3, h - 9)]), a, dict(edge=2, rough=1.6))]
    parts += [(KL.P([(x, 11), (x + 20, 12), (x + 20, h - 9), (x, h - 9)]), b, dict(kind="papier" if False else "gladki", cien=0)) for x in range(26, w - 24, 46)]
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def _szalik_kon(w=54, h=130, seed=1071):
    a, b = (190, 62, 56), (240, 220, 180)
    parts = [(KL.P([(4, 2), (w - 4, 2), (w - 2, h - 20), (2, h - 18)]), a, dict(edge=2))] + [(KL.R(5, y, w - 5, y + 14), b, dict(kind="gladki", cien=0)) for y in (26, 66)] + [(KL.L([(8 + i * 9, h - 22), (7 + i * 9, h - 3)], 3), b, dict(kind="gladki", cien=0)) for i in range(5)]
    return KL.sklej(w, h, parts, seed)


def scena_c(st, t, szron=0.0, sople=0.0, zarzad=True, zamarz=False, miny="neutral", ruchy=None):
    """Gabinet wzdłuż stołu: na dalekim końcu troje z zarządu, z przodu maszynopis. szron, sople — 0..1."""
    u = uk(st, t)
    tlo(st, _sciana_f(ton=1.0 - 0.10 * szron))
    podloga(st, KL.podloga(2300, 200, "parkiet", (150, 104, 62)), y=POD_Y)
    for i, x in enumerate((20, 300, 980, 1260)):
        klad(st, f"zasłona {i}", zaslona_m(), x, 606, P_SC + 0.02 + 0.001 * i, w=250, rodzaj="dekoracja", rot=0.25 * math.sin(t * 0.9 + i) * (1 - szron), blur=None, sx=1 if i % 2 else -1, cien=(8, 6, 12, 0.35))
    ts = 0.0 if zamarz else t
    PZ = RZEDY["przy_scianie"]
    for i, (kl, x) in enumerate((("zarzad1", 545), ("zarzad2", 665), ("zarzad3", 785))):
        rr = (ruchy or {}).get(i, {})
        klad(st, f"fotel zarządu {i}", _fotel_f(), x, 526, PZ - 0.004, w=134, rodzaj="mebel", rzad="przy_scianie", blur=0)
        if zarzad:
            u.lalka(f"zarząd {i + 1}", kl, x, 290, y=y_siedzi(kl, 290, 486), flip=(1.0, 1.0, -1.0)[i], siedzi=True, rzad="przy_scianie", mina=miny if isinstance(miny, str) else miny[i], zywa=not zamarz, mrugaj=not zamarz, wejscie=False, blur=0,
                    **{"przod": 20, "tyl": 10, **rr}, tint=(1 - 0.24 * szron * zamarz, 1 - 0.06 * szron * zamarz, 1.0 + 0.06 * szron * zamarz))
    with u.obiekt("stół w głąb", "mebel", rzad="lalki", p=P_BLAT):
        st.put(KL.spr("stół w głąb", _stol_glab(), crop=False, pad=0), CX, 446, P_BLAT, w=1120, anchor=(0.5, 0.0), shadow=(6, 12, 14, 0.45), blur=0)
    if szron > 0.01:
        klad(st, "szron", _szron(round(szron * 16) / 16), CX, 446, P_BLAT + 0.0001, w=1120, rodzaj="dekoracja", anchor=(0.5, 0.0), cien=None, rim=0)
    if sople > 0.01:
        klad(st, "sople", _sople(), CX, 96, P_LALKI - 0.02, w=1500, rodzaj="dekoracja", anchor=(0.5, 0.0), sy=max(0.03, sople), cien=(6, 10, 10, 0.3))
        klad(st, "sople bliżej", _sople(seed=1066, gestosc=22), CX + 30, 60, P_LALKI + 0.02, w=1700, rodzaj="dekoracja", anchor=(0.5, 0.0), sy=max(0.03, 0.8 * sople), cien=None, blur=None)


def _lod(st, t, k, szalik=0.0, drzy=0.0, peka=0):
    """Maszynopis w bryle lodu (k — ile bryły narosło), owinięty szalikiem (0..3 zwoje)."""
    x = ZX + drzy
    klad(st, "maszynopis", maszynopis(200, 240, "THE STAR WARS" if False else "", 5, seed=1073), x, ZY - 8, P_BLAT + 0.0004, h=176, rodzaj="rzecz", cien=(6, 6, 8, 0.4))
    if k > 0.02:
        klad(st, "bryła (tył)", _bryla(tyl=True), x, ZY + 4, P_BLAT + 0.0003, h=226 * k, rodzaj="rzecz", cien=(12, 10, 12, 0.4))
        klad(st, "bryła lodu", _bryla(), x, ZY + 4, P_BLAT + 0.0006, h=226 * k, rodzaj="rzecz", cien=None)
    for i, y in enumerate((72, 116, 160)):
        q = max(0.0, min(1.0, szalik - i))
        if q > 0:
            klad(st, f"szalik {i}", _szalik(seed=1069 + i), x + 118, ZY - y + 26, P_BLAT + 0.0008 + 0.0001 * i, w=236, anchor=(1.0, 0.5), sx=q, rot=(-4, 5, -3)[i], cien=(3, 5, 5, 0.4))
    if szalik >= 3:
        klad(st, "koniec szalika", _szalik_kon(), x + 58, ZY - 136, P_BLAT + 0.0012, w=44, anchor=(0.5, 0.0), rot=5 * math.sin(t * 4) - 6, cien=(3, 5, 5, 0.4))


def cz_fox_stop():
    ne, fr = sl("fox_stop", "nervous"), sl("fox_stop", "froze")
    return dict(szron=0.0, zastyga=ne + 0.05, lod=fr, szalik=[fr + 0.42, fr + 0.74, fr + 1.06])


def s_fox_stop(st, w, t, T):
    """Szron biegnie po stole do zarządu, zarząd zastyga w pół gestu, z sufitu rosną sople, maszynopis zamarza; sekretarka owija go szalikiem."""
    cz = cz_fox_stop()
    zs, lo, sz = cz["zastyga"], cz["lod"], cz["szalik"]
    kadr(st, t, T, "PO", na=(640, 414), ruch_="stoi", pf=P_LALKI, seed=22, drift=0.4, mnoznik=1.42 - 0.10 * A.gladko(A.okno(t, 0.0, T)), wejscie=(0, 40, 0.45), wstrzas=[(lo, 6)])
    u = uk(st, t)
    kk = A.okno(t, -0.25, zs)
    tz = min(t, zs)  # gesty liczone do chwili zamarznięcia
    ruchy = {0: dict(przod=lambda s: s["punkt"](250, 180 + 26 * math.sin(tz * 9)), tyl=20), 1: dict(przod=60 + 30 * math.sin(tz * 7), tyl=40 - 20 * math.sin(tz * 7)), 2: dict(przod=lambda s: s["punkt"](246, 210 + 20 * math.cos(tz * 8)), tyl=12)}
    scena_c(st, t, szron=min(1.0, kk), sople=A.gladko(A.okno(t, zs - 0.05, zs + 0.9)), zamarz=t >= zs, miny=("strach", "zdziwienie", "strach"), ruchy=ruchy)
    kl = A.ruch(A.okno(t, lo - 0.10, lo + 0.14), 0.0, 0.08)
    ile = sum(A.gladko(A.okno(t, q, q + 0.26)) for q in sz)
    _lod(st, t, kl, szalik=ile, drzy=2.4 * math.sin(t * 60) * (t < lo) * A.okno(t, zs, lo))
    kreski(st, t, lo + 0.02, ZX, ZY - 110, P_LALKI + 0.004, r=150, ile=12, trwa=0.2)
    # sekretarka z szalikiem
    r = A.chod(t, (lo - 0.95, 1230), (sz[0] - 0.05, 846))
    if t > lo - 0.95:
        faza = ile % 1.0
        kr = math.sin(math.pi * faza)

        def przod(s):
            a = s["punkt"](236, 280)
            c = (ZX + 112 - 76 * kr, ZY - 98 - 40 * math.floor(min(2.0, ile)) * 0.9)
            k = A.gladko(A.okno(t, sz[0] - 0.3, sz[0]))
            return a[0] + (c[0] - a[0]) * k, a[1] + (c[1] - a[1]) * k
        S = u.lalka("sekretarka", "sekretarka", r["x"], 372, y=STOPY, flip=-1.0, hop=r["hop"], lean=r["lean"] + 5 * kr, przod=blisko(przod), tyl=blisko(lambda s: s["punkt"](226, 320), "tyl"), mina=[(0, "strach"), (sz[0], "neutral"), (sz[2] + 0.2, "radosc")], wejscie=False, kiwa=5, rece=RECE)
        if ile < 3:
            hx, hy = S["przod"]["dlon"]
            klad(st, "szalik w rękach", _szalik_kon(), hx + 2, hy - 6, S["p"] + RECE + 0.0004, w=40, anchor=(0.5, 0.0), rot=10 * math.sin(t * 10), z=0.05, cien=(3, 5, 5, 0.4))
    for i in range(12):  # drobny śnieg z sufitu
        q = (t * 0.42 + i * 0.137) % 1.0
        if t > zs:
            klad(st, f"płatek {i}", _platek(i % 3), 330 + 58 * i + 18 * math.sin(t * 2 + i), 130 + 520 * q, RZEDY["przy_scianie"] - 0.008, w=12, rodzaj="dekoracja", anchor=(0.5, 0.5), rot=90 * q, cien=None, alpha=min(1, 2 * (t - zs)))
    podpis(st, t, "OCTOBER 1975", 352, 238, t0=-0.1, trwanie=2.6)
    rampa(st)
    k = A.okno(t, 0, zs + 0.3)
    swiatlo(st, w, t, barwa=(1.02 - 0.16 * k, 1.0 - 0.02 * k, 0.96 + 0.12 * k), dim=1.03)


@KL.klocek
def _platek(i=0, w=22):
    im = Image.new("RGBA", (w, w), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for j in range(3):
        a = j * math.pi / 3 + 0.3 * i
        d.line([(w / 2 - 9 * math.cos(a), w / 2 - 9 * math.sin(a)), (w / 2 + 9 * math.cos(a), w / 2 + 9 * math.sin(a))], fill=(240, 250, 255, 245), width=3)
    return im


@KL.klocek
def _odlamek(i=0, w=74, seed=1075):
    r = np.random.default_rng(seed + i)
    pk = [(w / 2 + w * r.uniform(0.28, 0.48) * math.cos(a), w / 2 + w * r.uniform(0.28, 0.48) * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 5 + i % 2, endpoint=False)]
    im = KL.sklej(w, w, [(KL.P(pk), KL.sh(LOD, 1.0 + 0.1 * (i % 3)), dict(kind="gladki", edge=2, shade=0.25))], seed + i)
    return KL.warstwa(im, lambda d: d.line([pk[0], ((pk[0][0] + pk[2][0]) / 2, (pk[0][1] + pk[2][1]) / 2)], fill=(255, 255, 255, 220), width=3))


def cz_d_budzet():
    ga, ei = sl("d_budzet", "gave"), sl("d_budzet", "eight")
    return dict(zamach=0.0, rozbija=ga + 0.04, wznosi=ga + 0.5, siada=ei + 0.55, kwota=ei + 0.1, odwraca=koniec_kw("d_budzet") + 0.1)


def s_d_budzet(st, w, t, T):
    """Pieczątka YES Ladda rozbija lód; z odłamków unosi się jeden banknot i siada Lucasowi na dłoni, a on sprawdza, czy z drugiej strony nie ma drugiego."""
    cz = cz_d_budzet()
    ro, wz, si, kw, od = cz["rozbija"], cz["wznosi"], cz["siada"], cz["kwota"], cz["odwraca"]
    kadr(st, t, T, "PO", na=(640 + 60 * A.gladko(A.okno(t, wz, si)), 446 - 10 * A.okno(t, wz, si)), ruch_="stoi", pf=P_LALKI, seed=23, drift=0.4, mnoznik=1.62 + 0.10 * A.okno(t, 0, ro), wejscie=(-30, -20, 0.4), wstrzas=[(ro, 14)])
    najazd(st, t, kw - 0.12, (800, 446), P_LALKI, m=1.84, dl=0.3)
    u = uk(st, t)
    tak = t >= ro
    od_ = A.gladko(A.okno(t, ro, ro + 0.6))
    ruchy = {i: dict(przod=lambda s: s["punkt"](240, 190), tyl=16) for i in range(3)} if not tak else {i: dict(przod=30 + 10 * i + 20 * math.sin(t * 8 + i) * (t < ro + 1.2), tyl=10) for i in range(3)}
    scena_c(st, t, szron=1.0 - 0.75 * od_, sople=1 - 0.6 * od_, zamarz=not tak, miny=("strach", "zdziwienie", "strach") if not tak else ("zmeczenie", "neutral", "zmeczenie"), ruchy=ruchy)
    # maszynopis w lodzie, potem z odciskiem YES
    if not tak:
        _lod(st, t, 1.0, szalik=3)
    else:
        klad(st, "maszynopis", _maszynopis_tak(), ZX, ZY - 8, P_BLAT + 0.0004, h=176, cien=(6, 6, 8, 0.4), rot=5 * math.exp(-5 * (t - ro)) * math.sin((t - ro) * 26))
        if t > ro + 0.8:
            u.napis("maszynopis", (0.12, 0.30, 0.88, 0.62), "YES")
        r = np.random.default_rng(11)
        for i in range(16):  # odłamki
            vx, vy, g = r.uniform(-520, 520), r.uniform(-330, -120), 1700
            dt = t - ro
            x, y = ZX + r.uniform(-80, 80) + vx * dt, ZY - r.uniform(30, 160) + vy * dt + g * dt * dt / 2
            dno = ZY + 2 + 20 * r.random()
            wys = y < dno
            if not wys:
                # czas lądowania
                y0 = ZY - 110
                dl = (-vy + math.sqrt(vy * vy + 2 * g * max(1, dno - y0))) / g
                x, y = ZX + vx * min(dt, dl), dno
            if 200 < x < 1080:
                klad(st, f"odłamek {i}", _odlamek(i % 6), x, y, P_BLAT + 0.0016 + 0.00005 * i, w=20 + 24 * r.random(), anchor=(0.5, 0.8), rot=(300 * dt * (1 if vx > 0 else -1)) if wys else 40 * i, cien=(4, 6, 6, 0.4))
        q = A.okno(t, ro, ro + 0.5)
        if q < 1:
            klad(st, "zrzucony szalik", _szalik(), ZX - 120 * q, ZY - 96 - 60 * math.sin(math.pi * q) + 190 * q ** 2, P_BLAT + 0.0018, w=236, anchor=(0.5, 0.5), rot=-60 * q, cien=(3, 5, 5, 0.4))
        kreski(st, t, ro, ZX, ZY - 100, P_LALKI + 0.006, r=170, ile=16, trwa=0.24)
    # Ladd z lewej: zamach i uderzenie
    H_ = 396
    zam = A.gladko(A.okno(t, -0.2, ro - 0.16))
    ud = A.okno(t, ro - 0.14, ro) ** 1.8
    wr = A.gladko(A.okno(t, ro + 0.22, ro + 0.6))
    wy = ro + 0.75

    def l_przod(s):
        a, b = s["punkt"](262, 230), (468, 336)
        c = (ZX - 84, ZY - 158)
        x, y = a[0] + (b[0] - a[0]) * zam, a[1] + (b[1] - a[1]) * zam
        x, y = x + (c[0] - x) * ud, y + (c[1] - y) * ud
        e = s["punkt"](238, 330)
        return x + (e[0] - x) * wr, y + (e[1] - y) * wr
    wyj = A.chod(t, (wy, 400), (wy + 1.0, 90))  # po stemplu wychodzi w lewo
    R = u.lalka("Ladd", "ladd", wyj["x"] + 34 * ud * (1 - wr), H_, y=STOPY + 26, flip=1.0 if t < wy - 0.1 else -1.0, hop=wyj["hop"], lean=-6 * zam * (1 - ud) + 16 * ud * (1 - wr) + wyj["lean"], przod=blisko(l_przod), tyl=blisko(lambda s: (350, 540) if t < wy - 0.1 else s["punkt"](190, 330), "tyl"), mina=[(0, "zlosc"), (ro + 0.1, "radosc")], wejscie=False, kiwa=4, rece=RECE + 0.001)
    hx, hy = R["przod"]["dlon"]
    klad(st, "pieczątka YES", _reczna_pieczec(kol=(38, 122, 74)), hx + 4, hy + 44, R["p"] + RECE + 0.0016, w=72, rot=-34 * zam * (1 - ud), z=0.06, cien=(4, 8, 6, 0.4))
    # Lucas z prawej: patrzy, banknot siada mu na dłoni, odwraca go
    lap = A.gladko(A.okno(t, wz + 0.2, si - 0.2))
    DX_, DY_ = 782, 478
    obrot = A.okno(t, od, od + 0.34)
    zajrz = A.gladko(A.okno(t, od - 0.2, od)) * (1 - A.gladko(A.okno(t, od + 0.75, od + 1.0)))
    L = u.lalka("Lucas", "lucas75", 878, 392, y=STOPY + 22, flip=-1.0, lean=3 * lap, przod=blisko(A.siega((DX_, DY_), t, wz + 0.2, si - 0.2, kat0=38)), tyl=blisko(lambda s: (868 + (DX_ + 34 - 868) * zajrz, 540 + (DY_ - 18 - 540) * zajrz), "tyl"), rece=RECE,
                mina=[(0, "strach"), (ro, "zdziwienie"), (ro + 0.4, "radosc"), (si + 0.05, "zdziwienie"), (od + 0.45, "zmeczenie")], wejscie=False, kiwa=5 + 11 * zajrz)
    hx, hy = L["przod"]["dlon"]
    if t > wz:
        q = A.okno(t, wz, si)
        bx = ZX + 20 + (hx - 4 - ZX - 20) * A.gladko(q) + 44 * math.sin(q * 9) * (1 - q)
        by = ZY - 90 + (hy - 6 - ZY + 90) * q - 34 * math.sin(math.pi * q ** 0.8)
        sx = math.cos(math.pi * obrot)
        klad(st, "banknot", banknot(tyl=sx < 0), bx, by - 14 * math.sin(math.pi * obrot), L["p"] + RECE + 0.0012, w=112, anchor=(0.5, 0.62), rot=(24 * math.sin(q * 11) * (1 - q) if q < 1 else 0) - 4, sx=max(0.05, abs(sx)), z=0.07, cien=(4, 7, 7, 0.4))
    if t > kw - 0.2:
        q = A.ruch(A.okno(t, kw - 0.2, kw + 0.15), 0.0, 0.06)
        ex = A.gladko(A.okno(t, od - 0.3, od))
        klad(st, "kwota", _kwota(), 1032, 300 - 190 * (1 - q) - 220 * ex, P_LALKI + 0.008, w=146, rodzaj="rzecz", anchor=(0.5, 0.0), rot=-2 + 1.2 * math.sin(t * 2.6), cien=(5, 8, 8, 0.4))
        if kw + 0.35 < t < od - 0.35:
            u.napis("kwota", (0.06, 0.14, 0.94, 0.86), "$8.5 MILLION")
    rampa(st)
    swiatlo(st, w, t, barwa=(0.88 + 0.14 * od_, 0.99, 1.07 - 0.11 * od_), dim=1.03)


@KL.klocek
def _kwota():
    """Kartonik z kwotą w dwóch wierszach: $8.5 / MILLION."""
    im = tabliczka("", 300, 176)
    d = ImageDraw.Draw(im)
    KL.napis(d, (150, 66), "$8.5", 92, (44, 34, 36), waga=800)
    KL.napis(d, (150, 136), "MILLION", 50, (44, 34, 36), waga=800)
    return im


@KL.klocek
def _maszynopis_tak():
    im = maszynopis(200, 240, "", 5, seed=1073).copy()
    o = odcisk("YES", w=150, kol=(38, 122, 74), seed=11, tlo=True).rotate(7, resample=Image.BICUBIC, expand=True)
    im.alpha_composite(o, (int(100 - o.size[0] / 2), int(110 - o.size[1] / 2)))
    return im


# =====================================================================================================================
# WARIANT D — KONIEC STOŁU, PREZES Z BLISKA, BIAŁE ŚWIATŁO, WIOSNA 1977 (fox_nie)
# =====================================================================================================================
@KL.klocek
def _wielka_pieczec(w=360, h=560, seed=1081):
    """Pieczątka wielka jak fortepian: toczona rączka, mosiężne okucie, guma; u góry ucho na sznur."""
    d_, m = (126, 74, 44), (206, 160, 74)
    c = w / 2
    par = [(KL.E(c, 26, 20, 20), m, GL2), (KL.E(c, 26, 9, 9), KL.sh(d_, 0.4), GL), (KL.E(c, 108, 74, 70), d_, dict(edge=3, shade=0.22)), (KL.P([(c - 34, 160), (c + 34, 160), (c + 48, 372), (c - 48, 372)]), KL.sh(d_, 0.92), dict(edge=2, shade=0.2)), (KL.R(c - 54, 226, c + 54, 250), m, GL2),
           (KL.P([(c - 70, 364), (c + 70, 364), (w - 14, 428), (14, 428)]), KL.sh(d_, 1.06), dict(edge=2, shade=0.12)), (KL.R(4, 424, w - 4, 508), d_, dict(edge=3, shade=0.12)), (KL.R(4, 440, w - 4, 454), m, GL), (KL.R(10, 506, w - 10, h - 3), STEMPEL, dict(kind="gladki", edge=2))]
    return KL.sklej(w, h, par, seed)


@KL.klocek
def _szklanka(w=40, h=58, woda=0.55):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.polygon([(7, h * (1 - woda)), (w - 7, h * (1 - woda)), (w - 9, h - 5), (9, h - 5)], fill=(150, 200, 216, 210))
    d.line([(4, 3), (8, h - 4), (w - 8, h - 4), (w - 4, 3)], fill=(236, 246, 250, 255), width=3)
    d.ellipse([3, 0, w - 4, 8], outline=(236, 246, 250, 255), width=2)
    return im


@KL.klocek
def _krawat_l(slad=False, w=50, h=196, seed=1085):
    """Krawat prezesa (węzeł u góry, szpic na dole); slad — prawy skraj odcisku REJECTED na szpicu."""
    im = KL.sklej(w, h, [(KL.P([(17, 4), (33, 4), (36, 22), (14, 22)]), KL.sh((170, 60, 54), 0.85), GL), (KL.P([(16, 20), (34, 20), (46, h - 34), (25, h - 3), (4, h - 34)]), (58, 96, 140), GL2)], seed)
    d = ImageDraw.Draw(im)
    for y in range(34, h - 40, 26):
        d.line([(14 - (y > 90) * 4, y + 12), (37 + (y > 90) * 4, y)], fill=(226, 206, 150, 235), width=5)
    if slad:
        o = odcisk(w=300, seed=9, tlo=True).crop((226, 0, 300, 96)).rotate(82, resample=Image.BICUBIC, expand=True)
        maska = im.split()[3]
        n = Image.new("RGBA", im.size, (0, 0, 0, 0))
        n.alpha_composite(o.crop((22, 0, 72, o.size[1])), (0, h - 92))
        a = np.asarray(n).copy()
        a[..., 3] = np.minimum(a[..., 3], np.asarray(maska))
        im.alpha_composite(Image.fromarray(a, "RGBA"))
    return im


def cz_fox_nie():
    be, co, au = sl("fox_nie", "because"), sl("fox_nie", "confuse"), sl("fox_nie", "audience")
    return dict(sunie=0.0, dojezdza=be - 0.30, spada=be - 0.12, uderza=be + 0.10, wstaje=co - 0.05, krawat=au - 0.05)


def s_fox_nie(st, w, t, T):
    """Okładka z IV jedzie po stole do prezesa; z góry na sznurze spada wielka pieczątka i odbija się na cyfrze, stole i krawacie."""
    from montaz import _okladka_st, cyfra_rz
    cz = cz_fox_nie()
    do, sp, ud, ws, kr = cz["dojezdza"], cz["spada"], cz["uderza"], cz["wstaje"], cz["krawat"]
    gora = A.puls(t, sp - 0.10, 0.10, 0.02, 0.16)  # szarpnięcie w górę do pieczątki
    X0 = 622
    x = A.tor(t, (0.0, 96), (do, X0), przestrzal=0.03) if t < do + 0.3 else X0
    kadr(st, t, T, "PO", na=(A.tor(t, (0, 590), (do, 672)), 418 - 74 * gora), ruch_="stoi", pf=P_LALKI, seed=36, drift=0.4, mnoznik=1.24 + 0.10 * A.gladko(A.okno(t, ud, ws)), wejscie=(-50, 0, 0.3), wstrzas=[(ud, 12)])
    najazd(st, t, ws + 0.16, (690, 474), P_LALKI, m=1.72, dl=0.3)
    u = uk(st, t)
    scena_a(st, t, zaslony=(-60, 300, 1010, 1330))
    swieci(st, 640, 250, 1200, P_SC + 0.035, alpha=0.24, barwa=(0.92, 0.98, 1.0), sy=0.7)
    drg = math.exp(-5 * max(0, t - ud)) * math.sin(max(0, t - ud) * 38) if t > ud else 0.0
    PX = 858
    klad(st, "fotel prezesa", _fotel_f(), PX + 14, 640, P_LALKI - 0.006, w=256, rodzaj="mebel", rzad="lalki", blur=0)
    # szklanki na całym stole podskakują
    for i, sx_ in enumerate((60, 190, 322, 430, 1004, 1110, 1230)):
        hop = 34 * math.sin(math.pi * A.okno(t, ud + 0.02 * i, ud + 0.02 * i + 0.26)) + 9 * math.sin(math.pi * A.okno(t, ud + 0.02 * i + 0.26, ud + 0.02 * i + 0.42))
        klad(st, f"szklanka {i}", _szklanka(), sx_, 540 + 8 * (i % 2) - hop, P_BLAT + 0.0002, w=34, rot=9 * drg * (1 if i % 2 else -1), cien=(3, 5, 5, 0.35))
    # okładka z cyfrą
    OY_ = 584
    odb = t >= ud
    klad(st, "okładka na stole", _okladka_st(), x, OY_, P_BLAT + 0.0006, w=246, sy=0.98, rot=1.5 * (t < do), cien=(5, 7, 7, 0.4))
    klad(st, "cyfra IV", cyfra_rz("IV"), x + 2, OY_ - 20, P_BLAT + 0.0008, w=106, sy=0.62, rot=-3, cien=(3, 4, 4, 0.4))
    if t < do:
        for i in range(4):  # smugi za sunącą okładką
            st.line([(x - 150 - 26 * i, OY_ - 20 - 18 * i), (x - 230 - 40 * i, OY_ - 20 - 18 * i)], P_BLAT + 0.0009, width=2.4, color=(246, 232, 204), alpha=0.7)
    if odb:
        klad(st, "odcisk REJECTED", odcisk(w=300, seed=9, tlo=True), x + 46, OY_ - 24, P_BLAT + 0.0010, w=330, sy=0.66, anchor=(0.5, 0.5), rot=-4, cien=None)
        if t > ws + 0.34:
            u.napis("odcisk REJECTED", (0.06, 0.14, 0.94, 0.86), "REJECTED", oprocz=("prezes",))
    # prezes: patrzy na okładkę, na pieczątkę przed nosem, na krawat
    od = A.gladko(A.okno(t, sp, ud + 0.05))
    za = A.gladko(A.okno(t, ws, ws + 0.3))
    ku = A.gladko(A.okno(t, kr, kr + 0.3))
    H_ = 404

    def przod(s):
        a = (PX - 92, 566)
        g = s["punkt"](236, 300)
        c = (a[0] + (g[0] - a[0]) * od, a[1] + (g[1] - a[1]) * od)
        k = (KRX - 34, 486)
        return c[0] + (k[0] - c[0]) * ku, c[1] + (k[1] - c[1]) * ku
    KRX = 774
    R = u.lalka("prezes", "prezes", PX + 24 * od * (1 - za), H_, y=y_siedzi("prezes", H_, 602) - 14 * math.sin(math.pi * A.okno(t, ud, ud + 0.24)), flip=-1.0, siedzi=True, rece=RECE + 0.0016, lean=12 - 19 * od * (1 - za), przod=blisko(przod), tyl=blisko((PX + 88, 566), "tyl"), lokiec=("przod", "tyl"),
                mina=[(0, "neutral"), (sp, "strach"), (ws, "zdziwienie"), (kr + 0.05, "zlosc")], wejscie=False, kiwa=8 * (1 - od) - 9 * od * (1 - za) + 13 * za + 4 * math.sin(t * 3))
    # krawat leży szpicem na stole, więc pieczątka przybija i jego
    nx, ny = R["punkt"](158, 196)
    hx, hy = R["przod"]["dlon"]
    ex, ey = 768 + (hx - 30 - 768) * ku, 580 + (hy + 16 - 580) * ku
    dl_ = max(math.hypot(ex - nx, ey - ny), 158 * min(1.0, ku * 3))
    klad(st, "krawat", _krawat_l(slad=odb), nx, ny, P_LALKI + 0.0014 if not odb else P_LALKI + 0.0021, h=dl_ + 6, anchor=(0.5, 0.02), rot=math.degrees(math.atan2(ey - ny, ex - nx)) - 90, cien=(3, 5, 5, 0.4), z=0.02)
    # wielka pieczątka na sznurze
    if sp - 0.12 < t < ws + 0.7:
        dol = OY_ + 4
        if t < ud:
            y = -170 + (dol + 170) * A.okno(t, sp - 0.12, ud) ** 1.8
        elif t < ws:
            y = dol - 5 * abs(drg)
        else:
            y = dol - 900 * A.okno(t, ws, ws + 0.62) ** 1.7
        PXx = x + 12
        klad(st, "wielka pieczątka", _wielka_pieczec(), PXx, y, P_LALKI + 0.0060, w=316, rot=0.8 * drg + 2.0 * math.sin((t - ws) * 9) * (t > ws), cien=(12, 16, 16, 0.45))
        st.line([(PXx, y - 316 * 560 / 360 + 14), (PXx + 4, -420)], P_LALKI + 0.0059, width=6.0, color=(206, 178, 128), alpha=1.0)
    kurz(st, t, ud, x + 30, OY_ - 4, P_LALKI + 0.0068, sila=1.6, ile=12, seed=8)
    kreski(st, t, ud, x + 30, OY_ - 40, P_LALKI + 0.0070, r=196, ile=14, trwa=0.2)
    rampa(st)
    swiatlo(st, w, t, barwa=(0.99, 1.0, 1.03), dim=1.10)


# =====================================================================================================================
# WARIANT E — NAROŻNIK STOŁU, RÓŻOWY WIECZÓR, KONFETTI, LATO 1977 (fox_drugi)
# =====================================================================================================================
@KL.klocek
def _pusta_kartka(w=150, h=196, seed=1091, lezy=False):
    """Pusta kartka: stoi albo leży na blacie w skrócie."""
    if lezy:
        return KL.sklej(w, 74, [(KL.P([(16, 3), (w - 12, 3), (w - 3, 70), (3, 70)]), (252, 249, 240), dict(kind="gladki", edge=2, contrast=0.4))], seed)
    return KL.sklej(w, h, [(KL.R(3, 3, w - 3, h - 3), (252, 249, 240), dict(kind="gladki", edge=2, contrast=0.4))], seed)


@KL.klocek
def _konfetti(i=0, w=22, seed=1093):
    k = [(226, 84, 96), (244, 190, 84), (110, 184, 178), (246, 238, 214), (150, 110, 178), (236, 140, 90)][i % 6]
    return KL.sklej(w, w, [(KL.R(3, 6, w - 3, w - 6), k, dict(kind="gladki", edge=1)) if i % 2 else (KL.E(w / 2, w / 2, w / 2 - 4, w / 2 - 4), k, dict(kind="gladki", edge=1))], seed + i)


def cz_fox_drugi():
    an, ne = sl("fox_drugi", "another"), sl("fox_drugi", "needed")
    return dict(klaszcza=0.0, kartka=an - 0.10, staje=an + 0.62, nos=ne + 0.02)


def s_fox_drugi(st, w, t, T):
    """Zarząd klaszcze nad Lucasem w konfetti, po blacie wsuwa pustą kartkę; kartka wstaje i opiera mu się na nosie."""
    cz = cz_fox_drugi()
    ka, sta, no = cz["kartka"], cz["staje"], cz["nos"]
    kadr(st, t, T, "PO", na=(642, 424), ruch_="stoi", pf=P_LALKI, seed=39, drift=0.4, mnoznik=1.44 + 0.08 * A.gladko(A.okno(t, 0.4, no)), wejscie=(0, -30, 0.4))
    najazd(st, t, no + 0.02, (694, 436), P_LALKI, m=2.12, dl=0.3)
    u = uk(st, t)
    scena_a(st, t, zaslony=(150, 1130))
    swieci(st, 640, 260, 1100, P_SC + 0.035, alpha=0.26, barwa=(1.0, 0.70, 0.74), sy=0.7)
    kl = (1 - A.gladko(A.okno(t, sta - 0.25, sta)))  # oklaski cichną, kiedy kartka staje
    bije = abs(math.sin(t * 13)) * kl
    LX = 606
    # trzej panowie pochylają się nad Lucasem jak nad tortem
    for i, (nz, key, x, y, h_, fl) in enumerate((("zarząd 1", "zarzad1", 414, STOPY - 14, 408, 1.0), ("zarząd 2", "zarzad2", 712, STOPY - 74, 404, -1.0), ("prezes", "prezes", 872, STOPY - 12, 412, -1.0))):
        zagl = A.gladko(A.okno(t, no + 0.05, no + 0.4))
        cx_ = x + 78 * fl

        def rece(s, dy, fl=fl, i=i):
            b = s["punkt"](238, 292)
            return b[0] - fl * 0 , b[1] + dy * (34 * bije + 5)
        pcha = i == 0 and ka - 0.4 < t < sta + 0.3

        def przod(s, i=i, fl=fl):
            a = rece(s, -1)
            if i == 0:
                k = A.gladko(A.okno(t, ka - 0.35, ka)) * (1 - A.gladko(A.okno(t, sta + 0.05, sta + 0.4)))
                b = (max(350, min(556, KA_X - 66)), 546)
                return a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k
            return a
        KA_X = 330 + (742 - 330) * A.ruch(A.okno(t, ka, sta), 0.0, 0.02)
        u.lalka(nz, key, x, h_, y=y, flip=fl, rzad="za_meblem" if i == 1 else "lalki", glebia=-0.35 if i != 1 else 0, lean=(13 if i != 1 else 5) + 3 * math.sin(t * 6.5 + i) * kl + (5 if i == 2 else -3) * zagl * (i != 1), przod=blisko(przod), tyl=blisko(lambda s: rece(s, 1), "tyl"), mina=[(0, "radosc"), (no + 0.05, "neutral"), (no + 0.5, "radosc")], wejscie=False, kiwa=12 + 5 * bije + 5 * zagl)
    # kartka jedzie po blacie i staje na nosie
    wst = A.ruch(A.okno(t, no, no + 0.22), 0.0, 0.12)
    cof = A.gladko(A.okno(t, no + 0.05, no + 0.3))
    dr = 1.3 * math.sin(t * 30) * cof
    L = u.lalka("Lucas", "lucas77", LX - 12 * cof, 392, y=y_siedzi("lucas77", 392, 618), flip=1.0, siedzi=True, rece=RECE, lean=3 - 8 * cof, przod=blisko((LX + 96, 560)), tyl=blisko((LX + 44, 566), "tyl"), mina=[(0, "radosc"), (sta, "neutral"), (no, "zdziwienie")], wejscie=False, kiwa=6 * A.okno(t, ka, sta) * (1 - cof) - 5 * cof + dr)
    kapelusz_na(st, t, L, stempel_=True)
    if t > ka - 0.05 and wst <= 0.02:
        klad(st, "pusta kartka", _pusta_kartka(lezy=True), KA_X, 582, P_BLAT + 0.0010, w=150, cien=(4, 5, 5, 0.4))
    elif t > ka:
        nx, ny = L["punkt_g"](207, 132)
        k = min(1.0, wst)
        klad(st, "pusta kartka", _pusta_kartka(), 742 + (nx + 9 - 742) * k, 582 + (ny + 168 - 582) * k, L["p"] + 0.0034, w=138, sy=0.36 + 0.64 * k, anchor=(0.5 - 0.5 * k, 1.0), rot=4 * dr, cien=(6, 8, 8, 0.42))
        kreski(st, t, no + 0.2, nx + 6, ny, P_LALKI + 0.007, r=60, ile=9, trwa=0.2)
        if t > no + 0.4:
            u.widac("pusta kartka", 0.8, oprocz=("Lucas",)) if hasattr(u, "widac") else None
    # konfetti: sypie się, dopóki kartka nie stanie; potem ostatnie płatki opadają
    r = np.random.default_rng(39)
    for i in range(54):
        x, faza, v = r.uniform(170, 1110), r.uniform(0, 1), r.uniform(0.42, 0.7)
        n = math.floor(t * v + faza)
        q = (t * v + faza) % 1.0
        start = (n - faza) / v  # kiedy ten płatek wyleciał
        if start > sta - 0.1:
            continue
        y = 150 + 440 * q
        if y > 574:
            continue
        p_ = P_LALKI + 0.0075 if i % 3 == 0 and not 340 < x < 1000 else P_LALKI - 0.02
        klad(st, f"konfetti {i}", _konfetti(i), x + 26 * math.sin(q * 7 + i), y, p_, w=13 + 5 * (i % 3), anchor=(0.5, 0.5), rot=500 * q + 40 * i, sx=max(0.25, abs(math.cos(t * 6 + i))), cien=(2, 3, 3, 0.3))
    for i in range(20):  # to, co już leży na blacie
        klad(st, f"konfetti na stole {i}", _konfetti(i + 1), 250 + 780 * ((i * 0.618) % 1.0), 540 + 36 * ((i * 0.37) % 1.0), P_BLAT + 0.0003, w=14, sy=0.5, anchor=(0.5, 0.5), rot=60 * i, cien=(1, 2, 2, 0.3))
    rampa(st)
    swiatlo(st, w, t, barwa=(1.08, 0.94, 0.96), dim=1.08)
    odslona(st, t, 4)

