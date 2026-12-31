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
