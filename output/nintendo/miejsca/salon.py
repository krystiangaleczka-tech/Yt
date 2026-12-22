"""Miejsce: salon gier, dwa miasta (PLAN_MIEJSC: salon).

Znak rozpoznawczy: rząd automatów tyłem do nas, blask ekranów na twarzach. Palety: „seattle” — róż i cyjan neonu;
„kioto” — zieleń i ciepły papier lampionów.
Ujęcia: usa_test (PP: gracze, RADAR SCOPE · TEST, Arakawa liczy monety), usa_zaklad (Z: ORDER 3,000), d_moneta (Z: dłoń pełna monet).
"""
import math

import wspolne as W
from wspolne import A, K, KL, P, sl

MIEJSCE = "salon"
ROZ, CYJAN, ZIELEN, PAPIER = (255, 92, 160), (72, 214, 226), (74, 128, 92), (250, 226, 170)
ZLOTO = (236, 186, 74)


@KL.klocek
def sciana_salonu(war="seattle", seed=7701):
    """Ściana (2000 × 660): Seattle — granatowy tynk, boazeria do pasa i zygzak z neonu; Kioto — zielone panele i kratownica z papierem."""
    if war == "seattle":
        k, b = (58, 48, 92), (92, 58, 62)
        zyg = [(x, 210 + (26 if (x // 100) % 2 else -26)) for x in range(-100, 2200, 100)]
        parts = [(KL.R(0, 0, 2000, 660), k, dict(cien=0, shade=0.08)), (KL.L(zyg, 20), KL.sh(k, 0.6), dict(edge=1)), (KL.L(zyg, 9), CYJAN, dict(cien=0)), (KL.R(0, 420, 2000, 660), b, dict(edge=2)), *[(KL.R(120 * i + 10, 440, 120 * i + 108, 640), KL.sh(b, 1.14), dict(edge=1, shade=0.1)) for i in range(17)], (KL.R(0, 410, 2000, 426), KL.sh(b, 1.5), dict(edge=1))]
    else:
        k, b = ZIELEN, (84, 62, 48)
        parts = [(KL.R(0, 0, 2000, 660), k, dict(cien=0, shade=0.08)), (KL.R(0, 430, 2000, 660), b, dict(edge=2)), *[(KL.R(100 * i + 8, 448, 100 * i + 92, 642), KL.sh(b, 1.12), dict(edge=1, shade=0.1)) for i in range(20)], (KL.R(0, 420, 2000, 434), KL.sh(b, 1.4), dict(edge=1))]
        for i in range(5):
            x = 60 + 400 * i
            parts += [(KL.R(x, 130, x + 280, 390), b, dict(edge=2)), (KL.R(x + 12, 142, x + 268, 378), PAPIER, dict(edge=0, kind="gladki")), *[(KL.R(x + 12 + 51 * j - 3, 142, x + 12 + 51 * j + 3, 378), b, dict(cien=0.2)) for j in range(1, 5)], *[(KL.R(x + 12, 142 + 59 * j - 3, x + 268, 142 + 59 * j + 3), b, dict(cien=0.2)) for j in range(1, 4)]]
    return KL.sklej(2000, 660, parts, seed)


@KL.klocek
def neon(tekst="SEATTLE", w=420, h=120, kolor=ROZ, seed=7703):
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (40, 32, 58), dict(edge=2)), (KL.R(8, 8, w - 8, h - 8), kolor, dict(cien=0)), (KL.R(14, 14, w - 14, h - 14), (34, 26, 48), dict(cien=0))], seed)
    sz = min(h * 0.6, (w - 46) * 1.42 / len(tekst))
    return KL.warstwa(im, lambda d: (KL.napis(d, (w / 2, h / 2 + 2), tekst, sz, tuple(KL.mix(kolor, (255, 255, 255), 0.45)), waga=900)))


@KL.klocek
def lampion(i=0, seed=7705):
    k = ((250, 214, 140), (238, 116, 84), (250, 228, 170))[i]
    im = KL.sklej(110, 170, [(KL.R(38, 4, 72, 18), (60, 46, 42), dict(edge=1)), (KL.E(55, 88, 50, 70), k, dict(edge=2, shade=0.1)), (KL.R(38, 154, 72, 166), (60, 46, 42), dict(edge=1))], seed + i)
    return KL.warstwa(im, lambda d: [d.arc([5, 88 - 70 + 20 * j - 8, 105, 88 - 70 + 20 * j + 14], 10, 170, fill=KL.sh(k, 0.72) + (190,), width=2) for j in range(7)])


@KL.klocek
def moneta(r=17, seed=7707):
    d_ = 2 * r + 4
    return KL.sklej(d_, d_, [(KL.E(d_ / 2, d_ / 2, r, r), ZLOTO, dict(edge=2, shade=0.15)), (KL.E(d_ / 2, d_ / 2, r * 0.62, r * 0.62), KL.sh(ZLOTO, 1.18), dict(edge=1))], seed)


@KL.klocek
def pudelko_monet(seed=7709):
    """Pudełko na monety (220 × 120), otwarte: przód; monety wystają zza krawędzi."""
    return KL.sklej(220, 96, [(KL.R(2, 8, 218, 94), (150, 60, 60), dict(edge=2, shade=0.12)), (KL.R(2, 4, 218, 20), (180, 78, 72), dict(edge=1)), (KL.E(110, 56, 24, 20), ZLOTO, dict(edge=1))], seed)


@KL.klocek
def _lada_salonu(seed=7711):
    """Lada (1000 × 210): fioletowy front w pikowane romby, chromowany kant, blat."""
    k = (110, 58, 106)
    im = KL.sklej(1000, 210, [(KL.R(8, 24, 992, 210), k, dict(edge=2, shade=0.1)), (KL.R(0, 18, 1000, 34), (206, 208, 216), dict(edge=1)), (KL.R(0, 0, 1000, 22), (232, 214, 190), dict(edge=2))], seed)
    return KL.warstwa(im, lambda d: [(d.line([(x, 44), (x + 78, 200)], fill=KL.sh(k, 0.66) + (200,), width=3), d.line([(x + 78, 44), (x, 200)], fill=KL.sh(k, 0.66) + (200,), width=3)) for x in range(0, 1000, 78)])


def scena(st, w, t, war="seattle", lada=True, automaty=True, neony=1.0, x_lady=1010):
    W.sciana(st, sciana_salonu(war), x0=-360, y0=-50)
    if war == "seattle":
        W.podloga(st, KL.podloga(2400, 170, "wykladzina", (76, 44, 92), (104, 58, 116), seed=7713))
        pul = neony * (0.9 + 0.1 * math.sin(t * 13) * math.sin(t * 5.3))
        W.deko(st, "neon SEATTLE", neon(), 1004, 176, w=360, p=W.P_DEKO, napisy=False)
        st.put(W.J.glow(), 1004, 228, W.P_DEKO + 0.002, w=900, anchor=(0.5, 0.5), mode="add", alpha=0.42 * pul, shadow=None, tint=(1.0, 0.36, 0.62))
        for x in (60, 420):
            st.put(W.J.glow(), x, 170, W.P_SC + 0.002, w=760, anchor=(0.5, 0.5), mode="add", alpha=0.26 * pul, shadow=None, tint=(0.3, 0.86, 0.95))
    else:
        W.podloga(st, KL.podloga(2400, 170, "deski", (120, 88, 62), seed=7715))
        for i, x in enumerate((90, 330, 570, 810, 1050, 1290)):
            W.Z0.hang(st, KL.spr(f"lampion {i % 3}", lampion(i % 3)), x, 132 + 26 * (i % 2), W.P_SC + 0.05, 1.0, t, 771 + i, h=132, drop=260, sway=1.4, string=True)
            st.put(W.J.glow(), x, 206 + 26 * (i % 2), W.P_SC + 0.052, w=420, anchor=(0.5, 0.5), mode="add", alpha=0.36, shadow=None, tint=(1.0, 0.82, 0.46))
    if lada and war == "seattle":
        W.mebel(st, t, "lada", "lada_salonu", (_lada_salonu(), {"blat": (0.0, 10.0, 1000.0)}), x_lady, 176, glebia=0.004, y=W.STOPY + 4)
    W.rampa(st)


def blask(st, t, x, y, p, w=360, kol=(0.5, 0.95, 1.0), k=1.0):
    """Drgający blask ekranu odwróconego od nas: pada na twarze i sufit."""
    f = 0.72 + 0.28 * abs(math.sin(t * 9.3)) * abs(math.sin(t * 4.1 + 1))
    st.put(W.J.glow(), x, y, p, w=w, anchor=(0.5, 0.5), mode="add", alpha=0.55 * f * k, shadow=None, tint=kol)


YB = W.STOPY + 4 - 176 + 8  # blat lady
X_P = 836  # pudełko na monety
X_SK = 1138  # skarbonka oddziału


def s_usa_test(st, w, t, T):
    """PP, panorama w prawo, Seattle: trzej gracze tłoczą się przy automacie stojącym tyłem do nas, blask na twarzach; na „Radar Scope” zawieszka
    RADAR SCOPE · TEST; na „hit” moneta za monetą wpada do pudełka na ladzie; na „Seattle” pod neonem Arakawa (podpis) liczy je i rozjaśnia się."""
    t_r, t_h, t_s = sl("usa_test", "Radar"), sl("usa_test", "hit"), sl("usa_test", "Seattle")
    A.kadr(st, t, T, "PP", na=A.tor(t, (-0.2, (270, 420)), (t_r, (360, 420)), (t_h - 0.4, (440, 424)), (t_h + 0.5, (790, 436)), (t_s, (970, 420)), (T, (1000, 420))), ruch_="stoi", seed=771, wejscie=(-110, 0, 0.7))
    W.zbliz(st, A.tor(t, (0.0, 1.22), (t_r, 1.14), (t_h - 0.4, 1.18), (t_h + 0.6, 1.12), (t_s + 0.1, 1.26), (T, 1.38)))
    scena(st, w, t)
    # rząd automatów w głębi, tyłem
    for i, x in enumerate((-150, 40, 640)):
        W.deko(st, f"automat w rzędzie {i}", W.automat_tyl((2, 4, 0)[i], folia=False), x, W.STOPY - 46, h=318, p=0.72 + 0.001 * i, anchor=(0.5, 1.0), napisy=False, tint=(0.62, 0.58, 0.84))
        blask(st, t + i, x + 30, 330, 0.719, w=360, kol=((1.0, 0.5, 0.8), (0.6, 1.0, 0.7), (1.0, 0.8, 0.4))[i], k=0.6)
    # testowany automat stoi przodem do graczy, tyłem do nas; gracze za nim, twarze w blasku
    X_A = 330
    GR = (("gracz_1", X_A - 192, 352, 1.0), ("gracz_2", X_A + 2, 378, 1.0), ("gracz_3", X_A + 136, 326, -1.0))
    traf = 0.5 + 0.5 * math.sin(t * 2.6)
    for i, (key, x, h, fl) in enumerate(GR if t < t_s + 0.3 else ()):  # dalej są już poza kadrem
        nap = 6 * math.sin(t * 5.2 + i * 2.1)
        K.lalka(st, t, f"gracz {i}", key, x + 0.4 * nap, h=h, flip=fl, wejscie=False, glebia=-0.03 + 0.004 * i, przod=70 + 8 * math.sin(t * 8 + i), tyl=(20, 130 + 14 * math.sin(t * 7), 24)[i], lean=(6, 0, 6)[i] + 0.5 * nap, hop=0,
                mina=[(0.0, ("radosc", "zlosc", "zdziwienie")[i]), (1.2 + 0.3 * i, ("zdziwienie", "radosc", "radosc")[i]), (3.0 + 0.2 * i, ("radosc", "zlosc", "zdziwienie")[i])], kiwa=12 + 4 * math.sin(t * 4.4 + i * 1.6))
    blask(st, t, X_A + 10, 430, W.P_LALKI - 0.012, w=560, kol=(0.55, 0.98, 1.0), k=1.1)
    st.put(KL.spr("snop ekranu", KL.snop(300, 520, (170, 250, 255))), X_A + 6, 470, W.P_LALKI - 0.024, h=330, anchor=(0.5, 1.0), mode="add", alpha=0.30 + 0.1 * traf, rot=180, shadow=None)
    W.deko(st, "automat na próbie", W.automat_tyl(3, folia=False), X_A, W.STOPY - 8, h=262, p=W.P_LALKI + 0.004, anchor=(0.5, 1.0), rot=0.7 * math.sin(t * 11) * (math.sin(t * 2.3) > 0.2), napisy=False)
    W.zawieszka_czas(st, t, "RADAR SCOPE · TEST", t_r - 0.05, 2.0, x=430, y=172)
    # pudełko i monety: lecą łukiem jedna za drugą
    n = 0
    for i in range(16):
        t0 = t_h - 0.42 + 0.17 * i
        q = (t - t0) / 0.42
        if q >= 1:
            n += 1
        elif q > 0:
            x = X_A + 120 + (X_P + 20 * math.sin(i * 2) - X_A - 120) * q
            y = 440 + (YB - 90 - 440) * q - 200 * math.sin(math.pi * q) * 0.9
            st.put(KL.spr("moneta", moneta()), x, y, W.P_PRZOD + 0.012, h=36, anchor=(0.5, 0.5), sx=max(0.15, abs(math.cos(q * 11 + i))), shadow=(2, 3, 4, 0.35))
    for i in range(min(n, 14) + 3):
        st.put(KL.spr("moneta", moneta()), X_P - 74 + 25 * (i % 7) + 8 * (i // 7), YB - 74 - 9 * (i // 7) - 5 * (i % 2), W.P_PRZOD + 0.0062 - 0.0002 * (i // 7), h=38, anchor=(0.5, 0.5), shadow=(1, 2, 3, 0.35))
    W.rzecz(st, t, "pudełko na monety", pudelko_monet(), X_P, YB + 2, 78, W.P_PRZOD + 0.0075, rot=1.6 * math.sin(t * 40) * (0 < n < 16 and t < t_s + 0.4))
    W.rzecz(st, t, "skarbonka AMERICAN BRANCH", skarbonka(), X_SK, YB - 2, 122, W.P_PRZOD + 0.0045)
    # Arakawa za ladą, liczy
    X_AR = 1010
    bra = (t * 1.5) % 1.0
    cel = W.mix((X_P + 66, YB - 60), (X_AR - 26, YB - 14), A.gladko(bra)) if t > t_h - 0.2 else (X_AR - 50, YB - 6)
    for i in range(int(max(0.0, t - t_h) * 1.5) + 1):
        st.put(KL.spr("moneta", moneta()), X_AR + 74 + 2 * (-1) ** i, YB - 6 - 9 * i, W.P_PRZOD + 0.006 + 0.0002 * i, h=34, anchor=(0.5, 0.5), sy=0.42, shadow=(1, 2, 2, 0.35))
    szk = K.lalka(st, t, "arakawa", "arakawa", X_AR, h=326, flip=-1.0, wejscie=False, glebia=-0.02, przod=W.dosieg(cel), tyl=W.dosieg((X_AR + 66, YB - 26), "tyl") if t < t_s + 0.1 else A.tor(t, (t_s + 0.1, 40), (t_s + 0.45, 150), (T, 146)), mina=[(0.0, "neutral"), (t_h + 0.2, "zdziwienie"), (t_s, "radosc")],
                  kiwa=A.tor(t, (0, 8), (t_h, 12), (t_s - 0.1, 10), (t_s + 0.25, -8), (T, -4)), lean=A.tor(t, (0, 0), (t_h, 4), (t_s, 0), (t_s + 0.3, -4)))
    if t > t_s - 0.1 and szk:
        blask(st, t * 0.2, *W.twarz(szk)[0], szk["p"] + 0.004, w=420 * A.gladko(A.okno(t, t_s - 0.1, t_s + 0.3)), kol=(1.0, 0.62, 0.76), k=0.6)
    if t > t_s + 0.05:
        W.podpis(st, t, "MINORU ARAKAWA", 1178, 356, t_s - 0.25, 1.6)
    W.swiatlo(st, w, t, dim=1.0, extra=(1.02, 0.94, 1.08))


@KL.klocek
def formularz(zera=0, podpis=0, seed=7721):
    """Formularz ORDER (300 × 210) ze szczotką ilości: 3 i dopisane zera (z przecinkiem), podpis w 4 krokach."""
    im = KL.sklej(300, 210, [(KL.R(3, 3, 297, 207), (252, 248, 234), dict(edge=2, kind="gladki")), (KL.R(3, 3, 297, 50), (44, 92, 128), dict(edge=1))], seed)

    def rys(d):
        KL.napis(d, (150, 27), "ORDER", 34, (252, 248, 234), waga=900)
        ile = ("3", "30", "300", "3,000")[zera]
        KL.napis(d, (150, 100), ile, 66, (170, 40, 38), waga=900)
        d.line([(30, 142), (270, 142)], fill=(120, 116, 110, 180), width=3)
        d.line([(120, 188), (276, 188)], fill=(120, 116, 110, 180), width=2)
        pts = [(130 + 3.4 * i, 176 + 11 * math.sin(i * 0.85) * (0.6 + 0.4 * math.sin(i * 0.3))) for i in range(40)]
        k = int(10 * podpis)
        if k > 1:
            d.line(pts[:k], fill=(34, 40, 80, 255), width=4)
    return KL.warstwa(im, rys)


@KL.klocek
def skarbonka(seed=7723):
    """Skarbonka oddziału (230 × 190): blaszany domek z daszkiem, szczeliną i napisem AMERICAN BRANCH."""
    k = (66, 104, 150)
    im = KL.sklej(230, 190, [(KL.P([(4, 66), (115, 4), (226, 66)]), (196, 66, 56), dict(edge=2, shade=0.1)), (KL.R(82, 34, 148, 44), (50, 24, 28), dict(edge=1)), (KL.R(16, 62, 214, 186), k, dict(edge=2, shade=0.12)), (KL.R(28, 82, 202, 158), (252, 244, 220), dict(edge=1)), (KL.R(8, 178, 222, 190), KL.sh(k, 0.7), dict(edge=1))], seed)
    return KL.warstwa(im, lambda d: (KL.napis(d, (115, 104), "AMERICAN", 27, (150, 40, 44), waga=900), KL.napis(d, (115, 136), "BRANCH", 27, (150, 40, 44), waga=900)))


@KL.klocek
def pioro(seed=7725):
    return KL.sklej(120, 24, [(KL.P([(0, 14), (22, 6), (22, 20)]), (206, 208, 214), dict(edge=1)), (KL.R(20, 4, 112, 20), (40, 44, 72), dict(edge=1)), (KL.R(70, 4, 78, 20), ZLOTO)], seed)


def s_usa_zaklad(st, w, t, T):
    """Z, najazd: ta sama lada; Arakawa już podpisuje formularz ORDER; na „bet most” obiema dłońmi przesuwa całą skarbonkę AMERICAN BRANCH na drugą
    stronę lady; na „three thousand” na formularzu dopisują się zera: 3,000; na „machines” uśmiech zostaje, a brew zaczyna drgać."""
    t_b, t_3, t_m = sl("usa_zaklad", "bet"), sl("usa_zaklad", "three"), sl("usa_zaklad", "machines")
    A.kadr(st, t, T, "Z", na=A.tor(t, (0.0, (1000, 420)), (0.5, (990, 446)), (t_b - 0.1, (1000, 466)), (t_b + 0.8, (912, 476)), (t_3 - 0.2, (916, 476)), (t_3 + 0.15, (906, 488)), (t_m - 0.05, (930, 478)), (t_m + 0.25, (1000, 414)), (T, (1002, 410))), ruch_="stoi", seed=772)
    W.zbliz(st, A.tor(t, (0.0, 0.85), (0.5, 0.98), (t_b, 1.02), (t_b + 0.8, 0.94), (t_3 - 0.2, 1.0), (t_3 + 0.15, 1.2), (t_m - 0.05, 1.22), (t_m + 0.25, 1.42), (T, 1.5)))
    scena(st, w, t)
    X_AR = 1010
    # formularz stoi oparty o pudełko, pochylony ku nam: napisy czytelne
    XF, YF = 852, YB + 4
    zera = 0 if t < t_3 - 0.05 else 1 if t < t_3 + 0.12 else 2 if t < t_3 + 0.29 else 3
    pod = min(4, int(A.okno(t, 0.2, 1.15) * 4.99))
    zj = 1 - A.ruch(A.okno(t, -0.10, 0.36), 0.0, 0.05)  # formularz zjeżdża na nitkach na ladę
    for s_ in (-52, 52):
        if zj > 0.01:
            st.line([(XF + s_, -200), (XF + s_, YF - 128 - 420 * zj)], W.P_PRZOD + 0.0069, width=1.6, color=(226, 214, 230), alpha=0.8)
    # pudełko z monetami z poprzedniego ujęcia zostaje na swoim miejscu
    for i in range(17):
        st.put(KL.spr("moneta", moneta()), X_P - 74 + 25 * (i % 7) + 8 * (i // 7), YB - 74 - 9 * (i // 7) - 5 * (i % 2), W.P_PRZOD + 0.0022 - 0.0002 * (i // 7), h=38, anchor=(0.5, 0.5), shadow=(1, 2, 3, 0.35))
    W.rzecz(st, t, "pudełko na monety", pudelko_monet(), X_P, YB + 2, 78, W.P_PRZOD + 0.003)
    q = A.ruch(A.okno(t, t_b - 0.05, t_b + 0.75), 0.06, 0.04)
    XS = X_SK - 456 * q  # skarbonka jedzie w lewo, przed formularzem i za nim nie ma nic
    pcha = t_b - 0.4 < t < t_b + 0.95
    W.deko(st, f"formularz ORDER {zera}", formularz(zera, pod), XF, YF - 420 * zj, h=132, p=W.P_PRZOD + 0.007, anchor=(0.5, 1.0), rot=-1.5 + 5 * zj + 1.2 * A.puls(t, t_3 + 0.29, 0.05, 0.05, 0.2), napisy=False)
    if t > t_3 + 0.3:
        K.uk(st, t).napis(f"formularz ORDER {zera}", (0.2, 0.32, 0.8, 0.64), "3,000", oprocz=("arakawa",))
        W.SW.iskry(st, t, t_3 + 0.3, XF, YF - 80, p=W.P_PRZOD + 0.009, seed=13)
    W.rzecz(st, t, "skarbonka AMERICAN BRANCH", skarbonka(), XS, YB - 2, 122, W.P_PRZOD + 0.0045, rot=A.tor(t, (t_b - 0.05, 0), (t_b + 0.1, 5), (t_b + 0.7, 2), (t_b + 0.85, -3), (t_b + 1.0, 0)))
    if t > t_b + 0.9 or t < t_b:
        K.uk(st, t).napis("skarbonka AMERICAN BRANCH", (0.12, 0.42, 0.88, 0.84), "AMERICAN BRANCH", oprocz=("arakawa", "formularz ORDER 0", "formularz ORDER 1", "formularz ORDER 2", "formularz ORDER 3"))
    for i in range(int(4)):  # monety z testu przeskakują do szczeliny, zanim skarbonka ruszy
        t0 = 0.12 + 0.24 * i
        z = (t - t0) / 0.3
        if 0 < z < 1:
            st.put(KL.spr("moneta", moneta()), X_AR + 74 + (XS - X_AR - 74) * z, YB - 40 - 150 * math.sin(math.pi * min(1, 0.25 + 0.6 * z)) - 40 * z, W.P_PRZOD + 0.004, h=32, anchor=(0.5, 0.5), sx=max(0.2, abs(math.cos(z * 9))), shadow=(1, 2, 3, 0.3))
        elif z <= 0:
            st.put(KL.spr("moneta", moneta()), X_AR + 74 + 2 * (-1) ** i, YB - 6 - 9 * (3 - i), W.P_PRZOD + 0.0062 + 0.0002 * (3 - i), h=34, anchor=(0.5, 0.5), sy=0.42, shadow=(1, 2, 2, 0.35))
    pis = (XF + 20 + 34 * A.okno(t, 0.2, 1.15) + 3 * math.sin(t * 30) * (0.3 < t < 1.15), YF - 26 + 4 * math.sin(t * 23) * (0.3 < t < 1.15))
    pchc = (XS + 74, YB - 66)
    if t < t_b - 0.45:
        przod, tyl = W.dosieg((pis[0] + 18, pis[1] - 8)), 14
    elif pcha:
        k = A.gladko(A.okno(t, t_b - 0.45, t_b - 0.12))
        przod, tyl = W.dosieg(W.mix((pis[0] + 18, pis[1] - 8), (min(pchc[0], X_AR + 88), pchc[1]), k)), W.dosieg(W.mix((X_AR + 40, YB - 20), (min(pchc[0] + 16, X_AR + 92), pchc[1] + 24), k), "tyl")
    else:
        przod, tyl = W.dosieg(A.tor(t, (t_b + 0.95, (X_AR - 84, YB - 60)), (t_b + 1.35, (X_AR - 40, YB - 6)), (T, (X_AR - 40, YB - 6)))), W.dosieg((X_AR + 44, YB - 8), "tyl")
    drg = (t > t_m + 0.05) * math.sin(t * 34)
    szk = K.lalka(st, t, "arakawa", "arakawa", X_AR - 12 * A.gladko(A.okno(t, t_b - 0.1, t_b + 0.7)) + 12 * A.gladko(A.okno(t, t_b + 1.0, t_b + 1.5)), h=326, flip=-1.0, wejscie=False, glebia=-0.02, lift=46 * A.gladko(A.okno(t, t_b - 0.05, t_b + 0.1)) * (1 - A.gladko(A.okno(t, t_b + 0.55, t_b + 0.8))), przod=przod, tyl=tyl, mina=[(0.0, "radosc"), (t_3 + 0.3, "neutral"), (t_m - 0.1, "radosc")], mrugaj=t < t_m,
                  kiwa=A.tor(t, (0, 14), (t_b - 0.4, 8), (t_b, -8), (t_b + 0.6, -8), (t_b + 1.0, -4), (t_3 - 0.1, 8), (t_3 + 0.4, 15), (t_m, -2), (T, 0)) + 0.8 * drg, lean=A.tor(t, (0, 5), (t_b - 0.1, -4), (t_b + 0.3, -5), (t_b + 0.75, 2), (t_b + 1.1, 0), (t_3 + 0.3, 5), (t_m, 0)))
    if t < t_b - 0.42 and szk:
        W.rzecz(st, t, "pióro", pioro(), pis[0] - 6, pis[1] + 6, 15, W.P_PRZOD + 0.009, anchor=(0.03, 0.6), rot=-38)
    if t > t_m - 0.1 and szk:  # brew: osobny pasek nad okiem, drga
        pt = szk.get("punkt_g") or szk["punkt"]
        bx, by = pt(172, 116)
        st.put(KL.spr("brew", W.arkusz(34, 10, [(KL.P([(1, 8), (12, 2), (33, 4), (32, 8), (12, 7)]), (52, 40, 34), dict(edge=0, cien=0.2))], 7727)), bx, by - 3 - 3.2 * drg, szk["p"] + 0.0032, w=19, anchor=(0.5, 0.5), rot=10 + 9 * drg, shadow=None)
        k = A.okno(t, t_m + 0.35, T)
        st.put(KL.spr("kropla potu", W.arkusz(16, 24, [(KL.M(KL.E(8, 16, 7, 7), KL.P([(8, 1), (13, 12), (3, 12)])), (150, 206, 236), dict(edge=1))], 7729)), *pt(126, 122 + 40 * k), szk["p"] + 0.0033, h=17, anchor=(0.5, 0.5), alpha=min(1.0, 8 * k), shadow=(1, 1, 2, 0.3))
    W.swiatlo(st, w, t, dim=1.0, extra=(1.02, 0.94, 1.08))


def s_d_moneta(st, w, t, T):
    """Z, najazd, Kioto 1981: lampiony i zieleń; Miyamoto szarpie drążkiem automatu stojącego tyłem do nas; na „losing player” blask na twarzy gaśnie,
    zaciska zęby; na „always reaches” sięga do kieszeni, wywraca ją: pusta; na „one more coin” Yokoi podsuwa mu dłoń pełną monet."""
    t_l, t_r, t_o = sl("d_moneta", "losing"), sl("d_moneta", "reaches"), sl("d_moneta", "more")
    A.kadr(st, t, T, "Z", na=A.tor(t, (0.0, (650, 410)), (t_l, (640, 414)), (t_r - 0.1, (640, 440)), (t_r + 0.4, (640, 464)), (t_o - 0.2, (690, 440)), (t_o + 0.25, (730, 442)), (T, (734, 438))), ruch_="stoi", seed=773, wejscie=(-40, 0, 0.6))
    W.zbliz(st, A.tor(t, (0.0, 0.80), (t_l - 0.1, 0.92), (t_l + 0.2, 1.08), (t_r, 1.0), (t_o - 0.2, 0.96), (t_o + 0.25, 1.12), (T, 1.20)))
    scena(st, w, t, war="kioto", lada=False)
    for i, x in enumerate((120, 1180)):
        W.deko(st, f"automat w rzędzie {i}", W.automat_tyl((4, 2)[i], folia=False), x, W.STOPY - 46, h=318, p=0.72 + 0.001 * i, anchor=(0.5, 1.0), napisy=False, tint=(0.72, 0.8, 0.7))
        blask(st, t + i, x + 30, 330, 0.719, w=320, kol=(1.0, 0.85, 0.5), k=0.5)
    zgas = A.okno(t, t_l - 0.02, t_l + 0.1)
    X_M, X_Y, X_A = 566, 800, 470
    szar = math.sin(t * 15) * (t < t_l)
    kies = A.gladko(A.okno(t, t_r - 0.42, t_r - 0.1))
    wyw = A.gladko(A.okno(t, t_r + 0.05, t_r + 0.3))
    cel_t = lambda s: W.mix(s["punkt"](96, 380), (s["punkt"](70, 418)[0] - 26 * wyw, s["punkt"](70, 418)[1] + 4), kies)  # noqa: E731
    mi = K.lalka(st, t, "miyamoto", "miyamoto", X_M + 3 * szar, h=322, flip=1.0, wejscie=False, glebia=-0.012,
                 przod=W.dosieg((X_M + 60 + 9 * szar, 512 + 5 * szar)) if t < t_o + 0.45 else A.tor(t, (t_o + 0.45, 50), (t_o + 0.8, 74)), tyl=W.dosieg(cel_t, "tyl") if kies > 0 else 60 + 6 * szar, lean=A.tor(t, (0, 7), (t_l, 8), (t_l + 0.15, -4), (t_r, -2), (t_o + 0.2, 2)) + 2 * szar,
                 mina=[(0.0, "radosc"), (0.9, "zlosc"), (1.6, "radosc"), (t_l, "zlosc"), (t_r + 0.15, "zdziwienie"), (t_o + 0.5, "radosc")], kiwa=A.tor(t, (0, 10), (t_l, 12), (t_l + 0.15, 0), (t_r - 0.2, 4), (t_r + 0.1, 16), (t_o - 0.05, 12), (t_o + 0.3, 6), (T, 4)))
    blask(st, t, X_M + 40, 400, W.P_LALKI - 0.004, w=430, kol=(0.6, 1.0, 0.8), k=1.15 * (1 - zgas))
    # automat między nim a nami: bok z drążkiem, tył z klapą
    W.deko(st, "automat Miyamoto", W.automat_tyl(1, folia=False), X_M + 94, W.STOPY + 30, h=236, p=W.P_PRZOD + 0.006, anchor=(0.5, 1.0), rot=0.9 * szar, napisy=False)
    if wyw > 0 and mi:  # wywrócona kieszeń: biała podszewka i jeden kłaczek
        kx, ky = mi["tyl"]["dlon"]
        W.rzecz(st, t, "podszewka kieszeni", W.arkusz(46, 60, [(KL.P([(8, 4), (38, 4), (44, 44), (24, 58), (3, 44)]), (250, 244, 230), dict(edge=2, shade=0.1))], 7731), kx + 14, ky + 4, 40 * wyw + 6, mi["p"] + 0.004, anchor=(0.5, 0.1), rot=24)
        q = t - t_r - 0.2
        if q > 0:
            st.put(KL.spr("obłoczek 1", W.obloczek(seed=52)), kx - 8 + 10 * math.sin(q * 5), ky + 40 + 90 * q, mi["p"] + 0.005, h=15, anchor=(0.5, 0.5), alpha=max(0.0, 1 - 0.7 * q), shadow=None)
    # Yokoi obok, głowa i bark w kadrze; dłoń z monetami
    pod = A.ruch(A.okno(t, t_o - 0.32, t_o + 0.08), 0.0, 0.06)
    cel_y = lambda s: W.mix(s["punkt"](190, 420), (X_Y - 86, 486), pod)  # noqa: E731
    yo = K.lalka(st, t, "yokoi", "yokoi_garnitur", X_Y, h=326, flip=-1.0, wejscie=False, glebia=0.004, przod=W.dosieg(cel_y), tyl=10, mina=[(0.0, "neutral"), (t_l + 0.4, "radosc")], kiwa=A.tor(t, (0, 6), (t_l, 4), (t_r, 10), (t_o + 0.2, 6)), lean=A.tor(t, (0, 0), (t_o - 0.3, 0), (t_o + 0.1, 7), (T, 5)))
    if pod > 0.35 and yo:
        hx, hy = yo["przod"]["dlon"]
        for i in range(9):
            st.put(KL.spr("moneta", moneta()), hx - 24 + 13 * (i % 5) + 6 * (i // 5), hy - 10 - 11 * (i // 5) - 4 * (i % 2), yo["p"] + 0.006 + 0.0002 * i, h=30, anchor=(0.5, 0.5), shadow=(1, 2, 3, 0.35), sy=0.8)
        st.put(W.J.glow(), hx, hy - 14, yo["p"] + 0.009, w=230, anchor=(0.5, 0.5), mode="add", alpha=0.5 * A.gladko(pod), shadow=None, tint=(1.0, 0.8, 0.36))
        W.SW.iskry(st, t, t_o + 0.08, hx, hy - 16, p=yo["p"] + 0.01, seed=17)
    W.zawieszka_czas(st, t, "KYOTO", 0.0, 1.9, x=850, y=190)
    W.swiatlo(st, w, t, dim=1.0 - 0.10 * zgas, extra=(1.02, 1.03, 0.92))
