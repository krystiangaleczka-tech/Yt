"""Miejsce: kuchnia Jobsa, maj 2011. Ciepło, spokojnie.

Drewno i len, stół, dwa krzesła obok siebie, okno na ogród, światło od popołudnia do zmierzchu. Ujęcia: k_trzy, k_gates, k_jobs.
"""
import math

import rekwizyty as R
import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "kuchnia11"
OKNO = (500, 140, 780, 370)
XJ, XG, BLAT = 512, 770, 566


@KL.klocek
def niebo_okna(pora, seed=3501):
    a, b = {0: ((250, 220, 150), (150, 176, 96)), 1: ((248, 176, 110), (128, 142, 82)), 2: ((206, 116, 110), (92, 98, 82)), 3: ((96, 84, 140), (54, 62, 76))}[pora]
    return KL.sklej(420, 330, [(KL.R(0, 0, 420, 330), a, dict(kind="gladki", edge=0)), (KL.P([(0, 330), (0, 236), (140, 206), (300, 232), (420, 200), (420, 330)]), b, dict(edge=2)), (KL.E(130, 130, 84, 66), KL.sh(b, 0.86), dict(edge=2)), (KL.R(122, 180, 140, 262), KL.sh(b, 0.55))], seed + pora)


def scena(st, w, t, pora=0.0):
    """pora 0…3: popołudnie → zmierzch (płynne przejście między czterema niebami)."""
    i = min(3, int(pora))
    cx, cy = (OKNO[0] + OKNO[2]) / 2, (OKNO[1] + OKNO[3]) / 2
    st.put(KL.spr(f"ogród za oknem {i}", niebo_okna(i), rim=0), cx, cy, W.P_WIDOK, w=420, anchor=(0.5, 0.5), shadow=None)
    if i < 3 and pora > i:
        st.put(KL.spr(f"ogród za oknem {i + 1}", niebo_okna(i + 1), rim=0), cx, cy, W.P_WIDOK + 0.001, w=420, anchor=(0.5, 0.5), shadow=None, alpha=pora - i)
    st.put(KL.spr("rama kuchni", KL.okno(280, 230, (246, 236, 214), szpr=(2, 1), seed=3505)), cx, cy, W.P_SC + 0.002, w=280, anchor=(0.5, 0.5), shadow=None)
    W.sciana(st, KL.sciana(W.SC_W, W.SC_H, (188, 204, 184), wzor="gladka", boazeria=(440, (236, 228, 208), "listwy"), cokol=(576, (150, 132, 108)), otwory=[("okno", OKNO)], opaska=(246, 236, 214), x0=W.SC_X0, y0=W.SC_Y0, seed=3507))
    W.podloga(st, KL.podloga(2400, 170, "deski", (164, 112, 72), seed=3509))
    W.deko(st, "półka kuchni", KL.sklej(210, 100, [(KL.R(0, 74, 210, 88), (150, 102, 64), dict(edge=1))] + [(KL.R(16 + 48 * i, 74 - h, 52 + 48 * i, 74), k, dict(edge=1, shade=0.2)) for i, (h, k) in enumerate(((52, (206, 120, 80)), (40, (240, 230, 206)), (60, (110, 146, 128)), (46, (226, 184, 96))))], 3511), 250, 210, h=100, napisy=False)
    W.deko(st, "talerze", KL.sklej(200, 90, [(KL.E(44, 45, 40, 40), (246, 240, 226), dict(edge=2)), (KL.E(44, 45, 24, 24), (110, 146, 170), dict(edge=1)), (KL.E(146, 45, 40, 40), (246, 240, 226), dict(edge=2)), (KL.E(146, 45, 24, 24), (206, 120, 80), dict(edge=1))], 3513), 1010, 220, h=90, napisy=False)
    lam = min(1.0, max(0.0, (pora - 1.2) / 1.5))
    W.lampa(st, t, 640, KL.lampa("klosz", (206, 110, 74), seed=3515), h=120, y=-30, alpha=0.1 + 0.34 * lam, w_swiatla=760, seed=3517)
    for x in (XJ, XG):
        W.mebel(st, t, f"krzesło {x}", "ku_krzeslo", (KL.krzeslo(300, (150, 100, 62), seed=3519), {}), x, 236, rzad="lalki", glebia=-1.4)
    W.mebel(st, t, "stół kuchenny", "ku_stol", KL.stol(640, 176, blat=(186, 134, 86), nogi=(130, 88, 54), seed=3521), 641, 146, rzad="przod")
    W.rampa(st)
    # smuga słońca z okna
    if pora < 2.4:
        st.put(KL.spr("smuga słońca", KL.sklej(300, 200, [(KL.P([(40, 0), (250, 0), (298, 200), (100, 200)]), (255, 226, 160), dict(kind="gladki", edge=0))], 3523), rim=0), 700, 372, W.P.wzgorza + 0.01, w=420, h=330, anchor=(0.5, 0.0), mode="add", alpha=0.17 * (1 - pora / 2.4), shadow=None)


def siada(key):
    return dict(y=W.y_siedzi(key, 312, 614), siedzi=True, nogi=706)


def kubek_herbaty(st, t, nz, x, para=True, h=44):
    a = R.kubek_stoi(st, t, nz, x, BLAT - h / 2 + 3, W.P_PRZOD + 0.004, h=h)
    if para:
        W.SW.para(st, t, x, BLAT - h - 6, p=W.P_PRZOD + 0.006, n=5, wys=104, szer=20, alpha=0.5, seed=int(x), h=26)
    return a


def swiatla(st, w, t, pora):
    k = pora / 3
    W.swiatlo(st, w, t, dim=1.0 - 0.1 * k, extra=(1.07 - 0.02 * k, 0.99 - 0.02 * k, 0.88 + 0.05 * k))


def s_k_trzy(st, w, t, T):
    """PŚ: para unosi się z czerwonych kubków, teraz z herbatą; na „talked” Gates mówi, Jobs się śmieje; na „hours” światło za oknem
    przechodzi od popołudnia do zmierzchu."""
    t_t, t_h = sl("k_trzy", "talked"), sl("k_trzy", "hours")
    pora = 0.3 * t / T + 2.6 * A.gladko(A.okno(t, t_h - 0.7, T - 0.1))
    A.kadr(st, t, T, "PS", na=(640, 412), do=(640, 416), typ_do="PB", ruch_="dojazd", seed=171, wejscie=(110, 0, 1.1))
    scena(st, w, t, pora)
    sm = t >= t_t + 0.35
    K.lalka(st, t, "jobs11", "jobs11", XJ, flip=1, przod=(lambda s: (XJ + 66, BLAT - 6)), tyl=lambda s: s["punkt"](170, 372), mina=[(0, "neutral"), (t_t + 0.35, "radosc")], kiwa=4 * math.sin(t * 11) * sm, lean=2 - 4 * sm, **siada("jobs11"))
    K.lalka(st, t, "gates07", "gates07", XG, flip=-1, przod=lambda s: s["punkt"](226 + 18 * math.sin(t * 4), 270 + 26 * math.sin(t * 5.2)), tyl=lambda s: (XG - 40, BLAT - 6), mina=[(0, "neutral"), (t_t, "radosc")], mowi=(t_t - 0.1, T - 0.5), kiwa=5 * math.sin(t * 4.4), lean=3, **siada("gates07"))
    kubek_herbaty(st, t, "kubek Jobsa", XJ + 86)
    kubek_herbaty(st, t, "kubek Gatesa", XG - 92)
    swiatla(st, w, t, pora)


def s_k_gates(st, w, t, T):
    """Z na Gatesa: odstawia kubek; na „whole” podnosi ze stołu małą czarną kostkę ze wstążką i stawia ją przed Jobsem; na „work” Jobs
    unosi brwi, zaskoczony."""
    t_a, t_w, t_k = sl("k_gates", "admitted"), sl("k_gates", "whole"), sl("k_gates", "work")
    A.kadr(st, t, T, "Z", na=(730, 432), do=(640, 436), typ_do="Z", ruch_="panorama", od=t_w, przez=1.4, seed=173, wejscie=(90, 0, 1.0))
    scena(st, w, t, 2.95)
    # kostka: z prawej strony stołu w ręku Gatesa na środek, przed Jobsa
    u = A.gladko(A.okno(t, t_w + 0.1, t_w + 1.2))
    kx, ky = 856 + (600 - 856) * u, BLAT + 1 - 5 * math.sin(math.pi * u)
    trz = t_w - 0.05 < t < t_w + 1.3
    if t < t_a + 0.45:
        prz = lambda s: (XG - 86, BLAT - 34 - 60 * (1 - A.gladko(A.okno(t, -0.15, t_a + 0.4))))  # noqa: E731
    elif t < t_w + 1.3:
        prz = (lambda s, q=A.gladko(A.okno(t, t_w - 0.35, t_w + 0.05)): (XG - 78 + (kx - 4 - XG + 78) * q, ky - 12)) if t < t_w + 0.1 else (lambda s: (max(kx + 20, XG - 104), ky - 12))
    else:
        prz = lambda s: (XG - 78, BLAT - 6)  # noqa: E731
    g = K.lalka(st, t, "gates07", "gates07", XG - 26 * u * (1 - A.okno(t, t_w + 1.4, t_w + 1.8)), flip=-1 if not (t_w - 0.4 < t < t_w + 0.35) else A.zwrot(t, t_w - 0.4, -1, 1, 0.2) if t < t_w else A.zwrot(t, t_w + 0.02, 1, -1, 0.14), przod=prz, tyl=lambda s: s["punkt"](170, 376), mina=[(0, "neutral"), (t_w + 1.0, "radosc")],
                mowi=(t_a, T - 0.6), lean=3 + 1 * math.sin(math.pi * min(1, u)), kiwa=4 * math.sin(t * 3), **siada("gates07"))
    if t < t_a + 0.45:
        hx, hy = g["przod"]["dlon"]
        R.kubek_stoi(st, t, "kubek Gatesa", XG - 92, min(BLAT - 19, hy + 4), W.P_PRZOD + 0.004, h=44)
    else:
        kubek_herbaty(st, t, "kubek Gatesa", XG - 92)
    kubek_herbaty(st, t, "kubek Jobsa", XJ + 20 - 60)
    W.rzecz(st, t, "mała kostka", R.kostka(wstazka=True), kx, ky, 48, W.P_PRZOD + 0.005, rot=3 * math.sin(t * 6) * trz)
    zd = A.gladko(A.okno(t, t_k - 0.05, t_k + 0.2))
    K.lalka(st, t, "jobs11", "jobs11", XJ, flip=1, przod=lambda s: (XJ + 60, BLAT - 6), tyl=lambda s: s["punkt"](170, 372), mina=[(0, "neutral"), (t_k, "zdziwienie")], lean=1 - 5 * zd, kiwa=5 * A.okno(t, t_w + 1.0, t_w + 1.4) * (1 - zd), **siada("jobs11"))
    swiatla(st, w, t, 2.95)


@KL.klocek
def szufladka(seed=3525):
    k = (160, 110, 68)
    return KL.sklej(130, 50, [(KL.R(0, 0, 130, 50), k, dict(edge=2, shade=0.15)), (KL.E(65, 25, 7, 6), (226, 190, 110), dict(edge=1))], seed)


def s_k_jobs(st, w, t, T):
    """Z na Jobsa: na „back” wyjmuje z szuflady starą dyskietkę; na „model” kładzie ją obok kostki; na „worked” wsuwa dyskietkę w kostkę
    i kostka pierwszy raz się zapala; obaj patrzą na światło."""
    t_b, t_m, t_w = sl("k_jobs", "back"), sl("k_jobs", "model"), sl("k_jobs", "worked")
    A.kadr(st, t, T, "Z", na=(560, 440), do=(640, 440), typ_do="Z", ruch_="panorama", od=t_m, przez=1.0, seed=175, wejscie=(-90, 0, 1.0))
    scena(st, w, t, 3.0)
    KX = 636
    osw = t >= t_w + 0.3
    W.rzecz(st, t, "mała kostka", R.kostka(wstazka=not osw, swieci=osw), KX, BLAT + 1, 56, W.P_PRZOD + 0.005)
    if osw:
        q = A.ruch(A.okno(t, t_w + 0.3, t_w + 0.6), 0, 0.2)
        for ww, a in ((760, 0.5), (300, 0.5)):
            st.put(W.J.glow(), KX, BLAT - 40, W.P_PRZOD + 0.012, w=ww, anchor=(0.5, 0.5), mode="add", alpha=a * q * (0.94 + 0.06 * math.sin(t * 5)), shadow=None, tint=(1.0, 0.9, 0.66))
    # szuflada stołu pod blatem, po stronie Jobsa
    sz = A.gladko(A.okno(t, 0.0, max(0.15, t_b - 0.25))) * (1 - A.gladko(A.okno(t, t_m - 0.2, t_m + 0.2)))
    W.rzecz(st, t, "szuflada stołu", szufladka(), 470, 618 + 22 * sz, 38 * (1 + 0.12 * sz), W.P_PRZOD + 0.006)
    wsu = A.gladko(A.okno(t, t_w - 0.05, t_w + 0.3))
    odl = t_m + 0.12
    if t < t_b:
        prz = lambda s: (498, 596)  # noqa: E731
    elif t < odl:
        u = A.gladko(A.okno(t, t_b, odl))
        prz = lambda s: (498 + 66 * u, 596 - 34 * math.sin(math.pi * u) - 44 * u)  # noqa: E731
    elif t < t_w + 0.32:
        prz = lambda s: (564 + 22 * wsu, 552 - 10 * wsu)  # noqa: E731
    else:
        prz = A.siega((586, 542), t, t_w, t_w, t_w + 0.35, t_w + 0.8, kat0=50)
    j = K.lalka(st, t, "jobs11", "jobs11", XJ, flip=1, przod=prz, tyl=lambda s: s["punkt"](170, 372), mina=[(0, "neutral"), (t_b, "radosc"), (t_w + 0.35, "radosc")], mowi=(t_b, t_w + 0.4), lean=4 + 5 * wsu, kiwa=5, **siada("jobs11"))
    if t > t_b - 0.15 and wsu < 1:
        hx, hy = j["przod"]["dlon"]
        W.rzecz(st, t, "dyskietka", R.dyskietka(90), hx + 14, hy + 17, 36, W.P_PRZOD + (0.0062 if wsu <= 0 else 0.0048), rot=4 * math.sin(t * 6))
    K.lalka(st, t, "gates07", "gates07", XG, flip=-1, przod=lambda s: (XG - 72, BLAT - 6), tyl=lambda s: s["punkt"](170, 376), mina=[(0, "neutral"), (t_m, "zdziwienie"), (t_w + 0.4, "radosc")], lean=3 + 5 * A.okno(t, t_w + 0.3, t_w + 0.7), kiwa=6, **siada("gates07"))
    kubek_herbaty(st, t, "kubek Gatesa", XG - 92, para=False)
    kubek_herbaty(st, t, "kubek Jobsa", XJ - 40, para=False)
    swiatla(st, w, t, 3.0)
