"""Miejsce: salon tatuażu (PLAN_MIEJSC: tatuaz). Bez roku na ekranie (D5: data tatuażu niepewna w źródłach).

Paleta: czerń ścian, róż i turkus neonów, chrom, czarno-biała szachownica. Ciemne panele ze wzorami tatuaży („flash”)
na papierze, różowy neon TATTOO, turkusowa neonowa błyskawica, lampa na wysięgniku nad bordowym skórzanym fotelem (z boku),
wózek z tuszami, lada z prawej (na niej odkłada telefon Jensen).
Ujęcia: tatuaz_100 (PP: obietnica, NVDA $100, wzór logo, rękaw), tatuaz_placz (Z: igła, łzy, dorosłe dzieci).
"""
import math

import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "tatuaz"
CZERN, ROZ, TURKUS = (38, 34, 42), (255, 96, 178), (70, 226, 214)
CHROM, ZIELEN_NV = (190, 194, 202), (118, 185, 0)
LADA_X, LADA_W, LADA_H = 930, 320, 190  # lada przy ścianie: x 770..1090, blat y 518
FOTEL_X = 650  # czarny fotel z boku (przodem w lewo): oparcie za lalką, siedzisko i podnóżek przed nią
FOTEL_TYL0 = (600, 360)  # lewy górny róg arkusza oparcia (140 × 348) w kadrze
FOTEL_PRZOD0 = (480, 560)  # lewy górny róg arkusza siedziska z podnóżkiem (250 × 80)
SIEDZISKO_Y = 586
BUTY_X = (566, 496)  # buty jadą po podnóżku, kiedy siada
WOZEK_X, WOZEK_H = 520, 180  # wózek z tuszami między tatuażystą a fotelem
X_TAT, X_JEN0 = 452, 890
TEL_H = 76


def _sciana():
    return KL.sciana(W.SC_W, W.SC_H, CZERN, wzor="panele", wzor_kolor=KL.sh(CZERN, 0.78), gzyms=(-6, (20, 18, 22)),
                     cokol=(570, (20, 18, 22)), x0=W.SC_X0, y0=W.SC_Y0, seed=2301)


# ---------- klocki ----------
def _motyw(d, rodzaj, cx, cy, s, kol):
    """Prosty wzór tatuażu (flash) w środku (cx, cy), skala s."""
    ink = (30, 28, 32, 255)
    if rodzaj == "serce":
        d.ellipse([cx - 16 * s, cy - 14 * s, cx, cy + 2 * s], fill=kol + (255,), outline=ink, width=2)
        d.ellipse([cx, cy - 14 * s, cx + 16 * s, cy + 2 * s], fill=kol + (255,), outline=ink, width=2)
        d.polygon([(cx - 15 * s, cy - 2 * s), (cx + 15 * s, cy - 2 * s), (cx, cy + 18 * s)], fill=kol + (255,), outline=ink)
        d.rectangle([cx - 20 * s, cy - 4 * s, cx + 20 * s, cy + 3 * s], fill=(236, 220, 170, 255), outline=ink)
    elif rodzaj == "gwiazda":
        pts = [(cx + 18 * s * math.cos(math.radians(-90 + i * 36)) * (1 if i % 2 == 0 else 0.45),
                cy + 18 * s * math.sin(math.radians(-90 + i * 36)) * (1 if i % 2 == 0 else 0.45)) for i in range(10)]
        d.polygon(pts, fill=kol + (255,), outline=ink)
    elif rodzaj == "kotwica":
        d.line([(cx, cy - 16 * s), (cx, cy + 16 * s)], fill=ink, width=max(2, int(4 * s)))
        d.line([(cx - 10 * s, cy - 8 * s), (cx + 10 * s, cy - 8 * s)], fill=ink, width=max(2, int(3 * s)))
        d.arc([cx - 16 * s, cy - 2 * s, cx + 16 * s, cy + 18 * s], 20, 160, fill=kol + (255,), width=max(2, int(4 * s)))
        d.ellipse([cx - 4 * s, cy - 22 * s, cx + 4 * s, cy - 14 * s], outline=ink, width=2)
    elif rodzaj == "roza":
        for r, k in ((16, 1.0), (11, 0.82), (6, 0.66)):
            d.ellipse([cx - r * s, cy - r * s, cx + r * s, cy + r * s], fill=KL.sh(kol, k) + (255,), outline=ink, width=2)
        d.polygon([(cx - 18 * s, cy + 10 * s), (cx - 6 * s, cy + 14 * s), (cx - 16 * s, cy + 22 * s)], fill=(70, 140, 70, 255), outline=ink)
    else:  # jaskolka
        d.polygon([(cx - 20 * s, cy - 6 * s), (cx, cy), (cx + 20 * s, cy - 10 * s), (cx + 6 * s, cy + 6 * s), (cx + 16 * s, cy + 18 * s),
                   (cx - 2 * s, cy + 8 * s), (cx - 14 * s, cy + 14 * s)], fill=kol + (255,), outline=ink)


@KL.klocek
def flash(motywy=("serce", "gwiazda", "roza", "kotwica"), kolory=((214, 50, 60), (240, 190, 60), (210, 60, 90), (50, 110, 170)), seed=2303):
    """Arkusz wzorów tatuażu (120 × 150): kremowy papier, cztery wzory 2 × 2, pinezki."""
    w, h = 120, 150
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (240, 230, 206), dict(edge=1, kind="gladki")),
                         (KL.E(10, 8, 4, 4), (200, 60, 60)), (KL.E(w - 10, 8, 4, 4), (200, 60, 60))], seed)

    def rys(d):
        for i, (m, k) in enumerate(zip(motywy, kolory)):
            _motyw(d, m, 32 + 56 * (i % 2), 44 + 66 * (i // 2), 1.0, k)
    return KL.warstwa(im, rys)


@KL.klocek
def neon_napis(tekst="TATTOO", kolor=ROZ, seed=2305):
    """Neon z napisem (arkusz 330 × 96): czarna tablica, rurki — gruby kolorowy kontur z jasnym rdzeniem."""
    w, h = 330, 96
    im = KL.sklej(w, h, [(KL.R(6, 10, w - 6, h - 10), (24, 22, 26), dict(edge=2))], seed)

    def rys(d):
        f = KL.font(52, 900)
        tw = f.getlength(tekst)
        rdzen = tuple(min(255, int(c * 0.35 + 170)) for c in kolor)
        d.text((w / 2 - tw / 2, h / 2 - 32), tekst, fill=rdzen + (255,), font=f, stroke_width=4, stroke_fill=kolor + (255,))
    return KL.warstwa(im, rys)


@KL.klocek
def neon_blyskawica(kolor=TURKUS, seed=2307):
    """Neonowa błyskawica (arkusz 90 × 150): kontur rurki z jasnym rdzeniem."""
    w, h = 90, 150
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (0, 0, 0), dict(kind="gladki"))], seed)
    im.putalpha(0)
    pts = [(52, 6), (18, 80), (44, 80), (30, 144), (74, 60), (48, 60), (64, 6)]

    def rys(d):
        d.line(pts + [pts[0]], fill=kolor + (255,), width=9, joint="curve")
        d.line(pts + [pts[0]], fill=tuple(min(255, int(c * 0.35 + 170)) for c in kolor) + (255,), width=3, joint="curve")
    return KL.warstwa(im, rys)


@KL.klocek
def lampa_wysiegnik(seed=2309):
    """Lampa na ramieniu przy ścianie (arkusz 200 × 170): uchwyt na ścianie z prawej, dwa ramiona, okrągły klosz z lewej."""
    parts = [(KL.R(178, 0, 196, 46), CHROM, dict(edge=1)), (KL.L([(186, 22), (120, 60), (60, 92)], 8), CHROM),
             (KL.E(186, 22, 9, 9), KL.sh(CHROM, 0.8), dict(edge=1)), (KL.E(120, 60, 8, 8), KL.sh(CHROM, 0.8), dict(edge=1)),
             (KL.P([(20, 110), (100, 110), (86, 84), (34, 84)]), (36, 36, 40), dict(edge=2, shade=0.2)),
             (KL.E(60, 112, 40, 8), (250, 246, 226), dict(edge=1, kind="gladki"))]
    return KL.sklej(200, 170, parts, seed)


@KL.klocek
def _wozek(seed=2311):
    """Chromowany wózek z tuszami (arkusz 110 × 150): blat z buteleczkami, półka, kółka."""
    w, h = 110, 150
    parts = [(KL.R(0, 30, w, 40), CHROM, dict(edge=1)), (KL.R(4, 40, 10, h - 12), CHROM), (KL.R(w - 10, 40, w - 4, h - 12), CHROM),
             (KL.R(0, 104, w, 112), CHROM, dict(edge=1)), (KL.E(10, h - 7, 7, 7), (40, 40, 44)), (KL.E(w - 10, h - 7, 7, 7), (40, 40, 44)),
             (KL.R(14, 84, 96, 104), (70, 70, 76), dict(edge=1))]
    for i, k in enumerate(((210, 40, 50), (40, 40, 44), (60, 120, 200), (240, 190, 50), (70, 160, 80))):
        x = 10 + i * 19
        parts += [(KL.R(x, 8, x + 14, 30), k, dict(edge=1)), (KL.R(x + 4, 2, x + 10, 8), (30, 30, 32))]
    return KL.sklej(w, h, parts, seed)


def wozek():
    """Wózek z tuszami; powierzchnia: blat."""
    return _wozek(), {"blat": (0, 110, 30)}


def _logo_nv(d, cx, cy, s, kol=ZIELEN_NV):
    """Wzór „oko w spirali” (zielone, jak znak firmy), rysowany kreską: łuki wokół źrenicy."""
    for r, a0, a1 in ((30, 200, 520), (21, 160, 470), (12, 120, 420)):
        d.arc([cx - r * s * 1.3, cy - r * s, cx + r * s * 1.3, cy + r * s], a0, a1, fill=kol + (255,), width=max(2, int(5 * s)))
    d.ellipse([cx - 5 * s, cy - 5 * s, cx + 5 * s, cy + 5 * s], fill=kol + (255,))


@KL.klocek
def kartka_logo(seed=2313):
    """Kartka ze wzorem tatuażu (arkusz 130 × 110): zielone oko w spirali na kremowym papierze."""
    im = KL.sklej(130, 110, [(KL.R(0, 0, 130, 110), (246, 240, 222), dict(edge=1, kind="gladki"))], seed)
    return KL.warstwa(im, lambda d: _logo_nv(d, 65, 55, 1.25))


@KL.klocek
def tatuaz_na_skorze(seed=2315):
    """Świeży tatuaż (arkusz 64 × 46): zielone oko w spirali, przezroczyste tło (kładzie się na przedramieniu)."""
    im = KL.sklej(64, 46, [(KL.R(0, 0, 64, 46), (0, 0, 0), dict(kind="gladki"))], seed)
    im.putalpha(0)
    return KL.warstwa(im, lambda d: _logo_nv(d, 32, 23, 0.62, (60, 150, 40)))


@KL.klocek
def maszynka(seed=2317):
    """Maszynka do tatuażu (arkusz 40 × 90): chwyt u dołu, dwie cewki, rama, igła na dole."""
    parts = [(KL.R(14, 0, 26, 18), (60, 60, 66), dict(edge=1)), (KL.E(12, 30, 9, 12), (180, 60, 60), dict(edge=1)),
             (KL.E(28, 30, 9, 12), (180, 60, 60), dict(edge=1)), (KL.R(8, 40, 32, 50), CHROM, dict(edge=1)),
             (KL.R(15, 50, 25, 80), (40, 40, 44), dict(edge=1)), (KL.L([(20, 80), (20, 90)], 2), (210, 212, 220))]
    return KL.sklej(40, 90, parts, seed)


@KL.klocek
def telefon_nvda(cena=68, zielony=0.0, seed=2319):
    """Smartfon (arkusz 90 × 160): NVDA, cena w dolarach, zielony wykres w górę; zielony — rozbłysk ekranu przy $100."""
    w, h = 90, 160
    tlo = tuple(int(16 + (40 - 16) * zielony) if i != 1 else int(20 + (90 - 20) * zielony) for i in range(3))
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (26, 26, 30), dict(edge=2)), (KL.R(6, 12, w - 6, h - 14), tlo, dict(kind="gladki"))], seed)

    def rys(d):
        KL.napis(d, (w / 2, 30), "NVDA", 18, (230, 232, 236), waga=900)
        KL.napis(d, (w / 2, 64), f"${int(cena)}", 30, (130, 240, 110), waga=900)
        pts = [(14 + i * 9, 132 - (i * 5 + (6 if i % 2 else 0)) * min(1.0, (cena - 40) / 60)) for i in range(8)]
        d.line(pts, fill=(130, 240, 110, 255), width=3)
    return KL.warstwa(im, rys)


SKORA_FOT = (132, 34, 50)  # bordowa skóra fotela: odcina się od czarnej ściany, gra z różowym neonem


@KL.klocek
def fotel_tyl(seed=2323):
    """Fotel tatuażysty z boku, część za lalką (arkusz 140 × 348): zagłówek na chromowanym trzpieniu, odchylone
    pikowane oparcie z jasną lamówką, chromowana kolumna i podstawa."""
    lam = KL.sh(SKORA_FOT, 1.5)
    parts = [(KL.R(20, 232, 120, 250), (30, 28, 32), dict(edge=1)), (KL.R(42, 246, 62, 330), CHROM, dict(edge=1)),
             (KL.E(52, 336, 64, 9), KL.sh(CHROM, 0.85), dict(edge=1)), (KL.R(96, 20, 102, 50), CHROM),
             (KL.P([(62, 52), (122, 44), (134, 236), (76, 238)]), lam, dict(edge=2)),
             (KL.P([(67, 57), (117, 50), (128, 231), (81, 233)]), SKORA_FOT, dict(edge=1, shade=0.2)),
             (KL.E(99, 16, 26, 14), lam, dict(edge=2)), (KL.E(99, 16, 22, 11), SKORA_FOT, dict(edge=1, shade=0.2))]
    im = KL.sklej(140, 348, parts, seed)

    def rys(d):
        for v in (100, 150, 196):
            x0, x1 = 70 + (v - 57) * 0.08, 120 + (v - 50) * 0.06
            d.line([(x0, v), (x1, v - 6)], fill=KL.sh(SKORA_FOT, 0.6) + (230,), width=2)
    return KL.warstwa(im, rys)


@KL.klocek
def fotel_przod(seed=2325):
    """Siedzisko z podnóżkiem opadającym w lewo (arkusz 250 × 80) — przed lalką, zasłania biodra siedzącego."""
    lam = KL.sh(SKORA_FOT, 1.5)
    parts = [(KL.P([(112, 16), (10, 38), (10, 70), (112, 48)]), lam, dict(edge=2)),
             (KL.P([(110, 21), (14, 42), (14, 65), (110, 43)]), SKORA_FOT, dict(edge=1, shade=0.2)),
             (KL.R(108, 12, 248, 48), lam, dict(edge=2)), (KL.R(112, 16, 244, 44), SKORA_FOT, dict(edge=1, shade=0.2)),
             (KL.R(150, 48, 170, 64), CHROM)]
    return KL.sklej(250, 80, parts, seed)


@KL.klocek
def buty(kolor=(42, 34, 30), seed=2327):
    """Dwa buty czubkami w górę (arkusz 34 × 40) — nogi na podnóżku."""
    parts = [(KL.P([(4, 40), (2, 10), (8, 0), (14, 4), (16, 40)]), kolor, dict(edge=1)),
             (KL.P([(16, 40), (16, 14), (22, 4), (28, 8), (30, 40)]), KL.sh(kolor, 1.2), dict(edge=1))]
    return KL.sklej(34, 40, parts, seed)


def fotel(st, t, siedzi=0.0):
    """Fotel: oparcie za lalkami, siedzisko z podnóżkiem przed nimi; siedzi (0..1) — buty jadą po podnóżku."""
    W.rzecz(st, t, "fotel — oparcie", fotel_tyl(), FOTEL_TYL0[0], FOTEL_TYL0[1], 348, W.P_LALKI - 0.04, anchor=(0.0, 0.0))
    p = W.P_LALKI + 0.012
    W.rzecz(st, t, "fotel — siedzisko", fotel_przod(), FOTEL_PRZOD0[0], FOTEL_PRZOD0[1], 80, p, anchor=(0.0, 0.0))
    if siedzi > 0:
        bx = BUTY_X[0] + (BUTY_X[1] - BUTY_X[0]) * siedzi
        by = FOTEL_PRZOD0[1] + 22 + (40 - 22) * (1 - (bx - 492) / 100)
        W.rzecz(st, t, "buty Jensena", buty(), bx, by + 4, 30, p + 0.001, anchor=(0.5, 1.0), rot=-12)


# ---------- dekoracja ----------
def neon_zapala(t):
    """Neon TATTOO zapala się z dwoma mrugnięciami w pierwszych 0,5 s ujęcia (0 — zgaszony, 1 — świeci)."""
    if t >= 0.5:
        return 1.0
    return 1.0 if (0.04 <= t < 0.12 or 0.2 <= t < 0.26 or t >= 0.34) else 0.0


def scena(st, w, t, siedzi=0.0, swiatlo_lampy=1.0, neon=1.0):
    """Salon: czarne panele, flash na ścianach, neony, lampa na wysięgniku, wózek z tuszami, fotel, lada."""
    W.sciana(st, _sciana())
    W.podloga(st, KL.podloga(2400, 170, "szachownica", (232, 228, 220), (34, 32, 38), seed=2321))
    plansze = (((150, 210, -3), ("serce", "jaskolka", "gwiazda", "roza")), ((290, 226, 2), ("kotwica", "roza", "serce", "gwiazda")),
               ((866, 236, -2), ("roza", "serce", "jaskolka", "kotwica")), ((1000, 222, 3), ("gwiazda", "kotwica", "roza", "serce")),
               ((1136, 240, -1), ("jaskolka", "gwiazda", "serce", "roza")))
    for i, ((x, y, r), mot) in enumerate(plansze):
        W.deko(st, f"flash {i}", flash(mot, seed=2331 + i), x, y, h=150, rot=r)
    migot = 0.9 + 0.1 * math.sin(t * 13.0) * math.sin(t * 3.1)
    W.deko(st, "neon TATTOO", neon_napis() if neon >= 1 else neon_napis(kolor=(110, 50, 84)), 560, 70, w=300, rim=0,
           cien=(2, 6, 6, 0.5))  # zgaszony: ciemne rurki
    st.put(W.J.glow(), 560, 113, W.P_DEKO + 0.006, w=620, anchor=(0.5, 0.5), mode="add", alpha=(0.06 + 0.36 * neon) * migot, shadow=None,
           tint=(1.0, 0.42, 0.72))
    W.deko(st, "neon błyskawica", neon_blyskawica(), 1214, 410, h=130, rim=0, cien=None)
    st.put(W.J.glow(), 1214, 475, W.P_DEKO + 0.006, w=300, anchor=(0.5, 0.5), mode="add", alpha=0.08 + 0.28 * neon, shadow=None,
           tint=(0.3, 1.0, 0.94))
    W.deko(st, "lampa na wysięgniku", lampa_wysiegnik(), 700, 250, w=200, cien=(2, 6, 6, 0.4))
    if swiatlo_lampy > 0:
        st.put(W.J.glow(), 640, 440, W.P_DEKO + 0.007, w=520, anchor=(0.5, 0.5), mode="add", alpha=0.3 * swiatlo_lampy, shadow=None,
               tint=(1.0, 0.95, 0.82))
    fotel(st, t, siedzi)
    W.mebel(st, t, "wózek z tuszami", "tt_wozek", wozek(), WOZEK_X, WOZEK_H, rzad="przy_scianie", glebia=-1.0)
    W.mebel(st, t, "lada", "tt_lada", KL.lada(LADA_W, LADA_H, front=(30, 28, 34), blat=(214, 210, 204), chrom=CHROM, seed=2325),
            LADA_X, LADA_H, rzad="przy_scianie", glebia=-2.0)
    W.rampa(st)


BLAT_WOZKA = W.STOPY - WOZEK_H + WOZEK_H * 30 / 150
KARTKA_NA_WOZKU = (WOZEK_X - 18, BLAT_WOZKA)
MASZYNKA_NA_WOZKU = (WOZEK_X + 12, BLAT_WOZKA)
TEL_NA_LADZIE = (800, W.STOPY - LADA_H)


def kartka_na_wozku(st, t):
    W.rzecz(st, t, "kartka z logo", kartka_logo(), KARTKA_NA_WOZKU[0], KARTKA_NA_WOZKU[1] + 2, 44, W.P_LALKI - 0.06, rot=-8)


def maszynka_na_wozku(st, t):
    W.rzecz(st, t, "maszynka", maszynka(), MASZYNKA_NA_WOZKU[0], MASZYNKA_NA_WOZKU[1] + 2, 40, W.P_LALKI - 0.06, rot=80,
            anchor=(0.5, 0.5))


@KL.klocek
def telefon_lezy(seed=2321):
    """Telefon leżący płasko na ladzie, widziany z boku (arkusz 86 × 8): ciemny korpus z jasną krawędzią szybki.
    Wcześniej leżał tu arkusz ekranu NVDA $100 ściśnięty do 14 px — w kadrze był czarnym strzępem z kreskami
    (ocena próbki 17.12, cz. 3 1:02–1:03: „malutki czarny artefakt, resztka ekranu NVDA $100”)."""
    return KL.sklej(86, 8, [(KL.R(0, 1, 86, 8), (30, 30, 34), dict(kind="gladki", edge=1)), (KL.R(3, 0, 83, 2), (120, 124, 132), dict(kind="gladki"))],
                    seed)


def telefon_na_ladzie(st, t):
    W.rzecz(st, t, "telefon", telefon_lezy(), TEL_NA_LADZIE[0], TEL_NA_LADZIE[1] + 2, 6, W.P_LALKI - 0.05, rot=0,
            anchor=(0.5, 1.0))


def _przedramie(s, kat):
    """Łokieć i dłoń przedniej ręki opuszczonej/uniesionej pod kątem `kat` (jak w uklad.py) — dla tylnej dłoni, która
    liczy się przed przednią."""
    L1, L2 = s["L"]
    fl, rot = s["flip"], s["rot"]
    bx, by = s["bark_przod"]
    r1 = rot - fl * kat
    r2 = r1 - fl * 6
    e = (bx - L1 * math.sin(math.radians(r1)), by + L1 * math.cos(math.radians(r1)))
    return e, (e[0] - L2 * math.sin(math.radians(r2)), e[1] + L2 * math.cos(math.radians(r2)))


def siada(key, t, t0, dl=0.3):
    """Lalka siada w fotelu (odwrotność W.wstaje): przed t0 stoi."""
    k = 1.0 - A.gladko(A.okno(t, t0, t0 + dl))
    ys = W.y_siedzi(key, 312, SIEDZISKO_Y)
    return dict(y=ys + (W.STOPY - ys) * k, siedzi=k < 0.5)


def s_tatuaz_100(st, w, t, T):
    """PP dojazd: Jensen przy ladzie z telefonem; na „promised” dłoń jak do przysięgi; na „stock” licznik NVDA rośnie,
    na „hundred” $100 i zielony okrzyk; odkłada telefon na ladę; na „logo” tatuażysta unosi kartkę ze wzorem; na
    „tattooed” Jensen kiwa głową, podwija rękaw i rusza do fotela; tatuażysta odkłada kartkę i bierze maszynkę."""
    t_pr, t_st, t_hu, t_lo, t_ta = (sl("tatuaz_100", s) for s in ("promised", "stock", "hundred", "logo", "tattooed"))
    A.kadr(st, t, T, "PP", na=(690, 400), ruch_="dojazd", seed=116)
    # Jensen: telefon w dłoni z przodu, potem na ladę; rękaw; przejście do fotela i siadanie
    t_odl0, t_odl1 = t_hu + 0.5, t_hu + 1.0  # odkłada telefon
    t_rek = t_ta + 0.35  # podwija rękaw (zamiana stroju, gdy dłoń przechodzi po przedramieniu)
    t_id0, t_id1 = t_ta + 0.75, t_ta + 1.65  # rusza do fotela (cięcie z elipsą na tatuaz_placz: siada już poza ujęciem)
    t_sia = t_id1 + 0.05
    scena(st, w, t, siedzi=A.gladko(A.okno(t, t_sia + 0.15, t_sia + 0.5)), neon=neon_zapala(t))
    key = "jensen_rekaw" if t >= t_rek else "jensen"
    przed = lambda s: (s["bark_przod"][0] + 56 * s["flip"], s["bark_przod"][1] + 30)  # noqa: E731
    if t < t_odl0:
        pj = przed
    elif t < t_odl1 + 0.3:
        q = A.gladko(A.okno(t, t_odl0, t_odl1))

        def pj(s, q=q):
            a = przed(s)
            b = (TEL_NA_LADZIE[0] + 2, TEL_NA_LADZIE[1] - 4)
            return a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q
    else:
        wyc = A.gladko(A.okno(t, t_ta + 0.05, t_ta + 0.25)) * (1 - A.gladko(A.okno(t, t_ta + 0.6, t_ta + 0.8)))
        pj = 8 + 62 * wyc
    kat_przod = pj if isinstance(pj, (int, float)) else 8.0
    # dłoń tylna: przysięga, potem przesuwa się po przedramieniu (podwija rękaw)
    if t < t_ta:
        tj = 8 + 142 * A.gladko(A.okno(t, t_pr - 0.1, t_pr + 0.2)) * (1 - A.gladko(A.okno(t, t_st - 0.1, t_st + 0.2)))
    else:
        r = A.gladko(A.okno(t, t_ta + 0.15, t_ta + 0.6))
        prow = A.okno(t, t_ta + 0.2, t_ta + 0.55)

        def tj(s, r=r, prow=prow):
            if r <= 0:
                return s["bark_tyl"][0] + 6 * s["flip"], s["bark_tyl"][1] + 100
            lo, dl = _przedramie(s, kat_przod)
            c = (dl[0] + (lo[0] - dl[0]) * prow, dl[1] + (lo[1] - dl[1]) * prow - 6)
            spocz = (s["bark_tyl"][0] + 6 * s["flip"], s["bark_tyl"][1] + 100)
            k = r * (1 - A.gladko(A.okno(t, t_ta + 0.6, t_ta + 0.8)))
            return spocz[0] + (c[0] - spocz[0]) * k, spocz[1] + (c[1] - spocz[1]) * k
    ch = A.chod(t, (0.0, X_JEN0), (t_id0, X_JEN0), (t_id1, FOTEL_X), krok=6)
    if t >= t_sia:
        ch = dict(x=FOTEL_X, **siada(key, t, t_sia))
    mina = [(0.0, "neutral"), (t_hu, "radosc")]
    jen = K.lalka(st, t, "jensen", key, flip=-1, przod=pj, tyl=tj, mina=mina,
                  kiwa=6 * A.puls(t, t_hu, 0.1, 0.25, 0.25) + 5 * A.puls(t, t_ta, 0.1, 0.2, 0.25), **ch)
    cena = 68 + 32 * A.gladko(A.okno(t, t_st - 0.2, t_hu))
    if t < t_odl1:
        if jen is not None:
            W.w_dloni(st, t, "telefon", telefon_nvda(int(cena), A.puls(t, t_hu, 0.05, 0.4, 0.4)), jen, (0.5, 0.75), TEL_H, rot=0)
    else:
        telefon_na_ladzie(st, t)
    if jen is not None and t < t_odl0:
        hx, hy = jen["przod"]["dlon"]
        W.okrzyk(st, t, "$100!", hx - 70, hy - 140, t0=t_hu, trwanie=1.6, styl="zielony")
    # tatuażysta: kartka ze wzorem; na „logo” unosi ją; potem odkłada na wózek i bierze maszynkę
    t_ok0, t_ok1 = t_ta + 0.7, t_ta + 1.1  # kartka na wózek
    t_mb0, t_mb1 = t_ta + 1.3, t_ta + 1.7  # bierze maszynkę
    pokaz = A.gladko(A.okno(t, t_lo - 0.25, t_lo + 0.1))
    trzyma = lambda s: (s["bark_przod"][0] + 40 * s["flip"], s["bark_przod"][1] + 90)  # noqa: E731
    unosi = lambda s: (s["bark_przod"][0] + 88 * s["flip"], s["bark_przod"][1] - 20)  # noqa: E731
    if t < t_ok0 - 0.3:
        def pt(s, q=pokaz):
            a, b = trzyma(s), unosi(s)
            return a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q
    elif t < t_mb1:
        cel_k = (KARTKA_NA_WOZKU[0], KARTKA_NA_WOZKU[1] - 6)
        cel_m = (MASZYNKA_NA_WOZKU[0], MASZYNKA_NA_WOZKU[1] - 6)
        q = A.gladko(A.okno(t, t_ok0 - 0.3, t_ok0))
        if t < t_ok1:
            def pt(s, q=q):
                b = unosi(s)
                return b[0] + (cel_k[0] - b[0]) * q, b[1] + (cel_k[1] - b[1]) * q
        else:
            q2 = A.gladko(A.okno(t, t_ok1, t_mb0))
            pt = (cel_k[0] + (cel_m[0] - cel_k[0]) * q2, cel_k[1] + (cel_m[1] - cel_k[1]) * q2)
    else:
        q3 = A.gladko(A.okno(t, t_mb1, t_mb1 + 0.4))

        def pt(s, q=q3):
            a = (MASZYNKA_NA_WOZKU[0], MASZYNKA_NA_WOZKU[1] - 6)
            b = (s["bark_przod"][0] + 60 * s["flip"], s["bark_przod"][1] + 50)
            return a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q
    tat = K.lalka(st, t, "tatuażysta", "tatuazysta", X_TAT, flip=1, przod=pt, tyl=8,
                  mina=[(0.0, "neutral"), (t_lo, "radosc")], kiwa=4 * A.puls(t, t_ta + 0.2, 0.1, 0.2, 0.2))
    if t < t_ok1:
        if tat is not None:
            W.w_dloni(st, t, "kartka z logo", kartka_logo(), tat, (0.5, 0.9), 44 + 40 * pokaz * (1 - A.okno(t, t_ok0 - 0.3, t_ok0)))
            if pokaz > 0:
                hx, hy = tat["przod"]["dlon"]
                st.put(W.J.glow(), hx, hy - 40, tat["p"] + 0.003, w=220, anchor=(0.5, 0.5), mode="add",
                       alpha=0.4 * A.puls(t, t_lo, 0.1, 0.4, 0.5), shadow=None, tint=(0.6, 1.0, 0.4))
    else:
        kartka_na_wozku(st, t)
    if t < t_mb1:
        maszynka_na_wozku(st, t)
    elif tat is not None:
        W.w_dloni(st, t, "maszynka", maszynka(), tat, (0.5, 0.2), 40, rot=-60, napis=False)
    W.swiatlo(st, w, t, dim=0.7 + 0.22 * neon_zapala(t), extra=(1.04, 0.96, 1.04))


def s_tatuaz_placz(st, w, t, T):
    """Z, szarpnięcie: Jensen w fotelu z podwiniętym rękawem, ramię wyciągnięte; tatuażysta z maszynką; na „hit” igła
    dotyka przedramienia, tatuaż rośnie; na „cried” szybki najazd na płaczącą twarz (miną placz), fontanny łez, kamera szarpie, na „kids” wraca; na „kids” z prawej wchodzą
    dorosłe dzieci; na „control” unoszą dłonie, okrzyk CALM DOWN, DAD!"""
    t_hi, t_cr, t_ki, t_co = (sl("tatuaz_placz", s) for s in ("hit", "cried", "kids", "control"))
    A.kadr(st, t, T, "PS", na=(660, 430), do=(660, 460), typ_do="Z", ruch_="przejazd", od=0.0, przez=0.45, seed=117,
           wstrzas=[(t_cr, 9.0), (t_cr + 0.5, 5.0)])
    scena(st, w, t, siedzi=1.0)
    kartka_na_wozku(st, t)
    telefon_na_ladzie(st, t)
    key = "jensen_rekaw_o" if t >= t_cr else "jensen_rekaw"
    ys = W.y_siedzi(key, 312, SIEDZISKO_Y)
    wiercenie = 2.5 * math.sin(t * 9) * A.okno(t, t_cr, t_cr + 0.2) * (1 - A.okno(t, t_co + 0.6, t_co + 1.0))
    mina = [(0.0, "neutral"), (t_hi, "zdziwienie"), (t_cr, "placz")]  # placz: zaciśnięte oczy i łzy (ocena 16.12.2026)
    jen = K.lalka(st, t, "jensen", key, FOTEL_X, flip=-1, y=ys, siedzi=True, przod=62, tyl=8, mina=mina,
                  lean=wiercenie, kiwa=4 * A.puls(t, t_hi, 0.05, 0.15, 0.2))
    if jen is None:
        return
    pd = jen["przod"]
    lo, dl = pd["lokiec"], pd["dlon"]
    sx, sy = lo[0] + (dl[0] - lo[0]) * 0.45, lo[1] + (dl[1] - lo[1]) * 0.45
    kat = math.degrees(math.atan2(dl[1] - lo[1], dl[0] - lo[0]))
    rosnie = A.gladko(A.okno(t, t_hi, t_cr + 1.5))
    if rosnie > 0:
        st.put(KL.spr("tatuaż na ramieniu", tatuaz_na_skorze()), sx, sy - 1, jen["p"] + 0.003, h=15, anchor=(0.5, 0.5),
               rot=-(kat - 180), alpha=0.25 + 0.75 * rosnie, shadow=None)
    # tatuażysta: maszynka przy przedramieniu, igła dotyka na „hit”, drży, potem wraca na chwilę na „kids”
    dotyka = A.gladko(A.okno(t, t_hi - 0.35, t_hi)) * (1 - A.gladko(A.okno(t, t_ki, t_ki + 0.3)))
    drgi = 1.5 * math.sin(t * 60) * (dotyka > 0.9)
    gotowa = lambda s: (s["bark_przod"][0] + 60 * s["flip"], s["bark_przod"][1] + 50)  # noqa: E731

    def pt(s, q=dotyka):
        a = gotowa(s)
        b = (sx - 4, sy - 52 + drgi)
        return a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q
    tat = K.lalka(st, t, "tatuażysta", "tatuazysta", X_TAT + 6, flip=1, przod=pt, tyl=8,  # +6: igła sięga pochylonego Jensena
                  mina=[(0.0, "neutral"), (t_cr, "zdziwienie")])
    if tat is not None:
        W.w_dloni(st, t, "maszynka", maszynka(), tat, (0.5, 0.2), 40, rot=-60 + 30 * dotyka, napis=False)
    gx, gy = jen["punkt_g"](154, 123)
    W.SW.lzy(st, t, t_cr + 0.05, gx, gy, p=jen["p"] + 0.004)
    # ocena 16.12.2026: „mina Jensena przy tatuażu” — na „cried” szybki najazd na płaczącą twarz, na „kids” kamera
    # wraca do planu, żeby widać było wchodzące dzieci
    W.najazd(st, t, t_cr - 0.05, *W.twarz(jen), m=2.5, dl=0.25, t1=t_ki - 0.35, dl1=0.4)
    # dorosłe dzieci wchodzą z prawej
    for nazwa, key_d, x1, dt in (("córka", "corka", 840, 0.0), ("syn", "syn", 960, 0.25)):
        ch = A.chod(t, (t_ki - 0.6 + dt, 1440 + 120 * dt * 4), (t_ki + 0.6 + dt, x1), krok=6)
        uspokaja = A.gladko(A.okno(t, t_co - 0.25, t_co + 0.1))
        pat = 10 * math.sin((t - t_co) * 9) * (uspokaja > 0.99)
        K.lalka(st, t, nazwa, key_d, flip=-1, przod=8 + (52 + pat) * uspokaja, tyl=8 + (46 + pat) * uspokaja,
                mina=[(0.0, "zdziwienie"), (t_co, "neutral")], **ch)
    W.okrzyk(st, t, "CALM DOWN, DAD!", 900, 320, t0=t_co, trwanie=1.3, styl="neutral")
    W.swiatlo(st, w, t, dim=0.92, extra=(1.04, 0.96, 1.04))
