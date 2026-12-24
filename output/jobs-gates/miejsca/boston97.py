"""Miejsce: wielka hala w Bostonie, sierpień 1997.

Czerń widowni, błękit ogromnego ekranu, malutki człowiek na scenie. Ujęcia: bos_twarz, bos_buczenie, bos_zero.
"""
import math

import rekwizyty as R
import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "boston97"
EK = (110, 10, 1170, 520)  # ekran w ścianie
SCENA_Y = 600


@KL.klocek
def twarz_wielka(oczy=True, usmiech=0, wzrok=0, seed=3001):
    """Ogromna twarz Gatesa z papieru (arkusz 760 × 820): włosy, okulary, sweter. wzrok: 0 prosto, 1 w dół."""
    sk, wl, ok = (238, 200, 164), (196, 146, 82), (70, 56, 50)
    parts = [(KL.P([(60, 820), (90, 690), (250, 640), (510, 640), (670, 690), (700, 820)]), (58, 104, 98), dict(edge=3, shade=0.2)), (KL.P([(290, 640), (380, 720), (470, 640), (440, 590), (320, 590)]), (244, 242, 236), dict(edge=2)),
             (KL.R(310, 540, 450, 660), KL.sh(sk, 0.86), dict(edge=2)), (KL.E(160, 350, 40, 66), KL.sh(sk, 0.92), dict(edge=2)), (KL.E(600, 350, 40, 66), KL.sh(sk, 0.92), dict(edge=2)),
             (KL.P([(190, 200), (240, 110), (380, 84), (520, 110), (572, 200), (584, 380), (540, 520), (450, 604), (380, 618), (310, 604), (220, 520), (176, 380)]), sk, dict(edge=3, shade=0.16)),
             (KL.P([(168, 290), (150, 170), (220, 60), (360, 16), (500, 34), (596, 110), (612, 280), (570, 230), (548, 168), (440, 196), (330, 150), (250, 200), (200, 220)]), wl, dict(edge=3, shade=0.25))]
    for i, (x0, y0, x1, y1) in enumerate(((240, 130, 330, 60), (330, 110, 430, 44), (430, 150, 540, 80), (520, 170, 590, 120))):
        parts.append((KL.L([(x0, y0), (x1, y1)], 7), KL.sh(wl, 0.8), dict(kind="gladki", cien=0.2)))
    for cx in (290, 470):
        parts += [(KL.R(cx - 82, 270, cx + 82, 410), ok, dict(edge=2)), (KL.R(cx - 68, 284, cx + 68, 396), (232, 240, 242), dict(kind="gladki", edge=1))]
        if oczy:
            dy = 24 if wzrok else 0
            parts += [(KL.E(cx, 340 + dy * 0.6, 40, 30), (252, 252, 250), dict(kind="gladki", edge=1)), (KL.E(cx + 4, 342 + dy, 19, 19), (90, 120, 150), dict(kind="gladki", edge=0)), (KL.E(cx + 4, 342 + dy, 9, 9), (30, 28, 32), dict(kind="gladki", edge=0))]
        else:
            parts += [(KL.L([(cx - 42, 340), (cx, 352), (cx + 42, 340)], 7), (120, 84, 64), dict(kind="gladki", cien=0))]
        parts.append((KL.L([(cx - 56, 256), (cx, 240 if not wzrok else 250), (cx + 54, 256)], 12), KL.sh(wl, 0.72), dict(edge=1)))
    parts += [(KL.R(370, 326, 392, 344), ok), (KL.P([(368, 380), (396, 380), (416, 470), (380, 482), (352, 470)]), KL.sh(sk, 0.93), dict(edge=2)),
              (KL.L([(300, 530), (340, 548 + 14 * usmiech), (380, 554 + 18 * usmiech), (420, 548 + 14 * usmiech), (460, 530)], 11), (150, 70, 62), dict(edge=1))]
    return KL.sklej(760, 820, parts, seed)


@KL.klocek
def pomidor(plask=False, seed=3003):
    c = (206, 50, 40)
    if plask:
        return KL.sklej(150, 130, [(KL.P([(20, 40), (48, 10), (80, 24), (112, 6), (132, 44), (148, 70), (120, 92), (110, 124), (78, 104), (44, 122), (30, 88), (2, 70)]), c, dict(edge=2, shade=0.2)), (KL.E(74, 60, 26, 20), KL.sh(c, 1.2), dict(edge=1)), (KL.E(66, 58, 4, 3), (250, 220, 130)), (KL.E(84, 66, 4, 3), (250, 220, 130)), (KL.E(76, 50, 4, 3), (250, 220, 130))], seed)
    return KL.sklej(60, 60, [(KL.E(30, 33, 26, 24), c, dict(edge=1, shade=0.25)), (KL.P([(18, 12), (30, 16), (42, 10), (36, 20), (30, 24), (24, 20)]), (80, 140, 70), dict(edge=1))], seed)


def hala(st, w, t, ekran, twarz=None, ty=0.0, skala=1.0, wid=True, sala_p=None):
    W.sciana(st, KL.sciana(W.SC_W, W.SC_H, (46, 48, 62), wzor="listwy", wzor_kolor=(38, 40, 52), cokol=(574, (28, 28, 36)), otwory=[("otwor", EK)], opaska=(90, 94, 110), x0=W.SC_X0, y0=W.SC_Y0, seed=3005))
    cx, cy = (EK[0] + EK[2]) / 2, (EK[1] + EK[3]) / 2
    st.put(KL.spr(f"ekran {ekran > 0.5}", KL.sklej(1100, 540, [(KL.R(0, 0, 1100, 540), (70, 130, 190) if ekran > 0.5 else (34, 40, 54), dict(kind="gladki"))], 3007)), cx, cy, W.P_SC - 0.03, w=1120, anchor=(0.5, 0.5), shadow=None)
    if twarz is not None and ekran > 0.5:
        st.put(KL.spr(f"twarz {twarz[0]}{twarz[1]}{twarz[2]}", twarz_wielka(*twarz)), cx, cy + 40 + ty, W.P_SC - 0.025, h=700 * skala, anchor=(0.5, 0.5), shadow=(6, 10, 14, 0.4))
        st.put(W.J.glow(), cx, cy, W.P_SC + 0.01, w=1700, anchor=(0.5, 0.5), mode="add", alpha=0.22 * min(1, ekran), shadow=None, tint=(0.55, 0.8, 1.0))
    W.podloga(st, KL.podloga(2400, 170, "deski", (70, 74, 92), seed=3009))
    if wid:
        st.put(KL.spr("widownia Bostonu", R.widownia(1700, 150, 19, (24, 24, 32), seed=3011)), 640, 650, W.P.rampa + 0.01, w=1600, anchor=(0.5, 0.0), shadow=None)


def s_bos_twarz(st, w, t, T):
    """PO: Jobs idzie na środek sceny; na „screen” za nim zapala się ogromny ekran; na „ant” twarz Gatesa wypełnia cały kadr, mruga i
    poprawia okulary, a Jobs pod nią jest wielkości jego zęba."""
    t_s, t_a = sl("bos_twarz", "screen"), sl("bos_twarz", "ant")
    A.kadr(st, t, T, "PB", na=(520, 470), do=(640, 360), typ_do="PO", ruch_="przejazd", od=t_s - 0.35, przez=0.7, seed=131, wstrzas=[(t_s + 0.05, 4.0)])
    on = t >= t_s
    ros = A.gladko(A.okno(t, t_a - 0.45, t_a + 0.25))
    mr = t_a + 0.35 < t < t_a + 0.47 or t_s + 0.6 < t < t_s + 0.72
    hala(st, w, t, 1.0 if on else 0.0, twarz=(not mr, 1, 0) if on else None, ty=-12 + 70 * ros, skala=(0.86 + 0.04 * math.sin(t * 2)) * (1 + 0.62 * ros))
    if on:  # palec poprawia okulary: ogromna dłoń
        k = A.puls(t, t_a + 0.45, 0.2, 0.15, 0.25)
        if k > 0:
            st.put(KL.spr("wielki palec", palec()), 846, 560 - 270 * k, W.P_SC - 0.024, h=420, anchor=(0.5, 0.0), shadow=(6, 8, 10, 0.4))
    ch = A.chod(t, (-0.3, 420), (t_s - 0.1, 590), krok=6, pochyl=3)
    h = 236 - 84 * ros
    st.put(KL.spr("snop na Jobsa", KL.snop(300, 520, (255, 250, 236))), ch["x"], -40, W.P_LALKI + 0.004, h=760, w=260, anchor=(0.5, 0.0), mode="add", alpha=0.3, shadow=None)
    K.lalka(st, t, "jobs97", "jobs97", h=h, y=668 - 24 * ros, flip=1 if t < t_s + 0.2 else -1, przod=30, tyl=16, mina=[(0, "neutral"), (t_s + 0.1, "zdziwienie")], kiwa=-14 * A.okno(t, t_s + 0.15, t_s + 0.5), **ch)
    W.zawieszka_czas(st, t, "BOSTON, 1997", t0=0.1, trwanie=2.1, x=330, y=250)
    W.swiatlo(st, w, t, dim=0.98, extra=(0.97, 1.0, 1.05))


@KL.klocek
def palec(seed=3013):
    sk = (238, 200, 164)
    return KL.sklej(150, 420, [(KL.R(20, 200, 130, 420), (58, 104, 98), dict(edge=3, shade=0.2)), (KL.R(14, 186, 136, 214), (244, 242, 236), dict(edge=2)), (KL.P([(30, 100), (120, 96), (126, 192), (26, 194)]), sk, dict(edge=2, shade=0.15)), (KL.R(54, 4, 90, 124), sk, dict(edge=2)), (KL.L([(40, 128), (112, 124)], 4), KL.sh(sk, 0.8), dict(kind="gladki", cien=0)), (KL.L([(38, 156), (114, 152)], 4), KL.sh(sk, 0.8), dict(kind="gladki", cien=0))], seed)


def s_bos_buczenie(st, w, t, T):
    """PP, od strony widowni: widownia buczy i macha pięściami, lecą papierowe kubki i jeden pomidor; na „saving” pomidor rozpłaskuje się
    na wielkim policzku na ekranie; twarz Gatesa patrzy w dół na pomidora."""
    t_b, t_s = sl("bos_buczenie", "booed"), sl("bos_buczenie", "saving")
    A.kadr(st, t, T, "PP", na=(640, 400), do=(640, 372), typ_do="PP", ruch_="stoi", seed=133, wstrzas=[(t_s, 6.0)])
    pl = t >= t_s
    hala(st, w, t, 1.0, twarz=(not (t_s < t < t_s + 0.1), 0 if pl else 1, 1 if pl and t > t_s + 0.2 else 0), ty=30 + (8 * math.exp(-6 * (t - t_s)) * math.sin((t - t_s) * 30) if pl else 0), skala=1.06, wid=False)
    CEL = (760, 330)
    if pl:
        d = t - t_s
        st.put(KL.spr("pomidor plask", pomidor(True)), CEL[0], CEL[1] + 26 * min(1.2, d), W.P_SC - 0.02, h=96 * min(1, 0.6 + d * 5), anchor=(0.5, 0.4), shadow=(3, 5, 5, 0.4))
        st.line([(CEL[0] - 4, CEL[1] + 30), (CEL[0] - 6, CEL[1] + 40 + 60 * min(1, d))], W.P_SC - 0.0205, width=9, color=(206, 50, 40))
    else:
        x, y, r = R.lot(t, t_s - 0.6, 0.6, (330, 640), CEL, 160, 500)
        if t > t_s - 0.6:
            st.put(KL.spr("pomidor", pomidor()), x, y, W.P_PRZOD, h=54 - 14 * A.okno(t, t_s - 0.6, t_s), anchor=(0.5, 0.5), rot=r, shadow=(3, 5, 5, 0.35))
    K.lalka(st, t, "jobs97", "jobs97", 566, h=190, y=650, flip=-1, przod=60 + 20 * math.sin(t * 6), tyl=40, mina="strach", lean=-4)
    # kubki lecą na scenę
    for i in range(12):
        t0 = -0.3 + 0.26 * i
        d = t - t0
        if 0 < d < 0.8:
            x, y, r = R.lot(t, t0, 0.8, (120 + (i * 397) % 1050, 690), (300 + (i * 263) % 700, 560 + (i * 37) % 60), 260 + 30 * (i % 3), 420)
            st.put(KL.spr("papierowy kubek", KL.kubek(60, kolor=(244, 240, 230), pasek=(70, 130, 190), seed=3015)), x, y, W.P_PRZOD + 0.001, h=36, anchor=(0.5, 0.5), rot=r, shadow=(2, 4, 4, 0.35))
        elif d >= 0.8:
            st.put(KL.spr("papierowy kubek", KL.kubek(60, kolor=(244, 240, 230), pasek=(70, 130, 190), seed=3015)), 300 + (i * 263) % 700, 590 + (i * 37) % 60, W.P.wzgorza + 0.03, h=32, anchor=(0.5, 0.5), rot=(i * 97) % 360, shadow=(2, 3, 3, 0.35))
    # widownia tyłem: pięści w górze
    for i in range(11):
        x = 70 + 116 * i
        y = 640 + 14 * (i % 2)
        ud = math.sin(t * 8 + i * 1.9)
        st.put(KL.spr("pięść", piesc(i % 3)), x + 34, y + 30 - 18 * ud, W.P.rampa + 0.012, h=170, anchor=(0.5, 0.6), rot=10 * ud, shadow=(3, 5, 5, 0.35))
    st.put(KL.spr("widownia Bostonu", R.widownia(1700, 150, 15, (24, 24, 32), seed=3017)), 640, 616 + 5 * math.sin(t * 9), W.P.rampa + 0.014, w=1600, anchor=(0.5, 0.0), shadow=None)
    W.swiatlo(st, w, t, dim=0.99, extra=(0.98, 1.0, 1.04))


@KL.klocek
def piesc(i, seed=3019):
    sk, r = ((238, 196, 158), (150, 104, 74), (222, 176, 136))[i], ((60, 70, 104), (110, 60, 60), (70, 90, 76))[i]
    return KL.sklej(60, 170, [(KL.P([(14, 58), (46, 58), (54, 170), (6, 170)]), r, dict(edge=2, shade=0.2)), (KL.P([(12, 16), (30, 6), (50, 14), (52, 48), (40, 62), (18, 60), (8, 42)]), sk, dict(edge=1)), (KL.L([(18, 28), (48, 26)], 2), KL.sh(sk, 0.75), dict(kind="gladki", cien=0)), (KL.L([(18, 40), (48, 38)], 2), KL.sh(sk, 0.75), dict(kind="gladki", cien=0))], seed)


@KL.klocek
def tablica_zero(polowa=0, seed=3021):
    im = KL.sklej(380, 150, [(KL.R(0, 0, 380, 150), (150, 110, 74), dict(edge=2)), (KL.R(10, 10, 370, 140), (250, 244, 226), dict(edge=1, kind="gladki"))], seed)

    def rys(d):
        KL.napis(d, (190, 46), "APPLE WINS =", 40, R.TUSZ, waga=900)
        KL.napis(d, (190, 100), "MICROSOFT LOSES", 32, (176, 44, 40), waga=900)
    KL.warstwa(im, rys)
    if polowa:
        import numpy as np
        from PIL import Image
        a = np.asarray(im).copy()
        for y in range(a.shape[0]):
            x = 190 + int(9 * math.sin(y * 0.3) + 6 * math.sin(y * 0.9))
            if polowa == 1:
                a[y, x:, 3] = 0
            else:
                a[y, :x, 3] = 0
        im = Image.fromarray(a, "RGBA")
    return im


def s_bos_zero(st, w, t, T):
    """Z: Jobs przy krawędzi sceny podnosi obie dłonie i sala cichnie; na „drop” wyjmuje tabliczkę APPLE WINS = MICROSOFT LOSES; na „lose”
    łamie ją na pół i kładzie na scenie; wielka twarz za nim kiwa głową."""
    t_d, t_l = sl("bos_zero", "drop"), sl("bos_zero", "lose")
    A.kadr(st, t, T, "PB", na=(640, 420), do=(640, 430), typ_do="Z", ruch_="dojazd", seed=135, wejscie=(0, 70, 0.9))
    zl = A.okno(t, t_l - 0.05, t_l + 0.12)
    kl = A.gladko(A.okno(t, t_l + 0.35, t_l + 0.9))
    kiw = 16 * abs(math.sin((t - t_l - 0.2) * 4.2)) * A.okno(t, t_l + 0.2, t_l + 0.4)
    hala(st, w, t, 1.0, twarz=(not (2.0 < t < 2.12 or 4.1 < t < 4.22), 1 if t > t_l else 0, 1), ty=40 + kiw, skala=1.1, wid=False)
    st.put(KL.spr("pomidor plask", pomidor(True)), 760, 364 + kiw * 0.9, W.P_SC - 0.02, h=96, anchor=(0.5, 0.4), shadow=(3, 5, 5, 0.4))
    rece = t < t_d - 0.25
    if rece:
        prz, ty = (lambda s: (s["x"] + 84, s["yy"] - 250 + 8 * math.sin(t * 5))), (lambda s: (s["x"] - 84, s["yy"] - 250 + 8 * math.sin(t * 5 + 1)))
    elif kl <= 0:
        prz, ty = (lambda s: (s["x"] + 74 + 14 * zl, s["yy"] - 196)), (lambda s: (s["x"] - 74 - 14 * zl, s["yy"] - 196))
    else:
        prz, ty = 30, 24
    j = K.lalka(st, t, "jobs97", "jobs97", 612, flip=1, przod=prz, tyl=ty, mina=[(0, "neutral"), (t_l, "neutral"), (t_l + 0.8, "radosc")], mowi=(t_d, t_l), lean=7 * math.sin(math.pi * A.okno(t, t_l + 0.3, t_l + 1.0)))
    if not rece:
        x, y = j["x"], j["yy"] - 172
        if zl <= 0:
            k = A.ruch(A.okno(t, t_d - 0.25, t_d + 0.05), 0, 0.1)
            st.put(KL.spr("tabliczka zero", tablica_zero()), x, y + 40 * (1 - k), W.P_LALKI + 0.006, h=92 * max(0.1, k), anchor=(0.5, 0.5), rot=1.5 * math.sin(t * 4), shadow=(3, 6, 6, 0.4))
        else:
            for i, s_ in ((1, -1), (2, 1)):
                st.put(KL.spr(f"tabliczka zero {i}", tablica_zero(i), crop=False), x + s_ * (16 * zl + 34 * kl), y + 6 * zl + 150 * kl, W.P_LALKI + 0.006, h=92, anchor=(0.5, 0.5), rot=s_ * 14 * zl * (1 - 0.6 * kl), shadow=(3, 6, 6, 0.4))
    st.put(KL.spr("widownia Bostonu", R.widownia(1700, 150, 15, (24, 24, 32), seed=3017)), 640, 660 + 20 * A.okno(t, 0, 0.9), W.P.rampa + 0.014, w=1600, anchor=(0.5, 0.0), shadow=None)
    W.swiatlo(st, w, t, dim=0.99, extra=(0.98, 1.0, 1.04))
