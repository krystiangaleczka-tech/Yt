# Dźwięk filmu „Warren Buffett” — muzyka i efekty (próbka do zgody reżysera, 11.12.2026)

- **Decyzja:** reżyser 11.12.2026: „Czy nagrałeś już dźwięki i muzykę? Jeśli nie, to zrób to.” → wybór „Synteza w kodzie”
  (film kończymy na obecnym rigu, Podręcznik → Dźwięk, decyzja z 10.12). Silnik dźwięku przeniesiony z „Bonnie and Clyde”
  (`output/bonnie-i-clyde/efekty.py`, zatwierdzony 19.11) i dopasowany do Buffetta.
- **Pliki:** `output/warren-buffett/efekty.py` (muzyka i efekty całego filmu), `output/warren-buffett/probka_dzwieku.py`
  (próbka). Wyniki poza gitem: `dzwiek_en/muzyka.wav`, `dzwiek_en/efekty.wav` (452,1 s, cały film),
  `build/probka_dzwiek.mp4`, `build/probka_muzyka.wav`, `build/probka_efekty.wav`.
- **Lektora w próbce nie ma** (nagrywa go reżyser na PC). Muzyka i efekty już ściszają się tam, gdzie będzie mówił
  (muzyka −8 dB, efekty −5 dB, łagodnie). Czasy słów są z tempa rozpiski; po nagraniu lektora na PC trzeba przeliczyć dźwięk
  (`JEZYK=en python efekty.py`), żeby zdarzenia trafiły w słowa z nagrań.
- **Status:** czeka na zgodę reżysera. Do Studio (`studio_film.py dzwiek`, muzyka a2 0,8, efekty a3 1,0) dopiero po zgodzie.

## Co jest w próbce

`build/probka_dzwiek.mp4` (2:38): sześć fragmentów filmu z obrazem i pełnym miksem, każdy z planszą.

| Fragment | W próbce | W filmie | Czego słuchać |
|---|---|---|---|
| 1. `zap_dom` … `b_banki` (ujęcia 1–13) | 0:01–0:19 | 0:00 | zapowiedź: uderzenie na każdym cięciu, potem napięcie pod tytułem i panika giełdy 2008 (ragtime) |
| 2. `b_dom` … `b_why` (16–19) | 0:20–0:49 | 0:27 | blues pod domem nocą, ragtime przy śniadaniu, „Why?” w ciszy |
| 3. `podatki` … `odrzucony` (28–31) | 0:50–1:14 | 1:38 | stempel podatków, jarmark przy flipperach, napięcie Harvardu i **cisza przed „Rejected”** |
| 4. `stanton` … `przejecie` (49–54) | 1:15–1:48 | 3:42 | motyw prezesa (pizzicato, zegar), czajnik przy wściekłości, ragtime przejęcia, krosna |
| 5. `grizzly` … `cola88` (66–68) | 1:49–2:11 | 5:23 | ring z niedźwiedziem, mrok końca młyna, **cisza przed chłopcem z 1936** i ticker |
| 6. `smierc` … `obraczki` (82–86) | 2:12–2:38 | 7:06 | mrok bez akcentu na cięciu, kołysanka przy śnieżce, cichy koniec |

`build/probka_muzyka.wav` (97 s): dziesięć tematów po 9 s, równo głośnych: napięcie, ragtime, blues, folk, jarmark, walc,
pieśń przy pracy, motyw prezesa, mrok, kołysanka.

`build/probka_efekty.wav` (72 s): nowe brzmienia Buffetta — 0:00 telefon · 0:02 otwieranie butelki · 0:03 brzdęk ·
0:04 butelki · 0:06 monety · 0:08 alarm · 0:10 kreda · 0:11 pies · 0:12 mały pies · 0:13 ryk niedźwiedzia · 0:15 iskra ·
0:16 buch (para) · 0:17 flipper · 0:19 klucze · 0:21 pyk · 0:21 śnieg · 0:22 dzwonek telefonu · 0:24 „DING-DING!” ·
0:27 trzask · 0:28 gwóźdź · 0:29 fajerwerk · 0:31 stempel · 0:32 tabliczka · 0:34 podpis · 0:35 zawieszka · 0:36 ticker ·
0:39 krosna · 0:43 taśma · 0:47 czajnik · 0:50 pociąg · 0:53 bulgot · 0:55 wózek · 0:58 wózek elektryczny · 1:00 rower ·
1:03 osa · 1:07 szybki zegar · 1:09 toczenie.

## Muzyka

- **Tematy z miejsca i akcji (`CUES`, 48 wpisów):** zapowiedź bez muzyki (same uderzenia); napięcie pod tytułem,
  Harvardem, Carnegie, wściekłością, „tonie” i grizzly; ragtime przy pieniądzach i sprytnych ruchach (cola, gazeciarz,
  podatki, woźny, dyplom, przejęcie, float, pani B, cola 1988, sklep naprzeciwko, GEICO 1996 z fanfarą); folk przy
  dzieciństwie i domu; blues przy domu nocą, zamkniętych drzwiach GEICO, „za darmo” i najbogatszym; walc przy Grahamie,
  szóstym piętrze, spółce, Mungerze, rozdawaniu i przekazaniu; jarmark przy flipperach i See's; pieśń przy pracy w młynie;
  motyw prezesa Stantona; mrok przy 200 mld, końcu młyna, krześle i śmierci; kołysanka na końcu.
- **Pętle filmu brzmią tak samo:** cola 1936 i cola 1988 (ten sam ragtime w G), noc pod domem 2008 i najbogatszy 2008
  (ten sam blues).
- **Tempo z montażu**, temat zmienia się na cięciu z akcentem stopy; przy ujęciach POWAGI (`krzeslo`, `smierc`) bez akcentu.
- **Cisza przed szczytem (trzy):** przed „Rejected” (`odrzucony`), przed tabliczką „$200,000,000,000” (`m200`), przed
  chłopcem z 1936 w drzwiach (`cola88`); po ciszy muzyka wraca głośniej (w `m200` gra tam mroczny burdon, który wybrzmiewa,
  więc powrót słychać słabo — chwilę niesie uderzenie tabliczki).
- **Przystanek na gagu:** na puencie 42 gagów muzyka cichnie o 9 dB na 0,6 s, żeby dźwięk gagu wybrzmiał.

## Efekty

- **Z rysunku** (`skan()`, cały film co 0,08 s): auta (24 ślady) z prędkości na ekranie, kroki lalek (142 ślady), błyski,
  tabliczki i podpisy (76: napis decyduje o dźwięku, np. „WOOF!” pies, „SPLAT!” plusk, „HONK!” klakson, „$ BILLION” kasa,
  liczby — zawieszka), rzeczy na nitkach.
- **Zdarzenia ręczne** (`ZDARZENIA`, 350 wpisów; razem z napisami, skrótami w zapowiedzi i budową dekoracji 432 dźwięki
  punktowe w filmie): to, czego skan nie widzi — telefon, ticker, krosna, czajnik, butelki, monety,
  pociąg, alarm, kreda, niedźwiedź, fajerwerki, śnieg, wózek, rower, osa…, w sekundzie z rysunku (słowo lektora
  przeliczone na czas akcji).
- **Tło miejsca** (`TLO`): giełda, ulica nocą, ogród, pokój, biuro z zegarem albo tickerem, kuchnia, aula, zima,
  fabryka i pusta hala, drukarnia, arena, restauracja; zapowiedź bez tła.

## Kontrola (Podręcznik → Dźwięk → Kontrola), 11.12.2026

- **Głośność plików (RMS):** muzyka −24,5 dB (cel ok. −24), efekty −27,5 dB (cel ok. −26: 1,5 dB ciszej — głośniej
  najmocniejsze uderzenia zapowiedzi weszłyby w miękkie ograniczenie; do oceny na ucho). Szczyt miksu 0,77,
  0 próbek powyżej 0,85.
- **Głośność na ujęcie:** najgłośniejsze jest 10 ujęć zapowiedzi (−12,9 … −18,6 dB, mediana filmu −23,2 dB); najciszej
  `b_why` (−29,7, „Why?” w ciszy), `smierc` (−27,4) i `architekt` (−26,7). Szczytów nie widać w RMS całego ujęcia
  (`odrzucony` 17. na 86, `m200` 42., `cola88` 57.), bo lektor mówi tam prawie całe ujęcie — szczyt robi cisza przed nim.
- **Skan:** wszystkie 86 ujęć przeliczone bez błędu; każde zdarzenie i puenta mieszczą się w swoim ujęciu, każdy rodzaj
  dźwięku jest znany silnikowi.
- **Poprawione w trakcie:** ruchome tabliczki dawały dźwięk co klatkę (np. „$5 BILLION” ponad 40 razy) — klucz bez
  położenia, tabliczek z 192 zostało 76; trzy akcje zjeżdżające naraz w `akcje` — jedna nitka; podwójny dzwonek
  w `flipper` (ręczny i z napisu „DING!”) — zostaje ten z napisu.
- **Głosów postaci nie ma** (film ich nie używa), więc nic nie czeka na próbkę głosów.

## Wpis do dziennika pracy (do przeniesienia: POST /api/projects/{id}/flow/log)

- **Co:** muzyka i efekty całego filmu (synteza w kodzie) i próbka dźwięku do zgody reżysera.
- **Dlaczego:** reżyser 11.12.2026: „Czy nagrałeś już dźwięki i muzykę? Jeśli nie, to zrób to.”, wybór „Synteza w kodzie”.
- **Pliki:** `output/warren-buffett/efekty.py`, `output/warren-buffett/probka_dzwieku.py`, `docs/filmy/warren-buffett/DZWIEK.md`,
  `docs/filmy/warren-buffett/KARTA.md`.
- **Wynik kontroli:** muzyka −24,5 dB, efekty −27,5 dB, szczyt 0,77, 0 przesterowań; zapowiedź najgłośniejsza; skan
  86 ujęć bez błędu.
- **Dalej:** zgoda reżysera na próbkę → `studio_film.py dzwiek` → wpis „próbka dźwięku” z cytatem zgody → po nagraniu
  lektora przeliczyć dźwięk na PC i wgrać ponownie.
