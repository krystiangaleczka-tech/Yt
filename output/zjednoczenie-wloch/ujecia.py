"""Ujęcia Shortsa „Italy Didn't Exist — How 7 States Became One”: funkcja `s_<klucz>(st, t, T)` na ujęcie
(t — sekundy od początku ujęcia, T — długość).

Każde ujęcie ma w docstringu listę elementów z opisu i kwestii (CLAUDE.md, Wytyczne 0.1), a wydarzenia stoją na słowach
lektora: `sl("słowo")` daje chwilę, w której lektor je mówi (znaczniki słów z nagrania), `po_kw()` — pauzę po kwestii.
Ujęcia mapy rysują tło z mapa_it (kamera mapy, nie kamera sceny — scena stoi, mapa leci), kawałki państw to osobne wycinki.
Znaki „à la After Effects” (reżyser 30.11): scena_it.pop / tab / dymek / czat / plus / fala / licznik / strzalka / smuga.
"""
import math

import mapa_it as M
import zestaw_it as J
from papier import Cam
from scena_it import (KWESTIA, OTWOR, P, SRODEK, ZNAKI, Z0, back, blysk, chmury_przod, clamp, czat, dymek, dymy, ease,  # noqa: F401
                      ease_out, fala, glowa, kam, koniec, krzyzyk, lalka, lerp, licznik, noise, plus, po_kw, pop, pr, rozblysk,
                      settle, sl, smuga, strzalka, swiatlo, tab, wysun, zawieszka)

PM = P.mapa + 0.01  # plan lalek i znaków na mapie
BLEKIT = M.BLEKIT
CZERWONA = M.KOLORY["czerwien"]
POCZATEK = {k: M.KOLORY[M.KAWALEK_PANSTWA[k]] for k in M.KAWALEK_PANSTWA}  # barwy z 1850 r.
SRODKI = {}


def srodek(n):
    if n not in SRODKI:
        SRODKI[n] = M.srodek_kawalka(n)
    return SRODKI[n]


# ---------- mapa ----------

def mapa(st, t, km, kolory, efekty=None, unia=None, cien=1.0):
    """Tło mapy z kamery `km` i kawałki państw: kolory = {kawałek: barwa}; efekty = {kawałek: dict(sk, dx, dy, alpha, z, rot)};
    unia = (nazwy, barwa, alfa) — scalony wycinek nad kawałkami (granice znikają)."""
    st.cam = Cam()
    st.tlo = km.tlo()
    efekty = efekty or {}
    sz = min(1.0, km.z / 70)
    for n, kol in kolory.items():
        if kol is None:
            continue
        e = efekty.get(n, {})
        spr, (lo0, la0), r = M.kawalek(n, tuple(kol))
        lc, bc = srodek(n)
        ax = (lc - lo0) * M.C * r / spr.w
        ay = (la0 - bc) * r / spr.h
        x, y = km.xy(lc, bc)
        sk = e.get("sk", 1.0)
        if sk <= 0.01:
            continue
        uniesienie = e.get("lift", 0.0)
        st.put(spr, x + e.get("dx", 0.0), y + e.get("dy", 0.0) - uniesienie, P.mapa, w=spr.w / r * km.z * sk, anchor=(ax, ay),
               rot=e.get("rot", 0.0), alpha=e.get("alpha", 1.0), z=e.get("z", 0.0),
               shadow=(2 * sz + uniesienie * 0.3, 3 * sz + uniesienie * 0.5, 3 * sz + uniesienie * 0.3, 0.35 + min(0.2, uniesienie / 100)))
    if unia and unia[2] > 0:
        spr, (lo0, la0), r = M.unia(tuple(unia[0]), tuple(unia[1]))
        x, y = km.xy(lo0, la0)
        st.put(spr, x, y, P.mapa, w=spr.w / r * km.z, anchor=(0, 0), alpha=unia[2], z=0.5, shadow=(2 * sz, 3 * sz, 3 * sz, 0.35 * unia[2]))


def zmiana(kolory, efekty, n, t, t0, nowy, d=0.4):
    """Kawałek n zmienia barwę w chwili t0: nowy wycinek wyskakuje z odbiciem nad starym (pop + później fala i +1)."""
    if t < t0:
        return
    k = pr(t, t0, d)
    if k < 1:
        efekty[n] = dict(sk=1 + 0.12 * math.sin(math.pi * k), z=0.3, lift=8 * math.sin(math.pi * k))
    kolory[n] = nowy


def napis(st, km, txt, lon, lat, size=36, t=0.0, t0=-1.0, kolor=(60, 40, 30), obrys=(244, 236, 214)):
    x, y = km.xy(lon, lat)
    pop(st, J.napis_mapy(txt, size, kolor, obrys), x, y, PM + 0.02, t, t0, h=size * 1.4, anchor=(0.5, 0.5), shadow=None, z=0.4)


def kropka_mapy(st, km, nazwa, t=0.0, t0=-1.0, h=18):
    x, y = km.xy(*M.MIASTA[nazwa])
    pop(st, J.kropka_miasta(), x, y, PM + 0.015, t, t0, h=h, anchor=(0.5, 0.5), shadow=None, z=0.35)
    return x, y


def wstrzas(t, t0, sila=8.0, d=0.35):
    """Wstrząs kamery po uderzeniu (przesunięcie dx, dy)."""
    if not (t0 <= t < t0 + d):
        return 0.0, 0.0
    a = sila * (1 - (t - t0) / d)
    return a * math.sin(t * 90), a * math.cos(t * 77)


# ---------- 1. świat → Półwysep ----------

KAM_SWIAT = [(0.0, 12.0, 32.0, 3.0), (1.9, 11.5, 44.5, 15.0), (3.1, 12.4, 42.1, 62.0), (99.0, 12.4, 42.1, 70.0)]
POWITANIA = [("piemont", "CERÈA!", -1), ("wenecja", "BONDÌ!", 1), ("lacjum", "AÒ!", -1), ("neapol", "UÈ!", 1), ("sycylia", "SABBINIDICA!", 1)]
ROZSUN = {"sardynia": 0, "austria": 1, "parma": 2, "modena": 3, "toskania": 4, "papiez": 5, "sycylie": 6}


def kam_swiat(t, T):
    lon, lat, z = M.lot(t, [(a, b, c, d if a < 50 else d) for a, b, c, d in KAM_SWIAT[:-1]] + [(T, *KAM_SWIAT[-1][1:])])
    return M.MapaKam(lon, lat, z)


def s_swiat(st, t, T):
    """Elementy (opis + kwestia): kurtyna uchylona od klatki 0 (render) · mapa świata: kontynenty z jasnego papieru na
    niebieskim morzu, siatka · kamera od 0,0 s leci przez Atlantyk nad Europę i na Półwysep (lot logarytmiczny) · „1850” —
    zawieszka z rokiem · „didn't exist” — tabliczka „ITALY?” wyskakuje nad butem i przekreśla ją czerwony X · „seven states”
    — but pęka na 7 państw: każde wyskakuje po kolei i odsuwa się od środka (rozsunięcie), licznik 1…7 · „hardly anyone
    spoke Italian” — dymki powitań w dialektach (CERÈA!, BONDÌ!, AÒ!, UÈ!, SABBINIDICA!) · GAG po kwestii: dymki AÒ! i UÈ!
    zderzają się nad Apeninami, nad nimi „???”."""
    km = kam_swiat(t, T)
    swiatlo(st, t)
    t_e, t_7, t_h = sl("exist"), sl("seven"), sl("hardly")
    t_g = po_kw(-0.35)
    kolory = {k: (POCZATEK[k] if t >= t_7 else M.LAD) for k in M.KAWALEK_PANSTWA}
    efekty = {}
    if t >= t_7:
        lc, bc = 12.3, 42.6
        for n in M.KAWALEK_PANSTWA:
            i = ROZSUN[M.KAWALEK_PANSTWA[n]]
            k = pr(t, t_7 + 0.11 * i, 0.32)
            r_ = pr(t, t_7 + 0.11 * i, 0.9)
            nl, nb = srodek(n)
            ux, uy = (nl - lc) * M.C, -(nb - bc)
            dl = math.hypot(ux, uy) or 1
            rozs = 10 * math.sin(math.pi * min(1.0, r_)) + 4 * (r_ >= 1)
            efekty[n] = dict(sk=1 + 0.16 * math.sin(math.pi * k), dx=ux / dl * rozs, dy=uy / dl * rozs, lift=10 * math.sin(math.pi * k),
                             z=0.1 * i)
    mapa(st, t, km, kolory, efekty)
    zawieszka(st, t, "1850", 160, 200, sl("1850") - 0.25, dur=2.6, size=40, p=PM + 0.04, drop=360)
    bx, by = km.xy(12.6, 44.6)
    tab(st, t, "ITALY?", bx, by - 40, t_e - 0.1, dur=max(0.3, t_7 - t_e + 0.05), size=34)
    if t_e + 0.25 <= t < t_7 + 0.05:
        krzyzyk(st, t, bx, by - 40, t_e + 0.25, h=110)
    licz = int(clamp((t - t_7) / 0.11 + 1, 0, 7)) if t >= t_7 else 0
    if licz:
        st.put(J.napis_jasny(f"{licz} STATES" if licz > 1 else "1 STATE", 54, (250, 236, 170)), 360, 230, PM + 0.05, h=64,
               anchor=(0.5, 0.5), shadow=(2, 3, 4, 0.4), z=0.9, alpha=1 - pr(t, t_h + 0.6, 0.3))
    for i, (n, txt, strona) in enumerate(POWITANIA):
        x, y = km.xy(*srodek(n))
        dx = 0.0
        if n in ("lacjum", "neapol") and t > t_g:
            dx = (1 if n == "lacjum" else -1) * 40 * ease(pr(t, t_g, 0.35)) - (1 if n == "lacjum" else -1) * 12 * pr(t, t_g + 0.35, 0.2)
        dymek(st, t, txt, x + dx, y, t_h + 0.12 * i, strona=strona, size=26, maks_w=260)
    if t > t_g + 0.3:
        x, y = km.xy(13.6, 41.8)
        tab(st, t, "???", x, y - 170, t_g + 0.3, size=34)


# ---------- 2. Metternich ----------

def s_metternich(st, t, T):
    """Elementy: ciągłość mapy z ujęcia 1 (siedem kolorowych państw, Austria żółta) · kamera odjeżdża na północ (Alpy,
    Wiedeń) · fala światła nad Austrią i napis „AUSTRIA” · „chancellor” — w Wiedniu wyskakuje lalka kanclerza (ciemny frak,
    siwe włosy, order, szarfa), podpis „METTERNICH, AUSTRIA” z rozbłyskiem · „geographical expression” — dymek „JUST A GEOGRAPHICAL
    EXPRESSION!” pisany na oczach, usta się ruszają; Metternich śmieje się (ręce w górę, „HA HA!”) · GAG: nad Turynem
    wyskakuje błękitna chorągiewka Piemontu i tabliczka „HOLD MY WINE.”."""
    a = KAM_SWIAT[-1]
    lon, lat, z = M.lot(t, [(0.0, a[1], a[2], 70.0), (1.0, 13.2, 45.2, 30.0), (T, 13.0, 45.0, 31.0)])
    km = M.MapaKam(lon, lat, z)
    swiatlo(st, t)
    mapa(st, t, km, dict(POCZATEK))
    t_m, t_g = sl("chancellor"), sl("geographical")
    t_gag = po_kw(-0.3)
    vx, vy = km.xy(*M.MIASTA["Vienna"])
    fala(st, t, vx, vy, 0.5, r=300, d=0.7, kolor=(1.0, 0.85, 0.4))
    napis(st, km, "AUSTRIA", 15.0, 47.2, 34, t, 0.45, kolor=(90, 60, 20))
    kropka_mapy(st, km, "Vienna", t, 0.5)
    smiech = t > t_g + 1.0
    zam = math.sin(max(0.0, t - t_g - 1.0) * 14) if smiech else 0.0
    rozblysk(st, vx - 30, vy - 80, t, t_m - 0.25, r=260)
    lalka(st, t, "metternich", vx - 30, vy + 20, h=250, p=PM, k=pr(t, t_m - 0.25, 0.4), flip=-1, rece=(110 + 30 * zam, 120 + 30 * zam) if smiech else (30, 8),
          mowi=1.0 if t_g - 0.2 < t < t_g + 1.3 else 0.0, lean=3 * zam, z=0.5)
    zawieszka(st, t, "METTERNICH, AUSTRIA", vx - 30, vy - 330, t_m - 0.1, dur=1.3, size=26, p=PM + 0.04, drop=260)
    gx, gy = glowa("metternich", vx - 30, vy + 20, 250, -1)
    dymek(st, t, "JUST A GEOGRAPHICAL EXPRESSION!", gx - 10, gy + 30, t_g - 0.15, strona=-1, size=28, maks_w=280)
    if smiech:
        tab(st, t, "HA HA!", gx + 70, gy - 30, t_g + 1.0, size=26)
    tx, ty = km.xy(*M.MIASTA["Turin"])
    kropka_mapy(st, km, "Turin", t, 0.6)
    pop(st, J.choragiewka("piemont"), tx, ty, PM + 0.01, t, t_gag, h=80, anchor=(0.07, 1.0), z=0.6)
    tab(st, t, "HOLD MY WINE.", tx + 20, ty - 130, t_gag + 0.25, size=28)


# ---------- 3. Plombières ----------

def _salon(st, t):
    st.put(J.niebo("wnetrze"), J.CX, 560, 0.14, w=1500, anchor=(0.5, 0.5), shadow=None)
    Z0.rise(st, J.tapeta(), J.CX, 1010, 0.5, 1.0, t, 600, w=1500, anchor=(0.5, 1.0), wob=0, lift=900)
    Z0.rise(st, J.okno_sosny(), 360, 640, 0.52, 1.0, t, 601, h=430, anchor=(0.5, 1.0), wob=0, lift=600)
    Z0.rise(st, J.parkiet(), J.CX, 1306, 0.62, 1.0, t, 602, w=1700, anchor=(0.5, 1.0), wob=0, lift=300, shadow=(0, -4, 8, 0.3))


def s_plombieres(st, t, T):
    """Elementy: salon w uzdrowisku Plombières (tapeta w pasy, boazeria, wysokie okno z sosnami Wogezów, zasłony, parkiet)
    · okrągły stolik z mapką Włoch · czat z nagłówkiem „SECRET CHAT · PLOMBIÈRES 1858” · „Cavour” — Cavour wyskakuje zza stolika z lewej (okulary, broda pod
    brodą, surdut), podpis „CAVOUR, PIEDMONT” · „secret deal” — z prawej wyskakuje Napoleon III (wąsy, bródka, kepi), podpis
    „NAPOLEON III, FRANCE” · czat nad nimi: CAVOUR „HELP ME BEAT AUSTRIA?”, NAPOLEON III „PRICE: NICE + SAVOY.”, CAVOUR
    „…DEAL.”; usta mówiącego ruszają się przy jego wiadomości · GAG: kropla potu i tabliczka „GULP.” nad Cavourem, obaj
    podchodzą i ściskają sobie dłonie (dłoń w dłoń), błysk."""
    kam(st, t, T, 360, 600, 1.02, side=1, m1=1.08)
    swiatlo(st, t, (1.02, 0.98, 0.92))
    _salon(st, t)
    t_c = sl("Piedmont")
    t_n = sl("Napoleon")
    t_g = po_kw(-0.45)
    Z0.rise(st, J.stolik(), 360, 955, 0.84, pr(t, 0.05, 0.4), t, 610, h=200, anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.4), z=0.5)
    krok = ease(pr(t, t_g + 0.25, 0.5))
    cx, nx = lerp(190, 236, krok), lerp(530, 484, krok)
    msgs = [(t_c + 0.25, "CAVOUR", "HELP ME BEAT AUSTRIA?", BLEKIT, -1),
            (t_n - 0.4, "NAPOLEON III", "PRICE: NICE + SAVOY.", (176, 40, 44), 1),
            (po_kw(-0.75), "CAVOUR", "...DEAL.", BLEKIT, -1)]
    mowi_c = any(m[0] <= t < m[0] + 0.9 for m in (msgs[0], msgs[2]))
    mowi_n = msgs[1][0] <= t < msgs[1][0] + 1.0
    uscisk = t > t_g + 0.75
    rozblysk(st, cx, 760, t, t_c - 0.3, r=300)
    lalka(st, t, "cavour", cx, 960, h=330, p=0.8, k=pr(t, t_c - 0.3, 0.4), flip=1, rece=(75 if uscisk else 20, 6), mowi=1.0 if mowi_c else 0.0, z=0.3)
    rozblysk(st, nx, 760, t, t_n - 0.8, r=300)
    lalka(st, t, "napoleon3", nx, 960, h=340, p=0.8, k=pr(t, t_n - 0.8, 0.4), flip=-1, rece=(75 if uscisk else 30, 8), mowi=1.0 if mowi_n else 0.0, z=0.3)
    tab(st, t, "CAVOUR, PIEDMONT", 200, 560, t_c - 0.1, dur=1.4, size=22, p=0.82)
    tab(st, t, "NAPOLEON III, FRANCE", 510, 560, t_n - 0.6, dur=1.4, size=22, p=0.82)
    czat(st, t, msgs, 80, 200, szer=560, p=0.81)
    gx, gy = glowa("cavour", cx, 960, 330)
    if t > t_g:
        k = pr(t, t_g, 0.7)
        st.put(J.rek("kropla"), gx + 30, gy + 40 + 50 * ease(k), 0.82, h=28, anchor=(0.5, 0.5), alpha=1 - pr(t, t_g + 0.6, 0.2), shadow=None, z=0.6)
        tab(st, t, "GULP.", gx - 30, gy - 40, t_g, dur=0.9, size=26)
    if uscisk:
        blysk(st, 360, 790, 0.82, t, t_g + 0.8, r=200)
        if t > t_g + 0.8:
            tab(st, t, "DEAL!", 360, 700, t_g + 0.85, size=30)


# ---------- 4. wojna 1859 ----------

def s_wojna(st, t, T):
    """Elementy: mapa północnych Włoch z bliska (Piemont błękitny, Lombardia i Wenecja żółte, Parma, Modena, Toskania,
    Romania) · zawieszka „1859” · „crushed Austria” — pod Magentą i Solferino wyskakują skrzyżowane szable i wybuchy,
    wstrząs; francuscy piechurzy i bersalierzy napierają z zachodu, Austriacy w białych kurtkach uciekają na wschód w kurzu
    · „grabbed Lombardy” — Lombardia przełącza się na błękit (pop), fala, „+1” · „neighbours” — Parma, Modena, Toskania,
    Romania przełączają się po kolei, każda z „+1” · GAG: kamera odjeżdża na zachód, Nicea i Sabaudia odrywają się i lecą
    do Paryża (smuga), tam wyskakuje mały Napoleon III i je łapie, tabliczka „THE PRICE.”."""
    t_c, t_l, t_n = sl("crushed"), sl("Lombardy"), sl("neighbours")
    t_g = min(sl("neighbours") + 0.35, T - 1.5)
    lon, lat, z = M.lot(t, [(0.0, 9.6, 45.25, 150.0), (t_g, 10.4, 45.0, 165.0), (t_g + 0.55, 7.2, 46.2, 52.0), (T, 7.0, 46.3, 50.0)])
    dx, dy = wstrzas(t, t_c + 0.1, 7)
    dx2, dy2 = wstrzas(t, t_c + 0.45, 6)
    km = M.MapaKam(lon, lat, z, dx + dx2, dy + dy2)
    swiatlo(st, t)
    kolory, efekty = dict(POCZATEK), {}
    zmiana(kolory, efekty, "lombardia", t, t_l, BLEKIT)
    for i, n in enumerate(("parma", "modena", "toskania", "romania")):
        zmiana(kolory, efekty, n, t, t_n - 0.1 + 0.2 * i, BLEKIT)
    # Nicea i Sabaudia lecą do Paryża
    px, py = km.xy(*M.MIASTA["Paris"])
    for i, n in enumerate(("nizza", "savoia")):
        lot_k = pr(t, t_g + 0.45 + 0.12 * i, 0.6)
        if lot_k > 0:
            nl, nb = srodek(n)
            x0, y0 = km.xy(nl, nb)
            e = ease(lot_k)
            efekty[n] = dict(dx=(px - x0) * e, dy=(py - y0) * e - 60 * math.sin(math.pi * e), sk=1 - 0.6 * e, lift=12 * math.sin(math.pi * e),
                             z=0.8, alpha=1 - pr(lot_k, 0.85, 0.15))
            if lot_k >= 1:
                kolory[n] = None
    mapa(st, t, km, kolory, efekty)
    zawieszka(st, t, "1859", 140, 200, sl("1859") - 0.3, dur=2.2, size=38, p=PM + 0.04, drop=330)
    for i, c in enumerate(("Milan", "Turin", "Venice")):
        kropka_mapy(st, km, c, t, 0.1 + 0.05 * i)
    napis(st, km, "LOMBARDY", 9.75, 46.2, 30, t, 0.2)
    for i, c in enumerate(("Magenta", "Solferino")):
        x, y = km.xy(*M.MIASTA[c])
        pop(st, J.rek("wybuch"), x, y, PM + 0.03, t, t_c + 0.1 + 0.35 * i, h=110, anchor=(0.5, 0.5), z=0.7, znika=t_c + 0.6 + 0.35 * i, shadow=None)
        pop(st, J.rek("szable"), x, y - 20, PM + 0.035, t, t_c + 0.2 + 0.35 * i, h=90, anchor=(0.5, 0.5), z=0.8)
    # wojska: Francuzi i bersalierzy z zachodu, Austriacy uciekają na wschód
    ucieczka = ease(pr(t, t_c + 0.3, 1.6))
    for i, key in enumerate(("francuz1", "bersalier1", "francuz2", "bersalier2")):
        x, y = km.xy(8.35 + 0.18 * (i % 2) + 1.2 * ucieczka, 45.55 - 0.22 * (i // 2) - 0.05 * (i % 2))
        lalka(st, t, key, x, y, h=150, p=PM, k=pr(t, t_c - 0.4 + 0.08 * i, 0.4), flip=1, hop=6 if 0 < ucieczka < 1 else 0,
              rece=(70, 8), trzyma=(J.rek("muszkiet"), 88, (0.5, 0.62), 70, True), z=0.4 + 0.01 * i)
    for i, key in enumerate(("austriak1", "austriak2", "austriak3")):
        x, y = km.xy(9.3 + 0.2 * i + 1.6 * ucieczka, 45.45 - 0.12 * i)
        flip = 1 if t > t_c + 0.25 else -1
        lalka(st, t, key, x, y, h=140, p=PM, k=pr(t, t_c - 0.5 + 0.08 * i, 0.4) * (1 - pr(t, t_l + 0.4, 0.4)), flip=flip,
              hop=7 if 0 < ucieczka < 1 else 0, rece=(150, 150) if 0 < ucieczka < 1 else (10, 4), z=0.35)
        if 0 < ucieczka < 1:
            st.put(J.rek("kurz"), x - 30, y + 4, PM, h=26 + 18 * ucieczka, anchor=(0.5, 1.0), alpha=0.7 * (1 - ucieczka), shadow=None, z=0.3)
    for i, n in enumerate(("lombardia", "parma", "modena", "toskania", "romania")):
        t0 = t_l if i == 0 else t_n - 0.1 + 0.2 * (i - 1)
        x, y = km.xy(*srodek(n))
        fala(st, t, x, y, t0, r=220, d=0.6, kolor=(0.75, 0.85, 1.0))
        plus(st, t, x, y - 20, t0 + 0.05, size=52)
    if t > t_g + 0.35:
        ex, ey = km.xy(*M.MIASTA["Paris"])
        lalka(st, t, "napoleon3", ex, ey + 40, h=150, p=PM, k=pr(t, t_g + 0.35, 0.35), flip=1, rece=(120, 120), z=0.6)
        tab(st, t, "THE PRICE.", ex + 60, ey - 120, t_g + 0.95, size=30)


# ---------- 5. Tysiąc ----------

def _morze(st, t, przesun):
    st.put(J.niebo("dzien"), J.CX, 520, 0.14, w=1500, anchor=(0.5, 0.5), shadow=None)
    Z0.hang(st, J.slonce(), 600, 230, 0.17, 1.0, t, 3, h=120, drop=400, shadow=(4, 6, 8, 0.3))
    for i, (x, y, w_) in enumerate(((150, 260, 300), (520, 330, 260))):
        Z0.hang(st, J.chmura(i), x - 0.2 * przesun % 900, y, 0.21, 1.0, t, 30 + i, w=w_, sway=0.6, strings=(0.3, 0.7), shadow=(6, 9, 10, 0.2))
    st.put(J.wzgorze(7, (150, 160, 170), w=1800, h=300, base=150, amp=50), J.CX - 0.15 * przesun, 640, 0.3, w=1800, anchor=(0.5, 1.0),
           shadow=None, haze=0.3)
    for i, (y, p, kol) in enumerate(((640, 0.4, (96, 140, 170)), (760, 0.62, (80, 126, 160)), (930, 0.86, (66, 110, 148)))):
        xo = (przesun * (0.3 + 0.5 * i) + 30 * math.sin(t * (1.3 + 0.4 * i))) % 400
        st.put(J.woda(kol, w=2200, h=420, seed=3 + i), J.CX - xo + 200, y + 6 * math.sin(t * 2 + i), p, w=2200, anchor=(0.5, 0.0),
               shadow=(0, -4, 8, 0.25))


def _parowiec(st, t, x, y, p, h, nazwa, z=0.0):
    kol = math.sin(t * 2.2 + x) * 2.0
    st.put(J.parowiec(nazwa), x, y + 3 * math.sin(t * 2.4 + x / 50), p, h=h, anchor=(0.5, 1.0), rot=kol, z=z, shadow=(3, 4, 6, 0.3))
    s = h / 420
    st.put(J.kolo_lopatkowe(), x + (440 - 450) * s, y - (420 - 330) * s + 3 * math.sin(t * 2.4 + x / 50), p, h=150 * s, anchor=(0.5, 0.5),
           rot=-t * 220, z=z + 0.02, shadow=None)
    dymy(st, t, x + (440 - 450) * s, y - (420 - 60) * s, p - 0.002, k=1.0, seed=int(x) % 7, kolor=(80, 76, 74), w=160 * s / 0.45, n=3, z=z - 0.1)


def s_tysiac(st, t, T):
    """Elementy: Morze Liguryjskie (niebo, słońce, chmury, daleki brzeg Genui, trzy pasy fal w ruchu) · zawieszka „MAY 1860”
    · „Garibaldi” — na pokładzie parowca „PIEMONTE” wyskakuje Garibaldi (czerwona koszula, poncho, kapelusz, broda), podpis
    „GIUSEPPE GARIBALDI” · „sailed south” — dwa parowce kołowe płyną w prawo, koła się kręcą, dym z kominów · „a thousand” —
    licznik nad statkami liczy 0 → 1,000, na pokładach wyskakują ochotnicy w czerwonych koszulach · „red shirts” — błysk
    czerwieni na koszulach · GAG: licznik przeskakuje na 1,089, tabliczka „TO BE EXACT.”."""
    przesun = t * 60
    kam(st, t, T, 360, 600, 1.0, side=1, m1=1.06, drift=0.6)
    swiatlo(st, t, (1.02, 1.0, 0.96))
    _morze(st, t, przesun)
    t_g0, t_s, t_th, t_r = sl("Garibaldi"), sl("sailed"), sl("thousand"), sl("red")
    t_gag = po_kw(-0.45)
    zawieszka(st, t, "MAY 1860", 160, 200, 0.15, dur=2.0, size=32, p=0.86, drop=300)
    x2 = 130 + 20 * t
    _parowiec(st, t, x2, 770, 0.62, 170, "LOMBARDO", z=0.0)
    x1 = 250 + 16 * t
    # ochotnicy na pokładach (wyskakują, kiedy licznik rośnie)
    for i in range(6):
        key = ("ochotnik1", "ochotnik2", "ochotnik3", "ochotnik4")[i % 4]
        lalka(st, t, key, x1 - 250 + 60 * i + (90 if i > 2 else 0), 860, h=120, p=0.78, k=pr(t, t_th + 0.12 * i, 0.3), flip=1,
              rece=(20 + 10 * math.sin(t * 6 + i), 6), z=0.1 + 0.01 * i, tint=(1.1, 1.0, 1.0) if t_r <= t < t_r + 0.25 else None)
    for i in range(4):
        lalka(st, t, ("ochotnik2", "ochotnik4", "ochotnik1", "ochotnik3")[i], x2 - 150 + 70 * i, 690, h=70, p=0.6, k=pr(t, t_th + 0.3 + 0.1 * i, 0.3),
              flip=1, z=0.05)
    _parowiec(st, t, x1, 965, 0.8, 300, "PIEMONTE", z=0.2)
    gx = x1 + 90
    rozblysk(st, gx, 760, t, t_g0 - 0.3, r=260, p=0.79)
    lalka(st, t, "garibaldi", gx, 860, h=190, p=0.785, k=pr(t, t_g0 - 0.3, 0.4), flip=1, rece=(130, 10), z=0.3)
    zawieszka(st, t, "GIUSEPPE GARIBALDI", min(gx, 520), 330, t_g0 - 0.1, dur=1.6, size=26, p=0.86, drop=260)
    if t >= t_th - 0.1:
        if t < t_gag:
            licznik(st, t, 360, 260, t_th - 0.1, max(0.6, t_r - t_th + 0.3), 0, 1000, size=56, p=0.81)
        else:
            licznik(st, t, 360, 260, t_gag, 0.35, 1000, 1089, size=56, p=0.81)
            tab(st, t, "TO BE EXACT.", 360, 350, t_gag + 0.35, size=28, p=0.815)


# ---------- 6. Południe ----------

def _po_1860(kolory):
    for n in ("piemont", "sardynia", "lombardia", "parma", "modena", "toskania", "romania"):
        kolory[n] = BLEKIT
    kolory["nizza"] = kolory["savoia"] = None


def s_poludnie(st, t, T):
    """Elementy: mapa Południa (Sycylia i Królestwo Obojga Sycylii w szarozieleni Burbonów; północ już błękitna, Nicei i
    Sabaudii nie ma) · czerwona strzałka kreśli się z Genui do Marsali, po niej płynie mały parowiec · „five months” —
    tabliczka „MAY – OCT 1860” · „Sicily” — Sycylia przełącza się na czerwień (pop, fala, „+1”), dwaj żołnierze Burbonów
    uciekają · „Naples” — strzałka przez Cieśninę Mesyńską do Neapolu, Neapol czerwony, „+1” · GAG: burboński żołnierz
    upuszcza muszkiet, tabliczka „BYE!”."""
    t_f, t_s, t_n = sl("five"), sl("Sicily"), sl("Naples")
    t_g = po_kw(-0.35)
    lon, lat, z = M.lot(t, [(0.0, 11.2, 41.6, 62.0), (t_s, 13.0, 39.6, 76.0), (T, 14.0, 39.6, 80.0)])
    km = M.MapaKam(lon, lat, z)
    swiatlo(st, t)
    kolory, efekty = dict(POCZATEK), {}
    _po_1860(kolory)
    zmiana(kolory, efekty, "sycylia", t, t_s, CZERWONA)
    zmiana(kolory, efekty, "neapol", t, t_n, CZERWONA)
    mapa(st, t, km, kolory, efekty)
    for c in ("Genoa", "Marsala", "Palermo", "Naples"):
        kropka_mapy(st, km, c, t, 0.1)
    trasa1 = [km.xy(*p) for p in ((8.93, 44.3), (9.6, 42.6), (10.8, 39.6), (12.3, 38.0))]
    koniec1 = strzalka(st, t, trasa1, 0.15, max(0.5, t_s - 0.45), kolor=(196, 40, 36), szer=8)
    if koniec1 and t < t_s + 0.4:
        st.put(J.parowiec_ikona(), koniec1[0], koniec1[1] - 6, PM + 0.03, h=44, anchor=(0.5, 1.0), shadow=(2, 3, 3, 0.3), z=0.8)
    trasa2 = [km.xy(*p) for p in ((12.6, 37.9), (13.6, 38.2), (15.3, 38.25), (15.9, 38.7), (16.2, 39.6), (15.4, 40.4), (14.4, 40.8))]
    strzalka(st, t, trasa2, t_s + 0.15, max(0.4, t_n - t_s), kolor=(196, 40, 36), szer=8)
    tab(st, t, "MAY – OCT 1860", 360, 220, t_f - 0.15, size=30)
    for n, t0 in (("sycylia", t_s), ("neapol", t_n)):
        x, y = km.xy(*srodek(n))
        fala(st, t, x, y, t0, r=240, d=0.6, kolor=(1.0, 0.7, 0.6))
        plus(st, t, x, y - 20, t0 + 0.05, size=52, kolor=(250, 120, 100))
    for i, key in enumerate(("burbon1", "burbon2")):
        ucieka = ease(pr(t, t_s - 0.1 + 0.1 * i, 0.9))
        x, y = km.xy(13.6 + 0.4 * i + 1.6 * ucieka, 37.75 + 0.35 * ucieka)
        upuszcza = i == 1 and t > t_g
        lalka(st, t, key, x, y, h=140, p=PM, k=pr(t, 0.2 + 0.1 * i, 0.4), flip=1, hop=7 if 0 < ucieka < 1 else 0,
              rece=(150, 150) if 0 < ucieka < 1 else (10, 4), trzyma=None if upuszcza or i == 0 else (J.rek("muszkiet"), 60, (0.5, 0.62), 0, False), z=0.4)
        if upuszcza:
            k = pr(t, t_g, 0.35)
            st.put(J.rek("muszkiet"), x + 20, y - 40 + 40 * k * k, PM + 0.001, h=60, anchor=(0.5, 0.62), rot=80 * k, shadow=(2, 3, 3, 0.3), z=0.45)
            tab(st, t, "BYE!", x, y - 150, t_g + 0.1, size=28)


# ---------- 7. Teano ----------

def _teano(st, t):
    st.put(J.niebo("dzien"), J.CX, 520, 0.14, w=1500, anchor=(0.5, 0.5), shadow=None)
    Z0.hang(st, J.slonce((250, 196, 96)), 170, 240, 0.17, 1.0, t, 4, h=110, drop=400, shadow=(4, 6, 8, 0.3))
    Z0.hang(st, J.chmura(2), 520, 280, 0.21, 1.0, t, 33, w=280, sway=0.6, strings=(0.3, 0.7), shadow=(6, 9, 10, 0.2))
    st.put(J.wzgorze(11, (150, 160, 120), w=1800, h=360, base=160, amp=70), J.CX, 680, 0.3, w=1800, anchor=(0.5, 1.0), shadow=None, haze=0.25)
    st.put(J.winnica(), J.CX + 60, 760, 0.42, w=1500, anchor=(0.5, 1.0), shadow=(0, -4, 8, 0.25))
    for i, (x, v) in enumerate(((60, 0), (640, 1))):
        st.put(J.dab(v), x, 830, 0.5, h=380, anchor=(0.5, 1.0), rot=0.6 * noise(t, 70 + i, 0.4), shadow=(4, 6, 8, 0.3))
    st.put(J.mur_kamienny(), 470, 840, 0.55, w=700, anchor=(0.5, 1.0))
    st.put(J.pole((196, 172, 120)), J.CX, 830, 0.62, w=1800, anchor=(0.5, 0.0), shadow=(0, -4, 8, 0.3))


def s_teano(st, t, T):
    """Elementy: droga pod Teano (niebo, jesienne słońce, wzgórza, winnica, dwa dęby, kamienny mur, droga) · zawieszka
    „TEANO, OCT 1860” · Garibaldi wchodzi z lewej z czerwonym kawałkiem mapy Południa w dłoni · z prawej wchodzi król Wiktor
    Emanuel II (wąsy, bródka, mundur, błękitna szarfa, bikorn z pióropuszem), podpis „KING VICTOR EMMANUEL II” · „handed it
    all” — kawałek przechodzi z dłoni do dłoni i zmienia barwę na błękit (błysk) · „the King” — nad królem „THANKS!” ·
    „left for his farm” — Garibaldi odwraca się i odchodzi w lewo z workiem ziarna · GAG: „NO REWARD!” nad Garibaldim, król
    drapie się po głowie."""
    kam(st, t, T, 360, 600, 1.04, side=-1, m1=1.1)
    swiatlo(st, t, (1.04, 0.99, 0.9))
    _teano(st, t)
    t_h, t_k, t_f = sl("handed"), sl("King"), sl("left")
    t_g = po_kw(-0.4)
    zawieszka(st, t, "TEANO, OCT 1860", 360, 200, 0.1, dur=2.0, size=30, p=0.86, drop=300)
    # Garibaldi: wchodzi z lewej, podaje, odwraca się i odchodzi
    wej = ease(pr(t, 0.0, 0.9))
    odch = ease(pr(t, t_f, 1.4))
    gx = lerp(-60, 255, wej) - 340 * odch
    flip_g = 1 if t < t_f - 0.1 else -1
    podal = t >= t_h + 0.35
    sw, (lo0, la0), r = M.kawalek("neapol", CZERWONA if t < t_h + 0.45 else BLEKIT)
    kawalek_g = (sw, 70, (0.5, 0.5), 0, False)
    dg = lalka(st, t, "garibaldi", gx, 960, h=300, p=0.8, flip=flip_g, hop=8 if (0 < wej < 1 or 0 < odch < 1) else 0,
               rece=(70 if t > t_h - 0.4 and not podal else 15, 6), trzyma=None if podal else kawalek_g, z=0.3)
    if t >= t_f:
        st.put(J.rek("worek"), gx + 35 * flip_g, 760, 0.79, h=90, anchor=(0.5, 0.5), sx=flip_g, z=0.2, rot=4 * noise(t, 9, 1))
    # król
    wej_k = ease(pr(t, 0.4, 0.9))
    kx = lerp(800, 470, wej_k)
    drapie = t > t_g + 0.3
    dk = lalka(st, t, "vittorio", kx, 960, h=320, p=0.8, flip=-1, hop=7 if 0 < wej_k < 1 else 0,
               rece=(165 + 12 * math.sin(t * 20) if drapie else (70 if t > t_h - 0.2 else 15), 6),
               trzyma=kawalek_g if podal and not drapie else None, z=0.31)
    if podal and drapie and dk:
        st.put(sw, kx - 30, 830, 0.81, h=70, anchor=(0.5, 0.5), rot=-20, z=0.4)
    zawieszka(st, t, "KING VICTOR EMMANUEL II", 470, 300, 0.9, dur=1.6, size=24, p=0.86, drop=260)
    if t_h + 0.35 <= t < t_h + 0.7:
        blysk(st, 360, 800, 0.82, t, t_h + 0.4, r=220)
        fala(st, t, 360, 800, t_h + 0.4, r=200, d=0.5, kolor=(0.75, 0.85, 1.0))
    kgx, kgy = glowa("vittorio", kx, 960, 320, -1)
    tab(st, t, "THANKS!", kgx, kgy - 60, t_k + 0.1, dur=1.2, size=28)
    tab(st, t, "NO REWARD!", gx + 40, 560, t_f + 0.35, dur=1.2, size=28)


# ---------- 8. Królestwo ----------

PO_TEANO = ("piemont", "sardynia", "lombardia", "parma", "modena", "toskania", "romania", "neapol", "sycylia")


def s_krolestwo(st, t, T):
    """Elementy: cała mapa Półwyspu (północ i Południe błękitne, Wenecja żółta, Państwo Kościelne białe) · „1861” —
    zawieszka · „Kingdom of Italy” — na Turyn spada korona, fala, wstrząs, Marche i Umbria przełączają się na błękit (+1),
    granice między błękitnymi kawałkami znikają (scalony wycinek), zjeżdża wstęga „KINGDOM OF ITALY” · „Venice” — Wenecja
    przełącza się na błękit, fala, „+1”, tabliczka „1866” · „Rome” — wybuch w murze przy Rzymie, Lacjum przełącza się na
    błękit, „+1”, „1870” · GAG: przy Rzymie wyrasta Bazylika, wyskakuje papież Pius IX, chowa się i zatrzaskuje drzwi,
    tabliczka „NOPE.”."""
    t_k, t_v, t_r = sl("Kingdom"), sl("Venice"), sl("Rome")
    t_g = min(po_kw(-0.45), T - 1.25)
    dx, dy = wstrzas(t, t_k + 0.25, 8)
    lon, lat, z = M.lot(t, [(0.0, 12.6, 42.4, 60.0), (T, 12.7, 42.2, 68.0)])
    km = M.MapaKam(lon, lat, z, dx, dy)
    swiatlo(st, t)
    kolory, efekty = dict(POCZATEK), {}
    _po_1860(kolory)
    kolory["neapol"] = kolory["sycylia"] = BLEKIT
    zmiana(kolory, efekty, "marche", t, t_k + 0.25, BLEKIT)
    zmiana(kolory, efekty, "wenecja", t, t_v, BLEKIT)
    zmiana(kolory, efekty, "lacjum", t, t_r + 0.1, BLEKIT)
    scal = ease(pr(t, t_k + 0.5, 0.6))
    mapa(st, t, km, kolory, efekty, unia=(PO_TEANO + ("marche",), BLEKIT, scal))
    zawieszka(st, t, "1861", 150, 200, sl("1861") - 0.3, dur=2.0, size=38, p=PM + 0.04, drop=330)
    tx, ty = km.xy(*M.MIASTA["Turin"])
    if t > t_k - 0.35:
        k = pr(t, t_k - 0.35, 0.6)
        yy = ty - 30 - (1 - back(k, 1.3)) * 400
        st.put(J.korona(), tx, yy, PM + 0.05, h=70, anchor=(0.5, 1.0), rot=6 * settle(k, 2, 1), shadow=(3, 6, 6, 0.4), z=0.9)
    fala(st, t, tx, ty, t_k + 0.25, r=420, d=0.8, kolor=(1.0, 0.9, 0.6), grub=1.4)
    mx, my = km.xy(*srodek("marche"))
    plus(st, t, mx, my, t_k + 0.3, size=48)
    if t > t_k + 0.4:
        Z0.hang(st, J.wstega("KINGDOM OF ITALY", w=520, kolor=(244, 240, 232), farba=(40, 100, 60)), 360, 180, PM + 0.06,
                pr(t, t_k + 0.4, 0.7), t, 81, h=80, drop=300, shadow=(4, 6, 6, 0.35))
    for n, t0, rok in (("wenecja", t_v, "1866"), ("lacjum", t_r + 0.1, "1870")):
        x, y = km.xy(*srodek(n))
        fala(st, t, x, y, t0, r=220, d=0.6, kolor=(0.75, 0.85, 1.0))
        plus(st, t, x, y - 10, t0 + 0.05, size=48)
        tab(st, t, rok, x + (70 if n == "wenecja" else -80), y + 40, t0 + 0.1, size=26)
    rx, ry = km.xy(*M.MIASTA["Rome"])
    pop(st, J.rek("wybuch"), rx + 10, ry, PM + 0.03, t, t_r - 0.05, h=90, anchor=(0.5, 0.5), znika=t_r + 0.4, shadow=None, z=0.8)
    if t > t_g:
        pop(st, J.watykan(), rx - 40, ry + 40, PM + 0.02, t, t_g, h=170, anchor=(0.5, 1.0), z=0.7)
        chowa = pr(t, t_g + 0.6, 0.2)
        lalka(st, t, "papiez", rx - 40, ry + 42, h=170, p=PM + 0.021, k=pr(t, t_g + 0.1, 0.3), sink=chowa, flip=1, rece=(150, 20), z=0.75,
              mowi=1.0 if t_g + 0.25 < t < t_g + 0.6 else 0.0)
        if t > t_g + 0.7:
            pop(st, J.drzwi_watykanu(), rx - 40, ry + 40, PM + 0.022, t, t_g + 0.7, h=54, anchor=(0.5, 1.0), z=0.8, d=0.2)
            tab(st, t, "NOPE.", rx - 40, ry - 170, t_g + 0.75, size=32)


# ---------- 9. Dwie wioski ----------

def _wioski(st, t):
    st.put(J.niebo("rano"), J.CX, 520, 0.14, w=1500, anchor=(0.5, 0.5), shadow=None)
    Z0.hang(st, J.slonce(), 590, 230, 0.17, 1.0, t, 5, h=100, drop=400, shadow=(4, 6, 8, 0.3))
    for i, (x, y, w_) in enumerate(((140, 260, 260), (470, 210, 220))):
        Z0.hang(st, J.chmura(3 + i), x + 10 * noise(t, 60 + i, 0.1), y, 0.21, 1.0, t, 61 + i, w=w_, sway=0.6, strings=(0.3, 0.7), shadow=(6, 9, 10, 0.2))
    st.put(J.wzgorze(19, (160, 170, 130), w=1800, h=320, base=170, amp=60), J.CX, 640, 0.3, w=1800, anchor=(0.5, 1.0), shadow=None, haze=0.3)
    # wzgórze pośrodku (między wioskami) z drogą
    st.put(J.wzgorze(23, (126, 150, 84), w=900, h=520, base=330, amp=40), 360, 860, 0.45, w=900, anchor=(0.5, 1.0), shadow=(0, -4, 10, 0.3))
    for i, (x, y, v, kol) in enumerate(((70, 760, 0, (214, 192, 150)), (150, 780, 1, (220, 200, 160)), (40, 800, 2, (206, 186, 146)))):
        st.put(J.dom_wiejski(v, kol), x, y, 0.5, h=150, anchor=(0.5, 1.0), shadow=(3, 5, 6, 0.3), z=0.1 * i)
    st.put(J.dzwonnica(0), 110, 740, 0.49, h=280, anchor=(0.5, 1.0), shadow=(3, 5, 6, 0.3))
    for i, (x, y, v, kol) in enumerate(((650, 760, 3, (226, 206, 170)), (570, 780, 4, (210, 196, 160)), (690, 800, 5, (218, 196, 156)))):
        st.put(J.dom_wiejski(v, kol), x, y, 0.5, h=150, anchor=(0.5, 1.0), shadow=(3, 5, 6, 0.3), z=0.1 * i)
    st.put(J.dzwonnica(1), 610, 740, 0.49, h=300, anchor=(0.5, 1.0), shadow=(3, 5, 6, 0.3))
    st.put(J.pole((150, 168, 92)), J.CX, 830, 0.62, w=1800, anchor=(0.5, 0.0), shadow=(0, -4, 8, 0.3))


def s_wioska(st, t, T):
    """Elementy (reżyser 30.11: „dwa ludziki włoskie, jeden po jednej stronie wioski, a drugi po drugiej… próbują się
    dogadać po włosku te same zdania, ale nie potrafią”): rano, dalekie wzgórza, pośrodku wzgórze z drogą · z lewej wioska
    (trzy domy, dzwonnica), z prawej wioska (trzy domy, wieża) · „villages” — przed każdą wyskakuje chłop: z lewej
    Piemontczyk (kapelusz z rondem, czerwona chusta), z prawej Lombardczyk (czapka, fartuch, broda) · „said the same thing”
    — dymki pisane na oczach: „CÒS IT FAS?” i „COSA TE FET?”, pod każdym „= WHAT ARE YOU DOING?”; usta się ruszają ·
    „couldn't understand” — drugie dymki „I CAPISSO NEN!” i „CAPISSI MINGA!”, duże „???” nad oboma, wzruszają ramionami
    (ręce w górę) · GAG: przez wzgórze przechodzi osioł z dymkiem „HEE-HAW!”, obaj kiwają głowami, tabliczka „FINALLY!”."""
    kam(st, t, T, 360, 600, 1.0, side=1, m1=1.07)
    swiatlo(st, t, (1.02, 1.0, 0.94))
    _wioski(st, t)
    t_v, t_s, t_c = sl("villages"), sl("said"), sl("understand")
    t_g = max(po_kw(-0.2), T - 1.55)  # reżyser 30.11: ujęcie o 1 s dłuższe — dymki dłużej na ekranie, osioł pod koniec
    wzrusza = t_c + 0.3 < t < t_c + 1.1
    kiwa = t > t_g + 0.4
    for key, x, flip, t0, txt1, txt2, strona in (("chlop_p", 150, 1, t_v - 0.2, "CÒS IT FAS?", "I CAPISSO NEN!", -1),
                                                  ("chlop_l", 570, -1, t_v, "COSA TE FET?", "CAPISSI MINGA!", 1)):
        rozblysk(st, x, 800, t, t0, r=260)
        mowi = (t_s - 0.1 < t < t_s + 0.8) or (t_c - 0.2 < t < t_c + 0.6)
        lalka(st, t, key, x, 975, h=290, p=0.8, k=pr(t, t0, 0.4), flip=flip, rece=(150, 150) if wzrusza else (25, 8), mowi=1.0 if mowi else 0.0,
              lean=4 * math.sin(t * 9) if kiwa and t < t_g + 1.4 else 0.0, z=0.3)
        gx, gy = glowa(key, x, 975, 290, flip)
        d1 = t_s - 0.15 + (0.15 if strona < 0 else 0)
        d2 = t_c - 0.2 + (0.15 if strona < 0 else 0)
        dymek(st, t, txt1, gx, gy + 30, d1, dur=max(0.8, d2 - d1 - 0.05), strona=strona, size=30, maks_w=250,
              pod="= WHAT ARE YOU DOING?")
        dymek(st, t, txt2, gx, gy + 30, d2, dur=max(1.4, T - 0.25 - d2), strona=strona, size=30, maks_w=250,
              pod="= I DON'T UNDERSTAND!")
    tab(st, t, "???", 360, 420, t_c + 0.35, dur=max(1.4, t_g + 0.45 - t_c - 0.35), size=44)
    if t > t_g:
        k = pr(t, t_g, 2.2)
        ox = lerp(200, 560, k)
        st.put(J.osiol(), ox, 840 - 6 * abs(math.sin(t * 10)), 0.64, h=120, anchor=(0.5, 1.0), shadow=(3, 5, 6, 0.3), z=0.5)
        dymek(st, t, "HEE-HAW!", ox + 50, 740, t_g + 0.1, dur=1.0, strona=1, size=28, maks_w=250, pisz=False)
        tab(st, t, "FINALLY!", 360, 300, t_g + 0.5, size=34)


# ---------- 10. Dialekty ----------

DIALEKTY = [("piemont", "CÒS IT FAS?", -1), ("lombardia", "COSA TE FET?", 1), ("wenecja", "COSSA FASTU?", 1), ("toskania", "CHE FAI?", -1),
            ("lacjum", "CHE STAI A FÀ?", -1), ("neapol", "CHE STAJE FACENNO?", 1), ("sycylia", "CHI STAI FACENNU?", 1)]
WSZYSTKIE = PO_TEANO + ("marche", "wenecja", "lacjum")


def s_dialekty(st, t, T):
    """Elementy: cała mapa Włoch po 1870 r. (jeden błękitny wycinek; Trydent i Triest dalej austriackie) · dymki „co robisz?”
    w dialektach wyskakują po kolei nad całym butem (CÒS IT FAS?, COSA TE FET?, COSSA FASTU?, CHE FAI?, CHE STAI A FÀ?,
    CHE STAJE FACENNO?, CHI STAI FACENNU?) · „one in forty” — dymki znikają, wyskakuje plansza z czterdziestoma główkami
    (5 × 8), zapala się jedna (toskańska), licznik „1 IN 40” · „Italy was made” — zjeżdża wstęga „ITALY” i wyskakuje zielony
    ptaszek · „Italians weren't” — druga wstęga „ITALIANS” i czerwony X (lista zadań), główki podskakują (reżyser 30.11:
    ujęcie o 1 s krótsze — krótsza kwestia zamiast cytatu)."""
    lon, lat, z = M.lot(t, [(0.0, 12.6, 42.3, 62.0), (T, 12.6, 42.2, 70.0)])
    km = M.MapaKam(lon, lat, z)
    swiatlo(st, t)
    t_f, t_m, t_i = sl("forty"), sl("made"), sl("weren")
    kolory = {k: BLEKIT for k in WSZYSTKIE}
    kolory["nizza"] = kolory["savoia"] = None
    mapa(st, t, km, kolory, unia=(WSZYSTKIE, BLEKIT, 1.0))
    for i, (n, txt, strona) in enumerate(DIALEKTY):
        x, y = km.xy(*srodek(n))
        dymek(st, t, txt, x, y, 0.1 + 0.11 * i, dur=max(0.3, t_f - 0.3 - 0.1 - 0.11 * i), strona=strona, size=22, maks_w=220, pisz=False)
    if t > t_f - 0.35:
        k = pr(t, t_f - 0.35, 0.35)
        pop(st, J.tablica_glowek(), 360, 560, PM + 0.05, t, t_f - 0.35, h=430, anchor=(0.5, 0.5), z=0.8, shadow=(5, 8, 9, 0.4))
        for i in range(40):
            r_, c_ = divmod(i, 5)
            x, y = 360 - 2 * 62 + c_ * 62, 560 - 3.5 * 48 + r_ * 48
            jasna = i == 17 and t > t_f + 0.15
            skok = 6 * abs(math.sin(t * 10 + i)) if t > t_i + 0.2 else 0
            pop(st, J.glowka(jasna), x, y - skok, PM + 0.06, t, t_f - 0.25 + 0.012 * i, h=44, anchor=(0.5, 0.5), z=0.9, shadow=None)
            if jasna:
                st.put(J.glow(), x, y, PM + 0.059, w=110 + 10 * math.sin(t * 8), anchor=(0.5, 0.5), mode="add", alpha=0.7,
                       tint=(1.0, 0.85, 0.4), shadow=None, z=0.85)
        licznik(st, t, 360, 300, t_f + 0.15, 0.3, 0, 1, fmt="{} IN 40", size=60)
    # lista zadań: ITALY ✓, ITALIANS ✗ (reżyser 30.11: ujęcie o 1 s krótsze — krótsza kwestia)
    if t > t_m - 0.35:
        Z0.hang(st, J.wstega("ITALY", w=360, kolor=(244, 240, 232), farba=(40, 100, 60)), 330, 800, PM + 0.07,
                pr(t, t_m - 0.35, 0.5), t, 82, h=74, drop=500, shadow=(4, 6, 6, 0.35))
        ZNAKI.add((KWESTIA["klucz"], round(t_m, 3), "OK"))
        pop(st, J.ptaszek(), 530, 838, PM + 0.09, t, t_m, h=90, anchor=(0.5, 0.5), z=0.95)
    if t > t_i - 0.35:
        Z0.hang(st, J.wstega("ITALIANS", w=360, kolor=(244, 240, 232), farba=(170, 40, 50)), 330, 890, PM + 0.08,
                pr(t, t_i - 0.35, 0.5), t, 83, h=74, drop=600, shadow=(4, 6, 6, 0.35))
        krzyzyk(st, t, 530, 928, t_i + 0.1, h=80)


# ---------- 11. Szkoła ----------

def _klasa(st, t):
    st.put(J.niebo("wnetrze"), J.CX, 560, 0.14, w=1500, anchor=(0.5, 0.5), shadow=None)
    st.put(J.sciana_klasy(), J.CX, 1010, 0.5, w=1500, anchor=(0.5, 1.0), shadow=None)
    st.put(J.tablica_szkolna(), 300, 600, 0.52, w=440, anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.35))
    spr, (lo0, la0), r = M.unia(WSZYSTKIE, BLEKIT)
    st.put(spr, 610, 380, 0.52, h=210, anchor=(0.5, 0.0), shadow=(3, 5, 6, 0.3))
    st.put(J.parkiet((140, 104, 70)), J.CX, 1306, 0.62, w=1700, anchor=(0.5, 1.0), shadow=(0, -4, 8, 0.3))


def s_szkola(st, t, T):
    """Elementy: klasa (ściana, tablica, mapa Włoch na ścianie, ławki) · „Florence's dialect” — na tablicy pisze się kredą
    „CHE FAI?”, obok wyskakuje pieczątka „FLORENCE” z koroną; nauczyciel (okulary, wąsy) wskazuje tablicę wskaźnikiem ·
    „in schools” — troje dzieci w ławkach powtarza (dymki „CHE FAI?”) · „on TV” — z prawej wjeżdża telewizor z lat 50.
    na nóżkach (smuga ruchu), na ekranie spikerka, dymek „BUONASERA!”, tabliczka „1954” · GAG: jedno dziecko odpowiada
    „UÈ!”, nauczyciel łapie się za głowę."""
    kam(st, t, T, 360, 600, 1.02, side=1, m1=1.08)
    swiatlo(st, t, (1.0, 1.0, 0.96))
    _klasa(st, t)
    t_f, t_s, t_tv = sl("Florence"), sl("schools"), sl("TV")
    t_g = po_kw(-0.4)
    n = int(clamp((t - t_f + 0.1) * 12, 0, 8))
    if n:
        st.put(J.kreda("CHE FAI?", n), 120, 490, 0.53, h=90, anchor=(0, 0.5), shadow=None, z=0.1)
    pop(st, J.tag("FLORENCE", 44, (250, 236, 200), (170, 40, 50)), 330, 400, 0.535, t, t_f + 0.5, h=50, anchor=(0.5, 0.5), rot=-8, z=0.2)
    pop(st, J.korona(), 330, 360, 0.536, t, t_f + 0.6, h=40, anchor=(0.5, 1.0), z=0.21)
    facepalm = t > t_g + 0.35
    lalka(st, t, "nauczyciel", 520, 960, h=330, p=0.8, flip=-1, rece=(170 if facepalm else 100, 8),
          trzyma=None if facepalm else (J.rek("wskaznik"), 150, (0.5, 0.96), 0, True), mowi=1.0 if t_f < t < t_f + 1.2 else 0.0, z=0.3)
    for i, (key, x) in enumerate((("dziecko1", 110), ("dziecko2", 250), ("dziecko3", 390))):
        mowi = t_s < t < t_s + 0.8 or (i == 1 and t_g < t < t_g + 0.5)
        lalka(st, t, key, x, 1010, h=210, p=0.83, flip=-1 if i < 2 else -1, rece=(20, 6), mowi=1.0 if mowi else 0.0, z=0.1 + 0.01 * i)
        st.put(J.lawka(), x, 1010, 0.85, h=120, anchor=(0.5, 1.0), shadow=(3, 5, 6, 0.3), z=0.2)
        gx, gy = glowa(key, x, 1010, 210, -1)
        dymek(st, t, "CHE FAI?", gx, gy + 20, t_s + 0.08 * i, dur=0.9, strona=-1 if i else 1, size=24, maks_w=200, pisz=False)
    gx, gy = glowa("dziecko2", 250, 1010, 210, -1)
    dymek(st, t, "UÈ!", gx, gy + 20, t_g, strona=1, size=30, maks_w=200, pisz=False)
    if facepalm:
        tab(st, t, "MAMMA MIA!", 520, 420, t_g + 0.4, size=28)
    # telewizor z lat 50.
    if t > t_tv - 0.6:
        k = ease_out(pr(t, t_tv - 0.6, 0.5))
        poz = lambda tt: (lerp(900, 600, ease_out(pr(tt, t_tv - 0.6, 0.5))), 990)
        smuga(st, J.telewizor(1954), poz, t, p=0.82, h=260, anchor=(0.5, 1.0), z=0.4, shadow=(4, 6, 8, 0.35))
        x, y = poz(t)
        st.put(J.ekran(1954), x - 22, y - 260 + 25 + 90, 0.821, h=130, anchor=(0.5, 0.5), z=0.41, shadow=None)
        dymek(st, t, "BUONASERA!", x - 30, y - 230, t_tv - 0.05, strona=-1, size=28, maks_w=240)
        tab(st, t, "1954", x + 60, y - 330, t_tv, size=26)


# ---------- 12. Dom, 2015 ----------

def _kuchnia(st, t):
    st.put(J.niebo("wnetrze"), J.CX, 560, 0.14, w=1500, anchor=(0.5, 0.5), shadow=None)
    st.put(J.sciana_kuchni(), J.CX, 1010, 0.5, w=1500, anchor=(0.5, 1.0), shadow=None)
    st.put(J.szafka(), 560, 860, 0.55, w=300, anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.3))
    st.put(J.telewizor(2015), 560, 720, 0.56, w=250, anchor=(0.5, 1.0), shadow=(3, 5, 6, 0.3))
    st.put(J.parkiet((120, 90, 66)), J.CX, 1306, 0.62, w=1700, anchor=(0.5, 1.0), shadow=(0, -4, 8, 0.3))


def s_dom(st, t, T):
    """Elementy: kuchnia wieczorem (kafelki, okno z nocą i księżycem, szafka, płaski telewizor) · stół z obrusem w kratę
    i talerzami spaghetti, przy stole babcia (czarna chusta) i wnuk · zawieszka „2015” · „under half” — nad stołem wyskakuje
    wykres-pierścień i wypełnia się do 45,9 % · „at home” — spiker w telewizorze „BUONASERA!”, babcia odpowiada „AÒ, CHE STAI
    A FÀ?” (rzymski dialekt), wnuk łapie się za głowę, tabliczka „NONNA!” · ostatnie 1,4 s: render zmniejsza kuchnię w kropkę nad
    Włochami i odlatuje na mapę świata, kurtyna uchyla się jak w pierwszej klatce (pętla)."""
    kam(st, t, T, 360, 600, 1.02, side=-1, m1=1.06)
    swiatlo(st, t, (1.04, 0.97, 0.88))
    _kuchnia(st, t)
    t_u, t_h = sl("under"), sl("home")
    st.put(J.ekran(2015), 560, 720 - 300 * 250 / 420 + 13 * 250 / 420, 0.561, w=250 * 372 / 420, anchor=(0.5, 0.0), shadow=None, z=0.1)
    zawieszka(st, t, "2015", 150, 200, sl("2015") - 0.3, dur=2.4, size=36, p=0.86, drop=300)
    mowi_b = sl("half") < t < sl("half") + 1.2
    lalka(st, t, "babcia", 200, 1000, h=300, p=0.8, flip=1, rece=(60 if mowi_b else 20, 8), mowi=1.0 if mowi_b else 0.0, siedzi=True, z=0.3)
    lalka(st, t, "wnuk", 430, 1000, h=290, p=0.8, flip=-1, rece=(165 if t > sl("home") - 0.5 else 20, 6), siedzi=True, z=0.3)
    st.put(J.stol_kuchenny(), 320, 1150, 0.84, w=560, anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.35), z=0.4)
    for x in (220, 420):
        st.put(J.rek("talerz"), x, 900, 0.85, h=50, anchor=(0.5, 1.0), shadow=(2, 3, 4, 0.3), z=0.5)
    if t > t_u - 0.2:
        proc = round(45.9 * ease_out(pr(t, t_u, 0.8)), 1)
        pop(st, J.wykres(proc), 210, 390, 0.86, t, t_u - 0.2, h=210, anchor=(0.5, 0.5), z=0.6, shadow=(4, 6, 8, 0.4))
    dymek(st, t, "BUONASERA!", 560, 500, sl("2015") - 0.1, dur=1.3, strona=1, size=26, maks_w=220)
    gx, gy = glowa("babcia", 200, 1000, 300)
    dymek(st, t, "AÒ, CHE STAI A FÀ?", gx, gy + 30, sl("half"), dur=1.8, strona=1, size=26, maks_w=220)
    wx, wy = glowa("wnuk", 430, 1000, 290, -1)
    tab(st, t, "NONNA!", wx, wy - 70, sl("home") - 0.5, size=26)
