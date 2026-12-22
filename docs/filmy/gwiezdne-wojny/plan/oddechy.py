"""Oddechy filmu: pauzy 1–2 s, w których gra rekwizyt, a nie cisza (reżyser 22.12.2026, cel audio 8:20–8:30).

  python3 docs/filmy/gwiezdne-wojny/plan/oddechy.py                      — długość planu i tabela dla różnych temp lektora
  python3 docs/filmy/gwiezdne-wojny/plan/oddechy.py <katalog lektora>    — po nagraniu: prawdziwa długość i nowe przerwy

Zatwierdzony szkic D zostaje bez zmian. Ta warstwa zmienia tylko przerwy głosu po wybranych ujęciach. „Przerwa” to czas od ostatniego słowa
kwestii do pierwszego słowa następnej. Po nagraniu lektora przerwy liczą się od nowa z prawdziwych długości kwestii: gdy film wychodzi krótszy
niż 8:20, `zawory` wydłużają najpierw oddechy, potem pozostałe przerwy, nigdy ponad limity z scripts/kontrola_retencji.py.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / "szkice"), str(HERE.parents[3] / "scripts")]
import buduj_szkice as B  # noqa: E402
import kontrola_retencji as R  # noqa: E402

CEL = (500.0, 510.0)          # 8:20–8:30
PROG = 480.0                  # 8:00, próg mid-rolli
SZKIC = B.plaska("d")        # zatwierdzony szkic; dane.py i buduj.py podmieniają potem B.plaska na oś planu
OGON_MAX = 4.0                # ostatnie ujęcie: ile obrazu po ostatnim słowie filmu

# klucz ujęcia: (przerwa głosu w sekundach, co w niej gra). Rekwizyt rusza zaraz po ostatnim słowie i kończy najpóźniej 0,7 s przed cięciem.
ODDECHY = {
    "d_cztery": (1.2, "ostatnia, największa pieczątka spada na okładkę i okładka zwija się jak naleśnik na przedramionach Lucasa"),
    "d_pytanie": (1.5, "oba rogi naklejki ONE odskakują naraz; Lucas zastyga z dłońmi na dwóch końcach okładki, muzyka milczy"),
    "d_tytul": (1.0, "tytuł zrywa się z drugiego gwoździa i spada na marmur"),
    "flash_odmowa": (1.0, "odcięty dziób rakiety toczy się po marmurze do buta Lucasa"),
    "studia_nie": (1.0, "trzeci urzędnik z rozpędu stempluje Lucasowi kapelusz"),
    "prawa_zabawki": (1.8, "Lucas nakrywa kosz kapeluszem i bardzo wolno wychodzi; kurtyna"),
    "d_budzet": (1.2, "Lucas odwraca jedyny banknot i sprawdza, czy z drugiej strony nie ma drugiego"),
    "d_kokpit": (1.6, "stróż dokłada na taczkę własny budzik, budzik dzwoni; kurtyna"),
    "szpital": (1.6, "Lucas wyjmuje z kieszeni jedyny banknot i kładzie go na szafce; słychać tylko zegar"),
    "kurtz_srodek": (1.0, "cyfra V odkleja się jako ostatnia i zjeżdża na brzeg stołu"),
    "premiera_kolejka": (1.5, "ktoś zabiera Lucasowi krzesło, dopiero wtedy Lucas się ogląda; kurtyna"),
    "d_skok": (1.2, "od uderzenia naklejką FIVE z półki spadają III i IV"),
    "liczenie": (1.0, "karteczka FOUR sfruwa w puste miejsce, przekrzywia się i zostaje"),
    "jeden_1999": (1.5, "okładka EPISODE ONE dobija liną do chodnika, latarki gasną jedna po drugiej; kurtyna"),
    "d_nie2008": (1.2, "roleta CLOSED spada, zacina się w połowie i opada do końca"),
    "d_prawa": (1.2, "pęknięcie w szkle biegnie od cienkiej kartki aż do krawędzi stołu"),
    "d_siodemka": (1.5, "SEVEN dociska się do mokrego atramentu i odbija podpis w lustrze; kurtyna"),
    "d_koperty": (1.0, "Lucas poprawia trzecią kopertę o milimetr"),
    "d_zdrada": (1.8, "nitka zsuwa się z palca, pieczątka opada bez dźwięku"),
    "d_plan": (1.5, "naklejki odrywają się jedna po drugiej, aż zostaje pierwsze ONE"),
    "d_koniec": (3.3, "wałek wraca z dzwonkiem, miejsce po numerze zostaje puste, lampa gaśnie"),
}
PUENTA = {"d_cztery", "d_budzet", "d_nie2008", "d_prawa"}   # plan oznacza je jako puenty (limit 1,2 s)
CISZA = {"d_plan"}                                        # piąta i ostatnia dozwolona cisza (limit 2,5 s)
# korekta długości o ±0,1–0,2 s, żeby sąsiednie ujęcia nie były równe (Rytm)
KOREKTA = {"serial_srodek": 0.4, "pustynia_deszcz": 0.3, "szpital": -0.3, "kurtz_pomysl": 0.1, "kurtz_serial": 0.1, "kina32": 0.3, "d_notatki": 0.1,
           "czekanie": 0.1, "dinozaury": 0.2, "d_konspekty": 0.3}


def szkic():
    """Ujęcia szkicu D z oznaczeniami planu: [(akt, sekwencja, ujęcie, start głosu)] i przerwy głosu ze szkicu."""
    lista, uj, przerwy = SZKIC, [], []
    for i, (a, sc, x, sec, st) in enumerate(lista):
        x = {**x, "pu": x["pu"] or x["k"] in PUENTA, "ci": x["ci"] or x["k"] in CISZA}
        nast = lista[i + 1][4] if i + 1 < len(lista) else 0.0
        uj.append((a, sc, x, st))
        przerwy.append(sec - st - B.liczba_slow(x["kw"]) / B.TEMPO + nast)
    return uj, przerwy


def kurtyny():
    return {sc[-1]["k"] for akt, _n, sc in B.WARIANTY["d"]["akty"][:-1] if akt >= 1}


def limit(x, kurt):
    if x["k"] == "d_koniec":
        return OGON_MAX
    return (R.PRZERWA_CISZA if x["ci"] else R.PRZERWA_KURTYNA if x["k"] in kurt else R.PRZERWA_PUENTA if x["pu"] else R.PRZERWA_MAX)


def przerwy_planu():
    """Przerwy planu dla tempa szkicu; ujęcia mają długości w dziesiątych sekundy, jak w szkicu."""
    uj, p = szkic()
    out = []
    for i, ((_a, _s, x, st), g) in enumerate(zip(uj, p)):
        stale = st + B.liczba_slow(x["kw"]) / B.TEMPO - (uj[i + 1][3] if i + 1 < len(uj) else 0.0)
        out.append(round(stale + ODDECHY.get(x["k"], (g, ""))[0], 1) + KOREKTA.get(x["k"], 0.0) - stale)
    return out


def zawory(mowa, przerwy=None, cel=CEL[0]):
    """Przerwy po otwarciu zaworów: dolicza brakujący czas najpierw oddechom, potem reszcie, każdej do jej limitu."""
    uj, _ = szkic()
    kurt, p = kurtyny(), list(przerwy or przerwy_planu())
    brak = cel - dlugosc(mowa, p)
    for grupa in ([i for i, u in enumerate(uj) if u[2]["k"] in ODDECHY], [i for i, u in enumerate(uj) if u[2]["k"] not in ODDECHY]):
        zapas = {i: max(0.0, limit(uj[i][2], kurt) - p[i]) for i in grupa}
        suma = sum(zapas.values())
        if brak <= 0 or not suma:
            continue
        k = min(1.0, brak / suma)
        for i, z in zapas.items():
            p[i] += z * k
        brak -= suma * k
    return p


def dlugosc(mowa, przerwy):
    uj, _ = szkic()
    return uj[0][3] + sum(mowa) + sum(przerwy)


def mowa_szkicu(tempo=None):
    uj, _ = szkic()
    return [B.liczba_slow(x["kw"]) / (tempo or B.TEMPO) for _a, _s, x, _o in uj]


def mowa_liter(litery_na_s):
    """Długość kwestii z liczby liter: słowa szkicu D są krótsze niż w innych filmach, litery porównują się uczciwiej."""
    uj, _ = szkic()
    return [sum(c.isalpha() for c in x["kw"]) / litery_na_s for _a, _s, x, _o in uj]


def os_planu(mowa=None, przerwy=None):
    """Oś jak `buduj_szkice.plaska`: [(akt, sekwencja, ujęcie, sekundy, start głosu)]."""
    uj, _ = szkic()
    mowa, przerwy = mowa or mowa_szkicu(), przerwy or przerwy_planu()
    out = []
    for i, (a, sc, x, st) in enumerate(uj):
        nast = uj[i + 1][3] if i + 1 < len(uj) else 0.0
        out.append((a, sc, x, round(st + mowa[i] + przerwy[i] - nast, 2), st))
    return out


def nagrania(katalog):
    """Prawdziwe długości kwestii z plików <klucz>.json lektora; klucz pliku = klucz ujęcia."""
    uj, _ = szkic()
    braki, out = [], []
    for _a, _s, x, _o in uj:
        p = Path(katalog) / f"{x['k']}.json"
        if not p.exists():
            braki.append(x["k"])
            continue
        out.append(float(json.loads(p.read_text())["duration"]))
    if braki:
        raise SystemExit(f"brak nagrań {len(braki)}: {', '.join(braki[:8])}")
    return out


def srednia(p):
    return sum(p[:-1]) / (len(p) - 1)


def tabela():
    """Wiersze: (opis lektora, litery/s, mowa, szkic bez oddechów, plan, plan z zaworami, średnia przerwa z zaworami)."""
    _uj, stare = szkic()
    out = []
    for opis, v in (("założenie szkicu", None), ("„NVIDIA” bez przyspieszenia, wyliczone", 11.1),
                    ("tak nagrane są „NVIDIA” i „Pierwszy cesarz”", 12.0), ("jeszcze o 4 % szybciej", 12.5)):
        m = mowa_liter(v) if v else mowa_szkicu()
        z = zawory(m)
        out.append((opis, sum(B.liczba_slow(x["kw"]) for _a, _s, x, _o in _uj) / sum(m), sum(m), dlugosc(m, stare), dlugosc(m, przerwy_planu()),
                    dlugosc(m, z), srednia(z)))
    return out


def main():
    if len(sys.argv) > 1:
        m = nagrania(sys.argv[1])
        p0, p = przerwy_planu(), zawory(m)
        print(f"nagranie: mowa {sum(m):.1f} s | plan bez zaworów {B.mmss(dlugosc(m, p0))} | z zaworami {B.mmss(dlugosc(m, p))} "
              f"| średnia przerwa {srednia(p):.2f} s")
        for (_a, _s, x, _o), a, b in zip(szkic()[0], p0, p):
            if b - a > 0.02:
                print(f"  {x['k']}: przerwa {a:.2f} → {b:.2f} s")
        if dlugosc(m, p) < CEL[0] - 0.5:
            raise SystemExit("ZA KRÓTKO mimo otwartych zaworów: obróbka lektora z TEATR_TEMPO=1.00 (bez nowego nagrania) albo dodatkowa kwestia")
        return
    m, p = mowa_szkicu(), przerwy_planu()
    print(f"plan: {B.mmss(dlugosc(m, p))} | średnia przerwa {srednia(p):.2f} s | przerw od 1 s: {sum(x >= 0.995 for x in p)}")
    for w in tabela():
        print(f"  {w[0]}: {w[1]:.2f} sł/s, mowa {w[2]:.0f} s | szkic {B.mmss(w[3])} | plan {B.mmss(w[4])} | zawory {B.mmss(w[5])} (śr. {w[6]:.2f} s)")


if __name__ == "__main__":
    main()
