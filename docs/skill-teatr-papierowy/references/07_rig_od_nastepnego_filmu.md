# 07 · Rig od następnego filmu (uwagi reżysera z 10.12.2026)

Po filmie o Buffecie reżyser uznał silnik za mocny fundament („nie musisz zmieniać technologii”) i wskazał trzy moduły
rigu do przerobienia, „żeby przestał zdradzać »kodowy« rodowód”. Decyzja: zapisać, a „Warrena Buffetta” dokończyć na
obecnym rigu. **Obowiązuje od pierwszego ujęcia następnego filmu.** Jeden film = jeden rig od początku do końca.

Pełne zasady: Wytyczne ujęć 1.36 (strefy bezpieczne) i 1.37 (ruch lalek), Podręcznik → „Animacja kodem” („Rig od
następnego filmu”), „Dźwięk” („Od następnego filmu: muzyka i efekty z plików”), „Lektor” (pauzy w wersji angielskiej).

## 1. Ruch lalek

- **Bezruch żyje**: oddech (korpus ±0,8 %, okres 3–4 s), przenoszenie ciężaru (±1° co 4–7 s), drobne skinienia głowy
  (±1,5°), ręce kołyszą się z oddechem (1–2 px), mrugnięcie samo co 2–5 s. Fazy z ziarna klucza lalki.
- **Mowa**: kiwanie i usta w rytm mówienia tylko u postaci, która mówi w kadrze. Lektor spoza kadru — lalki nie „mówią”.
- **Cztery miny**: `neutral`, `radosc`, `zdziwienie`, `zlosc` (parametr `mina=`, przejście 0,15 s), z opisu ujęcia.
- **Ruch z przyspieszeniem**: rozbieg, hamowanie, przygotowanie przed dużym ruchem, przestrzał i osiadanie po nim. Stała
  prędkość tylko maszyny i pojazdy w biegu.

## 2. Dźwięk

- Muzyka i efekty **tylko z gotowych plików** lokalnej paczki (poza repozytorium; w repozytorium spis z licencjami).
  Kod wyzwala pliki z `ZDARZENIA` i skanu rysunku, losuje wariant, miksuje i wycisza pod lektorem. Synteza w numpy
  wycofana. Skąd paczka (własna, kupiona, CC0) — decyduje reżyser.
- Lektor: **pauza bez znaku w tekście dłuższa niż 0,3 s** skracana automatycznie do 0,15–0,25 s (także EN). Pauzy po
  zdaniu, przecinku i po kwestii zostają według tabeli pauz — to wcześniejsze decyzje reżysera.

## 3. Strefy bezpieczne kadru (1280 × 720)

- Tekst: 64 px od lewej i prawej, 48 px od góry, dolna krawędź najwyżej y = 576 (dół na napisy i pasek odtwarzacza).
- Rekwizyt z kwestii: w chwili swojego słowa cały w kadrze, margines 32 px.
- Twarz (prostokąt głowy + 12 px): bez tabliczek, napisów i rekwizytów z bliższego planu, chyba że opis ujęcia mówi inaczej.
- Silnik dosuwa tabliczkę do strefy i odsuwa zawieszkę z twarzy; kontrola układu w każdej klatce: „tekst w strefie”,
  „rekwizyt w kadrze”, „twarz odsłonięta” — 0 błędów.

## Kolejność wdrożenia (pierwszy dzień nowego filmu)

1. Strefy bezpieczne i ich kontrola — dowód celowym błędem (tabliczka na twarzy musi dać błąd).
2. Ruch lalek na jednej scenie próbnej; próbka dla reżysera: to samo ujęcie na starym i nowym rigu.
3. Po akceptacji — rysowanie całego filmu (pętla z [03](03_ujecie_po_ujeciu.md), plus kontrole stref w [05](05_kontrole_i_commit.md)).
4. Przy etapie dźwięku — paczka plików i jej spis licencji; pauzy lektora według punktu 2.

Liczby są wartościami startowymi — przy wdrożeniu sprawdza się je na próbce i zatwierdza u reżysera.
