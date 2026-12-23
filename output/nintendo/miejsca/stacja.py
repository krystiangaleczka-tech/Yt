"""Miejsce: stacja benzynowa bez paliwa o świcie, 1973 (PLAN_MIEJSC: stacja, plener, jedno ujęcie).

Znak rozpoznawczy: kartka NO GAS na dystrybutorze. Paleta: róż świtu, szary beton, auta w przygaszonych barwach.
Ujęcia: dlug_ropa (PO: NO GAS, kolejka bez końca, jedna kropla, telegramy CANCELLED na szybach).
"""
import math

import wspolne as W
from wspolne import A, K, KL, P, sl

MIEJSCE = "stacja"
PLENER = True
BETON, ROZ = (176, 170, 172), (1.10, 0.94, 0.98)
AUTA = ((178, 92, 80), (112, 138, 150), (206, 178, 120), (96, 116, 104), (190, 190, 186), (140, 96, 120))
Y_KOL = 640  # koła pierwszego rzędu
SZYBA = (0.79, 0.27)  # środek przedniej szyby na arkuszu auta (ułamek)


@KL.klocek
def auto73(i=0, seed=7201):
    """Auto z 1973 r. (arkusz 400 × 170), przodem w prawo, przednia szyba pochylona i duża (na niej lądują telegramy)."""
    k = AUTA[i]
    parts = [(KL.P([(96, 74), (132, 18), (262, 18), (322, 74)]), KL.sh(k, 1.05), dict(edge=2)), (KL.P([(116, 72), (142, 28), (190, 28), (190, 72)]), (150, 176, 190), dict(kind="gladki")), (KL.P([(202, 72), (202, 28), (246, 28), (258, 72)]), (150, 176, 190), dict(kind="gladki")),
             (KL.P([(268, 72), (254, 26), (264, 24), (314, 72)]), (190, 210, 220), dict(edge=1, kind="gladki")), (KL.E(226, 56, 13, 15), (214, 172, 140), dict(edge=1)), (KL.R(210, 68, 244, 76), KL.sh(k, 0.5)),
             (KL.P([(6, 84), (30, 72), (372, 74), (396, 90), (396, 136), (4, 136)]), k, dict(edge=2, shade=0.2)), (KL.R(4, 104, 396, 112), KL.sh(k, 0.72), dict(cien=0)), (KL.R(-2, 124, 30, 140), (200, 200, 206), dict(edge=1)), (KL.R(370, 124, 402, 140), (200, 200, 206), dict(edge=1)),
             (KL.E(386, 98, 10, 11), (255, 240, 190), dict(edge=1)), (KL.R(4, 90, 14, 104), (190, 44, 40), dict(edge=1))]
    for x in (92, 312):
        parts += [(KL.E(x, 138, 31, 30), (40, 38, 44), dict(edge=1)), (KL.E(x, 138, 14, 14), (206, 206, 212), dict(edge=1))]
    return KL.sklej(400, 170, parts, seed + i)


@KL.klocek
def dystrybutor(seed=7211):
    """Dystrybutor (arkusz 150 × 330): czerwono-kremowa szafka, okrągła lampa u góry, okienko z zerami, bez napisów firmowych."""
    im = KL.sklej(150, 330, [(KL.E(75, 34, 32, 32), (250, 240, 214), dict(edge=2, shade=0.1)), (KL.R(62, 62, 88, 78), (120, 120, 126)), (KL.M(KL.R(16, 76, 134, 324), KL.R(8, 312, 142, 330)), (196, 66, 56), dict(edge=2, shade=0.14)), (KL.R(28, 92, 122, 144), (40, 40, 48), dict(edge=2)),
                             (KL.R(24, 158, 126, 300), (240, 230, 208), dict(edge=1)), (KL.R(128, 150, 146, 204), (70, 70, 78), dict(edge=1))], seed)
    return KL.warstwa(im, lambda d: [d.text((36, 100), "0 0 0", font=KL.font(30, 800), fill=(250, 214, 130, 255)), d.line([(75, 6), (75, 60)], fill=(206, 80, 66, 160), width=8)])


@KL.klocek
def koncowka(seed=7213):
    """Pistolet węża (90 × 54), wylot w lewo w dół."""
    return KL.sklej(90, 54, [(KL.P([(4, 44), (12, 34), (50, 14), (58, 26), (16, 50)]), (170, 172, 178), dict(edge=1)), (KL.P([(44, 6), (84, 10), (86, 26), (50, 30)]), (54, 54, 62), dict(edge=1)), (KL.L([(56, 30), (72, 42), (84, 28)], 5), (54, 54, 62), dict(edge=1))], seed)


@KL.klocek
def kartka_nogas(seed=7215):
    im = KL.sklej(150, 104, [(KL.R(3, 14, 147, 102), (252, 246, 228), dict(edge=1, kind="gladki")), (KL.P([(56, 4), (96, 7), (94, 26), (55, 22)]), (222, 208, 160), dict(cien=0.25))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (75, 60), "NO GAS", 31, (190, 40, 36), waga=900))


@KL.klocek
def telegram(seed=7217):
    """Telegram (170 × 84): żółtawy papier, pasek i napis CANCELLED."""
    im = KL.sklej(170, 84, [(KL.R(2, 2, 168, 82), (244, 228, 176), dict(edge=1, kind="gladki")), (KL.R(2, 10, 168, 22), (60, 88, 120), dict(cien=0))], seed)
    return KL.warstwa(im, lambda d: (KL.napis(d, (85, 50), "CANCELLED", 26, (186, 36, 34), waga=900), d.line([(20, 70), (150, 70)], fill=(120, 110, 90, 150), width=2)))


@KL.klocek
def wiata(seed=7219):
    """Zadaszenie stacji (900 × 120): betonowa płyta z różowym pasem i rzędem zgaszonych lamp."""
    return KL.sklej(900, 120, [(KL.P([(0, 30), (30, 0), (870, 0), (900, 30)]), KL.sh(BETON, 1.12), dict(edge=2)), (KL.R(0, 28, 900, 78), BETON, dict(edge=2, shade=0.1)), (KL.R(0, 44, 900, 58), (206, 86, 84), dict(edge=1)), *[(KL.R(80 + 180 * i, 76, 170 + 180 * i, 90), (120, 118, 124), dict(edge=1)) for i in range(5)]], seed)


def scena(st, w, t):
    W.niebo(st, "zmierzch" if "zmierzch" in KL.NIEBA else "dzien", seed=7221, tint=(1.16, 1.02, 1.06))
    st.put(KL.spr("słońce świtu", W.arkusz(200, 200, [(KL.E(100, 100, 96, 96), (255, 206, 160), dict(edge=2))], 7223)), 930, 330, W.P_WIDOK - 0.05, h=170, anchor=(0.5, 0.5), shadow=None)
    st.put(W.J.glow(), 930, 330, W.P_WIDOK - 0.049, w=1000, anchor=(0.5, 0.5), mode="add", alpha=0.5, shadow=None, tint=(1.0, 0.66, 0.5))
    for i, (x, h, k, pp) in enumerate(((-80, 150, (150, 120, 140), 0.44), (520, 190, (166, 132, 146), 0.42), (1120, 160, (150, 120, 140), 0.44), (1500, 190, (166, 132, 146), 0.42))):
        st.put(KL.spr(f"wzgórze {i % 2}", W.arkusz(800, 200, [(KL.P([(0, 200), (120, 90), (300, 20), (470, 70), (640, 40), (800, 200)]), k, dict(edge=2))], 7225 + i % 2)), x, 520, pp, h=h, anchor=(0.5, 1.0), shadow=None)
    st.put(KL.spr("jezdnia i plac", KL.ulica(2800, 280, 0.12, (146, 140, 146), (190, 182, 182), (214, 206, 204), "pasy", seed=7227), rim=0, crop=False, pad=0), 640, 500, 0.62, w=2800, anchor=(0.5, 0.0), shadow=None)


def s_dlug_ropa(st, w, t, T):
    """PO, odjazd, zawieszka OIL CRISIS, 1973: świt, pracownik stacji wiesza na dystrybutorze kartkę NO GAS, za nim kolejka aut bez końca;
    na „hit” z węża spada jedna kropla; na „orders were cancelled” wiatr wnosi z lewej telegramy; na „one after another” oklejają szyby aut."""
    t_h, t_o, t_a = sl("dlug_ropa", "hit"), sl("dlug_ropa", "orders"), sl("dlug_ropa", "one")
    A.kadr(st, t, T, "PO", na=A.tor(t, (0.0, (470, 462)), (t_h, (500, 470)), (t_o, (600, 440)), (T, (690, 400))), ruch_="stoi", seed=703, wejscie=(-40, 0, 0.6))
    W.zbliz(st, A.tor(t, (0.0, 1.50), (t_h + 0.4, 1.44), (t_a, 1.10), (T, 1.0)))
    scena(st, w, t)
    r = W.SW._rnd
    # druga nitka kolejki: w głębi, coraz mniejsza, ginie we mgle
    for i in range(11):
        q = i / 10
        h = 84 - 56 * q
        st.put(KL.spr(f"auto {(i * 2 + 1) % 6}", auto73((i * 2 + 1) % 6), rim=1), 1400 - 1500 * q ** 0.8 - 5 * t, 560 - 44 * q, 0.655 - 0.05 * q, h=h, anchor=(0.5, 1.0), alpha=1 - 0.45 * q, shadow=(2, 3, 5, 0.3), tint=(1 + 0.12 * q, 1.0, 1 + 0.06 * q))
    for i, (x, y, a) in enumerate(((200, 520, 0.4), (760, 505, 0.5), (1240, 525, 0.4), (-200, 510, 0.5))):  # mgła świtu
        st.put(KL.spr("mgła", KL.plama(900, 120, (255, 226, 226))), x + 14 * t, y, 0.658, w=1000, anchor=(0.5, 0.5), alpha=a, shadow=None)
    W.deko(st, "wiata", wiata(), 560, 64, w=980, p=0.70, napisy=False)
    for x in (200, 930):
        st.put(KL.spr("słup wiaty", W.arkusz(34, 560, [(KL.R(3, 0, 31, 560), BETON, dict(edge=2, shade=0.1))], 7229)), x, 600, 0.699, h=470, anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.35))
    # pierwszy rząd: auta zderzak w zderzak, drgają silnikami; szyby zaklejane po kolei od lewej
    XA = [-460 + 372 * i for i in range(6)]
    PA = 0.735
    for i, x in enumerate(XA):
        x += 10 * A.gladko(A.okno(t, 0.2 + 0.12 * i, 0.7 + 0.12 * i))
        W.deko(st, f"auto w kolejce {i}", auto73(i), x, Y_KOL + 8 + 0.8 * math.sin(t * 24 + i), h=158, p=PA + 0.0004 * i, anchor=(0.5, 1.0), napisy=False)
        for j in range(3):  # telegramy na przedniej szybie i drzwiach
            tz = t_a - 0.12 + 0.17 * i + 0.22 * j
            w0 = tz - 0.75
            if t < w0 - 0.2:
                continue
            q = A.okno(t, w0, tz)
            cx, cy = x + (0.735 - 0.5 + (0.0, -0.20, 0.10)[j]) * 372, Y_KOL + 8 - 158 + (46, 60, 88)[j]
            ax, ay = cx - 900, cy - 210 + 90 * r(i * 3 + j)
            xx = ax + (cx - ax) * q
            yy = ay + (cy - ay) * q ** 1.6 + 34 * math.sin(q * 9 + i + j) * (1 - q)
            lep = q >= 1
            st.put(KL.spr("telegram", telegram()), xx, yy, PA + 0.012 + 0.0003 * (3 * i + j), w=104, anchor=(0.5, 0.5), rot=((10, -12, 6)[j] + 6 * math.sin(i)) if lep else 60 * math.sin(q * 11 + j), sx=1.0 if lep else 0.5 + 0.5 * abs(math.cos(q * 10 + i)), shadow=(2, 3, 4, 0.35))
    for i in range(16):  # reszta telegramów leci z wiatrem przez cały kadr
        t0 = t_o - 0.12 + 0.17 * i
        dt = t - t0
        if 0 <= dt < 2.6:
            st.put(KL.spr("telegram", telegram()), -260 + 760 * dt, 150 + 330 * r(7300 + i) + 46 * math.sin(dt * 5 + i), (0.745, 0.80, 0.70)[i % 3] + 0.0002 * i, w=(100, 118, 84)[i % 3], anchor=(0.5, 0.5), rot=50 * math.sin(dt * 5 + i * 2), sx=0.35 + 0.65 * abs(math.cos(dt * 6 + i)), shadow=(2, 4, 5, 0.3))
    # dystrybutor, wąż, kropla
    X_D = 420
    W.deko(st, "dystrybutor", dystrybutor(), X_D, W.STOPY - 26, h=330, p=0.775, anchor=(0.5, 1.0), napisy=False)
    st.put(KL.spr("wysepka", W.arkusz(420, 44, [(KL.R(0, 0, 420, 44), KL.sh(BETON, 1.1), dict(edge=2, shade=0.1))], 7231)), X_D, W.STOPY - 34, 0.774, w=420, anchor=(0.5, 0.0), shadow=(2, 3, 6, 0.3))
    KX, KY = X_D - 96, 556 + 3 * math.sin(t * 2.2)
    W.kabel(st, [(X_D + 62, 540), (X_D + 104, 640), (X_D + 10, 668), (X_D - 66, 640), (KX + 34, KY - 6)] if False else [(X_D - 56, 500), (X_D - 74, 440), (X_D - 100, 450), (X_D - 96, 510), (KX + 26, KY - 14)], 0.7765, width=9, color=(46, 44, 52))
    W.rzecz(st, t, "pistolet węża", koncowka(), KX, KY, 46, 0.777, anchor=(0.5, 0.4), rot=-24)
    tk = t_h - 0.02
    ros = A.okno(t, tk - 0.8, tk)
    WX, WY = KX - 32, KY + 24
    if t < tk:
        st.put(KL.spr("kropla benzyny", kropla_benzyny()), WX, WY - 3, 0.7775, h=8 + 34 * ros, anchor=(0.5, 0.0), shadow=None)
    else:
        dy = 620 * (t - tk) ** 2
        if WY + dy < 668:
            st.put(KL.spr("kropla benzyny", kropla_benzyny()), WX, WY + dy, 0.7775, h=42, anchor=(0.5, 0.0), shadow=None)
        else:
            tp = t - tk - math.sqrt((668 - WY) / 620)
            st.put(KL.spr("plamka benzyny", W.arkusz(70, 20, [(KL.E(35, 10, 33, 8), (110, 90, 120), dict(edge=1, kind="gladki"))], 7233)), WX, 670, 0.7775, w=84 * min(1.0, 0.3 + tp * 6), anchor=(0.5, 0.5), shadow=None)
            for s_ in (-1, 0, 1):
                if tp < 0.3:
                    st.put(KL.spr("kropla benzyny", kropla_benzyny()), WX + 90 * s_ * tp, 662 - 110 * tp + 420 * tp * tp, 0.7776, h=17, anchor=(0.5, 0.5), shadow=None)
    # pracownik wiesza kartkę
    KAR = (X_D + 2, 520)
    wiesza = t < 0.62
    X_P = 560
    cel = A.tor(t, (0.0, (X_D + 92, 540)), (0.42, (KAR[0] + 60, KAR[1])), (0.62, (KAR[0] + 60, KAR[1])), (1.0, (X_P - 34, 590)), (t_h, (X_P - 34, 590)), (t_o + 0.1, (X_P - 34, 590)), (t_o + 0.5, (X_P - 62, 416)), (T, (X_P - 58, 420)))
    ZDZ = t_o + 0.45
    szk = K.lalka(st, t, "stacja_prac", "stacja_prac", X_P, h=316, flip=-1.0 if t < ZDZ - 0.25 else 1.0, wejscie=False, przod=W.dosieg(cel) if t < ZDZ - 0.25 else A.tor(t, (ZDZ - 0.25, 20), (ZDZ + 0.15, 128), (T, 122)), tyl=A.tor(t, (0, 14), (t_o, 10), (ZDZ, 24)),
                  mina=[(0.0, "neutral"), (t_h - 0.1, "zdziwienie"), (t_a, "zlosc" if False else "zdziwienie")], lean=A.tor(t, (0, 6), (0.62, 5), (1.0, 0), (t_h, 5), (t_h + 0.7, 3), (t_o, 0), (ZDZ, -4)), kiwa=A.tor(t, (0, -2), (0.7, 0), (t_h - 0.15, 10), (t_o - 0.1, 14), (ZDZ, -8), (T, -4)))
    kx, ky = (szk["przod"]["dlon"][0] - 60, szk["przod"]["dlon"][1]) if wiesza and szk else KAR
    W.deko(st, "kartka NO GAS", kartka_nogas(), kx, ky, h=92, p=W.P_LALKI + 0.004 if wiesza else 0.7785, anchor=(0.5, 0.5), rot=A.tor(t, (0, -7), (0.5, -2), (0.75, 4), (0.95, -1.5)) + (1.6 * math.sin(t * 5) if t > t_o else 0), oprocz=("stacja_prac",), napisy=t > 0.5)
    W.zawieszka_czas(st, t, "OIL CRISIS, 1973", 0.0, 2.6, x=800, y=196)
    W.swiatlo(st, w, t, dim=1.0, extra=ROZ)


@KL.klocek
def kropla_benzyny(seed=7235):
    return KL.sklej(26, 36, [(KL.M(KL.E(13, 24, 11, 11), KL.P([(13, 1), (21, 18), (5, 18)])), (120, 150, 214), dict(edge=1)), (KL.E(9, 24, 3, 4), (240, 230, 250), dict(cien=0))], seed)
