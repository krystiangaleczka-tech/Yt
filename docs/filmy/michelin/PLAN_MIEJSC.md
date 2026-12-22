# Plan miejsc: He Quit the Michelin Guide. It Put Him Back.

Etap 4. Reżyser zatwierdza ten plan raz, zanim cokolwiek zostanie narysowane. Plik robi `plan.py`; kwestie i czasy pochodzą z zatwierdzonego
[szkicu A](szkice/a/SCENARIUSZ.md). Pierwsze 3 minuty ujęcie po ujęciu: [PIERWSZE_3_MINUTY.md](PIERWSZE_3_MINUTY.md).

**Pomysł:** każde miejsce wraca w innym świetle, układzie albo porze roku, a w każdym stoi opona. Od 1900 r. do dziś droga jest ta sama; zmienia się tylko
to, kto nią jedzie i kto za to płaci.

![Barwy całego filmu, ujęcie po ujęciu](PALETY.png)

## Liczby

| Zasada | Wymóg | W planie |
|---|---|---|
| Miejsca i odsłony | wszystkie własne | 29 miejsc, 71 odsłon |
| Różne miejsca w każdych 2 minutach | co najmniej 4 | najmniej 10 |
| Jedno miejsce pod rząd | najwyżej 30 s | 14,4 s (Bistro, lata 20., do 2:23) |
| Plenery | co najmniej 15 % ujęć i jeden w każdych 2 minutach | 31 % |
| Różnica barw na cięciu między odsłonami (ΔE) | co najmniej 8 | najmniej 10,8, zwykle ok. 25 |

ΔE mówi, jak bardzo zmienia się obraz na cięciu (im więcej, tym wyraźniej). Na razie liczone z zaplanowanych barw. Po narysowaniu sprawdzi to jeszcze raz `kontrola_scenografii.py`, już na klatkach.

## Trzy podejścia do każdej scenerii

Zasada z 28.11.2026: powrót tej samej scenerii w innej części filmu dostaje inne ułożenie, światło albo plan.

| Sceneria | Odsłony (ujęcia) |
|---|---|
| Kuchnia | wieczór w pełni sezonu (01, 75) · ostra lampa, papier pakowy wypełnia czarny blat (02) · styczeń 2019, po sezonie (05, 48) · noc, lodowe światło bije z otwartej chłodni (17) · wiosna 1999, ranek (34) · chłodna lampa serwisu, para z boku (35) · wrzesień 2017, po serwisie (39) · lato 2018, otwarte okno, zieleń i biel (45) · styczeń 2019, noc (52) · dzień, miękkie światło z okna na łupku (76) |
| Sala | wieczór w sezonie, widok z antresoli (03) · szary ranek przed otwarciem (18) · noc, jeden stożek światła, reszta w mroku (26) · świece przygaszone, jeden reflektor (36, 37) · wieczór, patrzymy z ciemnej kuchni przez okrągłe okienko (38) · koniec września, popołudnie (40) · styczeń 2019, szare, płaskie światło, bez cieni (51) · wieczór, śliwkowa szatnia, mosiężne haki (54) · noc, jedna świeca, miód i czerń (56, 57) · po kolacji, górne światło zapalone, brąz i przybrudzona biel (58) |
| Płaskowyż | świt, mgła, szałwia i mleko (04) · zachód w ochrze (08) · chłodna mgła przed otwarciem, jedno żółte okno (33) · śnieg o zmierzchu (42) · styczeń 2018, południe (44) · zimowa noc, księżyc (63) · marzec 2026, odwilż (74) · pełne lato, błękit i siano (78) |
| Miasto | zmierzch, fiolet i ciepłe okna (06) · styczeń 2019, mróz nad wodą (53) · letni wieczór, zraszacze (55) · południe, święto (64, 67, 69) · złota godzina (66) |
| Droga | 1900, południe (09) · 1900, ta sama droga z boku, w chmurze pyłu (10) · 1900, cień drzewa (14) · 1900, przedwieczorny wiatr, wielkie niebo (15) · czysty dzień (29, 30, 31) · dziś, zachód, ten sam kadr co w 09 (68) · zmierzch, róż i śliwka (80) · letnia noc, światła auta (83) |
| Warsztat | 1900, ciemne wnętrze, snopy słońca w kurzu (11) · bursztynowa lampa, smar (19, 20) · dzień, front warsztatu od ulicy (23) |
| Mapa | 1900, lampa naftowa (12) · dzień, sam papier z bliska (16) · pracownia krawiecka z mapą na stole (28) · zachód na papierze, długie cienie (32) · jasna sala konferencyjna (65) · zimne światło stołu kartografa (70) · złoty ranek, papier mapy przechodzi w prawdziwe zbocze (77) |
| Drukarnia i archiwum | 1900, światło z góry, stal i papier (13) · dzień, ściana z papieru (21, 22) · sepia, jedna lampa, która gaśnie (46) · białe światło muzeum (61) · 2011, zimne jarzeniówki (62) · ciemność i krąg latarki (79) |
| Biuro | jesień 2017, dzień (41) · styczeń 2018, lampa na drewnie (43) · wrzesień 2018, ranek (47) · noc, zielona lampa (59, 60) · dziś, wieczór, zgaszona zieleń (71) · dziś, dzień, w środku, petrol i drewno (72, 73) |
| Teatr | reflektory zapalają się po kolei (81) · jeden reflektor na kurtynie (82) · spokojny półmrok, światło tylko przy rampie (84) |

Dwie odsłony wracają bez zmian i celowo:
- **Kuchnia Brasa (01, 75):** klamra: pierwsze ujęcie wraca bez nitek.
- **Kuchnia Brasa (05, 48):** to samo zdarzenie: hak pokazuje je z bliska, środek filmu dopowiada resztę.

## Miejsca

Bryły i meble składa się z klocków pracowni. Rekwizyt-bohatera rysuje się osobno.

### Kuchnia Brasa

| Ujęcia | Światło i pora | Co stoi | Rekwizyt-bohater | Opona |
|---|---|---|---|---|
| 01, 75 | wieczór w pełni sezonu; para na ciemnej stali, miedź | długi piec, wieszak z miedzią, okap; na czole pieca zadrapania od garnków | pęk trzech wielkich gwiazd na nitkach | siada na niej jak na taborecie; stoi obok kuchenki, on już na niej nie siada |
| 05, 48 | styczeń 2019, po sezonie; chłodny błękit, jedna lampa | garnki do góry dnem, jeden garnek na ogniu, lodówka z wyrwaną stroną | dwie gwiazdy spadające z sufitu | wisi na haku między patelniami |
| 17 | noc; lodowe światło bije z otwartej chłodni | framuga chłodni, półki ze szronem, skrzynki warzyw | przewodnik wielkości drzwi | wisi na haku obok drzwi chłodni |
| 34 | wiosna 1999, ranek; słońce na starym drewnie | kredens ojca, krzywy stół, wiązki ziół | ciężki pęk gwiazd jak medal | leży pod nogą krzywego stołu |
| 39 | wrzesień 2017, po serwisie; ciepły półmrok | kremowa lodówka, magnesy, lista zakupów | strona wyrwana z przewodnika | wisi na haku między patelniami |
| 45 | lato 2018; otwarte okno, zieleń i biel | zioła w doniczkach, firanka, czysty blat | łyżka do próbowania sosu | stoi w niej doniczka z miętą |
| 52 | styczeń 2019, noc; prawie czerń, tylko błysk stali | sam palnik i szybkowar, reszta nieostra | drżący zawór szybkowaru | wisi w tle, nieostra |

### Czarny blat w kuchni, z bliska

| Ujęcia | Światło i pora | Co stoi | Rekwizyt-bohater | Opona |
|---|---|---|---|---|
| 02 | ostra lampa; papier pakowy wypełnia czarny blat | nóż z Laguiole, papier pakowy, sznurek | koperta z adresem TIRE COMPANY | koperta stoi oparta o jej bieżnik |
| 35 | chłodna lampa serwisu, para z boku | biały talerz, pęseta, srebrna pokrywa | sałatka z sześćdziesięciu listków | odbija się w srebrnej pokrywie |
| 76 | dzień; miękkie światło z okna na łupku | ten sam talerz, pęseta i srebrna pokrywa, kosz pod blatem | listek w kształcie gwiazdy | odbija się w srebrnej pokrywie |

### Sala jadalna

| Ujęcia | Światło i pora | Co stoi | Rekwizyt-bohater | Opona |
|---|---|---|---|---|
| 03 | wieczór w sezonie, widok z antresoli; bordo i złoto świec | kominek z lustrem, osiem stolików, każdy gość inny | karty dań, zza których widać tylko oczy | oprawia lustro nad kominkiem |
| 36, 37 | świece przygaszone, jeden reflektor | środek sali na wysokości stolików, lina nad obrusami | jeden talerz na linie | oprawia lustro nad kominkiem |
| 58 | po kolacji; górne światło zapalone, brąz i przybrudzona biel | resztki, odsunięte krzesła, niskie obrusy | rachunek, którego nikt nie chce | oprawia lustro nad kominkiem |

### Jeden stolik i szatnia

| Ujęcia | Światło i pora | Co stoi | Rekwizyt-bohater | Opona |
|---|---|---|---|---|
| 18 | szary ranek przed otwarciem | krzesła do góry nogami na innych stolikach | chuda książeczka pod serwetą | podstawa parasola przy drzwiach |
| 26 | noc; jeden stożek światła, reszta w mroku | tylko stolik, krzesło i kotara do kuchni | puste krzesło, które się buja | podstawa parasola przy drzwiach |
| 54 | wieczór; śliwkowa szatnia, mosiężne haki | rząd płaszczy, lustro, półka na kapelusze | kapelusz, a pod nim drugi kapelusz | podstawa parasola przy drzwiach |
| 56, 57 | noc; jedna świeca, miód i czerń | pusty talerz, złożona serwetka, obrus do ziemi | wizytówka NOT A GHOST | podstawa parasola przy drzwiach |

### Sala przy wielkim oknie

| Ujęcia | Światło i pora | Co stoi | Rekwizyt-bohater | Opona |
|---|---|---|---|---|
| 38 | wieczór; patrzymy z ciemnej kuchni przez okrągłe okienko | skrzydło drzwi, w okienku dwa stoliki | samotny gość, który wącha widelec | rama okrągłego okienka w drzwiach |
| 40 | koniec września, popołudnie; szałwia i wyschłe trawy | szyba na całą ścianę, ławka, kwietnik w trawie | ślad po nitce na szyi | za szybą, jako kwietnik w trawie |
| 51 | styczeń 2019; szare, płaskie światło, bez cieni | krzesła na stolikach, śnieg za szybą | odbicie dwóch gwiazd na ramionach | za szybą, w trawie, prawie zarośnięta |

### Sień z drzwiami wejściowymi

| Ujęcia | Światło i pora | Co stoi | Rekwizyt-bohater | Opona |
|---|---|---|---|---|
| 07 | noc; jedyne światło to szpara pod drzwiami | dębowe drzwi na wprost, łańcuch, klucz, chodnik | papierowa gwiazda w szparze | blokuje drzwi zamiast krzesła |
| 50 | zimowy świt; błękit przez świetlik | same drzwi z bliska: zamek, klamka, łańcuch | klucz, który obraca się sam | dalej blokuje drzwi, na nic |

### Płaskowyż Aubrac, dom na wzgórzu (plener)

| Ujęcia | Światło i pora | Co stoi | Rekwizyt-bohater | Opona |
|---|---|---|---|---|
| 04 | świt, mgła; szałwia i mleko | łąka na wprost, dom z tyłu, niski mur z kamieni | czapka, która sama się prostuje | leży w trawie jako kwietnik |
| 08 | zachód w ochrze | dom ze szkła i kamienia na pustym wzgórzu, jedno drzewo | krowa rasy Aubrac z kartą dań | huśtawka na jedynym drzewie |
| 33 | chłodna mgła przed otwarciem, jedno żółte okno | koniec drogi, kamienny mur, kolejka aut | pusty żołądek na nitce przy każdym aucie | na pierwszym aucie w kolejce |
| 42 | śnieg o zmierzchu | podjazd widziany od skrzynki na listy, dom wysoko w tle | listonosz na torbie jak na sankach | sanki dzieci przed domem |
| 44 | styczeń 2018, południe; sama biel | puste pole, ślady stóp, płot, dom poza kadrem | krowa, która kiwa głową | sanki oparte o płot |
| 63 | zimowa noc, księżyc | ściana domu z jednym oknem, zaspa jak wybieg | książka w futrze i cylindrze, rachunek jak tren | sanki, na których pozuje książka |
| 74 | marzec 2026, odwilż; śnieg w łatach | próg domu z bliska, płot, mokra trawa | tabliczki 3, 0, 2, 1 | sanki oparte o płot, nikt ich już nie chowa |
| 78 | pełne lato, błękit i siano | parking od strony drzewa z huśtawką, ślad opon po horyzont | turysta z miną, że to przypadek | huśtawka na jedynym drzewie, teraz w słońcu |

### Kredowy trakt (plener)

| Ujęcia | Światło i pora | Co stoi | Rekwizyt-bohater | Opona |
|---|---|---|---|---|
| 09 | 1900, południe; kreda i butelkowa zieleń | pusta biała droga w głąb, wygasłe wulkany na horyzoncie | ślimak szybszy od wózka | koło ich wózka |
| 10 | 1900, ta sama droga z boku, w chmurze pyłu | rów, płot, słupek kilometrowy | jedyne auto, które kaszle | na aucie i na ramieniu Édouarda |
| 14 | 1900, cień drzewa; zieleń i papier | maska auta jak stół, na niej otwarta książka | papierowa makieta wstająca ze stron | leży na stronie jako rysunek |
| 15 | 1900, przedwieczorny wiatr, wielkie niebo | zakręt na wzgórzu, drogowskaz na pierwszym planie | drogowskaz HOME | zapasowa przypięta z tyłu auta |
| 68 | dziś, zachód; ten sam kadr co w 09 | ten sam zakręt i wulkany, korek po horyzont | burmistrz z wózkiem książek | na każdym aucie w korku |

### Rozstaje z drogowskazami (plener)

| Ujęcia | Światło i pora | Co stoi | Rekwizyt-bohater | Opona |
|---|---|---|---|---|
| 29, 30, 31 | czysty dzień | trzy słupy przy jednej drodze, każdy dalej | drogowskazy z jedną, dwiema i trzema gwiazdami | na aucie; na aucie, już cieńsza |
| 80 | zmierzch; róż i śliwka | jeden drogowskaz oglądany od tyłu, auto z tyłu | drogowskaz jak medal, a na odwrocie strzałka | za jego plecami, na aucie |

### Serpentyna pod restaurację (plener)

| Ujęcia | Światło i pora | Co stoi | Rekwizyt-bohater | Opona |
|---|---|---|---|---|
| 83 | letnia noc, światła auta | trzy zakręty jeden nad drugim, dom na szczycie | ślad bieżnika pod same drzwi | jej ślad na żwirze, w środku kadru |

### Mapa Francji

| Ujęcia | Światło i pora | Co stoi | Rekwizyt-bohater | Opona |
|---|---|---|---|---|
| 12 | 1900, lampa naftowa | ściana z mapą, drabinka, pudełko pinezek | pinezka, która ląduje na ramie | obciążnik na sznurku od mapy |
| 16 | dzień; sam papier z bliska | drogi, rzeki i lasy narysowane na mapie | opona, która chudnie do obrączki | sama gra główną rolę |
| 28 | pracownia krawiecka z mapą na stole | centymetr, nożyce, szpulka | czerwona nić z trzema gwiazdami | szpulka, z której schodzi nić |
| 32 | zachód na papierze, długie cienie | sama trasa przez całą mapę | widelec wbity na końcu trasy | samo czarne kółko, coraz cieńsze |
| 70 | zimne światło stołu kartografa | lupa, pieczątka, rząd pinezek | Bras przypięty za fartuch | pieczątka kartografa |
| 77 | złoty ranek; papier mapy przechodzi w prawdziwe zbocze | góra wyrasta z papieru, dom na szczycie | wypowiedzenie przybite do zbocza | pieczątka kartografa |

### Stół z mapą Ameryki

| Ujęcia | Światło i pora | Co stoi | Rekwizyt-bohater | Opona |
|---|---|---|---|---|
| 65 | jasna sala konferencyjna | stół wielki jak boisko, kubki, kanapka | trzynaście chorągiewek z kopertami | podkładka pod kawę na rogu mapy |

### Wozownia przy willi, 1900

| Ujęcia | Światło i pora | Co stoi | Rekwizyt-bohater | Opona |
|---|---|---|---|---|
| 11 | 1900, ciemne wnętrze, snopy słońca w kurzu | wrota, siodła, koronkowy obrus na aucie | kura na masce | jej koło pod pajęczyną, w środku kadru |

### Warsztat z oponami, ok. 1919 r.

| Ujęcia | Światło i pora | Co stoi | Rekwizyt-bohater | Opona |
|---|---|---|---|---|
| 19, 20 | bursztynowa lampa, smar | krzywy stół na trzech książkach, stos opon, narzędzia | ołówek i guzik zamiast monety | stos pod ścianą |
| 23 | dzień; front warsztatu od ulicy | lada, okno, dzwonek | książka, która szuka, komu się ukłonić | okrągły dzwonek na ladzie, w miniaturze |

### Drukarnia przewodnika

| Ujęcia | Światło i pora | Co stoi | Rekwizyt-bohater | Opona |
|---|---|---|---|---|
| 13 | 1900, światło z góry, stal i papier | prasa z kołem, taśma, stosy książek | prasa | koło zamachowe prasy |
| 21, 22 | dzień; ściana z papieru | strona ogłoszeń od podłogi do sufitu, okno na ulicę | wąsaci sprzedawcy w ramkach, cennik 7 FRANCS | koło zamachowe prasy |
| 62 | 2011, zimne jarzeniówki | długa współczesna maszyna, palety | dźwignia STOP | koło zamachowe prasy |

### Archiwum roczników

| Ujęcia | Światło i pora | Co stoi | Rekwizyt-bohater | Opona |
|---|---|---|---|---|
| 46 | sepia, jedna lampa, która gaśnie | regał z rocznikami, drabina | wolne miejsce na następny rocznik | koło drabiny przy regale |
| 79 | ciemność i krąg latarki | ten sam regał z bliska, otwarta stara strona | litery na małych kołach | koło drabiny przy regale |

### Sala muzealna z gablotą

| Ujęcia | Światło i pora | Co stoi | Rekwizyt-bohater | Opona |
|---|---|---|---|---|
| 61 | białe światło muzeum | słupki ze sznurem, druga gablota | książka, która puka w szkło | eksponat w sąsiedniej gablocie |

### Bistro, lata 20.

| Ujęcia | Światło i pora | Co stoi | Rekwizyt-bohater | Opona |
|---|---|---|---|---|
| 24, 25 | lata 20., popołudnie | kraciaste obrusy, lada, szyld na ścianie | gazeta z dziurami na oczy | okrągły cień na ścianie, od koła przed oknem; przewieszona przez oparcie krzesła |

### Rynek z bistrami, 1926 (plener)

| Ujęcia | Światło i pora | Co stoi | Rekwizyt-bohater | Opona |
|---|---|---|---|---|
| 27 | 1926, różowy ranek | pięć bistr, każdy szyld inny, fontanna, garaż na rogu | deszcz małych gwiazd | wystawiona przed garażem na rogu |

### Biuro z okienkiem podawczym

| Ujęcia | Światło i pora | Co stoi | Rekwizyt-bohater | Opona |
|---|---|---|---|---|
| 41 | jesień 2017, dzień; biel i morskie segregatory | okienko, kolejka ludzi w rękawiczkach do jazdy | tabliczka CUSTOMERS | przycisk do papierów wielkości biurka |
| 43 | styczeń 2018, lampa na drewnie; za okienkiem | sam stół urzędnika z góry | dziura w kształcie domku | przycisk do papierów, na którym leży strona |
| 71 | dziś, wieczór; zgaszona zieleń | ta sama sala jako lokal wyborczy | urna za wąska na chochlę | przycisk do papierów wielkości biurka |

### Pokój rachunków

| Ujęcia | Światło i pora | Co stoi | Rekwizyt-bohater | Opona |
|---|---|---|---|---|
| 59, 60 | noc, zielona lampa | biurko, szafa z segregatorami, wykres na nitkach | rachunek długi jak dywan | fotel księgowego |

### Drzwi i gabinet dyrektora

| Ujęcia | Światło i pora | Co stoi | Rekwizyt-bohater | Opona |
|---|---|---|---|---|
| 47 | wrzesień 2018, ranek; korytarz | same drzwi, wycieraczka, wieszak | tabliczka DIRECTOR | wycieraczka przed drzwiami |
| 72, 73 | dziś, dzień; w środku, petrol i drewno | biurko, ściana zdjęć, drzwi z wycieraczką | zdjęcie z oponą pod pachą | wycieraczka przed drzwiami, teraz oświetlona; na zdjęciu |

### Ściana z kalendarzem

| Ujęcia | Światło i pora | Co stoi | Rekwizyt-bohater | Opona |
|---|---|---|---|---|
| 49 | światło przebiega przez cztery pory roku | ściana kartek, zegar, zaspa z papieru | ostatnia kartka wolności | rama zegara nad kalendarzem |

### Uliczka restauracji (plener)

| Ujęcia | Światło i pora | Co stoi | Rekwizyt-bohater | Opona |
|---|---|---|---|---|
| 06 | zmierzch, fiolet i ciepłe okna | pięć restauracji, każda fasada inna | żaluzje i tabliczki CLOSED | stoi pod szyldem jako stojak na rowery |

### Gospoda nad rzeką w Alzacji (plener)

| Ujęcia | Światło i pora | Co stoi | Rekwizyt-bohater | Opona |
|---|---|---|---|---|
| 53 | styczeń 2019, mróz nad wodą | niska stara gospoda, wierzby w szronie, kładka | szyld z trzema gwiazdami | oparta o ścianę gospody, w cieniu |

### Plac przed ratuszem (plener)

| Ujęcia | Światło i pora | Co stoi | Rekwizyt-bohater | Opona |
|---|---|---|---|---|
| 64, 67, 69 | południe, święto | schody, orkiestra, okienka CUSTOMERS i MENU | czek wielki jak drzwi | bęben orkiestry; podstawa słupka kolejkowego |

### Bulwar w Teksasie (plener)

| Ujęcia | Światło i pora | Co stoi | Rekwizyt-bohater | Opona |
|---|---|---|---|---|
| 66 | złota godzina | szeroka jezdnia, szyldy, kaktus | parkometr, który drukuje menu | szyld warsztatu nad bulwarem |

### Domki na przedmieściu (plener)

| Ujęcia | Światło i pora | Co stoi | Rekwizyt-bohater | Opona |
|---|---|---|---|---|
| 55 | letni wieczór, zraszacze | trzy domki, żywopłot, każdy sąsiad inny | tabliczki SPY?, DENTIST?, SPY! | huśtawka w ogródku |

### Cała scena teatru

| Ujęcia | Światło i pora | Co stoi | Rekwizyt-bohater | Opona |
|---|---|---|---|---|
| 81 | reflektory zapalają się po kolei | wszystkie dekoracje naraz, nitki i kulisy | opony z całego filmu | wszystkie naraz, każda na swoim miejscu |
| 82 | jeden reflektor na kurtynie | pusta rampa | gwiazda, która rzuca cień opony | jako cień gwiazdy |
| 84 | spokojny półmrok, światło tylko przy rampie | pusta scena; górne trzy czwarte kadru czyste | rząd opon w ukłonie | wszystkie, w ukłonie |

## Rekwizyty, które wracają

Pierwsze pojawienie zawsze przed drugim. W etapie 5 lista idzie do księgi świata.

| Rekwizyt | Droga przez film |
|---|---|
| Koperta TIRE COMPANY | 02 Bras pakuje gwiazdy → 54 nie ma jej komu wręczyć → 72 dyrektor oddaje ją z powrotem |
| Nitki od gwiazd | 01 dźwiga je → 02 odcina → 34 dostaje je od ojca → 40 został po nich ślad → 75 kuchnia już bez nitek |
| Książeczka z 1900 r. | 09 na wózku → 13 dwanaście na auto → 17 wielkości drzwi → 18 jako gość → 63 w futrze i cylindrze → 68 znów za darmo, tylko rozdaje ktoś inny |
| Wyrwana strona | 39 na lodówce → 43 dziura w książce → 48 zachlapana sosem |
| Pinezka | 12 bracia wbijają ją coraz dalej → 70 trzyma Brasa za fartuch → 77 przybija wypowiedzenie do góry |
| Kapelusz i płaszcz | 26 gość bez twarzy → 54 pusty strój → 58 zostaje po gościach → 67 w prezencie dla miasta → 83 sam za kierownicą |
| Krowa | 08 czyta kartę dań → 44 kiwa Brasowi → 78 nie wierzy turyście |
| Drogowskazy | 15 HOME pokazuje przed siebie → 29 jedna gwiazda → 31 trzy gwiazdy → 80 z tyłu mają strzałkę |
| Rękawiczki do jazdy | 23 jedyny klient → 24 inspektor to też kierowca → 41 kolejka klientów → 63 podnosi cudzy rachunek |

Opony, które w 81 wyłuskują reflektory, stoją wcześniej w kadrze: taboret 10 s, rama lustra 22 s, huśtawka 12 s, fotel 12 s, koło prasy 18 s. Każda ma być widoczna od pierwszej klatki ujęcia.

## Sezon i świat

- Restauracja działa [od kwietnia do listopada](https://www.tourisme-occitanie.com/fr/fiche/restauration/restaurant-le-suquet-maison-sebastien-bras-laguiole_TFO12119-RES-20101011171540546/), więc w styczniu nie ma w niej gości: krzesła stoją na stolikach, a garnki do góry dnem (05, 48, 51).
- Dom jest wymyślony: szkło i kamień na wzgórzu. Prawdziwego budynku nie odtwarzamy.
- Krowa jest rasy Aubrac: płowa, z rogami jak lira i [oczami jak podmalowanymi](https://www.pleinchamp.com/actualite/concours-aubrac-de-belles-vaches-rustiques-et-productives).
- Gwiazdy są zwykłe, pięcioramienne, z papieru. Bez logo, ludzika, czerwonej okładki i kształtu gwiazdki przewodnika.
- Napisy w kadrze są po angielsku.

## Odejścia od opisów w szkicu

Kwestie bez zmian. Zmienia się tylko miejsce albo szczegół obrazu:

| Ujęcie | Zmiana | Dlaczego |
|---|---|---|
| 14 | „gas” to kupiec z blaszanką benzyny, nie dystrybutor | w 1900 r. benzynę sprzedawano w blaszankach [u kupca](https://www.caradisiac.com/Le-temps-ou-on-faisait-le-plein-a-l-epicerie-51006.htm) albo [w aptece](https://www.lequotidiendupharmacien.fr/le-mag/histoire-de-la-pharmacie/quand-les-automobilistes-faisaient-leur-plein-la-pharmacie), a pierwsze francuskie stacje [pojawiły się w latach 20.](https://yveline.org/wp-content/uploads/2025/03/le-plein.pdf) |
| 17 | książka jak drzwi stoi w otworze chłodni, nie leży na blacie | nocna kuchnia była w pięciu ujęciach; chłodnia daje inne światło i drzwi, które da się domykać plecami |
| 18 | szary ranek z krzesłami na stołach zamiast stożka światła | stożek zostaje tylko dla inspektora (26), więc widz od razu go rozpozna |
| 23 | lada w warsztacie zamiast archiwum | archiwum gra dopiero przy punkcie obietnicy (46); dzwonek na ladzie zostaje |
| 30 | auto skręca razem z drogą, nie „z asfaltem” | skala trzech gwiazdek pochodzi z lat 30.; droga zostaje jasna i kredowa |
| 48 | gwiazdy najpierw uderzają o blat, potem odbijają się do garnka | to samo zdarzenie co w 05, gdzie spadają na blat; teraz oba ujęcia się zgadzają |
| 50 | zimowy świt zamiast nocy | te same drzwi grają nocą w haku (07); wtedy zamykał je Bras, teraz otwierają się same |
| 53 | własna gospoda nad rzeką zamiast uliczki z haka | to Alzacja, a gospoda stoi [nad rzeką Ill, wśród wierzb](https://www.frommers.com/destinations/colmar/restaurants/auberge-de-lill-2/) |
| 54 | szatnia z rzędem płaszczy zamiast stolika | kapelusz pod kapeluszem czyta się od razu, gdy wisi na wieszaku |
