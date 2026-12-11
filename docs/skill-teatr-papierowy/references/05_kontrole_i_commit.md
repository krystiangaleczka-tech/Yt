# 05 · Kontrole, commit, zamknięcie aktu

Nic nie idzie do reżysera z błędem. Kontrole uruchamiasz **z katalogu filmu** (`cd output/<film>`), z kluczami
ujęć, nad którymi pracujesz — bez kluczy liczą cały film (minuty) i nadpisują raport całości.

## 1. Kontrole po każdym ujęciu (albo parze ujęć jednego miejsca)

| Kontrola | Polecenie | Wymóg |
|---|---|---|
| Ruch od 1. klatki | `python3 -I kontrola_ruchu.py post,pani_b` | **błąd**: pierwsza zmiana w kadrze > 0,5 s; **uwaga**: ostatnia ćwiartka ma > 2× więcej ruchu niż pierwsza. Zero błędów |
| Układ sceny (każda klatka) | niżej, z raportem do scratchpadu i scaleniem | 0 błędów; ręce sięgają celów, rzeczy w dłoniach, kto za czym |
| Ciągłość klatek | `python3 -I kontrola_ciaglosci.py post` → potem **bez kluczy** | 0 błędów (lalka nie znika, nie zmienia stroju, ciąg = ten sam stan) |
| Księga świata | `cd docs/filmy/<film>/ujecia && python3 -I kontrola_ksiegi.py` | waga 3/2 = 0/0 |
| Koniec świata | `python3 render.py kontrola 64,65` (numery od 1) | brak pustych krawędzi kadru |

### Kontrola układu — z raportem częściowym i scaleniem

Pełny raport (`docs/filmy/<film>/kontrola_ukladu.md`) ma sekcję na ujęcie. Żeby nie liczyć całego filmu:
```
cd output/<film>
python3 -c "import kontrola_ukladu as U, pathlib; U.kontroluj(klucze={'post'}, raport=pathlib.Path('/scratch/uklad_post.md'))"
python3 <skill>/scripts/scal_uklad.py /scratch/uklad_post.md ../../docs/filmy/<film>/kontrola_ukladu.md
```
`scal_uklad.py` podmienia/dopisuje sekcje `# dXX_YY klucz …` i przelicza linię „Ujęć: N, błędów razem: M.”.

### Ciągłość — dwa przebiegi

Przebieg z kluczami nadpisuje `kontrola_ciaglosci.md` wynikiem tylko tych ujęć. Przed commitem **zawsze** uruchom go
jeszcze raz bez kluczy, żeby raport w repo opisywał cały film.

### Gdy kontrola znajdzie błąd

- **Ruch > 0,5 s**: plan A pokazuje za mało ruchu (subtelna prasa w szerokim planie) — daj wyraźny ruch od 1. klatki
  (rzecz wpada w kadr z bliska, postać już w ruchu, bliższy plan A) albo wcześniejsze pierwsze wydarzenie.
- **Układ „w dłoni” / „sięga”**: cel ręki za daleko (`w_zasiegu`) albo za blisko barku (`nie_przy_barku`); rzecz nie
  przez `rzecz(...)`.
- **Ciągłość „znikła”**: lalka wychodzi przez drzwi/kulisę → wpis w `WEJSCIA_W_UJECIU` z powodem; wychodzi za krawędź —
  niech naprawdę wyjdzie poza kadr, a nie zniknie.
- Poprawka klasy błędu → w silniku (`uklad.py`, `scena.py`) dla wszystkich ujęć, nie łatka w jednym.

## 2. Commit i push

Po każdym skończonym miejscu (1–3 ujęcia), od razu push:
```
git add output/<film>/ujecia_b.py output/<film>/scena.py output/<film>/zestaw_<film>.py \
        docs/filmy/<film>/kontrola_*.md docs/filmy/<film>/ujecia/dane.py
git commit -m "Buffett: akt 3 — fabryka czekoladek See's (sees, czekoladki)" -m "<co, kontrole: ruch OK, układ 48/0, ciągłość 0/0/4, księga OK>"
git push -u origin <gałąź>
```
- Wiadomość po polsku: `<film>: akt N — <miejsce> (<klucze>)`; w treści — co narysowane i wyniki kontroli.
  Ujęcie niedokończone: „(post, w toku)” i w treści wprost, które kontrole nie przeszły albo nie były uruchomione.
- **Nigdy nie commituj**: `.wav` i próbek głosu, `kontrola-render.png`, klipów `.mp4` (są w `.gitignore`), PNG
  podglądów (trzymaj je w scratchpadzie), sekretów, danych autora.
- Sprawdź `git status --short` przed `git add` — dodawaj pliki po nazwie, nie `git add -A`.
- Push tylko na swoją gałąź roboczą; bez PR, dopóki reżyser nie poprosi.

## 3. Raport dla reżysera po partii ujęć

Krótko, po polsku: które ujęcia gotowe, co w nich widać (1 zdanie na ujęcie), odstępstwa od rozpiski, wyniki kontroli
liczbami, co zostało do zrobienia. Czego nie sprawdzono — napisz wprost.

## 4. Zamknięcie aktu

1. Wszystkie ujęcia aktu narysowane i z kontrolami na zero (punkt 1).
2. `python3 kontrola_scenografii.py --okno 120 --min 4` i `python3 scripts/kontrola_ujec.py output/<film>/render.py` (z katalogu repozytorium) (puste
   krawędzie, gasnące jasne elementy; w ciemnych ujęciach rozstrzyga test magenta).
3. Ciągłość **bez kluczy**, księga, układ całego aktu.
4. **`docs/filmy/<film>/RECENZJA_AKTn.md`** — wzór z `RECENZJA_AKT2.md`:
   - nagłówek: status „robocza, do zatwierdzenia przez reżysera”, zakres (jednostka, klucze, czas od–do, liczba ujęć),
     zapowiedź (które skróty ożyły), wersja (gałąź, data, rozpiska);
   - tabela punktów: Scenariusz, Chronologia, Beaty, Tempo, Narracja, Ciągłość, Pary cięć, Kadr, Scenografia — każdy
     z liczbami i nazwami;
   - **Odstępstwa od rozpiski** pogrupowane po miejscach (np. „beczka: Warren wybiega drzwiami”, „post: chłopiec w sepii,
     pies siwy”);
   - **Wpis do dziennika pracy** (do `POST /api/projects/{id}/flow/log`): Co, Dlaczego (cytat reżysera z datą), Pliki,
     Wynik kontroli;
   - **Otwarte**: co czeka (dźwięk, skróty zapowiedzi, przeniesienie do Studio).
5. Commit, push, raport z linkiem do recenzji. Reżyser zatwierdza recenzję; dopiero wtedy następny akt idzie „na czysto”
   (rysować możesz dalej, ale poprawki z jego uwag mają pierwszeństwo).

## 5. Po aktach

Lektor (klon głosu autora, jedno podejście na kwestię, kontrola Whisperem), dźwięk (próbka do akceptacji), tury uwag
reżysera (`scripts/uwagi_rezysera.py`), publikacja — według Podręcznika pracowni. **Render końcowy uruchamia tylko
reżyser** (`pc/2_renderuj_film.bat`).
