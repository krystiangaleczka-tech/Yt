"""Story Bible, księga świata i warsztat filmu „Star Wars Was Never Planned” (szkic D). Odwołania do ujęć liczą się z rozpiski."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from dane import KOLEJNOSC, MIEJSCA, OPIS_AKTU, O, POWAGA, WARIANT, ujecia  # noqa: E402

_ROWS = ujecia()
_REF = {u[2]: f"d{u[0]:02d}_{u[1]:02d}" for u in _ROWS}
_POLE = {u[2]: (u[6] + " " + u[7]).lower() for u in _ROWS}


def ref(klucz, slowo=""):
    """dNN_KK~słowo: kontrola pilnuje, że to ujęcie dalej zawiera to słowo."""
    if slowo and slowo.lower() not in _POLE[klucz]:
        raise ValueError(f"{klucz}: w opisie ujęcia nie ma „{slowo}”")
    return _REF[klucz] + (f"~{slowo}" if slowo else "")


def refy(*klucze):
    return [ref(*k.split("~")) for k in klucze]


def od(klucz):
    """Wszystkie ujęcia od tego do końca filmu (wzorce dla namedIn)."""
    i = KOLEJNOSC.index(klucz)
    return [_REF[k] for k in KOLEJNOSC[i:]]


def w_ujeciach(*klucze):
    return [_REF[k] for k in klucze]


WARSZTAT = json.loads((HERE.parent / "warsztat.json").read_text(encoding="utf-8"))

BIBLIA = {
    "premise": "George Lucas nie miał planu dziewięciu części. Miał jedną historię, której wszyscy odmawiali, i numer, który zmieniał się razem z nią. "
               "Film pokazuje na dokumentach, jak Episode One stał się Episode Four, dlaczego 4-5-6 wyszły przed 1-2-3 i jak na końcu "
               "ostatnią odmowę w tej historii dostał jej autor.",
    "tone": "Ciepły, rzeczowy, z żartem w rekwizycie. Lektor nie kpi z Lucasa: improwizacja to sposób, w jaki to powstało, nie zarzut. "
            "Szpital, śmierć Leigh Brackett, samotne pisanie, zdrada i cicha sala kinowa są bez gagów i bez akcentów muzycznych.",
    "style": "Teatr papierowy rysowany kodem, 16:9, 33 miejsca z własną paletą. Żart niosą ludzie i papier: naklejki, pieczątki, taśma, kartki. "
             "Gag ma być możliwy w teatrze (reżyser 22.12.2026: „lekko uziemij gag, żeby nie odstawały kreskówkowością”).",
    "rules": "W kadrze nie ma wiernych postaci, statków, logo ani kroju tytułowego z „Gwiezdnych wojen”; własne sylwetki teatru cieni ze świetlnymi mieczami są tylko w otwarciu, a Obi-Wan i Anakin tylko w finałowym pojedynku, jako zwykłe lalki tego teatru, bez podobieństwa do aktorów. Nazwy firm zwykłymi literami. "
             "Żadna postać nie dostaje zmyślonego cytatu. Związek ojca z numerami lektor nazywa wnioskiem z dat. Spór Lucas–Kurtz i niedatowany konspekt zostają. "
             "Kwestia i obraz mówią o tym samym w tej samej sekundzie. Dłoń w kadrze ma widocznego właściciela.",
    "characters": "George Lucas (chłopiec z lat 50.; dorosły 1971–1978; starszy 1981–1999; siwy 2008–2026), Gary Kurtz, Alan Ladd Jr., Leigh Brackett, "
                  "Francis Ford Coppola, Roger Christian, montażyści Marcia Lucas, Richard Chew i Paul Hirsch, Bob Iger, Kathleen Kennedy.",
    "narration": "Lektor EN, jeden głos, przeszłość z kilkoma zwrotami do widza. Fakt, potem zwrot ALE albo DLATEGO, potem następny fakt. "
                 "Ostatnia kwestia jest do widza. Tempo głosu 1.00, bez przyspieszania.",
    "humor": "Urzędowa pieczątka i naklejki, które żyją własnym życiem: odklejają się, wystają, nie trzymają. Obraz bierze słowa lektora dosłownie, "
             "ale w granicach papierowego teatru. Jedno odwrócenie ról: człowiek, którego stemplowano, sam stempluje, a potem znów stoi po stronie petenta.",
}


def _miejsca():
    """Miejsca z planu scenografii; połączenia = dokąd film z nich przechodzi."""
    out, ids = [], [WARIANT[k][0] for k in KOLEJNOSC]
    for m, (nazwa, sceneria, plik, pal, wnetrze, rekwizyt, war) in MIEJSCA.items():
        dokad = sorted({b for a, b in zip(ids, ids[1:]) if a == m and b != m})
        out.append({"id": m, "name": nazwa, "connects": dokad,
                    "note": f"Sceneria: {sceneria}. Paleta: {', '.join(n for n, _h in pal)}. {wnetrze}. Rekwizyt-bohater: {rekwizyt}. "
                            f"Plik: miejsca/{plik}.py. Warianty: " + "; ".join(f"{w} — {v[0]} ({v[1]})" for w, v in war.items()) + "."})
    return sorted(out, key=lambda p: ids.index(p["id"]))


def _petle():
    """Pętle ze szkicu (pytanie → odpowiedź) jako wątki księgi."""
    W = O.B.WARIANTY["d"]
    return [{"id": f"p_{a}", "title": pyt, "setup": [ref(a)], "clues": [], "payoff": [ref(b)], "open": False}
            for a, b, pyt in [W["makro"]] + W["petle"]]


SWIAT = {
    "version": 1,
    "unitLabel": "Akt",
    # Lektor mówi w każdym ujęciu, a ciszy pilnuje kontrola retencji (przerwy do 0,75 s średnio), więc udział głosu nie ma tu limitu.
    "tempo": {"minSeconds": 28, "maxSeconds": 115, "maxVoiceShare": 1.0},
    "places": _miejsca(),
    "characters": [
        {"name": "George Lucas", "aliases": [], "role": "Autor; bohater filmu", "namedIn": od("d_calosc"),
         "costume": "Chłopiec: piżama. 1971–1978: ciemna broda, okulary, kraciasta koszula, kapelusz. 1981–1999: broda siwieje na brzegach. 2008–2026: siwa broda, sweter. "
                    "W prologu dorosły w miodowej koszuli z 1975 r. Od ujęcia u wytwórni kapelusz ma stempel REJECTED."},
        {"name": "Coppola", "aliases": ["Francis Ford Coppola"], "role": "Przyjaciel, świadek obiadu", "costume": "gęsta czarna broda, okulary, marynarka z welwetu",
         "namedIn": w_ujeciach("flash_wlasny")},
        {"name": "Ladd", "aliases": ["Alan Ladd"], "role": "Szef produkcji w Foxie, który wierzy w Lucasa", "costume": "szary garnitur, bordowy krawat, gładkie włosy", "namedIn": od("ladd_tak")},
        {"name": "Christian", "aliases": ["Roger Christian"], "role": "Dekorator, który buduje ze złomu", "costume": "zielona kurtka wojskowa, długie włosy", "namedIn": w_ujeciach("d_lampa", "d_kokpit")},
        {"name": "Marcia Lucas", "aliases": ["Marcia"], "role": "Montażystka", "costume": "czerwona apaszka, krótkie ciemne włosy", "namedIn": w_ujeciach("montaz_troje")},
        {"name": "Richard Chew", "aliases": ["Chew"], "role": "Montażysta", "costume": "golf, okrągłe okulary", "namedIn": w_ujeciach("montaz_troje")},
        {"name": "Paul Hirsch", "aliases": ["Hirsch"], "role": "Montażysta", "costume": "koszula z podwiniętymi rękawami, wąsy", "namedIn": w_ujeciach("montaz_troje")},
        {"name": "Kurtz", "aliases": ["Gary Kurtz"], "role": "Producent; później zaprzecza wersji Lucasa", "costume": "broda bez wąsów, okulary, sztruksowa marynarka", "namedIn": od("kurtz_pomysl")},
        {"name": "Brackett", "aliases": ["Leigh Brackett"], "role": "Pisarka, autorka pierwszej wersji sequela", "costume": "krótkie siwe włosy, kraciasta koszula, apaszka",
         "namedIn": w_ujeciach("brackett_wejscie", "brackett_duch", "brackett_smierc")},
        {"name": "Iger", "aliases": ["Bob Iger"], "role": "Szef Disneya", "costume": "granatowy garnitur, krótkie siwe włosy", "namedIn": od("d_sniadanie")},
        {"name": "Kennedy", "aliases": ["Kathleen Kennedy"], "role": "Następna szefowa Lucasfilmu", "costume": "jasny żakiet, włosy do ramion", "namedIn": w_ujeciach("d_akapity")},
    ],
    "props": [
        {"id": "okladka75", "name": "Czerwona okładka z 1975 r.", "owner": "George Lucas", "place": "okladka", "seeded": ref("d_cztery", "okładk"),
         "uses": refy("d_pytanie", "d_jeden~okładka", "d_trzy", "kurtz_srodek", "d_notatki", "d_sprzedaz~okładk", "d_plan")},
        {"id": "naklejka_one", "name": "ONE pod krzywym FOUR", "owner": "George Lucas", "place": "okienko", "seeded": ref("d_cztery", "FOUR"),
         "uses": refy("d_pytanie~ONE", "liczenie~FOUR", "d_plan~ONE")},
        {"id": "pieczatka", "name": "Pieczątka REJECTED", "owner": "ten, kto akurat odmawia", "place": "prawa", "seeded": ref("d_tytul", "REJECTED"),
         "uses": refy("studia_nie~REJECTED", "fox_nie~REJECTED", "d_nie2008~REJECTED", "d_zmiana~REJECTED", "d_zdrada~REJECTED")},
        {"id": "rakieta", "name": "Papierowa rakieta z serialu", "owner": "George Lucas", "place": "telewizor", "seeded": ref("flash_chce", "rakieta"),
         "uses": refy("serial_srodek~rakieta", "flash_odmowa~rakiet", "flash_wlasny~rakieta")},
        {"id": "kapelusz", "name": "Kapelusz ze stemplem REJECTED", "owner": "George Lucas", "place": "brama", "seeded": ref("studia_nie"),
         "uses": refy("ladd_tak~kapelusz", "prawa_zabawki~kapelusz", "finansuje~kapelusz", "czekanie~kapelusz", "d_prawa~kapelusz")},
        {"id": "sequel_rights", "name": "Cieniutka kartka SEQUEL RIGHTS", "owner": "George Lucas (w podszewce kapelusza)", "place": "fox", "seeded": ref("prawa_zabawki", "SEQUEL RIGHTS"),
         "uses": refy("d_prawa~SEQUEL RIGHTS")},
        {"id": "banknot", "name": "Jedyny mały banknot", "owner": "George Lucas", "place": "fox", "seeded": ref("d_budzet", "banknot"), "uses": refy("szpital")},
        {"id": "parasol", "name": "Jedyny parasol", "owner": "ekipa, potem olbrzym", "place": "pustynia76", "seeded": ref("pustynia_deszcz", "parasol"), "uses": refy("d_ochrona~parasol")},
        {"id": "kalendarz_sobota", "name": "Miska płatków i CHAPTER 8", "owner": "chłopiec", "place": "telewizor", "seeded": ref("serial_srodek", "CHAPTER 8"), "uses": refy("kurtz_serial~CHAPTER 8")},
        {"id": "maszyna_brackett", "name": "Turkusowa maszyna, potem pod pokrowcem", "owner": "Leigh Brackett", "place": "dom_brackett", "seeded": ref("brackett_wejscie", "turkusowa"),
         "uses": refy("brackett_duch", "brackett_smierc~maszyn")},
        {"id": "linijki", "name": "Linijki FATHER i VILLAIN", "owner": "spis ról", "place": "dom_brackett", "seeded": ref("brackett_duch", "FATHER"), "uses": refy("lucas_ojciec~FATHER", "d_wniosek~FATHER")},
        {"id": "naklejka_five", "name": "Naklejka FIVE", "owner": "George Lucas", "place": "okladka", "seeded": ref("d_skok", "FIVE"), "uses": refy("d_wniosek~FIVE", "liczenie~FIVE", "d_plan~FIVE")},
        {"id": "mol", "name": "Mól z teczki", "owner": "nikt", "place": "kalendarz", "seeded": ref("d_wniosek", "mól"), "uses": refy("kurtz_nieprawda~mól", "d_akapity~mól")},
        {"id": "trzy_puste", "name": "Trzy puste okładki na I, II i III", "owner": "George Lucas", "place": "kalendarz", "seeded": ref("trzy_puste", "okładk"),
         "uses": refy("czekanie~okładk", "czekanie_dzieci~okładek", "jeden_1999~z trzech")},
        {"id": "teczka_notatek", "name": "Cienka teczka notatek", "owner": "George Lucas", "place": "polka", "seeded": ref("uczciwie", "teczka"), "uses": refy("d_notatki~teczka")},
        {"id": "roleta", "name": "Roleta CLOSED", "owner": "George Lucas", "place": "okienko", "seeded": ref("d_nie2008", "CLOSED"), "uses": refy("d_zmiana~CLOSED")},
        {"id": "okladki789", "name": "Okładki VII, VIII i IX", "owner": "George Lucas, pod swetrem", "place": "okienko", "seeded": ref("d_nie2008", "VIII"),
         "uses": refy("d_zmiana~okładek", "d_trzy2026~okładki")},
        {"id": "sluchawka", "name": "Słuchawka w skrzynce na listy", "owner": "George Lucas", "place": "ranczo", "seeded": ref("d_telefon", "słuchawk"), "uses": refy("d_doradca~słuchawki")},
        {"id": "kolo", "name": "Koło sterowe przykręcone do okładki", "owner": "George Lucas", "place": "umowa12", "seeded": ref("d_sterowanie", "koło sterowe"), "uses": refy("d_sprzedaz~koło sterowe")},
        {"id": "koperty", "name": "Trzy koperty z konspektami", "owner": "George Lucas, potem Disney", "place": "narada", "seeded": ref("d_koperty", "kopert"),
         "uses": refy("d_konspekty~konspekty", "d_spotkanie~kopert")},
        {"id": "nitka", "name": "Nitka na palcu", "owner": "George Lucas", "place": "umowa12", "seeded": ref("d_obietnica", "nitka"), "uses": refy("d_zdrada~nitka")},
        {"id": "maszyna75", "name": "Maszyna, zielona lampa i filiżanka", "owner": "George Lucas", "place": "maszyna75", "seeded": ref("d_koniec", "filiżanka"), "uses": []},
        {"id": "kukielki", "name": "Dwie kukiełki teatru cieni", "owner": "George Lucas", "place": "cienie", "seeded": ref("d_sekret", "sylwetki"), "uses": refy("d_calosc~kukiełki", "d_inny~Złoczyńca")},
        {"id": "miecz_anakina", "name": "Miecz Anakina", "owner": "Anakin", "place": "wulkan", "seeded": ref("d_pojedynek", "Miecze"), "uses": refy("d_ojciec05~wytrąca")},
        {"id": "tabliczka_sub", "name": "Czerwona tabliczka SUBSCRIBE", "owner": "teatr", "place": "widownia", "seeded": ref("sub_prosba", "SUBSCRIBE"), "uses": refy("sub_final~SUBSCRIBE")},
    ],
    "resources": [],
    "rules": [
        {"id": "r_stempel", "name": "Kapelusz ma na sobie stempel REJECTED", "from": ref("studia_nie"), "to": "", "note": "Pieczątka z alei wytwórni zostaje na kapeluszu do końca filmu."},
        {"id": "r_bank", "name": "Kapelusz leży w banku", "from": ref("finansuje"), "to": ref("czekanie"), "note": "Zastaw za sequel; po trzecim filmie kapelusz wisi już na dębie."},
        {"id": "r_bez_numeru", "name": "Film w kinach nie ma numeru", "from": ref("kina32"), "to": ref("dopis"), "note": "Od maja 1977 r. do kwietnia 1981 r."},
        {"id": "r_ojciec", "name": "Czarny charakter jest ojcem bohatera", "from": ref("lucas_ojciec"), "to": "", "note": "Wcześniej FATHER i VILLAIN to dwie różne linijki."},
        {"id": "r_firma", "name": "Firma i prawa należą do Lucasa", "from": ref("prawa_zabawki"), "to": ref("d_prawa"), "note": "Prawa do sequeli od umowy z Foxem do sprzedaży w 2012 r."},
        {"id": "r_nie", "name": "Lucas mówi „nie” częściom 7–9", "from": ref("d_nie2008"), "to": ref("d_zmiana"), "note": "Od 2008 r. do dnia, w którym sam zdrapuje pieczątki."},
    ],
    "events": [
        {"at": ref("ladd_tak"), "note": "Ladd patrzy na ostemplowany kapelusz", "needs": ["r_stempel"]},
        {"at": ref("finansuje"), "note": "Lucas zastawia własny sequel", "needs": ["r_firma"]},
        {"at": ref("brackett_duch"), "note": "Duch ojca i złoczyńca to dwie osoby", "needs": [], "needsOff": ["r_ojciec"]},
        {"at": ref("premiera_kolejka"), "note": "Na szyldzie nie ma numeru", "needs": ["r_bez_numeru"]},
        {"at": ref("liczenie"), "note": "W kinach film dalej jest bez numeru, FOUR jest dopiero na okładce", "needs": ["r_bez_numeru", "r_ojciec"]},
        {"at": ref("lucas_wersja"), "note": "Od tej chwili numer IV jest już w filmie", "needs": [], "needsOff": ["r_bez_numeru"]},
        {"at": ref("czekanie"), "note": "Kapelusz wisi na dębie, więc wrócił z banku", "needs": ["r_stempel"], "needsOff": ["r_bank"]},
        {"at": ref("d_sterowanie"), "note": "Rozmowy o sprzedaży: Lucas ma jeszcze co sprzedać", "needs": ["r_firma"]},
        {"at": ref("d_koperty"), "note": "Konspekty daje autor, który już nie jest właścicielem", "needs": [], "needsOff": ["r_firma", "r_nie"]},
    ],
    "threads": _petle() + [
        {"id": "t_okienko", "title": "Okienko: po której stronie szyby stoi Lucas", "setup": refy("d_cztery"), "clues": refy("d_nie2008", "d_zmiana"), "payoff": refy("d_zdrada"), "open": False},
        {"id": "t_ojciec", "title": "FATHER i VILLAIN: od dwóch osób do jednej", "setup": refy("d_sekret", "d_inny"), "clues": refy("brackett_duch", "lucas_ojciec"), "payoff": refy("d_wniosek", "d_ojciec05"), "open": False},
        {"id": "t_kapelusz", "title": "Kapelusz: odmowa, kosz, bank, dąb, umowa", "setup": refy("studia_nie"), "clues": refy("prawa_zabawki", "finansuje", "czekanie"), "payoff": refy("d_prawa"), "open": False},
    ],
    "spoilers": [
        {"pattern": r"\bEpisode Five\b", "notBefore": ref("d_skok"), "why": "przeskok na piątkę to pierwszy zwrot filmu"},
        {"pattern": r"\bDisney\b", "notBefore": ref("d_sniadanie"), "why": "kupiec wchodzi dopiero po „nie” z 2008 r."},
        {"pattern": r"\bbetrayed\b", "notBefore": ref("d_zdrada"), "why": "ostatnią odmowę dostaje autor"},
        {"pattern": r"\b1999\b", "notBefore": ref("jeden_1999"), "why": "kiedy naprawdę wychodzi Episode One"},
        {"pattern": r"\bfour billion\b", "notBefore": ref("d_sprzedaz"), "why": "cena firmy jest puentą aktu 6"},
    ],
    "decisions": [
        {"id": "D11", "at": "2026-12-25", "by": "reżyser („ZROB TO OTWARCIE”)", "text": "Nowe pierwsze 25 sekund: teatr cieni z własnymi sylwetkami i świetlnymi mieczami, zdanie Lucasa o całej historii i pierwszy scenariusz z innym ojcem. "
                 "Zwrot „złoczyńca jest ojcem” pada od razu, bo zna go każdy; pytaniem filmu jest, czy to było zaplanowane. Maszynopis ze stycznia 1975 r. przeszedł do aktu 2, scena z maszyną z pierwszej klatki wypadła. "
                 "Zdanie „he'd known it all along” zamienione na „the whole story was there from the start”, bo na pierwsze jest tylko jedno źródło."},
        {"id": "D14", "at": "2026-12-25", "by": "reżyser („na końcu jakaś scena walki Obi-Wana z Anakinem”)", "text": "Między pytaniem o plan a ostatnią kartką stoi pojedynek z 2005 r. i cień przegranego, który staje się złoczyńcą z otwarcia. "
                 "Spina to odręczną kartkę FATHER–VILLAIN z 1978 r. z filmem, który ją pokazał. Na koniec cień przecina kadr mieczem i odsłania maszynę do pisania, a Obi-Wan stoi z rękami w górze."},
        {"id": "D13", "at": "2026-12-25", "by": "reżyser („Dodaj miecze”)", "text": "Miecze w otwarciu mają własny dźwięk z zatwierdzonej próbki: buczenie, zamachy i zderzenia z lokalnej paczki, bez próbek z filmu (miecze.py)."},
        {"id": "D12", "at": "2026-12-25", "by": "reżyser", "text": "Dwie prośby o polubienie, komentarz i subskrypcję: po 1:30 (z liczbą 88 % czasu oglądania bez subskrypcji) i pod koniec. Druga stoi tuż przed podliczeniem numerów, "
                 "bo w filmie o Nintendo połowa widzów wyszła, gdy zaczęło się podsumowanie. Film może mieć ponad 8:30."},
        {"id": "D1", "at": "2026-12-22", "by": "reżyser", "text": "Szkic A jako baza, hybryda z faktami o numeracji ze szkicu B, bez wymyślonej archiwistki. Obraz na okładkach, pieczątkach REJECTED, kalendarzach i maszynopisach; bez postaci, statków i logo z filmu."},
        {"id": "D2", "at": "2026-12-22", "by": "reżyser", "text": "Tytuł 1: „Star Wars Was Never Planned. The Numbers Prove It.”; tytuł 3 do testu A/B. Wątek seriali wycięty, dopisana odmowa dla autora (Iger) i jedno zdanie kontry Kathleen Kennedy."},
        {"id": "D3", "at": "2026-12-22", "by": "reżyser", "text": "Szkic D v2 zatwierdzony. Wyraźne pauzy oddechowe 1–2 s na naklejki i rekwizyty, gotowe audio 8:20–8:30."},
        {"id": "D4", "at": "2026-12-22", "by": "reżyser", "text": "Plan pierwszych 3 minut i scenografia zatwierdzone. Kurtyny z samą naklejką, bez pytania. Trzy podejścia tylko dla scenerii z co najmniej trzema wizytami."},
        {"id": "D5", "at": "2026-12-22", "by": "reżyser", "text": "Lektor 1.00, bez przyspieszania w obróbce, test pięciu kwestii przed nagraniem całości. „Zablokuj ratowanie czasu „zaworami” do średniej 1,1 s ciszy — wolę skorygować tempo głosu niż rozwlec film pauzami.”"},
        {"id": "D6", "at": "2026-12-22", "by": "reżyser", "text": "Ujęcie 6: tytuł jest placeholderem do 23.12.2026 (po vidIQ), oddech po kwestii wycięty, żeby nie było podwójnej ciszy przy 0:30."},
        {"id": "D10", "at": "2026-12-25", "by": "reżyser (wklejona recenzja, „popraw to”)", "text": "Na drzwiach w ujęciu 6 stoi zatwierdzony tytuł „Star Wars Was Never Planned”; akt 1 ma kurtynę z naklejką 1 jak pozostałe. "
                 "AGE 60 skreślone razem z GENERAL. U agenta widać dokładnie dwie kartki. Na półce między okładkami stoją THREE i FOUR. Dziesięć kwestii bez „But” na początku, dwa zdania z „But” nie stoją już obok siebie."},
        {"id": "D7", "at": "2026-12-22", "by": "reżyser", "text": "Powtarzalne lokacje to warianty w jednym pliku: 30 miejsc. Ujęcia 21 i 27 uziemione: bez gołębia w cylindrze i bez chmury z walizką."},
        {"id": "D8", "at": "2026-12-22", "by": "wykonawca (kontrola ciągłości)", "text": "Kapelusz ze stemplem idzie w zastaw do banku w 1978 r., a w 2012 r. wypada z niego kartka SEQUEL RIGHTS. "
                 "Żeby się nie rozjechało, w ujęciu „czekanie” kapelusz wisi już na dębie."},
        {"id": "D9", "at": "2026-12-22", "by": "wykonawca", "text": "Sceny bez gagów i akcentów muzycznych: " + ", ".join(k for k in KOLEJNOSC if k in POWAGA) + "."},
    ],
}
