"""Miejsce: sklep komputerowy z zewnątrz, sierpień 1997, słoneczny dzień (PLAN_MIEJSC: sklep_zewn97).

Paleta: błękit nieba, krem tynku, morski błękit markizy (jak ściany sklepu w środku), żółć licznika, zieleń RIVA.
Parterowy pawilon przy ulicy: witryna z piramidą pudełek RIVA 128, szklane drzwi, kolejka klientów na chodniku,
na dachu tablica licznika sprzedaży; palmy, parking. Ujęcie: riva_premiera (Akt I).
"""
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

