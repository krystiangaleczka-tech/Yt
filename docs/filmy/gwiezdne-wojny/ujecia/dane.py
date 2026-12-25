"""Rozpiska całego filmu o „Gwiezdnych wojnach”: 88 ujęć szkicu D, czytana przez silnik, Studio, dźwięk i kontrole.

Nic się tu nie powtarza ręcznie. Skąd co się bierze:
  ../szkice/     zatwierdzone kwestie, kolejność, kadry, łańcuch ALE/DLATEGO, pętle
  ../plan/       miejsca i warianty, akcja ujęć 1–36, oddechy między kwestiami
  dalsze.py      akcja ujęć 37–88
Dopóki nie ma nagrań lektora (output/gwiezdne-wojny/lektor_en), czasy liczą się z tempa szkicu; potem z prawdziwych kwestii.
"""
import importlib.util
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FILM = HERE.parent
REPO = HERE.parents[3]
sys.path.insert(0, str(FILM / "plan"))
import oddechy as O  # noqa: E402
from miejsca import DLONIE, MIEJSCA, WARIANT  # noqa: E402
from pierwsze3 import UJECIA as PIERWSZE  # noqa: E402

_s = importlib.util.spec_from_file_location("gw_dalsze", HERE / "dalsze.py")
_m = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_m)
OPIS = {**PIERWSZE, **_m.UJECIA}          # klucz → war, kam, zd, napis, dzw, lacz, kto

JEZYK = "en"                              # film tylko po angielsku
LEKTOR = REPO / "output/gwiezdne-wojny/lektor_en"
TEMPO_EN = O.B.TEMPO
BEZ_NAGRAN = [False]

SLOWNIE = {
    "1975": "nineteen seventy-five", "1977": "nineteen seventy-seven", "1978": "nineteen seventy-eight", "1980": "nineteen eighty",
    "1981": "nineteen eighty-one", "1993": "nineteen ninety-three", "1999": "nineteen ninety-nine", "2012": "twenty twelve",
}

SZKIC = O.szkic()[0]                      # [(akt, sekwencja, ujęcie, start głosu)]
KOLEJNOSC = [x["k"] for _a, _s, x, _o in SZKIC]
X = {x["k"]: x for _a, _s, x, _o in SZKIC}
START = {x["k"]: o for _a, _s, x, o in SZKIC}

ODDECH_OPIS = {k: v[1] for k, v in O.ODDECHY.items()}   # co gra w ciszy po kwestii

HAK = {x["k"] for a, _s, x, _o in SZKIC if a == 0}
POWAGA = {"szpital", "brackett_smierc", "lucas_sam", "d_zdrada", "d_nowego"}   # bez gagów i akcentów muzycznych
KRYZYS = {"fox_stop", "pustynia_deszcz", "hala_smiech", "ilm_garstka", "montaz_kosz", "finansuje"}
AKCJA = {"d_sekret", "d_calosc", "d_cztery", "flash_chce", "flash_odmowa", "flash_wlasny", "forteca", "fox_efekty", "ilm_magazyn", "fox_stop", "d_budzet",
         "pustynia_deszcz", "ilm_garstka", "montaz_kosz", "fox_nie", "premiera_kolejka", "finansuje", "d_skok", "lucas_wersja", "wielkie",
         "dinozaury", "d_nie2008", "d_sterowanie", "d_sprzedaz", "d_trzy2026", "d_bilans"}

RETENCJA = O.B.modul("d")["RETENCJA"]     # idea, makro, pętle, obietnica, łączniki, stawka, puenty, cisza, kurtyny
RETENCJA["puenta"] = RETENCJA["puenta"] | O.PUENTA
RETENCJA["cisza"] = RETENCJA["cisza"] | O.CISZA

OPIS_AKTU = {
    0: "Najkrótsza wersja całej historii: Lucas mówi, że miał wszystko od początku, a pierwszy scenariusz i numery na okładce mówią co innego.",
    1: "Lucas chce cudzego bohatera, dostaje odmowę i wymyśla własnego. Fox się zgadza, bo wierzy w człowieka, i oddaje prawa, które uważa za nic niewarte.",
    2: "Trzy scenariusze to trzy różne historie. Fox zamraża projekt, a film powstaje z odpadów: z lampy błyskowej i części samolotów.",
    3: "Deszcz, śmiech ekipy, szpital, zły montaż. Lucas i Kurtz chcą dopisać numer ze środka, Fox się boi, więc film wchodzi do kin bez numeru.",
    4: "Czarny charakter zostaje ojcem bohatera, a sequel przeskakuje z dwójki na piątkę. Pierwszy film dostaje dopisaną czwórkę, a o plan kłócą się Lucas i Kurtz.",
    5: "Trzy puste okładki czekają szesnaście lat: na dzieci i na komputery.",
    6: "Lucas sam mówi „nie” dalszym częściom, potem cofa to „nie”, a na końcu wybiera córkę i sprzedaje firmę razem z prawami, których nikt nie chciał.",
    7: "Ostatnią odmowę w tej historii dostaje jej autor. Plany były, było ich kilka i każdy ktoś przekreślił.",
}


def temat_muzyki(klucz):
    """Temat muzyki ujęcia: zmiana co najwyżej ok. 75 s, prolog i finał mają ten sam motyw maszyny."""
    akt = next(a for a, _s, x, _o in SZKIC if x["k"] == klucz)
    if klucz in POWAGA:
        return "cisza"
    if klucz in KRYZYS:
        return "kryzys"
    if klucz in ("sub_final", "d_plan", "d_pojedynek", "d_ojciec05", "d_koniec", "d_bilans"):
        return "maszyna"
    if klucz in ("sub_liczba", "sub_prosba"):
        return "pisanie"
    if MIEJSCA[WARIANT[klucz][0]][1] == "Kalifornia":
        return "ranczo"
    if akt == 2:
        return "pisanie" if klucz.startswith("szkic") or klucz in ("d_trzy", "d_jeden", "d_dwa") else "zlom"
    return {0: "maszyna", 1: "serial", 3: "serial", 4: "numery", 5: "ranczo", 6: "kontrakt", 7: "odmowa"}[akt]


# --- czasy -----------------------------------------------------------------------------------------------------------

def kwestia(dzwiek):
    m = re.search(r'Lektor EN:\s*"([^"]+)"', dzwiek or "")
    return m.group(1) if m else ""


def slowa_kwestii(t):
    for a, b in SLOWNIE.items():
        t = re.sub(rf"(?<!\w){re.escape(a)}(?!\w)", b, t)
    return re.findall(r"[a-zA-Z0-9']+", t)


PRZESUN = max(0.0, -START[KOLEJNOSC[0]])   # przed pierwszą klatką nie ma czego wyprzedzać: ujemny start uciąłby pierwsze słowo filmu
START[KOLEJNOSC[0]] += PRZESUN              # głos rusza z obrazem, a pierwsze ujęcie jest o tyle dłuższe (_os), więc oddech po kwestii zostaje
KLUCZ_KWESTII = {x["kw"]: k for k, x in X.items()}
_META = {}


def _meta(klucz):
    """Nagranie kwestii ujęcia ({"text", "duration"}) albo None; nagranie innego tekstu się nie liczy."""
    if BEZ_NAGRAN[0]:
        return None
    if klucz not in _META:
        p = LEKTOR / f"{klucz}.json"
        m = json.loads(p.read_text(encoding="utf-8")) if p.exists() else None
        _META[klucz] = m if m and m.get("text") == X[klucz]["kw"] else None
    return _META[klucz]


def nagranie(dzwiek):
    k = KLUCZ_KWESTII.get(kwestia(dzwiek))
    m = _meta(k) if k else None
    return float(m["duration"]) if m else None


def okno_tempa(dzwiek, hak=False):
    """(start głosu od początku ujęcia, długość kwestii) przy tempie szkicu."""
    txt = kwestia(dzwiek)
    return (START[KLUCZ_KWESTII[txt]], O.B.liczba_slow(txt) / TEMPO_EN) if txt else (0.0, 0.0)


def okno_kwestii(dzwiek, hak=False):
    start, dl = okno_tempa(dzwiek)
    return (start, nagranie(dzwiek) or dl)


def slowa_nagrania(dzwiek):
    """Początki kolejnych słów w nagraniu (z <klucz>.slowa.json) albo None."""
    import difflib
    k = KLUCZ_KWESTII.get(kwestia(dzwiek))
    p = LEKTOR / f"{k}.slowa.json"
    if not k or not _meta(k) or not p.exists():
        return None
    norm = lambda s: re.sub(r"[^a-z0-9']", "", s.lower())  # noqa: E731
    ws = [norm(s) for s in slowa_kwestii(X[k]["kw"])]
    rt = [(norm(s), w["a"]) for w in json.loads(p.read_text(encoding="utf-8"))["slowa"] for s in slowa_kwestii(w["w"])]
    m = {}
    for a, b, n in difflib.SequenceMatcher(a=ws, b=[x[0] for x in rt], autojunk=False).get_matching_blocks():
        m.update({a + j: rt[b + j][1] for j in range(n)})
    if not m:
        return None
    znane, out = sorted(m.items()), []
    for i in range(len(ws)):
        lo = max(((a, v) for a, v in znane if a <= i), default=(-1, 0.0))
        hi = min(((a, v) for a, v in znane if a > i), default=(len(ws), nagranie(dzwiek)))
        out.append(m[i] if i in m else lo[1] + (hi[1] - lo[1]) * (i - lo[0]) / (hi[0] - lo[0]))
    return out


def _snd(k):
    return f'Lektor EN: "{X[k]["kw"]}"'


def chwila(k, kotwica):
    """Sekunda od początku ujęcia: 0 albo słowo lektora („słowo:2” = drugie wystąpienie); po nagraniu z prawdziwych słów."""
    if kotwica == 0:
        return 0.0
    slowo, _, ktore = str(kotwica).partition(":")
    ws = [w.lower() for w in slowa_kwestii(X[k]["kw"])]
    szukane = [w.lower() for w in slowa_kwestii(slowo)]
    traf = [i for i in range(len(ws)) if ws[i:i + len(szukane)] == szukane]
    if len(traf) < int(ktore or 1):
        raise ValueError(f"{k}: słowa „{kotwica}” nie ma w kwestii")
    i = traf[int(ktore or 1) - 1]
    real = slowa_nagrania(_snd(k))
    return max(0.0, START[k] + (real[i] if real else i * okno_kwestii(_snd(k))[1] / len(ws)))


def _os():
    """[sekundy ujęcia] w kolejności filmu: oddechy planu, a po nagraniu całości długości z prawdziwych kwestii."""
    mowa = [okno_kwestii(_snd(k))[1] for k in KOLEJNOSC]
    komplet = all(_meta(k) for k in KOLEJNOSC)
    sek = [round(r[3], 1) for r in O.os_planu(mowa, O.zawory(mowa) if komplet else None)]
    return [round(sek[0] + PRZESUN, 1)] + sek[1:]


# --- rozpiska --------------------------------------------------------------------------------------------------------

def _pl(x):
    return f"{x:.1f}".replace(".", ",")


def _opis(k):
    u = OPIS[k]
    zd = [f"{_pl(chwila(k, a))} s {'na „' + str(a).split(':')[0] + '” ' if a else ''}{t.rstrip('.')}" for a, t in u["zd"]]
    if k in O.ODDECHY:
        zd.append(f"{_pl(sum(okno_kwestii(_snd(k))))} s oddech: {O.ODDECHY[k][1]}")
    reszta = [f"Kamera: {u['kam'].rstrip('.')}"]
    if u["napis"] != "—":
        reszta.append(f"Napisy: {u['napis']}")
    if u.get("kto"):
        reszta.append(f"Kto w kadrze: {u['kto'].rstrip('.')}")
    return " · ".join(["; ".join(zd)] + reszta)


def _dzwiek(k):
    return f'{_snd(k)} · Dźwięk: {OPIS[k]["dzw"]}'


def _akty():
    sek = dict(zip(KOLEJNOSC, _os()))
    out = []
    for nr, tytul, _sceny in O.B.WARIANTY["d"]["akty"]:
        klucze = [x["k"] for a, _s, x, _o in SZKIC if a == nr]
        sceny = []
        for k in klucze:
            m, w = WARIANT[k]
            wiersz = (k, X[k]["kadr"], X[k]["ruch"], sek[k], _opis(k), _dzwiek(k))
            if sceny and sceny[-1][2] == m:
                if sceny[-1][3] != w:
                    sceny[-1][1].append((MIEJSCA[m][6][w][0], []))
                    sceny[-1][3] = w
                sceny[-1][1][-1][1].append(wiersz)
            else:
                sceny.append([MIEJSCA[m][0], [(MIEJSCA[m][6][w][0], [wiersz])], m, w])
        out.append((nr, tytul, OPIS_AKTU[nr],
                    [(n, f"{MIEJSCA[m][4]}. Światło: {MIEJSCA[m][6][WARIANT[bt[0][1][0][0]][1]][1]}.", bt) for n, bt, m, _w in sceny]))
    return out


AKTY = _akty()

# (rodzaj, wejście, wyjście) — „ciąg” = to samo miejsce i chwila; „skok: …” = co przenosi widza
CIAGLOSC_UJEC = {}
for _k in KOLEJNOSC:
    _u = OPIS[_k]
    _r, _t = _u["lacz"]
    CIAGLOSC_UJEC[_k] = ("ciąg" if _r == "ciąg" else f"skok: {_t}", (f"{_t}; " if _r == "ciąg" else "") + _u["zd"][0][1].rstrip("."),
                         O.ODDECHY[_k][1] if _k in O.ODDECHY else _u["zd"][-1][1].rstrip("."))

PRZEMIANY = {}            # klucz → [(wycinek przed, wycinek po)] — dopisywane razem z rysunkiem ujęć
WEJSCIA_W_UJECIU = {      # klucz → postacie, które wchodzą albo wychodzą w trakcie ujęcia i jak
    "d_inny": ("duch",),                                 # wyskakuje na sprężynie zza prawego brzegu płótna
    "forteca": ("pierwszy chłop", "drugi chłop"),        # zjeżdżają ze zbocza za wysoką trawę
    "studia_nie": ("urzędnik 1", "urzędnik 2", "urzędnik 3"),  # wstają zza parapetu okienka i siadają z powrotem
    "d_trzy": ("Lucas",),                                # wychodzi zza trzeciej okładki w szparę między okładkami
    "ilm_magazyn": ("studentka", "brodacz", "człowiek z basenem"),  # wchodzą z parkingu i znikają w głębi hali
    "d_kokpit": ("stróż",),                              # wychyla się spod skrzydła
    "premiera_kolejka": ("Lucas",),                      # wjeżdża w kadr od dołu razem z wnętrzem baru (kamera się cofa)
}
WEJSCIA_NA_CIECIU = {     # klucz → postacie, które mimo „ciągu” pojawiają się albo znikają na cięciu
    "prawa_zabawki": ("urzędnik Foxa",),                 # Ladd wychodzi w prawo, jego miejsce zajmuje urzędnik
    "d_budzet": ("Ladd", "Lucas", "sekretarka"),         # inny dzień: przyszli Ladd i Lucas, sekretarki już nie ma, zarząd dalej zamarznięty
    "montaz_troje": ("Lucas", "Marcia Lucas", "Richard Chew", "Paul Hirsch"),  # inny dzień przy tym samym stole: nowa trójka montażystów
    "kurtz_pomysl": ("Marcia Lucas", "Richard Chew", "Paul Hirsch", "Lucas", "Gary Kurtz"),  # inny dzień przy tym samym stole
    "premiera_kolejka": ("bileter",) + tuple(f"widz {i}" for i in range(1, 16)),  # ta sama fasada, dzień premiery: kolejka już stoi
    "brackett_duch": ("Leigh Brackett",),                # ta sama maszyna z bliska: kadr mieści tylko kartkę w wałku
    "d_szostka": ("Gary Kurtz",),                        # ten sam regał, półka wyżej niż głowa Kurtza
    "uczciwie": ("Lucas",),                              # kamera zjeżdża z najwyższej półki, Lucas czeka na dole
    "d_prawa": ("Iger",),                                # zbliżenie na stół: Iger stoi dalej, poza prawym brzegiem kadru
    "d_ochrona": ("olbrzym", "Iger"),                    # kadr się otwiera: Iger stoi, gdzie stał, a olbrzym pochyla się z góry
}


def ujecia(akt=None):
    """Płaska lista ujęć: (akt, nr w akcie, klucz, kadr, ruch, sekundy, opis, dźwięk)."""
    out = []
    for n, _t, _o, sceny in AKTY:
        k = 0
        for _s, _p, beaty in sceny:
            for _b, shots in beaty:
                for klucz, kadr, ruch, sec, opis, dzwiek in shots:
                    k += 1
                    if akt is None or akt == n:
                        out.append((n, k, klucz, kadr, ruch, sec, opis, dzwiek))
    return out


def kontrola_rytmu(rows=None):
    """Rytm (Wytyczne 1.9, zasady 8.12.2026) i akcja: 2–3 wydarzenia na słowach, gag kończy się przed cięciem, dłoń ma właściciela."""
    rows, uw = rows or ujecia(), []
    if [r[2] for r in rows] != KOLEJNOSC or set(OPIS) != set(KOLEJNOSC):
        uw.append(f"rozpiska inna niż szkic: {set(OPIS) ^ set(KOLEJNOSC)}")
    for i, r in enumerate(rows):
        k, sec, u = r[2], r[5], OPIS[r[2]]
        if i and abs(sec - rows[i - 1][5]) < 0.245:
            uw.append(f"{k}: prawie ta sama długość co poprzednie ujęcie ({rows[i - 1][5]} i {sec} s)")
        if i >= 2 and max(x[5] for x in rows[i - 2:i + 1]) - min(x[5] for x in rows[i - 2:i + 1]) < 0.595:
            uw.append(f"{k}: trzy ujęcia z rzędu w przedziale 0,6 s")
        try:
            tz = [chwila(k, z[0]) for z in u["zd"]]
        except ValueError as e:
            uw.append(str(e))
            continue
        if u["zd"][0][0] != 0 or not 2 <= len(tz) <= 3:
            uw.append(f"{k}: ma być akcja od pierwszej klatki i 2–3 wydarzenia")
        if any(b - a < 0.6 for a, b in zip(tz, tz[1:])):
            uw.append(f"{k}: wydarzenia nakładają się {[round(x, 1) for x in tz]}")
        if tz[-1] > sec - 1.0:
            uw.append(f"{k}: ostatnie wydarzenie {tz[-1]:.1f} s, cięcie {sec} s, gag nie zdąży")
        if u["war"] != WARIANT[k][1]:
            uw.append(f"{k}: wariant {u['war']}, a miejsca.py mówi {WARIANT[k][1]}")
        if (k in DLONIE or re.search(r"\b(dło|palc|pięś|kciuk)", " ".join(z[1] for z in u["zd"]).lower())) and not u.get("kto"):
            uw.append(f"{k}: dłoń bez właściciela (Wytyczne 1.41)")
        if i and u["lacz"][0] == "ciąg" and WARIANT[k][0] != WARIANT[rows[i - 1][2]][0]:
            uw.append(f"{k}: „ciąg”, a poprzednie ujęcie jest w innym miejscu")
        if k in POWAGA and re.search(r"spada na nos|chrupn|klapn", " ".join(z[1] for z in u["zd"]).lower()):
            uw.append(f"{k}: gag w scenie poważnej")
    sr = sum(r[5] for r in rows) / len(rows)
    if not 5.0 <= sr <= 6.5:
        uw.append(f"średnia długość ujęcia {sr:.2f} s poza 5,0–6,5 s")
    return uw


if __name__ == "__main__":
    _rows = ujecia()
    _uw = kontrola_rytmu(_rows)
    print(f"rozpiska: {len(_rows)} ujęć, {O.B.mmss(sum(r[5] for r in _rows))}, śr. {sum(r[5] for r in _rows) / len(_rows):.2f} s, "
          f"Z+D {sum(r[3] in ('Z', 'D') for r in _rows) / len(_rows):.0%}, uwagi rytmu: {len(_uw)}")
    for _x in _uw:
        print("  UWAGA:", _x)
    sys.exit(1 if _uw else 0)
