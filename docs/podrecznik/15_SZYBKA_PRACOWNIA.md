# Szybka pracownia: ta sama jakość w połowie czasu

Reżyser 10.12.2026, po „Warrenie Buffecie”: „Film wyszedł super, tyle że musimy robić go dużo szybciej, a jakość ma być
praktycznie identyczna” — Buffett zużył ok. 10 pięciogodzinnych sesji. Ten rozdział mówi, gdzie szedł czas i jak pracować
od filmu o NVIDII (pilot). Liczby z pilota dopisuje się na końcu rozdziału.

## Gdzie szedł czas przy Buffecie (pomiar kodu, 10.12.2026)

| Co | Ile | Dlaczego drogie |
|---|---|---|
| Ręczne klatki kluczowe w ujęciach (`lerp`, `ease(pr(…))`, `pr(t…)`) | ok. 1800 wywołań na 60 funkcji ujęć | każdy ruch to 3–6 linijek arytmetyki pisanej od zera; łatwo o błąd, poprawka = kolejny podgląd |
| Ręce lalek liczone ręcznie (`w_zasiegu`, `nie_przy_barku`, `dlon_z_kata`, `spocz_dloni`) | ok. 290 wywołań | ten sam ruch (sięgnij, podaj, przyłóż do ucha) pisany za każdym razem inaczej |
| Mina i oczy z ręki (`mrug`, `brwi`, `usta_otwarte`, `usmiech_krzywy`) | ok. 125 wywołań | życie lalki dopisywane ujęcie po ujęciu zamiast w rigu |
| Wycinki rysowane wielokąt po wielokącie (`zestaw_wb.py`) | 658 funkcji, ok. 6000 linijek tylko Buffetta | każdy mebel i rekwizyt od zera, choć to ciągle biurka, krzesła, okna, regały |
| Wielkie pliki (ujęcia 7150, zestaw 11 900, scena 3660 linijek) | kilka razy na sesję | czytanie i szukanie w nich zjada kontekst; każda poprawka wymaga odszukania miejsca |
| Poprawki po obejrzeniu przez reżysera | tabela „Skąd te zasady” w Wytycznych | błąd rysunku zauważony dopiero na podglądzie = pełna runda poprawek |

Jakość Buffetta zależy od trzech rzeczy: prawdziwe, gęsto umeblowane miejsca, duże lalki, które coś robią rękami,
i kamera z cięciami na słowach. Żadna z nich nie wymaga pisania wszystkiego od zera.

## Sześć zasad szybkiej pracowni

1. **Klocki dekoracji zamiast rysowania od zera** (`output/pracownia/klocki.py`). Wnętrze składa się z opisu: ściana
   (tapeta w pasy, boazeria, cegła, kafle, panele), okna z widokiem (miasto nocą, śnieg, palmy, parking), drzwi, podłoga
   (deski, szachownica, wykładzina), lampy, obrazy, zegar, regały, i z mebli z katalogu (biurko, stół, krzesło, fotel,
   loża, lada, regał z książkami, szafka na akta, tablica, łóżko, kanapa, monitor, komputer, szafa serwerowa). Każdy
   klocek ma parametry (wymiary, paleta, wzór, ziarno), więc z tych samych klocków wychodzą różne miejsca. Ręcznie
   rysuje się tylko **rekwizyt-bohatera** miejsca (np. serwetka z nazwą, karta NV1, skrzynia DGX-1). Paleta i wzory
   należą do filmu, więc zasada 1.33 (zero wycinków z innych filmów) dalej obowiązuje: klocki to silnik, jak `papier.py`,
   a nie wycinki innego filmu. Nazwy wycinków dostają przedrostek filmu.
2. **Aktor z osią czasu zamiast arytmetyki** (`output/pracownia/aktor.py`). Lalka dostaje listę zdarzeń na słowach
   lektora: `idzie`, `siada`, `wstaje`, `siega`, `bierze`, `podaje`, `kladzie`, `wskazuje`, `telefon`, `pisze`, `pije`,
   `niesie`, `macha`, `uscisk`, `mina`, `mowi`. Zdarzenie samo liczy cel dłoni w zasięgu ręki, przygotowanie,
   przestrzał i osiadanie (Wytyczne 1.37), przepięcie rzeczy z blatu do dłoni i z dłoni do dłoni. Oddech, ciężar,
   skinienia i mrugnięcia robi rig — w ujęciu się ich nie pisze. Klatki kluczowe wartości: `tor(t, (t0, a), (t1, b), …)`.
3. **Kamera z kadru** (`kadr("Z", na="Jensen")`). Plany kamery z rozpiski (PP, PŚ, PO, Z, D) liczy się z położenia
   aktora albo rzeczy w tej klatce, a cięcia na słowach zapisuje się jak w `plany`. Liczb kamery nie stroi się na oko.
4. **Plik na miejsce** (`output/<film>/miejsca/<miejsce>.py`): opis dekoracji, rekwizyty-bohaterowie i wszystkie ujęcia
   w tym miejscu, 300–600 linijek. Pracuje się na jednym małym pliku; `render.py` zbiera ujęcia ze wszystkich miejsc.
5. **Kontrole przed oglądaniem.** Najpierw kontrola układu w każdej klatce (zasięg dłoni, kontakt, rzecz na blacie, strefy
   bezpieczne, twarz odsłonięta, rekwizyt z kwestii w kadrze), potem **jeden** arkusz stykowy miejsca (4 klatki na ujęcie,
   połowa rozdzielczości). Ogląda się tylko to, czego kontrola nie umie ocenić: grę, czytelność, nastrój.
6. **Plan miejsc z góry.** Przed rysowaniem jedna tabela: miejsce → paleta, ściana, podłoga, meble, rekwizyt-bohater,
   obsada, ujęcia. Reżyser zatwierdza ją raz (zmiana w tabeli kosztuje minutę, zmiana po narysowaniu — sesję).

## Budżet pracy (żeby nie przepalać sesji)

- Plików nie czyta się w całości: `grep` po nazwie i fragment `sed -n`. Duże arkusze obrazów zmniejsza się do ok. 1100 px.
- Ujęcia rysuje się miejscami, nie po jednym: jeden arkusz stykowy i jeden commit na miejsce.
- Nie rysuje się od nowa tego, co się nie zmieniło (podgląd na żywo w Studio odświeża sam).
- Praca równoległa: kiedy klocki i aktor są gotowe, dwa akty mogą iść w dwóch sesjach naraz (osobne pliki miejsc, bez
  konfliktów). To skraca czas, ale nie zużycie — o tym decyduje reżyser.

## Pilot: NVIDIA (od 10.12.2026)

Kolejność: rig (1.36–1.37) → klocki i aktor → plan miejsc → prolog → akty I–IV. Po każdym akcie dopisuje się tu liczby:
linijki na ujęcie, czas na miejsce, ile poprawek wyłapała kontrola, a ile reżyser.
