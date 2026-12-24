"""Miejsce: ściana telewizorów w sklepie, noc (obraz trzydziestu lat publicznych docinków).

Czarny regał, bursztyn i turkus ekranów. Na dwóch największych ekranach Jobs i Gates, pośrodku sąd. Ujęcie: hak_obelgi.
"""
import math

import rekwizyty as R
import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "telewizory"
EKR = {"L": (330, 210, 566, 390), "P": (714, 210, 950, 390), "S": (572, 418, 708, 520)}  # ekrany z obrazem (otwory w regale)
MALE = [(120, 230, 150, 112), (120, 392, 150, 112), (430, 476, 170, 118), (850, 476, 170, 118), (1160, 230, 150, 112), (1160, 392, 150, 112), (640, 292, 124, 96),
        (250, 88, 150, 108), (450, 88, 170, 108), (640, 100, 130, 96), (830, 88, 170, 108), (1030, 88, 150, 108), (250, 560, 150, 100), (1030, 560, 150, 100)]


@KL.klocek
def odbiornik(w, h, kolor=(120, 78, 50), otwarty=True, seed=701):
    """Telewizor od frontu; otwarty — ekran wycięty (widać plan za nim)."""
    r = 18
    x1 = w - r - w * 0.14
    parts = [(R.R(0, 0, w, h), kolor, dict(edge=2, shade=0.2)), (R.R(r - 7, r - 7, x1 + 7, h - r + 7), KL.sh(kolor, 0.45), dict(kind="gladki", edge=1)),
             (R.E(w - r - w * 0.02, h * 0.3, w * 0.034, w * 0.034), (222, 206, 170), dict(edge=1)), (R.E(w - r - w * 0.02, h * 0.52, w * 0.034, w * 0.034), (222, 206, 170), dict(edge=1))]
    im = KL.sklej(w, h, parts, seed)
    return KL.wytnij(im, [(r, r, x1, h - r)])


def _ekran_tlo(w, h, kol, seed):
    return KL.sklej(w, h, [(R.R(0, 0, w, h), kol, dict(kind="gladki", contrast=0.4))] + [(R.R(0, y, w, y + 3), KL.sh(kol, 0.86), dict(kind="gladki", cien=0)) for y in range(4, int(h), 12)], seed)


def s_hak_obelgi(st, w, t, T):
    """Z → D: ekrany zapalają się po kolei; na „insulted” Jobs i Gates mówią na zmianę, między ekranami lecą strzałki; na „court” na
    środkowym ekranie uderza młotek i wszystkie odbiorniki podskakują."""
    t_i, t_c = sl("hak_obelgi", "insulted"), sl("hak_obelgi", "court")
    A.kadr(st, t, T, "PS", na=(640, 330), do=(640, 366), typ_do="Z", ruch_="przejazd", od=0.3, przez=t_c - 0.3, seed=23, wstrzas=[(t_c, 9.0), (t_c + 0.45, 6.0)])
    st.put(KL.spr("za ekranami", KL.sklej(80, 45, [(KL.R(0, 0, 80, 45), (20, 18, 24), dict(kind="gladki"))], 3)), 640, 360, W.P_KOR - 0.05, w=2600, anchor=(0.5, 0.5), shadow=None)
    pod = -7 * A.puls(t, t_c, 0.05, 0.02, 0.18) - 5 * A.puls(t, t_c + 0.45, 0.05, 0.02, 0.18)
    on = lambda i: A.okno(t, 0.04 * i, 0.04 * i + 0.1)  # noqa: E731
    # obraz na dwóch wielkich ekranach
    lj = (int((t - t_i) / 0.62) % 2 == 0) if t >= t_i else None
    for n, key, kol, flip in (("L", "jobs90", (232, 158, 92), 1), ("P", "gates95", (86, 158, 156), -1)):
        x0, y0, x1, y1 = EKR[n]
        st.put(KL.spr(f"tło {n}", _ekran_tlo(260, 200, kol, 703)), (x0 + x1) / 2, (y0 + y1) / 2 + pod, W.P_KOR - 0.01, w=270, anchor=(0.5, 0.5), shadow=None)
        mowi = lj is not None and lj == (n == "L")
        K.lalka(st, t, key, key, (x0 + x1) / 2 - 10 * flip, h=430, y=y0 + 0.892 * 430 + 74 + pod, rzad="korytarz", flip=flip, mina="zlosc" if (mowi or t >= t_i) else "neutral",
                mowi=(0, T) if mowi else None, przod=A.wskazuje(t, t_i, kat=70 + 18 * mowi), lean=4 * flip * mowi)
    # środkowy ekran: młotek
    x0, y0, x1, y1 = EKR["S"]
    st.put(KL.spr("tło S", _ekran_tlo(170, 130, (150, 60, 56), 705)), (x0 + x1) / 2, (y0 + y1) / 2 + pod, W.P_KOR - 0.01, w=160, anchor=(0.5, 0.5), shadow=None)
    st.put(KL.spr("klocek sądu", KL.sklej(80, 22, [(KL.R(0, 0, 80, 22), (96, 58, 40), dict(edge=2))], 7)), (x0 + x1) / 2 + 8, y1 - 8 + pod, W.P_KOR, w=70, anchor=(0.5, 1.0), shadow=(2, 3, 3, 0.4))
    kat = -48 + 48 * max(A.puls(t, t_c - 0.07, 0.07, 0.1, 0.18), A.puls(t, t_c + 0.38, 0.07, 9, 0.2)) + 4 * math.sin(t * 3)
    st.put(KL.spr("młotek", R.mlotek()), x0 + 14, y1 - 30 + pod, W.P_KOR + 0.001, w=108, anchor=(0.02, 0.5), rot=kat, shadow=(2, 3, 3, 0.4))
    # regał i odbiorniki
    W.sciana(st, KL.sciana(W.SC_W, W.SC_H, (34, 30, 36), wzor="listwy", wzor_kolor=(26, 22, 28), otwory=[("otwor", (a - 8, b - 14, c + 8, d + 14)) for a, b, c, d in EKR.values()], opaska=(34, 30, 36),
                           x0=W.SC_X0, y0=W.SC_Y0, seed=707))
    for y in (152, 404, 540, 648):
        W.deko(st, f"półka {y}", KL.sklej(1500, 16, [(KL.R(0, 0, 1500, 16), (70, 54, 48), dict(edge=2))], 709), 640, y, w=1500, napisy=False)
    for i, (n, (a, b, c, d)) in enumerate(EKR.items()):
        ww, hh = c - a, d - b
        sw = (ww + 36) / 0.86
        W.deko(st, f"odbiornik {n}", odbiornik(int(sw), hh + 36, (138, 88, 54) if n != "S" else (92, 70, 62)), a - 18, b - 18 + pod, w=sw, anchor=(0.0, 0.0), napisy=False)
        k = on(2 + i)
        if k < 1:
            st.put(KL.spr("ekran zgaszony", KL.sklej(60, 40, [(KL.R(0, 0, 60, 40), (30, 34, 38), dict(kind="gladki"))], 9)), (a + c) / 2, (b + d) / 2, W.P_DEKO - 0.001, w=ww, sy=1.0 * hh / ww * 1.5,
                   anchor=(0.5, 0.5), alpha=1 - k, shadow=None)
        st.put(W.J.glow(), (a + c) / 2, (b + d) / 2 + pod, W.P_DEKO + 0.004, w=ww * 2.0, anchor=(0.5, 0.5), mode="add", alpha=(0.2 + 0.05 * math.sin(t * 23 + i)) * k, shadow=None,
               tint=((1.0, 0.7, 0.4), (0.5, 0.95, 0.95), (1.0, 0.45, 0.4))[i])
    for i, (x, y, ww, hh) in enumerate(MALE):
        p2 = pod * (0.7 + 0.5 * ((i * 0.37) % 1))
        W.deko(st, f"mały {i}", odbiornik(ww, hh, ((110, 74, 52), (76, 72, 78), (140, 98, 62))[i % 3], seed=711 + i % 4), x, y + p2, w=ww, napisy=False)
        k = on(5 + i)
        kol = ((236, 176, 90), (96, 186, 180), (214, 104, 84), (150, 170, 196))[(i + int(t * 1.4 + i * 0.7)) % 4]
        st.put(KL.spr(f"ekran {kol}", _ekran_tlo(150, 110, kol, 713)), x - ww * 0.07, y + 18 + p2, W.P_DEKO - 0.002, w=ww * 0.86 - 30, sy=(hh - 34) / ((ww * 0.86 - 30) * 110 / 150), anchor=(0.5, 0.0), alpha=k, shadow=None)
        st.put(W.J.glow(), x, y + hh / 2, W.P_DEKO + 0.003, w=ww * 1.7, anchor=(0.5, 0.5), mode="add", alpha=0.13 * k, shadow=None, tint=tuple(c / 255 for c in kol))
    # strzałki między ekranami
    if t >= t_i:
        for j in range(8):
            t0 = t_i + 0.31 * j + 0.1
            if t0 <= t < t0 + 0.5:
                wp = int(0.31 * j / 0.62) % 2 == 0
                a, b = ((560, 280 + 14 * (j % 3)), (742, 300)) if wp else ((720, 286 + 14 * (j % 3)), (536, 306))
                x, y, _ = R.lot(t, t0, 0.42, a, b, 46)
                x2, y2, _ = R.lot(t + 0.02, t0, 0.42, a, b, 46)
                st.put(KL.spr("strzałka", R.strzalka(R.NITKA if wp else (70, 128, 122))), x, y, W.P_LALKI, w=74, anchor=(0.5, 0.5), sx=1 if wp else -1,
                       rot=math.degrees(math.atan2(y2 - y, abs(x2 - x) + 1e-6)) * (1 if wp else -1), shadow=(3, 5, 4, 0.4))
    W.swiatlo(st, w, t, dim=1.02, extra=(1.0, 0.98, 1.03))
