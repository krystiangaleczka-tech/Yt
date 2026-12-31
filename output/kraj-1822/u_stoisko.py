"""Miejsce „stoisko”: to samo stoisko co w ujęciu 1, widziane z ulicy (drozej, mieszkac)."""
import math

import ludzie as LD
import ruch as M
import rysunki_kraj as D
import rzeczy as RZ
import tlum as T
import u_pracownia as PR
from rysunki_kraj import ATRAMENT, CZERW, KREM, ZLOTO, hat, kawalek, klej, napis, nowy, pr_
from wspolne import Kamera, arkusz, back, clamp, drga, ease, klad, koniec, krzywa, lerp, mrugniecie, plotno, pr, sh, szum, tor, wej, winieta, wyh, zrob

RY = arkusz()
S, ZIE = 0.60, 966
PAS = ZIE - (M.BIODRO - 4) * S
KX, KY = 350, 752  # środek lady i wysokość blatu
SLIW = (1.0, 0.92, 1.12)  # londyński zmierzch jak w ujęciu 1


# ---------- dekoracja ----------
@RY
def kram():
    """Lada stoiska widziana z ulicy: zielone deski, jasny blat. Kotwica: środek tylnej krawędzi blatu."""
    w, h = 640, 236
    im = nowy(w, h)
    im = klej(im, kawalek(w, h, pr_(26, 34, w - 26, h - 6), (58, 92, 78), 101, edge=4))
    RZ.kr(im, [((x, 44), (x + 1, h - 10)) for x in range(66, w - 30, 64)], (26, 46, 40), 0.9, 3)
    hat(im, 40, 60, 40, 15, 0, 6, 20, (22, 42, 36), 0.45, 1.8)
    im = klej(im, kawalek(w, h, [(24, 4), (w - 24, 4), (w - 4, 44), (4, 44)], (196, 142, 88), 102, edge=4))
    RZ.kr(im, [((60 + j * 92, 18 + (j % 2) * 12), (124 + j * 92, 19 + (j % 2) * 12)) for j in range(6)], (112, 70, 42), 0.6, 2)
    return zrob(im, (w / 2, 6), 1.0, kontur=2.8)[0]


@RY
def tablica():
    """Sztaluga z tablicą „1 ACRE”; miejsce na kartę z ceną niżej. Kotwica: środek tablicy."""
    w, h, cx, cy = 340, 620, 170, 180
    im = nowy(w, h)
    for x0, x1 in ((110, 52), (230, 288)):
        im = klej(im, kawalek(w, h, [(x0 - 9, 20), (x0 + 9, 20), (x1 + 9, 606), (x1 - 9, 606)], (120, 78, 48), 111 + x0, edge=3))
    im = klej(im, kawalek(w, h, pr_(74, 440, 266, 456), (120, 78, 48), 113, edge=2))
    im = klej(im, kawalek(w, h, pr_(10, 40, w - 10, 336), (138, 90, 54), 114, edge=5))
    im = klej(im, kawalek(w, h, pr_(26, 56, w - 26, 320), (56, 66, 62), 115, "gladki", edge=3))
    napis(im, "1 ACRE", cx, 100, 58, KREM)
    RZ.kr(im, [((60, 138), (280, 136))], KREM, 0.7, 4)
    return zrob(im, (cx, cy), 1.0, kontur=2.8)[0]


def ulica(can, t, kam, ziem=868):
    """Londyn o zmierzchu: katedra, kamienice z oknami, dym, latarnie, bruk."""
    klad(can, D.katedra(), -120, 900, kam, 0.42, 0, 1.12, 1.12)
    for i, (v, x, s) in enumerate(((2, -980, 1.0), (0, -770, 0.95), (1, -560, 0.94), (3, -330, 1.0), (0, -110, 0.92), (2, 130, 1.02), (1, 360, 0.94), (0, 580, 0.9), (3, 800, 1.0), (2, 1030, 0.98), (1, 1260, 1.04), (0, 1480, 0.94), (3, 1700, 1.0), (2, 1930, 1.0), (1, 2150, 0.96))):
        klad(can, D.dom(v), x, 900, kam, 0.72, 0, s, s)
    for i, (x, y, od) in enumerate(((-520, 330, 0.0), (400, 350, 0.45), (1290, 300, 0.7))):
        for j in range(3):
            u = (t * 0.22 + od + j / 3) % 1
            klad(can, D.dym((i + j) % 2), x + 60 * u + 8 * math.sin(t * 1.4 + j), y - 150 * u, kam, 0.72, 14 * u, 0.4 + 0.7 * u, 0.4 + 0.7 * u, 0.85 * math.sin(math.pi * u))
    for x in (-560, 1440, 3300):
        klad(can, RZ.odcien(RZ.bruk(), (1.05, 0.86, 1.12)), x, ziem, kam, 1, 0, 1.06, 1)
    for x in (-660, 1090, 1960):
        klad(can, D.latarnia(), x, 900, kam, 0.94, 0, 1 + 0.004 * math.sin(t * 19), 1)


PAL_X, PAL_Y = KX - 0.62 * 350 + 0.62 * D.PAL[0], 268 - 0.62 * 50 + 0.62 * D.PAL[1]


def stragan(can, t, v, kam, kat=6, wstrzas=0.0, szyld=None, mark=None):
    """Słupy, mapa z krzywo zatrzaśniętym pałacem (jak na końcu ujęcia 1), markiza i szyld. kat: obrót pałacu na zawiasie."""
    for x in (KX - 318, KX + 318):
        klad(can, D.slup(), x, 176, kam, 1, 0, 1, 1.02)
    if kat < -14:  # pałac odchylony: za dziurą dżungla
        klad(can, D.dzungla(), PAL_X, PAL_Y, kam, 0.99, 1.2 * math.sin(t * 1.7), 0.50, 0.50)
    klad(can, D.mapa(), KX, 268, kam, 1, 0.5 * math.sin(t * 1.3) + wstrzas, 0.62, 0.62)
    if kat < -14:
        for i, (x, y, rot, s) in enumerate(((-40, 44, 172, 0.5), (36, 40, 26, 0.36), (-16, -26, 226, 0.4))):
            klad(can, D.lisc(i), PAL_X + x, PAL_Y + y, kam, 1.0, rot + 5 * math.sin(t * 3.1 + i * 1.7), s, s)
    klad(can, D.palac()[v], PAL_X + 0.62 * D.ZAWIAS[0], PAL_Y + 0.62 * D.ZAWIAS[1], kam, 1.0, kat + wstrzas, 0.62, 0.62)
    klad(can, D.walek(), KX, 268, kam, 1, wstrzas, 0.66, 0.8)
    klad(can, mark or D.markiza(), KX, 214, kam, 1.0, 0, 0.60, (1 + 0.02 * math.sin(t * 2.2)) * 0.92)
    klad(can, szyld or D.szyld()[v], KX, 92, kam, 1.0, 0.8 * math.sin(t * 1.6) + 2 * wstrzas, 0.98, 0.98)


# ---------- drozej ----------
# słowa lektora: works 0,3 · You raise 1,1 · price 1,9 · keep 3,0 · buying 3,4 (dalej cisza do 5,2)
PLIK, DZIALA, BIEG, KARTA1, WIWAT, KARTA2, TLUM, OKO = 0.10, 0.34, 0.92, 1.36, 1.98, 2.62, 2.90, 4.06
TAB = (-330, 560)
HB = -104  # bohater przy tablicy
KOLEJKA = [("bankier0", 0.0), ("bankier2", 0.0), ("bankier1", 0.0), ("kupiec", 1.98), ("dama", 2.14), ("lekarz", 2.90), ("kupiec", 3.02), ("bankier0", 3.10), ("dama", 3.20), ("bankier1", 3.28), ("lekarz", 3.36), ("bankier2", 3.46)]
TONY = [None, None, None, None, None, None, (0.92, 0.90, 0.94), (1.06, 0.97, 0.92), (0.90, 0.90, 0.98), (0.96, 0.94, 0.90), (1.05, 0.98, 0.90), (0.88, 0.88, 0.96)]
KOLX = lambda i: 792 + 150 * i
WORKI = [(DZIALA, 0), (WIWAT + 0.30, 0), (WIWAT + 0.46, 1), (TLUM + 0.16, 2), (TLUM + 0.34, 1), (TLUM + 0.52, 0), (TLUM + 0.72, 2), (TLUM + 0.92, 1)]
STOS = [(470, 0), (556, 0), (512, 78), (400, 0), (438, 76), (476, 150), (596, 74), (556, 146)]


def kam_drozej(t):
    x, y, z = M.kam_tor(t, [(0, (250, 640, 1.95)), (0.56, (250, 640, 2.0)), (0.72, (400, 566, 0.98), wyh), (BIEG + 0.10, (400, 566, 0.98)), (KARTA1 - 0.06, (-130, 600, 1.56), wyh), (1.58, (-130, 600, 1.60)), (1.74, (600, 590, 1.16), wyh), (KARTA2 - 0.30, (610, 590, 1.16)),
                      (KARTA2 - 0.08, (-130, 590, 1.50), wyh), (TLUM - 0.02, (-130, 590, 1.52)), (TLUM + 0.30, (860, 414, 0.64), wyh), (OKO - 0.10, (880, 412, 0.625)), (OKO + 0.12, (190, 560, 1.20), wyh), (4.88, (200, 562, 1.20)), (5.06, (532, 600, 1.20), wyh), (6, (532, 600, 1.20))])  # koniec: trzej panowie w tym samym miejscu kadru co przed bankiem
    d = sum(a * math.exp(-9 * (t - t0)) * (t > t0) for t0, a in ((PLIK, 6), (KARTA1, 9), (KARTA2, 9), (OKO + 0.3, 5)))
    return Kamera(x, y, z, M.SPOKOJ * d * math.sin(t * 71), M.SPOKOJ * d * math.cos(t * 59))


def cena_na_tablicy(can, t, kam):
    """2s 3d → 2s 6d → 4s: nowa karta przybita na starą, stara wypada spod niej."""
    y = TAB[1] + 62
    r = drga(t, KARTA1, 5, 4, 4) + drga(t, KARTA2, 6, 4, 4)
    klad(can, tablica(), *TAB, kam, 1, r)
    for txt, od, do, k in (("2s 3d", -1, KARTA1, 0), ("2s 6d", KARTA1, KARTA2, 1), ("4s", KARTA2, 99, 2)):
        if t < od:
            continue
        u = max(0, t - do)
        if u < 0.7:
            klad(can, T.karta(txt, 78), TAB[0] - 130 * u, y - 190 * u + 1500 * u * u, kam, 1.0 if u == 0 else 1.03, r + (0, -4, 3)[k] - 260 * u, 1, 1)


def drozej(t):
    """Plik banknotów Poyais ląduje na ladzie, obok worek £ · odjazd: kolejka trzech panów · bohater biegnie do tablicy i przybija wyższą cenę, wszyscy zamierają · kolejka wiwatuje i rośnie ·
    przybija jeszcze wyższą · odjazd: kolejka na całą ulicę, worki lecą na ladę · bohater obok stosu pieniędzy patrzy na nas, banknot siada mu na głowie."""
    kam = kam_drozej(t)
    v = int(t * 8 + 1e-6) % 3
    can = plotno((116, 92, 128), 11)
    ulica(can, t, kam)
    ws = drga(t, OKO + 0.3, 1.4, 4, 5)
    stragan(can, t, v, kam, wstrzas=ws)
    klad(can, kram(), KX, KY, kam, 1)
    cena_na_tablicy(can, t, kam)
    # pliki banknotów na sprzedaż i worki kupujących
    for j, (x, od) in enumerate(((168, PLIK), (262, -1), (330, -1))):
        if t > od - 0.12:
            k = wej(pr(t, od - 0.12, 0.12)) if j == 0 else 1
            d = 0.10 * drga(t, od, 1, 5, 7) if j == 0 else 0
            klad(can, T.plik(5 if j != 1 else 7), x, KY + 34 - 300 * (1 - k), kam, 1.0, 0, 0.44 * (1 + d), 0.62 * (1 - d))
    for i, ((a, kto), (x, dy)) in enumerate(zip(WORKI, STOS)):
        st = (KOLX(kto) - 60, 560) if i else (x + 90, 420)
        q = T.lot(t, a - 0.26, 0.26, st, (x, KY + 36 - dy), 60 if i else 0)
        if q:
            d = 0.12 * drga(t, a, 1, 5, 7)
            klad(can, RZ.worek(i % 2), q[0], q[1], kam, 1.0, 260 * (1 - q[2]) * (i > 0), 0.62 * (1 + d), 0.62 * (1 - d))
    if t > OKO - 0.1:  # stos ciągle rośnie
        for j in range(5):
            x = 420 + 44 * j
            q = T.lot(t, OKO + 0.02 + 0.14 * j, 0.3, (1000, 520), (x, KY + 30 - (150, 226, 230, 222, 214)[j]), 70)
            if q:
                klad(can, RZ.worek(j % 2), q[0], q[1], kam, 1.0, 200 * (1 - q[2]), 0.62, 0.62)
    # kolejka
    for i in range(len(KOLEJKA) - 1, -1, -1):
        kto, od = KOLEJKA[i]
        if t < od:
            continue
        u = pr(t, od, 0.46)
        x = KOLX(i) + 1000 * (1 - u) * (od > 0)
        cisza = KARTA1 - 0.04 < t < WIWAT + 0.03 * i and od == 0
        cisza2 = KARTA2 <= t < TLUM + 0.02 * i and od < KARTA2
        if od > 0 and u < 1:
            T.idzie(can, t, kam, kto, x, ZIE + 2 * (i % 2), S * (0.98 + 0.03 * (i % 3)), -1, 2.6, 0.2 * i, "radosc", "gora", ton=TONY[i])
            continue
        skacze = not (cisza or cisza2)
        sk = 26 * abs(math.sin(t * 8.4 + i * 1.1)) if skacze and t > (0.3 if od == 0 else 0) else 0
        mi, re = ("zdziwienie", "") if cisza or cisza2 else ("radosc", "kasa" if (i + int(t * 1.6)) % 3 or t > TLUM else "gora")
        T.stoi(can, kam, kto, x, ZIE + 2 * (i % 2) - sk, S * (0.98 + 0.03 * (i % 3)), -1, mi, re, rot=-3 * math.sin(t * 6 + i) if skacze else (4 if i % 2 else -4), ton=TONY[i], wz=1)
        if t > TLUM + 0.3:
            for j in range(1):  # banknoty lecą z kolejki w stronę lady
                q = T.lot(t, TLUM + 0.3 + ((i * 5 + j * 3) % 9) * 0.11, 0.5, (x - 60, 560), (470 + 20 * (i % 4), KY - 90 - 20 * (i % 3)), 90)
                if q and q[2] < 1:
                    klad(can, T.funt(), q[0], q[1], kam, 1.02, 400 * q[2] + 40 * i, 0.6, 0.6 * (0.4 + 0.6 * abs(math.cos(q[2] * 9))))
    bohater_dr(can, t, v, kam)
    winieta(can, sila=140)
    im = koniec(can, kam)
    return M.smuga(im, kam_drozej(t - 1 / 24), kam) if t > 0.05 else im


def bohater_dr(can, t, v, kam):
    x = tor(t, [(0, -4), (BIEG, -4), (KARTA1 - 0.10, HB, lambda u: u), (TLUM + 0.05, HB), (TLUM + 0.55, -30), (9, -30)])
    p = dict(s=S, kier=-1 if BIEG < t < TLUM else 1, sq=0.008 * math.sin(t * 3))
    if t < DZIALA + 0.24:  # przybija plik do lady
        k = pr(t, PLIK - 0.10, 0.10)
        p.update(wP=(lerp(196, 262, k), lerp(-300, -46, k)), lean=lerp(-4, 9, k), mina="neutral" if t < DZIALA else "radosc", wz=(6, 4), grot=6 * k)
    elif t < BIEG:  # cieszy się z pierwszego worka
        p.update(mina="radosc", skok=34 * abs(math.sin((t - 0.58) * 9.2)), wP=(206, -440 - 40 * math.sin(t * 20)), wL=(-206, -440 + 40 * math.sin(t * 20)), dP="otwarta", dL="otwarta")
    elif t < KARTA1 - 0.10:
        p.update(chod=(t - BIEG) * 3.0, dlk=104, wys=74, lean=-8, wz=(-6, 0))
    elif t < TLUM + 0.05:  # przybija kartę, zerka na kolejkę, przybija drugą
        a = KARTA1 if t < WIWAT else KARTA2
        z = pr(t, a - 0.24, 0.12)
        k = wej(pr(t, a - 0.07, 0.07))
        b = pr(t, a + 0.16, 0.14)
        u, w = tor(t, [(a - 0.24, (-206, -420)), (a - 0.08, (-196, -500)), (a, (-262, -266), wej), (a + 0.16, (-262, -266)), (a + 0.32, (-150, 20))])
        p.update(wL=(u, w), skok=(50 if a == KARTA2 else 26) * math.sin(math.pi * pr(t, a - 0.22, 0.26)), lean=lerp(6 * z, -11, k) * (1 - b), wz=(-6, 0), mina="neutral")
        if KARTA1 + 0.22 < t < KARTA2 - 0.26:  # wstrzymany oddech, potem ulga
            cis = t < WIWAT + 0.06
            p.update(mina="zdziwienie" if cis else "radosc", wz=(6, 0), grot=8 if cis else 0, sq=0.05 if cis else 0.01, skok=0 if cis else 30 * abs(math.sin((t - WIWAT) * 9)))
            if not cis:
                p["wP"], p["dP"] = (206, -440), "otwarta"
                p["wL"], p["dL"] = (-206, -440), "otwarta"
    elif t < OKO:
        p.update(chod=(t - TLUM) * 2.0 if t < TLUM + 0.55 else None, dlk=70, mina="radosc" if t > TLUM + 0.5 else "neutral", wz=(6, 0))
        if t > TLUM + 0.55:
            p.update(wP=(206, -440 - 40 * math.sin(t * 18)), wL=(-206, -440 + 40 * math.sin(t * 18)), dP="otwarta", dL="otwarta", skok=26 * abs(math.sin(t * 9)))
    else:  # patrzy na nas
        p.update(mina="neutral", wz=(6, 0) if t < OKO + 0.3 else (0.01, 0), mrug=mrugniecie(t, OKO + 0.28, OKO + 0.86), grot=tor(t, [(OKO, 6), (OKO + 0.3, 6), (OKO + 0.42, 0, wyh), (9, 0)]))
    p["grot"] = p.get("grot", 0) + szum(t, 3, 1.2)
    info = M.cialo(can, t, v, kam, x, ZIE + 10, p)
    M.kurzy(can, t, KARTA1 - 0.1, HB + 30, ZIE + 12, kam, 0.6, ton=(1.0, 0.9, 1.1))
    # karta w dłoni przed przybiciem
    for a, txt in ((KARTA1, "2s 6d"), (KARTA2, "4s")):
        if a - 0.26 < t < a:
            d = info["rece"]["L"]["dlon"]
            klad(can, T.karta(txt, 78), d[0] - 30, d[1] - 40, kam, 1.02, lerp(-20, 0, pr(t, a - 0.2, 0.2)), 0.9, 0.9)
    q = T.lot(t, OKO + 0.10, 0.42, (240, 250), (info["czub"][0], info["czub"][1] + 24), 40)
    if q:
        klad(can, T.funt(), q[0], q[1] + 10, kam, 1.03, 6 + 200 * (1 - q[2]) + info["czub"][2], 0.72, 0.72 * (0.5 + 0.5 * abs(math.cos(q[2] * 7)) if q[2] < 1 else 0.9))


def dz_drozej(S_):
    from dzwieki import dzwon, moneta, papier, pop, stuk, swist, szum as sz
    S_.dodaj(sz(S_.T, 150, 900), 0, 0.03)
    S_.dodaj(stuk(150, 0.2), PLIK, 0.8, 160)
    S_.dodaj(papier(0.12), PLIK, 0.3, 160)
    for i, (a, _) in enumerate(WORKI):
        S_.dodaj(stuk(190 + 12 * (i % 3), 0.14), a, 0.42, 480)
        S_.dodaj(moneta(2300 + 160 * (i % 4)), a + 0.02, 0.15, 480)
    S_.dodaj(swist(0.2), 0.56, 0.3)
    for j in range(4):
        S_.dodaj(stuk(280 + 30 * (j % 2), 0.05), BIEG + 0.05 + 0.10 * j, 0.24, -20 - 40 * j)
    for a in (KARTA1, KARTA2):
        S_.dodaj(swist(0.14), a - 0.14, 0.28, -300)
        S_.dodaj(stuk(210, 0.16), a, 0.8, -300)
        S_.dodaj(papier(0.18), a + 0.02, 0.3, -300)
    S_.dodaj(sz(0.5, 200, 700, lambda u: 1 - u), KARTA1 + 0.1, 0.05, 800)
    for i in range(12):
        S_.dodaj(pop(360 + 45 * (i % 5)), max(WIWAT + 0.04 * i, KOLEJKA[i][1] + 0.4), 0.16, KOLX(i))
    for j, f in enumerate((784, 988, 1175)):
        S_.dodaj(dzwon(f, 0.7, 6), WIWAT + 0.06 * j, 0.10, 700)
        S_.dodaj(dzwon(f * 1.33, 0.8, 5), TLUM + 0.10 + 0.07 * j, 0.10, 900)
    S_.dodaj(swist(0.32, 200, 1800), TLUM, 0.4, 700)
    for j in range(8):
        S_.dodaj(papier(0.08), TLUM + 0.4 + 0.11 * j, 0.16, 900 - 60 * j)
    S_.dodaj(swist(0.2), OKO - 0.08, 0.3)
    for j in range(5):
        S_.dodaj(stuk(190 + 14 * j, 0.12), OKO + 0.32 + 0.14 * j, 0.28, 500)
    S_.dodaj(papier(0.1), OKO + 0.52, 0.3, -20)


# ---------- mieszkac ----------
# słowa lektora: one 0,1 · problem 0,7 · selling land 1,5–1,9 · Some people 2,3–2,7 · want to 3,0–3,4 · live on it 3,8–4,6
PUK, W1, W2, W3, RODZ, DOMEK, ODPADA, ZASL, OKO2 = 0.62, 1.42, 1.70, 1.94, 2.28, 3.52, 4.40, 4.86, 5.44
FX = 122  # krzywa flaga na ladzie


@RY
def flaga_krzywa(co):
    """Nasza flaga po przejściach: "dol" = patyk z taśmą (kotwica: dół), "gora" = złamana góra z płótnem (kotwica: miejsce złamania)."""
    if co == "gora":
        w, h = 250, 190
        im = kawalek(w, h, [(16, 6), (28, 6), (30, 176), (18, 184), (14, 172)], (150, 100, 62), 151, edge=2)
        im = klej(im, kawalek(w, h, krzywa([(26, 16), (90, 8), (160, 24), (240, 12), (236, 132), (160, 144), (90, 126), (26, 136)], 6), (250, 246, 232), 152, "gladki", edge=4))
        im = klej(im, kawalek(w, h, krzywa([(26, 62), (90, 52), (160, 68), (238, 56), (237, 86), (160, 98), (90, 82), (26, 92)], 6), (64, 148, 84), 153, "gladki", edge=2), 0.25)
        im = klej(im, kawalek(w, h, [(116, 12), (146, 18), (146, 138), (116, 132)], (64, 148, 84), 154, "gladki", edge=2), 0.25)
        return zrob(im, (22, 178), 1.0, kontur=2.6)[0]
    im = kawalek(90, 130, [(36, 10), (48, 6), (50, 104), (43, 124), (37, 104)], (150, 100, 62), 155, edge=2)
    return zrob(im, (43, 122), 1.0, kontur=2.6)[0]


@RY
def tasma():
    """Kawałek taśmy. Kotwica: środek."""
    im = kawalek(84, 40, [(6, 9), (12, 14), (8, 20), (14, 26), (8, 33), (76, 30), (72, 24), (78, 18), (72, 12), (78, 6)], (238, 226, 168), 156, "gladki", edge=2)
    return zrob(im, (42, 20), 1.0, kontur=2.0)[0]


def krzywa_flaga(can, kam, x, y, rot, s, par=1.02, klap=0.0, tasmy=2):
    """Flaga ze złamanym drzewcem: dół stoi, góra leży krzywo na taśmie; klap = dodatkowe przechylenie góry."""
    r = math.radians(rot)
    klad(can, flaga_krzywa("dol"), x, y, kam, par, rot, s, s)
    gx, gy = x + math.sin(r) * 100 * s, y - math.cos(r) * 100 * s
    klad(can, flaga_krzywa("gora"), gx, gy, kam, par, rot + 24 + klap, s, s)
    for j in range(tasmy):
        klad(can, tasma(), gx + (3 - 5 * j) * s, gy + (4 + 20 * j) * s, kam, par, -20 + 34 * j + rot, s * 0.9, s * 0.9)


def _start_mi():
    """Flaga na taśmie tam, gdzie kończy ujęcie „polowa”."""
    import u_ameryka as AM
    return M.wprost(M.kadr_za(AM.kam_polowa(7.70), (AM.FL[0], AM.FL[1] + 10), (FX, KY + 22), 0.78 / 0.62), (440, 590, 1.18))


def kam_mieszkac(t):
    p0 = _start_mi()
    x, y, z = M.kam_tor(t, [(0, p0), (PUK + 0.34, p0), (PUK + 0.54, (430, 590, 1.18), wyh), (RODZ, (440, 590, 1.2)), (RODZ + 0.22, (640, 596, 1.40), wyh), (DOMEK - 0.10, (640, 596, 1.42)), (DOMEK + 0.08, (520, 590, 1.30), wyh), (ODPADA - 0.06, (520, 590, 1.32)),
                      (ODPADA + 0.10, (222, 524, 1.80), wyh), (ZASL + 0.20, (222, 524, 1.80)), (OKO2 - 0.06, (222, 524, 1.80)), (OKO2 + 0.12, (244, 504, 2.0), wyh), (7, (244, 502, 2.14))])
    d = sum(a * math.exp(-9 * (t - t0)) * (t > t0) for t0, a in ((PUK, 4), (PUK + 0.18, 4), (W1, 7), (W2, 6), (W3, 4), (ZASL, 6)))
    return Kamera(x, y, z, M.SPOKOJ * d * math.sin(t * 71), M.SPOKOJ * d * math.cos(t * 59))


@RY
def domek():
    """Tekturowy domek z walizki: rodzina już sobie narysowała dom. Kotwica: środek dołu."""
    w, h, cx = 260, 270, 130
    im = nowy(w, h)
    im = klej(im, kawalek(w, h, pr_(168, 34, 196, 110), (178, 92, 72), 121, edge=3))
    im = klej(im, kawalek(w, h, pr_(36, 116, 224, 262), (246, 226, 180), 122, "gladki", edge=5))
    im = klej(im, kawalek(w, h, [(14, 124), (cx, 32), (246, 124)], (196, 84, 62), 123, edge=5))
    im = klej(im, kawalek(w, h, pr_(108, 178, 152, 262), (96, 130, 150), 124, "gladki", edge=3))
    for x in (56, 172):
        im = klej(im, kawalek(w, h, pr_(x, 156, x + 34, 196), (150, 200, 214), 125 + x, "gladki", edge=2))
        RZ.kr(im, [((x + 17, 156), (x + 17, 196)), ((x, 176), (x + 34, 176))], KREM, 1, 3)
    napis(im, "HOME", cx, 100, 30, KREM)
    return zrob(im, (cx, 262), 1.0, kontur=2.8)[0]


def kat_pal(t):
    """Pałac odpada, wisi na zawiasie, bohater zasłania dziurę sobą."""
    if t < ODPADA:
        return 6
    return tor(t, [(ODPADA, 6), (ODPADA + 0.22, -150, wej)]) if t < ODPADA + 0.22 else -132 - 18 * math.exp(-4 * (t - ODPADA - 0.22)) * math.cos((t - ODPADA - 0.22) * 13)


def mieszkac(t):
    """Krzywa flaga na taśmie stoi na ladzie, bohater za ladą liczy pieniądze · puk, puk: flaga drży, on zamiera · na ladę wjeżdżają trzy walizki ·
    wyrasta rodzina, wszyscy uśmiechnięci · z walizki wyskakuje tekturowy domek HOME z dymem z komina · uśmiech bohatera gaśnie · za nim odpada pałac i widać dziurę, on zasłania ją plecami i patrzy na nas."""
    kam = kam_mieszkac(t)
    v = int(t * 8 + 1e-6) % 3
    can = plotno((116, 92, 128), 11)
    ulica(can, t, kam)
    ws = drga(t, PUK, 1.2, 5, 6) + drga(t, W1, 1.4, 5, 6) + drga(t, ZASL, 2.0, 5, 5)
    stragan(can, t, v, kam, kat_pal(t), ws)
    if t > ODPADA + 0.2:
        o = back(pr(t, ODPADA + 0.24, 0.1), 3)
        klad(can, D.oczy(), PAL_X + 10, PAL_Y + 20, kam, 1.0, 0, 0.44, 0.44 * o)
    bohater_mi(can, t, v, kam)
    klad(can, RZ.odcien(kram(), (1, 1, 1)), KX, KY, kam, 1)
    dr = drga(t, PUK, 5, 6, 5) + drga(t, PUK + 0.18, 5, 6, 5) + drga(t, W1, 7, 5, 5) + drga(t, W2, 4, 5, 5)
    for i, (x, dy) in enumerate(((500, 0), (586, 0), (544, 78), (610, 76))):
        sk = 8 * abs(drga(t, PUK, 1, 5, 6) + drga(t, W1, 1.6, 5, 6))
        od = pr(t, W1 - 0.06 + 0.02 * i, 0.4)  # walizki zmiatają worki z lady
        if od < 1:
            klad(can, RZ.worek(i % 2), x + 360 * od, KY + 34 - dy - sk - 220 * od + 900 * od * od, kam, 1.0, 300 * od, 0.62, 0.62)
    krzywa_flaga(can, kam, FX, KY + 22, -6 + dr + 2 * math.sin(t * 2.6), 0.78, klap=1.4 * dr)
    for i, (a, x, dy, s, vv) in enumerate(((W1, 420, 0, 1.10, 0), (W2, 578, 0, 1.0, 1), (W3, 492, 118, 0.74, 2))):
        if t > a - 0.16:
            u = wej(pr(t, a - 0.16, 0.16))
            d = 0.10 * drga(t, a, 1, 5, 7)
            xx = lerp(x + 420, x, u)
            otw = i == 2
            if otw and t > DOMEK - 0.1:  # z małej walizki wyskakuje domek
                q = back(pr(t, DOMEK, 0.24), 2.4)
                klad(can, domek(), xx, KY + 40 - dy - 96 * s, kam, 1.01, drga(t, DOMEK, 7, 4, 4) + 1.5 * math.sin(t * 3), 0.86 * min(1, 0.3 + q), 0.86 * max(0.02, q))
                for j in range(3):
                    w = ((t - DOMEK) * 0.9 + j / 3) % 1 if t > DOMEK + 0.2 else 0
                    if w > 0 and (t - DOMEK - 0.2) * 0.9 > j / 3:
                        klad(can, RZ.odcien(D.dym(j % 2), (1.5, 1.55, 1.4)), xx + 44 + 22 * w, KY - dy - 96 * s - 180 - 80 * w, kam, 1.01, 20 * w, 0.3 + 0.3 * w, 0.3 + 0.3 * w, math.sin(math.pi * w))
            klad(can, RZ.walizka(vv), xx, KY + 40 - dy - 150 * s * (1 - d) - 60 * math.sin(math.pi * u) * (i == 2), kam, 1.02, 9 * (1 - u), s * (1 + d), s * (1 - d))
    M.kurzy(can, t, W1, 440, KY + 36, kam, 0.6, ton=(1.0, 0.9, 1.1))
    # rodzina z prawej strony lady
    for i, (kto, x, od, s) in enumerate((("ojciec", 768, 0.0, 0.62), ("matka", 914, 0.62, 0.60), ("dziecko", 1034, 0.74, 0.46))):
        a = 0.10 + od  # ojciec stoi przy ladzie, zanim zapuka
        if t < a:
            continue
        x0 = lerp(x + 560, x, wyh(pr(t, a, 0.5)))
        if t < a + 0.4:
            T.idzie(can, t, kam, kto, x0, ZIE + 10, s, -1, 2.0, 0.3 * i, "radosc", "")
        else:
            rad = t < ODPADA + 0.3
            sk = 22 * abs(math.sin((t - RODZ) * 7.4 + i)) if RODZ + 0.05 * i < t < ODPADA else 0
            T.stoi(can, kam, kto, x0, ZIE + 10 - sk, s, -1, "radosc" if rad else "zdziwienie", ("machac", "", "gora")[i] if RODZ + 0.05 * i < t < ODPADA else "wskaz" if i == 0 and t < 1.3 else "", rot=2.5 * math.sin(t * 5 + i), wz=1)
    winieta(can, sila=140)
    im = koniec(can, kam)
    return M.smuga(im, kam_mieszkac(t - 1 / 24), kam) if t > 0.05 else im


def bohater_mi(can, t, v, kam):
    """Za ladą: liczy, słyszy pukanie, sztywnieje, zasłania dziurę plecami."""
    x = tor(t, [(0, 330), (ODPADA + 0.16, 330), (ZASL, PAL_X + 6, wyh), (9, PAL_X + 6)])
    p = dict(s=S, kap=True, sq=0.008 * math.sin(t * 3))
    if t < PUK:  # tańczy z pieniędzmi
        k = math.sin(t * 16)
        p.update(mina="radosc", wP=(206, -430 - 40 * k), wL=(-206, -430 + 40 * k), lean=4 * k, skok=14 * abs(k))
    else:
        mina = "zdziwienie" if t < 1.0 or ODPADA + 0.1 < t < ZASL + 0.1 else "radosc" if 2.2 < t < 3.3 else "neutral"
        wz = (6, 4) if t < ODPADA else (-6, 2) if t < ZASL else (6, 0) if t < OKO2 else (0.01, 0)
        p.update(mina=mina, wz=wz, mrug=mina == "neutral" and mrugniecie(t, 1.5, 3.7, 4.1, OKO2 + 0.02, OKO2 + 0.72), grot=tor(t, [(PUK, 0), (PUK + 0.08, 9, wyh), (1.9, 6), (RODZ, 4), (3.3, 0), (DOMEK + 0.3, 8), (ODPADA + 0.10, 8), (ODPADA + 0.22, -10, wyh), (ZASL, 6), (OKO2, 5), (OKO2 + 0.1, 0, wyh)]),
                 lean=tor(t, [(PUK, 0), (ZASL - 0.06, 0), (ZASL, -7, wyh), (9, -4)]))
        if t < PUK + 0.24:
            p.update(wP=(206, -430), wL=(-206, -430))
        elif RODZ < t < 3.3:
            p.update(wP=(214, -400 - 30 * math.sin(t * 14)), dP="otwarta")
        elif t > ZASL - 0.1:  # rozpiera się, żeby zasłonić dziurę
            k = pr(t, ZASL - 0.1, 0.14)
            p.update(wP=(lerp(140, 346, k), lerp(10, -150, k)), wL=(lerp(-140, -300, k), lerp(10, -108, k)), dP="otwarta", dL="otwarta")
    p["grot"] = p.get("grot", 0) + szum(t, 3, 1.0)

    def kasa(c, info):
        T.na_glowie(c, kam, info, S, rot=p.get("lean", 0) + p["grot"], sk=0.92)  # nosi go od banku aż do nabrzeża
        if t < PUK + 0.24:
            for kl in "PL":
                d = info["rece"][kl]["dlon"]
                klad(c, T.funt(), d[0], d[1] - 10, kam, 1.0, 8 * math.sin(t * 16), 0.8, 0.8)
                klad(c, T.funt(), d[0] + 10, d[1] - 14, kam, 1.0, 16 + 8 * math.sin(t * 16), 0.8, 0.8)
    M.cialo(can, t, v, kam, x, ZIE - 10, p, kasa)


def dz_mieszkac(S_):
    from dzwieki import cykady, dzwon, papier, pop, skrzyp, stuk, swist, szum as sz, ton
    S_.dodaj(sz(S_.T, 150, 900), 0, 0.03)
    for j in range(5):
        S_.dodaj(papier(0.06), 0.02 + 0.11 * j, 0.22, 330)
    for a in (PUK, PUK + 0.18):
        S_.dodaj(stuk(320, 0.08), a, 0.8, 560)
    for i, a in enumerate((W1, W2, W3)):
        S_.dodaj(swist(0.16), a - 0.16, 0.24, 700)
        S_.dodaj(stuk(130 + 40 * i, 0.2), a, 0.8 - 0.15 * i, 480)
    for j in range(4):
        S_.dodaj(dzwon(2100 + 180 * j, 0.4, 10), W1 + 0.1 + 0.05 * j, 0.07, 800)
    for i in range(3):
        S_.dodaj(pop(420 + 120 * i), RODZ + 0.05 * i, 0.22, 780 + 120 * i)
    S_.dodaj(swist(0.14, 700, 3600), DOMEK - 0.06, 0.26, 500)
    S_.dodaj(papier(0.2), DOMEK, 0.45, 500)
    for j, f in enumerate((784, 988, 1175)):
        S_.dodaj(dzwon(f, 0.8, 5), DOMEK + 0.1 + 0.07 * j, 0.10, 500)
    S_.dodaj(skrzyp(260, 0.3), ODPADA, 0.24, 250)
    S_.dodaj(papier(0.24), ODPADA + 0.04, 0.4, 250)
    S_.dodaj(cykady(ZASL - ODPADA - 0.2), ODPADA + 0.2, 0.22, 250)
    S_.dodaj(swist(0.2), ZASL - 0.2, 0.28, 280)
    S_.dodaj(stuk(150, 0.16), ZASL, 0.6, 250)
    S_.dodaj(ton(420, 300, 0.4, 5, 0.02), OKO2, 0.06)


UJECIA = {"drozej": (drozej, dz_drozej), "mieszkac": (mieszkac, dz_mieszkac)}
