"""Miejsce: loft OpenAI, San Francisco, sierpień 2016 (PLAN_MIEJSC: openai16).

Paleta: cegła, dąb, zieleń roślin. Ceglana ściana, z lewej drzwi na klatkę schodową, wielkie industrialne okno na
miasto, biała tablica z notatkami, tablica korkowa z kartą ALEXNET 15% z Florencji, szyld OPENAI, rośliny w donicach.
Pośrodku niski dębowy stół (przed lalkami); na nim staje DGX-1 z czerwoną kokardą (rekwizyt-bohater z lab16).
Ujęcia: dgx_niesie (PP: Jensen wnosi DGX-1), dgx_ilya (PŚ: uścisk dłoni z Ilyą), dgx_podpis (Z: dedykacja na pokrywie).
"""
import math

import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "openai16"
CEGLA, DAB, ZIELEN = (150, 74, 56), (176, 130, 84), (74, 120, 70)
ZLOTO, CZERWIEN = (214, 176, 96), (200, 40, 44)
DRZWI = (40, 236, 200, 566)
OKNO = (250, 96, 610, 440)
TABLICA = (680, 190, 910, 380)
KOREK = (950, 196, 1150, 380)
KARTA = (1012, 312)  # karta ALEXNET 15% na lewym skraju korka — w kadrze Z dedykacji, nie ucięta krawędzią
STOL_X, STOL_H = 640, 125  # niski stół przed lalkami, blat y 583
BLAT_Y = W.STOPY - STOL_H
DGX_H = 84  # skrzynia z pokrywą: arkusz 240 × 100 → 202 × 84 w kadrze
DGX_X = 640
X_JEN, X_ILYA = 540, 740


def _sciana():
    return KL.sciana(W.SC_W, W.SC_H, CEGLA, wzor="cegla", wzor_kolor=KL.sh(CEGLA, 0.82), gzyms=(-6, (60, 56, 54)),
                     cokol=(566, (60, 46, 38)), otwory=[("okno", OKNO), ("drzwi", DRZWI)], x0=W.SC_X0, y0=W.SC_Y0, seed=2201)


DEDYKACJA = ("TO THE FUTURE OF", "COMPUTING & HUMANITY")


@KL.klocek
def dgx_skrzynia(znaki=(0, 0), podpis=False, kokarda=True, seed=2203):
    """DGX-1 z pokrywą (arkusz 240 × 100): pokrywa-trapez 0..36 z dedykacją (znaki — ile liter w liniach), front 36..100:
    czarna ramka, złota siatka, DGX-1; kokarda: czerwona wstążka przez front i kokarda na pokrywie."""
    w, h = 240, 100
    parts = [(KL.P([(16, 0), (224, 0), (240, 36), (0, 36)]), (40, 40, 46), dict(edge=2, shade=0.1)),
             (KL.R(0, 36, w, h), (24, 24, 28), dict(edge=2, shade=0.15)), (KL.R(10, 44, w - 10, h - 8), ZLOTO, dict(edge=1, kind="gladki"))]
    for x in range(18, w - 14, 9):
        parts.append((KL.R(x, 48, x + 4, h - 12), KL.sh(ZLOTO, 0.72)))
    parts.append((KL.R(w / 2 - 40, 60, w / 2 + 40, 82), (24, 24, 28), dict(edge=1)))
    if kokarda:
        parts += [(KL.R(214, 36, 226, h), CZERWIEN, dict(edge=1)), (KL.P([(212, 0), (222, 0), (232, 36), (220, 36)]), CZERWIEN, dict(edge=1))]
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        KL.napis(d, (w / 2, 71), "DGX-1", 16, ZLOTO, waga=900)
        for i, (linia, n) in enumerate(zip(DEDYKACJA, znaki)):
            if n > 0:
                f = KL.font(11, 800)
                d.text((104 - f.getlength(linia) / 2, 2 + i * 12), linia[:n], fill=(246, 246, 240, 255), font=f)
        if podpis:
            d.text((126, 25), "— Jensen", fill=(246, 246, 240, 255), font=KL.font(9, 700))
    return KL.warstwa(im, rys)


@KL.klocek
def kokarda(seed=2205):
    """Czerwona kokarda (arkusz 70 × 44) z karteczką #1."""
    parts = [(KL.E(18, 20, 18, 14), CZERWIEN, dict(edge=2)), (KL.E(52, 20, 18, 14), CZERWIEN, dict(edge=2)),
             (KL.E(35, 22, 9, 9), KL.sh(CZERWIEN, 0.8), dict(edge=1)), (KL.P([(30, 26), (22, 44), (30, 40)]), CZERWIEN),
             (KL.P([(40, 26), (48, 44), (40, 40)]), CZERWIEN)]
    return KL.sklej(70, 44, parts, seed)


@KL.klocek
def karteczka_1(seed=2207):
    im = KL.sklej(34, 24, [(KL.R(0, 0, 34, 24), (250, 246, 232), dict(edge=1, kind="gladki"))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (17, 12), "#1", 14, (30, 30, 36), waga=900))


@KL.klocek
def szyld(seed=2209):
    """Szyld OPENAI z białych liter na czarnej listwie (arkusz 260 × 54)."""
    im = KL.sklej(260, 54, [(KL.R(0, 0, 260, 54), (28, 28, 32), dict(edge=2))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (130, 27), "OPENAI", 30, (246, 246, 240), waga=900))


@KL.klocek
def karta_alexnet(seed=2211):
    """Karta ALEXNET 15% z tablicy wyników we Florencji (arkusz 120 × 50), przypięta pinezką."""
    im = KL.sklej(120, 50, [(KL.R(0, 0, 120, 50), (30, 30, 36), dict(edge=2)), (KL.E(60, 4, 5, 5), (220, 60, 50))], seed)
    return KL.warstwa(im, lambda d: (KL.napis(d, (60, 20), "ALEXNET", 18, (246, 244, 232), waga=900),
                                     KL.napis(d, (60, 39), "15%", 14, (130, 220, 120), waga=900)))


def scena(st, w, t, otwarcie=0.0, karta_jar=0.0, rok=2016):
    """Loft: drzwi (otwarcie 0..1), okno na miasto, tablica, korek z kartą ALEXNET (karta_jar — poświata), szyld, rośliny,
    niski dębowy stół (2016); w listopadzie 2022 za oknem zmierzch, na tablicy GPT, bez niskiego stołu."""
    pora = "zmierzch" if rok >= 2022 else "dzien"
    W.drzwi(st, DRZWI, KL.drzwi(DRZWI[2] - DRZWI[0], DRZWI[3] - DRZWI[1], (60, 62, 66), styl="metal", seed=2213),
            KL.widok(320, 360, "ulica", pora, seed=2215), otwarcie=otwarcie)
    W.okno(st, OKNO, KL.okno(OKNO[2] - OKNO[0], OKNO[3] - OKNO[1], (40, 40, 44), szpr=(4, 3)),
           KL.widok(500, 440, "miasto", pora, seed=2217, akcent=(250, 230, 170)))
    W.sciana(st, _sciana())
    W.podloga(st, KL.podloga(2400, 170, "deski", DAB, KL.sh(DAB, 0.88), seed=2219))
    x0, y0, x1, y1 = TABLICA
    notatki = (("max E[R]", 0.5, 0.22, 22, (40, 60, 120)), ("NEURAL NETS", 0.5, 0.48, 18, (40, 110, 60)),
               ("NEED GPUs!", 0.5, 0.76, 20, (190, 44, 40)))
    if rok >= 2022:
        notatki = (("GPT-3.5", 0.5, 0.22, 22, (40, 60, 120)), ("CHAT DEMO", 0.5, 0.48, 18, (40, 110, 60)),
                   ("SHIP IT!", 0.5, 0.76, 20, (190, 44, 40)))
    W.deko(st, "tablica notatek", KL.tablica(x1 - x0, y1 - y0, "biala", rama_kol=(150, 150, 156), notatki=notatki, seed=2221), (x0 + x1) / 2, y0,
           w=x1 - x0)
    x0, y0, x1, y1 = KOREK
    W.deko(st, "tablica korkowa", KL.tablica(x1 - x0, y1 - y0, "korek", rama_kol=(120, 90, 60), seed=2223), (x0 + x1) / 2, y0, w=x1 - x0)
    for i, (x, y, r) in enumerate(((1010, 222, -4), (1100, 218, 3), (1095, 300, 2))):
        W.deko(st, f"kartka na korku {i}", KL.plakat(70, 56, (246, 244, 236), "", motyw="brak", seed=2225 + i), x, y, h=56,
               p=W.P_DEKO + 0.002, rot=r)
    W.deko(st, "karta ALEXNET", karta_alexnet(), KARTA[0], KARTA[1] - 25, h=50, p=W.P_DEKO + 0.003, rot=-3)
    if karta_jar > 0:
        st.put(W.J.glow(), KARTA[0], KARTA[1], W.P_DEKO + 0.004, w=230, anchor=(0.5, 0.5), mode="add", alpha=0.8 * karta_jar, shadow=None,
               tint=(0.6, 1.0, 0.55))
    W.deko(st, "szyld OPENAI", szyld(), 795, 116, w=230)
    for x, h in ((230, 190), (1220, 230)):
        W.deko(st, f"roślina {x}", KL.roslina(h, donica=(70, 70, 76), liscie=ZIELEN, rodzaj="fikus", seed=2229 + x), x, W.STOPY - h, h=h)
    for x in (440, 860):
        W.lampa(st, t, x, KL.lampa("stozek", (40, 40, 44)), h=56, y=-14, seed=2231 + x, swiatlo_=(1.0, 0.9, 0.7),
                alpha=0.3 if rok >= 2022 else 0.2, w_swiatla=480)
    if rok < 2022:
        W.mebel(st, t, "dębowy stół", "o16_stol", KL.stol(460, 180, blat=DAB, nogi=(40, 40, 44), styl="proste", seed=2233), STOL_X, STOL_H,
                rzad="przod")
    W.rampa(st)


def dgx_na_stole(st, t, znaki=(0, 0), podpis=False, blysk=0.0):
    """DGX-1 stoi na stole (dno na blacie), kokarda z karteczką #1 na pokrywie; blysk — złota poświata."""
    fu = 0.5 + (DGX_X - STOL_X) / 383
    W.na_meblu(st, t, "DGX-1", dgx_skrzynia(znaki, podpis), "dębowy stół", fu, DGX_H)
    p = K.uk(st, t).obiekty["DGX-1"]["p"]
    st.put(KL.spr("kokarda", kokarda()), DGX_X + 86, BLAT_Y - DGX_H + 6, p + 0.001, h=26, anchor=(0.5, 0.7), shadow=(1, 2, 2, 0.3))
    if blysk > 0:
        st.put(W.J.glow(), DGX_X, BLAT_Y - DGX_H / 2, p + 0.002, w=420, anchor=(0.5, 0.5), mode="add", alpha=0.6 * blysk, shadow=None,
               tint=(1.0, 0.85, 0.45))


def s_dgx_niesie(st, w, t, T):
    """PP panorama: drzwi z lewej się otwierają; na „Jensen” wchodzi Jensen z DGX-1 z kokardą; na „first” karteczka #1
    podskakuje; na „DGX-1” stawia skrzynię na stole; na „OpenAI” rozkłada ręce: proszę bardzo."""
    t_je, t_fi, t_dg, t_op = sl("dgx_niesie", "Jensen"), sl("dgx_niesie", "first"), sl("dgx_niesie", "g"), sl("dgx_niesie", "OpenAI")
    A.kadr(st, t, T, "PP", na=(420, 400), do=(600, 400), ruch_="panorama", seed=113)
    otw = A.gladko(A.okno(t, t_je - 0.9, t_je - 0.3)) * (1 - A.gladko(A.okno(t, t_je + 1.2, t_je + 1.8)))
    scena(st, w, t, otwarcie=otw)
    ch = A.chod(t, (t_je - 0.5, -110), (t_dg - 0.5, X_JEN), krok=6, pochyl=3)
    t_pol0, t_pol1 = t_dg - 0.3, t_dg + 0.2  # stawia skrzynię
    niesie = lambda s: (s["bark_przod"][0] + 55 * s["flip"], s["bark_przod"][1] + 80)  # noqa: E731
    na_stole = (DGX_X - 60, BLAT_Y - DGX_H * 0.45)
    if t < t_pol1:
        q = A.gladko(A.okno(t, t_pol0, t_pol1))

        def pj(s, q=q):
            a = niesie(s)
            return a[0] + (na_stole[0] - a[0]) * q, a[1] + (na_stole[1] - a[1]) * q
        tj = lambda s: (s["bark_tyl"][0] + 40 * s["flip"], s["bark_tyl"][1] + 86)  # noqa: E731
    else:
        rozklada = A.gladko(A.okno(t, t_op - 0.3, t_op + 0.1))
        pj = A.siega(na_stole, t, -2, -1.9, t_pol1 + 0.1, t_pol1 + 0.5, kat0=8, luk=0) if rozklada <= 0 else 8 + 92 * rozklada
        tj = 8 + 72 * rozklada
    jen = K.lalka(st, t, "jensen", "jensen", flip=1, przod=pj, tyl=tj, mina=[(0.0, "neutral"), (t_dg + 0.3, "radosc")], **ch)
    if t < t_pol1 and jen is not None:
        hx, hy = jen["przod"]["dlon"]
        p = jen["p"] + 0.004
        st.put(KL.spr("DGX-1 w rękach", dgx_skrzynia()), hx + 60, hy, p, h=DGX_H, anchor=(0.5, 0.5), shadow=(3, 6, 6, 0.4))
        st.put(KL.spr("kokarda", kokarda()), hx + 146, hy - DGX_H / 2 + 6, p + 0.001, h=26, anchor=(0.5, 0.7), shadow=None)
        skok = A.puls(t, t_fi, 0.08, 0.1, 0.2)
        st.put(KL.spr("karteczka #1", karteczka_1()), hx + 160, hy - DGX_H / 2 + 14 - 10 * skok, p + 0.002, h=20, anchor=(0.5, 0.0),
               rot=8 - 20 * skok, shadow=None)
    else:
        dgx_na_stole(st, t)
        p = K.uk(st, t).obiekty["DGX-1"]["p"]
        st.put(KL.spr("karteczka #1", karteczka_1()), DGX_X + 100, BLAT_Y - DGX_H + 14, p + 0.002, h=20, anchor=(0.5, 0.0), rot=8, shadow=None)
    W.zawieszka_czas(st, t, "SAN FRANCISCO, 2016", t0=0.1, trwanie=1.8, x=430, y=86)
    W.swiatlo(st, w, t, dim=1.0, extra=(1.04, 1.0, 0.96))


def _karteczka_na_stole(st, t):
    p = K.uk(st, t).obiekty["DGX-1"]["p"]
    st.put(KL.spr("karteczka #1", karteczka_1()), DGX_X + 100, BLAT_Y - DGX_H + 14, p + 0.002, h=20, anchor=(0.5, 0.0), rot=8, shadow=None)


def s_dgx_ilya(st, w, t, T):
    """PŚ dojazd: z prawej podchodzi Ilya (zawieszka ILYA SUTSKEVER); na „Hinton's” uścisk dłoni z Jensenem nad DGX-1;
    na „bedroom win” na tablicy korkowej rozjaśnia się karta ALEXNET 15%."""
    t_il, t_hi, t_be = sl("dgx_ilya", "Ilya"), sl("dgx_ilya", "Hinton's"), sl("dgx_ilya", "bedroom")
    A.kadr(st, t, T, "PS", na=(720, 400), ruch_="dojazd", seed=114)
    scena(st, w, t, karta_jar=A.gladko(A.okno(t, t_be, t_be + 0.3)))
    dgx_na_stole(st, t)
    _karteczka_na_stole(st, t)
    uscisk = (640, 452)
    t_u0, t_u1 = t_hi - 0.2, t_be - 0.2
    trzes = 5 * math.sin((t - t_u0) * 18) * A.okno(t, t_u0 + 0.2, t_u0 + 0.3) * (1 - A.okno(t, t_u1 - 0.3, t_u1))
    cel = (uscisk[0], uscisk[1] + trzes)
    pj = A.siega(cel, t, t_u0 - 0.35, t_u0, t_u1, t_u1 + 0.35, kat0=8, luk=0)
    K.lalka(st, t, "jensen", "jensen", X_JEN, flip=1, przod=pj, tyl=8, mina=[(0.0, "radosc")])
    ch = A.chod(t, (0.0, 1250), (t_il + 0.3, X_ILYA), krok=6)
    pi = A.siega(cel, t, t_u0 - 0.35, t_u0, t_u1, t_u1 + 0.35, kat0=8, luk=0)
    K.lalka(st, t, "ilya", "ilya", flip=-1, przod=pi, tyl=8, mina=[(0.0, "neutral"), (t_il, "radosc")],
            kiwa=4 * A.puls(t, t_be, 0.1, 0.2, 0.2), **ch)
    W.podpis(st, t, "ILYA SUTSKEVER", 905, 432, t0=t_il, trwanie=2.0)  # pod tablicą, na wolnej cegle obok Ilyi
    W.swiatlo(st, w, t, dim=1.0, extra=(1.04, 1.0, 0.96))


def s_dgx_podpis(st, w, t, T):
    """Z na pokrywie: Jensen pochyla się nad DGX-1 i czarnym markerem pisze dedykację TO THE FUTURE OF / COMPUTING
    & HUMANITY, na „computing” podpis Jensen, złote pasy skrzyni rozbłyskują; Ilya patrzy."""
    t_si, t_co = sl("dgx_podpis", "signed"), sl("dgx_podpis", "computing")
    A.kadr(st, t, T, "Z", na=(700, 470), ruch_="dojazd", seed=115)  # oś w prawo: karta ALEXNET cała w kadrze do końca dojazdu
    scena(st, w, t, karta_jar=1.0)
    n1 = int(len(DEDYKACJA[0]) * A.okno(t, t_si, t_si + 1.0))
    n2 = int(len(DEDYKACJA[1]) * A.okno(t, t_si + 1.1, t_co - 0.1))
    podp = t >= t_co + 0.25
    dgx_na_stole(st, t, (n1, n2), podp, blysk=A.puls(t, t_co + 0.4, 0.1, 0.3, 0.5))
    _karteczka_na_stole(st, t)
    # dłoń z markerem jedzie za literami: punkt na pokrywie (arkusz 240 × 100 → kadr)
    k = DGX_H / 100.0

    def na_pokrywie(u, v):
        return DGX_X - 120 * k + u * k, BLAT_Y - DGX_H + v * k

    if t < t_si + 1.0:
        cel = na_pokrywie(40 + 130 * A.okno(t, t_si, t_si + 1.0), 12)
    elif t < t_co - 0.1:
        cel = na_pokrywie(26 + 160 * A.okno(t, t_si + 1.1, t_co - 0.1), 25)
    else:
        cel = na_pokrywie(150 + 40 * A.okno(t, t_co, t_co + 0.25), 30)
    pj = A.siega(cel, t, -2, -1.9, t_co + 0.5, t_co + 0.9, kat0=8, luk=0) if t > t_co + 0.5 else cel
    ch = A.chod(t, (0.0, X_JEN), (t_si - 0.1, 580))
    ch["lean"] = ch.get("lean", 0.0) + 7 * A.gladko(A.okno(t, 0.1, t_si)) * (1 - A.gladko(A.okno(t, t_co + 0.5, t_co + 0.9)))
    jen = K.lalka(st, t, "jensen", "jensen", flip=1, przod=pj, tyl=8, mina=[(0.0, "neutral"), (t_co + 0.4, "radosc")], **ch)
    if jen is not None and t < t_co + 1.2:
        W.w_dloni(st, t, "czarny marker", KL.sklej(14, 70, [(KL.R(2, 0, 12, 56), (30, 30, 34), dict(edge=1)),
                                                            (KL.P([(3, 56), (11, 56), (8, 70), (6, 70)]), (30, 30, 34))], 2235),
                  jen, (0.5, 0.95), 36, rot=-25, napis=False)
    K.lalka(st, t, "ilya", "ilya", X_ILYA, flip=-1, przod=8, tyl=8, mina=[(0.0, "radosc")], kiwa=3 * A.puls(t, t_co + 0.3, 0.1, 0.2, 0.2))
    W.swiatlo(st, w, t, dim=1.0, extra=(1.04, 1.0, 0.96))


# ---------- listopad 2022: chatgpt_start, chatgpt_100m (akt 5, D12) ----------
BIURKO_X, BIURKO_H = 800, 150
SZAFKA_X = 420
X_BAD, X_ILYA22 = 930, 1050
POWITANIE = "Hi! How can I help?"


@KL.klocek
def ekran_czat(n=0, users=0, seed=2241):
    """Okno czatu na monitorze (arkusz 244 × 140): pasek CHATGPT z licznikiem USERS (users 0 — bez licznika, 1..11 —
    od 1,000,000 do 100,000,000), dymki: 0 — puste okno, 1 — powitanie, więcej — kolejne pytania i odpowiedzi."""
    w, h = 244, 140
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (246, 246, 242), dict(kind="gladki", contrast=0.15)), (KL.R(0, 0, w, 24), (26, 30, 36))], seed)

    def rys(d):
        KL.napis(d, (10, 12), "CHATGPT", 12, (236, 240, 236), anchor="lm", waga=900)
        if users:
            v = 1_000_000 + (100_000_000 - 1_000_000) * (min(11, users) - 1) // 10
            KL.napis(d, (w - 8, 12), f"USERS {v:,}", 10, (140, 230, 150), anchor="rm", waga=800)
        y = 32
        for i in range(n):
            lewy = i % 2 == 0
            szer = 150 if i == 0 else 90 + 40 * ((i * 7) % 3)
            x0 = 8 if lewy else w - 8 - szer
            d.rounded_rectangle([x0, y, x0 + szer, y + 20], 8, fill=(222, 236, 226, 255) if lewy else (60, 140, 90, 255))
            if i == 0:
                KL.napis(d, (x0 + 8, y + 10), POWITANIE, 11, (30, 40, 36), anchor="lm", waga=700)
            else:
                for k in range(2):
                    d.line([(x0 + 8, y + 7 + 6 * k), (x0 + szer - 12 - 18 * k, y + 7 + 6 * k)], fill=(120, 130, 126, 255) if lewy else (220, 240, 226, 255),
                           width=2)
            y += 26
            if y > h - 24:
                break
    return KL.warstwa(im, rys)


@KL.klocek
def dymek(i=0, seed=2243):
    """Papierowy dymek czatu (arkusz 120 × 50) wylatujący z ekranu: biały albo zielony, dwie linijki tekstu."""
    kol = (246, 246, 240) if i % 2 == 0 else (90, 170, 110)
    parts = [(KL.P([(8, 0), (112, 0), (120, 8), (120, 34), (112, 42), (34, 42), (20, 50), (22, 42), (8, 42), (0, 34), (0, 8)]), kol, dict(edge=2))]
    for k in range(2):
        parts.append((KL.R(14, 12 + 12 * k, 100 - 20 * k, 17 + 12 * k), KL.sh(kol, 0.7)))
    return KL.sklej(120, 50, parts, seed)


@KL.klocek
def kalendarz(miesiac="DEC", seed=2245):
    """Kalendarz biurkowy z kartką miesiąca (arkusz 70 × 74)."""
    im = KL.sklej(70, 74, [(KL.P([(6, 74), (14, 0), (56, 0), (64, 74)]), (60, 62, 68), dict(edge=1)), (KL.R(10, 6, 60, 68), (250, 248, 240), dict(edge=1)),
                           (KL.R(10, 6, 60, 22), (196, 50, 44))], seed)
    return KL.warstwa(im, lambda d: (KL.napis(d, (35, 14), "2022" if miesiac == "DEC" else "2023", 10, (250, 246, 236), waga=900),
                                     KL.napis(d, (35, 46), miesiac, 20, (30, 30, 36), waga=900)))


@KL.klocek
def serwer_a100(seed=2247):
    """Serwer A100 pod biurkiem (arkusz 150 × 70): czarna obudowa, złoty front z kratką, napis A100."""
    parts = [(KL.R(0, 0, 150, 70), (26, 26, 30), dict(edge=2)), (KL.R(8, 8, 142, 62), ZLOTO, dict(edge=1, kind="gladki"))]
    for x in range(14, 140, 8):
        parts.append((KL.R(x, 12, x + 3, 58), KL.sh(ZLOTO, 0.72)))
    parts.append((KL.R(46, 24, 104, 46), (26, 26, 30), dict(edge=1)))
    im = KL.sklej(150, 70, parts, seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (75, 35), "A100", 13, ZLOTO, waga=900))


def scena22(st, w, t, znaki_jar=0.0, n=0, users=0, miesiac="DEC", diody=0.3, szafka=True):
    """Loft w listopadzie 2022: szafka pod oknem z podpisanym DGX-1 (znaki_jar — złota poświata dedykacji), biurko na
    metalowych nogach z monitorem (okno czatu), kalendarzem i klawiaturą, pod blatem serwer A100 (diody)."""
    scena(st, w, t, rok=2022)
    if szafka:  # w zbliżeniu na monitor (chatgpt_100m) szafka z DGX-1 jest daleko poza kadrem — nie stawiamy jej
        W.mebel(st, t, "szafka", "o22_szafka", KL.szafka(240, 200, kolor=(120, 86, 58), szuflady=2, seed=2249), SZAFKA_X, 150, rzad="przy_scianie")
        W.na_meblu(st, t, "DGX-1", dgx_skrzynia((len(DEDYKACJA[0]), len(DEDYKACJA[1])), True, kokarda=False), "szafka", 0.5, DGX_H)
    if znaki_jar > 0:
        p = K.uk(st, t).obiekty["DGX-1"]["p"]
        x, y = K.uk(st, t).powierzchnia("szafka", "blat", 0.5)
        st.put(W.J.glow(), x, y - DGX_H + 14, p + 0.002, w=300, anchor=(0.5, 0.5), mode="add", alpha=0.7 * znaki_jar, shadow=None,
               tint=(1.0, 0.85, 0.45))
    W.mebel(st, t, "biurko", "o22_biurko", KL.biurko(380, 170, (60, 62, 66), styl="metal", blat=DAB), BIURKO_X, BIURKO_H, rzad="przod")
    bx, by = K.uk(st, t).powierzchnia("biurko", "blat", 0.5)
    p_b = K.uk(st, t).obiekty["biurko"]["p"]
    W.rzecz(st, t, "serwer A100", serwer_a100(), BIURKO_X - 40, W.STOPY - 6, 56, p_b - 0.001)
    for k in range(4):
        st.put(W.J.glow(), BIURKO_X - 90 + 34 * k, W.STOPY - 34, p_b - 0.0005, w=26, anchor=(0.5, 0.5), mode="add",
               alpha=diody * (0.5 + 0.5 * math.sin(t * 9 + k)), shadow=None, tint=(0.4, 1.0, 0.5))
    mon = W.na_meblu(st, t, "monitor", KL.monitor(260, 200, obudowa=(36, 36, 40), ekran=(20, 24, 30), styl="lcd", seed=2251), "biurko", 0.42, 176)
    W.na_meblu(st, t, "klawiatura", W.klawiatura(170, 26, (54, 56, 60)), "biurko", 0.62, 16)
    W.na_meblu(st, t, "kalendarz", kalendarz(miesiac), "biurko", 0.1, 56)
    if n or users:
        W.ekran(st, ekran_czat(n, users), mon, KL.ekran_monitora(260, 200, "lcd"), mon.p + 0.001)
    x, y = mon(130, 74)
    st.put(W.J.glow(), x, y, mon.p + 0.002, w=300, anchor=(0.5, 0.5), mode="add", alpha=0.18 if n else 0.08, shadow=None, tint=(0.8, 0.95, 1.0))
    W.rampa(st)
    return mon


def s_chatgpt_start(st, w, t, T):
    """PP, jazda: listopad 2022, ten sam loft o zmierzchu; kamera od szafki z podpisanym DGX-1 jedzie w prawo do biurka;
    na „DGX-1” dedykacja na pokrywie rozbłyska złotem; na „launched” badaczka wciska klawisz, na monitorze otwiera się
    okno CHATGPT z powitaniem „Hi! How can I help?”; Ilya pochyla się do ekranu i kiwa głową; kamera doskakuje do ekranu."""
    t_dg, t_la = sl("chatgpt_start", "d"), sl("chatgpt_start", "launched")
    A.kadr(st, t, T, "PP", na=(560, 420), do=(800, 420), ruch_="panorama", od=0.0, przez=t_la - 0.2, seed=154)
    n = 1 if t >= t_la + 0.15 else 0
    mon = scena22(st, w, t, A.puls(t, t_dg, 0.12, 0.6, 0.6), n)
    kx, ky = K.uk(st, t).powierzchnia("biurko", "blat", 0.62)
    stuk = A.puls(t, t_la, 0.06, 0.06, 0.12)
    reka = A.siega((kx - 2, ky - 18 + 6 * stuk), t, 0.2, 0.7, kat0=8, luk=8) if t < t_la + 0.6 else (kx - 2, ky - 18)
    K.lalka(st, t, "badaczka", "badaczka", X_BAD, flip=-1, przod=reka, tyl=8, mina=[(0.0, "neutral"), (t_la + 0.3, "radosc")])
    ch = A.chod(t, (0.0, X_ILYA22 + 40), (1.0, X_ILYA22))
    ch["lean"] = ch.get("lean", 0.0) + 6 * A.gladko(A.okno(t, t_la + 0.3, t_la + 0.8))
    K.lalka(st, t, "ilya", "ilya", flip=-1, przod=8, tyl=8, mina=[(0.0, "neutral"), (t_la + 0.4, "radosc")],
            kiwa=4 * A.puls(t, t_la + 0.9, 0.1, 0.2, 0.2), **ch)
    W.podpis(st, t, "ILYA SUTSKEVER", X_ILYA22 + 200, 470, t0=t_la - 0.9, trwanie=1.4)  # schodzi przed najazdem na monitor (1.39)  # po prawej Ilyi, gdy kamera już stoi: nitki nie tną twarzy
    # ocena 16.12.2026: „szybsze najazdy w kluczowych momentach (premiera ChatGPT)” — gdy na monitorze otwiera się okno
    # CHATGPT, kamera doskakuje do ekranu (chatgpt_100m dalej jest detalem tego monitora)
    W.najazd(st, t, t_la + 0.9, mon(110, 160), mon.p, m=2.4, dl=0.3)
    W.zawieszka_czas(st, t, "SAN FRANCISCO, 2022", t0=0.1, trwanie=1.8, x=330, y=130)
    W.swiatlo(st, w, t, dim=0.96, extra=(1.04, 0.98, 0.94))


def s_chatgpt_100m(st, w, t, T):
    """D na monitorze: od pierwszej klatki w oknie czatu przybywa dymków; na „Nvidia chips” pod biurkiem pulsują diody
    serwera A100; na „hundred million” licznik USERS skacze od 1,000,000 do 100,000,000, kartka kalendarza przewraca
    się na JAN; na „fastest” dymki wylewają się z ekranu i zasypują kadr, kamera szarpie."""
    t_nv, t_hu, t_fa = (sl("chatgpt_100m", s) for s in ("Nvidia", "hundred", "fastest"))
    A.kadr(st, t, T, "D", na=(BIURKO_X - 20, 520), ruch_="dojazd", seed=155, wstrzas=[(t_fa, 7)],
           wejscie=(-110, -40, 0.9))  # szarp: kamera wpada na monitor w ruchu, dalej w prawo jak jazda z chatgpt_start
    n = min(6, 1 + int((t + 0.25) / 0.55))  # pierwszy nowy dymek już w 0,3 s
    users = 1 + int(10 * A.gladko(A.okno(t, t_hu - 0.4, t_hu + 0.8)))
    miesiac = "JAN" if t >= t_hu + 0.6 else "DEC"
    diody = 0.3 + 0.7 * A.gladko(A.okno(t, t_nv - 0.1, t_nv + 0.3))
    mon = scena22(st, w, t, 0.0, n, users, miesiac, diody, szafka=False)
    if t_hu + 0.4 <= t < t_hu + 0.8:  # kartka DEC przewraca się w górę
        q = A.okno(t, t_hu + 0.4, t_hu + 0.8)
        x, y = K.uk(st, t).powierzchnia("biurko", "blat", 0.1)
        st.put(KL.spr("kartka DEC", kalendarz("DEC")), x, y - 56, K.uk(st, t).obiekty["kalendarz"]["p"] + 0.001, h=56, anchor=(0.5, 0.0),
               sy=max(0.05, 1 - q), shadow=None)
    # badaczka i Ilya stoją tam, gdzie skończyło się chatgpt_start (ciąg): ona z dłonią przy klawiaturze, on pochylony
    kx, ky = K.uk(st, t).powierzchnia("biurko", "blat", 0.62)
    K.lalka(st, t, "badaczka", "badaczka", X_BAD, flip=-1, przod=(kx - 2, ky - 18), tyl=8,
            mina=[(0.0, "radosc"), (t_fa, "zdziwienie"), (t_fa + 0.8, "radosc")], kiwa=4 * A.puls(t, t_hu + 0.2, 0.1, 0.2, 0.2))
    K.lalka(st, t, "ilya", "ilya", X_ILYA22, flip=-1, przod=8, tyl=8, lean=6, mina=[(0.0, "radosc"), (t_fa, "zdziwienie")],
            kiwa=4 * A.puls(t, t_hu + 0.3, 0.1, 0.2, 0.2))
    if t >= t_fa - 0.1:  # dymki wylatują z ekranu w lewo, w górę i w dół (nie na twarze z prawej) i zostają w kadrze
        cx, cy = mon(130, 70)
        for i in range(18):
            t0 = t_fa - 0.1 + 0.06 * i
            if t < t0:
                continue
            q = A.ruch(A.okno(t, t0, t0 + 0.6), 0.0, 0.08)
            ang = math.radians(80 + (i * 137.5) % 200)  # 80°…280°: od góry przez lewo do dołu
            r = 150 + 170 * ((i * 37) % 10) / 10
            st.put(KL.spr(f"dymek {i % 4}", dymek(i % 4, seed=2261 + i % 4)), cx + math.cos(ang) * r * q, cy + math.sin(ang) * r * 0.62 * q,
                   W.P_TEKST - 0.01 + 0.0004 * i, h=24 + 26 * q, anchor=(0.5, 0.5), rot=(i % 5 - 2) * 6 * q, shadow=(2, 4, 4, 0.35))
    W.swiatlo(st, w, t, dim=0.96, extra=(1.04, 0.98, 0.94))
