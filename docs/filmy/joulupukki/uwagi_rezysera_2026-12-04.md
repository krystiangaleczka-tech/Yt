# Joulupukki — poprawki z 4.12.2026: tempo w ujęciu, ciągłość, cały film według wytycznych i Gemini

Reżyser obejrzał cały film i napisał:

> „prawie w każdym ujęciu na początku się mało dzieje i im bliżej końca, tym bardziej przyspiesza, aż na 0,5 s przed
> końcem dzieje się kilka akcji albo jedna bardzo szybko … często sceny są bardzo dziwnie poobcinane: kończy się scena
> n−1, a scena n się tak jakby zaczyna na nowo, a nie jest kontynuacją sceny n−1 (nawet jeśli chodzi o kamerę,
> zbliżenie, postacie) … szczerze nigdzie nie ma zapisanej tej spójności i ciągłości scenariusza i ujęć? … w ujęciu
> 30/44 kozioł jest 2:37.96, a w 2:38.16 już go nie ma … takich sytuacji być nie może … przejrzyj wszystkie ujęcia
> i skonfrontuj je z moimi wytycznymi i Gemini”.

Studio `prj_b85e1236437442b2`: {{STUDIO}}. Renderu końcowego, commita ani pushu nie robiłem.

## 1. Odpowiedź na pytanie o zapis ciągłości

Szczerze: **nie było go**. Zasada była zapisana ogólnie — Wytyczne 0 pkt 2 („pierwsza klatka ujęcia = ostatnia klatka
poprzedniego”), 1.2 („nic nie bierze się znikąd”), 1.6 — ale żadne ujęcie nie mówiło, *jak* wynika z poprzedniego,
i nic tego nie sprawdzało. Kontrola ciągłości w Studio sprawdza księgę świata (kto żyje, co zasiane), nie to, kto stoi
na scenie w ostatniej i pierwszej klatce. Dlatego kozioł mógł zniknąć na cięciu „zderzenie” → „koniec2”.

Teraz:
- **zapis** w rozpisce (`ujecia/dane.py` → `CIAGLOSC_UJEC`): dla każdego z 34 ujęć z kwestią — **ciąg** (to samo
  miejsce i chwila; 8 ujęć) albo **skok** z łącznikiem (co przenosi widza), wejście i wyjście; `PRZEMIANY` (zmiany
  stroju na oczach widza), `WEJSCIA_W_UJECIU` (kto wolno wejść w trakcie). Tabela niżej (sekcja 3);
- **kontrola** `output/joulupukki/kontrola_ciaglosci.py`: 12 klatek na sekundę, układ sceny bez rysowania — lalka nie
  znika i nie pojawia się w kadrze bez drogi, nie zmienia stroju poza zapisaną przemianą, a na cięciu „ciąg” wszyscy
  z ostatniej klatki są w pierwszej klatce następnego ujęcia (ten sam arkusz, ±70 px). Raport:
  `kontrola_ciaglosci.md`. **Wynik: 0 błędów.**
- zasada na stałe: Wytyczne **1.35**, Dziennik poprawek (4 wiersze), lista kontrolna dziennika pkt 12.

## 2. Tempo w ujęciu: skąd brało się „mało na początku, dużo na końcu”

Przyczyna była w kodzie, nie w pojedynczych ujęciach: chwile zdarzeń liczyły się z tempa rozpiski i przekładały na
krótsze prawdziwe nagranie lektora. Akcja kwestii ściskała się do 1,47 raza i rozjeżdżała ze słowami o 0,2–1,2 s,
a początek ujęcia czekał pustą sceną na pierwsze słowo. Teraz:
- każda chwila zdarzenia to prawdziwa chwila słowa w nagraniu (Whisper, `sl(klucz, słowo)`); oś akcji = oś Studio;
- **akcja od pierwszej klatki w 26 ujęciach** (sekcja 4);
- gagi mają czas przed cięciem: „korva” +1,2 s (gag zaczynał się na cięciu), „b_pytanie” −0,4 s (puste sekundy),
  tabliczki odjeżdżają przed cięciem, nie w jego trakcie;
- opisy ujęć w Studio przepisane: 130 sekund przeliczonych na słowa nagrania, 26 opisów od nowa lub uzupełnionych;
- efekty dźwiękowe przerobionych ujęć od nowa (327 zdarzeń), bez nowych rodzajów dźwięku.

Pomiar ruchu (każda klatka ujęcia, udział pikseli, które się zmieniły; klatki cięć kamery się nie liczą):

{{POMIAR}}

## 3. Zapis ciągłości — każde cięcie

| # | ujęcie | rodzaj | łącznik (przy skoku) | wejście | wyjście |
|---|---|---|---|---|---|
{{TABELA}}

## 4. Co poprawione na granicach ujęć

- **Hak, tytul → b_wigilia → b_prog → b_nazwa → b_pytanie** (ciągi): kurtyna rozsuwa się na gotowy pokój z całą
  rodziną (wcześniej pokój budował się i rodzina pojawiała się znikąd); dziewczynka kończy „b_wigilia” z dłonią na
  klamce i od tej dłoni zaczyna się „b_prog”; w progu najpierw ciemna sylwetka kozła w zamieci (próg nie stoi pusty
  przez 2 s), tata bierze miotłę spod ściany, a kozioł odwiesza ją na wieszak; „b_nazwa” zaczyna się od kozła
  z chochlą; kozioł z garnkiem idzie do drzwi i z tych samych drzwi wychodzi do sań w „b_pytanie”; na końcu kamera
  jedzie do okna, a zamieć gęstnieje w wir pod „Finland, 1800s”.
- **Akt I, wies → stroj → drzwi → stol → psoty**: ta sama piątka chłopaków od drogi do domów. We wsi dokazują od
  pierwszej klatki i wybiegają w prawo do obory (wcześniej wyskakiwali już jako kozły, a w oborze przebierali się od
  nowa); BANG! wrót obory, pies ucieka. W oborze wpadają z lewej (ten sam kierunek), chłopak przebiera się na oczach
  widza, reszta w dwóch kłębach siana; w „drzwi” ta sama piątka w tych samych strojach już brnie przez zaspy; w izbie
  dwa kozły otrzepują się ze śniegu z FLUMP!; na podwórze wylatują z izby po beknięciu, a za nimi ten sam gospodarz.
  Między scenami aktu I twarde cięcie na gotową dekorację (bez czarnego ekranu i budowy od pustego płótna).
- **Akt II, ojciec → zloto → pończochy**: ojciec wbiega przed dom od pierwszej klatki; w „zloto” córki chowają się, ojciec wychodzi w prawo,
  biskup wbiega z lewej; w „pończochach” sakiewka z „zloto” wpada przez okno i turla się po podłodze od pierwszej klatki.
- **zderzenie → koniec2 → ameryka** (przykład reżysera, 30/44): kozioł zostaje do końca „koniec2” i macha biskupowi
  kijem (BYE!); statek odpływa za lewą kulisę i w „ameryka” wpływa z prawej nad dachy — ten sam kierunek ruchu.
- **korva → koniec3** (ciąg): to samo zbocze pod uchem, ten sam kozioł; zmierzch zapada w ujęciu (wcześniej skok
  światła na cięciu), kozioł nurkuje w zaspę na widok sań.
- **puk → grzeczne → nazwa → b_koniec**: drzwi, w które Joulupukki puka, otwierają się na pokój z haka; rodzina, worek,
  kubek glögi i kot przechodzą przez trzy ujęcia; w „b_koniec” Joulupukki odmawia kubka, wychodzi w zamieć, puka
  jeszcze raz i wraca z rogami (wcześniej puenta zaczynała się od pustych drzwi).

## 5. Decyzja: jedna przemiana biskupa

Wcześniej biskup przemieniał się w Mikołaja na pokładzie w „koniec2” i drugi raz na dachu w „ameryka”. Zostawiłem jedną
przemianę — na dachu w Nowym Jorku, na »Santa Claus« (tam są Twoje markery z 3.12: „3× go obróć, lepsze efekty”).
W „koniec2” zostaje zapowiedź bez przebrania: tabliczka NICHOLAS → SANTA CLAUS, cień brzuchatego Mikołaja na żaglu,
czerwone żagle. Jeśli wolisz przemianę na statku — powiedz, przeniosę ją i zdejmę z dachu.

## 6. Konfrontacja z oceną Gemini (wiążąca)

| Gemini | Stan | Gdzie / dowód |
|---|---|---|
| Akt I: zapowiedź chaotyczna | poprawione 3.12, sprawdzone 4.12 | wycinki pokazują szczyt akcji; po przeróbkach „stroj”, „stol”, „psoty” nadal trafiają w maskę i rogi, THWACK, sanie z gospodarzem |
| Pokój składa się powoli | poprawione 4.12 | kurtyna rozsuwa się na gotowy pokój z całą rodziną w ruchu |
| ALCOHOL FREE mała | poprawione 3.12 | etykieta pogrubiona, garnek i kubek większe |
| „Finland, 1800s” statyczne | poprawione 4.12 | kamera jedzie do okna, zamieć w wir, potem wieś zapala się gotowa z chłopakami w ruchu |
| Postacie „pływają” | poprawione 3.12 | skala lalek wobec mebli; kontrola układu we wszystkich klatkach |
| Szara plansza 1928 | poprawione 3.12 | papierowa fotografia w sepii „Tammela, 1928” |
| Jednostajny marsz | poprawione 3.12 i 4.12 | kozły na lodzie każdy swoim krokiem; w „drzwi” banda już idzie od pierwszej klatki |
| Akt II: ściemnienia | poprawione 3.12 i 4.12 | twarde cięcia między scenami (akty II–IV 3.12, akt I 4.12) |
| Wolny biskup | poprawione 4.12 | „myra”: mewa krąży od pierwszej klatki; „zloto”: biskup wbiega od pierwszej klatki |
| Statyczny kominek | poprawione 4.12 | „pończochy”: sakiewka spada, turla się, monety się sypią od pierwszej klatki |
| Sztywny SLAP | sprawdzone 4.12 | zamach ręką → PLASK i tabliczka SLAP!, heretyk się odchyla (klatki 3,0–3,5 s) |
| Wolna łódź | poprawione 3.12 | marynarze biegną, łódź odpływa i maleje ku horyzontowi |
| Biskup przesuwa się po elementach | poprawione 3.12 | „zderzenie”: biskup staje z boku domu |
| Żagiel dotyka drzewa | sprawdzone 4.12 | w „bari” nie ma drzewa przy żaglu; w „koniec2” statek przepływa przed drzewem w bliższym planie, nie zahacza |
| Akt III: Nast — sklejka | poprawione 3.12 | przyczyna i skutek: guzik → czoło Nasta → gwiazdki |
| Szkoła — czekanie | poprawione 3.12 i 4.12 | cięcie na dzieci; Mikołaj wychodzi z otwartych drzwi od pierwszej klatki |
| ON AIR nic nie robi / dotyka krawędzi | poprawione 3.12 i 4.12 | radio niżej (3.12); lampka zapala się z błyskiem na »1927«, gdy rusza audycja |
| Wolna droga do rogów | poprawione 3.12 i 4.12 | sanie od pierwszej klatki; zmierzch zapada w ujęciu, kozioł nurkuje w zaspę |
| Akt IV: pół-postacie przy brzegach | poprawione 3.12 i 4.12 | plany przesunięte; w „puk” Joulupukki cały w kadrze od pierwszej klatki |
| POST zasłonięty | sprawdzone 4.12 | koperty przelatują przed szyldem po 0,2–0,3 s; szyld czytelny przed i po (5,4 i 6,6 s) — jeśli to dla Ciebie za dużo, odsunę koperty |
| Czerwone wiaderko przy krawędzi | poprawione 3.12 | strażak wbiega zza kadru z wiaderkiem (krawędź tylko w ruchu wejścia) |
| Kamera zjeżdża na deski | poprawione 3.12 | „puk”: plan średni, kamera idzie z nim |
| KNOCK za późno | poprawione 3.12 i 4.12 | tabliczka z pierwszym uderzeniem; w „b_wigilia” odjeżdża przed cięciem |
| Tabliczki ucięte | poprawione 3.12 | zapas od krawędzi 36 px |
| 30 s statyki przed puentą | poprawione 4.12 | „grzeczne → nazwa → b_koniec” jako ciąg: dzieci, mama z kubkiem, kot, Joulupukki wychodzi i wraca |
| Cięcie albo najazd co 2–4 s, mniej martwych sekund | poprawione 3.12 i 4.12 | cięcia na słowach; akcja od pierwszej klatki; „b_pytanie” −0,4 s |

## 7. Kontrole

{{KONTROLE}}

## 8. Czego nie sprawdziłem i co do Twojej decyzji

- Markery z 3.12 stoją na sekundach starej osi. Zdarzenia przesunęły się na prawdziwe słowa nagrania (np. „b_prog”:
  rogi 5,7 → 4,5 s, gag 9,0 → 7,4 s; „stol”: gag 8,0 → 5,7 s), więc kreska markera może teraz stać obok zdarzenia,
  które zaznacza. Każde zdarzenie z markera jest w ujęciu — sekundy są w opisie ujęcia w Studio.
- Przemiana biskupa — sekcja 5.
- Koperty przed szyldem POST — sekcja 6.
