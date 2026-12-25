"""Zdarzenia dźwiękowe filmu: co brzmi, w której sekundzie ujęcia i z jakiej kategorii paczki.

Kod nie liczy żadnego dźwięku (reżyser 10.12.2026: „Wywal syntezę muzyki i SFX w kodzie — niech kod tylko wyzwala
gotowe, prawdziwe pliki z lokalnej paczki”; Podręcznik → Dźwięk). Chwile bierze z funkcji cz_<klucz>() ujęć, więc obraz
i dźwięk mają jedno źródło: po nagraniu lektora oba przesuną się razem. Pliki do kategorii dobiera paczka.py, a miks
(kolejny wariant, ściszenie pod lektorem) robi miks_efektow.py.

  python3 -B -I efekty.py   → sprawdza listę i zapisuje docs/filmy/gwiezdne-wojny/DZWIEK.md
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import render  # noqa: E402

RAPORT = HERE.parents[1] / "docs/filmy/gwiezdne-wojny/DZWIEK.md"

KATEGORIE = {  # kategoria → jakiego pliku szukać (w nawiasie liczba wariantów, żeby powtórka nie brzmiała jak kopia)
    "maszyna: klawisz": "uderzenie czcionki mechanicznej maszyny do pisania, suche, blisko (5)",
    "maszyna: klawisz mocno": "to samo, uderzone z siłą, z dociskiem wałka (3)",
    "maszyna: powrót wózka": "dźwignia, terkot wózka i dzwonek (1)",
    "maszyna: wkręcanie kartki": "wałek maszyny do pisania obracany pokrętłem, ząbek po ząbku, wolno (1)",
    "ramka: na gwóźdź": "drewniana ramka siada na gwoździu, lekko stuka o ścianę (2)",
    "ramka: skrzypnięcie": "ramka przesuwa się po ścianie, prostowana dłonią (3)",
    "nitka: szelest": "nić przesuwana między palcami, bardzo blisko (2)",
    "tablica odlotów: klapka": "pojedyncza klapka mechanicznej tablicy odlotów (6)",
    "tablica odlotów: staje": "ostatnia klapka dobija i tablica milknie (3)",
    "klej: mlaśnięcie": "lepkie mlaśnięcie kleju między palcami (2)",
    "maszyna: kartka z wałka": "szybkie wyrwanie kartki z wałka (1)",
    "porcelana: sunie": "filiżanka na spodku jedzie po drewnie i brzęka (1)",
    "porcelana: staje": "krótki brzęk łyżeczki o spodek (1)",
    "papier: strona": "przewrócenie pojedynczej strony, suche (4)",
    "papier: gruba karta": "otwarcie i zamknięcie twardej okładki (2)",
    "papier: odklejanie": "taśma albo naklejka odrywana jednym ruchem (2)",
    "papier: przyklejenie": "płaskie klepnięcie dłonią w papier (2)",
    "papier: zwinięcie": "gruby papier odskakuje i się zwija (2)",
    "papier: spada": "lekki szelest kartki na podłodze (2)",
    "metal: spinacz": "spinacz biurowy zatrzaskuje się na pliku (1)",
    "metal: sprężynka": "mała sprężynka odskakuje i drga (1)",
    "metal: gwóźdź": "gwóźdź puszcza i dzwoni o marmur (1)",
    "pieczątka": "drewniana pieczątka o papier na twardym blacie (4)",
    "pieczątka: wielka": "ciężkie uderzenie drewna, niski dół, krótki pogłos hali (1)",
    "roleta": "płócienna roleta okienka opada i stuka listwą (3)",
    "drzwi: domknięcie": "ciężkie drzwi z litego drewna, głuche domknięcie w marmurowym holu (1)",
    "tablica: kołysze się": "karton stuka o drewno, coraz ciszej (1)",
    "tablica: upadek": "duży karton uderza krawędzią, potem pada na płask na marmur (1)",
    "ruch: kroki": "kroki w butach po scenicznych deskach (4)",
    "kamera: świst": "krótki świst szybkiego najazdu, 0,3 s (3)",
    "kurz: puf": "miękkie sapnięcie kurzu (2)",
    "miecz: buczenie": "niskie buczenie miecza, przy zamachu wyżej i głośniej (własna ścieżka: miecze.py)",
    "miecz: zderzenie": "krótki trzask prądu z metalem (własna ścieżka: miecze.py)",
    "tło: noc w pokoju": "cichy pokój, zegar za ścianą, noc za oknem (1, w pętli)",
    "tło: pusta scena": "powietrze pustej sali, bardzo cicho (1, w pętli)",
    "tło: urząd": "hala z okienkami, daleki szmer (1, w pętli)",
    "ruch: skok": "skok na poduszce, sprężyny i miękkie lądowanie (3)",
    "ruch: poślizg": "zjazd po trawie i ziemi, zakończony głuchym upadkiem (2)",
    "rakieta: syk": "krótki syk zimnego ognia, papierowa rakieta na drucie (2)",
    "rakieta: spalone": "ciche skwierczenie osmalonych włosów (1)",
    "metal: dźwięk na marmurze": "mała blaszka uderza o marmur i się toczy (1)",
    "drzwi: trzask": "ciężkie drzwi zatrzaskują się, długi pogłos holu (1)",
    "talerz": "talerz podniesiony z obrusa i odstawiony, brzęk sztućców (2)",
    "tkanina: szarpnięcie": "jedno szarpnięcie obrusa, trzepot (2)",
    "ołówek": "szybkie rysowanie grubym ołówkiem (2)",
    "worek": "ciągnięty i puszczony płócienny worek, głuche klapnięcie (2)",
    "kosz: wiklina": "coś lekkiego wpada do wiklinowego kosza (1)",
    "kapelusz: filc": "filc kładziony na wiklinie, stłumione puknięcie (2)",
    "pieczątka: filc": "pieczątka trafia w filc zamiast w papier, głucho (1)",
    "kurtyna": "ciężka kurtyna domyka się albo rozsuwa jednym szurnięciem (2)",
    "telewizor: szum": "szum pustego kanału lampowego telewizora (1, w pętli)",
    "telewizor: przełączenie": "klik gałki i skok głośności (1)",
    "tło: poranek w domu": "dom w sobotni ranek, ptaki za oknem (1, w pętli)",
    "tło: restauracja": "gwar, sztućce, daleki fortepian (1, w pętli)",
    "tło: pokój zimą": "cichy pokój, wiatr za szybą (1, w pętli)",
    "tło: wiatr w trawie": "wiatr w wysokiej trawie, daleki bęben (1, w pętli)",
    "tło: ulica studia": "upał, cykady, daleki samochód (1, w pętli)",
    "tło: gabinet": "wytłumiony gabinet, zegar stojący (1, w pętli)",
    "plaster": "plaster rozwijany i przyklejany, ciche trzaśnięcie (1)",
    "pilnik": "pilnik po grubej tekturze, trzy krótkie ruchy (2)",
    "włącznik": "klik włącznika światła (1)",
    "tektura: zderzenie": "trzy grube tektury zderzają się krawędziami (1)",
    "koła: po szynie": "drewno sunie po szynie (1)",
    "lód: szron": "szron rośnie, drobne trzaski (1)",
    "lód: zamarza": "nagłe zamarznięcie, jeden głęboki trzask (1)",
    "lód: rozbicie": "bryła lodu pęka od uderzenia, odłamki po drewnie (1)",
    "tkanina: owija": "wełniany szalik owijany wokół czegoś twardego (3)",
    "banknot": "jeden banknot szeleści i zostaje w dłoni (2)",
    "brama: łańcuch": "blaszana brama podciągana na łańcuchu, szarpnięciami (1)",
    "guma: klinuje się": "napompowana guma piszczy o metal (2)",
    "drewno: wyrwanie": "futryna puszcza ze ściany, trzask i kurz (1)",
    "pudło: trzęsie się": "tekturowe pudło pełne drobiazgów (1)",
    "szkło: filtr": "metalowy pierścień ze szkłem upada na drewno (3)",
    "flesz": "flesz starej lampy: krótki trzask żarówki (1)",
    "flesz: ładowanie": "cichy, rosnący pisk kondensatora (1)",
    "taczka": "metalowa taczka po trawie, brzęk zegarów (1, w pętli)",
    "metal: rura": "rura wyciągnięta z blachy i rzucona na stertę złomu (2)",
    "guma: siada": "opona siada z westchnieniem (1)",
    "budzik": "dzwonek mechanicznego budzika, 1 s (1)",
    "deszcz: ulewa": "nagły ciężki deszcz na płótnie i metalu (1, w pętli)",
    "sanie": "ciężkie sanie ciągnięte po piasku, skrzyp drewna (1, w pętli)",
    "parasol": "duży parasol otwiera się albo łopoce (2)",
    "śmiech: ekipa": "krótki śmiech trzech osób w dużej hali (2)",
    "napój: pryska": "ktoś parska w filiżankę (1)",
    "wentylator": "stary wentylator na stojaku, metaliczny klekot (1, w pętli)",
    "maszyna licząca": "klawisz i korba biurowej maszyny liczącej (3)",
    "szkło: klosz": "szklany klosz podniesiony z drewnianej podstawy, dźwięczny (1)",
    "zegar: sekundnik": "suchy skok sekundnika szpitalnego zegara (1, co sekundę)",
    "taśma: szelest": "taśma filmowa leci przez palce i układa się w kosz (1, w pętli)",
    "kosz: harmonijka": "płócienny kosz składa się na sprężynie, potem odskakuje (1)",
    "szpula": "metalowa szpula toczy się po blacie i staje (2)",
    "nożyczki": "cięcie taśmy filmowej ciężkimi nożyczkami (4)",
    "sklejarka": "docisk taśmy klejącej na sklejarce, klapnięcie (3)",
    "łokcie na papier": "dwa rękawy naraz kładą się na papierze (1)",
    "papier: szurnięcie": "gruby kartonik zjeżdża po papierze na blat (3, każdy o ton niżej)",
    "łyżka: płatki": "łyżka w misce płatków i chrupnięcie (3)",
    "telewizor: gaśnie": "obraz lampowego telewizora zwija się do kropki (1)",
    "papier: sunie po stole": "twarda okładka rzucona po długim stole (1)",
    "szklanki: brzęk": "rząd szklanek podskakuje od uderzenia w stół (1)",
    "sznur": "gruby sznur szybko odwija się z bloku (2)",
    "żarówki: bieg": "przekaźniki szyldu kina przełączają żarówki (1, w pętli)",
    "żarówki: gasną": "kaskada wyłączników, jeden po drugim (1)",
    "żarówki: zapala się": "jeden przekaźnik i cichy brzęk żarówek (1)",
    "dmuchnięcie": "krótkie dmuchnięcie w kurz (1)",
    "rękaw po szkle": "materiał przeciera gładki panel (2)",
    "krzesło": "krzesło wyszarpnięte spod kogoś, nogi po podłodze (1)",
    "tłum: kolejka": "gwar długiej kolejki na ulicy, coraz głośniejszy (1, w pętli)",
    "huśtawka": "sznur skrzypi o gałąź, wolno i równo (1, w pętli)",
    "tablice: szyna": "duża tekturowa tablica sunie po drewnianej szynie (4, od wolnej do szybkiej)",
    "wiatr: zmiana": "jeden powiew, inny ton na każdą porę roku (4)",
    "głos: ziuum": "dziecko udaje samolot, potem dorosły razem z nim (2)",
    "papier: furkot": "kilkanaście pustych kartek przerzuca wiatr (1)",
    "młotki": "małe młotki w różnym rytmie (1, w pętli)",
    "dach: trzask": "dach pęka i odłamki spadają na beton (1)",
    "papier: wydech": "wielka papierowa harmonijka opada z długim wydechem (1)",
    "klawiatura": "szybkie pisanie na klawiaturze z lat 90. (1, w pętli)",
    "klawiatura: enter": "jeden mocny klawisz (1)",
    "ekran: buczenie": "buczenie kineskopu, rośnie (1)",
    "papier: rozdarcie": "gruby papier rozrywa się od środka (1)",
    "chrupnięcie": "jedno delikatne chrupnięcie sałaty (1)",
    "tłum: wdech": "wspólny wdech sześciu osób (1)",
    "latarka: klik": "wyłącznik latarki (6, każdy trochę inny)",
    "tło: wzgórza": "świerszcze i ciepły wiatr (1, w pętli)",
    "tło: magazyn wieczorem": "wielka hala wieczorem, reflektory buczą (1, w pętli)",
    "tło: pokój z monitorami": "wentylatory komputerów, ciemny pokój (1, w pętli)",
    "świetlówka": "zapłon jarzeniówki, dwa mrugnięcia i brzęczenie (1)",
    "poduszka z tuszem": "guma na mokrej poduszce (2)",
    "roleta: sznurek": "pociągnięcie sznurka rolety (3)",
    "roleta: zacina się": "roleta klinuje się w prowadnicy (1)",
    "omlet: plask": "miękkie plaśnięcie jedzenia na papier (1)",
    "widelec": "widelec o talerz, gryz (2)",
    "skrzynka na listy": "blaszana klapa skrzynki (1)",
    "słuchawka": "podniesienie słuchawki, krótki sygnał (1)",
    "sznur: chlaśnięcie": "gruby kabel owija się o linę (3)",
    "sznur: szelest w trawie": "kabel ciągnięty po trawie (1)",
    "tektura: szarpanina": "gruba okładka szarpana po szkle (2)",
    "tektura: klepnięcie": "dłoń o tekturę pod swetrem (2)",
    "tektura: na szkle": "gruba okładka sunie albo spada na szkło (2)",
    "upadek na podłogę": "dwa miękkie upadki na kamień (2)",
    "koło sterowe": "drewniane koło kręci się i terkocze (3)",
    "skrobanie": "paznokieć zdrapuje naklejkę (3)",
    "drewno na szkle": "drewniane koło kładzione na szkło (1)",
    "klucze na szkle": "pęk kluczy na szkle (1)",
    "szkło: pęka": "krótkie, suche pęknięcie grubej szyby (1)",
    "szkło: rysa biegnie": "pęknięcie wędruje po szkle, trzaski coraz dalej (1)",
    "szkło: okruchy": "kilka okruchów na kamień (1)",
    "okno: uchyla się": "ciężkie skrzydło okna i wiatr (1)",
    "olbrzym: garnitur": "wielka tkanina, niski szelest (1)",
    "głos: do słuchawki": "mruczenie bez słów do telefonu (1)",
    "cisza": "tło schodzi do zera na pół sekundy (1)",
    "atrament": "gęsta kropla rozlewa się po papierze (1)",
    "kłódka": "mosiężna kłódka brzęka (1)",
    "szuflada": "ciężka szuflada na rolkach, trzask (1)",
    "tło: pusta restauracja o świcie": "duża pusta sala, daleka kuchnia (1, w pętli)",
    "tło: biuro nad miastem": "wysoko za szybą, miasto z daleka (1, w pętli)",
    "tło: biuro w nocy": "nocny urząd, lampka brzęczy (1, w pętli)",
    "tło: noc pod kinem": "nocna ulica, szelest namiotów (1, w pętli)",
    "oklaski": "oklaski trzech osób w małym gabinecie, urywają się (1)",
    "tektura: na marmur": "lekki kartonowy dom stawiany na blacie (2)",
    "waga": "skrzypnięcie sprężyny wagi, prawie nic (1)",
    "sejf: koło": "ciężkie stalowe koło sejfu, obrót i rygiel (1)",
    "łańcuszek": "metalowa smycz sunie po marmurze i się napina (1)",
    "koń: kopyta": "drewniane łupinki udające kopyta, szybko (1)",
    "szkło: nuta": "pojedyncza nuta potartego kieliszka (1)",
    "płótno: osiada": "lekki płócienny pokrowiec osiada na metalu, bardzo cicho (1)",
    "deszcz: szyba": "spokojny deszcz po szybie, noc (1, w pętli)",
    "ołówek: słowo": "powolne pisanie ołówkiem po papierze, z bliska (1)",
    "papier: złożenie": "duży arkusz składa się na pół, jak zamykane drzwi (1)",
    "datownik": "metalowy datownik stempluje papier na drewnie (2)",
    "dzwonek: ton": "krótki ton dzwonka, dwa razy o różnej wysokości (2)",
    "pięść w papier": "pięść dociska papier do deski (1)",
    "tektura: spada na deski": "gruba kartonowa cyfra spada z półki na scenę (2)",
    "nitka: struna": "napięta nitka brzęczy jak struna (2)",
    "szpilka": "szpilka wbita w korek (1)",
    "teczka: otwarcie": "tekturowa teczka otwiera się w ciszy (1)",
    "mól": "cichutki trzepot papierowych skrzydeł (2)",
    "liczydło": "kliknięcie paciorka na liczydle (3)",
    "roleta: rozwija się": "duża papierowa roleta rozwija się i stuka wałkiem, trzy tony w górę (3)",
    "projektor: terkot": "projektor 35 mm, terkot; druga wersja jaśniejsza (2, w pętli)",
    "projektor: staje": "projektor zwalnia i staje (1)",
    "gilotynka": "ostrze sklejarki przecina taśmę (1)",
    "piła": "jedno pociągnięcie ręcznej piły przez gruby papier (2)",
    "sterta: na chodnik": "ciężka sterta papieru stuka o kamień (2)",
    "pudło: ciężkie": "wielkie pudło postawione na metalowym wózku, stęknięcie (1)",
    "pudło: pokrywa": "tekturowa pokrywa zdjęta i odstawiona, pusty dźwięk (1)",
    "blok: rozwija się": "gruby blok papieru rozwija się w dół, szelest (1)",
    "datownik: muśnięcie": "guma ledwo dotyka papieru (3)",
    "bloczek": "sznurek na małym drewnianym bloczku (1)",
    "papier: wachlarz": "piętnaście kartek przelatuje pod kciukiem (1)",
    "tło: sala banku": "wysoka hala banku, pogłos i kroki z daleka (1, w pętli)",
    "tło: dom pisarki": "ciepłe popołudnie, świerszcze za oknem (1, w pętli)",
    "tło: cichy pokój": "pusty pokój rano, prawie cisza (1, w pętli)",
    "tło: kabina": "mała blaszana kabina, wentylator projektora (1, w pętli)",
    "tło: magazyn": "długi magazyn z papierem, głucha cisza (1, w pętli)",
    "tło: pustynia": "gorący wiatr po piasku (1, w pętli)",
    "tło: hala zdjęciowa": "wielka hala, daleki młotek (1, w pętli)",
    "tło: szpital w nocy": "nocny korytarz szpitala, bardzo cicho (1, w pętli)",
    "tło: montażownia": "nocna montażownia, szum przeglądarki (1, w pętli)",
    "tło: ulica wieczorem": "letni wieczór w mieście, auta i neon (1, w pętli)",
    "tło: bar": "mały bar, sztućce i lada (1, w pętli)",
    "tło: hala biura": "biurowy korytarz, świetlówki (1, w pętli)",
    "tło: parking w upale": "upał, cykady, daleka autostrada (1, w pętli)",
    "tło: sklep w Londynie": "ciasny sklep, deszcz za szybą, zegar (1, w pętli)",
    "tło: świt na lotnisku": "wiatr w trawie, daleki skowronek (1, w pętli)",
    "tło: marmurowy hol": "pusty hol z długim pogłosem (1, w pętli)",
}


def _cz(klucz):
    for m in render._MIEJSCA:
        if hasattr(m, "cz_" + klucz):
            return getattr(m, "cz_" + klucz)()
    raise KeyError(f"ujęcie {klucz} nie ma funkcji cz_{klucz}()")


def z_d_sekret(c, T):
    return [(0.0, "tło: pusta scena", "tło przez całe ujęcie")] + [(max(0.0, q - 0.16), "kamera: świst", f"zamach mieczami nr {i + 1}") for i, q in enumerate(c["ciosy"])] + [
        (c["spycha"], "tektura: zderzenie", "złoczyńca spycha bohatera"), (c["opuszcza"], "kamera: świst", "miecze opadają"), (c["dlon"], "płótno: osiada", "wyciągnięta dłoń, peleryna opada")] + [
        (0.0, "miecz: buczenie", "dwa miecze buczą, przy zamachu wyżej")] + [(q, "miecz: zderzenie", f"zderzenie nr {i + 1}") for i, q in enumerate([*c["ciosy"], c["spycha"]])]


def z_d_calosc(c, T):
    return [(0.0, "tło: pusta scena", "tło przez całe ujęcie"), (0.02, "kamera: świst", "szybki odjazd od płótna"), (0.12, "ruch: skok", "Lucas wyskakuje zza rampy")] + [(q, "tektura: klepnięcie", f"kukiełki zderzają się, raz {i + 1}") for i, q in enumerate(c["macha"])] + [
        (c["klania"], "tektura: klepnięcie", "wszyscy troje się kłaniają"), (0.0, "miecz: buczenie", "ciszej, bo to kukiełki")] + [(q, "miecz: zderzenie", f"zderzenie kukiełek nr {i + 1}") for i, q in enumerate(c["macha"])]


def z_d_inny(c, T):
    return [(0.0, "tło: pusta scena", "tło przez całe ujęcie"), (0.0, "miecz: buczenie", "gaśnie, kiedy miecze spadają za płótno"), (0.08, "sznur", "FIRST SCRIPT 1978 zjeżdża na sznurkach"), (0.42, "tablica: kołysze się", "tabliczka dobija"), (0.5, "tektura: spada na deski", "kukiełka bohatera i miecz znikają za płótnem"),
            (c["duch"], "metal: sprężynka", "duch FATHER wyskakuje na sprężynie"), (c["wzrusza"], "tkanina: szarpnięcie", "złoczyńca wzrusza ramionami")]


# ---------- widownia ----------

def z_sub_liczba(c, T):
    return [(0.0, "tło: pusta scena", "tło przez całe ujęcie"), (0.02, "krzesło", "sto głów podnosi się naraz"), (0.04, "sznur", "tablica spada na sznurkach"), (0.30, "tablica: kołysze się", "tablica dobija"), (c["obrot"], "papier: gruba karta", "tablica obraca się na 88%"),
            (c["kartki"][0], "papier: furkot", "dwanaście czerwonych kartek w górę")]


def z_sub_prosba(c, T):
    return [(0.0, "tło: pusta scena", "tło przez całe ujęcie"), (0.0, "sznur", "serce i dymek zjeżdżają"), (c["bije"], "papier: przyklejenie", "serce podskakuje"), (c["gada"], "papier: przyklejenie", "dymek podskakuje"), (c["sub"], "sznur", "spada SUBSCRIBE"),
            (c["sub"] + 0.28, "tablica: kołysze się", "tabliczka dobija"), (c["tak"], "pieczątka", "YES"), (c["kartki"], "papier: furkot", "cała widownia podnosi kartki")]


def z_sub_final(c, T):
    return [(0.0, "tło: pusta scena", "tło przez całe ujęcie"), (0.0, "koła: po szynie", "wjeżdżają dwa pudełka"), (0.46, "tektura: spada na deski", "pudełka stają"), (c["serce"], "sznur", "serce na sznurku"), (c["sub"], "sznur", "spada SUBSCRIBE"), (c["sub"] + 0.28, "tablica: kołysze się", "tabliczka dobija"),
            (c["plan"][0], "papier: furkot", "głosy lecą do PLAN"), (c["plan"][0] + 0.46, "papier: spada", "pierwszy głos wpada"), (c["impro"][0], "papier: furkot", "głosy lecą do IMPROVISATION"), (c["impro"][0] + 0.46, "papier: spada", "wpadają do drugiego pudełka")]


def z_d_jeden(c, T):
    return [(0.0, "tło: pusta scena", "tło przez całe ujęcie"), (0.05, "papier: gruba karta", "otwiera się okładka"), (c["okladka"], "papier: gruba karta", "okładka uderza o pulpit"),
            (c["kartka"][0], "papier: strona", "przewraca się pierwsza strona"), (c["najazd1"], "kamera: świst", "szybki najazd na kalendarz"), (c["january"], "papier: spada", "kartka z kalendarza wpada na stronę"),
            (c["spinacz"], "metal: spinacz", "spinacz łapie kartkę")] + [(q, "maszyna: klawisz", f"cyfra {z}") for q, z in zip(c["rok"], "1975")] + [(c["najazd2"], "kamera: świst", "szybki najazd na EPISODE ONE")]


def z_d_dwa(c, T):
    return [(0.0, "tło: pusta scena", "tło przez całe ujęcie")] + [(max(0.0, q), "papier: strona", f"strona {i + 1}") for i, q in enumerate(c["strony"])] + [
        (c["najazd"], "kamera: świst", "szybki najazd na ostatnią stronę"), (c["sprezynka"], "metal: sprężynka", "wyskakuje tabliczka EPISODE TWO")]


def z_d_cztery(c, T):
    return [(0.0, "tło: urząd", "tło przez całe ujęcie"), (c["wierci"], "skrobanie", "ONE wierci się pod palcami"), (c["odrywa"], "papier: odklejanie", "ONE puszcza"), (c["odrywa"] + 1.0, "papier: spada", "ONE opada na podłogę"), (c["four"], "papier: przyklejenie", "FOUR klepnięte dłonią")]


def z_d_pytanie(c, T):
    return [(0.0, "tło: pusta scena", "tło przez całe ujęcie"), (0.05, "ruch: kroki", "Lucas wchodzi do okładki"), (c["four"], "papier: przyklejenie", "przygładza lewy róg FOUR"),
            (c["plan"], "papier: zwinięcie", "prawy róg odskakuje"), (c["plan"] + 0.15, "ruch: kroki", "bieg na drugą stronę"), (c["docisk"], "papier: przyklejenie", "dociska prawy róg"),
            (c["lewy2"], "papier: zwinięcie", "lewy róg odskakuje drugi raz"), (c["v"], "papier: przyklejenie", "obie dłonie na obu końcach"), (c["oba"], "papier: zwinięcie", "oba rogi naraz, spod FOUR widać ONE")]


def z_d_tytul(c, T):
    return [(0.0, "tło: marmurowy hol", "tło przez całe ujęcie"), (c["zatrz"], "drzwi: domknięcie", "skrzydło się domyka"), (c["zatrz"] + 0.05, "tablica: kołysze się", "tytuł kołysze się na gwoździach"),
            (c["ud"], "pieczątka: wielka", "REJECTED uderza w tabliczkę z tytułem"), (c["ud"] + 0.02, "metal: gwóźdź", "pierwszy gwóźdź wyskakuje"),
            (c["zryw"], "metal: gwóźdź", "tytuł zrywa się z drugiego"), (c["ladu"], "tablica: upadek", "krawędź uderza o marmur, tytuł pada na płask"), (c["klap"] + 0.12, "kurz: puf", "kurz spod tablicy"),
            (T - 0.62, "kurtyna", "kurtyna się domyka, naklejka 1")]


# ---------- akt 1 ----------

def z_flash_chce(c, T):
    return [(0.0, "tło: poranek w domu", "tło przez całe ujęcie"), (0.0, "kurtyna", "kurtyna się rozsuwa, akt 1"), (0.0, "telewizor: szum", "ekran śnieży")] + [(q, "ruch: skok", "chłopiec skacze na poduszce") for q in c["skoki"]] + [
        (c["start"], "rakieta: syk", "rakieta wylatuje z ekranu"), (c["nad"], "rakieta: spalone", "osmala grzywkę"), (c["nad"] + 1.6, "rakieta: syk", "wraca nad oknem"), (c["lapie"], "papier: przyklejenie", "chłopiec łapie rakietę w ramiona")]


def z_serial_srodek(c, T):
    return [(0.0, "tło: poranek w domu", "tło przez całe ujęcie"), (0.0, "ruch: kroki", "bieg z miską"), (c["zrywa"], "papier: odklejanie", "zrywa kartkę SATURDAY"), (c["zrywa"] + 1.1, "papier: spada", "kartka ląduje na dywanie"),
            (c["tabl"] - 0.22, "kamera: świst", "szybki najazd na ekran"), (c["tabl"], "telewizor: przełączenie", "CHAPTER 8 już trwa"), (c["wraca"], "ruch: kroki", "cofa się za drzwi"), (c["zaglada"], "ruch: kroki", "zagląda jeszcze raz")]


def z_flash_odmowa(c, T):
    return [(0.0, "tło: marmurowy hol", "tło przez całe ujęcie"), (0.0, "ruch: kroki", "Lucas idzie z rakietą"), (c["trzask"], "drzwi: trzask", "drzwi odcinają dziób"), (c["trzask"] + 0.03, "kamera: świst", "szybki najazd na ucięty kadłub"),
            (c["laduje"], "metal: dźwięk na marmurze", "dziób spada i się toczy"), (c["but"], "papier: przyklejenie", "dziób zatrzymuje się na bucie")]


def z_flash_wlasny(c, T):
    return [(0.0, "tło: restauracja", "tło przez całe ujęcie"), (0.0, "ołówek", "Lucas rysuje na obrusie"), (c["talerz"], "talerz", "Coppola unosi talerz"), (c["szarp"], "tkanina: szarpnięcie", "kelner ściąga obrus"),
            (c["szarp"] + 0.05, "porcelana: staje", "kieliszki brzęczą i stoją"), (c["reka"], "ołówek", "ołówek stuka o goły blat")]


def z_d_agent(c, T):
    return [(0.0, "tło: pokój zimą", "tło przez całe ujęcie"), (0.0, "papier: strona", "kartki wlatują"), (c["bok"], "papier: strona", "obrót na bok"), (c["do_gory"], "papier: strona", "obrót do góry nogami"),
            (c["tyl"], "papier: strona", "czyta od tyłu"), (c["oddaje"], "papier: strona", "oddaje kartkę dwoma palcami")]


def z_forteca(c, T):
    return [(0.0, "tło: wiatr w trawie", "tło przez całe ujęcie"), (0.0, "ruch: kroki", "marsz orszaku"), (c["chlopi"] - 0.3, "ruch: kroki", "wpadają chłopi"), (c["chlopi"], "worek", "szarpią worek"),
            (c["puszcza"], "worek", "worek puszcza"), (c["puszcza"] + 0.15, "ruch: poślizg", "obaj zjeżdżają ze zbocza"), (c["dol"], "kurz: puf", "kurz z trawy")]


def z_studia_nie(c, T):
    a, b = c["stemple"]
    return [(0.0, "tło: ulica studia", "tło przez całe ujęcie"), (0.0, "ruch: kroki", "Lucas idzie wzdłuż bram"), (a, "pieczątka", "United Artists: REJECTED"), (a + 0.25, "ruch: kroki", "idzie dalej"),
            (b, "pieczątka", "Universal: REJECTED"), (b + 0.25, "ruch: kroki", "idzie dalej"), (c["kapelusz"], "pieczątka: filc", "trzeci stempel trafia w kapelusz")]


def z_ladd_tak(c, T):
    return [(0.0, "tło: gabinet", "tło przez całe ujęcie")] + [(q, "papier: strona", f"Ladd przerzuca kartkę {i + 1}") for i, q in enumerate(c["kartki"])] + [
        (c["zamyka"], "papier: gruba karta", "zamyka maszynopis"), (c["patrzy"], "kamera: świst", "szybki najazd na twarze"), (c["tak"], "pieczątka", "YES")]


def z_prawa_zabawki(c, T):
    return [(0.0, "tło: gabinet", "tło przez całe ujęcie")] + [(q, "papier: strona", "umowy jadą do teczki") for q in c["zgarnia"]] + [(c["chwieje"], "kamera: świst", "szybki najazd na SEQUEL RIGHTS"), (c["zmiata"], "papier: spada", "kartka zmieciona ze stołu"),
            (c["wpada"], "kosz: wiklina", "kartka wpada do kosza"), (c["kapelusz"], "kapelusz: filc", "kapelusz nakrywa kosz"), (T - 0.62, "kurtyna", "kurtyna się domyka, naklejka 2")]


def z_szkice_krew(c, T):
    return [(0.0, "tło: noc w pokoju", "tło przez całe ujęcie"), (0.0, "kurtyna", "kurtyna się rozsuwa, akt 2"), (0.05, "ołówek", "skreśla pierwsze słowo"), (c["pisze"], "ołówek", "pisze następne"), (c["skresla2"], "ołówek", "skreśla i to"),
            (c["plaster"], "plaster", "plaster na palcu")]


def z_szkic_general(c, T):
    return [(0.0, "tło: pusta scena", "tło przez całe ujęcie")] + [(q, "maszyna: klawisz", f"HERO: GENERAL, litera {i + 1}") for i, q in enumerate(c["general"])] + [(q, "maszyna: klawisz", f"AGE 60, znak {i + 1}") for i, q in enumerate(c["wiek"])] + [
        (c["broda"], "papier: przyklejenie", "siwa broda na karcie"), (c["garbi"], "papier: gruba karta", "karta się garbi"), (c["sapie"], "kurz: puf", "karta sapie")]


def z_szkic_syn(c, T):
    return [(0.0, "tło: pusta scena", "tło przez całe ujęcie"), (0.0, "ołówek", "czerwona kreska przez GENERAL"), (c["broda"], "papier: odklejanie", "broda schodzi z karty"), (c["wiek"], "ołówek", "rzucona kredka przekreśla AGE 60"), (c["artysta"], "maszyna: klawisz mocno", "ARTIST"), (c["beret"], "kapelusz: filc", "beret ląduje na karcie"),
            (c["olowek"], "ołówek", "wielki ołówek sięga do karty"), (c["odpycha"], "papier: gruba karta", "karta odpycha ołówek")]


def z_szkic_dziewczyna(c, T):
    a, b = c["arkusze"]
    return [(0.0, "tło: pusta scena", "tło przez całe ujęcie"), (0.05, "ołówek", "ołówek szuka miejsca"), (a, "papier: strona", "przelatuje pierwszy miesiąc 1975"), (b, "papier: strona", "przelatuje drugi miesiąc"),
            (c["s"] - 0.34, "kamera: świst", "szybki najazd na HE"), (c["s"], "papier: przyklejenie", "S przed HE"), (c["kiwa"], "papier: gruba karta", "karta kiwa")]


def z_d_trzy(c, T):
    return [(0.0, "tło: pusta scena", "tło przez całe ujęcie"), (0.0, "koła: po szynie", "trzy okładki jadą po szynach"), (c["zderzenie"], "tektura: zderzenie", "zderzają się brzegami"), (c["odskok"], "papier: spada", "odskakują"),
            (c["pilnik"], "pilnik", "Lucas podpiłowuje brzeg")]


def z_fox_efekty(c, T):
    return [(0.0, "tło: hala biura", "tło przez całe ujęcie"), (0.0, "ruch: kroki", "urzędnik pcha karton"), (c["wklada"], "metal: sprężynka", "lampka nie mieści się do kartonu"), (c["zjezdza"], "koła: po szynie", "stół zjeżdża za drzwi"),
            (c["za_drzwi"], "drzwi: domknięcie", "drzwi za kartonem"), (c["gasi"], "włącznik", "gasi światło")]


def z_ilm_magazyn(c, T):
    return [(0.0, "tło: parking w upale", "tło przez całe ujęcie"), (0.0, "brama: łańcuch", "brama idzie w górę"), (c["wchodzi"] - 0.6, "ruch: kroki", "studentka i brodacz wchodzą"), (c["klinuje"], "guma: klinuje się", "basen klinuje się w bramie"),
            (c["puszcza"], "drewno: wyrwanie", "wchodzi razem z futryną"), (c["puszcza"] + 0.05, "kurz: puf", "kurz spod futryny")]


def z_fox_stop(c, T):
    return [(0.0, "tło: gabinet", "tło przez całe ujęcie"), (0.0, "lód: szron", "szron biegnie po stole"), (c["zastyga"], "lód: szron", "zarząd zastyga, rosną sople"), (c["lod"], "lód: zamarza", "maszynopis w bryle lodu")] + [
        (q, "tkanina: owija", f"szalik, zwój {i + 1}") for i, q in enumerate(c["szalik"])]


def z_d_budzet(c, T):
    return [(0.0, "tło: gabinet", "tło przez całe ujęcie"), (c["rozbija"], "lód: rozbicie", "pieczątka YES rozbija lód"), (c["rozbija"] + 0.01, "pieczątka", "YES na maszynopisie"), (c["rozbija"] + 0.8, "ruch: kroki", "Ladd wychodzi"), (c["kwota"] - 0.12, "kamera: świst", "szybki najazd na kwotę"),
            (c["siada"], "banknot", "banknot siada na dłoni"), (c["odwraca"], "banknot", "Lucas sprawdza drugą stronę")]


def z_d_lampa(c, T):
    return [(0.0, "tło: sklep w Londynie", "tło przez całe ujęcie"), (0.0, "pudło: trzęsie się", "ktoś szuka w pudle")] + [(q + 0.75, "szkło: filtr", f"filtr {i + 1} spada") for i, q in enumerate(c["filtry"])] + [
        (c["wynurza"], "kurz: puf", "Christian wynurza się z pudła"), (c["najazd"], "kamera: świst", "szybki najazd na uchwyt"), (c["najazd"] + 0.3, "flesz: ładowanie", "lampa się ładuje"), (c["blysk"], "flesz", "zwykły flesz")]


def z_d_kokpit(c, T):
    return [(0.0, "tło: świt na lotnisku", "tło przez całe ujęcie"), (0.0, "taczka", "taczka jedzie"), (c["rura"], "metal: rura", "rura wychodzi z silnika"), (c["wrzuca"], "metal: rura", "rura na stercie"), (c["siada"], "guma: siada", "taczka siada na kole"),
            (c["stroz"], "ruch: kroki", "stróż wychodzi spod skrzydła"), (c["daje"], "metal: dźwięk na marmurze", "budzik na zegarach"), (c["dzwoni"], "budzik", "budzik dzwoni"), (T - 0.62, "kurtyna", "kurtyna się domyka, naklejka 3")]


def z_pustynia_deszcz(c, T):
    return [(0.0, "tło: pustynia", "tło przez całe ujęcie"), (0.0, "kurtyna", "kurtyna się rozsuwa, naklejka 3"), (0.1, "sanie", "ekipa ciągnie kamerę"), (c["staja"], "kurz: puf", "sanie stają w piasku"),
            (c["leje"], "deszcz: ulewa", "chmura puszcza deszcz"), (c["parasol"], "parasol", "parasol przechodzi nad kamerę, ludzie mokną")]


def z_hala_smiech(c, T):
    return [(0.0, "tło: hala zdjęciowa", "tło przez całe ujęcie"), (0.0, "śmiech: ekipa", "ekipa czyta maszynopis"), (c["pryska"], "napój: pryska", "ktoś parska w filiżankę")] + [(q, "papier: strona", f"kartka {i + 1} na sznurku") for i, q in enumerate(c["wiesza"])]


def z_ilm_garstka(c, T):
    return [(0.0, "wentylator", "tło przez całe ujęcie"), (0.0, "maszyna licząca", "rachunek wychodzi z maszyny"), (0.7, "maszyna licząca", "kolejne zera"), (1.3, "maszyna licząca", "kolejne zera"), (c["idzie"], "ruch: kroki", "Lucas idzie pod prąd"),
            (c["podnosi"], "szkło: klosz", "klosz w górę"), (c["podnosi"] + 0.02, "kamera: świst", "szybki najazd na garstkę klatek")]


def z_szpital(c, T):
    return [(0.0, "tło: szpital w nocy", "tło przez całe ujęcie, bez muzyki"), (0.0, "koła: po szynie", "łóżko wjeżdża na kółkach"), (0.0, "zegar: sekundnik", "skok co sekundę"), (c["bierze"], "metal: spinacz", "pielęgniarka bierze krążek stetoskopu"), (c["piers"], "łokcie na papier", "zimny krążek: Lucasowi ręce wyskakują w górę"),
            (c["puszcza"] + 0.5, "płótno: osiada", "opada na poduszkę")]


def z_montaz_kosz(c, T):
    return [(0.0, "tło: montażownia", "tło przez całe ujęcie"), (0.0, "taśma: szelest", "kilometr taśmy leci do kosza"), (c["sklada"], "kosz: harmonijka", "kosz się składa"), (c["spada"], "kamera: świst", "kosz odskakuje"),
            (c["laduje"], "worek", "ląduje w większym koszu"), (c["szpula"], "szpula", "wtacza się pusta szpula")]


def z_montaz_troje(c, T):
    z = [(0.0, "tło: montażownia", "tło przez całe ujęcie")] + [(0.28 + 0.56 * i, "nożyczki", "cięcie w rytmie") for i in range(int((c["prosto"] - 0.4) / 0.56))]
    return z + [(c["marcia"] + 0.3, "sklejarka", "klej: Marcia Lucas"), (c["chew"] + 0.3, "sklejarka", "klej: Richard Chew"), (c["hirsch"] + 0.2, "sklejarka", "klej: Paul Hirsch"), (c["prosto"], "taśma: szelest", "taśma napina się w jedną linię")]


def z_kurtz_pomysl(c, T):
    return [(0.0, "tło: montażownia", "tło przez całe ujęcie"), (c["lokcie"] - 0.9, "ruch: kroki", "montażystka za plecami"), (c["lokcie"], "łokcie na papier", "obaj zakrywają okładkę"), (c["odchodzi"], "ruch: kroki", "montażystka odchodzi"),
            (c["rozsuwa"], "kamera: świst", "szybki najazd na pół cyfry")]


def z_kurtz_srodek(c, T):
    return [(0.0, "tło: montażownia", "tło przez całe ujęcie")] + [(q, "papier: przyklejenie", "Lucas dociska III") for q in (0.2, 0.62, 1.04)] + [(q, "papier: przyklejenie", f"{n} na okładce") for q, n in zip(c["klade"][1:], ("IV", "V"))] + [
        (q, "papier: szurnięcie", f"{n} zjeżdża") for q, n in zip(c["zjazd"], ("III", "IV", "V"))]


def z_kurtz_serial(c, T):
    return [(0.0, "tło: poranek w domu", "tło przez całe ujęcie"), (c["siada"], "ruch: skok", "chłopiec siada"), (c["dosiada"] + 0.42, "ruch: skok", "dosiada się Lucas"), (c["dosiada"] + 0.60, "ruch: skok", "dosiada się Kurtz")] + [
        (q + 0.2, "łyżka: płatki", "chrupnięcie") for q in c["chrup"]] + [(c["gasnie"] + 0.55, "telewizor: gaśnie", "gaśnie CHAPTER 8")]


def z_fox_nie(c, T):
    return [(0.0, "tło: gabinet", "tło przez całe ujęcie"), (0.0, "papier: sunie po stole", "okładka z IV jedzie do prezesa"), (c["spada"], "sznur", "pieczątka spada na sznurze"), (c["uderza"], "pieczątka: wielka", "REJECTED"),
            (c["uderza"] + 0.03, "szklanki: brzęk", "szklanki na całym stole"), (c["wstaje"], "sznur", "pieczątka idzie w górę"), (c["krawat"], "tkanina: szarpnięcie", "prezes podnosi krawat")]


def z_kina32(c, T):
    return [(0.0, "tło: ulica wieczorem", "tło przez całe ujęcie"), (0.0, "żarówki: bieg", "żarówki biegną dookoła szyldu"), (c["dmucha"], "dmuchnięcie", "bileter dmucha na puste miejsce"), (c["przeciera"], "rękaw po szkle", "przeciera rękawem"),
            (c["gasnie"], "żarówki: gasną", "szyld gaśnie"), (c["zapala"], "żarówki: zapala się", "zostaje samo 32"), (c["zapala"] + 0.01, "kamera: świst", "szybki najazd na 32")]


def z_premiera_kolejka(c, T):
    return [(0.0, "tło: ulica wieczorem", "tło do odjazdu"), (0.0, "tłum: kolejka", "gwar rośnie do odjazdu, za szybą cichnie"), (c["wychodzi"], "ruch: kroki", "koniec kolejki wychodzi zza rogu"), (c["odjazd"], "kamera: świst", "odjazd do baru"),
            (c["bar"], "tło: bar", "tło od odjazdu do końca"), (c["bierze"], "krzesło", "ktoś zabiera krzesło"), (T - 0.62, "kurtyna", "kurtyna się domyka, naklejka 4")]


def z_fox_drugi(c, T):
    return [(0.0, "kurtyna", "kurtyna się rozsuwa, naklejka 4"), (0.0, "oklaski", "zarząd klaszcze, dopóki nie stanie kartka"), (c["kartka"], "papier: szurnięcie", "pusta kartka jedzie po blacie i ucina oklaski"), (c["nos"], "papier: przyklejenie", "kartka staje na nosie Lucasa"),
            (c["nos"] + 0.02, "kamera: świst", "szybki najazd na twarz")]


def z_finansuje(c, T):
    return [(0.0, "tło: sala banku", "tło przez całe ujęcie"), (c["dom"], "tektura: na marmur", "papierowy dom na wadze"), (c["warsztat"], "tektura: na marmur", "warsztat obok"), (c["kapelusz"], "kapelusz: filc", "kapelusz na dachu"), (c["kapelusz"] + 0.04, "waga", "waga ledwo drgnie"),
            (c["sejf"] - 0.1, "kamera: świst", "szybki odjazd do sejfu"), (c["sejf"] - 0.05, "sejf: koło", "koło sejfu i drzwi"), (c["walizka"], "łańcuszek", "walizka sunie po ladzie na smyczy"), (c["walizka"] + 0.68, "łańcuszek", "bankier szarpie smycz")]


def z_brackett_wejscie(c, T):
    return [(0.0, "tło: dom pisarki", "tło przez całe ujęcie")] + [(q, "maszyna: klawisz", f"litera {i + 1} podpisu") for i, q in enumerate(c["litery"])] + [(1.08, "maszyna: powrót wózka", "wózek wraca"), (c["kon"], "koń: kopyta", "papierowy koń w rytmie czcionek"),
            (c["rakieta"], "rakieta: syk", "papierowa rakieta startuje"), (c["przesuwa"], "papier: szurnięcie", "Brackett odsuwa konia o krok")]


def z_brackett_duch(c, T):
    return [(0.0, "tło: dom pisarki", "tło przez całe ujęcie")] + [(q, "maszyna: klawisz", "litera") for q in c["luke"] + c["father"]] + [(q, "maszyna: klawisz mocno", "litera słowa VILLAIN") for q in c["villain"]] + [
        (q, "maszyna: powrót wózka", "kartka przesuwa się o wiersz") for q in c["wiersz"][:2]] + [(c["duch"], "szkło: nuta", "FATHER unosi się nad kartkę")]


def z_brackett_smierc(c, T):
    return [(0.0, "tło: cichy pokój", "sama cisza pokoju; muzyka milknie na cięciu"), (0.30, "płótno: osiada", "pokrowiec opada na maszynę")]


def z_lucas_sam(c, T):
    return [(0.0, "deszcz: szyba", "tło przez całe ujęcie"), (c["odsuwa"], "krzesło", "jedno skrzypnięcie krzesła"), (c["pisze"], "ołówek: słowo", "pierwsze słowo")]


def z_lucas_ojciec(c, T):
    return [(0.0, "deszcz: szyba", "tło przez całe ujęcie"), (0.0, "ołówek", "łuk od VILLAIN w górę, coraz szybciej"), (c["zaciska"], "nitka: struna", "łuk napina się jak sznurek"), (c["sklada"], "papier: złożenie", "kartka składa się"), (c["sklada"] + 0.01, "kamera: świst", "najazd na oba słowa")] + [
        (q, "ołówek", "kreska znaku równości") for q in c["rowna"]]


def z_d_skok(c, T):
    return [(0.0, "tło: pusta scena", "tło przez całe ujęcie")] + [(q, "datownik", "APRIL 1978") for q in c["daty"]] + [(c["two"], "dzwonek: ton", "zapala się TWO"), (c["odwraca"][0], "papier: gruba karta", "na półce odwraca się THREE"), (c["odwraca"][1], "papier: gruba karta", "odwraca się FOUR"), (c["five"], "pięść w papier", "Lucas dociska FIVE"), (c["five"] + 0.02, "dzwonek: ton", "wyższy ton pod FIVE"), (c["spada"], "kamera: świst", "szarpnięcie do półki"),
            (c["spada"] + 0.58, "tektura: spada na deski", "THREE na deskach"), (c["spada"] + 0.92, "tektura: spada na deski", "FOUR na deskach")]


def z_d_wniosek(c, T):
    return [(0.0, "tło: cichy pokój", "tło przez całe ujęcie"), (c["napiety"], "nitka: struna", "nitka napina się od FATHER do FIVE"), (c["szpilka"], "szpilka", "szpilka w połowie nitki"), (c["zjezdza"], "sznur", "teczka QUOTES zjeżdża z góry"), (c["otwiera"], "teczka: otwarcie", "teczka otwiera się sama"),
            (c["otwiera"] + 0.20, "kamera: świst", "szybki najazd do teczki"), (c["skrzydla"], "mól", "mól trzepocze i siada")]


def z_liczenie(c, T):
    return [(0.0, "tło: pusta scena", "tło przez całe ujęcie"), (0.0, "sznur", "dwie okładki jadą na nitkach"), (c["staja"], "liczydło", "okładki stają obok siebie"), (c["klania"], "liczydło", "lewa się kłania"), (c["leci"], "papier: spada", "karteczka FOUR sfruwa"), (c["siada"], "liczydło", "FOUR trafia w puste miejsce")]


def z_trzy_puste(c, T):
    return [(0.0, "tło: pusta scena", "tło przez całe ujęcie")] + [(q, "roleta: rozwija się", f"okładka {i + 1}") for i, q in enumerate(c["rolety"])] + [(0.3, "ruch: kroki", "Lucas idzie pod okładki"), (c["schyla"], "tkanina: szarpnięcie", "Lucas się kuli")]


def z_dopis(c, T):
    return [(0.0, "tło: kabina", "tło przez całe ujęcie"), (0.0, "projektor: terkot", "stara taśma jedzie"), (c["stop"], "projektor: staje", "operator zatrzymuje taśmę"), (c["stop"] + 0.08, "sznur", "zawieszka APRIL 1981"), (c["tnie"], "gilotynka", "cięcie"), (c["bierze"], "papier: strona", "świeży pasek"),
            (c["wkleja"], "sklejarka", "pasek EPISODE IV w szczelinie"), (c["kciuk"], "papier: przyklejenie", "kciuk dociska"), (c["rusza"], "projektor: terkot", "projektor rusza jaśniejszym tonem")]


def z_lucas_wersja(c, T):
    return [(0.0, "tło: ulica studia", "tło przez całe ujęcie"), (0.0, "taczka", "skrzypi pod ciężarem")] + [(q, "piła", f"cięcie {i + 1}") for i, q in enumerate(c["ciecie"])] + [(c["spada"] + 0.2, "sterta: na chodnik", "dwa plastry stają na chodniku"), (c["rusza"], "taczka", "lżejsza turkocze szybciej")]


def z_kurtz_nieprawda(c, T):
    return [(0.0, "tło: magazyn", "tło przez całe ujęcie"), (c["kladzie"], "pudło: ciężkie", "pudło na wózku"), (c["dmucha"], "dmuchnięcie", "Kurtz zdmuchuje kurz"), (c["pokrywa"], "pudło: pokrywa", "pokrywa schodzi"), (c["zaglada"] + 0.34, "kamera: świst", "szarpnięcie do pudła"), (c["wyjmuje"], "papier: strona", "jedna mała kartka"), (c["mol"], "mól", "mól wylatuje")]


def z_d_szostka(c, T):
    return [(0.0, "tło: magazyn", "tło przez całe ujęcie"), (0.0, "papier: szurnięcie", "żółty blok zsuwa się z półki"), (c["rozwija"], "blok: rozwija się", "od EPISODE ONE do EPISODE SIX")] + [(q, "datownik: muśnięcie", "datownik szuka daty") for q in c["pac"]] + [(c["six"], "ołówek", "kółko wokół EPISODE SIX"), (c["stempel"], "datownik", "znak zapytania zamiast daty")]


def z_uczciwie(c, T):
    return [(0.0, "tło: magazyn", "tło przez całe ujęcie"), (0.0, "bloczek", "teczka NOTES zjeżdża na sznurku"), (c["lapie"], "papier: przyklejenie", "Lucas łapie teczkę oburącz"), (c["wachlarz"], "papier: wachlarz", "piętnaście kartek"), (c["metka"], "papier: spada", "metka 15 PAGES")]


def z_d_notatki(c, T):
    return [(0.0, "tło: pusta scena", "tło przez całe ujęcie"), (0.0, "papier: szurnięcie", "teczka wsuwa się pod okładkę"), (c["uchyla"], "papier: gruba karta", "okładka otwiera się jak drzwi"), (c["strona2"], "papier: strona", "następna strona, biała"), (c["strona3"], "papier: strona", "jeszcze jedna, też biała"), (T - 0.62, "kurtyna", "kurtyna się domyka, naklejka 5")]


def z_czekanie(c, T):
    return [(0.0, "tło: wzgórza", "tło przez całe ujęcie"), (0.0, "huśtawka", "pusta huśtawka się buja")] + [(max(0.0, c[k][0]), "tablice: szyna", f"wjeżdża {n}") for k, n in (("lato", "lato"), ("jesien", "jesień"), ("zima", "zima"))] + [(max(0.0, c[k][0]) + 0.1, "wiatr: zmiana", "inny ton wiatru") for k in ("lato", "jesien", "zima")] + [
        (q, "papier: przyklejenie", f"okładka {i + 1} przy skrzynce") for i, q in enumerate(c["okladki"])] + [(c["siada"] + 0.2, "huśtawka", "Lucas siada, sznury skrzypią")]


def z_czekanie_dzieci(c, T):
    return [(0.0, "tło: wzgórza", "tło przez całe ujęcie"), (0.0, "huśtawka", "pudło leci w prawo i wraca"), (0.1, "głos: ziuum", "dziecko samo"), (c["lapie"], "papier: przyklejenie", "dłonie łapią karton"), (c["lapie"] + 0.12, "głos: ziuum", "razem"), (c["wiatr"], "wiatr: zmiana", "powiew znad skrzynki"), (c["wiatr"] + 0.05, "papier: furkot", "puste kartki")]


def z_wielkie(c, T):
    return [(0.0, "tło: magazyn wieczorem", "tło przez całe ujęcie"), (0.0, "młotki", "coraz głośniej do chwili trzasku"), (c["wybija"] - 0.10, "kamera: świst", "szarpnięcie w górę"), (c["wybija"], "dach: trzask", "wieża wybija dach"), (c["przechyla"], "papier: szurnięcie", "miasto się przechyla"), (c["sklada"], "papier: wydech", "wszystko składa się jak harmonijka"), (c["lezy"], "kurz: puf", "kurz po podłodze")]


def z_dinozaury(c, T):
    return [(0.0, "tło: pokój z monitorami", "tło przez całe ujęcie"), (0.0, "klawiatura", "pisze do klawisza Enter"), (c["rok"], "sznur", "zawieszka 1993"), (c["enter"], "klawiatura: enter", "Enter"), (c["enter"] + 0.05, "ekran: buczenie", "papier ekranu się wybrzusza"), (c["wychodzi"], "papier: rozdarcie", "pysk wychodzi z ekranu"),
            (c["wychodzi"] + 0.02, "kamera: świst", "szarpnięcie w tył"), (c["gryzie"], "chrupnięcie", "jeden kęs kanapki")]


def z_jeden_1999(c, T):
    return [(0.0, "tło: noc pod kinem", "tło przez całe ujęcie"), (c["lina"], "bloczek", "bloczki na dachu ruszają"), (c["rusza"], "bloczek", "okładka zjeżdża i odwraca się na EPISODE ONE"), (c["otwarte"] - 0.05, "tłum: wdech", "wszystkie latarki na napisie"), (c["chodnik"], "tektura: spada na deski", "okładka staje na chodniku")] + [
        (q, "latarka: klik", "gaśnie latarka") for q in c["gasna"]] + [(T - 0.62, "kurtyna", "kurtyna się domyka, naklejka 6")]


def z_d_nie2008(c, T):
    return [(0.0, "kurtyna", "kurtyna się otwiera"), (0.0, "tło: urząd", "tło przez całe ujęcie, brzęczy świetlówka"), (0.14, "świetlówka", "jarzeniówka mruga i się zapala"), (0.18, "poduszka z tuszem", "pieczątka moczy się w tuszu"), (c["rok"], "sznur", "zawieszka 2008")] + [
        (q, "pieczątka", f"REJECTED na {n}") for q, n in zip(c["stemple"], ("VII", "VIII", "IX"))] + [(c["sznurek"], "roleta: sznurek", "Lucas sięga po kółko"), (c["spada"], "roleta", "roleta rusza"), (c["spada"] + 0.13, "roleta: zacina się", "staje w połowie")] + [
        (q, "roleta: sznurek", "szarpnięcie") for q in c["rwie"]] + [(c["zamkniete"], "roleta", "CLOSED opada do końca")]


def z_d_dwanascie(c, T):
    return [(0.0, "tło: pusta scena", "tło przez całe ujęcie"), (0.0, "papier: furkot", "kartki kalendarza lecą wstecz"), (0.0, "wiatr: zmiana", "wiatr z prawej"), (c["staje"], "papier: gruba karta", "1978 staje na wierzchu, liczba 12"), (c["kartka"], "papier: strona", "pod nią 1980"),
            (c["kreska"][0], "ołówek", "pierwsza kreska przez 12"), (c["kreska"][1], "ołówek", "druga kreska"), (c["dziewiec"], "ołówek: słowo", "dziewiątka")]


def z_d_sniadanie(c, T):
    return [(0.0, "tło: pusta restauracja o świcie", "tło przez całe ujęcie"), (c["stawia"], "talerz", "omlet ląduje na stole"), (c["rok"], "sznur", "zawieszka MAY 2011"), (c["stawia"] + 0.55, "ruch: kroki", "kelner odchodzi"), (c["iger"], "sznur", "podpis BOB IGER"),
            (c["wysuwa"][0], "papier: sunie po stole", "róg umowy spod serwetki"), (c["zakrywa"][1], "omlet: plask", "omlet na umowie"), (c["je"], "widelec", "Lucas je dalej")]


def z_d_telefon(c, T):
    return [(0.0, "tło: wzgórza", "tło przez całe ujęcie, zima")] + [(max(0.0, q), "papier: wachlarz", f"kartka {i + 1} z siedmiu odlatuje") for i, q in enumerate(c["kartki"]) if q >= 0 or i == 0] + [(c["otwiera"] + 0.16, "skrzynka na listy", "klapa się otwiera"), (c["wyciaga"], "słuchawka", "Lucas podnosi słuchawkę"),
            (c["wyciaga"] + 0.14, "sznur: chlaśnięcie", "sznur leci po trawie")] + [(c["owija"] + 0.05 + 0.15 * i, "sznur: chlaśnięcie", f"zwój {i + 1} na huśtawce") for i in range(3)]


def z_d_sterowanie(c, T):
    w = [(0.0, "tło: biuro nad miastem", "tło przez całe ujęcie"), (0.0, "tektura: szarpanina", "okładka jeździ po szkle, skrzypi koło")]
    for i, q in enumerate(c["puszcza"]):
        w += [(q, "tkanina: szarpnięcie", f"okładka puszcza ({i + 1})"), (q + 0.24, "upadek na podłogę", "dwa ciała naraz"), (q + 0.1, "koło sterowe", "koło kręci się samo")]
    return w + [(c["lapie"], "tektura: szarpanina", "łapią jeszcze raz")]


def z_d_zmiana(c, T):
    return [(0.0, "tło: biuro w nocy", "tło przez całe ujęcie"), (0.0, "roleta", "Lucas podnosi własną roletę, po cichu")] + [(q, "skrobanie", f"zdrapuje REJECTED z {n}") for q, n in zip(c["drapie"], ("VII", "VIII", "IX"))] + [
        (c["zbiera"], "tektura: zderzenie", "trzy okładki w stosik"), (c["chowa"], "tkanina: szarpnięcie", "pod sweter"), (c["klepie"], "tektura: klepnięcie", "klepie się po kwadratowym brzuchu"), (c["klepie"] + 0.24, "tektura: klepnięcie", "i jeszcze raz")]


def z_d_corka(c, T):
    return [(0.0, "tło: wzgórza", "tło przez całe ujęcie, wiosna"), (0.0, "ruch: kroki", "pod górę, z ciężarem"), (c["wiesza"], "papier: przyklejenie", "RESERVED na huśtawce"), (c["wiesza"] + 0.4, "huśtawka", "sznury skrzypią"), (c["wysuwa"], "papier: szurnięcie", "rulon wysuwa się spod pachy"),
            (c["toczy"], "papier: spada", "rulon na trawie"), (c["toczy"] + 0.1, "papier: furkot", "toczy się i rozwija lata"), (c["toczy"] + 0.70, "kamera: świst", "najazd na RESERVED")]


def z_d_sprzedaz(c, T):
    return [(0.0, "tło: biuro nad miastem", "tło przez całe ujęcie"), (0.0, "koło sterowe", "Lucas wykręca koło"), (c["rok"], "sznur", "zawieszka OCTOBER 2012"), (c["odkreca"], "metal: sprężynka", "koło schodzi z gwintu"), (c["odklada"], "drewno na szkle", "koło na blacie"), (c["klucze"], "klucze na szkle", "pęk kluczy"),
            (c["okladka"][0], "tektura: na szkle", "okładka sunie po blacie"), (c["wozek"][0], "koła: po szynie", "wózek z umową wjeżdża"), (c["staje"], "sterta: na chodnik", "umowa staje")]


def z_d_prawa(c, T):
    return [(0.0, "tło: biuro nad miastem", "tło przez całe ujęcie"), (0.0, "kapelusz: filc", "zdejmuje kapelusz"), (c["trzepie"], "kapelusz: filc", "potrząsa nim"), (c["wypada"], "papier: spada", "kartka SEQUEL RIGHTS opada jak piórko"), (c["kapelusz"][1], "kapelusz: filc", "kapelusz na szkle"),
            (c["dotyka"], "szkło: pęka", "kartka dotyka blatu"), (c["dotyka"] + 0.12, "szkło: rysa biegnie", "pęknięcie do krawędzi stołu"), (c["krawedz"], "szkło: okruchy", "kilka okruchów na podłogę")]


def z_d_ochrona(c, T):
    return [(0.0, "tło: biuro nad miastem", "tło przez całe ujęcie, wpada wiatr"), (0.05, "okno: uchyla się", "skrzydło szklanej ściany"), (0.10, "olbrzym: garnitur", "ogromna tkanina się pochyla"), (c["nakrywa"], "parasol", "mały parasol nad okładką")]


def z_d_doradca(c, T):
    return [(0.0, "tło: wzgórza", "tło przez całe ujęcie, jesień"), (0.0, "huśtawka", "Lucas się kołysze"), (0.1, "głos: do słuchawki", "Lucas doradza, same samogłoski"), (c["olbrzym"], "koło sterowe", "olbrzym za wzgórzem kręci kołem"), (c["jedzie"], "sznur: szelest w trawie", "jazda za sznurem"), (c["wtyczka"], "cisza", "wtyczka obok pustego gniazdka: głos z tła milknie")]


def z_d_siodemka(c, T):
    return [(0.0, "tło: biuro nad miastem", "tło przez całe ujęcie, zmierzch"), (0.0, "atrament", "mokry podpis się rozlewa"), (c["kladzie"], "kłódka", "kłódka brzęka w szufladzie"), (c["zasuwa"], "szuflada", "szuflada się zatrzaskuje"), (c["odskakuje"], "metal: sprężynka", "odskakuje"), (c["laduje"], "tektura: na szkle", "okładka ląduje na blacie"),
            (c["naklejka"], "papier: przyklejenie", "SEVEN na okładce"), (c["dociska"], "papier: gruba karta", "okładka dociska się do atramentu"), (c["odbija"], "papier: odklejanie", "odrywa się z odbitym podpisem"), (T - 0.62, "kurtyna", "kurtyna się domyka, naklejka 7")]


def z_d_koperty(c, T):
    return [(0.0, "kurtyna", "kurtyna się rozsuwa"), (0.0, "tło: cichy pokój", "tło przez całe ujęcie, wieczór")] + [(q, "papier: sunie po stole", f"koperta {n} ląduje w kręgu lampy") for q, n in zip(c["kladzie"], ("pierwsza", "druga", "trzecia"))] + [
        (q, "tektura: klepnięcie", "palec stuka w kopertę: liczy") for q in c["liczy"]] + [(c["poprawia"], "papier: szurnięcie", "poprawia ostatnią o milimetr")]


def z_d_konspekty(c, T):
    return [(0.0, "tło: biuro nad miastem", "tło przez całe ujęcie"), (c["wsuwa"], "papier: szurnięcie", "konspekt wsuwa się w ramkę")] + [(q, "rękaw po szkle", "przeciera szybkę") for q in c["przeciera"]] + [
        (c["wiesza"], "ramka: na gwóźdź", "ramka wisi na ścianie")] + [(q, "ramka: skrzypnięcie", "prostuje ramkę") for q in c["prostuje"]] + [(c["odwraca"], "ramka: na gwóźdź", "odwraca konspekt przodem do ściany"), (c["znow"], "ramka: skrzypnięcie", "znowu prostuje, tym razem plecy")]


def z_d_akapity(c, T):
    return [(0.0, "tło: magazyn", "tło przez całe ujęcie, regał z segregatorami"), (c["kladzie"], "sterta: na chodnik", "gruby segregator ląduje na blacie"), (c["otwiera"][0], "teczka: otwarcie", "okładka się otwiera"), (c["otwiera"][1], "tektura: klepnięcie", "okładka kładzie się na blacie"),
            (c["widac"], "kamera: świst", "najazd na dwa akapity"), (c["mol"], "mól", "wylatuje mól z walizką")]


def z_d_obietnica(c, T):
    return [(0.0, "tło: biuro w nocy", "tło przez całe ujęcie"), (c["wyrywa"], "nitka: struna", "nitka wychodzi z grzbietu umowy")] + [(q, "nitka: szelest", "owija nitkę wokół palca") for q in c["wiaze"]] + [(c["koniec"], "cisza", "wolny koniec nitki kołysze się bez dźwięku")]


def z_d_spotkanie(c, T):
    return [(0.0, "tło: pokój z monitorami", "tło przez całe ujęcie, dzień, bez głosów"), (0.0, "tkanina: owija", "obrus SEVEN spływa na stół"), (c["opada"], "tkanina: szarpnięcie", "obrus osiada"), (c["podnosi"], "tkanina: owija", "Lucas unosi róg"), (c["opuszcza"], "tkanina: szarpnięcie", "róg opada"), (c["gladzi"], "papier: szurnięcie", "wygładza róg dłonią")]


def z_d_zdrada(c, T):  # powaga: prawie cisza
    return [(0.0, "tło: urząd", "tło przez całe ujęcie, bardzo cicho"), (0.0, "papier: sunie po stole", "Lucas podsuwa podanie AUTHOR pod szybę"), (c["gasnie"], "włącznik", "gaśnie światło za szybą"), (c["gasnie"] + 0.08, "świetlówka", "świetlówka brzęczy i milknie"), (c["opada"], "pieczątka: filc", "pieczątka siada powoli, bez uderzenia")]


def z_d_nowego(c, T):  # powaga: prawie cisza
    return [(0.0, "projektor: terkot", "projektor daleko za plecami, jak deszcz"), (0.35, "tkanina: owija", "okładka siada na kolanach"), (c["przesuwa"][0], "papier: szurnięcie", "palec po gładkiej okładce"), (c["rog"], "papier: szurnięcie", "szuka rogu do oderwania"), (c["drugi"], "papier: szurnięcie", "drugi róg, też gładki")]


def z_d_trzy2026(c, T):
    return [(0.0, "tło: wiatr w trawie", "tło przez całe ujęcie, wieczór"), (0.0, "huśtawka", "pusta huśtawka skrzypi"), (c["wiatr"], "wiatr: zmiana", "podmuch")] + [(q, "papier: furkot", f"okładka {i} wyrywa się spod swetra") for i, q in enumerate(c["okladki"], 1)] + [
        (q, "ruch: skok", "podskakuje, nie sięga") for q in c["siega"]] + [(c["goni"], "ruch: kroki", "biegnie po trawie"), (c["goni"] + 0.05, "taśma: szelest", "taśma klejąca rozwija się za nim")] + [(q, "papier: furkot", f"okładka {i} znika za grzbietem") for i, q in enumerate(c["znika"], 1)]


def z_d_bilans(c, T):
    z = [(0.0, "tło: pusta scena", "tło przez całe ujęcie")]
    for nazwa in ("A", "B", "C"):
        z += [(max(0.0, q - 0.02), "tablica odlotów: klapka", f"klapka {zn}") for q, zn in c[nazwa][1]]
    return z + [(q, "tablica odlotów: staje", "kartka staje, szarpnięcie kadru") for q in c["laduje"]] + [(c["klei"], "klej: mlaśnięcie", "klej skleja dłonie"), (c["trzask"], "klej: mlaśnięcie", "dłonie wracają z trzaskiem")]


def z_d_plan(c, T):
    return [(0.0, "tło: pusta scena", "tło przez całe ujęcie; muzyka milknie po pytaniu"), (0.0, "papier: furkot", "naklejki trzepocą od podmuchu, potem już tylko drżą")] + [x for q, n in zip(c["puszcza"], ("FOUR", "FIVE", "TWELVE", "NINE", "SIX")) for x in (
        (q - 0.34, "ołówek", f"czerwona kreska przez {n}"), (q, "papier: odklejanie", f"puszcza {n}"), (min(T - 0.05, q + c["odpada_dl"]), "papier: spada", f"{n} kładzie się na deskach"))]


def z_d_pojedynek(c, T):
    s0, s1 = c["salto"]
    return [(0.0, "tło: pusta scena", "tło przez całe ujęcie"), (0.0, "miecz: buczenie", "dwa miecze, przy zamachu wyżej")] + [(max(0.0, q - 0.16), "kamera: świst", f"zamach nr {i + 1}") for i, q in enumerate(c["ciosy"])] + [
        (q, "miecz: zderzenie", f"zderzenie nr {i + 1}") for i, q in enumerate([*c["ciosy"], c["puszcza"]])] + [
        (s0, "ruch: skok", "Anakin skacze saltem"), (s0 + 0.2, "tkanina: szarpnięcie", "szata w obrocie"), (s1, "tektura: spada na deski", "ląduje na kładce"), (c["rok"], "nitka: szelest", "tabliczka 2005 zjeżdża"),
        (c["rok"] + 0.28, "tablica: kołysze się", "tabliczka dobija"), (c["zwarcie"] + 0.1, "sznur", "sznurki kładki skrzypią pod naporem"), (c["puszcza"], "ruch: poślizg", "obaj odskakują")]


def z_d_ojciec05(c, T):
    return [(0.0, "tło: pusta scena", "tło przez całe ujęcie"), (0.0, "miecz: buczenie", "gaśnie, kiedy miecz wpada do lawy"), (c["wytraca"], "miecz: zderzenie", "Obi-Wan wytrąca miecz"), (c["wytraca"] + 0.12, "kamera: świst", "miecz wiruje"),
            (c["kleka"], "tektura: spada na deski", "Anakin pada na kolana"), (c["wpada"], "rakieta: syk", "miecz tonie w lawie"), (c["cien"], "płótno: osiada", "cień rośnie na skale"), (c["kartka"], "nitka: szelest", "kartka zjeżdża na sznurkach"),
            (c["kartka"] + 0.34, "tablica: kołysze się", "kartka dobija"), (c["luk"][0], "ołówek", "łuk od VILLAIN do FATHER"), (c["luk"][1] + 0.1, "datownik", "APRIL 1978"),
            (c["rece"], "tkanina: szarpnięcie", "Obi-Wan podnosi ręce"), (c["tonie"], "rakieta: syk", "upuszczony miecz tonie w lawie"), (c["wychodzi"], "płótno: osiada", "cień wychodzi ze skały"),
            (c["tnie"] - 0.14, "kamera: świst", "zamach przez cały kadr"), (c["tnie"], "miecz: zderzenie", "cięcie przez środek obrazu"), (c["dotnie"], "rakieta: spalone", "brzegi się wypalają"), (c["rozjazd"][0], "papier: rozdarcie", "połówki kadru rozjeżdżają się")]


def z_d_koniec(c, T):
    return [(0.0, "tło: noc w pokoju", "tło przez całe ujęcie"), (0.0, "maszyna: wkręcanie kartki", "czysta kartka wchodzi ząbek po ząbku"), (c["pochyla"], "krzesło", "Lucas się pochyla"), (c["odsuwa"][0], "porcelana: sunie", "filiżanka odjeżdża od krawędzi"), (c["odsuwa"][1], "porcelana: staje", "staje bezpiecznie")] + [
        (q[0], "maszyna: klawisz", f"litera {q[1]}, wolniej niż w prologu") for q in c["uderzenia"]] + [(c["powrot"][0], "maszyna: powrót wózka", "wózek wraca z dzwonkiem, miejsce po numerze puste"), (c["prostuje"], "krzesło", "Lucas się prostuje"), (c["gasnie"], "włącznik", "lampa gaśnie")]


def zdarzenia(klucz):
    """[(sekunda od początku ujęcia, kategoria, opis)] — po czasie; sprawdza kategorie i zakres."""
    i = render.KOL.index(klucz)
    T = render.SCENES[i][1] - render.SCENES[i][0]
    lista = sorted(globals()["z_" + klucz](_cz(klucz), T), key=lambda z: z[0])
    for q, kat, opis in lista:
        assert kat in KATEGORIE, f"{klucz}: nieznana kategoria {kat}"
        assert 0.0 <= q < T, f"{klucz}: {opis} w {q:.2f} s poza ujęciem ({T:.2f} s)"
    return lista


def main():
    klucze = [render.KOL[i] for i in render.NARYSOWANE]
    brak = [k for k in klucze if "z_" + k not in globals()]
    uzyte, md = {}, ["# Dźwięk — zdarzenia ujęć", "",
                     "Generuje `output/gwiezdne-wojny/efekty.py` z tych samych chwil, z których gra obraz. Dźwięki to pliki z lokalnej paczki "
                     "(decyzja reżysera z 10.12.2026: bez syntezy w kodzie), spis w [LICENCJE_DZWIEKU.md](LICENCJE_DZWIEKU.md). "
                     "Przepisy warstw: `paczka.py`, miks: `miks_efektow.py`.", ""]
    for k in klucze:
        if k in brak:
            continue
        i = render.KOL.index(k)
        md += [f"## {i + 1}. {k} ({render.SCENES[i][0]:.1f} s filmu)", "", "| s | dźwięk | co się dzieje |", "|---|---|---|"]
        for q, kat, opis in zdarzenia(k):
            uzyte[kat] = uzyte.get(kat, 0) + 1
            md.append(f"| {q:.2f} | {kat} | {opis} |".replace(".", ",", 1))
        md.append("")
    md += ["## Pliki potrzebne", "", "| dźwięk | czego szukać | użyć |", "|---|---|---|"] + [f"| {kat} | {KATEGORIE[kat]} | {n} |" for kat, n in sorted(uzyte.items())]
    RAPORT.write_text("\n".join(md) + "\n", encoding="utf-8")
    nieuzyte = set(KATEGORIE) - set(uzyte)
    print(f"ujęć {len(klucze) - len(brak)}, zdarzeń {sum(uzyte.values())}, kategorii {len(uzyte)}; bez listy: {brak or 'brak'}; kategorie bez użycia: {sorted(nieuzyte) or 'brak'}")
    return len(brak)


if __name__ == "__main__":
    sys.exit(main())
