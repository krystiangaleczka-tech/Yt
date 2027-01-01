# Dziennik pracy i recenzje: „Kraj, którego nie ma”

Studio nie działa w tej sesji, więc wpis i recenzja są w pliku; do przeniesienia do Continuity Editor.

## 31.12.2026 — ujęcia 1–9 (hak i rozdział 1)

**Co:** rozpiska całego filmu (28 ujęć), księga świata, obsada (11 lalek i bohater), osiem nowych ujęć z ruchem i dźwiękiem
roboczym, poprawka rąk w całej obsadzie i w zatwierdzonym ujęciu 1.

**Dlaczego:** reżyser zatwierdził scenariusz i ujęcie 1 („rób kolejne ujęcia”), a potem na planszy obsady narysował, jak mają
wisieć ręce („nigdy nie wygina ręki do środka”, „wpisz gdzieś w wytycznych”).

**Co zmieniło się po uwadze o rękach:**
- stronę zgięcia łokcia liczy rig (`wspolne.reka_ik`), ujęcia podają tylko punkt dłoni;
- ręce w spoczynku opuszczone niżej, łokcie na zewnątrz;
- w ujęciu 1 zmieniło się tylko: lewa ręka za ladą, łokieć na zewnątrz, i dłoń przy szarpnięciu sznurka 72 jednostki dalej;
- mapa (ujęcie 2) i makieta katedry (ujęcie 8): koniec z przedramieniem oderwanym od barku.

**Pliki:** `docs/filmy/kraj-1822/ujecia/`, `output/kraj-1822/` (`u_*.py`, `wspolne.py`, `ludzie.py`, `rzeczy.py`, `dzwieki.py`,
`film.py`, `kontrola_rak.py`, `kontrola_ruchu.py`), `docs/WYTYCZNE_UJEC.md` 1.28 i 3, `docs/podrecznik/04_ANIMACJA_KODEM.md`.

### Wynik kontroli
| Kontrola | Wynik |
|---|---|
| Łokcie (`kontrola_rak.py`, wszystkie 1828 klatek) | 0 błędów; celowy błąd wykryty (`--dowod`) |
| Ruch i dźwięk klipów (`kontrola_ruchu.py`) | 0 błędów w 9 klipach: pierwsza zmiana najpóźniej 0,17 s, najdłuższy bezruch 0,96 s; razem 76,2 s, głośność −18,7 LUFS |
| Retencja (`scripts/kontrola_retencji.py` na rozpisce) | 0 błędów, 1 uwaga: przerwy głosu średnio 1,15 s przy celu 0,75 s |
| Ciągłość (`ujecia/kontrola_ksiegi.py`) | waga 3 / 2 / 1: 0 / 0 / 4 |

### Recenzja (status: robocza, czeka na reżysera)

| Punkt | Wynik |
|---|---|
| Scenariusz | ujęcia 1–9 pokazują to, co mówią kwestie 1–9 |
| Chronologia | kanapa dziś → Londyn 1822 → zapowiedź (październik, wiosna) → powrót do początku: bank, wybrzeże, drukarnia |
| Tempo | 4,3–11,0 s na ujęcie; średnio 8,5 s, czyli więcej niż zalecane 5–6,5 s |
| Narracja | lektora jeszcze nie ma; czasy policzone z liczby słów (2,6 słowa/s) |
| Ciągłość | bez błędów wagi 3 i 2; cztery uwagi wagi 1: lektor mówi w każdym ujęciu |
| Kadr | arkusze wszystkich ujęć i osiem par cięć obejrzane, uwagi poprawione |

### Otwarte
- **Dźwięk jest roboczy:** liczony w kodzie. Podręcznik („Dźwięk”) wymaga od tego filmu gotowych plików z paczki; paczkę wskazuje reżyser.
- Hak i zakończenie potrzebują drugiego źródła poza Wikipedią, zanim nagramy lektora. Flaga i jednorożce w godle też nie są potwierdzone.
- Przerwy głosu średnio 1,15 s przy celu 0,75 s (uwaga, nie błąd): to miejsce na gagi.

## 31.12.2026 — ujęcia 1–9 w nowym języku ruchu

**Co:** ujęcia 2–9 rozpisane i narysowane od nowa, w ujęciu 1 zmieniona sama kamera; zestaw ruchu `ruch.py`; zasada 1.42 w wytycznych.

**Dlaczego:** reżyser przysłał nagranie wzoru: „chcę, aby nasz był w podobny sposób utworzony, bo jest za zbyt stateczny, skopiuj styl
animacji całego filmu”. Wzór przejrzany w całości (290 s, 2,5 klatki/s) i zmierzony. Bierzemy język ruchu, nie treść ani rysunki.

**Co się zmieniło w grze:**
- bohater ma nogi z kolanami: chodzi, biega, hamuje, skacze, spada, robi salto;
- w każdym ujęciu nowa sytuacja co 1–3 s zamiast co ok. 7 s;
- kamera stoi, a potem przeskakuje w 0,2–0,35 s ze smugą; powolny najazd został tylko w puentach;
- zmiana miejsca jest akcją (salon otwiera się jak książka, lot przez chmury, wejście przez dziurę w mapie, obligacja zmienia się w statek);
- scenariusz i czasy ujęć bez zmian.

**Zdjęte po kontroli własnej:** order na linie nad szyją szewca (księga świata D4), napisy MY COUNTRY i COBBLER ucięte krawędzią, głowy ucięte
w skokach, kamera płynąca przez połowę czasu.

**Pliki:** `output/kraj-1822/` (`ruch.py`, `u_*.py`, `ujecie_01.py`, `film.py`, `kontrola_rak.py`), `docs/WYTYCZNE_UJEC.md` 1.42, 3 i 6,
`docs/podrecznik/04_ANIMACJA_KODEM.md`, `ujecia/dane.py` (opisy 2–9), `ujecia/ksiega.py` (D5, D6).

### Wynik kontroli
| Kontrola | Wynik |
|---|---|
| Łokcie (`kontrola_rak.py`) | 0 błędów w dziewięciu ujęciach i w 575 gotowych pozach |
| Ruch i dźwięk klipów (`kontrola_ruchu.py`) | 0 błędów w 9 klipach: pierwsza zmiana najpóźniej 0,12 s, najdłuższy bezruch 0,33 s; razem 76,2 s |
| Porównanie z wzorem, ten sam odcinek 0–76 s | zmienione piksele na 1/12 s średnio 20,5 % (wzór 17,2 %, przed zmianą 11,2 %); ruch kamery przez 44 % czasu mierzony z obrazu, 38 % liczony z drogi kamery w kodzie (wzór 20 % z obrazu, przed zmianą 28 %), czyli kamera jest żywsza niż we wzorze |
| Retencja | 0 błędów, 1 uwaga: przerwy głosu średnio 1,15 s przy celu 0,75 s |
| Ciągłość | waga 3 / 2 / 1: 0 / 0 / 4 |

### Recenzja (status: robocza, czeka na reżysera)

| Punkt | Wynik |
|---|---|
| Scenariusz | bez zmian; akcje trafiają w słowa kwestii (czasy policzone z liczby słów, 2,6 słowa/s) |
| Tempo | sytuacje zmieniają się wewnątrz ujęć, więc długość ujęcia (średnio 8,5 s) nie znaczy już bezruchu |
| Kadr | arkusze wszystkich ujęć i pary cięć obejrzane, uwagi poprawione |
| Ton | gagi tylko do „szewc”; od „brzeg” do „flota” zostaje spokój |

### Otwarte
- Do decyzji reżysera: nowa kamera w zatwierdzonym ujęciu 1. Poprzednia wersja jest w commicie `ef64118`.
- Bez zmian: dźwięk roboczy, paczka dźwięków od reżysera, drugie źródło spoza Wikipedii dla haka i puenty, lektor.

## 31.12.2026 — kamera spokojniejsza o 10 %, mechanika filmu z wzoru

**Co:** uspokojona kamera w ujęciach 1–9; rozbiór wzoru na 49 ujęć i 48 łączeń; nowy rozdział Podręcznika „Mechanika filmu: od zdania do ujęcia
i łączenia” z szablonem dla każdego filmu; `MECHANIKA.md` tego filmu; trzy poprawki w ujęciach 4, 7 i 8.

**Dlaczego:** reżyser: „Uspokój o 10% i sprawdź, jak w tym filmie, co wysłałem, są łączone i tworzone ujęcie po ujęciu, co na nich jest, by przenieść
mechanikę tworzenia ich według scenariusza, który jest, i samego scenariusza do każdego filmu”.

**Kamera** (`ruch.SPOKOJ = 0.9`, jedno miejsce dla wszystkich ujęć): krótsze przeskoki, mniejsze najazdy, słabsze wstrząsy, drobne ruchy zostają w miejscu.

**Poprawki z kontroli par** (ostatnia klatka ujęcia i pierwsza następnego):
- ujęcie 7: dokument ma podpis i czerwoną pieczęć, tak jak zostawiło go ujęcie 6; komary dziurawią też pieczęć;
- 3 → 4: mgła rozsuwa się i odsłania mapę;
- 7 → 8: komar leci z nosa przodem i spada na niego przewodnik;
- ujęcie 2: przy wlocie przez mapę zniknął pusty ciemny pas pod sceną.

**Sprostowanie:** poprzedni wpis mówi, że wzór został przejrzany w całości. Nagranie obejmuje pierwsze 4:49 z 15:53 filmu, a tekst lektora znamy tylko do
0:47. Zakończenia wzoru nie znamy.

**Pliki:** `docs/podrecznik/17_MECHANIKA_FILMU.md`, `docs/podrecznik/szablony/mechanika_filmu.md`, `studio_core/handbook.py`, odsyłacze w `CLAUDE.md`,
Metodzie, Retencji, karcie filmu i Wytycznych 1.42; `docs/filmy/kraj-1822/` (`MECHANIKA.md`, `ujecia/`); `output/kraj-1822/` (`ruch.py`, `u_*.py`, `ujecie_01.py`).

### Wynik kontroli
| Kontrola | Wynik |
|---|---|
| Kamera, liczona z kodu | droga 12,6 → 11,2 szerokości kadru (−11 %), najazdy −11 %, czas w ruchu 38,5 → 35,6 % |
| Kamera, mierzona z obrazu | czas w ruchu 44 → 42 % (wzór 20 %) |
| Zmienione piksele na 1/12 s | 20,5 → 19,8 % (wzór 17,2 %) |
| Łokcie (`kontrola_rak.py`) | 0 błędów w dziewięciu ujęciach i w 575 gotowych pozach |
| Ruch i dźwięk klipów (`kontrola_ruchu.py`) | 0 błędów w 9 klipach: pierwsza zmiana najpóźniej 0,12 s, najdłuższy bezruch 0,33 s; razem 76,2 s |
| Retencja | 0 błędów, 1 uwaga: przerwy głosu średnio 1,15 s przy celu 0,75 s |
| Ciągłość | waga 3 / 2 / 1: 0 / 0 / 4 |
| Łączenia 1–9 bez przenośnika | 3 → 1 z 8 |
| Testy Podręcznika w Studio | 15 z 15 |

### Otwarte
- Do decyzji reżysera: ujęcia 1–9 ze spokojniejszą kamerą, potem rysowanie 10–28.
- Średnia długość ujęcia 8,4 s wobec 5,9 s we wzorze: dłuższe kwestie w ujęciach 10–28 mogą dostać dwa ujęcia (`MECHANIKA.md`, punkt 5).
- Bez zmian: dźwięk roboczy, paczka dźwięków od reżysera, drugie źródło spoza Wikipedii dla haka i puenty, lektor.

## 31.12.2026 — Chris wybiega za kadr, ujęcia 10–28

**Co:** poprawka w ujęciu 3 (22. sekunda filmu) i narysowane ujęcia 10–28, czyli cały film w wersji roboczej: 28 ujęć, bez lektora.

**Dlaczego:** reżyser: „Zatwierdzam ujęcia 1–9, ale popraw: w 22 s zniknął Chris (główny bohater), zrób, żeby uciekł (wybiegł za kadr), rób kolejne ujęcia”.

**Ujęcie 3:** kamera przejeżdżała na rodzinę, a bohatera w tym czasie po prostu przestawało być. Teraz pokazuje im drogę, robi wielkie oczy, bierze zamach
i wybiega w lewo za krawędź; za nim zostaje kurz. Reszta ujęcia bez zmian. Zasada dopisana do Wytycznych 1.2, wiersz w tabeli „Skąd te zasady”.

**Jak zbudowany jest film dalej:**
- 10–13 (działa za dobrze): dwie podwyżki, bójka o krzesło w banku, krzywa flaga na taśmie, rodzina na ladzie;
- 14–15 (nabrzeże): złoto za papier na wadze, MacGregor przejmuje kapelusz; Chris zostaje na nabrzeżu, a kamera odpływa;
- 16–20 (bez gagów): brzeg widziany przez dziurę w mapie, świece gasnące w deszczu, opera znikająca w zgięciu mapy, 25 walizek, z których po fali zostaje 7, okręt zawracający pięć statków;
- 21–24 (najdziwniejszy zwrot): oświadczenie sześciorga zasłania portret, banknot przy sercu, to samo stoisko po francusku, globus i NON;
- 25–28: lupy sprawdzają wszystko oprócz mapy, papierowa katedra pada i odsłania kamienną, bruk zamyka się jak książka, w reklamie odpada ten sam pałac.

**Przy okazji:** `film.py dokoncz <ujęcie>` dorysowuje tylko brakujące kawałki klipu (przydało się po braku pamięci w „prawda”); kartka „1839”
w „pogrzeb” to rok emerytury i obywatelstwa, bo lektor mówi o nich przed pogrzebem.

**Pliki:** `output/kraj-1822/` (`u_*.py`, `ludzie.py`, `tlum.py`, `ruch.py`, `film.py`, `kontrola_rak.py`), `docs/filmy/kraj-1822/` (`ujecia/dane.py`: opisy i ciągłość;
`ujecia/ksiega.py`: decyzje D8–D12; `MECHANIKA.md`, `KARTA.md`), `docs/WYTYCZNE_UJEC.md`. Zdania lektora bez zmian.

### Wynik kontroli
| Kontrola | Wynik |
|---|---|
| Łokcie (`kontrola_rak.py`) | 0 błędów w 28 ujęciach i w 2719 gotowych pozach |
| Ruch i dźwięk klipów (`kontrola_ruchu.py`) | 0 błędów w 28 klipach: pierwsza zmiana najpóźniej 0,50 s, najdłuższy bezruch 0,71 s (w „wstyd”, celowo); razem 3:55,9 |
| Pary cięć | obejrzane wszystkie 27; poprawione trzy: 12 → 13 (Chris tracił kapelusz między bankiem a nabrzeżem), 20 → 21 (statek), 26 → 27 (brakowało słońca) |
| Retencja | 0 błędów, 1 uwaga jak wcześniej: przerwy głosu średnio 1,15 s przy celu 0,75 s |
| Ciągłość | waga 3 / 2 / 1: 0 / 0 / 4 |

### Otwarte
- Do decyzji reżysera: ujęcie 3 po poprawce i ujęcia 10–28.
- Przed nagraniem: drugie źródło spoza Wikipedii dla haka i puenty; flaga i herb Poyais niepotwierdzone w drugim źródle.
- Bez zmian: dźwięk roboczy, paczka dźwięków od reżysera, lektor, wgranie do Studio.

## 1.01.2027 — 46 ujęć, spokojna kamera, muzyka na orkiestrę

**Co:** dziesięć nowych ujęć, długie kwestie podzielone, poprawki z listy reżysera, kamera na powolnych zbliżeniach i muzyka do całego filmu. Film ma 3:54,5. Zdania lektora bez zmian.

**Dlaczego:** reżyser: „Tak, dorysuj te 10 ujęć i skróć długie sceny… i musimy zrobić bardzo dobrą muzykę, taką filmową”; „może być muzyka w kodzie, a szczerze musi być”; „te 5% ruchów kamery zamień na zbliżenia powolne po prostu”.

**Lista z oceny i co z nią zrobione:**

| Uwaga | Zmiana |
|---|---|
| 0:05, za dużo smugi | spokojniejsze klucze kamery, smuga słabsza o połowę i tylko przy prawdziwym pędzie |
| 0:40, deszcz kartek zasłania kadr | 26 → 9 kartek, lecą obok drzwi, twarze odsłonięte |
| 2:30, walizki za długo | ujęcie krótsze o ok. 1,5 s, zaczyna się później |
| 3:22, szybkie rozmyte zbliżenia na lupy | trzy powolne najazdy, a żart o „kimś innym” ma własne ujęcie (`rzad`) |
| 3:42, „SALE −70 %” zbyt dosłowne | papierowa metka „1 ACRE $49” i przygaszony przycisk BUY |
| 5 % ruchów kamery | odczytane jako 98 szybkich szarpnięć, bo zajmowały ok. 5 % czasu filmu; wszystkie przechodzą przez `ruch.POWOLI` |

**Przy okazji:** w „rekawiczka” cała scena odbita, bo MacGregor stał po drugiej stronie kapelusza niż w następnym ujęciu; z efektów zdjęte niskie buczenia, które udawały muzykę; „czekaja” nie rysowało się
(dźwięk deszczu miał ujemną długość po skróceniu ujęcia).

**Muzyka:** 23 odcinki, 3308 nut, dwa tematy z tych samych nut. Opis, kolejność i licencja próbek: `MUZYKA.md`. Wykonawca nie słyszy, więc muzyka jest sprawdzona pomiarem, a nie uchem: **ocena brzmienia należy do reżysera**.

**Pliki:** `output/kraj-1822/` (`u_nowe.py`, `u_nowe2.py`, `muzyka.py`, `orkiestra.py`, `kontrola_muzyki.py`, `pobierz_probki.sh`, `film.py`, `ruch.py`, `u_*.py`, `ujecie_01.py`), `docs/filmy/kraj-1822/` (`ujecia/dane.py`,
`ujecia/ksiega.py`: D13–D17, `MUZYKA.md`, `MECHANIKA.md`, `KARTA.md`), `docs/WYTYCZNE_UJEC.md` (1.42, tabela), `docs/podrecznik/08_DZWIEK.md`.

### Wynik kontroli
| Kontrola | Wynik |
|---|---|
| Ruch i dźwięk klipów (`kontrola_ruchu.py`) | 0 błędów w 46 klipach; najdłuższy bezruch 0,71 s (w „wstyd”, celowo) |
| Łokcie | 0 błędów w ujęciach ze zmienionymi pozami; w pozostałych zmieniła się tylko kamera albo cięcie |
| Pary cięć z gotowego filmu | obejrzane wszystkie 45; poprawiona jedna (23 → 24, strona kapelusza) |
| Najszybszy ruch kamery na klatkę | 39 % → 9,6 % kadru (spadanie w „budzisz”); wejście przez drzwi banku to zmiana miejsca |
| Retencja | 0 błędów, 0 uwag; ujęcie średnio 5,1 s (było 8,4 s) |
| Ciągłość | waga 3 / 2 / 1: 0 / 0 / 5 |
| Strój próbek | 26 instrumentów zmierzonych; odchyłka zwykle do 20 centów, kotły skorygowane według pomiaru |
| Zgrzyty półtonowe dłuższe niż 0,2 s | 6: cztery zamierzone (mgła, rój, „wstyd”), dwa przejściowe |
| Muzyka a obraz | młotek, pieczątka NON, kapelusz, klaps i £200,000 w gotowym pliku 0–10 ms od zdarzenia |
| Głośność | muzyka −19 LUFS, z efektami −16,2 LUFS, szczyt −1,5 dB |

### Otwarte
- Do decyzji reżysera: 46 ujęć i próbka muzyki (nowy rodzaj dźwięku czeka na zgodę).
- Lektor: po nagraniu głosu muzyka schodzi o 8 dB pod kwestiami, a próg 16 dB trzeba zmierzyć.
- Bez zmian: efekty robocze, drugie źródło spoza Wikipedii dla haka i puenty, flaga i herb w drugim źródle, wgranie do Studio.

## 1.01.2027 — gładka kamera, oddalenia, efekty z prawdziwych nagrań

**Reżyser:** „W 29 zmień ten dźwięk tego owada, od początku filmu coś kamera laguje, nie wiem czemu, czy to przez tę zmianę? […] więcej dźwięków, bo jeśli mamy owady i one są np. 3/4 razy na cały film,
to one za każdym razem mają mieć inny dźwięk bzyczenia, żeby nie nudziło widza, no i inne rzeczy też”, a potem: „I według mnie za mało jest oddaleń kamery albo w ogóle ich nie ma”.

**Skąd zacinanie:** tak, z poprzedniej zmiany. Powolna kamera była wygładzana z 11 punktów, więc każdy ruch był schodkami (2127 zmian kierunku przyspieszenia w filmie), do tego drżenie po uderzeniach
i smuga, która raz była, a raz nie. Pojedyncze klatki wyglądały dobrze, dlatego poprzednia kontrola tego nie złapała.

**Co się zmieniło**

| Uwaga | Zmiana |
|---|---|
| kamera laguje | nowa droga kamery (`ruch.powoli`, `kam_tor`): gładki łuk liczony gęściej niż co klatkę, jedno miękkie skinienie zamiast drżenia, stała krótka smuga |
| za mało oddaleń | 17 ujęć ma nowe albo mocniejsze oddalenie; lista z tym, co odsłania: `MECHANIKA.md`, sekcja 6 |
| owad w 0:29 | zamiast jednego tonu z syntezy nagranie muchy przy mikrofonie, a dżungla z dziury to nagranie bagna |
| każdy owad inny | dziewięć wystąpień, dziewięć nagrań (komar, trzmiel, mucha, osa, pszczoły), a rój w dżungli to trzy kolejne |
| „i inne rzeczy też” | wszystkie efekty filmu są teraz z nagrań: kroki osobno po drewnie, bruku i piasku, papier, monety, stuknięcia, drzwi, młotek, pieczątka, pióro, dzwony, morze, deszcz. Doszły mewy, gwar ulicy, stara prasa drukarska, powóz, świerszcze, wiatr |

**Przy okazji:** rodzina w „mieszkac” cieszy się znowu, gdy Chris zasłoni dziurę (wcześniej była wtedy poza kadrem); „zamiana” zaczyna się szerzej, żeby matka miała w kadrze głowę.

**Pliki:** `output/kraj-1822/` (`ruch.py`, `u_*.py`, `ujecie_01.py`, `film.py`, `dzwieki.py`, `dzwiek_01.py`, nowe `nagrania.py`, `wzory.py`, `efekty_przygotuj.py`, `kontrola_dzwieku.py`),
`docs/filmy/kraj-1822/` (`SPIS_DZWIEKOW.md`, `MECHANIKA.md`, `KARTA.md`, `ujecia/ksiega.py`: D18–D19), `docs/WYTYCZNE_UJEC.md` (1.42, tabela), `docs/podrecznik/08_DZWIEK.md`.
Nagrania leżą poza repozytorium (`/home/user/efekty_probki`), odtwarza je `efekty_przygotuj.py pobierz` i `potnij`.

### Kontrole

| Kontrola | Wynik |
|---|---|
| Płynność mierzona z gotowego obrazu (4 fragmenty, dawniej → teraz) | drżenie przesuwu 0,9–10,4 → 0,1–0,8 px na klatkę, drżenie zbliżenia 2,3–13,9 → 0,2–1,9 px |
| Zmiany kierunku przyspieszenia kamery w filmie | 2127 → 37 |
| Czytelne oddalenia (co najmniej 0,9 s i ×1,28) | 21 w 18 ujęciach → 32 w 27; przybliżanie 127 → 114 s, oddalanie ok. 78 → 99 s |
| Ruch i dźwięk klipów (`kontrola_ruchu.py`) | 0 błędów w 46 klipach |
| Dźwięki (`kontrola_dzwieku.py`) | 0 błędów; 378 różnych nagrań, każdy owad i każda dżungla z innego; każde nagranie ma autora i źródło w spisie |
| Owady wobec muzyki | pierwszy (0:04) ginął pod czołówką, podgłośniony o 7 dB; pozostałe przebijają się w swoich pasmach |
| Pary cięć z gotowego filmu | obejrzane wszystkie 45, bez poprawek |
| Łokcie | 0 błędów w „mieszkac”, „krol”, „stawka”; w pozostałych pozy bez zmian |
| Retencja | 0 błędów, 0 uwag |
| Ciągłość | waga 3 / 2 / 1: 0 / 0 / 5 |
| Głośność | −16,3 LUFS, szczyt −1,4 dB |

### Otwarte
- Do decyzji reżysera: 46 ujęć, próbka muzyki i próbka efektów z nagrań (nowy rodzaj dźwięku czeka na zgodę; nie da się go ocenić pomiarem).
- Bez zmian: lektor, drugie źródło spoza Wikipedii dla haka i puenty, flaga i herb w drugim źródle, wgranie do Studio.

## 1.01.2027 — dwie poprawki z drugiej oceny

**Reżyser** wkleił ocenę scena po scenie (całość 9/10). Konkretne uwagi były dwie: „w 00:40–00:41 deszcz latających dokumentów nadal lekko przeładowuje kadr” i przy fali „może minimalnie za długi oddech na samym końcu”.
Reszta scen bez zmian.

| Ujęcie | Zmiana |
|---|---|
| glupcy (0:34) | cztery spadające kartki zamiast dziewięciu, tylko po bokach; w rękach dwie zamiast sześciu; środkowy pan macha jedną pięścią, więc widać wszystkie trzy twarze; szelest papieru rzadszy |
| ofiary (2:29) | koniec krótszy o 0,6 s (`dane.py`: przerwa 1,2 → 0,6 s), najazd na pantofelek kończy się razem z ujęciem; muzyka i dźwięk dalej przeliczone do nowych czasów |

**Kontrole:** ruch 0 błędów („glupcy”, „ofiary”, „flota”); łokcie „glupcy” 0 błędów w 199 klatkach; retencja 3:53,9, 0 błędów, 0 uwag; ciągłość 0 / 0 / 5; dźwięki 0 błędów; −16,3 LUFS, szczyt −1,4 dB.
Porównanie z ocenioną wersją: poza tymi ujęciami miks jest ten sam, różni się tylko miejsce w nagraniu szumu morza i powozu.

**Pliki:** `output/kraj-1822/` (`u_bank.py`, `u_brzeg.py`, `film.py`, `muzyka.py`), `docs/filmy/kraj-1822/` (`ujecia/dane.py`, `MECHANIKA.md`, `KARTA.md`), `docs/WYTYCZNE_UJEC.md` (1.42, tabela).

## 1.01.2027 — przejście z plaży na mapę (2:37)

**Reżyser** wkleił rozbiór klatka po klatce (to miejsce 6/10, całość 9/10): „twardy przeskok zamiast płynnego przejścia”, fale „rozlewają się na Amerykę i Europę” i „gwałtownie kurczą się”, statki „po prostu wyskakują zza wody”,
„wraca ciężki zoom blur”; do tego pusta plaża „przetrzymana ok. 1 s za długo”. Poprawka z uwagi: jedna warstwa fal na cały kadr jeszcze nad plażą, a fale od razu tylko na oceanie.

**Skąd zgrzyt:** fale na mapie celowo zaczynały 4,4 raza za szerokie i malały, statki wyrastały po kolei, a odjazd zmieniał kadr o 2,5 % na klatkę. Kontrola par oglądała tylko ostatnią i pierwszą klatkę, więc wszystko to przeszło.

| Co | Teraz |
|---|---|
| cięcie | jedna fala (`RZ.zalew`, `ruch.zalew`) podnosi się nad plażą przez 1 s, zakrywa cały kadr na 8 klatek, cięcie jest w środku, potem opada i odsłania mapę |
| fale na mapie | stały rozmiar, tylko na Atlantyku; rozsunięte tak, że nie zasłaniają napisu ATLANTIC |
| statki | pięć od pierwszej chwili na trasie |
| kamera | odjazd zaczyna się, gdy fala opada, i jest wolniejszy (1,7 % na klatkę); w tym ujęciu nie ma smugi |
| plaża | bucik zakrywa fala ok. 0,8 s przed cięciem, więc pusta plaża stoi krócej; długości ujęć bez zmian |
| dźwięk | szum fali narasta do cięcia i opada po nim (nagranie z paczki, CC0); reszta miksu identyczna (różnica tylko 2:35,9–2:37,5) |

**Kontrole:** przejście obejrzane klatka po klatce (60 klatek); ruch „ofiary”, „flota”, „bronia” 0 błędów; koniec „flota” co do punktu ten sam, więc następne cięcie bez zmian; dźwięki 0 błędów, bez trzasku na cięciu;
retencja 3:53,9, 0 błędów, 0 uwag; ciągłość 0 / 0 / 5; −16,3 LUFS, szczyt −1,4 dB.

**Pliki:** `output/kraj-1822/` (`rzeczy.py`, `ruch.py`, `u_brzeg.py`, `u_ameryka.py`, `dzwieki.py`, `nagrania.py`), `docs/filmy/kraj-1822/` (`ujecia/dane.py`, `MECHANIKA.md`, `KARTA.md`), `docs/WYTYCZNE_UJEC.md` (1.42, tabela).

## 1.01.2027 — muzyka od nowa na początku i na końcu

**Reżyser** wkleił ocenę muzyki: obraz 9,5/10, a ścieżka „w połowie filmu brzmi jak darmowa biblioteka ze stocka”. Cztery powody: plastikowe brzmienie dętych i szybkich smyczków, kreskówkowa pierwsza połowa (trąbki wah-wah, zjazdy puzonu,
gwizdy), prawie dziesięć mikrofragmentów w 90 s, za gęsto pod lektora. Środek (1:39–2:56) „o klasę wyżej”, „prawie nic nie ruszaj”. Ocena podsuwa hasła do generatora AI; muzyka zostaje w kodzie, bo tak zdecydował reżyser tego samego dnia
(„szczerze musi być”), a z haseł wzięte są instrumenty, tempo i nastrój.

| Co | Przedtem | Teraz |
|---|---|---|
| 0:00–1:37 | 10 odcinków orkiestry | jeden utwór, ok. 106 na minutę, motyw przekrętu w kontrabasie |
| 1:37–2:58 | 8 odcinków orkiestry | bez zmian: różnica próbek poniżej −54 dB, od 1:39 |
| 2:58–3:54 | 5 odcinków (walc, fanfara, organy, dzwonki) | jeden utwór, 96 na minutę, staccato i pizzicato |
| brzmienia (instrument i sposób gry) w akcie I | 43 | 14: kontrabas, kwartet, klawesyn, pianino, miotełki |
| nut na sekundę | 19,6 i 13,0 | 6,6 i 4,3 |
| pasmo 1–3 kHz pod głosem | −35 dB | −42 dB w akcie I, −46 dB w epilogu |
| odgłosy komiksowe poza środkiem | 180 (122 „popy”, gwizdki, ksylofony, dzwonki, trójkąty) | 0; „pop” to ciche stuknięcie papieru |

**Kontrole:** muzyka: wszystkie nuty w skali nagrań, 21 półtonów obok siebie w nowych aktach (nuty przejściowe basu, najdłuższa 0,62 s w akordzie As7+); bez martwej ciszy w miksie (najciszej −49 dB); dźwięki 0 błędów;
plan nagrań w środku filmu bez żadnej zmiany; −16,3 LUFS, szczyt −1,4 dB; retencja 3:53,9, 0 błędów, 0 uwag. Obraz nietknięty. Brzmienie ocenia reżyser.

**Pliki:** `output/kraj-1822/` (`kameralna.py`, `kameralne_przygotuj.py`, `muzyka.py`, `orkiestra.py`, `nagrania.py`, `film.py`, `kontrola_muzyki.py`), `docs/filmy/kraj-1822/` (`MUZYKA.md`, `KARTA.md`, `MECHANIKA.md`, `SPIS_DZWIEKOW.md`),
`docs/podrecznik/08_DZWIEK.md`.
