"""Dobór nagrań do zdarzeń: plan całego filmu, żeby nic nie brzmiało jak kopia.

Plan powstaje z próby na sucho wszystkich ujęć w kolejności filmu. Dla każdego zdarzenia wybierane jest nagranie tego rodzaju, które grało najdawniej
(albo jeszcze nie grało), o pasującej długości; do tego drobna zmiana wysokości. Owady, dżungle i tła miejsc są przydzielone ręcznie (tabele niżej).
Pliki: efekty_przygotuj.py → $EFEKTY/gotowe. Głośność: tyle, ile miał dawny wzór z syntezy (wzory.py), żeby proporcje zostały.
"""
import functools
import json
import math
import os
import random
import wave
from pathlib import Path

import numpy as np

SR = 48000
GOT = Path(os.environ.get("EFEKTY", "/home/user/efekty_probki")) / "gotowe"


class Z:
    """Zdarzenie: rodzaj, długość (s), wysokość (Hz, tylko tam, gdzie ma znaczenie), wzór głośności, ewentualnie z góry wybrane nagranie."""

    __slots__ = ("rodzaj", "d", "f", "wzor", "nr")

    def __init__(self, rodzaj, d, f, wzor, nr=None):
        self.rodzaj, self.d, self.f, self.wzor, self.nr = rodzaj, d, f, wzor, nr


# ---------- co gdzie gra ----------
PODLOGA = {k: "krok_bruk" for k in "budzisz glupcy schody powoz paryz drozej mieszkac urzednik pogrzeb".split()} | {k: "krok_piasek" for k in "krol dzungla brzeg czekaja swiece prawda ofiary".split()}  # reszta: drewno
# owad przy każdym wystąpieniu inny: (numer nagrania, od której sekundy, opis)
OWADY = dict(zap_idea=(0, 0.3, "komar, cienki"), budzisz=(1, 0.3, "trzmiel, gruby"), pytanie=(2, 0.78, "mucha przy uchu"), krol=(3, 0.15, "zła osa"), dzungla=(4, 3.5, "komar z bliska"),
             przewodnik=(5, 0.90, "pszczoła w pędzie"), globus=(6, 17.4, "mały komar, wysoko"), dziura=(7, 2.0, "pszczoła w kubku, głucho"), klamra=(8, 22.0, "komar w pokoju"))
CISZEJ_U_GORY = {("owad", 8): 2200, ("owad", 4): 4500}  # nagrania z szumem w tle: od tylu Hz w górę ściszone
ROJE = ((0, 10.0), (1, 5.0), (2, 4.0))  # rój w dżungli: pszczoły, muchy, muchy przy pysku konia
DZUNGLE = dict(zap_idea=(0, 5.0, "Borneo za dnia"), pytanie=(1, 3.0, "bagno"), dzungla=(2, 8.0, "Kostaryka: ptaki i owady"), mieszkac=(3, 1.0, "żaby nocą"), brzeg=(4, 2.0, "cykady"), dziura=(5, 20.0, "noc w Ekwadorze"))
MORZE = dict(stawka=3, pytanie=3, krol=2, zamiana=1, zloto=1, macgregor=1, rekawiczka=1, kapelusz=1, brzeg=4, czekaja=4, namiot=4, swiece=4, prawda=0, ofiary=0, flota=3, bronia=3, portret=3)
DESZCZ = dict(budzisz=3, czekaja=0, namiot=1, swiece=0)
# warstwy, których nie ma w ujęciach: (rodzaj, numer albo None, od, ile sekund albo None, głośność, x); chwile w sekundach ujęcia
DODATKI = dict(
    zap_idea=[("tlo_ulica", 0, 0, None, 0.10, 400)],
    budzisz=[("tlo_miasto", 0, 0, 1.0, 0.05, 400), ("tlo_ulica", 1, 1.9, None, 0.05, 400)],
    stawka=[("mewa", None, 6.4, 1.3, 0.10, 900)],
    glupcy=[("tlo_ulica", 1, 0, None, 0.09, 400), ("smiech", 1, 0.2, 2.0, 0.22, 60)],
    krol=[("papuga", None, 1.9, 1.2, 0.10, 1100), ("mewa", None, 6.3, 1.3, 0.07, -200)],
    dzungla=[("papuga", None, 0.35, 1.2, 0.12, 900)],
    prasa=[("tlo_prasa", 0, 0, None, 0.22, 400)],
    schody=[("tlo_ulica", 0, 0, None, 0.08, 400)],
    drozej=[("tlo_ulica", 0, 0, None, 0.09, 400)],
    bank=[("tlo_sala", 0, 0, None, 0.09, 400), ("wiwat", 0, 4.95, 2.4, 0.30, 300)],
    mieszkac=[("tlo_ulica", 1, 0, None, 0.08, 400)],
    zamiana=[("mewa", None, 1.2, 1.4, 0.16, 1000), ("mewa", None, 5.0, 1.4, 0.10, -100)],
    macgregor=[("mewa", None, 0.5, 1.4, 0.12, 200)],
    kapelusz=[("mewa", None, 1.4, 1.4, 0.12, 900), ("tlo_statek", 0, 3.6, None, 0.14, 900), ("wiwat", 3, 3.7, 2.1, 0.16, 700)],
    brzeg=[("mewa", None, 1.1, 1.4, 0.10, 1100)],
    czekaja=[("swierszcz", 0, 2.4, 1.9, 0.05, 900)],
    namiot=[("tlo_noc", 0, 0, None, 0.035, 400)],
    prawda=[("mewa", None, 3.6, 1.4, 0.08, 1000), ("tlo_wiatr", 0, 5.4, None, 0.06, 400)],
    ofiary=[("tlo_wiatr", 1, 0, None, 0.10, 400), ("mewa", None, 2.0, 1.4, 0.06, 1100)],
    flota=[("tlo_wiatr", 1, 0, None, 0.06, 400)],
    podpisy=[("tlo_sala", 1, 0, None, 0.04, 400)],
    powoz=[("tlo_powoz", 1, 0, None, 0.32, 400)],
    paryz=[("tlo_sala", 1, 0, None, 0.10, 700)],
    urzednik=[("tlo_sala", 1, 0, None, 0.05, 200)], pieczatka=[("tlo_sala", 1, 0, None, 0.04, 200)],
    odpowiedz=[("tlo_ulica", 1, 0, None, 0.05, 400)], rzad=[("tlo_sala", 0, 0, None, 0.05, 400)],
    dziura=[("tlo_dzungla", 5, 0.4, None, 0.10, 400)],
    pogrzeb=[("papuga", None, 3.5, 1.2, 0.06, 1000)],
    kanapa=[("tlo_miasto", 0, 0, None, 0.05, 400)], klamra=[("tlo_miasto", 0, 0, None, 0.05, 400)],
)


# komiksowe odgłosy wycięte poza zatwierdzonym środkiem filmu (recenzja 1.01.2027: „zostaw analogowe, wytnij komiksowe”): rodzaj → czym zastąpić, None = cisza
KOMIKS = dict(gwizd=None, dzwonki=None, marimba=None, ksylofon=None, trojkat=None, pop="papier_k", bonk="stuk")
SRODEK = set("mieszkac zamiana stol zloto macgregor rekawiczka kapelusz brzeg czekaja namiot swiece prawda ofiary flota bronia podpisy portret wstyd".split())
ZAMIENNIK = 0.7  # o tyle ciszej od dawnego odgłosu


# ---------- pliki ----------
@functools.cache
def spis():
    return json.loads((GOT / "spis.json").read_text())


@functools.lru_cache(400)
def plik(r, i):
    with wave.open(str(GOT / spis()[r][i]["plik"])) as w:
        return np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(np.float64) / 32768


def _wk(x):
    """Ważenie K (jak w muzyka.py), jednym przebiegiem po widmie."""
    F = np.fft
    n = max(len(x), 4096)
    z = np.exp(-2j * np.pi * F.rfftfreq(n))
    H = (1.53512485958697 - 2.69169618940638 * z + 1.19839281085285 * z**2) / (1 - 1.69065929318241 * z + 0.73248077421585 * z**2) * (1 - 2 * z + z**2) / (1 - 1.99004745483398 * z + 0.99007225036621 * z**2)
    return F.irfft(F.rfft(x, n) * H, n)[:len(x)]


def moc(x, tlo=False):
    """Głośność: dla tła średnia, dla zdarzenia najgłośniejsze 50 ms."""
    y = _wk(x) ** 2
    if tlo:
        return math.sqrt(y.mean() + 1e-16)
    k = min(len(y), int(0.05 * SR))
    c = np.cumsum(np.concatenate([[0], y]))
    return math.sqrt((c[k:] - c[:-k]).max() / k + 1e-16)


@functools.cache
def ton_pliku(r, i):
    x = plik(r, i)[:SR]
    f = np.abs(np.fft.rfft(x * np.hanning(len(x)), 4 * SR))
    return max(60, np.argmax(f) / 4)


UDERZENIA = set("ciezkie stuk stuk_jasny tyk krok_drewno krok_bruk krok_piasek stempel pac moneta monety papier_k plusk koscielny rozdarcie lancuch telefon".split())


@functools.cache
def trafia(r, i):
    """Uderzenie ma być słychać w chwili, na którą jest wpisane: gdy nagranie narasta wolno, zaczyna się 12 ms przed połową mocy."""
    x = plik(r, i)
    e = np.convolve(np.abs(x), np.ones(96) / 96, "same")
    p = int(np.argmax(e > 0.5 * e.max()))
    if r not in UDERZENIA or p < 0.012 * SR or p > 0.3 * SR:
        return x
    y = x[p - int(0.012 * SR):].copy()
    y[:240] *= np.linspace(0, 1, 240)
    return y


def wysokosc(x, k):
    """Odtwarza k razy szybciej (wyżej i krócej)."""
    return x if abs(k - 1) < 1e-3 else np.interp(np.arange(0, len(x) - 1, k), np.arange(len(x)), x)


# ---------- plan ----------
class Suchy:
    """Ścieżka bez dźwięku: zbiera zdarzenia ujęcia."""

    def __init__(self, T, tempo, ujecie):
        self.T, self.tempo, self.ujecie, self.n, self.L = T * tempo, tempo, ujecie, int(round(T * SR)), []

    def dodaj(self, s, t, g=1.0, x=400):
        self.L.append((s, max(0, t) / self.tempo, max(0, t) < self.T - 0.02))

    def uciete(self, s, u, g=1.0, x=400):
        self.L.append((s, 0.0, -u < s.d))


PLAN, KIEDY, CHWILA, GRUPY = {}, {}, {}, ("dzwonki", "marimba", "ksylofon", "dzwonki", "marimba", "trojkat")


def zaplanuj(UJ, dlugosci, tempo):
    """dlugosci: {ujęcie: sekundy} w kolejności filmu. Wypełnia PLAN[(ujęcie, numer zdarzenia)] = (rodzaj, numer nagrania, zmiana wysokości)."""
    if PLAN:
        return
    ost, kol, t0, gr = {}, {}, 0.0, 0
    for u, T in dlugosci.items():
        S = Suchy(T, tempo(u), u)
        UJ[u][1](S)
        L = [(z, t, gra, i) for i, (z, t, gra) in enumerate(S.L)]
        L += [(Z(r, d or 1.0, 0, None), t, True, ("d", j)) for j, (r, nr, t, d, _, _) in enumerate(DODATKI.get(u, ())) if nr is None]
        t_nuty, ins, rn = -9.0, None, 0
        for z, t, gra, i in sorted(L, key=lambda a: (a[1], str(a[3]))):
            r, CHWILA[u, i] = z.rodzaj, (t0 + t, gra)
            if r.startswith("tlo") or r in ("owad", "roj"):
                PLAN[u, i] = (r, rn if r == "roj" else None, 1.0)
                rn += r == "roj"
                continue
            r = PODLOGA.get(u, "krok_drewno") if r == "krok" else r
            if r == "nuta":  # cały akord na jednym instrumencie, następny akord na innym
                if t - t_nuty > 0.35:
                    gr += gra
                    ins = GRUPY[gr % len(GRUPY)]
                t_nuty, r = t, ins
                if r != "trojkat":
                    j = min(range(len(spis()[r])), key=lambda j: abs(math.log(ton_pliku(r, j) / z.f)))
                    PLAN[u, i] = (r, j, z.f / ton_pliku(r, j))
                    continue
            V = list(range(len(spis()[r]))) if z.nr is None else [z.nr]
            if r not in kol:
                kol[r] = list(range(len(spis()[r])))
                random.Random(r).shuffle(kol[r])
            if r in ("swist", "papier_s", "papier_d", "skrzyp", "tkanina"):  # długość ma pasować do ruchu na obrazie
                d = z.d / S.tempo
                V = sorted(V, key=lambda j: abs(math.log(spis()[r][j]["dl"] / d)))[:max(8, len(V) // 2)]
            j = min(V, key=lambda j: (ost.get((r, j), -1e3 + kol[r].index(j)), j))
            if gra:
                ost[r, j] = t0 + t
                KIEDY.setdefault((r, j), []).append((round(t0 + t, 2), u))
            k = 1 + random.Random(f"{u}{i}").uniform(-0.05, 0.05)
            if r == "pop":
                k *= min(1.35, max(0.75, (z.f / 450) ** 0.5))
            elif r == "skrzyp":
                k *= min(1.25, max(0.8, (z.f / 260) ** 0.4))
            elif r in ("stuk", "ciezkie", "stuk_jasny") and z.f:
                k *= min(1.2, max(0.85, (z.f / dict(stuk=150, ciezkie=90, stuk_jasny=260)[r]) ** 0.3))
            PLAN[u, i] = (r, j, k)
        POCZ[u], DLUG[u] = t0, T
        t0 += T
    _bez_komiksu()


def _bez_komiksu():
    """Podmienia albo ucisza komiksowe odgłosy; reszta planu (i cały środek filmu) zostaje, jak była."""
    for (u, i), (r, j, _) in list(PLAN.items()):
        if r not in KOMIKS or u in SRODEK:
            continue
        t, gra = CHWILA[u, i]
        if gra and r in ("gwizd", "pop", "bonk"):
            KIEDY[r, j] = [a for a in KIEDY[r, j] if a != (round(t, 2), u)]
            if not KIEDY[r, j]:
                del KIEDY[r, j]
        na = KOMIKS[r]
        if na is None:
            PLAN[u, i] = (None, 0, 1.0)
            continue
        V = range(len(spis()[na]))
        j = max(V, key=lambda j: (min((abs(a - t) for a, _ in KIEDY.get((na, j), ())), default=1e3), -j))  # nagranie, które najdłużej nie grało ani przed, ani po
        if gra:
            KIEDY[na, j] = sorted(KIEDY.get((na, j), []) + [(round(t, 2), u)])
        PLAN[u, i] = (na, j, 1 + random.Random(f"{u}{i}k").uniform(-0.06, 0.06))


POCZ, DLUG = {}, {}


def _dopasuj(x, z, tlo=False):
    return x * (moc(z.wzor(), tlo) / moc(x, tlo))


def _brzegi(x, a=0.03, b=0.05):
    a, b = min(int(a * SR), len(x) // 3), min(int(b * SR), len(x) // 3)
    x = x.copy()
    x[:a] *= np.linspace(0, 1, a)
    x[-b:] *= np.linspace(1, 0, b)
    return x


def kawalek_tla(r, i, od, d):
    """Kawałek długiego nagrania; gdy za krótkie, zawija się z przejściem."""
    x, n = plik(r, i), int(d * SR)
    if len(x) < n + SR:
        k = min(SR // 2, len(x) // 4)
        y = x[k:].copy()
        y[-k:] = y[-k:] * np.linspace(1, 0, k) + x[:k] * np.linspace(0, 1, k)
        x = np.tile(y, n // len(y) + 3)
    a, calosc = int(od * SR) % (len(x) - n), np.sqrt((x**2).mean())
    for _ in range(12):  # cichy fragment nagrania pomija, żeby nie podbijać samego szumu
        if np.sqrt((x[a:a + n] ** 2).mean()) > 0.5 * calosc:
            break
        a = (a + 2 * SR) % (len(x) - n)
    return x[a:a + n]


@functools.cache
def moc_pliku(r, i):
    return moc(plik(r, i), True)


def miejsce(r, i, u, t, d):
    """Tło miejsca liczone od chwili filmu: przez cięcie w tym samym miejscu gra dalej, bez przerwy i bez skoku głośności."""
    a, b = 0.008 if t < 0.05 else 0.2, 0.008 if t + d > DLUG[u] - 0.05 else 0.2
    return _brzegi(kawalek_tla(r, i, POCZ[u] + t, d), a, b) / moc_pliku(r, i)


def brzmi(u, nr, z, t, tempo, x0):
    """Dźwięk zdarzenia: tablica mono albo stereo (owad lata po panoramie)."""
    r, j, k = PLAN[u, nr]
    d = z.d / tempo
    if r is None:
        return np.zeros(1)
    if r != z.rodzaj and z.rodzaj in KOMIKS:
        return _dopasuj(wysokosc(trafia(r, j), k), z) * ZAMIENNIK
    if r in ("tlo_morze", "tlo_deszcz"):
        return miejsce(r, (MORZE if r == "tlo_morze" else DESZCZ)[u], u, t, d) * moc(z.wzor(), True)
    if r == "tlo_zalew":
        y = plik("fala", 1)[:int(d * SR)]
        return _dopasuj(y * np.sin(np.linspace(0, np.pi, len(y))) ** 2, z)
    if r == "tlo_dzungla":
        i, od, _ = DZUNGLE[u]
        return _dopasuj(_brzegi(kawalek_tla(r, i, od, d), 0.10), z, True)
    if r in ("owad", "roj"):
        i, od = ROJE[j % 3] if r == "roj" else OWADY[u][:2]
        y = kawalek_tla(r, i, od, d)
        if (r, i) in CISZEJ_U_GORY:
            y = np.fft.irfft(np.fft.rfft(y) / (1 + (np.fft.rfftfreq(len(y), 1 / SR) / CISZEJ_U_GORY[r, i]) ** 4), len(y))
        y = _dopasuj(_brzegi(y, 0.06, 0.06), z, True)
        q = np.arange(len(y)) / SR
        p = np.clip((x0 + 260 * np.sin(2 * np.pi * (0.55 + 0.13 * (j or 0)) * q + len(u) + (j or 0)) + 420) / 1640, 0, 1) * 0.7 + 0.15
        return np.stack([y * np.cos(p * np.pi / 2), y * np.sin(p * np.pi / 2)], 1)
    y = trafia(r, j)
    if r == "swist":  # najgłośniej w środku ruchu, jak na obrazie
        k *= min(1.45, max(0.7, len(y) / SR / d))
        y = wysokosc(y, k)
        sr_ = int(np.argmax(np.convolve(y**2, np.ones(960) / 960, "same")))
        b = int(d / 2 * SR) - sr_
        y = np.pad(y, (b, 0)) if b > 0 else y[-b:]
        return _dopasuj(_brzegi(y, 0.01, 0.03), z)
    y = wysokosc(y, k)
    gran = {"papier_k": 2.2, "papier_s": 1.7, "papier_d": 1.5, "skrzyp": 1.8, "pioro": 1.3, "tkanina": 1.5, "swierszcz": 1, "westchnienie": 1, "toczy": 1, "chrap": 1, "fala": 1, "okret": 1, "boja": 1}.get(r)
    if gran and len(y) > gran * d * SR:
        y = _brzegi(y[:int(gran * d * SR)], 0.0005, 0.06)
    return _dopasuj(y, z)


def dodatki(S, wzor_tla, wzor_zd):
    """Warstwy miejsca (mewy, gwar, wiatr …) na ścieżkę gotowego ujęcia."""
    for n, (r, i, t, d, g, x) in enumerate(DODATKI.get(S.ujecie, ())):
        if r.startswith("tlo"):
            d = d or S.n / SR - t
            y = miejsce(r, i, S.ujecie, t, d) * moc(wzor_tla, True)
        else:
            k = 1.0
            if i is None:
                _, i, k = PLAN[S.ujecie, ("d", n)]
            y = _brzegi(wysokosc(plik(r, i), k)[:int(d * SR)], 0.01, 0.25)
            y = y * (moc(wzor_zd) / moc(y))
        S.wloz(y, t, g, x)
