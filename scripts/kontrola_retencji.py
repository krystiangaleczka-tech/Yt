"""Kontrola retencji scenariusza: łańcuch napięcia zamiast biografii (Podręcznik → Retencja, rozdział 16).

Użycie:
    python3 scripts/kontrola_retencji.py docs/filmy/<film>/ujecia [--raport docs/filmy/<film>/kontrola_retencji.md]

Czyta rozpiskę filmu (`dane.py`: ujecia(), kwestia(), okno_kwestii(), HAK) i jej adnotacje `RETENCJA`:

    RETENCJA = {
        "idea": {"zdanie": "…",           # zasada 0: jedno zdanie, którego dowodzi cała historia
                 "proby": [...],           # ujęcia, w których bohater może ideę porzucić (≥ 2, pierwsze przed obietnicą)
                 "dowod": "klamra_koniec",   # idea wprost albo pokazana, od 65 % filmu
                 "otwarcie": "zap_1",        # pierwsza kwestia filmu (reżyser 15.12.2026: idea to pierwsze zdanie prologu)
                 "en": "…"},                 # dokładne brzmienie tej kwestii u lektora
        "makro": ("hak_pytanie", "dally_cytat", "Why was the company that said no suddenly ready for AI?"),
        "petle": [("valentine_grozba", "riva_zegar", "Will they lose Valentine's money?"), ...],
        "lacznik": {"hak_dym": "ale", "hak_sypialnia": "dlatego", ...},   # każda kwestia po pierwszej
        "stawka": {"hak_dym", ...},       # konflikt, ryzyko, błąd albo skok stawki w kwestii lub na scenie
        "obietnica": "stanford_buck",      # częściowa odpowiedź albo eskalacja pytania z tytułu (40–60 % filmu)
        "puenta": {...},                   # po tych kwestiach wolno 0,6–1,2 s ciszy
        "cisza": {...},                    # celowe trzymanie (pytanie haka, powaga, koniec): do 2,5 s, najwyżej 5 w filmie
        "kurtyny": {...},                  # ostatnie ujęcia aktów, po których zasuwa się kurtyna z tytułem (do 2,0 s)
    }

Bez adnotacji sprawdza tylko to, co da się zmierzyć z samego tekstu i osi (przerwy głosu, kwestie zaczynane datą).
Kod wyjścia 1, gdy jest choć jeden błąd.
"""
import importlib
import re
import sys
from pathlib import Path

PRZERWA_MAX = 1.0        # zwykła przerwa głosu między kwestiami (s)
PRZERWA_PUENTA = 1.2     # po puencie albo zwrocie
PRZERWA_CISZA = 2.5      # celowa cisza
PRZERWA_KURTYNA = 2.0    # kurtyna aktu z tytułem i własnym dźwiękiem
CISZ_MAX = 5
PRZERWA_SREDNIA = 0.75   # średnia przerwa głosu w filmie (uwaga powyżej)
OKNO_STAWKI = 40.0       # audyt co ~100 słów
PETLA_CO = 90.0          # mikro-pętla najpóźniej co 90 s
KONFLIKT_DO = 30.0
OBIETNICA = (0.40, 0.60)
MAKRO_OTWARTE_DO = 45.0
MAKRO_ZAMKNIETE_OD = 0.65
DATY_NA_MINUTE = 1       # kwestii zaczynanych datą w dowolnych 60 s
DATY_UDZIAL = 0.12
MUZYKA_BLOK = 90.0
IDEA_SLOWA_MAX = 30     # idea: jedno zdanie
IDEA_PROBY_MIN = 2

LICZEBNIKI = ("six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|"
              "twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety")
DATA_NA_POCZATKU = re.compile(
    r"^(?:"
    r"(?:In|By|On|Since|Until|Back in|Early in|Late in)\s+(?:\w+\s+){0,3}?(?:\d{4}|\d{2}s)\b"
    rf"|At\s+(?:\d+|(?:{LICZEBNIKI})(?:-\w+)?)\b"
    r"|One\s+\w+\s+in\s+\d{4}"
    r"|(?:Decades|Years|Months|Weeks|Days)\s+later\b"
    r"|Within\s+a\s+(?:year|month|decade)\b"
    r"|(?:Then|Afterwards|After\s+\w+ing)\b"
    r")",
    re.IGNORECASE,
)


def wczytaj(katalog):
    katalog = Path(katalog).resolve()
    sys.path.insert(0, str(katalog))
    for nazwa in [m for m in sys.modules if m == "dane"]:
        del sys.modules[nazwa]
    return importlib.import_module("dane")


def mmss(t):
    return f"{int(t // 60)}:{t % 60:04.1f}"


def os_filmu(D):
    """[(klucz, start, koniec, kwestia, głos_od, głos_do, akt)] — czasy w filmie."""
    hak = set(getattr(D, "HAK", ()))
    out, t = [], 0.0
    for r in D.ujecia():
        akt, klucz, sec, dzwiek = r[0], r[2], r[5], r[7]
        txt = D.kwestia(dzwiek)
        g0 = g1 = None
        if txt:
            s, dl = D.okno_kwestii(dzwiek, klucz in hak)
            g0, g1 = t + s, t + s + dl
        out.append((klucz, t, t + sec, txt, g0, g1, akt))
        t += sec
    return out


def kontrola(D):
    os_ = os_filmu(D)
    T = os_[-1][2]
    poz = {k: i for i, (k, *_r) in enumerate(os_)}
    R = getattr(D, "RETENCJA", None)
    bledy, uwagi, info = [], [], []
    mowa = [x for x in os_ if x[3]]
    hak = set(getattr(D, "HAK", ()))
    koniec_haka = max((x[2] for x in os_ if x[0] in hak), default=0.0)

    # 1. Przerwy głosu między kwestiami (martwe powietrze, Buffett 2:30–3:15)
    puenta = set(R.get("puenta", ())) if R else set()
    cisza = set(R.get("cisza", ())) if R else set()
    kurtyny = set(R.get("kurtyny", ())) if R else set()
    przerwy = []
    for a, b in zip(mowa, mowa[1:]):
        p = b[4] - a[5]
        przerwy.append(p)
        if p < -0.05:  # lektor mówiłby dwa zdania naraz (zloz.py kładzie każdą kwestię od jej ujęcia)
            bledy.append(f"{mmss(b[4])} {a[0]} → {b[0]}: kwestie nakładają się o {-p:.1f} s — wydłuż ujęcie {a[0]} "
                         f"albo skróć jego kwestię (po kwestii co najmniej 0,65 s obrazu)")
            continue
        if a[0] in cisza:
            lim = PRZERWA_CISZA
        elif a[0] in kurtyny:
            lim = PRZERWA_KURTYNA
        elif a[0] in puenta:
            lim = PRZERWA_PUENTA
        else:
            lim = PRZERWA_MAX
        if p > lim + 0.05:
            bledy.append(f"{mmss(a[5])} {a[0]} → {b[0]}: przerwa głosu {p:.1f} s (limit {lim:.1f} s"
                         f"{'' if a[0] in cisza | puenta | kurtyny else '; puenta 1,2 s, cisza 2,5 s — oznacz albo skróć'})")
    if len(cisza) > CISZ_MAX:
        bledy.append(f"celowych cisz {len(cisza)} (najwyżej {CISZ_MAX})")
    sr = sum(przerwy) / len(przerwy) if przerwy else 0.0
    info.append(f"przerwy głosu: średnio {sr:.2f} s, najdłuższa {max(przerwy, default=0):.1f} s")
    if sr > PRZERWA_SREDNIA:
        uwagi.append(f"średnia przerwa głosu {sr:.2f} s > {PRZERWA_SREDNIA} s — film „oddycha” za długo (J-cut, krótsze pauzy)")

    # 2. Kwestie zaczynane datą albo „a potem” (zakaz chronologii jako szkieletu)
    daty = [(x[4], x[0], x[3]) for x in mowa if DATA_NA_POCZATKU.match(x[3]) and not x[0].startswith("zap_")]
    info.append(f"kwestie zaczynane datą/„a potem”: {len(daty)} z {len(mowa)}")
    zgl = set()
    for t0, k, _ in daty:
        w = [d for d in daty if t0 <= d[0] < t0 + 60.0]
        if len(w) > DATY_NA_MINUTE and w[0][1] not in zgl:
            zgl.update(d[1] for d in w)
            bledy.append(f"{mmss(t0)}–{mmss(w[-1][0])}: {len(w)} kwestie zaczynane datą w 60 s (CV zamiast łańcucha): "
                         + "; ".join(f"{d[1]}: „{d[2][:40]}…”" for d in w))
    if mowa and len(daty) / len(mowa) > DATY_UDZIAL:
        bledy.append(f"{len(daty) / len(mowa) * 100:.0f} % kwestii zaczyna się datą albo „a potem” (najwyżej {DATY_UDZIAL * 100:.0f} %); "
                     "datę daj do zawieszki miejsca i czasu albo w środek zdania")

    # 3. Muzyka: jeden płaski temat najwyżej ~90 s (reset bodźca)
    temat = getattr(D, "temat_muzyki", None)
    if temat:
        bloki = []
        for k, a, b, *_r in os_:
            tm = temat(k)
            if bloki and bloki[-1][0] == tm:
                bloki[-1][2] = b
            else:
                bloki.append([tm, a, b, k])
        for tm, a, b, k in bloki:
            if b - a > MUZYKA_BLOK:
                uwagi.append(f"{mmss(a)}–{mmss(b)}: muzyka „{tm}” bez zmiany przez {b - a:.0f} s (reset co ~45–90 s)")
        info.append(f"bloki muzyki: {len(bloki)}, najdłuższy {max(b - a for _t, a, b, _k in bloki):.0f} s")

    if not R:
        bledy.append("brak adnotacji RETENCJA w dane.py — idea filmu, test ALE/DLATEGO, pętle, audyt stawki i checkpoint obietnicy "
                     "niesprawdzone (Podręcznik → Retencja)")
        return os_, bledy, uwagi, info

    def czas(k, koniec=False):
        if k not in poz:
            bledy.append(f"RETENCJA: nieznany klucz {k}")
            return None
        x = os_[poz[k]]
        return x[2] if koniec else x[1]

    # 4. Test ALE / DLATEGO
    lacz = R.get("lacznik", {})
    pierwsza = next((x[0] for x in mowa if not x[0].startswith("zap_")), None)
    bez = []
    for x in mowa:
        if x[0].startswith("zap_") or x[0] == pierwsza:
            continue
        v = lacz.get(x[0])
        if v not in ("ale", "dlatego"):
            bez.append(x[0])
            bledy.append(f"{mmss(x[4])} {x[0]}: łącznik z poprzednią kwestią „{v or 'brak'}” — tylko ALE albo DLATEGO "
                         f"(„a potem” → tnij albo scal): „{x[3][:60]}…”")
    info.append(f"łączniki: ale {sum(1 for v in lacz.values() if v == 'ale')}, dlatego "
                f"{sum(1 for v in lacz.values() if v == 'dlatego')}, bez łącznika {len(bez)}")

    # 5. Audyt stawki co ~40 s i konflikt przed 0:30
    stawka = [k for k in R.get("stawka", ()) if k in poz]
    for k in R.get("stawka", ()):
        if k not in poz:
            bledy.append(f"RETENCJA.stawka: nieznany klucz {k}")
    przedzialy = sorted((os_[poz[k]][1], os_[poz[k]][2], k) for k in stawka)
    pierwsza_st = przedzialy[0][0] if przedzialy else None
    if pierwsza_st is None or pierwsza_st > KONFLIKT_DO:
        bledy.append(f"pierwsza stawka/konflikt w {mmss(pierwsza_st) if pierwsza_st is not None else '—'} (najpóźniej 0:30, cel 0:20)")
    dziury, t0 = [], koniec_haka
    while t0 + OKNO_STAWKI <= T - 5.0:
        if not any(a < t0 + OKNO_STAWKI and b > t0 for a, b, _k in przedzialy):
            if dziury and dziury[-1][1] >= t0:
                dziury[-1][1] = t0 + OKNO_STAWKI
            else:
                dziury.append([t0, t0 + OKNO_STAWKI])
        t0 += 5.0
    for a, b in dziury:
        w = [x[0] for x in os_ if x[1] < b and x[2] > a]
        bledy.append(f"{mmss(a)}–{mmss(b)}: {b - a:.0f} s bez konfliktu, ryzyka, błędu ani skoku stawki "
                     f"(dziura retencyjna: {', '.join(w)})")
    info.append(f"ujęć ze stawką: {len(stawka)} z {len(os_)}, pierwsza w {mmss(pierwsza_st) if pierwsza_st is not None else '—'}")

    # 6. Pętle: makro od haka do końca, mikro co 60–90 s, zazębione
    makro = R.get("makro")
    petle = [tuple(p) for p in R.get("petle", ())]
    if not makro:
        bledy.append("brak makro-pętli (pytanie z tytułu/miniatury → odpowiedź na końcu)")
    else:
        o, z = czas(makro[0]), czas(makro[1], True)
        if o is not None and o > MAKRO_OTWARTE_DO:
            bledy.append(f"makro-pętla otwarta w {mmss(o)} (najpóźniej {mmss(MAKRO_OTWARTE_DO)})")
        if z is not None and z < MAKRO_ZAMKNIETE_OD * T:
            bledy.append(f"makro-pętla zamknięta w {mmss(z)} — za wcześnie (od {MAKRO_ZAMKNIETE_OD * 100:.0f} % filmu)")
    otw = []
    for p in petle:
        o, z = czas(p[0]), czas(p[1], True)
        if o is None or z is None:
            continue
        if poz[p[1]] < poz[p[0]]:
            bledy.append(f"pętla „{p[2]}”: zamknięcie {p[1]} przed otwarciem {p[0]}")
            continue
        otw.append((o, z, p))
    otw.sort()
    starty = [czas(makro[0])] if makro and makro[0] in poz else []
    starty += [o for o, _z, _p in otw]
    starty = sorted(s for s in starty if s is not None)
    for a, b in zip(starty, starty[1:]):
        if b - a > PETLA_CO and a < T - 60.0:
            bledy.append(f"{mmss(a)}–{mmss(b)}: {b - a:.0f} s bez nowej pętli (mikro-pętla co 60–90 s)")
    if starty and T - 60.0 - starty[-1] > PETLA_CO:
        bledy.append(f"od {mmss(starty[-1])} do {mmss(T - 60)} bez nowej pętli")
    for o, z, p in otw:
        if z > 0.85 * T:
            continue
        i_z = poz[p[1]]
        inne = [q for o2, z2, q in otw if q is not p and poz[q[0]] <= i_z and z2 > z]
        if not inne:
            bledy.append(f"{mmss(z)} {p[1]}: pętla „{p[2]}” zamyka się, a żadna inna nie jest otwarta (kropka zamiast "
                         "zazębienia: otwórz następną wcześniej albo w tej samej kwestii)")
    info.append(f"pętle: makro {'tak' if makro else 'nie'}, mikro {len(otw)}")

    # 7. Checkpoint obietnicy w połowie
    ob = R.get("obietnica")
    o = czas(ob) if ob else None
    if o is None:
        bledy.append("brak checkpointu obietnicy (częściowa odpowiedź albo eskalacja pytania z tytułu w 40–60 % filmu)")
    elif not (OBIETNICA[0] * T <= o <= OBIETNICA[1] * T):
        bledy.append(f"checkpoint obietnicy {ob} w {mmss(o)} = {o / T * 100:.0f} % filmu (ma być 40–60 %)")
    else:
        info.append(f"checkpoint obietnicy: {ob} w {mmss(o)} ({o / T * 100:.0f} %)")

    # 0. Idea filmu (reżyser 14.12.2026: „każdy film musi mieć ideę”)
    idea = R.get("idea") or {}
    zdanie = (idea.get("zdanie") or "").strip()
    if not zdanie:
        bledy.append("brak idei filmu (RETENCJA[\"idea\"][\"zdanie\"]: jedno zdanie, którego dowodzi cała historia — "
                     "Podręcznik → Retencja, zasada 0)")
    else:
        n_sl = len(zdanie.split())
        if n_sl > IDEA_SLOWA_MAX:
            bledy.append(f"idea ma {n_sl} słów (najwyżej {IDEA_SLOWA_MAX}): to ma być jedno zdanie, nie streszczenie")
        proby = [k for k in idea.get("proby", ()) if czas(k) is not None]
        if len(proby) < IDEA_PROBY_MIN:
            bledy.append(f"idea: {len(proby)} prób (najmniej {IDEA_PROBY_MIN}) — ujęcia, w których bohater może ideę porzucić")
        elif o is not None and min(czas(k) for k in proby) >= o:
            bledy.append(f"idea: pierwsza próba w {mmss(min(czas(k) for k in proby))}, po punkcie obietnicy — "
                         "idea ma pracować przez cały film, nie tylko w finale")
        dw = idea.get("dowod")
        d = czas(dw) if dw else None
        if d is None:
            bledy.append("idea: brak dowodu (ujęcie, w którym idea pada wprost albo widz sam ją wypowie; najlepiej klamra)")
        elif d < MAKRO_ZAMKNIETE_OD * T:
            bledy.append(f"idea: dowód {dw} w {mmss(d)} = {d / T * 100:.0f} % filmu — za wcześnie (od "
                         f"{MAKRO_ZAMKNIETE_OD * 100:.0f} %)")
        # idea pada jako pierwsze zdanie prologu (reżyser 15.12.2026)
        ot = idea.get("otwarcie")
        pierwsza_k = mowa[0][0] if mowa else None
        if not ot and idea.get("bez_otwarcia"):  # świadomie bez idei w pierwszym zdaniu (NVIDIA: ocena 16.12.2026)
            info.append(f"idea: bez otwarcia — {idea['bez_otwarcia']}")
        elif not ot:
            bledy.append("idea: brak otwarcia (RETENCJA[\"idea\"][\"otwarcie\"]) — idea ma być pierwszym zdaniem prologu")
        elif ot != pierwsza_k:
            bledy.append(f"idea: otwarcie {ot}, a pierwszą kwestię filmu mówi {pierwsza_k} — idea ma być pierwszym zdaniem prologu")
        elif idea.get("en") and mowa[0][3].strip() != idea["en"].strip():
            bledy.append(f"idea: pierwsza kwestia filmu „{mowa[0][3]}” ≠ RETENCJA[\"idea\"][\"en\"] „{idea['en']}”")
        info.insert(0, f"idea: „{zdanie}” — otwarcie: {ot or '—'}; próby: {', '.join(proby) or '—'}; dowód: {dw or '—'}")
    return os_, bledy, uwagi, info


def raport(D, os_, bledy, uwagi, info):
    T = os_[-1][2]
    R = getattr(D, "RETENCJA", {}) or {}
    lacz, stawka = R.get("lacznik", {}), set(R.get("stawka", ()))
    otw = {}
    for p in ([R["makro"]] if R.get("makro") else []) + list(R.get("petle", ())):
        otw.setdefault(p[0], []).append("▶ " + p[2])
        otw.setdefault(p[1], []).append("■ " + p[2])
    L = [f"# Kontrola retencji ({mmss(T)})", "",
         f"Błędów: **{len(bledy)}**, uwag: **{len(uwagi)}**. Zasady: Podręcznik → Retencja (rozdział 16).", ""]
    L += [f"- {x}" for x in info] + [""]
    if bledy:
        L += ["## Błędy", ""] + [f"- {x}" for x in bledy] + [""]
    if uwagi:
        L += ["## Uwagi", ""] + [f"- {x}" for x in uwagi] + [""]
    idea = R.get("idea") or {}
    idea_w = {k: ["◆ próba idei"] for k in idea.get("proby", ())}
    if idea.get("dowod"):
        idea_w.setdefault(idea["dowod"], []).append("◆ dowód idei")
    L += ["## Łańcuch", "", "| Czas | Ujęcie | Łącznik | Stawka | Pętle | Przerwa przed | Kwestia |", "|---|---|---|---|---|---|---|"]
    prev = None
    for k, a, b, txt, g0, g1, _akt in os_:
        if not txt:
            continue
        przerwa = f"{g0 - prev:.1f} s" if prev is not None else ""
        prev = g1
        data = " ⚠ data" if DATA_NA_POCZATKU.match(txt) and not k.startswith("zap_") else ""
        L.append(f"| {mmss(a)} | `{k}` | {lacz.get(k, '').upper()}{data} | {'●' if k in stawka else ''} | "
                 f"{'<br>'.join(otw.get(k, []) + idea_w.get(k, []))} | {przerwa} | {txt} |")
    return "\n".join(L) + "\n"


def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    D = wczytaj(sys.argv[1])
    os_, bledy, uwagi, info = kontrola(D)
    for x in info:
        print("  ", x)
    for x in uwagi:
        print("UWAGA:", x)
    for x in bledy:
        print("BŁĄD:", x)
    print(f"kontrola retencji: {mmss(os_[-1][2])}, błędów {len(bledy)}, uwag {len(uwagi)}")
    if "--raport" in sys.argv:
        p = Path(sys.argv[sys.argv.index("--raport") + 1])
        p.write_text(raport(D, os_, bledy, uwagi, info), encoding="utf-8")
        print("raport:", p)
    sys.exit(1 if bledy else 0)


if __name__ == "__main__":
    main()
