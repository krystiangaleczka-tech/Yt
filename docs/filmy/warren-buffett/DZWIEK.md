# Dźwięk filmu „Warren Buffett” — muzyka i efekty (próbka do zgody reżysera, 11.12.2026)

- **Decyzja:** reżyser 11.12.2026: „Czy nagrałeś już dźwięki i muzykę? Jeśli nie, to zrób to.” → wybór „Synteza w kodzie”
  (film kończymy na obecnym rigu, Podręcznik → Dźwięk, decyzja z 10.12). Potem: „I mają być super zrobione oryginalnie”
  (Podręcznik → Oryginalność: „oryginalny styl … assety”). Pierwsza wersja grała style „Bonnie and Clyde” (ragtime, blues,
  folk, walc) i nie poszła do reżysera. Muzyka jest teraz napisana od zera dla tego filmu, na nowych instrumentach.
- **Pliki:** `output/warren-buffett/efekty.py` (muzyka i efekty całego filmu), `output/warren-buffett/probka_dzwieku.py`
  (próbka: `python probka_dzwieku.py` — całość, `… dzwiek` — same pliki dźwięku, `… podmien` — nowy dźwięk na gotowy
  obraz próbki). Wyniki poza gitem: `dzwiek_en/muzyka.wav`, `dzwiek_en/efekty.wav` (452,1 s, cały film),
  `build/probka_dzwiek.mp4` (i lżejsza `build/probka_dzwiek_telefon.mp4`), `build/probka_muzyka.wav`, `build/probka_efekty.wav`.
- **Lektora w próbce nie ma** (nagrywa go reżyser na PC). Muzyka i efekty już ściszają się tam, gdzie będzie mówił
  (muzyka −8 dB, efekty −5 dB, łagodnie). Czasy słów są z tempa rozpiski; po nagraniu lektora na PC trzeba przeliczyć dźwięk
  (`JEZYK=en python efekty.py`), żeby zdarzenia trafiły w słowa z nagrań.
- **Status:** zatwierdzona 11.12.2026 — reżyser na pytanie o zgodę na próbkę i Studio: „W ogóle commit i rób dalej”.
  - **PC (render końcowy):** `pc/2_renderuj_film.bat` liczy muzykę i efekty z nagrań lektora (`efekty.py`, ok. 4 min)
    przed złożeniem filmu; plików .wav nie trzeba kopiować.
  - **Studio** (muzyka a2 0,8, efekty a3 1,0): oba skrypty biorą `dzwiek_en/`, więc najpierw `efekty.py` z nagraniami
    lektora. Na PC: `studio_pc.py` (wgrywa ujęcia, lektora, muzykę i efekty). Na Macu z podglądem na żywo:
    `studio_film.py plan`, `NOWA_OS=1 studio_film.py klatki`, `studio_film.py pc <kopia projektu PC>` (lektor, muzyka,
    efekty, uwagi i markery). Z chmury Studio jest nieosiągalne (API na 127.0.0.1).

## Pomysł: muzyka, która rośnie jak procent składany

- **„Kula” — temat Warrena.** Główka tematu co takt dokłada jedną nutę: sol–do, sol–la–do, sol–la–si–do, sol–la–si–do–mi.
  Słychać to, o czym jest film: mała rzecz, która rośnie, bo się jej nie rusza. Film kończy się śnieżką toczoną ze zbocza
  i tam temat rośnie dosłownie — co takt dochodzi instrument. Harmonia: C — Fmaj7 — Am7 — C — Dm7 — F — G7 — C.
- **Ta sama melodia, cztery epoki** (brzmienie zmienia się z latami, melodia zostaje):
  - **dzieciństwo** (cola 1936, gazety, gazeciarz, podatki, flipper, Washington Post, cola 1988): celesta, pizzicato,
    kontrabas, shaker — pozytywka; przy flipperach dzwonki, przy coli 1988 ticker;
  - **lata 50.–60.** (Columbia, woźny GEICO, dyplom, spółka, przejęcie młyna): ukulele, wibrafon z melodią, kontrabas
    krokiem, miotełki na ride, swing; przy przejęciu pod spodem stukają krosna;
  - **lata 70.–80.** (float, pani B, sklep naprzeciwko): Rhodes, klarnet, równa perkusja;
  - **dziś** (zakupy 2008, śniadanie, GEICO 1996 z fanfarą z główki tematu, Oracle, rozdawanie): ukulele prowadzi razem
    ze smyczkami; przy przekazaniu firmy w połowie melodię przejmują smyczki.
- **Ukulele to instrument Buffetta.** Nauczył się grać ok. 1949 r., żeby zaimponować dziewczynie, i grał przez dekady
  (źródła: https://www.today.com/orangeroom/warren-buffett-shows-his-ukulele-skills-8C11436323,
  https://hearnebraska.org/feature/the-billionaire-and-the-ukulele-warren-buffetts-lifetime-investment-feature-story/).
  Dlatego wchodzi do „Kuli” od lat 50., a nie od dzieciństwa.
- **„Dom” — zawsze ten sam.** Fortepian z filcem, F-dur, 66 na minutę, bez mapy tempa: ten sam dom od 1958 r., więc ta
  sama muzyka, gdy film do niego wraca (noc 2008, pytanie, 1958 z wibrafonem, najbogatszy ze smyczkami wokół, koniec
  z echem „Kuli” — śnieżka dotoczyła się do domu).
- **Tematy miejsc i ludzi:**
  - **giełda** — ticker szesnastkami zamiast talerzy; 1942 w durze, celesta gra zarodek „Kuli”; 2008 panika pod tytułem
    (stopa jak puls, smyczki wspinają się);
  - **mentor** (Graham) — chorał wibrafonu, w środku nauczyciel gra zarodek „Kuli”; przy odmowie molowo, westchnienie klarnetu;
  - **krosna** (młyn) — 6/8, stuk płochy i czółenko jako rytm, melodia niskiego klarnetu (Stanton); na końcu młyna
    krosna zwalniają i stają;
  - **napięcie** — pizzicato między dwoma półtonami, co dwa takty o półton wyżej, przyspiesza (Harvard, drzwi GEICO,
    Carnegie, wściekłość, ring z grizzly);
  - **duet** (Munger) — klarnet i ukulele rozmawiają;
  - **cukierki** (See's) — walc na celeście;
  - **żal** — smyczki nisko (200 mld, krzesło po Mungerze, śmierć); przy krześle klarnet sam gra pytanie z duetu,
    przy śmierci ukulele zaczyna „Kulę” i milknie;
  - **śnieżka** — „Kula” od samej celesty, co takt nowy głos.
- **Pętle filmu brzmią tak samo:** cola 1936 i cola 1988 (ta sama „Kula” dziecięca, w 1988 z tickerem).

## Co jest w próbce

`build/probka_dzwiek.mp4` (2:38): sześć fragmentów filmu z obrazem i pełnym miksem, każdy z planszą.

| Fragment | W próbce | W filmie | Czego słuchać |
|---|---|---|---|
| 1. `zap_dom` … `b_banki` (ujęcia 1–13) | 0:01–0:19 | 0:00 | zapowiedź bez muzyki (same uderzenia na cięciach), od tytułu panika giełdy 2008 |
| 2. `b_dom` … `b_why` (16–19) | 0:20–0:49 | 0:27 | „Dom” nocą, „Kula” dzisiejsza przy śniadaniu, znów „Dom”, „Why?” w ciszy |
| 3. `podatki` … `odrzucony` (28–31) | 0:50–1:14 | 1:38 | „Kula” dziecięca (przy flipperach z dzwonkami), napięcie Harvardu i **cisza przed „Rejected”** |
| 4. `stanton` … `przejecie` (49–54) | 1:15–1:48 | 3:42 | krosna z klarnetem Stantona, napięcie przy wściekłości, „Kula” lat 50. ze stukiem krosien |
| 5. `grizzly` … `cola88` (66–68) | 1:49–2:11 | 5:23 | ring z niedźwiedziem, krosna stają, **cisza przed chłopcem z 1936** i „Kula” z tickerem |
| 6. `smierc` … `obraczki` (82–86) | 2:12–2:38 | 7:06 | żal bez akcentu na cięciu, ukulele milknie, śnieżka rośnie, „Dom” z echem „Kuli” |

`build/probka_muzyka.wav` (3:00): czternaście tematów, równo głośnych — 0:00 „Kula” dzieciństwo · 0:12 lata 50. ·
0:25 lata 70.–80. · 0:38 dziś · 0:52 „Dom” · 1:08 giełda 2008 · 1:18 mentor · 1:30 napięcie · 1:40 krosna ·
1:53 krosna stają · 2:03 duet · 2:17 cukierki · 2:28 żal z echem duetu · 2:43 śnieżka.

`build/probka_efekty.wav` (72 s): brzmienia Buffetta — 0:00 telefon · 0:01 otwieranie butelki · 0:03 brzdęk ·
0:04 butelki · 0:05 monety · 0:08 alarm · 0:10 kreda · 0:10 pies · 0:12 mały pies · 0:13 ryk niedźwiedzia · 0:15 iskra ·
0:16 buch (para) · 0:17 flipper · 0:19 klucze · 0:20 pyk · 0:21 śnieg · 0:22 dzwonek telefonu · 0:24 „DING-DING!” ·
0:26 trzask · 0:27 gwóźdź · 0:28 fajerwerk · 0:31 stempel · **0:32 tabliczka · 0:33 podpis · 0:34 liczba** · 0:36 ticker ·
0:39 krosna · 0:43 taśma · 0:47 czajnik · 0:49 pociąg · 0:53 bulgot · 0:55 wózek · 0:58 wózek elektryczny · 1:00 rower ·
1:03 osa · 1:07 szybki zegar · 1:09 toczenie.

## Efekty

- **Napisy i liczby brzmią jak biuro Buffetta** (nowe): tabliczka wjeżdża ze świstem i trzema stuknięciami tickera,
  podpis — klawisze maszyny do pisania (listy do wspólników pisał sam; maszyna stoi w jego biurze w rysunku, Omaha
  1952–1964), liczba — zapadki sumatora i dzwonek kasy.
- **Z rysunku** (`skan()`, cały film co 0,08 s): auta (24 ślady) z prędkości na ekranie, kroki lalek (142 ślady), błyski,
  tabliczki i podpisy (76: napis decyduje o dźwięku, np. „WOOF!” pies, „SPLAT!” plusk, „HONK!” klakson), rzeczy na nitkach.
- **Zdarzenia ręczne** (`ZDARZENIA`, 350 wpisów; razem z napisami, skrótami w zapowiedzi i budową dekoracji 432 dźwięki
  punktowe w filmie): telefon, ticker, krosna, czajnik, butelki, monety, pociąg, alarm, kreda, niedźwiedź, fajerwerki,
  śnieg, wózek, rower, osa…, w sekundzie z rysunku (słowo lektora przeliczone na czas akcji).
- **Tło miejsca** (`TLO`): giełda, ulica nocą, ogród, pokój, biuro z zegarem albo tickerem, kuchnia, aula, zima,
  fabryka i pusta hala, drukarnia, arena, restauracja; zapowiedź bez tła.
- **Co zostało z silnika „Bonnie and Clyde”:** narzędzie, nie styl — skan rysunku, mapa tempa, ściszanie pod lektorem,
  cisza przed szczytem, przystanek na gagu i ogólna biblioteka efektów (kroki, auta, świst, uderzenia, pies, trzask…).
  Cała muzyka, jej instrumenty i brzmienia napisów są nowe.

## Miks

- **Tempo z montażu** (poza „Domem”), temat zmienia się na cięciu z akcentem stopy; przy krześle, śmierci, śnieżce
  i końcu bez akcentu.
- **Cisza przed szczytem (trzy):** przed „Rejected” (`odrzucony`), przed tabliczką „$200,000,000,000” (`m200`), przed
  chłopcem z 1936 w drzwiach (`cola88`); po ciszy muzyka wraca głośniej.
- **Przystanek na gagu:** na puencie gagu muzyka cichnie o 9 dB na 0,6 s, żeby dźwięk gagu wybrzmiał.

## Kontrola (Podręcznik → Dźwięk → Kontrola), 11.12.2026

- **Głośność plików (RMS):** muzyka −24,8 dB (cel ok. −24), efekty −27,4 dB (cel ok. −26: 1,4 dB ciszej — głośniej
  najmocniejsze uderzenia zapowiedzi weszłyby w miękkie ograniczenie; do oceny na ucho). Szczyt miksu 0,77,
  0 próbek powyżej 0,85.
- **Tematy równo głośne:** 31 wariantów po wyrównaniu mieści się w −14,9 … −17,5 dB w ważeniu nadawczym (K, jak LUFS
  na YouTube); szczyt każdego tematu ograniczony do 1,0 przed miękkim ograniczeniem.
- **Melodia nad akompaniamentem** w każdym temacie: od +2,0 dB (mentor, chorał) do +8,4 dB (lata 50. spokojnie).
- **Harmonia:** poza akordem tylko septymy, nony, undecymy i tercdecymy; strój instrumentów z błędem ≤ 0,3 centa
  (smyczki 6,7 centa — vibrato i rozstrojenie sekcji); każdy dźwięk wybrzmiewa do zera.
- **Głośność na ujęcie:** najgłośniejsze jest 10 ujęć zapowiedzi (−12,9 … −18,6 dB, mediana filmu −23,2 dB); najciszej
  `b_why` (−29,7, „Why?” w ciszy), `smierc` (−29,5) i `krzeslo` (−28,1).
- **Cisza działa** (muzyka w oknach 0,25 s): przed „Rejected” −22 … −25 dB, cisza, powrót −17 … −20; przed
  „$200,000,000,000” −25 … −32 (żal dopiero wchodzi), powrót −21 … −23; przed chłopcem z 1936 −23 … −29, powrót −19 … −22.
- **Skan:** wszystkie 86 ujęć przeliczone bez błędu; 49 wejść muzyki (dwa to cisza); każde zdarzenie i puenta mieszczą
  się w swoim ujęciu.
- **Poprawione w trakcie:** akcent cięcia dodawany przed wyrównaniem głośności podbijał się w rzadkich tematach (szczyt
  0,89) — teraz stały, po wyrównaniu; krosna stające przesterowywały (0,89) — limit szczytu tematu; si nad F w trzecim
  takcie „Kuli” i „Cukierków” — nowa harmonia (Fmaj7 → Am7); echo duetu w żalu grało w D-dur na B-dur — przeniesione
  do F-dur; stopa w panice giełdy (tytuł) i w ringu z grizzly brała 94% i 78% energii tematu, przez co na głośniku
  telefonu tematy były o ok. 12 i 10 dB ciszej od reszty — stopa ciszej, ticker głośniej; ruchome tabliczki dawały
  dźwięk co klatkę — klucz bez położenia (ze 192 zostało 76); trzy akcje zjeżdżające naraz w `akcje` — jedna nitka;
  podwójny dzwonek w `flipper` — zostaje ten z napisu „DING!”.
- **Głosów postaci nie ma** (film ich nie używa), więc nic nie czeka na próbkę głosów.

## Do decyzji reżysera przy publikacji

- **Oznaczenie treści syntetycznych:** Podręcznik → Oryginalność wymaga oznaczenia przy „muzyce z AI jako głównym
  elemencie filmu”. Tu muzyka jest tłem pod lektorem, więc wymóg jej nie obejmuje; ale napisał ją model, a zasada mówi
  „w razie wątpliwości oznaczamy”.

## Wpis do dziennika pracy (do przeniesienia: POST /api/projects/{id}/flow/log)

- **Co:** muzyka i efekty całego filmu (synteza w kodzie): muzyka własna filmu („Kula” w czterech epokach, „Dom”,
  tematy miejsc i ludzi), brzmienia napisów i liczb z biura Buffetta; próbka dźwięku do zgody reżysera.
- **Dlaczego:** reżyser 11.12.2026: „Czy nagrałeś już dźwięki i muzykę? Jeśli nie, to zrób to.”, wybór „Synteza w kodzie”;
  „I mają być super zrobione oryginalnie”.
- **Pliki:** `output/warren-buffett/efekty.py`, `output/warren-buffett/probka_dzwieku.py`, `docs/filmy/warren-buffett/DZWIEK.md`,
  `docs/filmy/warren-buffett/KARTA.md`.
- **Wynik kontroli:** muzyka −24,8 dB, efekty −27,4 dB, szczyt 0,77, 0 przesterowań; tematy w ważeniu nadawczym w 2,6 dB;
  zapowiedź najgłośniejsza; skan 86 ujęć bez błędu.
- **Zgoda:** „W ogóle commit i rób dalej” (11.12.2026).
- **Dalej:** nagranie lektora na PC → `pc/2_renderuj_film.bat` liczy dźwięk z nagrań i składa film; do Studio przez
  `studio_pc.py` (PC) albo `studio_film.py pc` (Mac); wpis „próbka dźwięku” z cytatem zgody w dzienniku Studio.
