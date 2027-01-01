"""Ruch jak we wzorze reżysera (31.12.2026: „za zbyt stateczny, skopiuj styl animacji”): całe ciało bohatera z kolanami, chód, bieg, upadek,
przechodnie z gotowych faz chodu, smuga przy szybkiej kamerze, promienie za rzeczą, przelot przez otwór. Zasady: docs/WYTYCZNE_UJEC.md 1.42.
"""
import math

import ludzie as LD
import rzeczy as RZ
import wspolne as C
from rysunki_kraj import kawalek, nowy, pr_
from wspolne import (B3, OH, OW, Q, SK3, Arkusz, Image, ImageChops, ImageDraw, ImageFilter, Kamera, Spr, arkusz, back, cien, clamp, drga, ease, elipsa, klad, krzywa, lerp, lokiec, np, obrys, pr, sh, tor, warstwa, wej, wyh, zrob)

RY = arkusz()
UDO, GOL, KOST = 134 * SK3, 122 * SK3, 30 * SK3  # udo, goleń, wysokość kostki nad ziemią
BIODRO = 280 * SK3


# ---------- noga z kolanem ----------
@RY
def czesc_nogi(kto, co):
    """udo | golen | but; kto = "bohater" albo osoba z obsady. Kotwica: staw u góry, but czubkiem w prawo."""
    b = kto == "bohater"
    kol, but = (B3.CZARNE, B3.BUT) if b else (sh(LD.OSOBY[kto]["kol"], 0.72), (70, 50, 42))
    A = Arkusz(170, 220, 70, 40)
    if co == "udo":
        m = A.wyc(krzywa([(-27, -20), (27, -20), (25, 60), (22, 134), (0, 152), (-22, 134), (-27, 60)], 5), kol, 2.4, 3, "gnieciony")
        A.kreski([[(22, 6 + j * 14), (5, 13 + j * 14)] for j in range(8)], 2.2, sh(kol, 0.4), m, 210)
    elif co == "golen":
        m = A.wyc(krzywa([(-22, 0), (0, -20), (22, 0), (20, 60), (19, 126), (-19, 126), (-21, 60)], 5), kol, 2.4, 3, "gnieciony")
        A.kreski([[(19, 12 + j * 14), (3, 19 + j * 14)] for j in range(7)], 2.2, sh(kol, 0.4), m, 210)
    else:
        A.wyc(krzywa([(-22, -8), (18, -10), (50, 10), (54, 30), (-24, 30)], 6), but, 2.4, 3)
        if b:
            A.linia([(-22, 21), (50, 21)], 2.4, sh(but, 0.55))
    return zrob(A.im, (A.ox, A.oy), SK3, kontur=0, cien_=False)[0]


def noga(w, kam, kto, bio, st, s, kier, kat_but=0.0):
    """Noga od biodra do kostki `st`; kolano zawsze w stronę `kier`, w którą patrzą buty."""
    kol, kos, k1, k2 = lokiec(bio, st, UDO * s, GOL * s, -kier)
    klad(w, czesc_nogi(kto, "but"), *kos, kam, 1, kat_but, kier * s, s)
    klad(w, czesc_nogi(kto, "golen"), *kol, kam, 1, k2, s, s)
    klad(w, czesc_nogi(kto, "udo"), *bio, kam, 1, k1, s, s)


def krok(f, dl, wys):
    """Stopa w cyklu chodu: f w cyklach 0–1. Połowę cyklu stoi na ziemi i jedzie do tyłu, połowę leci łukiem do przodu. → (dx, dy w górę, obrót buta)."""
    f %= 1
    if f < 0.5:
        return lerp(dl, -dl, f * 2), 0.0, 0.0
    u = (f - 0.5) * 2
    return lerp(-dl, dl, ease(u)), wys * math.sin(math.pi * u), 34 * math.sin(math.pi * u) * (1 - u) * 2 - 14 * u * (1 - u) * 2


def nogi(can, v, kam, kto, x, y, ziemia, s, p):
    """Obie nogi pod pasem w (x, y). p: chod = faza w cyklach albo brak, kier, dlk = półkrok, stopy = ((dx, w górę), (dx, w górę)) zamiast chodu, but = obrót butów."""
    kier, f = p.get("kier", 1), p.get("chod")
    w = warstwa(can)
    for z in (1, -1):  # dalsza noga pierwsza
        if p.get("stopy"):
            dx, dy = p["stopy"][0 if z < 0 else 1]
            kb = p.get("but", 0)
        elif f is None:
            dx, dy, kb = z * 30, 0, 0
        else:
            dx, dy, kb = krok(f + (0 if z < 0 else 0.5), p.get("dlk", 88), p.get("wys", 46))
            dx *= kier
        noga(w, kam, kto, (x + z * 22 * s, y + 6 * s), (x + (dx + z * 6) * s, ziemia - KOST * s - dy * s), s, kier if f is not None or p.get("bok") else z, kb * kier)
    can.alpha_composite(cien(obrys(w, 2.4 * Q * s, v), (8 * Q * s, 12 * Q * s), 8 * Q * s, 0.36))


def cialo(can, t, v, kam, x, ziemia, p, pomiedzy=None):
    """Cały bohater. p jak w `bohater` i dodatkowo: chod (cykle), kier, kuc (ile pas schodzi w dół), skok (ile w górę, stopy razem z ciałem), stopy, dlk. Bez P / L w chodzie ręce machają same."""
    s = p.get("s", 1.0)
    f, kier = p.get("chod"), p.get("kier", 1)
    skok, kuc = p.get("skok", 0), p.get("kuc", 0)
    zie = ziemia - skok
    pod = 0 if f is None else -9 * s * abs(math.sin(2 * math.pi * f)) + 8 * s
    y = zie - (BIODRO - 4) * s + kuc + pod
    q = dict(p)
    for kl in "PL":  # dłonie podane względem pasa, w jednostkach lalki
        if p.get("w" + kl):
            a = p["w" + kl]
            q[kl] = ((x + a[0] * s, y + p.get("dy", 0) + a[1] * s),)
    if f is not None:
        fa = 2 * math.pi * f
        for kl, z in (("P", 1), ("L", -1)):
            if not q.get(kl):
                m = math.sin(fa + (math.pi if z > 0 else 0)) * kier
                q[kl] = ((x + z * 112 * s + 62 * s * m, y + 14 * s - 34 * s * abs(m)),)
        q["lean"] = p.get("lean", 0) + 5 * kier
        q["grot"] = p.get("grot", 0) + 2.4 * math.sin(2 * fa + 0.6) - 3 * kier
    nogi(can, v, kam, "bohater", x, y, zie, s, p)
    return C.bohater(can, t, v, kam, x, y, q, pomiedzy)


def cala(can, t, v, kam, kto, x, ziemia, p, pomiedzy=None):
    """Cała osoba z obsady z kolanami; p jak w `cialo` (chod, kier, kuc, skok, stopy, wP / wL)."""
    s = p.get("s", 1.0)
    f, kier = p.get("chod"), p.get("kier", 1)
    zie, kuc = ziemia - p.get("skok", 0), p.get("kuc", 0)
    y = zie - (BIODRO - 4) * s + kuc + (0 if f is None else 8 * s - 9 * s * abs(math.sin(2 * math.pi * f)))
    q, wb = dict(p), LD.OSOBY[kto]["w"] * SK3
    for kl, z in (("P", 1), ("L", -1)):
        if p.get("w" + kl):
            q[kl] = ((x + p["w" + kl][0] * s, y + p.get("dy", 0) + p["w" + kl][1] * s),)
        elif f is not None and not q.get(kl):
            m = math.sin(2 * math.pi * f + (math.pi if z > 0 else 0)) * kier
            q[kl] = ((x + z * (wb + 30) * s + 58 * s * m, y + (20 - 30 * abs(m)) * s),)
    if f is not None:
        q["lean"] = p.get("lean", 0) + 4 * kier
    if LD.OSOBY[kto]["typ"] == "szal" and kto != "dziecko":
        w = warstwa(can)
        klad(w, RZ.spodnica(kto), x, y, kam, 1, 0 if f is None else 3 * math.sin(2 * math.pi * f), s, s)
        can.alpha_composite(obrys(w, 2.2 * Q * s, v))
    else:
        nogi(can, v, kam, kto, x, y, zie, s, p)
    return LD.osoba(can, v, kam, kto, x, y, q, pomiedzy)


# ---------- przechodnie i pozy zapisane jako gotowe wycinki ----------
N_FAZ = 12
_KB = Kamera(400, 592, 1.0)


def _na_wycinek(rys, s, ziemia=1000):
    """Rysuje lalkę na pustym kadrze i oddaje jako wycinek z kotwicą na ziemi pod nią (jednostki: s = 1)."""
    can = Image.new("RGBA", (OW, OH), (0, 0, 0, 0))
    rys(can)
    if C.SUCHO is not None:
        return C.PUSTY
    x, y = _KB.pkt(400, ziemia)
    bb = can.getbbox()
    return Spr(can.crop(bb), C.Z0 * Q * s, x - bb[0], y - bb[1])


@RY
def parasol(kol=(64, 70, 96)):
    """Otwarty parasol z rączką. Kotwica: dłoń na rączce."""
    im = nowy(300, 300)
    im = RZ.klej(im, kawalek(300, 300, pr_(147, 40, 153, 262), (120, 84, 54), 311, "gladki", edge=1))
    im = RZ.klej(im, kawalek(300, 300, krzywa([(8, 118), (40, 60), (96, 24), (150, 12), (204, 24), (260, 60), (292, 118), (252, 104), (222, 120), (186, 104), (150, 120), (114, 104), (78, 120), (48, 104)], 6), kol, 312, "gladki", edge=3))
    RZ.kr(im, [((150, 14), (78, 118)), ((150, 14), (150, 118)), ((150, 14), (222, 118))], sh(kol, 0.5), 0.9, 2.6)
    return zrob(im, (150, 240), 1.0, kontur=2.6)[0]


@RY
def przechodzien(kto, faza, mina="neutral", rece="", q=Q):
    """Osoba z obsady w fazie chodu 0–11 (idzie w prawo) albo −1 = stoi. rece: "" machają, "gora" dłonie w górze, "parasol", "walizka"."""
    s, x, zie = 0.62, 400, 1000

    def rys(can):
        f = None if faza < 0 else faza / N_FAZ
        fa = 0 if f is None else 2 * math.pi * f
        y = zie - (BIODRO - 4) * s + (0 if f is None else 8 * s - 9 * s * abs(math.sin(fa)))
        p = dict(s=s, mina=mina, wz=1 if f is not None else 0, lean=0 if f is None else 4, grot=0 if f is None else 2.4 * math.sin(2 * fa) - 3)
        wb = LD.OSOBY[kto]["w"] * SK3
        for kl, z in (("P", 1), ("L", -1)):
            m = math.sin(fa + (math.pi if z > 0 else 0))
            if rece == "gora":
                p[kl] = ((x + z * (wb + 60) * s, y - 500 * s + 40 * s * m),)
                p["d" + kl] = "otwarta"
            else:
                p[kl] = ((x + z * (wb + 30) * s + 58 * s * m * (f is not None), y + (20 - 30 * abs(m) * (f is not None)) * s),)
        if LD.OSOBY[kto]["typ"] == "szal" and kto != "dziecko":
            w = warstwa(can)
            for z in (1, -1):
                dx, dy, kb = krok((f or 0) + (0 if z < 0 else 0.5), 34, 18) if f is not None else (z * 26, 0, 0)
                klad(w, czesc_nogi(kto, "but"), x + dx * s, zie - KOST * s - dy * s, _KB, 1, kb, s, s)
            klad(w, RZ.spodnica(kto), x, y, _KB, 1, 0 if f is None else 3 * math.sin(fa), s, s)
            can.alpha_composite(obrys(w, 2.2 * Q * s, faza % 3))
        else:
            nogi(can, max(0, faza) % 3, _KB, kto, x, y, zie, s, dict(chod=f, kier=1, dlk=78, wys=42))
        if rece == "parasol":
            p["P"] = ((x + (wb + 98) * s, y - 366 * s + 8 * s * math.sin(2 * fa)),)
            klad(can, RZ.odcien(parasol(), {"bankier0": (1, 1, 1), "matka": (1.5, 1.0, 0.8), "bankier2": (1.1, 1.3, 1.0)}.get(kto, (0.9, 0.9, 1.1))), p["P"][0][0], p["P"][0][1], _KB, 1, -17, 1.9 * s, 1.9 * s)
        if rece == "walizka":
            p["P"] = ((x + (wb + 40) * s, y + 34 * s),)
        LD.osoba(can, max(0, faza) % 3, _KB, kto, x, y, p)
        if rece == "walizka":
            a = {"ojciec": 0, "matka": 1, "dziecko": 2}.get(kto, 0)
            klad(can, RZ.walizka(a), p["P"][0][0], p["P"][0][1], _KB, 1, 5 * math.sin(fa), (1.5 if kto != "dziecko" else 1.2) * s, (1.5 if kto != "dziecko" else 1.2) * s)

    return _na_wycinek(rys, s)


def idzie(can, t, kam, kto, x, ziemia, s, kier=1, hz=1.15, od=0.0, par=1.0, mina="neutral", rece="", ton=None, stoi=False):
    """Przechodzień z gotowych faz; hz = pełnych cykli chodu na sekundę."""
    spr = przechodzien(kto, -1 if stoi else int((t * hz + od) % 1 * N_FAZ), mina, rece)
    klad(can, RZ.odcien(spr, ton) if ton else spr, x, ziemia, kam, par, 0, kier * s, s)


V_CHODU = lambda s, hz=1.15, dl=78: 4 * dl * s * hz  # prędkość, przy której stopy nie ślizgają się po ziemi


POZY = {  # stopy względem pasa: (dx, wysokość nad ziemią stojącego), ręce względem pasa
    "lot1": dict(stopy=((-120, 60), (96, 128)), P=(196, -520), L=(-214, -430), mina="zdziwienie", lean=6, grot=-6),
    "lot2": dict(stopy=((-92, 140), (128, 50)), P=(222, -380), L=(-190, -540), mina="zdziwienie", lean=-6, grot=8),
    "skok": dict(stopy=((-104, 96), (110, 104)), P=(182, -548), L=(-182, -548), mina="radosc", lean=0, grot=0),
}


@RY
def poza_b(nazwa, q=Q):
    """Bohater w locie, cały na jednym wycinku, żeby mógł koziołkować. Kotwica: pas."""
    d, s, x, y = POZY[nazwa], 0.62, 400, 640
    can = Image.new("RGBA", (OW, OH), (0, 0, 0, 0))
    zie = y + (BIODRO - 4) * s
    nogi(can, 0, _KB, "bohater", x, y, zie, s, dict(stopy=d["stopy"], but=0))
    C.bohater(can, 0, 0, _KB, x, y, dict(s=s, mina=d["mina"], lean=d["lean"], grot=d["grot"], P=((x + d["P"][0] * s, y + d["P"][1] * s),), L=((x + d["L"][0] * s, y + d["L"][1] * s),), dP="otwarta", dL="otwarta"))
    if C.SUCHO is not None:
        return C.PUSTY
    X, Y = _KB.pkt(x, y - 150 * s)
    bb = can.getbbox()
    return Spr(can.crop(bb), C.Z0 * Q * s, X - bb[0], Y - bb[1])


SPOKOJ = 0.9  # reżyser 31.12.2026: „uspokój o 10 %”; 1.0 = pełny ruch kamery


def uspokoj(p, szeroki, k=None):
    """Kadr (x, y, z) przysunięty o 10 % w stronę najszerszego kadru ujęcia: krótszy przeskok, mniejszy najazd, nigdy ciaśniej niż w planie."""
    k = SPOKOJ if k is None else k
    return tuple(lerp(a, b, k) for a, b in zip(szeroki[:2], p[:2])) + (szeroki[2] * (p[2] / szeroki[2]) ** k,)


def wprost(p, szeroki, k=None):
    """Odwrotność `uspokoj`: klucz kamery, który po uspokojeniu da dokładnie kadr p (do łączenia ujęć tą samą rzeczą w tym samym miejscu)."""
    k = SPOKOJ if k is None else k
    return tuple(a + (b - a) / k for a, b in zip(szeroki[:2], p[:2])) + (szeroki[2] * (p[2] / szeroki[2]) ** (1 / k),)


def kadr_za(kam, a, b, skala=1.0):
    """Kadr, w którym punkt b wypada tam, gdzie w kadrze `kam` był punkt a; skala: ile razy większa rzecz w b niż w a (ta sama wielkość na ekranie)."""
    kz = kam.zp(1) / C.Z0
    z = kz / skala
    return b[0] - (a[0] - kam.x) * kz / z, b[1] - (a[1] - kam.y) * kz / z, z


POWOLI = 0.45  # reżyser 1.01.2027: „te 5 % ruchów kamery zamień na zbliżenia powolne”; ile sekund w każdą stronę rozkłada się przeskok (0 = dawne szarpnięcia)
KROK = 1 / 48  # co ile sekund próbkowana jest droga przy wygładzaniu; rzadziej niż co klatkę = schodki, które widać jako zacinanie (reżyser 1.01.2027: „kamera laguje”)
START = 1.15  # przez tyle sekund kamera płynnie schodzi z kadru zapisanego na cięciu na wygładzoną drogę


def powoli(droga, t, s=None, t0=0.0):
    """Powolna kamera: droga(t) → (x, y, zbliżenie) uśredniona gaussem gęsto co KROK, więc prędkość rośnie i maleje bez schodków.
    Pierwszy kadr po cięciu zostaje dokładnie taki, jak zapisany: różnica wobec wygładzonej drogi zanika w START sekund."""
    s = POWOLI if s is None else s
    if s <= 0:
        return tuple(droga(max(t0, t)))
    n = int(2.6 * s / KROK)
    U = np.arange(-n, n + 1) * KROK
    G = np.exp(-0.5 * (U / s) ** 2)
    G /= G.sum()

    def srednia(c):
        P = np.array([droga(max(t0, c + u)) for u in U], float)
        P[:, 2] = np.log(P[:, 2])
        return G @ P
    p = srednia(t)
    u = (t - t0) / START
    if u < 1:
        d = np.array(droga(t0), float)
        d[2] = math.log(d[2])
        u = max(0.0, u)
        p = p + (d - srednia(t0)) * (1 - u * u * u * (u * (6 * u - 15) + 10))
    return float(p[0]), float(p[1]), math.exp(p[2])


def kam_tor(t, klucze, powoli_=None):
    """Droga kamery: klucze mówią, na co patrzy w której chwili, a przejście między nimi jest powolnym najazdem albo odjazdem; całość uspokojona o SPOKOJ."""
    szer = min((k[1] for k in klucze), key=lambda p: p[2])
    w = [(k[0], uspokoj(k[1], szer), *k[2:]) for k in klucze]
    return powoli(lambda c: tor(c, w), t, powoli_, w[0][0])


def drgniecie(d, t):
    """Reakcja kamery na uderzenie: jedno miękkie kiwnięcie w pionie. Dawne drżenie 11 razy na sekundę przy 24 klatkach wyglądało jak zacinanie."""
    return 0.0, SPOKOJ * 0.4 * d * math.sin(t * 21)


ZAL_W, ZAL_Z = 1.05, 1.00  # fala na cięciu: ile sekund się podnosi i ile opada


def zalew(can, t, kol=(20, 34, 44), sila=140):
    """Jedna fala podnosi się od dołu na cały kadr, zakrywa cięcie i opada w następnym ujęciu. t: sekundy od cięcia (w pierwszym ujęciu ujemne); na cięciu obie klatki są takie same."""
    if not -ZAL_W < t < ZAL_Z:
        return
    s = RZ.zalew()
    if C.SUCHO is not None:
        return
    k = ease(pr(t, -ZAL_W, ZAL_W)) if t < 0 else 1 - ease(pr(t, 0, ZAL_Z))  # 1: woda w całym kadrze
    w = Image.new("RGBA", can.size, (0, 0, 0, 0))
    klad(w, s, 400 - 70 * t, lerp(1100, 40, k), Kamera(), 1, (-4 if t < 0 else 4) * (1 - k))
    a = w.getchannel("A")
    C.winieta(w, kol, sila)
    w.putalpha(a)
    can.alpha_composite(w)


# ---------- akcenty ----------
@RY
def promienie(kol=(244, 214, 132), n=18):
    """Papierowe promienie za rzeczą, która ma uderzyć w oko. Kotwica: środek."""
    w = 1300
    im = Image.new("RGBA", (w * 2, w * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for j in range(n):
        a = 2 * math.pi * j / n
        d.polygon([(w, w)] + [(w + 1.4 * w * math.cos(a + e), w + 1.4 * w * math.sin(a + e)) for e in (-math.pi / n / 2, math.pi / n / 2)], fill=kol + (255,))
    y, x = np.mgrid[0:2 * w, 0:2 * w]
    r = np.hypot(x - w, y - w) / w
    maska = Image.fromarray((np.clip((1 - r) / 0.5, 0, 1) * 200).astype(np.uint8))
    im.putalpha(ImageChops.multiply(im.getchannel("A"), maska))
    return Spr(im, 2.0, w, w)


@RY
def pilka(kol=(196, 58, 52)):
    """Piłka do żonglowania. Kotwica: środek."""
    im = kawalek(70, 70, elipsa(35, 35, 25, 25), kol, 321, "gladki", edge=4)
    RZ.kr(im, [((22, 20), (30, 14))], (255, 244, 224), 0.9, 5)
    return zrob(im, (35, 35), 1.0, kontur=2.6)[0]


def lupa_(can, kam, x, y, rot, s=0.8):
    """Lupa w dłoni: środek szkła w (x, y)."""
    import rysunki_kraj as D
    klad(can, D.lupa(False), x, y, kam, 1.02, rot, s, s)


@RY
def kurz(v=0):
    """Obłok kurzu przy lądowaniu i hamowaniu. Kotwica: środek dołu."""
    im = kawalek(170, 96, krzywa([(10, 84), (24, 48), (56, 44), (76, 16), (112, 22), (126, 50), (156, 58), (162, 86), (90, 92)], 8), ((226, 214, 190), (208, 196, 176))[v], 301 + v, "gladki", edge=4)
    return zrob(im, (85, 90), 1.0, kontur=2.2, cien_=False)[0]


def kurzy(can, t, t0, x, y, kam, s=1.0, n=4, ton=None):
    """Kurz rozchodzi się na boki przez 0,4 s od chwili t0."""
    u = pr(t, t0, 0.42)
    if 0 < u < 1:
        for j in range(n):
            z = -1 if j % 2 else 1
            q = s * (0.5 + 0.7 * wyh(u)) * (1 - 0.15 * (j // 2)) * (1 - wej(u))
            k = kurz(j % 2)
            klad(can, RZ.odcien(k, ton) if ton else k, x + z * (30 + 60 * (j // 2) + 110 * wyh(u)) * s, y - 26 * s * u, kam, 1.02, 0, z * q, q)


SMUGA = 0.34  # ile drogi między klatkami rozmywa smuga, jak krótka migawka; reżyser 1.01.2027: „nadmiar motion blur” (było 0.55 i szybkie przejazdy)

SMUGA_MAX = 11  # najdłuższa smuga w pikselach kadru 1920: twarz i napis zostają czytelne nawet w przejeździe


def smuga(im, k0, k1, prog=3.0):
    """Delikatne rozmycie w kierunku ruchu kamery między sąsiednimi klatkami (k0 → k1). Przy powolnej kamerze to kilka pikseli: nie widać go jako rozmycia, a ruch nie skacze."""
    if C.SUCHO is not None:
        return im
    a, b = k0.pkt(*C.BAZA), k1.pkt(*C.BAZA)
    dx, dy, z = (b[0] - a[0]) * SMUGA, (b[1] - a[1]) * SMUGA, (k1.zp(1) / k0.zp(1) - 1) * SMUGA
    g = min(1.0, SMUGA_MAX * Q / 1.5 / max(1e-6, math.hypot(dx, dy)), SMUGA_MAX / 960 / max(1e-6, abs(z)))
    dx, dy, z = dx * g, dy * g, z * g
    if math.hypot(dx, dy) < prog * Q / 1.5 and abs(z) < 0.004:
        return im
    n = int(clamp(max(math.hypot(dx, dy) / (2.2 * Q), abs(z) * 260), 5, 25))
    s = np.zeros((im.size[1], im.size[0], 3), np.float32)
    w, h = im.size
    for j in range(n):
        u = j / (n - 1) - 0.5
        q = 1 + z * u
        s += np.asarray(im.transform(im.size, Image.AFFINE, (1 / q, 0, w / 2 - w / 2 / q - dx * u, 0, 1 / q, h / 2 - h / 2 / q - dy * u), Image.BILINEAR), np.float32)
    m = Image.fromarray((s / n).astype(np.uint8))
    # brzegi: kopia przesunięta poza kadr zostawia czerń, więc tam zostaje obraz ostry
    pas = Image.new("L", im.size, 0)
    bx, by = int(abs(dx) / 2 + abs(z) * w / 4) + 2, int(abs(dy) / 2 + abs(z) * h / 4) + 2
    ImageDraw.Draw(pas).rectangle([bx, by, w - bx, h - by], fill=255)
    return Image.composite(m, im, pas.filter(ImageFilter.GaussianBlur(3)))


def otwor(dol, gora, kam, srodek, ksztalt, s):
    """Przelot przez otwór: `gora` z wyciętym kształtem (punkty × s wokół `srodek`), w środku `dol`. Oba obrazy RGB."""
    if C.SUCHO is not None:
        return gora
    X, Y = srodek
    m = Image.new("L", gora.size, 0)
    ImageDraw.Draw(m).polygon([(X + a * s, Y + b * s) for a, b in ksztalt], fill=255)
    return Image.composite(dol, gora, m.filter(ImageFilter.GaussianBlur(1.2 * Q)))


if __name__ == "__main__":
    can = C.plotno((150, 160, 150), 3)
    kam = Kamera(400, 592, 0.9)
    for i in range(6):
        cialo(can, 0, 0, kam, -370 + i * 190, 560, dict(s=0.44, chod=i / 6, kier=1))
    for i, kto in enumerate(("bankier0", "matka", "ojciec", "bankier2", "dziecko")):
        idzie(can, 0.13 * i, kam, kto, -370 + i * 160, 1000, 0.42, rece="parasol" if i in (0, 1, 3) else "")
    cialo(can, 0, 0, kam, 500, 1000, dict(s=0.44, kuc=60, mina="zdziwienie", wP=(112, -30), wL=(-112, -30)))
    cialo(can, 0, 0, kam, 660, 1000, dict(s=0.44, skok=60, stopy=((-60, 30), (70, 40)), mina="radosc", P=((760, 640),), L=((560, 640),), dP="otwarta", dL="otwarta"))
    klad(can, poza_b("lot1"), 880, 800, kam, 1, 40, 0.44, 0.44)
    klad(can, poza_b("lot2"), 1060, 800, kam, 1, 160, 0.44, 0.44)
    can.convert("RGB").save(C.HERE / "build/ruch.png")


def reka_nad(can, v, kam, kto, x, ziemia, p, kl="P"):
    """Jedna ręka osoby z obsady narysowana jeszcze raz, nad rzeczami położonymi przed nią (lada, półka, papier). p to samo, co w `cala` (wP / wL, s, lean, kuc)."""
    s, z = p.get("s", 1.0), 1 if kl == "P" else -1
    y = ziemia - p.get("skok", 0) - (BIODRO - 4) * s + p.get("kuc", 0)
    a = p["w" + kl]
    cel, r, wb = (x + a[0] * s, y + a[1] * s), math.radians(p.get("lean", 0)), LD.OSOBY[kto]["w"] * SK3
    bark = (x + (z * wb * math.cos(r) + 296 * math.sin(r)) * s, y + (z * wb * math.sin(r) - 296 * math.cos(r)) * s)
    lok, _, k1, k2 = LD.reka_ik(kto, bark, cel, LD.LU * s, LD.LF * s, z)
    w = LD.warstwa(can)
    klad(w, LD.reka(kto, "ramie"), *bark, kam, 1, k1, z * s, s)
    klad(w, LD.reka(kto, "przed", p.get("d" + kl, "piesc")), *lok, kam, 1, k2, z * s, s)
    can.alpha_composite(LD.obrys(w, 2.0 * Q * s, v))
