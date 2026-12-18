"""Aktor i kamera szybkiej pracowni (Podręcznik → „Szybka pracownia”, zasady 2 i 3).

Ujęcie Buffetta liczyło ruch ręcznie: dziesiątki wywołań lerp/ease/pr na ujęcie, osobno dla każdej ręki, kroku i kamery.
Tu ruch opisuje się klatkami kluczowymi i czynnościami:

    x = tor(t, (0.4, 300), (1.6, 520))                       # idzie z 300 do 520 między 0,4 a 1,6 s
    przod = siega(cel, t, 1.2, 1.7, 3.0, 3.5)                  # sięga do celu, trzyma, wraca
    kadr(st, t, T, "PS", na=(520, 450), ruch="dojazd")         # plan średni, powolny dojazd, bez cięć

Wszystko jest ciągłe (Rytm 8.12: zmiana planu w ujęciu to ruch kamery, nie cięcie), ma wyprzedzenie i przestrzał
(Wytyczne 1.37) i nie zależy od filmu: szkielet lalki to słownik z uklad.Uklad.lalka (bark_*, L, rot, flip).
"""
import math

from papier import CX, CY, Cam, clamp, noise

# ---------- krzywe ----------


def gladko(k):
    k = clamp(k)
    return k * k * (3 - 2 * k)


def ruch(k, antyc=0.08, przestrzal=0.06):
    """Ruch z wyprzedzeniem (cofnięcie przed startem) i przestrzałem (lekko za cel, potem powrót)."""
    k = clamp(k)
    e = gladko(k)
    return e - antyc * math.sin(math.pi * min(1.0, k / 0.3)) * (k < 0.3) + przestrzal * math.sin(math.pi * clamp((k - 0.55) / 0.45)) * (k > 0.55)


def okno(t, t0, t1):
    return clamp((t - t0) / max(1e-6, t1 - t0))


def _mix(a, b, k):
    if isinstance(a, (tuple, list)):
        return tuple(x + (y - x) * k for x, y in zip(a, b))
    return a + (b - a) * k


def tor(t, *klucze, antyc=0.0, przestrzal=0.0):
    """Wartość z klatek kluczowych [(chwila, wartość), …] (liczba albo krotka); przed pierwszą i po ostatniej stoi.
    Między klatkami: gładko, z opcjonalnym wyprzedzeniem i przestrzałem (ułamki drogi)."""
    if t <= klucze[0][0]:
        return klucze[0][1]
    for (a, va), (b, vb) in zip(klucze, klucze[1:]):
        if t < b:
            k = (t - a) / max(1e-6, b - a)
            e = ruch(k, antyc, przestrzal) if (antyc or przestrzal) else gladko(k)
            return _mix(va, vb, e)
    return klucze[-1][1]


def puls(t, t0, narost=0.15, trwa=0.4, opad=0.3):
    """0 → 1 → 0: skinienie, uniesienie brwi, błysk lampy."""
    if t < t0:
        return 0.0
    if t < t0 + narost:
        return gladko((t - t0) / narost)
    if t < t0 + narost + trwa:
        return 1.0
    return 1.0 - gladko((t - t0 - narost - trwa) / max(1e-6, opad))


# ---------- ciało ----------


def _off(du, dv, rot):
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return c * du - s * dv, s * du + c * dv


def dlon_z_kata(szk, kat, reka="przod"):
    """Gdzie jest dłoń przy kącie ręki `kat` (0 — opuszczona, 90 — przed siebie), jak w Uklad.lalka."""
    L1, L2 = szk["L"]
    S_ = szk["bark_" + reka]
    r1 = szk["rot"] - szk["flip"] * kat
    r2 = r1 - szk["flip"] * 6
    e, d = _off(0, L1, r1), _off(0, L2, r2)
    return S_[0] + e[0] + d[0], S_[1] + e[1] + d[1]


def siega(cel, t, t0, t1, t2=None, t3=None, kat0=6.0, reka="przod", luk=14.0):
    """Ręka do parametru przod/tyl lalki: z kąta spoczynku `kat0` dłoń jedzie łukiem do celu (t0 → t1, z przestrzałem),
    trzyma, a od t2 do t3 wraca. cel — (x, y) w kadrze albo funkcja szkieletu (cel na ciele innej lalki, na rzeczy).
    Zasięg pilnuje kontrola układu (więz „dłoń sięga celu”): cel dalej niż ramię to błąd ujęcia, nie ręki."""
    def f(szk):
        if t <= t0 or (t3 is not None and t >= t3):
            return kat0
        k = ruch(okno(t, t0, t1), 0.06, 0.05)
        if t2 is not None and t > t2:
            k = 1.0 - gladko(okno(t, t2, t3 if t3 is not None else t2 + 0.5))
        a = dlon_z_kata(szk, kat0, reka)
        c = cel(szk) if callable(cel) else cel
        x = a[0] + (c[0] - a[0]) * k
        y = a[1] + (c[1] - a[1]) * k - luk * math.sin(math.pi * clamp(k))
        if not 0.0 <= k <= 1.0:  # wyprzedzenie i przestrzał nie wyciągają ręki dłuższej niż ramię (cel poza zasięgiem
            S_ = szk["bark_" + reka]  # między nimi zostaje błędem kontroli)
            dx, dy = x - S_[0], y - S_[1]
            d, L = math.hypot(dx, dy), sum(szk["L"]) - 0.8
            if d > L:
                x, y = S_[0] + dx * L / d, S_[1] + dy * L / d
        return (x, y)
    return f


def wskazuje(t, t0, t1=None, kat=78.0, kat0=6.0, drgnie=True):
    """Ręka uniesiona do wskazania (kąt), z wyprzedzeniem; t1 — opuszcza."""
    k = ruch(okno(t, t0, t0 + 0.35), 0.1, 0.08)
    if t1 is not None:
        k *= 1.0 - gladko(okno(t, t1, t1 + 0.4))
    return kat0 + (kat - kat0) * k + (1.5 * math.sin(t * 9) * k if drgnie else 0.0)


def idzie(t, t0, t1, x0, x1, krok=7.0, pochyl=3.0):
    """Przejście: x, kierunek (flip), podskok kroku (hop dla lalki) i pochylenie w stronę marszu. Do lalki: **idzie(...)."""
    k = okno(t, t0, t1)
    e = gladko(k)
    x = x0 + (x1 - x0) * e
    w_ruchu = 0.0 < k < 1.0
    kier = 1.0 if x1 >= x0 else -1.0
    return dict(x=x, hop=krok if w_ruchu else 0.0, lean=pochyl * kier * math.sin(math.pi * k) if w_ruchu else 0.0)


def chod(t, *klucze, krok=7.0, pochyl=2.5):
    """Przejścia z klatek kluczowych położenia [(chwila, x), …]: x, podskok kroku, gdy lalka idzie, i lekkie
    pochylenie w stronę marszu. Do lalki: **chod(t, (1.0, 1440), (2.2, 880))."""
    x = tor(t, *klucze)
    v = (tor(t + 0.04, *klucze) - x) / 0.04
    return dict(x=x, hop=krok if abs(v) > 8 else 0.0, lean=clamp(-v / 260.0, -1.0, 1.0) * pochyl)


def zwrot(t, t0, f0, f1, dl=0.22):
    """Obrót lalki (flip od f0 do f1) — papierowa lalka obraca się, zwężając się do krawędzi."""
    k = gladko(okno(t, t0, t0 + dl))
    return f0 + (f1 - f0) * k


def niesie(szk, ile=0.62, reka="przod", dx=26.0):
    """Cel dłoni trzymającej rzecz przed sobą na wysokości pasa (ile — ułamek wysokości lalki od stóp)."""
    return (szk["x"] + szk["flip"] * dx, szk["yy"] - szk["h"] * ile)


# ---------- kamera ----------

PLAN = {"PO": 1.0, "PP": 1.06, "PS": 1.24, "PB": 1.46, "Z": 1.72, "D": 2.2}


def kadr(st, t, T, typ="PS", na=(CX, CY), do=None, typ_do=None, ruch_="dojazd", pf=0.81, seed=0, od=0.0, przez=None,
         truck=0.6, drift=1.0, wstrzas=(), wejscie=None):
    """Kamera z typu planu (PO, PP, PS, PB, Z, D) i celu, zawsze w ruchu (zasada 20 %/10 s), bez cięć:
    ruch_ — "dojazd" (powoli bliżej), "odjazd", "stoi" (tylko oddech kamery), "panorama" (z `na` do `do`),
    "przejazd" (z `na`/`typ` do `do`/`typ_do` w czasie od → od+przez: zmiana planu w ujęciu ruchem kamery).
    Cel (x, y) leży na planie pf (plan ostrości). wstrzas — [(chwila, siła px)]: krótkie szarpnięcie kamery (uderzenie,
    huk), gaśnie w 0,35 s. wejscie — (dx, dy, czas): kamera wchodzi w ujęcie w ruchu (Wytyczne 1.35, akcja od pierwszej
    klatki) — zaczyna przesunięta o (dx, dy) i dochodzi do celu w `czas` s, najszybciej w pierwszej klatce; kierunek
    prowadzi pierwszą akcję (lecącą rzecz, idącą postać) albo ciągnie ruch kamery z końca poprzedniego ujęcia."""
    m0 = PLAN[typ]
    k = okno(t, 0.0, T)
    x, y = na
    if wejscie:
        e = (1.0 - okno(t, 0.0, wejscie[2])) ** 2
        x, y = x + wejscie[0] * e, y + wejscie[1] * e
    m = m0
    if ruch_ == "dojazd":
        m = m0 * (0.965 + 0.06 * gladko(k))
    elif ruch_ == "odjazd":
        m = m0 * (1.03 - 0.06 * gladko(k))
    elif ruch_ in ("panorama", "przejazd"):
        przez = przez if przez is not None else T - od
        kk = gladko(okno(t, od, od + przez))
        if do is not None:
            x, y = x + (do[0] - x) * kk, y + (do[1] - y) * kk
        if ruch_ == "przejazd" and typ_do:
            m = m0 + (PLAN[typ_do] - m0) * kk
    strona = 1.0 if seed % 2 == 0 else -1.0
    dx = strona * 16.0 * drift * (k - 0.5) + 5.0 * drift * noise(t, 91 + seed, 0.14) + 1.6 * drift * noise(t, 93 + seed, 0.3)
    dy = 1.6 * drift * noise(t, 92 + seed, 0.19)
    for t0, sila in wstrzas:
        if t0 <= t < t0 + 0.35:
            g = sila * (1 - (t - t0) / 0.35) ** 2
            dx += g * math.sin((t - t0) * 70)
            dy += 0.7 * g * math.cos((t - t0) * 83)
    st.cam = Cam(x=x, y=y, m=m, pf=pf, truck=truck, dx=dx, dy=dy, trucky=0.0)
    st.focus = pf
    return x, y, m


def w_kadrze(st, x, y, p, m=0):
    """Czy punkt (x, y) planu p jest na ekranie (z marginesem m px) przy obecnej kamerze."""
    sx, sy = st.cam.screen(x, y, p)
    return m <= sx <= 1280 - m and m <= sy <= 720 - m
