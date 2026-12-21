# Publikacja: miniaturka, tytuł, napisy i Shortsy

Co się dzieje z filmem po renderze końcowym. Render i decyzję o publikacji ma reżyser; wykonawca przygotowuje plik,
napisy, opis, miniaturki, tytuły do testu i Shortsy, a wszystko zapisuje w `output/<film>/publikacja/PUBLIKACJA.md`.
Wzory: „Pierwszy cesarz” (`output/pierwszy-cesarz/publikacja/PUBLIKACJA.md`: ustawienia kanału i przesyłania wspólne
dla wszystkich filmów) i „Bonnie and Clyde” (24–26.11.2026, gałąź `bonnie-i-clyde`).

## Kolejność

1. **Plik na YouTube**: klipy renderu końcowego z `FILM=1` (1440p, CRF 21 — przy CRF 18 ziarno papieru dawało 40 Mbit/s),
   potem `zloz.py` (lektor, muzyka 0,8, efekty 1,0 jak w Studio; −16 LUFS). Dane pliku do `PUBLIKACJA.md`.
2. **Napisy** EN i PL jako pliki `.srt` (`napisy_yt.py`). W obrazie nie ma wypalonych napisów (Wytyczne 1.13), więc te pliki
   są jedynymi napisami — wgrywa się oba.
3. **Opis z rozdziałami**: rozdziały to początki aktów na siatce renderu końcowego, zaokrąglone w dół do sekundy, pierwszy
   0:00; w Studio YouTube wyłącz rozdziały automatyczne. Stała część „How this video was made” (wszystko rysowane kodem,
   lektor to klon głosu autora). Trzy hasztagi na końcu (YouTube pokazuje je nad tytułem).
4. **Miniaturki i tytuły** do testu A/B (Wytyczne 5 i niżej).
5. **Przypięty komentarz**: fakt, którego nie ma w filmie, i pytanie do widzów.
6. **Ustawienia**: nie dla dzieci, bez ograniczenia wiekowego (śmierć pokazana w teatrze cieni i śladami), kategoria
   Edukacja, ekran końcowy na ostatnim ujęciu (podziękowanie) tak, żeby nie zasłaniał lalek. Najpierw Niepubliczny:
   sprawdź 1440p (YouTube liczy wyższe jakości po kilkunastu minutach), rozdziały i napisy; potem Zaplanuj.
7. **Shortsy** z renderu końcowego, jeden dziennie od publikacji (niżej).
8. **Wyniki** po 7 i 28 dniach (niżej).

## Tytuł

- Przed propozycją tytułu szukaj na YouTube dokładnego brzmienia (sortowanie po dacie, ostatni miesiąc) — reżyser pyta
  „jesteś pewny?”, a wyszukiwarka nieraz odwracała pierwszy wybór.
- **Most z gorącego tematu działa tylko po stronie, której szukają ludzie.** Po premierze GTA 6 (19–20.11.2026) gracze
  szukali zakończenia gry, więc tytuł zaczyna się od „GTA 6's Ending…”, a nie od „the real story behind” (takie tytuły miały
  3–6 wyświetleń). „Before GTA 6” odpada, kiedy gra już wyszła — brzmi, jakby film powstał przed premierą. Gra może być w tytule
  i hasztagu, ale nie w grafice miniaturki (znak towarowy).
- Jedna zmiana na test: rozpoznawalna część tytułu zostaje (wzór ciekawości, „Told in Paper Theatre”), zmienia się jedno.
- **Typ tytułu rotuje** (reżyser 8.12.2026): nowy film bierze inny typ tytułu niż poprzedni (pytanie, „X vs Y”, zdanie
  z akcji, paradoks, liczba i stawka, cytat, „jak” albo „dlaczego”), Shorts — inny niż poprzedni Shorts. Zakładka Filmy nie
  może wyglądać jak jeden wzór z podmienionym nazwiskiem (Oryginalność 5). Punkt wyżej o jednej zmianie dotyczy wariantów
  testu tego samego filmu.

## Test A/B (Test & Compare)

- Najwyżej 3 warianty. Nowa miniaturka zastępuje wariant, nie dochodzi — test trzeba zatrzymać i założyć nowy.
- Para tytuł + miniaturka: każdy tytuł z miniaturką, która pokazuje to, co obiecuje („GTA 6's Ending vs What Really Happened
  to Bonnie and Clyde” + plakat z zasadzki; „One Joke Photo Made Bonnie & Clyde America's Most Hunted Couple” + ciemnia ze
  zdjęciem z cygarem).
- Wpisuj od pary 1 — pierwsza zostaje, gdy test nie wyłoni zwycięzcy. Przy ok. 120 wyświetleniach miniatury na wariant
  zwycięzcy nie będzie; nie oceniaj wariantów po jednym dniu.

## Shortsy

Wybór tematu i kąta Shortsa, nasycenie tematu w tygodniu, zimne otwarcie i odczyt wyników: rozdział „Shortsy: szukanie
tematów z szansą na zasięg” (`11_SHORTSY_TEMATY.md`). Kolejność pracy nad własnym Shortsem w pionie, karta odcinka,
prognoza w ciemno i plan eksperymentów z otwarciem: rozdział „Shorts od A do Z” (`12_SHORTS_OD_A_DO_Z.md`).

Shortsy tnie się z renderu końcowego skryptem `shorts.py` filmu (wzory: `output/pierwszy-cesarz/shorts.py`,
`output/powstanie-japonii/shorts.py`, `output/bonnie-i-clyde/shorts.py`, najnowszy: `output/szamil-diuna/shorts.py` na gałęzi
`dune` — z klipów i ścieżek, zimne otwarcie, kurtyna do szczeliny), a nie składa w Studio: silnik teatru rysuje kadr
16:9, a render ma zatwierdzony obraz i miks. Kolejne Shortsy to wpisy w `SHORTS` (od/do ujęcia, środek wycinka, zaczepka).

- **20–30 s** (reżyser 8.12.2026), bez statycznej sceny po 7–10 s w jednym wnętrzu. Wcześniej najwyżej 60 s (reżyser
  24.11: „skróć do minuty, przecież to na YT”), a Shorts cięty z filmu 25–30 s (2.12).
- **Pętla bez szwu**: od 8.12 koniec to twarde cięcie równo z finałowym gagiem albo zdaniem puenty, a ostatnia klatka
  przechodzi w pierwszą. Wcześniej Shorts zaczynał się od zasuniętej kurtyny, która się rozsuwa, i kończył jej zasunięciem
  (reżyser 20.11: „niech film się zaczyna, że jest kurtyna i rozjeżdża, żeby był taki infinite”).
- **Zaczepka nie wyprzedza obrazu** (8.12): jeśli obraz dochodzi do puenty dopiero po ok. 4 s, napis u góry jej nie
  zdradza — zaczepka pyta, obraz odpowiada.
- **Scena duża, rozmycia mało** (8.12): rozmyte tło wokół obrazu najwyżej jako wąski margines; scena zajmuje możliwie dużo
  ekranu, a napisy i zaczepka stoją w bezpiecznych marginesach nad przyciskami i opisem YouTube (rozdział 12, etapy 6–7).
- **Ciąg akcji, przyczyna przed skutkiem, bez scen rozmowy** (reżyser 23.11 o wężu w „Synu słońca”: najpierw Susanoo niszczy
  pola ryżowe, potem zejście na linkach i od razu kadzie z sake — rozmowę ze starcami wyciąć). Shorts z całego filmu ma „ręce
  i nogi” (24.11): każde zdanie wynika z poprzedniego, zaimki mają poprzednika.
- **Tylko pełne zdania lektora**, cięcie tylko w pauzie nagrania ≥ 0,3 s. Lektor nie wchodzi przed ok. 0,9 s Shortsa — szelest
  rozsuwanej kurtyny (0,1–0,95 s) zagłusza pierwsze słowo (Whisper usłyszał „The missing five states” zamiast „Police in
  five states”).
- **Nie kończ na kurtynie aktu z filmu**: tabliczka następnego aktu zjeżdża, zanim kurtyna się domknie — koniec najpóźniej
  1,5 s przed nią i własna kurtyna Shortsa (od 8.12 zamiast kurtyny twarde cięcie na puencie).
- **Kadr**: pionowy wycinek z kadru 16:9; „Bonnie and Clyde” nie ma wypalonych napisów, więc wycinek ma pełną wysokość
  (1883 × 1440) — lalki stoją na samym dole sceny. U góry zaczepka (2 wiersze, „THE REAL ENDING / OF BONNIE & CLYDE”), pod
  pasem obrazu własne duże napisy cięte na oddechach lektora (`podzial`, gdy automat tnie źle). Kadr sprawdza arkusz klatek
  co 0,5 s (`--proba`), bo szeroka scena gubi postacie przy brzegach.
- **Kontrola**: każdy Shorts przez Whispera (`.venv-align`, model small, `HF_HUB_OFFLINE=1`); głośność jak w filmie. Plik
  ponad 30 MB nie dojdzie na telefon — obok lżejsza kopia `*_lekki.mp4` (ok. 3,2 Mb/s).
- **Publikacja**: w Studio YouTube → Shorts → Powiązany film = długi film; tytuł i opis w `PUBLIKACJA.md` (pierwsze zdanie
  opisu to fakt z Shortsa, dalej „The whole story in N minutes, told in paper theatre: see the related video.”); jeden dziennie,
  najpierw ten, który łapie gorący temat.

Shorts „skok” z „Imama” (2.12.2026, gałąź `dune`, `output/szamil-diuna/shorts.py`; reżyser: „zrób mi shortsa z imam i po
części użyj naszych umiejętności z A do Z shorts”) — z rozdziału 12 wzięty wybór z popytem, fakty w karcie, otwarcie typu A,
klamra, kontrola i prognoza w ciemno. Lekcje:
- **Bez renderu końcowego na dysku** Shorts składa się z klipów ujęć (`build/klipy_*`, FILM=1) i ścieżek (`lektor_*`, muzyka,
  efekty) z tym samym miksem co `zloz.py` — te same piksele i ten sam dźwięk, a 2 GB pliku filmu nie trzeba odtwarzać.
- **Zimne otwarcie z jednego zdania kwestii**: z nagrania bierze się pełne zdanie i przesuwa w czasie (`glos`: od, do,
  przesunięcie; `tekst`: jego napis), żeby padało na ruchu (skok nad bagnetami w 1. sekundzie z „He leapt clean over the
  soldiers' heads”); w opowieści to samo ujęcie dostaje pierwsze zdanie. Zaimek bez poprzednika w zimnym otwarciu jest
  pytaniem („kto to?”), w opowieści już nie wolno.
- **Koniec sceny w filmie gaśnie** (`render.CIEMNO`, 0,35 s): część kończąca się na końcu sceny dała całą czarną klatkę na
  sklejeniu i czarną szczelinę kurtyny w ostatniej klatce (szew pętli) — taka część kończy się 0,35 s wcześniej, a część od
  początku sceny zaczyna się ok. 0,15 s później. Ostatnią klatkę i sklejenia sprawdza się w gotowym pliku, nie tylko w próbie.
- **Napis w dwóch równych wierszach**, nie zachłannie („Then, the story goes, | Shamil jumped.” zamiast „…Shamil |
  jumped.”), i ręczny `podzial` tam, gdzie kawałek miałby trzy wiersze albo cięcie w środku wyrażenia.
- **Wersja 2 po „nudny” i Gemini** (2.12.2026, 45 → 30 s): Shorts z filmu to **25–30 s jednej linii akcji**, bez zdań
  z datą i bez przedstawiania postaci; **żaden ruch dwa razy** (zimne otwarcie ze skokiem, który wraca w opowieści,
  spowalnia); **hasło tytułu długiego filmu** (tu: Dune) w zaczepce od 1. klatki i w ostatnich zdaniach; **koniec na
  pytaniu-haku filmu** („So what is a war fought in the snow doing on a desert planet?”) z planszą jednego słowa i gagiem,
  potem **twarde cięcie** pod pętlę zamiast kurtyny. Kwestia musi mieć swój obraz: `lektor` kładzie nagranie jednego
  ujęcia na obraz innego (pytanie z rzeki na pustynię, która zapada się w śnieżne góry), `plansza` wpuszcza w pas
  papierową tabliczkę na nitkach. Szczegóły i oceny: dziennik poprawek (rozdz. 13).

### Shorts rysowany od zera w pionie (wzór: „Grunwald 1410”, 28.11.2026)

Reżyser przysłał Shorts „France vs England” (GeoGlobeTales, 16 mln wyświetleń): mapa, małe postacie, gag co kilka sekund,
i zapytał, czy robimy takie „z inną szatą graficzną”. Taki Shorts nie jest wycinkiem z filmu, tylko własną produkcją
(gałąź, rozpiska, księga, Studio, kontrola) — przepis jak w filmie, z tymi różnicami:
- **Silnik w pionie**: `papier.py` z `W, H = 720, 1280` (ta sama geometria, `ROZDZIELCZOSC=1920` → 1080 × 1920). Rama teatru
  jest stałą nakładką: lambrekin z zaczepką u góry, otwór sceny długi w dół (y 118–1000), pod lampkami rampy duże napisy
  na kremowym pasku, na samym dole szyld (reżyser 28.11, zaznaczył na zrzucie pusty pas pod napisami: „chcę, abyś
  wydłużył ten widok”, „napisy trochę niżej od tych kropek żółtych”). Kurtyna rozsuwa się na starcie i zasuwa na końcu (pętla;
  od 8.12 koniec to twarde cięcie na puencie).
- **Rytm Shortsa**: 20–30 s (od 8.12; wcześniej najwyżej 60 s), lektor prawie bez przerw (oddech 0,2 s, pauza
  0,25–0,6 s, klon szybciej o 8 %), gag na słowie, które obraz bierze dosłownie, albo w krótkiej pauzie; wydarzenia
  stoją na słowach z prawdziwego nagrania (`slowa.py`: znaczniki słów Whispera → `sl("słowo")`).
- **Mapa z papieru** to jeden sklejony arkusz (krainy, nazwy, położone pasy), a osobno tylko to, co się w tej chwili rusza —
  kilkanaście pełnych arkuszy mapy na klatkę rysowało się ok. 6 s, sklejony arkusz ok. 0,6 s.
- **Pole w pionie**: przedplan to niski pas przy rampie; wysoki arkusz trawy zasłaniał całe pole, konie i armie (pierwszy
  arkusz klatek). Dalekie wzgórza niskie, żeby było widać niebo i słońce na nitce.
- **Zawieszki** pilnują same, żeby zostać w otworze sceny (pod frędzlą lambrekinu, z dala od boków: `scena_gr.w_otworze`).
- **Słowa, które klon czyta niejednoznacznie**: każdą kwestię sprawdza Whisper zaraz po nagraniu — „a Polish duke” Whisper
  usłyszał jako „a Polish Jew”; zmiana słowa („prince”) i nowe nagranie, zanim cokolwiek pójdzie do reżysera.
- **Studio**: projekt z sekwencją 1080 × 1920 (operacja osi `set_sequence`), obraz ujęć to klipy mp4 (`studio_gr.py klipy`),
  bez podglądu na żywo; `kontrola_filmu.py` to rozpoznaje i sprawdza klip przy każdym ujęciu.

Drugi Shorts tego wzoru („USA vs Great Britain — When the White House Burned”, 29.11.2026, gałąź `bialy-dom`) powstał
z kopii katalogów „Grunwaldu” w kilka godzin. Lekcje:
- **Kąt od razu przy temacie**: reżyser podał temat jednym zdaniem; trzy kąty z faktami (pytanie z wyborem, polecany
  pierwszy) i od jego wyboru cała praca bez dalszych pytań — rozpiska, lektor w tle, rysunek, dźwięk, Studio.
- **Tabliczka ma stałą wielkość na ekranie**: na powiększonej mapie (kamera 2×) tabliczki z „Grunwaldu” wychodziły za kadr.
  `scena_bd.zawieszka` liczy powiększenie planu tabliczki (`st.cam.mag(p)`) i zmniejsza ją do wielkości z kamery ok. 1,3,
  a za długą do 600 px ekranu.
- **Klon dokleja koniec**: Chatterbox dopowiedział po kwestii „And (the Capitol)…” (raz przy jednym ziarnie, raz przy
  drugim). Whisper ze znacznikami słów (`slowa.py`) pokazuje słowo po ostatnim słowie kwestii; nagranie przycina się w ciszy
  przed nim (pomiar głośności co 10 ms), zapis w json kwestii („przyciete”), potem `uciecia_lektora.py` bez uwag. Nazwy
  własne do wymowy (`WYMOWA`): „Bladensburg” → „Blaydensburg”, „McHenry” → „Mac Henry”, „Dolley” → „Dolly”.
- **Wnętrze buduje się na tle**: dekoracja, która wyrasta od dołu, w pierwszej klatce nie zasłania jeszcze niczego — bez
  tylnej ściany teatru (ciemny papier za sceną) klatka była czarna (koniec świata).
- **Rzecz na brzegu stoi przed wodą**: fort na planie za arkuszem wody znikał pod nim; ląd na brzegu ma plan bliżej niż woda.
- **Studio uruchamia się z powłoki**, gdy `preview_start` i panel terminala nie mają dostępu do katalogu Dokumenty (EPERM):
  `npm run dev` w tle z katalogu repozytorium.

Trzeci Shorts („Zjednoczenie Włoch”, 30.11.2026, gałąź `zjednoczenie-wloch`) — reżyser: „więcej shotów z mapy świata, bo jest
jej za mało, więcej animacji à la After Effects… szczególnie przejść, postaci, mowy” (wzór: „France vs England”). Lekcje:
- **Mapa świata z lotem kamery** (`mapa_it.py`): kontury Natural Earth 1:110m (domena publiczna, plik w `dane_mapy/`), trzy
  arkusze papieru (świat 8 px, Europa 46 px, Włochy 300 px na jednostkę) z mipmapami, kamera mapy `MapaKam(lon, lat, z)`
  liczy tło całej klatki (`Stage.tlo`, ok. 0,03 s) i przenika arkusze przy zmianie; lot `lot()` powiększa logarytmicznie,
  a punkt docelowy rośnie w miejscu. Państwa historyczne to regiony z ręki (po rzekach i grzbietach) przycięte lądem kraju —
  każdy kawałek jest osobnym wycinkiem, więc wyskakuje, zmienia barwę z pierścieniem fali i „+1”, odlatuje (Nicea, Sabaudia).
  Na mapie 6 z 12 ujęć, każde inne podejście (lot ze świata, Europa, północ z bliska, Południe, cały but, infografika).
- **Znaki à la After Effects** (`scena_it.py`): wyskok z odbiciem i ściśnięciem (`pop`), tabliczka-okrzyk bez nitki (`tab`),
  dymek z tekstem pisanym na oczach (`dymek`, 26 znaków/s, rozmiar z całego tekstu), czat jak w grze (`czat`), „+1” z poświatą,
  pierścień fali, licznik z wyhamowaniem, kreślona strzałka z grotem, smuga ruchu, usta lalki w mowie (`lalka(mowi=…)`).
  Każdy znak zapisuje się w `ZNAKI`, więc efekty dają mu dźwięk same (pop, stukanie liter, moneta przy „+1”).
- **Przejścia** (`render.PRZEJSCIA` z `dane.PRZEJSCIE`): przelot w głąb, spalenie papieru od brzegów, pierścień światła,
  przetarcie z rozmyciem ruchu — liczone na granicy ujęć z klatek obu ujęć; ta sama mapa bez przejścia (ciągłość).
- **Zimne otwarcie i pętla**: kurtyna uchylona od klatki 0 i rozsunięta w 0,35 s, lektor od 0,3 s; na końcu obraz ostatniego
  ujęcia maleje jak zdjęcie nad Włochami, kamera odlatuje na mapę świata, kurtyna uchyla się do tej samej szczeliny.
- **Puenta przed cięciem**: gag „po kwestii” w ujęciu o długości z nagrania potrafi wypaść za cięcie albo za odlot (cztery
  puenty w pierwszym przeglądzie) — chwile gagów liczyć od słów i ograniczać do `T − 1,2 s`, sprawdzać przeglądem co 0,5 s.
- **Imię, którego klon nie powie**: „Metternich” trzy razy źle („Metronik”, „mecanic”, „Astrosmetto, Nick”), „Sicily and
  Naples” zlewane w „Sicily in Naples” — zamiast walczyć pisownią, kwestia bez trudnego słowa („Austria's chancellor…”, imię
  na podpisie) albo z wyraźnym spójnikiem („Sicily, then Naples”).
- **Dysk**: `SPRAWDZ=1` w `lektor_en.py` ściąga Whisper large (3 GB) — przy pełnym dysku nagrywaj z `SPRAWDZ=0` i sprawdzaj
  lokalnym Whisperem small (`.venv-align`, `HF_HUB_OFFLINE=1`).
- **Kontrola filmu**: na gałęziach Shortsów `scripts/kontrola_filmu.py` liczy przerwę bez akcji do końca Shortsa i czyta
  `scena*.py`; nazwy funkcji jak w dekoracjach innego filmu (`miasto`, `tablica`) kontrola bierze za cudzy wycinek — nazywaj
  własne inaczej.

## Wyniki

- Czytaj po źródłach ruchu (reklama a ruch organiczny) i po unikalnych widzach: „Bonnie and Clyde” miał po 36 h
  24 wyświetlenia, ale ok. 5 osób.
- Oceniaj po 7 i 28 dniach; wnioski o długości i otwarciu — Podręcznik → Rytm („Początek filmu”, „Wyniki „Bonnie and Clyde””).
- Reklama dopiero wtedy, gdy ruch organiczny trzyma po 30 s co najmniej ok. 60 % (Rytm).
