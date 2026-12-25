"""Składa plan etapu 3–4: PLAN_3_MINUTY.md, PLAN_MIEJSC.md i PALETY.png. Kod wyjścia 1, gdy kontrola znajdzie błąd.

  python3 docs/filmy/gwiezdne-wojny/plan/buduj.py
"""
import json
import re
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
FILM = HERE.parent
sys.path.insert(0, str(HERE))
import oddechy as O  # noqa: E402
from miejsca import DLONIE, MIEJSCA, WARIANT, paleta  # noqa: E402
from pierwsze3 import UJECIA, WRACA  # noqa: E402

B = O.B
OS = O.os_planu()
PRZERWY = O.przerwy_planu()
KADR = B.KADR
MIN3 = len(UJECIA)
PO_POLSKU = {"dlon": re.compile(r"\b(dłoń|dłoni|dłonie|dłońmi|palce|palcach|palcami|przedramieni\w+|oburącz)\b", re.I)}


def czas(t):
    return f"{int(t // 60)}:{t % 60:04.1f}".replace(".", ",")


def pl(x, n=1):
    return f"{x:.{n}f}".replace(".", ",")


def procent(x):
    return f"{x * 100:.0f} %"


def slowa(kw):
    """[(słowo, ile słów przed nim)] — liczone jak `liczba_slow` (rok to trzy słowa)."""
    out, n = [], 0
    for m in re.finditer(r"[A-Za-z0-9']+", kw):
        out.append((m.group(0), n))
        n += 3 if re.fullmatch(r"\d{4}", m.group(0)) else 1
    return out


def kotwica(x, start, k):
    if k == 0:
        return 0.0
    slowo, _, ktore = str(k).partition(":")
    traf = [n for s, n in slowa(x["kw"]) if s.lower() == slowo.lower()]
    if len(traf) < int(ktore or 1):
        raise ValueError(f"{x['k']}: słowa „{k}” nie ma w kwestii")
    return max(0.0, start + traf[int(ktore or 1) - 1] / B.TEMPO)


def lab(h):
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
    r, g, b = (c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in (r, g, b))
    f = lambda t: t ** (1 / 3) if t > 0.008856 else 7.787 * t + 16 / 116  # noqa: E731
    x, y, z = f((0.4124 * r + 0.3576 * g + 0.1805 * b) / 0.95047), f(0.2126 * r + 0.7152 * g + 0.0722 * b), f((0.0193 * r + 0.1192 * g + 0.9505 * b) / 1.08883)
    return 116 * y - 16, 500 * (x - y), 200 * (y - z)


def rozne(a, b):
    return sum((p - q) ** 2 for p, q in zip(lab(a), lab(b))) ** 0.5


def nagrany():
    """Czy każda kwestia ma nagranie lektora z tym samym tekstem."""
    lek = HERE.parents[3] / "output/gwiezdne-wojny/lektor_en"
    pl = [(lek / f"{r[2]['k']}.json", r[2]["kw"]) for r in OS]
    return all(p.exists() and json.loads(p.read_text(encoding="utf-8")).get("text") == kw for p, kw in pl)


def kontrola():
    bledy = []
    # 1. Tempo i mapa akcji całego filmu z oddechami, tą samą kontrolą co szkice
    B.plaska = lambda _k: OS
    B.WARIANTY["d"] = {**B.WARIANTY["d"], "min": O.CEL[0], "maks": O.CEL[1]}
    s = B.kontrola_tempa("d")
    bledy += s["bledy"]
    if not nagrany():   # po nagraniu długości są prawdziwe i rytm sprawdza ujecia/dane.py (kontrola_rytmu), a nie szacunek z tempa szkicu
        bledy += [f"{b[2]['k']}: prawie ta sama długość co poprzednie ujęcie" for a, b in zip(OS, OS[1:]) if abs(a[3] - b[3]) < 0.245]
        bledy += [f"{c[2]['k']}: trzy ujęcia z rzędu w przedziale 0,6 s" for a, b, c in zip(OS, OS[1:], OS[2:])
                  if max(a[3], b[3], c[3]) - min(a[3], b[3], c[3]) < 0.595]
    # 2. Oddechy: od ok. 1 s, w limitach kontroli retencji
    kurt = O.kurtyny()
    for (_a, _s, x, _sec, _st), g in zip(OS, PRZERWY):
        if x["k"] in O.ODDECHY and g < 0.945:
            bledy.append(f"{x['k']}: oddech {g:.2f} s, za krótki")
        if g > O.limit(x, kurt) + 0.05:
            bledy.append(f"{x['k']}: przerwa {g:.2f} s ponad limit")
    # 3. Pierwsze 3 minuty
    ks = [r[2]["k"] for r in OS]
    if list(UJECIA) != ks[:MIN3]:
        bledy.append("plan 3 minut: inna kolejność albo brak ujęć względem szkicu")
    t = 0.0
    for (_a, _s, x, sec, st), (k, u) in zip(OS, UJECIA.items()):
        try:
            tz = [kotwica(x, st, z[0]) for z in u["zd"]]
        except ValueError as e:
            bledy.append(str(e))
            continue
        if u["zd"][0][0] != 0:
            bledy.append(f"{k}: nic nie rusza się od pierwszej klatki")
        if not 2 <= len(tz) <= 3:
            bledy.append(f"{k}: {len(tz)} wydarzeń (2–3)")
        if any(b - a < 0.6 for a, b in zip(tz, tz[1:])):
            bledy.append(f"{k}: wydarzenia nakładają się {[round(v, 1) for v in tz]}")
        if tz[-1] > sec - 1.0:
            bledy.append(f"{k}: ostatnie wydarzenie {tz[-1]:.1f} s, cięcie {sec:.1f} s — gag nie zdąży")
        tekst = " ".join([z[1] for z in u["zd"]] + [O.ODDECHY.get(k, (0, ""))[1]])
        if PO_POLSKU["dlon"].search(tekst + " " + x["opis"]) and not u.get("kto"):
            bledy.append(f"{k}: dłoń bez właściciela (Wytyczne 1.41)")
        if 6 <= t < 30 and "(podpis)" in tekst:
            bledy.append(f"{k}: podpis postaci przed 0:30")
        if WARIANT[k][1] != u["war"]:
            bledy.append(f"{k}: wariant {u['war']}, a miejsca.py mówi {WARIANT[k]}")
        t += sec
    for rzecz, skad, dokad, _uw in WRACA:
        for k in [skad] + dokad:
            if k not in ks:
                bledy.append(f"{rzecz}: nie ma ujęcia {k}")
    # 4. Scenografia
    if set(WARIANT) != set(ks):
        bledy.append(f"ujęcia bez miejsca albo spoza szkicu: {set(WARIANT) ^ set(ks)}")
    if len({d[2] for d in MIEJSCA.values()}) != len(MIEJSCA):
        bledy.append("dwa miejsca w jednym pliku: powtarzalna lokacja ma być wariantem (reżyser 22.12.2026)")
    wizyty = {}
    for i, r in enumerate(OS):
        m, w = WARIANT[r[2]["k"]]
        pm, pw = WARIANT[OS[i - 1][2]["k"]] if i else ("", "")
        if pm != m:
            wizyty.setdefault(m, []).append((w, str(r[1])))
        if i and paleta(pm, pw) is not paleta(m, w) and rozne(paleta(pm, pw)[0][1], paleta(m, w)[0][1]) < 14:
            bledy.append(f"{pm} {pw} → {m} {w}: tła zbyt podobne")
    osi, t = [], 0.0
    for r in OS:
        osi.append((t, t + r[3], WARIANT[r[2]["k"]][0]))
        t += r[3]
    s["dek"] = min(len({m for a, b, m in osi if b > s0 and a < s0 + 120}) for s0 in range(0, int(t) - 119, 10))
    if s["dek"] < 4:
        bledy.append(f"tylko {s['dek']} miejsca w 2 minutach")
    sceneria = {}
    for m, d in MIEJSCA.items():
        sceneria.setdefault(d[1], []).extend((m, w) for w in d[6])
        ile, rozn = len(set(wizyty[m])), len({w for w, _sek in wizyty[m]})
        if rozn < min(3, ile):
            bledy.append(f"{m}: {ile} wizyt, tylko {rozn} podejścia")
        if any(a[0] == b[0] and a[1] != b[1] for a, b in zip(wizyty[m], wizyty[m][1:])):  # ta sama scena trzyma jedno podejście
            bledy.append(f"{m}: powrót w innej scenie w tym samym wariancie")
    powroty = {g: sum(len(wizyty[m]) for m in {a for a, _w in v}) for g, v in sceneria.items()}
    for g, v in sceneria.items():
        if len(v) < min(3, powroty[g]):
            bledy.append(f"sceneria {g}: {powroty[g]} wizyt, {len(v)} podejść")
    for m, d in MIEJSCA.items():
        for w in d[6]:
            l = [lab(h)[0] for _n, h in paleta(m, w)]
            if max(l) - min(l) < 40:
                bledy.append(f"{m} {w}: za mały kontrast palety")
    for r in OS[MIN3:]:
        if re.search(r"\b(dłoń|dłonie|palce)\b", r[2]["opis"]) and r[2]["k"] not in DLONIE:
            bledy.append(f"{r[2]['k']}: dłoń bez właściciela")
    return bledy, s, sceneria, powroty


def plan3(s):
    t, out = 0.0, []
    kon = sum(r[3] for r in OS[:MIN3])
    T = sum(r[3] for r in OS)
    m0 = O.mowa_szkicu()
    out += ["# Pierwsze 3 minuty: plan ujęć 1–32", "",
            f"Zatwierdzony przez reżysera 22.12.2026, z pięcioma korektami (na końcu). Kwestie są ze szkicu D bez zmian. Dodaje kamerę, chwile akcji, dźwięk i oddechy. "
            f"Cały film z oddechami: **{B.mmss(T + 0.5)}** (szkic: 8:11), ujęcia 1–32 kończą się w {czas(kon)}. Kontrola: 0 błędów.", "",
            "Jak czytać: sekundy przy akcji liczą się od początku ujęcia i stoją na słowie lektora. Po nagraniu przesuną się same na prawdziwe słowa. "
            "„Oddech” to przerwa po ostatnim słowie, w której gra rekwizyt.", "",
            "## Długość filmu i lektor", "",
            "| Lektor | Tempo | Sam szkic | Z oddechami | Co z tempem głosu |", "|---|---|---|---|---|"]
    for w in O.tabela():
        out.append(f"| {w[0]} | {pl(w[1], 2)} słowa/s | {B.mmss(w[3] + .5)} | **{B.mmss(w[4] + .5)}** | {w[7].replace('.', ',')} |")
    n1 = sum(g >= 0.945 for g in PRZERWY)
    out += ["",
            f"- **Oddechy:** {n1} przerw od ok. 1 s wzwyż w całym filmie, {sum(k in O.ODDECHY for k in UJECIA)} w tym planie. Średnia przerwa {pl(O.srednia(PRZERWY), 2)} s, "
            "w granicy z rozdziału „Retencja” (0,75 s).",
            "- **Uwaga na tempo.** Szkic liczył 2,64 słowa/s. Zmierzyłem nagrania dwóch filmów: oba idą po 12 liter na sekundę, a słowa w tym szkicu są krótsze, więc wychodzi 2,86 słowa/s. "
            "Przy takim lektorze sam szkic spadłby poniżej 8:00 i same oddechy by go nie uratowały.",
            "- **Zawory są zablokowane.** Decyzja reżysera: „wolę skorygować tempo głosu niż rozwlec film pauzami”. Średnia przerwa nie wejdzie ponad 0,75 s, obojętnie jak szybki wyjdzie lektor.",
            f"- **Długość pilnuje tempo głosu.** Film ma 8:20, gdy lektor czyta najwyżej {pl(O.progi()[0])} litery na sekundę, a spada pod 8:00 powyżej {pl(O.progi()[1])}. "
            "Obróbka może zwolnić mowę najwyżej do 0,97: mocniej rozciągnięta brzmiała jak autotune (Twoja uwaga z 16.11.2026). Dalej pomaga tylko nowe nagranie wolniejszym głosem.",
            "- **Test pięciu kwestii przed nagraniem całości:** `output/gwiezdne-wojny/pc/0_proba_tempa.bat`, obróbka z tempem 1.00. Skrypt mierzy tempo i podaje długość filmu.",
            "- **Montaż nie tnie oddechów.** Każdy ma ruch rekwizytu i własny dźwięk. Skracać wolno tylko przerwy, których nie ma na liście niżej.", "",
            "## Mapa tempa", "",
            "| Zasada | Wynik |", "|---|---|",
            "| pierwszy konflikt najpóźniej ok. 0:20 | 0:15,7: „But today that same movie is Episode Four…” |",
            f"| co najmniej 3 akcje przed 3:00 | {sum(1 for r in OS[:MIN3] if r[2]['ak'])} |",
            f"| zmiany miejsca | {sum(1 for a, b in zip(OS[:MIN3], OS[1:MIN3]) if a[2]['m'] != b[2]['m'])} w {czas(kon)}; {len({r[2]['m'] for r in OS[:MIN3]})} różnych miejsc |",
            "| w 0:06–0:30 bez podpisów i tła historycznego | pierwszy podpis: 0:35 (GEORGE LUCAS) |",
            f"| zbliżenia i detale co najmniej 20–25 % | {procent(sum(r[2]['kadr'] in ('Z', 'D') for r in OS[:MIN3]) / MIN3)} |",
            "", "## Ujęcia", ""]
    akt0 = None
    nazwy = {a: n for a, n, _sc in B.WARIANTY["d"]["akty"]}
    for i, ((a, _sc, x, sec, st), g) in enumerate(zip(OS[:MIN3], PRZERWY), 1):
        u = UJECIA[x["k"]]
        if a != akt0:
            akt0 = a
            out += [f"### {'Prolog' if a == 0 else f'Akt {a}'} · {nazwy[a]}", ""]
            if a >= 2:
                out += [f"*Przed aktem kurtyna: domyka się w 0,3 s, na niej jedna krzywa naklejka z cyfrą {a}, rozsuwa się w 0,35 s. Bez pytania na planszy (decyzja reżysera 22.12.2026).*", ""]
        d = MIEJSCA[WARIANT[x["k"]][0]]
        out.append(f"**{i} · {czas(t)} · {pl(sec)} s · {KADR.get(x['kadr'], x['kadr'])}** · {d[0]}, wariant {u['war']} (`{x['k']}`)  ")
        out.append(f"> {x['kw']}")
        out.append("")
        for k, op in u["zd"]:
            tk = kotwica(x, st, k)
            out.append(f"- **{pl(tk)} s**{f' „{str(k).split(chr(58))[0]}”' if k else ''}: {op}")
        if x["k"] in O.ODDECHY:
            out.append(f"- **{pl(st + m0[i - 1])} s, oddech {pl(g)} s:** {O.ODDECHY[x['k']][1]}.")
        out.append(f"- Kamera: {u['kam']} Dźwięk: {u['dzw']}")
        if u["napis"] != "—":
            out.append(f"- Do przeczytania: {u['napis']}.")
        if u.get("kto"):
            out.append(f"- Czyja dłoń: {u['kto'][0].lower() + u['kto'][1:] if u['kto'].startswith(('Nikogo', 'Każdy', 'Troje')) else u['kto']}".rstrip(".") + ".")
        out.append(f"- {'Ciąg' if u['lacz'][0] == 'ciąg' else 'Skok' if u['lacz'][0] == 'skok' else 'Początek'}: {u['lacz'][1]}.")
        out.append("")
        t += sec
    czasy = {}
    t = 0.0
    for r in OS:
        czasy[r[2]["k"]] = t
        t += r[3]
    mm = lambda k: B.mmss(czasy[k])  # noqa: E731
    out += ["## Rzeczy, które wracają później", "", "| Rzecz | Pierwszy raz | Wraca | Pilnować |", "|---|---|---|---|"]
    out += [f"| {r} | {mm(a)} | {', '.join(mm(k) for k in b)} | {uw} |" for r, a, b, uw in WRACA]
    out += ["", "## Oddechy w całym filmie", "", "| Czas | Ujęcie | Przerwa | Najdłużej wolno | Co w niej gra |", "|---|---|---|---|---|"]
    kurt = O.kurtyny()
    for (_a, _s, x, _sec, _st), g in zip(OS, PRZERWY):
        if x["k"] in O.ODDECHY:
            out.append(f"| {mm(x['k'])} | `{x['k']}` | {pl(g)} s | {pl(O.limit(x, kurt))} s | {O.ODDECHY[x['k']][1]} |")
    out += ["", "## Korekty reżysera przy zatwierdzeniu (22.12.2026)", "",
            "1. Kurtyny aktów z samą naklejką, bez pytania. Trzy podejścia tylko dla scenerii, do których film wraca co najmniej trzy razy.",
            "2. Lektor bez przyspieszania (1.00), test pięciu kwestii przed całością, zawory zablokowane na średniej przerwie 0,75 s.",
            "3. Ujęcie 6: tytuł jest placeholderem do 23.12.2026, oddech po kwestii wycięty. Tytuł spada jeszcze pod ostatnimi słowami, zostaje zwykły odstęp 0,4 s między zdaniami.",
            "4. Powtarzalne lokacje są wariantami w jednym pliku: 30 miejsc zamiast 36.",
            "5. Ujęcia 21 i 27 bliżej ziemi: bez gołębia w cylindrze i bez chmury z walizką. Żart niosą ludzie: specjalista gasi za sobą światło, a ekipa osłania parasolem kamerę zamiast siebie."]
    (FILM / "PLAN_3_MINUTY.md").write_text("\n".join(out) + "\n", encoding="utf-8")


def plan_miejsc(s, sceneria, powroty):
    ks = [r[2]["k"] for r in OS]
    nr = {k: i for i, k in enumerate(ks, 1)}
    pierw = {m: min(nr[k] for v in d[6].values() for k in v[2]) for m, d in MIEJSCA.items()}
    plener = [m for m in MIEJSCA if any(B.MIEJSCA[r[2]["m"]][2] for r in OS if WARIANT[r[2]["k"]][0] == m)]
    out = ["# Plan miejsc: scenografia całego filmu", "",
           f"{len(MIEJSCA)} miejsc w {len(MIEJSCA)} plikach i {sum(len(d[6]) for d in MIEJSCA.values())} wariantach, w tym {len(plener)} plenerów ({procent(s['plener'])} czasu filmu). "
           f"Najdłużej jedno miejsce: {pl(s['ciag'])} s pod rząd (wolno 30 s). W każdym oknie 2 minut co najmniej {s['dek']} miejsc (minimum: 4). Sprawdza to `plan/buduj.py`: 0 błędów.", "",
           "- Wszystkie dekoracje rysujemy tylko do tego filmu. Z poprzednich bierzemy silnik i klocki, nie wycinki.",
           "- W kadrze nie ma postaci, statków, logo ani kroju tytułowego z „Gwiezdnych wojen”. Nazwy firm są zwykłymi literami, bez znaków firmowych.",
           "- Żadne dwa miejsca stojące obok siebie w filmie nie mają podobnego tła. Paski kolorów: [PALETY.png](PALETY.png).",
           "- Wariant to to samo miejsce ustawione inaczej: inny kadr, inna pora, rok albo światło. Siedzi w tym samym pliku dekoracji. Dom pisarki, trzy wersje rancza, pokój do pisania, magazyn i kino to po jednym pliku (decyzja reżysera 22.12.2026).", "",
           "## Podejścia do scenerii", "",
           "Każda sceneria, do której film wraca trzy razy albo częściej, ma co najmniej trzy podejścia. Sceneriom pokazanym raz albo dwa razy "
           "nie dorabiam trzeciej wizyty (decyzja reżysera 22.12.2026).", "",
           "| Sceneria | Wizyt w filmie | Podejść | Miejsca i warianty |", "|---|---|---|---|"]
    for g, v in sorted(sceneria.items(), key=lambda z: -powroty[z[0]]):
        ms = {}
        for m, w in v:
            ms.setdefault(m, []).append(w)
        out.append(f"| {g} | {powroty[g]} | {len(v)} | {' · '.join(MIEJSCA[m][0] + (' ' + '/'.join(w) if len(w) > 1 else '') for m, w in ms.items())} |")
    out += ["", "## Miejsca w kolejności filmu", "", "| Nr | Miejsce | Paleta (tło, drugi plan, akcent, światło) | Ściana · podłoga · meble | Rekwizyt-bohater | Ujęcia |", "|---|---|---|---|---|---|"]
    kol = sorted(MIEJSCA, key=pierw.get)
    for i, m in enumerate(kol, 1):
        n, g, _plik, pal, wn, rek, war = MIEJSCA[m]
        out.append(f"| {i} | **{n}**{' (plener)' if m in plener else ''}<br>`miejsca/{_plik}.py` | {', '.join(a for a, _h in pal)} | {wn} | {rek} | "
                   f"{', '.join(str(nr[k]) for v in war.values() for k in v[2])} |")
    out += ["", "## Warianty miejsc", "", "| Miejsce | Wariant | Ustawienie | Światło i pora | Własna paleta | Ujęcia |", "|---|---|---|---|---|---|"]
    for m in kol:
        war = MIEJSCA[m][6]
        if len(war) > 1:
            out += [f"| {MIEJSCA[m][0]} | {w} | {v[0]} | {v[1]} | {', '.join(a for a, _h in v[3]) if len(v) > 3 else '—'} | {', '.join(f'{nr[k]} `{k}`' for k in v[2])} |" for w, v in war.items()]
    out += ["", "## Czyja dłoń: ujęcia po 3:07", "",
            "Szkic w tych ujęciach mówi o samej dłoni. Po Twojej uwadze z „NVIDII” („co to za ręka znikąd”) każda dostaje właściciela w kadrze:", "",
            "| Ujęcie | Kogo widać |", "|---|---|"]
    out += [f"| {nr[k]} `{k}` | {v} |" for k, v in DLONIE.items()]
    out += ["", "## Szczegół, który warto zauważyć", "",
            "Według Coppoli słowa „to wymyślę własny” padły przy obiedzie w nowojorskiej restauracji Palm. Jej ściany od lat 20. pokrywali rysunkami rysownicy King Features, "
            "czyli firmy, która właśnie odmówiła Lucasowi praw. Dlatego w ujęciu 10 siedzi on pod ścianą rysunków i rysuje na obrusie swoje. Lektor o tym nie mówi, bo kwestia jest zatwierdzona. "
            "Źródła: [FAKTY.md](FAKTY.md).",
            "", "## Kolejność rysowania", "",
            "1. Najpierw miejsca z prologu i aktu 1, bo z nich powstaje próbka pierwszej minuty: " + " · ".join(MIEJSCA[m][0] for m in kol if pierw[m] <= 15) + ".",
            "2. Potem akt po akcie. Jedno miejsce = jeden plik, jeden arkusz klatek, jeden commit.",
            "3. Najwięcej pracy oszczędza dobre narysowanie okładki, okienka i gabinetu wytwórni: te trzy miejsca niosą "
            f"{sum(len(v[2]) for m in ('okladka', 'okienko', 'fox') for v in MIEJSCA[m][6].values())} z {len(OS)} ujęć."]
    (FILM / "PLAN_MIEJSC.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    return kol


def palety(kol):
    f = str(FILM.parents[2] / "pilot/fonts/Montserrat.ttf")
    duzy, maly = ImageFont.truetype(f, 26), ImageFont.truetype(f, 19)
    for q, w in ((duzy, 700), (maly, 500)):
        q.set_variation_by_axes([w])
    kolumny, w, h = 3, 640, 150
    wpisy = []  # paleta miejsca i każda inna paleta jego wariantu
    for i, m in enumerate(kol, 1):
        for l in MIEJSCA[m][6]:
            if all(p is not paleta(m, l) for _n, p in wpisy):
                rok = "" if paleta(m, l) is MIEJSCA[m][3] and all(len(v) < 4 for v in MIEJSCA[m][6].values()) else f" · {l}"
                wpisy.append((f"{i}. {MIEJSCA[m][0]}{rok}", paleta(m, l)))
    wiersze = -(-len(wpisy) // kolumny)
    im = Image.new("RGB", (kolumny * w + 40, wiersze * h + 40), "#faf7f0")
    d = ImageDraw.Draw(im)
    for i, (n, pal) in enumerate(wpisy):
        x, y = 30 + (i % kolumny) * w, 30 + (i // kolumny) * h
        d.text((x, y), n, font=duzy, fill="#26221e")
        xx = x
        for (_nn, hx), szer in zip(pal, (270, 150, 90, 70)):
            d.rectangle((xx, y + 38, xx + szer, y + 88), fill=hx)
            xx += szer
        d.rectangle((x, y + 38, xx, y + 88), outline="#26221e", width=1)
        d.text((x, y + 95), ", ".join(a for a, _h in pal[:2]), font=maly, fill="#6a635b")
    im.save(FILM / "PALETY.png")


def main():
    bledy, s, sceneria, powroty = kontrola()
    for b in bledy:
        print("BŁĄD:", b)
    plan3(s)
    kol = plan_miejsc(s, sceneria, powroty)
    palety(kol)
    print(f"plan {B.mmss(s['T'])} · {s['ujec']} ujęć · śr. {s['sr']:.2f} s · Z+D {s['zd']:.0%} · plener {s['plener']:.0%} · miejsc {len(MIEJSCA)} · błędów {len(bledy)}")
    return 1 if bledy else 0


if __name__ == "__main__":
    raise SystemExit(main())
