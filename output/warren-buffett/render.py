"""The Richest Man on Earth Lived in a $31,500 House (Warren Buffett): teatr papierowy rysowany kodem (1280 × 720, 24 kl./s).
Kopia renderu Joulupukki (8.12.2026), a ten — „Bonnie and Clyde”; wzór: output/pierwszy-cesarz/render.py.

Rozpiska: docs/filmy/warren-buffett/ujecia/dane.py (akt → scena → beat → ujęcie, z kluczem ujęcia).
Ujęcia: ujecia_a.py (prolog, akty I–II) i ujecia_b.py (akty III–IV), funkcja `s_<klucz>(st, w, t, T)` na ujęcie.
Świat (stan sceny, lalki, scenografie): scena.py. Wycinanki: zestaw_wb.py. Silnik: output/pierwszy-cesarz/papier.py.

  python3 render.py arkusz [1,2,3] [plik]   — arkusz klatek ujęć (numery od 1) do obejrzenia
  python3 render.py klatka 12.5 [plik]      — jedna klatka filmu (czas w sekundach)
  python3 render.py kontrola [1,2,3]        — test „końca świata” (płótno w barwie pustki), równolegle
  python3 render.py klipy [1,2,3] <katalog> — klip mp4 na ujęcie
  SZKIC=1 …                                 — szkic 640 × 360, 12 kl./s (przegląd w Studio); bez tego pełna jakość
  ROZDZIELCZOSC=1080 albo 1440 …            — klatka 1920 × 1080 albo 2560 × 1440 (ta sama geometria); bez tego 1280 × 720
  NAPISY=1 …                                — z napisami wypalonymi w obraz (domyślnie bez: reżyser 24.11)
Moduł ma SCENES, DUR, FPS i frame(t) — tak jak pozostałe filmy (scripts/kontrola_ujec.py, wgrywanie do Studio).
"""
import math
import zlib
import os
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "docs/filmy/warren-buffett/ujecia"))

import scena as swiat  # noqa: E402
import papier  # noqa: E402
import ujecia_a  # noqa: E402
import ujecia_b  # noqa: E402
import zestaw_wb as Z  # noqa: E402
import uklad_wb  # noqa: E402
import dane  # noqa: E402
from dane import AKTY, HAK, kwestia, okno_kwestii, ujecia  # noqa: E402
from papier import FPS, H, W, Stage, back, ease, noise  # noqa: E402

NAPISY = os.environ.get("NAPISY", "0") == "1"  # reżyser 24.11: bez wypalonych napisów (NAPISY=1 włącza je z powrotem)
SZKIC = os.environ.get("SZKIC", "0") == "1"  # szkic do przeglądu w Studio: 640 × 360, 12 kl./s
if SZKIC:
    papier.Q, FPS = 0.5, 12
elif os.environ.get("ROZDZIELCZOSC"):  # wysokość klatki, np. ROZDZIELCZOSC=1440 → 2560 × 1440 (ta sama geometria, Q = 2)
    papier.Q = int(os.environ["ROZDZIELCZOSC"]) / H

UJ = ujecia()
KOL = swiat.KOL
FNS = [getattr(ujecia_a, "s_" + k, None) or getattr(ujecia_b, "s_" + k, None) for k in KOL]  # None = ujęcie do narysowania
ODN = [f"d{a:02d}_{k:02d}" for a, k, *_ in UJ]
# ujęcia, w których dekoracja staje od nowa (pierwsze ujęcie sceny albo zmiana miejsca): elementy wjeżdżają po kolei
BUDUJ = set()  # uzupełniane niżej z GRANICE: pierwsze ujęcie każdej sceny buduje dekorację od nowa

# (start, koniec, ruch, napis, start kwestii, długość kwestii) — jak w pozostałych filmach
SCENES, _t = [], 0.0
for _akt, _k, _klucz, _kadr, _ruch, _sec, _opis, _snd in UJ:
    SCENES.append((_t, _t + _sec, _ruch, kwestia(_snd), *okno_kwestii(_snd, _klucz in HAK)))
    _t += _sec
DUR = _t
# Render końcowy (FILM=1 → zloz.py): ujęcie kończy się na klatce najbliższej swojemu końcowi na osi, więc klipy złożone jeden
# po drugim trwają dokładnie tyle co oś w Studio i muzyka z efektami nie rozjeżdżają się z obrazem (wzór: „Syn słońca”
# i „Pierwszy cesarz” render.py). Klipy do Studio: zaokrąglone w górę, jak dotąd. CRF — jakość pliku (domyślnie 23; render
# końcowy 21).
FILM = os.environ.get("FILM", "0") == "1"
CRF = os.environ.get("CRF", "21" if FILM else "23")  # 1440p, CRF 21: ok. 16 Mbit/s przy ziarnie papieru (CRF 18: 40 Mbit/s)
# PRESET — szybkość kodera x264 (reżyser 28.11: „rób render tylko 1080p, ale z lepszą jakością” → 1080p, CRF 17, slow)
PRESET = os.environ.get("PRESET", "medium")


def klatki_ujecia(i):
    a, b = SCENES[i][:2]
    if FILM:
        return math.floor(b * FPS + 0.5) - math.floor(a * FPS + 0.5)
    return math.ceil((b - a) * FPS - 1e-9)

# Rytm, w którym ułożono akcję ujęć (sekundy w ujecia_a/b.py, efekty.ZDARZENIA, GAG_PUENTA): długość ujęcia i kwestii z tempa
# lektora, sprzed nagrania. Prawdziwe nagranie bywa krótsze albo dłuższe (23.11.2026: „matka_obietnica” 11,5 → 9,1 s, gag
# z zawieszkami WEEK wypadał za cięciem) — czas_akcji() przekłada chwilę ujęcia na czas akcji: do oddechu bez zmian, kwestia
# do kwestii, pauza po kwestii do pauzy po kwestii. Gag na słowie lektora trafia w to słowo, puenta w pauzę po kwestii.
# 4.12.2026 (reżyser: „na początku mało się dzieje, a im bliżej końca, tym bardziej przyspiesza”): przełożenie tempa rozpiski na
# nagranie ściskało akcję kwestii do 1,47× i rozjeżdżało ją ze słowami o 0,2–1,2 s. Od teraz zdarzenia na słowach biorą chwile
# z prawdziwego nagrania (ujecia_a.sl → dane.slowa_nagrania, Whisper), więc czas akcji = czas ujęcia na osi Studio.
SZKIC_CZAS = [(s[1] - s[0], s[5]) for s in SCENES]
assert len(SZKIC_CZAS) == len(SCENES)


# Ujęcia o długości wpisanej ręką w rozpisce (reżyser przyciął w Studio, „Szybkie” itp.): akcja wypełnia tę długość
# niezależnie od kwestii, więc gra w swoim czasie (bez przełożenia).
STALA_DLUGOSC = {_x[0] for _n, _tyt, _o, _sceny in AKTY for _st, _pl, _beaty in _sceny for _b, _sh in _beaty for _x in _sh
                 if _x[3] is not None}


def _wezly(i):
    a, b, _, _, vs, vl = SCENES[i]
    T, (T0, vl0) = b - a, SZKIC_CZAS[i]
    x, y = [0.0], [0.0]
    if KOL[i] in STALA_DLUGOSC:
        return [0.0, T], [0.0, T]
    if vl and vl0 and vs + vl < T - 0.05 and vs + vl0 < T0 - 0.05:
        x += [vs, vs + vl]
        y += [vs, vs + vl0]
    return x + [T], y + [T0]


def czas_akcji(i, lt):
    """(czas akcji, długość akcji) ujęcia i w chwili lt ujęcia z prawdziwym nagraniem lektora."""
    x, y = _wezly(i)
    return float(np.interp(lt, x, y)), y[-1]


swiat.CZAS["akcji"] = lambda klucz, s: czas_akcji(KOL.index(klucz), s)[0]  # scena.rs: sekunda reżysera → czas akcji


def czas_ujecia(i, ta):
    """Odwrotność czas_akcji: chwila ujęcia i, w której akcja jest w chwili ta (zdarzenia dźwięku, puenty gagów)."""
    x, y = _wezly(i)
    return float(np.interp(ta, y, x))


def opis_na_osi(klucz, opis):
    """Opis ujęcia dla Studio: sekundy wydarzeń z rozpiski (czas akcji, w tempie lektora — tak liczy kod ujęć) przeliczone
    na oś ujęcia w Studio (prawdziwe nagranie lektora). Reżyser czyta opis obok markerów, które stawia w sekundach Studio
    (3.12: w „puk” opis mówił 7,8 s »knocks«, a na osi pukanie jest w 6,0 s). Przelicza tylko sekundę na początku
    wydarzenia („· 4,9 s »knocks«: …”), nie długości ani sekund markerów w nawiasach."""
    import re
    if klucz not in KOL:
        return opis
    i = KOL.index(klucz)
    return re.sub(r"(^|· )(\d+),(\d) s(?= )",
                  lambda m: m.group(1) + f"{czas_ujecia(i, float(m.group(2) + '.' + m.group(3))):.1f}".replace(".", ",") + " s", opis)


BEZ_NAPISU = set()  # tekst jest w kadrze (tabliczki z podziękowaniem)

# Skróty ujęć (akt 0: zapowiedź i hak, szkic D; reżyser 18.11.2026: „na początku mini spoiler 5 s, co będzie w filmie (najlepsze
# akcje)”). Ujęcie z tego słownika rysuje inne ujęcie filmu od chwili `od` (sekundy od jego początku), ze stanem świata z jego
# miejsca w filmie i z jego długością (kamera i zdarzenia liczą się tak jak w oryginale) — to skrót, a nie nowa scena.
# Trzeci element: długość, z jaką liczy się oryginał, gdy ujęcie skraca samo siebie (teatr: od 1 s, za kurtyną zapala się
# lampa, szyld „SON OF THE SUN” widać, gdy kurtyna się rozsunie, bracia wysuwają się na polanę, kamera dojeżdża do 5 s).
# 4.12: chwile `od` w sekundach osi oryginału (czas akcji = oś, render.SZKIC_CZAS)
# Buffett (8.12.2026): chwile `od` liczone z rozpiski (ujecia_a.sl, po_kw) — szczyt akcji albo gag oryginału trafia w skrót
# także wtedy, gdy nagranie lektora przesunie słowa.
_sl, _po = ujecia_a.sl, ujecia_a.po_kw
WYCINEK = {"zap_dom": ("najbogatszy_b", _sl("najbogatszy_b", "richest") + 0.15),  # rezydencje rosną wokół małego domu
           "zap_pies": ("gazeciarz", _po("gazeciarz", 0.45)),  # pies goni rower
           "zap_katapulta": ("odrzucony", _sl("odrzucony", "rejected") - 0.05),  # krzesło wystrzeliwuje studenta
           "zap_dluto": ("dluto", _sl("dluto", "chiseled") + 0.25),  # dłuto, iskry
           "zap_hak": ("przejecie", _sl("przejecie", "fired") + 0.1),  # hak ściąga prezesa
           "zap_beczka": ("beczka", _sl("beczka", "invested") + 0.3),  # Warren biegnie z wiadrem
           "zap_grizzly": ("grizzly", _sl("grizzly", "mrs") + 0.3),  # niedźwiedź ucieka z ringu
           "zap_flipper": ("flipper", _po("flipper", 0.35)),  # kulka w misce z pianą
           "zap_czekoladki": ("czekoladki", _po("czekoladki", 0.3)),  # czekoladki znikają w ustach
           "zap_kula": ("zbocze", _sl("zbocze", "really") + 0.3)}  # śnieżka toczy się i rośnie
# Gemini 3.12 („zapowiedź wygląda jak test”): skróty pokazują szczyt akcji albo gag przerobionych ujęć (maska i rogi, łyk
# z dzbana — THWACK, złoto w oknie, sanie z gospodarzem, łódź odpływa, nurek w komin, SLAP, wielkie ucho, płonący kozioł,
# ROAAAR) i wchodzą błyskiem.
# Kurtyna startu (reżyser 18.11.2026: „po spoilerze na końcu ściemnienie i kurtyna startu z pierwszym ujęciem”): ujęcie
# zaczyna się zasuniętą kurtyną bez tytułu, która się rozsuwa (zapowiedź kończy się ściemnieniem — koniec swojej sceny).
KURTYNA_START = {"tytul"}

# ---- przejścia między ujęciami (wzór: „Pierwszy cesarz” render.py; reżyser 15.11: kurtyna między aktami, ściemnienie przy
# zmianie miejsca, Podręcznik „Rytm” 7) — nachodzą na pauzę po kwestii i na początek następnego ujęcia, film nie rośnie ----
GRANICE = []  # na ujęcie: akt, tytuł aktu, czy pierwsze/ostatnie w scenie i w akcie (kolejność jak w dane.ujecia())
for _n, _tyt, _o, _sceny in AKTY:
    for _si, (_st, _pl, _beaty) in enumerate(_sceny):
        _shots = [_x for _b, _sh in _beaty for _x in _sh]
        for _ui in range(len(_shots)):
            GRANICE.append(dict(akt=_n, tytul=_tyt, pierwsze_sceny=_ui == 0, ostatnie_sceny=_ui == len(_shots) - 1,
                                pierwsze_aktu=_si == 0 and _ui == 0, ostatnie_aktu=_si == len(_sceny) - 1 and _ui == len(_shots) - 1))
assert len(GRANICE) == len(UJ)
BUDUJ |= {KOL[_i] for _i, _g in enumerate(GRANICE) if _g["pierwsze_sceny"]}
# Ta sama dekoracja co w poprzednim ujęciu (to samo miejsce, czas leci dalej): bez gaśnięcia i bez budowy od zera, zwykłe cięcie.
# Przegląd 19.11 („ujęcie po ujęciu zbytnio nie kontynuowało poprzedniego”): pole pod Waldo po śmiechu Darby'ego, rzeka po
# Dexfield, nocna droga po odejściu W.D., Kansas po jeździe z Boydem budowały się od pustego płótna jak nowa historia.
# 4.12.2026: zbiór z zapisu ciągłości w rozpisce (dane.CIAGLOSC_UJEC, rodzaj „ciąg”), nie z ręcznej listy.
CIAGLOSC = {_k for _k, _z in dane.CIAGLOSC_UJEC.items() if _z[0] == "ciąg"}
BUDUJ -= CIAGLOSC
# Kurtyna startu rozsuwa się na gotowy pokój z całą rodziną (Gemini 3.12: „pokój składa się powoli”; reżyser 4.12: na początku
# ujęcia akcja już trwa) — bez budowy dekoracji za kurtyną.
BUDUJ -= KURTYNA_START
KURTYNA = (1.6, 0.3, 0.35, 0.35)  # Gemini 3.12: kurtyna aktu zasuwa się ostro (0,3 s), nie powoli; tytuł wpada w 0,2 s  # zamykanie 1,5 s przed końcem aktu, trwa 0,8 s; w nowym akcie po 0,25 s otwiera się 0,85 s
CIEMNO = 0.35  # ściemnienie: tyle sekund gaśnie na końcu sceny i tyle zapala się na początku następnej
# Akty bez kurtyny na wejściu (Podręcznik → Rytm, 19.11.2026: „jeden początek”): prolog przechodzi w akt I ściemnieniem, bo
# kurtyna z tytułem aktu po obietnicy wyglądała jak drugi start filmu.
BEZ_KURTYNY = {1, 2, 3, 4}  # Gemini 3.12: plansze aktów co minutę to hamulec i „wyjście” dla widza — akty II–IV bez kurtyny
# Pierwsze ujęcie aktu: twarde cięcie na gotową dekorację (bez gaśnięcia i bez budowy od pustego płótna — Gemini 3.12 o akcie III:
# „od razu twarde cięcie na postać przy kominie zamiast planszy i wolnego startu”).
TWARDE_CIECIE_AKTU = {KOL[_i] for _i, _g in enumerate(GRANICE) if _g["pierwsze_aktu"] and _g["akt"] >= 2}
# Granice scen w aktach II–IV też twardym cięciem (Gemini 3.12, przegląd 4 próbek: „nagle ciemnieje obraz” — akt II 0:07,
# „ciemny ekran przed kolejną sceną” — akt IV 0:16): bez ściemnienia i bez budowy dekoracji od pustego płótna.
TWARDE_CIECIE_AKTU |= {KOL[_i] for _i, _g in enumerate(GRANICE) if _g["pierwsze_sceny"] and _g["akt"] >= 2}
# Akt I tak samo (reżyser 4.12.2026: „scena n zaczyna się na nowo, a nie jest kontynuacją sceny n-1”): między scenami twarde
# cięcie na gotową dekorację, w której akcja już trwa — bez czarnego ekranu i bez budowy od pustego płótna. Jedyny wyjątek to
# skok w czasie po haku („Finland, 1800s”): ściemnienie zostaje, ale wieś zapala się gotowa (ZAPAL_GOTOWE), nie buduje od zera.
ZAPAL_GOTOWE = {"cola"}  # skok w czasie po haku: „Omaha, 1936”
TWARDE_CIECIE_AKTU |= {KOL[_i] for _i, _g in enumerate(GRANICE) if _g["pierwsze_sceny"] and _g["akt"] == 1} - ZAPAL_GOTOWE
BUDUJ -= TWARDE_CIECIE_AKTU | ZAPAL_GOTOWE


# Kurtyny aktów II–VI (szkic E, 28.11): mała tabliczka „Act N”, pod nią pytanie, na które akt odpowiada (Wytyczne 1.26).
# Słowa z Diuny nie wiszą już na kurtynach — padają w historii, kiedy lektor je wyjaśnia (reżyser 28.11: „nic nie wiadomo,
# o co chodzi”).
PYTANIA_AKTOW = {}  # Buffett: film krótszy niż 8 min, akty bez kurtyn (BEZ_KURTYNY) — tabliczek aktów nie ma


def tytul_aktu(n):
    return f"Act {n} · {PYTANIA_AKTOW[n]}"


def _ekran(st, p):
    """Odwzorowanie kadr wzorcowy → ekran na planie p jest liniowe w każdej osi: (x0, kx, y0, ky)."""
    a0, ax, ay = st.cam.screen(0, 0, p), st.cam.screen(1, 0, p), st.cam.screen(0, 1, p)
    return a0[0], ax[0] - a0[0], a0[1], ay[1] - a0[1]


def kurtyna(st, k, tytul=None, kt=0.0, p=0.975):
    """Kurtyna przed sceną w układzie ekranu (kamera jej nie powiększa): k = 0 otwarta, 1 zasunięta; tytuł aktu na
    tabliczce zjeżdża na środek (kt = 0..1)."""
    if k <= 0.001 and kt <= 0.001:
        return
    x0, kx, y0, ky = _ekran(st, p)
    na_swiat = lambda sx, sy: ((sx - x0) / kx, (sy - y0) / ky)
    szer = 700
    for strona in (-1, 1):
        if k <= 0.001:
            break
        przes = (1 - ease(k)) * (szer + 60)
        brzeg = 640 + 30 * strona * -1 + strona * przes
        wx, wy = na_swiat(brzeg, -70)
        st.put(Z.Z0.kurtyna(strona), wx, wy, p, w=szer / kx, anchor=(1.0 if strona < 0 else 0.0, 0.0),
               rot=0.5 * noise(st.t, 300 + strona, 0.6) * (1 - k * 0.5), sx=0.86 + 0.14 * ease(k), blur=0,
               shadow=(8 * strona, 0, 14, 0.45))
    if tytul and kt > 0.001:
        # tytuł aktu jako pytanie (przegląd 18.11.2026): „Act N” na małej tabliczce, pod nią pytanie — jedna tabliczka z całym
        # zdaniem byłaby szersza niż kadr
        akt, _, pytanie = Z.tr(tytul).partition(" · ")
        spad = (1 - back(kt, 1.2)) * 520
        rzedy = [(akt, 40, 74, 268)] + ([(pytanie, 46, 86, 352)] if pytanie else [])
        for n, (txt, size, h, y) in enumerate(rzedy):
            wx, wy = na_swiat(640, y - spad)
            st.put(Z.tag(txt, size), wx, wy, p + 0.002 + 0.001 * n, h=h / ky, anchor=(0.5, 0.5),
                   rot=1.2 * noise(st.t, 333 + n, 0.5), blur=0, shadow=(4, 6, 8, 0.45))


def przejscie(st, i, lt, T):
    """Kurtyna na granicy aktów, ściemnienie na granicy scen w akcie; w pozostałych miejscach cięcie."""
    g = GRANICE[i]
    zam, dl, czekaj, otw = KURTYNA
    if KOL[i] in KURTYNA_START:
        kurtyna(st, 1 - pr_(lt, 0.1, otw))
        return
    if g["ostatnie_aktu"] and i < len(UJ) - 1 and g["akt"] + 1 not in BEZ_KURTYNY:
        kurtyna(st, pr_(lt, T - zam, dl), tytul_aktu(g["akt"] + 1), pr_(lt, T - zam + dl - 0.05, 0.2))
    elif g["pierwsze_aktu"] and i > 0 and g["akt"] not in BEZ_KURTYNY:
        kurtyna(st, 1 - pr_(lt, czekaj, otw), tytul_aktu(g["akt"]), 1 - pr_(lt, 0.0, czekaj + 0.15))
    else:
        if (g["ostatnie_sceny"] or g["ostatnie_aktu"]) and i < len(UJ) - 1 and KOL[i + 1] not in CIAGLOSC | TWARDE_CIECIE_AKTU:
            st.dim *= 1 - ease(pr_(lt, T - CIEMNO, CIEMNO))
        if (g["pierwsze_sceny"] or g["pierwsze_aktu"]) and i > 0 and KOL[i] not in CIAGLOSC | TWARDE_CIECIE_AKTU:
            st.dim *= ease(pr_(lt, 0.0, CIEMNO))


def pr_(t, a, d):
    return min(1.0, max(0.0, (t - a) / d))


def wrap(txt, n=60):
    out, line = [], ""
    for word in txt.split():
        if len(line) + len(word) + 1 > n and line:
            out.append(line)
            line = word
        else:
            line = (line + " " + word).strip()
    return out + [line]


def subtitle(img, txt):
    """Napis jako pasek papieru u dołu kadru — tylko wtedy, gdy lektor mówi."""
    q = papier.Q
    w, h = img.size
    f = ImageFont.truetype(Z.FONT_PL, round(28 * q), index=Z.PL_IDX)
    lines = wrap(txt)
    d = ImageDraw.Draw(img, "RGBA")
    lh = 36 * q
    wd = max(d.textlength(ln, font=f) for ln in lines) + 40 * q
    y1 = h - 20 * q
    y0 = y1 - lh * len(lines) - 14 * q
    d.rounded_rectangle([w / 2 - wd / 2 + 3 * q, y0 + 4 * q, w / 2 + wd / 2 + 3 * q, y1 + 4 * q], 4 * q, fill=(20, 12, 8, 90))
    d.rounded_rectangle([w / 2 - wd / 2, y0, w / 2 + wd / 2, y1], 4 * q, fill=(238, 224, 192, 238))
    for n, ln in enumerate(lines):
        d.text((w / 2, y0 + 8 * q + lh * n + lh / 2 - 2 * q), ln, font=f, fill=(44, 28, 22, 255), anchor="mm")


def ziarno(i):
    """Ziarno losowania (ziarno papieru, drżenie) z klucza ujęcia — klip ujęcia nie zależy od jego miejsca w filmie."""
    return zlib.crc32(KOL[i].encode()) % 1000003


# Rzeczy stawiane wprost w ujęciu (rekwizyt, zawieszka, nitka) czekają, aż dekoracja się zbuduje — tak jak lalki i auta
# (scena.wejscie). Przegląd 19.11: teczka i kapelusz wisiały nad pustym płótnem, zanim wyrosło biurko; karabin, puszka
# i list unosiły się w powietrzu w pierwszej sekundzie budowy.
SCENOGRAFIA = {"niebo", "slonce", "ksiezyc", "chmury", "rampa", "kulisy", "pas", "ciemnosc", "parawan", "wnetrze", "dekoracja",
               "gwiazdy", "teatr_kz", "kaukaz", "gruzja", "petersburg", "sala_balowa", "miczik", "izba", "pustynia", "gory_pasmo",
               "mur_przod", "_niebo_kz", "arrakis_sc", "gimry_sc", "gabinet", "las_bukowy", "kaluga_sc", "pracownia", "snieg",
               "niebo_jp", "przedplan_jp", "zorza_sc", "pokoj_sc", "stol_pokoju", "dom_dzis_sc", "wies_sc", "obora_sc", "chata_sc",
               "izba_jp", "stol_izby", "podworze_sc", "jezioro_sc", "foto_sc", "niebo_myra", "myra_port_sc", "myra_noc_sc",
               "myra_izba_sc", "sobor_sc", "krypta_sc", "dzielona_sc", "dachy_sc", "oboz_sc", "drukarnia_sc", "izba1900_sc", "szkola_sc",
               "radio_sc", "fjeldy_sc", "krag_sc", "wioska_sc", "ulica_dzis_sc", "gavle_sc",
               # Buffett (8.12.2026): dekoracje aktu I (scena.py, sekcja „Warren Buffett”)
               "parkiet_sc", "omaha_sc", "drive_sc", "sklep_sc", "biuro42_sc", "waszyngton_sc", "kuchnia_sc", "zaklad_sc",
               "biuro50_sc", "columbia_sc", "niebo_b", "ksiezyc_b", "slonce_b", "chmury_b", "rampa_b", "okna_swiatla",
               "papiery_deszcz", "para", "plama"}
SAME_WCHODZA = SCENOGRAFIA | {"lalka", "auto", "motocykl", "ciezarowka", "cien", "rise", "przy_lalce", "worek_na_plecach"}  # mają własne wejście / wyrastanie;
# przy_lalce — rzecz noszona przez lalkę od pierwszej klatki (worek na plecach, reżyser 3.12) wchodzi z lalką, nie z budową sceny


def po_budowie(st):
    k = swiat.wejscie(0.9, 0.4)
    if k >= 1.0:
        return

    def wprost():
        f = sys._getframe(2)
        while f is not None and f.f_code.co_name != "uloz":
            if f.f_code.co_name in SAME_WCHODZA:
                return False
            f = f.f_back
        return True
    put0, line0 = st.put, st.line

    def put(spr, x, y, p, *a, **kw):
        if 0.685 <= p < swiat.P.rampa and wprost():
            kw["alpha"] = kw.get("alpha", 1.0) * k
        return put0(spr, x, y, p, *a, **kw)

    def line(pts, p, *a, **kw):
        if 0.685 <= p < swiat.P.rampa and wprost():
            kw["alpha"] = kw.get("alpha", 0.9) * k
        return line0(pts, p, *a, **kw)
    st.put, st.line = put, line


def uloz(t, void=None):
    """Klatka w chwili t filmu, ułożona (wycinki, kamera, światło), jeszcze nie narysowana: (Stage, napis albo None).
    Z niej korzysta render i podgląd na żywo w Studio (na_zywo.py) — wzór: „Pierwszy cesarz” render.uloz."""
    i = next((k for k, s in enumerate(SCENES) if s[0] <= t < s[1]), len(SCENES) - 1)
    a, b, ruch, txt, vs, vl = SCENES[i]
    lt, T = t - a, b - a
    st = Stage(lt, seed=ziarno(i))
    uklad_wb.uk(st, lt)  # układ sceny od pierwszego wycinka: dekoracje i rampa też mają właściciela (Wytyczne 1.32)
    st.void = void
    if KOL[i] in WYCINEK and FNS[swiat.I[WYCINEK[KOL[i]][0]]] is None:  # skrót ujęcia, którego jeszcze nie ma
        st.put(Z.sky(), W / 2, H / 2, 0.14, w=1760, anchor=(0.5, 0.5), shadow=None)
        st.put(Z.tag(f"{ODN[i]} · skrót „{WYCINEK[KOL[i]][0]}” do narysowania"), W / 2, H / 2, 0.8, h=60, anchor=(0.5, 0.5))
    elif KOL[i] in WYCINEK:  # skrót innego ujęcia: oryginał od chwili `od`, jego świat i jego długość
        src, od, *dl = WYCINEK[KOL[i]]
        j = swiat.I[src]
        Tj = dl[0] if dl else SZKIC_CZAS[j][0]  # skrót gra akcję oryginału w jej rytmie (od jak w czas_akcji)
        st = Stage(od + lt, seed=ziarno(j))  # czas sceny jak w oryginale (mruganie, drżenie, kołysanie)
        uklad_wb.uk(st, od + lt)
        st.void = void
        w = swiat.stan(j)
        if src in BUDUJ:
            w.build = od + lt
        swiat.BUDOWA["t"] = w.build
        st.T = Tj
        # Skrót może zmienić w oryginale jedną rzecz tylko dla siebie: funkcja oryginału czyta st.skrot (klucz skrótu), którego
        # w samym oryginale nie ma (reżyser 11.12.2026 o ujęciu 10/86 „zap_kula”: „tylko w tym ujęciu, nie w tym oryginalnym”
        # — kula dwa razy większa, ujecia_b.ZB_SKROT_SKALA).
        st.skrot = KOL[i]
        po_budowie(st)
        FNS[j](st, w, od + lt, Tj)
        if not void:
            przejscie(st, i, lt, T)
            if KOL[i].startswith("zap_") and i > 0:  # Gemini 3.12: zapowiedź „wygląda jak test” — każdy skrót wchodzi błyskiem
                st.dim *= 1.0 + 0.85 * (1 - pr_(lt, 0.0, 0.09))  # flesza, jak montaż zwiastuna (rozjaśnienie, nie ściemnienie)
    elif FNS[i] is None:  # ujęcie jeszcze nie narysowane: pusta scena z kartką
        st.put(Z.sky(), W / 2, H / 2, 0.14, w=1760, anchor=(0.5, 0.5), shadow=None)
        st.put(Z.tag(f"{ODN[i]} · do narysowania"), W / 2, H / 2, 0.8, h=60, anchor=(0.5, 0.5))
    else:
        w = swiat.stan(i)
        if KOL[i] in BUDUJ:
            w.build = lt
        swiat.BUDOWA["t"] = w.build
        ta, Ta = czas_akcji(i, lt)
        st.T = Ta
        po_budowie(st)
        FNS[i](st, w, ta, Ta)
        if not void:
            przejscie(st, i, lt, T)
    if not void:
        st.dim *= min(1.0, t / 0.2, max(0.0, (DUR - 0.05 - t) / 0.25))  # Gemini: twarde domknięcie, bez długiego wygaszania  # film wchodzi z czerni (szybko: zapowiedź) i w nią wychodzi
    return st, (txt if NAPISY and txt and KOL[i] not in BEZ_NAPISU and vs <= lt < min(T - 0.05, vs + vl + 0.35) else None)


def frame(t, void=None):
    t = float(t)  # czas z numpy (np. scripts/kontrola_ujec.py) dawał promień rozmycia jako tablicę i wywracał PIL
    st, napis = uloz(t, void)
    if void:  # kontrola „końca świata”: surowe płótno, nienarysowane miejsca zostają w barwie pustki
        return st.render(post=False)
    img = st.render()
    if napis:
        subtitle(img, napis)
    return img


def arkusz(only=None, out=None, cols=4, tw=320):
    """Arkusz klatek: kilka chwil każdego ujęcia (początek, środek, koniec)."""
    rows = [i for i in range(len(SCENES)) if not only or i + 1 in only]
    th = tw * 9 // 16
    sheet = Image.new("RGB", (tw * cols, th * len(rows)))
    for r, i in enumerate(rows):
        a, b = SCENES[i][:2]
        for c in range(cols):
            f = 0.03 + 0.94 * c / (cols - 1)
            t = a + (b - a) * f
            im = frame(t).resize((tw, th), Image.LANCZOS)
            ImageDraw.Draw(im).text((5, 3), f"{i + 1} {ODN[i]} {KOL[i]} · {t - a:.1f} s", fill=(255, 255, 0))
            sheet.paste(im, (c * tw, r * th))
    out = out or HERE / "arkusz.png"
    sheet.save(out)
    return out


def _pustka(i):
    """Ile pikseli pustki (nienarysowanego płótna) ma najgorsza klatka ujęcia i; sprawdzana co 4. klatka."""
    from papier import VOID
    a, b = SCENES[i][:2]
    worst, when = 0, a
    for f in range(0, int((b - a) * FPS), 4):
        arr = np.asarray(frame(a + f / FPS, void=VOID)).astype(np.int16)
        n = int(((arr[..., 0] > 250) & (arr[..., 1] < 6) & (arr[..., 2] > 250)).sum())
        if n > worst:
            worst, when = n, a + f / FPS
    return i, worst, when


def _klip(arg):
    """Renderuje jedno ujęcie do pliku mp4 (klatki zaokrąglone w górę, żeby klip pokrył ujęcie na osi)."""
    import subprocess
    i, out = arg
    a, b = SCENES[i][:2]
    n = klatki_ujecia(i)
    if FILM:  # klatki na wspólnej siatce czasu filmu (klatka k filmu = k / FPS)
        a = math.floor(a * FPS + 0.5) / FPS
    ow, oh = int(round(W * papier.Q)), int(round(H * papier.Q))
    part = out.with_name(out.stem + ".part.mp4")  # plik niedokończony nie wygląda na gotowy po przerwaniu
    proc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{ow}x{oh}",
                             "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", CRF, "-preset", PRESET, "-pix_fmt", "yuv420p",
                             str(part)],
                            stdin=subprocess.PIPE)
    for f in range(n):
        proc.stdin.write(frame(min(a + f / FPS, b - 1e-3)).tobytes())
    proc.stdin.close()
    if proc.wait():
        raise SystemExit(f"ffmpeg: {out}")
    os.replace(part, out)
    return i, n


def rozgrzej(ktore=None):
    """Buduje wycinki w procesie głównym, zanim powstaną procesy robocze — po rozwidleniu dzielą one tę samą pamięć.
    Bez tego każdy proces ładował własny komplet wycinków i komputer z 8 GB RAM wchodził w pamięć wymiany (10.11.2026)."""
    for i, (a, b, *_) in enumerate(SCENES):
        if FNS[i] is None or (ktore and i not in ktore):
            continue
        for f in (0.5, 0.93):
            FNS[i](Stage(a, seed=i), swiat.stan(i), SZKIC_CZAS[i][0] * f, SZKIC_CZAS[i][0])  # samo ułożenie sceny tworzy wycinki
    for n in range(10):
        Z.flame(n)


PROCESY = int(os.environ.get("PROCESY", "1"))  # 8 GB RAM i inne otwarte programy: kilka procesów naraz tylko się dławi


def rownolegle(fn, args, procs=None):
    """Jeden proces po kolei (domyślnie) albo kilka z rozwidlenia (PROCESY=3 na maszynie z wolną pamięcią)."""
    procs = procs or PROCESY
    if procs <= 1:
        for a in args:
            yield fn(a)
        return
    import multiprocessing as mp
    # macOS/Linux: rozwidlenie (wspólna pamięć wycinków); Windows nie ma fork — każdy proces wczytuje wycinki sam
    ctx = mp.get_context("fork" if "fork" in mp.get_all_start_methods() else "spawn")
    with ctx.Pool(procs, maxtasksperchild=6) as pool:
        yield from pool.imap_unordered(fn, args)


def klipy(out, only=None, procs=None):
    """Klipy ujęć (numery od 1) do katalogu out; zwraca {indeks: (plik, klatki)}."""
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    # skróty ujęć (WYCINEK: zapowiedź, tytuł) nie mają własnej funkcji, ale rysują się z oryginału — też idą do klipów
    idx = [i for i in range(len(SCENES)) if (FNS[i] is not None or KOL[i] in WYCINEK) and (not only or i + 1 in only)]
    if (procs or PROCESY) > 1 and sys.platform != "win32":
        rozgrzej(set(idx))
    idx = [i for i in idx if not (out / f"{ODN[i]}.mp4").exists() or os.environ.get("NADPISZ") == "1"]  # wznowienie: gotowe zostają
    done = {}
    for i, n in rownolegle(_klip, [(i, out / f"{ODN[i]}.mp4") for i in idx], procs):
        done[i] = (out / f"{ODN[i]}.mp4", n)
        print(f"{ODN[i]} {KOL[i]}: {n} klatek", flush=True)
    return done


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "arkusz"
    only = ({int(x) for x in sys.argv[2].split(",")} if cmd != "klatka" and len(sys.argv) > 2 and sys.argv[2][0].isdigit()
            else None)  # przy „klatka” drugi argument to czas, nie numery ujęć
    if cmd == "klatka":
        frame(float(sys.argv[2])).save(sys.argv[3] if len(sys.argv) > 3 else str(HERE / "klatka.png"))
    elif cmd == "kontrola":
        idx = [i for i in range(len(SCENES)) if FNS[i] is not None and (not only or i + 1 in only)]
        if PROCESY > 1:
            rozgrzej(set(idx))
        bad = 0
        for i, n, when in sorted(rownolegle(_pustka, idx)):
            bad += n > 0
            print(f"{ODN[i]} {KOL[i]}: {'OK' if n == 0 else f'PUSTKA {n} px w {when - SCENES[i][0]:.2f} s'}")
        sys.exit(1 if bad else 0)
    elif cmd == "klipy":
        klipy(sys.argv[-1], only)
    else:
        print(arkusz(only, sys.argv[3] if len(sys.argv) > 3 else None))
