"""Miejsce: sala z długim stołem, dwa wcielenia (PLAN_MIEJSC: spotkanie).

Znak rozpoznawczy: winietki na nitkach (spotkanie prezesów) i las kartek NO (narada w firmie).
Palety: „obiad” — biel obrusa i bordo zasłon, ciepłe lampy; „narada” — goły blat, zimna biel świetlówek.
Ujęcia: auto_sharp (PŚ: PRESIDENT NINTENDO i PRESIDENT SHARP, kalkulator), d_zebranie (PO: pudełeczko, NO, dłonie Yokoia).
"""
import math

import wspolne as W
from pociag import kalkulator
from wspolne import A, K, KL, P, sl

MIEJSCE = "spotkanie"
BORDO, OBRUS, BLAT = (138, 38, 50), (250, 246, 236), (150, 128, 108)
Y_BLAT = 560


@KL.klocek
def zaslony(kolor=BORDO, seed=7501):
    """Ściana z ciężkich zasłon (2000 × 640): fałdy, złoty karnisz i chwosty, u dołu listwa."""
    parts = [(KL.R(0, 0, 2000, 640), KL.sh(kolor, 0.6), dict(cien=0))]
    for i in range(34):
        x = 60 * i - 10
        parts.append((KL.P([(x, 30), (x + 58, 30), (x + 66, 620), (x + 4, 620)]), KL.sh(kolor, (1.12, 0.86, 1.0)[i % 3]), dict(edge=1, shade=0.2)))
    parts += [(KL.R(0, 14, 2000, 40), (206, 164, 84), dict(edge=2))]
    for i in range(6):
        x = 170 + 340 * i
        parts += [(KL.P([(x - 90, 40), (x + 90, 40), (x + 50, 96), (x, 112), (x - 50, 96)]), KL.sh(kolor, 1.25), dict(edge=2, shade=0.2)), (KL.R(x - 5, 108, x + 5, 150), (206, 164, 84), dict(edge=1))]
    parts.append((KL.R(0, 610, 2000, 640), (92, 62, 48), dict(edge=2)))
    return KL.sklej(2000, 640, parts, seed)


@KL.klocek
def sciana_narady(seed=7503):
    """Ściana sali narad (2000 × 640): szaroniebieskie panele, pas okien z żaluzją, listwa, zegar."""
    k = (176, 186, 196)
    parts = [(KL.R(0, 0, 2000, 640), k, dict(cien=0, shade=0.05)), *[(KL.R(200 * i, 0, 200 * i + 5, 640), KL.sh(k, 0.84)) for i in range(10)], (KL.R(0, 470, 2000, 484), KL.sh(k, 0.7), dict(edge=1)), (KL.R(0, 484, 2000, 640), KL.sh(k, 0.82), dict(edge=1))]
    for i in range(4):
        x = 120 + 480 * i
        parts += [(KL.R(x - 10, 110, x + 370, 380), (226, 230, 232), dict(edge=2)), *[(KL.R(x, 120 + 16 * j, x + 360, 131 + 16 * j), (206, 216, 224) if j % 2 else (190, 204, 214), dict(edge=0, cien=0.3)) for j in range(16)]]
    return KL.sklej(2000, 640, parts, seed)


@KL.klocek
def _stol(obrus=True, w=1160, seed=7505):
    """Długi stół od frontu (w × 170): z białym obrusem zwisającym w fałdach albo goły blat na metalowych nogach."""
    if obrus:
        parts = [(KL.P([(6, 20), (w - 6, 20), (w, 168), (0, 168)]), OBRUS, dict(edge=2, shade=0.12)), *[(KL.P([(40 + 90 * i, 26), (52 + 90 * i, 26), (62 + 90 * i, 166), (36 + 90 * i, 166)]), KL.sh(OBRUS, 0.9), dict(cien=0.15)) for i in range(int(w / 90))], (KL.R(0, 0, w, 26), OBRUS, dict(edge=2))]
    else:
        parts = [(KL.R(40, 20, 56, 170), (120, 124, 130), dict(edge=1)), (KL.R(w - 56, 20, w - 40, 170), (120, 124, 130), dict(edge=1)), (KL.R(w / 2 - 8, 20, w / 2 + 8, 170), (120, 124, 130), dict(edge=1)), (KL.R(20, 26, w - 20, 54), KL.sh(BLAT, 0.72), dict(edge=1)), (KL.R(0, 0, w, 28), BLAT, dict(edge=2))]
    return KL.sklej(w, 170, parts, seed + obrus)


def stol(obrus=True, w=1160):
    return _stol(obrus, w), {"blat": (0.0, 10.0, float(w))}


@KL.klocek
def winietka(gora="PRESIDENT", dol="NINTENDO", w=190, h=92, seed=7507):
    """Winietka składana w daszek: dwa wiersze, złota ramka (krój własny); pusta — bez napisów."""
    im = KL.sklej(w, h, [(KL.P([(8, 2), (w - 8, 2), (w - 2, h - 2), (2, h - 2)]), (252, 248, 236), dict(edge=2, kind="gladki")), (KL.P([(14, 9), (w - 14, 9), (w - 10, 14), (10, 14)]), (206, 164, 84), dict(cien=0)), (KL.R(8, h - 13, w - 8, h - 8), (206, 164, 84), dict(cien=0))], seed)
    if not gora:
        return im

    def rys(d):
        if dol:
            KL.napis(d, (w / 2, h * 0.36), gora, min(24, (w - 26) * 1.42 / len(gora)), (90, 74, 66), waga=700)
            KL.napis(d, (w / 2, h * 0.66), dol, min(32, (w - 26) * 1.42 / len(dol)), (150, 40, 44), waga=900)
        else:
            KL.napis(d, (w / 2, h * 0.52), gora, min(34, (w - 22) * 1.42 / len(gora)), (56, 78, 112), waga=900)
    return KL.warstwa(im, rys)


@KL.klocek
def talerz(seed=7509):
    return KL.sklej(120, 34, [(KL.E(60, 18, 58, 14), (236, 238, 240), dict(edge=2)), (KL.E(60, 16, 38, 8), (250, 252, 252), dict(edge=1))], seed)


@KL.klocek
def swiecznik(seed=7511):
    k = (206, 164, 84)
    return KL.sklej(120, 150, [(KL.R(54, 60, 66, 140), k, dict(edge=1)), (KL.E(60, 142, 30, 8), k, dict(edge=1)), (KL.L([(18, 60), (22, 86), (60, 92), (98, 86), (102, 60)], 7), k, dict(edge=1)), *[(KL.R(x - 6, 22, x + 6, 62), (250, 244, 226), dict(edge=1)) for x in (18, 60, 102)], *[(KL.P([(x, 2), (x + 6, 14), (x, 23), (x - 6, 14)]), (255, 196, 80), dict(cien=0)) for x in (18, 60, 102)]], seed)


@KL.klocek
def krzeslo_oparcie(kolor=(120, 44, 50), seed=7513):
    return KL.sklej(130, 260, [(KL.M(KL.R(8, 20, 122, 250), KL.E(65, 24, 57, 20)), (170, 126, 70), dict(edge=2)), (KL.M(KL.R(20, 32, 110, 240), KL.E(65, 36, 45, 14)), kolor, dict(edge=2, shade=0.14)), *[(KL.E(x, y, 4, 4), (226, 186, 110), dict(cien=0.2)) for x in (42, 88) for y in (70, 120, 170)]], seed)


def scena(st, w, t, war="obiad", x_st=640, w_st=1160, dy=0.0):
    if war == "obiad":
        W.sciana(st, zaslony(), x0=-360, y0=-34)
        W.podloga(st, KL.podloga(2400, 170, "wykladzina", (118, 66, 60), (140, 84, 70), seed=7515))
        for i, x in enumerate((230, 1050)):
            W.lampa(st, t, x, KL.lampa("zyrandol", (226, 186, 110), seed=7517), h=150, y=-40, seed=753 + i, alpha=0.34, w_swiatla=620)
    else:
        W.sciana(st, sciana_narady(), x0=-360, y0=-34)
        W.podloga(st, KL.podloga(2400, 170, "wykladzina", (112, 120, 132), (124, 132, 144), seed=7519))
        for i, x in enumerate((120, 640, 1160)):
            W.lampa(st, t, x, KL.lampa("jarzeniowka", (230, 234, 238), seed=7521), h=96, y=-22, seed=757 + i, alpha=0.30, w_swiatla=760, swiatlo_=(0.86, 0.95, 1.0))
    W.mebel(st, t, "stół", f"stol_{war}", stol(war == "obiad", w_st), x_st, 170, glebia=0.0, y=W.STOPY + 8 + dy)
    W.rampa(st)


def s_auto_sharp(st, w, t, T):
    """PŚ, panorama: długi stół z białym obrusem, winietki suną po nim na nitkach jak w grze; na „president” winietka PRESIDENT, NINTENDO staje
    i Yamauchi siada; na „head of Sharp” dosuwa się PRESIDENT, SHARP i siada drugi prezes; na „calculator maker” Yamauchi kładzie między nimi kalkulator."""
    t_p, t_s, t_c = sl("auto_sharp", "president"), sl("auto_sharp", "head"), sl("auto_sharp", "calculator")
    A.kadr(st, t, T, "PS", na=A.tor(t, (0.0, (520, 470)), (t_p, (560, 474)), (t_s, (630, 474)), (t_c - 0.1, (642, 480)), (T, (644, 486))), ruch_="stoi", seed=751, wejscie=(-120, 0, 0.7))
    W.zbliz(st, A.tor(t, (0.0, 1.16), (t_p + 0.3, 1.24), (t_s, 1.16), (t_c - 0.1, 1.24), (t_c + 0.4, 1.52), (T, 1.60)))
    scena(st, w, t)
    YB = W.STOPY + 8 - 170 + 10
    X_N, X_SH = 452, 838
    for i, x in enumerate((X_N, X_SH, 150, 1140)):
        W.deko(st, f"krzesło {i}", krzeslo_oparcie(), x, W.STOPY - 6, h=300, p=W.P_LALKI - 0.02, anchor=(0.5, 1.0), napisy=False)
    # winietki jadą po obrusie na nitkach: puste mijają, dwie zostają
    PW = W.P_PRZOD + 0.004

    def win(nazwa, img, x, h=80, y=YB + 50, p=PW, czyt=False, op=()):
        if not -260 < x < 1560:
            return
        for s_ in (-60, 60):
            st.line([(x + s_, -60), (x + s_ * 0.9, y - h + 6)], p - 0.001, width=1.6, color=(214, 200, 176), alpha=0.75)
        W.deko(st, nazwa, img, x, y, h=h, p=p, anchor=(0.5, 1.0), rot=1.6 * math.sin(t * 6 + x * 0.01), napisy=czyt, oprocz=op)
    skok = lambda k: sum(A.gladko(A.okno(t, 0.34 * j - 0.1, 0.34 * j + 0.12)) for j in range(k))  # noqa: E731  suwa się skokami, jak pionek
    s = skok(12)
    for i, x0 in enumerate((980, 1290, 1600, 60)):
        win(f"winietka pusta {i}", winietka("", ""), x0 - 155 * s, h=74)
    dN = sum(A.gladko(A.okno(t, t_p - 1.36 + 0.34 * j, t_p - 1.14 + 0.34 * j)) for j in range(4))
    xN = X_N - 6 + 165 * (4 - dN)
    win("winietka NINTENDO", winietka("PRESIDENT", "NINTENDO"), xN, czyt=t > t_p - 0.2, op=("kalkulator", "yamauchi"))
    dS = sum(A.gladko(A.okno(t, t_s - 1.02 + 0.34 * j, t_s - 0.8 + 0.34 * j)) for j in range(4))
    xS = X_SH + 6 + 165 * (4 - dS)
    win("winietka SHARP", winietka("PRESIDENT", "SHARP"), xS, czyt=t > t_s + 0.05, op=("kalkulator",))
    for x in (X_N, X_SH):
        st.put(KL.spr("talerz", talerz()), x + (90 if x > 640 else -100) * 1.0, YB + 6, W.P_PRZOD + 0.002, w=92, anchor=(0.5, 0.5), shadow=(2, 3, 3, 0.3))
    W.rzecz(st, t, "świecznik", swiecznik(), 645, YB + 2, 104, W.P_PRZOD + 0.0012)
    st.put(W.J.glow(), 645, YB - 100, W.P_PRZOD + 0.0013, w=300, anchor=(0.5, 0.5), mode="add", alpha=0.3 + 0.05 * math.sin(t * 9), shadow=None, tint=(1.0, 0.8, 0.45))
    # prezesi siadają: wchodzą zza krawędzi krzesła i opadają na siedzisko
    KAL = (640, YB + 6)

    def prezes(nazwa, key, x, t0, fl, strona, **kw):
        q = A.gladko(A.okno(t, t0 - 0.75, t0 - 0.12))
        if q <= 0.0:
            return None
        siada = A.ruch(A.okno(t, t0 - 0.12, t0 + 0.2), 0.0, 0.08)
        ys = W.y_siedzi(key, 330, 604)
        return K.lalka(st, t, nazwa, key, x + strona * 620 * (1 - q), h=330, flip=fl, wejscie=False, glebia=-0.004, y=W.STOPY + (ys - W.STOPY) * siada, siedzi=siada > 0.5, hop=(5 if q < 1 else 0), **kw)
    wyj = A.gladko(A.okno(t, t_c - 0.55, t_c - 0.25))
    pol = A.gladko(A.okno(t, t_c - 0.12, t_c + 0.14))
    cel = lambda sz: W.mix(W.mix((sz["punkt"](176, 300)), (KAL[0] - 104, KAL[1] - 52), wyj), (KAL[0] - 26, KAL[1] - 24), pol)  # noqa: E731
    pusci = t > t_c + 0.32
    ya = prezes("yamauchi", "yamauchi", X_N, t_p, 1.0, -1, przod=W.dosieg(cel) if t > t_c - 0.6 and not pusci else A.tor(t, (0, 12), (t_c + 0.32, 48), (t_c + 0.7, 26)), tyl=10, mina=[(0.0, "neutral"), (t_c + 0.2, "radosc")],
                kiwa=A.tor(t, (0, 0), (t_s - 0.2, 0), (t_s + 0.1, -4), (t_c - 0.5, 12), (t_c, 8), (T, 2)), lean=A.tor(t, (0, 0), (t_c - 0.1, 2), (t_c + 0.12, 11), (t_c + 0.5, 6)))
    prezes("prezes Sharpa", "prezes_sharp", X_SH, t_s, -1.0, 1, przod=A.tor(t, (0, 14), (t_c + 0.3, 16), (t_c + 0.7, 44), (T, 48)), tyl=10, mina=[(0.0, "neutral"), (t_c + 0.35, "zdziwienie"), (t_c + 0.75, "radosc")], kiwa=A.tor(t, (0, 0), (t_c, 0), (t_c + 0.35, 14), (T, 12)), lean=A.tor(t, (0, 0), (t_c + 0.2, 0), (t_c + 0.6, 5)))
    if t > t_c - 0.42 and ya:
        if pusci:
            kx, ky, r_ = KAL[0], KAL[1], 0
        else:
            hx, hy = ya["przod"]["dlon"]
            kx, ky, r_ = hx + 18, hy + 26 + 30 * (1 - pol) * 0.3, -14 * (1 - pol)
        W.rzecz(st, t, "kalkulator", kalkulator(), kx, ky, 86, W.P_PRZOD + 0.006, anchor=(0.5, 1.0) if pusci else (0.5, 0.62), rot=r_)
        W.SW.iskry(st, t, t_c + 0.33, KAL[0], KAL[1] - 40, p=W.P_PRZOD + 0.007, seed=7)
    W.swiatlo(st, w, t, dim=1.0, extra=(1.08, 0.99, 0.90))


@KL.klocek
def pudeleczko(seed=7531):
    """Pudełeczko z gotową kieszonkową grą (120 × 84): otwarte, w środku gra — bez napisów."""
    k = (216, 78, 60)
    return KL.sklej(120, 84, [(KL.R(4, 6, 116, 82), k, dict(edge=2, shade=0.12)), (KL.R(14, 16, 106, 72), (250, 240, 214), dict(edge=1)), (KL.R(26, 24, 94, 64), (214, 210, 196), dict(edge=1)), (KL.R(44, 29, 76, 59), (166, 178, 152), dict(edge=1)), (KL.E(35, 48, 5, 5), (170, 60, 52)), (KL.E(85, 48, 5, 5), (170, 60, 52))], seed)


@KL.klocek
def kartka_no(seed=7533):
    im = KL.sklej(110, 150, [(KL.R(50, 76, 60, 150), (180, 140, 90), dict(edge=1)), (KL.R(3, 3, 107, 82), (252, 248, 236), dict(edge=2, kind="gladki"))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (55, 43), "NO", 56, (190, 40, 38), waga=900))


NARADA = (("dyrektor_1", 128, 1.0), ("dyrektor_2", 300, 1.0), ("dyrektor_3", 468, 1.0), ("gosc", 640, 1.0), ("dyrektor_4", 808, 1.0), ("dyrektor_5", 976, 1.0))
GLOSY = {0: 0.00, 2: 0.10, 1: 0.16, 5: 0.24, 4: 0.30}  # ponad połowa: pięć z sześciu kartek NO, jeden się waha


def s_d_zebranie(st, w, t, T):
    """PO, panorama w prawo: narada przy gołym stole; pudełeczko jedzie na nitce wzdłuż blatu, pierwszy handlowiec odsuwa je palcem; na „sales and
    marketing” mija tabliczki SALES i MARKETING, każdy odsuwa je dalej; na „never” las kartek NO; na „sell” spada z końca stołu w dłonie Yokoia."""
    t_s, t_m, t_n, t_x = sl("d_zebranie", "sales"), sl("d_zebranie", "marketing"), sl("d_zebranie", "never"), sl("d_zebranie", "sell")
    A.kadr(st, t, T, "PO", na=A.tor(t, (0.0, (380, 440)), (t_s, (470, 436)), (t_n - 0.5, (720, 420)), (t_n + 0.2, (700, 400)), (t_x + 0.2, (840, 420)), (T, (862, 424))), ruch_="stoi", seed=752)
    W.zbliz(st, A.tor(t, (0.0, 1.34), (t_s, 1.24), (t_n - 0.4, 1.16), (t_n + 0.2, 1.04), (t_x + 0.2, 1.18), (T, 1.28)))
    scena(st, w, t, war="narada", x_st=552, w_st=1100)
    YB = W.STOPY + 8 - 170 + 10
    KON = 1102  # koniec blatu
    # pudełeczko: od pierwszego do ostatniego, każdy odsuwa je o miejsce dalej
    PCH = [0.10 + (t_n - 0.55 - 0.10) * i / 5 for i in range(6)]  # chwila pchnięcia przez i-tego
    xs = [n[1] for n in NARADA]
    pos = [xs[0] - 26] + [x + 50 for x in xs[1:]] + [KON - 18]
    x = pos[0]
    for i, tp in enumerate(PCH):
        x += (pos[i + 1] - pos[i]) * A.ruch(A.okno(t, tp, tp + 0.36), 0.0, 0.04)
    sp = t - t_x + 0.10
    YO_X = 1236
    DL = (YO_X - 58, 606)
    if sp <= 0:
        bx, by, rot = x, YB + 12, 2.5 * math.sin(t * 9) + (6 * A.okno(t, t_x - 0.5, t_x - 0.1))
    else:
        q = min(1.0, sp / 0.26)
        bx, by, rot = KON - 18 + (DL[0] - KON + 18) * q, YB + 12 + (DL[1] - YB - 12) * q * q, 6 + 60 * q * (1 - q)
    if sp < 0.0:
        st.line([(bx, -80), (bx, by - 52)], W.P_PRZOD + 0.003, width=1.6, color=(120, 124, 130), alpha=0.75)
    # handlowcy za stołem
    for i, (key, xn, sk) in enumerate(NARADA):
        W.deko(st, f"krzesło narady {i}", krzeslo_oparcie((74, 84, 100), seed=7535), xn, W.STOPY - 6, h=262, p=W.P_LALKI - 0.03, anchor=(0.5, 1.0), napisy=False)
        tp = PCH[i]
        glos = t_n - 0.08 + GLOSY.get(i, 9)
        un = A.ruch(A.okno(t, glos, glos + 0.2), 0.0, 0.1)
        fl = 1.0
        pch = A.puls(t, tp - 0.16, 0.14, 0.14, 0.2)
        cel = (min(xn + 74, bx - 46), YB - 18)
        szk = K.lalka(st, t, f"handlowiec {i}", key, xn, h=300, flip=fl, wejscie=False, glebia=-0.012, **W.siedzi_na(key, 598, h=300, nogi=False), przod=W.dosieg(lambda s, c=cel, k=pch: W.mix((s["punkt"](190, 400)), c, k)) if pch > 0.02 else 16,
                      tyl=(lambda s: 16) if un <= 0 else 16 + 146 * un, mina=[(0.0, "neutral"), (tp - 0.1, "zlosc"), (tp + 0.6, "neutral"), (t_n - 0.1, "zlosc" if i in GLOSY else "zdziwienie")],
                      kiwa=A.tor(t, (tp - 0.5, -4), (tp - 0.1, 12), (tp + 0.4, 6), (tp + 0.8, -6)) + (5 * math.sin(t * 14 + i) * (t_n < t < t_x + 0.3 and i in GLOSY)), lean=A.tor(t, (tp - 0.2, 0), (tp, 6), (tp + 0.4, -3)))
        if un > 0.02 and szk:
            hx, hy = szk["tyl"]["dlon"]
            W.rzecz(st, t, f"kartka NO {i}", kartka_no(), hx, hy + 10, 118, szk["p"] - 0.004, anchor=(0.5, 0.94), rot=(-1) ** i * 4 + 3 * math.sin(t * 8 + i), alpha=1.0)
    # tabliczki działów na przedzie stołu
    for nz, xt, wd in (("SALES", 214, 150), ("MARKETING", 806, 230)):
        W.deko(st, f"tabliczka {nz}", winietka(nz, "", wd, 62, seed=7537), xt, YB + 74, h=62, p=W.P_PRZOD + 0.003, anchor=(0.5, 0.5), rot=0, napisy=nz != "SALES" or t < 3.7, oprocz=("pudełeczko",))
    # Yokoi za końcem stołu łapie pudełeczko
    lap = A.gladko(A.okno(t, t_x - 0.35, t_x + 0.05))
    zl = A.okno(t, t_x + 0.12, t_x + 0.4)
    yo = K.lalka(st, t, "yokoi", "yokoi_garnitur", YO_X, h=314, flip=-1.0, wejscie=False, przod=W.dosieg(lambda s: W.mix(s["punkt"](196, 430), (DL[0] - 8, DL[1] + 14 - 34 * A.gladko(zl)), lap)), tyl=W.dosieg(lambda s: W.mix(s["punkt"](110, 430), (DL[0] + 34, DL[1] + 18 - 34 * A.gladko(zl)), lap), "tyl"),
                 mina=[(0.0, "neutral"), (t_n, "strach"), (t_x + 0.15, "zdziwienie"), (t_x + 0.55, "neutral")], sink=0.10 * lap * (1 - A.gladko(zl)), kiwa=A.tor(t, (0, 0), (t_n - 0.2, 4), (t_x, 16), (T, 14)), lean=A.tor(t, (0, 0), (t_x - 0.1, 5), (T, 2)))
    if sp > 0.26 and yo:
        a, b = yo["przod"]["dlon"], yo["tyl"]["dlon"]
        bx, by, rot = (a[0] + b[0]) / 2 + 2, max(a[1], b[1]) + 2, 2 * math.sin(t * 3)
    W.rzecz(st, t, "pudełeczko", pudeleczko(), bx, by, 52, W.P_PRZOD + 0.005, rot=rot)
    W.swiatlo(st, w, t, dim=1.0, extra=(0.95, 1.0, 1.06))
