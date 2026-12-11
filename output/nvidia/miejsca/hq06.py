"""Miejsce: laboratorium NVIDII, Santa Clara 2006 (PLAN_MIEJSC: hq06).

Paleta: srebro, limonka, grafit. Srebrne ścianki z panelami i limonkowym pasem, grafitowa boazeria i wykładzina,
z lewej biała tablica z notatkami CUDA, z prawej na ścianie wielki zegar MARGIN (zielone, żółte i czerwone pole).
Pośrodku stół z płytą G80 na podpórce (chip-bohater, w który Buck wkłada silniczek CUDA) i pudełkiem CUDA SOFTWARE;
z prawej stanowisko testowe z monitorem. Jensen (skórzana kurtka) i Buck stoją za stołem w cuda_pomysl; gracz
w słuchawkach przy stanowisku testowym w cuda_koszt.
Ujęcia: cuda_pomysl (Akt II/III), cuda_koszt (Akt III).
"""
import math

import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "hq06"
SREBRO, LIMONKA, GRAFIT = (198, 202, 208), (150, 208, 58), (58, 62, 70)
TABLICA = (110, 190, 410, 410)
ZEGAR = (1010, 250)  # środek osi wskazówki zegara MARGIN
ZEGAR_D = 190
STOL_X, STOL_H = 640, 150  # stół 415–865 przy ścianie (lalki stoją przed nim), blat na y 558
FU_PLYTA, FU_PUDLO = 0.40, 0.72
H_PLYTA, H_PUDLO = 130, 84
BIURKO_X, BIURKO_H = 1100, 150  # stanowisko testowe
X_BUCK, X_JEN, X_GRACZ = 450, 830, 960


def _sciana():
    return KL.sciana(W.SC_W, W.SC_H, SREBRO, wzor="panele", wzor_kolor=KL.sh(SREBRO, 0.9), gzyms=(-6, GRAFIT),
                     boazeria=(470, GRAFIT, "listwy"), cokol=(566, KL.sh(GRAFIT, 0.7)), x0=W.SC_X0, y0=W.SC_Y0, seed=1401)


@KL.klocek
def pas(seed=1403):
    """Limonkowy pas wzdłuż ściany nad boazerią (arkusz 2080 × 12)."""
    return KL.sklej(2080, 12, [(KL.R(0, 0, 2080, 12), LIMONKA, dict(kind="gladki", edge=1))], seed)


@KL.klocek
def plyta_g80(seed=1405):
    """Płyta G80 na podpórce (arkusz 260 × 180): zielone PCB, srebrny chip G80 (środek 70, 62), kości pamięci,
    złote styki PCIe na dole, dwie metalowe nóżki podpórki."""
    w, h = 260, 180
    pcb = (34, 108, 62)
    parts = [(KL.R(0, 0, w, 140), pcb, dict(edge=2)),
             (KL.R(36, 28, 104, 96), (176, 180, 188), dict(edge=2)), (KL.R(44, 36, 96, 88), (206, 210, 216), dict(kind="gladki", edge=1))]
    for i in range(4):  # kości pamięci w kolumnie i w rzędzie
        parts.append((KL.R(124 + i * 30, 22, 146 + i * 30, 40), (30, 30, 34), dict(edge=1)))
        parts.append((KL.R(124 + i * 30, 84, 146 + i * 30, 102), (30, 30, 34), dict(edge=1)))
    for i in range(6):  # kondensatory
        parts.append((KL.E(200 + (i % 3) * 16, 58 + (i // 3) * 16, 6, 6), (200, 170, 80), dict(edge=1)))
    for i in range(14):  # styki PCIe
        parts.append((KL.R(40 + i * 10, 118, 46 + i * 10, 136), (220, 180, 70)))
    parts += [(KL.R(40, 140, 52, 172), (150, 154, 162), dict(edge=1)), (KL.R(208, 140, 220, 172), (150, 154, 162), dict(edge=1)),
              (KL.R(20, 166, 240, 180), (120, 124, 132), dict(edge=1))]
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        KL.napis(d, (70, 62), "G80", 18, (60, 64, 72), waga=900)
        for y in (48, 76):  # ścieżki od chipu do pamięci
            d.line([(104, y), (124, y)], fill=(200, 190, 110, 160), width=2)
        KL.napis(d, (186, 126), "GEFORCE 8800", 9, (210, 236, 210), waga=800)
    return KL.warstwa(im, rys)


CHIP = (70, 62)  # środek chipu na arkuszu płyty


@KL.klocek
def silniczek(seed=1407):
    """Mały papierowy silniczek (arkusz 80 × 60): srebrny korpus, napis CUDA; koło zębate dokłada `zebatka`."""
    w, h = 80, 60
    parts = [(KL.R(4, 14, 76, 56), (190, 194, 200), dict(edge=2)), (KL.R(12, 4, 40, 16), (150, 154, 162), dict(edge=1)),
             (KL.R(0, 30, 6, 44), (120, 124, 132))]
    im = KL.sklej(w, h, parts, seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (40, 44), "CUDA", 16, (70, 130, 20), waga=900))


@KL.klocek
def zebatka(seed=1409):
    """Limonkowe koło zębate (arkusz 44 × 44) — kręci się w silniczku."""
    parts = [(KL.E(22, 22, 15, 15), LIMONKA, dict(edge=2))]
    for i in range(8):
        a = i * math.pi / 4
        cx, cy = 22 + 17 * math.cos(a), 22 + 17 * math.sin(a)
        parts.append((KL.E(cx, cy, 5, 5), LIMONKA, dict(edge=1)))
    parts.append((KL.E(22, 22, 5, 5), (60, 90, 30)))
    return KL.sklej(44, 44, parts, seed)


@KL.klocek
def pudlo_cuda(seed=1411):
    """Pudełko CUDA SOFTWARE (arkusz 100 × 120): grafit z limonką, płyta CD."""
    w, h = 100, 120
    parts = [(KL.R(0, 0, w, h), GRAFIT, dict(edge=2)), (KL.R(0, 0, w, 16), LIMONKA, dict(edge=1)),
             (KL.E(50, 72, 22, 22), (214, 218, 224), dict(edge=1)), (KL.E(50, 72, 6, 6), GRAFIT)]
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        KL.napis(d, (50, 32), "CUDA", 22, LIMONKA, waga=900)
        KL.napis(d, (50, 106), "SOFTWARE", 11, (230, 232, 236), waga=800)
    return KL.warstwa(im, rys)


@KL.klocek
def cenowka(seed=1413):
    """Cenówka $0 · FREE (arkusz 110 × 56): żółty papier, czerwony napis, dziurka na sznurek."""
    w, h = 110, 56
    parts = [(KL.P([(14, 0), (w, 0), (w, h), (14, h), (0, h / 2)]), (250, 226, 90), dict(edge=2)), (KL.E(12, h / 2, 4, 4), (90, 80, 40))]
    im = KL.sklej(w, h, parts, seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (62, h / 2), "$0 · FREE", 20, (196, 30, 30), waga=900))


@KL.klocek
def tarcza_margin(seed=1415):
    """Tarcza zegara MARGIN (arkusz 220 × 160): półkole z polami czerwonym, żółtym i zielonym, oś na (110, 112),
    napis MARGIN pod osią."""
    w, h = 220, 160
    cx, cy, r = 110, 112, 96
    parts = [(KL.R(0, 0, w, h), (232, 234, 236), dict(edge=2))]
    pola = (((196, 40, 36), 180, 240), ((236, 196, 60), 240, 300), (LIMONKA, 300, 360))
    for kol, a0, a1 in pola:
        pts = [(cx, cy)] + [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in range(a0, a1 + 1, 4)]
        parts.append((KL.P(pts), kol, dict(edge=1)))
    parts.append((KL.P([(cx, cy)] + [(cx + 58 * math.cos(math.radians(a)), cy + 58 * math.sin(math.radians(a))) for a in range(180, 361, 6)]),
                  (232, 234, 236)))
    im = KL.sklej(w, h, parts, seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (cx, 140), "MARGIN", 18, (50, 54, 62), waga=900))


@KL.klocek
def wskazowka(seed=1417):
    """Wskazówka zegara (arkusz 16 × 96), oś w dolnej części (0,5, 0,9)."""
    return KL.sklej(16, 96, [(KL.P([(8, 0), (15, 84), (8, 96), (1, 84)]), (40, 42, 48), dict(edge=1)), (KL.E(8, 86, 6, 6), (90, 94, 102))], seed)


@KL.klocek
def ekran_gry(seed=1419):
    """Gra na ekranie testowym (arkusz 160 × 100): niebo, góry, limonkowy pojazd."""
    w, h = 160, 100
    parts = [(KL.R(0, 0, w, h), (90, 140, 210), dict(kind="gladki")), (KL.P([(0, 70), (40, 40), (80, 66), (120, 30), (160, 62), (160, 100), (0, 100)]),
             (70, 110, 80)), (KL.R(60, 74, 100, 86), LIMONKA, dict(edge=1))]
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def pudlo_8800(seed=1421):
    """Pudełko karty GeForce 8800 (arkusz 120 × 90) z limonkową naklejką CUDA w rogu."""
    w, h = 120, 90
    parts = [(KL.R(0, 0, w, h), (40, 44, 50), dict(edge=2)), (KL.R(8, 30, 112, 70), (34, 108, 62), dict(edge=1)),
             (KL.E(98, 16, 16, 12), LIMONKA, dict(edge=1))]
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        KL.napis(d, (50, 16), "GEFORCE 8800", 11, (236, 238, 240), waga=900)
        KL.napis(d, (98, 16), "CUDA", 8, (30, 60, 10), waga=900)
    return KL.warstwa(im, rys)


def scena(st, w, t):
    """Laboratorium: ścianka z pasem, tablica, zegar MARGIN (bez wskazówki), stół z płytą i pudełkiem, stanowisko testowe.
    Zwraca geometrię płyty (chip: plyta(*CHIP))."""
    W.sciana(st, _sciana())
    W.deko(st, "pas", pas(), 640, 458, w=2080, cien=None)
    W.podloga(st, KL.podloga(2400, 170, "wykladzina", KL.sh(GRAFIT, 1.25), KL.sh(GRAFIT, 1.1), seed=1423))
    x0, y0, x1, y1 = TABLICA
    notatki = (("CUDA", 0.3, 0.2, 40, (110, 170, 30)), ("C → GPU", 0.72, 0.2, 22, (40, 60, 120)),
               ("128 CORES", 0.3, 0.55, 22, (40, 60, 120)), ("1000s THREADS", 0.66, 0.78, 18, (180, 40, 40)))
    W.deko(st, "tablica", KL.tablica(x1 - x0, y1 - y0, "biala", rama_kol=(170, 174, 180), notatki=notatki, seed=1425), (x0 + x1) / 2, y0,
           w=x1 - x0)
    W.deko(st, "plakat 8800", KL.plakat(120, 170, GRAFIT, "8800", motyw="pasy", akcent=LIMONKA, seed=1427), 560, 210, h=150, rot=2)
    W.deko(st, "zegar MARGIN", tarcza_margin(), ZEGAR[0], ZEGAR[1] - 112 * ZEGAR_D / 220, w=ZEGAR_D)
    for x in (340, 900):
        W.lampa(st, t, x, KL.lampa("jarzeniowka", (214, 216, 222)), h=56, y=-10, seed=1429 + x, swiatlo_=(0.94, 1.0, 0.92), alpha=0.2,
                w_swiatla=640)
    W.mebel(st, t, "stanowisko testowe", "hq_biurko", KL.biurko(300, 150, drewno=(150, 154, 162), styl="metal", seed=1431), BIURKO_X,
            BIURKO_H, rzad="przy_scianie")
    mon = W.na_meblu(st, t, "monitor testowy", KL.monitor(170, 150, obudowa=(50, 52, 58), styl="lcd", seed=1433), "stanowisko testowe", 0.62, 104)
    ex0, ey0, ex1, ey1 = KL.ekran_monitora(170, 150, "lcd")
    ex, ey = mon((ex0 + ex1) / 2, (ey0 + ey1) / 2)
    st.put(KL.spr("ekran gry", ekran_gry()), ex, ey, K.uk(st, t).obiekty["monitor testowy"]["p"] + 0.001, w=(ex1 - ex0) * mon.k,
           anchor=(0.5, 0.5), shadow=None)
    W.mebel(st, t, "stół z płytą", "hq_stol", KL.stol(540, 180, blat=(210, 212, 218), nogi=(90, 94, 102), styl="metal", seed=1435), STOL_X,
            STOL_H, rzad="przy_scianie")
    plyta = W.na_meblu(st, t, "płyta G80", plyta_g80(), "stół z płytą", FU_PLYTA, H_PLYTA)
    W.na_meblu(st, t, "pudełko CUDA SOFTWARE", pudlo_cuda(), "stół z płytą", FU_PUDLO, H_PUDLO)
    W.rampa(st)
    return plyta


def wskazowka_margin(st, t, kat):
    """Wskazówka zegara MARGIN: kat 0 — pionowo w górę, + w prawo (zielone pole), − w lewo (czerwone)."""
    st.put(KL.spr("wskazówka", wskazowka()), ZEGAR[0], ZEGAR[1], W.P_DEKO + 0.003, h=ZEGAR_D * 0.44, anchor=(0.5, 0.9), rot=kat,
           shadow=(2, 3, 3, 0.35))


def silnik_w_chipie(st, t, plyta, t_in, k=1.0):
    """Silniczek CUDA siedzi w chipie: koło zębate kręci się, chip i ścieżki świecą limonkowo."""
    cx, cy = plyta(*CHIP)
    p = K.uk(st, t).obiekty["płyta G80"]["p"] + 0.002
    jar = A.gladko(A.okno(t, t_in, t_in + 0.35)) * k
    st.put(W.J.glow(), cx, cy, p + 0.0005, w=190, anchor=(0.5, 0.5), mode="add", alpha=0.42 * jar, shadow=None, tint=(0.6, 1.0, 0.3))
    W.rzecz(st, t, "silniczek CUDA", silniczek(), cx, cy + 4, 40, p + 0.001, anchor=(0.5, 0.5))
    st.put(KL.spr("zębatka", zebatka()), cx - 7, cy - 4, p + 0.0012, h=24, anchor=(0.5, 0.5), rot=-(t - t_in) * 240, shadow=None)
    for dy in (-10, 6):  # ścieżki od chipu ku pamięci zapalają się kolejno
        x0, y = plyta(104, CHIP[1] + dy)
        x1, _ = plyta(124 + 4 * 30, CHIP[1] + dy)
        kk = A.gladko(A.okno(t, t_in + 0.1, t_in + 0.6))
        if kk > 0:
            st.line([(x0, y), (x0 + (x1 - x0) * kk, y)], p + 0.0013, width=3, color=(170, 240, 80), alpha=0.9 * k)


def s_cuda_pomysl(st, w, t, T):
    """PŚ najazd: SANTA CLARA, 2006; Buck i Jensen przed stołem z płytą G80; od pierwszej klatki Buck unosi silniczek
    CUDA i pokazuje go (kamera idzie za nim), na „inside” wkłada go w chip (chip zapala się limonkowo); na „free” Jensen przykleja cenówkę $0 · FREE na
    pudełko CUDA SOFTWARE."""
    t_sci, t_in, t_free = sl("cuda_pomysl", "science"), sl("cuda_pomysl", "inside"), sl("cuda_pomysl", "free")
    A.kadr(st, t, T, "PS", na=(640, 470), ruch_="dojazd", seed=101, wejscie=(-90, 30, 1.0))
    plyta = scena(st, w, t)
    wskazowka_margin(st, t, 52 + 3 * math.sin(t * 2.1))
    u = K.uk(st, t)
    chip = plyta(*CHIP)
    # Buck: trzyma silniczek nisko, na „science” unosi go przed sobą, na „inside” wkłada w chip
    nisko = lambda s: (s["bark_przod"][0] + 30, s["bark_przod"][1] + 80)  # noqa: E731
    pokaz = lambda s: (s["bark_przod"][0] + 56, s["bark_przod"][1] - 10)  # noqa: E731
    t_pok = min(t_sci, 0.0)  # unosi silniczek od pierwszej klatki
    if t < t_pok:
        pb = A.siega(nisko, t, -2, -1.9, kat0=8, luk=0)
    elif t < t_in - 0.35:
        pb = A.siega(pokaz, t, t_pok - 0.05, t_pok + 0.4, kat0=20, luk=0)
    elif t < t_in + 0.4:
        pb = A.siega(chip, t, t_in - 0.35, t_in, kat0=60, luk=0)
    else:
        pb = A.siega(chip, t, t_in - 1, t_in - 0.99, t_in + 0.4, t_in + 0.8, kat0=8, luk=0)
    bk = K.lalka(st, t, "buck", "buck", X_BUCK, flip=1, przod=pb, tyl=8, mina=[(0.0, "neutral"), (t_in + 0.1, "radosc")],
                 kiwa=-5 * A.puls(t, t_in + 0.1, 0.12, 0.3, 0.3))
    if t < t_in and bk is not None:
        W.w_dloni(st, t, "silniczek CUDA", silniczek(), bk, (0.5, 0.6), 44)
        hx, hy = bk["przod"]["dlon"]
        st.put(KL.spr("zębatka", zebatka()), hx - 8, hy - 14, bk["p"] + 0.0025, h=26, anchor=(0.5, 0.5),
               rot=-t * (60 + 300 * A.okno(t, t_sci, t_sci + 0.3)), shadow=None)
        if t >= t_sci:
            st.put(W.J.glow(), hx, hy - 8, bk["p"] + 0.003, w=110, anchor=(0.5, 0.5), mode="add",
                   alpha=0.3 * A.puls(t, t_sci, 0.1, 0.2, 0.3), shadow=None, tint=(0.6, 1.0, 0.3))
    if t >= t_in:
        silnik_w_chipie(st, t, plyta, t_in)
    # Jensen: patrzy, cieszy się, wyjmuje cenówkę i na „free” klei ją na pudełko
    pud = u.powierzchnia("stół z płytą", "blat", FU_PUDLO)
    cel_c = (pud[0], pud[1] - H_PUDLO * 0.4)
    t_c0 = t_free - 1.1
    if t < t_free + 0.05:
        pj = A.siega(lambda s: (s["bark_przod"][0] - 26, s["bark_przod"][1] + 40), t, t_c0, t_c0 + 0.3, kat0=8, luk=0) \
            if t < t_free - 0.45 else A.siega(cel_c, t, t_free - 0.45, t_free, kat0=40, luk=8)
    else:
        pj = A.siega(cel_c, t, t_free - 1, t_free - 0.99, t_free + 0.3, t_free + 0.7, kat0=8, luk=0)
    jen = K.lalka(st, t, "jensen", "jensen", X_JEN, flip=-1, przod=pj, tyl=8,
                  mina=[(0.0, "neutral"), (t_in + 0.15, "radosc")], kiwa=-6 * A.puls(t, t_free + 0.05, 0.1, 0.3, 0.3))
    if t_c0 + 0.1 <= t < t_free and jen is not None:
        k = A.gladko(A.okno(t, t_c0 + 0.1, t_c0 + 0.35))
        W.w_dloni(st, t, "cenówka $0 · FREE", cenowka(), jen, (0.06, 0.5), 12 + 32 * k)
    elif t >= t_free:
        W.rzecz(st, t, "cenówka $0 · FREE", cenowka(), cel_c[0], cel_c[1], 44, u.obiekty["pudełko CUDA SOFTWARE"]["p"] + 0.002,
                anchor=(0.5, 0.5), rot=-8)
        st.put(W.J.glow(), cel_c[0], cel_c[1], W.P_PRZOD + 0.01, w=140, anchor=(0.5, 0.5), mode="add",
               alpha=0.3 * A.puls(t, t_free, 0.05, 0.1, 0.4), shadow=None, tint=(1.0, 0.95, 0.5))
    W.zawieszka_czas(st, t, "SANTA CLARA, 2006", t0=0.15, trwanie=2.4, x=780, y=130)
    W.swiatlo(st, w, t, dim=1.0, extra=(1.0, 1.02, 0.98))


def s_cuda_koszt(st, w, t, T):
    """PP odjazd (kamera od pierwszej klatki odjeżdża od pudełka w dłoni gracza do zegara marży): gracz w słuchawkach przy stanowisku testowym z pudełkiem GeForce 8800 z naklejką CUDA; na „never
    requested” wzrusza ramionami („?”) i odkłada pudełko na biurko; na „margins” wskazówka MARGIN spada z zielonego
    pola na czerwone, na „bled” z czerwonego pola ściekają krople."""
    t_nev, t_mar, t_bled = sl("cuda_koszt", "never"), sl("cuda_koszt", "margins"), sl("cuda_koszt", "bled")
    A.kadr(st, t, T, "PP", na=(760, 420), ruch_="odjazd", seed=102, wstrzas=[(t_bled, 5)], wejscie=(140, 0, 1.0))
    plyta = scena(st, w, t)
    silnik_w_chipie(st, t, plyta, -5.0)
    u = K.uk(st, t)
    pud = u.powierzchnia("stół z płytą", "blat", FU_PUDLO)
    W.rzecz(st, t, "cenówka $0 · FREE", cenowka(), pud[0], pud[1] - H_PUDLO * 0.4, 44, u.obiekty["pudełko CUDA SOFTWARE"]["p"] + 0.002,
            anchor=(0.5, 0.5), rot=-8)
    # wskazówka: zielone (+52°) → spada na czerwone (−62°) z przestrzałem i drżeniem
    q = A.ruch(A.okno(t, t_mar, t_bled), 0.06, 0.1)
    wskazowka_margin(st, t, 52 - 114 * q + (1.5 * math.sin(t * 9) if t < t_mar else 0.0))
    # krople z czerwonego pola
    if t >= t_bled:
        p_k = W.P_DEKO + 0.004
        for i, (dx, t0) in enumerate(((-62, 0.0), (-48, 0.18), (-70, 0.36), (-56, 0.55))):
            dt = t - t_bled - t0
            if dt < 0:
                continue
            x = ZEGAR[0] + dx
            y0 = ZEGAR[1] + 4
            y = y0 + 40 * dt + 260 * dt * dt
            if y > W.POD_Y - 6:
                continue
            st.line([(x, y0), (x, min(y, y0 + 90))], p_k, width=6, color=(176, 30, 30), alpha=0.9)  # zaciek
            st.put(W.J.glow(), x, y, p_k + 0.0005, w=20, anchor=(0.5, 0.5), alpha=1.0, shadow=None, tint=(0.75, 0.1, 0.1))
    # gracz: trzyma pudełko, wzrusza ramionami, odkłada je na biurko stanowiska
    t_s0, t_s1 = t_nev, t_nev + 0.6  # wzruszenie
    t_o0, t_o1 = t_nev + 0.7, t_nev + 1.2  # odkłada
    odl = u.powierzchnia("stanowisko testowe", "blat", 0.2)
    trzyma = lambda s: (s["bark_przod"][0] + 54, s["bark_przod"][1] + 40)  # noqa: E731  pudełko przed piersią, z dala od twarzy
    if t < t_o0:
        pg = A.siega(trzyma, t, -2, -1.9, kat0=8, luk=0)
    elif t < t_o1 + 0.3:  # dłoń jedzie prosto od oczu w dół na blat (pudełko odsuwa się od twarzy)
        q = A.gladko(A.okno(t, t_o0, t_o1))

        def pg(s, q=q):
            x0, y0 = trzyma(s)
            return x0 + (odl[0] - x0) * q, y0 + (odl[1] - 4 - y0) * q
    else:
        pg = A.siega((odl[0], odl[1] - 4), t, t_o1 - 1, t_o1 - 0.99, t_o1 + 0.3, t_o1 + 0.7, kat0=8, luk=0)
    wz = A.puls(t, t_s0, 0.15, 0.3, 0.2)
    gr = K.lalka(st, t, "gracz", "gracz", X_GRACZ, flip=1, przod=pg, tyl=8 + 52 * wz, lift=4 * wz, kiwa=8 * wz,
                 mina=[(0.0, "neutral"), (t_s0, "zdziwienie"), (t_mar + 0.1, "neutral")])
    if t < t_o1 and gr is not None:
        W.w_dloni(st, t, "pudełko 8800", pudlo_8800(), gr, (0.1, 0.6), 80)
    elif t >= t_o1:
        W.na_meblu(st, t, "pudełko 8800", pudlo_8800(), "stanowisko testowe", 0.2, 80)
    W.okrzyk(st, t, "?", X_GRACZ - 10, 316, t_s0 + 0.1, trwanie=1.3, styl="bialy")  # nad włosami, nie na nich
    W.swiatlo(st, w, t, dim=1.0, extra=(1.0, 1.02, 0.98))
