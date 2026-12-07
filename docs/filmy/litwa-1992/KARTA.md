# Karta Shortsa: Litwa 1992 — brąz w koszulkach Grateful Dead

Kopia szablonu `docs/podrecznik/szablony/karta_shortsa.md`. Kolejność i zasady: Podręcznik → „Shorts od A do Z”
(`docs/podrecznik/12_SHORTS_OD_A_DO_Z.md`).

Paper History · lektor EN · pion 1080 × 1920 · cel ok. 57–60 s (najwyżej 60) · gałąź `litwa-1992` · Studio `prj_131a2330628f401a` —
w studio.json · wzór silnika `zjednoczenie-wloch` · typ otwarcia z planu eksperymentów **A** (próbka: A i B)

## Etapy

- [x] 1. Kandydaci — wybór reżysera: „Wybierz najlepszy” (1.12.2026) → Litwa 1992 (`docs/shortsy/kandydaci_2026-12-01.md`)
- [x] 2. Fakty od końca
- [x] 3. Puenta, konflikt, dwa otwarcia, tytuł
- [x] 4. Lektor i obraz → rozpiska `dane.py`, księga, kontrola ciągłości bez błędów wagi 3
- [x] 5. Próbka otwarć w Studio — wybór: oba jedno po drugim, za oceną Gemini („Zawsze się słuchaj osądu Gemini”, reżyser
  1.12.2026): hak A, potem paradoks B; „Czego chcesz się teraz dowiedzieć?” → bez odpowiedzi
- [ ] 6. Produkcja: rysunek, lektor, dźwięk (próbka nowego rodzaju), Studio, recenzja, dziennik, `kontrola_filmu.py` 0 błędów
- [ ] 7. Kontrola jak na telefonie
- [x] 8. Publikacja: plik 1080 × 1920 i PUBLIKACJA.md gotowe (2.12.2026, „Daj mi klip do uploadu”) — wgrywa reżyser
- [ ] 9. Prognoza w ciemno — zapisana [data], przed statystykami
- [ ] 10. Wyniki 2 h / 24 h / 72 h / 7 dni i jedna decyzja na następny Shorts

## 1. Historia

- Po filmie widz umie odpowiedzieć na pytanie: „Dlaczego Litwini odebrali olimpijski brąz w koszulkach Grateful Dead?”
- Na początku widz zobaczy olimpijskie podium, na którym Litwini zrywają dresy, a pod spodem mają psychodeliczne koszulki
  z kościotrupem wsadzającym piłkę do kosza. Będzie chciał wiedzieć, dlaczego drużyna narodowa ubrała się jak na koncert
  rockowy. Na końcu pokażę mu to samo podium — i już wie: biedne, świeżo wolne państwo, zespół rockowy, który dał czek
  i koszulki, i mecz o brąz wygrany 82:78 z resztą drużyny ZSRR, w której grało czterech ich kolegów ze złotej drużyny 1988.
- Najbardziej zaskakująca decyzja, pomyłka albo skutek: gwiazda NBA puka do garażu, w którym próbują Grateful Dead —
  a koszulki zespołu stają się przebojem igrzysk, na których grał amerykański Dream Team.
- Dumna strona i flaga: Litwa 🇱🇹 (u Amerykanów — fani Grateful Dead) · popyt: najlepszy Shorts tematu 2,3 mln („After the
  USSR's breakup, Lithuania's basketball team couldn't afford the 1992 Olympics”), dalej 252 tys., 134 tys. · nasycenie
  w tym tygodniu: 0 Shortsów o tej historii; litewska kadra gra eliminacje i jej Shortsy mają 6–12 tys. [dane, 1.12.2026]
- Dlaczego ten kandydat, a nie inne: popyt i pusty tydzień naraz; Litwa była w „Grunwaldzie” (najlepszy start kanału,
  57,9 % obejrzało); otwarcie typu A da się zagrać samym ruchem papieru (zrywanie dresów); klamra pierwszy–ostatni kadr
  jest oczywista. Szczegóły i odrzucone tematy: `docs/shortsy/kandydaci_2026-12-01.md`.

## 2. Fakty

| Twierdzenie (tak, jak powie lektor) | Źródło (link i fragment) | Jak pokażę |
|---|---|---|
| „Lithuania won, eighty-two to seventy-eight” (puenta) | FIBA, mecz CIS–LTU 8.08.1992, 78:82 — https://www.fiba.basketball/en/history/320-mens-olympic-basketball-tournament/2539/games/16001-CIS-LTU; Land of Basketball, box score „Unified Team vs. Lithuania, 78-82, 3rd Place Game” — https://www.landofbasketball.com/olympics/box_scores/1992_uni_lit_1.htm (Marčiulionis 29 pkt, Sabonis 16 zbiórek) | tablica wyników 82–78, wsad Sabonisa, syrena |
| „…took their medals dressed for a Grateful Dead concert” | Wikipedia, „The Other Dream Team”: „The team wore their slam dunking skeleton tie-dye uniforms to accept their bronze medals.” — https://en.wikipedia.org/wiki/The_Other_Dream_Team | podium: Litwini zrywają dresy, pod spodem tie-dye (otwarcie A) i to samo podium na końcu |
| „…against what was left of the Soviet team: four of their old teammates” | składy: Wikipedia, 1988 (ZSRR: Volkov, Tikhonenko, Miglinieks, Belostenny, a z Litwinów Marčiulionis, Kurtinaitis, Sabonis, Chomičius) — https://en.wikipedia.org/wiki/Basketball_at_the_1988_Summer_Olympics_%E2%80%93_Men%27s_team_rosters; 1992 (Drużyna Zjednoczona: Volkov, Tikhonenko, Miglinieks, Belostenny) — https://en.wikipedia.org/wiki/Basketball_at_the_1992_Summer_Olympics_%E2%80%93_Men%27s_team_rosters | drużyna w czerwonych strojach „UNIFIED TEAM”, nad czterema z nich i czterema Litwinami tabliczki „1988 GOLD” |
| „In the semifinal, the American Dream Team crushed them” | Wikipedia, „The Other Dream Team”: „the U.S. ended up winning 127–76” | tablica 127–76, Litwin spłaszczony jak kartka |
| „The band wrote a check and let the team sell its shirts” | Snopes (Mostly True, 2021), za NBC Olympics 2012: „The band wrote a check for $5,000 but more importantly granted Lithuania the rights to sell a Dead t-shirt” — https://www.snopes.com/fact-check/grateful-dead-lithuania-basketball/ | czek „$5,000”, karton koszulek, „LICENSE TO SELL” |
| „Behind one garage door, the Grateful Dead were rehearsing” | Snopes za NBC 2012: Marčiulionis i Donnie Nelson „knocked uncertainly on the door of a nondescript garage in San Francisco… The Dead were trying out Beatles covers” | brama garażu jedzie w górę, czterej muzycy |
| „So its NBA star went knocking on doors in San Francisco” | Snopes za NBC 2012: Marčiulionis (Golden State Warriors) „donated some of the money from his $1.28 million Golden State contract… set out to raise the rest” | Marčiulionis puka do drzwi na stromej ulicy |
| „Tie-dye in Lithuania's colors, with a slam-dunking skeleton. Fans in Barcelona couldn't get enough.” | Snopes: koszulki w barwach Litwy (żółty, zielony, czerwony) z „Skullman” Grega Speirsa; rzecznik zespołu Dennis McNally: ok. 20 000 sprzedanych w pierwszym tygodniu (Times Recorder, 28.08.1992); NBC: „the t-shirt became the hit of the '92 Games” | stragan, koszulki znikają ze sznurka, licznik „20,000 SOLD IN A WEEK” |
| „Lithuania had just broken away from the Soviet Union. Moscow answered with a blockade, and the new country was broke.” | Wikipedia, „Soviet economic blockade of Lithuania”: 18.04–2.07.1990, ropa odcięta, gaz w ok. 84 % — https://en.wikipedia.org/wiki/Soviet_economic_blockade_of_Lithuania; deklaracja niepodległości 11.03.1990; NBC (za Snopes): „the nation was nearly bankrupt” | mapa: Litwa odrywa się od czerwonego ZSRR, szlaban „BLOCKADE”, skarbonka „$0” |
| Otwarcie B: „In 1988, he won Olympic gold for the Soviet Union. In 1992, he beat what was left of it.” | jak wyżej (składy 1988 i 1992, wynik 82:78); Sabonis w obu składach | Sabonis z dwoma medalami |

- Odpowiedź na pytanie widza jednym zdaniem: świeżo niepodległa, zbankrutowana Litwa pojechała na igrzyska dzięki zbiórce
  gwiazdy NBA, czekowi Grateful Dead i sprzedaży ich koszulek — i w tych koszulkach odebrała brąz wygrany z resztą ZSRR.
- Sporne albo legendarne: (1) ile zapłacił zespół — tylko 5000 dolarów i prawo do sprzedaży koszulek; większość zysków
  z koszulek sfinansowała Atlantę 1996 (NBC za Snopes), a nie Barcelonę → w kwestii: „wrote a check and let the team sell
  its shirts” (bez „paid for the trip”), w tytule nie „paid for”; (2) projektant Greg Speirs pisze, że koszulki były jego
  linią, nie strojem drużyny ani projektem zespołu → w kwestii „Tie-dye in Lithuania's colors, with a slam-dunking
  skeleton” bez autorstwa; (3) „garaż w San Francisco” — za NBC; (4) „door to door” to skrót od „set out to raise the rest”.
- Liczby, które się starzeją: brak (wszystkie z 1990–1992).
- Inscenizacja wymyślona przez nas (gesty, gagi, dymki): kurtki zrywane jednym ruchem na podium; wielki kościotrup za
  podium (na koszulkach był mały nadruk); „WAIT… WHAT?” Amerykanina; ćma ze skarbonki; drzwi „NO! / SORRY! / NOPE!” i kot;
  sąsiadka machająca z ciemnego okna i chłopak, który z okna żółtego domu zrzuca Marčiulionisowi piłkę na głowę (reżyser 1.12); dymek „NO WAY THESE GUYS ARE FAMOUS” (Donnie Nelson wspomina w NBC 2012, że
  Marčiulionis powiedział mu: „no way these guys are famous. They're terrible.”); czek w tie-dye; Litwin spłaszczony
  jak kartka; „HI…” między dawnymi kolegami; kościotrup przybija piątkę; „IT'S COMPLICATED.” w otwarciu B.

## 3. Puenta, konflikt, otwarcia, tytuł

- Ostatni obraz i ostatnie zdanie (klamra z pierwszym kadrem, zarazem pętla): to samo podium, Litwini w tie-dye z brązem,
  kościotrup wsadza piłkę; „That's why they took their medals dressed for a Grateful Dead concert.” (przy otwarciu B:
  „That's why he took his bronze in a Grateful Dead shirt.”); kurtyna uchyla się do szczeliny z pierwszej klatki.
- Konflikt: Litwa chciała zagrać na igrzyskach jako własne państwo (pierwszy raz po latach w drużynie ZSRR) · przeszkodziły
  blokada i pusty skarbiec · decyzja: gwiazda NBA zbiera pieniądze sama, puka do garażu Grateful Dead, a drużyna sprzedaje
  ich koszulki; na boisku — mecz o brąz z resztą ZSRR i dawnymi kolegami.

| Otwarcie | Typ | Pierwsze słowa EN | Pierwszy obraz i ruch (na którym słowie) | Pytanie, które ma się pojawić u widza |
|---|---|---|---|---|
| A | skutek przed przyczyną | „In 1992, Lithuania went up for Olympic bronze dressed for a Grateful Dead concert.” | klatka 0: podium w hali za uchyloną kurtyną, Litwini w zapiętych dresach; „bronze” — medal na szyję; „dressed” — trzej Litwini zrywają kurtki, pod spodem tie-dye; „Grateful Dead” — wielki kościotrup wsadza piłkę; Amerykanin: „WAIT… WHAT?” | Dlaczego drużyna narodowa odbiera medal w koszulkach zespołu rockowego? |
| B | paradoks pokazany rekwizytem | „In 1988, he won Olympic gold for the Soviet Union. In 1992, he beat what was left of it.” | klatka 0: wysoki Sabonis w czerwonym dresie CCCP w świetle reflektora; „gold” — złoty medal na szyję; „Soviet Union” — czerwona flaga; „1992” — dres obraca się w tie-dye; „beat” — brąz obok złota, podarta czerwona flaga pod nogami; „IT'S COMPLICATED.” | Jak można wygrać złoto dla kraju, a potem go pokonać? |

- Polecam **A**, bo bez dźwięku widać zdarzenie z postaciami (zrywanie dresów → psychodeliczne koszulki) i to ono jest
  obietnicą tytułu; B potrzebuje lektora, żeby zrozumieć paradoks dwóch medali. Plan eksperymentów każe teraz typ A.
  Wybór reżysera (po obejrzeniu w Studio, etap 5): […]
- Tytuł roboczy EN: „🇱🇹 Lithuania Won Olympic Bronze in Grateful Dead Shirts 🏀💀” (wyszukiwarka YouTube 1.12.2026:
  kąt „dlaczego tie-dye” ma tylko małe Shortsy — „Why Did Lithuania's Basketball Team Wear Tie-Dye?” 122, „How Grateful
  Dead Tie-Dye Dressed Lithuania at the 1992 Olympics” 193; kąt „dawni koledzy z ZSRR” — jeden długi film sprzed 12 dni,
  8 wyświetleń; wzór, który się rozszedł: „…couldn't afford the 1992 Olympics” 2,3 mln). Do ponownego sprawdzenia przy
  publikacji; przy otwarciu B — „🇱🇹 Gold for the USSR in 1988… Then He Beat It 🏀”.
- Zaczepka na lambrekinie (pytanie albo spór): A — „WHY ARE OLYMPIANS / IN TIE-DYE?”; B — „GOLD FOR THE USSR… / THEN BEAT
  IT?”. **2.12.2026, reżyser:** „why are olympians in tie-dye jest zły… ludzie nie wiedzą, co to tie-dye, może coś
  z tytułu filmu?” → z czterech propozycji wybrał „OLYMPIC BRONZE IN / ROCK BAND SHIRTS?”.
- Obietnica tytułu na ekranie w sekundzie: A — ok. 3 s („dressed”: tie-dye na podium); B — ok. 4 s (koszulka tie-dye).

## 4. Lektor i obraz

| Czas (tempo) | Kwestia EN | Ruch do zauważenia (na słowie) | Co rozumie widz | Funkcja | Gag |
|---|---|---|---|---|---|
| 0–6,4 s | In 1992, Lithuania went up for Olympic bronze dressed for a Grateful Dead concert. | „dressed”: zrywanie dresów, tie-dye; „Grateful Dead”: kościotrup wsadza piłkę | drużyna narodowa ubrana jak na koncert | zaczepka | Amerykanin „WAIT… WHAT?” |
| 6,4–13,9 s | Lithuania had just broken away from the Soviet Union. Moscow answered with a blockade, and the new country was broke. | „broken away”: Litwa odrywa się od ZSRR; „blockade”: szlaban; „broke”: skarbonka $0 | nowe, biedne państwo | kontekst | ćma ze skarbonki |
| 13,9–18,8 s | So its NBA star went knocking on doors in San Francisco. | „knocking”: drzwi trzaskają | gwiazda sama szuka pieniędzy | decyzja | uderza głową w nadproże |
| 18,8–23,0 s | Behind one garage door, the Grateful Dead were rehearsing. | brama garażu w górę, zespół | trafia do zespołu rockowego | pierwszy skutek | „NO WAY THESE GUYS ARE FAMOUS” |
| 23,0–27,9 s | The band wrote a check and let the team sell its shirts. | czek $5,000, karton koszulek | skąd koszulki | rozwój | czek w tie-dye |
| 27,9–33,4 s | Tie-dye in Lithuania's colors, with a slam-dunking skeleton. Fans in Barcelona couldn't get enough. | koszulki znikają ze sznurka, „20,000” | przebój igrzysk | rozwój | kibic zdejmuje koszulkę Dream Teamu |
| 33,4–37,5 s | In the semifinal, the American Dream Team crushed them. | tablica 127–76, Litwin spłaszczony | przegrali półfinał | komplikacja | spłaszczony jak kartka |
| 37,5–45,0 s | The bronze came down to one game, against what was left of the Soviet team: four of their old teammates. | „UNIFIED TEAM”, tabliczki „1988 GOLD” | grają z resztą ZSRR i dawnymi kolegami | zwrot | „HI…” |
| 45,0–48,0 s | Lithuania won, eighty-two to seventy-eight. | wsad, tablica 82–78 | wygrali brąz | rozwiązanie | kościotrup przybija piątkę |
| 48,0–53,5 s | That's why they took their medals dressed for a Grateful Dead concert. | to samo podium, kościotrup | odpowiedź na pytanie z początku | puenta, klamra, pętla | — |

- Słów lektora: 127 z otwarciem A, 133 z B (cel 120–135) · czas z tempa: 55,4 s z A, ok. 57 s z B (nagrania z tempem 1,14 —
  długości zmieni nagranie; WYDLUZ do 57–60 s) · chwile na żart: po kwestii w każdym ujęciu (WYDLUZ 0,4–1,0 s).
- Do narysowania — dekoracje: hala z podium (Palau Sant Jordi: trybuny, reflektory, maszty flag), mapa Europy Wschodniej 1990
  (ZSRR jako arkusz, Litwa), ulica San Francisco (wiktoriańskie domy, Golden Gate, tramwaj), garaż z bramą, stragan pod halą
  (sznurek z koszulkami, palmy, Sagrada Família), boisko z boku (kosz, tablica, ławki); otwarcie B — ciemna scena z reflektorem
  · postacie: Litwini (Sabonis, Marčiulionis, Kurtinaitis jako „trzech Litwinów”), Amerykanie (Dream Team, bez podobizn
  konkretnych graczy), Chorwaci, Drużyna Zjednoczona, czterej muzycy (bez podobizn — długie włosy, broda, gitary), kibice
  · rekwizyty ruchome: kurtki dresów, medale na wstążkach, piłka, obręcz kosza, czek, karton koszulek, skarbonka, szlaban,
  flagi na masztach · z silnika: rama, kurtyna, mapa z lotem, znaki à la After Effects, przejścia.
- Najtrudniejsze ujęcie: mecz (koszykówka w ruchu) — prostszy sposób: tablica wyników + jeden wsad lalki, piłka na torze
  łuku, bez biegania po boisku.

## 5. Próbka otwarć i animatik

- Pliki: Studio, ujęcia 1 „podium_a” (otwarcie A) i 2 „podium_b” (otwarcie B), każde z klonem lektora; animatik całości —
  nie (przejścia proste: podium → mapa → ulica → garaż → stragan → hala → podium).
- Po pierwszych sekundach widz chce wiedzieć: „[…]” (kto oglądał: […])
- Po całości opowiada własnymi słowami: „[…]”
- Gdzie gubi sens, gest albo żart: […]
- Próbka na telefon (na prośbę reżysera 1.12): `output/litwa-1992/probki/litwa_otwarcia_A_B_lekki.mp4` — A w 0–7 s, B w 7–15,3 s.
- **Oceny ChatGPT i Gemini (reżyser 1.12, po próbce na telefon)** — oba modele wzięły dwa alternatywne otwarcia za jeden
  15-sekundowy wstęp (A, potem B), więc część uwag dotyczy cięcia między wariantami, a nie wstępu:
  - błędy obiektywne: (1) w A obietnica tytułu (tie-dye) wchodzi na „dressed” w 3,8 s — później niż nasza reguła „najpóźniej
    3 s” (rozdział 11, krok 4); (2) w gagu B złoto i brąz rozróżnia tylko barwa krążka i wstążki — na telefonie za mało,
    potrzebne tabliczki „1988” i „1992” (Gemini); (3) „Dead” w miksie Whisper słyszy jako „death” (nasz odsłuch) — do
    sprawdzenia uchem;
  - hipotezy: (a) najmocniejszy jest paradoks „złoto dla ZSRR → pokonali to, co z niego zostało”, a w B kończy się dopiero
    na „beat” w 5,6 s (ChatGPT widział go w 11 s, bo B stało po A) — kandydat na otwarcie C: obraz A (zrywanie dresów w ok.
    1 s) i paradoks B w kwestii; (b) napisy pod rampą mogą być pod interfejsem Shorts (Gemini; ta sama uwaga co ChatGPT
    przy Włochach) — rozstrzyga zrzut opublikowanego Shortsa z telefonu; (c) „spadek tempa 0:06–0:10” to w rzeczywistości
    początek wariantu B po kurtynie, nie środek Shortsa;
  - gust i oceny: „7,5/10”, „potencjał 9/10” — pomijamy (zasada 7); oba modele zostawiają styl, kolory, gagi i przejście
    1988 → 1992; ChatGPT nie przyspieszałby montażu (zgodne z „Grunwaldem”, 107,1 %).
- Druga ocena ChatGPT i Gemini (1.12, reżyser: „Zrób to co mówią”): tie-dye w 0,5 s zamiast 3,8 s (ChatGPT); gest Sabonisa na
  każdym słowie, mocniejszy kontrast medali, napisy wyżej — otwór do y 812, napis do ok. y 965 (Gemini).
- Scena na cały ekran (reżyser 1.12: „Czemu Shorts nie jest na cały ekran” → „Tak”): otwór do y 1214, napisy na scenie z dolnym
  brzegiem ok. y 965 (75 %); akcja nad napisami. Trzecia ocena Gemini: tabliczki Sabonisa na akcentach, pchnięcia kamery,
  „BARCELONA 1992” odjeżdża przed brązem.
- Decyzja (1.12, za Gemini): zostają oba — hak A (0–7,1 s) i paradoks B (7,1–15,1 s) bez kurtyny, z ruchem od pierwszej
  klatki (wjazd ze smugą, najazd, ręce w górę na „won”), medale z tabliczkami „1988 GOLD” / „1992 BRONZE” i rokiem pod
  każdym w gagu, napisy wyżej (otwór do y 872, dolny brzeg napisu ok. y 1030 w kadrze 720 × 1280), jedna zaczepka.
  Rozpiska skrócona do ok. 58 s: „…and the new country was broke.”, „Fans couldn't get enough.”, „the Dream Team”,
  „The bronze game was against a team with four of their old Soviet teammates.” Próbka: `probki/litwa_hak_paradoks_lekki.mp4`.

## 6–7. Produkcja i kontrola

- 1.12 (reżyser: „Zatwierdzam, rysuj resztę, już znasz mój styl”): narysowane ujęcia 3–11 (mapa, drzwi, garaż, czek,
  koszulki, półfinał, brąz, wynik, koniec); lektor klonem, każda kwestia sprawdzona Whisperem — nagrane od nowa: „drzwi”
  („N.B.A.” z kropkami dawało pauzy, 6,2 s → 4,2 s; podejście 7 miało przerwę w „San Fran… cisco”, zostało 42),
  „koszulki” („Tie-dye” słyszane jako „High dye”), „wynik” („Lithuania won” słyszane jako „let's weigh near”).
- 1.12, ocena Gemini wersji 18365 + reżyser „popraw 1–4 s”: w 1–4 s gest na każdym słowie (flaga wystrzeliwuje i Litwini
  machają na „Lithuania”, skok falą na „went up”, flesze na „Olympic”, pchnięcia kamery); kadr podium o 65 px wyżej
  i numery stopni tuż pod obrzeżem — „3” całe nad napisem; „IT'S COMPLICATED” razem ze spadającą piłką, ok. 1,6 s na
  przeczytanie. Kadrowanie zapisane w Podręczniku jako standard Shortsów (rozdział 12, „Kadr Shortsa — standard”).
- Arkusze klatek 1.12 — poprawione: ręczny podział napisów (mapa, drzwi, koszulki), „BLOCKADE” zasłaniała „USSR”, podpis
  i okrzyki przy kamerze jadącej za postacią wypadały za kadr (`tab(klamra=False)`), drzwi przebudowane pod krótszą
  kwestię (dwoje drzwi w kwestii, trzecie po niej), gagi z za krótkim czasem na przeczytanie przesunięte na koniec kwestii
  (garaż, czek, koszulki, półfinał, brąz, wynik), Litwin w półfinale padał w lewo za kadr, osiem tabliczek „1988 GOLD”
  w brązie zastąpione złotymi medalami nad głowami. Długość 60,0 s.
- 1.12, ocena pełnej wersji — Gemini 8,5/10 (wiążąca): najazd kamery na Litwina przy „*DUSTS OFF*”, pasek napisów niższy
  i wyżej (dół ok. 78 % zamiast 80 %), podium o 12 px wyżej, koniec o 0,2 s krótszy, dźwięk kurtyny kończy się na ostatniej
  klatce; 59,8 s. ChatGPT 8,5/10: fakty z uwag „wysokiego priorytetu” (garaż, $5,000, 20 000 koszulek) mają źródła w tabeli
  wyżej (Snopes za NBC 2012; Dennis McNally w Times Recorder 28.08.1992); skrócenia drzwi z 6 do 4 s nie robię — kwestia
  trwa 4,4 s, a Gemini chwali to miejsce („Marčiulionis pukający w San Francisco — świetne tempo”).
- 2.12, reżyser: „Muzyka i efekty też mają być” — wgrane do Studio; metal w garażu zamieniony na własny „taniec
  kościotrupów” (klimat Spooky Scary Skeletons, melodia własna). Gemini 2.12: Litwin przy gigantach bliżej i w świetle,
  mocniejszy obrys złota. Render końcowy od nowa.
- Dźwięk (nowy rodzaj — próbka do zgody reżysera): własny „jam” (organy, gitara, bas, perkusja w shufflu, E–D–A–E)
  i chorał blachy ZSRR w c-moll przy złocie z 1988 r.; w garażu i przy czeku metal (reżyser 1.12: „Jaką oni tam grają
  muzykę w tej bramie?” → „To zrób jakiś metal”): własny riff na E z przesterem, podwójna stopa, przez zamkniętą bramę
  głucho, muzycy machają głowami w rytm (historycznie zespół próbował wtedy coverów Beatlesów — tych utworów nie
  używamy); `efekty_lt.py`, próbka `dzwiek_en/probka_muzyki.wav`.
- `kontrola_filmu.py litwa-1992 --studio --podglad`: 0 błędów, 2 uwagi — muzyka i efekty w Studio po zgodzie na próbkę
  (1.12) · Studio sprawdzone: oś 11 ujęć / 60,0 s, lektor 11 klipów, dźwięk — czeka · koniec świata (`render.py kontrola`):
  wszystkie ujęcia OK · Whisper na miksie zgodny z napisami (trzask ognia w przejściu „spal” zagłuszał „Tie-dye” —
  przesunięty przed cięcie; „braz” nagrane od nowa: „their old”)
- Pierwsza klatka: […] · strefy interfejsu Shorts: […] · lektor = napisy = mapa = plansze: […] · koniec i pętla: […] ·
  Whisper na miksie: […] · lekka kopia: […] MB
- Gdzie poszło najwięcej pracy: […] · co wraca do silnika na następny Shorts: […]

## 8. Publikacja

- Tytuł (2.12.2026, reżyser: „Daj mi klip do uploadu tu na YT i tytuł”): „🇱🇹 Lithuania Won Olympic Bronze in Grateful
  Dead Shirts 🏀💀” (zapasowy: „…Bronze… Dressed for a Grateful Dead Concert”); opis, źródła, hasztagi, tagi, ustawienia →
  `output/litwa-1992/publikacja/PUBLIKACJA.md`. Plik: `render_1080/Lithuania_1992_Paper_History_Shorts_1080x1920.mp4`
  (1080 × 1920, 59,9 s, −16,1 LUFS, szczyt −1,8 dBTP) i `…_telefon.mp4` (27,8 MB, do uploadu z telefonu).
- Publikacja: [data, godzina CET] (pora pod widownię: […])

## 9. Prognoza w ciemno ([data] — przed statystykami, później jej nie poprawiamy)

- Błędy obiektywne: […]
- Hipotezy: „obejrzało” [wyższe / podobne / niższe] niż u […], bo […]. Największe ryzyko odpływu: […]–[…] s, bo na ekranie
  […]. Prognozę obali: […]
- Gust (bez wpływu na decyzje): […]

## 10. Wyniki

| Odczyt | 2 h | 24 h | 72 h | 7 dni |
|---|---|---|---|---|
| Wyświetlenia / zaangażowane | […] | […] | […] | […] |
| Obejrzało / przesunęło | […] | […] | […] | […] |
| Średni czas / procent obejrzenia | […] | […] | […] | […] |
| Sekunda wyraźnego spadku albo wzrostu (co wtedy na ekranie) | […] | […] | […] | […] |
| Udostępnienia / subskrypcje | […] | […] | […] | […] |

- Shorts do porównania w podobnym wieku: […]
- Prognoza: [zgodna / rozbieżna / za mało danych] · inne możliwe wyjaśnienie: […]
- Jedna decyzja na następny Shorts: […] (wpisana do rozdziału 11 i tabeli otwarć w rozdziale 12)
