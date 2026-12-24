# Karta filmu: Why Steve Jobs and Bill Gates Couldn't Talk

Paper Theatre · lektor EN · 16:9 · 75 ujęć, 6:51 · gałąź `claude/brave-hawking-gf0i8o` · Studio: projekt o tym samym tytule (zakłada
go i wypełnia `python3 -I output/jobs-gates/studio_film.py wszystko`, w chmurze i na komputerze reżysera) · silnik: teatr papierowy z podglądem na żywo

## Etapy

- [x] 1. Pomysł i badanie: decyzja reżysera, 24.12.2026 („robimy film o Apple idea dlaczego Steve jobs i Bill Gates ze sobą nie rozmawiali”)
- [x] 1a. Oryginalność
- [x] 2. Fakty: [FAKTY.md](FAKTY.md)
- [x] 3. Scenariusz v1 → [krytyka](KRYTYKA.md) → v2: [ROZPISKA.md](ROZPISKA.md). **Czeka na reżysera**: szkic nie jest zatwierdzony
- [x] 4. Rozpiska, księga świata, ciągłość (0 / 0 / 0)
- [x] 5. Ujęcia: wszystkie 75, z podglądem na żywo; [plan miejsc](PLAN_MIEJSC.md). **Czekają na reżysera**
- [x] 6. Muzyka i efekty na cały film, z prawdziwych nagrań CC0 ([spis](../../../output/jobs-gates/dzwieki_spis.json)). **Czekają na odsłuch reżysera**
- [ ] 7. Lektor autora (dziś w podglądzie jest głos zastępczy) i render końcowy: reżyser
- [ ] 8. Wyniki

## 1. Pomysł i badanie

| W pomyśle | Co mówią źródła | Co z tym robimy |
|---|---|---|
| „ze sobą nie rozmawiali” | Kłócili się, ale dzwonili: Jobs przepraszał w 1996, prosił o zgodę w 1997, w 2011 rozmawiali ponad trzy godziny | Film prostuje to w haku i pyta, dlaczego było tak trudno |
| „stworzył Microsofta”, gdy Jobs odszedł | Microsoft powstał w 1975, rok przed Apple. Po awanturze i odejściu Jobsa wyszły **Windows** (listopad 1985) | `bas_kupno`, `pod_podpis` |
| „czy on nie ukradł rozwiązania Steve” | Obaj wzięli pomysł od Xeroksa. Apple samo podpisało zgodę, dwa miesiące po odejściu Jobsa. Sąd: 179 ze 189 elementów objętych zgodą | `sas_telewizor`, `par_pol`, `sad_pozew`, `sad_kat` |
| „Steve się usunął w kąt” | Nie sam: zarząd odebrał mu Maca i dał biuro w pustym budynku. Nazwał je „Siberia” | cały akt 3 |

**Popyt** (vidIQ, 24.12.2026): „Why Everyone Who Worked for Steve Jobs Hated Him” 515,7 tys. wyświetleń (68 razy ponad normę kanału), „Steve
Jobs's Marriage…” 658,9 tys. (186×), „Steve Jobs Explains What Went Wrong at Apple” 378,4 tys. (1506×), „Steve Jobs' Longtime Friend… Bill
Gates” 7 tys. (30×, z 20.12), „How Microsoft Saved Apple” 1,3 tys. (39×). Idą historie o ludziach i konfliktach, słabiej historie firm. Narzędzie
pokazuje tylko filmy, którym się udało. Tytułu nie sprawdziłem w wyszukiwarce słów, bo skończyły się kredyty.

- **Idea:** *Najtrudniej rozmawia się z rywalem, bo tylko on może mieć rację.* Pierwsze zdanie: „Your rival is the hardest person to talk to,
  because he's the only one who might be right.”
- Da się z nią nie zgodzić: wielu powie, że nie rozmawiali, bo byli po prostu próżni.
- Próby idei: `wez_krzyk`, `next_zajety`, `app_telefon`, `bos_zero`. Dowód: `k_odp`.

## 1a. Oryginalność

| Film | Kąt | Wiodący humor | Dramaturgia | Typ tytułu | Miniatura |
|---|---|---|---|---|---|
| Warren Buffett | paradoks bohatera | oszczędność | paradoks | kontrast liczby | mały dom wśród wieżowców |
| NVIDIA | ironia błędów | przesada skali | zegar | „How…” | dwa obrazy obok siebie |
| Nintendo | człowiek z zaplecza | lektor poważny, obraz przeczy | plan kontra przypadek | „The … Who …” | składane ramię przez kadr |
| **ten film** | **rywalizacja dwóch ludzi** (pierwszy raz na kanale) | **jeden rekwizyt brany dosłownie: telefon ze sznurka** | **pojedynek, który kończy się remisem** | **„Why…”** | propozycja: dwa profile i napięta czerwona nitka między ustami a uchem |

- Punkt widzenia: raz jeden, raz drugi. Stanowisko lektora: obaj mieli rację i obaj zachowywali się okropnie.
- Palety: morela i krem Jobsa, morska zieleń i mokry granit Gatesa, jedna czerwień nitki. Nic z granatu i szmaragdu NVIDII.
- Granica tonu, bez gagów: `hak_list`, `syb_budynek`, `syb_telefon`, `syb_odejscie`, akt 7 poza `k_ale`.
- **Bez logo Apple, Microsoft i Windows**: nazwy własnym krojem, komputery bez znaków.

## 2. Fakty

35 faktów, 32 źródła, 33 potwierdzone, 1 niepewny (`next_hol`), 1 sporny (`sas_telewizor`). Rodzaje źródeł: relacje świadków, wywiad z epoki,
biografia przez magazyny, dokumenty spółek, muzeum, nagranie z 1983 r. Stron nie otwierałem, znam treść z wyszukiwarki.

## 3. Decyzje podjęte bez reżysera (do potwierdzenia)

1. Tytuł roboczy „Why Steve Jobs and Bill Gates Couldn't Talk”.
2. Idea jako pierwsze zdanie (zasada z 15.12), choć w NVIDII po ocenie została wycięta.
3. Wulgarna odmowa Gatesa za kurtynką (`next_odmowa`).
4. Lektor w podglądzie to głos zastępczy z komputera. Próbki głosu autora nie ma w repo, więc nagrania lektora trzeba zrobić u autora; ujęcia same
   dopasują się do nowych czasów słów.
5. Muzyka i efekty z darmowych nagrań CC0 (efekty: Freesound; muzyka: zbiór Public-Domain-Music; oba pobrane z Hugging Face; licencję CC0 podają same zbiory). Podręcznik mówi, że źródło paczki wybiera
   reżyser, więc to propozycja. Nagrań nie słyszałem: dobrałem je po opisach i pomiarem podobieństwa brzmienia.
6. Gotowe ścieżki muzyki, efektów i głosu zastępczego są w repo (24 MB), żeby film dało się odsłuchać w Studio na innym komputerze.

## 4. Dźwięk

| Od | Temat | Utwór |
|---|---|---|
| 0:00 | zapowiedz | Komiku, „Action Introduction” |
| 0:06 | hak | Komiku, „Face to face tension” |
| 0:41 | zaloty | John Bartmann, „Du Nord Station Bustle” |
| 1:41 | awantura | John Bartmann, „Secret Agent Rock” |
| 1:54 | wlamanie | Komiku, „We have to do something” |
| 2:18 | awantura | John Bartmann, „Secret Agent Rock” |
| 2:31 | upadek | Komiku, „Tension” |
| 2:42 | syberia | John Bartmann, „Tender Moment” |
| 3:01 | umowa | Komiku, „The Evil Plan” |
| 3:37 | hol | Komiku, „Shopping List” |
| 4:13 | telefon | John Bartmann, „Earning Happiness” |
| 4:43 | ratunek | Komiku, „End of the trip” |
| 5:24 | scena | John Bartmann, „Nova Serenade” |
| 6:04 | kuchnia | John Bartmann, „Serial Killer” |

Powrót tego samego utworu w `awantura` jest celowy: kłótnia ma swój motyw. Muzyka milknie po pytaniu z haka, na końcu „Siberii” i po odpowiedzi
filmu, a na 16 puentach gagów cichnie na 0,6 s. Efekty: `output/jobs-gates/zdarzenia.py`, około 650 zdarzeń przypiętych do słów i ruchu.
Zmiana dźwięku: `python3 -I pobierz_dzwieki.py` (raz, odtwarza paczkę), potem `muzyka.py` i `efekty.py`.

## 9. Prognoza

Do wpisania przed publikacją.
