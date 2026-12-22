"""Ulica przed kinem (`kino`): szyld z żarówek w zbliżeniu (`kina32`) i cała ulica zza okna baru (`premiera_kolejka`); wariant B — 1999."""
from okladka import _okladka_nr
from ranczo import pusta_w
from wspolne import *  # noqa: F401,F403
from wspolne import A, CX, GL, GL2, KL, P_BLAT, P_LALKI, P_PRZOD, P_SC, POD_Y, RECE, STOPY, TLO, Image, ImageDraw, math, np

TURKUS, POMAR, GRANAT, ZAR = (31, 143, 147), (239, 138, 52), (35, 42, 77), (255, 217, 138)


# ------------------------------------------------------------------------------------------------ szyld z żarówkami
SZ_W, SZ_H = 900, 420  # arkusz szyldu


@KL.klocek
def _szyld_k(slad=True, w=SZ_W, h=SZ_H, seed=1701):
    """Daszek kina: pomarańczowa rama na żarówki, podświetlony panel z szynami, czarne litery; po numerze został jaśniejszy prostokąt."""
    im = KL.sklej(w, h, [(KL.R(3, 3, w - 3, h - 3), POMAR, dict(edge=3)), (KL.R(44, 44, w - 44, h - 44), GRANAT, GL2), (KL.R(54, 54, w - 54, h - 54), (250, 238, 206), dict(kind="gladki", contrast=0.5, edge=1))], seed)

    def rys(d):
        for y in (68, 206, 222, 352):
            d.line([(58, y), (w - 58, y)], fill=(178, 160, 126, 255), width=4)
        d.text((w / 2, 137), "STAR WARS", font=KL.font(118, 900), fill=(34, 32, 40, 255), anchor="mm")
        if slad:
            d.rectangle([w / 2 - 128, 232, w / 2 + 128, 344], fill=(255, 250, 236, 255), outline=(206, 188, 150, 255), width=3)
            for x, y in ((-116, 244), (116, 244), (-116, 332), (116, 332)):
                d.ellipse([w / 2 + x - 5, y - 5, w / 2 + x + 5, y + 5], fill=(120, 108, 92, 255))
    return KL.warstwa(im, rys)


@KL.klocek
def _zarowka(swieci_=True, d_=40):
    im = Image.new("RGBA", (d_, d_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = d_ / 2
    if swieci_:
        for i in range(8, 0, -1):
            d.ellipse([c - 9 - i, c - 9 - i, c + 9 + i, c + 9 + i], fill=ZAR + (int(20 + 12 * (8 - i)),))
        d.ellipse([c - 10, c - 10, c + 10, c + 10], fill=(255, 244, 206, 255))
    else:
        d.ellipse([c - 10, c - 10, c + 10, c + 10], fill=(126, 88, 56, 255), outline=(86, 58, 40, 255), width=2)
        d.ellipse([c - 5, c - 6, c, c - 1], fill=(170, 130, 94, 255))
    return im


def _obwod(n_x=22, n_y=9, w=SZ_W, h=SZ_H):
    """Środki żarówek na ramie szyldu, po kolei dookoła."""
    a = [(24 + (w - 48) * i / n_x, 24) for i in range(n_x)] + [(w - 24, 24 + (h - 48) * i / n_y) for i in range(n_y)]
    return a + [(w - x, h - y) for x, y in a]


CYFRY_7 = {"3": ("11110", "00001", "00001", "01110", "00001", "00001", "11110"), "2": ("01110", "10001", "00001", "00110", "01000", "10000", "11111")}


def szyld_kina(st, t, x, y, p, w, gasnie=None, zapala=None, slad=True, co=1, biegna=True):
    """Szyld ze środkiem górnego brzegu w (x, y); żarówki biegną, od `gasnie` gasną kaskadą, od `zapala` świeci samo 32."""
    k = w / SZ_W
    u = uk(st, t)
    with u.obiekt("szyld kina", "dekoracja", p=p):
        st.put(KL.spr(f"szyld kina {slad}", _szyld_k(slad), rim=0, crop=False, pad=0), x, y, p, w=w, anchor=(0.5, 0.0), shadow=(10, 14, 16, 0.45), blur=0)
        ob = _obwod()[::co]
        for i, (bx, by) in enumerate(ob):
            on = (i - int(t * 11)) % 3 != 0 if biegna else True
            if gasnie is not None and t > gasnie + 0.32 * i / len(ob):
                on = False
            st.put(KL.spr(f"żarówka {on}", _zarowka(on), rim=0, crop=False, pad=0), x + (bx - SZ_W / 2) * k, y + by * k, p + 0.0002, w=40 * k * (1.25 if co > 1 else 1.0), anchor=(0.5, 0.5), shadow=None, blur=0)
        if zapala is not None and t > gasnie:
            sciemn = A.gladko(A.okno(t, gasnie, gasnie + 0.3))
            st.put(KL.spr("cień szyldu", _cien_sz(), rim=0, crop=False, pad=0), x, y, p + 0.0001, w=w, anchor=(0.5, 0.0), alpha=0.72 * sciemn, shadow=None, blur=0)
            for j, c in enumerate("32"):
                for r_, wiersz in enumerate(CYFRY_7[c]):
                    for q, bit in enumerate(wiersz):
                        on = bit == "1" and t > zapala + 0.012 * (r_ * 2 + q + 5 * j)
                        if bit == "1":
                            st.put(KL.spr(f"żarówka {on}", _zarowka(on), rim=0, crop=False, pad=0), x + (-86 + 104 * j + q * 17) * k, y + (238 + 16.5 * r_) * k, p + 0.0003, w=25 * k, anchor=(0.5, 0.5), shadow=None, blur=0)


@KL.klocek
def _cien_sz(w=SZ_W, h=SZ_H):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).rectangle([44, 44, w - 44, h - 44], fill=(26, 28, 56, 255))
    return im


# ------------------------------------------------------------------------------------------------ szyld z bliska (kina32)
@KL.klocek
def _sciana_k(w=2300, h=1000, seed=1705):
    """Turkusowa fasada kina: pionowe żebra art déco, gzyms, wieczorne niebo z boków."""
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), GRANAT, TLO), (KL.R(560, 60, w - 560, h), TURKUS, dict(TLO, edge=3))] + [(KL.R(x, 60, x + 22, h), KL.sh(TURKUS, 1.22 if (x // 74) % 2 else 0.82), GL2) for x in range(596, w - 580, 74)] + [(KL.R(540, 40, w - 540, 74), POMAR, GL2)], seed)
    return im


@KL.klocek
def _drabina(w=150, h=560, seed=1707):
    k = (196, 160, 108)
    return KL.sklej(w, h, [(KL.R(22, y, w - 22, y + 13), KL.sh(k, 0.9), GL) for y in range(34, h - 20, 62)] + [(KL.P([(26, 3), (42, 3), (22, h - 3), (4, h - 3)]), k, GL2), (KL.P([(w - 42, 3), (w - 26, 3), (w - 4, h - 3), (w - 22, h - 3)]), k, GL2)], seed)


@KL.klocek
def _dmuch(w=120, h=50):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i, (y, dl) in enumerate(((10, 0.75), (24, 1.0), (38, 0.7))):
        d.line([(w - 8, y), (w - 8 - (w - 20) * dl, y + (i - 1) * 6)], fill=(255, 252, 240, 235), width=5)
        d.arc([w - 8 - (w - 20) * dl - 2, y + (i - 1) * 6 - 12, w - 8 - (w - 20) * dl + 12, y + (i - 1) * 6 + 1], 90, 300, fill=(255, 252, 240, 235), width=4)
    return im


def cz_kina32():
    no, th = sl("kina32", "no"), sl("kina32", "thirty")
    return dict(zawieszka=0.10, dmucha=no - 0.02, przeciera=no + 0.62, gasnie=th - 0.10, zapala=th + 0.18)


def s_kina32(st, w, t, T):
    """Żarówki biegną dookoła szyldu, a w środku pusty prostokąt; bileter dmucha i przeciera; żarówki gasną i zostaje małe 32."""
    cz = cz_kina32()
    dm, pr, ga, za = cz["dmucha"], cz["przeciera"], cz["gasnie"], cz["zapala"]
    j = A.gladko(A.okno(t, 0.0, dm - 0.2))
    kadr(st, t, T, "PO", na=(604 + 56 * j, 318 + 44 * j), ruch_="stoi", pf=P_LALKI, seed=37, drift=0.4, mnoznik=1.44 - 0.16 * j + 0.08 * A.gladko(A.okno(t, dm, ga)), wejscie=(-60, 0, 0.35))
    najazd(st, t, za - 0.10, (640, 352), P_LALKI, m=1.52, dl=0.3)
    u = uk(st, t)
    tlo(st, _sciana_k(), y0=-300, p=P_SC)
    SX, SY, SW = 640, 150, 780
    k = SW / SZ_W
    P_S = P_LALKI - 0.010
    szyld_kina(st, t, SX, SY, P_S, SW, gasnie=ga, zapala=za)
    sw = 1 - 0.85 * A.okno(t, ga, ga + 0.35)
    swieci(st, SX, SY + 180, 1150, P_S + 0.0006, alpha=0.20 * sw + 0.02 * math.sin(t * 23) * sw, barwa=(1.0, 0.86, 0.56), sy=0.6)
    if t < dm + 0.8:
        u.napis("szyld kina", (0.10, 0.17, 0.90, 0.47), "STAR WARS", oprocz=("bileter",)) if t > 1.6 else None
    if t > za + 0.45:
        u.napis("szyld kina", (0.37, 0.55, 0.63, 0.83), "32", oprocz=("bileter",))
        swieci(st, SX, SY + 292 * k, 330, P_S + 0.0008, alpha=0.34, barwa=(1.0, 0.86, 0.56))
    podpis(st, t, "MAY 25, 1977", 402, 404, t0=cz["zawieszka"], trwanie=T)
    # bileter na drabinie: dmucha na puste miejsce, przeciera rękawem, patrzy na 32
    BX = 902
    klad(st, "drabina", _drabina(), BX + 6, 905, P_LALKI - 0.003, w=158, rodzaj="mebel", rzad="lalki", rot=-1.2)
    na = A.puls(t, dm - 0.42, 0.36, 0.02, 0.16)  # nabiera powietrza
    dmu = A.puls(t, dm, 0.08, 0.34, 0.2)
    wyc = A.okno(t, pr - 0.18, pr) * (1 - A.gladko(A.okno(t, ga - 0.1, ga + 0.25)))
    sx = SX + 40 + 74 * math.cos((t - pr) * 7.5) if t > pr else SX + 114
    cy = SY + 288 * k

    def przod(s):
        g = (BX - 60, 502)
        q = (max(s["bark_przod"][0] - 180, sx), cy + 10 * math.sin((t - pr) * 15)) if "bark_przod" in s else (sx, cy)
        return g[0] + (q[0] - g[0]) * wyc, g[1] + (q[1] - g[1]) * wyc
    chw = A.gladko(A.okno(t, za - 0.05, za + 0.25))
    B = u.lalka("bileter", "bileter", BX - 34 * dmu - 40 * wyc + 10 * chw, 400, y=736, flip=-1.0, lean=-5 * na + 12 * dmu + 9 * wyc - 6 * chw, przod=blisko(przod), tyl=blisko((BX + 52, 544), "tyl"), mina=[(0, "neutral"), (dm - 0.4, "zdziwienie"), (pr, "radosc"), (ga, "strach"), (za + 0.2, "zdziwienie")], wejscie=False, kiwa=-6 * na + 8 * dmu + 4 * wyc + 5 * chw + 3 * math.sin(t * 2.4) * (t < dm - 0.4))
    if t > pr - 0.2 and wyc > 0.05:
        hx, hy = B["przod"]["dlon"]
        for i in range(3):
            kurz(st, t, pr + 0.42 * i, hx, hy, P_LALKI + 0.004, sila=0.5, ile=4, seed=21 + i)
    if dmu > 0.02:
        ux, uy = B["punkt_g"](196, 146)
        klad(st, "dmuchnięcie", _dmuch(), ux - 8, uy + 4, P_LALKI + 0.003, w=120 * (0.5 + 0.5 * dmu), anchor=(1.0, 0.5), rot=-24, alpha=min(1.0, dmu * 1.4), cien=None)
        for i in range(9):  # kurz z pustego miejsca
            q = A.okno(t, dm + 0.03 * i, dm + 0.5 + 0.03 * i)
            if 0 < q < 1:
                klad(st, f"pyłek {i}", _pylek(), SX + 90 - 170 * q - 14 * i, cy - 34 + 9 * i - 60 * q * (i % 3 - 0.6), P_LALKI + 0.0025, w=13 + 7 * (i % 3), anchor=(0.5, 0.5), alpha=0.9 * (1 - q), cien=None)
    rampa(st)
    swiatlo(st, w, t, barwa=(1.02 - 0.08 * (1 - sw), 0.98, 0.98 + 0.12 * (1 - sw)), dim=1.06 - 0.16 * (1 - sw))


@KL.klocek
def _pylek(d_=24):
    im = Image.new("RGBA", (d_, d_), (0, 0, 0, 0))
    ImageDraw.Draw(im).ellipse([2, 3, d_ - 3, d_ - 5], fill=(196, 180, 150, 235))
    return im


# ------------------------------------------------------------------------------------------------ cała ulica zza okna baru (premiera_kolejka)
UL_Y = 486  # chodnik: stopy kolejki
KL_X0, KL_X1 = 330, 950  # rogi kina


@KL.klocek
def _niebo_k(w=2300, h=1000, seed=1711):
    """Upalny wieczór: pasy granatu i pomarańczu, sąsiednie domy w głębi bocznych ulic."""
    r = np.random.default_rng(seed)
    par = []
    for x0 in (470, 652, 1466, 1648, 1830):
        hh = int(r.uniform(300, 420))
        k = [(96, 74, 92), (112, 86, 84), (80, 72, 104)][x0 % 3]
        par.append((KL.R(x0, 786 - hh, x0 + 190, 1000), k, GL2))
        par += [(KL.R(x0 + 24 + 52 * i, 812 - hh + 62 * j, x0 + 52 + 52 * i, 848 - hh + 62 * j), (250, 206, 122) if r.random() < 0.6 else KL.sh(k, 0.7), GL) for i in range(3) for j in range(int(hh / 62) - 1)]
    im = KL.niebo(w, h, "zmierzch", gwiazdy=False).copy()
    im.alpha_composite(KL.sklej(w, h, par, seed))
    return im


@KL.klocek
def _kino_f(w=640, h=440, seed=1713):
    """Fasada kina od rogu do rogu: turkus, żebra, gabloty z pustymi plakatami, wejście pod daszkiem."""
    par = [(KL.R(4, 34, w - 4, h), TURKUS, dict(edge=3)), (KL.R(0, 14, w, 42), POMAR, GL2)] + [(KL.R(x, 44, x + 12, h - 130), KL.sh(TURKUS, 1.22 if (x // 46) % 2 else 0.82), GL) for x in range(22, w - 20, 46)]
    par += [(KL.R(4, h - 134, w - 4, h), KL.sh(TURKUS, 0.72), GL2)]
    for x in (40, 128, w - 206, w - 118):
        par += [(KL.R(x, h - 112, x + 74, h - 20), (240, 206, 120), GL2), (KL.R(x + 7, h - 105, x + 67, h - 27), [(150, 70, 74), (72, 96, 130), (196, 140, 66), (92, 120, 88)][x % 4], GL)]
    for x in (w / 2 - 104, w / 2 - 50, w / 2 + 4, w / 2 + 58):
        par += [(KL.R(x, h - 118, x + 46, h - 2), (250, 214, 134), GL2), (KL.R(x + 6, h - 110, x + 40, h - 10), (255, 236, 180), GL)]
    return KL.sklej(w, h, par, seed)


@KL.klocek
def _bar(w=2300, h=1000, seed=1715):
    """Bar od środka: boazeria, wielkie okno wycięte, parapet, neonowa rurka dookoła szyby."""
    k = (150, 62, 54)
    x0, y0, x1, y1 = BO
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), k, TLO), (KL.R(0, y1 + 300 + 40, w, h), KL.sh((104, 66, 46), 1.0), dict(TLO, edge=2))] + [(KL.R(x, y1 + 300 + 56, x + 92, h), KL.sh((104, 66, 46), 1.18), GL) for x in range(10, w, 110)]
                  + [(KL.R(x0 + 510 - 24, y0 + 300 - 24, x1 + 510 + 24, y1 + 300 + 24), (232, 214, 176), GL2), (KL.R(x0 + 510 - 40, y1 + 300 + 14, x1 + 510 + 40, y1 + 300 + 40), (206, 178, 130), GL2)], seed)
    return KL.wytnij(im, [(x0 + 510, y0 + 300, x1 + 510, y1 + 300)])


BO = (140, 96, 1090, 540)  # okno baru


@KL.klocek
def _szyba(w=950, h=444):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for x, sz in ((90, 60), (190, 22), (620, 80)):
        d.polygon([(x + 150, 0), (x + 150 + sz, 0), (x + sz - 40, h), (x - 40, h)], fill=(255, 255, 255, 26))
    return im


@KL.klocek
def _stolik(w=300, h=190, seed=1717):
    """Stolik barowy: chromowany brzeg, noga, na blacie nic (rzeczy osobno)."""
    m = (196, 200, 204)
    return KL.sklej(w, h, [(KL.R(w / 2 - 12, 26, w / 2 + 12, h - 14), KL.sh(m, 0.8), GL2), (KL.E(w / 2, h - 11, 74, 9), KL.sh(m, 0.7), GL2), (KL.R(3, 3, w - 3, 24), (236, 226, 204), dict(edge=2)), (KL.R(3, 18, w - 3, 30), m, GL)], seed)


@KL.klocek
def _burger(kes=0, w=92, h=72, seed=1719):
    b = (214, 150, 74)
    im = KL.sklej(w, h, [(KL.M(KL.E(w / 2, 32, w / 2 - 4, 27), KL.R(0, 32, w, 34)), b, dict(edge=2, shade=0.2)), (KL.R(4, 33, w - 4, 42), (96, 156, 70), GL), (KL.R(7, 40, w - 7, 53), (96, 52, 38), GL), (KL.R(6, 51, w - 6, 66), KL.sh(b, 0.94), GL2)], seed)
    d = ImageDraw.Draw(im)
    for x, y in ((30, 16), (46, 12), (60, 18), (40, 24)):
        d.ellipse([x, y, x + 6, y + 4], fill=(252, 236, 196, 255))
    for i in range(kes):
        for y in (14, 32, 50):
            d.ellipse([w - 20 - 16 * i, y - 12, w + 12 - 16 * i, y + 13], fill=(0, 0, 0, 0))
    return im


@KL.klocek
def _butelki(w=120, h=80, seed=1721):
    """Ketchup, musztarda i serwetnik."""
    return KL.sklej(w, h, [(KL.P([(14, 26), (34, 26), (38, h - 3), (10, h - 3)]), (190, 44, 40), GL2), (KL.P([(20, 6), (28, 6), (32, 27), (16, 27)]), (236, 230, 214), GL), (KL.P([(46, 32), (64, 32), (68, h - 3), (42, h - 3)]), (232, 176, 48), GL2), (KL.P([(52, 14), (58, 14), (62, 33), (48, 33)]), (236, 230, 214), GL), (KL.R(76, 40, 116, h - 3), (176, 182, 188), GL2), (KL.R(82, 28, 110, 44), (250, 248, 240), GL)], seed)


KOLEJKA = ("widz1", "widz2", "widz3", "widz4", "widz5")


def cz_premiera_kolejka():
    bl, fo = sl("premiera_kolejka", "block"), sl("premiera_kolejka", "forgotten")
    kk = koniec_kw("premiera_kolejka")
    return dict(wychodzi=bl - 0.05, odjazd=fo - 0.62, bar=fo - 0.02, wchodzi=kk - 1.25, bierze=kk - 0.22, oglada=kk + 0.12)


def s_premiera_kolejka(st, w, t, T):
    """Kolejka znika za jednym rogiem kina i wychodzi zza drugiego; odjazd: patrzymy z baru, gdzie Lucas je hamburgera tyłem do okna."""
    cz = cz_premiera_kolejka()
    wy, od, br, og = cz["wychodzi"], cz["odjazd"], cz["bierze"], cz["oglada"]
    o = A.ruch(A.okno(t, od, od + 0.75), 0.0, 0.02)
    lewo = A.gladko(A.okno(t, wy - 0.25, wy + 0.35))
    cx, cy, m = 720 - 150 * lewo, 340 + 26 * lewo, 1.84 - 0.24 * lewo
    kadr(st, t, T, "PO", na=(cx + (640 - cx) * o, cy + (400 - cy) * o), ruch_="stoi", pf=P_LALKI, seed=38, drift=0.4, mnoznik=m + (1.13 - m) * o, wejscie=(0, -40, 0.35))
    u = uk(st, t)
    tlo(st, _niebo_k(), y0=-300, p=0.60)
    with u.obiekt("ulica", "dekoracja", p=0.62):
        st.put(KL.spr("ulica", _ulica_k(), rim=0, crop=False, pad=0), CX, UL_Y - 30, 0.62, w=2300, anchor=(0.5, 0.0), shadow=None)
    PF = 0.660
    # kolejka: za rogiem idzie za fasadą, więc ludzie za rogami są na planie dalszym niż kino
    kr = 52.0
    glowa = 706.0
    ludzie = []
    for i in range(6):  # stoją od drzwi w prawo, do rogu
        ludzie.append((glowa + kr * i, "stoi", i))
    for i in range(3):  # spóźnieni biegną na koniec i znikają za rogiem
        x = 470 + 150 * i + 330 * t - 60 * i
        if x < KL_X1 + 150:
            ludzie.append((x, "biegnie", 6 + i))
    for i in range(5):  # koniec kolejki wychodzi zza lewego rogu i staje za jej początkiem
        x = min(KL_X0 - 60 - kr * i + 300 * max(0, t - wy + 0.18), 642 - kr * i)
        if t > wy - 0.2:
            ludzie.append((x, "biegnie" if x < 642 - kr * i - 1 else "stoi", 10 + i))
    klad(st, "kino", _kino_f(), (KL_X0 + KL_X1) / 2, UL_Y - 6, PF, w=KL_X1 - KL_X0, rodzaj="dekoracja", cien=(10, 8, 14, 0.4))
    szyld_kina(st, t, 640, 146, PF + 0.004, 330, co=2)
    swieci(st, 640, 210, 620, PF + 0.005, alpha=0.24 + 0.03 * math.sin(t * 21), barwa=(1.0, 0.86, 0.56), sy=0.7)
    if od - 1.4 < t < od:
        u.napis("szyld kina", (0.10, 0.17, 0.90, 0.47), "STAR WARS")
    for x, stan, i in sorted(ludzie, key=lambda q: q[2]):
        za_rogiem = x > KL_X1 + 8 or x < KL_X0 - 8
        bieg = stan == "biegnie"
        hh = 122 + (i * 37) % 13
        u.lalka(f"widz {i + 1}", KOLEJKA[(i * 2 + i // 5) % 5], x, hh, y=UL_Y + 8 + (i * 5) % 7 if not za_rogiem else UL_Y - 2, flip=1.0 if not (stan == "stoi" and i < 6) else -1.0, hop=(5 if bieg else 1.2 * (1 + math.sin(t * 5 + i))), lean=9 * bieg, rzad="podloga" if za_rogiem else "przy_scianie", przod=12 + 26 * bieg * math.sin(t * 16 + i), tyl=10 - 26 * bieg * math.sin(t * 16 + i),
                mina=[(0, "radosc" if i % 3 else "neutral"), (wy + 0.4, "zdziwienie" if i < 2 else "radosc")], wejscie=False, kiwa=5 * math.sin(t * 2.3 + i * 1.7), twarz_zakryta=True)
    # wnętrze baru: okno, stolik, Lucas plecami do ulicy
    PW = P_LALKI - 0.022
    with u.obiekt("ściana baru", "dekoracja", p=PW):
        st.put(KL.spr("ściana baru", _bar(), rim=0, crop=False, pad=0), CX, -300, PW, w=2300, anchor=(0.5, 0.0), shadow=None, blur=0)
        st.put(KL.spr("szyba", _szyba(), rim=0, crop=False, pad=0), (BO[0] + BO[2]) / 2, BO[1], PW - 0.0005, w=BO[2] - BO[0], anchor=(0.5, 0.0), shadow=None, blur=0)
    lampa(st, t, 960, KL.lampa("klosz", (196, 70, 52)), h=110, seed=5, w_swiatla=420, alpha=0.22) if t > od else None
    DY = 340 * (1 - o)  # wnętrze baru wjeżdża od dołu razem z odjazdem kamery
    LX, H_ = 912, 372
    SIED = 616 + DY
    kz = A.ruch(A.okno(t, br, br + 0.42), 0.04, 0.0)
    KRX = LX - 20 - 330 * kz
    if t > od - 0.05:
        klad(st, "krzesło", krzeslo_giete(h=204), KRX, 712 + DY - 40 * A.puls(t, br, 0.14, 0.2, 0.4), P_LALKI - 0.0016, h=204, rodzaj="mebel", rot=-12 * A.okno(t, br, br + 0.15))
    # gość, który bierze krzesło (usiądzie na nim w kolejce)
    wch = cz["wchodzi"]
    if t > wch - 0.05:
        g = A.chod(t, (wch, -10), (br - 0.12, LX - 156), (br + 0.10, LX - 156), (br + 1.0, 150))
        s = u.lalka("gość z baru", "barman", g["x"], 380, y=STOPY + 2, flip=1.0 if t < br + 0.10 else -1.0, hop=g["hop"], lean=g["lean"] + 6 * A.puls(t, br - 0.12, 0.12, 0.06, 0.2), przod=blisko((KRX - 40, 570)) if t < br + 0.10 else 14, tyl=14 if t < br + 0.10 else blisko((KRX - 38, 570), "tyl"), mina=[(0, "radosc")], wejscie=False, kiwa=4)
    bez = A.okno(t, br + 0.1, br + 0.3)
    dr = 2.2 * math.sin(t * 34) * bez
    kes = [cz["bar"] + 0.55, cz["bar"] + 1.45]
    zje = max(A.puls(t, q, 0.26, 0.12, 0.26) for q in kes)
    nk = sum(t > q + 0.3 for q in kes)
    obr = A.gladko(A.okno(t, og, og + 0.16))
    fl = 1.0 if t < og + 0.06 else -1.0
    STX = 1072
    BL = 582 + DY
    if t > od - 0.05:
        klad(st, "stolik", _stolik(), STX, 712 + DY, P_LALKI + 0.0002, w=230, sy=0.9, rodzaj="mebel", rzad="lalki")
        klad(st, "butelki", _butelki(), STX + 58, BL - 5, P_LALKI + 0.0004, w=88)

        def przod(s):
            a = (LX + 84, BL - 26)
            b = s["punkt"](204, 172)
            b = (b[0] + 16, b[1] + 14)
            return a[0] + (b[0] - a[0]) * zje, a[1] + (b[1] - a[1]) * zje
        L = u.lalka("Lucas", "lucas77", LX + dr, H_, y=y_siedzi("lucas77", H_, SIED) + 6 * bez, flip=fl, siedzi=True, nogi=STOPY + DY, lean=(3 + 6 * zje) * (1 - obr) - 4 * obr, przod=blisko(przod) if fl > 0 else blisko(lambda s: s["punkt"](214, 300)), tyl=blisko((LX + 74, BL - 10), "tyl") if fl > 0 else 20, rece=RECE + 0.0006, mina=[(0, "radosc"), (br + 0.06, "zdziwienie"), (og, "strach")], wejscie=False, kiwa=7 * zje + 4 * math.sin(t * 11) * (zje < 0.2) * (t > kes[0]) * (t < br))
        kapelusz_na(st, t, L, stempel_=True)
        hx, hy = L["przod"]["dlon"]
        klad(st, "hamburger", _burger(nk), hx + 8 * fl, hy + 4, L["p"] + 0.0030, w=60, anchor=(0.5, 0.5), sx=-fl, rot=-10 * zje, z=0.08, cien=(3, 5, 5, 0.4))
    kreski(st, t, br + 0.04, LX - 40, 640, P_LALKI + 0.006, r=70, ile=8, trwa=0.18)
    rampa(st)
    swiatlo(st, w, t, barwa=(1.05, 0.99, 0.96), dim=1.06)
    zaslona(st, t, T, 4)


@KL.klocek
def _ulica_k(w=2300, h=420, seed=1723):
    return KL.ulica(w, h, chodnik=0.34, asfalt=(74, 66, 84), plyty=(206, 178, 152), kraweznik=(226, 204, 176), linie="pasy")


# =====================================================================================================================
# WARIANT B — MAJ 1999, NOC: NAMIOTY, LATARKI, LINA Z DACHU (jeden_1999)
# =====================================================================================================================
NOC9, MALACH, FUKS, LATAR = (22, 32, 63), (47, 143, 122), (193, 74, 125), (255, 224, 138)


@KL.klocek
def _kino_b(w=960, h=520, seed=1731):
    """Ta sama fasada po przebudowie, nocą i z dołu: szeroki gzyms dachu, żebra, gabloty."""
    k = KL.mix(TURKUS, NOC9, 0.42)
    par = [(KL.R(10, 40, w - 10, h), k, dict(edge=3)), (KL.R(0, 14, w, 48), KL.sh(POMAR, 0.72), dict(edge=2)), (KL.R(20, 2, w - 20, 18), KL.sh(POMAR, 0.55), GL2)] + [(KL.R(x, 50, x + 16, h - 190), KL.sh(k, 1.25 if (x // 60) % 2 else 0.8), GL) for x in range(34, w - 30, 60)]
    par += [(KL.R(10, h - 196, w - 10, h), KL.sh(k, 0.7), GL2)]
    for x in (40, 170, w - 270, w - 140):
        par += [(KL.R(x, h - 170, x + 100, h - 36), (216, 180, 104), GL2), (KL.R(x + 9, h - 161, x + 91, h - 45), [(110, 58, 74), (62, 84, 124), (150, 110, 66), (72, 98, 84)][(x // 10) % 4], GL)]
    for x in (w / 2 - 128, w / 2 - 62, w / 2 + 4, w / 2 + 70):
        par += [(KL.R(x, h - 178, x + 58, h - 2), (190, 152, 92), GL2), (KL.R(x + 7, h - 168, x + 51, h - 12), (96, 88, 104), GL)]
    return KL.sklej(w, h, par, seed)


@KL.klocek
def _szyld_b(w=520, h=128, seed=1733):
    """Podświetlony panel nad wejściem: MAY 1999."""
    im = KL.sklej(w, h, [(KL.R(3, 3, w - 3, h - 3), KL.sh(POMAR, 0.8), dict(edge=3)), (KL.R(24, 22, w - 24, h - 22), (252, 238, 204), dict(kind="gladki", contrast=0.5, edge=1))], seed)

    def rys(d):
        for y in (32, h - 32):
            d.line([(28, y), (w - 28, y)], fill=(178, 160, 126, 255), width=3)
        d.text((w / 2, h / 2), "MAY 1999", font=KL.font(66, 900), fill=(34, 32, 40, 255), anchor="mm")
    return KL.warstwa(im, rys)


@KL.klocek
def _namiot(kol=0, w=290, h=190, seed=1735):
    k = [MALACH, FUKS, (226, 150, 62), (92, 112, 178)][kol]
    return KL.sklej(w, h, [(KL.P([(6, h - 4), (w * 0.42, 6), (w - 6, h - 4)]), k, dict(edge=3, shade=0.15)), (KL.P([(w * 0.42, 6), (w * 0.58, 20), (w - 6, h - 4), (w * 0.72, h - 4)]), KL.sh(k, 0.78), GL2), (KL.P([(w * 0.22, h - 4), (w * 0.42, h * 0.26), (w * 0.60, h - 4)]), KL.sh(k, 0.42), GL2), (KL.P([(w * 0.42, h * 0.26), (w * 0.60, h - 4), (w * 0.68, h - 4), (w * 0.47, h * 0.24)]), KL.sh(k, 1.2), GL2)], seed + kol)


@KL.klocek
def _latarka(w=62, h=26, seed=1737):
    return KL.sklej(w, h, [(KL.R(3, 8, 42, 19), (62, 64, 74), GL2), (KL.P([(40, 7), (56, 2), (56, 24), (40, 19)]), (92, 96, 108), GL2), (KL.R(54, 3, 60, 23), (255, 240, 186), GL)], seed)


@KL.klocek
def _snop_l(w=520, h=150):
    """Snop latarki: wąski początek z lewej, miękkie brzegi, gaśnie ku końcowi."""
    x = np.linspace(0, 1, w)[None, :]
    y = np.abs(np.linspace(-1, 1, h))[:, None]
    pol = 0.10 + 0.86 * x
    a = np.clip((pol - y) / (0.30 * pol + 0.02), 0, 1) * (1 - 0.55 * x) * np.clip(x / 0.02, 0, 1) * np.clip((1 - x) / 0.10, 0, 1)
    im = np.zeros((h, w, 4), np.uint8)
    im[..., :3] = LATAR
    im[..., 3] = (a * 150).astype(np.uint8)
    return Image.fromarray(im, "RGBA")


def cz_jeden_1999():
    ep, op = sl("jeden_1999", "Episode"), sl("jeden_1999", "opens")
    kk = koniec_kw("jeden_1999")
    return dict(lina=0.05, rusza=ep - 0.10, staje=ep + 0.82, otwarte=op, chodnik=kk + 0.22, gasna=[kk + 0.30 + 0.09 * i for i in range(6)])


FANI = (("widz3", 214, 262, 1.0), ("widz1", 356, 250, 1.0), ("widz4", 474, 244, 1.0), ("widz2", 818, 246, -1.0), ("widz5", 934, 262, -1.0), ("studentka", 1070, 254, -1.0))


def s_jeden_1999(st, w, t, T):
    """Noc przed kinem: latarki błądzą po namiotach, z dachu zjeżdża na linie okładka EPISODE ONE, wszystkie snopy spotykają się na napisie."""
    cz = cz_jeden_1999()
    ru, sta, otw, cho, ga = cz["rusza"], cz["staje"], cz["otwarte"], cz["chodnik"], cz["gasna"]
    e = A.gladko(A.okno(t, 0.2, sta + 0.3))
    kadr(st, t, T, "PO", na=(640, A.tor(t, (0, 398), (otw, 372), (cho - 0.2, 372), (cho + 0.12, 402))), ruch_="stoi", pf=P_LALKI, seed=60, drift=0.4, mnoznik=1.03 + 0.17 * e, wejscie=(0, 26, 0.35), wstrzas=[(cho, 4)])
    u = uk(st, t)
    tlo(st, KL.niebo(2300, 1000, "noc", gwiazdy=True), y0=-300, p=0.40)
    GX, GDACH = 640, 176
    klad(st, "kino nocą", _kino_b(), GX, GDACH + 492, P_SC + 0.02, w=960, rodzaj="dekoracja", cien=(10, 8, 16, 0.5), blur=0)
    with u.obiekt("ulica nocą", "dekoracja", p=P.droga):
        st.put(KL.spr("ulica nocą", KL.ulica(2300, 260, chodnik=0.62, asfalt=(38, 42, 66), plyty=(104, 104, 128), kraweznik=(140, 136, 150), linie="pasy", seed=1739), rim=0, crop=False, pad=0), CX, 588, P.droga, w=2300, anchor=(0.5, 0.0), shadow=None)
    # trzy okładki na dachu: pierwsza zjedzie, dwie puste zostają
    for i, x in enumerate((476, 804)):
        klad(st, f"pusta okładka na dachu {i + 1}", pusta_w("okladka", 1, seed=3062 + i), x, GDACH + 14, P_SC + 0.018, w=126, rodzaj="mebel", rot=(-5, 6)[i] + 0.8 * math.sin(t * 1.4 + i), blur=0)
    klad(st, "szyld MAY 1999", _szyld_b(), GX, 508, P_SC + 0.034, w=404, rodzaj="mebel", rzad="przy_scianie", blur=0, cien=(6, 9, 12, 0.5))
    swieci(st, GX, 460, 620, P_SC + 0.036, alpha=0.22 + 0.02 * math.sin(t * 19), barwa=(1.0, 0.84, 0.54), sy=0.55)
    if 0.35 < t < sta - 0.5:
        u.napis("szyld MAY 1999", (0.10, 0.22, 0.90, 0.78), "MAY 1999")
    # okładka na linie: szarpnięcie, zjazd przed szyld, na końcu na chodnik
    q = A.ruch(A.okno(t, ru, sta), 0.03, 0.05)
    q2 = A.okno(t, cho - 0.24, cho) ** 1.7
    CW, CH = 172, 172 * 820 / 640
    GORA9, SRODEK, DOL = GDACH + 26, 400, 714
    y = GORA9 + (SRODEK - GORA9) * q + (DOL - SRODEK) * q2
    if t < ru:
        y += 3 * abs(math.sin(t * 6)) * A.okno(t, 0.5, ru)
    if t > cho:
        y -= 10 * math.exp(-8 * (t - cho)) * abs(math.sin((t - cho) * 20))
    przed = A.okno(t, ru - 0.02, ru + 0.05)
    PO = P_SC + 0.018 if przed < 0.5 else P_LALKI - 0.045
    rt = 4.0 * math.sin((t - ru) * 5.2) * math.exp(-1.1 * max(0, t - ru)) * (t > ru) * (1 - q2)
    LINA = GDACH - 74
    with u.obiekt("lina z dachu", "dekoracja", p=PO):
        for s_ in (-1, 1):
            xg = GX + 52 * s_
            st.line([(xg, LINA), (GX + 52 * s_ + (y - CH - LINA) * -0.012 * rt, y - CH + 10)], PO, 5, (214, 190, 146), alpha=1.0)
    for i in range(2):  # luźna lina ucieka z dachu od pierwszej klatki
        klad(st, f"bloczek {i + 1}", _bloczek_9(), GX + 52 * (2 * i - 1), GDACH - 74, P_SC + 0.0172, w=44, anchor=(0.5, 0.5), rot=t * 260 * (1 if t < 1.2 or ru < t < sta or cho - 0.24 < t < cho else 0.0) + 40 * i, blur=0, cien=(3, 4, 5, 0.4))
    ob = A.okno(t, ru - 0.02, ru + 0.30)  # na dachu wygląda jak dwie pozostałe; w locie odwraca się i ma numer
    sx = max(0.04, abs(math.cos(math.pi * ob)))
    if ob < 0.5:
        klad(st, "pierwsza okładka na dachu", pusta_w("okladka", 1, seed=3061), GX, y - 6, PO + 0.0004, w=126 + 40 * ob, rodzaj="mebel", rzad="sciana", blur=0, sx=sx, cien=(6, 8, 10, 0.4))
    else:
        klad(st, "okładka EPISODE ONE", _okladka_nr("ONE", rot=2.0), GX, y, PO + 0.0004, w=CW, sx=sx, rodzaj="mebel", rzad="za_meblem" if przed >= 0.5 else "sciana", rot=rt, blur=0, cien=(9, 12, 16, 0.5))
    if t > sta - 0.1 and t < T - 0.7:
        u.napis("okładka EPISODE ONE", (0.18, 0.18, 0.92, 0.66), "EPISODE ONE")
    if t > otw - 0.4:
        jas = A.gladko(A.okno(t, otw - 0.25, otw + 0.1)) * (1 - 0.75 * A.okno(t, ga[0], ga[-1] + 0.1))
        swieci(st, GX, y - CH * 0.55, 560, PO - 0.0004, alpha=0.62 * jas, barwa=(1.0, 0.90, 0.62), sy=0.95)
    kurz(st, t, cho, GX, DOL + 4, P_LALKI - 0.04, sila=1.2, ile=8, seed=61, trwa=0.8)
    # namioty i ludzie z latarkami
    for i, (x, kol, w_) in enumerate(((150, 0, 262), (420, 1, 236), (866, 2, 236), (1130, 3, 262))):
        klad(st, f"namiot {i + 1}", _namiot(kol), x, 676 + 4 * (i % 2), P_LALKI - 0.030 + 0.0004 * i, w=w_, rodzaj="mebel", rzad="za_meblem", blur=0, sx=1 if i % 2 else -1, rot=0.7 * math.sin(t * 2.6 + i))
    cel = (GX, y - CH * 0.55)
    for i, (key, x, h_, fl) in enumerate(FANI):
        z = A.gladko(A.okno(t, otw - 0.42 + 0.05 * i, otw - 0.04 + 0.02 * i))
        wst = A.gladko(A.okno(t, ru + 0.15 + 0.06 * i, ru + 0.55 + 0.06 * i))  # wstają, kiedy lina rusza
        gora_ = max(z, 0.5 * A.okno(t, ru, ru + 0.3))
        # błądzący cel: ściana, namioty, sąsiad
        bx = x + fl * (230 + 120 * math.sin(t * 2.1 + 1.7 * i))
        by = 566 + 56 * math.sin(t * 2.7 + 2.3 * i)
        tx, ty = bx + (cel[0] - bx) * z, by + (cel[1] - by) * z
        L = u.lalka(f"czekający {i + 1}", key, x, h_, y=712 + 46 * (1 - wst) - 9 * A.puls(t, otw, 0.12, 0.05, 0.2), flip=fl, lean=-5 * gora_, przod=blisko(lambda s, tx=tx, ty=ty, sieg=78 - 34 * (i in (2, 3)) * A.okno(t, cho - 0.3, cho - 0.05): _ku(s, tx, ty, sieg)), tyl=12, mina=[(0, "neutral"), (ru + 0.1, "zdziwienie"), (otw - 0.05, "radosc")], wejscie=False, kiwa=-15 * gora_ + 4 * math.sin(t * 2 + i))
        hx, hy = L["przod"]["dlon"]
        kat = math.degrees(math.atan2(ty - hy, tx - hx))
        klad(st, f"latarka {i + 1}", _latarka(), hx, hy, L["p"] + 0.0026, w=40, anchor=(0.35, 0.5), rot=kat if abs(kat) < 90 else kat, z=0.05, cien=(3, 4, 5, 0.4))
        if t < ga[i]:
            mig = 1.0 if t < ga[i] - 0.10 or int(t * 40) % 2 else 0.4
            d_ = math.hypot(tx - hx, ty - hy)
            a = math.radians(kat)
            with u.obiekt(f"snop {i + 1}", "dekoracja", p=P_LALKI - 0.002):
                st.put(KL.spr("snop latarki", _snop_l(), rim=0, crop=False, pad=0), hx + 24 * math.cos(a), hy + 24 * math.sin(a), P_LALKI - 0.002, w=max(220, d_ * (1.12 - 0.20 * z)), anchor=(0.0, 0.5), rot=kat, mode="add", alpha=(0.46 - 0.22 * z) * mig, shadow=None, blur=0)
            swieci(st, tx, ty, 190, P_LALKI - 0.0195, alpha=(0.20 - 0.17 * z) * mig, barwa=(1.0, 0.88, 0.58), sy=0.8)
    rampa(st)
    swiatlo(st, w, t, barwa=(0.96, 0.98, 1.10), dim=1.0)
    zaslona(st, t, T, 6)


def _ku(s, tx, ty, sieg=78):
    """Dłoń z latarką wyciągnięta w stronę celu, `sieg` px od barku."""
    bx, by = s["bark_przod"]
    d = max(1.0, math.hypot(tx - bx, ty - by))
    return bx + sieg * (tx - bx) / d, by + sieg * (ty - by) / d


@KL.klocek
def _bloczek_9(d_=60, seed=1741):
    c = d_ / 2
    return KL.sklej(d_, d_, [(KL.E(c, c, c - 3, c - 3), (120, 96, 72), GL2), (KL.E(c, c, c - 15, c - 15), (86, 70, 58), GL2), (KL.R(c - 3, 8, c + 3, d_ - 8), (196, 170, 120), GL)], seed)
