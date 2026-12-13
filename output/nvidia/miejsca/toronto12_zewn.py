"""Miejsce: dom rodziców Alexa Krizhevsky'ego w Toronto z zewnątrz, zimowa noc 2012 (PLAN_MIEJSC: toronto12_zewn).

Paleta: granat zimowej nocy, biel śniegu, ciepłe okna parteru, zielona poświata pokoju Alexa na piętrze. Piętrowy dom
z cegły ze spadzistym dachem: śnieg leży na całym dachu oprócz plamy nad pokojem Alexa (stopił go grzejący komputer,
z plamy paruje); przy rogu licznik prądu na ścianie; padający śnieg, zaśnieżone świerki. Ujęcie: alex_prad (Akt IV) —
żart Hintona: „we paid for the cards — his parents paid for the electricity”.
"""
import math
import random

import wspolne as W
from sypialnia12 import licznik, rachunek
from wspolne import A, K, KL, sl

MIEJSCE = "toronto12_zewn"
PLENER = True  # plener (reguła różnorodności: kontrola_scenografii.py)
FX0, FY0, FW, FH = 200, 100, 880, 504  # dom: x 200…1080, szczyt dachu y 100, ściana do ziemi (y 604)
DH = int(min(FW, FH) * 0.32)  # wysokość spadzistego dachu (KL.fasada)
OKNO_ALEXA = (760, 300, 890, 400)
OKNA = {"piętro": (390, 300, 520, 400), "salon": (300, 450, 450, 548), "kuchnia": (910, 450, 1040, 548)}  # kuchnia obok: pod oknem
DRZWI = (566, 430, 650, 604)                                                      # Alexa ściana (nie widać jego nóg)
LICZNIK = (722, 446)  # licznik prądu na ścianie między drzwiami a kuchnią (środek góry)
TOPNIEJE = (0.6, 0.86)  # odcinek dachu (ułamki szerokości) bez śniegu: nad pokojem Alexa
X_TATA = 880


def dach_y(u):
    """y krawędzi dachu w kadrze dla ułamka szerokości u."""
    return FY0 + DH * abs(u - 0.5) * 2


def dom():
    ark = lambda p: (p[0] - FX0, p[1] - FY0, p[2] - FX0, p[3] - FY0)  # noqa: E731
    return KL.fasada(FW, FH, (168, 112, 92), wzor="cegla", okna=[ark(o) for o in (OKNO_ALEXA, *OKNA.values())], drzwi=[ark(DRZWI)],
                     dach="spadzisty", dach_kol=(66, 58, 62), opaska=(236, 232, 224), cokol=(FH - 26, (110, 100, 96)),
                     seed=4801)


def snieg_dachu(seed=4831):
    """Gruba czapa śniegu na całym dachu (arkusz FW+40 × DH+40, przesunięty o 20 px w lewo) z ciemną, mokrą łatą
    stopionego śniegu nad pokojem Alexa (od krawędzi dachu do okapu, postrzępiony brzeg)."""
    r = random.Random(seed)
    ox = 20
    parts = [(KL.P([(ox - 16, DH + 12), (ox + FW / 2, -8), (ox + FW + 16, DH + 12)]), (234, 238, 248), dict(kind="gladki", edge=1, cien=0.25))]
    for k in range(14):  # nawis śniegu nad okapem
        x = ox - 10 + (FW + 20) * (k + 0.5) / 14
        parts.append((KL.E(x, DH + 10, 36, 9 + r.uniform(0, 5)), (238, 242, 250), dict(kind="gladki", edge=1, cien=0.2)))
    u0, u1 = TOPNIEJE
    brzeg = []
    for i in range(9):  # postrzępiony lewy brzeg łaty (od krawędzi dachu w dół do okapu)
        f = i / 8
        brzeg.append((ox + FW * u0 + r.uniform(-8, 8) + 14 * f, DH * abs(u0 - 0.5) * 2 + 4 + (DH - DH * abs(u0 - 0.5) * 2) * f))
    dol = [(ox + FW * (u0 + (u1 - u0) * f) + r.uniform(-4, 4), DH + 2 + r.uniform(-6, 2)) for f in (0.25, 0.5, 0.75)]
    prawy = [(ox + FW * u1 - 12, DH + 2), (ox + FW * u1 + r.uniform(-6, 6), DH * abs(u1 - 0.5) * 2 + 4)]
    parts.append((KL.P(brzeg + dol + prawy), (104, 90, 94), dict(kind="gladki", edge=1, cien=0.3, shade=0.2)))
    for k in range(4):  # mokry połysk dachówek
        y = DH * abs(u0 + 0.05 - 0.5) * 2 + 14 + 18 * k
        parts.append((KL.L([(ox + FW * (u0 + 0.06), y + 10), (ox + FW * (u1 - 0.04), y + 4)], 3), (150, 146, 160)))
    return KL.sklej(FW + 40, DH + 40, parts, seed)


def snieg_pada(st, t, n=90, seed=4803):
    """Płatki śniegu w całym kadrze: powoli w dół, z lekkim kołysaniem (alpha < 0,3 — nie zasłaniają twarzy)."""
    r = random.Random(seed)
    for _ in range(n):
        x0, y0, v, f = r.uniform(-100, 1380), r.uniform(0, 760), r.uniform(50, 90), r.uniform(0, 6.28)
        y = (y0 + v * t) % 780 - 30
        x = x0 + 14 * math.sin(t * 1.3 + f)
        st.line([(x, y), (x + 1.5, y + 2.5)], W.P.rekwizyty - 0.004, width=3.2, color=(236, 240, 250), alpha=0.28)


def scena(st, w, t, licznik_obr, para):
    W.niebo(st, "zima_noc", seed=4805, ksiezyc=(1700, 150))
    for x, h, sd in ((90, 500, 4807), (1190, 540, 4809)):  # zaśnieżone świerki za domem
        st.put(KL.spr(f"świerk {x}", KL.drzewo(h, "iglaste", snieg=True, seed=sd)), x, 604, W.P_SC - 0.03, h=h, anchor=(0.5, 1.0), shadow=None)
    jasno = {"piętro": 0.0, "salon": 1.0, "kuchnia": 1.0}
    W.wnetrza_okien(st, OKNA, jasno, cieplo=(238, 196, 120), ciemno=(40, 46, 70), seed=4811)
    x0, y0, x1, y1 = OKNO_ALEXA
    st.put(KL.spr("pokój Alexa", KL.wnetrze_za_oknem(160, 140, (150, 214, 164), meble=False, seed=4813)), (x0 + x1) / 2, y0 - 12,
           W.P_ZA_FASADA, w=160, anchor=(0.5, 0.0), shadow=None)
    st.put(KL.spr("dom Alexa", dom(), rim=2), FX0, FY0, W.P_SC, w=FW, anchor=(0.0, 0.0), shadow=(3, 6, 8, 0.4))
    st.put(KL.spr("śnieg na dachu", snieg_dachu(), rim=1), FX0 - 20, FY0, W.P_SC + 0.001, w=FW + 40, anchor=(0.0, 0.0), shadow=None)
    W.ramy_okien(st, OKNA, jasno, rama=(236, 232, 224), szpr=(2, 2), poswiata=0.28, smuga_y=650)
    W.ramy_okien(st, {"pokój Alexa": OKNO_ALEXA}, {"pokój Alexa": 1.0}, rama=(236, 232, 224), bez_szprosu=("pokój Alexa",),
                 tint=(0.55, 1.0, 0.6), poswiata=0.4 + 0.06 * math.sin(t * 7))  # komputer grzeje i świeci na zielono
    for k in range(4):  # para znad plamy stopionego śniegu
        u = TOPNIEJE[0] + (TOPNIEJE[1] - TOPNIEJE[0]) * (k + 0.5) / 4
        W.SW.para(st, t + 0.55 * k, FX0 + FW * u, (dach_y(u) + FY0 + DH) / 2, p=W.P_SC + 0.006, n=3, wys=110 + 60 * para,
                  alpha=0.36 + 0.25 * para, okres=2.6 - 0.8 * para, seed=4817 + k, h=30 + 12 * para)
    x0, y0, x1, y1 = DRZWI
    st.put(KL.spr("drzwi domu", KL.drzwi(int(x1 - x0), int(y1 - y0), (126, 42, 38), seed=4819)), x0, y1, W.P_SC + 0.002, w=x1 - x0,
           anchor=(0.0, 1.0), shadow=None)
    st.put(W.J.glow(), x1 + 18, y0 + 16, W.P_SC + 0.004, w=150, anchor=(0.5, 0.5), mode="add", alpha=0.34, shadow=None, tint=(1.0, 0.86, 0.6))
    W.deko(st, "licznik prądu", licznik(), LICZNIK[0], LICZNIK[1], h=100, napisy=False)
    a = t * licznik_obr * 2 * math.pi
    lx, ly = LICZNIK[0], LICZNIK[1] + 100 * 0.45
    st.line([(lx - math.cos(a) * 21, ly - math.sin(a) * 5), (lx + math.cos(a) * 21, ly + math.sin(a) * 5)], W.P_DEKO + 0.002,
            width=3.0, color=(40, 40, 44), alpha=0.9)
    W.podloga(st, KL.ulica(2800, 170, chodnik=0.55, asfalt=(196, 202, 216), plyty=(222, 226, 236), kraweznik=(236, 240, 248), linie=None,
                           snieg=True, seed=4821))
    W.pierwszy_plan(st, "krzaki", -30, y=726, w=440, h=120, kolor=(206, 214, 230), seed=4825)
    W.pierwszy_plan(st, "krzaki", 1330, y=726, w=360, h=100, kolor=(206, 214, 230), seed=4827)


def s_alex_prad(st, w, t, T):
    """PO: zimowa noc przed domem Alexa w Toronto; dach w śniegu, tylko nad zielonym oknem Alexa śnieg stopniał i paruje,
    Alex w oknie przy komputerze; licznik prądu na ścianie wiruje; kamera od pierwszej klatki sunie w prawo, z lewej idzie
    tata z kopertą rachunku; na „parents paid” rozkłada HYDRO BILL; na „electricity” robi wielkie oczy, licznik
    przyspiesza, para znad łaty bucha mocniej, kamera podskakuje."""
    t_wej, t_bill, t_el = sl("alex_prad", "we") - 0.2, sl("alex_prad", "parents"), sl("alex_prad", "electricity")
    A.kadr(st, t, T, "PO", na=(660, 400), ruch_="dojazd", pf=0.7, seed=14, wstrzas=[(t_el, 6)], wejscie=(-100, 0, 1.0))
    szyb = A.gladko(A.okno(t, t_el, t_el + 0.6))
    scena(st, w, t, licznik_obr=0.8 + 3.2 * szyb, para=szyb)
    K.lalka(st, t, "alex", "alex", 825, h=210, rzad="korytarz", y=520, flip=1, przod=12, tyl=8,
            kiwa=-4 * A.puls(t, t_el + 0.2, 0.2, 0.6, 0.4), mina=[(0.0, "neutral"), (t_el + 0.3, "radosc")])  # w oknie przy komputerze
    tor = ((t_wej, -150), (t_wej + 2.4, X_TATA))
    rozklada = A.ruch(A.okno(t, t_bill - 0.3, t_bill + 0.1))
    szk = K.lalka(st, t, "tata", "tata", flip=1, przod=30 + 45 * rozklada, tyl=8,
                  mina=[(0.0, "neutral"), (t_el, "zdziwienie")], **A.chod(t, *tor))
    if szk is not None:
        img = rachunek() if t >= t_bill - 0.1 else W.koperta(napis="HYDRO")
        W.w_dloni(st, t, "rachunek", img, szk, (0.5, 0.85 if t >= t_bill - 0.1 else 0.6), 60 + 30 * rozklada, rot=-8)
    snieg_pada(st, t)
    W.zawieszka_czas(st, t, "TORONTO, 2012", t0=0.2, trwanie=2.4, x=1010, y=100)
    W.swiatlo(st, w, t, dim=0.9, extra=(0.92, 0.95, 1.08))
