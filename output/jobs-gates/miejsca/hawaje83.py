"""Miejsce: scena na plaży, Hawaje, październik 1983, zachód słońca.

Palmy, ocean, lampiony, drewniany podest, kotara w liście, napis DATING GAME z żarówek. Ujęcie: haw_randka.
"""
import math

import rekwizyty as R
import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "hawaje83"
PLENER = True
STOLKI = (690, 824, 958)


@KL.klocek
def ocean(w=2600, h=200, seed=1001):
    import random
    r = random.Random(seed)
    parts = [(KL.R(0, 0, w, h), (74, 118, 140), dict(kind="gladki", edge=2))]
    for i in range(60):
        x, y = r.uniform(0, w), r.uniform(10, h - 10)
        parts.append((KL.R(x, y, x + r.uniform(40, 150), y + 5), (250, 190, 130) if abs(x - 1500) < 260 else (120, 164, 176), dict(kind="gladki", cien=0.1)))
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def napis_gry(on=True, seed=1003):
    """DATING GAME w ramce z żarówek (arkusz 560 × 130)."""
    im = KL.sklej(560, 130, [(KL.R(0, 0, 560, 130), (176, 54, 72), dict(edge=2, shade=0.15)), (KL.R(18, 18, 542, 112), (250, 226, 170) if on else (150, 112, 96), dict(kind="gladki", edge=1))], seed)

    def rys(d):
        KL.napis(d, (280, 66), "DATING GAME", 66, (176, 40, 58) if on else (110, 74, 70), waga=900)
        for i in range(19):
            for y in (9, 121):
                x = 14 + i * 29.5
                d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=(255, 244, 190) if on else (120, 84, 80))
    return KL.warstwa(im, rys)


@KL.klocek
def kotara(w=230, h=330, seed=1005):
    parts = [(KL.R(0, 0, w, h), (226, 142, 92), dict(edge=2, shade=0.15))]
    for i in range(5):
        x = 10 + i * w / 5
        parts.append((KL.P([(x, 0), (x + 20, 0), (x + 26, h), (x - 4, h)]), (240, 168, 116), dict(edge=1, cien=0.3)))
    for i in range(6):
        x, y = 20 + (i * 83) % (w - 50), 30 + (i * 61) % (h - 70)
        parts += [(KL.E(x + 14, y + 10, 24, 9), (70, 128, 112), dict(kind="lisc", edge=1)), (KL.E(x + 20, y + 26, 9, 22), (70, 128, 112), dict(kind="lisc", edge=1))]
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def roza(h=80, seed=1007):
    return KL.sklej(34, h, [(KL.L([(17, 20), (15, h)], 4), (70, 120, 70)), (KL.E(8, 48, 8, 4), (70, 120, 70), dict(edge=1)), (KL.E(17, 14, 13, 13), (206, 44, 60), dict(edge=1)), (KL.E(17, 12, 7, 7), (232, 84, 92), dict(edge=1))], seed)


@KL.klocek
def wozek(w=130, h=60, seed=1009):
    return KL.sklej(w, h, [(KL.R(0, 0, w, 14), (240, 226, 200), dict(edge=1)), (KL.R(12, 14, w - 12, 44), (176, 54, 72), dict(edge=1)), (KL.E(24, 50, 10, 10), (60, 50, 50), dict(edge=1)), (KL.E(w - 24, 50, 10, 10), (60, 50, 50), dict(edge=1))], seed)


def s_haw_randka(st, w, t, T):
    """PO: trzech kawalerów kręci się na stołkach, Jobs prowadzi z mikrofonem; na „dating” zapala się DATING GAME; na „Gates” reflektor
    łapie Gatesa, który poprawia włosy; na „date” zza kotary wyjeżdża komputer z różą."""
    t_g, t_b, t_d = sl("haw_randka", "dating"), sl("haw_randka", "Gates"), sl("haw_randka", "date")
    A.kadr(st, t, T, "PO", na=(600, 372), do=(672, 380), ruch_="panorama", pf=0.78, seed=41)
    W.niebo(st, "zmierzch", seed=1011)
    st.put(W.J.glow(), 830, 330, W.P_WIDOK - 0.09, w=900, anchor=(0.5, 0.5), mode="add", alpha=0.55, shadow=None, tint=(1.0, 0.6, 0.35))
    st.put(KL.spr("słońce", KL.sklej(150, 150, [(KL.E(75, 75, 72, 72), (255, 206, 120), dict(edge=2, kind="gladki"))], 1013)), 830, 408, W.P_WIDOK - 0.08, w=150, anchor=(0.5, 0.5), shadow=None)
    st.put(KL.spr("ocean", ocean()), 640, 410, W.P_WIDOK, w=2600, anchor=(0.5, 0.0), shadow=None)
    W.podloga(st, KL.podloga(2600, 230, "beton", (232, 192, 140), seed=1015), y=548)
    for i, (x, h, f) in enumerate(((70, 560, 1), (1210, 600, -1), (300, 420, -1), (1090, 380, 1))):
        st.put(KL.spr(f"palma {i % 2}", KL.drzewo(560, "palma", seed=1017 + i % 2)), x, 640, W.P_SC + 0.01 * (h > 500), h=h, anchor=(0.5, 1.0), sx=f, rot=1.4 * math.sin(t * 0.9 + i), shadow=(3, 6, 6, 0.3))
    # podest, słupy, lampiony, napis
    for x in (420, 1080):
        W.deko(st, f"słup {x}", KL.sklej(22, 460, [(KL.R(0, 0, 22, 460), (128, 84, 56), dict(edge=2, shade=0.2))], 1019), x, 170, h=460, p=W.P.wzgorza - 0.006, napisy=False)
    st.line([(420 + 6.6 * i, 186 + 26 * math.sin(math.pi * i / 100)) for i in range(101)], W.P.wzgorza - 0.005, width=2, color=(70, 50, 44))
    for i in range(8):
        k = (i + 0.5) / 8
        x, y = 420 + 660 * k, 186 + 26 * math.sin(math.pi * k)
        c = ((236, 92, 72), (250, 196, 96), (96, 176, 160))[i % 3]
        st.put(KL.spr(f"lampion {i % 3}", KL.sklej(44, 54, [(KL.E(22, 28, 20, 22), c, dict(edge=1)), (KL.R(12, 2, 32, 8), (90, 60, 50)), (KL.R(12, 48, 32, 53), (90, 60, 50))], 1021)), x, y, W.P.wzgorza - 0.004, h=44, anchor=(0.5, 0.0),
               rot=5 * math.sin(t * 1.6 + i), shadow=(2, 4, 4, 0.3))
        st.put(W.J.glow(), x, y + 22, W.P.wzgorza - 0.003, w=110, anchor=(0.5, 0.5), mode="add", alpha=0.32, shadow=None, tint=tuple(v / 255 for v in c))
    on = t >= t_g and not (t_g + 0.12 < t < t_g + 0.2)
    W.deko(st, "napis gry", napis_gry(on), 750, 236, h=96, p=W.P.wzgorza - 0.002)
    if on:
        st.put(W.J.glow(), 750, 284, W.P.wzgorza - 0.001, w=640, anchor=(0.5, 0.5), mode="add", alpha=0.3 + 0.08 * math.sin(t * 14), shadow=None, tint=(1.0, 0.8, 0.5))
    W.deko(st, "kotara", kotara(), 500, 330, h=290, p=W.P.wzgorza - 0.002, napisy=False)
    st.put(KL.spr("podest", KL.podloga(1500, 70, "deski", (182, 130, 86), seed=1023)), 700, 636, W.P.wzgorza - 0.001, w=1100, anchor=(0.5, 0.0), shadow=(0, -4, 6, 0.3))
    # kawalerowie
    for i, (key, x) in enumerate(zip(("kawaler1", "kawaler2", "gates81"), (STOLKI[0], STOLKI[2], STOLKI[1]))):
        W.mebel(st, t, f"stołek {i}", "hw_stolek", (KL.krzeslo(200, (200, 150, 96), styl="stolek", seed=1025), {}), x, 116, rzad="przy_scianie", glebia=1.0, y=692)
        bill = key == "gates81"
        obr = math.sin(t * 2.6 + i * 2.1)
        f = -1 if (bill and t > t_b - 0.2) else (1 if obr > 0 else -1) * max(0.3, min(1.0, abs(obr) * 2.4))
        K.lalka(st, t, key, key, x, h=296, y=W.y_siedzi(key, 296, 588), siedzi=True, nogi=690, flip=f, mina=[(0, "radosc")] if not bill else [(0, "neutral"), (t_b, "zdziwienie"), (t_b + 0.5, "radosc")], tyl=24,
                przod=A.siega(lambda s: s["punkt"](150 + 10 * math.sin(t * 11), 66), t, t_b + 0.35, t_b + 0.75, kat0=38) if bill else 38, kiwa=5 * math.sin(t * 3 + i))
    if t >= t_b - 0.1:
        k = A.gladko(A.okno(t, t_b - 0.1, t_b + 0.15))
        st.put(KL.spr("snop na Gatesa", KL.snop(300, 520, (255, 244, 206))), STOLKI[1], -10, W.P_LALKI + 0.003, h=712, anchor=(0.5, 0.0), mode="add", alpha=0.42 * k, shadow=None)
        st.put(KL.spr("plama na Gatesa", KL.plama(460, 90, (255, 244, 206))), STOLKI[1], 696, W.P_LALKI + 0.002, w=300, anchor=(0.5, 0.5), mode="add", alpha=0.5 * k, shadow=None)
    # Jobs prowadzi
    j = K.lalka(st, t, "jobs83", "jobs83", 280 + 26 * A.gladko(A.okno(t, 0.0, 1.0)), flip=1, przod=lambda s: s["punkt"](212, 192), tyl=10 + 70 * A.puls(t, t_d - 0.2, 0.25, 1.2, 0.4), mina="radosc", mowi=(0.0, T - 0.6),
                lean=2.5 * math.sin(t * 3))
    W.w_dloni(st, t, "mikrofon", R.mikrofon(), j, (0.5, 0.75), 46, rot=-18)
    # komputer z różą
    q = A.gladko(A.okno(t, t_d - 0.15, t_d + 0.75))
    if q > 0:
        x = 510 + 50 * q
        W.rzecz(st, t, "wózek", wozek(), x, 706, 52, W.P_LALKI + 0.004)
        W.rzecz(st, t, "Mac na randkę", R.mac("jasny"), x, 659, 110, W.P_LALKI + 0.005, rot=1.6 * math.sin(t * 8) * (1 - q))
        W.rzecz(st, t, "róża", roza(), x + 44, 596, 58, W.P_LALKI + 0.006, anchor=(0.5, 0.9), rot=24 + 5 * math.sin(t * 4))
        st.put(KL.spr("kotara brzeg", kotara(120, 330, seed=1006)), 452 - 26 * math.sin(math.pi * min(1, q)), 330, W.P_LALKI + 0.008, h=300, anchor=(0.5, 0.0), rot=3 * math.sin(math.pi * q), shadow=(3, 5, 6, 0.3))
    st.put(KL.spr("widownia Hawaje", R.widownia(1700, 150, 15, (86, 60, 72), seed=1027)), 640, 668, W.P.rampa + 0.01, w=1560, anchor=(0.5, 0.0), shadow=None)
    W.zawieszka_czas(st, t, "HAWAII, 1983", t0=0.1, trwanie=2.4, x=270, y=76)
    W.swiatlo(st, w, t, dim=1.02, extra=(1.08, 0.97, 0.9))
