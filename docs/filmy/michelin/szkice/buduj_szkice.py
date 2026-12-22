"""Buduje i sprawdza szkice A, B, C filmu o Brasie i przewodniku Michelin (wzór: docs/filmy/nintendo/szkice/buduj_szkice.py).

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
DLUGOSC = (410, 450)  # reżyser 22.12.2026: „Zakaz wydłużania na siłę do 7:30”
HISTORIA_MAX, BEZ_BRASA_MAX = 90.0, 45.0  # reżyser 22.12.2026: lata 1900–1926 maks. 90 s, przeplatane Brasem
KADR = {"PO": "plan ogólny", "PP": "plan pełny", "PŚ": "plan średni", "Z": "zbliżenie", "D": "detal"}
STOP = {"the", "a", "of", "and", "to", "in", "his", "was", "he", "it", "that", "on", "for", "with", "as", "at", "by", "from", "her",
        "is", "an", "this", "had", "were", "they", "their", "him", "she", "be", "or", "but", "so", "who", "not", "its"}
OGOLNE = {"a year later", "more than a"}  # zwroty ogólne, które wolno powtarzać (Podręcznik → Jak pracujemy, krok 4)
HAK_ZATWIERDZONY = [  # brzmienie z werdyktów reżysera z 22.12.2026; zmiana tylko na jego słowo
    "This chef has three stars, the highest honor a restaurant can get.",
    "But he's asking a tire company to take them back.",
    "Because any of today's five hundred plates could be the one its inspectors judge.",
    "So they let him go.",
    "But a year later he's back in the book, with two stars he didn't want.",
    "Other chefs got out by closing their restaurants. He just wanted to keep cooking.",
    "So why can't a chef say no to a company that sells tires?",
]


def liczba_slow(t):
    """Rok czytany jako trzy słowa, reszta normalnie (é i podobne litery nie dzielą słowa)."""
    return len(re.findall(r"[\w']+", re.sub(r"\b\d{4}\b", "x x x", t)))


def plaska(kod):
    """Ujęcia wariantu z długością: lista (akt, sekwencja, ujęcie, sekundy, start głosu)."""
    out, uzyte, byl_akt = [], [], set()
    for akt, sc, uj in WARIANTY[kod]["akty"]:
        for i, x in enumerate(uj):
            start = (ODDECH_START if not out else ODDECH_AKT if akt >= 2 and akt not in byl_akt
                     else ODDECH_HAK if akt == 0 else ODDECH_DOM)
            byl_akt.add(akt)
            pauza = PAUZA_HAK if akt == 0 else PAUZA[x["p"]]
            pauza = max(pauza, PAUZA_PUENTA if x["pu"] else 0, PAUZA_CISZA if x["ci"] else 0)
            mowa = liczba_slow(x["kw"]) / TEMPO
            baza = round(start + mowa + pauza, 1)
            sec = baza
            for krok in [0] + [z * d for d in range(1, 12) for z in (1, -1)]:
                kand = round(baza + krok * 0.1, 1)
                if kand < max(2.8, start + mowa + 0.45) or (uzyte and abs(kand - uzyte[-1]) < 0.25):
                    continue
                sec = kand
                break
            uzyte.append(sec)
            out.append((akt, sc, x, sec, start))
    return out


def modul(kod):
    """Interfejs rozpiski (`dane.py`) dla scripts/kontrola_retencji.py."""
    W, lista = WARIANTY[kod], plaska(kod)
    x_po_kw = {x["kw"]: s for _a, _s, x, _t, s in lista}

    def ujecia(akt=None):
        licz, out = {}, []
        for a, _sc, x, sec, _st in lista:
            licz[a] = licz.get(a, 0) + 1
            if akt is None or a == akt:
                out.append((a, licz[a], x["k"], x["kadr"], x["ruch"], sec, x["opis"], f'Lektor EN: "{x["kw"]}"'))
        return out

    def kwestia(dzwiek):
        m = re.search(r'Lektor EN:\s*"([^"]+)"', dzwiek or "")
        return m.group(1) if m else ""

    def okno_kwestii(dzwiek, hak=False):
        kw = kwestia(dzwiek)
        return x_po_kw[kw], liczba_slow(kw) / TEMPO

    uj = [(a, x) for a, _s, x, _t, _o in lista]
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


def os_czasu(kod):
    t, osi = 0.0, []
    for _a, _sc, x, sec, _o in plaska(kod):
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
        if len({x[pole] for x in uj}) != len(uj):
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
    if not DLUGOSC[0] <= T <= DLUGOSC[1]:
        bledy.append(f"długość {T:.0f} s poza {DLUGOSC[0]}–{DLUGOSC[1]} s")
    historia = sum(b - a for a, b, x in osi if x["hi"])
    if historia > HISTORIA_MAX:
        bledy.append(f"lata 1900–1926: {historia:.0f} s (maks. {HISTORIA_MAX:.0f} s)")
    bez = najdluzszy_ciag(osi, lambda x: not x["br"])
    if bez[0] > BEZ_BRASA_MAX:
        bledy.append(f"{bez[0]:.0f} s bez Brasa (do {bez[1]}; maks. {BEZ_BRASA_MAX:.0f} s)")
    if any(not x["op"] for x in uj):
        bledy.append("ujęcie bez opony w tle")
    opony = [a for a, _b, x in osi if re.search(r"\btires?\b", x["kw"])]
    cisza_od = max(a for a in opony if a < start["pay_guma"])
    if cisza_od > start[W["obietnica"]]:
        bledy.append("słowo „tire” pada między punktem obietnicy a payoffem")
    for x in uj:
        if re.search(r"\bis losing\b|\bloses\b|\bschool|five hundred meals", x["kw"]):
            bledy.append(f"{x['k']}: zwrot wykluczony przez reżysera")
    if start[W["dowod"]] < start["pay_wskazowki"]:
        bledy.append("teza pada przed payoffem")
    return dict(historia=historia, bez=bez[0], cisza=start["pay_guma"] - cisza_od, obietnica=start[W["obietnica"]], odpowiedz=start["pay_linijki"],
                teza=start[W["dowod"]], bledy=bledy)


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
    for i, (akt, sc, x, sec, _o) in enumerate(plaska(kod), 1):
        if (akt, sc) != prev:
            md += [f"## {sc if akt == 0 else f'Akt {akt} · {sc}'} ({mmss(t)})", ""]
            prev = (akt, sc)
        md += [f"**{i:02d} · {mmss(t)}** · {KADR[x['kadr']]} · {MIEJSCA[x['m']][0]} — {x['opis']} *Opona: {x['op']}.*", "",
               f"> {x['kw']}", ""]
        uj.append({"nr": i, "klucz": x["k"], "sekundy": sec, "opis": f"{x['opis']} Opona: {x['op']}.", "kwestia": x["kw"],
                   "kadr": KADR[x["kadr"]], "znacznik": f"AKT {akt} · {sc}" if akt else sc.upper(), "start": round(t, 2)})
        t += sec
    dane = {"film": FILM, "wariant": kod.upper(), "tytul": W["tytul"], "scenariusz": "\n".join(md), "ujecia": uj}
    (HERE / kod).mkdir(exist_ok=True)
    (HERE / kod / "szkic.json").write_text(json.dumps(dane, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (HERE / kod / "SCENARIUSZ.md").write_text("\n".join(md), encoding="utf-8")


def main():
    wiersze, opisy, zle = [], [], False
    for kod, W in WARIANTY.items():
        zapisz(kod)
        s, r = kontrola_tempa(kod), kontrola_rezysera(kod)
        zle |= bool(s["bledy"] or r["bledy"])
        wiersze.append(f"| [{W['tytul']}]({kod}/SCENARIUSZ.md) | {mmss(s['T'])} | {s['ujec']} | {s['sr']:.1f} s | {r['historia']:.0f} s | "
                       f"{r['bez']:.0f} s | {mmss(r['obietnica'])} ({r['obietnica'] / s['T']:.0%}) | {mmss(r['odpowiedz'])} "
                       f"({r['odpowiedz'] / s['T']:.0%}) | {s['gagi']} | {len(s['bledy']) + len(r['bledy'])} |")
        opisy += [f"## {W['tytul']}", "", W["podejscie"], "", f"- Mocne: {W['mocne']}.", f"- Słabe: {W['slabe']}.", ""]
        print(f"[{kod.upper()}] {mmss(s['T'])} | ujęć {s['ujec']} | śr. {s['sr']:.2f} s | słów {s['slow']} | Z+D {s['zd']:.0%} | plener "
              f"{s['plener']:.0%} | dek. {s['dek']} | gagi {s['gagi']}, przerwa {s['gag_przerwa']:.0f} s | historia {r['historia']:.0f} s | bez "
              f"Brasa {r['bez']:.0f} s | obietnica {r['obietnica'] / s['T']:.0%} | odpowiedź {r['odpowiedz'] / s['T']:.0%} | teza "
              f"{r['teza'] / s['T']:.0%} | bez „tire” {r['cisza']:.0f} s")
        for b in s["bledy"] + r["bledy"]:
            print("  BŁĄD:", b)
    trafy, ile = powtorzenia()
    print(f"powtórzenia z innych filmów ({ile} kwestii): {len(trafy)}")
    for tr in trafy:
        print("  ", *tr, sep=" | ")
    md = ["# Szkice ujęć: He Quit the Michelin Guide. It Put Him Back.", "",
          "Trzy drogi od tego samego haka do tego samego payoffu. Hak (0:00–0:38) i payoff z oponami są zatwierdzone przez reżysera "
          "22.12.2026, więc są wspólne; różni się wszystko pomiędzy.", "", f"Idea (pada dopiero w payoffie): **{IDEA_PL}**", "",
          "| Szkic | Długość | Ujęć | Śr. ujęcie | Lata 1900–1926 | Najdłużej bez Brasa | Punkt obietnicy | Odpowiedź od | Gagi | "
          "Błędy |", "|---|---|---|---|---|---|---|---|---|---|", *wiersze, "", *opisy,
          "Zero błędów znaczy tyle, że szkic trzyma zasady pracowni i zmierzalne uwagi reżysera. Czy to dobry scenariusz, ocenia reżyser. "
          "Czasy są policzone z tempa lektora; pauzy oddechowe i efekty mogą dodać 10–15 s, a tekstu nikt pod nie nie dopisuje.", ""]
    (HERE / "SZKICE.md").write_text("\n".join(md), encoding="utf-8")
    sys.exit(1 if zle or trafy else 0)


if __name__ == "__main__":
    main()
