# 01 · Od pomysłu do rozpiski

Wynik tego etapu: `docs/filmy/<film>/KARTA.md`, `szkice/`, `ujecia/dane.py`, `ujecia/ksiega.py` → `swiat.json`,
`ROZPISKA.md` i zero błędów wagi 3 i 2 w kontroli ciągłości. Dopiero wtedy cokolwiek się rysuje.

## 1. Temat i kąt (badanie)

1. **Popyt**: wyszukiwania i trend frazy (vidIQ `keyword_research`), co się teraz wybija (`outliers`, `trending_videos`,
   wyszukiwarka YouTube): tytuł, kanał, wyświetlenia, wiek filmu, ile razy ponad typowy wynik kanału, długość.
2. **Nasycenie**: które kąty tego tygodnia mają dużo filmów i słabe wyniki — ich nie bierzemy jako tytułu
   (np. „zemsta za ósemkę dolara”: dziesiątki filmów po 13–3600 wyświetleń).
3. **Trzy kąty** jako tabela: jedno zdanie, bohater, zwrot, co widz wie na końcu, scena akcji na start, dowód popytu.
   Kąt inny niż w pięciu ostatnich filmach kanału (Podręcznik, „Oryginalność”).
4. **Tytuły**: każdy sprawdzony w wyszukiwarce YouTube, zanim go zaproponujesz; zapisz najbliższy istniejący film.
5. Zapisz wszystko w `KARTA.md` § 1 z datą odczytu. Reżyser wybiera kąt.

## 2. Rejestr faktów

`KARTA.md` § 2 — tabela: **twierdzenie tak, jak powie je lektor** | **źródło** (link, skrót źródła na górze sekcji) |
**jak to pokażę**. Każda liczba i data w kwestii ma wiersz. Źródła pierwotne przed wtórnymi (listy akcjonariuszy,
komunikaty, wywiady z transkrypcją), cytaty porównane z tekstem. Fakty, których nie da się potwierdzić, nie wchodzą
do kwestii. Kolumna „jak pokażę” to zalążek rozpiski — każdy fakt ma od razu obraz.

## 3. Trzy szkice

`szkice/a`, `b`, `c` + `SZKICE.md` (generuje `szkice/buduj_szkice.py` ze wspólnej puli ujęć). Każdy szkic:
- **hak** od pierwszej sekundy: zapowiedź (skróty najmocniejszych ujęć z lektorem od 0,2 s) i kurtyna startu
  z pytaniem; pierwszy konflikt na scenie najpóźniej 0:20 (tu ok. 0:09), trzy ujęcia akcji przed 3:00;
- w 0:06–0:30 bez przedstawiania postaci podpisami, bez objaśnień i bez tła od początku chronologii;
- **pętle**: motywy, które wracają (cola, drzwi GEICO, gazeta, tonący młyn, pytanie „Why?”) — każdy powrót to w rozpisce
  znacznik `PĘTLA`;
- jedna oś opowieści (tu: dom, z którego się nie wyprowadził).

Reżyser wybiera albo łączy („robimy A, ale wplatamy B”). Tu wybrał B „Dom”: „Weź ten, co będzie się lepiej oglądał”.

## 4. Długość → liczba ujęć

- Ujęcie = kwestia + 1–4 wydarzenia na jej słowach, średnio **5–6,5 s**. Długość ujęcia liczy się z kwestii:
  `ODDECH` przed + słowa / `TEMPO_EN` (2,64 słowa/s, do pierwszego nagrania) + `PAUZA_PO` + `WYDLUZ`.
- Reżyser 8.12.2026: „przy takiej długości musi być co najmniej 80 ujęć” → 7:32 = 86 ujęć (zapowiedź 10 skrótów,
  kurtyna 1, ciało 75). Jeśli szkic ma za mało ujęć: **skróć tekst** (wytnij poboczne szczegóły) i **tnij zdania**
  szkicu na osobne ujęcia na granicy zdań — każda kwestia pełnym zdaniem. Listę cięć tekstu trzymaj w `ZMIANY_TEKSTU`.
- Ujęcie dłuższe niż 6 s ma „CIĘCIE na inny plan” na słowach (plan B, plan C).

## 5. Rozpiska: `ujecia/dane.py`

Jedyne źródło prawdy o filmie (raz wygenerowane ze szkicu przez `gen_dane.py`, potem edytowane ręcznie).
Struktura: `AKTY = [(nr, tytuł, opis, [ (scena, opis, [ (beat, [ ujęcie, … ]) ]) ])]`.

**Wiersz ujęcia**: `(klucz, kadr, ruch, sekundy, opis, dźwięk)`

| Pole | Wartości |
|---|---|
| klucz | nazwa funkcji `s_<klucz>` (ASCII, krótko: `czekoladki`, `post`, `pani_b`) |
| kadr | `TYT` karta · `PO` plan ogólny · `PP` pełny · `PŚ` średni · `Z` zbliżenie · `D` detal |
| ruch | `stat` · `naj` najazd · `odj` odjazd · `pan` panorama · `jaz` jazda za postacią · `szarp` szarpnięcie |
| sekundy | `N` (None) — z kwestii; liczba tylko dla zapowiedzi i kurtyny |
| opis | scenariusz ujęcia (niżej) |
| dźwięk | `"L: <kwestia lektora po angielsku>"` |

**Opis** to ciąg segmentów rozdzielonych „ · ”, zawsze w tej kolejności:
1. znaczniki dramaturgii: `ZWROT · <kto>`, `PĘTLA · <co wraca>`, `PUENTA` (opcjonalnie);
2. `od 1. klatki: <co się rusza od razu>` — ruch tła/akcji w pierwszej klatce (kontrola ruchu tego wymaga);
3. `ciągłość: ciąg` albo `ciągłość: skok — łącznik: <czym łączy się z poprzednim>`;
4. wariant bohatera (`Buffett W4` = czwarty wiek/kostium) i miejsce z porą („fabryka czekoladek: taśma, polewarka”);
5. wydarzenia na słowach: `0,9 s »chocolate«: pudełka czekoladek zjeżdżają z taśmy`,
   `1,6 s »paying him back«: CIĘCIE: …` (cięcie na inny plan), …;
6. `po kwestii: GAG: …` — tylko w scenie, która nie jest poważna (zasady 8.12).

Przykład (`czekoladki`):
```
("czekoladki", "PP", "stat", N,
 "od 1. klatki: taśma jedzie, polewarka leje czekoladę · ciągłość: ciąg · Buffett W4 · fabryka czekoladek: taśma,
  polewarka (bez logo) · 0,9 s »chocolate«: pudełka czekoladek zjeżdżają z taśmy · 1,6 s »paying him back«: CIĘCIE:
  pudełka brzęczą jak skarbonki i sypią monetami · 3,2 s »decades«: taśma przyspiesza, kolejne pudełka wpadają mu
  w ramiona · 3,8 s po kwestii: GAG: …",
 "L: The chocolate kept paying him back for decades."),
```
Opis bez czasownika („sala nocą”) = ujęcie bez wydarzenia → do poprawy, zanim zaczniesz rysować.

**Pozostałe tablice `dane.py`** (wszystkie czytają kontrole i silnik):

| Tablica | Po co |
|---|---|
| `CIAGLOSC_UJEC[klucz] = (typ, wejście, wyjście)` | `"ciąg"` albo `"skok: <łącznik>"`; stan sceny w 1. i ostatniej klatce. Łącznik: data/miejsce na tabliczce, przedmiot przechodzący przez cięcie, kierunek ruchu, dźwięk, kształt (dym komina → dym cygara) |
| `WEJSCIA_W_UJECIU[klucz] = [lalki]` | lalki, które wchodzą/znikają za przeszkodą (drzwi, kulisa) — z powodem w komentarzu; inaczej kontrola ciągłości zgłosi „znikła” |
| `WEJSCIA_NA_CIECIU` | lalki, które na cięciu „ciąg” mogą dojść |
| `PRZEMIANY[klucz] = [(stara, nowa)]` | lalka zmienia wariant w ujęciu (gips po latach) |
| `AKCJA` | ujęcia akcji (mapa tempa: pierwsza do 0:30, trzy przed 3:00) |
| `HAK` | ujęcia haka (inny oddech i pauza) |
| `SLOWNIE` | liczby, jak je czyta lektor („1973” → „nineteen seventy-three”); łącznik dzieli słowo |
| `WYDLUZ`, `ODDECH`, `PAUZA_PO`, `PAUZA_UJ` | długości: wydłużenie po kwestii na dokończenie akcji, oddech przed, pauza po (powaga 1,3 s) |
| `ZMIANY_TEKSTU` | lista skrótów tekstu względem szkicu (pokazuje ją ROZPISKA.md) |

`python3 buduj.py` → `ROZPISKA.md`. Reżyser chce rozpiskę **w czacie**, ujęcie po ujęciu (numer, klucz, kadr, kwestia,
wydarzenia) — wypisz ją, zanim poprosi.

## 6. Zasady 8.12.2026 (reżyser) — sprawdź każdy wiersz

1. **Łącznik** między ujęciami: przy każdym skoku coś przechodzi przez cięcie (przedmiot, ruch, data, kształt).
2. **Sceny poważne bez gagów** (śmierć, strata, pętla „tonie”): pauza 1,3 s zamiast puenty.
3. **Ekran pokazuje to, co mówi lektor**: „bought into the Washington Post” → widać gazetę, redakcję, Warrena z gazetą.
4. **Każde miejsce ma własną paletę i wnętrze** (drukarnia ≠ fabryka czekoladek ≠ restauracja; nic z innych filmów).
5. **Kontrast**: postać odcina się od tła (jasna koszula na ciemnej ścianie albo odwrotnie).

## 7. Księga świata i kontrola

`ujecia/ksiega.py` → `swiat.json` i `warsztat.json`: świat (miejsca z paletami), postaci (warianty wieku, `namedIn` jako
wzorce `["d05_*"]`), rekwizyty (gdzie są zasiane, zużyte), wątki (zasiew → rozwiązanie), spoilery (co jest tajemnicą
do którego aktu), decyzje (`decisions`: każda zmiana historii z datą i cytatem reżysera).

```
cd docs/filmy/<film>/ujecia && python3 -I kontrola_ksiegi.py      # = POST /api/projects/{id}/continuity/check
```
Wynik w formie „waga 3/2/1 = 0/0/N”. Wymagane **0 błędów wagi 3 i 2**; uwagi wagi 1 opisz (np. „lektor w 100% ujęć” —
decyzja przyjęta świadomie).

## 8. Kolejność rysowania

Akt po akcie, w kolejności filmu: prolog i akt 1 → recenzja aktu → akt 2 → … Zapowiedź (skróty) ożywa sama, gdy
narysujesz ujęcie, z którego jest wycięta (`render.WYCINEK = {zap_klucz: (źródło, od)}`) — nie rysujesz jej osobno.
