# Karta filmu: He Quit the Michelin Guide. It Put Him Back.

Paper Theatre · lektor EN · 16:9 · cel 8:10–8:20 (reklamy w środku filmu od 8:00) · gałąź `claude/beautiful-bell-tnrs1r` · Studio: projekt jeszcze niezałożony ·
silnik: teatr papierowy z podglądem na żywo, wzór `output/pracownia`

## Etapy

- [x] 1. Pomysł i badanie, oryginalność (1a) — decyzja reżysera (22.12.2026): „Zakładaj kartę filmu, ale najpierw każ przerobić hak
  (bez 0:00–0:07 i fałszywego twistu w 0:34), ścisnąć lata 1900–1926 i wyciąć lub domknąć segment 6:30”
- [x] 2. Szkice ujęć — decyzja reżysera (22.12.2026): „bierzemy Szkic A i robimy z niego wersję finalną pod próg mid-rolli na YouTube
  (~8:15 z pauzami/SFX)”, potwierdzone po poprawkach: „obowiązuje struktura 8:15 (zostajemy przy Szkicu A)”, i ostatecznie: „Zatwierdzam Szkic A
  jako ostateczny z jedną drobną podmianą w ujęciu 63”. [Scenariusz](szkice/a/SCENARIUSZ.md) · [długości i pauzy](szkice/SZKICE.md)
- [x] 3–4. Pierwsze 3 minuty i plan scenografii (z odejściami od opisów szkicu) — decyzja reżysera (24.12.2026): „Rób ten film”.
  [Pierwsze 3 minuty](PIERWSZE_3_MINUTY.md) · [plan miejsc](PLAN_MIEJSC.md)
- [ ] 5. Rozpiska, księga, ciągłość i rysunek: 84 ujęcia w 29 miejscach gotowe 25.12.2026 ([rozpiska](ROZPISKA.md)). Retencja, ciągłość i ruch bez
  błędów ([ciągłość](kontrola_ciaglosci.md), [ruch](kontrola_ruchu.md), [układ](kontrola_ukladu.md)). Czeka na recenzję reżysera.
- [ ] 6. Lektor i dźwięk: muzyka i efekty na cały film gotowe 25.12.2026 z prawdziwych nagrań ([spis z licencjami](paczka_dzwiekow.json)). **Czeka na
  decyzję reżysera:** czy ta paczka zostaje. Nagranie lektora: `output/michelin/pc/1_nagraj_lektora.bat` (próbka głosu jest tylko na komputerze reżysera).
- [ ] 7. Kontrole: cały tok nagrania → dźwięk → render → plik filmu przeszedł próbę na głosie zastępczym (84 ujęcia, 82 kwestie; lektor nad muzyką
  17,3 dB, 10. centyl 11,0 dB). Do powtórzenia na prawdziwym lektorze. Studio: `output/michelin/studio_film.py`, uruchomić na komputerze ze Studio.
- [ ] 8. Render (reżyser): `output/michelin/pc/2_renderuj_film.bat`. [Zestaw publikacji](../../../output/michelin/publikacja/PUBLIKACJA.md) gotowy:
  trzy miniatury, opis, napisy EN i PL (chwile do przeliczenia po nagraniu).
- [ ] 9. Prognoza w ciemno
- [ ] 10. Wyniki

## Uwagi reżysera z 22.12.2026 i co z nich weszło

| Uwaga | Zmiana |
|---|---|
| „Wytnij 0:00–0:07. Zaczynasz od aforyzmu jak z LinkedIna” | Film zaczyna się od kucharza, bez zapowiedzi i bez tezy. Teza pada dopiero w payoffie, już nie jako aforyzm: „The star is the best tire ad ever made, and it never mentions a tire.” |
| „Spalony twist w 0:34… graj eskalacją absurdu” | „Tire company” pada w drugim zdaniu jako rzecz oczywista, a opona stoi w kuchni od pierwszej klatki. W 0:26 zamiast odkrycia jest eskalacja: jedyne sprawdzone wyjście to zamknąć restaurację. |
| „3-minutowy zjazd do podręcznika (0:45–3:50)… maks. 90 s albo przeplataj” | Zrobione jedno i drugie: lata 1900–1926 mają 90 s w dwóch blokach po 45 s, a między nimi Bras czeka na odpowiedź. Najdłużej bez niego jest 45 s. |
| „Segment 6:30–7:20 to obce ciało. Wytnij albo zepnij z tezą” | Spięty i skrócony z 50 do 20 s. Bez pytania „czy zaufanie przetrwa”: płacą miasta, a kucharz nadal nie jest klientem. |
| „Strata 15 mln € to dane z 2011 r.” | Czas przeszły i rok w kwestii. „Przez lata dokładali” nie weszło, bo źródło mówi tylko o stanie z 2011 r. i prognozie do 2015 r. |
| „Opony w tle (5:20)”, „oś Brasa i klamra” — „zostaw” | Bez zmian. Klamra pokazuje pełną drogę gwiazdek: 3 → 0 → 2 → 1. |
| Miniatura: „żeby na telefonie ręka, czapka i napis nie zlały się w tłok” | Trzy osobne strefy i próg do sprawdzenia w 320 × 180 (sekcja 3). |
| „Tytuł: Bierz #1” | He Quit the Michelin Guide. It Put Him Back. |

**Drugi werdykt, 22.12.2026 (wdrożony od razu w szkicach, „bez osobnej rundy na kartę”):**

| Uwaga | Zmiana |
|---|---|
| „Five hundred meals → five hundred plates” | Zmienione. Sam Bras mówił o talerzach („chaque assiette qui sort”), „meals” jest z angielskiego tłumaczenia AFP. |
| „podwójne them → lepiej asking a tire company to take them back” | Zmienione. |
| „Ostatnie zdanie: wytnij three-star” | Zmienione. |
| „1920 r. (szkoły)… jeśli nie potwierdzi, do wycięcia” | Wycięte razem z całym niesprzedanym nakładem: pięć stron powtarza dawne hasło francuskiej Wikipedii, z którego ta historia już zniknęła. Próba 1 stoi teraz na wyrzuceniu płatnych reklam z przewodnika. |
| „Zakaz wydłużania na siłę do 7:30” | Szkice mają 7:04–7:15 i kontrola nie przepuści dłuższego niż 7:30. |
| 2018 r. „to nie dziura, tylko paliwo” | Zdanie „What one director had allowed, the next could simply undo.” zamyka powrót Brasa we wszystkich szkicach. |

**Trzeci werdykt, 22.12.2026 (wersja finalna szkicu A, struktura 8:15):**

| Uwaga | Zmiana |
|---|---|
| „Podnieś górny limit z 7:30… ~7:35–7:45 samego tekstu (docelowo 8:10–8:20)” | Kontrola liczy osobno sam tekst (7:44) i film z pauzami (8:16, po ostatnich poprawkach 8:12) i sprawdza początek każdej części z tolerancją 8 s. |
| „So they let him go” na „So they let him out” | Zmienione w haku wszystkich szkiców. |
| „The permission lasted one year” wstaw dokładnie | Wstawione w 4:28, po nim 2,5 s ciszy. Zaraz potem „What one director had allowed, the next could simply undo.” |
| +15 s: niezależność i autorytet sędziego | „That left one customer to please…”, inspektorzy płacący za każdy posiłek, „It's harder to argue with a judge who paid for dinner.” |
| +15 s: miasta i izby turystyki | 13 przewodników w Ameryce Północnej, pięć miast w Teksasie po 270 000 dol., „He's the merchandise, pinned to a map.” |
| „Czysty oddech/SFX ok. 4:15” | Cisza 2,5 s w 4:13–4:15, po zdaniu „There was just one problem: the guide comes out every year.” |
| Struktura: 0:35–2:55 historia ciągiem | Czasy zostały, ale w bloku są trzy wejścia Brasa (1:27, 1:33, 2:23), bo sam ciąg łamałby pierwszy werdykt („maks. 90 s albo przeplataj”). Najdłużej bez niego jest 44 s. |
| Struktura: „Michelin bez pytania przywraca go” | Źródła mówią, że Bras był zaskoczony, nie że go nie spytano. Lektor mówi „nobody was more surprised”. |

**Czwarty werdykt, 22.12.2026 (ostatnie poprawki szkicu A):**

| Uwaga | Zmiana |
|---|---|
| 63–64: „domknij przeskok” między 2011 a umowami po 2019 | 63: „It was buying prestige. And soon, Michelin found someone else to pick up the tab.” 64 zaczyna się teraz od „These days”, bo „But” znów otwierało lukę. Obraz 63 dopasowany do nowych słów. |
| 69: „bęben orkiestry” skopiowany z 67 | Podstawa słupka kolejkowego. |
| 81: „nobody said a word” kłóci się z tekstem | „There's been a tire hiding in plain sight in every single scene.” |
| 83 do ok. 6 s, bez napisu THANKS FOR WATCHING, 84 jako czyste tło 8–10 s | 83 ma 6 s, 84 ma 10 s kłaniających się opon bez napisów. To wyjątek tego filmu od podziękowania na końcu (Publikacja). |

**Zatwierdzenie szkicu A, 22.12.2026:**

| Decyzja | Co z niej wynika |
|---|---|
| 63: „It was brand marketing. Years later, Michelin found someone else to pick up the tab.” | Wstawione słowo w słowo. „Brand marketing” to dosłownie rola, którą szefowie firmy przypisywali przewodnikowi (sekcja 2), a „Years later” nie skraca odstępu między 2011 a 2019 r. |
| Długość sprawdzamy po nagraniu; poniżej 8:02 najpierw środkowe pauzy (49, 52, 80), na końcu 83 | Kolejność i limity są w sekcji 6–8. |

## 1. Pomysł i badanie

Pomysł reżysera (22.12.2026): film o tym, dlaczego producent opon przyznaje gwiazdki Michelin.

- **Popyt i luka:** na YouTube jest co najmniej kilkanaście filmów i Shortsów o tym, że przewodnik miał sprzedawać opony (wyszukiwarka
  22.12.2026, sądząc po tytułach i opisach). O Brasie są krótkie materiały prasowe, głównie po francusku. O kucharzu, który oddał gwiazdki,
  jest sporo, ale o Marco Pierre White. Połączenia Brasa z oponami nie znalazłem.
- **Świeże wejście:** w 2026 r. mija sto lat od pierwszych gwiazdek, a w grudniu 2026 r. „New York Times” opisał braki inspektorów (przedruk w „Inquirerze” z 19.12).
- **Niesprawdzone:** wyświetlenia tych filmów wobec subskrypcji (vidIQ bez kredytów do 23.12.2026).

| Kąt | Jedno zdanie | Bohater | Zwrot | Co widz wie na końcu | Scena akcji na start |
|---|---|---|---|---|---|
| **Bras (wybrany)** | Kucharz wypisuje się z przewodnika producenta opon, a przewodnik wpisuje go z powrotem | Sébastien Bras | gwiazdki nigdy nie należały do niego | gwiazdka to wskazówka dla kierowcy, nie medal dla kucharza | kucharz odcina gwiazdki z nitek |
| Od braci Michelin (odrzucony) | Jak reklama opon stała się wyrocznią | André i Édouard Michelin | przewodnik traci reklamy i zyskuje władzę | skąd gwiazdki | brak: zaczyna się od 1900 r. i jest na YouTube ograny |

- **Idea filmu:** *Nie ta reklama działa najlepiej, która zachwala towar, tylko ta, która o nim milczy.*
- **Da się z nią nie zgodzić:** wielu powie, że przewodnik urósł, bo był rzetelny, a nie dlatego, że był sprytną reklamą.
- **Próby idei:** 1) bracia wyrzucają z przewodnika płatne reklamy, choć z nich żył; 2) przewodnik przynosi straty, można go zamknąć;
  3) pojawiają się inni płacący. **Dowód:** scena z oponami, a klamra pokazuje go drugi raz.
- **Pytanie makro:** „So why can't a chef say no to a company that sells tires?” (0:30) → odpowiedź w 6:48 (83 % filmu).
- **Wyjątek od zasady 0.6** (Retencja: idea jako pierwsze zdanie prologu, 15.12.2026): reżyser wyciął tezę z otwarcia 22.12.2026. W rozpisce
  zamiast `otwarcie` idzie `"bez_otwarcia": "reżyser 22.12.2026: teza zostaje na payoff"`, tak jak w NVIDII. Zasada w Podręczniku bez zmian.
  Razem z tezą wypada zapowiedź z sześciu skrótów (Wytyczne 1.26).

## 1a. Oryginalność

| Film | Kąt jednym zdaniem | Wiodący silnik humoru | Środek dramaturgii | Typ tytułu | Kompozycja miniatury |
|---|---|---|---|---|---|
| Who Fought Russia? (28.11) | popkultura kontra historia | legenda kontra rzeczywistość | tajemnica „kto?” | pytanie | postać po lewej, scena po prawej |
| Before Santa, a Goat Knocked on Your Door (2–4.12) | tradycja kontra prawda | legenda i gagi fizyczne | geneza, przemiana | zdanie z akcji | rekwizyt i duża postać |
| Warren Buffett (7–8.12) | paradoks bohatera | jedna cecha: oszczędność | paradoks | kontrast liczby | mały dom wśród wieżowców |
| NVIDIA | ironia kosztownych błędów | przesada skali i teatr świadomy siebie | ironia losu i zegar | „How…” | dwa obrazy obok siebie |
| Nintendo (poprzedni) | człowiek z zaplecza kontra plan z góry | lektor mówi poważnie, obraz mu przeczy | rywalizacja planu z przypadkiem | „The … Who …” | jeden przedmiot przez cały kadr |
| **ten film** | **jeden człowiek próbuje się wypisać z czegoś, do czego się nie zapisywał** | **gag w tle: opona, o której nikt nie mówi** | **dylemat i powrót: wyjście, które nie działa** | **zdanie z akcji** | **postać uwięziona w przedmiocie** |

- **Test pięciu filmów:** zaliczony; od poprzedniego filmu różni się w każdej kolumnie.
- **Punkt widzenia:** oczami Brasa. **Stanowisko lektora:** firma nie jest czarnym charakterem, tylko od początku mówi do kierowców, a nie
  do kucharzy.
- **Jedna oś:** pytanie z 0:30 · wraca w 1:33, 4:09 i 5:22 · klamra: auto jedzie pod górę do jego restauracji, już bez lektora.
- **Szkielet:** skąd władza przewodnika → próba wyjścia → wolność → powrót → kto płaci → do kogo należą gwiazdki.
- **Opona w tle:** po 1:40 lektor nie wymawia słowa „tire” aż do 6:55, ale w każdej scenie jakaś stoi (stolik, wieniec na drzwiach, rama
  lustra). W payoffie światło wyłuskuje je po kolei. Każda musi być widoczna w kadrze od początku ujęcia, inaczej to oszustwo.
- **Granica tonu:** bez żartów z presji, o której mówi Bras (4:40–5:00). Samobójstwa Bernarda Loiseau w filmie nie ma: związek z gwiazdkami
  jest niepewny.
- **Palety:** ochra i szałwiowa mgła płaskowyżu, stal i miedź kuchni, kredowe drogi i butelkowa zieleń 1900 r., bordo sal jadalnych. Nic
  z cynobru i neonu Nintendo ani z granatu i szmaragdu NVIDII.
- **Znaki towarowe:** nazwa Michelin tylko w tytule i u lektora. W kadrze bez ludzika, bez logo, bez kształtu ich gwiazdki i bez wiernej
  okładki.

## 2. Fakty

Sprawdzone 22.12.2026. **Pogrubione** źródła przeczytałem na stronie wydawcy, pozostałe znam z wyszukiwarki.

| Co mówi film | Źródło | Status |
|---|---|---|
| We wrześniu 2017 r. Bras poprosił o pominięcie Le Suquet w wydaniu 2018. Trzy gwiazdki restauracja miała od 1999 r., zdobył je jego ojciec Michel. | **[NPR](https://www.npr.org/sections/thetwo-way/2017/09/21/552691774/three-star-chef-asks-michelin-guide-to-leave-him-out-i-will-be-able-to-feel-free)**, **[Taipei Times/AFP](https://www.taipeitimes.com/News/feat/archives/2019/01/26/2003708645)** | pewne |
| Każdego dnia oceniony może być jeden z 500 talerzy; kontrole 2–3 razy w roku, bez zapowiedzi | **Taipei Times/AFP** („one of the 500 meals”), **[Paris Match Belgique](https://www.parismatch.be/lifestyle/food/2017/09/22/quand-les-etoiles-michelin-laissent-un-gout-amer-aux-chefs-Z4MIN7NQMBEMJECGQC4FM4ZTYQ/)** („chaque assiette qui sort”) | pewne; liczby 500 po francusku nie znalazłem |
| Inni trzygwiazdkowi kucharze wychodzili przez zamknięcie albo gruntowną zmianę restauracji | **NPR** | pewne; lektor mówi tylko o zamknięciu |
| Styczeń 2018: Michelin się zgadza, bo „trudno mieć w przewodniku restaurację, która nie chce w nim być” | **[Euronews](https://www.euronews.com/2018/01/30/michelin-accepts-french-chef-giving-up-stars-for-first-time)** | pewne |
| Styczeń 2019: restauracja wraca z dwiema gwiazdkami, Bras jest zaskoczony: „This contradictory decision has left us with doubts” | **[Aveyron.com](https://aveyron.com/saveurs-aveyron/chefs-aveyronnais/sebastien-bras-etonne-de-se-retrouver-dans-le-michelin-2019)**, **Taipei Times/AFP**, **[Restaurant Online](https://restaurantonline.co.uk/Article/2019/01/22/Michelin-Guide-France-restaurants-Sebastien-Bras)** | pewne |
| Między wyjściem a powrotem zmienił się szef przewodnika: od września 2018 r. kieruje nim Gwendal Poullennec | [Michelin](https://guide.michelin.com/en/article/news-and-views/gwendal-poullennec-international-director-michelin-guides), **[Le Temps](https://www.letemps.ch/gastronomie-vin/une-main-fer-un-guide-velours)** | pewne; że to dlatego Bras wrócił, to nasz domysł i lektor tego nie mówi |
| **Payoff:** „Un chef de cuisine ne peut pas rendre ses étoiles, elles ne lui appartiennent pas” (kucharz nie może oddać gwiazdek, one do niego nie należą) | **Le Temps**, 2019; Poullennec, w akapicie o rodzinie Bras i innych kucharzach | pewne |
| Dzisiejsze definicje: „worth a stop”, „worth a detour”, „worth a special journey”. Druga i trzecia gwiazdka od 1931 r., kryteria ogłoszone w 1936 r. | **[FAQ Michelina](https://guide.michelin.com/en/faq-frequently-asked-questions)** (z wyszukiwarki), **[National Geographic](https://www.nationalgeographic.com/travel/article/whats-the-story-behind-the-michelin-stars-after-100-years-longest-cheapest-stars)**, **[Michelin](https://guide.michelin.com/vn/en/article/features/about-michelin-guide)** (rok) | pewne |
| 1900 r.: 2897 zgłoszonych aut i 35 000 darmowych przewodników, czyli 12 na auto (nasz rachunek) | **[L'Argus](https://www.largus.fr/actualite-automobile/la-saga-du-guide-michelin-3690383.html)**, **[Michelin](https://guide.michelin.com/fr/fr/article/features/le-guide-michelin-une-longue-histoire)** (nakład) | pewne |
| Przewodniki podpierały stół w warsztacie | **Michelin**: „l'histoire raconte” | legenda; lektor: „the story goes” |
| Od 1920 r. przewodnik kosztuje 7 franków | **Michelin**, **L'Argus** | pewne |
| Pierwsze wydania żyły częściowo z reklam; płatny przewodnik ukazał się już bez nich | **Michelin** (obie strony), **[Le Blog Auto](https://leblogauto.com/2020/07/record-mondial-guide-michelin-de-1900.html)**, **Moniteur Automobile** | pewne; Herodote.net podaje 1908 r., więc lektor nie mówi, kiedy to było |
| Niesprzedane wydanie z 1920 r. rozdane uczniom | L'Argus, Le Blog Auto, Le Tribunal du Net, tchac.co i [dawna kopia francuskiej Wikipedii](https://fr-academic.com/dic.nsf/frwiki/740692) | **wycięte**: niemal te same słowa, więc to jedno źródło, nie pięć |
| Szef przewodnika zaczynał w firmie od sprzedaży opon dealerom | **Le Temps** | pewne, jedno źródło po rozmowie z nim |
| Inspektor je średnio 300 razy w roku; dawniej zostawiał czasem wizytówkę, „we're not ghosts”; była inspektorka: trzy tygodnie w miesiącu w trasie | **Inquirer/NYT** | pewne; relacje inspektorów pracujących w USA |
| Inspektorzy sami płacą za każdy posiłek | [Michelin](https://guide.michelin.com/en/article/features/everything-you-want-to-know-about-the-michelin-guide-inspectors), [Forbes](https://www.forbes.com/sites/michaelgoldstein/2024/09/28/what-is-the-michelin-guide-restaurant-star-rating-system/) | pewne na dziś; że płacili od początku, źródła nie mówią, więc lektor: „inspectors still pay” |
| Pięć miast w Teksasie zapłaciło po 270 000 dol. za trzy lata, w umowie za 2,7 mln; stan dołożył drugie tyle | **[San Antonio Current](https://www.sacurrent.com/food-drink/visit-san-antonio-paying-270000-for-citys-restaurants-to-appear-in-michelin-guide-texas-35244241/)**, **Inquirer/NYT** | pewne; płacą za pracę inspektorów, nie za gwiazdki. Umowa skończyła się w 2026 r., rozmowy o nowej trwają |
| Tego samego dnia Auberge de l'Ill w Alzacji straciła trzecią gwiazdkę po 51 latach | **Taipei Times/AFP**, **Restaurant Online** | pewne |
| Bras odebrał powrót jako przekaz, że „restauracja nie ma wyboru, musi żyć pod presją” | **Restaurant Online** za Centre Presse Aveyron | pewne; to jego odczytanie, nie słowa przewodnika |
| Popisowa sałatka rodziny (gargouillou) ma 50–60 składników i codziennie jest inna | **NPR** | pewne |
| 1926 r.: pierwsze gwiazdki dla 46 restauracji | **National Geographic** | pewne |
| Były inspektor: „Our neighbors never knew what I did” | **[Inquirer za „New York Timesem”](https://www.inquirer.com/food/restaurants/how-michelin-rates-restaurants-few-inspectors-20261219.html)**, grudzień 2026 | pewne |
| W 2011 r. przewodnik tracił ponad 15 mln euro rocznie, a szefowie firmy widzieli w nim narzędzie marketingu marki („It was brand marketing”) | **[Tyrepress za „Financial Timesem”](https://tyrepress.com/2011/07/guides-costing-michelin-15-million-euros-a-year)** | z drugiej ręki; tylko czas przeszły |
| Wszystkie 13 przewodników uruchomionych w Ameryce Północnej od 2019 r. opłaciły m.in. organizacje turystyczne | **Inquirer/NYT** | pewne; Michelin mówi, że wydaje przewodnik tylko tam, gdzie warto |
| „A service for the end user, not for the industry” | **Inquirer/NYT**, 2026 (Poullennec) | pewne |
| W wydaniu 2026 (10.03.2026) Le Suquet spadło z dwóch gwiazdek do jednej | **[Radio Totem](https://www.radiototem.net/le-restaurant-bras-perd-une-etoile-au-guide-michelin)**, **[Yahoo](https://fr.news.yahoo.com/s%C3%A9bastien-bras-perd-%C3%A9toile-michelin-190617699.html)**, **[Relais & Châteaux](https://www.relaischateaux.com/fr/restaurant/bras/)**, **[Gilles Pudlowski](https://www.gillespudlowski.com/421381/actualites/michelin-2026-les-suppressions-detoiles)** | pewne, ale **do sprawdzenia tuż przed nagraniem**: wydanie 2027 może to zmienić |

- **Fakty do obrazu:** benzynę ok. 1900 r. kupowało się w blaszankach [u kupca](https://www.caradisiac.com/Le-temps-ou-on-faisait-le-plein-a-l-epicerie-51006.htm)
  albo [w aptece](https://www.lequotidiendupharmacien.fr/le-mag/histoire-de-la-pharmacie/quand-les-automobilistes-faisaient-leur-plein-la-pharmacie), więc w 14
  nie ma dystrybutora. Le Suquet działa [od kwietnia do listopada](https://www.tourisme-occitanie.com/fr/fiche/restauration/restaurant-le-suquet-maison-sebastien-bras-laguiole_TFO12119-RES-20101011171540546/),
  więc styczniowe sceny są bez gości. Znam to z wyszukiwarki.
- **Sporne daty, których lektor nie podaje:** zniknięcie reklam (1908 albo 1920), pierwsi inspektorzy (lata 20. albo 1933).
- **Rodzaje źródeł:** wypowiedzi Brasa i Poullenneca, prasa, historia firmy na jej stronie, blog krytyka. Brakuje książki.
- **Poza Wikipedią:** w haku 500 talerzy dziennie, w payoffie słowa Poullenneca i jego początki przy oponach z „Le Temps” (angielskie hasło przejrzane tylko częściowo).
- **Inscenizacja wymyślona przez nas:** odcinanie gwiazdek z nitek, opony w każdej scenie, goście zasłonięci kartami dań. Bras i Poullennec
  mówią tylko to, co jest w źródłach.

## 3. Oś i opakowanie

Struktura 8:15 reżysera z 22.12.2026. Kwestie i ujęcia: [scenariusz szkicu A](szkice/a/SCENARIUSZ.md).

| Czas | Część | Co się dzieje | Łącznik |
|---|---|---|---|
| 0:00–0:37 | Hak | sekcja 4 | |
| 0:37–1:40 | 1900: za mało zużytej gumy | Prawie nie ma aut, więc bracia dają kierowcom powód, żeby jechać dalej. Wejście Brasa: tej książki nie umie się pozbyć. | dlatego |
| 1:40–2:59 | Maszyna zaufania | Cena zamiast reklam (*próba 1*), jeden klient do zadowolenia i sędzia, który sam płaci za obiad. Skala gwiazdek mierzona jazdą. | dlatego |
| 2:59–4:15 | Pułapka doskonałości | Bras, presja, prośba z września 2017, cztery miesiące ciszy, wolność. | ale |
| **4:09** | **Punkt obietnicy i mid-roll** | „There was just one problem: the guide comes out every year.” Potem 2,5 s ciszy. | ale |
| 4:15–5:29 | The permission lasted one year | Powrót z dwiema gwiazdkami; nie ma się z kim spierać. Pytanie-most: kto płacił za te wszystkie obiady? | ale |
| 5:29–6:48 | Miasta jako nowi klienci | Straty z 2011 r. (*próba 2*), potem płacą miasta (*próba 3*). Kucharz jest towarem na mapie. | dlatego |
| 6:48–7:37 | Człowiek od opon | Gwiazdki nie należą do kucharza; mówi to były sprzedawca opon. 3 → 0 → 2 → 1, góra i mapa. | dlatego |
| 7:37–8:12 | Payoff | Gwiazdki to wskazówki dojazdu, światło wyłuskuje opony, teza. Potem auto pod górę i kłaniające się opony, bez lektora. | dlatego |

- **Teza** (7:49): „The star is the best tire ad ever made, and it never mentions a tire.” „The star”, nie „it”, bo sam przewodnik z 1900 r. uczył
  zmieniać opony i film o tym mówi.
- **Ryzyko:** skala mierzona jazdą pada już w 2:36–2:59, więc puenta „driving directions” jest częściowo zapowiedziana. Na koniec zostaje
  odsłonięcie opon.

**Rok 2018 to paliwo** (reżyser 22.12.2026): Michelin naprawdę go wypuścił, a po zmianie dyrektora cofnął zgodę, więc kucharz jest zdany na łaskę
firmy. Film mówi to wprost. Że to nowy dyrektor zdecydował o powrocie, pozostaje domysłem: lektor podaje tylko kolejność zdarzeń.

| Para | Tytuł EN | Miniatura | Co z pierwszej minuty obiecuje |
|---|---|---|---|
| **1 (wybór reżysera)** | He Quit the Michelin Guide. It Put Him Back. | kucharz uwięziony w oponie, ręka z gwiazdką, „AGAIN?!” | odejście i powrót |
| 2 (propozycja) | Why Can't a Chef Say No to a Tire Company? | kucharz odcina gwiazdkę, a jej nitka prowadzi do opony | pytanie z 0:30 |
| 3 (propozycja) | The World's Most Feared Food Critic Sells Tires | opona przy nakrytym stoliku, kucharz podaje jej talerz | strach przed oceną |

Żadnego z trzech brzmień nie znalazłem na YouTube (zwykła wyszukiwarka, 22.12.2026). „Most feared” to opinia, nie fakt.

**Miniatura 1, układ pod telefon:**

- Kucharz do pasa, trochę na lewo od środka, ok. 60 % wysokości kadru; twarz zmyślona, nie Brasa.
- Ręka wchodzi z prawego górnego rogu i **nie dotyka czapki**: między gwiazdką a czapką zostaje widoczny pas nieba.
- „AGAIN?!” po lewej u góry, po przeciwnej stronie niż ręka. Prawy dolny róg pusty (czas filmu).
- Jedna gwiazdka, jedna tabliczka, tło ochrowe bez szczegółów.
- **Próg:** w 320 × 180 ręka, czapka i napis to trzy osobne plamy. Jeśli nie, najpierw znika czapka, a gwiazdka idzie prosto na czoło.

## 4. Hak i pierwsze 3 minuty

Brzmienie zatwierdzone 22.12.2026, wspólne dla trzech szkiców. Czasy policzone z tempa lektora; prawdziwe da dopiero nagranie.

| Czas | Kwestia EN | Obraz |
|---|---|---|
| 0:00 | This chef has three stars, the highest honor a restaurant can get. | kucharz dźwiga trzy wielkie gwiazdy na nitkach; siedzi na oponie jak na taborecie |
| 0:05 | But he's asking a tire company to take them back. | odcina nitki nożem i pakuje gwiazdy do koperty (**pierwszy konflikt**) |
| 0:09 | Because any of today's five hundred plates could be the one its inspectors judge. | sala pełna gości, wszyscy naraz zasłaniają twarze kartami dań |
| 0:15 | So they let him out. | cisza; pierwszy spokojny oddech |
| 0:18 | But a year later he's back in the book, with two stars he didn't want. | dwie gwiazdy spadają na blat, trzecia nitka zwisa pusta |
| 0:24 | Other chefs got out by closing their restaurants. He just wanted to keep cooking. | obok zatrzaskują się żaluzje kolejnych restauracji; on dalej miesza w garnku |
| 0:30 | So why can't a chef say no to a company that sells tires? | zamyka drzwi na klucz, a gwiazda wsuwa się szparą pod nimi |

- Pierwszy konflikt: 0:05 · pytanie makro: 0:30–0:37 · do 3:00 bez Brasa najwyżej 45 s.
- Ujęcia 01–32 z akcją na konkretnych słowach, cięciami i dźwiękiem: [PIERWSZE_3_MINUTY.md](PIERWSZE_3_MINUTY.md). Akcja jest w 23 z 32 ujęć,
  najdłużej bez akcji 20 s, 8 miejsc w pierwszej minucie i 15 w trzech minutach. Kontrola pilnuje, żeby ostatnie zdarzenie wypadało co najmniej
  0,7 s przed cięciem.
- Powrót w 0:18 zdradza już tytuł, więc nie jest grany jako niespodzianka. Nowe dla widza są 500 talerzy (0:09) i zamykanie restauracji
  (0:24).
- Bras dostaje imię dopiero w 0:37.

## 5. Scenografia

Pełny plan: [PLAN_MIEJSC.md](PLAN_MIEJSC.md), 29 miejsc w 71 odsłonach (to samo miejsce w innym świetle, układzie albo porze roku). Plenery to 31 %
ujęć, a w każdych 2 minutach gra co najmniej 10 różnych miejsc. Skrót najczęstszych scenerii:

| Sceneria | Podejście 1 | Podejście 2 | Podejście 3 |
|---|---|---|---|
| Kuchnia Brasa | pełny serwis, stal i miedź (01, 75) | styczeń 2019, chłodny błękit, garnki do góry dnem (05, 48) | lato 2018, otwarte okno (45) |
| Płaskowyż Aubrac | świt we mgle (04) | zachód w ochrze (08) | styczeń 2018, sama biel (44) |
| Droga | kredowy trakt, 1900 (09, 10, 14, 15) | rozstaje z drogowskazami (29–31, 80) | serpentyna w światłach auta (83) |
| Sala jadalna | wszyscy za kartami dań (03) | jeden stolik w stożku światła (26) | styczeń, krzesła na stolikach (51) |

Plan robi `python3 docs/filmy/michelin/plan.py`: bierze kwestie i czasy ze szkicu A i nie przepuszcza podobnych barw na cięciu, powtórzonej odsłony
ani słowa, którego nie ma w kwestii.

## 6–8. Produkcja, kontrole, publikacja

- Szkic A: `python3 docs/filmy/michelin/szkice/buduj_szkice.py` (tempo, decyzje reżysera, powtórzenia z innych filmów) i
  `python3 scripts/kontrola_retencji.py docs/filmy/michelin/szkice/a`.
- **Próg 8:00.** Reklamy w środku filmu są dostępne od 8 minut i tylko w filmach zarabiających ([opis zasady](https://vidiq.com/blog/post/youtube-8-minute-mid-roll-ads/)).
  Przy tempie ze szkicu (2,64 słowa/s) film ma 8:12, przy tempie NVIDII 7:57, przy tempie „Pierwszego cesarza” 7:38.
- **Gdy po nagraniu film ma mniej niż 8:02** (reżyser 22.12.2026), czyli od ok. 2,70 słowa/s:
  1. Nagranie bez przyspieszania (`TEATR_TEMPO=0.97 PAUZY_SKALA=1.0`). Klon czytał tak 2,64 słowa/s, dokładnie tyle, ile zakłada szkic
     (Podręcznik → Lektor, zasada 8, „Imam / Diuna”); NVIDIA wyszła szybsza, bo była przyspieszona o 8 %.
  2. Środkowe pauzy: 49 i 80 mają po dwa zdania, więc cisza rośnie **między nimi**. Pauzy po 49, 52 i 80 mają już 2,5 s, czyli limit celowej
     ciszy (Retencja), a wszystkie pięć celowych cisz jest zajęte.
  3. Dopiero na końcu dłuższe 83, najwyżej do 9,5 s.
- Długość sprawdzić zaraz po nagraniu (`output/michelin/dlugosc.py`). Ujęcia i dźwięki stoją na słowach lektora, więc przesuwają się same.
- **Wymowa:** „Bras” z „s” na końcu, jak „brass” (tak w Aveyron, [fr.wikipedia](https://fr.wikipedia.org/wiki/Michel_Bras)). „Michelin”, „Sébastien”
  i „André” w zwykłej pisowni.
- Cel 4:00 wymaga przy 8:12 średnio 49 % obejrzenia.

## 9. Prognoza w ciemno

- […] przed publikacją

## 10. Wyniki

- […]
