"""Miejsce: biurowiec NVIDII w Santa Clara z zewnątrz, zmierzch 1996 (PLAN_MIEJSC: biuro96_zewn).

Paleta: beż betonu, fiolet i róż nieba o zmierzchu, ciepłe okna, granat cieni. Dwukondygnacyjny biurowiec z płyt
z pasami okien, litery NVIDIA nad szklanymi drzwiami, palmy za dachem, parking z latarnią i autami.
Ujęcie: zwolnienia_96 (Akt I, scena poważna — zero gagów): połowa okien gaśnie jedno po drugim, ludzie z kartonami
wychodzą drzwiami w prawo, Jensen zostaje w oświetlonym oknie na piętrze.
"""
import math

import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "biuro96_zewn"
PLENER = True  # plener (reguła różnorodności: kontrola_scenografii.py)
FX0, FY0, FW, FH = 90, 140, 1100, 464  # fasada: x 90…1190, dach od y 140, ściana do ziemi (y 604)
DACH = 26
KOLUMNY = (170, 334, 498, 662, 826, 990)  # lewe krawędzie okien (szer. 120)
OKNA = {f"U{i}": (x, 200, x + 120, 300) for i, x in enumerate(KOLUMNY)}  # piętro
OKNA.update({f"L{i}": (KOLUMNY[i], 400, KOLUMNY[i] + 120, 510) for i in (0, 1, 4, 5)})  # parter (środek: drzwi)
DRZWI = (592, 410, 688, 604)
JENSEN_OKNO = "U0"
GASNA = ("L5", "U4", "L4", "U2", "L1")  # połowa okien (5 z 10) gaśnie, kolejno od prawej
CIEPLO = (1.0, 0.82, 0.54)
P_WNETRZE = W.P_SC - 0.012  # plan „korytarz”: za fasadą, widać go tylko przez otwory okien i drzwi
P_LUDZIE_W = W.P_SC - 0.006
P_PRZED = W.P_SC + 0.008  # chodnik tuż przed fasadą
Y_CHODNIK = 606


def _ark(prost):
    x0, y0, x1, y1 = prost
    return (x0 - FX0, y0 - FY0, x1 - FX0, y1 - FY0)


def fasada():
    return KL.fasada(FW, FH, (214, 200, 176), wzor="beton", okna=[_ark(o) for o in OKNA.values()], drzwi=[_ark(DRZWI)],
                     dach="plaski", dach_kol=(120, 112, 104), opaska=(232, 226, 212), cokol=(FH - 30, (150, 140, 126)),
                     seed=4501)


def chwile(t_lay):
    """Kolejne odejścia: (k, okno, ludzik wstaje, światło gaśnie, wychodzi z drzwi — po zejściu ze schodów, kiedy
    inżynierka z przodu minęła już drzwi)."""
    return [(k, o, t_lay + 0.2 + 0.62 * k, t_lay + 0.5 + 0.62 * k, t_lay + 1.35 + 0.62 * k) for k, o in enumerate(GASNA)]


def scena(st, w, t, t_lay):
    st.put(KL.spr("niebo zmierzch", KL.niebo(2800, 780, "zmierzch", seed=4503, gwiazdy=False)), W.CX, -60, W.P_WIDOK - 0.1,
           w=2800, anchor=(0.5, 0.0), shadow=None)
    for x, h, sd in ((40, 560, 4505), (1250, 600, 4507), (1330, 470, 4509)):  # palmy za dachem
        st.put(KL.spr(f"palma {x}", KL.drzewo(h, "palma", kolor=(44, 70, 62), seed=sd)), x, 604, W.P_SC - 0.03, h=h,
               anchor=(0.5, 1.0), shadow=None)
    gasnie = {o: tg for _, o, _, tg, _ in chwile(t_lay)}
    jasno = {o: 1.0 - A.gladko(A.okno(t, gasnie[o], gasnie[o] + 0.18)) if o in gasnie else 1.0 for o in OKNA}
    for o, (x0, y0, x1, y1) in OKNA.items():
        st.put(KL.spr("wnętrze ciepłe", KL.wnetrze_za_oknem(150, 150, (236, 200, 128), seed=4511)), (x0 + x1) / 2, y0 - 12,
               P_WNETRZE, w=150, anchor=(0.5, 0.0), shadow=None)
        if jasno[o] < 1.0:
            st.put(KL.spr("wnętrze ciemne", KL.wnetrze_za_oknem(150, 150, (46, 50, 76), sufit=False, seed=4511)), (x0 + x1) / 2,
                   y0 - 12, P_WNETRZE + 0.001, w=150, anchor=(0.5, 0.0), shadow=None, alpha=1.0 - jasno[o])
    st.put(KL.spr("hol", KL.wnetrze_za_oknem(120, 210, (240, 214, 150), meble=False, seed=4513)), 640, DRZWI[1] - 6, P_WNETRZE,
           w=120, anchor=(0.5, 0.0), shadow=None)
    st.put(KL.spr("fasada biura", fasada(), rim=2), FX0, FY0, W.P_SC, w=FW, anchor=(0.0, 0.0), shadow=(3, 6, 8, 0.4))
    for o, (x0, y0, x1, y1) in OKNA.items():
        szpr = (1, 1) if o == JENSEN_OKNO else (2, 1)  # w oknie Jensena bez szprosu przez twarz
        st.put(KL.spr(f"rama okna {szpr}", KL.okno(120, 100 if o.startswith("U") else 110, (196, 198, 204), szpr=szpr, seed=4515)),
               (x0 + x1) / 2, (y0 + y1) / 2, W.P_SC + 0.002, w=x1 - x0, anchor=(0.5, 0.5), shadow=None)
        if jasno[o] > 0.01:
            st.put(W.J.glow(), (x0 + x1) / 2, (y0 + y1) / 2, W.P_SC + 0.004, w=250, anchor=(0.5, 0.5), mode="add", alpha=0.3 * jasno[o],
                   shadow=None, tint=CIEPLO)
            st.put(KL.spr("smuga z okna", KL.plama(240, 60, (255, 226, 170))), (x0 + x1) / 2 + 30, 640 if o.startswith("L") else 622,
                   W.P.droga + 0.002, w=240, anchor=(0.5, 0.5), mode="add", alpha=0.22 * jasno[o], shadow=None)
    x0, y0, x1, y1 = DRZWI
    st.put(KL.spr("drzwi biura", KL.okno(96, 194, (196, 198, 204), szpr=(1, 2), seed=4517)), (x0 + x1) / 2, (y0 + y1) / 2,
           W.P_SC + 0.002, w=x1 - x0, anchor=(0.5, 0.5), shadow=None)
    st.put(W.J.glow(), 640, 500, W.P_SC + 0.004, w=300, anchor=(0.5, 0.5), mode="add", alpha=0.32, shadow=None, tint=CIEPLO)
    W.deko(st, "litery NVIDIA", KL.szyld(240, 46, "NVIDIA", styl="litery", kolor=(66, 72, 78), seed=4519), 640, 338, h=46)
    W.podloga(st, KL.ulica(2800, 170, chodnik=0.22, asfalt=(58, 58, 68), plyty=(168, 160, 150), linie="parking", seed=4521))
    return jasno


def _ludzie_w_oknach(st, t, t_lay, jasno):
    """Sylwetki przy biurkach w oknach: kto odchodzi, wstaje i znika, zanim zgaśnie światło; okno Jensena — lalka."""
    wstaje = {o: tw for _, o, tw, _, _ in chwile(t_lay)}
    barwy = ((72, 66, 70), (60, 74, 100), (104, 72, 62), (80, 86, 70))
    for i, (o, (x0, y0, x1, y1)) in enumerate(OKNA.items()):
        if o == JENSEN_OKNO:
            continue
        a = 1.0 - A.gladko(A.okno(t, wstaje[o], wstaje[o] + 0.25)) if o in wstaje else 1.0
        if a <= 0.01:
            continue
        dx = 22 * A.gladko(A.okno(t, wstaje[o], wstaje[o] + 0.25)) if o in wstaje else 0.0
        st.put(KL.spr(f"sylwetka w oknie {i}", KL.sylwetka(112, barwy[i % 4], "stoi", seed=4531 + i)), x0 + 40 + (i * 23) % 40 + dx,
               y1 + 26, P_LUDZIE_W, h=112, anchor=(0.5, 1.0), shadow=None, alpha=a)


def _wychodza(st, t, t_lay):
    """Ludzie z kartonami wychodzą szklanymi drzwiami i idą chodnikiem w prawo (mali — przy fasadzie)."""
    barwy = ((92, 80, 76), (64, 80, 108), (110, 84, 64), (78, 88, 74), (96, 70, 86))
    for k, _, _, _, tw in chwile(t_lay):
        if t < tw:
            continue
        a = A.gladko(A.okno(t, tw, tw + 0.3))  # wyłania się z jasnego holu
        x = 640 + 175 * max(0.0, t - tw - 0.15)
        hop = 3 * abs(math.sin((t - tw) * 9.0))  # krok
        st.put(KL.spr(f"wychodzi {k}", KL.sylwetka(150 + 8 * (k % 2), barwy[k], "karton", seed=4541 + k)), x, Y_CHODNIK - hop,
               P_PRZED, h=150 + 8 * (k % 2), anchor=(0.5, 1.0), shadow=None, alpha=a)


def otoczenie(st, t):
    """Parking: auta przy biurowcu, latarnia z plamą światła, krzaki w rogach kadru."""
    for i, (x, kol, styl) in enumerate(((250, (120, 44, 44), "sedan"), (1040, (70, 96, 130), "kombi"), (1420, (196, 186, 160), "sedan"))):
        W.mebel(st, t, f"auto {i}", f"b96z_auto_{i}", (KL.auto(kolor=kol, styl=styl, seed=4551 + i), {}), x, 150, rzad="przy_scianie")
    W.deko(st, "latarnia", KL.latarnia(560, seed=4553), 1230, 150, h=560, p=W.P.wzgorza + 0.004, rim=1, napisy=False)
    st.put(W.J.glow(), 1294, 182, W.P.wzgorza + 0.006, w=300, anchor=(0.5, 0.5), mode="add", alpha=0.34, shadow=None,
           tint=(1.0, 0.86, 0.6))
    st.put(KL.spr("snop latarni", KL.snop(300, 520, (255, 226, 170))), 1294, 186, W.P.wzgorza + 0.005, w=300, anchor=(0.5, 0.0),
           mode="add", alpha=0.3, shadow=None)
    st.put(KL.spr("plama latarni", KL.plama(460, 90, (255, 226, 170))), 1294, 700, W.P.wzgorza + 0.002, w=460, anchor=(0.5, 0.5),
           mode="add", alpha=0.35, shadow=None)
    for x, sd in ((-40, 4557), (1330, 4559)):
        st.put(KL.spr(f"krzaki {x}", KL.pierwszy_plan("krzaki", 520, 150, (34, 46, 40), seed=sd)), x, 720 + KL.KRZAKI_ZAPAS, W.P.rampa + 0.01, w=520,
               anchor=(0.5, 1.0), shadow=None)


def s_zwolnienia_96(st, w, t, T):
    """PO, scena poważna, zmierzch: SANTA CLARA, 1996; biurowiec NVIDII z dziesięcioma ciepłymi oknami, od pierwszej
    klatki inżynierka z kartonem idzie przez parking w prawo; na „lay off” w oknach ludzie wstają, połowa okien gaśnie
    jedno po drugim, z drzwi wychodzą kolejni z kartonami w prawo; Jensen w oknie na piętrze patrzy za nimi; kamera
    odjeżdża."""
    t_lay = sl("zwolnienia_96", "lay")
    A.kadr(st, t, T, "PO", na=(640, 380), ruch_="odjazd", pf=0.66, seed=71)
    jasno = scena(st, w, t, t_lay)
    _ludzie_w_oknach(st, t, t_lay, jasno)
    K.lalka(st, t, "jensen_mlody", "jensen_mlody", 236, h=168, rzad="korytarz", y=392, flip=1, przod=6, tyl=6,
            kiwa=4 + 4 * A.okno(t, t_lay, t_lay + 1.0), lean=1.5 * A.okno(t, t_lay, T), mina="neutral")
    _wychodza(st, t, t_lay)
    otoczenie(st, t)
    ch = A.chod(t, (0.0, -140), (4.6, 1480), krok=6, pochyl=2)  # mija drzwi do ok. 2,5 s
    szk = K.lalka(st, t, "inzynierka", "inzynierka", flip=1, przod=lambda s: A.niesie(s, 0.5, "przod", 34), tyl=34, kiwa=6,
                  mina="neutral", **ch)
    if szk is not None:
        W.w_dloni(st, t, "karton w rękach", KL.karton(160, 120, otwarty=True, seed=4561), szk, (0.75, 0.35), 50, napis=False)
    W.zawieszka_czas(st, t, "SANTA CLARA, 1996", t0=0.2, trwanie=2.6, x=640, y=96)
    W.swiatlo(st, w, t, dim=0.9 - 0.06 * A.okno(t, t_lay, T), extra=(0.98, 0.9, 1.04))
