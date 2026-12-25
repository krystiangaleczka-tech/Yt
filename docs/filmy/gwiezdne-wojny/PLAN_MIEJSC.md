# Plan miejsc: scenografia całego filmu

33 miejsc w 33 plikach i 73 wariantach, w tym 8 plenerów (19 % czasu filmu). Najdłużej jedno miejsce: 18,8 s pod rząd (wolno 30 s). W każdym oknie 2 minut co najmniej 8 miejsc (minimum: 4). Sprawdza to `plan/buduj.py`: 0 błędów.

- Wszystkie dekoracje rysujemy tylko do tego filmu. Z poprzednich bierzemy silnik i klocki, nie wycinki.
- W kadrze nie ma postaci, statków, logo ani kroju tytułowego z „Gwiezdnych wojen”. Nazwy firm są zwykłymi literami, bez znaków firmowych.
- Żadne dwa miejsca stojące obok siebie w filmie nie mają podobnego tła. Paski kolorów: [PALETY.png](PALETY.png).
- Wariant to to samo miejsce ustawione inaczej: inny kadr, inna pora, rok albo światło. Siedzi w tym samym pliku dekoracji. Dom pisarki, trzy wersje rancza, pokój do pisania, magazyn i kino to po jednym pliku (decyzja reżysera 22.12.2026).

## Podejścia do scenerii

Każda sceneria, do której film wraca trzy razy albo częściej, ma co najmniej trzy podejścia. Sceneriom pokazanym raz albo dwa razy nie dorabiam trzeciej wizyty (decyzja reżysera 22.12.2026).

| Sceneria | Wizyt w filmie | Podejść | Miejsca i warianty |
|---|---|---|---|
| Maszynopis | 14 | 12 | Biurko z maszyną · Okładka na całą scenę A/B/C/D/E/F/G · Spis ról wielki jak ściana A/B · Magazyn scenariuszy A/B |
| Drzwi | 9 | 9 | Biuro właściciela praw A/B · Aleja wytwórni A/B · Gabinet wytwórni A/B/C/D/E |
| Kontrakt | 5 | 5 | Szklany stół nad miastem A/B/C/D/E |
| Kalifornia | 5 | 5 | Ranczo na wzgórzu A/B/C/D/E |
| Scena | 4 | 6 | Teatr cieni A/B · Widownia papierowego teatru A/B · Papierowy wulkan A/B |
| Odmowy | 4 | 4 | Rząd okienek podawczych A/B/C/D |
| Warsztat efektów | 4 | 4 | Pokój z monitorami · Magazyn efektów A/B/C |
| Kino | 4 | 4 | Kabina projekcyjna · Mała sala projekcyjna · Ulica przed kinem A/B |
| Kalendarz | 4 | 4 | Kalendarz ścienny A/B/C/D |
| Pokój do pisania | 3 | 3 | Pokój do pisania A/B/C |
| Dom rodzinny | 2 | 3 | Pokój z lat 50. A/B/C |
| Restauracja | 2 | 2 | Restauracja w Nowym Jorku · Zamknięta sala o świcie |
| Złom | 2 | 2 | Sklep fotograficzny · Cmentarzysko samolotów |
| Narada | 2 | 2 | Stół na ranczu A/B |
| Japonia | 1 | 1 | Papierowe góry Kurosawy |
| Pustynia | 1 | 1 | Pustynia w Tunezji |
| Plan zdjęciowy | 1 | 1 | Hala pod Londynem |
| Szpital | 1 | 1 | Sala szpitalna |
| Montażownia | 1 | 1 | Montażownia |
| Bank | 1 | 1 | Bank |
| Dom pisarki | 1 | 2 | Dom pisarki A/B |

## Miejsca w kolejności filmu

| Nr | Miejsce | Paleta (tło, drugi plan, akcent, światło) | Ściana · podłoga · meble | Rekwizyt-bohater | Ujęcia |
|---|---|---|---|---|---|
| 1 | **Teatr cieni**<br>`miejsca/cienie.py` | nocne płótno, czerń sylwetek, czerwone ostrze, niebieskie ostrze | granatowa kurtyna, przed nią podświetlone płótno z gwiazdami z dziurek · deski proscenium · dwie kukiełki na patykach | dwie kukiełki z mieczami ze świecącej bibuły | 1, 2, 3 |
| 2 | **Rząd okienek podawczych**<br>`miejsca/okienko.py` | szkło butelkowe, lastryko, czerwień pieczątki, urzędowe światło | drewniana ścianka z okienkami i roletami · lastryko · lada, barierki ze sznurem | pieczątka REJECTED | 4, 65, 70, 82 |
| 3 | **Okładka na całą scenę**<br>`miejsca/okladka.py` | granat kurtyny, czerwień okładki, złoto, biel strony | kurtyna teatru w fałdach · deski proscenium · pulpit, półka, spinacz | czerwona okładka, z aktu na akt grubsza od naklejek | 19, 20, 5, 22, 38, 50, 52, 59, 87 |
| 4 | **Biuro właściciela praw**<br>`miejsca/prawa.py` | marmur, czarny orzech, mosiądz, cień kolumn | kolumny i skrzydła drzwi większe niż scena · marmur w szachownicę · nic, tylko pusty hol | ogromne podwójne drzwi | 6, 9 |
| 5 | **Pokój z lat 50.**<br>`miejsca/telewizor.py` | mięta, krem, orzech obudowy, poświata ekranu | tapeta w gwiazdki, kalendarz, drzwi na korytarz · dywan pleciony · telewizor na nóżkach, poduszka, miska płatków | śnieżący telewizor | 7, 8, 39 |
| 6 | **Restauracja w Nowym Jorku**<br>`miejsca/restauracja.py` | butelkowa zieleń, biały obrus, burgund, świece | boazeria, a nad nią ściana cała w rysunkach (własnych, bez postaci z komiksów) · mozaika · stoliki, krzesła gięte, wieszak | obrus z narysowaną galaktyką | 10 |
| 7 | **Pokój do pisania**<br>`miejsca/pokoj.py` | popiel zimy, papier w linie, sprany dżins, plaster | okno z gołym drzewem, kartki przypięte do ściany · deski · biurko z drzwi na kozłach, sterty kulek papieru | ołówek w plastrach; w 1978 r. pusta kartka | 11, 16, 48 |
| 8 | **Papierowe góry Kurosawy** (plener)<br>`miejsca/forteca.py` | mgła, tusz, trawa, ochra | trzy grzbiety malowane tuszem, mgła między nimi · wysoka trawa na szynach · sosna | worek, o który biją się chłopi | 12 |
| 9 | **Aleja wytwórni** (plener)<br>`miejsca/brama.py` | błękit Los Angeles, różowy stiuk, zieleń palm, ostre słońce | bramy z okienkami portierów · asfalt z białą linią · palmy, szlabany | brama za bramą, każda większa | 13, 55 |
| 10 | **Gabinet wytwórni**<br>`miejsca/fox.py` | musztardowe zasłony, orzech, krem, lód | zasłony od podłogi do sufitu, portrety bez twarzy · parkiet · stół dłuższy niż scena, fotele, kosz | stół, po którym wszystko przyjeżdża i odjeżdża | 14, 15, 25, 27, 28, 40, 43 |
| 11 | **Spis ról wielki jak ściana**<br>`miejsca/obsada.py` | papier maszynowy, grafit, czerwona kreska, gumka | kartka papieru jako ściana, dziurki po segregatorze · linijka jako podłoga · drabinka, ołówek większy od człowieka | linijka HERO, która zmienia zdanie | 17, 18, 21, 49 |
| 12 | **Widownia papierowego teatru**<br>`miejsca/widownia.py` | bordo kurtyny, krem tabliczek, czerwień kartek, światło rampy | bordowa kurtyna i rampa sceny widziane z ostatnich rzędów · rzędy krzeseł · sto głów od tyłu | czerwona kartka w dłoni widza | 23, 24, 85 |
| 13 | **Magazyn efektów** (plener)<br>`miejsca/ilm.py` | sklejka, czerń stołu, pomarańczowy kabel, biały karton | surowa blacha i regały · beton z taśmą · stoły na kozłach, wentylatory, skrzynie | brama, w której klinuje się basen; rachunek jak wstęga; papierowe miasto | 26, 33, 62 |
| 14 | **Sklep fotograficzny**<br>`miejsca/sklep_foto.py` | sepia kurzu, ciemna zieleń, miedź, błysk | półki z pudłami po sufit, witryna od tyłu · linoleum · lada, statywy | stary uchwyt lampy błyskowej z metką | 29 |
| 15 | **Cmentarzysko samolotów** (plener)<br>`miejsca/zlomowisko.py` | błękit świtu, rdza, aluminium, róż brzasku | kadłuby i stateczniki warstwami, daleki płot · trawa i olej · taczka, sterta zegarów | taczka z zegarami i rurami | 30 |
| 16 | **Pustynia w Tunezji** (plener)<br>`miejsca/pustynia76.py` | ochra, niebo, ołowiana chmura, białe koszule | wydmy na trzech planach · piasek · kamera na statywie, parasole, skrzynie | jedyny parasol, pod którym stoi kamera | 31 |
| 17 | **Hala pod Londynem**<br>`miejsca/hala_uk.py` | zimny błękit, beton, herbata, żarówka | ceglana ściana hali, drabiny · beton · wózek z herbatą, skrzynki, sznur na pranie | wózek z herbatą i mokre kartki na sznurku | 32 |
| 18 | **Sala szpitalna**<br>`miejsca/szpital.py` | granat nocy, biała pościel, seledyn, księżyc | goła ściana, jedno okno z firanką · linoleum · łóżko, szafka, zegar | jedyny banknot na szafce | 34 |
| 19 | **Montażownia**<br>`miejsca/montaz.py` | ciemna oliwka, bursztyn taśmy, czerwony ołówek, ekranik | girlandy taśmy na haczykach · deski · stół montażowy, kosze, szpule | kosz ze ścinkami | 35, 36, 37 |
| 20 | **Ulica przed kinem** (plener)<br>`miejsca/kino.py` | turkus wieczoru, pomarańcz, granat, żarówki szyldu | fasada kina z żarówkami, bar naprzeciwko · chodnik i jezdnia · barierki, budka z biletami | pusty prostokąt po cyfrze na szyldzie; w 1999 r. okładka na linie | 41, 42, 64 |
| 21 | **Bank**<br>`miejsca/bank.py` | zielony marmur, mosiądz, stal sejfu, krem | kolumny i mosiężna krata · marmur · lada, sejf wielki jak kamienica | walizka na długiej smyczy | 44 |
| 22 | **Dom pisarki**<br>`miejsca/dom_brackett.py` | terakota, popołudnie, turkusowa maszyna, brąz | plakaty westernów bez napisów, regał · gliniane płytki · biurko pod oknem, fotel | turkusowa maszyna do pisania, potem pod pokrowcem | 45, 46, 47 |
| 23 | **Kalendarz ścienny**<br>`miejsca/kalendarz.py` | morska ściana, biel kartek, czerwień cyfr, grafit | kalendarz większy od człowieka · deski proscenium · drabina, szpilki, nitka | kartki z przekreślonymi liczbami | 51, 53, 66, 86 |
| 24 | **Kabina projekcyjna**<br>`miejsca/kabina.py` | czerń kabiny, stal, czerwony lakier, żółta żarówka | metalowe drzwiczki, półka ze szpulami · blacha · projektor, sklejarka | świeży pasek EPISODE IV w starej taśmie | 54 |
| 25 | **Magazyn scenariuszy**<br>`miejsca/polka.py` | śliwkowy kurz, karton, żółty blok, smuga światła | regały po sufit · betonowa posadzka · drabina na szynie, pudła na maszynopisy | żółty blok w linie i jedyna cienka teczka | 56, 57, 58, 79 |
| 26 | **Ranczo na wzgórzu** (plener)<br>`miejsca/ranczo.py` | złote wzgórza, dąb, biały dom, niebo | wzgórza na szynach, dom z gankiem · sucha trawa · dąb z huśtawką, skrzynka na listy | huśtawka na dębie; słuchawka w skrzynce na listy; trzy puste okładki | 60, 61, 68, 71, 75, 84 |
| 27 | **Pokój z monitorami**<br>`miejsca/ilm93.py` | czerń pokoju, beż obudów, stal biurka, zieleń monitorów | wygłuszona ściana, wiązki kabli · wykładzina · rząd monitorów, fotel na kółkach | monitor, z którego wychodzi pysk | 63 |
| 28 | **Zamknięta sala o świcie**<br>`miejsca/sniadanie.py` | perłowy świt, ciemna szałwia, biel serwety, sok pomarańczowy | wielkie okna, krzesła na stołach · jasny parkiet · jeden nakryty stolik pośrodku | jogurt i omlet większy od talerza | 67 |
| 29 | **Szklany stół nad miastem**<br>`miejsca/umowa12.py` | stalowy błękit szkła, chrom, biel umowy, złoto miasta | szklana ściana, za nią miasto · lustrzany kamień · szklany stół, dwa fotele | umowa na wózku widłowym; koło sterowe | 69, 72, 73, 74, 76, 78, 80 |
| 30 | **Stół na ranczu**<br>`miejsca/narada.py` | ciemna zieleń, miedź, czerwony lak, krąg lampy | drewniane belki, okno na noc · deski · długi stół, ławy, jedna lampa nad środkiem | trzy koperty z lakiem | 77, 81 |
| 31 | **Mała sala projekcyjna**<br>`miejsca/pokaz15.py` | grafit, aksamit, popiel foteli, chłodny snop | ciemne panele, okienko projektora · wykładzina · rzędy foteli, zajęty jeden | gładka okładka SEVEN na kolanach | 83 |
| 32 | **Papierowy wulkan** (plener)<br>`miejsca/wulkan.py` | czarna skała, lawa, żar, niebieskie ostrze | dymne niebo i stożki wulkanów z papieru · pasy lawy przesuwane na wałkach jak morze w dawnym teatrze · kładka na sznurkach | pasy papierowej lawy, które płyną w przeciwne strony | 88, 89 |
| 33 | **Biurko z maszyną**<br>`miejsca/biurko75.py` | mahoń, papier, zielony klosz, mosiądz | boazeria w cieniu · blat biurka zamiast podłogi · maszyna do pisania, lampa z zielonym kloszem, filiżanka | maszyna z czcionkami, które naprawdę biją | 90 |

## Warianty miejsc

| Miejsce | Wariant | Ustawienie | Światło i pora | Własna paleta | Ujęcia |
|---|---|---|---|---|---|
| Teatr cieni | A | samo płótno na cały kadr | światło zza płótna | — | 1 `d_sekret` |
| Teatr cieni | B | cała scena, Lucas przed płótnem z patykami w dłoniach | światło zza płótna i reflektor na Lucasie | — | 2 `d_calosc`, 3 `d_inny` |
| Rząd okienek podawczych | A | rząd okienek w poprzek sceny, Lucas przed szybą | ostre światło z góry | — | 4 `d_cztery` |
| Rząd okienek podawczych | B | jedno okienko na wprost, Lucas siedzi za szybą | 2008, zimna jarzeniówka | — | 65 `d_nie2008` |
| Rząd okienek podawczych | C | to samo okienko od środka: plecy szyby, biurko, wieszak | noc, lampka biurowa | — | 70 `d_zmiana` |
| Rząd okienek podawczych | D | zbliżenie szyby, w której odbija się twarz Lucasa po stronie petenta | zmierzch, światło gaśnie za szybą | — | 82 `d_zdrada` |
| Okładka na całą scenę | A | okładka leży, patrzymy z góry pod kątem | ciepłe boczne światło lampy | — | 19 `d_jeden`, 20 `d_dwa` |
| Okładka na całą scenę | B | okładka stoi pionowo jak kurtyna, Lucas sięga jej do ramienia | reflektor z lewej, długi cień | — | 5 `d_pytanie` |
| Okładka na całą scenę | C | trzy okładki na szynach, na całą szerokość sceny | równe światło dnia, trzy różne odcienie czerwieni | — | 22 `d_trzy` |
| Okładka na całą scenę | D | okładka na stole, patrzymy z brzegu stołu | 1977, światło lampy montażowej | — | 38 `kurtz_srodek` |
| Okładka na całą scenę | E | dwie strony tytułowe obok siebie, za nimi półka z cyframi | kwiecień 1978, chłodne światło z góry | — | 50 `d_skok`, 52 `liczenie` |
| Okładka na całą scenę | F | okładka uchylona jak drzwi, białe strony świecą od środka | światło bije ze stron | — | 59 `d_notatki` |
| Okładka na całą scenę | G | okładka gruba jak cegła, stoi sama na pustej scenie | świt za kurtyną | — | 87 `d_plan` |
| Biuro właściciela praw | A | skrzydło drzwi na wprost, płasko jak plansza | półmrok, jeden reflektor na tytule | — | 6 `d_tytul` |
| Biuro właściciela praw | B | hol w głąb, drzwi maleją w perspektywie | poranek, pasy słońca między kolumnami | — | 9 `flash_odmowa` |
| Pokój z lat 50. | A | pokój na wprost, telewizor z boku | sobotni ranek | — | 7 `flash_chce` |
| Pokój z lat 50. | B | drzwi i kalendarz z bliska | ten sam ranek, światło z korytarza | — | 8 `serial_srodek` |
| Pokój z lat 50. | C | widok od strony telewizora na trzy osoby w piżamach | zasłonięte okno, świeci tylko ekran | — | 39 `kurtz_serial` |
| Pokój do pisania | A | krzesło agenta z lewej, biurko w tle | zima 1973, szare przedpołudnie | — | 11 `d_agent` |
| Pokój do pisania | B | samo biurko z przodu, kulki po kolana | szary zmierzch, zapalona żarówka | — | 16 `szkice_krew` |
| Pokój do pisania | C | to samo okno z drugiej strony pokoju, plecy Lucasa, porządne biurko | marzec 1978, noc, deszcz na szybie, jedna lampa | granat deszczu, ciemne drewno, czysta kartka, żółta lampa | 48 `lucas_sam` |
| Aleja wytwórni | A | bramy w szeregu, marsz z lewej w prawo | południe, krótkie cienie | — | 13 `studia_nie` |
| Aleja wytwórni | B | jedna otwarta brama w głąb, palmy z dołu | późne popołudnie, długie cienie | — | 55 `lucas_wersja` |
| Gabinet wytwórni | A | stół w poprzek, rozmowa twarzą w twarz | 1973, słońce przez zasłony | — | 14 `ladd_tak`, 15 `prawa_zabawki` |
| Gabinet wytwórni | B | stół po przekątnej, drzwi w rogu | zmierzch, potem ciemność | — | 25 `fox_efekty` |
| Gabinet wytwórni | C | stół w głąb, zarząd na końcu | październik 1975, błękit lodu na musztardzie | — | 27 `fox_stop`, 28 `d_budzet` |
| Gabinet wytwórni | D | patrzymy z końca stołu, prezes z bliska | wiosna 1977, białe światło | — | 40 `fox_nie` |
| Gabinet wytwórni | E | sam narożnik stołu i twarze | lato 1977, różowy wieczór, konfetti | — | 43 `fox_drugi` |
| Spis ról wielki jak ściana | A | kartka stoi, Lucas na drabince | jasny dzień, cienie liter | — | 17 `szkic_general`, 18 `szkic_syn`, 21 `szkic_dziewczyna` |
| Spis ról wielki jak ściana | B | kartka leży na biurku i składa się na pół | noc 1978, cienie deszczu płyną po papierze | — | 49 `lucas_ojciec` |
| Widownia papierowego teatru | A | sto głów od tyłu, przed nimi zamknięta kurtyna | ciemna sala, jasna rampa | — | 23 `sub_liczba`, 24 `sub_prosba` |
| Widownia papierowego teatru | B | te same rzędy, na scenie dwa pudełka na głosy | ciemna sala, dwa reflektory na pudełkach | — | 85 `sub_final` |
| Magazyn efektów | A | z zewnątrz: parking i blaszana hala na wprost, brama na łańcuchu | lato 1975, południe | biały upał, asfalt, rdzawa brama, błękit | 26 `ilm_magazyn` |
| Magazyn efektów | B | w środku: stoły w głąb, skrzynie puste | 1976, upał, pył w świetle z bramy | — | 33 `ilm_garstka` |
| Magazyn efektów | C | miasto z kartonu od dołu, pod sam dach | lata 80., wieczór, reflektory robocze | — | 62 `wielkie` |
| Ulica przed kinem | A | szyld z bliska, potem kolejka za róg | 25 maja 1977, upalny wieczór | — | 41 `kina32`, 42 `premiera_kolejka` |
| Ulica przed kinem | B | ta sama fasada po przebudowie, z dołu, dach z liną w kadrze, namioty na chodniku | maj 1999, noc, latarki | granat nocy, malachit namiotu, fuksja namiotu, latarki | 64 `jeden_1999` |
| Dom pisarki | A | biurko na wprost, potem kartka w wałku | złote popołudnie | — | 45 `brackett_wejscie`, 46 `brackett_duch` |
| Dom pisarki | B | ten sam kadr, bez nikogo: maszyna pod pokrowcem, kubek, okulary | blady ranek, kurz | zgaszona glina, pokrowiec, wyblakły turkus, smuga dnia | 47 `brackett_smierc` |
| Kalendarz ścienny | A | róg ściany, nitka od FATHER do FIVE | 1978, lampka z boku | — | 51 `d_wniosek` |
| Kalendarz ścienny | B | cała ściana, obok trzy puste okładki wyższe od Lucasa | jasny dzień | — | 53 `trzy_puste` |
| Kalendarz ścienny | C | detal: kartki lecą wstecz, wiatr z prawej | pomarańczowy zachód, cienie kartek | — | 66 `d_dwanascie` |
| Kalendarz ścienny | D | kalendarz klapie jak tablica odlotów, na całą szerokość | ciemna scena, punktowe światło | — | 86 `d_bilans` |
| Magazyn scenariuszy | A | korytarz między regałami w głąb, potem w górę drabiny | smuga dziennego światła, kurz | — | 56 `kurtz_nieprawda`, 57 `d_szostka`, 58 `uczciwie` |
| Magazyn scenariuszy | B | czoło regału z segregatorami i stolikiem na kółkach | wieczór, jedna jarzeniówka | — | 79 `d_akapity` |
| Ranczo na wzgórzu | A | wzgórze szeroko, potem huśtawka z bliska | lata 80., cztery pory roku przesuwają się za dębem | — | 60 `czekanie`, 61 `czekanie_dzieci` |
| Ranczo na wzgórzu | B | te same wzgórza od drugiej strony, skrzynka z przodu, dąb w tle | zima 2011, niskie światło | blade słońce, zimowa zieleń, czerwona skrzynka, długi cień | 68 `d_telefon` |
| Ranczo na wzgórzu | C | huśtawka na środku, zbocze w dół | wiosna 2012, jasny ranek | blade słońce, zimowa zieleń, czerwona skrzynka, długi cień | 71 `d_corka` |
| Ranczo na wzgórzu | D | huśtawka z tyłu, sznur telefonu przez całą trawę | jesień 2012, szare niebo | blade słońce, zimowa zieleń, czerwona skrzynka, długi cień | 75 `d_doradca` |
| Ranczo na wzgórzu | E | sama linia wzgórza, sylwetka pod słońce, dużo nieba | 2026, ostatnie światło dnia | niskie złoto, siwa trawa, siny fiolet, ciemny dąb | 84 `d_trzy2026` |
| Szklany stół nad miastem | A | stół w poprzek, przeciąganie okładki | dzień, białe chmury za szybą | — | 69 `d_sterowanie` |
| Szklany stół nad miastem | B | stół w głąb, miasto na całej szerokości | październik 2012, złota godzina | — | 72 `d_sprzedaz`, 73 `d_prawa`, 74 `d_ochrona` |
| Szklany stół nad miastem | C | sam blat z odbiciem | ten sam dzień, zmierzch, zapalają się okna | — | 76 `d_siodemka` |
| Szklany stół nad miastem | D | druga ściana gabinetu: ramki i drzwi | chłodny ranek | — | 78 `d_konspekty` |
| Szklany stół nad miastem | E | detal brzegu stołu i dłoni | noc, światła miasta nieostre | — | 80 `d_obietnica` |
| Stół na ranczu | A | stół w poprzek, Lucas sam w kręgu lampy | wieczór | — | 77 `d_koperty` |
| Stół na ranczu | B | stół w głąb, okładka SEVEN jak obrus, ludzie po obu stronach | dzień, lampa zgaszona, okno prześwietlone | — | 81 `d_spotkanie` |
| Papierowy wulkan | A | kładka nad lawą, obaj na całej szerokości kadru | łuna od dołu | — | 88 `d_pojedynek` |
| Papierowy wulkan | B | czarny brzeg przed skalną ścianą, na którą pada cień | łuna z lewej, wielki cień na skale | — | 89 `d_ojciec05` |

## Czyja dłoń: ujęcia po 3:07

Szkic w tych ujęciach mówi o samej dłoni. Po Twojej uwadze z „NVIDII” („co to za ręka znikąd”) każda dostaje właściciela w kadrze:

| Ujęcie | Kogo widać |
|---|---|
| 38 `kurtz_srodek` | Kurtz i Lucas pochyleni nad stołem, obie głowy u góry kadru |
| 50 `d_skok` | Lucas za stołem, od pasa w górę; pięść spada przed nim |
| 51 `d_wniosek` | nikt: teczka QUOTES zjeżdża na nitce z nadscenia i otwiera się sama |
| 54 `dopis` | operator przy sklejarce, twarz w świetle projektora |
| 59 `d_notatki` | Lucas uchyla okładkę jak drzwi i zagląda do środka |
| 74 `d_ochrona` | olbrzym w garniturze zagląda przez szklaną ścianę; widać twarz i bark, ręka z parasolem wchodzi przez uchylone okno |
| 86 `d_bilans` | Lucas na drabinie, klej w jednej ręce, nożyczki w drugiej |
| 90 `d_koniec` | Lucas przy maszynie, twarz i barki w świetle lampy |

## Szczegół, który warto zauważyć

Według Coppoli słowa „to wymyślę własny” padły przy obiedzie w nowojorskiej restauracji Palm. Jej ściany od lat 20. pokrywali rysunkami rysownicy King Features, czyli firmy, która właśnie odmówiła Lucasowi praw. Dlatego w ujęciu 10 siedzi on pod ścianą rysunków i rysuje na obrusie swoje. Lektor o tym nie mówi, bo kwestia jest zatwierdzona. Źródła: [FAKTY.md](FAKTY.md).

## Kolejność rysowania

1. Najpierw miejsca z prologu i aktu 1, bo z nich powstaje próbka pierwszej minuty: Teatr cieni · Rząd okienek podawczych · Okładka na całą scenę · Biuro właściciela praw · Pokój z lat 50. · Restauracja w Nowym Jorku · Pokój do pisania · Papierowe góry Kurosawy · Aleja wytwórni · Gabinet wytwórni.
2. Potem akt po akcie. Jedno miejsce = jeden plik, jeden arkusz klatek, jeden commit.
3. Najwięcej pracy oszczędza dobre narysowanie okładki, okienka i gabinetu wytwórni: te trzy miejsca niosą 20 z 90 ujęć.
