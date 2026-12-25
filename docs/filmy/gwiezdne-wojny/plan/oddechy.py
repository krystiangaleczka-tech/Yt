"""Oddechy filmu: pauzy 1–2 s, w których gra rekwizyt, a nie cisza (reżyser 22.12.2026, cel audio 8:20–8:30).

  python3 docs/filmy/gwiezdne-wojny/plan/oddechy.py                      — długość planu i tabela dla różnych temp lektora
  python3 docs/filmy/gwiezdne-wojny/plan/oddechy.py <katalog lektora>    — po nagraniu: prawdziwa długość i nowe przerwy

Zatwierdzony szkic D zostaje bez zmian. Ta warstwa zmienia tylko przerwy głosu po wybranych ujęciach. „Przerwa” to czas od ostatniego słowa
kwestii do pierwszego słowa następnej. Po nagraniu lektora przerwy liczą się od nowa z prawdziwych długości kwestii.

Reżyser 22.12.2026: „zablokuj ratowanie czasu zaworami do średniej 1,1 s ciszy — wolę skorygować tempo głosu niż rozwlec film pauzami”.
Dlatego `zawory` nie podniosą średniej przerwy ponad 0,75 s (rozdział „Retencja”), a gdy film i tak wychodzi za krótki, skrypt podaje, o ile
wolniej ma mówić głos (`tempo_glosu`). Obróbka nie zwalnia mowy poniżej 0,97: mocniej rozciągnięta brzmiała jak autotune (reżyser 16.11.2026).
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / "szkice"), str(HERE.parents[3] / "scripts")]
import buduj_szkice as B  # noqa: E402
import kontrola_retencji as R  # noqa: E402

CEL = (500.0, 530.0)          # od 8:20; górę podniosły dwie prośby o subskrypcję (reżyser 25.12.2026)
PROG = 480.0                  # 8:00, próg mid-rolli
SZKIC = B.plaska("d")        # zatwierdzony szkic; dane.py i buduj.py podmieniają potem B.plaska na oś planu
SREDNIA_MAX = R.PRZERWA_SREDNIA   # 0,75 s: wyżej zawory nie wchodzą
TEMPO_MIN = 0.97              # najwolniejsza obróbka głosu (docos/lektor_studio.py)
OGON_MAX = 4.0                # ostatnie ujęcie: ile obrazu po ostatnim słowie filmu

# klucz ujęcia: (przerwa głosu w sekundach, co w niej gra). Rekwizyt rusza zaraz po ostatnim słowie i kończy najpóźniej 0,7 s przed cięciem.
ODDECHY = {
    "d_pytanie": (1.2, "oba rogi naklejki ONE odskakują naraz; Lucas zastyga z dłońmi na dwóch końcach okładki, muzyka milczy"),
    "flash_odmowa": (1.0, "odcięty dziób rakiety toczy się po marmurze do buta Lucasa"),
    "studia_nie": (1.0, "trzeci urzędnik z rozpędu stempluje Lucasowi kapelusz"),
    "prawa_zabawki": (1.8, "Lucas nakrywa kosz kapeluszem i bardzo wolno wychodzi; kurtyna"),
    "d_budzet": (1.2, "Lucas odwraca jedyny banknot i sprawdza, czy z drugiej strony nie ma drugiego"),
    "sub_prosba": (1.0, "pieczątka YES odskakuje, cała widownia trzyma kartki w górze"),
    "d_kokpit": (1.6, "stróż dokłada na taczkę własny budzik, budzik dzwoni; kurtyna"),
    "szpital": (1.6, "ból puszcza: Lucas opada na poduszkę, a taśma z zapisem serca się uspokaja; słychać tylko zegar"),
    "kurtz_srodek": (1.0, "cyfra V odkleja się jako ostatnia i zjeżdża na brzeg stołu"),
    "premiera_kolejka": (1.5, "ktoś zabiera Lucasowi krzesło, dopiero wtedy Lucas się ogląda; kurtyna"),
    "d_skok": (1.2, "od uderzenia naklejką FIVE pominięte THREE i FOUR chwieją się na półce i spadają jedna po drugiej"),
    "liczenie": (1.0, "karteczka FOUR sfruwa w puste miejsce, przekrzywia się i zostaje"),
    "jeden_1999": (1.5, "okładka EPISODE ONE dobija liną do chodnika, latarki gasną jedna po drugiej; kurtyna"),
    "d_nie2008": (1.2, "roleta CLOSED spada, zacina się w połowie i opada do końca"),
    "d_prawa": (1.2, "pęknięcie w szkle biegnie od cienkiej kartki aż do krawędzi stołu"),
    "d_siodemka": (1.5, "SEVEN dociska się do mokrego atramentu i odbija podpis w lustrze; kurtyna"),
    "d_koperty": (1.0, "Lucas poprawia trzecią kopertę o milimetr"),
    "d_zdrada": (1.8, "nitka zsuwa się z palca, pieczątka opada bez dźwięku"),
    "d_plan": (1.5, "naklejki odrywają się jedna po drugiej, aż zostaje pierwsze ONE"),
    "d_pojedynek": (1.4, "ostrza się zwierają, kładka się kołysze, obaj odskakują"),
    "d_ojciec05": (1.3, "przecięte połówki kadru rozjeżdżają się i odsłaniają maszynę do pisania"),
    "d_koniec": (3.3, "wałek wraca z dzwonkiem, miejsce po numerze zostaje puste, lampa gaśnie"),
}
PUENTA = {"d_budzet", "d_nie2008", "d_prawa"}   # plan oznacza je jako puenty (limit 1,2 s)
CISZA = {"d_plan"}                                        # piąta i ostatnia dozwolona cisza (limit 2,5 s)
# korekta długości o ±0,1–0,4 s: sąsiednie ujęcia różnią się o co najmniej 0,25 s, a trzy z rzędu nie mieszczą się w 0,6 s (Wytyczne 1.9)
KOREKTA = {"d_tytul": 0.3, "serial_srodek": 0.4, "flash_wlasny": 0.3, "d_agent": -0.3, "pustynia_deszcz": 0.3, "szpital": -0.3, "kurtz_pomysl": 0.4, "kurtz_serial": 0.1,
           "kina32": 0.3, "lucas_wersja": 0.1, "kurtz_nieprawda": -0.1, "uczciwie": -0.1, "d_notatki": 0.2, "czekanie": 0.1, "czekanie_dzieci": -0.1,
           "wielkie": -0.1, "dinozaury": 0.2, "d_corka": 0.2, "d_sprzedaz": -0.1, "d_konspekty": 0.3, "d_obietnica": -0.1, "d_spotkanie": 0.1}

# to samo po nagraniu, kiedy długości kwestii są już prawdziwe (dolicza `zawory`); plan ze szkicu ich nie widzi
KOREKTA_NAGRANIA = {"serial_srodek": 0.2, "szkic_syn": 0.3, "d_trzy": 0.3, "fox_drugi": 0.3, "d_notatki": -0.5, "czekanie": 0.2, "d_koperty": -0.2, "szpital": 0.3, "d_spotkanie": 0.3, "d_plan": 0.5, "d_koniec": 0.7, "d_skok": 0.7, "sub_final": -0.4, "d_pojedynek": -0.9, "d_ojciec05": -0.5}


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
    """Przerwy po otwarciu zaworów: dolicza brakujący czas najpierw oddechom, potem reszcie, każdej do jej limitu, a średniej do 0,75 s."""
    uj, _ = szkic()
    kurt = kurtyny()
    p = [g + KOREKTA_NAGRANIA.get(u[2]["k"], 0.0) for g, u in zip(przerwy or przerwy_planu(), uj)]
    brak = min(cel - dlugosc(mowa, p), max(0.0, SREDNIA_MAX * (len(p) - 1) - sum(p[:-1])))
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


def tempo_glosu(mowa, cel=CEL[0]):
    """Ile razy wolniej ma brzmieć ta sama mowa, żeby film z przerwami planu miał `cel` (1.0 = bez zmian)."""
    p = zawory(mowa, cel=cel)
    return min(1.0, sum(mowa) / (cel - dlugosc([0.0] * len(p), p)))


def rada(mowa):
    """Co zrobić z tempem głosu przy tej długości kwestii."""
    t = tempo_glosu(mowa)
    if t >= 0.995:
        return "nic: 1.00 wystarcza"
    if t >= TEMPO_MIN - 0.002:
        return f"obróbka TEATR_TEMPO={t:.2f}"
    return f"nowe nagranie wolniejszym głosem: potrzebne {t:.2f}, a obróbka schodzi najniżej do {TEMPO_MIN}"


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


LITERY = sum(sum(c.isalpha() for c in x["kw"]) for _a, _s, x, _o in szkic()[0])


def progi():
    """(litery/s, przy których film ma 8:20; litery/s, przy których spada pod 8:00) dla przerw planu."""
    p = przerwy_planu()
    stale = dlugosc([0.0] * len(p), p)
    return LITERY / (CEL[0] - stale), LITERY / (PROG - stale)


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
    """Wiersze: (opis lektora, słowa/s, mowa, szkic bez oddechów, plan, średnia przerwa, litery/s, co z tempem głosu)."""
    _uj, stare = szkic()
    out = []
    for opis, v in (("założenie szkicu", None), ("„NVIDIA” bez przyspieszenia, wyliczone", 11.1),
                    ("tak nagrane są „NVIDIA” i „Pierwszy cesarz”", 12.0), ("jeszcze o 4 % szybciej", 12.5)):
        m = mowa_liter(v) if v else mowa_szkicu()
        z = zawory(m)
        out.append((opis, sum(B.liczba_slow(x["kw"]) for _a, _s, x, _o in _uj) / sum(m), sum(m), dlugosc(m, stare), dlugosc(m, z), srednia(z),
                    LITERY / sum(m), rada(m)))
    return out


def main():
    if len(sys.argv) > 1:
        m = nagrania(sys.argv[1])
        p0, p = przerwy_planu(), zawory(m)
        print(f"nagranie: mowa {sum(m):.1f} s | film {B.mmss(dlugosc(m, p))} | średnia przerwa {srednia(p):.2f} s | tempo głosu: {rada(m)}")
        for (_a, _s, x, _o), a, b in zip(szkic()[0], p0, p):
            if b - a > 0.02:
                print(f"  {x['k']}: przerwa {a:.2f} → {b:.2f} s")
        if dlugosc(m, p) < CEL[0] - 0.5:
            raise SystemExit("ZA KRÓTKO: najpierw tempo głosu, przerw nie wydłużamy (reżyser 22.12.2026)")
        return
    m, p = mowa_szkicu(), przerwy_planu()
    print(f"plan: {B.mmss(dlugosc(m, p))} | średnia przerwa {srednia(p):.2f} s | przerw od 1 s: {sum(x >= 0.995 for x in p)}")
    for w in tabela():
        print(f"  {w[0]}: {w[1]:.2f} sł/s ({w[6]:.1f} lit./s), mowa {w[2]:.0f} s | szkic {B.mmss(w[3])} | film {B.mmss(w[4])} (śr. {w[5]:.2f} s) | {w[7]}")
    print("progi: 8:20 do {:.1f} lit./s, 8:00 do {:.1f} lit./s".format(*progi()))


if __name__ == "__main__":
    main()
