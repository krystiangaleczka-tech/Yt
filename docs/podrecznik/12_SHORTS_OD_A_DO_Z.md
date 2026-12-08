# Shorts od A do Z: szablon pracy i karta odcinka

Reżyser 1.12.2026 przysłał dwie rozmowy z ChatGPT („YouTube Agent”) o Shortsach „Grunwald” i „Zjednoczenie Włoch” i poprosił:
„weź to, co najlepsze, stwórz szablon tworzenia Shortsów, poddaj to swojej analizie i zapisz tak, żebyśmy mogli to
wyzwalać”. Ten rozdział jest kolejnością pracy nad własnym Shortsem w pionie (kanał „Paper History”, lektor EN) od tematu
do wniosków z wyników. Co tu jest, a co gdzie indziej:

- **wybór tematu, nasycenie tygodnia i odczyt wyników** — rozdział „Shortsy: szukanie tematów z szansą na zasięg” (11);
- **silnik pionowy i lekcje rysunku** (rama, mapa z lotem, znaki à la After Effects, przejścia, klon, Studio) — rozdział
  „Publikacja” → „Shorts rysowany od zera w pionie”;
- **Shorts wycięty z renderu długiego filmu** — „Publikacja” → „Shortsy” (inny przepis, `shorts.py`);
- **karta odcinka** — „Szablon: karta Shortsa” (`docs/podrecznik/szablony/karta_shortsa.md`). Każdy Shorts ma swoją kopię
  w `docs/filmy/<short>/KARTA.md`, wypełnianą etap po etapie i dopisaną do plików warsztatu filmu (`warsztat.json`).

**Jak to wywołać** (skille Claude Code, `~/.claude/skills/`): `/short-tematy` — kandydaci na następny Shorts;
`/short-nowy` — cały Shorts od A do Z według tego rozdziału; `/short-prognoza` — ocena gotowego Shortsa w ciemno, zanim
reżyser pokaże statystyki; `/short-wyniki` — statystyki ze Studia YouTube, porównanie z prognozą i jedna decyzja na
następny Shorts. Wystarczy też powiedzieć to słowami („zrób Shortsa o …”, „szukaj tematów na Shortsa”, „oceń Shortsa
w ciemno”, „masz wyniki Shortsa”).

Oznaczenia jak w rozdziale 11: **[dane]**, **[szacunek]**, **[hipoteza]**.

## Co wiemy z danych (1.12.2026)

- **Kto zostaje, ogląda do końca i w pętli.** [dane] „Grunwald” po ok. 37 h: 698 wyświetleń (355 zaangażowanych),
  obejrzało 57,9 %, średnio 1:02 przy 0:57 długości (107,1 %), +3 subskrypcje; wykres utrzymania płaski od ok. 22 s
  (ok. 100 % w 20 s, ok. 97 % w 30 s, ok. 94 % w 40 s, ok. 83 % na końcu — odczyt ze zrzutu ekranu, przybliżony).
  „Biały Dom”: średnio 1:11 przy 0:59.
- **Tracimy na wejściu.** [dane] Przesunęło 42,1 % („Grunwald”), 48,5 % („Biały Dom”), 53,4 % („Zjednoczenie Włoch” po
  ok. 4–5 h, 116 zaangażowanych — wczesny, mały odczyt). Próg kolejnych fal to ok. 70 % „obejrzało” [szacunek].
- **Wniosek:** praca nad zasięgiem idzie w temat, kąt i pierwsze 3 s. Długości, tempa i środka nie zmieniamy, dopóki
  wykres utrzymania nie pokaże spadku w konkretnej sekundzie.

## Zasady szablonu

1. **Historia, nie temat.** Jedno pytanie, na które da się odpowiedzieć w minutę: nie „historia Anglii”, tylko „dlaczego
   królowie Anglii mówili po francusku?”. Jeśli przy pomyśle nie widać pierwszego kadru (dwie flagi wbite w tę samą
   grządkę, głowa emu zza kłosa), to jeszcze nie jest Shorts.
2. **Od końca: puenta → konflikt → otwarcie → tytuł, wszystko przed rozpiską.** Tytuł i otwarcie powstają razem,
   przed scenariuszem, nie po renderze. [dane] „Zjednoczenie Włoch”: tytuł „…But Nobody Spoke Italian” wybrany po filmie
   obiecał paradoks języka, a w 0–3 s widz dostawał lot nad mapą i szkolne pytanie na lambrekinie („HOW DID 7 STATES
   BECOME ITALY?”); dymki z dialektami weszły w 3,6 s jako trzecia część zdania, scena z wioski w 41 s. Ten Shorts ma
   najsłabsze wejście z trzech (wczesny odczyt).
3. **Klamra: pierwszy kadr stawia pytanie, ostatni odpowiada tym samym obrazem.** Żołnierz schodzi ze sceny, emu
   zostaje między kłosami — na końcu emu wychyla się zza tego samego kłosa; ziemniak w grządce na początku i ten sam
   ziemniak po amerykańskiej stronie granicy na końcu. Klamra jest u nas zarazem pętlą: ostatnia klatka wraca do pierwszej.
4. **Otwarcie to zdarzenie: ktoś coś robi na słowie.** Lot kamery, mapa i data to kontekst, nie zaczepka. [hipoteza]
   „Zjednoczenie Włoch” miało ruch od klatki 0 (lot z mapy świata) i zwrot w zdaniu w 1,5 s, a przesunęło najwięcej —
   ruch kamery nie zastąpi postaci, która robi coś zrozumiałego bez dźwięku.
5. **Fakty od końca i od „i dlatego”.** Najpierw źródło puenty i związku przyczynowego (dwie rzeczy po kolei to jeszcze
   nie przyczyna i skutek). Przy każdym twierdzeniu: co powie lektor, skąd to wiemy, jak to pokażemy. Szacunek zostaje
   szacunkiem w kwestii i na planszy. Liczby, które się starzeją, mają rok i najnowsze wydanie źródła. Inscenizacja (gest,
   gag, dymek) jest zapisana osobno od faktów; wymyślona kwestia, która mogłaby uchodzić za cytat, idzie gestem albo
   jawnym gagiem.
6. **Każde ujęcie ma funkcję i jeden ruch, który widz musi zauważyć** — na słowie lektora. Reszta ruchu go nie zagłusza:
   przy werdykcie znika linia graniczna, a kamera, flagi i postacie stoją. Chwila po kwestii, żeby widz zauważył żart albo
   wynik, jest częścią gagu (Rytm: co najmniej 1 s po kwestii).
7. **Ocena bez danych: trzy szuflady.** Błędy obiektywne (technika, fakty, kadr, strefy interfejsu) — poprawiamy.
   Hipotezy (otwarcie, tempo, długość, wielkość lalek) — sprawdzamy w kolejnym Shortsie, jedną naraz. Gust — zapisujemy
   jako gust. Żadnych ocen „potencjału viralowego 8/10”: nie mamy modelu, który by je uzasadniał.
8. **Prognoza w ciemno przed statystykami.** Zanim reżyser pokaże wyniki, w karcie stoi przewidywanie (ile osób zostanie
   w porównaniu z poprzednimi Shortsami, w której sekundzie największe ryzyko i dlaczego). Potem porównanie i jedna
   decyzja na następny Shorts. To metoda reżysera z 1.12: pokazał ChatGPT statystyki dopiero po jego analizie.

## Etapy

| Etap | Co robię | Co dostaje reżyser | Decyzja reżysera |
|---|---|---|---|
| 1. Kandydaci | 5–8 historii z popytem, nasyceniem, klamrą i źródłem puenty | tabela i polecenie | wybór historii |
| 2. Fakty od końca | puenta, przyczyna, przebieg ze źródłami; sporne; inscenizacja | — (w karcie) | — |
| 3. Puenta, otwarcia, tytuł | ostatni kadr, konflikt, dwa otwarcia, tytuł i zaczepka | — (w karcie) | — (otwarcie wybiera na obejrzanych próbkach, etap 5) |
| 4. Lektor i obraz | dwie kolumny → rozpiska `dane.py`, księga, kontrola ciągłości | — | — |
| 5. Próbka otwarć | dwa otwarcia narysowane naprawdę (ok. 5 s, klon) w Studio; animatik, gdy przejście niepewne | otwarcia w Studio (mp4 na telefon na prośbę) | wybór otwarcia i odpowiedź na „Czego chcesz się teraz dowiedzieć?” |
| 6. Produkcja | rysunek, lektor, dźwięk, Studio, recenzja, dziennik, kontrola | cały Shorts w Studio i próbka nowego dźwięku | zatwierdzenie albo markery |
| 7. Kontrola jak na telefonie | pierwsza klatka, strefy interfejsu, zgodność, koniec i pętla | — | — |
| 8. Publikacja | render końcowy na jego słowo, tytuł, opis, okładka, `PUBLIKACJA.md` | zestaw do wklejenia | publikuje |
| 9. Prognoza w ciemno | ocena gotowego pliku bez statystyk, zapisana w karcie | prognoza | — |
| 10. Wyniki | odczyty 2 h / 24 h / 72 h / 7 dni, porównanie, jedna decyzja | wnioski | zgoda na decyzję |

### 1. Kandydaci (`/short-tematy`)

5–8 prawdziwych historii naraz (rozdział 11, „Wybór z listy kandydatów”). Dla każdej jeden wiersz:
- **trzy zdania**: „Na początku widz zobaczy …”, „Będzie chciał wiedzieć, dlaczego …”, „Na końcu pokażę mu …”;
- **dumna strona i jej flaga**, **popyt** (najlepszy Shorts tematu w ogóle), **nasycenie** (Shortsy o tym w tym tygodniu
  i ich wyniki);
- **źródło puenty** (link) i **najtrudniejsze ujęcie** z prostszym sposobem pokazania;
- **typ otwarcia** z planu eksperymentów (niżej).

Polecam jeden i mówię dlaczego (najlepiej: co da się zagrać samym ruchem papieru). Gdy reżyser sam podał temat i treść
(jak przy Włoszech), etap odpada — od razu etap 2, a kąt proponuję razem z otwarciami w etapie 3.

### 2. Fakty od końca

W karcie, sekcja „Fakty”: co się wydarzyło, co wywołało następne zdarzenie, jak się skończyło — każde ze źródłem (link
i fragment) i sposobem pokazania. Do tego: odpowiedź na pytanie widza jednym zdaniem, sporne i legendarne szczegóły
(i jak je powie lektor), liczby z rokiem, lista inscenizacji. To samo idzie do księgi świata (`ksiega.py`; Sekwencja,
świat i ciągłość). Jeśli źródło opisuje zakończenie inaczej, niż zakładał kandydat, wracam do etapu 1, zanim cokolwiek
zostanie napisane.

### 3. Puenta, konflikt, dwa otwarcia, tytuł

- **Puenta**: ostatni obraz i ostatnie zdanie (klamra z pierwszym kadrem).
- **Konflikt**: kto czego chciał, co mu przeszkodziło, jaką podjął decyzję.
- **Dwa otwarcia**, które różnią się podejściem (nie pięć zdań z tą samą niespodzianką): dla każdego pierwsze słowa EN,
  pierwszy obraz i ruch na słowie, pytanie, które ma się pojawić u widza. Typy z planu eksperymentów (A i B, niżej).
- **Tytuł roboczy EN** innego typu niż w poprzednim Shortsie (od 8.12; wcześniej „we wzorze kanału”), sprawdzony
  w wyszukiwarce YouTube (Publikacja → Tytuł); **zaczepka** na lambrekinie jako pytanie albo spór (rozdział 11, krok 4),
  która nie zdradza puenty, zanim dojdzie do niej obraz.
- **Obietnica tytułu na ekranie najpóźniej w 3 s.** Jeśli tytuł obiecuje scenę z 40 s, ta scena (albo jej błysk) idzie
  na początek.

### 4. Lektor i obraz w dwóch kolumnach → rozpiska

- **Długość 20–30 s** (reżyser 8.12.2026; wcześniej „z historii, nie z poradnika, najwyżej 60 s”), bez statycznej sceny
  po 7–10 s w jednym wnętrzu. [dane] Nasze trzy Shortsy: 124–134 słowa lektora = 57–60 s (klon mówi ok. 170–180 słów na
  minutę, mowa zajmuje ok. 75–80 % Shortsa), więc 30 s to ok. 65–70 słów, a 20 s ok. 45.
- **Układ roboczy na 30 s** (elastyczny): 0–2 s zaczepka (obraz konfliktu albo puenty) · 2–6 s kontekst jednym zdaniem
  (kto, gdzie, stawka) · 6–14 s decyzja i jej pierwszy skutek · 14–22 s zwrot i gag · 22–27 s rozwiązanie · 27–30 s
  puenta: finałowy gag i twarde cięcie, klamra z pierwszym kadrem. Do 8.12 układ na 60 s: 0–3 · 3–10 · 10–25 · 25–43 ·
  43–55 · 55–60 s.
- **Każdy wiersz**: czas, kwestia EN, ruch do zauważenia (na którym słowie), co dzięki temu rozumie widz, funkcja
  (zaczepka, kontekst, rozwój, eskalacja, rozwiązanie, puenta), gag. Ujęcie bez funkcji wypada.
- Z tabeli powstaje rozpiska `docs/filmy/<short>/ujecia/dane.py` (opis, kwestia, lista elementów w docstringu ujęcia),
  `AKCJA`, księga i kontrola ciągłości bez błędów wagi 3 (CLAUDE.md, Jak pracujemy).
- **Lista do narysowania**: własne dekoracje (Wytyczne 1.33), postacie, rekwizyty ruchome, co bierzemy z silnika (rama,
  kurtyna, mapa, znaki); najtrudniejsze ujęcie i prostszy sposób pokazania tego samego.

### 5. Próbka otwarć i animatik — przed rysowaniem reszty

- **Zawsze: dwa otwarcia narysowane naprawdę** (ok. 5 s w pionie, z klonem lektora) i wgrane do Studio jako klipy
  pierwszego ujęcia — razem z tabelą z etapu 4 w karcie. Lekką kopię mp4 na telefon robię tylko wtedy, gdy reżyser o nią
  poprosi (reżyser 21.11: „nie rysuj próbki, wgraj tylko do studio”; przy Shortsach 28–30.11 sam prosił o podgląd).
  Reżyser ogląda otwarcia bez tytułu i odpowiada na jedno pytanie: „Czego chcesz się teraz dowiedzieć?”. Jeśli odpowiedź
  prowadzi do puenty, otwarcie działa; jeśli nie — poprawiam otwarcie, nie resztę. Jeszcze lepiej, gdy obejrzy je ktoś,
  kto historii nie zna.
- **Animatik całości, gdy przejście jest niepewne** (traktat, mapa z dwiema liniami, przyczyna podana jednym zdaniem):
  lektor + po jednej planszy na ujęcie (dekoracja i lalki bez ruchu) w czasie kwestii, w Studio. Trzy pytania: po pierwszych
  sekundach — jakiej historii spodziewa się widz; w środku — czy jedno wynika z drugiego; po końcu — czy umie odpowiedzieć
  na pytanie z początku. Poprawka na animatiku to przesunięcie planszy albo zdania, nie godzina rysunku. Rysujemy kodem,
  więc animatik całości nie jest obowiązkowy jak u animatora — próbka otwarć jest.

### 6. Produkcja

- **Najnowszy wzór silnika: `zjednoczenie-wloch`** (mapa świata z lotem, znaki à la After Effects, przejścia, zimne
  otwarcie, pętla). Gałąź i worktree z najnowszego Shortsa zakładam zaraz po wyborze historii (etap 1), bo tam leżą karta,
  rozpiska i księga: kopia plików śledzonych przez git z `output/<wzór>` i `docs/filmy/<wzór>` z nowymi przyrostkami
  modułów (bez nagrań, renderów i pamięci podręcznych), symlinki w głównym checkoucie (Publikacja → „Shorts rysowany od zera
  w pionie”). Po każdym Shortsie, który dokłada coś do silnika, ta linijka dostaje jego gałąź.
- Rysunek po Wytycznych (napisy w kadrze pod telefon — tabela „Skąd te zasady”, Grunwald 29.11), własne dekoracje i lalki,
  arkusz klatek co 0,5 s, każde ujęcie porównane z opisem sceny (CLAUDE.md).
- **Kadr Shortsa — standard** (Gemini 1.12.2026 o „Litwie 1992”: „zostawiłbym takie kadrowanie jako standard dla wszystkich
  przyszłych Shortsów — papierowy teatr wreszcie zajmuje ekran”; reżyser 1.12: „nie jest na cały ekran” → „Zostaw tak”).
  W geometrii 720 × 1280: otwór sceny od góry do rampy (`OTWOR = (22, 118, 698, 1214)`), u góry lambrekin z zaczepką,
  na dole rampa z tabliczką „Paper History” — bez brązowego pasa pod sceną i bez sceny „do samej krawędzi”. Napisy stoją
  **na scenie**: środek ok. y 940, krój 37 px, wiersz 44 px, margines 12 px — dół paska ok. y 996 (78 % wysokości; Gemini
  1.12: przy 80 % „dolna ramka wciąż siedzi dość nisko nad strefą przycisków”), szerokość do ok. 540 px, dwie linijki.
  Akcja nad napisem: stopy lalek najpóźniej ok. y 860, a to, co trzeba przeczytać na dekoracji (numer stopnia podium,
  szyld), w całości nad y ok. 880 (Gemini 1.12: „dolne napisy miejscami zasłaniają podium” → kadr wyżej). Mała postać
  obok wielkich (gag skali) dostaje najazd kamery, kiedy robi coś, co trzeba zobaczyć (Gemini 1.12, „*DUSTS OFF*”).
  Koniec bez ogonka: ostatnie słowo albo finałowy gag i twarde cięcie pod pętlę (od 8.12; wcześniej gest puenty
  i kurtyna, dźwięk kurtyny do ostatniej klatki). Lalki duże: kamera 1,3–1,5 na dwóch
  stopniach podium, nie cała szerokość sceny. Plansza z gagiem stoi co najmniej 1,5 s przed przejściem (Gemini 1.12:
  „IT'S COMPLICATED” 0,2 s przed końcem ujęcia).
- **Lektor**: klon, jedno podejście na kwestię, Whisper każdej kwestii zaraz po nagraniu; trudne imię → kwestia bez niego
  (Publikacja, Lektor). Wydarzenia stoją na słowach z prawdziwego nagrania (`slowa.py`).
- **Dźwięk**: najpierw lektor, potem efekty związane z obrazem, muzyka na końcu; nowy rodzaj muzyki → próbka do reżysera
  (Dźwięk).
- **Studio**: projekt 1080 × 1920, klipy ujęć, lektor, dźwięk, recenzja, dziennik; `python3 -I scripts/kontrola_filmu.py
  <short> --studio --podglad` w wersji z gałęzi Shortsa — zero błędów; „jest w Studio” dopiero po sprawdzeniu Studia.

### 7. Kontrola jak na telefonie (przed oddaniem reżyserowi)

- **Pierwsza klatka**: nie czarna, już z tematem (kurtyna uchylona), lektor od ok. 0,3 s.
- **Zaczepka nie wyprzedza obrazu** (8.12): jeśli obraz dochodzi do puenty dopiero po ok. 4 s, zaczepka jej nie zdradza.
- **Scena duża, rozmycia mało** (8.12): rozmyte tło najwyżej jako wąski margines; ekran należy do sceny.
- **Strefy interfejsu Shorts**: prawy pas przycisków i dolny pas z tytułem i nazwą kanału nie zasłaniają twarzy, mapy ani
  puenty. Napisy stoją na scenie, ok. 75–80 % wysokości (standard kadru wyżej, „Litwa 1992”; wcześniej pod rampą — reżyser
  28.11) — [hipoteza z analizy ChatGPT] interfejs może zasłaniać niższe; rozstrzyga zrzut ekranu opublikowanego Shortsa
  z telefonu.
- **Zgodność**: lektor = napisy = kierunki na mapie (wschód i zachód po odbiciu lalki albo mapy) = liczby na planszach.
- **Koniec**: ostatnie słowo wybrzmiewa, finałowy gag ląduje i cięcie pada razem z nim — wynik widać, ale nic po nim
  nie stoi (8.12; wcześniej „co najmniej 1 s na zobaczenie wyniku”); pętla bez szwu (ostatnia klatka → pierwsza).
- Whisper na miksie, −16 LUFS, lekka kopia `*_lekki.mp4` poniżej 30 MB na telefon.

### 8. Publikacja

Render końcowy tylko na słowo reżysera. Potem Publikacja i rozdział 11, krok 6: tytuł innego typu niż w poprzednim
Shortsie (8.12; wcześniej „we wzorze kanału”), pierwsze zdanie
opisu to fakt z Shortsa, źródła pod opisem, hasztagi w opisie, okładka z kadru, na którym widać oba końce konfliktu
(świnia i okręt), własna miniatura ustawiona, godzina pod widownię, przy muzyce z cudzej biblioteki — atrybucja z jej
warunków. Wszystko w `output/<short>/publikacja/PUBLIKACJA.md`. Publikuje reżyser.

### 9. Prognoza w ciemno (`/short-prognoza`)

Na gotowym pliku (klatki co 0,5 s, Whisper ze znacznikami słów), zanim reżyser pokaże statystyki, zapisuję w karcie:
- **błędy obiektywne** — do poprawy, jeśli jeszcze można;
- **hipotezy** — „obejrzało” wyższe, podobne albo niższe niż u wskazanego Shortsa i dlaczego; sekunda największego ryzyka
  odpływu i co wtedy jest na ekranie; co by tę prognozę obaliło;
- **gust** — osobno, bez wpływu na decyzje.

Bez ocen punktowych. Prognoza ma datę i później się jej nie poprawia.

### 10. Wyniki i jedna decyzja (`/short-wyniki`)

- **Odczyty**: wykres na żywo po 2 h, potem 24 h, 72 h i 7 dni (utrzymanie liczy się 1–2 dni); porównujemy Shortsy
  w podobnym wieku.
- **Mierniki**: obejrzało / przesunęło, wyświetlenia zaangażowane, średni czas i procent obejrzenia, wykres utrzymania
  (sekunda spadku albo wzrostu → co wtedy na ekranie), udostępnienia, subskrypcje, źródła ruchu.
- **Mianownik**: procent obejrzenia ponad 100 % to powtórki. Czy liczy tylko tych, którzy nie przesunęli, YouTube w swojej
  pomocy nie mówi; poradniki twierdzą, że tak [szacunek]. Dlatego „obejrzało / przesunęło” (wejście) czytamy osobno od
  procentu obejrzenia (treść).
- **Porównanie z prognozą**: zgodna, rozbieżna albo za mało danych; jakie inne wyjaśnienie nadal jest możliwe (temat,
  widownia, tydzień, pora).
- **Jedna decyzja na następny Shorts** — do tabeli i eksperymentów w rozdziale 11 i do tabeli otwarć niżej.

## Plan eksperymentów: dwa typy otwarcia na zmianę

Pięć różnych otwarć po jednym razie daje pięć pojedynczych prób na pięciu różnych tematach. Lepiej dwa typy na zmianę
przez kilka Shortsów o podobnej długości (od 8.12: 20–30 s; wcześniej 57–60 s), reszta przepisu bez zmian:

- **A — skutek przed przyczyną**: w 0–3 s zdarzenie z postacią, które prosi o wyjaśnienie (żołnierz schodzi ze sceny,
  emu zostaje; „An American farmer shot a pig. Weeks later, British warships showed up.”).
- **B — paradoks pokazany rekwizytem**: przedmiot na scenie pokazuje sprzeczność, lektor ją nazywa albo o nią pyta (dwie
  flagi wbite w jedną grządkę: „Why did Britain and America both claim this potato patch?”).

| Shorts | Typ otwarcia | Co jest w 0–3 s | Obejrzało / przesunęło |
|---|---|---|---|
| Grunwald 1410 | kontekst + zwrot w zdaniu | kurtyna, mapa i data; „…but they never left” ok. 5 s | 57,9 % / 42,1 % (ok. 37 h) |
| Biały Dom 1814 | kontekst | kurtyna, mapa i data; ogień dopiero ok. 35 s | 51,6 % / 48,5 % (ok. 20 h) |
| Zjednoczenie Włoch | kontekst w ruchu + paradoks w zdaniu | lot z mapy świata, „ITALY?” z krzyżykiem 1,4 s, zaczepka „HOW DID 7 STATES BECOME ITALY?”; dymki dialektów 3,6 s, wioska 41 s | 46,6 % / 53,4 % (ok. 4–5 h) |
| Imam „skok” (cięty z filmu, kanał Paper Theatre, 30 s) | w środku akcji, liniowo (wersja 1 — A, skok dwa razy, 45 s — odrzucona: „nudny”, Gemini) | „Ghazi Muhammad was killed…” od 0,3 s, papacha spada 1,5 s, zaczepka „HE JUMPED BAYONETS / AND LANDED IN DUNE?” | (czeka na publikację; prognoza w `docs/filmy/szamil-diuna/KARTA_SHORTSA_skok.md`) |

Żaden z trzech nie otwierał się zdarzeniem z postacią ani rekwizytem — następne dwa: A, potem B.

## Analiza rozmów z ChatGPT (1.12.2026): co bierzemy, czego nie

ChatGPT oceniał nasze Shortsy z klatek co 2 s, bez dźwięku i bez statystyk; po zobaczeniu wyników „Grunwaldu” sam wycofał
większość rad i ocenił trafność swojej analizy na 4/10. Wartościowa okazała się metoda pracy, nie werdykty. Tego samego
dnia reżyser dał statystyki Gemini; ocena Gemini to ostatni wiersz tabeli.

| Rada | Ocena | Dlaczego |
|---|---|---|
| Skrócić do 38–45 s, przyspieszyć montaż | odrzucona (wycofał sam) | „Grunwald” 107 % obejrzenia wśród zostających, płaski wykres; długość 35–45 s zostaje hipotezą 4 z rozdziału 11 |
| Oceny „potencjał viralowy 7/10, 8/10” | odrzucona | pozór precyzji bez modelu — zasada 7 |
| Większa scena i postacie | zrobione wcześniej, danymi niepotwierdzone | otwór sceny do y 1000 (reżyser 28.11) |
| Najciekawszy fakt za późno (Włochy) | bierzemy, z poprawką | paradoks języka jest już w 3,6 s (dymki), ale 0–3 s i zaczepka sprzedają lekcję „jak 7 państw stało się Włochami”, a scena z wioski jest w 41 s — zasady 2 i 4 |
| Puenta → konflikt → otwarcie przed scenariuszem | bierzemy | zasada 2, etapy 2–3 |
| Pierwszy i ostatni kadr jako klamra | bierzemy | zasada 3; u nas to też pętla |
| Dwa otwarcia do obejrzenia zamiast pięciu zdań | bierzemy | etap 5 |
| Animatik przed animacją | bierzemy częściowo | rysujemy kodem: próbka otwarć zawsze, animatik całości przy niepewnym przejściu |
| Pytanie do widza „Czego chcesz się teraz dowiedzieć?” | bierzemy | etap 5 |
| Prognoza w ciemno, trzy szuflady oceny | bierzemy | zasady 7–8, etap 9 |
| Odczyty po 24 h, 72 h i 7 dniach | bierzemy, z naszym odczytem po 2 h | etap 10 |
| Dwa typy otwarcia na zmianę | bierzemy | plan eksperymentów |
| Napisy za nisko, pod interfejsem Shorts | do sprawdzenia | zrzut z telefonu (etap 7) |
| „1 na 40 Włochów mówiło po włosku” podane jak pewnik | częściowo trafne | kwestia mówi „Maybe one in forty” (szacunek De Mauro; Castellani ok. 10 %), ale plansza „1 IN 40” wygląda na pewnik — zasada 5 |
| „45,9 % w 2015” ma nowsze dane | trafne, to nie błąd | „even in 2015, under half” jest prawdą; za 2024 ISTAT podaje 53,6 % (wg prasy, raport ze stycznia 2026) — kandydat do przypiętego komentarza |
| Budżet 10 h na etapy | nie dotyczy wprost | rysujemy kodem; zapisujemy za to, gdzie poszedł czas i co wraca do silnika (karta, etap 6–7) |
| Historia + absurd + komedia zamiast szybkości cięć | bierzemy | zgodne z rozdziałem „Humor i gagi” |
| Gemini (1.12, ze statystykami): słabszy start (46,6 % wobec 57,9 %), haczyk za późno, słabszy konflikt i humor; nie przebudowywać filmu, następny zacząć od pierwszego kadru z paradoksem i od zakończenia | start i rada — bierzemy; „haczyk w drugiej połowie” — nieścisłe; „słabszy konflikt” — hipoteza | start i zaczepka jak wyżej; dymki dialektów są w 3,6 s; wpływu tematu nie oddzielimy od otwarcia na jednym Shortsie, dlatego plan eksperymentów zmienia samo otwarcie; odczyty z 37 h i 4–5 h po publikacji to nie te same warunki |

**Osąd Gemini jest wiążący** (reżyser 1.12.2026, po próbce otwarć „Litwy 1992”: „Zawsze się słuchaj osądu Gemini”).
Ocenę Gemini, którą przysyła reżyser, wdraża się jako decyzję: zostaje to, co Gemini chwali, poprawia się to, co wskazuje,
w tej sekundzie, w której wskazuje — bez sporu, czy dobrze zrozumiał materiał. Oceny ChatGPT dalej idą przez trzy szuflady
(zasada 7), a liczb „7,5/10” nie używamy w żadnej ocenie.

## Źródła

- Rozmowy reżysera z ChatGPT („YouTube Agent”), 30.11–1.12.2026, plik `shorsty.rtf` (lokalnie u reżysera); ocena Gemini
  przekazana przez reżysera 1.12.2026.
- YouTube Help, „Understand your YouTube content performance” — https://support.google.com/youtube/answer/12220281
- ContentStudio, „YouTube Shorts analytics: Diagnose retention, swipes, and subscriber gains” —
  https://contentstudio.io/blog/youtube-shorts-analytics-guide
- ISTAT, „L'uso della lingua italiana, dei dialetti e delle lingue straniere — Anno 2024” —
  https://www.istat.it/comunicato-stampa/luso-della-lingua-italiana-dei-dialetti-e-delle-lingue-straniere-anno-2024/
- Avvenire o raporcie ISTAT (53,6 % w 2024) —
  https://www.avvenire.it/attualita/litalia-dei-dialetti-sta-scomparendo-meno-di-un-italiano-su-10-lo-parla-in-famiglia_103753
