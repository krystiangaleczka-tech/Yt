"""Układ sceny teatru papierowego: głębia, przyczepianie, ręka z łokciem i kontrola — bez Blendera.

Silnik wspólny dla filmów od „Nintendo” (21.12.2026): dotąd każdy film miał własną kopię uklad.py („Bonnie and Clyde” →
Szamil → Buffett → NVIDIA). Ta wersja nie zna żadnego filmu: `ustaw(zestaw)` podaje moduł z lalkami, meblami
i rekwizytami filmu (np. output/nintendo/zestaw_nt.py), a meble z klocków rejestruje `rejestruj_mebel`.

Dotąd wykonawca (człowiek albo AI) wpisywał przy każdym wycinku x, y, plan p i z i sam „wyobrażał sobie”, co stoi przed
czym, co kto trzyma i czy dłoń sięga rzeczy. Ten moduł przenosi te decyzje do silnika (nakładka na papier.Stage
i scena.lalka; niczego w nich nie zmienia):

1. **Rzędy sceny** — lalka, mebel i rzecz stoją w nazwanym rzędzie (`korytarz` za ścianą, `lalki`, `przod` — bliżej widza
   niż aktorzy). Plan głębi i kolejność rysowania wynikają z rzędu. Przejście z rzędu do rzędu (wejście przez drzwi) to
   krotka (rząd_a, rząd_b, postęp 0..1).
2. **Przyczepianie** — rzecz jest *na* blacie mebla, *w* naczyniu, *w dłoni* (za punkt chwytu) albo *na głowie*. Położenie
   liczy się w każdej klatce z tego, do czego rzecz jest przyczepiona (garnek jedzie razem z wyrastającą kuchenką).
   Przepięcie (z głowy do dłoni) dzieje się w jednej klatce, w chwili, gdy dłoń dotyka punktu chwytu (wytyczne 1.28).
3. **Ręka z łokciem** — ramię i przedramię na spince, jak w prawdziwej lalce papierowej; dłoń idzie do punktu, a kąty barku
   i łokcia liczy odwrotna kinematyka dwóch odcinków. Sztywna ręka z jednym zawiasem nie dosięga własnej głowy
   (bark–kapelusz ≈ 0,75 długości ręki), dlatego „uchylanie kapelusza” było machaniem pustą dłonią nad głową.
4. **Kontrola** — każdy wycinek ma właściciela. Po ułożeniu klatki bufor identyfikatorów mówi, ile każdego obiektu widać,
   czy dłoń dotyka chwytu, czy rzecz stoi na blacie, czy nic nie wychodzi poza otwór drzwi ani spod brzegu naczynia,
   czy dłoń sięga celu. Do tego **rzut sceny z góry**: rzędy, obiekty, przyczepienia i kamera — do obejrzenia obok klatki.

Użycie w ujęciu: `u = Uklad(st, t)`, potem `u.mebel(...)`, `u.na(...)`, `u.lalka(...)`, `u.rzecz(...)` zamiast st.put;
kontrole dopisuje ujęcie (`u.widac`, `u.punkt`, `u.kontakt`, `u.na_powierzchni`, `u.w_otworze`, `u.w_naczyniu`).
Sprawdza je `kontrola(st)` po ułożeniu klatki; `rzut(st, ...)` rysuje plan z góry. Kontrola, której nie da się w tej
klatce sprawdzić (rzeczy jeszcze nie ma, punkt jest poza kadrem), nie przechodzi „na pusto”: trafia do
`st.uklad.pominiete`, a `zlicz` + `raport_md` zbierają wszystkie klatki i za błąd uznają kontrolę, która nie została
sprawdzona w żadnej klatce (wytyczne 1.32 i 3.3).
"""
import math
from contextlib import contextmanager
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

import papier
import zestaw as Z0
from papier import Sprite, back, clamp, ease, noise, settle

P = Z0.P
STOPY = 708  # linia stóp lalek i spodów mebli w kadrze wzorcowym (schowana za rampą)
FONT = str(Path(__file__).resolve().parents[2] / "pilot/fonts/Montserrat.ttf")
J = None  # moduł zestawu filmu (lalki, meble, rekwizyty) — ustaw()


def ustaw(zestaw):
    """Podaje silnikowi zestaw lalek filmu: moduł z LALKI, figura(), spec(), _korpus_img(), _ramie_img(), stack()
    i stałymi arkusza lalki (BIODRO, SZYJA_V, DLON, RAMIE_ZAWIAS)."""
    global J
    J = zestaw


def _off(du, dv, rot):
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return c * du - s * dv, s * du + c * dv


# ---------- rzędy sceny ----------

RZEDY_WNETRZA = {
    "korytarz": P.miasto - 0.012,  # za ścianą: widać tylko przez otwór drzwi (ściana ma wycięty otwór)
    "sciana": P.miasto,
    "drzwi": P.miasto + 0.015,
    "podloga": P.droga,
    "przy_scianie": P.wzgorza,
    "lalki": P.lalki + 0.01,  # aktorzy (jak domyślny plan scena.lalka)
    "przod": P.lalki + 0.03,  # meble i sprzęty bliżej widza niż aktorzy: kto stoi w rzędzie „lalki”, stoi ZA nimi
    "rekwizyty": P.rekwizyty,
    "rampa": P.rampa,
}
NAZWY_RZEDOW = {"korytarz": "korytarz (za ścianą)", "sciana": "ściana", "drzwi": "drzwi", "podloga": "podłoga",
                "przy_scianie": "przy ścianie", "lalki": "aktorzy", "przod": "przód (przed aktorami)",
                "rekwizyty": "nitki i znaki", "rampa": "rampa", "klienci": "przed ladą (klienci)",
                "posadzka": "posadzka przed wszystkimi"}

# powierzchnie mebli w układzie arkusza: klucz → {nazwa: (u od, u do, v)}; wypełnia rejestruj_mebel
POWIERZCHNIE = {}


def wejscie_lalki(k):
    """Wejście lalki przy budowie dekoracji od pustego płótna; filmy bez budowy (cięcie na gotową scenę) — bez zmian."""
    return k


# strefy bezpieczne kadru 1280 × 720 (Wytyczne 1.36): tekst 64 px od boków, 48 px od góry, dół najwyżej y = 576;
# rekwizyt z kwestii cały w kadrze z marginesem 32 px; twarz = prostokąt głowy + 12 px bez napisów i rzeczy z bliższego planu
STREFA_TEKSTU = (64, 48, 1280 - 64, 576)
MARGINES_REKWIZYTU = 32
# napis na dekoracji (szyld, tablica, plakat): ucięty krawędzią kadru, kiedy stoi; zasłonięty dłużej niż chwilę
NAPIS_MIN_WYS = 12  # px kadru 1280 × 720 — niższego napisu widz i tak nie przeczyta (etykiety kart na regale)
NAPIS_UCIETY = 0.05  # ułamek prostokąta napisu poza kadrem (brzeg litery to jeszcze nie ucięty napis)
NAPIS_ZASLONA = 0.03  # ułamek prostokąta napisu pod bliższym planem
NAPIS_RUCH = 0.6  # px kadru na klatkę: szybciej — napis wjeżdża z kamerą (rzecz w ruchu może wejść i wyjść)
NAPIS_CHWILA = 1.0  # s: tyle wolno zasłaniać napis (postać przechodzi przed szyldem)
NAPIS_ROZMYCIE = 2.5  # px kadru: napis bardziej rozmyty (poza ostrością planu) i mocniej niż 1/10 swojej wysokości
#                       nie jest do czytania — tło zbliżenia; tego nie sprawdza się jak szyldu
_NAPIS_STAN = {}  # opis → (t, środek prostokąta, początek zasłony) z poprzedniej sprawdzonej klatki
MARGINES_TWARZY = 12
GLOWA_UV = (104, 200, 52, 196)  # prostokąt twarzy i włosów na arkuszu korpusu (u od, u do, v od, v do)

LOKIEC_V = 120  # staw łokciowy na arkuszu ramienia (bark v = 26, dłoń v = 232): ramię 94, przedramię 112
R_DLONI = 19  # promień dłoni na arkuszu ramienia (elipsa 15 × 19 wokół (56, 230))


# ---------- arkusze: punkt arkusza → punkt w kadrze ----------

class Geo:
    """Położenie wycinka: punkt (u, v) jego arkusza → punkt w kadrze wzorcowym. k — piksele kadru na piksel arkusza,
    kotw — punkt arkusza, który leży w (x, y); obrót i odbicie jak w Stage.put."""

    def __init__(self, x, y, k, kotw, rot=0.0, sx=1.0, p=0.8, sy=1.0):
        self.x, self.y, self.k, self.kotw, self.rot, self.sx, self.p, self.sy = x, y, k, kotw, rot, sx, p, sy

    def __call__(self, u, v):
        dx, dy = _off((u - self.kotw[0]) * self.k * self.sx, (v - self.kotw[1]) * self.k * self.sy, self.rot)
        return self.x + dx, self.y + dy


class Ark:
    """Wycinek razem z położeniem przycięcia (Sprite obcina przezroczyste marginesy), żeby punkty chwytu, dna i brzegu
    liczyć w układzie arkusza, na którym rzecz narysowano. Wszystko w pikselach arkusza."""

    def __init__(self, spr, img, pad=2, crop=True):
        f = 1
        im = img.convert("RGBA")
        if papier.Q <= 0.5 and min(img.size) > 96:  # szkic: Sprite zmniejsza arkusz o połowę
            im, f = im.reduce(2), 2
        al = np.asarray(im)[..., 3] / 255.0
        ys, xs = np.where(al > 0.03)
        self.spr = spr
        self.x0 = max(0, xs.min() - pad) * f if crop else 0
        self.y0 = max(0, ys.min() - pad) * f if crop else 0
        self.ws, self.hs = spr.w * f, spr.h * f
        self.dol = (ys.max() + 1) * f  # dolna krawędź papieru (na tym rzecz stoi)
        self.srodek = (xs.min() + xs.max() + 1) / 2 * f

    def ulamek(self, u, v):
        return (u - self.x0) / self.ws, (v - self.y0) / self.hs


@lru_cache(None)
def ark_rek(key):
    return Ark(J.rek(key), J.rek_img(key))


# meble z klocków szybkiej pracowni (output/pracownia/klocki.py): klucz → arkusz; powierzchnie trafiają do POWIERZCHNIE
MEBLE_IMG = {}


def rejestruj_mebel(key, img, powierzchnie):
    """Mebel z klocka: arkusz i jego powierzchnie (blat, półki, siedzisko) pod kluczem `key` (raz na proces)."""
    if key not in MEBLE_IMG:
        MEBLE_IMG[key] = img
        POWIERZCHNIE[key] = dict(powierzchnie)
    return key


def _mebel_img(key):
    if key in MEBLE_IMG:
        return MEBLE_IMG[key]
    w, h, parts = J.MEBLE[key]
    return Z0.stack(w, h, parts, seed=211 + len(key) * 13)


@lru_cache(None)
def ark_mebel(key):
    if key in MEBLE_IMG:
        return Ark(Sprite(MEBLE_IMG[key], f"mebel-{key}", rim=2, clean=False), MEBLE_IMG[key])
    return Ark(J.mebel(key), _mebel_img(key))


@lru_cache(None)
def plecy_mebla(key, r=3):
    """Plecy mebla: jego obrys z zalepionymi szparkami (domknięcie maski o promieniu r px arkusza), w ciemniejszej barwie
    mebla, bez przycinania (arkusz jak zestaw_bc.MEBLE). Mebel jest sklejony z kawałków o poszarpanych brzegach i między
    nimi zostają szparki, przez które prześwitywało to, co za meblem (Bonnie za ladą, „kawiarnia” 27.11). Szerokich
    przerw (między nogami stołu) domknięcie nie zalepia."""
    from PIL import ImageFilter
    img = _mebel_img(key)
    a = img.getchannel("A").point(lambda v: 255 if v > 127 else 0)
    zam = a.filter(ImageFilter.MaxFilter(2 * r + 1)).filter(ImageFilter.MinFilter(2 * r + 1))
    rgb = np.asarray(img.convert("RGB"), np.float32)
    al = np.asarray(a, np.float32) / 255.0
    kol = (rgb * al[..., None]).sum((0, 1)) / max(1.0, al.sum()) * 0.7
    out = Image.new("RGBA", img.size, tuple(int(c) for c in kol) + (0,))
    out.putalpha(zam)
    return Sprite(out, f"plecy-{key}", rim=0, clean=False, pad=0, crop=False)


def wchodzi_z_lalka(rysuj):
    """Rysuje rzecz, która wchodzi razem z lalką (w dłoni, na głowie). render.po_budowie przyciemnia rekwizyty stawiane
    wprost w ujęciu, póki dekoracja się buduje — ale nie to, co rysuje funkcja o nazwie `lalka` (render.SAME_WCHODZA),
    stąd nazwa kodu poniżej. Bez tego dzbanek i gazeta prześwitywały w dłoniach wysuwających się lalek („kawiarnia” 27.11)."""
    def lalka():
        return rysuj()
    return lalka()


# ---------- lalka: korpus bez kapelusza, kapelusz osobno, ramię w dwóch kawałkach ----------

def _rig():
    """Moduł, którego stack() skleja korpus (rig wspólny lalka.py albo sam zestaw filmu), i rysowanie korpusu z pominięciem
    pamięci arkuszy na dysku."""
    return getattr(J, "_rig", J), getattr(J._korpus_img, "__wrapped__", J._korpus_img)


def _korpus_z_ziarnem(spec, seed):
    """_korpus_img z narzuconym ziarnem papieru: korpus bez kapelusza ma te same piksele co lalka z kapeluszem
    (kawałki kapelusza są na końcu listy, więc ziarna wcześniejszych kawałków się nie zmieniają)."""
    M, korpus = _rig()
    orig = M.stack
    n = [0]

    def wymuszone(w, h, parts, seed=0, _s=seed):  # tylko arkusz korpusu (pierwszy); nakładki (kożuch, maska) mają swoje ziarna
        n[0] += 1
        return orig(w, h, parts, seed=_s if n[0] == 1 else seed)
    M.stack = wymuszone
    try:
        return korpus(spec)
    finally:
        M.stack = orig


def _kawalki(spec):
    """Lista kawałków, z których _korpus_img skleja korpus (i ziarno), bez rysowania."""
    zap = {}
    M, korpus = _rig()
    orig = M.stack

    def lapka(w, h, parts, seed=0):
        if "parts" not in zap:  # arkusz korpusu z kapeluszem — pierwszy; nakładki (kożuch, maska kozła) przychodzą później
            zap.update(parts=list(parts), seed=seed, wh=(w, h))
        return orig(w, h, parts, seed=seed)
    M.stack = lapka
    try:
        korpus(spec)
    finally:
        M.stack = orig
    return zap


@lru_cache(None)
def bez_kapelusza(key):
    """Klucz lalki bez kapelusza na głowie (te same piksele korpusu) i wycinek samego kapelusza na arkuszu korpusu
    (crop=False: kapelusz na głowie leży dokładnie tam, gdzie był)."""
    spec = J.spec(key)
    pelny = _kawalki(spec)
    nowy = f"{key}__bez_kapelusza"
    J.LALKI[nowy] = dict(J.LALKI[key], kapelusz=None)
    goly = _kawalki(J.spec(nowy))
    n0 = len(goly["parts"])
    f = J.figura(nowy)
    f.body = Sprite(_korpus_z_ziarnem(J.spec(nowy), pelny["seed"]), f"lalka-{nowy}", rim=2, clean=False, crop=False)
    w, h = pelny["wh"]
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    for i in range(n0, len(pelny["parts"])):  # te same kawałki i ziarna co w pełnej lalce
        part = pelny["parts"][i]
        im = Z0.glue(im, Z0.piece(w, h, part[0], part[1], seed=pelny["seed"] + i * 7, **(part[2] if len(part) > 2 else {})))
    if spec["szer"] != 1.0:
        im = im.resize((round(w * spec["szer"]), h), Image.LANCZOS)
    return nowy, Sprite(im, f"kapelusz-{key}", rim=2, clean=False, crop=False)


@lru_cache(None)
def ramie(key):
    """Ramię i przedramię lalki z arkusza całej ręki (ten sam arkusz, crop=False); oba kończą się w łokciu półkolem —
    staw na spince."""
    f = J.figura(key)
    img = J._ramie_img(f.s)
    al = np.asarray(img.getchannel("A")).astype(np.float32)
    hh, ww = al.shape
    yy, xx = np.mgrid[0:hh, 0:ww]
    ex, ey = f.zawias[0], LOKIEC_V
    kolo = ((xx - ex) / (23 * f.s["szer"])) ** 2 + ((yy - ey) / 23.0) ** 2 <= 1
    out = []
    for nazwa, keep in (("ramie", (yy <= ey) | kolo), ("przedramie", (yy >= ey) | kolo)):
        im = img.copy()
        im.putalpha(Image.fromarray(np.where(keep, al, 0).astype(np.uint8)))
        out.append(Sprite(im, f"{nazwa}-{key}", rim=2, clean=False, crop=False))
    return tuple(out)


def _ik(S, T, L1, L2, strona, flip):
    """Odwrotna kinematyka ręki z łokciem: bark S, cel dłoni T. Zwraca łokieć, dłoń, kąty obu kawałków (jak rot w
    Stage.put: 0 — kawałek zwisa w dół), czy cel jest w zasięgu i o ile dłoń mija cel (px)."""
    dx, dy = T[0] - S[0], T[1] - S[1]
    d = math.hypot(dx, dy)
    lo, hi = abs(L1 - L2) + 1e-3, L1 + L2 - 1e-3
    ok = lo - 0.5 <= d <= hi + 0.5
    dc = clamp(d, lo, hi)
    base = math.atan2(dy, dx)
    a = math.acos(clamp((L1 * L1 + dc * dc - L2 * L2) / (2 * L1 * dc), -1.0, 1.0))
    kand = [(S[0] + L1 * math.cos(base + s * a), S[1] + L1 * math.sin(base + s * a)) for s in (1, -1)]
    ocena = {"dol": lambda e: e[1], "gora": lambda e: -e[1], "przod": lambda e: flip * e[0], "tyl": lambda e: -flip * e[0]}
    E = max(kand, key=ocena[strona])
    ux, uy = (dx / d, dy / d) if d > 1e-6 else (0.0, 1.0)
    Tc = (S[0] + ux * dc, S[1] + uy * dc)
    ex, ey = Tc[0] - E[0], Tc[1] - E[1]
    n = math.hypot(ex, ey) or 1.0
    Hd = (E[0] + ex / n * L2, E[1] + ey / n * L2)
    r1 = math.degrees(math.atan2(-(E[0] - S[0]), E[1] - S[1]))
    r2 = math.degrees(math.atan2(-(Hd[0] - E[0]), Hd[1] - E[1]))
    return E, Hd, r1, r2, ok, math.hypot(Hd[0] - T[0], Hd[1] - T[1])


# ---------- układ ----------

# ---------- rig 1.37: lalka żyje w bezruchu, ma cztery miny, mówi tylko w kadrze ----------

def _faza(seed, n):
    """Ziarno → faza 0..2π i ułamek 0..1 (każda lalka oddycha i przestępuje w swoim rytmie)."""
    r = ((seed * 2654435761 + n * 40503) % 100003) / 100003.0
    return r * 2 * math.pi, r


def bezruch(t, seed):
    """Ruch żywej lalki, która stoi: (oddech — skala korpusu w pionie, ciężar — stopnie, skinienie — stopnie głowy,
    kołysanie rąk — stopnie). Wytyczne 1.37: oddech ±0,8 % co 3–4 s, ciężar ±1° co 4–7 s, skinienia ±1,5°, ręce 1–2 px."""
    f_o, u_o = _faza(seed, 1)
    f_c, u_c = _faza(seed, 2)
    f_g, u_g = _faza(seed, 3)
    t_o = 3.0 + u_o  # okres oddechu 3–4 s
    t_c = 2 * (4.0 + 3.0 * u_c)  # przeniesienie ciężaru co 4–7 s (pół okresu)
    t_g = 2.6 + 1.4 * u_g
    o = math.sin(2 * math.pi * t / t_o + f_o)
    c = math.sin(2 * math.pi * t / t_c + f_c)
    c = math.copysign(abs(c) ** 0.6, c)  # dłużej stoi na jednej nodze, szybciej przenosi ciężar
    g = math.sin(2 * math.pi * t / t_g + f_g) * (0.55 + 0.45 * math.sin(2 * math.pi * t / (3.1 * t_g) + f_c))
    return 0.008 * o, 1.0 * c, 1.5 * g, 0.8 * o


def mrugniecia(seed, t, dl=0.12):
    """Czy lalka ma teraz zamknięte oczy: mrugnięcie samo co 2–5 s (kolejne odstępy z ziarna)."""
    tt, n = 0.4 + 1.8 * _faza(seed, 7)[1], 0
    while tt <= t:
        if t < tt + dl:
            return True
        n += 1
        tt += 2.0 + 3.0 * _faza(seed, 10 + n)[1]
    return False


def mina_w(mina, t):
    """Mina w chwili t: str albo [(od, mina), ...]. Zwraca (mina, poprzednia, postęp przejścia 0..1; 0,15 s)."""
    if isinstance(mina, str) or mina is None:
        return mina or "neutral", None, 1.0
    akt, pop, t0 = "neutral", None, -9.0
    for od, m in sorted(mina, key=lambda x: x[0]):
        if t >= od:
            pop, akt, t0 = akt, m, od
    k = clamp((t - t0) / 0.15)
    return akt, (pop if k < 1 else None), k


def mowi_w(mowi, t):
    """Usta otwarte w mowie: mowi — [(od, do), ...] albo (od, do); ~6 sylab na sekundę, nie w równym takcie."""
    if not mowi:
        return False
    przedzialy = [mowi] if isinstance(mowi[0], (int, float)) else mowi
    for a, b in przedzialy:
        if a <= t < b:
            f = (t - a) * 6.2
            return (math.sin(f * 2 * math.pi) + 0.6 * math.sin(f * 2.7 * math.pi + 1.3)) > 0.15
    return False


def mowi_kiwa(mowi, t):
    """Kiwanie głową w rytm mówienia (stopnie)."""
    if not mowi:
        return 0.0
    przedzialy = [mowi] if isinstance(mowi[0], (int, float)) else mowi
    for a, b in przedzialy:
        if a <= t < b:
            return 2.2 * math.sin((t - a) * 2 * math.pi * 1.7) * clamp((t - a) / 0.2) * clamp((b - t) / 0.2)
    return 0.0


def ruch(k, antyc=0.08, przestrzal=0.06):
    """Ruch z przyspieszeniem (Wytyczne 1.37): k 0..1 → droga 0..1 z przygotowaniem (cofnięcie o `antyc` drogi),
    rozbiegiem, hamowaniem, przestrzałem o `przestrzal` i osiadaniem. Stała prędkość tylko maszyny i pojazdy."""
    k = clamp(k)
    if k < 0.18:
        return -antyc * math.sin(math.pi * k / 0.18 / 2) ** 2 if antyc else ease(k / 0.18) * 0.0
    if k < 0.8:
        q = (k - 0.18) / 0.62
        return -antyc + (1 + przestrzal + antyc) * ease(q)
    q = (k - 0.8) / 0.2
    return 1 + przestrzal * (1 - ease(q))


class Uklad:
    """Rejestr obiektów jednej klatki: kto jest w jakim rzędzie, z czego się składa (wycinki Stage), do czego jest
    przyczepiony i co trzeba sprawdzić."""

    def __init__(self, st, t, rzedy=None):
        self.st, self.t = st, t
        self.rzedy = dict(rzedy or RZEDY_WNETRZA)
        self.obiekty = {}  # nazwa → dane (rodzaj, rzad, p, ...)
        self.wl = {}  # indeks wycinka w st.items → nazwa obiektu
        self.kontrole = []  # (rodzaj, opis, dane) — sprawdza kontrola() po ułożeniu klatki
        self.wiezy = []  # (opis, ok, wartość) — sprawdzone od razu (zasięg ręki)
        self.relacje = []  # (a, b, opis) — do rzutu z góry
        self.dlonie = {}  # nazwa lalki → (x, y, p) dłoni przedniej ręki (zbliżenia dłoni w kontroli)
        self.pominiete = []  # (opis, powód) — kontrole, których w tej klatce nie dało się sprawdzić (wypełnia kontrola())
        st.uklad = self

    # ---- rzędy ----
    def p(self, rzad, glebia=0.0):
        """Plan głębi rzędu; (rząd_a, rząd_b, k) — przejście; glebia — kolejność w obrębie rzędu (0..1)."""
        if isinstance(rzad, tuple):
            a, b, k = rzad
            return self.p(a) + (self.p(b) - self.p(a)) * clamp(k) + 0.003 * glebia
        return self.rzedy[rzad] + 0.003 * glebia

    @contextmanager
    def obiekt(self, nazwa, rodzaj="rzecz", **meta):
        """Wszystko, co położy się na scenie w tym bloku, należy do obiektu `nazwa` (bufor identyfikatorów, rzut)."""
        n0 = len(self.st.items)
        try:
            yield
        finally:
            for i in range(n0, len(self.st.items)):
                self.wl.setdefault(i, nazwa)
            o = self.obiekty.setdefault(nazwa, dict(rodzaj=rodzaj))
            o.update(meta)

    def put(self, nazwa, spr, x, y, p, rodzaj="dekoracja", **kw):
        with self.obiekt(nazwa, rodzaj, p=p):
            self.st.put(spr, x, y, p, **kw)

    def tekst(self, nazwa, p, gotowy=True):
        """Napis na tabliczce, zawieszce albo kartce przed sceną (nie napis na dekoracji). Gotowy (stoi na miejscu) —
        kontrola „tekst w strefie”; w trakcie zjazdu i odjazdu tylko znak (wjeżdża zza kadru)."""
        return self.obiekt(nazwa, "tekst" if gotowy else "znak", p=p)

    def napis(self, nazwa, obszar, tekst="", oprocz=()):
        """Napis na dekoracji albo rzeczy, który widz ma przeczytać (szyld, tablica, plakat): obszar (u0, v0, u1, v1)
        w ułamkach wycinka obiektu. Kontrola w każdej klatce: kiedy napis stoi, nie jest ucięty krawędzią kadru,
        i nic z bliższego planu (postać, rzecz, tabliczka, podpis) nie zasłania go dłużej niż chwilę (Wytyczne 1.36).
        oprocz — obiekty, które zasłaniają go celowo (dłoń, która pisze)."""
        opis = f"{nazwa}: napis „{tekst}” cały i odsłonięty" if tekst else f"{nazwa}: napis cały i odsłonięty"
        self.kontrole.append(("napis", opis, (nazwa, tuple(obszar), tuple(oprocz))))

    def w_kadrze(self, nazwa, opis=None):
        """Rekwizyt, o którym mówi lektor: w tej klatce cały w kadrze z marginesem 32 px (wołać w oknie jego słowa)."""
        self.kontrole.append(("w_kadrze", opis or f"{nazwa}: rekwizyt z kwestii w kadrze", (nazwa,)))

    # ---- meble i rzeczy ----
    def mebel(self, nazwa, key, x, h, rzad="przod", k=1.0, seed=130, y=708, wob=0.0, glebia=0.0):
        """Mebel wyrasta od dołu (jak Z0.rise) w swoim rzędzie; zwraca położenie arkusza (do blatów)."""
        ark = ark_mebel(key)
        p = self.p(rzad, glebia)
        kotw = (ark.x0 + 0.5 * ark.ws, ark.y0 + ark.hs)
        plecy = plecy_mebla(key)
        aw, ah = plecy.w, plecy.h
        if papier.Q <= 0.5 and min(aw, ah) > 96:  # szkic: Sprite trzyma arkusz zmniejszony o połowę (jak Ark)
            aw, ah = aw * 2, ah * 2
        with self.obiekt(nazwa, "mebel", rzad=rzad, p=p, k=k):
            Z0.rise(self.st, plecy, x, y, p - 0.0004, k, self.t, seed, wob=wob, h=h * ah / ark.hs, lift=h * 1.08,
                    anchor=(kotw[0] / aw, kotw[1] / ah), shadow=None)  # plecy: te same ruchy co mebel (rise z tym ziarnem)
            Z0.rise(self.st, ark.spr, x, y, p, k, self.t, seed, wob=wob, h=h)
        yy = y + (1 - back(k, 1.3)) * h * 1.08
        rot = settle((k - 0.75) / 0.25 if k < 1 else 0, 1.5, 2.5) + wob * noise(self.t, seed, 0.5)
        geo = Geo(x, yy, h / ark.hs, kotw, rot, 1.0, p)
        self.obiekty[nazwa].update(geo=geo, key=key)
        return geo

    def powierzchnia(self, mebel, nazwa, fu):
        """Punkt na powierzchni mebla (blat, płyta) w ułamku jej szerokości fu."""
        o = self.obiekty[mebel]
        u0, u1, v = POWIERZCHNIE[o["key"]][nazwa]
        return o["geo"](u0 + (u1 - u0) * fu, v)

    def rzecz(self, nazwa, ark, x, y, p, kotw, h, rot=0.0, sx=1.0, z=0.0, z_lalka=False, **kw):
        """Rzecz z arkusza `ark` punktem arkusza `kotw` w (x, y) planu p; h — wysokość całego wycinka w kadrze.
        z_lalka — rzecz w dłoni wchodzi razem z lalką (nie prześwituje, póki dekoracja się buduje)."""
        fa = ark.ulamek(*kotw)
        with self.obiekt(nazwa, "rzecz", p=p):
            put = lambda: self.st.put(ark.spr, x, y, p, h=h, anchor=fa, rot=rot, sx=sx, z=z, **kw)
            wchodzi_z_lalka(put) if z_lalka else put()
        return Geo(x, y, h / ark.hs, kotw, rot, sx, p)

    def na(self, nazwa, key, mebel, pow_, fu, h, **kw):
        """Rzecz stoi na powierzchni mebla: dno na blacie, plan tuż przed meblem (wytyczne 1.28). key — klucz
        zestaw_bc.REKWIZYTY albo gotowy arkusz Ark (rzecz narysowana w ujęciu)."""
        ark = key if isinstance(key, Ark) else ark_rek(key)
        x, y = self.powierzchnia(mebel, pow_, fu)
        p = self.obiekty[mebel]["p"] + 0.002
        geo = self.rzecz(nazwa, ark, x, y, p, (ark.srodek, ark.dol), h, **kw)
        self.relacje.append((nazwa, mebel, "na " + pow_))
        self.na_powierzchni(nazwa, (x, y, p), f"{nazwa} stoi na: {mebel}")
        return geo

    # ---- lalka ----
    def lalka(self, nazwa, key, x, h=300, rzad="lalki", y=STOPY, flip=1.0, lean=0.0, sink=0.0, lift=0.0, hop=0.0, k=1.0,
              wejscie=True, przod=0.0, tyl=0.0, lokiec=("dol", "dol"), glebia=0.0, kapelusz=None, siedzi=False, nogi=None, tint=None,
              alpha=1.0, shadow=True, blur=None, mina="neutral", mowi=None, zywa=True, mrugaj=True, oczy=None, kiwa=0.0,
              twarz_zakryta=False):
        """Lalka na patyczku (te same liczby co scena.lalka: wejście zza rampy, chwianie, obrót), ale:
        - rig 1.37: korpus oddycha, przenosi ciężar, głowa (osobny wycinek) kiwa się, oczy same mrugają (zywa=False
          wyłącza bezruch); mina — "neutral" | "radosc" | "zdziwienie" | "zlosc" albo [(od, mina), ...] (przejście
          0,15 s); mowi — [(od, do), ...]: usta i kiwanie w rytm mowy (tylko postać, która mówi w kadrze);
          oczy="zamkniete" — zamknięte na stałe; kiwa — dodatkowy obrót głowy (stopnie: skinienie, zwieszona głowa);
        - ręce z łokciem: przod / tyl to kąt w stopniach (0 — opuszczona, 90 — przed siebie) albo cel dłoni (x, y)
          w kadrze, albo funkcja szkieletu zwracająca cel (cel liczony z położenia korpusu w tej klatce);
        - kapelusz osobno: None — lalka jak w zestawie; {"gdzie": "glowa"} albo {"gdzie": "dlon", "chwyt": (u, v),
          "przechyl": stopnie} — kapelusz w dłoni przedniej ręki, trzymany za punkt chwytu (u, v) arkusza korpusu 300 × 690.
        Zwraca szkielet: barki, łokcie, dłonie, `punkt(u, v)` korpusu, plan p, flip; None, gdy lalki nie ma na scenie."""
        st, t = self.st, self.t
        seed = sum(map(ord, key))
        if wejscie:
            k = k * wejscie_lalki(1.0 + 0.08 * (seed % 5))
        p = self.p(rzad, glebia)
        self.obiekty.setdefault(nazwa, dict(rodzaj="lalka"))
        # key, x, y, h, flip — do kontroli ciągłości między klatkami i ujęciami (kontrola_ciaglosci.py, reżyser 4.12.2026)
        self.obiekty[nazwa].update(rzad=rzad, p=p, k=k, key=key, x=x, y=y, h=h, flip=flip, sink=sink)
        if k <= 0 or sink >= 1:
            return None
        cialo, hat = bez_kapelusza(key) if kapelusz is not None else (key, None)
        f = J.figura(cialo)
        sc = h / f.wys
        yy = y + (1 - back(k, 1.2)) * h * 1.1 + ease(sink) * h * 1.12 - lift - abs(math.sin(x / 26.0)) * hop
        ziarno = seed + 7 * sum(map(ord, nazwa))
        odd, ciez, glowa_kat, rece_kat = bezruch(t, ziarno) if zywa else (0.0, 0.0, 0.0, 0.0)
        rot = 0.3 * noise(t, seed, 0.45) + lean + ciez + settle((k - 0.75) / 0.25 if k < 1 else 0, 1.5, 3)
        flip = math.copysign(max(abs(flip), 0.035), flip)
        af = (f.cw / 2, f.stopa)
        sy_o = 1.0 + odd
        korpus = Geo(x, yy, sc, af, rot, flip, p, sy=sy_o)
        kk = f.s["szer"]
        szk = dict(korpus=korpus, punkt=lambda u, v: korpus(f.cw / 2 + (u - 150) * kk, v), p=p, flip=flip, rot=rot, sc=sc,
                   x=x, yy=yy, h=h, k=k)
        for name in ("tyl", "przod"):
            bx, by = f.bark[name]
            szk["bark_" + name] = korpus(bx, by)
        L1, L2 = (LOKIEC_V - J.RAMIE_ZAWIAS[1]) * sc, (J.DLON[1] - LOKIEC_V) * sc
        szk["L"] = (L1, L2)
        szk["r_dloni"] = R_DLONI * sc
        gora, dol_ = ramie(cialo)
        kw = dict(tint=tint, alpha=alpha, shadow=shadow, blur=blur)
        with self.obiekt(nazwa, "lalka"):
            for name, cel, strona in (("tyl", tyl, lokiec[1]), ("przod", przod, lokiec[0])):
                S_ = szk["bark_" + name]
                if callable(cel):
                    cel = cel(szk)
                if isinstance(cel, (int, float)):
                    cel = cel + rece_kat * (1 if name == "przod" else -1)
                    r1 = rot - flip * cel
                    r2 = r1 - flip * 6  # ręka opuszczona albo uniesiona — lekko zgięta w łokciu
                    E = (S_[0] + _off(0, L1, r1)[0], S_[1] + _off(0, L1, r1)[1])
                    Hd = (E[0] + _off(0, L2, r2)[0], E[1] + _off(0, L2, r2)[1])
                else:
                    E, Hd, r1, r2, ok, blad = _ik(S_, cel, L1, L2, strona, flip)
                    self.wiezy.append((f"{nazwa}: dłoń ({'przednia' if name == 'przod' else 'tylna'}) sięga celu",
                                       ok and blad < 2.0, blad))
                z = -0.05 if name == "tyl" else 0.05
                st.put(gora, S_[0], S_[1], p, h=f.ah * sc, anchor=(f.zawias[0] / f.aw, f.zawias[1] / f.ah), rot=r1, sx=flip,
                       z=z, **kw)
                st.put(dol_, E[0], E[1], p, h=f.ah * sc, anchor=(f.zawias[0] / f.aw, LOKIEC_V / f.ah), rot=r2, sx=flip,
                       z=z + 0.001, **kw)
                szk[name] = dict(bark=S_, lokiec=E, dlon=Hd, r1=r1, r2=r2)
            self.dlonie[nazwa] = (*szk["przod"]["dlon"], p)
            if hat is not None and kapelusz.get("gdzie") == "glowa":  # cień kapelusza na ścianę (korpus go zasłoni)
                st.put(hat, x, yy, p, h=f.ch * sc, anchor=(af[0] / f.cw, af[1] / f.ch), rot=rot, sx=flip, z=-0.001, **kw)
            # tułów oddycha (skala w pionie od stóp), głowa na szyi kiwa się osobno (skinienia, mowa)
            st.put(f.tulow(bool(siedzi)), x, yy, p, h=f.ch * sc * sy_o, anchor=(af[0] / f.cw, af[1] / f.ch), rot=rot,
                   sx=flip, **kw)
            mn, pop, km = mina_w(mina, t)
            zamk = oczy == "zamkniete" or (mrugaj and zywa and oczy is None and mn != "radosc" and mrugniecia(ziarno, t))
            usta = "mowi" if mowi_w(mowi, t) else None
            szyja_u = f.cw / 2 + (151 - 150) * f.s["szer"]
            gx, gy = korpus(szyja_u, J.SZYJA_V)
            g_rot = rot + flip * (glowa_kat + mowi_kiwa(mowi, t) + kiwa)
            ga = (szyja_u / f.cw, J.SZYJA_V / f.ch)
            if pop is not None:  # przejście miny 0,15 s: nowa głowa nachodzi na poprzednią
                st.put(f.glowa(pop, "zamkniete" if zamk else "otwarte", usta), gx, gy, p, h=f.ch * sc, anchor=ga,
                       rot=g_rot, sx=flip, z=0.002, **kw)
            kw_g = dict(kw, alpha=kw["alpha"] * (km if pop is not None else 1.0))
            st.put(f.glowa(mn, "zamkniete" if zamk else "otwarte", usta), gx, gy, p, h=f.ch * sc, anchor=ga, rot=g_rot,
                   sx=flip, z=0.003, **kw_g)
            glowa_geo = Geo(gx, gy, sc, (szyja_u, J.SZYJA_V), g_rot, flip, p)
            szk["glowa"] = glowa_geo
            szk["punkt_g"] = lambda u, v: glowa_geo(f.cw / 2 + (u - 150) * kk, v)
            if siedzi and nogi is not None:  # nogi zwieszone z siedziska do podłogi y=nogi (reżyser 28.11: „nie mają nóg”)
                dl_nog = (f.stopa - J.BIODRO) * sc
                biodro = yy - dl_nog
                if nogi > biodro + 4:
                    st.put(f.nogi, x, nogi, p, h=f.ch * sc, anchor=(af[0] / f.cw, af[1] / f.ch), rot=rot, sx=flip,
                           sy=min(1.0, (nogi - biodro) / dl_nog), z=-0.002, **kw)
        if not twarz_zakryta:
            self.kontrole.append(("twarz", f"{nazwa}: twarz odsłonięta", (nazwa, szk["glowa"], f.cw / 2, kk, p)))
        if hat is not None:
            hn = kapelusz.get("nazwa", f"kapelusz ({nazwa})")
            kw_h = dict(kw, shadow=(2, 3, 2.5, 0.42))  # cień jak przy sklejaniu wycinanki
            if kapelusz.get("gdzie") == "glowa":
                self.put(hn, hat, x, yy, p, "rzecz", h=f.ch * sc, anchor=(af[0] / f.cw, af[1] / f.ch), rot=rot, sx=flip,
                         z=0.03, **kw_h)
                self.relacje.append((hn, nazwa, "na głowie"))
                szk["kapelusz"] = korpus
            elif kapelusz.get("gdzie") == "nad":  # kapelusz zjeżdża na nitce prosto nad głowę: ta sama pozycja i kąt co na
                dy = kapelusz.get("dy", 0.0)       # głowie, tylko wyżej o dy (reżyser 3.12: „nierówno — połóż równo”)
                self.put(hn, hat, x, yy - dy, p, "rzecz", h=f.ch * sc, anchor=(af[0] / f.cw, af[1] / f.ch), rot=rot, sx=flip,
                         z=0.03, **kw_h)
                gora = yy - dy - (f.stopa - kapelusz.get("czubek", 40)) * sc
                st.line([(x, -220), (x, gora)], p, width=1.1, color=(70, 56, 44), alpha=0.7, z=0.029)
                szk["kapelusz"] = None
            else:
                u, v = kapelusz["chwyt"]
                us = f.cw / 2 + (u - 150) * kk
                hx, hy = szk["przod"]["dlon"]
                hrot = rot + kapelusz.get("przechyl", 0.0)
                self.put(hn, hat, hx, hy, p, "rzecz", h=f.ch * sc, anchor=(us / f.cw, v / f.ch), rot=hrot, sx=flip, z=0.045,
                         **dict(kw, shadow=True))
                self.relacje.append((hn, nazwa, "w dłoni"))
                szk["kapelusz"] = Geo(hx, hy, sc, (us, v), hrot, flip, p)
                self.dotyka(hn, (hx, hy, p), f"{nazwa}: dłoń trzyma kapelusz (wycinek przy dłoni)", 3.0)
        return szk

    def w_dloni(self, nazwa, ark, szk, chwyt, h, rot, p=None, z=0.08, reka="przod", **kw):
        """Rzecz w dłoni: punkt chwytu arkusza leży w dłoni; kierunek rzeczy podaje ujęcie (do czego służy, a nie za ręką).
        p — plan rzeczy (domyślnie plan lalki, przed dłonią); rzecz w naczyniu dostaje plan naczynia."""
        hx, hy = szk[reka]["dlon"]
        pp = szk["p"] if p is None else p
        geo = self.rzecz(nazwa, ark, hx, hy, pp, chwyt, h, rot=rot, sx=szk["flip"], z=z, z_lalka=True, **kw)
        self.dotyka(nazwa, (hx, hy, szk["p"]), f"{nazwa}: w dłoni (wycinek przy dłoni)", 3.0)
        return geo

    @staticmethod
    def dlon_z_kata(szk, kat, reka="przod"):
        """Gdzie byłaby dłoń przy kącie ręki `kat` (ręka lekko zgięta jak w lalka()) — początek i koniec ruchu do celu."""
        L1, L2 = szk["L"]
        S_ = szk["bark_" + reka]
        r1 = szk["rot"] - szk["flip"] * kat
        r2 = r1 - szk["flip"] * 6
        e = _off(0, L1, r1)
        d = _off(0, L2, r2)
        return S_[0] + e[0] + d[0], S_[1] + e[1] + d[1]

    # ---- kontrole (sprawdza kontrola() po ułożeniu klatki) ----
    def widac(self, nazwa, ile, opis=None, oprocz=("rampa",)):
        """Widać co najmniej `ile` obiektu; zasłonięcie przez obiekty z `oprocz` (rampa chowa stopy, własna dłoń kapelusz)
        jest zamierzone i się nie liczy — liczy się to, co zasłania coś innego."""
        self.kontrole.append(("widac", opis or f"{nazwa}: widać ≥ {ile:.0%}", (nazwa, ile, tuple(oprocz))))

    def punkt(self, nazwa, xyp, opis, r=7, ile=0.3):
        """W kółku o promieniu r wokół punktu (x, y, p) co najmniej `ile` pikseli należy do obiektu (głowa, dłoń)."""
        self.kontrole.append(("punkt", opis, (nazwa, xyp, r, ile)))

    def kontakt(self, a, b, opis, tol=2.0):
        self.kontrole.append(("kontakt", opis, (a, b, tol)))

    def dotyka(self, nazwa, xyp, opis, tol=3.0):
        """Narysowany wycinek obiektu (pełna maska, także część zasłonięta) leży najdalej `tol` px od punktu — dłoń
        naprawdę trzyma rzecz, a nie tylko liczby się zgadzają."""
        self.kontrole.append(("dotyka", opis, (nazwa, xyp, tol)))

    def na_powierzchni(self, nazwa, xyp, opis, tol=2.0):
        self.kontrole.append(("na", opis, (nazwa, xyp, tol)))

    def w_otworze(self, nazwa, prost, opis):
        """Widoczne piksele obiektu leżą w prostokącie otworu (x0, y0, x1, y1, p) — wytyczne 1.1."""
        self.kontrole.append(("otwor", opis, (nazwa, prost)))

    def trafia(self, nazwa, brzeg, opis, glebokosc=6.0):
        """Strumień (albo to, co spada) kończy się w otworze naczynia: najniższe piksele pełnej maski obiektu leżą między
        brzegami (x0, x1) i najwyżej `glebokosc` px pod brzegiem y (dalej schowane za przednią ścianką) — brzeg
        (x0, x1, y, p). Wytyczne 1.22: strumień wypływa z brzegu naczynia i kończy się w drugim."""
        self.kontrole.append(("trafia", opis, (nazwa, brzeg, glebokosc)))

    def w_naczyniu(self, nazwa, brzeg, opis):
        """Nic z obiektu nie jest widoczne poniżej brzegu naczynia (x0, x1, y, p) — wytyczne 1.22."""
        self.kontrole.append(("naczynie", opis, (nazwa, brzeg)))


# ---------- bufor identyfikatorów i kontrola ----------

def _ekran(st, x, y, p):
    sx, sy = st.cam.screen(x, y, p)
    return sx * papier.Q, sy * papier.Q


_ALFY = {}


def _alfa_mip(mip):
    k = id(mip)
    if k not in _ALFY:
        _ALFY[k] = (mip, mip.getchannel(3))  # 3 = alfa (RGBA i RGBa); mip w parze trzyma obiekt przy życiu, więc id się nie powtórzy
    return _ALFY[k][1]


def _maska(st, p, g, it):
    """Kształt wycinka na ekranie: (wycinek ekranu, maska bool) — te same wzory co Stage._sprite, ale liczy się tylko
    kanał alfa i tylko widoczna część (bez cienia, rozmycia i barwy). None, gdy wycinek jest poza kadrem."""
    spr, sx, sy, anchor, k = it["spr"], it["sx"], it["sy"], it["anchor"], it["k"]
    Q = papier.Q
    S = st.cam.screen(it["x"], it["y"], p)
    S = (S[0] * Q, S[1] * Q)
    kk = k * g * Q
    lvl = min(len(spr.mips) - 1, max(0, int(math.floor(math.log2(1.25 / max(kk * max(abs(sx), abs(sy)), 1e-6))))))
    mip = spr.mips[lvl]
    kx, ky = kk * sx / (mip.size[0] / spr.w), kk * sy / (mip.size[1] / spr.h)
    au, av = anchor[0] * mip.size[0], anchor[1] * mip.size[1]
    c, s = math.cos(math.radians(it["rot"])), math.sin(math.radians(it["rot"]))
    xs, ys = [], []
    for u, v in ((0, 0), (mip.size[0], 0), (mip.size[0], mip.size[1]), (0, mip.size[1])):
        du, dv = (u - au) * kx, (v - av) * ky
        xs.append(S[0] + c * du - s * dv)
        ys.append(S[1] + s * du + c * dv)
    x0, x1 = max(0, int(math.floor(min(xs))) - 2), min(st.ow, int(math.ceil(max(xs))) + 2)
    y0, y1 = max(0, int(math.floor(min(ys))) - 2), min(st.oh, int(math.ceil(max(ys))) + 2)
    if x1 - x0 < 1 or y1 - y0 < 1:
        return None
    coef = (c / kx, s / kx, au + (c * (x0 - S[0]) + s * (y0 - S[1])) / kx,
            -s / ky, c / ky, av + (-s * (x0 - S[0]) + c * (y0 - S[1])) / ky)
    out = _alfa_mip(mip).transform((x1 - x0, y1 - y0), Image.AFFINE, coef, resample=Image.BILINEAR)
    return (slice(y0, y1), slice(x0, x1)), np.asarray(out) > 127


def bufor(st):
    """Bufor identyfikatorów klatki: dla każdego piksela — który obiekt jest na wierzchu (−1 pustka, −2 bez właściciela),
    i pełne maski obiektów (także części zasłonięte). Cienie i światło (tryb add) się nie liczą. Od „Nintendo” liczy się
    sama alfa wycinka w jego prostokącie, a nie całe płótno na każdy wycinek."""
    u = st.uklad
    st._plotno()
    st._off = (0.0, 0.0)
    nazwy = sorted(set(u.wl.values()))
    kod = {n: i for i, n in enumerate(nazwy)}
    H_, W_ = st.oh, st.ow
    idb = np.full((H_, W_), -1, np.int32)
    pelne = {}
    for kind, p, z, n, it in sorted(st.items, key=lambda i: (i[1], i[2], i[3])):
        g = st.cam.mag(p)
        if g is None or (kind == "spr" and it["mode"] != "over") or it["alpha"] < 0.3:
            continue  # światło, i to, czego jeszcze prawie nie ma (wyłania się przy budowie dekoracji)
        if kind == "spr":  # kształt bez przezroczystości wejścia: pojawiający się garnek ma już swoje dno
            w = _maska(st, p, g, it)
            if w is None:
                continue
            wyc, m = w
        else:
            plotno = np.ones((H_, W_, 3), np.float32)
            st._line(plotno, p, g, **dict(it, color=(0, 0, 0)))
            wyc, m = (slice(0, H_), slice(0, W_)), plotno[..., 0] < 0.5
        if not m.any():
            continue
        wl = u.wl.get(n)
        idb[wyc][m] = kod[wl] if wl is not None else -2
        if wl is not None:
            if wl not in pelne:
                pelne[wl] = np.zeros((H_, W_), bool)
            pelne[wl][wyc] |= m
    return idb, pelne, kod


def kontrola(st):
    """Sprawdza kontrole ułożonej klatki: [(opis, ok, wartość)] + bufor (do rzutu)."""
    u = st.uklad
    idb, pelne, kod = bufor(st)
    H_, W_ = idb.shape
    wyn = [(o, ok, w) for o, ok, w in u.wiezy]
    u.pominiete = []

    def poza_kadrem(sx, sy, m=2):
        """Punkt poza kadrem: tego, co tam jest, bufor nie widzi (dno ucięte dolną krawędzią, kula za brzegiem)."""
        return not (m <= sx < W_ - m and m <= sy < H_ - m)

    def pomin(opis, powod):
        u.pominiete.append((opis, powod))
    widac = {n: float((idb == kod[n]).sum()) / max(1, int(m.sum())) for n, m in pelne.items()}
    for rodzaj, opis, d in u.kontrole:
        if rodzaj == "widac":
            n, ile, oprocz = d
            m = pelne.get(n)
            if m is None:
                wyn.append((opis, False, "nie ma w kadrze"))
                continue
            dozw = [kod[o] for o in oprocz if o in kod] + [kod[n]]
            v = float(np.isin(idb[m], dozw).mean())
            wyn.append((opis, v >= ile, f"{v:.0%}"))
        elif rodzaj == "punkt":
            n, (x, y, p), r, ile = d
            sx, sy = _ekran(st, x, y, p)
            if poza_kadrem(sx, sy):
                pomin(opis, "punkt poza kadrem")
                continue
            yy, xx = np.ogrid[0:H_, 0:W_]
            kolo = (xx - sx) ** 2 + (yy - sy) ** 2 <= r * r
            v = float((idb[kolo] == kod.get(n, -9)).mean()) if kolo.any() else 0.0
            wyn.append((opis, v >= ile, f"{v:.0%} kółka"))
        elif rodzaj == "kontakt":
            (ax, ay, ap), (bx, by, bp), tol = d
            a, b = _ekran(st, ax, ay, ap), _ekran(st, bx, by, bp)
            v = math.hypot(a[0] - b[0], a[1] - b[1])
            wyn.append((opis, v <= tol, f"{v:.1f} px"))
        elif rodzaj == "dotyka":
            n, (x, y, p), tol = d
            sx, sy = _ekran(st, x, y, p)
            if poza_kadrem(sx, sy):
                pomin(opis, "punkt poza kadrem")
                continue
            m = pelne.get(n)
            if m is None:
                wyn.append((opis, False, "rzeczy nie ma w kadrze"))
                continue
            r = int(tol + 40)
            y0, x0 = max(0, int(sy) - r), max(0, int(sx) - r)
            okno = m[y0:int(sy) + r + 1, x0:int(sx) + r + 1]
            ys_, xs_ = np.nonzero(okno)
            v = float(np.min(np.hypot(xs_ + x0 - sx, ys_ + y0 - sy))) if len(xs_) else 99.0
            wyn.append((opis, v <= tol, f"{v:.1f} px"))
        elif rodzaj == "na":
            n, (x, y, p), tol = d
            sx, sy = _ekran(st, x, y, p)
            m = pelne.get(n)
            if m is None:  # dawniej: OK „jeszcze nie ma” — kontrola przechodziła na pusto
                pomin(opis, "rzeczy nie ma w kadrze (jeszcze się wyłania albo jest cała za krawędzią)")
                continue
            if poza_kadrem(sx, sy):
                pomin(opis, "dno poza kadrem")
                continue
            dno = np.nonzero(m.any(axis=1))[0][-1] + 1
            v = dno - sy
            wyn.append((opis, abs(v) <= tol, f"dno {v:+.1f} px"))
        elif rodzaj == "otwor":
            n, (x0, y0, x1, y1, p) = d
            a, b = _ekran(st, x0, y0, p), _ekran(st, x1, y1, p)
            wid = idb == kod.get(n, -9)
            poza = wid.copy()
            poza[max(0, int(a[1]) - 2):int(b[1]) + 3, max(0, int(a[0]) - 2):int(b[0]) + 3] = False
            v = int(poza.sum())
            wyn.append((opis, v == 0, f"{v} px poza otworem"))
        elif rodzaj == "trafia":
            n, (x0, x1, y, p), gl = d
            m = pelne.get(n)
            if m is None:
                wyn.append((opis, False, "strumienia nie ma w kadrze"))
                continue
            (ax, sy), (bx, _) = _ekran(st, x0, y, p), _ekran(st, x1, y, p)
            if poza_kadrem(ax, sy) or poza_kadrem(bx, sy):
                pomin(opis, "otwór naczynia poza kadrem")
                continue
            dno = np.nonzero(m.any(axis=1))[0][-1]
            xs = np.nonzero(m[dno])[0]
            v = dno + 1 - sy
            ok = -1.0 <= v <= gl * papier.Q and xs.min() >= ax and xs.max() + 1 <= bx
            wyn.append((opis, bool(ok), f"koniec {v:+.1f} px od brzegu, {xs.min() - ax:.0f}/{bx - xs.max() - 1:.0f} px od ścianek"))
        elif rodzaj == "naczynie":
            n, (x0, x1, y, p) = d
            sy = _ekran(st, x0, y, p)[1]
            wid = idb == kod.get(n, -9)
            v = int(wid[int(math.ceil(sy + 1.5)):].sum())
            wyn.append((opis, v == 0, f"{v} px pod brzegiem"))
        elif rodzaj == "w_kadrze":
            (n,) = d
            m = pelne.get(n)
            if m is None:
                wyn.append((opis, False, "nie ma w kadrze"))
                continue
            ys, xs = np.nonzero(m)
            q = papier.Q
            v = min(xs.min() / q, ys.min() / q, W_ / q - (xs.max() + 1) / q, H_ / q - (ys.max() + 1) / q)
            wyn.append((opis, v >= MARGINES_REKWIZYTU - 0.5, f"margines {v:.0f} px"))
        elif rodzaj == "twarz":
            n, geo, cu, kk, pl = d
            q = papier.Q
            u0, u1, v0, v1 = GLOWA_UV
            pts = [_ekran(st, *geo(cu + (uu - 150) * kk, vv), pl) for uu in (u0, u1) for vv in (v0, v1)]
            mg = MARGINES_TWARZY * q
            x0 = int(max(0, min(x for x, _ in pts) - mg))
            x1 = int(min(W_, max(x for x, _ in pts) + mg))
            y0 = int(max(0, min(y for _, y in pts) - mg))
            y1 = int(min(H_, max(y for _, y in pts) + mg))
            if x1 - x0 < 4 or y1 - y0 < 4:
                pomin(opis, "głowa poza kadrem")
                continue
            zaslony = [kod[o] for o, dd in u.obiekty.items() if o in kod and o != n and (
                dd.get("rodzaj") == "tekst" or (dd.get("rodzaj") in ("rzecz", "mebel", "dekoracja")
                                                 and dd.get("p", -1.0) > pl + 0.004))]
            okno = idb[y0:y1, x0:x1]
            v = float(np.isin(okno, zaslony).mean()) if zaslony else 0.0
            wyn.append((opis, v <= 0.005, f"{v:.1%} zasłonięte"))
        elif rodzaj == "napis":
            n, (u0, v0, u1, v1), oprocz = d
            prost = _prost_napisu(st, u, n, (u0, v0, u1, v1))
            if prost is None:
                pomin(opis, "obiektu nie ma na scenie")
                continue
            wyn_n = _napis(st, u, n, prost, oprocz, idb, kod, W_, H_, opis, pomin, pelne.get(n))
            if wyn_n is not None:
                wyn.append(wyn_n)
    # napisy przed sceną w strefie bezpiecznej (bez kontroli dopisywanej w ujęciu: każdy obiekt rodzaju „tekst”)
    q = papier.Q
    for n, dd in u.obiekty.items():
        if dd.get("rodzaj") != "tekst":
            continue
        opis = f"{n}: tekst w strefie"
        m = pelne.get(n)
        if m is None:
            pomin(opis, "napisu nie ma w kadrze")
            continue
        ys, xs = np.nonzero(m)
        a0, b0, a1, b1 = STREFA_TEKSTU
        v = max(a0 - xs.min() / q, b0 - ys.min() / q, (xs.max() + 1) / q - a1, (ys.max() + 1) / q - b1, 0.0)
        wyn.append((opis, v <= 1.0, f"{v:.0f} px poza strefą" if v > 1.0 else "w strefie"))
    return wyn, idb, pelne, kod, widac


def _prost_napisu(st, u, nazwa, obszar):
    """Prostokąt napisu (ułamki wycinka) w pikselach kadru — bez przycięcia do kadru. Bierze największy wycinek
    obiektu (dekoracja to zwykle jeden arkusz)."""
    best = None
    for kind, p, z, i, it in st.items:
        if kind != "spr" or u.wl.get(i) != nazwa:
            continue
        sp = it["spr"]
        pole = sp.w * sp.h * it["k"] ** 2
        if best is None or pole > best[0]:
            best = (pole, p, it)
    if best is None:
        return None
    _, p, it = best
    blur = it.get("blur")
    if blur is None:
        blur = min(5.0, st.dof * abs(math.log(p / st.focus)) * (st.cam.L ** 0.5))
    sp, ax, ay = it["spr"], it["anchor"][0], it["anchor"][1]
    geo = Geo(it["x"], it["y"], it["k"], (ax * sp.w, ay * sp.h), it["rot"], it["sx"], p, it["sy"])
    u0, v0, u1, v1 = obszar
    pts = [_ekran(st, *geo(uu * sp.w, vv * sp.h), p) for uu in (u0, u1) for vv in (v0, v1)]
    return (min(x for x, _ in pts), min(y for _, y in pts), max(x for x, _ in pts), max(y for _, y in pts), p, blur)


def _napis(st, u, nazwa, prost, oprocz, idb, kod, W_, H_, opis, pomin, maska=None):
    """Kontrola napisu na dekoracji: ucięty krawędzią (gdy stoi) i zasłonięty bliższym planem (dłużej niż chwilę).
    maska — pełna maska obiektu: zasłonę liczy się na jego własnych pikselach w prostokącie napisu (litery bez tła:
    prześwit ściany między literami to nie zasłona)."""
    q = papier.Q
    x0, y0, x1, y1, p, blur = prost
    pole = max(1e-6, (x1 - x0) * (y1 - y0))
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    poprz = _NAPIS_STAN.get(opis)
    if poprz is not None and not (0 < u.t - poprz[0] <= 0.25):
        poprz = None
    ruch = None if poprz is None else math.hypot(cx - poprz[1][0], cy - poprz[1][1]) / q / max(1e-6, (u.t - poprz[0]) * 24)
    if (y1 - y0) / q < NAPIS_MIN_WYS:
        _NAPIS_STAN[opis] = (u.t, (cx, cy), None)
        pomin(opis, f"napis niższy niż {NAPIS_MIN_WYS} px (nie do czytania)")
        return None
    if blur >= NAPIS_ROZMYCIE and blur >= 0.1 * (y1 - y0) / q:
        _NAPIS_STAN[opis] = (u.t, (cx, cy), None)
        pomin(opis, "napis rozmyty poza ostrością (tło, nie do czytania)")
        return None
    ix0, iy0, ix1, iy1 = max(0.0, x0), max(0.0, y0), min(float(W_), x1), min(float(H_), y1)
    w_kadrze = max(0.0, ix1 - ix0) * max(0.0, iy1 - iy0) / pole
    if w_kadrze <= 0.001:
        _NAPIS_STAN[opis] = (u.t, (cx, cy), None)
        pomin(opis, "napisu nie ma w kadrze")
        return None
    zaslony = [kod[o] for o, dd in u.obiekty.items() if o in kod and o != nazwa and o not in oprocz
               and dd.get("p", -1.0) > p + 0.001] + [-2]  # −2: wycinek bez właściciela położony po napisie — też zasłania
    wyc = (slice(int(iy0), int(math.ceil(iy1))), slice(int(ix0), int(math.ceil(ix1))))
    okno = idb[wyc]
    wlasne = maska[wyc] if maska is not None else None
    if wlasne is not None and wlasne.any():
        okno = okno[wlasne]
    zasl = float(np.isin(okno, zaslony).mean()) if zaslony and okno.size else 0.0
    zacz = None
    if zasl > NAPIS_ZASLONA:
        zacz = poprz[2] if poprz is not None and poprz[2] is not None else u.t
    _NAPIS_STAN[opis] = (u.t, (cx, cy), zacz)
    if 1 - w_kadrze > NAPIS_UCIETY:
        if ruch is None:
            pomin(opis, "pierwsza sprawdzona klatka: nie wiadomo, czy napis stoi, czy wjeżdża")
            return None
        if ruch > NAPIS_RUCH:
            pomin(opis, "napis w ruchu (wjeżdża albo wyjeżdża z kamerą)")
            return None
        return (opis, False, f"ucięty krawędzią kadru: {1 - w_kadrze:.0%} poza kadrem")
    if zacz is not None:
        if u.t - zacz < NAPIS_CHWILA:
            pomin(opis, f"zasłonięty chwilowo (krócej niż {NAPIS_CHWILA} s)")
            return None
        kto = sorted({o for o, i in kod.items() if i in set(np.unique(okno)) and i in zaslony}
                     | ({"wycinek bez nazwy w układzie"} if (okno == -2).any() else set()))
        return (opis, False, f"zasłonięty w {zasl:.0%} od {zacz:.2f} s ({', '.join(kto)})")
    return (opis, True, f"cały, zasłonięty {zasl:.0%}")


def zlicz(rap, st, wyn, c):
    """Dokłada wynik klatki (chwila c) do raportu z wielu klatek: rap[opis] = [z błędem, sprawdzonych, pominiętych,
    [gdzie błąd], {powód pominięcia: ile}]."""
    for opis, ok, wart in wyn:
        z = rap.setdefault(opis, [0, 0, 0, [], {}])
        z[1] += 1
        if not ok:
            z[0] += 1
            z[3].append(f"{c:.2f} s: {wart}")
    for opis, powod in st.uklad.pominiete:
        z = rap.setdefault(opis, [0, 0, 0, [], {}])
        z[2] += 1
        z[4][powod] = z[4].get(powod, 0) + 1
    return rap


def raport_md(rap, tytul):
    """Raport kontroli wszystkich klatek (markdown) i liczba błędów. Kontrola, której nie sprawdzono w żadnej klatce,
    jest błędem: zapisana, a nigdy nie sprawdzona nie dowodzi niczego."""
    bledy, nigdy = 0, []
    wiersze = []
    for opis, (nz, nk, npom, gdzie, powody) in rap.items():
        # napis na dekoracji, którego w tym ujęciu nie da się czytać (za mały, rozmyty, poza kadrem) — nie ma czego sprawdzać
        bez_czytania = opis.endswith("cały i odsłonięty")  # każdy powód pominięcia napisu wynika z kadru, nie z rigu
        if nk == 0 and not bez_czytania:
            nigdy.append(opis)
        bledy += nz + (nk == 0 and not bez_czytania)
        pom = "; ".join(f"{p_} ({n_})" for p_, n_ in powody.items())
        wiersze.append(f"| {opis} | {nz} / {nk} | {npom}{' — ' + pom if pom else ''} | {'; '.join(gdzie[:3])} |\n")
    out = f"# {tytul} — błędów: {bledy}\n\n"
    if nigdy:
        out += "**Nigdy nie sprawdzone (błąd):** " + "; ".join(nigdy) + "\n\n"
    out += "| kontrola | klatek z błędem / sprawdzonych | pominiętych (powód) | pierwsze błędy |\n|---|---|---|---|\n"
    return out + "".join(wiersze), bledy


# ---------- rzut z góry ----------

BARWY = {"lalka": (70, 110, 170), "mebel": (150, 104, 64), "rzecz": (214, 140, 40), "dekoracja": (150, 150, 150)}


def rzut(st, pelne, widac, wyniki=None, w=640, h=360, pokaz=None):
    """Plan sceny z góry: rzędy od ściany (u góry) do rampy (na dole), obiekty w swoich rzędach na szerokości, jaką
    zajmują w kadrze, przyczepienia liniami i kamera. Do obejrzenia obok klatki — kto stoi za kim i co do czego
    jest przyczepione."""
    u = st.uklad
    im = Image.new("RGB", (w, h), (246, 241, 230))
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FONT, 11)
    fb = ImageFont.truetype(FONT, 13)
    rz = sorted(u.rzedy.items(), key=lambda kv: kv[1])
    top, bot = 22, h - 58
    ys = {n: top + (bot - top) * i / max(1, len(rz) - 1) for i, (n, _) in enumerate(rz)}
    ps = [p for _, p in rz]

    def y_od_p(p):
        if p <= ps[0]:
            return ys[rz[0][0]]
        for (n0, p0), (n1, p1) in zip(rz, rz[1:]):
            if p0 <= p <= p1:
                return ys[n0] + (ys[n1] - ys[n0]) * (p - p0) / max(1e-6, p1 - p0)
        return ys[rz[-1][0]]
    for n, _ in rz:
        d.line([(0, ys[n]), (w, ys[n])], fill=(222, 214, 200))
        d.text((4, ys[n] - 13), NAZWY_RZEDOW.get(n, n), font=f, fill=(150, 140, 125))
    sk = w / (st.ow or 1280)
    srodki = {}
    for n, o in u.obiekty.items():
        if pokaz and n not in pokaz:
            continue
        m = pelne.get(n)
        if m is None or "p" not in o:
            continue
        cols = np.nonzero(m.any(axis=0))[0]
        x0, x1 = cols[0] * sk, (cols[-1] + 1) * sk
        y = y_od_p(o["p"])
        kol = BARWY.get(o.get("rodzaj"), (150, 150, 150))
        hh = 9 if o.get("rodzaj") in ("lalka", "mebel") else 6
        d.rectangle([x0, y - hh, x1, y + hh], fill=kol, outline=(40, 34, 30))
        etk = f"{n} {widac.get(n, 0):.0%}"
        if o.get("rodzaj") == "rzecz":  # rzeczy podpisane pod pudełkiem, lalki i meble nad — mniej nakładania
            d.text(((x0 + x1) / 2, y + hh + 1), etk, font=f, fill=(150, 90, 10), anchor="ma")
        else:
            d.text(((x0 + x1) / 2, y - hh - 2), etk, font=f, fill=(40, 34, 30), anchor="md")
        srodki[n] = ((x0 + x1) / 2, y)
    for a, b, opis in u.relacje:
        if a in srodki and b in srodki:
            (ax, ay), (bx, by) = srodki[a], srodki[b]
            d.line([(ax, ay), (bx, by)], fill=(190, 40, 40), width=2)
            d.text((max(ax, bx) + 4, (ay + by) / 2 - 6), opis, font=f, fill=(190, 40, 40))
    cx = w / 2
    d.polygon([(cx - 12, h - 8), (cx + 12, h - 8), (cx, h - 30)], fill=(40, 34, 30))
    d.line([(cx, h - 30), (0, top)], fill=(200, 190, 175))
    d.line([(cx, h - 30), (w, top)], fill=(200, 190, 175))
    d.text((cx + 16, h - 22), "kamera", font=f, fill=(40, 34, 30))
    if wyniki is not None:
        zle = [o for o, ok, _ in wyniki if not ok]
        d.text((w - 6, h - 22), f"kontrole: {len(wyniki) - len(zle)}/{len(wyniki)} OK", font=fb,
               fill=(30, 120, 50) if not zle else (190, 40, 40), anchor="ra")
    return im
