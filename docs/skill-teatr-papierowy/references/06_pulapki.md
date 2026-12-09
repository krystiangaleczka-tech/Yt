# 06 · Pułapki — błędy, które już się zdarzyły

Każdy wiersz to błąd z tego filmu (akty 1–3) i sposób, który go usunął. Przejrzyj listę przed oddaniem ujęcia.

## Ręce i rzeczy w dłoniach

| Objaw | Przyczyna | Jak |
|---|---|---|
| Gest gagu niewidoczny | robi go ręka dalsza (`tyl`), schowana za ciałem | gag robi ręka bliższa (`przod`); dalsza trzyma (stos pudełek) |
| Łokieć przeskakuje za głowę, gdy dłoń idzie do ust | IK wybiera zgięcie „w dół” | na czas ruchu do ust `lokiec=("przod", "dol")`, dłoń zostaje pod brodą, nie na ustach |
| Kontrola układu: dłoń nie sięga celu (kilka klatek) | cel bliżej barku niż zgięta ręka | `nie_przy_barku(s, cel)`, potem `w_zasiegu` |
| Rzecz z napisem odwrócona lustrzanie | lalka patrzy w lewo, wycinek się odbija | `rzecz(..., napis=True)` |
| Gazeta zasłania twarz | rzecz trzymana na wysokości głowy | niżej i mniejsza (gazeta `h 130` przy piersi, chwyt `(0.92, 0.25)`); twarz zawsze widoczna |
| Pokrywka pudełka rozjeżdża się przy obrocie | pokrywka obracana wokół własnego środka | obróć punkt zawiasu razem z pudełkiem: `(x + sin(rot)·d, y − cos(rot)·d)` |

## Głębia, rampa, kadr

| Objaw | Przyczyna | Jak |
|---|---|---|
| Pies na podłodze bez łap / niewidoczny | rampa zasłania ok. 30 px nad `STOPY` | podłoga jazdy wyżej (`y` ok. 668) albo plan przed rampą |
| Chłopiec na rowerze znika za stosem gazet | zła kolejność rzędów | stos za rowerem (`P_PO_STOS < P_PO_ROWER`), rower za bohaterem; kamera przesunięta, żeby nic go nie zakrywało |
| Postać tła ucięta krawędzią kadru | stoi przy brzegu planu | przesuń postać albo plan kamery (drukarz x 200, plan B x 740) |
| Worek w połowie za rampą | rzecz na ziemi na planie lalek, `y` > 690 | podnieś albo daj na plan przed rampą (albo świadomie — wpisz w odstępstwa) |
| Tabliczka „ucieka” z kadru przy jeździe albo wisi daleko od tego, kto „mówi” | `podpis` stoi w świecie na planie bliższym niż lalki (paralaksa), a zjeżdża 0,9 s | `x` z położenia kamery w chwili gagu i z arkusza; `t0` tak, żeby była na dole, póki postać/zwierzę jest w kadrze („woof.” nad biegnącym psem: `t0 = po_kw − 0,3`) |
| Pusta krawędź kadru (góra) | dekoracja węższa/niższa niż plan kamery | ściana i podłoga szersze niż najszerszy plan; `render.py kontrola` |

## Ruch i czas

| Objaw | Przyczyna | Jak |
|---|---|---|
| Kontrola ruchu: pierwsza zmiana po 0,75–1,33 s | ruch w planie A zbyt subtelny (prasa w szerokim planie, lalka stoi) | coś dużego w ruchu od 1. klatki: rzecz wpada w kadr z bliska, postać już idzie, bliższy plan A |
| Akcja zepchnięta pod cięcie | wydarzenia dopiero w ostatniej ćwiartce | wydarzenia na słowach w środku kwestii; po kwestii tylko gag i osiadanie |
| Długie mrugnięcie wygląda dziwnie | `mrug(..., dl)` za długie | domyślne 0,14 s; do żucia — wypchany policzek i brwi, nie zamknięte oczy |
| Sekundy na sztywno rozjeżdżają się z lektorem | stałe zamiast `sl()` | każdy czas wydarzenia z `sl(k, "słowo")` / `po_kw(k)` |

## Narzędzia i pliki

| Objaw | Przyczyna | Jak |
|---|---|---|
| PNG podglądu wylądował w katalogu filmu | `podglad.py` robi `chdir` do filmu, ścieżka była względna | zawsze bezwzględna ścieżka wyjścia (scratchpad) |
| Kontrola na całym filmie, gdy chciałeś jedno ujęcie | uruchomiona bez kluczy | zawsze klucze; bez kluczy tylko świadomie (ciągłość przed commitem) |
| Raport ciągłości w repo opisuje tylko 1 ujęcie | ostatni przebieg był z kluczami | przed commitem przebieg bez kluczy |
| `NameError` dopiero w renderze | brak importu stałej (`P_PO_STOS`) w `ujecia_b.py` | `python3 -c "import ast; ast.parse(open('ujecia_b.py').read())"` i import modułu przed kontrolami |
| Napis „schowany” | w rzeczywistości plan kamery go nie obejmował | sprawdź plan na arkuszu, zanim zaczniesz szukać zasłony |

## Treść i zasady reżysera

- Gag w scenie poważnej — usuń (zasady 8.12). Gag zawsze po kwestii, nie w trakcie.
- Lektor mówi „Washington Post”, a ekran pokazuje coś innego — ekran pokazuje to, o czym mowa, od razu czytelnie.
- Dekoracja podobna do innego miejsca (te same barwy, ten sam układ) — nowa paleta i wnętrze.
- Wariant postaci z przeszłości (chłopiec z aktu I w scenie 1973) — odróżnij go (sepia, `tint`), żeby widz wiedział,
  że to wspomnienie; pies po latach — siwy (`pies_wb(siwy=True)`).
- Zmieniłeś coś, o co reżyser nie prosił (teaser, zatwierdzone ujęcie) — cofnij. Zapowiedź zmienia się tylko przez
  ujęcie źródłowe.
