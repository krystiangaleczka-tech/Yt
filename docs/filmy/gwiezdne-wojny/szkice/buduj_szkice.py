"""Buduje i sprawdza szkice ujęć D (hybryda reżysera) oraz A, B, C filmu o początkach „Gwiezdnych wojen”.

  python3 docs/filmy/gwiezdne-wojny/szkice/buduj_szkice.py                 — a|b|c|d/szkic.json, SZKICE.md, kontrola tempa i powtórzeń
  python3 scripts/kontrola_retencji.py docs/filmy/gwiezdne-wojny/szkice/b  — łańcuch napięcia (b/dane.py czyta stąd modul("b"))

Kod wyjścia 1, gdy którakolwiek kontrola ma błąd. Zero błędów znaczy tylko, że szkic trzyma zasady (długość, rytm, pętle,
powtórzenia); czy scenariusz jest dobry, ocenia reżyser. Czasy liczone z tempa lektora (2,64 słowa/s) i pauz z rozdziału „Retencja”.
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
from warianty import WARIANTY  # noqa: E402

FILM = "gwiezdne-wojny"
TEMPO = 2.64
ODDECH_START, ODDECH_KURTYNA, ODDECH_AKT, ODDECH_HAK, ODDECH_DOM = 0.2, 0.15, 0.30, -0.20, -0.30
PAUZA = {"u": 0.75, "b": 0.85, "s": 0.95, "a": 1.20}
PAUZA_HAK, PAUZA_PUENTA, PAUZA_CISZA, PAUZA_KURTYNA = 0.65, 1.0, 1.4, 1.1
KADR = {"PO": "plan ogólny", "PP": "plan pełny", "PŚ": "plan średni", "Z": "zbliżenie", "D": "detal", "TYT": "karta tytułowa"}
STOP = {"the", "a", "of", "and", "to", "in", "his", "was", "he", "it", "that", "on", "for", "with", "as", "at", "by", "from", "her",
        "is", "an", "this", "had", "were", "they", "their", "him", "she", "be", "or", "but", "so", "who", "not", "its"}


def liczba_slow(t):
    """Rok czytany jako trzy słowa („nineteen eighty-one”), reszta normalnie."""
    t = re.sub(r"\b\d{4}\b", "x x x", t)
    return len(re.findall(r"[A-Za-z0-9']+", t))


def plaska(kod):
    """Ujęcia wariantu z długością: lista (akt, sekwencja, ujęcie, sekundy, start głosu)."""
    out, uzyte = [], []
    for ia, (akt, sc, uj) in enumerate(WARIANTY[kod]["akty"]):
        for i, x in enumerate(uj):
            pierwsze_aktu = i == 0 and akt >= 2
            start = (ODDECH_START if x["k"].startswith("zap_") else ODDECH_KURTYNA if x["k"] == "kurtyna"
                     else ODDECH_AKT if pierwsze_aktu else ODDECH_HAK if akt == 0 else ODDECH_DOM)
            sec = x["sec"]
            if sec is None:
                pauza = PAUZA_KURTYNA if x["k"] == "kurtyna" else PAUZA_HAK if akt == 0 else PAUZA[x["p"]]
                if i == len(uj) - 1 and akt >= 1:
                    pauza = max(pauza, PAUZA["a"])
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
    starty = {x["k"]: s for _a, _s, x, _t, s in lista}
    x_po_kw = {x["kw"]: x["k"] for _a, _s, x, _t, _o in lista if x["kw"]}

    def ujecia(akt=None):
        licz, out = {}, []
        for a, _sc, x, sec, _st in lista:
            licz[a] = licz.get(a, 0) + 1
            if akt is None or a == akt:
                out.append((a, licz[a], x["k"], x["kadr"], x["ruch"], sec, x["opis"], f'Lektor EN: "{x["kw"]}"' if x["kw"] else ""))
        return out

    def kwestia(dzwiek):
        m = re.search(r'Lektor EN:\s*"([^"]+)"', dzwiek or "")
        return m.group(1) if m else ""

    def okno_kwestii(dzwiek, hak=False):
        kw = kwestia(dzwiek)
        return starty[x_po_kw[kw]], liczba_slow(kw) / TEMPO

    uj = [x for _a, _s, x, _t, _o in lista]
    bez_zap = [x for x in uj if not x["k"].startswith("zap_")]
    ostatnie = {sc[-1]["k"] for akt, _n, sc in W["akty"][:-1] if akt >= 1}
    retencja = {
        "idea": {"zdanie": W["idea_pl"], "proby": W["proby"], "dowod": W["dowod"], "otwarcie": uj[0]["k"], "en": W["idea_en"]},
        "makro": W["makro"], "petle": W["petle"], "obietnica": W["obietnica"],
        "lacznik": {x["k"]: x["lacz"] for x in bez_zap if x["lacz"]},
        "stawka": {x["k"] for x in bez_zap if x["st"]},
        "puenta": {x["k"] for x in bez_zap if x["pu"]},
        "cisza": {x["k"] for x in bez_zap if x["ci"]},
        "kurtyny": ostatnie,
    }
    hak = {x["k"] for a, _s, x, _t, _o in lista if a == 0}
    return dict(ujecia=ujecia, kwestia=kwestia, okno_kwestii=okno_kwestii, HAK=hak, RETENCJA=retencja)


def kontrola_tempa(kod):
    lista = plaska(kod)
    T = sum(r[3] for r in lista)
    bledy, t, osi = [], 0.0, []
    for a, sc, x, sec, _o in lista:
        osi.append((t, t + sec, x, sc))
        t += sec
    bez_zap = [r for r in lista if not r[2]["k"].startswith("zap_")]
    sr = sum(r[3] for r in bez_zap) / len(bez_zap)
    zd = sum(r[2]["kadr"] in ("Z", "D") for r in bez_zap) / len(bez_zap)
    plener = sum(r[3] for r in lista if MIEJSCA[r[2]["m"]][2]) / T
    mini, maks = WARIANTY[kod].get("min", 450), WARIANTY[kod].get("maks", 510)
    if not mini <= T <= maks:
        bledy.append(f"długość {T:.0f} s poza {mmss(mini)}–{mmss(maks)}")
    if not 5.0 <= sr <= 6.5:
        bledy.append(f"średnie ujęcie {sr:.2f} s poza 5,0–6,5 s")
    if zd < 0.25:
        bledy.append(f"zbliżenia i detale {zd:.0%} < 25 %")
    if plener < 0.15:
        bledy.append(f"plenery {plener:.0%} < 15 %")
    akcje = [o for o in osi if o[2]["ak"] and not o[2]["k"].startswith("zap_")]
    if akcje[0][0] > 20:
        bledy.append(f"pierwsza akcja w {akcje[0][0]:.0f} s (najpóźniej 0:20)")
    if sum(o[0] < 180 for o in akcje) < 3:
        bledy.append("mniej niż 3 akcje przed 3:00")
    punkty = [0.0] + [o[0] for o in akcje]
    przerwa = max(b - a for a, b in zip(punkty, punkty[1:]) if a < 180)
    if przerwa > 75:
        bledy.append(f"{przerwa:.0f} s bez akcji przed 3:00")
    min_dek = 99
    for s0 in range(0, int(T) - 119, 10):
        okno = [o for o in osi if o[1] > s0 and o[0] < s0 + 120]
        min_dek = min(min_dek, len({o[2]["m"] for o in okno}))
        if not any(MIEJSCA[o[2]["m"]][2] for o in okno):
            bledy.append(f"{s0}–{s0 + 120} s bez pleneru")
    if min_dek < 4:
        bledy.append(f"tylko {min_dek} dekoracje w 2 minutach")
    ciag, naj_ciag, prev = 0.0, (0.0, ""), None
    for a, b, x, _sc in osi:
        ciag = ciag + b - a if x["m"] == prev else b - a
        prev = x["m"]
        naj_ciag = max(naj_ciag, (ciag, x["k"]))
    if naj_ciag[0] > 30:
        bledy.append(f"ta sama dekoracja {naj_ciag[0]:.0f} s pod rząd (do {naj_ciag[1]})")
    ost, naj_gag = 0.0, (0.0, "")
    for a, b, x, _sc in osi:
        if x["gag"] or x["pow"]:
            naj_gag = max(naj_gag, (a - ost, x["k"]))
            ost = b
        if x["gag"] and x["pow"]:
            bledy.append(f"{x['k']}: gag w scenie poważnej")
    if naj_gag[0] > 27:
        bledy.append(f"{naj_gag[0]:.0f} s bez gagu poza powagą (przed {naj_gag[1]})")
    dl = [(x["k"], liczba_slow(x["kw"])) for _a, _s, x, _t, _o in lista if liczba_slow(x["kw"]) > 17]
    if dl:
        bledy.append(f"za długie kwestie: {dl}")
    ks = [x["k"] for _a, _s, x, _t, _o in lista]
    if len(ks) != len(set(ks)):
        bledy.append("powtórzony klucz ujęcia")
    kw = [x["kw"] for _a, _s, x, _t, _o in lista if x["kw"]]
    if len(kw) != len(set(kw)):
        bledy.append("powtórzona kwestia")
    if any('"' in k for k in kw):
        bledy.append("cudzysłów prosty w kwestii")
    return dict(T=T, ujec=len(lista), sr=sr, zd=zd, plener=plener, dek=min_dek, ciag=naj_ciag[0], gagi=sum(r[2]["gag"] for r in lista),
                gag_przerwa=naj_gag[0], slow=sum(liczba_slow(k) for k in kw), bledy=bledy)


def powtorzenia():
    """Wspólne ciągi trzech słów z nagranymi kwestiami innych filmów kanału (jak scripts/powtorzenia_kwestii.py)."""
    def ng(t):
        ws = re.findall(r"[a-z']+", t.lower())
        return {tuple(ws[i:i + 3]) for i in range(len(ws) - 2)}
    inne = []
    for f in sorted(glob.glob(str(ROOT / "output/*/lektor*/*.json"))):
        p = Path(f)
        if p.parts[-3] == FILM:
            continue
        m = json.loads(p.read_text(encoding="utf-8"))
        if isinstance(m, dict) and m.get("text"):
            inne.append((f"{p.parts[-3]}/{p.stem}", ng(m["text"])))
    for f in sorted(glob.glob(str(ROOT / "docs/filmy/*/ujecia/dane.py"))):  # filmy bez nagrań w repo: kwestie z rozpisek
        nazwa = Path(f).parts[-3]
        for i, kw in enumerate(re.findall(r'Lektor EN:\s*"([^"]+)"', Path(f).read_text(encoding="utf-8"))):
            inne.append((f"{nazwa}/dane#{i}", ng(kw)))
    trafy = set()
    for kod in WARIANTY:
        for _a, _s, x, _t, _o in plaska(kod):
            moje = {g for g in ng(x["kw"]) if sum(z not in STOP for z in g) >= 2}
            for skad, obce in inne:
                for g in moje & obce:
                    trafy.add((x["k"], skad, " ".join(g)))
    return sorted(trafy), len(inne)


def mmss(t):
    return f"{int(t // 60)}:{int(t % 60):02d}"


def zapisz(kod):
    W, t, uj = WARIANTY[kod], 0.0, []
    znaki = {}
    if W.get("znaczniki"):  # rzeczy do sprawdzenia przed nagraniem lektora (../fakty.py) widać w scenariuszu i w Studio
        sys.path.insert(0, str(HERE.parent))
        from fakty import PRZED_LEKTOREM
        znaki = PRZED_LEKTOREM
    md = [f"# {W['tytul']}", "", W["podejscie"], ""]
    prev = None
    for i, (akt, sc, x, sec, _o) in enumerate(plaska(kod), 1):
        if (akt, sc) != prev:
            md += [f"## {'Prolog' if akt == 0 else f'Akt {akt}'} · {sc} ({mmss(t)})", ""]
            prev = (akt, sc)
        md += [f"**{i:02d} · {mmss(t)}** · {KADR[x['kadr']]} · {MIEJSCA[x['m']][0]} — {x['opis']}", ""]
        if x["kw"]:
            md += [f"> {x['kw']}", ""]
        if x["k"] in znaki:
            md += [f"⚠ **Przed lektorem:** {znaki[x['k']]}", ""]
        uj.append({"nr": i, "klucz": x["k"], "sekundy": sec,
                   "opis": x["opis"] + (f" ⚠ PRZED LEKTOREM: {znaki[x['k']]}" if x["k"] in znaki else ""), "kwestia": x["kw"], "kadr": KADR[x["kadr"]],
                   "znacznik": f"AKT {akt} · {sc}" if akt else sc.upper(), "start": round(t, 2)})
        t += sec
    dane = {"film": FILM, "wariant": kod.upper(), "tytul": W["tytul"], "scenariusz": "\n".join(md), "ujecia": uj}
    (HERE / kod).mkdir(exist_ok=True)
    (HERE / kod / "szkic.json").write_text(json.dumps(dane, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (HERE / kod / "SCENARIUSZ.md").write_text("\n".join(md), encoding="utf-8")


def main():
    md = ["# Szkice ujęć — jak powstała idea „Gwiezdnych wojen” (D i trzy wcześniejsze: A, B, C)", "",
          "Pomysł reżysera (22.12.2026): „jak powstała idea gwiezdnych wojen (…) dlaczego wyszły 4-5-6, a potem 1-2-3”. Każdy szkic ma inny kąt, "
          "własną ideę i własną odpowiedź na to pytanie.", "",
          "Decyzja reżysera (22.12.2026): „Bierzemy szkic A jako bazę, ale przerób go na hybrydę z faktami o numeracji ze szkicu B (bez wymyślonej "
          "archiwistki)”. Druga tura (22.12.2026): tytuł „Star Wars Was Never Planned. The Numbers Prove It.”, bez wątku seriali, 8:10–8:15, mocniejszy "
          "finał o sprzedaży i konspektach. To jest **szkic D, zatwierdzony przez reżysera 22.12.2026**. A, B i C zostają tylko do porównania. Oddechy (cel 8:20–8:30) są w planie: [PLAN_3_MINUTY.md](../PLAN_3_MINUTY.md).", "",
          "| Szkic | Długość | Ujęć | Śr. ujęcie | Zbliżenia i detale | Plenery | Dekoracji w 2 min | Gagi | Błędy tempa |",
          "|---|---|---|---|---|---|---|---|---|"]
    opisy, zle = [], False
    for kod, W in WARIANTY.items():
        zapisz(kod)
        s = kontrola_tempa(kod)
        zle |= bool(s["bledy"])
        md.append(f"| [{W['tytul']}]({kod}/SCENARIUSZ.md) | {mmss(s['T'])} | {s['ujec']} | {s['sr']:.1f} s | {s['zd']:.0%} | {s['plener']:.0%} | "
                  f"co najmniej {s['dek']} | {s['gagi']} | {len(s['bledy'])} |")
        opisy += ["", f"## {W['tytul']}", "", W["podejscie"], "", f"- Mocne: {W['mocne']}.", f"- Słabe: {W['slabe']}.",
                  f"- Idea: **{W['idea_pl']}**",
                  f"- Pierwsze zdanie filmu: „{W['idea_en']}”", f"- Pytanie, które trzyma film: „{W['makro'][2]}”"]
        print(f"[{kod.upper()}] {mmss(s['T'])} | ujęć {s['ujec']} | śr. {s['sr']:.2f} s | słów {s['slow']} | Z+D {s['zd']:.0%} | plener "
              f"{s['plener']:.0%} | dek. {s['dek']} | ciąg {s['ciag']:.0f} s | gagi {s['gagi']}, przerwa {s['gag_przerwa']:.0f} s")
        for b in s["bledy"]:
            print("  BŁĄD:", b)
    trafy, ile = powtorzenia()
    print(f"powtórzenia z innych filmów ({ile} kwestii): {len(trafy)}")
    for tr in trafy:
        print("  ", *tr, sep=" | ")
    md += opisy + ["", "Zero błędów tempa znaczy tylko tyle, że szkic trzyma zasady pracowni. Czy to dobry scenariusz, ocenia reżyser. Lektora nagrywamy "
                   "dopiero na jego znak.", ""]
    (HERE / "SZKICE.md").write_text("\n".join(md), encoding="utf-8")
    sys.exit(1 if zle or trafy else 0)


if __name__ == "__main__":
    main()
