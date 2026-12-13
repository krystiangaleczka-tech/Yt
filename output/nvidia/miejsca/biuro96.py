"""Miejsce: biuro NVIDII w Santa Clara, 1996–1997 (PLAN_MIEJSC: biuro96).

Paleta: szary granat ścian, korek tablicy, zieleń diod i schematu. Z lewej okno na parking, za biurkami ścianki
boksów; na ścianie tablica procesu DESIGN → PROTOTYPE → FACTORY i zegar 30 DAYS; od 1996 (po zakupie w likwidacja96)
pod ścianą z prawej czarna szafa emulatora. Trzy metalowe biurka na przodzie.
Ujęcia: zwolnienia_96, ikos_wyscig, riva_przychod, riva_zegar (Akt I).
"""
import math

import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "biuro96"
OKNO = (80, 130, 380, 400)
GRANAT, KOREK = (82, 92, 114), (186, 142, 96)
BIURKA = (450, 760, 1040)
BIURKO_H = 170
TABLICA = (540, 320, 920, 490)
KARTY = (("DESIGN", 600), ("PROTOTYPE", 730), ("FACTORY", 860))
Y_KART = 392
EMU_X, EMU_H = 1190, 420
ZEGAR_X, ZEGAR_D = 480, 92
ZEGAR_Y_NISKO, ZEGAR_Y_WYSOKO = 320, 268  # górny brzeg zegara: wisi nisko, Jensen wiesza go wyżej (riva_zegar)
SKORA = (238, 206, 172)


def _sciana():
    return KL.sciana(W.SC_W, W.SC_H, GRANAT, wzor="panele", wzor_kolor=KL.sh(GRANAT, 0.93), gzyms=(-6, (170, 172, 178)),
                     cokol=(566, (60, 64, 74)), otwory=[("okno", OKNO)], opaska=(176, 178, 184), x0=W.SC_X0, y0=W.SC_Y0, seed=96)


@KL.klocek
def karta_procesu(napis, kolor=(246, 242, 228), seed=641):
    w, h = 112, 52
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), kolor, dict(kind="gladki", edge=2, contrast=0.5))], seed)

    def rys(d):
        KL.napis(d, (w / 2, h / 2 + 2), napis, 15 if len(napis) > 7 else 17, (40, 46, 60), waga=900)
        d.ellipse([w / 2 - 4, 3, w / 2 + 4, 11], fill=(196, 44, 40, 255))
    return KL.warstwa(im, rys)


@KL.klocek
def strzalka(seed=643):
    return KL.sklej(30, 18, [(KL.P([(0, 6), (18, 6), (18, 0), (30, 9), (18, 18), (18, 12), (0, 12)]), (60, 66, 80), dict(edge=1))], seed)


@KL.klocek
def scianka_boksu(w=360, h=230, kolor=(110, 118, 132), seed=645):
    return KL.sklej(w, h, [(KL.R(0, 10, w, h), kolor, dict(kind="lisc", contrast=0.4, edge=1)), (KL.R(0, 0, w, 14), (176, 178, 182), dict(edge=1))], seed)


@KL.klocek
def sumator(seed=647):
    """Sumator z korbą (arkusz 180 × 120): obudowa, klawisze, rolka papieru u góry, oś korby z prawej."""
    w, h = 180, 120
    parts = [(KL.P([(14, 40), (w - 30, 40), (w - 22, h), (6, h)]), (204, 196, 176), dict(edge=2, shade=0.2)),
             (KL.E(80, 36, 34, 16), (244, 240, 228), dict(kind="gladki", edge=1)), (KL.R(40, 30, 120, 44), (150, 146, 136), dict(edge=1)),
             (KL.E(w - 26, 76, 10, 10), (90, 90, 96), dict(edge=1))]
    for i in range(3):
        for j in range(5):
            parts.append((KL.R(24 + j * 20, 60 + i * 16, 38 + j * 20, 72 + i * 16), (70, 70, 76) if j < 4 else (196, 70, 60), dict(edge=1)))
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def tasma(linie, dl=120, seed=649):
    """Taśma sumatora (arkusz 46 × dl): kolumna kwot, ostatnia linia na dole (tuż przy rolce) wyraźna."""
    w = 46
    im = KL.sklej(w, dl, [(KL.R(0, 0, w, dl), (248, 246, 236), dict(kind="gladki", edge=1, contrast=0.3))], seed)

    def rys(d):
        for i, txt in enumerate(reversed(linie)):
            y = dl - 12 - i * 16
            if y < 6:
                break
            last = i == 0
            KL.napis(d, (w / 2, y), txt, 13 if last else 9, (30, 120, 60) if (last and "87" in txt) else (40, 40, 50), waga=900 if last else 600)
    return KL.warstwa(im, rys)


@KL.klocek
def reka_ksiegowego(seed=651):
    """Ręka księgowego wchodząca w kadr z prawej (arkusz 240 × 54): rękaw marynarki, mankiet, dłoń na rączce korby."""
    w, h = 240, 54
    parts = [(KL.R(60, 6, w, h - 6), (70, 74, 86), dict(edge=2, shade=0.2)), (KL.R(44, 8, 66, h - 8), (240, 236, 226), dict(edge=1)),
             (KL.E(28, h / 2, 26, 18), SKORA, dict(edge=2))]
    return KL.sklej(w, h, parts, seed)


def scena(st, w, t, emulator=True, kartony=False, zegar_y=ZEGAR_Y_NISKO, prototyp=True, schemat_pod=False, wolne=(), monitory=(2,)):
    """Biuro: okno, boksy, tablica procesu, zegar, szafa emulatora, trzy biurka z krzesłami (wolne — indeksy biurek
    bez krzesła na przodzie, gdy ktoś stoi; monitory — biurka z monitorem: w kadrze i nie przed twarzą)."""
    W.okno(st, OKNO, KL.okno(300, 270, (176, 178, 184), szpr=(3, 1), zaluzja=(206, 204, 196)), KL.widok(480, 420, "parking", "zmierzch", seed=61))
    W.sciana(st, _sciana())
    W.podloga(st, KL.podloga(2400, 170, "wykladzina", (92, 98, 110), (80, 86, 98), seed=63))
    for x in (480, 960):
        W.lampa(st, t, x, KL.lampa("jarzeniowka", (196, 198, 204)), h=56, y=-10, seed=810 + x, swiatlo_=(0.9, 0.96, 1.0), alpha=0.16,
                w_swiatla=600)
    W.mebel(st, t, "boks", "b96_boks", (scianka_boksu(), {}), 560, 200, rzad="przy_scianie", glebia=4.0)
    x0, y0, x1, y1 = TABLICA
    W.deko(st, "tablica procesu", KL.tablica(x1 - x0, y1 - y0, "korek", rama_kol=(150, 110, 70), seed=65), (x0 + x1) / 2, y0, w=x1 - x0)
    for k, (napis, x) in enumerate(KARTY):
        if napis == "PROTOTYPE" and not prototyp:
            continue
        W.deko(st, f"karta {napis}", karta_procesu(napis), x, Y_KART - 26, h=48, p=W.P_DEKO + 0.002, rot=(-2, 1, -1)[k])
        if k < 2:
            W.deko(st, f"strzałka {k}", strzalka(), x + 65, Y_KART - 8, h=16, p=W.P_DEKO + 0.002)
    if schemat_pod:
        W.deko(st, "schemat pod FACTORY", W.schemat(), KARTY[2][1], Y_KART + 34, h=58, p=W.P_DEKO + 0.002, rot=-3)
    if zegar_y is not None:
        W.deko(st, "zegar 30 DAYS", W.zegar30(), ZEGAR_X, zegar_y, h=ZEGAR_D * 1.42)
        W.zegar30_wskazowki(st, t, ZEGAR_X + ZEGAR_D * 0.0, zegar_y + ZEGAR_D * 0.5, ZEGAR_D * 0.98, W.P_DEKO)
    geo_emu = None
    if emulator:
        geo_emu = W.mebel(st, t, "szafa emulatora", "b96_emu", (W.szafa_emulatora(), {}), EMU_X, EMU_H, rzad="przy_scianie")
        W.diody_emulatora(st, geo_emu, t, W.U.RZEDY_WNETRZA["przy_scianie"] + 0.002)
    for i, x in enumerate(BIURKA):
        W.mebel(st, t, f"krzesło {i}", f"b96_krzeslo{i}", (KL.krzeslo(300, (128, 72, 58), styl="biurowe", seed=67 + i), {}), x + 30, 250,
                rzad="przy_scianie", glebia=-3.0)
        W.mebel(st, t, f"biurko {i}", f"b96_biurko{i}", KL.biurko(440, 230, (150, 154, 162), styl="metal", blat=(176, 178, 184), seed=69 + i),
                x, BIURKO_H, rzad="przod")
        if i in monitory:
            W.na_meblu(st, t, f"monitor {i}", KL.monitor(200, 180, seed=71 + i), f"biurko {i}", 0.2, 84)
        if kartony and i not in wolne:
            W.na_meblu(st, t, f"karton {i}", KL.karton(160, 120, otwarty=True, seed=73 + i), f"biurko {i}", FU_KARTON[i], 50)
    W.rampa(st)
    return geo_emu


FU_KARTON = (0.7, 0.45, 0.45)  # karton na biurku i (pod ręką stojącego za nim)
X_INZ = (560, 790, 1070)  # pierwszy stoi z boku zegara, nie przed nim
INZ = (("inzynier1", 0), ("inzynierka", 1), ("inzynier2", 2))


def s_zwolnienia_96(st, w, t, T):
    """PO, scena poważna: półmrok, SANTA CLARA, 1996; trzech pracowników pakuje kartony, Jensen stoi przy oknie;
    na „lay off” biorą kartony i w ciszy wychodzą w prawo; zostają puste krzesła, kamera odjeżdża."""
    t_lay = sl("zwolnienia_96", "lay")
    A.kadr(st, t, T, "PO", na=(660, 400), ruch_="odjazd", seed=71)
    bior = [t_lay + 0.1 + 0.35 * k for k in range(3)]
    wolne = tuple(k for k, (_, i) in enumerate(INZ) if t >= bior[k] + 0.3)
    scena(st, w, t, emulator=False, kartony=True, wolne=wolne, monitory=())  # monitory już spakowane
    u = K.uk(st, t)
    for k, (key, i) in enumerate(INZ):
        x0 = X_INZ[i]
        t0 = bior[k]
        ch = A.chod(t, (t0 + 0.4, x0), (t0 + 3.4, 1560 + 60 * k), krok=6, pochyl=2)
        karton_xy = u.powierzchnia(f"biurko {i}", "blat", FU_KARTON[i])
        if t < t0 + 0.3:
            przod = A.siega((karton_xy[0] + 10, karton_xy[1] - 40), t, t0 - 0.3, t0, kat0=10)
            tyl = A.siega((karton_xy[0] - 14, karton_xy[1] - 40), t, t0 - 0.25, t0 + 0.05, kat0=8, reka="tyl")
        else:
            q = A.gladko(A.okno(t, t0 + 0.3, t0 + 0.6))
            przod = lambda szk, q=q, c=karton_xy: (c[0] + 10 + (A.niesie(szk, 0.5, "przod", 34)[0] - c[0] - 10) * q,
                                                    c[1] - 40 + (A.niesie(szk, 0.5, "przod", 34)[1] - c[1] + 40) * q)
            tyl = 24 + 10 * q  # druga ręka podtrzymuje karton od spodu
        szk = K.lalka(st, t, key, key, flip=A.zwrot(t, t0 + 0.3, -1, 1, 0.25), przod=przod, tyl=tyl, kiwa=8, mina="neutral", **ch)
        if t >= t0 + 0.3 and szk is not None:
            W.w_dloni(st, t, f"karton {k} w rękach", KL.karton(160, 120, otwarty=True, seed=73 + i), szk, (0.75, 0.35), 50, napis=False)
    K.lalka(st, t, "jensen_mlody", "jensen_mlody", 220, flip=1, przod=6, tyl=6, kiwa=6 + 6 * A.okno(t, t_lay, t_lay + 1.0),
            lean=2 * A.okno(t, t_lay, T), mina="neutral")
    W.zawieszka_czas(st, t, "SANTA CLARA, 1996", t0=0.2, trwanie=2.6, x=640, y=120)
    W.swiatlo(st, w, t, dim=0.86 - 0.08 * A.okno(t, t_lay, T), extra=(0.88, 0.92, 1.0))


def s_ikos_wyscig(st, w, t, T):
    """PŚ: szafa emulatora mruga; od pierwszej klatki Jensen idzie w prawo do tablicy (kamera z nim); na „one shot” Priem wsuwa schemat w szczelinę emulatora; na „skipped the prototype”
    Jensen zrywa kartę PROTOTYPE; na „straight to the factory” przypina schemat pod FACTORY."""
    t_shot, t_skip, t_str = sl("ikos_wyscig", "shot"), sl("ikos_wyscig", "skipped"), sl("ikos_wyscig", "straight")
    A.kadr(st, t, T, "PS", na=(960, 430), do=(780, 420), ruch_="panorama", od=t_shot + 0.3, przez=1.0, seed=72, wejscie=(-80, 0, 1.0))
    t_zryw, t_przyp = t_skip + 0.05, t_str + 0.2
    geo = scena(st, w, t, prototyp=t < t_zryw, schemat_pod=t >= t_przyp)
    # Priem wsuwa schemat w emulator
    sz = geo(230 * W.SZCZELINA_EMU[0], 430 * W.SZCZELINA_EMU[1])
    t_ws = t_shot
    q = A.gladko(A.okno(t, t_ws - 0.25, t_ws + 0.1))
    cel_p = (sz[0] - 40 + 30 * q, sz[1] - 2)
    priem = K.lalka(st, t, "priem", "priem", 1110, flip=1, przod=A.siega(cel_p, t, t_ws - 0.6, t_ws - 0.25, t_ws + 0.15, t_ws + 0.5, kat0=20),
                    tyl=8, mina=[(0.0, "neutral"), (t_ws + 0.2, "radosc")])
    if t < t_ws + 0.15 and priem is not None:
        W.w_dloni(st, t, "schemat do emulatora", W.schemat(), priem, (0.15, 0.5), 40, rot=90 * q, napis=False)
    elif t < t_ws + 0.4:
        W.rzecz(st, t, "schemat w szczelinie", W.schemat(), sz[0] - 6 * (1 - A.okno(t, t_ws + 0.15, t_ws + 0.4)), sz[1], 40,
                W.U.RZEDY_WNETRZA["przy_scianie"] + 0.003, anchor=(0.5, 0.5), rot=90)
    if t >= t_ws:
        st.put(W.J.glow(), *geo(115, 120), W.U.RZEDY_WNETRZA["przy_scianie"] + 0.003, w=220, anchor=(0.5, 0.5), mode="add",
               alpha=0.25 * A.puls(t, t_ws, 0.1, 0.5, 0.6), shadow=None, tint=(0.4, 1.0, 0.45))
    # Jensen: podchodzi do PROTOTYPE, zrywa go, przechodzi pod FACTORY i przypina schemat
    xp, xf = KARTY[1][1], KARTY[2][1]
    ch = A.chod(t, (-0.4, 450), (t_zryw - 0.4, xp - 30), (t_zryw + 0.5, xp - 30), (t_przyp - 0.35, xf - 60), krok=7, pochyl=2)
    cel_z = (xp, Y_KART - 4)
    if t < t_zryw + 0.3:
        przod = A.siega(cel_z, t, t_zryw - 0.35, t_zryw, kat0=10)
        if t >= t_zryw:
            qq = A.gladko(A.okno(t, t_zryw, t_zryw + 0.3))
            przod = lambda szk, qq=qq: (cel_z[0] + 24 * qq, cel_z[1] + 26 * qq)  # szarpnięcie w dół i w bok, od twarzy
    else:
        przod = A.siega((cel_z[0] + 24, cel_z[1] + 26), t, t_zryw - 1, t_zryw - 0.99, t_zryw + 0.3, t_zryw + 0.6, kat0=10, luk=0)
    cel_f = (xf, Y_KART + 34)
    tyl = A.siega(cel_f, t, t_przyp - 0.35, t_przyp, t_przyp + 0.2, t_przyp + 0.55, kat0=12, reka="tyl")
    jen = K.lalka(st, t, "jensen_mlody", "jensen_mlody", flip=1, przod=przod, tyl=tyl, mina=[(0.0, "neutral"), (t_zryw, "zlosc"), (t_przyp, "radosc")],
                  **ch)
    if jen is not None:
        if t_zryw <= t < t_zryw + 0.3:
            W.w_dloni(st, t, "karta PROTOTYPE", karta_procesu("PROTOTYPE"), jen, (0.5, 0.2), 48)
        elif t >= t_zryw + 0.3:  # zerwana karta spada na podłogę
            k = A.okno(t, t_zryw + 0.3, t_zryw + 0.9)
            x0, y0 = cel_z[0] + 24, cel_z[1] + 34
            W.rzecz(st, t, "karta PROTOTYPE spada", karta_procesu("PROTOTYPE"), x0 + 70 * k, y0 + (650 - y0) * k * k, 48 - 26 * k, W.P_LALKI + 0.003,
                    anchor=(0.5, 0.5), rot=-200 * k + 15 * math.sin(k * 9), sy=1 - 0.5 * k)
        if t < t_przyp:
            W.w_dloni(st, t, "schemat w ręce", W.schemat(), jen, (0.5, 0.3), 58, reka="tyl")
    W.swiatlo(st, w, t, extra=(0.96, 1.0, 1.02))


def s_riva_przychod(st, w, t, T):
    """D: sumator na biurku, ręka księgowego od pierwszej klatki ciągnie korbę (kamera idzie w górę za taśmą); na „five million” taśma pokazuje $5M; na „eighty seven” korba
    kręci się szybko, taśma wystrzeliwuje długim zwojem z $87M, zielone iskry."""
    t_five, t_87 = sl("riva_przychod", "five"), sl("riva_przychod", "eighty")
    u_b = 1
    scena(st, w, t, prototyp=False, schemat_pod=True)  # od ikos_wyscig: PROTOTYPE zerwany, schemat pod FACTORY
    u = K.uk(st, t)
    sx, sy = u.powierzchnia(f"biurko {u_b}", "blat", 0.42)
    A.kadr(st, t, T, "D", na=(sx + 40, sy - 70), do=(sx + 30, sy - 110), ruch_="panorama", od=t_87 - 0.2, przez=1.2, seed=73,
           wstrzas=[(t_87 + 0.05, 3)], wejscie=(0, 40, 0.9))
    g = W.na_meblu(st, t, "sumator", sumator(), f"biurko {u_b}", 0.42, 70)
    # korba: jedno pociągnięcie co jakiś czas, na „eighty” szybkie obroty
    if t < t_87:
        obr = 0.4 * (A.okno(t, -0.1, 0.4) + A.okno(t, 1.2, 1.7) + A.okno(t, t_five - 0.4, t_five + 0.1))
    else:
        obr = 1.2 + 6 * (t - t_87)
    oś = g(180 - 26, 76)
    a = obr * 2 * math.pi
    r = 26
    kon = (oś[0] + r * math.cos(a), oś[1] + r * math.sin(a))
    p_s = u.obiekty[f"biurko {u_b}"]["p"] + 0.004
    st.line([oś, kon], p_s, width=4, color=(80, 80, 86), alpha=1.0)
    st.put(KL.spr("ręka księgowego", reka_ksiegowego()), kon[0] - 8, kon[1], p_s + 0.001, h=36, anchor=(28 / 240, 0.5), shadow=(3, 4, 5, 0.4),
           rot=-8 * math.sin(a))
    # taśma z rolki w górę
    linie = ["$1.2M", "$2.6M", "$3.9M"]
    if t >= t_five:
        linie.append("$5M")
    dl = 90
    if t >= t_87:
        k = A.ruch(A.okno(t, t_87, t_87 + 0.6), 0.1, 0.05)
        linie += [f"${v}M" for v in (12, 25, 40, 58, 71)][:int(5 * k)]
        if k >= 1:
            linie.append("$87M")
        dl = int(90 + 200 * k)
    top = g(80, 26)
    W.rzecz(st, t, "taśma", tasma(tuple(linie), dl), top[0], top[1], dl * 0.6, p_s - 0.0005, anchor=(0.5, 1.0),
            rot=4 * math.sin(t * 2) * (1 if t < t_87 else 0.3))
    if t >= t_87 + 0.6:
        W.SW.iskry(st, t, t_87 + 0.6, top[0], top[1] - dl * 0.55, seed=49, col=(0.55, 1.0, 0.55))
        st.put(W.J.glow(), top[0], top[1] - dl * 0.55, p_s + 0.002, w=140, anchor=(0.5, 0.5), mode="add",
               alpha=0.5 * A.puls(t, t_87 + 0.6, 0.1, 0.3, 0.5), shadow=None, tint=(0.45, 1.0, 0.5))
    W.swiatlo(st, w, t, extra=(1.0, 1.0, 1.0))


def s_riva_zegar(st, w, t, T):
    """Z, odjazd: kamera od pierwszej klatki jedzie z sumatora w górę na zegar 30 DAYS, który tyka nisko na ścianie; na „yet” pracownik sięga, żeby go zdjąć; na „kept” Jensen łapie
    go za rękę; na „thirty days” Jensen wiesza zegar wyżej i stuka w tabliczkę, uśmiecha się."""
    t_yet, t_kept, t_30 = sl("riva_zegar", "yet"), sl("riva_zegar", "kept"), sl("riva_zegar", "thirty")
    A.kadr(st, t, T, "Z", na=(480, 410), ruch_="odjazd", seed=74, wejscie=(0, 70, 1.0))
    t_zdj, t_wiesza = t_30 - 0.5, t_30 + 0.1
    zy = ZEGAR_Y_NISKO + (ZEGAR_Y_WYSOKO - ZEGAR_Y_NISKO) * A.gladko(A.okno(t, t_zdj, t_wiesza))  # Jensen przesuwa go po ścianie w górę
    scena(st, w, t, zegar_y=zy, monitory=(), prototyp=False, schemat_pod=True)  # jak po ikos_wyscig
    tab_dol = lambda y, dx=0: (ZEGAR_X + dx, y + ZEGAR_D * 1.42 - 10)  # chwyt: dół tabliczki 30 DAYS (dx — bok)
    # pracownik z prawej chwyta zegar za prawy bok; zatrzymany puszcza i cofa się
    cel_w = tab_dol(ZEGAR_Y_NISKO, 38)
    ch_w = A.chod(t, (t_kept + 0.5, 600), (t_kept + 1.0, 660), krok=6, pochyl=2)
    prac = K.lalka(st, t, "inzynier1", "inzynier1", flip=-1, przod=A.siega(cel_w, t, t_yet - 0.3, t_yet + 0.1, t_kept + 0.35, t_kept + 0.7, kat0=10),
                   mina=[(0.0, "neutral"), (t_kept + 0.05, "zdziwienie")], **ch_w)
    reka_w = prac["przod"]["dlon"] if prac is not None else cel_w
    # Jensen wchodzi z lewej, łapie pracownika za rękę, przesuwa zegar po ścianie wyżej i stuka w tabliczkę
    ch_j = A.chod(t, (t_yet - 0.3, 300), (t_kept - 0.4, 440), krok=7, pochyl=3)
    if t < t_kept + 0.35:
        przod = A.siega(lambda szk: (reka_w[0] - 4, reka_w[1] + 4), t, t_kept - 0.3, t_kept, kat0=10)
    elif t < t_zdj:  # z ręki pracownika prosto na lewy bok zegara (bez opuszczania ręki)
        q = A.gladko(A.okno(t, t_kept + 0.35, t_kept + 0.8))
        a, b = (reka_w[0] - 4, reka_w[1] + 4), tab_dol(ZEGAR_Y_NISKO, -38)
        przod = lambda szk, q=q: (a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q)
    elif t < t_wiesza:
        przod = lambda szk, y=zy: tab_dol(y, -38)
    else:
        stuk = 6 * abs(math.sin((t - t_wiesza - 0.3) * 14)) * A.puls(t, t_wiesza + 0.3, 0.05, 0.5, 0.1)
        przod = A.siega((ZEGAR_X - 30 + stuk, tab_dol(ZEGAR_Y_WYSOKO)[1] + 2), t, t_wiesza, t_wiesza + 0.3, T - 0.6, T - 0.2, kat0=10)
    K.lalka(st, t, "jensen_mlody", "jensen_mlody", flip=1, przod=przod, tyl=8,
            mina=[(0.0, "neutral"), (t_kept, "zlosc"), (t_wiesza + 0.3, "radosc")], kiwa=-4 * A.okno(t, t_wiesza, t_wiesza + 0.4), **ch_j)
    W.swiatlo(st, w, t, extra=(0.98, 1.0, 1.02))
