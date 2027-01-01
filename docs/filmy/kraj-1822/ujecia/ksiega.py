"""Story Bible i księga świata filmu „Kraj 1822”."""
from dane import AKTY, ujecia

REF = {u[2]: f"d{u[0]:02d}_{u[1]:02d}" for u in ujecia()}
r = REF.__getitem__
WARSZTAT = {}
BIBLIA = {
    "premise": "Oszust sprzedaje w Londynie 1822 r. kraj, którego nie ma. Ostrożni ludzie sprawdzają cenę, bank i umowę, a mapy nikt. Idea: małe kłamstwa ludzie sprawdzają, ale za wielkie płacą.",
    "tone": "Kreskówkowy teatr papierowy, suchy humor. Granica: od »macgregor« do »flota« bez gagów; z ofiar nie żartujemy nigdy.",
    "style": "Papier, tusz i kreskowanie, silnik z milioner-1945, bohater „ostra karykatura” (zatwierdzony 31.12.2026). Własna paleta każdego miejsca (KARTA.md).",
    "rules": "Bez białek oczu, nic nie zasłania twarzy, każda ręka ma właściciela, napisy w marginesach. Król Miskito nosi angielski mundur jak w źródłach z epoki i to on robi lepszy interes.",
    "characters": "Ty (bohater w bluzie), Gregor MacGregor (od »macgregor«), król George Frederic Augustus, szewc z Edynburga, rodzina z walizkami, bankierzy, urzędnik z Belize, urzędnik w Paryżu.",
    "narration": "Lektor EN mówi „you”, dopóki bohater jest w skórze oszusta; od nabrzeża „he”.",
    "humor": "Wielka rzecz podparta patykiem: każdy dowód na istnienie kraju widać od tyłu.",
}
SWIAT = {
    "version": 1, "unitLabel": "Rozdział", "tempo": {"minSeconds": 25, "maxSeconds": 75, "maxVoiceShare": 0.92},
    "places": [{"id": m, "name": t, "note": "Paleta i rekwizyt: KARTA.md, plan miejsc", "connects": []} for m, t in {m: t for _, _, _, s in AKTY for t, m, _ in s}.items()],
    "characters": [
        {"name": "Gregor MacGregor", "aliases": ["MacGregor"], "role": "Prawdziwy oszust, „Cazique” Poyais", "costume": "mundur, szarfa, kapelusz z piórami", "namedIn": [r(k) for k in REF if REF[k] >= r("macgregor")]},
        {"name": "Szewc", "aliases": ["cobbler", "Shoemaker"], "role": "Szewc z Edynburga; umiera na miejscu, lektor o tym nie mówi", "costume": "fartuch, wielki order", "namedIn": [r("ambasada")]},
    ],
    "props": [
        {"id": "mapa", "name": "Mapa Poyais z dziurą", "owner": "Ty", "place": "stoisko", "seeded": r("zap_idea"), "uses": [r(k) for k in ("budzisz", "stawka", "pytanie", "brzeg", "prawda", "odpowiedz", "klamra")]},
        {"id": "dokument", "name": "Nadanie 8 mln akrów z pieczęcią", "owner": "Ty", "place": "wybrzeze", "seeded": r("krol"), "uses": [r("dzungla")]},
        {"id": "opera", "name": "Opera z książki pop-up", "owner": "Ty", "place": "pracownia", "seeded": r("plan"), "uses": [r("opera"), r("szewc"), r("brzeg"), r("namiot"), r("prawda")]},
        {"id": "banknoty", "name": "Dolary Banku Poyais", "owner": "Ty", "place": "pracownia", "seeded": r("prasa"), "uses": [r("zamiana"), r("stol"), r("swiece"), r("wstyd")]},
        {"id": "pantofelek", "name": "Niedokończony pantofelek księżniczki: różowy, bez obcasa, z igłą i nitką", "owner": "Szewc", "place": "pracownia", "seeded": r("ambasada"), "uses": [r("ofiary")]},
        {"id": "flaga", "name": "Flaga Poyais: biała, zielony krzyż", "owner": "Ty", "place": "mapa_ameryki", "seeded": r("pytanie"), "uses": [r("szewc"), r("polowa"), r("mieszkac")]},
        {"id": "komar", "name": "Komar z dziury w mapie", "owner": "dżungla", "place": "stoisko", "seeded": r("zap_idea"), "uses": [r("budzisz"), r("pytanie"), r("krol"), r("dzungla")]},
        {"id": "walizki", "name": "Walizki rodziny", "owner": "Rodzina", "place": "ksiazka", "seeded": r("stawka"), "uses": [r("mieszkac"), r("zamiana"), r("brzeg"), r("ofiary")]},
        {"id": "kapelusz", "name": "Kapelusz z piórami", "owner": "Ty, potem MacGregor", "place": "nabrzeze", "seeded": r("bank"), "uses": [r("macgregor"), r("rekawiczka"), r("kapelusz"), r("powoz"), r("paryz"), r("pogrzeb")]},
        {"id": "telefon", "name": "Telefon", "owner": "Ty", "place": "salon", "seeded": r("budzisz"), "uses": [r("kanapa"), r("klamra")]},
    ],
    "resources": [],
    "rules": [{"id": "r_ty", "name": "„Ty” jesteś w skórze oszusta", "from": r("zap_idea"), "to": r("macgregor"), "note": "Potem bohater znika aż do »odpowiedz« i klamry; sprzedaje MacGregor."},
              {"id": "r_powaga", "name": "Bez gagów", "from": r("macgregor"), "to": r("flota"), "note": "Granica tonu."}],
    "events": [{"at": r("ofiary"), "needs": ["r_powaga"], "note": "Śmierć 180 osób tylko przez ślad: walizki i pantofelek."}],
    "threads": [
        {"id": "t_dziura", "title": "Dziura w mapie", "setup": [r("zap_idea")], "clues": [r("budzisz"), r("pytanie"), r("brzeg")], "payoff": [r("dziura"), r("klamra")], "open": False},
        {"id": "t_szewc", "title": "Szewc księżniczki", "setup": [r("ambasada")], "clues": [], "payoff": [r("ofiary")], "open": False},
        {"id": "t_rodzina", "title": "Rodzina z walizkami", "setup": [r("stawka")], "clues": [r("glupcy"), r("mieszkac"), r("zamiana")], "payoff": [r("brzeg")], "open": False},
        {"id": "t_kara", "title": "Czy oszust za to zapłaci?", "setup": [r("macgregor")], "clues": [r("podpisy"), r("pieczatka")], "payoff": [r("pogrzeb")], "open": False},
    ],
    "spoilers": [{"pattern": r"\bMacGregor\b", "notBefore": r("macgregor"), "why": "Zwrot w połowie filmu: to zrobił prawdziwy człowiek"}],
    "decisions": [
        {"id": "D1", "text": "Bohater: „ostra karykatura” z przymkniętymi powiekami. Reżyser: „Zatwierdzam”.", "at": "2026-12-31", "by": "reżyser"},
        {"id": "D2", "text": "Film o kraju, który nie istnieje; scenariusz łączy wersję własną i wersję Gemini. Reżyser: „Zatwierdzam scenariusz i ujęcie, rób kolejne ujęcia”.", "at": "2026-12-31", "by": "reżyser"},
        {"id": "D3", "text": "Kapelusz z piórami bohater wkłada w »bank« i nosi bez przerwy do »macgregor« (także w »polowa«, »mieszkac« i »zamiana«), żeby było co odłożyć.", "at": "2026-12-31", "by": "wykonawca"},
        {"id": "D4", "text": "Na orderze szewca jest but, nie przedmiot, który z daleka może wyglądać jak broń: prawdziwy szewc odebrał sobie życie, więc nic w kadrze do tego nie nawiązuje.", "at": "2026-12-31", "by": "wykonawca"},
        {"id": "D5", "text": "Język ruchu z filmu wskazanego przez reżysera („za zbyt stateczny, skopiuj styl animacji całego filmu”): bohater gra całym ciałem, nowa sytuacja co 3–4 s, szybka kamera (Wytyczne 1.42). Scenariusz bez zmian. Ujęcia od »brzeg« do »flota« zostają spokojne.", "at": "2026-12-31", "by": "reżyser"},
        {"id": "D6", "text": "Ojciec, matka i dziecko przechodzą ulicą przed bankiem w »glupcy«, bez walizek: to ta sama rodzina, zanim cokolwiek kupi.", "at": "2026-12-31", "by": "wykonawca"},
        {"id": "D7", "text": "Mechanika filmu obowiązuje od tego filmu (Podręcznik → „Mechanika filmu”, u nas MECHANIKA.md): każde łączenie ma przenośnik. Dokument króla ma od podpisania zawsze czerwoną pieczęć. Komar kończy pod przewodnikiem i potem nie wraca. Reżyser: „przenieść mechanikę… do każdego filmu”.", "at": "2026-12-31", "by": "reżyser"},
        {"id": "D8", "text": "Bohater schodzi z kadru na oczach widza. W »stawka« pokazuje rodzinie drogę i wybiega w lewo; w »macgregor« zostaje na nabrzeżu, a odpływa kamera; wraca dopiero w »odpowiedz«. Reżyser: „w 22 s zniknął Chris, zrób, żeby uciekł (wybiegł za kadr)”.", "at": "2026-12-31", "by": "reżyser"},
        {"id": "D9", "text": "Na plaży w »ofiary« leży 25 walizek, po jednej na dziesięć z ok. 250 osób; po fali zostaje 7, bo zmarło co najmniej 180. Ludzi ani grobów nie pokazujemy.", "at": "2026-12-31", "by": "wykonawca"},
        {"id": "D10", "text": "W »prawda« przy walizkach rodziny są dwa puste miejsca; lektor o tym nie mówi. Ojciec z rodziny jest w »bronia« i »wstyd« jednym z sześciorga ocalałych i chowa banknot przy sercu.", "at": "2026-12-31", "by": "wykonawca"},
        {"id": "D11", "text": "Opera, którą dziecko niesie od »brzeg«, to ta sama wycinanka co w przewodniku; w »prawda« znika w zgięciu mapy. Papierowa katedra z przewodnika pada w »pogrzeb«, a za nią stoi prawdziwa, kamienna.", "at": "2026-12-31", "by": "wykonawca"},
        {"id": "D12", "text": "W reklamie w »klamra« pałac wisi na tym samym zawiasie co na stoisku i odpada w tę samą stronę; za nim ta sama dżungla. Nazwa w reklamie to PARADISE, nie żadna prawdziwa firma.", "at": "2026-12-31", "by": "wykonawca"},
        {"id": "D13", "text": "Film ma 46 ujęć zamiast 28: długie kwestie są podzielone na dwa–trzy ujęcia, dochodzi dziesięć nowych (»plan«, »prasa«, »schody«, »stol«, »rekawiczka«, »namiot«, »podpisy«, »powoz«, »globus«, »rzad«). Zdania lektora i kolejność zdarzeń bez zmian. Reżyser: „Tak, dorysuj te 10 ujęć i skróć długie sceny”.", "at": "2027-01-01", "by": "reżyser"},
        {"id": "D14", "text": "Kamera w całym filmie robi powolne zbliżenia, bez szybkich szarpnięć i prawie bez smugi. Reżyser: „te 5% ruchów kamery zamień na zbliżenia powolne po prostu”.", "at": "2027-01-01", "by": "reżyser"},
        {"id": "D15", "text": "Reklama w »kanapa« i »klamra« nie ma napisu SALE −70%: jest papierowa metka „1 ACRE $49” i przygaszony przycisk BUY.", "at": "2027-01-01", "by": "wykonawca"},
        {"id": "D16", "text": "Komar z bagna kończy pod przewodnikiem (D7). W »globus« siedzi inny, w miejscu, gdzie ma być kraj, i odlatuje; w »klamra« wylatuje z telefonu. Oba znaczą to samo: tu jest dżungla, a nie miasto.", "at": "2027-01-01", "by": "wykonawca"},
        {"id": "D17", "text": "Muzyka jest skomponowana w kodzie i zagrana próbkami nagranej orkiestry. Motyw przekrętu i temat rodziny zaczynają się od tych samych nut (moll i dur); w »brzeg« temat rodziny przechodzi w moll, a w ostatnim ujęciu motyw urywa się przed piątą nutą. Reżyser: „Może być muzyka w kodzie, a szczerze musi być”.", "at": "2027-01-01", "by": "reżyser"},
        {"id": "D18", "text": "Kamera płynie gładko i oddala się tak samo często, jak się zbliża. Oddalenie odsłania: Chris sam na plaży (»krol«), statek przed białą pustką (»stawka«), szczęśliwa rodzina obok zasłoniętej dziury (»mieszkac«), plaża pełna walizek (»ofiary«), cały pokój w finale (»klamra«). Reżyser: „za mało jest oddaleń kamery albo w ogóle ich nie ma”.", "at": "2027-01-01", "by": "reżyser"},
        {"id": "D19", "text": "Każdy owad w filmie ma inne nagranie, a każda dziura w mapie inną dżunglę. Wszystkie efekty pochodzą z nagrań CC0 (SPIS_DZWIEKOW.md), syntezy już nie słychać. Reżyser: „za każdym razem mają mieć inny dźwięk bzyczenia, żeby nie nudziło widza, no i inne rzeczy też”.", "at": "2027-01-01", "by": "reżyser"},
    ],
}
