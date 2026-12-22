"""Miejsce: hala maszyn do kart w Kioto, 1965–66 (PLAN_MIEJSC: hala_kart).

Znak rozpoznawczy: karty wylatujące z pras łukiem jak taśma. Paleta: stalowa zieleń maszyn, czerwień rewersów, światło z fabrycznych okien.
Ujęcia: d_start, d_klej (kadź z klejem), reka_dyplom, reka_chwyt, reka_wezwanie, reka_awans.
"""
import math

import wspolne as W
from wspolne import A, K, KL, P, sl

MIEJSCE = "hala_kart"
SCIANA, BETON, STAL = (178, 178, 156), (128, 124, 114), (70, 110, 98)
X_M = (290, 760, 1530)  # prasy; między drugą a trzecią stoi kadź z klejem
H_M = 190
Y_M = W.STOPY - H_M
X_KADZ, H_KADZ = 1160, 138
Y_KADZ = W.STOPY - H_KADZ
P_TYL = P.wzgorza + 0.03  # prasy za plecami aktorów (reka_dyplom, reka_wezwanie, reka_awans)
OKNA = ((-300, 40, -80, 330), (30, 40, 250, 330), (350, 40, 570, 330), (670, 40, 890, 330), (990, 40, 1210, 330), (1310, 40, 1530, 330))


def _sciana():
    return KL.sciana(W.SC_W, W.SC_H, SCIANA, wzor="cegla", wzor_kolor=KL.sh(SCIANA, 0.88), cokol=(520, KL.sh(STAL, 0.8)), otwory=[("okno", o) for o in OKNA],
                     opaska=KL.sh(SCIANA, 0.7), x0=W.SC_X0, y0=W.SC_Y0, seed=6001)


@KL.klocek
def _prasa(kolor=STAL, seed=6003):
    """Prasa do kart (arkusz 360 × 270): żeliwny korpus z oknem na walce, lejek z arkuszami z lewej, wyrzutnik z prawej, manometr."""
    c = KL.sh(kolor, 0.7)
    parts = [(KL.R(34, 240, 96, 268), (50, 52, 52), dict(edge=1)), (KL.R(262, 240, 326, 268), (50, 52, 52), dict(edge=1)),
             (KL.R(18, 96, 340, 250), kolor, dict(edge=2, shade=0.16)), (KL.P([(28, 98), (52, 44), (300, 44), (334, 98)]), KL.sh(kolor, 1.16), dict(edge=2)),
             (KL.P([(56, 4), (146, 4), (130, 46), (72, 46)]), KL.sh(kolor, 0.86), dict(edge=2)), (KL.R(66, 0, 136, 20), (236, 228, 204), dict(edge=1)), (KL.R(70, 0, 132, 6), (188, 48, 40)),
             (KL.R(70, 116, 236, 212), (40, 44, 44), dict(edge=2)),
             (KL.P([(302, 60), (352, 40), (358, 62), (314, 96)]), c, dict(edge=2)), (KL.E(288, 152, 30, 30), (214, 206, 182), dict(edge=2)), (KL.E(288, 152, 22, 22), (246, 240, 222), dict(cien=0.1)),
             (KL.R(256, 200, 326, 232), (206, 160, 62), dict(edge=1)), (KL.R(18, 222, 240, 236), KL.sh(kolor, 1.25), dict(edge=1))]
    im = KL.sklej(360, 270, parts, seed)

    def rys(d):
        d.line([(288, 152), (302, 138)], fill=(180, 40, 36, 255), width=4)
        for x in range(34, 340, 38):
            d.ellipse([x - 4, 100, x + 4, 108], fill=(40, 60, 54, 230))
        for i in range(5):
            d.line([(262 + 13 * i, 204), (262 + 13 * i, 228)], fill=(120, 84, 30, 200), width=3)
    return KL.warstwa(im, rys)


def prasa():
    return _prasa(), {"blat": (52, 300, 44)}


@KL.klocek
def walek(seed=6005):
    """Obracany walec prasy (72 × 72): czerwony od farby, jasne szprychy."""
    im = KL.sklej(72, 72, [(KL.E(36, 36, 34, 34), (170, 58, 48), dict(edge=2)), (KL.E(36, 36, 22, 22), (196, 188, 168), dict(edge=1)), (KL.E(36, 36, 7, 7), (60, 58, 56))], seed)
    return KL.warstwa(im, lambda d: [d.line([(36, 36), (36 + 20 * math.cos(a), 36 + 20 * math.sin(a))], fill=(80, 76, 70, 255), width=4) for a in (0.3, 2.4, 4.5)])


@KL.klocek
def dzwignia(seed=6007):
    """Dźwignia prasy (40 × 110, zawias u dołu): stalowy drąg z czerwoną gałką i okrągłą nasadą."""
    return KL.sklej(40, 110, [(KL.L([(20, 98), (20, 22)], 9), (150, 156, 156), dict(edge=1)), (KL.E(20, 16, 14, 14), (200, 56, 44), dict(edge=2)), (KL.E(20, 98, 11, 11), (96, 100, 100), dict(edge=1))], seed)


@KL.klocek
def _kadz(przod=False, seed=6009):
    """Kadź z klejem (arkusz 250 × 150): całość z ciemnym wnętrzem albo sama przednia ściana (klej i łopatka są między nimi)."""
    b = (150, 128, 96)
    if przod:
        im = KL.sklej(250, 150, [(KL.P([(4, 30), (246, 30), (230, 148), (20, 148)]), b, dict(edge=2, shade=0.2)), (KL.R(8, 58, 242, 72), KL.sh(b, 0.66), dict(edge=1)), (KL.R(16, 112, 234, 124), KL.sh(b, 0.66), dict(edge=1))], seed)
        from PIL import ImageDraw
        ImageDraw.Draw(im).ellipse([10, 6, 240, 54], fill=(0, 0, 0, 0))  # przedni brzeg otworu
        return im
    return KL.sklej(250, 150, [(KL.P([(4, 30), (246, 30), (230, 148), (20, 148)]), KL.sh(b, 0.8), dict(edge=2)), (KL.E(125, 30, 121, 28), KL.sh(b, 1.2), dict(edge=2)), (KL.E(125, 30, 112, 22), (70, 56, 40), dict(cien=0.1))], seed)


def kadz():
    return _kadz(), {"blat": (10, 240, 30)}


@KL.klocek
def klej(gladki=False, seed=6011):
    """Powierzchnia kleju (226 × 46): grudkowata, mętna albo gładka jak lustro z odbiciem okna."""
    k = (232, 214, 160) if gladki else (212, 190, 136)
    parts = [(KL.E(113, 23, 111, 21), k, dict(edge=1, kind="gladki", contrast=0.3 if gladki else 1.2))]
    if not gladki:
        import random
        r = random.Random(seed)
        for _ in range(17):
            x, y = r.uniform(22, 200), r.uniform(12, 34)
            parts.append((KL.E(x, y, r.uniform(6, 13), r.uniform(4, 8)), KL.sh(k, r.uniform(0.82, 1.12)), dict(edge=2, cien=0.5)))
    im = KL.sklej(226, 46, parts, seed)
    if gladki:
        return KL.warstwa(im, lambda d: [d.polygon([(60 + 34 * i, 10), (84 + 34 * i, 10), (70 + 34 * i, 32), (46 + 34 * i, 32)], fill=(255, 252, 236, 150)) for i in range(3)])
    return im


@KL.klocek
def lopatka(krzywa=True, seed=6013):
    """Łopatka mieszadła na trzpieniu (arkusz 90 × 150, trzpień u góry w (45, 6)): krzywa, wyszczerbiona albo nowa, równa."""
    st_ = (150, 140, 128) if krzywa else (206, 212, 214)
    if krzywa:
        parts = [(KL.L([(45, 4), (43, 78)], 10), (110, 104, 98), dict(edge=1)), (KL.P([(30, 74), (62, 66), (78, 98), (58, 104), (66, 126), (36, 142), (28, 118), (10, 112), (22, 96)]), st_, dict(edge=3, contrast=1.4)), (KL.L([(26, 92), (66, 84)], 5), (120, 70, 40), dict(edge=2))]
    else:
        parts = [(KL.L([(45, 4), (45, 80)], 10), (150, 156, 160), dict(edge=1)), (KL.P([(20, 72), (70, 72), (82, 110), (68, 142), (22, 142), (8, 110)]), st_, dict(edge=1)), (KL.R(38, 76, 52, 138), KL.sh(st_, 0.8), dict(edge=1)), (KL.E(27, 108, 7, 12), KL.sh(st_, 0.62), dict(cien=0)), (KL.E(63, 108, 7, 12), KL.sh(st_, 0.62), dict(cien=0))]
    return KL.sklej(90, 150, parts, seed)


@KL.klocek
def linijka(seed=6015):
    im = KL.sklej(110, 20, [(KL.R(1, 1, 109, 19), (232, 192, 92), dict(edge=1))], seed)
    return KL.warstwa(im, lambda d: [d.line([(8 + 8 * i, 2), (8 + 8 * i, 12 if i % 3 == 0 else 7)], fill=(70, 50, 30, 255), width=2) for i in range(13)])


@KL.klocek
def olowek(seed=6017):
    return KL.sklej(64, 12, [(KL.R(12, 2, 54, 10), (232, 170, 50), dict(edge=1)), (KL.P([(0, 6), (12, 2), (12, 10)]), (232, 206, 160), dict(edge=1)), (KL.P([(0, 6), (4, 4), (4, 8)]), (40, 36, 36)), (KL.R(54, 2, 62, 10), (206, 92, 84), dict(edge=1))], seed)


def scena(st, w, t, tyl=False, tempo=1.0, karty=1.0, dzw=(0.0, 0.0, 0.0), mieszadlo=True, klej_=0.0, ton=(1.0, 1.0, 1.0), kadz_=True, stop=None, lej=True):
    """Hala: okna fabryczne, wał transmisyjny z pasami, prasy (przed aktorami albo, tyl, za nimi), strumienie kart, kadź z klejem.
    dzw — kąty dźwigni pras, klej_ — 0 grudki, 1 lustro, mieszadlo — czy łopatkę kładzie scena (False: ujęcie), lej — karty z pierwszej
    prasy skaczą z leja (False: z wylotu, gdy ktoś stoi za prasą)."""
    wid = KL.widok(320, 340, "dachy", "dzien", seed=6021)
    for i, o in enumerate(OKNA):
        W.okno(st, o, KL.okno(220, 290, KL.sh(STAL, 0.9), szpr=(4, 5), seed=6023 + i % 2), wid)
    W.sciana(st, _sciana())
    W.podloga(st, KL.podloga(2400, 170, "beton", BETON, KL.sh(BETON, 0.84), seed=6025))
    for i, o in enumerate(OKNA):  # skośne światło z okien na podłodze
        st.put(KL.spr("światło z okna", KL.plama(420, 80, (255, 246, 214))), (o[0] + o[2]) / 2 + 70, 640, P.droga + 0.003, w=330, anchor=(0.5, 0.5), mode="add", alpha=0.26, shadow=None)
    pw = W.P_DEKO + 0.01
    W.deko(st, "wał transmisyjny", W.arkusz(2000, 22, [(KL.R(0, 5, 2000, 17), (96, 98, 96), dict(edge=1)), *[(KL.R(140 + 330 * i, 0, 170 + 330 * i, 22), (60, 62, 62), dict(edge=1)) for i in range(6)]], 6027), 640, 18, h=20, p=pw, napisy=False)
    pm = P_TYL if tyl else W.P_PRZOD
    f = t * tempo
    pas = pm - 0.004 if tyl else W.P_LALKI - 0.016  # pasy za lalkami: nie przecinają twarzy tego, kto stoi za prasą
    for i, x in enumerate(X_M):
        for s in (-7, 7):  # pas transmisyjny z łatami, które jadą
            st.line([(x + s * 1.4 - 30, 30), (x + s - 6, Y_M + 60)], pas, width=5, color=(86, 60, 42), alpha=0.95)
        for j in range(3):
            q = (f * 0.7 + j / 3) % 1.0
            st.put(KL.spr("łata pasa", W.arkusz(12, 26, [(KL.R(1, 1, 11, 25), (196, 160, 110), dict(edge=1))], 6029)), x - 40 + 27 * q, 30 + (Y_M + 20) * q, pas + 0.0005, h=20, anchor=(0.5, 0.5), rot=-3, shadow=None)
        drg = 1.1 * math.sin(f * 27 + i * 2) if tempo > 0 else 0.0
        img, pows = prasa()
        if tyl:
            W.deko(st, f"prasa {i + 1}", img, x, Y_M + drg * 0.5, h=H_M, p=pm, napisy=False)
        else:
            W.mebel(st, t, f"prasa {i + 1}", "prasa_kart", (img, pows), x, H_M)
        k = H_M / 270
        for dx, dy, zn in ((-72, 164, 1), (2, 164, -1)):
            st.put(KL.spr("walec", walek()), x + dx * k, Y_M + dy * k, pm + 0.002, h=60 * k, anchor=(0.5, 0.5), rot=zn * f * 260 + i * 40, shadow=None)
        W.rzecz(st, t, f"dźwignia {i + 1}", dzwignia(), x + 104 * k, Y_M + 52 * k, 84, pm - 0.0006, anchor=(0.5, 0.9), rot=dzw[i] + drg)
    if karty > 0:
        for i, x in enumerate(X_M[:2]):
            x1 = (X_M[1] - 60, X_KADZ - 90)[i]
            # wysoki łuk nad głowami tych, którzy stoją między prasami (Wytyczne 1.44)
            strumien(st, t, x + ((-58 if lej else 118) if i == 0 else 40), Y_M + ((-2 if lej else 34) if i == 0 else 6), x1, Y_M + (4 if i == 0 else 40), 218, tempo=tempo, p=(W.P_LALKI if not tyl else P_TYL) - 0.012, seed=i, ile=karty, stop=stop if i else None)
    if kadz_:
        W.mebel(st, t, "kadź", "kadz_kleju", kadz(), X_KADZ, H_KADZ)
        ky = Y_KADZ + 28
        for g, a in ((False, 1.0), (True, klej_)):
            if a > 0.01:
                st.put(KL.spr(f"klej {g}", klej(g)), X_KADZ, ky + 1.2 * math.sin(f * 5), W.P_PRZOD + 0.001 + 0.0002 * g, w=206, anchor=(0.5, 0.5), alpha=a, shadow=None)
        W.rzecz(st, t, "trzpień mieszadła", W.arkusz(14, 520, [(KL.R(2, 0, 12, 520), (128, 132, 130), dict(edge=1))], 6031), X_KADZ + 18, Y_KADZ - 62, 520, W.P_PRZOD + 0.0014)
        if mieszadlo:
            st.put(KL.spr("łopatka krzywa", lopatka(True)), X_KADZ + 18, Y_KADZ - 66, W.P_PRZOD + 0.0016, h=100, anchor=(0.5, 0.04), sx=math.cos(f * 4.4) * 0.8 + 0.12, shadow=(2, 3, 4, 0.3))
        st.put(KL.spr("kadź przód", _kadz(True)), X_KADZ, W.STOPY, W.P_PRZOD + 0.003, h=H_KADZ, anchor=(0.5, 1.0), shadow=None)
    W.rampa(st)


def strumien(st, t, x0, y0, x1, y1, wys, tempo=1.0, p=0.8, seed=0, n=13, ile=1.0, stop=None):
    """Karty lecą łukiem jedna za drugą jak taśma, każda trochę inaczej obrócona (zawsze rewersem do nas).
    stop — od tej chwili prasa nie wyrzuca nowych kart, ostatnie dolatują."""
    for j in range(n):
        if j >= n * ile:
            break
        q = (t * tempo / 1.5 + j / n) % 1.0
        if stop is not None and t - q * 1.5 / tempo > stop:
            continue
        x = x0 + (x1 - x0) * q
        y = y0 + (y1 - y0) * q - 4 * wys * q * (1 - q)
        st.put(KL.spr("karta", W.karta()), x, y, p + 0.0002 * j, h=34, anchor=(0.5, 0.5), rot=-60 + 200 * q + 14 * math.sin(j * 2.1 + seed), sx=0.55 + 0.45 * abs(math.cos(q * 7 + j)), shadow=(2, 3, 3, 0.3))


def s_d_start(st, w, t, T):
    """PP, jazda: Yokoi oliwi zawias dźwigni (ta sama oliwiarka co w 1981), kamera odjeżdża i jedzie wzdłuż pras; na „playing cards”
    szyld PLAYING CARDS, SINCE 1889; na „Gunpei Yokoi” podpis; na „kept the machines” biegnie do drugiej prasy, łapie kartę w locie
    i na „running” przykłada do niej linijkę."""
    t_p, t_g, t_r = sl("d_start", "playing"), sl("d_start", "Gunpei"), sl("d_start", "machines") - 0.62
    bl = 1 - A.gladko(A.okno(t, 0.0, 1.5))
    A.kadr(st, t, T, "PP", na=A.tor(t, (0.0, (470, 420)), (1.5, (520, 366)), (t_r, (560, 366)), (t_r + 0.7, (990, 384))), ruch_="stoi", seed=600, wejscie=(-80, 0, 0.7))
    W.zbliz(st, 1.0 + 0.42 * bl + 0.26 * A.gladko(A.okno(t, t_r + 0.6, t_r + 1.2)), dy=20 * bl)
    scena(st, w, t, dzw=(8 + 10 * math.sin(t * 5) * math.exp(-0.8 * t), 6, -8), stop=t_r - 1.0)  # druga prasa milknie, zanim stanie pod jej łukiem kart
    zaw = (X_M[0] + 73, Y_M + 36)  # zawias dźwigni pierwszej prasy
    t_od = 1.75  # odstawia oliwiarkę na prasę
    x = A.tor(t, (0.0, 452), (t_r, 452), (t_r + 0.66, 1050))
    bieg = t_r < t < t_r + 0.66
    fl = A.zwrot(t, t_od + 0.5, -1.0, 1.0)
    odst = (X_M[0] + 30, Y_M + 18)
    if t < t_od + 0.35:
        przod = A.tor(t, (0.0, (zaw[0] + 50, zaw[1] - 18)), (0.35, (zaw[0] + 48, zaw[1] - 13)), (0.7, (zaw[0] + 51, zaw[1] - 19)), (1.15, (zaw[0] + 48, zaw[1] - 13)), (t_od - 0.2, (zaw[0] + 52, zaw[1] - 24)), (t_od + 0.3, (odst[0] + 14, odst[1] - 26)))
    elif t < t_r + 0.55:
        przod = A.siega((odst[0] + 14, odst[1] - 26), t, -1, -0.9, t_od + 0.35, t_od + 0.65, kat0=10 + (40 * math.sin(t * 17) if bieg else 0))
    else:
        przod = A.siega(lambda s: (s["punkt"](236, 262)[0] + 14, s["punkt"](236, 262)[1]), t, t_r + 0.4, t_r + 0.72, kat0=40)
    t_z = t_r + 0.74  # karta w dłoni
    tyl = 12 - (40 * math.sin(t * 17) if bieg else 0)
    if t > t_z:
        tyl = A.siega(lambda s: (s["punkt"](236, 262)[0] + 36, s["punkt"](236, 262)[1] + 16 + 7 * math.sin((t - t_z) * 9) * math.exp(-2.2 * (t - t_z))), t, t_z, t_z + 0.24, kat0=12, reka="tyl")
    szk = K.lalka(st, t, "yokoi", "yokoi_kombinezon", x, h=312, flip=fl, wejscie=False, hop=9 if bieg else 0, lean=A.tor(t, (0, -5), (t_od, -4), (t_od + 0.6, 0), (t_r, 0), (t_r + 0.15, 9), (t_r + 0.62, 2)),
                  przod=przod, tyl=tyl, mina=[(0.0, "neutral"), (t_g + 0.2, "radosc"), (t_r, "neutral"), (t_z + 0.3, "radosc")],
                  kiwa=A.tor(t, (0, -9), (t_od, -9), (t_od + 0.6, 0), (t_z, -6), (t_z + 0.3, 12)))
    if t < t_od + 0.3:
        W.w_dloni(st, t, "oliwiarka", W.oliwiarka(), szk, (52 / 120, 126 / 170), 70, rot=A.tor(t, (0, 80), (t_od - 0.25, 80), (t_od + 0.25, 4)), napis=False)
        for t0 in (0.12, 0.8):  # kropla spada na zawias
            q = A.okno(t, t0, t0 + 0.2)
            if 0 < q < 1:
                st.put(KL.spr("kropla", W.kropla()), zaw[0], zaw[1] - 20 + 20 * q * q, W.P_PRZOD + 0.004, h=8, anchor=(0.5, 0.5), sx=0.6, shadow=None)
    else:
        W.rzecz(st, t, "oliwiarka", W.oliwiarka(), odst[0], odst[1], 70, W.P_PRZOD - 0.0008, anchor=(0.45, 0.97), sx=-1.0)
    if t > t_z:
        hx, hy = szk["przod"]["dlon"]
        W.rzecz(st, t, "złapana karta", W.karta(), hx + 4, hy - 26, 70, szk["p"] + 0.002, anchor=(0.5, 0.5), rot=2 + 34 * math.exp(-9 * (t - t_z)), z=0.07)
        kx, ky = szk["tyl"]["dlon"]  # linijka stoi wzdłuż brzegu karty, dłoń trzyma ją od dołu i dosuwa
        W.rzecz(st, t, "linijka", linijka(), kx, ky + 2, 20, szk["p"] + 0.003, anchor=(0.14, 0.5), rot=-88 + 50 * (1 - A.okno(t, t_z + 0.1, t_z + 0.36)), z=0.09)
    else:  # ta karta leci mu nad głową do ręki
        q = A.okno(t, t_z - 0.5, t_z)
        if q > 0:
            st.put(KL.spr("karta", W.karta()), 870 + (x + 50 - 870) * q, 520 - 4 * 190 * q * (1 - q) - 84 * q, W.P_LALKI + 0.004, h=46, anchor=(0.5, 0.5), rot=-400 * (1 - q), shadow=(2, 3, 3, 0.3))
    W.zawieszka_czas(st, t, "KYOTO, 1965", t0=0.05, trwanie=2.2, x=250, y=84)
    if t > t_p - 0.25:
        sz = KL.szyld(560, 84, "PLAYING CARDS, SINCE 1889", (150, 40, 36), (250, 236, 200), ramka=(206, 164, 84), seed=6035)
        spr = KL.spr("szyld PLAYING CARDS", sz)
        q = A.okno(t, t_p - 0.25, t_p + 0.35) * (1 - A.gladko(A.okno(t, t_r, t_r + 0.35)))
        x_, y_ = W.SW._w_kadrze(st, 760, 70, W.P_PRZOD + 0.02, 560 * 62 / 84, wys=62, m=6)
        W.SW.zawies(st, spr, x_, y_, W.P_PRZOD + 0.02, q, t, 602, "szyld PLAYING CARDS", drop=300, sway=2.4, h=62, strings=(0.08, 0.92), shadow=(4, 7, 7, 0.4))
    W.podpis(st, t, "GUNPEI YOKOI · MAINTENANCE", 470, 160, t0=t_g - 0.1, trwanie=1.25)
    W.najazd(st, t, t_z + 0.1, (x + 30, 466), W.P_LALKI, m=1.8, dl=0.3)
    W.swiatlo(st, w, t, dim=1.0, extra=(1.04, 1.03, 0.98))


X_KL = 1084  # Yokoi za kadzią


def s_d_klej(st, w, t, T):
    """D: kadź z klejem, nad nią pochylony Yokoi (głowa, barki, dłonie). Krzywa łopatka mieli grudki; na „unglued” karta rozłazi mu się
    w palcach na dwie; na „drew” bierze ołówek zza ucha i jednym ruchem rysuje nową łopatkę; na „better blade” zakłada ją i klej robi się
    gładki jak lustro; na końcu szarpie sklejoną kartę oburącz, a karta trzyma."""
    t_u, t_d, t_b = sl("d_klej", "unglued"), sl("d_klej", "drew"), sl("d_klej", "better") - 0.1
    t_k = T - 1.15  # sklejona karta w dłoniach
    A.kadr(st, t, T, "D", na=A.tor(t, (0.0, (1128, 486)), (t_d, (1120, 476)), (t_b, (1140, 490)), (t_k, (1118, 474))), ruch_="dojazd", seed=603, drift=0.6, wejscie=(0, -26, 0.8))
    gl = A.gladko(A.okno(t, t_b + 0.28, t_b + 0.75))
    scena(st, w, t, mieszadlo=False, klej_=gl, karty=0.0)  # taśma kart szła łukiem za głową i odciągała wzrok od kadzi
    pk = W.P_PRZOD + 0.0016
    xl, yl = X_KADZ + 18, Y_KADZ - 66
    zdj = A.gladko(A.okno(t, t_b - 0.62, t_b - 0.18))  # stara łopatka zjeżdża z trzpienia w górę
    if zdj < 1:
        zac = 1.0 if t > t_b - 0.62 else math.cos(t * 5 + 0.9 * math.sin(t * 9))
        W.rzecz(st, t, "krzywa łopatka", lopatka(True), xl + 330 * zdj, yl - 4 * 120 * zdj * (1 - zdj), 112, pk, anchor=(0.5, 0.04 + 0.46 * min(1, 4 * zdj)), sx=0.82 * zac + 0.1, rot=3 * math.sin(t * 9) - 420 * zdj)
    zal = A.gladko(A.okno(t, t_b - 0.12, t_b + 0.24))
    ydl = yl - 52 + 52 * zal
    szarp = math.sin((t - t_k) * 17) * A.okno(t, t_k, t_k + 0.15)
    rozk = A.ruch(A.okno(t, t_u - 0.05, t_u + 0.4), 0.0, 0.1)
    kart = W.przed_soba(196, 330)
    ks = (X_KL + 26, 512)
    if t < t_d - 0.45:  # karta w dwóch dłoniach
        przod = (ks[0] + 15 + 24 * rozk, ks[1] - 4 * rozk)
        tyl = (ks[0] - 15 - 16 * rozk, ks[1] + 6 * rozk)
    elif t < t_b - 0.35:
        ucho = lambda s: s["punkt"](118, 150)  # noqa: E731
        q1, q2 = A.gladko(A.okno(t, t_d - 0.45, t_d - 0.15)), A.gladko(A.okno(t, t_d - 0.12, t_d + 0.12))
        r_ = _slad(A.okno(t, t_d + 0.1, t_d + 0.95))
        kon = (ks[0] + 6 + r_[0] + 10, ks[1] + 10 + r_[1] + 8)
        przod = lambda s: _m(_m((ks[0] + 39 + 40 * math.sin(math.pi * q1), ks[1] - 4), ucho(s), q1), kon, q2)  # noqa: E731
        tyl = (ks[0] - 32, ks[1] + 8)
    elif t < t_k - 0.35:
        q1 = A.gladko(A.okno(t, t_b - 0.35, t_b - 0.1))
        q2 = A.gladko(A.okno(t, t_k - 0.7, t_k - 0.38))
        przod = _m(_m((ks[0] + 30, ks[1]), (xl - 8, ydl + 22), q1), (X_KADZ - 28, Y_KADZ + 14), q2)
        tyl = A.siega((ks[0] - 32, ks[1] + 8), t, -1, -0.9, t_b - 0.2, t_b + 0.1, kat0=36, reka="tyl")
    else:
        q = A.gladko(A.okno(t, t_k - 0.35, t_k - 0.02))
        sr = _m((X_KADZ - 28, Y_KADZ + 14), (ks[0] + 2 + 3 * szarp, ks[1] - 16), q)
        przod = (sr[0] + 17 * q, sr[1])
        tyl = A.siega((ks[0] - 15 + 3 * szarp, ks[1] - 14), t, t_k - 0.3, t_k - 0.02, kat0=36, reka="tyl")
    szk = K.lalka(st, t, "yokoi", "yokoi_kombinezon", X_KL + 3 * szarp, h=312, flip=1.0, wejscie=False, przod=przod, tyl=tyl,
                  lean=A.tor(t, (0, 5), (t_u, 3), (t_d, 4), (t_b, 5), (t_k - 0.3, 4), (t_k, 0)) + 4 * szarp,
                  mina=[(0.0, "neutral"), (t_u + 0.05, "zdziwienie"), (t_d - 0.2, "neutral"), (t_b + 0.3, "radosc"), (t_k - 0.02, "zlosc"), (T - 0.42, "radosc")],
                  kiwa=A.tor(t, (0, 9), (t_u, 6), (t_u + 0.2, 12), (t_d, 14), (t_b - 0.3, 10), (t_b + 0.5, 12), (t_k, 0)) + 3 * szarp)
    ph = szk["p"] + 0.003
    fx, fy = szk["przod"]["dlon"]
    bx, by = szk["tyl"]["dlon"]
    if t < t_d - 0.4:
        if rozk <= 0.0:
            W.rzecz(st, t, "karta w palcach", W.karta(), (fx + bx) / 2, (fy + by) / 2 - 12, 50, ph, anchor=(0.5, 0.5), rot=3 * math.sin(t * 5), z=0.02)
        else:  # warstwy karty rozłażą się, między nimi ciągną się nitki kleju
            W.rzecz(st, t, "karta w palcach", W.karta(), fx - 7, fy - 13, 50, ph, anchor=(0.5, 0.5), rot=13 * rozk, z=0.03)
            W.rzecz(st, t, "odklejona warstwa", W.karta(przod=True), bx + 7, by - 13, 50, ph, anchor=(0.5, 0.5), rot=-17 * rozk, z=0.02)
            for i in range(5):
                if t < t_u + 0.4 + 0.1 * ((i * 3) % 5):
                    y0 = -30 + 9 * i
                    st.line([(bx + 14, by + y0), ((fx + bx) / 2, (fy + by) / 2 + y0 + 9 * rozk), (fx - 14, fy + y0)], ph, width=2.4, color=(240, 224, 170), alpha=0.95, z=0.025)
    elif t < t_b - 0.1:  # kartka z notesu, na niej jednym ruchem powstaje kształt łopatki
        wj = A.gladko(A.okno(t, t_d - 0.4, t_d - 0.1))
        W.rzecz(st, t, "kartka z notesu", W.arkusz(110, 80, [(KL.R(1, 1, 109, 79), (246, 240, 222), dict(edge=1, kind="gladki"))], 6041), ks[0] + 6, ks[1] + 14 + 40 * (1 - wj), 62, ph, anchor=(0.5, 0.5), rot=-3, z=0.01)
        q = A.okno(t, t_d + 0.1, t_d + 0.95)
        if q > 0.02:
            n = max(2, int(46 * q))
            st.line([(ks[0] + 6 + _slad(q * i / n)[0], ks[1] + 10 + _slad(q * i / n)[1]) for i in range(n + 1)], ph, width=3.4, color=(60, 60, 70), alpha=1.0, z=0.015)
        if t > t_d - 0.14:
            W.rzecz(st, t, "ołówek", olowek(), fx - 6, fy - 6, 8, ph + 0.001, anchor=(0.42, 0.5), rot=38, z=0.09)
    if t >= t_b - 0.3:
        x_n, y_n = (fx + 8, fy - 22) if zal <= 0 else (xl, ydl)
        obr = 1.0 if t < t_b + 0.26 else 0.86 * math.cos((t - t_b - 0.26) * 7) + 0.06
        W.rzecz(st, t, "nowa łopatka", lopatka(False), x_n, y_n, 112, pk + 0.0002, anchor=(0.5, 0.04), sx=obr)
    if t < t_d - 0.14:
        gx, gy = szk["punkt_g"](121, 127)  # za uchem: skośnie wzdłuż włosów, grotem w dół do tyłu; oko i skroń zostają wolne
        W.rzecz(st, t, "ołówek", olowek(), gx, gy, 7, ph, anchor=(0.5, 0.5), rot=-52 + szk["rot"], z=0.05)
    if t > t_k - 0.36:
        W.rzecz(st, t, "sklejona karta", W.karta(), (fx + bx) / 2 if t > t_k - 0.06 else fx - 14, (fy - 11) if t > t_k - 0.36 else fy, 50, ph, anchor=(0.5, 0.5), rot=4 * szarp, z=0.02)
        for i in range(2):  # krople z karty wyjętej z kadzi
            q = A.okno(t, t_k - 0.3 + 0.12 * i, t_k + 0.02 + 0.12 * i)
            if 0 < q < 1:
                st.put(KL.spr("kropla kleju", W.arkusz(12, 14, [(KL.E(6, 7, 4, 6), (236, 218, 162), dict(cien=0.1))], 6043)), fx - 20 + 14 * i, fy + 12 + 50 * q * q, ph + 0.001, h=10, anchor=(0.5, 0.5), shadow=None, z=0.1)
        if t > T - 0.5:
            W.SW.iskry(st, t, T - 0.45, (fx + bx) / 2, fy - 12, p=ph + 0.002, seed=604)
    W.swiatlo(st, w, t, dim=1.0, extra=(1.04, 1.03, 0.98))


def _m(a, b, k):
    return a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k


_KSZTALT = [(-6, -22), (6, -22), (6, -12), (17, -10), (22, 6), (13, 20), (-13, 20), (-22, 6), (-17, -10), (-6, -12), (-6, -22)]


def _slad(q):
    """Punkt obrysu łopatki rysowanego jednym ruchem (q 0..1), względem środka kartki."""
    s = max(0.0, min(0.9999, q)) * (len(_KSZTALT) - 1)
    i = int(s)
    return _m(_KSZTALT[i], _KSZTALT[i + 1], s - i)


# ---------- 1966: ramię w hali ----------

@KL.klocek
def kanapka(seed=6051):
    """Kanapka z grubych kromek (66 × 44): sałata, szynka, ser."""
    return KL.sklej(66, 44, [(KL.P([(4, 30), (62, 28), (60, 42), (6, 42)]), (226, 186, 120), dict(edge=2)), (KL.P([(1, 26), (65, 24), (60, 33), (52, 29), (40, 34), (28, 29), (14, 34)]), (110, 158, 72), dict(edge=1)),
                             (KL.R(4, 20, 62, 27), (222, 120, 108), dict(edge=1)), (KL.R(3, 15, 63, 21), (244, 206, 92), dict(edge=1)), (KL.P([(4, 16), (10, 3), (56, 2), (62, 15)]), (214, 160, 90), dict(edge=2, shade=0.1))], seed)


@KL.klocek
def pieczatka(seed=6053):
    return KL.sklej(50, 60, [(KL.E(25, 13, 12, 11), (120, 72, 44), dict(edge=1)), (KL.R(19, 20, 31, 40), (120, 72, 44), dict(edge=1)), (KL.R(4, 38, 46, 52), (90, 56, 36), dict(edge=1)), (KL.R(5, 51, 45, 58), (196, 52, 44))], seed)


@KL.klocek
def odcisk(seed=6055):
    """Odcisk na czole: naklejka ELECTRICIAN: YES (160 × 92), czerwony tusz w ramce."""
    im = KL.sklej(160, 92, [(KL.R(3, 3, 157, 89), (250, 244, 226), dict(edge=1, kind="gladki"))], seed)

    def rys(d):
        d.rectangle([11, 11, 149, 81], outline=(190, 44, 40, 255), width=4)
        KL.napis(d, (80, 33), "ELECTRICIAN:", 18, (190, 44, 40), waga=900)
        KL.napis(d, (80, 61), "YES", 32, (190, 44, 40), waga=900)
    return KL.warstwa(im, rys)


@KL.klocek
def dyplom(seed=6057):
    """Dyplom inżyniera elektryka: ramka, kreski zamiast tekstu, czerwona pieczęć ze wstążką."""
    im = KL.sklej(130, 90, [(KL.R(2, 2, 128, 88), (250, 242, 218), dict(edge=1, kind="gladki"))], seed)

    def rys(d):
        d.rectangle([8, 8, 121, 81], outline=(190, 150, 70, 255), width=3)
        KL.napis(d, (65, 24), "DIPLOMA", 18, (60, 48, 40), waga=900)
        for i in range(3):
            d.line([(22, 42 + 10 * i), (96 - 14 * i, 42 + 10 * i)], fill=(120, 108, 96, 200), width=3)
        d.ellipse([92, 54, 114, 76], fill=(196, 52, 44, 255))
    return KL.warstwa(im, rys)


@KL.klocek
def kombinezon_pusty(seed=6059):
    """Zdjęty kombinezon (arkusz 150 × 250, kołnierz w (75, 8)): puste rękawy, zamek, nogawki, plama smaru."""
    k = (74, 104, 128)
    im = KL.sklej(150, 250, [(KL.P([(34, 20), (14, 34), (2, 120), (20, 126), (36, 62)]), KL.sh(k, 0.86), dict(edge=2)), (KL.P([(116, 20), (136, 34), (148, 118), (130, 126), (114, 62)]), KL.sh(k, 0.86), dict(edge=2)),
                             (KL.P([(36, 16), (62, 6), (88, 6), (114, 16), (116, 142), (118, 244), (82, 248), (75, 160), (68, 248), (30, 244), (34, 142)]), k, dict(edge=2, shade=0.16)), (KL.P([(58, 6), (92, 6), (75, 30)]), KL.sh(k, 0.7), dict(edge=1)),
                             (KL.R(34, 126, 116, 134), KL.sh(k, 0.72))], seed)

    def rys(d):
        d.line([(75, 30), (75, 124)], fill=(206, 200, 186, 230), width=3)
        d.ellipse([90, 84, 106, 96], fill=(52, 50, 52, 120))
    return KL.warstwa(im, rys)


@KL.klocek
def kubek_herbaty(seed=6061):
    """Japońska czarka bez ucha (44 × 46)."""
    return KL.sklej(44, 46, [(KL.P([(4, 6), (40, 6), (36, 44), (8, 44)]), (84, 116, 140), dict(edge=1, shade=0.16)), (KL.E(22, 7, 18, 5), (226, 232, 226), dict(edge=1)), (KL.E(22, 7, 14, 3.4), (150, 170, 84), dict(cien=0))], seed)


@KL.klocek
def stolek(seed=6067):
    """Drewniany taboret warsztatowy (110 × 110): deska siedziska szersza od siedzącego, cztery nogi, poprzeczka."""
    b = (176, 124, 72)
    return KL.sklej(110, 110, [(KL.P([(18, 14), (30, 14), (20, 109), (8, 109)]), KL.sh(b, 0.8), dict(edge=1)), (KL.P([(80, 14), (92, 14), (102, 109), (90, 109)]), KL.sh(b, 0.8), dict(edge=1)),
                               (KL.R(16, 66, 94, 76), KL.sh(b, 0.68), dict(edge=1)), (KL.R(1, 1, 109, 18), b, dict(edge=2, shade=0.1))], seed)


Y_STOL, X_ST, X_SKRZ = W.STOPY - 96, 600, 680


def s_reka_dyplom(st, w, t, T):
    """PP: Yokoi drzemie na stołku, głowa opada mu w rytm kart, dłoń na czarce stojącej na skrzynce; na „hired only” z lewej wchodzi
    urzędnik z teczką NEW LAW; na „new law” wyjmuje z niej pieczątkę; na „electrical” stempluje Yokoiowi czoło: ELECTRICIAN: YES;
    wychodzi w prawo za jego plecami i wsuwa dyplom pod uniesioną czarkę jako podkładkę."""
    t_h, t_n, t_e = sl("reka_dyplom", "hired"), sl("reka_dyplom", "new"), sl("reka_dyplom", "electrical")
    A.kadr(st, t, T, "PP", na=A.tor(t, (0.0, (612, 470)), (t_h, (560, 462)), (t_n, (556, 462)), (t_e, (576, 456))), ruch_="dojazd", seed=610, wejscie=(0, 40, 0.8))
    W.zbliz(st, A.tor(t, (0.0, 1.62), (t_h, 1.4), (t_n, 1.5), (t_e + 0.4, 1.36)))
    scena(st, w, t, tyl=True, kadz_=False)
    W.rzecz(st, t, "stołek", stolek(), X_ST, W.STOPY + 2, W.STOPY - Y_STOL + 8, W.P_LALKI - 0.006)
    ysk = W.STOPY - 104
    W.mebel(st, t, "skrzynka", "skrzynka_hala", (W.skrzynia(120, 130), {"blat": (4, 116, 4)}), X_SKRZ, 108, rzad="przod")
    # drzemka: głowa opada z każdą falą kart, podrywa się; po stemplu oczy otwarte
    f = (t * 1.05) % 1.0
    drz = 1 - A.okno(t, t_e - 0.04, t_e)
    kiw = (2 + 20 * A.gladko(min(1, f / 0.75)) * (f < 0.8) + 20 * (1 - A.gladko((f - 0.8) / 0.2)) * (f >= 0.8)) * drz
    ud = 9 * A.puls(t, t_e, 0.04, 0.06, 0.4)
    ip = A.gladko(A.okno(t, t_e + 0.36, t_e + 0.52)) - A.gladko(A.okno(t, t_e + 0.66, t_e + 0.8))  # czarka w górę i na dyplom
    kub = (X_SKRZ - 12, ysk + 2 - 26 * ip)
    szk = K.lalka(st, t, "yokoi", "yokoi_kombinezon", X_ST, h=312, flip=-1.0, wejscie=False, **W.siedzi_na("yokoi_kombinezon", Y_STOL + 6), lean=3 * math.sin(t * 6.6) * drz * 0.3 + 0.8 * ud,
                  przod=16 + 6 * math.sin(t * 3), tyl=(kub[0] - 6, kub[1] - 16), oczy="zamkniete" if drz > 0 else None, mina=[(0.0, "neutral"), (t_e, "zdziwienie"), (t_e + 0.8, "neutral")], kiwa=kiw + 0.7 * ud)
    W.rzecz(st, t, "czarka", kubek_herbaty(), kub[0], kub[1], 34, W.P_PRZOD + 0.006)
    if t < t_e - 0.3:
        W.para(st, t, kub[0], kub[1] - 34, W.P_PRZOD + 0.005, n=4, wys=70, szer=7, h=16, seed=611)
    if t > t_e:
        gx, gy = szk["punkt_g"](150, 76)
        W.rzecz(st, t, "odcisk", odcisk(), gx, gy, 36, szk["p"] + 0.003, anchor=(0.5, 0.5), rot=szk["glowa"].rot + 5, z=0.05)
    # urzędnik: wchodzi, szuka w teczce, stempluje, wychodzi za plecami Yokoia
    x = A.tor(t, (t_h - 0.55, -60), (t_h + 1.0, 452), (t_n + 0.7, 452), (t_e - 0.1, 496), (t_e + 0.2, 490), (T + 0.35, 1250))
    idz = t_h - 0.55 < t < t_h + 1.0 or t > t_e + 0.22
    if t > t_h - 0.6:
        gl = -0.024 if t > t_e + 0.1 else 0.0
        teczka = lambda s: s["punkt"](214, 326 + 70 * A.gladko(A.okno(t, t_e + 0.02, t_e + 0.2)))  # noqa: E731
        czolo = szk["punkt_g"](158, 84)
        if t < t_n:
            przod = 20 - 12 * math.sin(t * 9) * idz
        elif t < t_e - 0.4:
            przod = A.siega(lambda s: (s["punkt"](222, 318)[0], s["punkt"](222, 318)[1]), t, t_n - 0.05, t_n + 0.22, kat0=20)
        elif t < t_e + 0.2:
            q = A.okno(t, t_e - 0.4, t_e - 0.02)
            przod = lambda s: W.mix(s["punkt"](222, 318), (czolo[0] - 26, czolo[1] - 14 - 46 * math.sin(math.pi * min(1, q)) - 10 * (q >= 1) * A.okno(t, t_e + 0.05, t_e + 0.2)), A.gladko(q))  # noqa: E731
        else:
            przod = A.tor(t, (t_e + 0.2, 70), (t_e + 0.42, 34), (t_e + 0.62, 48), (t_e + 0.9, 20))
        ur = K.lalka(st, t, "urzędnik", "urzednik", x, h=306, flip=1.0, wejscie=False, glebia=gl, hop=8 if idz else 0, lean=(-3 if idz else 0) + 7 * A.puls(t, t_e - 0.12, 0.12, 0.05, 0.2), przod=W.dosieg(przod), tyl=teczka,
                     mina=[(0.0, "neutral"), (t_n + 0.3, "radosc"), (t_e - 0.2, "zlosc"), (t_e + 0.25, "radosc")], kiwa=8 * A.puls(t, t_n, 0.15, 0.5, 0.2))
        if ur:
            otw = A.gladko(A.okno(t, t_n - 0.05, t_n + 0.15)) * (1 - A.gladko(A.okno(t, t_n + 0.6, t_n + 0.8)))
            hx, hy = ur["tyl"]["dlon"]
            W.rzecz(st, t, "teczka NEW LAW", W.teczka("NEW\nLAW"), hx + 2, hy - 2, 62, ur["p"] + 0.0016, anchor=(0.5, 0.55), rot=-4 - 12 * otw, z=0.05 if t < t_e + 0.1 else 0.0)
            if t < t_e + 0.1:
                K.uk(st, t).napis("teczka NEW LAW", (0.14, 0.4, 0.86, 0.82), "NEW LAW", oprocz=("urzędnik", "pieczątka", "yokoi", "odcisk"))
            if t_n + 0.18 < t < t_e + 0.24:
                px, py = ur["przod"]["dlon"]
                kat = A.tor(t, (t_e - 0.4, 0), (t_e - 0.1, 60))
                W.rzecz(st, t, "pieczątka", pieczatka(), px, py, 40, ur["p"] + 0.004, anchor=(0.5, 0.25), rot=-kat, z=0.09)
    if t > t_e + 0.3:  # dyplom wsuwa się pod czarkę
        q = A.gladko(A.okno(t, t_e + 0.36, t_e + 0.6))
        W.rzecz(st, t, "dyplom", dyplom(), X_SKRZ - 46 + 34 * q, ysk + 6, 54, W.P_PRZOD + 0.004, anchor=(0.5, 0.96), sy=0.3 + 0.12 * (1 - q), rot=2)
    if t > t_e:
        W.najazd(st, t, t_e + 0.0, (gx + 14, gy + 34), szk["p"], m=2.5, dl=0.25, t1=t_e + 0.42, dl1=0.4)
    W.swiatlo(st, w, t, dim=1.0, extra=(1.04, 1.03, 0.98))


X_BR = 960  # brygadzista z kanapką


def s_reka_chwyt(st, w, t, T):
    """PO: cała hala. Yokoi zza pierwszej prasy wysuwa ramię nad rzędem maszyn; na „snatched” szczęki zaciskają się na kanapce, którą
    brygadzista niesie do ust; na „across the room” ramię składa się i kanapka jedzie przez całą halę; na „room” brygadzista gryzie powietrze."""
    t_s, t_a, t_r = sl("reka_chwyt", "snatched"), sl("reka_chwyt", "across") - 0.25, sl("reka_chwyt", "room")
    A.kadr(st, t, T, "PO", na=A.tor(t, (0.0, (560, 366)), (t_s, (650, 366)), (t_a, (650, 366)), (t_r, (610, 366))), ruch_="stoi", seed=612, wejscie=(-60, 0, 0.6))
    W.zbliz(st, A.tor(t, (0.0, 1.16), (t_s, 1.0), (t_a, 1.0), (t_r + 0.4, 1.06)))
    scena(st, w, t, kadz_=True, lej=False)
    u = K.uk(st, t)
    # brygadzista: kanapka do ust, oczy zamknięte z rozkoszy; potem gryzie powietrze
    usta = lambda s: (s["punkt"](186, 164)[0] - 26, s["punkt"](186, 164)[1] + 21)  # noqa: E731
    gryz = A.puls(t, t_r - 0.02, 0.08, 0.04, 0.1) + A.puls(t, t_r + 0.34, 0.08, 0.04, 0.12)
    br = K.lalka(st, t, "brygadzista", "brygadzista", X_BR, h=318, flip=-1.0, wejscie=False, lean=A.tor(t, (0, 0), (1.0, -3), (t_s, -5), (t_s + 0.15, 3), (t_r - 0.1, 0), (t_r, -6), (t_r + 0.8, 0)),
                 przod=A.siega(usta, t, 0.35, t_s - 0.12, t_r + 0.1, t_r + 0.5, kat0=34), tyl=12, oczy="zamkniete" if t < t_s + 0.05 or gryz > 0.4 else None, twarz_zakryta=1.2 < t < t_s + 0.1,
                 mina=[(0.0, "radosc"), (t_s + 0.05, "zdziwienie"), (t_r + 0.55, "zlosc")], kiwa=-6 * A.okno(t, 0.6, 1.5) * (1 - A.okno(t, t_s, t_s + 0.1)) - 16 * gryz)
    hx, hy = br["przod"]["dlon"]
    kan0 = (hx - 6, hy - 14)
    # ramię: od uchwytów Yokoia do kanapki i z powrotem
    X_YO = 246
    uch = (X_YO + 52, 518)
    cel = A.tor(t, (0.0, (470, 512)), (t_s - 0.05, (hx - 66, hy - 18)), (t_a, (hx - 74, hy - 22)), (t_r + 0.1, (468, 512)))
    if t < t_s - 0.05:
        cel = (cel[0], cel[1] - 34 * math.sin(math.pi * A.okno(t, 0.0, t_s - 0.05)))
    zac = A.gladko(A.okno(t, t_s - 0.08, t_s + 0.04))
    r_ = W.ramie(st, t, "ramię", uch[0], uch[1], cel, W.P_PRZOD + 0.012, n=13, dl=60, chwyt=1 - 0.7 * zac)
    K.lalka(st, t, "yokoi", "yokoi_kombinezon", X_YO, h=312, flip=1.0, wejscie=False, przod=r_["gora"], tyl=r_["dol"], lean=A.tor(t, (0, 4), (t_s, 6), (t_a + 0.1, 3), (t_r, 1)),
            mina=[(0.0, "neutral"), (t_s, "zdziwienie"), (t_a + 0.2, "radosc")], kiwa=3 * math.sin(t * 5))
    kx, ky = kan0 if t < t_s else (r_["czubek"][0] - 6, r_["czubek"][1] + 6)
    if t < t_s + 0.08 and t >= t_s:
        kx, ky = W.mix(kan0, (kx, ky), A.okno(t, t_s, t_s + 0.08))
    W.rzecz(st, t, "kanapka", kanapka(), kx, ky, 34, W.P_PRZOD + 0.0125, anchor=(0.5, 0.5), rot=4 * math.sin(t * 13) * (t > t_s), sx=-1.0)
    for i in range(4):  # okruszki po kanapce
        q = t - t_a - 0.1 - 0.12 * i
        if 0 < q < 0.6:
            st.put(KL.spr("okruch", W.arkusz(10, 8, [(KL.R(1, 1, 9, 7), (226, 186, 120), dict(edge=1))], 6063)), hx - 20 - 90 * i - 60 * q, hy - 10 + 380 * q * q, W.P_PRZOD + 0.02, h=6, anchor=(0.5, 0.5), rot=300 * q, shadow=None)
    W.najazd(st, t, t_r - 0.18, (br["punkt"](170, 190)[0] - 20, br["punkt"](170, 190)[1]), br["p"], m=2.1, dl=0.28)
    W.swiatlo(st, w, t, dim=1.0, extra=(1.04, 1.03, 0.98))


def s_reka_wezwanie(st, w, t, T):
    """Z, szarpnięcie: kamera spada z brygadzisty na ramię, które wystrzela jeszcze raz i łapie koniec krawata wchodzącego człowieka;
    Yokoi idzie wzrokiem po krawacie w górę: to prezes. Na „bring that thing” Yamauchi wskazuje ramię, na „office” sufit; Yokoi puszcza,
    a krawat zostaje pomięty w harmonijkę."""
    t_w, t_b, t_o = sl("reka_wezwanie", "saw"), sl("reka_wezwanie", "bring"), sl("reka_wezwanie", "office")
    X_YO, X_YA, t_c = 246, 596, 0.52  # t_c: szczęki łapią krawat
    A.kadr(st, t, T, "Z", na=A.tor(t, (0.0, (900, 474)), (0.12, (884, 476)), (t_c, (500, 498)), (t_w + 0.1, (510, 498)), (t_w + 0.8, (556, 432)), (t_b - 0.35, (556, 432)), (t_b + 0.2, (436, 446))), ruch_="stoi", seed=614, wstrzas=[(t_c, 9)])
    W.zbliz(st, A.tor(t, (0.0, 1.22), (t_w, 1.22), (t_w + 0.75, 1.36), (t_b - 0.35, 1.36), (t_b + 0.2, 0.94), (t_o, 0.98), (T, 1.04)))
    scena(st, w, t, tempo=0.9, lej=False)
    K.lalka(st, t, "brygadzista", "brygadzista", X_BR, h=318, flip=-1.0, wejscie=False, przod=20, tyl=12, mina="zlosc")
    t_p = t_o - 0.05  # Yokoi puszcza krawat
    zl = A.gladko(A.okno(t, t_c - 0.1, t_c + 0.02))
    LAP = (478, 508)
    cel = A.tor(t, (0.0, (396, 498)), (t_c, LAP), (t_w, LAP), (t_w + 0.5, (LAP[0] - 6, 502)), (t_p, (LAP[0] - 6, 502)), (t_p + 0.4, (436, 512)))
    x = A.tor(t, (0.0, 1500), (t_c, X_YA + 14), (t_c + 0.2, X_YA))
    ya_l = A.tor(t, (0.0, 8), (t_c - 0.02, 8), (t_c + 0.12, -9), (t_w + 0.6, 4), (t_b, 0))
    ya = K.lalka(st, t, "yamauchi", "yamauchi_mlody", x, h=322, flip=-1.0, wejscie=False, lean=-ya_l, tyl=8 + 30 * math.sin(t * 16) * (t < t_c), hop=9 if t < t_c else 0,
                 przod=A.tor(t, (t_b - 0.12, 8), (t_b + 0.2, 62), (t_o - 0.5, 60), (t_o - 0.1, 168)) + 3 * math.sin(t * 16) * A.okno(t, t_b + 0.2, t_b + 0.3) - 30 * math.sin(t * 16) * (t < t_c),
                 mina=[(0.0, "neutral"), (t_c, "zdziwienie"), (t_w + 0.9, "zlosc"), (t_b, "neutral")], kiwa=A.tor(t, (0, 0), (t_c, 0), (t_c + 0.15, 12), (t_b - 0.3, 10), (t_b, 0), (t_o - 0.4, 2), (t_o, -8)), mowi=[(t_b - 0.3, t_o + 0.45)])
    r_ = W.ramie(st, t, "ramię", X_YO + 50, 512, cel, W.P_PRZOD + 0.012, n=7, dl=62, chwyt=1 - 0.95 * zl * (1 - A.okno(t, t_p, t_p + 0.1)))
    K.lalka(st, t, "yokoi", "yokoi_kombinezon", X_YO, h=312, flip=1.0, wejscie=False, przod=r_["gora"], tyl=r_["dol"], lean=A.tor(t, (0, 5), (t_w, 3), (t_w + 0.8, -2), (t_p, -1), (t_p + 0.3, -5)),
            mina=[(0.0, "radosc"), (t_w - 0.1, "zdziwienie"), (t_w + 0.7, "strach")], kiwa=A.tor(t, (0, 9), (t_w, 9), (t_w + 0.7, -9), (t_b, -4), (t_b + 0.3, 8), (t_o - 0.1, 0), (t_o + 0.2, -10)))
    if ya is None:
        return
    # krawat: powiewa w marszu, naciąga się od szyi do szczęk, po puszczeniu zostaje pomięta harmonijka
    sz = ya["punkt"](158, 236)
    pk = ya["p"] + 0.004
    KR = (176, 50, 48)
    if t < t_p:
        kon = (r_["czubek"][0] - 12, r_["czubek"][1])
        sr = ((sz[0] + kon[0]) / 2, (sz[1] + kon[1]) / 2 + 26 - 22 * A.okno(t, t_c, t_c + 0.15))
        luz = 1 - A.okno(t, t_c - 0.06, t_c)
        kon = W.mix(kon, (sz[0] - 84, sz[1] + 22 + 9 * math.sin(t * 26)), luz)
        sr = W.mix(sr, (sz[0] - 40, sz[1] - 4 - 7 * math.sin(t * 26)), luz)
        wst = [((1 - q) ** 2 * sz[0] + 2 * q * (1 - q) * sr[0] + q * q * kon[0], (1 - q) ** 2 * sz[1] + 2 * q * (1 - q) * sr[1] + q * q * kon[1]) for q in [i / 14 for i in range(15)]]
    else:
        s = 1 + 0.6 * math.exp(-6 * (t - t_p)) * math.cos(22 * (t - t_p))
        wst = [(sz[0] - (3 + 15 * (i % 2)) * (1 if i else 0), sz[1] + 9.5 * i * s) for i in range(9)]
    st.line(wst, pk, width=15 if t < t_p else 13, color=KL.sh(KR, 0.7), alpha=1.0, z=0.04)
    st.line(wst, pk, width=11 if t < t_p else 9, color=KR, alpha=1.0, z=0.041)
    W.swiatlo(st, w, t, dim=1.0, extra=(1.04, 1.03, 0.98))


def s_reka_awans(st, w, t, T):
    """PP, odjazd: Yokoi ściąga kombinezon, pod spodem koszula i krawat; na „machines” odwiesza go na dźwignię prasy; na „new job” wychodzi
    w prawo; na „inventing” ramię wraca samo z prawej i zdejmuje z haka oliwiarkę na pamiątkę."""
    t_m, t_n, t_i = sl("reka_awans", "machines"), sl("reka_awans", "new"), sl("reka_awans", "inventing")
    A.kadr(st, t, T, "PP", na=A.tor(t, (0.0, (470, 420)), (t_m, (480, 400)), (t_i, (600, 372))), ruch_="stoi", seed=616, wejscie=(30, 26, 0.6))
    W.zbliz(st, A.tor(t, (0.0, 1.5), (t_m + 0.3, 1.36), (t_i, 1.06)))
    scena(st, w, t, tyl=True, kadz_=False, tempo=0.9)
    dzw = (X_M[0] + 73, Y_M + 37 - 66)  # gałka dźwigni pierwszej prasy
    HAK = (628, 306)
    W.deko(st, "hak", W.arkusz(30, 40, [(KL.R(8, 2, 22, 16), (120, 84, 50), dict(edge=1)), (KL.L([(15, 12), (15, 26), (22, 32), (26, 26)], 4), (70, 70, 72))], 6065), HAK[0], HAK[1] - 26, h=34, napisy=False)
    t_w = t_m + 0.15
    x = A.tor(t, (0.0, 520), (1.1, 520), (t_w - 0.25, 444), (t_n - 0.05, 444), (t_i + 0.5, 1160))
    fl = 1.0 - 2.0 * A.gladko(A.okno(t, 1.0, 1.22)) + 2.0 * A.gladko(A.okno(t, t_n - 0.35, t_n - 0.13))
    zd = A.gladko(A.okno(t, 0.0, 0.95))  # kombinezon schodzi z ramion na bok
    trz = lambda s: (s["bark_przod"][0] + 60 * s["flip"], s["bark_przod"][1] + 14 - 34 * A.okno(t, 1.1, t_w))  # noqa: E731
    if t < 1.0:
        przod = lambda s: W.mix(s["punkt"](214, 236), trz(s), zd)  # noqa: E731
        tyl = lambda s: W.mix(s["punkt"](108, 236), s["punkt"](124, 420), zd)  # noqa: E731
    else:
        przod = (lambda s: W.mix(trz(s), (dzw[0] + 8, dzw[1] + 8), A.gladko(A.okno(t, t_w - 0.3, t_w)))) if t < t_w else A.siega((dzw[0] + 8, dzw[1] + 8), t, -1, -0.9, t_w + 0.1, t_w + 0.4, kat0=10 + 26 * math.sin(t * 15) * (t > t_n))
        tyl = 10 - 26 * math.sin(t * 15) * (t > t_n)
    idz = 1.1 < t < t_w - 0.25 or t > t_n
    szk = K.lalka(st, t, "yokoi", "yokoi_koszula", x, h=312, flip=fl, wejscie=False, hop=8 if idz else 0, przod=przod, tyl=tyl, lean=5 * math.sin(t * 9) * (t < 1.0) * 0.5 + 4 * A.okno(t, t_n, t_n + 0.3),
                  mina=[(0.0, "neutral"), (0.9, "radosc"), (t_w, "neutral"), (t_n, "radosc")], kiwa=A.tor(t, (0, 8), (0.9, 0), (t_w, 4), (t_n, 0)))
    if szk is None:
        return
    if t < t_w:
        gx, gy = W.mix(szk["punkt"](150, 214), szk["przod"]["dlon"], min(1, 1.15 * zd))
        W.rzecz(st, t, "kombinezon", kombinezon_pusty(), gx, gy - 4, 150, szk["p"] + 0.003, anchor=(0.5, 0.05), rot=7 * math.sin(t * 7) * zd, sx=1.0 - 0.25 * zd, z=0.03)
    else:
        dt = t - t_w
        W.rzecz(st, t, "kombinezon", kombinezon_pusty(), dzw[0], dzw[1] - 2, 150, P_TYL + 0.006, anchor=(0.5, 0.05), rot=13 * math.exp(-1.6 * dt) * math.sin(7 * dt), sx=0.75)
    # oliwiarka na haku; ramię z prawej zabiera ją ze sobą
    H_O = 70
    if t < t_i + 0.12:
        ob = (HAK[0] + 4, HAK[1] + 2)
        rot = 2 * math.sin(t * 2.4) + 9 * A.puls(t, t_i, 0.05, 0.03, 0.1)
    if t > t_n + 0.1:
        cel = A.tor(t, (t_n + 0.1, (1240, 420)), (t_i - 0.05, (HAK[0] + 44, HAK[1] + 34)), (t_i + 0.12, (HAK[0] + 44, HAK[1] + 34)), (T + 0.25, (1190, 380)))
        r_ = W.ramie(st, t, "ramię", 1300, 420, cel, W.P_LALKI - 0.012, n=11, dl=66, chwyt=1 - 0.75 * A.okno(t, t_i - 0.08, t_i + 0.02))
        if t >= t_i + 0.12:
            q = A.okno(t, t_i + 0.12, t_i + 0.22)
            ob = W.mix((HAK[0] + 4, HAK[1] + 2), (r_["czubek"][0] - 6, r_["czubek"][1] - 36), q)
            rot = 16 * math.sin((t - t_i) * 9)
    W.rzecz(st, t, "oliwiarka", W.oliwiarka(), ob[0], ob[1], H_O, W.P_LALKI - 0.0125 if t > t_i else W.P_DEKO + 0.012, anchor=(0.86, 0.6), rot=rot - 6)
    W.swiatlo(st, w, t, dim=1.0, extra=(1.04, 1.03, 0.98))
