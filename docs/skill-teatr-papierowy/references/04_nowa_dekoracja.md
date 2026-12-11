# 04 · Nowa dekoracja (miejsce)

Zasada reżysera z 8.12.2026: **każde miejsce ma własną paletę i wnętrze**, nic z innych filmów i nic powtórzonego
z innego miejsca tego filmu. Przykład: drukarnia i redakcja gazety w Waszyngtonie, 1973 (`post`).

## 1. Projekt na papierze (zanim napiszesz kod)

- **Epoka i paleta**: 3–6 nazwanych barw miejsca. Drukarnia 1973: musztardowe pustaki `PO_MUSZTARDA (210,178,100)`,
  oliwkowa lamperia `PO_OLIWKA (96,102,70)`, pomarańczowy pas `PO_POMARANCZ (204,110,50)`, ciemnozielona stal
  `PO_STAL (70,92,88)`, czarna farba, papier gazetowy. Sprawdź kontrast z kostiumem bohatera (jasna koszula na ciemnej
  stali, ciemny garnitur na musztardowej ścianie).
- **Co jest w kwestii** — to musi być w dekoracji i czytelne od razu (prasa, gazety, redakcja).
- **Plan z góry**: lewo → prawo, co stoi w głębi, co przed lalką. Drukarnia: z lewej rola papieru, dwie wieże z walcami,
  składarka, stół ze stosem; z prawej redakcja: trzy biurka z maszynami pod świetlówkami, zegar, tablica korkowa.
- **Co żyje samo** (ruch od 1. klatki): walce się obracają, wstęga biegnie, składarka co 0,42 s wyrzuca gazetę,
  świetlówka mruga, sekundnik idzie.
- **Gdzie stoją lalki** (x) i gdzie będą plany kamery — dekoracja szersza niż najszerszy plan (bez „końca świata”).

## 2. `zestaw_<film>.py` — barwy, położenia, wycinanki

```python
# ---------- drukarnia i redakcja gazety w Waszyngtonie, 1973 (post) ----------
PO_MUSZTARDA, PO_OLIWKA, PO_POMARANCZ, PO_STAL = (210, 178, 100), (96, 102, 70), (204, 110, 50), (70, 92, 88)
PO_X0, PO_Y0 = -560, -240          # lewy górny róg ściany w świecie (ściana 2600 × 940)
PO_ROLA = (-40, 600, 84)           # x, y, promień
PO_WIEZE = (150, 330)
PO_BIURKA = PO_LAMPY = (1040, 1380, 1720)
PO_ZEGAR = (1210, 150)
```
Położenia jako stałe w zestawie: scena i ujęcia czytają te same liczby.

**Wycinanka** = funkcja z `@lru_cache(None)`, rysuje PIL-em na papierze filmu, zwraca `Sprite`:
```python
@lru_cache(None)
def rola_po():
    """Rola papieru gazetowego od czoła (180 × 180): słoje, tuleja, czerwona kreska (widać obrót)."""
    w = h = 180
    parts = [(ell(90, 90, 86, 86), GAZETA, dict(edge=2, kind="gladki")), (ell(90, 90, 22, 22), (150, 120, 84), dict(edge=2)),
             (ell(90, 90, 10, 10), (60, 50, 40)), (_band((90, 76), (90, 8), 5), (190, 60, 50))]
    im = stack(w, h, parts, seed=1392)          # kawałki papieru z krawędzią, cieniem i fakturą
    ...                                         # detale ImageDraw
    return Sprite(im, "rola-po", rim=2, clean=False, pad=0, crop=False)
```
- `parts` — lista `(kształt, barwa, opcje)`: `rect`, `ell`, `_band`, wielokąty; opcje `edge` (biała krawędź wycinka),
  `kind` (`gladki`, `gnieciony`), `shade`, `contrast`.
- Ściana: `stack_d(w, h, parts, seed, detale=funkcja)` — z funkcją detali (spoiny, smugi) na osobnej warstwie.
- Rzecz, która się obraca, ma znak obrotu (czerwona kreska na roli) — inaczej obrót jest niewidoczny.
- **Napisy**: nieczytelne zawijasy zamiast prawdziwych nagłówków i logo (bez marek); czytelne tylko to, co widz ma
  przeczytać (data, kwota) — w języku wersji filmu.
- Nowe postaci tła: wpis w `LALKI` (strój epoki z barwami miejsca):
  ```python
  LALKI.update({"wb_drukarz73": dict(fryzura="krotkie", kapelusz="papierowa", kapelusz_kolor=GAZETA, stroj="koszula",
                                     gora=(176, 96, 56), dol=(70, 66, 62), fartuch=(120, 116, 108), ziarno="drukarz73")})
  ```
- Zmiana istniejącej wycinanki (np. `pies_wb(siwy=False)`) — tylko z parametrem o domyślnej wartości dawnej, żeby
  zatwierdzone ujęcia się nie zmieniły.

## 3. `scena.py` — plany głębi i funkcja dekoracji

```python
P_PO = P.lalki - 0.07            # ściana
P_PO_BIURKA = P.lalki - 0.035    # biurka redakcji w głębi
P_PO_PRASA = P.lalki - 0.03      # maszyny
P_PO_DRUKARZ = P.lalki - 0.022   # drukarz za maszyną
P_PO_ROWER = P.lalki - 0.003     # rower za Warrenem
P_PO_STOS = P.lalki - 0.006      # stos gazet za rowerem

def po_sc(st, t, w, stos0=8, zabrane=0, druk=True):
    """Drukarnia i redakcja gazety, Waszyngton 1973 (księga: „post”; paleta lat 70.: …). stos0 — gazet na stosie
    w 1. klatce, zabrane — ile zdjęto ze stosu."""
    st.put(J.po_sciana(), J.PO_X0, J.PO_Y0, P_PO, w=2600, anchor=(0.0, 0.0), shadow=None)
    ...                                            # zegar ze wskazówkami (st.line), lampy z J.glow() mode="add"
    v = PO_V if druk else 0.0
    st.put(J.rola_po(), rx, ry, P_PO_PRASA, w=2 * rr, anchor=(0.5, 0.5), rot=math.degrees(v * t / rr))
    ...
    rampa_b(st, xs=(CX, CX + 1200))                # rampa na szerokość dekoracji
```
- Funkcja dekoracji przyjmuje **stan** jako parametry (ile na stosie, czy prasa chodzi) — ujęcia sterują nim z czasu.
- Wszystko, co się rusza samo, liczy się z `t` (ciągłe między ujęciami tej sceny, jeśli ujęcia dostają ciągły czas).
- Kolejność rzędów sprawdź na arkuszu: kto za kim (rower za Warrenem, stos za rowerem, chłopiec nie znika za stosem).
- Podłoga jazdy niżej niż `RAMPA` chowa się — lalka/pies na podłodze `y` ok. 668, nie 708, gdy ma być widać łapy.

## 4. Księga i scenografia

- Miejsce w księdze świata (`ksiega.py`): nazwa, epoka, paleta, rekwizyty — i w `KARTA.md` § 5 „Scenografia”.
- `python3 kontrola_scenografii.py [--okno 120] [--min 4]` — co najmniej 4 różne dekoracje na 2 minuty filmu, nic
  z mebli i wycinków innych filmów (Wytyczne 1.33).
- Pierwsze ujęcie miejsca ma łącznik skoku: tabliczka z miejscem i rokiem (`podpis(w, t, "Washington, 1973", …)`)
  albo przedmiot przechodzący przez cięcie.
