"""Jeden stolik przy drzwiach: szary ranek, stożek światła inspektora, szatnia, świeca i wizytówka, której nie da się złapać.

Stałe: drzwi z parasolem stojącym w oponie. Zmienia się światło i to, kto siedzi (albo właśnie zniknął).
"""
import math

import rzeczy as RZ
import wspolne as W
from sala import kinkiet, stolik
from wspolne import A, K, KL, U, sl


@KL.klocek
def parasol(kolor=(150, 62, 56), seed=1701):
    """Złożony parasol tarasowy na kiju (stoi w oponie)."""
    w, h = 80, 330
    return KL.sklej(w, h, [(KL.R(w / 2 - 5, 10, w / 2 + 5, h), (150, 116, 80), dict(edge=1)), (KL.P([(w / 2, 8), (w / 2 + 22, 190), (w / 2 + 12, 206), (w / 2, 196), (w / 2 - 12, 206), (w / 2 - 22, 190)]), kolor, dict(edge=2, shade=0.14)),
                           (KL.P([(w / 2, 8), (w / 2 + 8, 200), (w / 2 - 8, 200)]), (240, 228, 204), dict(edge=1, cien=0.2)), (KL.R(w / 2 - 20, 128, w / 2 + 20, 136), KL.sh(kolor, 0.7), dict(edge=1))], seed)


def przy_drzwiach(st, t, x, kolor=(150, 62, 56), y=None):
    """Parasol w oponie przy drzwiach."""
    y = W.STOPY - 12 if y is None else y
    W.rz(st, t, "parasol", parasol(kolor), x, y - 22, h=300, p=W.P_LALKI - 0.010, rot=1.2 * math.sin(t * 0.9), rodzaj="dekoracja")
    W.rz(st, t, "opona pod parasolem", RZ.opona_lezy(200, 80), x, y, w=150, p=W.P_LALKI - 0.008)


def tlo(st, t, sciana, wzor_kol, drew, podl, drzwi_x=300, seed=1703, wzor="pasy", kink=0.0, drzwi_kol=None):
    dr = (drzwi_x - 90, 176, drzwi_x + 90, 604)
    W.wnetrze(st, sciana, wzor=wzor, wzor_kolor=wzor_kol, gzyms=(-6, drew), boaz=(452, KL.sh(drew, 0.9), "plyciny"), cokol=(570, KL.sh(drew, 0.6)), drzwi_=[dr], opaska=KL.sh(drew, 1.1), podl=("deski", podl), seed=seed)
    W.drzwi(st, dr, KL.drzwi(180, 428, drzwi_kol or KL.sh(drew, 1.05), "szyba", seed=seed + 1), KL.widok(260, 480, "ulica", "noc" if kink else "szary", seed=seed + 2), 0.0)
    for x in (520, 1010):
        W.deko(st, f"kinkiet {x}", kinkiet(), x, 210, h=80, napisy=False)
        if kink:
            W.poswiata(st, x, 226, 240, W.P_DEKO + 0.01, 0.3 * kink, (1.0, 0.82, 0.5))


def serweta(st, t, x, y, w, p, rot=0.0):
    W.rz(st, t, "serweta", _serweta(), x, y, w=w, p=p, anchor=(0.5, 0.1), rot=rot, z=0.4)


@KL.klocek
def _serweta(seed=1707):
    return KL.sklej(110, 80, [(KL.P([(6, 6), (104, 6), (78, 44), (55, 76), (32, 44)]), (250, 246, 236), dict(edge=2, kind="gladki")), (KL.P([(38, 2), (72, 2), (62, 16), (48, 16)]), (236, 228, 212), dict(edge=1))], seed)


@KL.klocek
def scierka(seed=1709):
    return KL.sklej(80, 74, [(KL.P([(8, 6), (70, 4), (76, 40), (60, 70), (40, 58), (22, 70), (4, 44)]), (222, 214, 196), dict(edge=2)), (KL.P([(10, 22), (74, 20), (75, 28), (8, 30)]), (170, 84, 70), dict(cien=0.1))], seed)


def s_f_jak(st, w, t, T):
    tb, tp, tc = sl("f_jak", "booklet"), sl("f_jak", "power"), sl("f_jak", "chef")
    A.kadr(st, t, T, "PB", na=(620, 456), do=(672, 456), ruch_="panorama", seed=18, wejscie=(-70, 0, 1.0))
    tlo(st, t, (173, 168, 157), (162, 156, 146), (107, 79, 69), (140, 116, 96), drzwi_x=296)
    przy_drzwiach(st, t, 424, y=W.STOPY - 22)
    # stoliki w głębi z krzesłami do góry nogami
    for i, (x, dx) in enumerate(((560, 0), (1010, 10), (1180, -8))):
        img = KL.krzeslo(240, (112, 80, 60), "drewno", seed=1711 + i)
        W.rz(st, t, f"krzesło na stoliku {i}", img, x + dx, 426, h=190, p=W.P.wzgorza - 0.004, anchor=(0.5, 0.5), rot=180 + 1.5 * (i - 1), rodzaj="dekoracja")
        stolik(st, t, 20 + i, x, 630, 170, 110, W.P.wzgorza, obrus=(214, 206, 192), swieca=None)
    # książeczka siedzi przy stoliku pod serwetą
    sx = 760
    W.rz(st, t, "krzesło książeczki", KL.krzeslo(300, (122, 86, 62), "drewno", seed=1715), sx + 22, W.STOPY, h=250, p=W.P_LALKI - 0.006)
    kart = A.okno(t, tc - 0.05, tc + 0.35)
    kp = W.ksiazka_postac(st, t, "książeczka", sx + 18, 640, 190, gr=9, flip=-1, lean=1.5 * math.sin(t * 2.2) - 3 * A.puls(t, tp + 0.1, 0.1, 0.2, 0.3), rece=(30, 26), nogi=False, p=W.P_LALKI - 0.002, mina=0.0, patrzy=-0.6)
    a = kp["punkt"](62, 84)
    serweta(st, t, a[0], a[1], 104, W.P_LALKI - 0.0016, rot=1.5 * math.sin(t * 2.2))
    if 0 < kart < 1:  # przewraca kartkę
        g = kp["punkt"](112, 10)
        W.rz(st, t, "kartka", RZ.kartka(90, 150, pasy=7), g[0] - 4, g[1] + 6, h=150, p=W.P_LALKI - 0.0012, anchor=(1.0, 0.0), sx=max(0.04, abs(math.cos(math.pi * kart))) * (1 if kart > 0.5 else -1), rot=-4, z=0.5)
    top = stolik(st, t, 0, 748, 708, 236, 150, W.P_PRZOD, obrus=(236, 230, 216), swieca=None)
    # Bras niesie talerz, stawia, mnie ścierkę, podskakuje
    ch = A.chod(t, (-0.7, 352), (tp - 0.35, 566), (T, 570))
    cel = (668, top + 2)
    kt = A.gladko(A.okno(t, tp - 0.45, tp - 0.02))
    skok = A.puls(t, tc + 0.08, 0.07, 0.04, 0.22)
    if t < tp:
        przod = lambda s: (s["bark_przod"][0] + 78 + (cel[0] - 8 - s["bark_przod"][0] - 78) * kt, s["bark_przod"][1] + 22 + 3 * math.sin(t * 8) + (cel[1] - 14 - s["bark_przod"][1] - 22) * kt)  # noqa: E731
    else:
        kw = A.gladko(A.okno(t, tp + 0.05, tp + 0.4))
        przod = lambda s: (cel[0] - 8 + (s["bark_przod"][0] + 34 + 6 * math.sin(t * 15) - cel[0] + 8) * kw, cel[1] - 14 + (s["bark_przod"][1] + 66 - 5 * math.sin(t * 15) - cel[1] + 14) * kw)  # noqa: E731
    tyl = (lambda s: (s["bark_tyl"][0] + 62 - 6 * math.sin(t * 15), s["bark_tyl"][1] + 68 + 5 * math.sin(t * 15))) if t > tp + 0.25 else 12
    szk = K.lalka(st, t, "Bras", "bras", ch["x"], h=336, hop=ch["hop"], lean=ch["lean"] + 3 * kt * (t < tp + 0.2), lift=26 * skok, przod=przod, tyl=tyl, kiwa=6 * A.okno(t, tb, tb + 0.4) * (t < tp), mina=[(0.0, "neutral"), (tb + 0.5, "zdziwienie"), (tp + 0.2, "neutral"), (tc + 0.05, "strach")])
    if t < tp:
        hx, hy = szk["przod"]["dlon"]
        W.rz(st, t, "talerz", RZ.talerz(200, "ryba"), hx + 6, hy - 6, w=106, p=W.P_PRZOD + 0.004, anchor=(0.5, 0.86), rot=2 * math.sin(t * 7) * (1 - kt), z=0.2)
    else:
        W.rz(st, t, "talerz", RZ.talerz(200, "ryba"), cel[0], cel[1] + 6 - 10 * skok, w=106, p=W.P_PRZOD + 0.004, anchor=(0.5, 0.86), z=0.2)
        if t > tp + 0.3:
            a, b = szk["przod"]["dlon"], szk["tyl"]["dlon"]
            W.rz(st, t, "ścierka", scierka(), (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 4, w=64 + 6 * math.sin(t * 15), p=W.P_LALKI + 0.004, anchor=(0.5, 0.2), rot=16 * math.sin(t * 15), z=0.3)
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.02, extra=(1.0, 1.0, 0.99))


@KL.klocek
def kotara(kolor=(110, 38, 50), seed=1721):
    w, h = 220, 470
    im = KL.sklej(w, h, [(KL.P([(0, 0), (w, 0), (w - 6, h - 6), (w * 0.8, h), (w * 0.6, h - 8), (w * 0.4, h), (w * 0.2, h - 8), (4, h)]), kolor, dict(edge=2, shade=0.1))], seed)
    return KL.warstwa(im, lambda d: [d.line([(w * k, 6), (w * k + 4 * math.sin(k * 20), h - 12)], fill=KL.sh(kolor, 0.62) + (190,), width=6) for k in (0.14, 0.3, 0.46, 0.62, 0.78, 0.9)])


def s_list_wizyty(st, w, t, T):
    tb, ty, tw = sl("list_wizyty", "Bras"), sl("list_wizyty", "year"), sl("list_wizyty", "when")
    A.kadr(st, t, T, "PS", na=(640, 420), ruch_="dojazd", seed=26, wejscie=(-60, 0, 1.0))
    swieci = 1.0 if (t < ty or t >= tw) else 0.0
    if ty <= t < ty + 0.12:
        swieci = 0.5
    tlo(st, t, (40, 30, 34), (34, 26, 30), (60, 38, 34), (62, 44, 38), drzwi_x=250, seed=1731, kink=0.0)
    przy_drzwiach(st, t, 400, y=W.STOPY - 16)
    # kotara do kuchni, zza niej zagląda Bras
    kz = A.gladko(A.okno(t, tb - 0.35, tb + 0.1))
    xk = 1040
    W.poswiata(st, xk + 20, 440, 360, W.P_SC + 0.02, 0.2, (1.0, 0.7, 0.4))
    szk = K.lalka(st, t, "Bras", "bras", xk + 40 - 74 * kz, h=336, flip=-1, rzad="przy_scianie", glebia=0.0, przod=(lambda s: (s["bark_przod"][0] - 40, s["bark_przod"][1] + 34)) if kz > 0.5 else 10, lean=-6 * kz, mina=[(0.0, "strach"), (tw + 0.2, "zdziwienie")], kiwa=4 * math.sin(t * 1.6))
    W.rz(st, t, "kotara", kotara(), xk + 92 + 6 * math.sin(t * 1.3), 150, h=470, p=K.RZEDY["przy_scianie"] + 0.004, anchor=(0.5, 0.0), rot=1.5 * kz, rodzaj="dekoracja")
    # gość w kapeluszu kroi mięso
    gx = 660
    pusto = t >= ty + 0.1
    buj = 9 * math.sin((t - tw) * 6.0) * math.exp(-0.8 * (t - tw)) if t > tw else 0
    W.rz(st, t, "krzesło", KL.krzeslo(300, (126, 86, 60), "drewno", seed=1733), gx, W.STOPY - 4, h=258, p=W.P_LALKI - 0.006, rot=buj if pusto else 0)
    if not pusto:
        kr = math.sin(t * 9)
        szg = K.lalka(st, t, "inspektor", "inspektor", gx, h=330, y=W.y_siedzi("inspektor", 330, 636), siedzi=True, flip=-1, przod=(lambda s: (s["bark_przod"][0] - 52 + 8 * kr, s["bark_przod"][1] + 74)), tyl=(lambda s: (s["bark_tyl"][0] - 60, s["bark_tyl"][1] + 76)), kiwa=6 + 2 * kr)
        W.w_dloni(st, t, "nóż inspektora", RZ.sztuciec("noz", 130), szg, (0.5, 0.86), 74, rot=150, napis=False)
        W.w_dloni(st, t, "widelec inspektora", RZ.sztuciec("widelec", 130), szg, (0.5, 0.86), 74, rot=160, reka="tyl", napis=False)
    top = stolik(st, t, 0, gx - 40, 708, 250, 150, W.P_PRZOD, obrus=(240, 230, 208), swieca=None)
    W.rz(st, t, "talerz", RZ.talerz(200, "mieso" if not pusto else "pusty"), gx - 60, top + 8, w=120, p=W.P_PRZOD + 0.003, anchor=(0.5, 0.8))
    W.rz(st, t, "kieliszek", RZ.kieliszek(80), gx + 68, top + 4, h=56, p=W.P_PRZOD + 0.003)
    if swieci > 0:
        W.snop(st, gx - 30, -60, 780, 640, p=W.P_LALKI + 0.012, kolor=(255, 226, 164), alpha=0.42 * swieci)
        W.plama_swiatla(st, gx - 30, 668, 660, 100, kolor=(255, 226, 164), alpha=0.5 * swieci)
    W.rampa(st)
    st.spot = (gx - 30, 500, W.P_LALKI, 300 if swieci else 260, 0.62 if swieci else 0.55)
    W.swiatlo(st, w, t, dim=1.16 if swieci else 0.86, extra=(1.05, 0.98, 0.88))


# ---------- szatnia ----------

@KL.klocek
def plaszcz(kolor=(134, 130, 122), dl=300, seed=1741):
    """Płaszcz na haku: ramiona, klapy, pusty rękaw (wisi za karczek)."""
    w, h = 190, dl
    c = KL.sh(kolor, 0.78)
    return KL.sklej(w, h, [(KL.P([(26, 40), (4, h * 0.62), (34, h * 0.66), (52, 70)]), c, dict(edge=2)), (KL.P([(164, 40), (186, h * 0.62), (156, h * 0.66), (138, 70)]), c, dict(edge=2)), (KL.P([(66, 14), (124, 14), (166, 44), (152, h - 4), (38, h - 4), (24, 44)]), kolor, dict(edge=2, shade=0.16)),
                           (KL.P([(66, 14), (95, 96), (54, 56)]), KL.sh(kolor, 1.2), dict(edge=1)), (KL.P([(124, 14), (95, 96), (136, 56)]), KL.sh(kolor, 1.2), dict(edge=1)), (KL.L([(95, 96), (95, h - 8)], 3), KL.sh(kolor, 0.6), dict(cien=0.1)),
                           (KL.R(46, h * 0.44, 144, h * 0.49), KL.sh(kolor, 0.7), dict(edge=1)), (KL.E(82, h * 0.6, 4, 4), (70, 56, 44)), (KL.E(82, h * 0.72, 4, 4), (70, 56, 44))], seed)


def s_z_komu(st, w, t, T):
    tg, ta, ti = sl("z_komu", "argue"), sl("z_komu", "anyone"), sl("z_komu", "inspector")
    A.kadr(st, t, T, "PS", na=(560, 430), do=(630, 430), ruch_="panorama", seed=54, wejscie=(-70, 0, 1.0))
    tlo(st, t, (94, 74, 104), (84, 66, 94), (84, 60, 66), (108, 84, 80), drzwi_x=216, seed=1743, kink=0.9)
    przy_drzwiach(st, t, 372, y=W.STOPY - 18)
    W.deko(st, "lustro", KL.rama(130, 200, (190, 150, 86), "lustro", (150, 160, 170), seed=1745), 1090, 236, h=210, napisy=False)
    # listwa z hakami i półka na kapelusze
    W.rz(st, t, "półka na kapelusze", polka(), 760, 296, w=520, p=W.P_DEKO + 0.002, anchor=(0.5, 0.0), rodzaj="dekoracja")
    for i, (x, typ, kol) in enumerate(((560, "melonik", (56, 50, 56)), (900, "slomkowy", (224, 196, 130)), (980, "beret", (150, 56, 60)))):
        W.rz(st, t, f"kapelusz na półce {i}", RZ.kapelusz(typ, 110, kol), x, 300, w=88, p=W.P_DEKO + 0.004, rodzaj="dekoracja")
    for i, (x, kol, dl) in enumerate(((580, (96, 116, 104), 290), (880, (150, 100, 76), 270), (972, (96, 92, 122), 300))):
        W.rz(st, t, f"płaszcz {i}", plaszcz(kol, dl, seed=1747 + i), x, 356, h=dl * 1.02, p=W.P_DEKO + 0.006, anchor=(0.5, 0.0), rot=1.2 * math.sin(t * 1.1 + i), rodzaj="dekoracja")
    # „człowiek” w płaszczu i kapeluszu: hak, kapelusz, pod nim drugi kapelusz
    px = 742
    zs = A.okno(t, ti, ti + 0.5)
    drg = 3 * math.sin(t * 16) * A.puls(t, tg, 0.05, 0.1, 0.3)
    p = W.P_LALKI - 0.004
    W.rz(st, t, "hak", hak(), px, 400, h=40, p=p - 0.001, anchor=(0.5, 0.2), rodzaj="dekoracja")
    fald = 1 - 0.72 * zs ** 1.5
    W.rz(st, t, "płaszcz inspektora", plaszcz((134, 130, 122), 296, seed=1751), px + 10 * zs, 412 + (W.STOPY - 6 - 412 - 298 * fald) * (zs ** 1.6), h=298, p=p, anchor=(0.5, 0.0), sy=fald, rot=drg + 7 * zs, sx=1 + 0.25 * zs)
    y2 = 392 if t < ti else min(690 - 72, 392 + 1100 * (t - ti) ** 2)
    W.rz(st, t, "drugi kapelusz", RZ.kapelusz("melonik", 110, (92, 70, 62), (214, 164, 80)), px + (18 * zs if t > ti else 0), y2 + 26, w=104, p=p + 0.002, rot=drg + 16 * zs)
    # Bras z kopertą: idzie, wyciąga kopertę, tylną ręką podnosi kapelusz
    ch = A.chod(t, (-0.6, 420), (tg - 0.3, 634), (T, 638))
    pod = A.ruch(A.okno(t, tg + 0.35, ta), 0.05, 0.05)
    y1 = 392 - 52 * pod
    siega_k = A.gladko(A.okno(t, tg - 0.05, tg + 0.35))
    cel_k = (px - 40, y1 + 14)
    przod = lambda s: (s["bark_przod"][0] + 40 + (cel_k[0] - s["bark_przod"][0] - 40) * siega_k, s["bark_przod"][1] + 50 + (cel_k[1] - s["bark_przod"][1] - 50) * siega_k)  # noqa: E731
    wyc = A.ruch(A.okno(t, tg - 0.35, tg + 0.05), 0.05, 0.08) * (1 - 0.7 * A.gladko(A.okno(t, ti + 0.2, ti + 0.6)))
    szk = K.lalka(st, t, "Bras", "bras", ch["x"], h=348, hop=ch["hop"], lean=ch["lean"] + 3 * pod, przod=przod, tyl=lambda s: (s["bark_tyl"][0] + 40 + 58 * wyc, s["bark_tyl"][1] + 56 - 10 * wyc), kiwa=-7 * pod + 14 * A.okno(t, ti + 0.1, ti + 0.4),
                  mina=[(0.0, "zlosc"), (ta - 0.05, "zdziwienie"), (ti + 0.1, "strach")])
    W.rz(st, t, "kapelusz inspektora", RZ.kapelusz("kapelusz", 120, (98, 90, 84), (64, 52, 48)), (szk["przod"]["dlon"][0] + 42) if siega_k > 0.98 else px, (szk["przod"]["dlon"][1] + 14) if siega_k > 0.98 else y1 + 28, w=124, p=W.P_LALKI + 0.004, rot=-9 * pod + drg, z=0.4)
    hx, hy = szk["tyl"]["dlon"]
    W.rz(st, t, "koperta", RZ.koperta(330, 210), hx + 34, hy + 6, w=138, p=W.P_LALKI + 0.003, anchor=(0.5, 0.5), rot=-5 + 2 * math.sin(t * 6), z=0.3, napisy=t > tg)
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.02, extra=(1.02, 0.98, 1.02))


@KL.klocek
def polka(seed=1753):
    w, h = 560, 76
    parts = [(KL.R(0, 2, w, 16), (150, 108, 78), dict(edge=2)), (KL.R(20, 40, w - 20, 62), (132, 94, 68), dict(edge=2))]
    for i in range(6):
        x = 56 + i * 90
        parts.append((KL.L([(x, 50), (x, 66), (x + 9, 72), (x + 14, 62)], 5), (214, 176, 96), dict(edge=1)))
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def hak(seed=1755):
    return KL.sklej(40, 40, [(KL.E(20, 10, 9, 9), (214, 176, 96), dict(edge=1)), (KL.L([(20, 12), (20, 26), (30, 32), (35, 22)], 6), (214, 176, 96), dict(edge=1))], seed)


# ---------- świeca i duchy ----------

def _swieca_noc(st, t, plomien, x=470, h=112, top=560):
    W.rz(st, t, "świeca", RZ.swieca(90, plomien > 0.05), x, top + 6, h=h, p=W.P_PRZOD + 0.006)
    if plomien > 0.05:
        W.poswiata(st, x, top - h * 0.74, 520 * (0.96 + 0.05 * math.sin(t * 11)), W.P_PRZOD + 0.008, 0.5 * plomien, (1.0, 0.74, 0.38))


@KL.klocek
def stol_duzy(seed=1763):
    """Stół z obrusem z bliska: owalny blat i fałdy do ziemi."""
    w, h = 820, 200
    im = KL.sklej(w, h, [(KL.P([(14, 26), (w - 14, 26), (w - 30, h - 4), (30, h - 4)]), (228, 218, 198), dict(edge=2, shade=0.2)), (KL.E(w / 2, 30, w / 2 - 6, 27), (246, 240, 226), dict(edge=2, kind="gladki"))], seed)
    return KL.warstwa(im, lambda d: [d.line([(w * k, 58), (w * k + (k - 0.5) * 20, h - 8)], fill=(198, 184, 160, 170), width=5) for k in (0.1, 0.22, 0.35, 0.5, 0.63, 0.77, 0.9)])


def _wizytowka(st, w, t, T, tc, tg):
    ytop = 552
    W.rz(st, t, "stół z bliska", stol_duzy(), 640, 716, w=760, p=W.P_PRZOD + 0.001, rodzaj="mebel")
    W.rz(st, t, "opona pod świecą", RZ.opona_lezy(200, 80), 420, ytop + 30, w=112, p=W.P_PRZOD + 0.0055)
    _swieca_noc(st, t, 1.0, x=420, top=ytop - 8)
    W.rz(st, t, "pusty talerz", RZ.talerz(330, "pusty"), 690, ytop + 40, w=250, p=W.P_PRZOD + 0.005, anchor=(0.5, 1.0))
    # wizytówka: ślizga się płasko, staje i pokazuje napis, potem ucieka między palcami
    k = A.gladko(A.okno(t, -0.25, 1.05))
    kob = A.ruch(A.okno(t, tc - 0.1, tc + 0.3), 0.0, 0.08)
    x, y = 360 + 318 * k, ytop + 16 + 2 * math.sin(t * 9) * (k < 1)
    sy = 0.22 + 0.78 * kob
    uc = A.okno(t, tg - 0.02, tg + 0.75)
    alfa = 1.0
    rot = -6 + 4 * kob + 2 * math.sin(t * 3) * kob
    if uc > 0:
        x += -190 * uc + 34 * math.sin(uc * 7) * uc
        y -= 420 * uc
        rot -= 230 * uc
    kart = RZ.tabliczka(260, 140, "NOT A\nGHOST" if kob > 0.05 else "", tlo=(248, 244, 232), kolor=(52, 42, 36), roz=46)
    if uc < 1:
        W.rz(st, t, "wizytówka", kart, x, y, w=150, p=W.P_PRZOD + 0.010, anchor=(0.5, 0.9), sy=sy, rot=rot, napisy=kob > 0.98 and t < tg - 0.4)
    # kelner sięga, palce się zaciskają na niczym
    ks = A.gladko(A.okno(t, tg - 0.55, tg))
    kc = A.gladko(A.okno(t, tg + 0.1, tg + 0.45))
    cel = (704, 470)
    K.lalka(st, t, "kelner", "kelner", 838 - 26 * ks, h=400, flip=-1, przod=lambda s: (s["bark_przod"][0] - 36 + (cel[0] - s["bark_przod"][0] + 36) * ks * (1 - 0.25 * kc), s["bark_przod"][1] + 84 + (cel[1] - s["bark_przod"][1] - 84) * ks - 70 * kc), tyl=10, lean=-7 * ks, kiwa=10 * ks - 26 * kc,
            mina=[(0.0, "neutral"), (tc + 0.3, "zdziwienie"), (tg + 0.05, "strach")])
    W.rampa(st)
    st.spot = (560, 470, W.P_PRZOD, 420, 0.6)
    W.swiatlo(st, w, t, dim=1.1, extra=(1.06, 0.97, 0.86))


def s_str_wizytowka(st, w, t, T):
    tc, tg = sl("str_wizytowka", "card"), sl("str_wizytowka", "ghosts")
    A.kadr(st, t, T, "Z", na=(640, 446), ruch_="dojazd", seed=56, wejscie=(-50, 0, 0.9))
    tlo(st, t, (50, 38, 34), (44, 33, 30), (74, 50, 38), (74, 54, 42), drzwi_x=330, seed=1761)
    przy_drzwiach(st, t, 442, y=W.STOPY - 96)
    _wizytowka(st, w, t, T, tc, tg)


def s_str_duchy(st, w, t, T):
    tg, tl = sl("str_duchy", "gone"), sl("str_duchy", "leave")
    A.kadr(st, t, T, "PS", na=(640, 432), ruch_="odjazd", seed=57, wejscie=(-30, 0, 0.8))
    tlo(st, t, (50, 38, 34), (44, 33, 30), (74, 50, 38), (74, 54, 42), drzwi_x=250, seed=1761)
    przy_drzwiach(st, t, 404, y=W.STOPY - 16)
    if t < 0.75:
        pl = max(0.0, 1 - A.okno(t, 0.12, 0.6)) * (0.8 + 0.2 * math.sin(t * 40))
    else:
        pl = A.gladko(A.okno(t, tg, tg + 0.18))
    byl = t < 0.8
    gx = 660
    # kelner: stoi ze stolikiem, znika w mroku; na „leave” wraca i zagląda pod obrus
    kz = A.gladko(A.okno(t, tl - 0.55, tl))
    ch = A.chod(t, (0.8, 852), (tg + 0.2, 1010), (tl - 1.6, 1010), (tl - 0.55, 900))
    f = -1.0 if (t < 0.8 or t > tl - 1.7) else 1.0
    schyl = kz
    W.rz(st, t, "krzesło", KL.krzeslo(300, (126, 86, 60), "drewno", seed=1733), gx, W.STOPY - 4, h=258, p=W.P_LALKI - 0.006)
    if byl:
        K.lalka(st, t, "inspektor", "inspektor", gx, h=330, y=W.y_siedzi("inspektor", 330, 636), siedzi=True, flip=1, przod=(lambda s: (s["bark_przod"][0] + 60, s["bark_przod"][1] + 74)), tyl=20, kiwa=8)
    ox, oy = 754, 690
    K.lalka(st, t, "kelner", "kelner", ch["x"], h=330, y=W.STOPY + 74 * schyl, flip=f, hop=ch["hop"], lean=-17 * schyl + ch["lean"], przod=(lambda s: (s["bark_przod"][0] - 40 + (ox + 8 - s["bark_przod"][0] + 40) * schyl, s["bark_przod"][1] + 60 + (640 - s["bark_przod"][1] - 60) * schyl)) if f < 0 else 14, tyl=12 + 20 * schyl, kiwa=12 * schyl + 5 * math.sin(t * 5) * (schyl > 0.9), mina=[(0.0, "neutral"), (tl, "zdziwienie"), (tl + 0.7, "strach")])
    top = stolik(st, t, 0, gx - 36, 708, 250, 150, W.P_PRZOD, obrus=(243, 237, 224), swieca=None)
    if schyl > 0.2:  # uniesiony róg obrusa, pod spodem ciemno i pusto
        W.rz(st, t, "pod obrusem", rog_obrusa(), gx + 66, 706, w=112, p=W.P_PRZOD + 0.002, anchor=(0.5, 1.0), sy=min(1.0, schyl), rodzaj="rzecz")
    W.rz(st, t, "talerz", RZ.talerz(200, "mieso" if byl else "pusty"), gx - 60, top + 8, w=120, p=W.P_PRZOD + 0.003, anchor=(0.5, 0.8))
    if not byl:
        W.rz(st, t, "złożona serwetka", serwetka(), gx - 60, top + 1, w=62, p=W.P_PRZOD + 0.004)
    _swieca_noc(st, t, pl, x=gx + 66, h=60, top=top)
    W.poswiata(st, 250, 420, 420, W.P_SC + 0.05, 0.12, (0.5, 0.6, 0.9))
    W.rampa(st)
    st.spot = (gx, 500, W.P_LALKI, 300 + 120 * pl, 0.6)
    W.swiatlo(st, w, t, dim=0.86 + 0.28 * pl, extra=(1.05, 0.97, 0.87))


@KL.klocek
def rog_obrusa(seed=1765):
    w, h = 120, 130
    return KL.sklej(w, h, [(KL.P([(6, h - 2), (20, 26), (w - 6, 10), (w - 10, h - 2)]), (28, 22, 22), dict(cien=0.0)), (KL.P([(10, 40), (22, 14), (w - 4, 2), (w - 2, 26), (64, 34)]), (250, 244, 232), dict(edge=2))], seed)


@KL.klocek
def serwetka(seed=1767):
    return KL.sklej(70, 60, [(KL.P([(35, 2), (62, 54), (8, 54)]), (248, 244, 234), dict(edge=2, kind="gladki")), (KL.P([(35, 2), (42, 54), (28, 54)]), (226, 218, 202), dict(edge=1, cien=0.2))], seed)
