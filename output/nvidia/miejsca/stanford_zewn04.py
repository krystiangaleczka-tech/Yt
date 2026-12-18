"""Miejsce: dziedziniec Stanforda pod arkadami z piaskowca, słoneczny dzień 2004 (PLAN_MIEJSC: stanford_zewn04).

Paleta: błękit kalifornijskiego nieba, piaskowiec, czerwień dachówek, zieleń trawnika i palm. Długa arkada z piaskowca
z łukami i dachem z czerwonej dachówki, za łukami cienisty krużganek, którym idą studenci; za dachem palmy i wieża
z czerwoną kopułą; przed arkadą ścieżka z płyt piaskowca i trawnik. Ujęcie: buck_rekrutacja (Akt II) — Jensen
przychodzi na kampus i werbuje Iana Bucka; naukowczyni w fartuchu woła CRAZY!.
"""
import math

import wspolne as W
from stanford04 import PIASKOWIEC, szkic
from wspolne import A, K, KL, sl

MIEJSCE = "stanford_zewn04"
PLENER = True  # plener (reguła różnorodności: kontrola_scenografii.py)
AX0, AY0, AW = -160, 318, 1600  # arkada: x -160…1440, góra muru y 318, mur do ziemi (y 604)
AH = 604 - AY0
LUKI = [(x, 392, x + 150, 604) for x in range(-110, 1440, 236)]  # otwory łuków (prostokąt z łukiem u góry)
DACH_Y = 270  # dach z dachówki nad arkadą: y 270…326
X_JEN, X_BUCK, X_NAUK = 470, 660, 960


def arkada():
    return KL.sciana(AW, AH, PIASKOWIEC, wzor="kamien", wzor_kolor=KL.sh(PIASKOWIEC, 0.9), cokol=(580, KL.sh(PIASKOWIEC, 0.78)),
                     otwory=[("luk", o) for o in LUKI], opaska=KL.sh(PIASKOWIEC, 1.06), x0=AX0, y0=AY0, seed=5101)


@KL.klocek
def dach(w=1640, h=60, seed=5103):
    """Dach z czerwonej dachówki nad arkadą: okap, rzędy esówek (pionowe grzbiety co 22 px)."""
    kol = (176, 70, 50)
    parts = [(KL.P([(0, h - 10), (30, 0), (w - 30, 0), (w, h - 10), (w, h), (0, h)]), kol, dict(edge=2, shade=0.2)),
             (KL.R(0, h - 12, w, h), KL.sh(kol, 0.72), dict(edge=1))]
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        for x in range(20, w - 20, 22):
            d.line([(x, 6), (x + 2, h - 14)], fill=KL.sh(kol, 0.74) + (200,), width=3)
            d.line([(x + 8, 6), (x + 10, h - 14)], fill=KL.sh(kol, 1.22) + (150,), width=2)
    return KL.warstwa(im, rys)


@KL.klocek
def wieza(seed=5105):
    """Wieża z piaskowca z czerwoną kopułą i rzędem okienek (arkusz 150 × 420), widziana nad dachem arkady."""
    w, h = 150, 420
    parts = [(KL.R(30, 120, 120, h), PIASKOWIEC, dict(kind="lisc", contrast=0.4, edge=1)),
             (KL.R(22, 110, 128, 128), KL.sh(PIASKOWIEC, 1.08), dict(edge=1)),
             (KL.E(75, 112, 48, 56), (176, 70, 50), dict(edge=2, shade=0.25)),
             (KL.R(70, 30, 80, 60), (150, 120, 70), dict(edge=1))]
    for i in range(4):
        parts.append((KL.R(44 + 17 * i, 150, 54 + 17 * i, 196), (70, 64, 70), dict(edge=1, cien=0.2)))
    return KL.sklej(w, h, parts, seed)


def scena(st, w, t):
    W.niebo(st, "dzien", seed=5107)
    st.put(KL.spr("wieża z kopułą", wieza()), 1010, 330, W.P_SC - 0.04, h=300, anchor=(0.5, 1.0), shadow=None)  # kopuła w kadrze
    for x, h, sd in ((80, 330, 5109), (330, 290, 5111), (1230, 350, 5113)):  # palmy za dachem, korony nad nim
        st.put(KL.spr(f"palma {x}", KL.drzewo(h, "palma", seed=sd)), x, 330, W.P_SC - 0.03, h=h, anchor=(0.5, 1.0), shadow=None)
    # krużganek za łukami: cienista ściana i studenci (widać ich tylko przez łuki)
    st.put(KL.spr("krużganek", KL.sklej(AW, AH, [(KL.R(0, 0, AW, AH), KL.sh(PIASKOWIEC, 0.56), dict(kind="lisc", contrast=0.35))], 5115)),
           AX0, AY0, W.P_ZA_FASADA, w=AW, anchor=(0.0, 0.0), shadow=None)
    W.przechodnie(st, t, [(-60, 52, 150, (120, 40, 46), "teczka", 5117), (420, 40, 144, (70, 84, 110), "idzie", 5119),
                          (1500, -48, 148, (86, 92, 70), "teczka", 5121), (900, -36, 140, (96, 70, 86), "idzie", 5123)],
                  y=598, p=W.P_ZA_FASADA + 0.002)
    st.put(KL.spr("arkada", arkada(), rim=2), AX0, AY0, W.P_SC, w=AW, anchor=(0.0, 0.0), shadow=(3, 6, 8, 0.4))
    st.put(KL.spr("dach arkady", dach(), rim=1), 640, DACH_Y, W.P_SC + 0.001, w=1640, anchor=(0.5, 0.0), shadow=(2, 5, 6, 0.35))
    W.podloga(st, KL.ulica(2800, 260, chodnik=0.33, asfalt=(104, 146, 70), plyty=(212, 194, 156), kraweznik=(196, 180, 140),
                           linie=None, seed=5125))
    W.pierwszy_plan(st, "krzaki", -40, y=726, w=440, h=120, kolor=(40, 70, 40), seed=5127)
    W.pierwszy_plan(st, "krzaki", 1330, y=726, w=380, h=110, kolor=(40, 70, 40), seed=5129)


def s_buck_rekrutacja(st, w, t, T):
    """PO, najazd: słoneczny dziedziniec Stanforda pod arkadami, za łukami idą studenci; od pierwszej klatki z lewej wchodzi
    Jensen w skórzanej kurtce (kamera jedzie z nim) do czekającego Bucka; na „hired” uścisk dłoni; na „pitched” Jensen
    rozkłada szkic GPU → SCIENCE; na „crazy” naukowczyni w fartuchu pod łukiem woła CRAZY!, Buck się uśmiecha."""
    t_hir, t_pit, t_cr = sl("buck_rekrutacja", "hired"), sl("buck_rekrutacja", "pitched"), sl("buck_rekrutacja", "crazy")
    A.kadr(st, t, T, "PO", na=(660, 420), ruch_="dojazd", pf=0.78, seed=99, wejscie=(-100, 0, 1.0))
    scena(st, w, t)
    t_rek0 = max(t_hir, 1.15)  # uścisk dłoni, kiedy Jensen już stoi
    t_rek1 = t_rek0 + 0.8
    ch = A.chod(t, (-0.4, -120), (t_rek0 - 0.15, X_JEN), krok=7, pochyl=2)
    srodek = ((X_JEN + X_BUCK) / 2 + 6, 528)
    t_sz = max(t_pit, t_rek1 + 0.2)  # szkic: Jensen wyciąga go zza pazuchy i rozkłada przed sobą
    if t < t_rek1 + 0.3:
        pj = A.siega(srodek, t, t_rek0 - 0.3, t_rek0, t_rek1, t_rek1 + 0.3, kat0=8, luk=0)
    else:  # szkic trzymany nisko, przed piersią Bucka — nie zasłania mu twarzy
        pj = A.siega(lambda szk: (szk["bark_przod"][0] + 56, szk["bark_przod"][1] + 44), t, t_sz - 0.4, t_sz, kat0=8, luk=0)
    jen = K.lalka(st, t, "jensen", "jensen", flip=1, przod=pj, tyl=8, mina=[(0.0, "radosc")],
                  kiwa=-6 * A.okno(t, t_rek0, t_rek0 + 0.3) * (1 - A.okno(t, t_rek1, t_rek1 + 0.3)), **ch)
    if jen is not None and t >= t_sz - 0.1:
        k = A.gladko(A.okno(t, t_sz - 0.1, t_sz + 0.3))
        W.w_dloni(st, t, "szkic GPU → SCIENCE", szkic(), jen, (0.08, 0.25), 40 + 64 * k)
    pb = A.siega(srodek, t, t_rek0 - 0.3, t_rek0, t_rek1, t_rek1 + 0.3, kat0=8, luk=0)
    K.lalka(st, t, "buck", "buck", X_BUCK, flip=-1, przod=pb, tyl=8, kiwa=4 * A.puls(t, t_cr + 0.1, 0.2, 0.4, 0.3),
            mina=[(0.0, "neutral"), (t_rek0, "radosc")])
    zl = A.okno(t, t_cr - 0.3, t_cr)
    K.lalka(st, t, "naukowczyni", "naukowczyni", X_NAUK, flip=-1, przod=8 + 70 * zl, tyl=8,
            kiwa=7 * math.sin(t * 13) * A.okno(t, t_cr + 0.1, t_cr + 0.3), mina=[(0.0, "neutral"), (t_cr - 0.1, "zdziwienie")])
    W.okrzyk(st, t, "CRAZY!", X_NAUK + 10, 330, t_cr, trwanie=T - t_cr)
    st.put(W.J.glow(), 640, 160, W.P_SC + 0.006, w=1500, anchor=(0.5, 0.5), mode="add", alpha=0.12, shadow=None, tint=(1.0, 0.92, 0.7))
    W.swiatlo(st, w, t, extra=(1.1, 1.06, 0.98))
