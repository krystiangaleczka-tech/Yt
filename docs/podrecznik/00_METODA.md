# Metoda filmu od A do Z: od pomysłu do wniosków z wyników

Reżyser 28.11.2026, przy czwartym filmie teatru papierowego: „Ty powinieneś mieć wszystko zapisane, jak masz robić — że my
wchodzimy, jest jakiś film, tworzymy jakiś pomysł, studiujemy go, czy jest sens, i jedziemy z tematem”. Ten rozdział jest
przepisem na cały długi film teatru papierowego (kanał „Paper Theatre”, lektor EN, 16:9). Wykonawca prowadzi film według
niego sam i przychodzi do reżysera z gotowym, sprawdzonym etapem — reżyser ocenia grę, rytm i nastrój, wybiera
i zatwierdza, ale nie powinien mówić, co jest następnym krokiem. Własny Shorts w pionie prowadzi się według rozdziału
„Shorts od A do Z”. Szczegóły każdego kroku są w rozdziałach podręcznika i w Wytycznych ujęć (`docs/WYTYCZNE_UJEC.md`);
tu jest kolejność i to, co z nich wynika dla każdego filmu.

1.12.2026 reżyser przysłał analizę statystyk czterech filmów z 28 dni i poprosił o poprawki według niej oraz o szablon
„od A do Z” jak dla Shortsów. Stąd tabela etapów, dane niżej, karta filmu (`docs/podrecznik/szablony/karta_filmu.md`,
kopia w `docs/filmy/<film>/KARTA.md`), prognoza w ciemno, odczyt wyników po źródłach ruchu i plan eksperymentów.

**Jak to wywołać** (skille Claude Code, `~/.claude/skills/`): `/film-tematy` — temat z popytem i trzy kąty;
`/film-nowy` — cały film od A do Z według tego rozdziału; `/film-prognoza` — ocena gotowego filmu w ciemno, zanim reżyser
pokaże statystyki; `/film-wyniki` — statystyki ze Studia YouTube, poprawki opakowania opublikowanego filmu i jedna
decyzja na następny. Wystarczy też powiedzieć to słowami („nowy film o …”, „oceń film w ciemno”, „masz wyniki filmu”).

## Etapy i decyzje reżysera

| Etap | Co robię | Co dostaje reżyser | Decyzja reżysera |
|---|---|---|---|
| 1. Pomysł i badanie | temat z popytem, trzy kąty z dowodami, fakty puenty i zwrotów, tytuł sprawdzony w wyszukiwarce | trzy kąty | idziemy albo nie, wybór kąta |
| 2. Szkice ujęć | trzy scenariusze z mapą tempa, planem scenografii, mapą gagów i opakowaniem; każdy przechodzi kontrolę retencji (Retencja, rozdział 16); karta filmu | szkice w Studio | wybór albo połączenie szkiców |
| 3–4. Początek i scenografia | pierwsze 3 minuty według mapy tempa, plan miejsc z trzema podejściami | — (w szkicu i karcie) | — |
| 5. Rozpiska, księga, rysunek | `dane.py`, księga, ciągłość, rysunek po aktach | akty w Studio | markery |
| 6. Lektor i dźwięk | klon, Whisper, muzyka i efekty | próbka nowego rodzaju dźwięku | zgoda na próbkę |
| 7. Kontrole i Studio | `kontrola_filmu.py`, Gotowość filmu | cały film w Studio | zatwierdzenie albo markery |
| 8. Poprawki, render, publikacja | tury markerów, zestaw publikacji (trzy pary miniatura + tytuł, rozdziały, Shortsy) | zestaw do wklejenia | render, publikacja, reklama |
| 9. Prognoza w ciemno | ocena gotowego filmu przed statystykami, w karcie | prognoza | — |
| 10. Wyniki i jedna decyzja | odczyty po 48 h, 7 i 28 dniach po źródłach ruchu, opakowanie, decyzja | wnioski i poprawki opakowania | zgoda na decyzję |

## Co wiemy z danych (1.12.2026)

Studio YouTube, kanał „Paper Theatre”: tabela z 28 dni (3–30.11) i karty filmów od publikacji (zrzuty reżysera 1.12).
Kolejne odczyty dopisuj do tej tabeli.

| Film (publikacja) | Długość | Wyśw. | Wyśw. miniatury / CTR | Śr. czas / % | Zostaje ok. 30 s | Co jest w 0:06–0:30 |
|---|---|---|---|---|---|---|
| China's First Emperor (17.11) | 11:19 | 335 | 775 / 4,9 % | 1:32 / 13,6 % | 32,1 % | martwy start, tło od początku chronologii |
| Japanese Mythology vs Real History (21.11) | 11:40 | 266 | 1057 / 3,4 % | 1:57 / 16,8 % | 35,0 % | kurtyna, bracia, od 0:18 strzała, cień śmierci, piorun w łodzie |
| GTA 6's Ending vs Bonnie and Clyde (25.11) | 18:20 | 105 | 518 / 2,7 % | 2:40 / 14,6 % | 31,2 % | przedstawienie Bonnie i Clyde'a z podpisami, od 0:29 hak z kliszą |
| Who Fought Russia? The Imam (28.11) | 10:07 | 155 | 10 379 / 0,8 % | 1:08 / 11,3 % | 26,5 % | słowniczek z Diuny (kindjal, kanly, sietch), od 0:21 zamiana pustyni w góry |
| Warren Buffett (12.2026; odczyt reżysera 13.12) | 6:57 | — | — | 2:46 / ok. 40 % | — | odpływ 2:20–3:30 na kronice „w roku X” (GEICO, Graham, spółka 1956, dom 1958); konflikt dopiero ok. 3:25 — Retencja, rozdział 16 |
| Nintendo (24.12; odczyt po ok. 36 h, 25.12) | 6:26 | 157 | 792 / 2,9 % | 2:49 / 41 % | 60 % | zagadka w akcji, od ok. 0:25 pytanie i cofnięcie o szesnaście lat |

- **„Nintendo” trzyma najlepiej na kanale.** [dane, mała próba] W 30. sekundzie zostaje 60 % widzów (poprzednie filmy 26–35 %), średnio
  oglądają 41 % filmu. Spadek z 60 % na 42 % przypada na 0:30–0:40, czyli na pytanie i cofnięcie w czasie; potem linia jest prawie płaska do 6:05 (31 %).
  Ostatni spadek zaczyna się z pierwszym zdaniem podsumowania. Wykres stoi na ok. 19 osobach, a prawdziwych odtworzeń było ok. 50 (2,3 h ÷ 2:49).
- **88 % czasu oglądania „Nintendo” to widzowie bez subskrypcji.** [dane] To udział w czasie, nie liczba osób. Zero nowych subskrypcji przy ok. 50
  odtworzeniach nie jest jeszcze dowodem. [hipoteza, sprawdza „Gwiezdne wojny”] Film prosi o polubienie, komentarz i subskrypcję dwa razy: w środku, przy
  własnej liczbie kanału, i **przed** podsumowaniem, bo przy podsumowaniu widzowie wychodzą.

- **Kto przetrwa pierwszą minutę, zostaje do końca.** [dane] Wszystkie cztery krzywe po stromym spadku w pierwszych
  30–60 s są prawie płaskie do końca, na poziomie ok. 10–15 % (odczyt z wykresu). Środek tamtych filmów trzymał — ale
  „Warren Buffett” (13.12) pokazał, że środek pisany jak kronika traci widzów w 2:20–3:30. Środka nie przyspieszamy na
  ślepo, tylko piszemy go jako łańcuch napięcia (Retencja, rozdział 16).
- **Tracimy w pierwszych 30 s**: zostaje 26,5–35 %.
- **Konflikt na scenie wcześnie.** [hipoteza zgodna z danymi czterech filmów] Najlepiej trzyma jedyny film, w którym
  w 0:18–0:30 dzieje się konflikt (Japonia), najgorzej ten, który w 0:10–0:21 objaśnia słowa (Imam). Żaden opublikowany
  film nie miał jeszcze otwarcia w akcji z 28.11 (rozdział 3) — Imam był rozpisany wcześniej.
- **Większość wyświetleń nie przyszła z miniatur.** [dane, rachunek] Wyświetlenia miniatury × CTR to ok. 38 z 335
  wyświetleń („Cesarz”), 36 z 266 (Japonia), 14 ze 105 („Bonnie and Clyde”), 83 ze 155 (Imam). Reszta to reklama, „Powiązany
  film” pod Shortsami i linki z zewnątrz. Zimny widz z reklamy albo z Shortsa odpada szybciej, więc „zostaje w 30 s” miesza
  różnych widzów — przed wnioskami rozbij odczyt na źródła ruchu (etap 10).
- **Imam: opakowanie.** [dane] 10 379 wyświetleń miniatury w ok. 2 dni od publikacji i CTR 0,8 % — YouTube pokazuje film
  szeroko, a tytuł z miniaturą nie przekonują. To największa dźwignia w opublikowanym filmie (etap 10, eksperyment 2).
- **Długość.** Średni czas rośnie z długością (1:08 przy 10:07, 2:40 przy 18:20), bo po minucie krzywa jest płaska.
  Krótszy film podniesie procent obejrzenia, ale nie naprawi pierwszych 30 s.

## 1. Pomysł i badanie: czy jest sens

1. **Temat z popytem, nie z sympatii.** Trendy i konkurencja na YouTube (TubeAlfred: zapytania, kanały, wyniki filmów —
   narzędzia „batch” liczą 1 kredyt na element; partia nie większa niż saldo). Szukaj tematów, które już mają widzów (filmy
   innych kanałów z dużą liczbą wyświetleń w stosunku do subskrypcji) i nowego wejścia (premiera filmu, rocznica, trend
   formatu jak „The ENTIRE … in N Minutes”).
2. **Trzy kąty opowieści** z dowodami popytu: o czym jest film w jednym zdaniu, kto jest bohaterem, jaki jest zwrot, co widz
   wie na końcu, czego nie wiedział. Kąt musi mieć **akcję na początku** (rozdział 3) — temat bez sceny akcji na start
   wymaga innego kąta. Od 8.12 kąt przechodzi test pięciu filmów i ma punkt widzenia ze stanowiskiem (Oryginalność 2).
3. **Tytuł**: przed propozycją sprawdź na YouTube, czy taki już jest; tytuł obiecuje to, co pokazuje pierwsza minuta.
4. **Fakty puenty i zwrotów** ze źródłami: co powie lektor, skąd to wiemy, jak to pokażemy; legenda zostaje legendą
   w kwestii, inscenizacja (gest, gag) jest zapisana osobno od faktów. Od filmu po Buffecie źródła z kilku rodzajów —
   książki, prasa, relacje ludzi, dokumenty — a hak i puenta stoją na faktach spoza Wikipedii (Oryginalność 3).
   Fakty niecodzienne: Oryginalność 3.
5. **Decyzja reżysera**: idziemy albo nie. Do tego czasu nic nie jest rysowane. Po „idziemy” — karta filmu z szablonu
   w `docs/filmy/<film>/KARTA.md`, wypełniana etap po etapie i dopisana do plików warsztatu (`warsztat.json`).

## 2. Szkice ujęć (trzy scenariusze)

Trzy różne scenariusze z hakami jako „Szkice ujęć” w Studio (`docs/filmy/<film>/szkice/`, import
`/api/projects/{id}/sketches/import`). Każdy szkic ma od razu:
- **mapę tempa** (rozdział 3) — gdzie jest pierwsza akcja, gdzie zwroty, gdzie zwolnienie;
- **plan scenografii** (rozdział 4) — lista miejsc i trzy podejścia do każdego rodzaju scenerii;
- **mapę gagów** — coś śmiesznego co ok. 20–25 s poza fragmentami powagi (Podręcznik → Humor i gagi);
- **długość z historii** (8–12 min; dłużej tylko, gdy reżyser zatwierdzi w szkicu); od 13.12.2026 cel to średni
  czas obejrzenia ≥ 4:00, więc historia na mniej niż ok. 7:30 potrzebuje wyjątkowo wysokiego procentu (Retencja, tabela
  długości);
- **idea filmu** (od 14.12.2026, Retencja, zasada 0): jedno zdanie, którego dowodzi cała historia, z którym da się
  nie zgodzić; lektor mówi ją jako pierwsze zdanie prologu (od 15.12); co najmniej dwie próby (bohater może ją porzucić), dowód w klamrze; beat bez idei i bez stawki wypada;
- **łańcuch napięcia** (od 13.12.2026, Retencja): pętla makro, rozdziały-problemy zamiast dekad, łącznik ALE/DLATEGO przed
  każdą kwestią, mikropętle co 60–90 s zazębione, stawka w każdym oknie 40 s, punkt obietnicy w połowie; szkic ma
  adnotację `RETENCJA` i przechodzi `scripts/kontrola_retencji.py` bez błędów, zanim trafi do reżysera;
- **opakowanie od razu**: tytuł i trzy pary miniatura + tytuł do testu (Publikacja, Wytyczne 5), każda obiecuje to, co
  pokazuje pierwsza minuta. Opakowanie decyduje, kto przyjdzie na pierwsze 30 s (Imam: 10 tys. wyświetleń miniatury,
  CTR 0,8 %);
- **oryginalność** (od 8.12): kąt, szkielet opowieści, wiodący silnik humoru i środek dramaturgii, palety lokacji, typ
  tytułu i kompozycja miniatury inne niż w poprzednim filmie (Oryginalność, karta filmu 1a).

Reżyser wybiera albo łączy szkice i zatwierdza w Studio. Potem własna gałąź i worktree filmu (Jak pracujemy, krok 3).

## 3. Tempo filmu: początek w akcji

**Dane.** „Pierwszy cesarz”: 50 % widzów zostało do 15 s, 35 % do 30 s, 21 % do 60 s, a kto przetrwał ok. 4 minut, zostawał
do końca. „Bonnie and Clyde”: kto kliknął, oglądał średnio 8:34, ale wejść było mało. Reżyser 28.11: „w każdym naszym filmie
dopiero po 2–3 minutach zaczyna się jakaś akcja i on jest angażujący”. W „Imamie / Diunie” (szkic E) pierwsza akcja była
w 1:14, przed nią same objaśnienia. Wniosek: **pierwsza minuta decyduje, a nasze filmy oddawały ją na wstęp**.

**Mapa tempa każdego filmu** (sekundy orientacyjne):

| Odcinek | Co się dzieje |
|---|---|
| 0:00–0:06 | Zapowiedź: 4–6 skrótów najmocniejszych akcji po ok. 1 s (od 8.12; wcześniej ok. 10), lektor od 1 s jednym zdaniem — od 15.12 ideą filmu (Retencja, zasada 0; wcześniej zdaniem o stawce; Wytyczne 1.26). |
| 0:06–0:10 | Kurtyna startu z jednym krótkim zdaniem-pytaniem. |
| 0:10–0:50 | **Otwarcie w akcji**: najmocniejsza prawdziwa scena historii jako akcja — konflikt na scenie, zwrot, cliffhanger (Imam: oblężenie wieży, skok nad bagnetami, ucieczka z raną). Bohater działa, zanim usłyszymy, kim jest. Żadnych map, portretów ani streszczeń. |
| 0:50–1:40 | Po co ten film: obietnica (temat, most do tego, co widz zna), kim jest bohater (krótko, w ruchu, nawiązując do otwarcia), hak emocjonalny, jedno pytanie prowadzące dalej. |
| 1:40–3:00 | Dalej szybko: akcja albo zwrot co 15–25 s, co najmniej **3 sceny akcji w pierwszych 3 minutach**; tło (dzieciństwo, polityka, geografia) tylko jako zdanie w ujęciu, w którym coś się dzieje. |
| po ok. 2:30–3:00 | Wolno lekko zwolnić (emocja, oddech, gag), potem budować do kulminacji; co 45–60 s nowe pytanie albo zwrot; kurtyny aktów od aktu II. |

„Akcja” to konflikt na scenie: walka, pościg, ucieczka, zagrożenie, zasadzka, wybuch, gag z ruchem — nie przedstawienie
postaci, mapa ani wyjaśnienie. Rozpiska oznacza ujęcia akcji w `dane.AKCJA`, a `scripts/kontrola_filmu.py` sprawdza:
pierwsza akcja nie później niż 0:30, co najmniej 3 ujęcia akcji przed 3:00, w pierwszych 3 minutach nie więcej niż 75 s bez
akcji. Szczegóły rytmu ujęć: Rytm (długość z treści; od 8.12 średnio 5–6,5 s na ujęcie, 1–2 akcje, bez cięć w środku
ujęcia — „Tempo i obraz długiego filmu”; do 8.12 kwestia + 2–4 wydarzenia).

**Pierwszy konflikt najpóźniej ok. 0:20** (1.12.2026, dane czterech filmów wyżej). Zaraz po kurtynie startu na scenie
dzieje się coś groźnego albo śmiesznego z postacią. W 0:06–0:30 nie ma: przedstawiania postaci z podpisami („Bonnie and
Clyde”, 31,2 % w 30 s), objaśniania słów i pojęć (Imam, 26,5 %), tła od początku chronologii („Pierwszy cesarz”, 32,1 %).
Te rzeczy przychodzą po pierwszej akcji, w ruchu. Wzór: „Syn słońca” (35,0 %) — strzała, cień śmierci i piorun
w 0:18–0:33. Środka filmów nie przyspieszamy cięciami, ale musi on trzymać napięcie: od 13.12.2026 (dane „Buffetta”)
każda kwestia wynika z poprzedniej (ALE/DLATEGO), a stawka pada co ok. 40 s (Retencja, rozdział 16).

## 4. Scenografia: trzy podejścia do każdej scenerii

- Co najmniej 4 różne dekoracje w każdych 2 minutach (Wytyczne 1.33, `kontrola_scenografii.py` filmu).
- **Każdy rodzaj scenerii ma w filmie trzy podejścia** (reżyser 28.11: „jak jest jedna dana sceneria, dajmy góry, albo rzeka,
  albo woda, albo las, to robimy trzy różne podejścia do tego, żeby widz się nie nudził”): inne ułożenie (góry: pasma
  w poprzek, dolina w głąb, jeden wielki szczyt), inna pora i światło (rzeka: zmierzch, dzień, noc), inna kompozycja (plan
  ogólny, zbliżenie miejsca, wnętrze). Każdy powrót tej scenerii w innym rozdziale bierze inne podejście.
- Upływ czasu na niebie: słońce i księżyc na nitkach jadą po kolei w jedną stronę, scena ciemnieje i jaśnieje
  (`scena.cykl_dni`) — nigdy dwa ciała naraz i nigdy pod spodem słońce dekoracji (Wytyczne 1.6).
- Każdy film rysuje swoje dekoracje, meble, podłogi i kulisy; z poprzedniego filmu bierze się tylko silnik (Wytyczne 1.33).
  Plan miejsc powstaje w szkicu, zanim cokolwiek zostanie narysowane.

## 5. Rozpiska, księga świata, rysunek

Kolejność z Podręcznika → Jak pracujemy (kroki 4–6) i Sekwencja, świat i ciągłość: spójność scenariusza i kwestie bez zdań
z innych filmów (`scripts/powtorzenia_kwestii.py`), rozpiska `dane.py` (jedyne źródło), księga `ksiega.py`, kontrola
ciągłości bez błędów wagi 3 i 2, potem rysunek po aktach na najnowszym silniku (`uklad.py`) z arkuszem klatek po każdym akcie.

## 6. Lektor i dźwięk

Lektor: klon głosu autora, przepis teatru papierowego, jedno podejście na kwestię, wymowa nazw, Whisper i kontrola ucięć
(Podręcznik → Lektor). Dźwięk: tematy w brzmieniu kraju i epoki, efekty z podsłuchu ujęć, cisza przed szczytami; nowy rodzaj
dźwięku idzie najpierw jako próbka do reżysera, a jego zgodę zapisuje się w Studio (etap „Gotowość filmu”).

## 7. Kontrole i Studio

Lista „Przed oddaniem reżyserowi” (Jak pracujemy) i `python3 -I scripts/kontrola_filmu.py <film> --studio --podglad` — zero
błędów; potem układ sceny we wszystkich klatkach i koniec świata. W Studio etap **Gotowość filmu** pokazuje, czego jeszcze
brakuje (lektor, zgoda na próbkę, muzyka, efekty, recenzje aktów, ciągłość). „Jest w Studio” mówi się dopiero po sprawdzeniu
Studio, nie po wyniku skryptu.

## 8. Tury poprawek, render, publikacja

- Każda tura markerów: lista z `scripts/uwagi_rezysera.py`, poprawki, raport tury, lekcje w Wytycznych (tabela „Skąd te
  zasady”) i — jeśli się da — nowa kontrola w `kontrola_filmu.py`. Uwaga reżysera, która raz padła, obowiązuje we wszystkich
  następnych filmach.
- Render końcowy robi reżyser. Publikacja i Shortsy: Podręcznik → Publikacja. Zestaw publikacji ma od pierwszego dnia
  trzy pary miniatura + tytuł do Test & Compare, rozdziały na aktach i Shortsy z linkiem „Powiązany film”.
- **Reklama** dopiero wtedy, gdy ruch organiczny trzyma po 30 s co najmniej ok. 60 % (Rytm) — wcześniej kupuje zimnych
  widzów, którzy zaniżają odczyt utrzymania.

## 9. Prognoza w ciemno

Zanim reżyser pokaże statystyki (najlepiej przed publikacją), w karcie filmu stoi datowana prognoza: CTR wyższy, podobny
albo niższy niż u wskazanego filmu i dlaczego (miniatura i tytuł wobec tego, co obiecują); „zostaje w 30 s” wobec Japonii
(35,0 %) i Imama (26,5 %); sekunda największego ryzyka w pierwszych 3 minutach i co wtedy jest na ekranie; co prognozę
obali. Ocena w trzech szufladach: błędy obiektywne, hipotezy, gust — bez ocen punktowych. Prognozy później się nie
poprawia; korekty idą do wyników.

## 10. Wyniki, poprawki opakowania i jedna decyzja

- **Odczyty** po 48 h, 7 i 28 dniach (karta filmu i tabela „Co wiemy z danych”).
- **Po źródłach ruchu**: Studio YouTube → Statystyki → Tryb zaawansowany → film → Zestawienie „Źródło ruchu”: wyświetlenia,
  średni czas i średni procent obejrzenia osobno dla przeglądania, proponowanych, wyszukiwarki, Shortsów, reklamy
  i zewnętrznych. Utrzymanie porównuje się na ruchu organicznym.
- **Krzywa**: procent widzów w 6, 15, 30 i 60 s i w 3 min (najechanie na wykres utrzymania) → co wtedy jest na ekranie
  (rozpiska). Spadek w konkretnej sekundzie to scena do obejrzenia w następnym filmie.
- **Opakowanie**: dużo wyświetleń miniatury przy niskim CTR (Imam) znaczy, że miniatura i tytuł nie mówią do ludzi, którym
  YouTube film pokazuje → Test & Compare: trzy miniatury (potem trzy tytuły), każda obiecuje to, co pokazuje pierwsza
  minuta; tytuł sprawdzony w wyszukiwarce (Publikacja → Tytuł, Test A/B).
- **Opublikowanego filmu nie przemontowujemy ani nie wgrywamy ponownie.** Poprawia się opakowanie, opis, rozdziały
  i przypięty komentarz; lekcje z obrazu idą do następnego filmu.
- **Porównanie z prognozą** i **jedna decyzja na następny film** (jedna zmienna, plan eksperymentów niżej); wnioski do
  rozdziału 3 i do Rytmu, żeby następny film zaczynał od nich.

## Plan eksperymentów (długie filmy)

Jedna zmiana na film, wynik do tabeli „Co wiemy z danych”:

1. **Otwarcie w akcji** w następnym filmie: pierwszy konflikt do 0:20, trzy akcje przed 3:00 (rozdział 3) — porównaj
   „zostaje w 30 s” na ruchu organicznym z Japonią.
2. **Opakowanie Imama**: Test & Compare trzech miniatur — CTR przy podobnej liczbie wyświetleń miniatury; potem tytuł.
3. **Odczyt bez reklamy**: wyniki filmów czytane z ruchu organicznego; reklama według progu z Rytmu.
4. **Krótszy film 6–8 min** [hipoteza z analizy 1.12]: tylko jako osobny test, przy otwarciu w akcji i za zgodą reżysera
   (dziś 8–12 min, rozdział 2). Sprawdza procent obejrzenia i czas oglądania na wyświetlenie miniatury, nie pierwsze 30 s.

## Analiza rad z 1.12.2026 (wklejona analiza zrzutów): co bierzemy, czego nie

Analiza przyszła z czterech zrzutów kart filmów i tabeli z 28 dni. Liczby się zgadzają; zrzuty obejrzane 1.12.

| Rada | Ocena | Dlaczego |
|---|---|---|
| Konflikt, paradoks albo stawka w pierwszych 15–30 s, bez długiego wstępu | bierzemy, ostrzej | pierwszy konflikt do 0:20 (rozdział 3); Japonia 35,0 % wobec Imama 26,5 % |
| Zmieniać ujęcia, zbliżenia i cięcia co kilka sekund | nie jako ogólna reguła | krzywe po minucie są płaskie, środek trzyma; nasz rytm to kwestia + 2–4 wydarzenia na słowach (Rytm) |
| Mikropętle napięcia co 45–90 s | już mamy | rozdział 3: co 45–60 s nowe pytanie albo zwrot |
| Spójność tematu z miniaturą (Imam: 10 tys. wyświetleń miniatury, 0,8 %) | bierzemy | etap 10, eksperyment 2 |
| Płaska linia po 30 s znaczy, że widzowie gubią wątek | odrzucona | płaska linia znaczy, że kto został, ogląda dalej; spadek jest tylko na starcie |
| Testować 4–7 min zamiast 10–18 | hipoteza, osobny test za zgodą reżysera | krótszy film podnosi procent, ale nie naprawia 30 s; eksperyment 4 |
| Akty z własnym celem, zmiana tempa, dźwięku i kadru między nimi | już mamy | kurtyny aktów, rozdziały w opisie, ostatnie ujęcie aktu zostawia pytanie (Rytm) |
| „Bonnie and Clyde”: zderzyć GTA z historią od razu, podzielić 18 min, wersja 6–8 min albo dwa odcinki | częściowo | zderzenie na otwarciu — tak (rozdział 3); opublikowanego filmu nie przemontowujemy; dłużej niż 12 min tylko za zgodą (rozdział 2) |
| Wnioski z 28 dni bez podziału na źródła ruchu | uzupełniamy | większość wyświetleń spoza miniatur — etap 10, eksperyment 3 |
| Shortsy zawyżają procent obejrzenia kanału | trafne | wyniki czytamy per film, nie z wiersza „Łącznie” |

**8.12.2026: kolejna analiza** (wklejona przez reżysera, o oryginalności kanału i tempie) — co z niej bierzemy i co
poprawiamy: rozdział „Oryginalność”. Tempo ujęć z tej analizy (Rytm, „Tempo i obraz długiego filmu”) zastępuje w wierszu
„Zmieniać ujęcia…” rytm „2–4 wydarzenia”; reszta tabeli z 1.12 obowiązuje.
