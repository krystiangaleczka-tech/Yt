"""Miejsce: kręgielnia zamieniana w strzelnicę laserową, 1973 (PLAN_MIEJSC: strzelnica).

Znak rozpoznawczy: gliniane rzutki na nitkach. Paleta: czerń i laserowa czerwień, tor z jasnego drewna.
Ujęcia: dlug_laser (PO: kula, kręgle pod podłogą, rzutki, strzały światła), dlug_kredyt (PP: lada strzelnicy, kartki ORDER, stempel LOAN).
"""
import math

import wspolne as W
from wspolne import A, K, KL, P, sl

MIEJSCE = "strzelnica"
CZERN, CZERWIEN, TOR_KOL, GLINA = (44, 38, 52), (226, 44, 40), (214, 166, 104), (232, 122, 56)
Y_TOR = 648  # oś toru kuli
X_KR, P_TOR = 1010, 0.77
GWIAZDY = ((90, 120), (250, 60), (420, 150), (640, 70), (860, 130), (1040, 60), (1240, 140), (1420, 70), (1580, 150), (1700, 60), (1860, 130))


@KL.klocek
def sciana_hali(seed=7001):
    """Ściana hali (2000 × 700): czarne panele w pionie, papierowe gwiazdy z dawnej kręgielni, mosiężna listwa, pas wykładziny u dołu."""
    parts = [(KL.R(0, 0, 2000, 700), CZERN, dict(cien=0))]
    for i in range(16):
        parts.append((KL.R(6 + 125 * i, 0, 122 + 125 * i, 560), KL.sh(CZERN, 1.12 if i % 2 else 0.94), dict(edge=1, shade=0.12)))
    for i, (x, y) in enumerate(GWIAZDY):
        r = 20 + 9 * (i % 3)
        pts = [(x + (r if j % 2 == 0 else r * 0.42) * math.sin(j * math.pi / 5), y + 90 - (r if j % 2 == 0 else r * 0.42) * math.cos(j * math.pi / 5)) for j in range(10)]
        parts.append((KL.P(pts), KL.mix((214, 170, 96), CZERN, 0.35 + 0.1 * (i % 3)), dict(edge=1)))
    parts += [(KL.R(0, 296, 2000, 304), (96, 74, 62), dict(edge=1)), (KL.R(0, 560, 2000, 700), (66, 30, 44), dict(edge=2)), (KL.R(0, 556, 2000, 566), (150, 116, 78), dict(edge=1))]
    return KL.sklej(2000, 700, parts, seed)


@KL.klocek
def tor(seed=7003):
    """Tor w widoku z boku (1500 × 74): jasne deski z klinami, rynna, bok."""
    im = KL.sklej(1500, 74, [(KL.R(0, 0, 1500, 52), TOR_KOL, dict(edge=1, shade=0.05)), (KL.R(0, 48, 1500, 72), KL.sh(TOR_KOL, 0.55), dict(edge=2)), (KL.R(0, 0, 1500, 8), (60, 50, 54), dict(edge=1))], seed)

    def rys(d):
        for y in (18, 28, 38):
            d.line([(0, y), (1500, y)], fill=KL.sh(TOR_KOL, 0.78) + (150,), width=1)
        for i in range(5):
            x = 420 + 46 * i
            d.polygon([(x, 22 + 3 * abs(i - 2)), (x + 22, 28), (x, 34 - 3 * abs(i - 2))], fill=(150, 56, 40, 220))
    return KL.warstwa(im, rys)


@KL.klocek
def domek(przod=True, seed=7005):
    """Skrzynia na końcu toru, w której stoją kręgle (300 × 330): czarny daszek z czerwonym pasem, wnętrze ciemne; przod — sam daszek i słupki."""
    p = [] if przod else [(KL.R(10, 60, 290, 330), (24, 20, 30), dict(edge=0))]
    p += [(KL.R(0, 0, 300, 84), KL.sh(CZERN, 1.5), dict(edge=2, shade=0.1)), (KL.R(8, 56, 292, 72), CZERWIEN, dict(edge=1)), (KL.R(272, 80, 300, 330), KL.sh(CZERN, 1.3), dict(edge=2))]
    if przod:
        p = [*p, *[(KL.E(40 + 55 * i, 30, 9, 9), (255, 214, 120), dict(edge=1)) for i in range(5)]]
    return KL.sklej(300, 330, p, seed + przod)


@KL.klocek
def kregiel(seed=7007):
    return KL.sklej(44, 120, [(KL.M(KL.E(22, 82, 20, 30), KL.P([(4, 88), (40, 88), (32, 118), (12, 118)]), KL.P([(14, 24), (30, 24), (38, 66), (6, 66)]), KL.E(22, 18, 12, 16)), (250, 244, 230), dict(edge=2, shade=0.16)), (KL.R(12, 32, 32, 38), CZERWIEN, dict(cien=0)), (KL.R(11, 43, 33, 48), CZERWIEN, dict(cien=0))], seed)


@KL.klocek
def kula(seed=7009):
    im = KL.sklej(84, 84, [(KL.E(42, 42, 40, 40), (58, 74, 128), dict(edge=2, shade=0.25))], seed)

    def rys(d):
        for x, y in ((38, 20), (54, 24), (44, 36)):
            d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=(20, 20, 34, 255))
        d.arc([10, 10, 74, 74], 150, 230, fill=(150, 166, 214, 230), width=5)
    return KL.warstwa(im, rys)


@KL.klocek
def rzutka(seed=7011):
    """Gliniana rzutka widziana z przodu: pomarańczowy talerz z obręczami."""
    return KL.sklej(96, 96, [(KL.E(48, 48, 46, 46), GLINA, dict(edge=2, shade=0.2)), (KL.E(48, 48, 34, 34), KL.sh(GLINA, 1.22), dict(edge=1)), (KL.E(48, 48, 19, 19), (250, 226, 170), dict(edge=1)), (KL.E(48, 48, 8, 8), CZERWIEN, dict(edge=1))], seed)


@KL.klocek
def zwoj(seed=7013):
    """Zwój NEW PLAN, z boku rozwinięty na tyle, że widać napis (190 × 96)."""
    im = KL.sklej(190, 96, [(KL.R(14, 8, 172, 88), (236, 238, 230), dict(edge=1, kind="gladki")), (KL.R(0, 2, 22, 94), (214, 222, 226), dict(edge=2, shade=0.2)), (KL.R(166, 2, 190, 94), (214, 222, 226), dict(edge=2, shade=0.2))], seed)

    def rys(d):
        KL.napis(d, (94, 34), "NEW PLAN", 27, (44, 74, 132), waga=900)
        for y in (58, 70):
            d.line([(32, y), (156, y)], fill=(90, 120, 170, 190), width=3)
    return KL.warstwa(im, rys)


@KL.klocek
def strzelba(seed=7015):
    """Strzelba na światło (260 × 84): drewniana kolba, czarna lufa, czerwona lampka na końcu, bez napisów."""
    return KL.sklej(260, 84, [(KL.P([(0, 30), (70, 22), (112, 26), (112, 48), (70, 46), (10, 74)]), (150, 92, 54), dict(edge=2, shade=0.15)), (KL.R(100, 22, 236, 38), (48, 46, 56), dict(edge=2)), (KL.R(108, 38, 176, 50), (120, 76, 48), dict(edge=1)), (KL.P([(92, 46), (108, 46), (100, 70), (86, 70)]), (110, 68, 44), dict(edge=1)), (KL.R(140, 12, 176, 22), (70, 70, 80), dict(edge=1)), (KL.E(244, 30, 12, 12), CZERWIEN, dict(edge=1))], seed)


@KL.klocek
def zamowienie(tekst="ORDER", kolor=(44, 92, 128), seed=7017):
    """Kartka z jednym słowem (150 × 100): ORDER albo LOAN."""
    im = KL.sklej(150, 100, [(KL.R(2, 2, 148, 98), (250, 244, 228), dict(edge=1, kind="gladki"))], seed)

    def rys(d):
        KL.napis(d, (75, 34), tekst, 36 if len(tekst) < 6 else 32, kolor, waga=900)
        for y in (62, 74, 86):
            d.line([(18, y), (130 - (y % 7) * 6, y)], fill=(120, 116, 110, 150), width=3)
    return KL.warstwa(im, rys)


@KL.klocek
def szyld_lady(seed=7019):
    """Podświetlany szyld nad ladą (420 × 84): LASER RANGE w żarówkach."""
    im = KL.sklej(420, 84, [(KL.R(0, 0, 420, 84), (96, 24, 34), dict(edge=2)), (KL.R(12, 12, 408, 72), (30, 24, 34), dict(edge=1)), *[(KL.E(20 + 27.1 * i, y, 5, 5), (255, 220, 130), dict(cien=0)) for i in range(15) for y in (6, 78)]], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (210, 43), "LASER RANGE", 46, (255, 96, 80), waga=900))


def scena(st, w, t, lada=False, neon=1.0):
    W.sciana(st, sciana_hali(), x0=-360, y0=-80)
    W.podloga(st, KL.podloga(2400, 170, "wykladzina", (92, 40, 54), (118, 52, 62), seed=7021))
    puls = neon * (0.8 + 0.2 * math.sin(t * 7) * math.sin(t * 3.1))
    for x in (120, 640, 1160):
        st.put(W.J.glow(), x, 222, W.P_SC + 0.003, w=900, anchor=(0.5, 0.5), mode="add", alpha=0.20 * puls, shadow=None, tint=(1.0, 0.24, 0.2), sy=0.5)
    W.rampa(st)


def rzutki(st, t, t0, lista, p=0.74, bez=()):
    """Rzutki na nitkach: opuszczają się z sufitu od t0, każda z własnym opóźnieniem, potem kołyszą się i obracają."""
    for i, (x, y, h) in enumerate(lista):
        if i in bez:
            continue
        k = A.ruch(A.okno(t, t0 + 0.09 * i, t0 + 0.42 + 0.09 * i), 0.0, 0.14)
        if k <= 0.0:
            continue
        yy = -170 + (y + 170) * k + 3 * math.sin(t * 2 + i)
        xx = x + 7 * math.sin(t * 1.7 + i * 1.4)
        st.line([(x, -160), (xx, yy - h / 2)], p - 0.001, width=1.6, color=(190, 180, 170), alpha=0.8)
        st.put(KL.spr("rzutka", rzutka()), xx, yy, p + 0.0002 * i, h=h, anchor=(0.5, 0.5), sx=0.62 + 0.38 * abs(math.cos(t * 1.3 + i)), rot=6 * math.sin(t + i), shadow=(3, 5, 6, 0.4))


def strzal(st, t, t0, a, b, p, dl=0.14):
    """Jeden strzał światła: błysk u wylotu lufy, krótka czerwona kreska leci z a do b, w celu rozbłysk. Nie zostaje linia przez kadr
    (stała wiązka wyglądała jak przewód na ścianie)."""
    q = (t - t0) / dl
    if -0.2 < q < 0.6:
        st.put(W.J.glow(), a[0], a[1], p + 0.001, w=150, anchor=(0.5, 0.5), mode="add", alpha=0.9 * (1 - abs(q - 0.2) / 0.4), shadow=None, tint=(1.0, 0.3, 0.24))
    if 0 <= q <= 1.25:
        g, o = W.mix(a, b, min(1.0, q)), W.mix(a, b, max(0.0, min(1.0, q) - 0.34 * (1.25 - q)))
        for wd, k, c in ((24, 0.28, (255, 40, 40)), (11, 0.8, (255, 70, 60)), (4.2, 1.0, (255, 224, 212))):
            st.line([o, g], p, width=wd, color=c, alpha=k)
    z = (t - t0 - dl) / 0.26
    if 0 <= z < 1:
        st.put(W.J.glow(), b[0], b[1], p + 0.001, w=120 + 190 * z, anchor=(0.5, 0.5), mode="add", alpha=1.0 * (1 - z), shadow=None, tint=(1.0, 0.44, 0.3))
        for i in range(8):
            an = math.tau * i / 8 + 0.2
            st.line([(b[0] + (16 + 46 * z) * math.cos(an), b[1] + (16 + 46 * z) * math.sin(an)), (b[0] + (34 + 62 * z) * math.cos(an), b[1] + (34 + 62 * z) * math.sin(an))], p + 0.0012, width=4, color=(255, 214, 150), alpha=1 - z)


def konfetti(st, t, t0, x, y, p, n=26, seed=7031, kol=(GLINA, (250, 226, 170), CZERWIEN, (255, 180, 90))):
    """Rzutka pęka: papierowe skorupki lecą łukami na boki i opadają."""
    dt = t - t0
    if not 0 <= dt < 1.8:
        return
    r = W.SW._rnd
    for i in range(n):
        a = math.tau * r(seed + i)
        v = 130 + 330 * r(seed * 3 + i)
        xx, yy = x + math.cos(a) * v * dt * (1 - 0.2 * dt), y + math.sin(a) * v * dt * 0.8 + 330 * dt * dt
        kk = kol[i % len(kol)]
        st.put(KL.spr(f"skorupka {i % 4} {kk}", W.arkusz(26, 20, [(KL.P([(1, 6), (15, 1), (25, 12), (9, 19)]), kk, dict(edge=1))], 7033 + i % 4)), xx, yy, p + 0.0001 * i, h=17 + 9 * r(i), anchor=(0.5, 0.5), rot=360 * dt * (r(i * 5) - 0.5) * 3, sx=math.cos(dt * 9 + i), alpha=min(1.0, 3 * (1.8 - dt)), shadow=(1, 3, 3, 0.3))


def s_dlug_laser(st, w, t, T):
    """PO, najazd, zawieszka 1973: kula toczy się z lewej po torze, Yamauchi stoi z boku ze zwojem NEW PLAN; na „bowling alleys” kręgle zjeżdżają
    pod podłogę, zanim kula dojedzie; na „laser” z sufitu opuszczają się rzutki; na „ranges” dwie strzelby
    na światło wysuwają się od dołu i strzelają: krótkie czerwone kreski trafiają w rzutki, trzy pękają jedna po drugiej."""
    t_b, t_l, t_r = sl("dlug_laser", "bowling"), sl("dlug_laser", "laser"), sl("dlug_laser", "ranges")
    A.kadr(st, t, T, "PO", na=A.tor(t, (0.0, (560, 420)), (t_b, (700, 430)), (t_l, (680, 396)), (T, (660, 384))), ruch_="stoi", seed=701, wejscie=(-70, 0, 0.8), wstrzas=[(t_r + 0.08, 5)])
    W.zbliz(st, A.tor(t, (0.0, 1.16), (t_b, 1.12), (t_l, 1.02), (T, 1.09)))
    scena(st, w, t)
    st.put(KL.spr("tor", tor(), rim=1), 380, Y_TOR - 26, P_TOR - 0.02, w=1500, anchor=(0.5, 0.0), shadow=(3, 5, 8, 0.4))
    # domek z kręglami; kręgle zjeżdżają w szczelinę, zasłania je tor (jest bliżej)
    st.put(KL.spr("domek tył", domek(False)), X_KR + 34, Y_TOR - 6, P_TOR - 0.045, h=330, anchor=(0.5, 1.0), shadow=(4, 5, 9, 0.4))
    for i, (dx, dy) in enumerate(((-60, -8), (-22, -12), (16, -12), (54, -12), (-40, -2), (0, -4), (38, -4), (-18, 2), (20, 2), (0, 8))):
        zj = A.gladko(A.okno(t, t_b - 0.05 + 0.03 * (i % 4), t_b + 0.32 + 0.03 * (i % 4)))
        if zj < 1:
            st.put(KL.spr("kręgiel", kregiel()), X_KR + dx, Y_TOR - 14 + dy + 150 * zj, P_TOR - 0.04 + 0.0004 * i, h=112, anchor=(0.5, 1.0), rot=0.8 * math.sin(t * 9 + i) * (t > t_b - 0.5), shadow=(2, 3, 4, 0.35))
    st.put(KL.spr("domek przód", domek(True)), X_KR + 34, Y_TOR - 6, P_TOR - 0.015, h=330, anchor=(0.5, 1.0), shadow=(4, 5, 9, 0.4))
    # kula: równy bieg, dojeżdża po zniknięciu kręgli i wpada w pusty ciemny domek
    xk = A.tor(t, (-0.4, -240), (t_b + 0.65, X_KR - 20)) if t < t_b + 0.65 else X_KR - 20 + 300 * (t - t_b - 0.65)
    if xk < X_KR + 130:
        W.rzecz(st, t, "kula", kula(), xk, Y_TOR - 44, 78, P_TOR - 0.017 if xk > X_KR - 90 else P_TOR + 0.004, anchor=(0.5, 0.5), rot=(xk * 360 / (math.pi * 78)) % 360)
    # Yamauchi z boku, za torem nie: przed torem po lewej, zwój w obu dłoniach
    X_YA = 372
    chw = lambda dx, dy: (lambda s: (s["punkt"](150, 330)[0] + dx, s["punkt"](150, 330)[1] + dy))  # noqa: E731
    szk = K.lalka(st, t, "yamauchi", "yamauchi", X_YA, h=322, flip=1.0, wejscie=False, przod=W.dosieg(chw(66, 0)), tyl=W.dosieg(chw(-40, 4), "tyl"), mina=[(0.0, "zlosc"), (t_l, "neutral"), (t_r + 0.15, "radosc")],
                  kiwa=A.tor(t, (0, -4), (t_b, 6), (t_b + 0.5, 2), (t_l, -4), (t_l + 0.3, -14), (T, -12)), lean=A.tor(t, (0, 0), (t_b - 0.1, 4), (t_l, -2), (t_r + 0.1, -5), (T, -2)))
    if szk:
        cx, cy = szk["punkt"](150, 330)
        W.rzecz(st, t, "zwój NEW PLAN", zwoj(), cx + 12, cy + 2, 84, szk["p"] + 0.004, anchor=(0.5, 0.5), rot=A.tor(t, (0, -3), (t_l, 2), (T, -2)))
        K.uk(st, t).napis("zwój NEW PLAN", (0.12, 0.14, 0.88, 0.56), "NEW PLAN", oprocz=("yamauchi",))
    # rzutki i strzały: dwie strzelby na światło wysuwają się od dołu, każda celuje w swoją rzutkę; trafiona rzutka pęka
    LISTA = ((560, 250, 92), (770, 176, 88), (930, 268, 96), (1120, 150, 80), (240, 170, 80), (60, 236, 84), (1260, 250, 88))
    STRZ = ((t_r + 0.0, 0, 0), (t_r + 0.28, 1, 1), (t_r + 0.56, 1, 3))  # chwila, strzelba, rzutka
    LUFY = ((610, 640), (880, 636))
    rzutki(st, t, t_l - 0.1, LISTA, bez=tuple(n for t0, _, n in STRZ if t >= t0 + 0.14))
    for i, (gx, gy) in enumerate(LUFY):
        wj = A.gladko(A.okno(t, t_r - 0.62 + 0.1 * i, t_r - 0.24 + 0.1 * i))
        if wj <= 0.01:
            continue
        moje = [(t0, LISTA[n][:2]) for t0, s_, n in STRZ if s_ == i]
        kat = lambda c, gx=gx, gy=gy: math.degrees(math.atan2(c[1] - gy - 60, c[0] - gx))  # noqa: E731
        k_ = kat(moje[0][1])
        for (ta, _), (tb, cb) in zip(moje, moje[1:]):
            k_ += (kat(cb) - k_) * A.gladko(A.okno(t, ta + 0.2, tb - 0.06))
        od = sum(A.puls(t, t0, 0.03, 0.02, 0.16) for t0, _ in moje)
        ra = math.radians(k_)
        px, py = gx - 12 * od * math.cos(ra), gy + 60 + 170 * (1 - wj) - 12 * od * math.sin(ra)
        lustro = abs(k_) > 90  # celuje w lewo: strzelba odbita, żeby kolba była u dołu
        W.rzecz(st, t, f"strzelba {i}", strzelba(), px, py, 84, 0.845 + 0.001 * i, anchor=(0.36, 0.4), rot=k_ + (180 if lustro else 0), sx=-1.0 if lustro else 1.0)
        for t0, c in moje:
            kc = math.radians(kat(c))
            strzal(st, t, t0, (gx + 160 * math.cos(kc), gy + 60 + 160 * math.sin(kc)), c, 0.80)
    for t0, _, n in STRZ:
        konfetti(st, t, t0 + 0.14, LISTA[n][0], LISTA[n][1], 0.765, seed=7031 + 40 * n)
    W.zawieszka_czas(st, t, "1973", 0.12, T - 0.5, x=1010, y=96)
    W.swiatlo(st, w, t, dim=A.tor(t, (0, 1.0), (t_l, 1.0), (t_l + 0.4, 0.90)), extra=(1.06, 0.95, 0.97))


@KL.klocek
def _lada(seed=7041):
    """Lada (900 × 210): czarny front z czerwonymi strzałami, drewniany blat."""
    return KL.sklej(900, 210, [(KL.R(14, 26, 886, 210), (58, 48, 66), dict(edge=2, shade=0.1)), (KL.R(0, 0, 900, 30), (176, 122, 74), dict(edge=2)), *[(KL.P([(60 + 210 * i, 84), (150 + 210 * i, 84), (150 + 210 * i, 60), (200 + 210 * i, 100), (150 + 210 * i, 140), (150 + 210 * i, 116), (60 + 210 * i, 116)]), CZERWIEN, dict(edge=1)) for i in range(4)]], seed)


def lada_strzelnicy():
    return _lada(), {"blat": (0.0, 12.0, 900.0)}


def s_dlug_kredyt(st, w, t, T):
    """PP, panorama w prawo, ta sama hala: Yokoi podaje przez ladę świetlną strzelbę gościowi w garniturze; na „orders” z góry sypią się kartki
    ORDER; na „borrowed” kasjer za ladą stempluje LOAN; na „keep up” LOAN, LOAN, LOAN, aż stempel dymi."""
    t_o, t_b, t_k = sl("dlug_kredyt", "orders"), sl("dlug_kredyt", "borrowed"), sl("dlug_kredyt", "keep")
    A.kadr(st, t, T, "PP", na=A.tor(t, (0.0, (430, 452)), (t_o + 0.6, (500, 446)), (t_b - 0.3, (640, 450)), (t_b + 0.35, (846, 468)), (T, (862, 474))), ruch_="stoi", seed=702, wejscie=(-60, 14, 0.7))
    W.zbliz(st, A.tor(t, (0.0, 1.16), (t_o + 0.4, 1.08), (t_b, 1.12), (t_k, 1.42), (T, 1.56)))
    scena(st, w, t, neon=0.8)
    W.deko(st, "szyld LASER RANGE", szyld_lady(), 330, 74, w=420, p=W.P_DEKO + 0.004, napisy=t < t_o + 0.5)
    rzutki(st, t, -3.0, ((90, 246, 70), (640, 190, 76), (820, 130, 66), (1010, 214, 80), (1180, 120, 70)), p=W.P_SC + 0.03)
    X_L, H_L, YB = 690, 186, 708 - 186 + 12
    W.mebel(st, t, "lada", "lada_strzelnicy", lada_strzelnicy(), X_L, H_L)
    u = K.uk(st, t)
    # Yokoi za ladą podaje strzelbę, gość stoi przed ladą z lewej i bierze
    X_YO, X_G, X_KA = 560, 236, 930
    pod = A.tor(t, (0.0, 0.0), (0.55, 1.0))
    prz = 0.72  # gość przejął
    CH = (X_YO - 84 - 60 * A.gladko(pod), 514 - 10 * math.sin(math.pi * A.okno(t, 0, 0.55)))
    yo = K.lalka(st, t, "yokoi", "yokoi_garnitur", X_YO, h=312, flip=-1.0, wejscie=False, glebia=-0.03, przod=W.dosieg((CH[0] + 60, CH[1] + 4)) if t < prz else W.dosieg(A.tor(t, (prz, (CH[0] + 60, CH[1] + 4)), (prz + 0.3, (X_YO - 40, 560)), (t_o, (X_YO - 40, 560)), (t_o + 0.35, (X_YO - 60, 402)), (T, (X_YO - 60, 408)))),
                 tyl=A.tor(t, (0, 10), (t_o, 12), (t_o + 0.4, 120), (T, 126)), mina=[(0.0, "radosc"), (t_o + 0.35, "zdziwienie")], lean=A.tor(t, (0, 0), (0.5, 3), (1.0, 0), (t_o + 0.3, -4)), kiwa=A.tor(t, (0, 4), (t_o, 0), (t_o + 0.25, -14), (T, -8)))
    cel_g = A.tor(t, (0.0, (X_G + 70, 520)), (0.5, (CH[0] - 34, CH[1] + 10)), (prz, (CH[0] - 34, CH[1] + 10)), (prz + 0.35, (X_G + 80, 476)), (T, (X_G + 80, 474)))
    go = K.lalka(st, t, "gosc", "gosc", X_G, h=316, flip=1.0, wejscie=False, przod=W.dosieg(cel_g), tyl=A.tor(t, (0, 12), (prz, 12), (prz + 0.3, 40)), mina=[(0.0, "neutral"), (prz, "radosc"), (t_o + 0.4, "zdziwienie")], lean=A.tor(t, (0, 2), (0.5, 7), (1.1, -3)), kiwa=A.tor(t, (0, 0), (t_o + 0.2, 0), (t_o + 0.5, -10)))
    if t < prz:
        W.rzecz(st, t, "strzelba na światło", strzelba(), CH[0], CH[1] - 2, 62, W.P_LALKI + 0.022, anchor=(0.5, 0.42), rot=-4 * pod, sx=1.0)
    else:
        gx, gy = go["przod"]["dlon"]
        W.rzecz(st, t, "strzelba na światło", strzelba(), gx, gy, 62, W.P_LALKI + 0.022, anchor=(0.42, 0.6), rot=A.tor(t, (prz, -4), (prz + 0.35, -22), (T, -20)))
        if t < t_o + 0.6:
            strzal(st, t, prz + 0.42, (gx + 116, gy - 54), (640, 190), 0.80)
    # kartki ORDER sypią się z góry
    r = W.SW._rnd
    for i in range(34):
        t0 = t_o - 0.15 + 0.075 * i
        dt = t - t0
        x = 180 + 900 * r(7100 + i)
        if dt < 0 or (X_KA - 270 < x < X_KA + 90 and t0 > t_o + 0.6):  # nad kasjerem przestaje padać, zanim zacznie stemplować
            continue
        kon = (YB - 4 - 5 * (i % 4)) if (i % 3 and 280 < x < 1080) else 672 - 6 * (i % 5)
        y = -120 + 520 * dt
        lezy = y >= kon
        y = min(y, kon)
        if lezy and i % 3 and 280 < x < 1080 and X_KA - 270 < x < X_KA + 80:
            continue  # przy kasjerze blat zajmują pożyczki
        st.put(KL.spr("zamówienie ORDER", zamowienie()), x + (0 if lezy else 26 * math.sin(dt * 5 + i)), y, (W.P_PRZOD + 0.003 if kon < 600 else W.P_PRZOD + 0.006) + 0.0002 * i, w=92, anchor=(0.5, 0.5), rot=(24 * (r(i) - 0.5) if lezy else 40 * math.sin(dt * 4 + i)), sy=0.34 if lezy and kon < 600 else (0.5 if lezy else 1.0), shadow=(2, 3, 4, 0.35))
    # kasjer: najpierw wydaje bilety, potem stempluje pożyczki
    ud = [t_b + 0.02, t_k + 0.02, t_k + 0.27, t_k + 0.52] + [t_k + 0.77 + 0.24 * j for j in range(3)]
    f = max((max(0.0, 1 - abs(t - x) / 0.12) for x in ud), default=0.0)
    PAP = (X_KA - 78, YB - 2)
    sx, sy = PAP[0], PAP[1] - 50 + 44 * A.gladko(f)
    if t < t_b - 0.35:
        sy = PAP[1] - 46 + 4 * math.sin(t * 5)
    ka = K.lalka(st, t, "kasjer", "kasjer", X_KA, h=308, flip=-1.0, wejscie=False, glebia=-0.03, przod=W.dosieg((sx + 4, sy - 34)), tyl=W.dosieg((X_KA + 26, YB - 2), "tyl"), mina=[(0.0, "neutral"), (t_b - 0.1, "zdziwienie"), (t_k, "zlosc")], lean=3 * A.gladko(f), kiwa=A.tor(t, (0, 4), (t_o + 0.3, -10), (t_b - 0.4, 4), (T, 5)) + 2 * f)
    n_l = sum(1 for x in ud if t >= x)
    for i in range(n_l + 1):
        W.rzecz(st, t, f"pożyczka {i}", zamowienie("LOAN" if i < n_l else "", (190, 44, 38)), PAP[0] - ((142 + 10 * i) * A.gladko((t - ud[i] - 0.05) / 0.14) if i < n_l else 0), PAP[1] - 2 - (3 * i + 9) * (i < n_l), 88, W.P_PRZOD + 0.004 + 0.0003 * i, anchor=(0.5, 0.5), rot=(-1) ** i * 4 * (i < n_l), sy=0.8)
    if ka:
        hx, hy = ka["przod"]["dlon"]
        W.rzecz(st, t, "stempel LOAN", W.stempel(kolor=(60, 60, 70)), hx - 2, hy + 34, 66, W.P_PRZOD + 0.0085, anchor=(0.5, 1.0))
        if t > t_k + 0.3:
            W.para(st, t, hx - 2, hy + 18, W.P_PRZOD + 0.009, n=7, wys=170, szer=20, okres=1.3, h=30, alpha=0.75 * A.okno(t, t_k + 0.3, t_k + 0.7), seed=7, tint=(0.62, 0.6, 0.64))
    if n_l:
        u.napis(f"pożyczka {n_l - 1}", (0.12, 0.12, 0.88, 0.54), "LOAN", oprocz=("kasjer", "stempel LOAN", f"pożyczka {n_l}"))
    W.swiatlo(st, w, t, dim=1.0, extra=(1.06, 0.96, 0.96))
