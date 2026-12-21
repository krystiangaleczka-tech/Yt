"""Miejsce: bar Denny's przy Berryessa Road w East San Jose, noc 1993, z zewnątrz (PLAN_MIEJSC: dennys_zewn93).

Paleta: czerwień dachu, krem ścian, bursztyn neonu, granat nieba. Fasada z wielkimi oknami i oszklonymi drzwiami
(w środku ludzie przy lożach), neon na słupie, latarnie, auta z lat 80. na parkingu z liniami. Ujęcie: hak_most
(prolog → Akt I).
"""
import math

import wspolne as W
from wspolne import A, KL, sl

MIEJSCE = "dennys_zewn93"
PLENER = True  # plener (reguła różnorodności: kontrola_scenografii.py)
FX0, FY0, FW, FH = 280, 120, 1500, 480  # fasada w kadrze: od x 280, dach od y 120, ściana do ziemi (y 600)
OKNA = [(720, 300, 900, 500), (930, 300, 1110, 500), (1140, 300, 1320, 500)]
DRZWI = (520, 380, 616, 600)
CIEPLO = (1.0, 0.8, 0.5)


@KL.klocek
def fasada(seed=431):
    w, h = FW, FH
    parts = [(KL.R(0, 120, w, h), (226, 206, 168), dict(kind="gladki", contrast=0.5, edge=2)),
             (KL.P([(-20, 130), (60, 0), (w - 60, 0), (w + 20, 130)]), (176, 56, 42), dict(edge=2, shade=0.2)),
             (KL.R(0, 120, w, 140), (150, 44, 34), dict(edge=1)),
             (KL.R(0, h - 36, w, h), (150, 120, 96), dict(edge=1))]
    for i in range(0, w, 34):
        parts.append((KL.R(i, 12, i + 18, 120), (196, 70, 52), dict(cien=0.15, rough=0.8)))
    for x0, y0, x1, y1 in OKNA + [DRZWI]:  # opaski okien i drzwi
        parts.append((KL.R(x0 - FX0 - 10, y0 - FY0 - 10, x1 - FX0 + 10, y1 - FY0 + 10), (176, 56, 42), dict(edge=1, cien=0.3)))
    im = KL.sklej(w, h, parts, seed).copy()
    return KL.wytnij(im, [(x0 - FX0, y0 - FY0, x1 - FX0, y1 - FY0) for x0, y0, x1, y1 in OKNA + [DRZWI]])


@KL.klocek
def wnetrze(w=1100, h=320, seed=433):
    """Wnętrze baru za oknami: ciepłe światło, lampy nad lożami, czerwone loże i lada."""
    parts = [(KL.R(0, 0, w, h), (236, 186, 104), dict(kind="gladki", contrast=0.4)),
             (KL.R(0, h * 0.62, w, h), (176, 56, 46), dict(edge=1))]
    for x in range(120, w, 210):
        parts += [(KL.R(x, h * 0.5, x + 130, h * 0.6), (236, 230, 214), dict(edge=1)),
                  (KL.L([(x + 65, 0), (x + 65, 40)], 3), (90, 70, 50)),
                  (KL.P([(x + 45, 40), (x + 85, 40), (x + 95, 62), (x + 35, 62)]), (200, 150, 70), dict(edge=1))]
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def sylwetka(g=1.0, kol=(70, 46, 40), seed=435):
    w, h = int(80 * g), int(120 * g)
    return KL.sklej(w, h, [(KL.E(w / 2, h * 0.2, 17 * g, 19 * g), kol, dict(cien=0.2)),
                           (KL.P([(w / 2 - 30 * g, h), (w / 2 - 22 * g, h * 0.4), (w / 2 + 22 * g, h * 0.4), (w / 2 + 30 * g, h)]),
                            kol, dict(cien=0.2))], seed)


@KL.klocek
def neon(seed=437):
    w, h = 300, 150
    parts = [(KL.R(0, 0, w, 110), (236, 186, 40), dict(edge=3)), (KL.R(16, 116, w - 16, h), (40, 40, 46), dict(edge=2))]
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        KL.napis(d, (w / 2, 56), "DENNY'S", 54, (190, 40, 36), waga=900)
        KL.napis(d, (w / 2, 133), "OPEN 24 HOURS", 18, (250, 220, 120), waga=800)
    return KL.warstwa(im, rys)


@KL.klocek
def latarnia(h=520, seed=439):
    parts = [(KL.R(10, 40, 20, h), (60, 62, 70), dict(edge=1)), (KL.L([(15, 44), (40, 20), (80, 20)], 8), (60, 62, 70)),
             (KL.P([(64, 18), (104, 18), (96, 36), (72, 36)]), (90, 92, 100), dict(edge=1))]
    return KL.sklej(110, h, parts, seed)


@KL.klocek
def slup(h=460, seed=441):
    return KL.sklej(30, h, [(KL.R(8, 0, 22, h), (70, 72, 80), dict(edge=1, shade=0.2))], seed)


@KL.klocek
def parking(seed=443):
    """Asfalt parkingu z białymi liniami miejsc postojowych (skośne — podłoga w perspektywie)."""
    im = KL.podloga(2600, 170, "asfalt", (52, 54, 62), seed=23).copy()

    def rys(d):
        for x in range(-200, 2600, 300):
            d.polygon([(x, 0), (x + 8, 0), (x + 48, 170), (x + 36, 170)], fill=(214, 210, 196, 200))
    return KL.warstwa(im, rys)


def _goscie(st, t, smiech):
    """Ludzie w oknach: trójka przy loży w środkowym oknie (podskakuje ze śmiechu), gość w lewym, kelnerka idzie w prawym."""
    p = W.P_SC - 0.01
    for i, (x, g) in enumerate(((975, 1.0), (1022, 1.08), (1068, 0.96))):
        hop = 7 * smiech * abs(math.sin((t * 9 + i * 1.3)))
        st.put(KL.spr(f"gość {i}", sylwetka(g, seed=435 + i)), x, 470 - hop, p, h=120 * g, anchor=(0.5, 1.0), shadow=None)
    st.put(KL.spr("gość okno 1", sylwetka(0.95, (90, 60, 50), seed=446)), 790, 470, p, h=114, anchor=(0.5, 1.0), shadow=None)
    xk = 1170 + 110 * (0.5 + 0.5 * math.sin(t * 0.9))
    st.put(KL.spr("kelnerka w oknie", sylwetka(1.1, (110, 74, 60), seed=447)), xk, 486 + 3 * abs(math.sin(t * 7)), p, h=150,
           anchor=(0.5, 1.0), shadow=None)


def scena(st, w, t, blysk=0.0, smiech=0.0):
    st.put(KL.spr("niebo", KL.widok(2600, 760, "palmy", "noc", seed=31, akcent=(250, 210, 140))), W.CX, -40, W.P_WIDOK - 0.1,
           w=2600, anchor=(0.5, 0.0), shadow=None)
    st.put(KL.spr("wnętrze baru", wnetrze()), 1000, 290, W.P_SC - 0.02, w=1100, anchor=(0.5, 0.0), shadow=None)
    _goscie(st, t, smiech)
    jas = 0.3 + 0.45 * blysk
    for x0, y0, x1, y1 in OKNA + [DRZWI]:
        st.put(W.J.glow(), (x0 + x1) / 2, (y0 + y1) / 2, W.P_SC - 0.005, w=300, anchor=(0.5, 0.5), mode="add", alpha=jas,
               shadow=None, tint=CIEPLO)
    st.put(KL.spr("fasada", fasada(), rim=2), FX0, FY0, W.P_SC, w=FW, anchor=(0.0, 0.0), shadow=(3, 6, 8, 0.4))
    for i, (x0, y0, x1, y1) in enumerate(OKNA):
        st.put(KL.spr("rama okna baru", KL.okno(180, 200, (200, 200, 206), szpr=(2, 1), seed=5)), (x0 + x1) / 2, (y0 + y1) / 2,
               W.P_SC + 0.002, w=x1 - x0, anchor=(0.5, 0.5), shadow=None)
    x0, y0, x1, y1 = DRZWI
    st.put(KL.spr("drzwi baru", KL.okno(96, 220, (200, 200, 206), szpr=(1, 2), seed=7)), (x0 + x1) / 2, (y0 + y1) / 2,
           W.P_SC + 0.002, w=x1 - x0, anchor=(0.5, 0.5), shadow=None)
    W.podloga(st, parking())
    W.deko(st, "słup neonu", slup(), 330, 270, h=460, p=W.P.wzgorza, rim=1)
    W.deko(st, "neon", neon(), 330, 130, h=150, p=W.P.wzgorza + 0.002)
    st.put(W.J.glow(), 330, 185, W.P.wzgorza + 0.004, w=560, anchor=(0.5, 0.5), mode="add",
           alpha=0.28 + 0.05 * math.sin(t * 13) + 0.03 * math.sin(t * 31), shadow=None, tint=(1.0, 0.82, 0.3))
    for x in (30, 1500):
        W.deko(st, f"latarnia {x}", latarnia(), x, 190, h=520, p=W.P.wzgorza + 0.003, rim=1)
        st.put(W.J.glow(), x + 64, 230, W.P.wzgorza + 0.005, w=320, anchor=(0.5, 0.5), mode="add", alpha=0.3, shadow=None,
               tint=(1.0, 0.85, 0.55))
    for i, (x, kol, styl) in enumerate(((160, (120, 40, 40), "sedan"), (720, (60, 90, 130), "kombi"), (1330, (200, 190, 160), "sedan"))):
        W.mebel(st, t, f"auto {i}", f"dz_auto_{i}", (KL.auto(kolor=kol, styl=styl, seed=151 + i), {}), x, 160, rzad="przod")
    W.rampa(st)


def s_hak_most(st, w, t, T):
    """PP → PŚ, kamera jedzie w prawo: EAST SAN JOSE, 1993; od neonu wzdłuż parkingu do ciepłego okna; na „loud” okno
    rozbłyska, trójka w loży podskakuje ze śmiechu; ściemnienie."""
    t_loud, t_diner = sl("hak_most", "loud"), sl("hak_most", "diner")
    A.kadr(st, t, T, "PP", na=(470, 360), do=(1010, 390), typ_do="PS", ruch_="przejazd", od=0.3, przez=t_diner - 0.2, pf=0.6, seed=23)
    scena(st, w, t, blysk=A.puls(t, t_loud, 0.08, 0.35, 0.6), smiech=A.puls(t, t_loud - 0.05, 0.1, 1.2, 0.5))
    W.zawieszka_czas(st, t, "EAST SAN JOSE, 1993", t0=0.1, trwanie=2.2, x=720, y=92)
    W.swiatlo(st, w, t, extra=(0.92, 0.94, 1.06))
