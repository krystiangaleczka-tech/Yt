# 03 · Ujęcie po ujęciu — pętla pracy

Każde ujęcie powstaje w tej kolejności. Pominięty krok to marker reżysera dzień później. Przykład przez cały rozdział:
`czekoladki` (akt 3, fabryka czekoladek See's, 1972).

## Krok 0 — brudnopis

Pracujesz w **scratchpadzie**, nie w plikach filmu. Brudnopis `szkic.py` importuje wszystko z ujęć i podmienia tylko
funkcję, nad którą pracujesz:

```python
"""Brudnopis aktu: funkcje s_<klucz> podmieniają render.FNS w podglądzie."""
import math
from ujecia_a import *            # sl, po_kw, plany, rzecz, lot, mrug, brwi, koniec, …
import ujecia_a as A
from ujecia_b import *
import uklad_wb as K
import zestaw_wb as J
from scena import P, STOPY, RAMPA, pr, lerp, podpis
from papier import CX, CY, ease, back

def s_czekoladki(st, w, t, T):    # wersja robocza; po akceptacji przenosisz ją do ujecia_b.py
    ...
```
Gdy funkcja jest już w `ujecia_b.py`, w brudnopisie zostaje tylko `from ujecia_b import s_czekoladki` (podgląd rysuje
wtedy wersję z pliku filmu).

## Krok 1 — przeczytaj wejście

1. Wiersz w `dane.py` (opis + kwestia). Przykład:
   `0,9 s »chocolate«: pudełka zjeżdżają z taśmy · 1,6 s »paying him back«: CIĘCIE: pudełka brzęczą jak skarbonki i sypią
   monetami · 3,2 s »decades«: taśma przyspiesza, kolejne pudełka wpadają mu w ramiona · po kwestii: GAG`.
2. `CIAGLOSC_UJEC["czekoladki"] = ("ciąg", "Warren przy taśmie", "Warren z pudełkami w ramionach, usta pełne czekoladek")`.
3. **Ostatnia klatka poprzedniego ujęcia** (`sees`) — podgląd `podglad.py sees <T-0.05>`. Przy „ciąg” pierwsza klatka
   = ostatnia klatka poprzedniego (ta sama poza, te same rzeczy w tych samych miejscach, taśmy w tej samej fazie:
   `pos = FC_V * SEES_T + droga`). Przy „skok” — łącznik z opisu musi być widoczny w 1. sekundzie.
4. Księga świata dla miejsca (paleta, rekwizyty, kto jest w scenie).

## Krok 2 — czasy słów

```
FILM=output/warren-buffett python3 scripts/slowa.py czekoladki
T 4.70  po_kw 3.73
the@0.50 chocolate@0.88 kept@1.26 paying@1.64 him@2.02 back@2.39 for@2.77 decades@3.15
```
Zapisz w notatce słowa-zaczepy: `t_pa = sl(k, "paying")`, `t_de = sl(k, "decades")`. Te same nazwy w kodzie.

## Krok 3 — docstring: lista elementów

Rozbij opis i kwestię na elementy **w kolejności**, każdy przy swoim słowie. To jest kontrakt — po narysowaniu przy
każdym elemencie musisz wskazać klatkę, w której go widać.

```python
def s_czekoladki(st, w, t, T):
    """Ciąg „sees” (ta sama hala, taśmy jadą dalej): od 1. klatki taśmy jadą, polewarka leje czekoladę; Warren prostuje
    się znad pralinek, odwraca do przedniej taśmy, zamyka pudełko i stawia je między pudełkami · »chocolate« jego pudełko
    zjeżdża z końca taśmy zsypem do kartonu · »paying« CIĘCIE (bliżej kartonu): pudełka w kartonie brzęczą jak skarbonki
    i sypią złotymi monetami, Warren unosi brwi · »decades« CIĘCIE (szerzej): taśmy przyspieszają, na wiszącej tabliczce
    lecą lata 1972 → 2020; karton jest pełny — pudełka odbijają się od kopca i lecą Warrenowi w ramiona, górne otwiera się ·
    po kwestii GAG: Warren pakuje pralinki z tylnej taśmy do otwartego pudełka — dwie do pudełka, trzecia do ust."""
```
Jeśli reżyser coś o tym ujęciu powiedział — cytat z datą w docstringu (następna poprawka nie może tego cofnąć).

## Krok 4 — dekoracja

Miejsce już jest (`fc_sc` w `scena.py`)? Wołasz je z parametrami stanu (`pos_tyl`, `w_kartonie`, `drzenie`).
Nowe miejsce → [04](04_nowa_dekoracja.md), zanim zaczniesz ujęcie.

## Krok 5 — kamera

```python
k = "czekoladki"
t_pa, t_de = sl(k, "paying"), sl(k, "decades")
plany(st, t, k, (None, 600, 520, 1.85), (t_pa, 680, 550, 2.3), (t_de, 600, 500, 1.7))
```
- Plan A od 1. klatki pokazuje **ruch** (taśmy, polewarka, Warren się prostuje) — kontrola ruchu wymaga zmiany > 2%
  pikseli do 0,5 s. Subtelny ruch w szerokim planie nie wystarcza: bliżej albo większy ruch.
- Cięcie na słowie, które opis oznacza „CIĘCIE”. Ujęcie > 6 s = co najmniej jedno cięcie.
- Bliżej dla detalu (karton z monetami, m 2.3), szerzej dla potęgi (taśmy przyspieszają, m 1.7).

## Krok 6 — stan i tło (rzeczy, które żyją same)

```python
d = tasma_droga(t, t_de)                        # przyspieszenie taśm od »decades«
w_k = 3 + (t >= t_wpada) + (t >= sl(k, "back")) + int(4 * pr(t, t_de, 0.9))   # pudełek w kartonie
fc_sc(st, t, w, pos_tyl=FC_V * SEES_T + d, pos_przod=FC_V * SEES_T + d, w_kartonie=w_k, drzenie=pr(t, t_pa, 0.1))
if t >= t_de:
    podpis(w, t, str(1972 + int(round(48 * ease(pr(t, t_de + 0.15, 1.0))))), 300, 110, t_de, 9.0)   # lata lecą
```
Każda liczba stanu wynika z czasu i zdarzeń (`t >= t_wpada`), nie z pamięci.

## Krok 7 — wydarzenia fazami

Każde wydarzenie ma przyczynę, fazy (przygotowanie → akcja → skutek → osiadanie) i trwa tyle, żeby je przeczytać:

```python
for i in range(22):                              # monety: łuki od »paying«, rozłożone w czasie
    t0 = t_pa + 0.08 + i * (0.1 if i < 12 else 0.07)
    pt = lot(t, t0, 0.7, (FC_KARTON_X + dx, 600), (FC_KARTON_X + dx * 3 + strona * (110 + (i % 4) * 30), 790), 130)
    if pt:
        st.put(J.moneta(0), pt[0], pt[1], P_FC_KARTON + 0.004, h=20, anchor=(0.5, 0.5), rot=700 * pt[2] * strona,
               tint=CZ_ZLOTO, shadow=(2, 3, 3, 0.3))
```
Pomocnicze: `pr` (postęp), `ease` (wygładzenie), `back` (odbicie), `lot` (łuk), `_bump` (ugięcie przy łapaniu),
`lerp`. Czasy wydarzeń w nazwanych stałych (`CZ_LOT`, `CZ_WEZ`, `t_pusc`, `t_wpada`) — rysunek i dźwięk biorą je z tego
samego miejsca.

## Krok 8 — lalka i ręce

Ręce jako **funkcje szkieletu** — cel liczony z położenia korpusu w tej klatce:

```python
def przod(s_):                         # ręka bliższa (przed ciałem)
    if t < t_pusc:
        c = (lerp(x + 46 * fl, 586, stawia), lerp(STOPY - 152, 598, stawia))   # stawia pudełko na taśmie
    ...
    usta = s_["punkt"](170, 164)        # do ust: cel z punktu głowy w tej klatce
    c = nie_przy_barku(s_, (usta[0] + 4, usta[1]))
    return w_zasiegu(s_, c)

def tyl(s_):                           # ręka dalsza (za ciałem) trzyma stos
    return w_zasiegu(s_, (stos[0], stos[1]), "tyl")

do_ust = t >= t_de + CZ_WEZ[2] + 0.4 * CZ_DL
sw = K.lalka(st, t, "Warren", "wb_warren4", x, FC_W_H, flip=fl, wejscie=False, lean=lean, przod=przod, tyl=tyl,
             lokiec=("przod" if do_ust else "dol", "dol"))   # łokieć w przód przy ustach — nie przeskakuje za głowę
```
Zasady:
- Rzecz w dłoni: `rzecz(...)` z punktem chwytu (kontrola układu sprawdza, czy jest w dłoni w **każdej** klatce).
- Co gra gag, robi ręka **bliższa** (`przod`) — dalsza jest za ciałem i gest by zniknął.
- Cel przy samym barku → `nie_przy_barku`; cel za daleko → `w_zasiegu`.
- `lean` z ugięciem przy łapaniu: `- sum(3 * _bump(t, c, 0.12) for c in lap)`.
- Reakcja twarzy: `brwi(st, sw, t, k)`, `mrug(...)`, policzek wypchany pralinką: plamka w `punkt(186, 160)`.
- Punkty lalki w danej chwili (do celowania): `scripts/punkty.py czekoladki 4.6`.

## Krok 9 — gag (tylko w scenie, która nie jest poważna)

Po kwestii (`po_kw(k)`), ze słownika znaków (Wytyczne 1.20): jedna czynność z puentą („dwie do pudełka, trzecia do ust”),
twarz reaguje. Scena poważna (śmierć, strata, pytanie pętli) — bez gagu, pauza 1,3 s.

## Krok 10 — koniec funkcji

```python
koniec(st, w, t, extra=FC_SWIATLO)     # światło miejsca (barwa lamp tego wnętrza) i zawieszki
```

## Krok 11 — arkusz klatek i oględziny

```
FILM=output/warren-buffett SZKIC=/scratch/szkic.py \
python3 scripts/podglad.py czekoladki 0,0.4,0.88,1.7,2.39,3.2,3.5,3.73,4.65 /scratch/czek.png 480
```
Chwile: 0 s, 0,4 s (ruch od 1. klatki), każde słowo z wydarzeniem, cięcia (+0,05 s), `po_kw`, koniec (`T - 0,05`).
Wycinek kadru w większej skali: piąty argument `x0,y0,x1,y1` (np. dłoń przy ustach).

**Oglądasz każdą klatkę** (Read na PNG) i sprawdzasz:
1. Opis zdanie po zdaniu: każdy element z docstringu → numer klatki, w której go widać. Brak = błąd.
2. Obsada: kogo widać w 1., środkowej i ostatniej klatce vs opis, kwestia i poprzednie ujęcie.
3. Twarze niezasłonięte (gazeta obok głowy, nie na niej), nikt nie ucięty krawędzią kadru ani rampą.
4. Dłonie na rekwizytach, łokcie zgięte naturalnie, nic nie wisi w powietrzu.
5. Napisy czytelne i nieodwrócone; daty i liczby zgodne z kwestią.
6. Łącznik: 1. klatka = koniec poprzedniego ujęcia (ciąg) albo łącznik widoczny (skok).
7. Ostatnia klatka: wydarzenie skończone i stoi chwilę; stan zgodny z „wyjściem” w `CIAGLOSC_UJEC`.

Popraw → nowy arkusz → aż wszystko gra. Dopiero wtedy przenosisz funkcję do `ujecia_b.py` (sekcja z nagłówkiem
miejsca i roku: `# ---------- akt III: fabryka czekoladek See's, 1972 (sees, czekoladki) ----------`), a stałe
i pomocnicze tego miejsca obok niej.

## Krok 12 — kontrole i commit

Kontrole ruchu, układu, ciągłości i księgi — [05](05_kontrole_i_commit.md). Commit po każdym skończonym miejscu
(1–3 ujęcia), push od razu.

## Szablon funkcji ujęcia

```python
XX_SWIATLO = (1.0, 0.98, 0.93)    # barwa światła miejsca
XX_W_X = 800                      # gdzie stoi bohater

def s_klucz(st, w, t, T):
    """<ciąg/skok + łącznik>: od 1. klatki <co się rusza> · »słowo1« <wydarzenie> · »słowo2« CIĘCIE (<plan>): <wydarzenie>
    · po kwestii GAG: <gag> (albo: scena poważna — bez gagu). Reżyser <data>: „<cytat>”."""
    k = "klucz"
    t_a, t_b = sl(k, "słowo1"), sl(k, "słowo2")
    plany(st, t, k, (None, 600, 500, 1.6), (t_b, 700, 520, 2.1))
    xx_sc(st, t, w, ...)                                   # dekoracja i jej stan
    if t < 2.8:
        podpis(w, t, "Washington, 1973", 420, 100, 0.0)    # łącznik skoku: miejsce i rok
    s = K.lalka(st, t, "Warren", "wb_warren4", XX_W_X + ..., 300, flip=..., lean=..., przod=..., tyl=...)
    rzecz(st, t, "gazeta", J.gazeta_po_strona(), s, 130, chwyt=(0.92, 0.25), reka="przod", napis=True)
    ...                                                    # wydarzenia fazami, tło żyje
    koniec(st, w, t, extra=XX_SWIATLO)
```
