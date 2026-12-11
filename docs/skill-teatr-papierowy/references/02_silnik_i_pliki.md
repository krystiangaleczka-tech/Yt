# 02 · Silnik i pliki filmu

## Mapa plików

```
docs/filmy/<film>/
  KARTA.md                 badanie, fakty ze źródłami, szkice, scenografia, prognoza
  szkice/                  trzy szkice A/B/C + SZKICE.md (buduj_szkice.py)
  ujecia/dane.py           ROZPISKA — jedyne źródło: AKTY, CIAGLOSC_UJEC, WEJSCIA_*, PRZEMIANY, SLOWNIE, WYDLUZ…
  ujecia/gen_dane.py       jednorazowe wygenerowanie dane.py ze szkicu
  ujecia/buduj.py          dane.py → ROZPISKA.md
  ujecia/ksiega.py         księga świata → swiat.json, warsztat.json
  ujecia/kontrola_ksiegi.py   kontrola ciągłości księgi (= POST /continuity/check)
  ROZPISKA.md, swiat.json, warsztat.json
  kontrola_ruchu.md, kontrola_ukladu.md, kontrola_ciaglosci.md   raporty kontroli (commitowane)
  RECENZJA_AKTn.md         recenzja robocza aktu

output/<film>/
  render.py                arkusz / klatka / kontrola / klipy; KOL (klucze), FNS (funkcje), SCENES (od, do), frame(t)
  scena.py                 świat: stałe sceny (STOPY, RAMPA, P_*), kamera kam(), scenografie <miejsce>_sc(), podpis(), pr(), lerp()
  zestaw_<film>.py         wycinanki rysowane kodem (lru_cache), palety miejsc, LALKI (stroje), stałe położeń
  uklad.py, uklad_<film>.py   układ sceny: lalka z łokciami, rzędy „kto za czym”, przyczepianie rzeczy, kontrola
  ujecia_a.py, ujecia_b.py    funkcje s_<klucz>(st, w, t, T) + pomocnicze (sl, po_kw, plany, rzecz, lot, mrug, brwi…)
  na_zywo.py               podgląd na żywo dla Studio (rysuje ujęcia z kodu, odświeża po zapisie)
  kontrola_ruchu.py, kontrola_ukladu.py, kontrola_ciaglosci.py, kontrola_scenografii.py
  studio_film.py, studio_pc.py, zloz.py, lektor_en.py, pc/*.bat   Studio, składanie, lektor, render u reżysera
output/pierwszy-cesarz/papier.py   SILNIK (wspólny; importowany przez zestaw filmu)
```

`render.FNS = [getattr(ujecia_a, "s_"+k) or getattr(ujecia_b, "s_"+k) for k in KOL]` — ujęcie istnieje, gdy w jednym
z modułów jest funkcja `s_<klucz>`. Nic nie trzeba rejestrować.

**Nowy film**: skopiuj z poprzedniego filmu `render.py`, `scena.py` (szkielet), `uklad.py`, `uklad_<film>.py`,
`na_zywo.py`, kontrole i `studio_*`; zmień ścieżki `docs/filmy/<film>`; napisz od zera `zestaw_<film>.py` (kraj, epoka,
obsada, palety) i ujęcia. Silnik `papier.py` zostaje wspólny.

## Konwencje silnika `papier.py`

- Kadr wzorcowy **1280 × 720, 24 kl./s**; `CX, CY = 640, 360`. Przy `m = 1` świat = ekran (piksel świata = piksel kadru).
- **Plany głębi `p`** (odwrotność odległości od kamery): `niebo 0.14 … wzgorza 0.68, drzewa 0.72, lalki 0.80,
  rekwizyty 0.84, rampa 0.88, rama 1.0`. Większe `p` = bliżej kamery = rysowane później (zasłania). Paralaksa: bliskie
  plany przesuwają się szybciej przy jeździe kamery.
- Scena: **`STOPY = 708`** (linia stóp lalek), **`RAMPA = 676`** (górna krawędź rampy — wszystko poniżej ok. 676 na planie
  lalek chowa się za rampą; rzecz na ziemi trzymaj `y ≤ 690` albo na planie przed rampą).
- Dekoracje danego miejsca: własne plany `P_<MIEJSCE> = P.lalki - 0.07` (ściana), `-0.035` (meble w tle), `-0.03` (maszyny),
  `-0.022` (postać za maszynami), `P.lalki - 0.006` (stos przed lalką) itd. Różnice rzędu 0,001 rozstrzygają, co przed czym.

### `st.put` — kładzenie wycinka

```python
st.put(spr, x, y, p, h=None, w=None, anchor=(0.5, 1.0), rot=0.0, sx=1.0, sy=1.0, alpha=1.0,
       shadow=True, blur=None, tint=None, haze=None, mode="over", z=0.0)
```
- `(x, y)` w kadrze wzorcowym, `anchor` — punkt wycinka w ułamkach (domyślnie środek dołu = stopy).
- `h` albo `w` — rozmiar w kadrze. `sx=-1` odbicie. `sy=0.5` spłaszczenie (rzecz leżąca, rzut z ukosa).
- **`rot` w stopniach, dodatni zgodnie z ruchem wskazówek zegara na ekranie.** Punkt odsunięty od kotwicy o `(0, -d)`
  po obrocie `rot` ląduje w `(x + sin(rot)·d, y − cos(rot)·d)` — z tego licz zawiasy pokrywek, końce wskazówek itp.
- `shadow`: `True` (cień planu), `None` (bez), `(dx, dy, miękkość, siła)`.
- `mode="add"` + `J.glow()` — światło (lampy, poświata); `tint=(r, g, b)` w ułamkach — barwienie.
- `z` — kolejność w obrębie tego samego planu.

`st.line(pts, p, width=1.4, color=(60,48,40), alpha=0.9, z=0.0)` — kreska (nogi kozłów, wskazówki zegara, sznurki).

### Kamera: `plany`

```python
plany(st, t, klucz, (None, x, y, m), ("słowo", x2, y2, m2), (3.2, x3, y3, m3))
```
- `(x, y)` — punkt świata w środku kadru, `m` — powiększenie (1.0 = cała scena 1280 px; 1.85 = plan pełny; 2.3 = bliżej).
- Pierwszy element: `None` (od początku), nazwa słowa (cięcie na słowie lektora) albo sekunda. Cięcia są twarde.
- W obrębie planu kamera sama lekko dojeżdża (2,5% w 4 s) i pływa jak z ręki; `x`, `y`, `m` mogą być funkcjami czasu
  (jazda za postacią).
- Zdarzenie trzymaj nad dolną ⅕ kadru (pasek napisów).

### Czas: słowa lektora

- `sl(klucz, "słowo", n=1)` — sekunda ujęcia, w której lektor zaczyna mówić słowo (z nagrania, a przed nagraniem z tempa
  rozpiski). Liczby słownie jak w `SLOWNIE` („1973” → „nineteen”). **Wszystkie wydarzenia z opisu wiesz z `sl`, nie
  wpisujesz sekund na sztywno** — po nagraniu lektora akcja przesunie się sama.
- `po_kw(klucz, d=0.2)` — `d` s po ostatnim słowie (gag, puenta).
- `T` (argument funkcji ujęcia) — długość ujęcia.
- `pr(t, a, d)` — postęp 0..1 wydarzenia od `a` przez `d` s; `ease`, `ease_out`, `back(x, s)` (z odbiciem) z `papier`.
- `lot(t, t0, dl, a, b, wys)` — rzut łukiem: `(x, y, f)` albo `None` poza lotem.
- `_bump(t, t0, d)` — trójkątny impuls (drgnięcie, ugięcie przy łapaniu).

### Lalka: `K.lalka` (`uklad_<film>.py` → `uklad.Uklad.lalka`)

```python
s = K.lalka(st, t, "Warren", "wb_warren4", x, h=300, rzad="lalki", y=STOPY, flip=1, lean=0, sink=0, lift=0, hop=0,
            k=1, wejscie=True, przod=0, tyl=0, lokiec=("dol", "dol"), glebia=0, kapelusz=None, siedzi=False,
            nogi=None, tint=None)
```
- `nazwa` — imię w układzie i kontrolach (ta sama nazwa we wszystkich ujęciach sceny; `WEJSCIA_W_UJECIU` używa jej).
- `flip=1` patrzy w prawo, `-1` w lewo. **`lean` to obrót na ekranie**: dla `flip=1` pochylenie do przodu jest dodatnie,
  dla `flip=-1` ujemne.
- `przod` / `tyl` — ręka bliższa (rysowana przed ciałem) / dalsza (za ciałem): kąt w stopniach (0 opuszczona,
  90 przed siebie) albo **cel dłoni `(x, y)`** w kadrze, albo funkcja szkieletu → cel.
- `lokiec=(przod, tyl)` — w którą stronę zgina się łokieć: `"dol"`, `"gora"`, `"przod"`, `"tyl"`.
- `siedzi=True` — korpus ucięty pod biodrami (w aucie, na krześle widzianym od przodu); `sink` — opada pod rampę,
  `k` — wysunięcie zza rampy (wejście), `hop` — podskok w marszu, `glebia` — przesunięcie planu w rzędzie.
- Zwraca szkielet `s` (albo `None`, gdy lalki nie ma): `s["punkt"](u, v)` — punkt arkusza głowy/korpusu (oczy
  `(137,124)`, `(171,122)`, usta `(170,164)`, policzek ok. `(186,160)`), `s["bark_przod"]`, `s["bark_tyl"]`,
  `s["L"] = (L1, L2)` (ramię i przedramię, ok. 46 + 55 przy `h=300`), `s["przod"]["dlon"]`, `s["tyl"]["dlon"]`, `s["p"]`,
  `s["flip"]`, `s["sc"]`.

### Rzeczy w dłoni i układ

- `rzecz(st, t, nazwa, spr, s, h, chwyt=(u, v), rot=0, reka="przod", z=0.08, napis=False)` — rzecz trzymana w dłoni
  za punkt chwytu; rejestruje kontrolę „w dłoni”. **`napis=True`** dla rzeczy z napisem (gazeta, tabliczka) — nie odbija
  się lustrzanie, gdy lalka patrzy w lewo.
- `w_zasiegu(s, cel, reka)` — cel dłoni skrócony do zasięgu ręki; `nie_przy_barku(s, cel, reka)` — cel nie bliżej barku
  niż zgięta ręka (inaczej ręka go mija i kontrola układu zgłasza błąd).
- `rzad(st, t, nazwa, p)` — własny rząd układu (lalka za stołem, w drzwiach, za rowerem): kontrola wie, kto za czym stoi.
- `mrug(st, s, t, t0)`, `brwi(st, s, t, k)` (dodatnie `k` unosi brwi), `gwiazdki(...)`.
- `podpis(w, t, "Rose Blumkin", x, y, t0, dur)` — tabliczka na nitce w punkcie **świata** `(x, y)` na planie
  `P.rekwizyty + 0.02` (bliżej kamery niż lalki, więc przy jeździe i zbliżeniu przesuwa się mocniej niż lalka);
  silnik dosuwa ją do kadru (`scena._w_kadrze`), żeby nie wystawała za krawędź. Zjeżdża przez 0,9 s od `t0`, po `dur` s
  odjeżdża w górę (0,6 s). Żeby wisiała nad lalką albo zwierzęciem, sprawdź położenie na arkuszu — `x` lalki nie daje
  tego samego `x` na ekranie.
- `koniec(st, w, t, extra=ŚWIATŁO_MIEJSCA)` — zawsze ostatnia linia funkcji ujęcia: światło miejsca i zawieszki.

### `render.py`

```
python3 render.py arkusz [1,2,3] [plik]     arkusz klatek ujęć (numery od 1)
python3 render.py klatka 12.5 [plik]        jedna klatka filmu
python3 render.py kontrola [1,2,3]          test „końca świata” (płótno w barwie pustki)
python3 render.py klipy [1,2,3] <katalog>   klip mp4 na ujęcie — tylko zmienione ujęcia, tylko gdy nie ma podglądu na żywo
SZKIC=1 …  szkic 640 × 360, 12 kl./s       ROZDZIELCZOSC=1080|1440 … — tylko render końcowy reżysera
```
`render.WYCINEK = {"zap_czekoladki": ("czekoladki", od)}` — skrót ujęcia w zapowiedzi rysuje inne ujęcie od chwili `od`.
