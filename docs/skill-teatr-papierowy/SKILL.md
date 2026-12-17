---
name: teatr-papierowy-film
description: Pełny proces robienia filmu dokumentalnego w stylu teatru papierowego rysowanego kodem (Python + PIL, silnik papier.py), od tematu przez rozpiskę ujęć po ujęcia rysowane jedno po drugim, kontrole i commit. Użyj, gdy trzeba zacząć nowy film tego typu, dopisać rozpiskę, narysować kolejne ujęcia, zbudować nową dekorację albo zamknąć akt (kontrole, recenzja, dziennik). Nie do renderu końcowego (robi go tylko reżyser) i nie do obrazów generowanych AI.
---

# Teatr papierowy rysowany kodem — film ujęcie po ujęciu

Ten skill opisuje dokładnie, jak powstaje film „The Richest Man on Earth Lived in a $31,500 House” (Warren Buffett,
grudzień 2026): 86 ujęć, ok. 7:32, lektor angielski, teatr papierowy rysowany w Pythonie. Ten sam proces daje ten sam
film u innej osoby, jeśli trzyma się kolejności i bramek niżej.

**Role.** Autor jest **reżyserem**: wybiera temat, szkic, zatwierdza rozpiskę i ocenia grę i rytm w Studio. Ty jesteś
wykonawcą: piszesz rozpiskę, rysujesz ujęcia kodem, sprawdzasz je automatami i własnym okiem, zanim reżyser je zobaczy.
Reżyser nie wyłapuje błędów rysunku — to Twoja robota. Do reżysera piszesz po polsku; angielski tylko w kodzie i w
kwestiach lektora.

## Mapa procesu (z bramkami reżysera)

| # | Etap | Wynik | Bramka | Szczegóły |
|---|---|---|---|---|
| 1 | Temat, kąt, rejestr faktów | `KARTA.md` (fakty + źródła), propozycje tytułów sprawdzone w wyszukiwarce YouTube | reżyser wybiera kąt i tytuł | [01](references/01_od_pomyslu_do_rozpiski.md) §1–2 |
| 2 | Trzy szkice A/B/C | `szkice/` — trzy różne scenariusze z hakiem, każdy jako łańcuch napięcia (adnotacja `RETENCJA`, `scripts/kontrola_retencji.py`: 0 błędów) | reżyser wybiera albo łączy | 01 §3, Podręcznik „Retencja” |
| 3 | Długość i liczba ujęć | np. 7:30 → **co najmniej 80 ujęć** (5–6,5 s na ujęcie) | reżyser zatwierdza długość | 01 §4 |
| 4 | Rozpiska + księga świata | `ujecia/dane.py`, `ksiega.py` → `swiat.json`, `ROZPISKA.md`; kontrola ciągłości: 0 błędów wagi 3 i 2; kontrola retencji: 0 błędów | reżyser czyta rozpiskę (w czacie, ujęcie po ujęciu) | 01 §5–8 |
| 5 | Silnik i zestaw filmu | kopia silnika, `zestaw_<film>.py` (lalki epoki, paleta), `scena.py`, `uklad_<film>.py` | — | [02](references/02_silnik_i_pliki.md) |
| 6 | Ujęcia po kolei, akt po akcie | funkcje `s_<klucz>` w `ujecia_a.py` / `ujecia_b.py` | po każdym akcie: reżyser ogląda w Studio | [03](references/03_ujecie_po_ujeciu.md), [04](references/04_nowa_dekoracja.md) |
| 7 | Kontrole każdego ujęcia | ruch ≤ 0,5 s, układ 0 błędów, ciągłość 0 błędów, księga OK | — (nic nie idzie do reżysera z błędem) | [05](references/05_kontrole_i_commit.md) |
| 8 | Zamknięcie aktu | kontrola scenografii i krawędzi, `RECENZJA_AKTn.md`, wpis dziennika, commit, push, raport | reżyser zatwierdza recenzję | 05 §4 |
| 9 | Lektor, dźwięk, tury poprawek, render | Podręcznik pracowni: „Lektor”, „Dźwięk”, „Jak pracujemy” | **render końcowy robi tylko reżyser** | repo: `docs/podrecznik/` |

## Pętla jednego ujęcia (skrót — pełna wersja w 03)

1. **Przeczytaj** wiersz rozpiski (`dane.py`: klucz, kadr, ruch, opis z wydarzeniami na słowach, kwestia `L:`), wpis
   ujęcia w `CIAGLOSC_UJEC` (ciąg/skok + łącznik, stan na wejściu i wyjściu) i **ostatnią klatkę poprzedniego ujęcia**.
2. **Wypisz czasy słów** kwestii (`scripts/slowa.py <klucz>`) — każde wydarzenie z opisu dostaje swoje słowo i sekundę.
3. **Docstring** funkcji `s_<klucz>`: lista elementów w kolejności, z »słowem«, przy którym się dzieją, plus gag po
   kwestii (tylko w scenie, która nie jest poważna).
4. **Dekoracja**: miejsce już jest w `scena.py`? Jeśli nie — nowa dekoracja z własną paletą i wnętrzem (04).
5. **Kamera**: `plany(...)` — plan wzorcowy od 1. klatki, cięcia na słowach; ujęcie > 6 s ma cięcie na inny plan.
6. **Akcja od pierwszej klatki**: coś wyraźnie rusza się do 0,5 s (kontrola ruchu to mierzy).
7. **Obsada i rekwizyty**: lalki (`K.lalka`), rzeczy w dłoniach (`rzecz`, `w_zasiegu`, `nie_przy_barku`), rzędy
   „kto za czym” (`rzad`), podpis nowej postaci, napis miejsca i roku przy skoku.
8. **Wydarzenia fazami**: przygotowanie → akcja → skutek → osiadanie (`pr`, `ease`, `lot`, `_bump`).
9. **Szkic w brudnopisie** (`szkic.py` w scratchpadzie) i **arkusz klatek** (`scripts/podglad.py`) w chwilach:
   0 s, każde słowo z wydarzeniem, `po_kw`, koniec. **Oglądasz** każdą klatkę: obsada, opis zdanie po zdaniu, twarze
   niezasłonięte, nic nie ucięte krawędzią ani rampą, dłonie na rekwizytach, łącznik z poprzednim ujęciem.
10. **Przenieś** funkcję do `ujecia_b.py`, **kontrole** (05), **commit i push** po każdej skończonej parze/grupie ujęć.

**Nowy film od 10.12.2026**: zanim narysujesz pierwsze ujęcie, wdroż rig według
[07](references/07_rig_od_nastepnego_filmu.md) — bezruch lalek żyje, cztery miny, ruch z przyspieszeniem, dźwięk tylko
z plików, strefy bezpieczne kadru z kontrolą. „Warren Buffett” zostaje na rigu, na którym go zaczęto.

## Zasady, których nie łamiesz

- **Render końcowy robi tylko reżyser.** Ty robisz podglądy, arkusze i (gdy film nie ma podglądu na żywo) klipy
  zmienionych ujęć. Nigdy nie rysujesz całego filmu, żeby poprawić kilka ujęć.
- **Zmiana historii idzie od góry**: scenariusz → księga (decyzja) → rozpiska → ujęcie. Rozjazd opisu i obrazu to błąd —
  jeśli coś lepiej działa inaczej, popraw opis w rozpisce i powiedz reżyserowi.
- **Zasady z 8.12.2026** (reżyser, oryginalność): łącznik między ujęciami; sceny poważne bez gagów; ekran pokazuje to,
  o czym mówi lektor; każde miejsce ma własną paletę i wnętrze (nic z innych filmów); kontrast postaci i tła.
- **Idea filmu (od 14.12.2026, reżyser: „każdy film musi mieć ideę”)**: jedno zdanie, którego dowodzi cała historia, z którym
  da się nie zgodzić; lektor mówi ją jako pierwsze zdanie prologu (reżyser 15.12); w karcie, w każdym szkicu i w `RETENCJA["idea"]`
  (otwarcie, en, próby ≥ 2, dowód w klamrze). Beat bez idei i bez stawki wypada.
- **Retencja (od 13.12.2026, dane „Buffetta”: 2:46 z 6:57, odpływ na kronice „w roku X”)**: scenariusz to łańcuch
  ALE/DLATEGO, nie CV — kwestia nie zaczyna się datą ani „a potem”, pytanie makro w haku i odpowiedź pod koniec,
  mikropętle co 60–90 s zazębione, stawka w każdych 40 s, punkt obietnicy w połowie, przerwy głosu 0,65–0,95 s z J-cut
  0,3 s (po puencie 1,0–1,2 s). Cel: średni czas ≥ 4:00. Podręcznik → „Retencja”, `scripts/kontrola_retencji.py`.
- **Zero błędów przed oddaniem**: ruch, układ, ciągłość, księga, retencja. Niesprawdzone mówisz wprost („post: kontrola układu
  jeszcze nie uruchomiona”).
- **Nie publikujesz** próbek głosu ani `.wav`, sekretów, danych autora; pliki robocze trzymasz w scratchpadzie, nie w repo.
- **Nie zmieniasz** rzeczy, o które reżyser nie prosił (teaser, zatwierdzone ujęcia, cudze gałęzie).
- Nowy błąd kadru wskazany przez reżysera → wpis w tabeli „Skąd te zasady” w wytycznych (i nowa zasada, jeśli to nowa
  klasa błędu).

## Pliki tego skilla

- `references/01_od_pomyslu_do_rozpiski.md` — badanie, karta, szkice, długość, format `dane.py`, łączniki, księga.
- `references/02_silnik_i_pliki.md` — mapa plików filmu, konwencje silnika `papier.py`, API lalki, czasu i kamery.
- `references/03_ujecie_po_ujeciu.md` — pętla ujęcia krok po kroku z przykładem „czekoladki” i szablonem funkcji.
- `references/04_nowa_dekoracja.md` — jak zbudować nowe miejsce (paleta, wycinanki, rzędy głębi) na przykładzie drukarni.
- `references/05_kontrole_i_commit.md` — polecenia kontroli, scalanie raportu układu, commit, zamknięcie aktu, raport.
- `references/06_pulapki.md` — błędy, które już się zdarzyły, i jak ich uniknąć.
- `references/07_rig_od_nastepnego_filmu.md` — trzy moduły rigu do wdrożenia na starcie następnego filmu (ruch lalek
  z minami, dźwięk z plików, strefy bezpieczne kadru) — uwagi reżysera z 10.12.2026.
- `scripts/podglad.py` — arkusz klatek jednego ujęcia ze szkicu (bez rysowania klipu).
- `scripts/slowa.py` — czasy wszystkich słów kwestii ujęcia, długość i `po_kw`.
- `scripts/punkty.py` — punkty lalki (usta, bark, dłonie) w danej chwili — do celowania rękami.
- `scripts/scal_uklad.py` — dopisuje częściowy raport kontroli układu do raportu całego filmu.

## Instalacja w innym miejscu

Skopiuj cały katalog do `.claude/skills/teatr-papierowy-film/` (projekt) albo `~/.claude/skills/` (użytkownik).
Skrypty zakładają układ repozytorium DocOS/YT: `output/<film>/` (kod filmu) i `docs/filmy/<film>/` (rozpiska, raporty).
Ścieżki podajesz zmiennymi `FILM` i `SZKIC` (opis w nagłówku każdego skryptu). Pełne zasady kadru są w repozytorium
w `docs/WYTYCZNE_UJEC.md`, a zasady pracy w `docs/podrecznik/` — ten skill je streszcza, ale w razie rozbieżności
wygrywają tamte pliki (są aktualizowane po każdej turze uwag reżysera).
