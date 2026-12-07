# Bonnie and Clyde — materiały do publikacji na YouTube (wersja EN)

Stan na 24.11.2026. Film: **18:19** (1099,0 s), 119 ujęć, 101 kwestii lektora (klon głosu autora). Ustawienia kanału
i domyślne ustawienia przesyłania są wspólne z „Pierwszym cesarzem”: `output/pierwszy-cesarz/publikacja/PUBLIKACJA.md`
(gałąź film/pierwszy-cesarz).

## Pliki

| Co | Plik |
|---|---|
| Film | `output/bonnie-i-clyde/build/Bonnie_and_Clyde_1440p_YouTube.mp4` (2560 × 1440, 24 kl./s, H.264 13,7 Mbit/s, AAC 48 kHz stereo, 18:19,0, −16,0 LUFS, 1,9 GB; złożony 25.11.2026 o 0:26; poza repo) |
| Miniaturka | `output/bonnie-i-clyde/miniatura/miniatura_C_en_4k_fuji.png` (3840 × 2160, ok. 15 MB). Zapas z telefonu: `miniatura_C_en_fuji.jpg` |
| Miniaturka D (24.11 wieczorem) | `output/bonnie-i-clyde/miniatura/miniatura_D_en_4k_fuji.png` — łowcy w małych krzakach z ujęcia 104 (kapelusze, oczy, lufy), cały podziurawiony Ford zapadnięty tyłem w rowie, przodem do góry; Bonnie (biała suknia ślubna, czerwony beret) na opadającym dachu strzela w lewo, Clyde na przedniej szybie, jedną nogą na masce, strzela w prawo; w tle Teksas, pociski, iskry trafień, poświata świtu, „THE REAL ENDING”. Pasuje do tytułu 2 (GTA 6) |
| Opis z rozdziałami | `opis_en.txt` — wklej w całości (stała część „How this video was made” już w nim jest) |
| Napisy | `output/bonnie-i-clyde/napisy_yt/Bonnie_and_Clyde_en.srt` (angielskie) i `_pl.srt` (polskie) |

Jak powstał film: `FILM=1 ROZDZIELCZOSC=1440 PROCESY=3 python3 render.py klipy build/klipy_1440p` (CRF 21, ok. 16 Mbit/s;
przy CRF 18 ziarno papieru dawało 40 Mbit/s), potem `python3 zloz.py build/klipy_1440p build/Bonnie_and_Clyde_1440p_YouTube.mp4`
(lektor w oknach kwestii, Muzyka 0,8, Efekty 1,0 — jak montaż w Studio). Napisy: `python3 napisy_yt.py`. Miniaturka:
`ROZMIAR=3840 WARIANT=C python3 miniatura.py` i `MOC=0.5 JASNOSC=0.07 python3 ../pierwszy-cesarz/fujifilm.py
miniatura/miniatura_C_en_4k.png 1280`.

## Tytuł i test A/B tytułów

Reżyser 24.11.2026: „trzy tytuły według obowiązujących trendów na YouTube, co się klika na dzień 24.11.2026; na pewno jeden
tytuł musi być coś z GTA 6”, a do tego „tylko jedna miniatura, ta z C”. Jedna miniaturka, więc test idzie na samych
tytułach (Studio → Tytuł → Testy A/B). Wpisuj od pary 1: pierwsza wersja zostaje, gdy test nie wyłoni zwycięzcy.

| | Tytuł | Co sprawdza |
|---|---|---|
| 1 | `The ENTIRE Bonnie and Clyde Story in 18 Minutes` | format „The ENTIRE … in N Minutes” (wybrany przy „Synu słońca”); pasuje do miniaturki („THE WHOLE STORY”, „18 MIN”); na YouTube nie ma filmu o tym brzmieniu |
| 2 | `Before GTA 6: The REAL Bonnie and Clyde Ending, Told in Paper Theatre` | ruch z GTA 6 (premiera 19–20.11.2026, rekordowe 3,79 mld USD pierwszego dnia według Take-Two; Rockstar sam nazwał grę historią „w typie Bonnie i Clyde'a”) — wyszukiwanie „gta 6 bonnie and clyde” to dziś filmy „Bonnie and Clyde Ending” z gry: 366 tys. i 51 tys. w 1–4 dni, „wszystkie zakończenia GTA 6” 816 tys. i 1,5 mln |
| 3 | `One Joke Photo Made Bonnie & Clyde America's Most Hunted Couple` | hak filmu (zdjęcie dla żartu z cygarem) i „mit kontra prawda”, który teraz rośnie: „Bonnie and Clyde Were WAY Worse Than the Movie Showed” (History in Moments) 717 tys. w 2 tygodnie; wątek zdjęcia ma na YouTube tylko maleńkie filmy (4 i 259 wyświetleń) |

Sprawdzone w wyszukiwarce YouTube 24.11.2026 wieczorem (sortowanie po dacie przesłania). 18.11 tytuły z GTA nie miały
wyświetleń, bo gra jeszcze nie wyszła — po premierze to się odwróciło. W miniaturce nie ma grafik z GTA 6 (znak towarowy).

## Rozdziały

Są w opisie: początki aktów na tej samej siatce co render końcowy, zaokrąglone w dół do sekundy — 0:00, 1:19, 3:34, 5:34,
7:39, 10:29, 12:48, 14:35, 16:31. W Studio wyłącz rozdziały automatyczne.

## Hasztagi i tagi

Hasztagi na końcu opisu: `#BonnieAndClyde #TrueCrime #GTA6` (pierwsze trzy YouTube pokazuje nad tytułem; gra jest w filmie,
w akcie VIII).

Tagi tego filmu (tagi ogólne kanału dochodzą same z domyślnych ustawień przesyłania):

```
Bonnie and Clyde, Bonnie Parker, Clyde Barrow, Frank Hamer, Bonnie and Clyde true story, Bonnie and Clyde ambush, Bonnie and Clyde ending, GTA 6 Bonnie and Clyde, Barrow Gang, Great Depression, 1930s outlaws, public enemy, true crime, American history, Texas Rangers, Gibsland Louisiana, Joplin photos, Blanche Barrow, The Highwaymen, paper theatre
```

## Przypięty komentarz

Dopisz go zaraz po publikacji i przypnij. Ma fakt, którego nie ma w filmie, i pytanie do widzów:

```
The real death car still exists: the bullet-riddled 1934 Ford is on display at a casino in Primm, Nevada, on the road between Los Angeles and Las Vegas.

So who made the legend: the outlaws, the newspapers, or the man who finally caught them?
```

## Ustawienia w Studio

1. **Szczegóły:** tytuł (para 1), opis z `opis_en.txt`, miniaturka C, playlista z historią Ameryki (nowa — dotychczasowa
   „Ancient Asia” nie pasuje).
2. **Odbiorcy:** „Nie, to nie jest film dla dzieci” (strzelaniny, śmierć policjantów i bohaterów, pokazane w teatrze cieni
   i śladami). Bez ograniczenia wiekowego.
3. **Pokaż więcej:** płatna promocja: nie; treści zmienione lub syntetyczne: nie (klon własnego głosu YouTube wymienia wśród
   rzeczy, których nie trzeba oznaczać; i tak piszemy o nim w opisie); tagi z sekcji wyżej; język filmu angielski;
   certyfikat napisów „nigdy nie były emitowane w telewizji w USA”; kategoria **Edukacja**; licencja standardowa;
   komentarze włączone, moderacja podstawowa.
4. **Elementy filmu:**
   - **Napisy:** `Bonnie_and_Clyde_en.srt` jako angielskie, `Bonnie_and_Clyde_pl.srt` jako polskie. W filmie nie ma
     wypalonych napisów (reżyser 24.11), więc te pliki są jedynymi napisami.
   - **Ekran końcowy:** ostatnie ujęcie to podziękowanie i ukłony (18:09–18:19). Ustaw ekran końcowy od 18:09: przycisk
     subskrypcji i film „Son of the Sun” albo o pierwszym cesarzu Chin. Elementy nie mogą zasłaniać lalek w ukłonie.
5. **Widoczność:** najpierw Niepubliczny — obejrzyj na YouTube, czy jest 1440p (YouTube liczy wyższe jakości po kilkunastu
   minutach od wgrania), czy działają rozdziały i napisy. Potem Zaplanuj (np. czwartek albo piątek o 20:00 czasu polskiego,
   14:00 w Nowym Jorku) — póki GTA 6 jest świeże, lepiej szybciej niż później.

## Test A/B miniaturek (25.11.2026)

Po 18 h: 291 wyświetleń miniatury, CTR 2,1 % (Syn słońca 3,2 %), 9 wyświetleń. C i D to plan ogólny w beżach — w 320 px nie
widać twarzy. Nowe zbliżenia: `miniatura/miniatura_E_en_4k_fuji.png` (zasadzka) i `miniatura_G_en_4k_fuji.png` (ciemnia,
czerwone tło). Test & Compare przyjmuje najwyżej 3 warianty, więc obecny test (tytuły 1–3 z miniaturkami D, D, C) trzeba
zatrzymać i założyć nowy.

Reżyser 25.11: „jeden tytuł chciałbym z GTA 6” → test par tytuł + miniaturka (każdy tytuł z miniaturką, która go pokazuje):

| | Tytuł | Miniaturka |
|---|---|---|
| 1 | `GTA 6's Ending vs What Really Happened to Bonnie and Clyde` | D (strzelanina na aucie, „THE REAL ENDING”) |
| 2 | `The ENTIRE Bonnie and Clyde Story in 18 Minutes` | E (zasadzka z bliska) |
| 3 | `One Joke Photo Made Bonnie & Clyde America's Most Hunted Couple` | G (ciemnia, zdjęcie z cygarem) |

„Before GTA 6” odpada: gra wyszła 19–20.11, więc ten tytuł brzmi, jakby film powstał przed premierą. Wyszukiwarka 25.11
(ostatni miesiąc): most „gra → prawdziwa historia” działa — „This GTA 6 Ending Happened In Real Life” (GamGam) 10 tys.
w 3 dni, „BONNIE AND CLYDE ENDING IN GTA 6” 4 tys. w 1 dzień; tytuły „Real Story Behind GTA 6's Couple” i „GTA 6 Bonnie and
Clyde Real-Life” mają po 3–6 wyświetleń. Dlatego „GTA 6's Ending” na początku (tego szukają gracze po premierze), a nie
„the real story behind”.

## Shortsy (26.11.2026)

Po 36 h film miał 366 wyświetleń miniatury i 24 wyświetlenia (głównie powtórne, ok. 5 osób), a Shortsy kanału mają po
34–184 wyświetleń, czyli tyle co długie filmy — Bonnie i Clyde nie miał żadnego. Reżyser: „Tak, zrób Shorty”. Trzy
pionowe fragmenty wycięte z renderu końcowego skryptem `shorts.py` (wzór: Shortsy „Syna słońca”), każdy z kurtyną na
starcie i na końcu (pętla bez szwu), zaczepką u góry i dużymi napisami pod pasem. Same pełne kwestie lektora, cięcia
w pauzach (sprawdzone Whisperem), głośność jak w filmie (−15 LUFS).

| | Plik (`output/bonnie-i-clyde/shorts/`) | Długość | Co pokazuje | Zaczepka w kadrze |
|---|---|---|---|---|
| 1 | `zasadzka.mp4` (`zasadzka_lekki.mp4` na telefon) | 56,5 s | pościgi kończą się w rowie → Hamer przestaje gonić i czyta teczkę → dzień 102, pułapka, kanapka → strzały w teatrze cieni → dym, „WE GOT THEM” | THE REAL ENDING / OF BONNIE & CLYDE |
| 2 | `cygaro.mp4` (`cygaro_lekki.mp4`) | 57,5 s | hak filmu: Bonnie → aparat w Joplin → zdjęcie z cygarem dla żartu → pierwsze strony gazet → „Bonnie didn't smoke cigars” | ONE JOKE PHOTO / MADE THEM FAMOUS |
| 3 | `darby.mp4` (`darby_lekki.mp4`) | 46 s | kradzież auta Darby'ego → „he was an undertaker” → śmiech Bonnie → zasadzka → Darby przygotował jej ciało | SHE LAUGHED AT / HER UNDERTAKER |

Kolejność: najpierw zasadzka (GTA 6 jest świeże), potem cygaro, potem Darby — jeden dziennie.

Przy każdym: w Studio → Shorts → **Powiązany film** = długi film o Bonnie i Clydzie (przycisk pod Shortsem prowadzi do
niego). Tytuły (wyszukiwarka 26.11: o Darbym są tylko małe Shortsy, 13–586 wyświetleń, każdy pod innym tytułem):

```
The Real Bonnie & Clyde Ending Behind GTA 6
One Joke Photo Made Bonnie & Clyde Famous (She Never Smoked Cigars)
Bonnie Parker Laughed at Her Future Undertaker
```

Opis (ten sam, zmienia się tylko pierwsze zdanie):

```
1. May 23, 1934: after 102 days, Frank Hamer stopped chasing Bonnie and Clyde and set a trap instead.
2. In 1933 a camera left behind in Joplin turned one joke photo into front pages across America.
3. In 1933 Bonnie and Clyde took an undertaker hostage. According to local accounts, a year later he helped prepare Bonnie's body.

The whole story in 18 minutes, told in paper theatre: see the related video.
Every set, puppet and camera move is drawn and animated in code. Narration: an AI clone of my own voice.

#BonnieAndClyde #TrueCrime #History
```

Przy zasadzce dopisz `#GTA6` na końcu hasztagów. Jak to zrobić od nowa:
`python3 -I output/bonnie-i-clyde/shorts.py zasadzka` (albo `cygaro`, `darby`; `--proba 3 25` = same klatki PNG do
sprawdzenia kadru w build/shorts_proba/).
