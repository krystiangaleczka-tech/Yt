"""Story Bible i księga świata filmu o Nintendo (Continuity Editor). Sprawdza je kontrola_rozpiski.py.

Odwołania mają kotwice („d00_09~oliwiark”): kontrola pilnuje, że opis tego ujęcia naprawdę zawiera to słowo.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from dane import KOLEJNOSC, ujecia  # noqa: E402
from miejsca import BAZY, GDZIE, MIEJSCA  # noqa: E402

_ROWS = ujecia()
_REF = {r[2]: f"d{r[0]:02d}_{r[1]:02d}" for r in _ROWS}
NIGDY = "d99_01"  # spoiler z tą granicą nie może paść w ogóle


def ref(klucz, slowo=""):
    return _REF[klucz] + (f"~{slowo}" if slowo else "")


def refy(slowo, *klucze):
    return [ref(k, slowo) for k in klucze]


def od(klucz):
    """Wszystkie ujęcia od podanego do końca (gdzie wolno nazwać postać)."""
    return [_REF[k] for k in KOLEJNOSC[KOLEJNOSC.index(klucz):]]


def _miejsca():
    sasiedzi = {}
    for a, b in zip(KOLEJNOSC, KOLEJNOSC[1:]):
        if GDZIE[a] != GDZIE[b]:
            sasiedzi.setdefault(GDZIE[a], []).append(GDZIE[b])
    return [{"id": m, "name": x[1][0].upper() + x[1][1:], "note": f"Paleta: {x[3]}. Tło {x[0]}: {BAZY[x[0]][0]}. Zmienia się: {x[4]}. Rekwizyt-bohater: {x[5]}." + (" Plener." if x[2] else ""),
             "connects": list(dict.fromkeys(sasiedzi.get(m, [])))} for m, x in MIEJSCA.items() if m != "zapowiedz"]


WARSZTAT = json.loads((HERE.parent / "warsztat.json").read_text(encoding="utf-8"))

BIBLIA = {
    "premise": "Firmę od kart do gry trzy razy ratuje ktoś, na kogo nikt nie liczył. Za dwoma ratunkami stoi konserwator maszyn Gunpei Yokoi, a w trzecim "
               "to on zanosi prezesowi rysunki nieznanego grafika. Plany prezesa za każdym razem kończą się długiem albo pełnym magazynem.",
    "tone": "Ciepła, lekko drwiąca bajka o fabryce: śmieszą rzeczy (ramię, księga, drzwi), nie ludzie. Noc prezesa przed bankructwem, odejście Yokoia, "
            "jego śmierć i pusty stół są całkiem poważne, bez gagów i akcentów muzycznych.",
    "style": "Paper Theatre 2.5D rysowany kodem. Trzy motywy wracają przez cały film i zmieniają stan: składane ramię, oliwiarka i regał z trzema miejscami. "
             "Każde miejsce ma własną paletę; korytarz prezesa widzimy pięć razy, za każdym razem inaczej.",
    "rules": "Bez logo i postaci z gier w kadrze: automaty stoją tyłem, kartki leżą rewersem, urządzenia są własnego projektu, nazwy tylko własnym krojem. "
             "Żadnej dłoni bez postaci w kadrze. Średnio 5–6,5 s na ujęcie, 1–2 główne akcje, bez cięć w środku ujęcia. Bez kurtyn aktów. "
             "Bez hoteli na godziny, yakuzy, awantury o czynsz i barów.",
    "characters": "Gunpei Yokoi (konserwator, potem wynalazca), Hiroshi Yamauchi (prezes), Shigeru Miyamoto (grafik), Minoru Arakawa (zięć prezesa, szef oddziału w USA), "
                  "Yoko Arakawa (córka prezesa). Epizody: urzędnik, brygadzista, szofer, prezes Sharpa, handlowcy, gracze, goście muzeum.",
    "narration": "Lektor EN, spokojny i trochę rozbawiony. Mówi tylko to, co mają źródła: przy słowach Yokoia zostaje „suspected”, „wrote”, „insisted”. "
                 "Kwestia i obraz mówią to samo w tej samej chwili.",
    "humor": "Rzeczy żyją własnym życiem: ramię samo sięga, drzwi rosną ze strachu, księga ciągnie się jak kotwica, kartki próbują iść po schodach. "
             "Powaga prezesa jest stałym tłem żartu.",
}

SWIAT = {
    "version": 1,
    "unitLabel": "Akt",
    "tempo": {"minSeconds": 40, "maxSeconds": 130, "maxVoiceShare": 1.0},  # lektor w każdym ujęciu (szkic D); oddech jest w pauzach
    "places": _miejsca(),
    "characters": [
        {"name": "Gunpei Yokoi", "aliases": ["Yokoi", "Gunpei"], "role": "Konserwator maszyn w fabryce kart, potem wynalazca", "namedIn": od("d_start"),
         "costume": "1965–66 kombinezon; od reka_awans koszula i krawat; 1980–81 garnitur z oliwiarką w kieszeni; 1995–96 siwe skronie. W prologu widać tylko plecy, bez imienia."},
        {"name": "Hiroshi Yamauchi", "aliases": ["Yamauchi", "Hiroshi"], "role": "Prezes Nintendo", "namedIn": od("d_mala"),
         "costume": "ciemny garnitur; do 1966 r. młody, od 1973 r. okulary i siwizna"},
        {"name": "Shigeru Miyamoto", "aliases": ["Miyamoto", "Shigeru"], "role": "Grafik firmy, autor nowej gry; w prologu tylko podpis STAFF ARTIST", "namedIn": od("d_wybor"),
         "costume": "kolorowy sweter, rozczochrane włosy, ołówek za uchem; na czerwonym dywanie ten sam ołówek"},
        {"name": "Minoru Arakawa", "aliases": ["Minoru"], "role": "Zięć prezesa, szef oddziału w USA", "namedIn": od("b_magazyn"),
         "costume": "jasna koszula z podwiniętymi rękawami, wąsy; od usa_srubki fartuch roboczy"},
        {"name": "Yoko Arakawa", "aliases": ["Yoko"], "role": "Córka prezesa, żona Minoru Arakawy", "namedIn": od("usa_srubki"), "costume": "chusta na włosach, robocza koszula w kratę"},
        {"name": "Mario Segale", "aliases": ["Segale"], "role": "Właściciel magazynu; w filmie tylko jego nazwisko na tabliczce", "namedIn": od("usa_mario"), "costume": "nie gra w kadrze"},
    ],
    "props": [
        {"id": "oliwiarka", "name": "Oliwiarka Yokoia", "owner": "Gunpei Yokoi", "place": "korytarz", "seeded": ref("d_niesie", "oliwiark"),
         "uses": refy("oliwiark", "d_start", "reka_awans", "d_drzwi", "usa_bilans", "yo_stol")},
        {"id": "ramie", "name": "Składane ramię z listewek", "owner": "Gunpei Yokoi", "place": "warsztat65", "seeded": ref("plan_zasiew", "listewk"),
         "uses": [ref("reka_warsztat", "listewk")] + refy("rami", "reka_chwyt", "reka_wezwanie", "reka_drzwi", "reka_rozkaz", "reka_zaklad", "reka_nazwa", "reka_awans",
                                                          "d_regal", "dlug_lata", "auto_dwa", "art_rym", "d_trzeci", "yo_stol", "mu_koniec")},
        {"id": "regal", "name": "Regał z trzema wgłębieniami i lampkami", "owner": "Hiroshi Yamauchi", "place": "gabinet", "seeded": ref("d_regal", "regał"),
         "uses": [ref("dlug_lata", "regale")] + refy("regału", "auto_dwa", "d_trzeci")},
        {"id": "tablica_plans", "name": "Tablica PLANS", "owner": "Hiroshi Yamauchi", "place": "gabinet_noc", "seeded": ref("plan_upadek", "PLANS"),
         "uses": refy("PLANS", "reka_rozkaz", "reka_zaklad", "auto_dwa", "d_trzeci", "mu_koniec")},
        {"id": "ksiega_dlugow", "name": "Księga długów", "owner": "Hiroshi Yamauchi", "place": "biurko", "seeded": ref("dlug_suma", "księga długów"),
         "uses": refy("księga", "dlug_lata", "auto_splata")},
        {"id": "kalkulator", "name": "Kieszonkowy kalkulator", "owner": "Gunpei Yokoi", "place": "pociag", "seeded": ref("auto_pociag", "kalkulator"),
         "uses": refy("kalkulator", "auto_pomysl", "auto_sharp")},
        {"id": "kieszonkowa_gra", "name": "Kieszonkowa gra (własny projekt, bez znaków)", "owner": "Gunpei Yokoi", "place": "warsztat80", "seeded": ref("d_zebranie", "pudełeczko"),
         "uses": [ref("auto_gra", "gierce"), ref("auto_dwa", "kieszonkową grę")]},
        {"id": "kartki", "name": "Kartki Miyamoto, zawsze rewersem do nas", "owner": "Shigeru Miyamoto", "place": "deska81", "seeded": ref("art_malarz", "kartki"),
         "uses": refy("kart", "d_niesie", "d_wybor", "art_szkice", "d_drzwi", "art_rym", "art_popeye", "d_trzeci")},
        {"id": "dzwignia", "name": "Dźwignia światła w magazynie", "owner": "Minoru Arakawa", "place": "magazyn_usa", "seeded": ref("b_magazyn", "dźwignię światła"),
         "uses": refy("dźwignię światła", "usa_budzi", "usa_bilans")},
        {"id": "szyld_branch", "name": "Szyld AMERICAN BRANCH", "owner": "Minoru Arakawa", "place": "ulica_usa", "seeded": ref("b_rodzina", "AMERICAN BRANCH"),
         "uses": refy("AMERICAN BRANCH", "usa_kolejka")},
        {"id": "czapka", "name": "Czapka szofera", "owner": "szofer", "place": "podjazd80", "seeded": ref("auto_grypa", "czapka"), "uses": refy("czapka", "auto_yokoi")},
        {"id": "plytka_drazek", "name": "Płytka z wielkim drążkiem", "owner": "Gunpei Yokoi", "place": "warsztat80", "seeded": ref("kz_kieszen", "drążkiem"), "uses": refy("krzyżak", "kz_krzyz")},
    ],
    "resources": [
        {"id": "dlug", "name": "Dług firmy", "unit": "mld jenów", "start": 0, "perPersonDay": 0, "claims": [],
         "changes": [{"at": ref("dlug_suma"), "delta": 5, "note": "1974: 5 mld"}, {"at": ref("dlug_lata"), "delta": 2, "note": "1980: 7 mld albo więcej"},
                     {"at": ref("auto_splata"), "delta": -7, "note": "spłacony około rok po premierze Game & Watch"}]},
        {"id": "automaty", "name": "Niesprzedane automaty w Ameryce", "unit": "szt.", "start": 0, "perPersonDay": 0, "claims": [],
         "changes": [{"at": ref("usa_zaklad"), "delta": 3000, "note": "zamówienie Arakawy"}, {"at": ref("usa_rejs"), "delta": -1000, "note": "około tysiąca się sprzedało"},
                     {"at": ref("usa_bilans"), "delta": -2000, "note": "przerobione i sprzedane"}]},
    ],
    "rules": [
        {"id": "r_dlug", "name": "Firma tonie w długu", "from": ref("dlug_suma"), "to": ref("auto_splata"), "note": "Każdy pomysł z tego czasu jest ostatnią szansą."},
        {"id": "r_tablica", "name": "Tablica PLANS wisi w gabinecie", "from": ref("plan_upadek"), "to": ref("d_trzeci"), "note": "Po d_trzeci zostaje jaśniejszy prostokąt tapety."},
        {"id": "r_magazyn", "name": "Magazyn w Ameryce jest pełen", "from": ref("d_magazyn"), "to": ref("usa_bilans"), "note": "W prologu ten sam stan pokazany wcześniej (retrospekcja od d_start)."},
        {"id": "r_ciemny", "name": "Automaty w magazynie są zgaszone", "from": ref("d_magazyn"), "to": ref("usa_budzi"), "note": "Do pobudki świecą tylko lampy robocze i latarka."},
        {"id": "r_yokoi", "name": "Yokoi pracuje w Nintendo", "from": ref("d_start"), "to": ref("yo_odejscie"), "note": "1965–1996, trzydzieści jeden lat."},
        {"id": "r_zyje", "name": "Yokoi żyje", "from": ref("d_start"), "to": ref("yo_droga"), "note": "Po yo_droga widać już tylko jego rzeczy i ludzi, którzy ich używają."},
        {"id": "r_dostep", "name": "Yokoi chodzi prosto do prezesa", "from": ref("reka_awans"), "to": ref("yo_odejscie"), "note": "Yokoi: opinie szły ponad dyrektorami do prezesa."},
    ],
    "events": [
        {"at": ref("auto_grypa", "szofer"), "note": "chory szofer otwiera drogę do ratunku", "needs": ["r_dlug", "r_yokoi"], "needsOff": []},
        {"at": ref("auto_dwa", "PLANS"), "note": "kamera mija starą tablicę PLANS", "needs": ["r_tablica"], "needsOff": ["r_dlug"]},
        {"at": ref("d_drzwi", "klamk"), "note": "Yokoi wchodzi do prezesa bez pukania", "needs": ["r_dostep", "r_magazyn"], "needsOff": []},
        {"at": ref("usa_srubki", "śrubki"), "note": "przeróbka przy lampach roboczych", "needs": ["r_magazyn", "r_ciemny"], "needsOff": []},
        {"at": ref("usa_bilans", "pusty"), "note": "pusty magazyn", "needs": [], "needsOff": ["r_magazyn"]},
        {"at": ref("sl_slawa", "Yokoi"), "note": "Yokoi trzyma płaszcz sławnemu koledze", "needs": ["r_zyje", "r_yokoi"], "needsOff": []},
        {"at": ref("yo_stol", "pusty stół"), "note": "pusty stół warsztatu", "needs": [], "needsOff": ["r_zyje"]},
        {"at": ref("mu_koniec", "PLANS"), "note": "pusta tablica PLANS w muzeum", "needs": [], "needsOff": ["r_tablica"]},
    ],
    "threads": [
        {"id": "t_makro", "title": "Jak los Nintendo trafił w ręce konserwatora", "setup": [ref("d_pytanie")],
         "clues": [ref(k) for k in ("plan_zasiew", "reka_rozkaz", "d_zaufanie", "art_szkice")], "payoff": [ref("d_drzwi")], "open": False},
        {"id": "t_magazyn", "title": "Czy ktoś opróżni magazyn", "setup": [ref("b_magazyn")],
         "clues": [ref(k) for k in ("d_regal", "dlug_lata", "d_zaufanie", "auto_morze", "d_magazyn", "d_licznik")], "payoff": [ref("usa_budzi"), ref("usa_bilans")], "open": False},
        {"id": "t_regal", "title": "Trzy miejsca na regale: ramię, gra, kartki", "setup": [ref("d_regal")], "clues": [ref("dlug_lata"), ref("auto_dwa")], "payoff": [ref("d_trzeci")], "open": False},
        {"id": "t_plany", "title": "Plany prezesa przegrywają z przypadkiem", "setup": [ref("d_mala")],
         "clues": [ref(k) for k in ("plan_taxi", "plan_ryz", "plan_upadek", "reka_koniec", "dlug_suma", "usa_zaklad")], "payoff": [ref("d_trzeci"), ref("mu_koniec")], "open": False},
        {"id": "t_drzwi", "title": "Drzwi prezesa: rosną ze strachu, potem maleją", "setup": [ref("reka_drzwi")], "clues": [ref("d_zaufanie")], "payoff": [ref("d_drzwi")], "open": False},
        {"id": "t_oliwa", "title": "Oliwiarka i kropki na dywanie", "setup": [ref("d_niesie", "kropek")], "clues": [ref("reka_awans"), ref("d_drzwi")],
         "payoff": [ref("yo_odejscie", "kropki oliwy"), ref("yo_stol", "oliwiark")], "open": False},
        {"id": "t_dlug", "title": "Dług jak kotwica", "setup": [ref("dlug_kredyt")], "clues": [ref("dlug_suma"), ref("dlug_lata")], "payoff": [ref("auto_splata")], "open": False},
        {"id": "t_sprzedawcy", "title": "Czy dział sprzedaży ma rację", "setup": [ref("d_zebranie")], "clues": [ref("d_natychmiast")], "payoff": [ref("d_miliony")], "open": False},
        {"id": "t_ramie", "title": "Co Yokoi po sobie zostawił", "setup": [ref("yo_stol")], "clues": [ref("mu_fabryka"), ref("mu_monety")], "payoff": [ref("mu_koniec")], "open": False},
    ],
    "spoilers": [
        {"pattern": r"\bYokoi\b", "notBefore": ref("d_start"), "why": "w prologu to anonimowy konserwator, imię pada dopiero w 1965 r."},
        {"pattern": r"\bUltra Hand\b", "notBefore": ref("reka_nazwa"), "why": "zabawka dostaje imię na oczach widza"},
        {"pattern": r"Game and Watch|Game & Watch", "notBefore": ref("auto_gra"), "why": "nazwa kieszonkowej gry jest puentą chorego szofera"},
        {"pattern": r"\bMiyamoto\b", "notBefore": ref("d_wybor"), "why": "do aktu 4 lektor mówi tylko „a staff artist”"},
        {"pattern": r"\bRadar Scope\b", "notBefore": ref("usa_test"), "why": "nazwa pechowej gry pada w akcie 4"},
        {"pattern": r"\bgorilla\b", "notBefore": ref("art_goryl"), "why": "goryl to odpowiedź na zakaz użycia Popeye'a"},
        {"pattern": r"\bMario\b", "notBefore": ref("usa_mario"), "why": "imię bohatera jest osobną puentą"},
        {"pattern": r"Donkey Kong", "notBefore": ref("usa_budzi"), "why": "tytuł gry pada razem z pobudką automatów"},
        {"pattern": r"\b(killed|died|death)\b", "notBefore": ref("yo_droga"), "why": "o śmierci Yokoia mówimy raz, w scenie poważnej"},
        {"pattern": r"\bmuseum\b", "notBefore": ref("mu_fabryka"), "why": "muzeum jest klamrą"},
        {"pattern": r"\b(yakuza|gangsters?|hotels?|bars?|rent)\b", "notBefore": NIGDY, "why": "reżyser wyciął yakuzę, hotele, bary i czynsz"},
    ],
    "decisions": [
        {"id": "D1", "text": "Szkic D (start w magazynie w 1981 r., potem jedna oś Yokoia do muzeum) zatwierdzony. Rozpiska trzyma się jego kwestii i kolejności.", "at": "2026-12-21", "by": "reżyser"},
        {"id": "D2", "text": "Bez logo i postaci z gier w kadrze. Automaty stoją tyłem, kartki leżą rewersem, urządzenia są własnego projektu.", "at": "2026-12-21", "by": "reżyser"},
        {"id": "D3", "text": "Wycięte: hotele na godziny, yakuza, awantura o czynsz, bary pod Seattle.", "at": "2026-12-21", "by": "reżyser"},
        {"id": "D4", "text": "Lektora nagrywamy dopiero na znak reżysera. Do tego czasu czasy słów są liczone z tempa 2,64 słowa na sekundę.", "at": "2026-12-21", "by": "reżyser"},
        {"id": "D5", "text": "Film bez kurtyn aktów i kart z tytułem aktu, jak w szkicu D. Akty dzieli oddech 1,5 s i zmiana miejsca.", "at": "2026-12-21", "by": "wykonawca, do oceny reżysera"},
        {"id": "D6", "text": "Lekcja z monetą (d_moneta) dzieje się w salonie w Kioto, nie w Seattle: Yokoi i Miyamoto pracowali w Kioto.", "at": "2026-12-21", "by": "wykonawca, do oceny reżysera"},
        {"id": "D7", "text": "Detale z dłonią pokazują też głowę i bark postaci (Wytyczne 1.41). Prolog trzyma tajemnicę plecami mężczyzny, nie samą dłonią. Stempel CAN'T USE opuszcza się na nitce.",
         "at": "2026-12-21", "by": "wykonawca, do oceny reżysera"},
        {"id": "D8", "text": "Stara tablica PLANS wisi obok regału aż do d_trzeci, bo tam prezes ją zdejmuje. W ostatnim ujęciu wraca pusta: zjeżdża na nitkach i odjeżdża w górę. "
         "To świadomy znak teatru, jak zawieszki z datami, a nie eksponat na ścianie muzeum.", "at": "2026-12-21", "by": "wykonawca po uwadze reżysera („zostaw ją tylko, jeśli świadomie”)"},
        {"id": "D9", "text": "Prolog: grafik ma podpis STAFF ARTIST bez nazwiska, imię pada dopiero w d_wybor. Zapowiedź w kolejności magazyn, garnek, ramię, klamka: "
         "cięcie w magazyn idzie z klamki, a garnek wybucha na słowach „doesn't save a company”.", "at": "2026-12-21", "by": "reżyser"},
        {"id": "D10", "text": "d_zebranie gra w sali spotkań (bez obrusa, zimne światło), gb_szary na hali targowej, w której sześć lat później gra vb_klapa. "
         "Jedno ID dekoracji to jedno narysowane tło.", "at": "2026-12-21", "by": "reżyser"},
        {"id": "D11", "text": "Lekcja z monetą używa tła salonu z Seattle z lampionami i zawieszką KYOTO. Pokój dziecka to ciasny kadr z kołdrą i fotelem, bez ścian.",
         "at": "2026-12-21", "by": "wykonawca po uwadze reżysera"},
        {"id": "D12", "text": "Rozpiska i plan miejsc zatwierdzone: „Po tych zmianach zatwierdzam rozpiskę i plan miejsc — możesz przejść do lektora/rysowania”. "
         "Znosi wstrzymanie lektora z D4.", "at": "2026-12-21", "by": "reżyser"},
    ],
}
