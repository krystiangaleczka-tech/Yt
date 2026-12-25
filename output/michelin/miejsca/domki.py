"""Osiedle o letnim zmierzchu: inspektor idzie wzdłuż żywopłotu, a zza niego wyskakują sąsiedzi z tabliczkami."""
import math

import rzeczy as RZ
import wspolne as W
from wspolne import A, K, KL, P, sl

PLENER = True
K.RZEDY["za_zywoplotem"] = W.P_LALKI - 0.03


@KL.klocek
def domek(i=0, seed=3201):
    """Podmiejski domek: różne kolory, okna świecą."""
    w, h = 360, 330
    k = ((214, 196, 160), (186, 206, 190), (222, 180, 160))[i]
    d = ((150, 84, 66), (92, 104, 128), (116, 92, 74))[i]
    im = KL.fasada(w, h, k, wzor=("gladka", "panele", "cegla")[i], okna=[(48, 180, 130, 262), (232, 180, 314, 262)], drzwi=(), dach="spadzisty", dach_kol=d, opaska=KL.sh(k, 1.2), cokol=(306, KL.sh(k, 0.75)), seed=seed + i)
    im.alpha_composite(KL.sklej(w, h, [(KL.R(48, 180, 130, 262), (246, 208, 130), dict(cien=0.0, kind="gladki")), (KL.R(232, 180, 314, 262), (246, 208, 130), dict(cien=0.0, kind="gladki")), (KL.R(86, 180, 92, 262), KL.sh(k, 1.2), dict(cien=0.1)), (KL.R(270, 180, 276, 262), KL.sh(k, 1.2), dict(cien=0.1)), (KL.R(156, 210, 206, 330), KL.sh(d, 0.85), dict(edge=2)), (KL.E(196, 274, 4, 4), (240, 210, 130), dict(cien=0.1))], seed))
    return im


@KL.klocek
def zywoplot(w=1000, seed=3211):
    h = 170
    r = KL.random.Random(seed)
    parts = [(KL.P([(0, 30)] + [(w * i / 40, 24 + r.uniform(-7, 7)) for i in range(41)] + [(w, h), (0, h)]), (92, 128, 82), dict(edge=2, shade=0.14))]
    for i in range(int(w / 9)):
        x, y = r.uniform(4, w - 4), r.uniform(24, h - 6)
        parts.append((KL.E(x, y, r.uniform(9, 17), r.uniform(6, 11)), KL.sh((104, 142, 90), r.uniform(0.76, 1.16)), dict(edge=0, cien=0.3)))
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def teczka(seed=3213):
    return KL.sklej(120, 96, [(KL.L([(44, 24), (44, 10), (76, 10), (76, 24)], 6), (70, 48, 36), dict(edge=1)), (KL.R(6, 22, 114, 92), (128, 84, 56), dict(edge=2, shade=0.14)), (KL.R(6, 44, 114, 52), (100, 64, 44), dict(cien=0.1)), (KL.R(54, 40, 66, 58), (214, 176, 92), dict(edge=1))], seed)


@KL.klocek
def tab_na_kiju(napis, kolor=(150, 48, 40), seed=3215):
    w, h = 230, 230
    im = KL.sklej(w, h, [(KL.R(w / 2 - 6, 70, w / 2 + 6, h), (150, 116, 80), dict(edge=1)), (KL.R(4, 4, w - 4, 88), (246, 240, 222), dict(edge=2))], seed + len(napis))
    return KL.warstwa(im, lambda d: KL.napis(d, (w / 2, 47), napis, min(48, 330 / len(napis)), kolor, waga=900))


def s_str_sasiedzi(st, w, t, T):
    tn, tk = sl("str_sasiedzi", "neighbors"), sl("str_sasiedzi", "knew")
    v = 128.0
    x = 330 + v * t
    A.kadr(st, t, T, "PP", na=(560, 412), do=(560 + v * T * 0.72, 412), ruch_="panorama", od=-0.5, przez=T + 0.9, seed=55, wejscie=(-30, 0, 0.8))
    W.niebo_barwy(st, (108, 127, 160), (240, 206, 160), chmury=(226, 196, 186), t=t, seed=3217)
    W.pas(st, 470, P.miasto, (112, 138, 116), amp=40, faza=0.8, okresy=1.6, seed=3219)
    for i, xx in enumerate((110, 640, 1170)):
        W.rz(st, t, f"domek {i + 1}", domek(i), xx, 596, w=380, p=P.wzgorza, rodzaj="dekoracja", crop=False)
        W.poswiata(st, xx, 500, 420, P.wzgorza + 0.002, 0.24, (1.0, 0.82, 0.5))
    W.pas(st, 584, P.drzewa - 0.004, (127, 160, 106), amp=8, faza=0.4, okresy=1.0, seed=3221, w=3200)
    # ogródek: drzewo z huśtawką z opony, zraszacz
    W.rz(st, t, "drzewo", KL.drzewo(420, "lisciaste", (96, 130, 88), seed=3223), 390, 612, h=390, p=P.drzewa, rodzaj="dekoracja")
    a = math.radians(12 * math.sin(t * 2.1 + 0.6))
    ox, oy = 476 + 126 * math.sin(a), 372 + 126 * math.cos(a)
    W.nitka(st, t, "gałąź", [(396, 420), (436, 382), (490, 368)], P.drzewa + 0.001, width=11, color=(104, 78, 58), alpha=1.0)
    W.nitka(st, t, "sznur huśtawki", [(476, 372), (ox, oy - 34)], P.drzewa + 0.001, width=3, color=(196, 180, 150))
    W.opona(st, t, "huśtawka z opony", ox, oy, 86, p=P.drzewa + 0.002, rot=math.degrees(a))
    for i in range(26):
        q = (t * 1.3 + i / 26) % 1
        k = 1 if i % 2 else -1
        kat = 0.5 + 0.5 * math.sin(t * 2.2)
        W.rz(st, t, "woda zraszacza", W.kropla((190, 218, 232)), 905 + k * (40 + 120 * kat) * q, 560 - 190 * q + 230 * q * q, h=9, p=P.drzewa + 0.004, anchor=(0.5, 0.5))
    # sąsiedzi wyskakują zza żywopłotu z tabliczkami
    YZ = 700
    SAS = (("gosc_broda", 640, tn - 0.05, "SPY?", 1, (86, 92, 108)), ("gosc_pani", 830, tn + 0.22, "DENTIST?", -1, (79, 118, 128)), ("sasiadka", 1010, tk - 0.05, "SPY!", -1, (192, 57, 43)))
    for i, (kto, xs, c, napis, f, kol) in enumerate(SAS):
        k = A.ruch(A.okno(t, c - 0.2, c + 0.1), 0.0, 0.10)
        if k <= 0:
            continue
        wys = 212 * k + (14 * abs(math.sin((t - c) * 7)) * math.exp(-1.2 * max(0, t - c)) if i == 2 else 0)
        szk = K.lalka(st, t, f"sąsiad {i + 1}", kto, xs, h=300, y=YZ + 208 - wys, flip=f, rzad="za_zywoplotem", przod=(lambda s: (s["bark_przod"][0] + s["flip"] * 34, s["bark_przod"][1] - 42)), tyl=20, kiwa=5 * math.sin(t * 7 + i), mina=[(0.0, "zdziwienie" if i < 2 else "radosc")], twarz_zakryta=k < 1)
        hx, hy = szk["przod"]["dlon"]
        W.rz(st, t, f"tabliczka {napis}", tab_na_kiju(napis, kol), hx, hy + 14, h=(168, 168, 206)[i], p=szk["p"] + 0.002, anchor=(0.5, 0.97), rot=f * (6 - 3 * i) + 3 * math.sin(t * 6 + i), napisy=t > c + 0.4, oprocz=(f"sąsiad {i + 2}", f"tabliczka {'SPY!'}"))
    for i in range(3):
        W.rz(st, t, f"żywopłot {i + 1}", zywoplot(seed=3211 + i), 40 + 720 * i, 690, w=740, p=W.P_LALKI - 0.02, rodzaj="dekoracja")
    st.put(KL.spr("chodnik osiedla", KL.sklej(2600, 60, [(KL.R(0, 4, 2600, 60), (206, 196, 190), dict(edge=2))] + [(KL.R(i * 130, 6, i * 130 + 4, 60), (170, 160, 156), dict(cien=0.0)) for i in range(20)], 3225)), 1000, 664, W.P_LALKI - 0.012, w=2600, anchor=(0.5, 0.0), shadow=None)
    # mężczyzna w kapeluszu z teczką: nie odwraca się, tylko przyspiesza
    szk = K.lalka(st, t, "inspektor", "inspektor", x + 26 * A.gladko(A.okno(t, tk + 0.1, tk + 0.9)), h=334, hop=8, lean=4 + 3 * A.okno(t, tk, tk + 0.4), przod=16 * math.sin(t * 7), tyl=6, kiwa=9 * A.okno(t, tn, tn + 0.3), twarz_zakryta=True)
    W.w_dloni(st, t, "teczka", teczka(), szk, (0.5, 0.12), 62, rot=0, napis=False)
    W.rampa_dluga(st, 640 + 1600)
    W.swiatlo(st, w, t, dim=1.03, extra=(1.02, 0.99, 1.0))
