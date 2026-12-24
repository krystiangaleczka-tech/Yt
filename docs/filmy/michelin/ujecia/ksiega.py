"""Story Bible, księga świata i warsztat filmu o Brasie i przewodniku Michelin (szkic A, zatwierdzony 22.12.2026)."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
from dane import ujecia  # noqa: E402
import plan as P  # noqa: E402  (plan miejsc: odsłony, barwy, rekwizyty, które wracają)

_ROWS = ujecia()
_REF = {u[2]: f"d{u[0]:02d}_{u[1]:02d}" for u in _ROWS}


def ref(klucz):
    return _REF[klucz]


def od(klucz):
    akt, nr = next((u[0], u[1]) for u in _ROWS if u[2] == klucz)
    return [_REF[u[2]] for u in _ROWS if u[0] == akt and u[1] >= nr] + [f"d{a:02d}_*" for a in range(akt + 1, 6)]


def tylko(*klucze):
    return [ref(k) for k in klucze]


WARSZTAT = json.loads((HERE.parent / "warsztat.json").read_text(encoding="utf-8"))

BIBLIA = {
    "premise": ("Kucharz z najwyższym wyróżnieniem prosi firmę od opon, żeby zabrała je z powrotem. Dostaje zgodę na rok, a potem wraca do "
                "przewodnika wbrew sobie. Film szuka odpowiedzi, dlaczego nie może odmówić: gwiazdki mierzą, jak daleko warto jechać, a on jest "
                "powodem do jazdy, nie klientem."),
    "tone": ("Ciepły, ironiczny teatr papierowy: żart z mechanizmu, nigdy z człowieka. Cztery ujęcia (pow_laska, pow_watpliwosci, pow_presja, "
             "pow_alzacja) są całkiem poważne: bez gagów i bez muzycznych żartów."),
    "style": ("Paper Theatre 2.5D rysowany w całości kodem (uklad.py + papier.py). Barwy własne: ochra i szałwia płaskowyżu, stal i miedź kuchni, "
              "kreda i butelkowa zieleń 1900 r., bordo sal. Zero arkuszy z innych filmów."),
    "rules": ("Bez logo, ludzika, czerwonej okładki i kształtu gwiazdki przewodnika: gwiazdy są zwykłe, pięcioramienne, z papieru. Twarze lalek "
              "zmyślone. W każdym ujęciu od pierwszej klatki stoi opona, której nikt nie komentuje aż do pay_swiatla."),
    "characters": ("Sébastien Bras; jego ojciec (1999); bracia André i Édouard Michelin (1900–1926); inspektor bez twarzy; urzędnik przewodnika; "
                   "dyrektor Gwendal Poullennec; księgowy, konsultanci i kierownik drukarni; burmistrzowie; kartograf."),
    "narration": ("Lektor EN (klon głosu autora). Jedna oś: kto płaci za książkę i po co. Idea pada dopiero na końcu: najlepsza reklama opon "
                  "milczy o oponach."),
    "humor": ("Wiodący silnik humoru: dosłowność. Gwiazdy naprawdę ciążą, rachunek naprawdę owija, kucharz naprawdę jest przypięty do mapy. "
              "Drugi, cichy żart: opona ukryta w każdej dekoracji."),
}


def _miejsca():
    """Jedno miejsce księgi = jeden plik miejsca; odsłony (światło, pora, stan) z planu miejsc."""
    kolej = [k for _nr, _a, _b, x, _c, o in P.dane() for k in [P.ODSLONY[o][0]]]
    pierwsze = list(dict.fromkeys(kolej))
    sasiedzi = {m: [] for m in pierwsze}
    for a, b in zip(kolej, kolej[1:]):
        if a != b and b not in sasiedzi[a]:
            sasiedzi[a].append(b)
    out = []
    for m in pierwsze:
        ods = [(k, v) for k, v in P.ODSLONY.items() if v[0] == m]
        note = " | ".join(f"{k}: {v[2]}; {v[3]}; rekwizyt: {v[4]}; barwy {v[1]}" for k, v in ods)
        out.append({"id": m, "name": P.MIEJSCA[m][0], "note": note, "connects": sasiedzi[m]})
    return out


def _rekwizyty():
    gdzie = {x["k"]: P.ODSLONY[o][0] for _nr, _a, _b, x, _c, o in P.dane()}
    wlasc = {"Koperta TIRE COMPANY": "Sébastien Bras", "Nitki od gwiazd": "Sébastien Bras", "Książeczka z 1900 r.": "Bracia Michelin",
             "Wyrwana strona": "Sébastien Bras", "Pinezka": "Kartograf", "Kapelusz i płaszcz": "Inspektor", "Krowa": "Płaskowyż",
             "Drogowskazy": "Bracia Michelin", "Rękawiczki do jazdy": "Kierowcy"}
    out = []
    for i, (nazwa, gra) in enumerate(P.WRACA, 1):
        out.append({"id": f"r{i:02d}", "name": nazwa, "owner": wlasc[nazwa], "place": gdzie[gra[0][0]], "seeded": ref(gra[0][0]),
                    "uses": [ref(k) for k, _ in gra[1:]], "note": "; ".join(f"{ref(k)} {co}" for k, co in gra)})
    out.append({"id": "r_opona", "name": "Opona ukryta w dekoracji", "owner": "Teatr", "place": "kuchnia", "seeded": ref("hak_gwiazdy"),
                "uses": [ref(u[2]) for u in _ROWS if u[2] != "hak_gwiazdy"],
                "note": "Stoi w każdym ujęciu od pierwszej klatki; nikt jej nie komentuje do pay_swiatla (reflektory), potem uklon_opon."})
    return out


SWIAT = {
    "version": 1,
    "unitLabel": "Akt",
    # głos w każdym ujęciu: przerwy są w środku łańcucha (średnio 0,74 s) i w pięciu celowych ciszach, nie w niemych ujęciach
    "tempo": {"minSeconds": 55, "maxSeconds": 150, "maxVoiceShare": 1.0},
    "places": _miejsca(),
    "characters": [
        {"name": "Sébastien Bras", "aliases": ["Bras", "Sébastien"], "role": "Kucharz z płaskowyżu Aubrac; prosi o wyjście z przewodnika",
         "costume": "biała bluza i czapka, ochrowa chusta, szałwiowy fartuch, krótka ciemna broda", "namedIn": ["d00_*"] + od("list_bras")},
        {"name": "Michel Bras", "aliases": ["Michel"], "role": "Ojciec; gwiazda z 1999 r.",
         "costume": "biała bluza, okulary, siwe włosy, stary fartuch w pasy", "namedIn": tylko("list_ojciec")},
        {"name": "André Michelin", "aliases": ["André"], "role": "Brat od reklamy i przewodnika",
         "costume": "butelkowy tużurek, wąsy, melonik", "namedIn": od("h1_droga")},
        {"name": "Édouard Michelin", "aliases": ["Édouard"], "role": "Brat od fabryki opon",
         "costume": "piaskowa kamizelka, podwinięte rękawy, bokobrody, bez kapelusza", "namedIn": od("h1_droga")},
        {"name": "Gwendal Poullennec", "aliases": ["GWENDAL", "POULLENNEC", "Poullennec"], "role": "Dyrektor przewodnika od 2018 r.",
         "costume": "petrolowy garnitur bez krawata, krótkie ciemne włosy", "namedIn": tylko("pay_nalezy", "pay_sprzedawca")},
        {"name": "Inspektor", "aliases": [], "role": "Gość bez twarzy: płaszcz, kapelusz, gazeta", "costume": "szary prochowiec i kapelusz", "namedIn": []},
    ],
    "props": _rekwizyty(),
    "resources": [],
    "rules": [
        {"id": "z_nitki", "name": "Gwiazdy wiszą na nitkach", "from": ref("hak_gwiazdy"), "to": ref("kl_gotuje"),
         "note": "Od kl_gotuje w kuchni nie ma ani nitek, ani gwiazd."},
        {"id": "z_powaga", "name": "Ujęcia poważne", "from": ref("pow_laska"), "to": ref("z_komu"),
         "note": "pow_laska, pow_watpliwosci, pow_presja, pow_alzacja: bez gagów, bez puzonu, opona stoi w cieniu."},
        {"id": "z_opona", "name": "Oponę widać, ale nikt o niej nie mówi", "from": ref("hak_gwiazdy"), "to": ref("pay_swiatla"),
         "note": "Opona stoi w kadrze od pierwszej klatki; żadna postać na nią nie wskazuje. Wyjątek: 1900 r., gdzie opony są towarem."},
        {"id": "z_sezon", "name": "Restauracja działa od kwietnia do listopada", "from": ref("hak_gwiazdy"), "to": ref("uklon_opon"),
         "note": "Zimą i w styczniu: krzesła na stołach, garnki do góry dnem, żadnych gości."},
    ],
    "events": [
        {"at": ref("hak_gwiazdy"), "note": "Bras dźwiga gwiazdy na nitkach", "needs": ["z_nitki"]},
        {"at": ref("pow_dwie"), "note": "dwie gwiazdy wracają", "needs": ["z_nitki"]},
        {"at": ref("kl_gotuje"), "note": "Bras gotuje bez nitek", "needsOff": ["z_nitki"]},
        {"at": ref("pay_swiatla"), "note": "reflektory pokazują opony", "needsOff": ["z_opona"]},
    ],
    "threads": [
        {"id": "w_wyjscie", "title": "Czy Bras wyjdzie z przewodnika?", "setup": [ref("hak_prosba")],
         "clues": tylko("hak_powrot", "list_post", "list_klienci", "wol_tak", "pow_dwie", "b_pozwolenie", "kl_licznik"),
         "payoff": tylko("mia_gora"), "open": False},
        {"id": "w_dlaczego", "title": "Dlaczego nie może odmówić firmie od opon?", "setup": [ref("hak_pytanie")],
         "clues": tylko("m_jeden", "list_klienci", "t_towar", "mia_glos"), "payoff": tylko("pay_nalezy", "pay_wskazowki"), "open": False},
        {"id": "w_opona", "title": "Opona ukryta w każdej scenie", "setup": [ref("hak_gwiazdy")],
         "clues": tylko("hak_talerze", "list_bras", "kasa_rachunek", "h1_ksiazki"), "payoff": tylko("pay_swiatla", "uklon_opon"), "open": False},
        {"id": "w_koperta", "title": "Koperta z gwiazdami", "setup": [ref("hak_prosba")], "clues": tylko("z_komu"),
         "payoff": tylko("pay_nalezy"), "open": False},
        {"id": "w_droga", "title": "Gwiazdki mierzą drogę, nie danie", "setup": [ref("f_dokad")],
         "clues": tylko("h1_guma", "m_droga", "pay_jedna", "pay_trzy", "m_guma", "pay_linijki"), "payoff": tylko("pay_wskazowki"), "open": False},
        {"id": "w_rachunek", "title": "Kto płaci za kolacje?", "setup": [ref("h2_inspektor")],
         "clues": tylko("z_kto_placi", "kasa_rachunek", "kasa_strata", "kasa_po_co"), "payoff": tylko("mia_placa", "t_trzynascie"), "open": False},
        {"id": "w_duchy", "title": "Kim są ludzie, którzy oceniają?", "setup": [ref("h2_inspektor")],
         "clues": tylko("list_wizyty", "z_komu", "str_sasiedzi", "str_wizytowka"), "payoff": tylko("str_duchy"), "open": False},
    ],
    "spoilers": [
        {"pattern": r"\bBras\b", "notBefore": ref("list_bras"), "why": "W haku to „this chef”; nazwisko pada w 0:37"},
        {"pattern": r"\bMichelin\b", "notBefore": ref("h1_auta"), "why": "W haku i na początku aktu 1 to „a tire company”"},
        {"pattern": r"tourism|cities paid", "notBefore": ref("mia_placa"), "why": "Kto przejął rachunek, to zwrot aktu 4"},
        {"pattern": r"belong to him", "notBefore": ref("pay_nalezy"), "why": "Odpowiedź na pytanie filmu"},
        {"pattern": r"driving directions|tire ad|hiding in plain sight", "notBefore": ref("pay_wskazowki"), "why": "Payoff i idea filmu"},
    ],
    "decisions": [
        {"id": "D1", "text": "Szkic A, struktura 8:15 pod próg reklam w środku filmu; brzmienie kwestii zatwierdzone.", "at": "2026-12-22", "by": "reżyser"},
        {"id": "D2", "text": "Teza nie otwiera filmu: zostaje na payoff (pay_reklama).", "at": "2026-12-22", "by": "reżyser"},
        {"id": "D3", "text": "Ujęcie 63: „It was brand marketing. Years later, Michelin found someone else to pick up the tab.” Jeśli po nagraniu film spadnie "
                             "poniżej 8:02, brakujące sekundy idą w środkowe pauzy (49, 80; w 52 limit ciszy), na końcu w koda_auto.", "at": "2026-12-22", "by": "reżyser"},
        {"id": "D4", "text": "Plan miejsc (29 plików, 71 odsłon) z odejściami od opisów szkicu zatwierdzony: „Rób ten film”.", "at": "2026-12-24", "by": "reżyser"},
        {"id": "D5", "text": "Dłonie zawsze mają właściciela w kadrze, więc „obca rękawiczka” z ujęcia 63 to burmistrz wychylony z ciemności, a dłoń nad "
                             "dźwignią STOP w 62 należy do kierownika drukarni.", "at": "2026-12-24", "by": "Claude"},
    ],
}
