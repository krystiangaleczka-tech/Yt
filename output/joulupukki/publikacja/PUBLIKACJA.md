# Joulupukki — zestaw publikacji (EN)

Reżyser 4.12.2026: „po tym renderuj 1080p, 3x tytuł (sprawdź, jakie jest obłożenie, analizę w wyszukiwarce YouTube),
1x opis, 3x miniaturka 1080p”.

## Plik

- `Joulupukki_1080p_YouTube.mp4` (w `~/Downloads/Joulupukki_final_4.12/`): render końcowy 1920 × 1080, 24 kl./s, CRF 17,
  x264 slow (jak `pc/2_renderuj_film.bat`), lektor, muzyka 0,8 i efekty 1,0 jak w Studio; 4:38,3, 44 ujęcia.
  Sprawdzone 4.12 15:42: 909 MB, 26 Mbit/s, AAC 251 kbit/s, −14,2 LUFS, szczyt −2,5 dBTP; klatki zmienionych ujęć obejrzane.
- Klipy: `output/joulupukki/build/final_1080p/klipy` (FILM=1, ROZDZIELCZOSC=1080).

## Tytuły i obłożenie (wyszukiwarka YouTube, 4.12.2026)

Co jest teraz w wyszukiwarce:
- **Długi format o kozle prawie pusty.** Największy film o tym kącie z ostatniego miesiąca: „Joulupukki: Finland's Santa
  Was a Goat!” (Catch Our Season, 8:57): 303 wyświetlenia w 2 tygodnie. Dalej „The Dark Origins of Santa: Meet Finland's
  Goat-Horned Terror” (3:46): 112 w 11 miesięcy, „The Yule Goat: The Christmas Monster That Came Before Santa” (5:29):
  15 w 2 tygodnie. Starsze długie: „The GOAT of Holiday Animals” (Extra History) 305 tys., Tom Scott o Gävle 1,36 mln.
- **Shortsy o kozle są w tym tygodniu bardzo gorące**, głównie o Gävle. Kilkanaście z ostatnich 1–5 dni:
  - „THE CHRISTMAS GOAT THE WORLD WATCHES”: 31 tys. w 1 dzień;
  - „Santa Shot a Flaming Arrow at a Giant Christmas Goat”: 16 tys. w 2 dni;
  - „Finland's Santa Claus Is a Yule Goat”: 25 tys. w 4 tygodnie;
  - wiele po 0,3–3 tys.

  To dobry znak dla Shortsów z tego filmu. Tytuł długiego filmu nie powinien jednak brzmieć jak kolejny Shorts o Gävle.
- **Ogromny stały popyt na „origin of Santa Claus”**:
  - CGP Grey, „A Brief History of Santa”: 3,4 mln;
  - Jon Solo: 384 tys.;
  - Shortsy „The origin of Santa Claus”: 10,8 mln i 7,3 mln.

| Para | Tytuł EN | Dokładne brzmienie w wyszukiwarce | Najbliższe istniejące | Miniatura |
|---|---|---|---|---|
| 1 (wpisać pierwszą) | How a Greedy Goat Became Santa Claus | brak | „The Surprising Goat Origin Story of Santa Claus” (Shorts, 1,9 tys., 11 mies.), „Santa Used to Be a Scary Goat” (Shorts, 1,5 tys., 2 dni) | B: duży Mikołaj na saniach z trzema reniferami (zaprzęg jedzie w lewo), za saniami jego cień z rogami, „WAIT… HORNS?!” |
| 2 | Before Santa, a Goat Knocked on Your Door | brak | „Yule Goat: The Christmas Visitor Who Came Before Santa” (Shorts, 809, 3 tyg.), „Day 13 — The Goat at the Door…” (Shorts, 186) | A: kozioł w masce z kory z czerwonym kubkiem w progu dzisiejszego domu, duże dzieci, „THAT'S NOT SANTA!” |
| 3 | Finland's Santa Was No Saint — His Name Means 'Christmas Goat' | brak | „Joulupukki: Why Finland's Santa Is Called the 'Christmas Goat'” (Shorts, 67), „Why Finland Calls Father Christmas 'the Yule Goat'” (Shorts, 29), „Santa Was Not Always Nice” (Shorts, 851) | C: kozioł z chochlą w uniesionej dłoni przy choince i rodzinie, jedna tabliczka „SANTA = GOAT?!” |

**Para 1.** Mostem jest wielki popyt na „origin of Santa”, po tej stronie, której ludzie szukają. To też pytanie samego
filmu w 0:38 („How did a greedy goat turn into the kindest visitor of the year?”). Miniatura B jest najmocniejsza:
znana ikona (Mikołaj z zaprzęgiem) i od razu zgrzyt (cień z rogami). Dlatego od 4.12 ta para idzie pierwsza (ocena
miniaturek z rozmowy reżysera: „B najlepsza na start”).

**Para 2.** Obiecuje dokładnie pierwsze 40 s filmu: pukanie, kozioł w progu, grzane wino. Takiego brzmienia nie ma
w wyszukiwarce. To główna para z karty filmu.

**Para 3.** Gra na zaskoczeniu „Mikołaj to kozioł”. W tym brzmieniu jest najwięcej małych Shortsów o prawie tym samym.
Wyróżnia ją „No Saint”, dlatego jest trzecia.

Odpadło:
- „Santa Claus vs the Christmas Goat” (kąt C z karty). W tym tygodniu są Shortsy „Santa Shot a Flaming Arrow at a Giant
  Christmas Goat” (16 tys.), a Gävle to w filmie tylko jedno ujęcie.
- „Why Finland's Santa Was Actually a Goat”. To prawie „Joulupukki: Finland's Santa Was a Goat!” i „Why Finland's Santa
  Is a Goat”.

Test & Compare: najpierw para 1. Wyników nie czytaj po jednym dniu (Podręcznik → Publikacja).

## Miniaturki

Pliki są w `output/joulupukki/miniatura/` i w `~/Downloads/Joulupukki_final_4.12/`:
- `miniatura_A_1080p.png`, `.jpg`, i tak samo dla B i C;
- wersja 4K do wgrania z komputera: `miniatura_*_4k_fuji.png`.

Jak powstały:
- skrypt `output/joulupukki/miniatura.py`;
- te same ujęcia i silnik co film, kamera w zbliżeniu (Wytyczne 5.1);
- poprawki 4.12 tylko na miniaturce (film bez zmian, Wytyczne 5.7):
  - wszędzie postacie większe;
  - A: czerwony kubek (biały zlewał się z futrem kozła) i „THAT'S NOT SANTA!”;
  - B: kadr w lustrze (zaprzęg jedzie w lewo, renifery po lewej), większe sanie i renifery, bez skrzynki i góry listów,
    bez różowego filtra zachodu, sanie bordowe, czerwień nasycona, tabliczka z lewej;
  - C: jedna tabliczka, garnek bez etykiety ALCOHOL-FREE, kozioł niżej i bardziej w lewo, żeby było widać chochlę;
- poprzednie wersje są w `~/Downloads/Joulupukki_final_4.12/stare_miniatury/`;
- rysunek w 4K, papierowe tabliczki na nitkach;
- Fujifilm MOC 0,5, JASNOSC 0,07;
- zapis w 1920 × 1080, JPG do 2 MB.

## Opis

`opis_en.txt` zawiera wstęp, rozdziały, źródła, „How this video was made” i trzy hasztagi.

**Rozdziały** to początki aktów na osi renderu końcowego, zaokrąglone w dół. Każdy trwa co najmniej 10 s.
- Prolog trwa tylko 8,9 s, więc nie ma osobnego rozdziału. Pierwszy rozdział (0:00) obejmuje prolog i hak do 0:40.
- Akt III jest podzielony na rozdziały „Ameryka” (2:42) i „Korvatunturi” (3:13).

W Studio YouTube wyłącz rozdziały automatyczne.

## Przypięty komentarz

Korvatunturi, the "Ear Fell" where Santa supposedly listens to every wish, sits right on the Finnish–Russian border: to
climb it you need written permission from the Finnish Border Guard. Does anyone knock on YOUR door on Christmas Eve? 🐐🚪

(Źródło: SummitPost „Korvatunturi” i luontoon.fi, szlak Kemihaara–Korvatunturinmurusta: szczyt w strefie przygranicznej,
wejście za pisemną zgodą Straży Granicznej, bezpłatną.)

## Ustawienia

- Nie dla dzieci.
- Kategoria: Edukacja.
- Ekran końcowy na ostatnim ujęciu, tak żeby nie zasłaniał lalek.
- Najpierw Niepubliczny: sprawdź 1080p, rozdziały i dźwięk.
- Publikacja przed 24.12 (karta filmu: popyt rośnie do Wigilii).
