"""Miejsce: sala konferencji NIPS, Vancouver, grudzień 2009 (PLAN_MIEJSC: nips09).

Paleta: stalowy błękit, sosna, biel ekranu. Górna ściana w stalowym błękicie, sosnowa boazeria, z lewej dwa wysokie
okna na ośnieżone góry, pośrodku ekran projekcji ze slajdem, z lewej mównica z laptopem. Na przodzie sceny rzędy głów
słuchaczy (od tyłu). Hinton stoi przy mównicy z pilotem do slajdów.
Ujęcie: hinton_cytat (PŚ → Z: ~1,000 RESEARCHERS, slajd BUY NVIDIA GPUs, 1 FREE?).
"""
import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "nips09"
STAL, SOSNA, BIEL = (96, 120, 146), (204, 164, 112), (246, 246, 242)
OKNA = ((50, 120, 180, 400), (220, 120, 350, 400))
EKRAN = (480, 150, 900, 400)  # ekran projekcji (płótno)
MOWNICA_X, MOWNICA_H = 380, 170
X_HINTON = 380


def _sciana():
    return KL.sciana(W.SC_W, W.SC_H, STAL, wzor="pasy", wzor_kolor=KL.sh(STAL, 0.93), gzyms=(-6, KL.sh(STAL, 0.7)),
                     boazeria=(470, KL.sh(SOSNA, 0.85), "listwy"), cokol=(566, KL.sh(SOSNA, 0.6)), otwory=[("okno", o) for o in OKNA],
                     x0=W.SC_X0, y0=W.SC_Y0, seed=2001)


@KL.klocek
def slajd(nr=0, seed=2003):
    """Slajd na płótnie (arkusz 440 × 250): 0 — sieć neuronowa (NEURAL NETS), 1 — BUY NVIDIA GPUs z kartą."""
    w, h = 440, 250
    from PIL import Image, ImageDraw
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if nr == 0:
        KL.napis(d, (w / 2, 30), "DEEP NEURAL NETS", 26, (40, 60, 110), waga=900)
        warstwy = ((90, (80, 130, 180)), (190, (70, 110, 150, 190)), (290, (70, 110, 150, 190)), (370, (110, 150)))
        pkt = [[(x, y + 26) for y in ys] for x, ys in warstwy]
        for a, b in zip(pkt, pkt[1:]):
            for p in a:
                for q in b:
                    d.line([p, q], fill=(150, 160, 180, 255), width=1)
        for warstwa in pkt:
            for x, y in warstwa:
                d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=(70, 120, 200, 255), outline=(30, 50, 90, 255), width=2)
    else:
        KL.napis(d, (w / 2, 34), "BUY NVIDIA GPUs", 34, (40, 130, 60), waga=900)
        karta = W.karta_gpu(240, 74, napis="GeForce", wentylatory=2)
        im.alpha_composite(karta, (int(w / 2 - 120), 92))
        KL.napis(d, (w / 2, 206), "CUDA · FOR SCIENCE", 18, (60, 64, 80), waga=800)
    return im


@KL.klocek
def ekran(seed=2005):
    """Ekran projekcji (arkusz 480 × 300): kaseta u góry, białe płótno z czarną obwódką, uchwyt na dole."""
    w, h = 480, 300
    return KL.sklej(w, h, [(KL.R(0, 0, w, 18), (60, 64, 72), dict(edge=2)), (KL.R(14, 16, w - 14, h - 10), (30, 30, 34), dict(edge=1)),
                           (KL.R(20, 22, w - 20, h - 16), BIEL, dict(kind="gladki", contrast=0.2)),
                           (KL.R(w / 2 - 14, h - 12, w / 2 + 14, h), (60, 64, 72), dict(edge=1))], seed)


@KL.klocek
def glowy(rzad=0, seed=2007):
    """Rząd głów słuchaczy od tyłu (arkusz 1500 × 150): głowy z włosami, karki, ramiona marynarek i swetrów."""
    w, h = 1500, 150
    import random
    r = random.Random(seed + rzad)
    parts = []
    x = -20 + 40 * rzad
    wlosy = ((44, 36, 30), (120, 86, 52), (30, 28, 30), (170, 150, 120), (90, 60, 40), (200, 196, 190))
    ubrania = ((54, 62, 84), (96, 70, 58), (70, 84, 70), (60, 60, 66), (120, 110, 96), (80, 60, 90))
    while x < w + 40:
        sz = r.uniform(110, 140)
        ub = r.choice(ubrania)
        parts.append((KL.E(x + sz / 2, h + 10, sz * 0.62, 70), ub, dict(edge=2, shade=0.2)))
        parts.append((KL.R(x + sz / 2 - 14, h - 86, x + sz / 2 + 14, h - 50), (206, 170, 140), dict(edge=1)))
        parts.append((KL.E(x + sz / 2, h - 100, 30, 36), r.choice(wlosy), dict(edge=2, shade=0.25)))
        x += sz + r.uniform(4, 20)
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def pilot(seed=2009):
    """Pilot do slajdów (arkusz 16 × 40) z czerwoną diodą."""
    return KL.sklej(16, 40, [(KL.R(0, 0, 16, 40), (40, 40, 46), dict(edge=1)), (KL.E(8, 7, 3, 3), (230, 60, 50)),
                             (KL.R(4, 16, 12, 24), (90, 90, 100))], seed)


def scena(st, w, t, nr_slajdu=0.0):
    """Sala: ściana z oknami na góry, ekran ze slajdem (nr_slajdu 0..1 — przenikanie na BUY NVIDIA GPUs), mównica z laptopem,
    dwa rzędy głów słuchaczy na przodzie."""
    W.sciana(st, _sciana())
    W.podloga(st, KL.podloga(2400, 170, "wykladzina", KL.sh(STAL, 0.75), KL.sh(STAL, 0.65), seed=2011))
    for i, o in enumerate(OKNA):
        W.okno(st, o, KL.okno(o[2] - o[0], o[3] - o[1], KL.sh(SOSNA, 0.8), szpr=(1, 3)), KL.widok(260, 360, "gory", "dzien", seed=2013 + i))
    x0, y0, x1, y1 = EKRAN
    W.deko(st, "ekran projekcji", ekran(), (x0 + x1) / 2, y0, w=x1 - x0, cien=(2, 4, 6, 0.35))
    sx, sy, sw = (x0 + x1) / 2, y0 + (y1 - y0) * 0.54, (x1 - x0) * 0.8
    if nr_slajdu < 1:
        st.put(KL.spr("slajd 0", slajd(0)), sx, sy, W.P_DEKO + 0.002, w=sw, anchor=(0.5, 0.5), alpha=1 - nr_slajdu, shadow=None)
    if nr_slajdu > 0:
        st.put(KL.spr("slajd 1", slajd(1)), sx, sy, W.P_DEKO + 0.0025, w=sw, anchor=(0.5, 0.5), alpha=nr_slajdu, shadow=None)
    st.put(W.J.glow(), sx, sy, W.P_DEKO + 0.003, w=sw * 1.3, anchor=(0.5, 0.5), mode="add", alpha=0.12, shadow=None, tint=(0.9, 0.95, 1.0))
    W.deko(st, "plakat NIPS", KL.plakat(110, 150, KL.sh(STAL, 0.6), "NIPS", motyw="kolo", akcent=SOSNA, seed=2015), 1120, 250, h=150)
    W.deko(st, "roślina", KL.roslina(170, donica=(120, 90, 70), rodzaj="fikus", seed=2017), 1180, W.STOPY - 170, h=170)
    for x in (300, 820):
        W.lampa(st, t, x, KL.lampa("stozek", (70, 76, 86)), h=50, y=-12, seed=2019 + x, swiatlo_=(1.0, 0.94, 0.82), alpha=0.18,
                w_swiatla=480)
    W.mebel(st, t, "mównica", "n09_mownica", KL.mownica(200, 300, kolor=KL.sh(SOSNA, 0.8), akcent=STAL, seed=2021), MOWNICA_X, MOWNICA_H,
            rzad="przod")
    W.na_meblu(st, t, "laptop na mównicy", KL.laptop(120, 90, kolor=(60, 62, 70), seed=2023), "mównica", 0.5, 40, pow_="pulpit")
    for rz, (y, p) in enumerate(((W.STOPY - 40, W.P_PRZOD + 0.01), (W.STOPY + 40, W.P_PRZOD + 0.03))):
        st.put(KL.spr(f"głowy {rz}", glowy(rz)), 640, y, p, w=1500, anchor=(0.5, 1.0), shadow=(0, -4, 8, 0.4))
    W.rampa(st)


def s_hinton_cytat(st, w, t, T):
    """PŚ → Z: Hinton przy mównicy przed slajdem z siecią neuronową; na „thousand” podpis ~1,000 RESEARCHERS nad rzędami;
    na „buy Nvidia” klika pilotem, slajd zmienia się na BUY NVIDIA GPUs, Hinton go wskazuje; na „surely” odwraca się
    do sali i unosi jeden palec, okrzyk 1 FREE?"""
    t_th, t_buy, t_sur, t_fr = (sl("hinton_cytat", s) for s in ("thousand", "buy", "surely", "free"))
    A.kadr(st, t, T, "PS", na=(640, 420), do=(600, 380), typ_do="Z", ruch_="przejazd", od=t_th + 0.6, przez=1.4, seed=110)
    nr = A.gladko(A.okno(t, t_buy, t_buy + 0.25))
    scena(st, w, t, nr_slajdu=nr)
    fl = A.zwrot(t, t_sur, 1, -1)
    if t < t_sur:
        p = A.wskazuje(t, t_buy - 0.15, t_sur - 0.1, kat=98)
    else:
        palec = lambda s: (s["bark_przod"][0] + 30 * s["flip"], s["bark_przod"][1] - 78)  # noqa: E731 — dłoń z palcem w górze przy głowie
        p = A.siega(palec, t, t_sur + 0.15, t_sur + 0.5, kat0=8, luk=0)
    hin = K.lalka(st, t, "hinton", "hinton", X_HINTON, flip=fl, przod=p, tyl=8, mowi=[(0.2, t_sur + 1.4)],
                  mina=[(0.0, "neutral"), (t_buy, "radosc"), (t_sur, "zdziwienie"), (t_fr + 0.5, "radosc")],
                  kiwa=4 * A.puls(t, t_buy, 0.12, 0.15, 0.2))
    if hin is not None:
        W.w_dloni(st, t, "pilot", pilot(), hin, (0.5, 0.6), 22, napis=False)
        if t_buy - 0.05 <= t < t_buy + 0.15:  # klik: czerwona plamka lasera na slajdzie
            st.put(W.J.glow(), (EKRAN[0] + EKRAN[2]) / 2, EKRAN[1] + 60, W.P_DEKO + 0.004, w=40, anchor=(0.5, 0.5), mode="add", alpha=0.8,
                   shadow=None, tint=(1.0, 0.3, 0.25))
    W.zawieszka_czas(st, t, "NIPS, VANCOUVER 2009", t0=0.1, trwanie=1.4, x=250, y=92)
    if t >= t_th - 0.05:
        W.SW.tabliczka_akcent(st, "~1,000 RESEARCHERS", 760, 560, styl="zielony",
                              h=50 * A.gladko(A.okno(t, t_th - 0.05, t_th + 0.3)) * (1 - A.gladko(A.okno(t, t_buy - 0.6, t_buy - 0.3))) + 0.01,
                              p=W.P_PRZOD + 0.04)
    W.okrzyk(st, t, "1 FREE?", X_HINTON + 40, 330, t_sur + 0.5, trwanie=T - t_sur - 1.0, styl="neutralny")
    W.swiatlo(st, w, t, dim=0.97, extra=(0.98, 1.0, 1.04))
