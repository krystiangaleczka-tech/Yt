# Retencja: scenariusz jako łańcuch napięcia

Reżyser 13.12.2026, po wynikach „Warrena Buffetta” (6:57, średni czas obejrzenia **2:46**, ok. 40 %): widzowie odpadali
między 2:20 a 3:30. Cel od następnego filmu: **średni czas obejrzenia co najmniej 4:00**. Ten rozdział mówi, jak pisać
scenariusz, czytać kwestie i montować głos, żeby środek filmu trzymał, i jak to sprawdzić skryptem, zanim cokolwiek
zostanie narysowane. Obowiązuje dla każdego długiego filmu; pilot to „NVIDIA” (decyzja D10 w księdze filmu).

## Skąd te zasady: dziura w „Buffecie”

| Co | „Warren Buffett” (rozpiska, oś 7:32) | Dlaczego widz odpada |
|---|---|---|
| 2:20–3:30 | GEICO w sobotę, Graham i kurs mówienia, spółka 1956, dom 1958, Berkshire 1962 | kronika „w roku X”: każda kwestia to nowy fakt, żadna nie wynika z poprzedniej |
| Kwestie zaczynane datą („In 1956…”, „At nineteen…”, „Then…”) | 24 z 77 (31 %), w oknie 2:42–3:26 cztery pod rząd | widz czuje CV, nie historię; nic nie jest otwarte, więc nie ma na co czekać |
| Konflikt | pierwszy prawdziwy w ok. 3:25 | po haku dwie minuty bez ryzyka |
| Przerwy głosu między kwestiami | średnio 1,76 s, w środku filmu 1,5–2,3 s | „senny” dźwięk: co kilka sekund dwie sekundy ciszy |

`scripts/kontrola_retencji.py` na rozpisce Buffetta daje 82 błędy i sama wskazuje okno 2:42–3:26 (za_darmo, spolka,
dom_b, berkshire) — to samo miejsce, w którym spadła krzywa. Dlatego zasady niżej są sprawdzane automatycznie.

## Zasada 0: każdy film ma ideę

Reżyser 14.12.2026: „każdy film musi mieć ideę”. Idea to **jedno zdanie, którego dowodzi cała historia** — to, co widz
wynosi z filmu o ludziach i świecie, kiedy zapomni już daty i liczby. Nie jest tematem („historia Nvidii”) ani pytaniem
makro („dlaczego firma, która odmówiła, była gotowa na AI?”): pytanie makro trzyma widza, idea jest **odpowiedzią na nie,
uogólnioną**. Bez idei film staje się kroniką, bo nic nie mówi, które fakty są ważne — i to właśnie widać w środku
„Buffetta”.

Test idei (zanim powstanie szkic):

1. **Jedno zdanie, najwyżej ok. 25 słów**, ze słowem „bo”, „ale” albo „nie… tylko…”; da się je powiedzieć znajomemu.
2. **Da się z nią nie zgodzić.** „Wytrwałość popłaca” to frazes; „nie wygrywa ten, kto przewidzi przyszłość, tylko ten,
   kto przetrwa i nie porzuci zakładu, kiedy wszyscy każą” — to teza, z którą można się spierać.
3. **Bohater co najmniej dwa razy może ją porzucić** (pokusa, koszt, nacisk) — to są *próby idei*; pierwsza przed punktem
   obietnicy, żeby idea pracowała przez cały film, a nie tylko w finale.
4. **Zakończenie jej dowodzi**, a jedna kwestia w ostatniej jednej trzeciej filmu (najlepiej klamra) mówi ją wprost
   albo pokazuje tak, że widz sam ją wypowie.
5. **Filtr cięć.** Beat, który nie służy ani idei, ani stawce, wypada — nawet jeśli fakt jest ciekawy.
6. **Idea to pierwsze zdanie prologu** (reżyser 15.12.2026: „to zdanie ma być jako pierwsze zdanie w prologu na
   początku”). Lektor mówi ją od 1. sekundy nad zapowiedzią, a skróty zapowiedzi to jej dowody w pigułce (katastrofy,
   które bohater przetrwał, i nagroda). Film stawia tezę na początku, dowodzi jej próbami i wraca do niej w klamrze.
   Tytuł i miniatura obiecują dalej pytanie, nie ideę. Zaraz po idei kurtyna mówi, o kim jest film (bohater po imieniu).

Gdzie się ją zapisuje: w karcie filmu (sekcja 1, przy każdym kącie i przy wybranym), w każdym szkicu i w rozpisce
(`RETENCJA["idea"]`, niżej, z brzmieniem pierwszej kwestii w `en`) — kontrola retencji bez idei albo z inną pierwszą
kwestią filmu zgłasza błąd. W NVIDII: „Nie wygrywa ten, kto przewidzi
przyszłość, tylko ten, kto przetrwa i nie porzuci swojego zakładu, kiedy wszyscy każą” — próby: ikos_sejf (ostatnie
pieniądze na emulator), cuda_koszt (marże krwawią), wallstreet_bunt (inwestorzy chcą wyrzucić CUDA); dowód: klamra_koniec
(„…never killed CUDA, and never stopped the thirty-day clock”); pierwsze zdanie filmu (zap_1): „The winner isn't whoever predicts the future — it's whoever survives and won't drop their bet when everyone says quit.”

## Sześć twardych zasad scenariusza

1. **Pisz od końca: jedna pętla makro.** Najpierw odpowiedź (puenta filmu), potem pytanie w haku, które do niej prowadzi.
   Pytanie makro pada najpóźniej w 0:45, odpowiedź najwcześniej w 65 % filmu. W NVIDII: „dlaczego firma, która
   odmówiła Hintonowi jednej karty, wygrała AI?” (hak_pytanie) → „CUDA unlocked it” (dally_cytat).
2. **Bez chronologii: 3–4 rozdziały-problemy, nie dekady.** Rozdział to problem bohatera („pieniądze się kończą”,
   „król 3dfx”, „nikt nie chce CUDA”), który się zaostrza i rozwiązuje. Rok idzie do zawieszki miejsca i czasu albo
   w środek zdania, nigdy na początek kwestii. Najwyżej 12 % kwestii zaczyna się datą, wiekiem albo „a potem”
   („Then…”, „Years later…”, „After graduating…”), i nigdy więcej niż jedna na minutę.
3. **Test ALE/DLATEGO.** Między każdymi dwiema kolejnymi kwestiami da się wstawić „ale” albo „dlatego” (zasada twórców
   „South Parku”: *but / therefore*, nigdy *and then*). Kwestia, przed którą pasuje tylko „a potem”, jest do przepisania
   albo do wycięcia. W rozpisce każda kwestia po pierwszej ma łącznik (`lacznik`); w NVIDII 29 × „ale”, 30 × „dlatego”.
4. **Pętle zazębione.** Mikropętla to pytanie, które widz ma w głowie („czy stracą pieniądze Valentine'a?”, „czy
   pusta autostrada CUDA kiedyś się zapełni?”). Nowa otwiera się najpóźniej co 90 s (dobrze: co 60–90 s), a **zanim
   jedna się zamknie, następna jest już otwarta** — inaczej w chwili zamknięcia widz nie ma powodu zostać. Wyjątek:
   ostatnie 15 % filmu, gdzie zamykają się wszystkie.
5. **Konflikt przed 0:30.** Pierwsza kwestia ze stawką (konflikt, ryzyko, błąd, skok stawki) najpóźniej w 0:30, a na
   ekranie pierwszy konflikt jeszcze wcześniej (Metoda, rozdział 3: ok. 0:20).
6. **Audyt co 100 słów (ok. 40 s).** W każdym oknie 40 s po haku jest co najmniej jedna kwestia ze stawką. Okno bez
   stawki to miejsce, w którym widz odpada: dopisz ryzyko, połącz z sąsiednim beatem albo wytnij (w NVIDII wypadły
   cztery ujęcia bez stawki: nazwa firmy na serwetce, wyjście z Denny's, telefon do Valentine'a, odejście Priema).

Do tego dwie rzeczy, które trzymają środek:

- **Punkt obietnicy w połowie (40–60 % filmu).** Częściowa odpowiedź albo eskalacja pytania z tytułu, wypowiedziana
  wprost: „But the real clue to our mystery hid at Stanford…” (NVIDIA, 3:00 z 6:09). Widz w połowie dostaje znak, że
  zostanie nagrodzony.
- **Reset bodźca co ok. 45 s.** Zmiana, którą widać i słychać: inne miejsce, plener po wnętrzu, plan ogólny po
  zbliżeniach, inny temat muzyki, zmiana światła. Scenografia już to liczy (`kontrola_scenografii.py`: plenery ≥ 15 %
  ujęć, plener w każdym oknie 2 minut, Z + D ≥ 20 %, PP + PŚ ≤ 55 %).

## Głos: krótkie przerwy, J-cut i maskowanie

| Gdzie | Przerwa głosu | Jak w rozpisce |
|---|---|---|
| w środku myśli (przecinek, oddech w kwestii) | 0,15–0,3 s | lektor (`pauzy_lektora.py`, Lektor) |
| między kwestiami w zwykłym ciągu | 0,65–0,95 s, średnio w filmie ≤ 0,75 s | `PAUZA_PO` + `ODDECH_DOM` |
| po puencie, zwrocie, ciosie | 1,0–1,2 s | `RETENCJA["puenta"]` → `PAUZA_PUENTA` |
| celowa cisza (pytanie haka, powaga, koniec) | do 2,5 s, najwyżej 5 razy w filmie | `RETENCJA["cisza"]` → `PAUZA_CISZA` |
| kurtyna aktu z tytułem i własnym dźwiękiem | do 2,0 s | `RETENCJA["kurtyny"]` |

- **J-cut.** Głos następnej kwestii wchodzi 0,3 s **przed** cięciem (`ODDECH_DOM = -0.30`, w haku −0,2 s;
  `zloz.py` kładzie głos na początek ujęcia + `okno_kwestii[0]`, więc ujemny oddech daje J-cut sam). Obraz dalej
  trzyma 0,75–0,95 s po ostatnim słowie — dlatego to nie łamie uwagi reżysera z 15.11 („cięcie zaraz po słowie jest
  nienaturalne”): cięcie nie pada na słowie, tylko głos nie czeka na obraz. Wyjątek: ujęcie, którego pierwsza akcja
  musi się zdarzyć przed głosem (oddech dodatni w `ODDECH`, np. dzwon IPO).
- **Maskowanie tła.** W przerwie głosu nigdy nie ma cyfrowej ciszy: muzyka zostaje ściszona pod lektorem, tło miejsca
  (ulica, deszcz, buczenie serwerowni) gra przez cięcie, a dźwięk następnego miejsca wchodzi razem z głosem, zanim
  przyjdzie obraz (Dźwięk, punkt 5).
- **Muzyka zmienia temat z rozdziałem-problemem.** Jeden temat najwyżej ok. 90 s pod rząd (kontrola daje uwagę);
  w NVIDII 18 bloków, najdłuższy 63 s. Zmiana tematu to też reset bodźca.

## Adnotacje w rozpisce i kontrola

W `docs/filmy/<film>/ujecia/dane.py`:

```python
RETENCJA = {
    "idea": {"zdanie": "Nie wygrywa ten, kto przewidzi przyszłość, tylko ten, kto przetrwa i nie porzuci swojego zakładu, "
                       "kiedy wszyscy każą.",
             "proby": ["ikos_sejf", "cuda_koszt", "wallstreet_bunt"],   # bohater może porzucić ideę; ≥ 2, pierwsza przed obietnicą
             "dowod": "klamra_koniec",                                   # idea wprost albo pokazana, od 65 % filmu
             "otwarcie": "zap_1",                                        # pierwsza kwestia filmu (zasada 0.6)
             "en": "The winner isn't whoever predicts the future — it's whoever survives and won't drop their bet when everyone says quit."},
    "makro": ("hak_pytanie", "dally_cytat", "Why was the company that said no suddenly ready for AI?"),
    "petle": [("valentine_grozba", "riva_zegar", "Will they lose Valentine's money?"),
              ("cuda_brak_klienta", "alex_cuda", "Will anyone ever drive on the empty highway?"), ...],
    "obietnica": "stanford_buck",
    "lacznik": {"hak_dym": "ale", "hak_sypialnia": "dlatego", ...},   # każda kwestia po pierwszej
    "stawka": {"hak_dym", "valentine_grozba", ...},                     # konflikt, ryzyko, błąd, skok stawki
    "puenta": {...}, "cisza": {...}, "kurtyny": {...},
}
```

```bash
python3 scripts/kontrola_retencji.py docs/filmy/<film>/ujecia --raport docs/filmy/<film>/kontrola_retencji.md
```

Sprawdza: ideę filmu (zdanie, pierwsza kwestia filmu, co najmniej dwie próby, pierwsza przed punktem obietnicy, dowód od 65 % filmu), przerwy głosu (z oknami kwestii i długościami ujęć) i kwestie nakładające się na siebie, kwestie zaczynane datą i „a potem”, bloki muzyki
(`dane.temat_muzyki`), łącznik każdej kwestii, stawkę w oknach 40 s i pierwszą przed 0:30, pętlę makro, odstęp
i zazębienie mikropętli, punkt obietnicy. Raport ma tabelę całego łańcucha (czas, ujęcie, łącznik, stawka, pętle,
kwestia), którą czyta się jak scenariusz w skrócie. Kod wyjścia 1 przy błędzie.

**Kiedy.** Po napisaniu scenariusza (etap 2 Metody: szkice scenariusza muszą przejść audyt, zanim reżyser wybierze),
po każdej zmianie kwestii i przed rysowaniem: **zero błędów**, zanim cokolwiek zostanie narysowane albo nagrane.
Bez adnotacji `RETENCJA` skrypt sprawdza tylko przerwy i daty, a brak adnotacji jest błędem.

## Szkielet filmu ok. 7 minut

Lektor czyta ok. 2,6 słowa/s, więc 40 s to ok. 100 słów. Liczby są orientacyjne; twarde są zasady wyżej.

| Czas | Co | Słowa | Pętle |
|---|---|---|---|
| 0:00–0:08 | zapowiedź: 5 × ok. 1–2 s najmocniejszych obrazów; lektor od 1. sekundy mówi ideę filmu | ok. 20 (idea) | stawia tezę |
| 0:06–0:45 | hak: tajemnica na ekranie, konflikt przed 0:30, pytanie makro wprost | ok. 90 | otwiera makro i pierwszą mikro |
| 0:45–2:15 | rozdział 1: problem, który rośnie (pieniądze, groźba, zegar) | ok. 230 | 2 mikro, druga otwarta przed zamknięciem pierwszej |
| 2:15–3:15 | rozdział 2: wróg albo ściana; **punkt obietnicy ok. 3:00** | ok. 150 | eskalacja makro |
| 3:15–4:45 | rozdział 3: najgorszy moment (kryzys, wszyscy przeciw), powaga bez gagów | ok. 230 | najwięcej stawki |
| 4:45–6:15 | rozdział 4: zwrot i odpowiedź na makro (najwcześniej 65 %) | ok. 230 | zamyka mikro po kolei |
| 6:15–7:00 | klamra: powrót do obrazu z haku, jedna cicha puenta | ok. 60 | wszystko zamknięte |

Jak zbudować pojedynczy rozdział-problem (pomysł, dowód, mur, obejście, działa, rachunek, sufit, most) i jak z kwestii robi się ujęcia: rozdział
„Mechanika filmu”.

## Cel 4:00 a długość filmu

Średni czas = długość × średni procent obejrzenia. „Buffett”: 6:57 × 40 % = 2:46. Żeby mieć 4:00:

| Długość | Potrzebny średni procent |
|---|---|
| 6:00 | 67 % |
| 7:00 | 57 % |
| 8:00 | 50 % |
| 9:00 | 44 % |

Zasady z tego rozdziału podnoszą procent; długość podnosi minuty, ale **tylko beatami ze stawką** (kontrola od razu
pokaże okno bez stawki). Film nie jest wydłużany wodą ani skracany kosztem pętli. NVIDIA po przebudowie trwa 6:07
(z 7:03): 4:00 wymaga tam ok. 65 % — więcej niż kanał miał dotąd. Dlatego przy następnym temacie planuje się 7:30–8:30
historii z 4 rozdziałami-problemami, a nie 6 minut.

Pierwszy odczyt po publikacji NVIDII dopisuje się do tabeli wyników w Metodzie (etap 10), z krzywą: gdzie spada,
które ujęcie wtedy leci i jaki był łącznik i stawka w tym miejscu (raport retencji).

## Skąd te zasady

| Data | Kto / skąd | Co się stało | Zasada |
|---|---|---|---|
| 13.12.2026 | reżyser, wyniki „Warrena Buffetta” | 2:46 z 6:57; odpływ 2:20–3:30 na kronice „w roku X”; konflikt dopiero ok. 3:25; przerwy głosu po 1,5–2,3 s | 1–6, punkt obietnicy, reset co 45 s, tabela przerw, J-cut, `kontrola_retencji.py` |
| 13.12.2026 | reżyser | „Musimy celować minimum 4” (minuty średniego czasu) | cel 4:00 i tabela długości |
| 14.12.2026 | reżyser | „Aha i na pewno każdy film musi mieć ideę” | zasada 0: idea filmu, `RETENCJA["idea"]` w kontroli |
| 15.12.2026 | reżyser | „To zdanie ma być jako pierwsze zdanie w prologu na początku”; po pytaniu, czy tylko dla NVIDII: „zostaw dla wszystkich filmów” | zasada 0.6: idea to pierwsza kwestia każdego filmu; kontrola: `otwarcie`, `en` |
| 15.12.2026 | NVIDIA, kontrola | kwestia kurtyny (ok. 3,4 s) w ujęciu 2,5 s nachodziła o 1,3 s na hak_email — lektor mówiłby dwa zdania naraz; kontrola tego nie łapała | błąd „kwestie nakładają się” w `kontrola_retencji.py`; kurtyna z kwestią: kwestia + ≥ 1 s obrazu (Rytm 2) |
| 14.12.2026 | NVIDIA, pilot | po przebudowie 0 błędów; akt-rozdział krótszy niż 65 s (Akt 2: 60 s) | pasmo aktu w księdze 55–150 s (D10) |
