"""Miejsce: scena konferencji, maj 2007.

Głęboki fiolet, dwa czerwone fotele, stolik z wodą, widownia. Ujęcia: pie_woda, d5_dwoje, d5_piosenka.
"""
import math

import rekwizyty as R
import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "scena07"
XL, XR = 480, 800
SIED = 616


@KL.klocek
def fotel07(seed=3201):
    """Czerwony fotel konferencji (arkusz 200 × 210)."""
    k = (196, 44, 46)
    return KL.sklej(200, 210, [(KL.L([(100, 170), (100, 200)], 10), (150, 152, 160)), (KL.R(50, 196, 150, 210), (150, 152, 160), dict(edge=1)), (KL.P([(28, 20), (60, 2), (140, 2), (172, 20), (180, 150), (20, 150)]), k, dict(edge=2, shade=0.2)), (KL.R(14, 96, 48, 168), KL.sh(k, 1.12), dict(edge=2)), (KL.R(152, 96, 186, 168), KL.sh(k, 1.12), dict(edge=2)),
                               (KL.R(44, 118, 156, 174), KL.sh(k, 1.2), dict(edge=2))], seed)


@KL.klocek
def plomien(i, seed=3203):
    c = ((226, 70, 40), (240, 130, 44), (250, 190, 70))[i]
    return KL.sklej(90, 160, [(KL.P([(8, 158), (2, 110), (22, 70), (18, 40), (40, 4), (46, 48), (62, 24), (70, 74), (88, 112), (80, 158)]), c, dict(edge=2, shade=0.2)), (KL.P([(26, 158), (24, 124), (42, 84), (52, 112), (64, 128), (62, 158)]), KL.mix(c, (255, 230, 140), 0.5), dict(edge=1))], seed + i)


@KL.klocek
def reka_piekla(i, seed=3207):
    sk, r = ((238, 180, 150), (170, 116, 84), (226, 160, 130))[i], ((120, 130, 150), (90, 110, 90), (140, 110, 120))[i]
    return KL.sklej(60, 200, [(KL.P([(16, 70), (44, 70), (50, 200), (10, 200)]), r, dict(edge=2, shade=0.2)), (KL.P([(18, 40), (44, 38), (46, 74), (16, 76)]), sk, dict(edge=1))] + [(KL.R(16 + 8 * k, 6 + 6 * abs(k - 1.5), 22 + 8 * k, 44), sk, dict(edge=1, cien=0.2)) for k in range(4)] + [(KL.E(30, 58, 3, 5), (190, 220, 236), dict(edge=0))], seed + i)


@KL.klocek
def droga(seed=3211):
    """Długa kręta droga od horyzontu do foteli (arkusz 900 × 420)."""
    lewa, prawa, srod = [], [], []
    for i in range(41):
        u = i / 40
        y = 6 + 412 * u ** 1.25
        cx = 450 + (190 - 60 * u) * math.sin(u * 8.4) * (0.35 + u) * (1 - u ** 4)
        ww = 6 + 88 * u ** 1.4
        lewa.append((cx - ww, y)); prawa.append((cx + ww, y)); srod.append((cx, y, ww))
    parts = [(KL.P([(0, 420), (0, 120), (200, 40), (450, 4), (700, 40), (900, 120), (900, 420)]), (96, 82, 120), dict(edge=2, shade=0.2)), (KL.P(lewa + prawa[::-1]), (222, 190, 138), dict(edge=2, kind="gladki"))]
    for i in range(3, 40, 4):
        x, y, ww = srod[i]
        parts.append((KL.R(x - ww * 0.06 - 1, y - 3 - 5 * i / 40, x + ww * 0.06 + 1, y + 3 + 6 * i / 40), (250, 244, 224), dict(kind="gladki", cien=0.1, edge=0)))
    return KL.sklej(900, 420, parts, seed)


@KL.klocek
def droga_przod(seed=3213):
    """Bardzo krótki odcinek przed fotelami, kończy się w pół kroku (arkusz 300 × 60)."""
    return KL.sklej(300, 60, [(KL.P([(40, 0), (260, 0), (286, 44), (240, 58), (200, 46), (150, 59), (96, 47), (60, 58), (14, 46)]), (222, 190, 138), dict(edge=2, kind="gladki")), (KL.R(144, 6, 156, 26), (250, 244, 224), dict(kind="gladki", edge=0))], seed)


def scena(st, w, t, widownia_=True, cieplo=0.0, czerwien=0.0, y_wid=676, x_stolik=640):
    kol = KL.mix((74, 58, 116), (140, 40, 40), 0.75 * czerwien)
    W.sciana(st, KL.sciana(W.SC_W, W.SC_H, kol, wzor="listwy", wzor_kolor=KL.sh(kol, 0.86), cokol=(576, KL.sh(kol, 0.55)), x0=W.SC_X0, y0=W.SC_Y0, seed=3215))
    for i, x in enumerate((160, 1120)):
        W.deko(st, f"panel {i}", KL.sklej(180, 380, [(KL.R(0, 0, 180, 380), KL.sh(kol, 1.3), dict(edge=2, shade=0.2)), (KL.R(20, 24, 160, 356), KL.sh(kol, 1.12), dict(edge=1))], 3217), x, 140, h=380, napisy=False)
    W.podloga(st, KL.podloga(2400, 170, "wykladzina", KL.mix((92, 70, 130), (176, 40, 34), czerwien), seed=3219))
    for x in (XL, XR):
        st.put(KL.spr("snop konferencji", KL.snop(300, 520, (255, 236, 206) if cieplo < 0.5 else (255, 206, 140))), x, -40, W.P_LALKI + 0.012, h=780, anchor=(0.5, 0.0), mode="add", alpha=0.3 - 0.1 * cieplo, shadow=None)
    W.rzecz(st, t, "stolik", KL.sklej(110, 110, [(KL.R(50, 12, 60, 100), (150, 152, 160)), (KL.R(26, 98, 84, 110), (150, 152, 160), dict(edge=1)), (KL.R(0, 0, 110, 16), (236, 232, 240), dict(edge=2))], 3221), x_stolik, 704, 104, W.P_LALKI - 0.004)
    if widownia_:
        st.put(KL.spr("widownia 07", R.widownia(1700, 150, 17, (32, 24, 50), seed=3223)), 640, y_wid, W.P.rampa + 0.014, w=1600, anchor=(0.5, 0.0), shadow=None)


def fotele(st, t, ktore=(XL, XR)):
    for i, x in enumerate(ktore):
        W.rzecz(st, t, f"fotel {i}", fotel07(), x, 706, 206, W.P_LALKI - 0.005)


def siedzi(st, t, nz, key, x, **kw):
    return K.lalka(st, t, nz, key, x, y=W.y_siedzi(key, 312, SIED), siedzi=True, nogi=706, **kw)


def s_pie_woda(st, w, t, T):
    """PŚ: Jobs mówi do sali; na „like” scena pod nim robi się czerwona i wyrastają papierowe płomienie; na „water” podaje w dół szklankę
    z lodem; na „hell” z zapadni wysuwają się ręce spoconych ludzi z laptopami i sięgają po nią."""
    t_l, t_w, t_h = sl("pie_woda", "like"), sl("pie_woda", "water"), sl("pie_woda", "hell")
    A.kadr(st, t, T, "PP", na=(600, 390), do=(540, 430), typ_do="PB", ruch_="przejazd", od=t_l - 0.2, przez=1.0, seed=143, wejscie=(-110, 0, 1.1))
    cz = A.okno(t, t_l - 0.05, t_l + 0.4)
    scena(st, w, t, widownia_=False, czerwien=round(cz * 4) / 4, x_stolik=318)
    fotele(st, t)
    # zapadnia z prawej strony fotela
    XZ = 640 - 14
    if cz > 0:
        st.put(KL.spr("zapadnia", KL.sklej(300, 40, [(KL.P([(20, 2), (280, 2), (298, 38), (2, 38)]), (60, 14, 14), dict(edge=2, kind="gladki"))], 3225)), XZ, 690, W.P_LALKI - 0.0045, w=300 * cz, anchor=(0.5, 0.5), shadow=None)
        st.put(W.J.glow(), XZ, 660, W.P_LALKI + 0.02, w=900, anchor=(0.5, 0.5), mode="add", alpha=0.42 * cz, shadow=None, tint=(1.0, 0.36, 0.16))
        for i in range(15):
            x = 60 + 84 * i
            q = A.ruch(A.okno(t, t_l + 0.03 * ((i * 5) % 9), t_l + 0.35 + 0.03 * ((i * 5) % 9)), 0, 0.1)
            h = (110 + 50 * ((i * 7) % 3)) * q * (1 + 0.14 * math.sin(t * 9 + i * 2))
            if q > 0.02:
                przed = i % 2 == 0
                st.put(KL.spr(f"płomień {i % 3}", plomien(i % 3)), x, 716 if przed else 640, W.P_PRZOD + 0.01 if przed else W.P.wzgorza + 0.02, h=h * (0.8 if przed else 1.1), anchor=(0.5, 1.0), rot=6 * math.sin(t * 7 + i), shadow=(2, 5, 5, 0.3))
    pod = A.gladko(A.okno(t, t_w - 0.2, t_w + 0.35))
    j = siedzi(st, t, "jobs07", "jobs07", XL, flip=1, lean=3 + 13 * pod, przod=(lambda s: s["punkt"](230 + 12 * math.sin(t * 5), 268 + 18 * math.sin(t * 6.1))) if pod <= 0 else (lambda s: (s["x"] + 40 + 62 * pod, 540 + 38 * pod)), tyl=(lambda s: s["punkt"](180, 392)), mina=[(0, "neutral"), (t_l, "radosc")], mowi=(0.0, T - 0.8), kiwa=5 * math.sin(t * 4))
    hx, hy = j["przod"]["dlon"]
    W.rzecz(st, t, "szklanka", R.szklanka(), hx + 18, hy + 32, 50, W.P_LALKI + 0.006, rot=4 * math.sin(t * 5))
    # ręce z zapadni
    for i in range(6):
        k = A.ruch(A.okno(t, t_h - 0.15 + 0.05 * i, t_h + 0.2 + 0.05 * i), 0, 0.12)
        if k > 0:
            x = XZ - 86 + 46 * i
            st.put(KL.spr(f"ręka piekła {i % 3}", reka_piekla(i % 3)), x + 6 * math.sin(t * 8 + i), 706 + 110 * (1 - k) + 6 * math.sin(t * 10 + 2 * i), W.P_LALKI + 0.007 + 0.0002 * i, h=150 + 22 * (i % 3), anchor=(0.5, 1.0), rot=12 * math.sin(t * 7 + i * 1.7) - (x - (XL + 130)) * 0.09, shadow=(2, 4, 4, 0.35))
    k = A.ruch(A.okno(t, t_h, t_h + 0.35), 0, 0.1)
    if k > 0:
        W.rzecz(st, t, "laptop z piekła", KL.laptop(200, 140, seed=3227), XZ + 146, 712 + 90 * (1 - k), 74, W.P_LALKI + 0.0075, rot=10 * math.sin(t * 6))
    st.put(KL.spr("krawędź zapadni", KL.sklej(320, 26, [(KL.R(0, 0, 320, 26), (120, 26, 26) if cz > 0.5 else (92, 70, 130), dict(edge=1))], 3229)), XZ, 706, W.P_LALKI + 0.009, w=310 * max(0.01, cz), anchor=(0.5, 0.0), shadow=None, alpha=min(1.0, cz * 2)) if cz > 0 else None
    W.zawieszka_czas(st, t, "MAY 2007", t0=0.1, trwanie=2.2, x=640, y=86)
    W.swiatlo(st, w, t, dim=0.99, extra=(1.02 + 0.08 * cz, 1.0 - 0.12 * cz, 1.04 - 0.2 * cz))


@KL.klocek
def parasol(i, seed=3231):
    k = ((60, 80, 120), (120, 60, 70), (80, 110, 90))[i]
    return KL.sklej(170, 150, [(KL.R(82, 50, 88, 150), (90, 70, 60)), (KL.P([(2, 66), (16, 34), (50, 10), (85, 2), (120, 10), (154, 34), (168, 66), (140, 58), (112, 66), (85, 58), (58, 66), (30, 58)]), k, dict(edge=2, shade=0.2))], seed + i)


@KL.klocek
def program(seed=3235):
    im = KL.sklej(100, 60, [(KL.R(0, 0, 100, 60), (246, 240, 224), dict(edge=1))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (50, 31), "PROGRAM", 17, (90, 60, 120), waga=900))


def s_d5_dwoje(st, w, t, T):
    """PO: obaj idą z dwóch stron i siadają; na „second” nad sceną zjeżdżają tabliczki 1991 i 2007; na „threw” widownia ostrożnie
    opuszcza trzymane nad głową programy i parasole."""
    t_s, t_t = sl("d5_dwoje", "second"), sl("d5_dwoje", "threw")
    A.kadr(st, t, T, "PO", na=(640, 366), do=(640, 384), ruch_="dojazd", seed=145)
    scena(st, w, t)
    fotele(st, t)
    W.rzecz(st, t, "butelka na stoliku", R.butelka(), 660, 606, 62, W.P_LALKI - 0.003) if t > 2.6 else None
    for nz, key, x, s_ in (("jobs07", "jobs07", XL, 1), ("gates07", "gates07", XR, -1)):
        ts = 2.2 + (0.2 if s_ < 0 else 0)
        if t < ts:
            ch = A.chod(t, (-0.4, 640 - s_ * 700), (ts, x), krok=7, pochyl=3)
            l = K.lalka(st, t, nz, key, flip=s_, przod=lambda s: s["punkt"](206, 300) if s_ < 0 else s["punkt"](190, 380), tyl=14, mina="neutral", **ch)
            if s_ < 0:
                W.w_dloni(st, t, "butelka", R.butelka(), l, (0.5, 0.45), 62, rot=4, napis=False)
        else:
            k = A.gladko(A.okno(t, ts, ts + 0.3))
            yy = W.STOPY + (W.y_siedzi(key, 312, SIED) - W.STOPY) * k
            K.lalka(st, t, nz, key, x, y=yy, siedzi=k > 0.5, nogi=706 if k > 0.5 else None, flip=s_, przod=lambda s: s["punkt"](204, 372), tyl=lambda s: s["punkt"](176, 390), mina=[(0, "neutral"), (t_t + 0.2, "radosc")], kiwa=-9 * A.puls(t, t_t - 0.3, 0.3, 0.6, 0.4), lean=(3 * math.sin(t * 2.6)) if s_ < 0 else 0)
    for i, (r, x) in enumerate((("1991", 520), ("2007", 760))):
        k = W.SW.pr(t, t_s + 0.45 * i, t_s + 0.4 + 0.45 * i)
        if k > 0:
            W.SW.zawies(st, KL.spr(f"tabliczka {r}", R.tabliczka(r, 170, 74, kolor=(250, 240, 214), tusz=(74, 58, 116), seed=3237 + i)), x, 190, W.P_LALKI + 0.02, k, t, seed=5 + i, nazwa=f"tabliczka {r}", h=74)
    # programy i parasole nad głowami
    op = A.gladko(A.okno(t, t_t - 0.1, t_t + 0.9))
    for i in range(13):
        x = 40 + 100 * i
        y = 640 + 90 * min(1, max(0, op * 1.5 - 0.04 * i)) + 5 * math.sin(t * 5 + i)
        im, h = (parasol(i % 3), 120) if i % 3 == 0 else (program(), 46)
        st.put(KL.spr(f"osłona {i % 3}", im), x, y + (26 if i % 3 == 0 else 0), W.P.rampa + 0.013, h=h, anchor=(0.5, 0.5), rot=6 * math.sin(t * 4 + i * 2), shadow=(2, 5, 5, 0.35))
    W.swiatlo(st, w, t, dim=1.0, extra=(1.02, 0.99, 1.03))


def s_d5_piosenka(st, w, t, T):
    """Z na Jobsa: na „friendship” patrzy na Gatesa; na „song” reflektor przygasa do ciepłego; na „road” za fotelami rozwija się papierowa
    droga: długa za nimi i bardzo krótka przed nimi; Gates patrzy na nią i przestaje się kołysać."""
    t_f, t_s, t_r = sl("d5_piosenka", "friendship"), sl("d5_piosenka", "song"), sl("d5_piosenka", "road")
    A.kadr(st, t, T, "Z", na=(520, 420), do=(640, 416), typ_do="PS", ruch_="przejazd", od=t_r - 0.7, przez=1.0, seed=147, wejscie=(-90, 0, 1.0))
    cie = A.gladko(A.okno(t, t_s - 0.1, t_s + 0.8))
    scena(st, w, t, cieplo=cie, y_wid=690)
    fotele(st, t)
    roz = A.gladko(A.okno(t, t_r - 0.15, t_r + 1.2))
    if roz > 0:
        # długa droga rozwija się od foteli ku horyzontowi, krótka przed nimi
        st.put(KL.spr("długa droga", droga(), crop=False), 640, 604, W.P.wzgorza - 0.01, w=900, h=400 * roz, anchor=(0.5, 1.0), shadow=(0, -3, 6, 0.35))
        st.put(KL.spr("krótka droga", droga_przod()), 640, 668, W.P_LALKI + 0.004, w=330 * A.okno(t, t_r + 0.9, t_r + 1.3), anchor=(0.5, 0.0), shadow=(2, 3, 3, 0.3)) if t > t_r + 0.9 else None
        st.put(W.J.glow(), 640, 230, W.P.wzgorza - 0.005, w=700, anchor=(0.5, 0.5), mode="add", alpha=0.36 * roz, shadow=None, tint=(1.0, 0.76, 0.46))
    W.rzecz(st, t, "butelka na stoliku", R.butelka(), 660, 606, 62, W.P_LALKI - 0.003)
    siedzi(st, t, "jobs07", "jobs07", XL, flip=1, przod=lambda s: s["punkt"](208 + 10 * math.sin(t * 2.2), 300 + 12 * math.sin(t * 2.7)), tyl=lambda s: s["punkt"](176, 390), mina=[(0, "neutral"), (t_f, "radosc"), (t_s, "neutral")], mowi=(t_f + 0.3, T - 1.4), kiwa=-4 + 5 * A.puls(t, t_f, 0.3, 0.8, 0.4), lean=4 * A.gladko(A.okno(t, t_f - 0.2, t_f + 0.3)))
    stoi = A.okno(t, t_r + 0.7, t_r + 1.3)
    siedzi(st, t, "gates07", "gates07", XR, flip=-1, przod=lambda s: s["punkt"](204, 372), tyl=lambda s: s["punkt"](176, 390), mina=[(0, "neutral"), (t_f + 0.3, "radosc"), (t_r + 0.8, "neutral")], lean=5 * math.sin(t * 2.6) * (1 - stoi), kiwa=-12 * stoi)
    W.swiatlo(st, w, t, dim=1.0 - 0.1 * cie, extra=(1.02 + 0.08 * cie, 0.99, 1.03 - 0.16 * cie))
