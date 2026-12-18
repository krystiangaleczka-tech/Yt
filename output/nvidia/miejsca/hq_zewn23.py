"""Miejsce: siedziba NVIDII w Santa Clara z zewnątrz, słoneczny dzień 2023 (PLAN_MIEJSC: hq_zewn23; akt 5, D12).

Paleta: błękit kalifornijskiego nieba i szkła, grafit dachu, zieleń NVIDII, beż chodnika. Długi niski budynek
z grubym grafitowym dachem (na jego czole zielone litery NVIDIA), cała ściana ze szkła w trójkątnej kratownicy, po
prawej szklane drzwi dwuskrzydłowe ze stalowym okienkiem wydawczym w lewym skrzydle, nad nimi tabliczka H100 WAITLIST
z licznikiem; za dachem palmy. Wzdłuż
chodnika kolejka kupców w garniturach z teczkami, pierwszy przy drzwiach (lalka kupca).
Ujęcie: kolejka_h100 (PO: kolejka rośnie, gazeta z żartem Muska przykleja się do szyby, z okienka wysuwa się jedno
pudełko H100).
"""
import math

import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "hq_zewn23"
PLENER = True  # plener (reguła różnorodności: kontrola_scenografii.py)
FX0, FY0, FW, FH = -420, 150, 2080, 454  # budynek: x -420…1660, dach od y 150, szkło do ziemi (y 604)
DACH = 46
SZKLO, RAMA, GRAFIT, ZIEL = (166, 196, 214), (64, 72, 80), (54, 58, 64), (118, 185, 0)
DRZWI = (950, 330, 1090, 604)  # szklane drzwi dwuskrzydłowe (wyższe od człowieka)
OKIENKO = (962, 436, 1004, 468)  # okienko wydawcze w lewym skrzydle (stalowa klapka zwija się w górę); pod nim półka
POLKA_Y = 472
TABLICZKA = (1020, 214)  # środek tabliczki H100 WAITLIST nad drzwiami (góra)
X_KUPIEC = 878
KOLEJKA = [X_KUPIEC - 80 * i for i in range(1, 9)]  # stoją od pierwszej klatki (798 … 238)
DOCHODZA = [(X_KUPIEC - 80 * (9 + j), 0.05 + 0.55 * j) for j in range(3)]  # (miejsce, chwila startu) — dołączają z lewej
SX_TLO = 0.72  # sylwetki kolejki węższe niż arkusz: szerokość ramion jak lalka kupca
GAZETA = (560, 268)  # gdzie gazeta przykleja się do szyby
BARWY = ((52, 56, 66), (70, 62, 58), (44, 58, 84), (82, 84, 88), (60, 70, 62), (96, 80, 70), (48, 48, 54), (74, 70, 92))


@KL.klocek
def budynek(seed=5401):
    """Budynek (arkusz FW × FH): grafitowy dach z cieniem pod okapem, szklana ściana w trójkątnej kratownicy (trójkąty
    w odcieniach błękitu — odbicia nieba), drzwi z ciemnego szkła z okienkiem, cokół."""
    w, h = FW, FH
    parts = [(KL.R(0, DACH, w, h), SZKLO, dict(kind="gladki", contrast=0.3))]
    rzad_h = (h - DACH - 16) / 3
    for r in range(3):
        y0, y1 = DACH + 10 + r * rzad_h, DACH + 10 + (r + 1) * rzad_h
        for k in range(-1, w // 140 + 2):
            x = k * 140 + (70 if r % 2 else 0)
            odc = 0.86 + 0.16 * ((k * 7 + r * 3) % 5) / 4
            parts.append((KL.P([(x, y0), (x + 140, y0), (x + 70, y1)]), KL.sh(SZKLO, odc)))
            parts.append((KL.P([(x + 70, y1), (x + 210, y1), (x + 140, y0)]), KL.sh(SZKLO, 1.08 - (odc - 0.86))))
    dx0, dy0, dx1, dy1 = (DRZWI[0] - FX0, DRZWI[1] - FY0, DRZWI[2] - FX0, DRZWI[3] - FY0)
    parts += [(KL.R(dx0, dy0, dx1, dy1), (112, 140, 158), dict(kind="gladki", contrast=0.4, edge=2)),
              (KL.P([(dx0 + 8, dy0 + 8), (dx0 + 40, dy0 + 8), (dx0 + 8, dy0 + 70)]), (150, 178, 196)),
              (KL.P([(dx1 - 40, dy0 + 8), (dx1 - 8, dy0 + 8), (dx1 - 8, dy0 + 50)]), (150, 178, 196)),
              (KL.R(0, h - 16, w, h), (90, 94, 100), dict(edge=1)),
              (KL.R(0, 0, w, DACH), GRAFIT, dict(edge=2, shade=0.15)), (KL.R(0, DACH, w, DACH + 10), (40, 42, 46))]
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        kol = RAMA + (255,)
        for r in range(4):
            y = DACH + 10 + r * rzad_h
            d.line([(0, y), (w, y)], fill=kol, width=5)
        for r in range(3):
            y0, y1 = DACH + 10 + r * rzad_h, DACH + 10 + (r + 1) * rzad_h
            for k in range(-1, w // 140 + 2):
                x = k * 140 + (70 if r % 2 else 0)
                d.line([(x, y0), (x + 70, y1), (x + 140, y0)], fill=kol, width=4)
        stal = (206, 210, 216, 255)
        d.rectangle([dx0, dy0, dx1, dy1], outline=stal, width=7)
        xm = (dx0 + dx1) / 2
        d.line([(xm, dy0), (xm, dy1)], fill=stal, width=5)
        for x in (xm - 10, xm + 10):  # pionowe klamki
            d.line([(x, dy0 + 150), (x, dy0 + 210)], fill=stal, width=5)
    return KL.warstwa(im, rys)


@KL.klocek
def tabliczka(nr, seed=5403):
    """Tabliczka nad drzwiami (arkusz 200 × 104): zielona ramka, H100 WAITLIST, licznik numeru w kolejce."""
    w, h = 200, 104
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), ZIEL, dict(edge=2)), (KL.R(6, 6, w - 6, h - 6), (24, 26, 30), dict(kind="gladki"))], seed)

    def rys(d):
        KL.napis(d, (w / 2, 26), "H100 WAITLIST", 20, (240, 244, 236), waga=900)
        d.rectangle([40, 50, w - 40, 88], fill=(10, 12, 14, 255))
        KL.napis(d, (w / 2, 69), f"#{nr:,}", 24, (150, 230, 90), waga=900)
    return KL.warstwa(im, rys)


@KL.klocek
def gazeta(seed=5405):
    """Gazeta (arkusz 230 × 150): winieta THE DAILY, nagłówek z żartem Muska, zdjęcie i szpalty."""
    w, h = 230, 150
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (236, 232, 218), dict(kind="gladki", edge=2)), (KL.R(10, 104, 80, 142), (150, 150, 146), dict(edge=1))],
                  seed)

    def rys(d):
        KL.napis(d, (w / 2, 14), "THE DAILY", 14, (40, 40, 44), waga=900)
        d.line([(8, 26), (w - 8, 26)], fill=(40, 40, 44, 255), width=2)
        KL.napis(d, (w / 2, 44), "MUSK: GPUs HARDER", 19, (24, 24, 28), waga=900)
        KL.napis(d, (w / 2, 70), "TO GET THAN DRUGS", 19, (180, 40, 36), waga=900)
        d.line([(8, 90), (w - 8, 90)], fill=(120, 120, 120, 255), width=1)
        for y in (106, 116, 126, 136):
            d.line([(90, y), (w - 10, y)], fill=(140, 140, 140, 255), width=2)
    return KL.warstwa(im, rys)


@KL.klocek
def pudelko_h100(seed=5407):
    """Małe pudełko H100 (arkusz 60 × 40): czarne, złoto-zielony pas, napis H100."""
    w, h = 60, 40
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (28, 30, 34), dict(edge=2, shade=0.15)), (KL.R(0, 26, w, 32), ZIEL), (KL.R(0, 32, w, 35), (214, 176, 70))],
                  seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (w / 2, 14), "H100", 14, (236, 240, 232), waga=900))


def scena(st, w, t, nr, okienko=0.0):
    """Plener: niebo, palmy, wnętrze za drzwiami, budynek, okienko (0..1 — klapka uniesiona), półka, tabliczka, litery
    NVIDIA na czole dachu, chodnik i jezdnia."""
    W.niebo(st, "dzien", seed=5409)
    for x, h, sd in ((-230, 610, 5411), (260, 560, 5413), (1380, 640, 5415), (1520, 520, 5417)):
        st.put(KL.spr(f"palma {x}", KL.drzewo(h, "palma", seed=sd)), x, 604, W.P_SC - 0.03, h=h, anchor=(0.5, 1.0), shadow=None)
    st.put(KL.spr("budynek HQ", budynek(), rim=2), FX0, FY0, W.P_SC, w=FW, anchor=(0.0, 0.0), shadow=(3, 6, 8, 0.4))
    x0, y0, x1, y1 = OKIENKO
    st.put(KL.spr("otwór okienka", KL.sklej(42, 32, [(KL.R(0, 0, 42, 32), (30, 34, 40), dict(edge=1))], 5421)), x0, y0, W.P_SC + 0.002,
           w=x1 - x0, anchor=(0.0, 0.0), shadow=None)
    klapka = KL.sklej(42, 32, [(KL.R(0, 0, 42, 32), (196, 200, 206), dict(edge=2, shade=0.2)), (KL.R(0, 10, 42, 12), (150, 154, 160)),
                               (KL.R(0, 20, 42, 22), (150, 154, 160))], 5423)
    st.put(KL.spr("klapka okienka", klapka), x0, y0, W.P_SC + 0.003, w=x1 - x0, anchor=(0.0, 0.0), sy=max(0.08, 1 - okienko), shadow=None)
    st.put(KL.spr("półka okienka", KL.sklej(60, 7, [(KL.R(0, 0, 60, 7), (206, 210, 216), dict(edge=1))], 5425)), (x0 + x1) / 2, POLKA_Y,
           W.P_SC + 0.004, w=60, anchor=(0.5, 0.0), shadow=(1, 2, 3, 0.4))
    W.deko(st, "tabliczka H100 WAITLIST", tabliczka(nr), TABLICZKA[0], TABLICZKA[1], w=200)
    W.deko(st, "litery NVIDIA", KL.szyld(300, 34, "NVIDIA", styl="litery", kolor=ZIEL, seed=5427), TABLICZKA[0], FY0 + 6, h=34, cien=None)
    W.podloga(st, KL.ulica(2800, 260, chodnik=0.3, asfalt=(70, 70, 78), plyty=(204, 196, 180), linie="pasy", seed=5429))


def _kolejka(st, t, t_dru):
    """Kolejka kupców z teczkami: dziewięciu stoi od pierwszej klatki, trzech dochodzi z lewej i staje na końcu; na
    „drugs” cała kolejka podskakuje (fala od drzwi)."""
    hop_k = lambda i: 12 * A.puls(t, t_dru + 0.04 * i, 0.08, 0.06, 0.18)  # noqa: E731
    for i, x in enumerate(KOLEJKA):
        h = 218 + 10 * ((i * 5) % 3)
        st.put(KL.spr(f"w kolejce {i}", KL.sylwetka(h, BARWY[i % len(BARWY)], "teczka", seed=5431 + i)), x + 2 * math.sin(t * 1.3 + i),
               606 - hop_k(i + 1), W.P_SC + 0.008 + 0.0002 * i, h=h, anchor=(0.5, 1.0), sx=SX_TLO, shadow=None)
    for j, (x, t0) in enumerate(DOCHODZA):
        i = len(KOLEJKA) + j
        q = A.okno(t, t0, t0 + 1.2)
        xx = -200 + (x + 200) * A.gladko(q)
        krok = 4 * abs(math.sin(t * 8.5 + j)) if 0 < q < 1 else 0.0
        h = 222 + 10 * (j % 2)
        st.put(KL.spr(f"dochodzi {j}", KL.sylwetka(h, BARWY[(i + 3) % len(BARWY)], "teczka", seed=5451 + j)), xx, 606 - krok - hop_k(i + 1),
               W.P_SC + 0.008 + 0.0002 * i, h=h, anchor=(0.5, 1.0), sx=SX_TLO, shadow=None)


def _gazeta(st, t, t_el):
    """Na „Elon Musk” gazeta wlatuje z lewej góry, wirując, i przykleja się płasko do szyby (zostaje do końca)."""
    t0 = t_el - 0.15
    if t < t0:
        return
    q = A.okno(t, t0, t0 + 0.7)
    e = A.ruch(q, 0.0, 0.05)
    x = -120 + (GAZETA[0] + 120) * e
    y = 60 + (GAZETA[1] - 60) * e - 90 * math.sin(math.pi * e)
    rot = (1 - e) * 400 - 4
    drga = 3 * math.sin((t - t0 - 0.7) * 30) * (1 - A.okno(t, t0 + 0.7, t0 + 1.1)) if t > t0 + 0.7 else 0.0
    W.rzecz(st, t, "gazeta", gazeta(), x, y + drga, 150 * (0.7 + 0.3 * e), W.P_SC + 0.006, anchor=(0.5, 0.5), rot=rot,
            shadow=(2, 4, 5, 0.35))


def s_kolejka_h100(st, w, t, T):
    """PO, panorama w prawo: SANTA CLARA, 2023, słonecznie; od pierwszej klatki z lewej dochodzą kolejni kupcy z teczkami
    i stają na końcu kolejki, licznik na tabliczce H100 WAITLIST przeskakuje z każdym; na „Elon Musk” gazeta z nagłówkiem
    MUSK: GPUs HARDER TO GET THAN DRUGS wlatuje i przykleja się do szyby, szybki najazd na nagłówek; na „harder” w drzwiach unosi się klapka
    okienka i wysuwa się jedno małe pudełko H100; pierwszy kupiec porywa je i tuli; na „drugs” cała kolejka podskakuje."""
    t_el, t_ha, t_dr = sl("kolejka_h100", "Elon"), sl("kolejka_h100", "harder"), sl("kolejka_h100", "drugs")
    A.kadr(st, t, T, "PO", na=(560, 380), do=(700, 380), ruch_="panorama", od=0.0, przez=t_ha, pf=0.68, seed=157,
           wejscie=(-90, 0, 0.9))  # kamera wchodzi w ruchu w prawo, z dochodzącymi kupcami
    nr = 2417 + sum(1 for _, t0 in DOCHODZA if t >= t0 + 1.2)
    okienko = A.gladko(A.okno(t, t_ha, t_ha + 0.3))
    scena(st, w, t, nr, okienko)
    _kolejka(st, t, t_dr)
    _gazeta(st, t, t_el)
    # ocena 16.12.2026: „gazeta z cytatem Muska… za drobna na ekran telefonu” — gdy przyklei się do szyby, szybki najazd
    # na nagłówek, na „harder” kamera wraca do kolejki i okienka
    W.najazd(st, t, t_el + 0.55, (GAZETA[0], GAZETA[1]), W.P_SC + 0.006, m=3.1, dl=0.25, t1=t_ha + 0.05, dl1=0.4)
    # pudełko H100: wysuwa się z okienka na półkę, kupiec sięga, porywa je i tuli do piersi
    t_wy, t_ch = t_ha + 0.3, t_ha + 1.0
    pol = ((OKIENKO[0] + OKIENKO[2]) / 2 - 6, POLKA_Y)
    if t < t_ch:
        reka = A.siega((pol[0] - 6, pol[1] - 18), t, t_ha + 0.6, t_ch, kat0=8, luk=6) if t >= t_ha + 0.6 else 8
    else:
        reka = lambda s: A.niesie(s, 0.6, "przod", 18)  # noqa: E731
    szk = K.lalka(st, t, "kupiec", "kupiec", X_KUPIEC, h=262, rzad="drzwi", y=606, flip=1, przod=reka, tyl=10,
                  mina=[(0.0, "neutral"), (t_ha + 0.3, "zdziwienie"), (t_ch, "radosc")],
                  kiwa=-3 * A.okno(t, t_ch, t_ch + 0.4) + 2 * math.sin(t * 2.1) * (1 - A.okno(t, t_ha, t_ha + 0.2)),
                  lean=3 * A.okno(t, t_ha + 0.5, t_ch) - 2 * A.okno(t, t_ch, t_ch + 0.4), hop=0.0,
                  lift=12 * A.puls(t, t_dr, 0.08, 0.06, 0.18))
    if t < t_wy:
        pass  # pudełko jeszcze w środku, za klapką
    elif t < t_ch:
        q = A.gladko(A.okno(t, t_wy, t_wy + 0.4))
        W.rzecz(st, t, "pudełko H100", pudelko_h100(), pol[0] + 6 * (1 - q), pol[1], 24, W.P_SC + 0.005, sx=0.6 + 0.4 * q)
    elif szk is not None:
        W.w_dloni(st, t, "pudełko H100", pudelko_h100(), szk, (0.5, 0.5), 30)
    W.pierwszy_plan(st, "krzaki", -80, y=720, w=480, h=130, kolor=(46, 70, 46), seed=5461)
    W.pierwszy_plan(st, "krzaki", 1420, y=720, w=520, h=140, kolor=(42, 66, 44), seed=5463)
    W.zawieszka_czas(st, t, "SANTA CLARA, 2023", t0=0.1, trwanie=min(2.4, t_el - 0.3), x=330, y=96)  # znika przed najazdem na gazetę
    W.swiatlo(st, w, t, dim=1.0, extra=(1.02, 1.0, 0.97))
