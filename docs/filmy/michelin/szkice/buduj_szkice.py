"""Buduje i sprawdza szkice filmu o Brasie i przewodniku Michelin (wzór: docs/filmy/nintendo/szkice/buduj_szkice.py).

A to wersja finalna (reżyser 22.12.2026), B i C zostają do wglądu. A ma dwie długości: sam tekst (limit W["tekst"]) i film z pauzami
oddechowymi, efektami i końcówką bez lektora (W["film"]); wszystkie kontrole patrzą na film, bo to ogląda widz.

  python3 docs/filmy/michelin/szkice/buduj_szkice.py                 — a|b|c/szkic.json i SCENARIUSZ.md, SZKICE.md, kontrola tempa,
                                                                        decyzji reżysera i powtórzeń z innych filmów
  python3 scripts/kontrola_retencji.py docs/filmy/michelin/szkice/a  — łańcuch napięcia (a/dane.py czyta stąd modul("a"))

Kod wyjścia 1, gdy którakolwiek kontrola ma błąd. Zero błędów znaczy tylko, że szkic trzyma zasady; czy scenariusz jest dobry, ocenia
reżyser. Czasy liczone z tempa lektora (2,64 słowa/s) i pauz z rozdziału „Retencja”; prawdziwe da dopiero nagranie.
"""
import glob
import json
import re
import sys
from pathlib import Path
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(HERE))
from pula import MIEJSCA  # noqa: E402
from warianty import BEZ_OTWARCIA, IDEA_PL, WARIANTY  # noqa: E402

FILM = "michelin"
TEMPO = 2.64
ODDECH_START, ODDECH_AKT, ODDECH_HAK, ODDECH_DOM = 0.2, 0.30, -0.20, -0.30
PAUZA = {"u": 0.75, "b": 0.85, "s": 0.95, "a": 1.20}
PAUZA_HAK, PAUZA_PUENTA, PAUZA_CISZA = 0.65, 1.0, 1.4
TEMPA_NAGRAN = {"plan": TEMPO, "NVIDIA": 2.73, "Pierwszy cesarz": 2.86}  # słowa/s zmierzone w nagraniach EN tych filmów
PROG_REKLAM = 480  # reklamy w środku filmu: od 8:00
DLUGOSC = (410, 465)  # sam tekst; reżyser 22.12.2026 podniósł limit z 7:30 do 7:35–7:45, żeby film z pauzami miał 8:10–8:20
STRUKTURA_TOLERANCJA = 8  # o tyle sekund część może się zacząć wcześniej albo później niż w strukturze reżysera
ZDANIA_REZYSERA = {"b_pozwolenie": "He had waited four months for permission to leave. The permission lasted one year.",
                   "kasa_po_co": "It was brand marketing. Years later, Michelin found someone else to pick up the tab.",
                   "pay_swiatla": "There's been a tire hiding in plain sight in every single scene.",
                   "pay_reklama": "The star is the best tire ad ever made, and it never mentions a tire."}
HISTORIA_MAX, BEZ_BRASA_MAX = 90.0, 45.0  # reżyser 22.12.2026: „maks. 90 s albo przeplataj”; w A przeplot, więc własny limit historia_max
KADR = {"PO": "plan ogólny", "PP": "plan pełny", "PŚ": "plan średni", "Z": "zbliżenie", "D": "detal"}
STOP = {"the", "a", "of", "and", "to", "in", "his", "was", "he", "it", "that", "on", "for", "with", "as", "at", "by", "from", "her",
        "is", "an", "this", "had", "were", "they", "their", "him", "she", "be", "or", "but", "so", "who", "not", "its"}
OGOLNE = {"a year later", "more than a"}  # zwroty ogólne, które wolno powtarzać (Podręcznik → Jak pracujemy, krok 4)
HAK_ZATWIERDZONY = [  # brzmienie z werdyktów reżysera z 22.12.2026; zmiana tylko na jego słowo
    "This chef has three stars, the highest honor a restaurant can get.",
    "But he's asking a tire company to take them back.",
    "Because any of today's five hundred plates could be the one its inspectors judge.",
    "So they let him out.",
    "But a year later he's back in the book, with two stars he didn't want.",
    "Other chefs got out by closing their restaurants. He just wanted to keep cooking.",
    "So why can't a chef say no to a company that sells tires?",
]


def liczba_slow(t):
    """Rok czytany jako trzy słowa, reszta normalnie (é i podobne litery nie dzielą słowa)."""
    return len(re.findall(r"[\w']+", re.sub(r"\b\d{4}\b", "x x x", t)))


def plaska(kod, pauzy=True, tempo=TEMPO):
    """Ujęcia wariantu z długością: lista (akt, sekwencja, ujęcie, sekundy, start głosu). Bez `pauzy` zostaje sam tekst."""
    out, uzyte, byl_akt = [], [], set()
    for akt, sc, uj in WARIANTY[kod]["akty"]:
        for x in uj:
            if not x["kw"]:
                if pauzy:
                    out.append((akt, sc, x, x["sek"], 0.0))
                continue
            start = (ODDECH_START if not out else ODDECH_AKT if akt >= 2 and akt not in byl_akt
                     else ODDECH_HAK if akt == 0 else ODDECH_DOM)
            byl_akt.add(akt)
            pauza = PAUZA_HAK if akt == 0 else PAUZA[x["p"]]
            pauza = max(pauza, PAUZA_PUENTA if x["pu"] else 0, PAUZA_CISZA if x["ci"] else 0)
            mowa = liczba_slow(x["kw"]) / tempo
            baza = round(start + mowa + pauza, 1)
            sec = baza
            for krok in [0] + [z * d for d in range(1, 12) for z in (1, -1)]:
                kand = round(baza + krok * 0.1, 1)
                if kand < max(2.8, start + mowa + 0.45) or (uzyte and abs(kand - uzyte[-1]) < 0.25):
                    continue
                sec = kand
                break
            uzyte.append(sec)
            out.append((akt, sc, x, round(sec + (x.get("oddech", (0,))[0] if pauzy else 0), 1), start))
    return out


def modul(kod, pauzy=True):
    """Interfejs rozpiski (`dane.py`) dla scripts/kontrola_retencji.py."""
    W, lista = WARIANTY[kod], plaska(kod, pauzy)
    x_po_kw = {x["kw"]: s for _a, _s, x, _t, s in lista}

    def ujecia(akt=None):
        licz, out = {}, []
        for a, _sc, x, sec, _st in lista:
            licz[a] = licz.get(a, 0) + 1
            if akt is None or a == akt:
                out.append((a, licz[a], x["k"], x["kadr"], x["ruch"], sec, x["opis"],
                            f'Lektor EN: "{x["kw"]}"' if x["kw"] else x["oddech"][1]))
        return out

    def kwestia(dzwiek):
        m = re.search(r'Lektor EN:\s*"([^"]+)"', dzwiek or "")
        return m.group(1) if m else ""

    def okno_kwestii(dzwiek, hak=False):
        kw = kwestia(dzwiek)
        return x_po_kw[kw], liczba_slow(kw) / TEMPO

    uj = [(a, x) for a, _s, x, _t, _o in lista if x["kw"]]
    ostatnie = {[x["k"] for a, x in uj if a == akt][-1] for akt in {a for a, _x in uj} if 1 <= akt < max(a for a, _x in uj)}
    retencja = {
        "idea": {"zdanie": IDEA_PL, "proby": W["proby"], "dowod": W["dowod"], "bez_otwarcia": BEZ_OTWARCIA},
        "makro": W["makro"], "petle": W["petle"], "obietnica": W["obietnica"],
        "lacznik": {x["k"]: x["lacz"] for _a, x in uj if x["lacz"]},
        "stawka": {x["k"] for _a, x in uj if x["st"]},
        "puenta": {x["k"] for _a, x in uj if x["pu"]},
        "cisza": {x["k"] for _a, x in uj if x["ci"]},
        "kurtyny": ostatnie,
    }
    return dict(ujecia=ujecia, kwestia=kwestia, okno_kwestii=okno_kwestii, HAK={x["k"] for a, x in uj if a == 0}, RETENCJA=retencja)


def os_czasu(kod, pauzy=True, tempo=TEMPO):
    t, osi = 0.0, []
    for _a, _sc, x, sec, _o in plaska(kod, pauzy, tempo):
        osi.append((t, t + sec, x))
        t += sec
    return osi, t


def najdluzszy_ciag(osi, warunek):
    """Najdłuższy nieprzerwany ciąg ujęć spełniających warunek: (sekundy, klucz ostatniego)."""
    ciag, naj = 0.0, (0.0, "")
    for a, b, x in osi:
        ciag = ciag + b - a if warunek(x) else 0.0
        naj = max(naj, (ciag, x["k"]))
    return naj


def kontrola_tempa(kod):
    osi, T = os_czasu(kod)
    bledy, uj = [], [x for _a, _b, x in osi]
    sr = T / len(uj)
    udzial = {k: sum(x["kadr"] == k for x in uj) / len(uj) for k in KADR}
    zd, plener = udzial["Z"] + udzial["D"], sum(MIEJSCA[x["m"]][2] for x in uj) / len(uj)
    if not 5.0 <= sr <= 6.5:
        bledy.append(f"średnie ujęcie {sr:.2f} s poza 5,0–6,5 s")
    if zd < 0.25:
        bledy.append(f"zbliżenia i detale {zd:.0%} < 25 %")
    if udzial["PO"] < 0.10 or udzial["PP"] + udzial["PŚ"] > 0.55:
        bledy.append(f"plany: PO {udzial['PO']:.0%} (min. 10 %), PP + PŚ {udzial['PP'] + udzial['PŚ']:.0%} (maks. 55 %)")
    if plener < 0.15:
        bledy.append(f"plenery {plener:.0%} < 15 %")
    akcje = [a for a, _b, x in osi if x["ak"]]
    if akcje[0] > 20 or sum(a < 180 for a in akcje) < 3:
        bledy.append("za mało akcji na początku")
    przerwa = max(b - a for a, b in zip([0.0] + akcje, akcje) if a < 180)
    if przerwa > 75:
        bledy.append(f"{przerwa:.0f} s bez akcji przed 3:00")
    min_dek = 99
    for s0 in range(0, int(T) - 119, 10):
        okno = [x for a, b, x in osi if b > s0 and a < s0 + 120]
        min_dek = min(min_dek, len({x["m"] for x in okno}))
        if not any(MIEJSCA[x["m"]][2] for x in okno):
            bledy.append(f"{s0}–{s0 + 120} s bez pleneru")
    if min_dek < 4:
        bledy.append(f"tylko {min_dek} dekoracje w 2 minutach")
    ciag = max(najdluzszy_ciag(osi, lambda x, m=m: x["m"] == m) for m in MIEJSCA)
    if ciag[0] > 30:
        bledy.append(f"ta sama dekoracja {ciag[0]:.0f} s pod rząd (do {ciag[1]})")
    gag = najdluzszy_ciag(osi, lambda x: not x["gag"] and not x["pow"])
    if gag[0] > 27:
        bledy.append(f"{gag[0]:.0f} s bez gagu poza powagą (do {gag[1]})")
    bledy += [f"{x['k']}: gag w scenie poważnej" for x in uj if x["gag"] and x["pow"]]
    bledy += [f"{x['k']}: kwestia ma {liczba_slow(x['kw'])} słów (maks. 17)" for x in uj if liczba_slow(x["kw"]) > 17]
    for pole, nazwa in (("k", "klucz"), ("kw", "kwestia")):
        wartosci = [x[pole] for x in uj if x[pole]]
        if len(set(wartosci)) != len(wartosci):
            bledy.append(f"powtórzony {nazwa}")
    if any('"' in x["kw"] for x in uj):
        bledy.append("cudzysłów prosty w kwestii")
    return dict(T=T, ujec=len(uj), sr=sr, zd=zd, plener=plener, dek=min_dek, gagi=sum(x["gag"] for x in uj), gag_przerwa=gag[0],
                slow=sum(liczba_slow(x["kw"]) for x in uj), bledy=bledy)


def kontrola_rezysera(kod):
    """Decyzje reżysera z 22.12.2026, które da się zmierzyć."""
    osi, T = os_czasu(kod)
    W, bledy, uj = WARIANTY[kod], [], [x for _a, _b, x in osi]
    start = {x["k"]: a for a, _b, x in osi}
    if [x["kw"] for x in uj[:7]] != HAK_ZATWIERDZONY:
        bledy.append("hak różni się od zatwierdzonego brzmienia")
    tekst, limit = os_czasu(kod, pauzy=False)[1], W.get("tekst", DLUGOSC)
    if not limit[0] <= tekst <= limit[1]:
        bledy.append(f"sam tekst {mmss(tekst)} poza {mmss(limit[0])}–{mmss(limit[1])}")
    historia = sum(b - a for a, b, x in osi if x["hi"])
    if historia > W.get("historia_max", HISTORIA_MAX):
        bledy.append(f"lata 1900–1936: {historia:.0f} s (maks. {W.get('historia_max', HISTORIA_MAX):.0f} s)")
    bez = najdluzszy_ciag(osi, lambda x: not x["br"])
    if bez[0] > BEZ_BRASA_MAX:
        bledy.append(f"{bez[0]:.0f} s bez Brasa (do {bez[1]}; maks. {BEZ_BRASA_MAX:.0f} s)")
    if any(not x["op"] for x in uj):
        bledy.append("ujęcie bez opony w tle")
    opony = [a for a, _b, x in osi if re.search(r"\btires?\b", x["kw"])]
    wraca, odpowiedz = start[W.get("opona_wraca", "pay_guma")], start[W.get("odpowiedz", "pay_linijki")]
    cisza_od = max(a for a in opony if a < wraca)
    if cisza_od > start[W["obietnica"]]:
        bledy.append("słowo „tire” pada między punktem obietnicy a payoffem")
    for x in uj:
        if re.search(r"\bis losing\b|\bloses\b|\bschool|five hundred meals|let him go", x["kw"]):
            bledy.append(f"{x['k']}: zwrot wykluczony przez reżysera")
    if start[W["dowod"]] < start["pay_wskazowki"]:
        bledy.append("teza pada przed payoffem")
    if "film" in W:
        bledy += kontrola_finalna(kod, osi, T, start)
    return dict(historia=historia, bez=bez[0], cisza=wraca - cisza_od, obietnica=start[W["obietnica"]], odpowiedz=odpowiedz,
                teza=start[W["dowod"]], tekst=tekst, bledy=bledy)


def czesci(kod):
    """Początek każdej części na osi filmu: {nazwa: sekundy}."""
    t, out = 0.0, {}
    for _a, sc, _x, sec, _o in plaska(kod):
        out.setdefault(sc, t)
        t += sec
    return out


def kontrola_finalna(kod, osi, T, start):
    """Wersja finalna: struktura 8:15, próg reklam i zdania podane przez reżysera słowo w słowo."""
    W, bledy, kw = WARIANTY[kod], [], {x["k"]: x["kw"] for _a, _b, x in osi}
    if not W["film"][0] <= T <= W["film"][1]:
        bledy.append(f"film z pauzami {mmss(T)} poza {mmss(W['film'][0])}–{mmss(W['film'][1])}")
    poczatki = czesci(kod)
    for nazwa, plan in W["struktura"].items():
        if abs(poczatki[nazwa] - plan) > STRUKTURA_TOLERANCJA:
            bledy.append(f"część „{nazwa}” zaczyna się w {mmss(poczatki[nazwa])}, w strukturze {mmss(plan)}")
    bledy += [f"{k}: brzmienie inne niż podał reżyser" for k, zdanie in ZDANIA_REZYSERA.items() if kw.get(k) != zdanie]
    przerwa = start[W["midroll"]]
    if not 240 <= przerwa <= 265:
        bledy.append(f"punkt mid-roll w {mmss(przerwa)}, ma być ok. 4:15")
    sys.path.insert(0, str(ROOT / "scripts"))
    from kontrola_retencji import kontrola
    bledy += [f"sam tekst, retencja: {b}" for b in kontrola(SimpleNamespace(**modul(kod, pauzy=False)))[1]]
    return bledy


def powtorzenia():
    """Wspólne ciągi trzech słów z kwestiami innych filmów kanału: nagrania, rozpiski i zatwierdzone szkice."""
    def ng(t):
        ws = re.findall(r"[a-z']+", t.lower())
        return {tuple(ws[i:i + 3]) for i in range(len(ws) - 2)}
    inne = []
    for f in sorted(glob.glob(str(ROOT / "output/*/lektor*/*.json"))):
        m = json.loads(Path(f).read_text(encoding="utf-8"))
        if isinstance(m, dict) and m.get("text"):
            inne.append((f"{Path(f).parts[-3]}/{Path(f).stem}", ng(m["text"])))
    for f in sorted(glob.glob(str(ROOT / "docs/filmy/*/ujecia/dane.py"))):
        for i, kw in enumerate(re.findall(r'Lektor EN:\s*"([^"]+)"', Path(f).read_text(encoding="utf-8"))):
            inne.append((f"{Path(f).parts[-3]}/dane#{i}", ng(kw)))
    for f in sorted(glob.glob(str(ROOT / "docs/filmy/*/szkice/*/szkic.json"))):
        if Path(f).parts[-4] != FILM:
            for x in json.loads(Path(f).read_text(encoding="utf-8"))["ujecia"]:
                inne.append((f"{Path(f).parts[-4]}/{x['klucz']}", ng(x.get("kwestia") or "")))
    trafy = set()
    for kod in WARIANTY:
        for _a, _s, x, _t, _o in plaska(kod):
            moje = {g for g in ng(x["kw"]) if sum(z not in STOP for z in g) >= 2}
            trafy |= {(x["k"], skad, " ".join(g)) for skad, obce in inne for g in moje & obce if " ".join(g) not in OGOLNE}
    return sorted(trafy), len(inne)


def mmss(t):
    return f"{int(t // 60)}:{int(t % 60):02d}"


def zapisz(kod):
    W, t, uj, prev = WARIANTY[kod], 0.0, [], None
    md = [f"# {W['tytul']}", "", W["podejscie"], ""]
    if "film" in W:
        md += [f"Sam tekst {mmss(os_czasu(kod, pauzy=False)[1])}, film z pauzami i końcówką bez lektora {mmss(os_czasu(kod)[1])}. Czasy przy "
               "ujęciach to czasy filmu.", ""]
    for i, (akt, sc, x, sec, _o) in enumerate(plaska(kod), 1):
        if (akt, sc) != prev:
            md += [f"## {sc if akt == 0 else f'Akt {akt} · {sc}'} ({mmss(t)})", ""]
            prev = (akt, sc)
        md += [f"**{i:02d} · {mmss(t)}** · {KADR[x['kadr']]} · {MIEJSCA[x['m']][0]} — {x['opis']} *Opona: {x['op']}.*", ""]
        md += [f"> {x['kw']}", ""] if x["kw"] else []
        oddech = f"{'Oddech +' if x['kw'] else 'Bez lektora '}{x['oddech'][0]:.1f} s: {x['oddech'][1]}.".replace(".", ",", 1) \
            if "oddech" in x else ""
        md += [f"*{oddech}*", ""] if oddech else []
        uj.append({"nr": i, "klucz": x["k"], "sekundy": sec, "opis": f"{x['opis']} Opona: {x['op']}. {oddech}".strip(), "kwestia": x["kw"],
                   "kadr": KADR[x["kadr"]], "znacznik": f"AKT {akt} · {sc}" if akt else sc.upper(), "start": round(t, 2)})
        t += sec
    dane = {"film": FILM, "wariant": kod.upper(), "tytul": W["tytul"], "scenariusz": "\n".join(md), "ujecia": uj}
    (HERE / kod).mkdir(exist_ok=True)
    (HERE / kod / "szkic.json").write_text(json.dumps(dane, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (HERE / kod / "SCENARIUSZ.md").write_text("\n".join(md), encoding="utf-8")


def opis_finalny(kod):
    """Rozdział SZKICE.md o wersji finalnej: długości, oś reżysera, pauzy i zapas do progu reklam."""
    W, lista, poczatki = WARIANTY[kod], plaska(kod), czesci(kod)
    tekst, film = os_czasu(kod, pauzy=False)[1], os_czasu(kod)[1]
    granica = next(v / 100 for v in range(264, 400) if os_czasu(kod, True, v / 100)[1] < PROG_REKLAM)
    t, pauzy = 0.0, []
    for _a, _sc, x, sec, _o in lista:
        t += sec
        if "oddech" in x:
            pauzy.append(f"| {mmss(t - x['oddech'][0])} | {x['oddech'][0]:.1f} s".replace(".", ",") + f" | {x['oddech'][1]} |")
    return ["## Wersja finalna", "", W["podejscie"], "",
            f"**Sam tekst {mmss(tekst)}, z pauzami i końcówką bez lektora {mmss(film)}.** [Pełny scenariusz]({kod}/SCENARIUSZ.md).", "",
            f"- Mocne: {W['mocne']}.", f"- Słabe: {W['slabe']}.", "",
            "| Część | W strukturze reżysera | W szkicu |", "|---|---|---|", "| Hak | 0:00 | 0:00 |",
            *[f"| {nazwa} | {mmss(plan)} | {mmss(poczatki[nazwa])} |" for nazwa, plan in W["struktura"].items()], "",
            f"### Czy film na pewno przekroczy {mmss(PROG_REKLAM)}", "",
            "Szkic liczy 2,64 słowa/s: tyle czyta klon lektora bez przyspieszania („Imam / Diuna”). NVIDIA była przyspieszona o 8 %, a „Pierwszy "
            "cesarz” to głos autora. Dlatego tego lektora nie przyspieszamy, a długość sprawdzamy zaraz po nagraniu, przed rysowaniem ujęć. "
            "Co robić, gdy film ma mniej niż 8:02: karta filmu, sekcja 6–8.", "",
            "| Tempo lektora | Sam tekst | Film | Zapas do 8:00 |", "|---|---|---|---|",
            *[f"| {nazwa}: {tempo:.2f} słowa/s".replace(".", ",") + f" | {mmss(os_czasu(kod, False, tempo)[1])} | "
              f"{mmss(os_czasu(kod, True, tempo)[1])} | {os_czasu(kod, True, tempo)[1] - PROG_REKLAM:+.0f} s |"
              for nazwa, tempo in TEMPA_NAGRAN.items()], "",
            f"**Granica: od {granica:.2f} słowa/s film spada poniżej {mmss(PROG_REKLAM)}.**".replace(".", ",", 1), "",
            f"### Pauzy i efekty ({film - tekst:.0f} s ponad tekst)", "", "| Od | Ile | Co słychać |", "|---|---|---|", *pauzy, ""]


def main():
    wiersze, opisy, zle = [], [], False
    for kod, W in WARIANTY.items():
        zapisz(kod)
        s, r = kontrola_tempa(kod), kontrola_rezysera(kod)
        zle |= bool(s["bledy"] or r["bledy"])
        wiersze.append(f"| [{W['tytul']}]({kod}/SCENARIUSZ.md) | {mmss(r['tekst'])} | {mmss(s['T'])} | {s['ujec']} | {s['sr']:.1f} s | "
                       f"{r['historia']:.0f} s | {r['bez']:.0f} s | {mmss(r['obietnica'])} ({r['obietnica'] / s['T']:.0%}) | "
                       f"{mmss(r['odpowiedz'])} ({r['odpowiedz'] / s['T']:.0%}) | {s['gagi']} | {len(s['bledy']) + len(r['bledy'])} |")
        opisy += opis_finalny(kod) if "film" in W else [
            f"## Niewybrany: {W['tytul']}", "", W["podejscie"], "", f"- Mocne: {W['mocne']}.", f"- Słabe: {W['slabe']}.", ""]
        print(f"[{kod.upper()}] tekst {mmss(r['tekst'])}, film {mmss(s['T'])} | ujęć {s['ujec']} | śr. {s['sr']:.2f} s | słów {s['slow']} | "
              f"Z+D {s['zd']:.0%} | plener {s['plener']:.0%} | dek. {s['dek']} | gagi {s['gagi']}, przerwa {s['gag_przerwa']:.0f} s | historia "
              f"{r['historia']:.0f} s | bez Brasa {r['bez']:.1f} s | obietnica {r['obietnica'] / s['T']:.0%} | odpowiedź "
              f"{r['odpowiedz'] / s['T']:.0%} | teza {r['teza'] / s['T']:.0%} | bez „tire” {r['cisza']:.0f} s")
        for b in s["bledy"] + r["bledy"]:
            print("  BŁĄD:", b)
    for nazwa, tempo in TEMPA_NAGRAN.items():
        film = os_czasu("a", True, tempo)[1]
        print(f"  tempo {nazwa} {tempo:.2f} słowa/s → film {mmss(film)} ({film - PROG_REKLAM:+.0f} s do progu {mmss(PROG_REKLAM)})")
    trafy, ile = powtorzenia()
    print(f"powtórzenia z innych filmów ({ile} kwestii): {len(trafy)}")
    for tr in trafy:
        print("  ", *tr, sep=" | ")
    md = ["# Szkice ujęć: He Quit the Michelin Guide. It Put Him Back.", "",
          "Reżyser 22.12.2026: „bierzemy Szkic A i robimy z niego wersję finalną pod próg mid-rolli na YouTube”. B i C zostają do wglądu.", "",
          f"Idea (pada dopiero na końcu): **{IDEA_PL}**", "",
          "| Szkic | Sam tekst | Film | Ujęć | Śr. ujęcie | Lata 1900–1936 | Najdłużej bez Brasa | Punkt obietnicy | Odpowiedź od | Gagi | "
          "Błędy |", "|---|---|---|---|---|---|---|---|---|---|---|", *wiersze, "", *opisy,
          "Zero błędów znaczy tyle, że szkic trzyma zasady pracowni i zmierzalne uwagi reżysera. Czy to dobry scenariusz, ocenia reżyser.", ""]
    (HERE / "SZKICE.md").write_text("\n".join(md), encoding="utf-8")
    sys.exit(1 if zle or trafy else 0)


if __name__ == "__main__":
    main()
