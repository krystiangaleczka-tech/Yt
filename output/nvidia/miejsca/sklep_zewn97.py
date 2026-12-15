"""Miejsce: sklep komputerowy z zewnątrz, sierpień 1997, słoneczny dzień (PLAN_MIEJSC: sklep_zewn97).

Paleta: błękit nieba, krem tynku, morski błękit markizy (jak ściany sklepu w środku), żółć licznika, zieleń RIVA.
Parterowy pawilon przy ulicy: witryna z piramidą pudełek RIVA 128, szklane drzwi, kolejka klientów na chodniku,
na dachu tablica licznika sprzedaży; palmy, parking. Ujęcie: riva_premiera (Akt I).
"""
import math

import wspolne as W
from sklep import BLEKIT, RIVA, karta_riva, licznik, pudelko
from wspolne import A, K, KL, sl

MIEJSCE = "sklep_zewn97"
PLENER = True  # plener (reguła różnorodności: kontrola_scenografii.py)
FX0, FY0, FW, FH = 60, 236, 1180, 368  # pawilon: x 60…1240, dach od y 236, ściana do ziemi (y 604)
WITRYNA = (130, 300, 720, 556)
DRZWI = (800, 330, 916, 604)
OKNO_P = (990, 330, 1170, 520)
STOJAK = (560, 556)  # stojak z kartą w witrynie (środek, wierzch)
PIRAMIDA = [(250 + 44 * c + 22 * r, 556 - 40 * r) for r in range(3) for c in range(5 - r)]  # pudełka RIVA w witrynie
X_GRACZ0 = 858  # gracz wychodzi drzwiami


def pawilon():
    ark = lambda p: (p[0] - FX0, p[1] - FY0, p[2] - FX0, p[3] - FY0)  # noqa: E731
    return KL.fasada(FW, FH, (232, 222, 200), wzor="gladka", okna=[ark(WITRYNA), ark(OKNO_P)], drzwi=[ark(DRZWI)], dach="plaski",
                     dach_kol=(200, 192, 176), opaska=(240, 236, 226), cokol=(FH - 26, (176, 166, 150)), seed=4701)


@KL.klocek
def markiza(w=1200, h=46, seed=4703):
    """Markiza w pasy nad witryną (barwy sklepu)."""
    parts = []
    for i, x in enumerate(range(0, w, 60)):
        parts.append((KL.P([(x, 0), (x + 60, 0), (x + 60, h - 10), (x + 30, h), (x, h - 10)]), BLEKIT if i % 2 else (236, 232, 220),
                      dict(edge=1, cien=0.2)))
    return KL.sklej(w, h, parts, seed)


def kolejka(t, t_wch):
    """Kolejka na chodniku przy drzwiach: kto stoi pierwszy, wchodzi w chwili t_wch[k]; reszta przesuwa się o miejsce."""
    out = []
    for i in range(8):
        weszlo = sum(t >= tw for tw in t_wch)
        miejsce = i - weszlo  # 0 = przy drzwiach
        if miejsce < 0:  # wchodzi: dojście do drzwi i znika w jasnym holu
            tw = t_wch[i]
            q = A.gladko(A.okno(t, tw, tw + 0.35))
            if q >= 1.0:
                continue
            out.append((i, 960 - 80 * q, 1 - q))
            continue
        cel = 960 + 66 * miejsce
        poprz = 960 + 66 * (miejsce + 1)
        tw_ost = max([tw for tw in t_wch if tw <= t], default=-9)
        x = poprz + (cel - poprz) * A.gladko(A.okno(t, tw_ost + 0.15, tw_ost + 0.55))
        out.append((i, x, 1.0))
    return out


def scena(st, w, t, licz, t_wch, t_mln, n_pudel):
    W.niebo(st, "dzien", seed=4705)
    for x, h, sd in ((-10, 600, 4707), (1180, 640, 4709), (1300, 520, 4711)):
        st.put(KL.spr(f"palma {x}", KL.drzewo(h, "palma", seed=sd)), x, 604, W.P_SC - 0.03, h=h, anchor=(0.5, 1.0), shadow=None)
    okna = {"witryna": WITRYNA, "okno": OKNO_P}
    W.wnetrza_okien(st, okna, {}, cieplo=(196, 222, 226), seed=4713)
    st.put(KL.spr("hol sklepu", KL.wnetrze_za_oknem(150, 290, (226, 236, 232), meble=False, seed=4715)), (DRZWI[0] + DRZWI[2]) / 2,
           DRZWI[1] - 8, W.P_ZA_FASADA, w=150, anchor=(0.5, 0.0), shadow=None)
    for j, (x, y) in enumerate(PIRAMIDA[:n_pudel]):  # piramida pudełek RIVA w witrynie
        st.put(KL.spr(f"RIVA w witrynie {j % 3}", pudelko(*RIVA, seed=640 + j % 3)), x, y, W.P_SC - 0.005, h=40, anchor=(0.5, 1.0),
               shadow=(1, 2, 3, 0.3))
    st.put(KL.spr("pawilon", pawilon(), rim=2), FX0, FY0, W.P_SC, w=FW, anchor=(0.0, 0.0), shadow=(3, 6, 8, 0.4))
    W.ramy_okien(st, okna, {}, rama=(200, 204, 210), szpr=(3, 1), poswiata=0.0, bez_szprosu=("witryna",))
    x0, y0, x1, y1 = DRZWI
    st.put(KL.spr("drzwi sklepu", KL.okno(int(x1 - x0), int(y1 - y0), (200, 204, 210), szpr=(1, 2), seed=4717)), (x0 + x1) / 2,
           (y0 + y1) / 2, W.P_SC + 0.002, w=x1 - x0, anchor=(0.5, 0.5), shadow=None)
    st.put(KL.spr("markiza", markiza()), 640, 292, W.P_SC + 0.004, w=1200, anchor=(0.5, 0.0), shadow=(2, 5, 6, 0.35))
    W.deko(st, "szyld COMPUTERS", KL.szyld(420, 50, "COMPUTERS", tlo=BLEKIT, kolor=(250, 246, 232), seed=4719), 470, 238, h=50)
    W.deko(st, "licznik na dachu", licznik(licz), 960, 150, h=80)
    W.deko(st, "słupki licznika", KL.sklej(300, 40, [(KL.R(40, 0, 52, 40), (90, 92, 100)), (KL.R(248, 0, 260, 40), (90, 92, 100))], 4721),
          960, 228, h=12, napisy=False)
    if t >= t_mln:
        st.put(W.J.glow(), 960, 190, W.P_DEKO + 0.006, w=560, anchor=(0.5, 0.5), mode="add", alpha=0.6 * A.puls(t, t_mln, 0.1, 0.5, 1.2) + 0.15,
               shadow=None, tint=(1.0, 0.85, 0.4))
    W.podloga(st, KL.ulica(2800, 260, chodnik=0.2, asfalt=(70, 70, 78), plyty=(196, 190, 178), linie="parking", seed=4723))
    barwy = ((70, 60, 64), (60, 76, 104), (110, 70, 60), (84, 90, 70), (120, 110, 96), (96, 70, 96), (64, 96, 96), (128, 88, 64))
    for i, x, a in kolejka(t, t_wch):
        hop = 10 * A.puls(t, t_mln + 0.05 * i, 0.08, 0.1, 0.2)  # radość na „million sold”
        st.put(KL.spr(f"w kolejce {i}", KL.sylwetka(150 + 6 * (i % 3), barwy[i], "stoi", seed=4731 + i)), x, 606 - hop, W.P_SC + 0.008,
               h=150 + 6 * (i % 3), anchor=(0.5, 1.0), shadow=None, alpha=a)
    W.pierwszy_plan(st, "krzaki", -60, y=720, w=480, h=130, kolor=(46, 70, 46), seed=4743)


def s_riva_premiera(st, w, t, T):
    """PO, najazd: AUGUST 1997, słoneczny dzień przed sklepem; od pierwszej klatki kolejka przy drzwiach przesuwa się,
    a licznik na dachu bije; sprzedawca w witrynie trzyma RIVA 128 i na „RIVA” stawia ją na stojaku; na „shipped”
    z drzwi wychodzi gracz z dwoma pudełkami RIVA i idzie w prawo wzdłuż kolejki, a piramida w witrynie pustoszeje; na „million sold” licznik
    przeskakuje na 1,000,000 SOLD, kolejka podskakuje z radości."""
    t_aug, t_riva, t_ship, t_mln = (sl("riva_premiera", s) for s in ("worked", "riva", "shipped", "million"))
    A.kadr(st, t, T, "PO", na=(660, 380), ruch_="dojazd", pf=0.68, seed=62, wejscie=(0, 40, 0.9))
    n = int(998000 + 1999 * min(1.0, t / t_mln) ** 1.5) if t < t_mln else 1000000
    t_wch = [0.3 + 1.15 * k for k in range(8)]
    znik = [t_ship + 0.2 + 0.28 * j for j in range(len(PIRAMIDA))][::-1]  # pudełka z witryny znikają od góry
    n_pudel = len(PIRAMIDA) - sum(t >= tz for tz in znik)
    scena(st, w, t, f"{n:,} SOLD", t_wch, t_mln, n_pudel)
    # sprzedawca za szybą witryny: trzyma kartę i opuszcza ją na stojak na „RIVA”
    q = A.gladko(A.okno(t, t_riva - 0.5, t_riva))
    cel = (STOJAK[0] + 26, STOJAK[1] - 70 - 22 * (1 - q))  # karta na wysokości piersi, nie przed twarzą
    if t < t_riva + 0.15:
        reka = lambda szk, c=cel: c  # noqa: E731
    else:
        reka = A.siega((STOJAK[0] + 26, STOJAK[1] - 70), t, t_riva - 1.0, t_riva - 0.99, t_riva + 0.15, t_riva + 0.5, kat0=10)
    sp = K.lalka(st, t, "sprzedawca", "sprzedawca", 650, h=290, rzad="korytarz", y=660, flip=-1, przod=reka, tyl=8,
                 mina=[(0.0, "neutral"), (t_mln, "radosc")], kiwa=6 * A.puls(t, t_mln + 0.2, 0.1, 0.1, 0.2))
    if t < t_riva and sp is not None:
        W.w_dloni(st, t, "RIVA 128", karta_riva(), sp, (0.85, 0.4), 46)
    else:
        W.rzecz(st, t, "RIVA 128", karta_riva(), STOJAK[0], STOJAK[1], 46, W.P_SC - 0.004)
        st.put(W.J.glow(), STOJAK[0], STOJAK[1] - 24, W.P_SC - 0.003, w=140, anchor=(0.5, 0.5), mode="add",
               alpha=0.35 * A.puls(t, t_riva, 0.1, 0.3, 0.6), shadow=None, tint=(0.5, 1.0, 0.5))
    # gracz wychodzi drzwiami z dwoma pudełkami RIVA i idzie w prawo, wzdłuż kolejki (nie zasłania sprzedawcy w witrynie)
    t_wyj = t_ship - 0.5
    if t >= t_wyj:
        drzwi_q = A.gladko(A.okno(t, t_wyj - 0.25, t_wyj)) * (1 - A.gladko(A.okno(t, t_wyj + 0.6, t_wyj + 0.9)))
        st.put(KL.spr("skrzydło drzwi", KL.okno(116, 274, (200, 204, 210), szpr=(1, 2), seed=4717)), DRZWI[2], 467, W.P_SC + 0.003,
               h=274, anchor=(1.0, 0.5), sx=1 - 0.75 * drzwi_q, shadow=None)
        ch = A.chod(t, (t_wyj + 0.25, X_GRACZ0), (T + 0.8, 1560), krok=7, pochyl=2)
        gr = K.lalka(st, t, "gracz", "gracz", flip=1, h=262, rzad="drzwi", y=606, alpha=A.gladko(A.okno(t, t_wyj, t_wyj + 0.3)),
                     przod=lambda szk: A.niesie(szk, 0.48, "przod", 30), tyl=58, mina="radosc", **ch)
        if gr is not None:
            g = W.w_dloni(st, t, "RIVA w rękach", pudelko(*RIVA, seed=628), gr, (0.5, 0.75), 36)
            W.rzecz(st, t, "RIVA w rękach 2", pudelko(*RIVA, seed=629), g[0] + 3, g[1] - 36 * 0.75, 36, gr["p"] + 0.0025, rot=-4)
    for j, tz in enumerate(znik):  # puf w miejscu wykupionego pudełka
        if tz <= t < tz + 0.3:
            x, y = PIRAMIDA[len(PIRAMIDA) - 1 - j]
            st.put(W.J.glow(), x, y - 20, W.P_SC - 0.004, w=70, anchor=(0.5, 0.5), mode="add", alpha=0.7 * (1 - (t - tz) / 0.3),
                   shadow=None, tint=(0.5, 1.0, 0.5))
    W.zawieszka_czas(st, t, "AUGUST 1997", t0=max(0.0, t_aug), trwanie=2.6, x=330, y=110)
    W.swiatlo(st, w, t, extra=(1.04, 1.02, 0.98))



# ---------- 2022: krypto_wyprzedaz (akt 5, D12) — ten sam pawilon pod szarym niebem ----------
ZLOTO_C = (222, 178, 70)
GPU_ZIEL = (40, 120, 64)
X_STOS = 330  # stos skrzynek z kartami przy witrynie (pod chodnikiem fasady)
MONETA = (960, 148, 150)  # środek i średnica monety CRYPTO na dachu
X_G1, X_G2 = 480, 196  # gdzie staną górnicy (górnik 1 na prawo od stosu, górnik 2 na lewo)


@KL.klocek
def moneta_crypto(strzalka=1, peknieta=False, seed=4751):
    """Złota moneta-szyld CRYPTO na dach (arkusz 200 × 200): krąg z rantem, strzałka w górę (1) albo w dół (-1),
    peknieta — czarny zygzak przez środek."""
    parts = [(KL.E(100, 100, 98, 98), ZLOTO_C, dict(edge=2, shade=0.15)), (KL.E(100, 100, 82, 82), KL.sh(ZLOTO_C, 1.1), dict(edge=1))]
    if strzalka > 0:
        parts.append((KL.P([(100, 30), (140, 84), (116, 84), (116, 118), (84, 118), (84, 84), (60, 84)]), (60, 150, 76), dict(edge=1)))
    else:
        parts.append((KL.P([(100, 122), (140, 68), (116, 68), (116, 34), (84, 34), (84, 68), (60, 68)]), (196, 48, 42), dict(edge=1)))
    if peknieta:
        parts.append((KL.L([(40, 30), (84, 78), (70, 104), (118, 132), (104, 160), (150, 190)], 6), (30, 26, 22)))
    im = KL.sklej(200, 200, parts, seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (100, 150), "CRYPTO", 28, (104, 74, 18), waga=900))


@KL.klocek
def skrzynka_kart(seed=4753):
    """Plastikowa skrzynka z kartami graficznymi górnika (arkusz 120 × 74): szare ścianki z uchwytem, z góry sterczą
    zielone płytki kart."""
    parts = []
    for i, x in enumerate(range(10, 110, 16)):
        parts.append((KL.R(x, 2 + 6 * (i % 2), x + 12, 40), GPU_ZIEL, dict(edge=1)))
        parts.append((KL.R(x + 2, 30, x + 10, 40), (206, 170, 70)))
    parts += [(KL.R(0, 26, 120, 74), (96, 100, 108), dict(edge=2, shade=0.2)), (KL.R(44, 34, 76, 44), (56, 58, 64), dict(edge=1))]
    return KL.sklej(120, 74, parts, seed)


@KL.klocek
def kartka_used(seed=4755):
    """Kartka do witryny (arkusz 170 × 96): USED GPUs i czerwone −50%."""
    im = KL.sklej(170, 96, [(KL.R(0, 0, 170, 96), (250, 246, 232), dict(edge=1, kind="gladki"))], seed)
    return KL.warstwa(im, lambda d: (KL.napis(d, (85, 28), "USED GPUs", 24, (30, 30, 36), waga=900),
                                     KL.napis(d, (85, 68), "−50%", 34, (200, 40, 40), waga=900)))


STOS22 = [(-50, 0, -2), (50, 0, 3), (0, -56, -4)]  # skrzynki leżące przy witrynie od początku: (dx, dy, obrót)
LADUJA = [(-48, -112, 6), (52, -60, -8)]  # gdzie spadną skrzynki górników 2 i 1


def scena22(st, w, t, t_cr, n_lez):
    """Pawilon w 2022: szare niebo, wyblakła markiza, witryna ze stosami pudełek GPU, na dachu moneta CRYPTO na
    słupkach (od t_cr strzałka w dół, pęka i przewraca się za dach), przy witrynie stos skrzynek (n_lez — ile z nich
    już leży)."""
    W.niebo(st, "szary", seed=4757)
    for x, h, sd in ((-10, 600, 4707), (1180, 640, 4709), (1300, 520, 4711)):
        st.put(KL.spr(f"palma {x}", KL.drzewo(h, "palma", seed=sd)), x, 604, W.P_SC - 0.03, h=h, anchor=(0.5, 1.0), shadow=None)
    okna = {"witryna": WITRYNA, "okno": OKNO_P}
    W.wnetrza_okien(st, okna, {}, cieplo=(186, 204, 206), seed=4713)
    st.put(KL.spr("hol sklepu", KL.wnetrze_za_oknem(150, 290, (212, 220, 218), meble=False, seed=4715)), (DRZWI[0] + DRZWI[2]) / 2,
           DRZWI[1] - 8, W.P_ZA_FASADA, w=150, anchor=(0.5, 0.0), shadow=None)
    for j, (x, y) in enumerate(PIRAMIDA):  # pudełka kart, których nikt nie kupuje
        st.put(KL.spr(f"GPU w witrynie {j % 3}", pudelko(GPU_ZIEL, "GPU", seed=660 + j % 3)), x, y, W.P_SC - 0.005, h=40, anchor=(0.5, 1.0),
               shadow=(1, 2, 3, 0.3))
    # moneta: za pawilonem (plan za wnętrzami okien) — kiedy się przewraca, znika za dachem, nie w oknach
    mx, my, md = MONETA
    if t < t_cr:
        st.put(KL.spr("moneta CRYPTO", moneta_crypto(1)), mx, my + 2 * math.sin(t * 2.2), W.P_SC - 0.02, h=md, anchor=(0.5, 0.5),
               rot=2 * math.sin(t * 1.7), shadow=(3, 5, 6, 0.35))
        st.put(W.J.glow(), mx, my, W.P_SC - 0.019, w=260, anchor=(0.5, 0.5), mode="add", alpha=0.25, shadow=None, tint=(1.0, 0.85, 0.4))
    else:
        q = A.gladko(A.okno(t, t_cr + 0.35, t_cr + 1.0))
        drz = 4 * math.sin((t - t_cr) * 40) * (1 - A.okno(t, t_cr, t_cr + 0.35))
        st.put(KL.spr("moneta CRYPTO pęknięta", moneta_crypto(-1, True)), mx + drz, my + 260 * q * q, W.P_SC - 0.02, h=md, anchor=(0.5, 0.5),
               rot=-28 * q, sy=1 - 0.45 * q, shadow=(3, 5, 6, 0.35))
    st.put(KL.spr("pawilon", pawilon(), rim=2), FX0, FY0, W.P_SC, w=FW, anchor=(0.0, 0.0), shadow=(3, 6, 8, 0.4))
    W.ramy_okien(st, okna, {}, rama=(190, 194, 198), szpr=(3, 1), poswiata=0.0, bez_szprosu=("witryna",))
    x0, y0, x1, y1 = DRZWI
    st.put(KL.spr("drzwi sklepu", KL.okno(int(x1 - x0), int(y1 - y0), (190, 194, 198), szpr=(1, 2), seed=4717)), (x0 + x1) / 2,
           (y0 + y1) / 2, W.P_SC + 0.002, w=x1 - x0, anchor=(0.5, 0.5), shadow=None)
    st.put(KL.spr("markiza", markiza()), 640, 292, W.P_SC + 0.004, w=1200, anchor=(0.5, 0.0), shadow=(2, 5, 6, 0.35), tint=(0.86, 0.86, 0.84))
    W.deko(st, "szyld COMPUTERS", KL.szyld(420, 50, "COMPUTERS", tlo=BLEKIT, kolor=(236, 232, 220), seed=4719), 470, 238, h=50)
    W.deko(st, "słupki monety", KL.sklej(300, 40, [(KL.R(110, 0, 122, 40), (90, 92, 100)), (KL.R(178, 0, 190, 40), (90, 92, 100))], 4759),
           960, 214, h=22, napisy=False)
    W.podloga(st, KL.ulica(2800, 260, chodnik=0.2, asfalt=(66, 66, 74), plyty=(184, 180, 170), linie="parking", seed=4723))
    p_s = W.P_SC + 0.006
    for j, (dx, dy, r) in enumerate(STOS22):
        st.put(KL.spr(f"skrzynka na stosie {j}", skrzynka_kart(seed=4761 + j)), X_STOS + dx, 606 + dy, p_s + 0.001 * (j // 2), h=58,
               anchor=(0.5, 1.0), rot=r, shadow=(2, 4, 5, 0.35))
    for j, (dx, dy, r) in enumerate(LADUJA[:n_lez]):
        st.put(KL.spr(f"skrzynka górnika {j}", skrzynka_kart(seed=4771 + j)), X_STOS + dx, 606 + dy, p_s + 0.002 + 0.001 * j, h=58,
               anchor=(0.5, 1.0), rot=r, shadow=(2, 4, 5, 0.35))
    W.pierwszy_plan(st, "krzaki", -60, y=720, w=480, h=130, kolor=(52, 70, 52), seed=4743)


def _gornik(st, t, nazwa, key, x_od, x_do, t_stop, f_rzut, t_cr, t_du, j):
    """Górnik idzie z lewej ze skrzynką przed sobą, staje (t_stop), obraca się do stosu (f_rzut) i na „dumped” ciska
    skrzynkę na stos; zwraca szkielet."""
    ch = A.chod(t, (0.0, x_od), (t_stop, x_do), krok=7, pochyl=3)
    fl = A.zwrot(t, t_stop + 0.05, 1, f_rzut) if f_rzut < 0 else 1
    t_rz = t_du + 0.12 * j
    if t < t_rz:
        przod = lambda s: A.niesie(s, 0.5, "przod", 34)  # noqa: E731
        tyl = 60
    else:
        q = A.okno(t, t_rz, t_rz + 0.3)
        przod = 10 + 120 * math.sin(math.pi * min(1.0, q * 1.2)) if q < 1 else 10
        tyl = 60 * (1 - A.gladko(A.okno(t, t_rz, t_rz + 0.4))) + 8
    mina = [(0.0, "neutral"), (t_cr + 0.1, "zdziwienie"), (t_du - 0.3, "zlosc")]
    g = K.lalka(st, t, nazwa, key, flip=fl, h=262, rzad="drzwi", y=606, przod=przod, tyl=tyl, mina=mina,
                kiwa=-6 * A.gladko(A.okno(t, t_cr, t_cr + 0.3)) * (1 - A.gladko(A.okno(t, t_cr + 1.2, t_cr + 1.5))), **ch)
    if g is not None and t < t_rz:
        W.w_dloni(st, t, f"skrzynka w rękach {j}", skrzynka_kart(seed=4771 + j), g, (0.5, 0.62), 58, napis=False)
    return g


def s_krypto_wyprzedaz(st, w, t, T):
    """PO, jazda: 2022, szary dzień przed tym samym sklepem co w 1997; z lewej od pierwszej klatki idą dwaj górnicy ze
    skrzynkami kart; na „crashed” strzałka monety CRYPTO na dachu łamie się w dół, moneta pęka i przewraca się za dach
    (kamera drga, górnicy i sprzedawca w witrynie patrzą w górę); na „dumped” górnicy ciskają skrzynki na stos przy
    witrynie, karty się rozsypują; na „crate” sprzedawca przykłada do szyby kartkę USED GPUs −50%."""
    t_cr, t_du, t_ct = (sl("krypto_wyprzedaz", s) for s in ("crashed", "dumped", "crate"))
    A.kadr(st, t, T, "PO", na=(520, 390), do=(660, 390), ruch_="panorama", pf=0.68, seed=150, wstrzas=[(t_cr + 0.05, 6)],
           wejscie=(-80, 0, 0.9))  # kamera wchodzi w ruchu w prawo, za górnikami
    lot = 0.45
    n_lez = sum(t >= t_du + 0.12 * j + lot for j in range(2))
    scena22(st, w, t, t_cr, n_lez)
    g1 = _gornik(st, t, "górnik 1", "gornik1", 30, X_G1, t_du - 0.9, -1, t_cr, t_du, 1)  # w kadrze od pierwszej klatki
    g2 = _gornik(st, t, "górnik 2", "gornik2", -150, X_G2, t_du - 0.7, 1, t_cr, t_du, 0)
    p_s = W.P_SC + 0.006
    for j, (x_g, fl, g) in enumerate(((X_G2, 1, g2), (X_G1, -1, g1))):
        t_rz = t_du + 0.12 * j
        if t_rz <= t < t_rz + lot and g is not None:  # skrzynka w locie: łuk z dłoni na stos
            q = A.okno(t, t_rz, t_rz + lot)
            x0, y0 = x_g + fl * 34, 606 - 262 * 0.5 + 29
            dx, dy, r = LADUJA[1 - j]
            x1, y1 = X_STOS + dx, 606 + dy
            st.put(KL.spr(f"skrzynka w locie {j}", skrzynka_kart(seed=4771 + (1 - j))), x0 + (x1 - x0) * q, y0 + (y1 - y0) * q - 110 * math.sin(math.pi * q),
                   g["p"] - 0.002, h=58, anchor=(0.5, 1.0), rot=fl * 140 * q * (1 - q) + r * q, shadow=(2, 5, 6, 0.3))
        t_l = t_rz + lot
        if t >= t_l:  # karty wysypują się przy uderzeniu i zostają na chodniku
            dx, dy, _ = LADUJA[1 - j]
            for c in range(3):
                kier = (-1 if c % 2 else 1) * (0.6 + 0.5 * c)
                q = A.okno(t, t_l, t_l + 0.5)
                x = X_STOS + dx + kier * 90 * q
                y = 606 + dy - 30 + (30 - dy + 8 + 4 * c) * q * q - 60 * math.sin(math.pi * q)
                st.put(KL.spr("rozsypana karta", W.karta_gpu(120, 36, oslona=(40, 120, 64), pasek=(206, 170, 70), seed=4781 + c)), x, y, p_s + 0.004, h=22, anchor=(0.5, 1.0),
                       rot=kier * 160 * q + (8 if c % 2 else -12), shadow=(1, 2, 3, 0.3))
    # sprzedawca za szybą: patrzy w górę na monetę, na „crate” przykłada kartkę USED GPUs −50% do szyby
    szyba = (600, 470)
    q = A.gladko(A.okno(t, t_ct - 0.55, t_ct))
    if t < t_ct + 0.1:
        cel = (szyba[0] + 30 * (1 - q), szyba[1] + 70 * (1 - q))
        reka = lambda szk, c=cel: c  # noqa: E731
    else:
        reka = A.siega(szyba, t, -2, -1.9, t_ct + 0.1, t_ct + 0.5, kat0=10)
    sp = K.lalka(st, t, "sprzedawca", "sprzedawca", 660, h=290, rzad="korytarz", y=660, flip=-1, przod=reka, tyl=8,
                 mina=[(0.0, "neutral"), (t_cr + 0.1, "zdziwienie"), (t_cr + 1.4, "neutral")],
                 kiwa=-7 * A.gladko(A.okno(t, t_cr, t_cr + 0.3)) * (1 - A.gladko(A.okno(t, t_cr + 1.2, t_cr + 1.5))))
    if t < t_ct + 0.1 and sp is not None:
        W.w_dloni(st, t, "kartka USED GPUs", kartka_used(), sp, (0.15, 0.5), 60)
    elif t >= t_ct + 0.1:
        W.rzecz(st, t, "kartka USED GPUs", kartka_used(), szyba[0] - 25, szyba[1], 60, W.P_SC - 0.004, anchor=(0.5, 0.5),
                rot=-3 * A.puls(t, t_ct + 0.1, 0.05, 0.1, 0.2))
    W.zawieszka_czas(st, t, "2022", t0=0.1, trwanie=2.2, x=330, y=110)
    W.swiatlo(st, w, t, dim=0.96, extra=(0.96, 0.98, 1.02))
