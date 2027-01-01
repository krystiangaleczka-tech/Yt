# Karta filmu: kraj, który nie istnieje (Poyais, 1822)

Lektor EN · 16:9 · narracja 3:44, z gagami ok. 3:50 (reżyser prosił o ok. 3:30) · gałąź `claude/nifty-keller-dhal80` · scenariusz: `SCENARIUSZ.md` · ujęcia: `output/kraj-1822/`

## Decyzje reżysera

- 31.12.2026, bohater: „Bierzemy ostra karykatura”, powieki dwa razy „minimalnie w dół”, potem „Zatwierdzam”.
- 31.12.2026, temat: „robimy film o kraju, który nie istnieje”.
- 31.12.2026, scenariusz ostateczny i ujęcie 1: „Zatwierdzam scenariusz i ujęcie, rób kolejne ujęcia”.
- 31.12.2026, ręce: „nigdy nie wygina ręki do środka” (Wytyczne 1.28); poprawione we wszystkich ujęciach, także w ujęciu 1.
- 31.12.2026, ruch: „za zbyt stateczny, skopiuj styl animacji całego filmu” (nagranie wzoru). Ujęcia 2–9 rozpisane od nowa, w zatwierdzonym ujęciu 1 zmieniona sama kamera (Wytyczne 1.42).
- 31.12.2026, kamera i mechanika: „Uspokój o 10% i sprawdź, jak w tym filmie, co wysłałem, są łączone i tworzone ujęcie po ujęciu… by przenieść mechanikę… do każdego filmu”. Kamera spokojniejsza o 10 % (`ruch.SPOKOJ`), rozdział Podręcznika „Mechanika filmu”, dla tego filmu `MECHANIKA.md`.
- 31.12.2026, ujęcia 1–9: „Zatwierdzam ujęcia 1–9, ale popraw: w 22 s zniknął Chris (główny bohater), zrób, żeby uciekł (wybiegł za kadr), rób kolejne ujęcia”. Bohater ma imię **Chris**; w ujęciu 3 wybiega w lewo za kadr (Wytyczne 1.2).
- 1.01.2027, cały film: „Tak, dorysuj te 10 ujęć i skróć długie sceny” z wklejoną oceną scena po scenie (za dużo smugi, za dużo kartek, za długie walizki, zbyt dosłowna reklama). Film ma teraz 46 ujęć, 3:54.
- 1.01.2027, kamera: „te 5% ruchów kamery zamień na zbliżenia powolne po prostu” (Wytyczne 1.42).
- 1.01.2027, muzyka: „musimy zrobić bardzo dobrą muzykę, taką filmową”, „może być muzyka w kodzie, a szczerze musi być”. Partytura w `output/kraj-1822/muzyka.py`, spis próbek z licencją: `MUZYKA.md`.
- 1.01.2027, kamera i dźwięk: „zmień ten dźwięk tego owada”, „od początku filmu coś kamera laguje”, „owady… za każdym razem mają mieć inny dźwięk bzyczenia, żeby nie nudziło widza, no i inne rzeczy też”, „za mało jest oddaleń kamery albo w ogóle ich nie ma”. Kamera gładka, oddaleń tyle co zbliżeń (Wytyczne 1.42); wszystkie efekty z nagrań CC0 (`SPIS_DZWIEKOW.md`).
- 1.01.2027, druga ocena scena po scenie (wklejona przez reżysera, 9/10): mniej latających kartek w „glupcy”, krótszy koniec „ofiary”. Film ma 3:53,9.
- 1.01.2027, trzecia ocena (wklejona przez reżysera, całość 9/10): „jedyny realny zgrzyt” to przejście z plaży na mapę w 2:37. Jedna fala zakrywa cięcie, fale i statki stoją od razu na swoim miejscu, odjazd bez smugi.
- 1.01.2027, czwarta ocena (wklejona przez reżysera): obraz 9,5/10 bez uwag, „wizualnie jest gotowa do publikacji po podłożeniu lektora”.
- 1.01.2027, ocena muzyki (wklejona przez reżysera): początek i Paryż brzmią „jak darmowa biblioteka ze stocka”, środek (1:39–2:56) „o klasę wyżej” i zostaje. Początek i koniec napisane od nowa na skład kameralny, komiksowe odgłosy wycięte (`MUZYKA.md`).
- Czeka: nowa muzyka i odgłosy.

## Etapy

- [x] 1. Pomysł i badanie: „idziemy”
- [x] 2. Scenariusz: zatwierdzony; kontrola retencji 0 błędów, 1 uwaga (przerwy głosu średnio 0,78 s przy celu 0,75 s)
- [x] 3–4. Plan miejsc (niżej)
- [x] 5a. Rozpiska (`ujecia/dane.py`) i księga świata (`ujecia/ksiega.py`), kontrola ciągłości: 0 błędów wagi 3 i 2
- [ ] 5b. Rysunek miejscami: całość w 46 ujęciach narysowana (z ujęć 1–9, zatwierdzonych 31.12, zmienione kamera i podział), czeka na reżysera
- [ ] 6. Muzyka skomponowana (próbka czeka na zgodę); efekty z nagrań CC0 (próbka czeka na zgodę); lektor: do zrobienia · 7. Kontrole i Studio · 8. Poprawki, render (reżyser), publikacja

## Idea i oś

- **Idea:** małe kłamstwa ludzie sprawdzają, ale za wielkie płacą. Pierwsze zdanie: „People check the small lies. The big ones, they pay for.”
- **Oczami kogo:** „ty” w skórze oszusta aż do nabrzeża. Tam „ty” byś przestał, a prawdziwy MacGregor nie przestał (47 % filmu). Dalej „he”.
- **Motyw obrazu:** dziura w mapie. Ujęcie 1 (widok z Londynu), brzeg (ta sama dziura widziana z dżungli), statki, klamra (dziura w reklamie w telefonie).
- **Granica tonu:** od „brzeg” do „flota” bez gagów.

## Plan miejsc

| Miejsce | Paleta | Rekwizyt główny | Ujęcia |
|---|---|---|---|
| Stoisko w Londynie, zmierzch | fiolet, krem, czerwień | mapa z dziurą | zap_idea, drozej, schody, mieszkac, odpowiedz, rzad, dziura |
| Kanapa i mokry bruk | granat, żółte okna | kanapa jak książka pop-up | budzisz, kanapa, klamra |
| Drzwi i sala banku | butelkowa zieleń, złoto | ostatnie wolne krzesło | glupcy, bank |
| Wybrzeże Moskitów, dzień | zieleń, ochra | dokument z wielką pieczęcią | krol, dzungla |
| Książka pop-up i drukarnia | sepia, czerwony | przewodnik, banknoty, order szewca | przewodnik, plan, opera, szewc, prasa, ambasada |
| Mapa Ameryki | błękit, krem | flaga na taśmie | polowa, flota, stawka, pytanie |
| Nabrzeże, świt | stal, blady róż | waga, kapelusz z piórami | zamiana, stol, zloto, macgregor, rekawiczka, kapelusz |
| Brzeg i obóz w deszczu | ciemna zieleń, szarość | rozmokłe banknoty, puste walizki | brzeg, czekaja, namiot, swiece, prawda, ofiary |
| Londyn po powrocie | szarość, atrament | oświadczenie sześciorga | bronia, podpisy, portret, wstyd |
| Paryż | biel, błękit, złoto | globus i pieczątka NON | powoz, paryz, urzednik, globus, pieczatka |
| Katedra w Caracas | biel, złote słońce | generalski kapelusz | pogrzeb |

## Fakty

Tabela „lektor mówi / źródła mówią” jest w `SCENARIUSZ.md`. Do zrobienia przed nagraniem: drugie źródło spoza Wikipedii dla haka i puenty (Oryginalność 3).
