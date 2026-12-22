"""Gabinet wytwórni (`fox`): musztardowe zasłony od podłogi do sufitu, portrety bez twarzy, stół dłuższy niż scena.

Warianty w jednym pliku: A — stół w poprzek, słońce przez zasłony, 1973 (`ladd_tak`, `prawa_zabawki`), B — zmierzch i ciemność
(`fox_efekty`), C — zarząd na końcu stołu, błękit lodu, 1975 (`fox_stop`, `d_budzet`), D — prezes z bliska, 1977 (`fox_nie`),
E — narożnik stołu, różowy wieczór i konfetti (`fox_drugi`).
"""
from wspolne import *  # noqa: F401,F403
from wspolne import A, CX, GL, GL2, KL, P_BLAT, P_LALKI, POD_Y, RECE, STOPY, TLO, Image, ImageDraw, math, np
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

    def przod(szk):
        a = (640 + 250 * q0 - 0, BLAT_Y0 + 40 - 18 * math.sin(math.pi * q0))
        zz = A.gladko(A.okno(t, zm - 0.5, zm - 0.16))
        ud = A.okno(t, zm - 0.16, zm + 0.05)
        c = (668, BLAT_Y0 + 8)
        d = (592 - 0 * ud, BLAT_Y0 + 34)
        x, y = a[0] + (c[0] - a[0]) * zz, a[1] + (c[1] - a[1]) * zz
        x, y = x + (d[0] - x) * ud, y + (d[1] - y) * ud
        wr = A.gladko(A.okno(t, zm + 0.2, zm + 0.6))
        x, y = x + (700 - x) * wr, y + (BLAT_Y0 + 40 - y) * wr
        b = szk["bark_przod"]
        D, L = math.hypot(x - b[0], y - b[1]), sum(szk["L"]) - 2
        return b[0] + (x - b[0]) * min(1, L / D), b[1] + (y - b[1]) * min(1, L / D)
    q0 = A.tor(t, (0.0, 0.0), (0.55, 0.42), (0.66, 0.42), (1.25, 1.0))
    u.lalka("urzędnik Foxa", "urzednik3", UX, H_, y=y_siedzi("urzednik3", H_, 606), flip=1.0 if t < 1.5 else A.tor(t, (1.5, 1.0), (1.7, -1.0)), siedzi=True, rece=RECE, przod=przod, tyl=lambda s: (UX + 40 * (-1 if t < 1.6 else 1), BLAT_Y0 + 46),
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
