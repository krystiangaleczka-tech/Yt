"""Rozpiska Shortsa „Lithuania 1992 — Olympic Bronze in Grateful Dead Shirts” (teatr papierowy w pionie 9:16, EN, ≤ 60 s,
kanał „Paper History”).

Reżyser 1.12.2026: „zrób teraz /short-tematy … Wybierz najlepszy · /short-nowy …” — wybór z siedmiu kandydatów
(docs/shortsy/kandydaci_2026-12-01.md): Litwa 1992, bo ta historia ma Shortsy z 2,3 mln, 252 tys. i 134 tys. wyświetleń,
a w tym tygodniu nie wrzucił jej nikt; dumna strona — Litwa (była w „Grunwaldzie”, najlepszym starcie kanału).

Przepis: Podręcznik → „Shorts od A do Z” (rozdział 12) i „Shortsy: szukanie tematów” (rozdział 11); silnik Shortsa
„Zjednoczenie Włoch” (gałąź zjednoczenie-wloch): rama w pionie, znaki „à la After Effects”, przejścia, zimne otwarcie.
- **Najwyżej 60 s**, 57–60 s jak poprzednie Shortsy (plan eksperymentów zmienia tylko otwarcie); lektor prawie bez przerw.
- **Otwarcie to zdarzenie** (zasada 4): próbka dwóch otwarć (etap 5) — A „podium_a” (Litwini zrywają dresy na podium,
  pod spodem koszulki tie-dye z kościotrupem) i B „podium_b” (Sabonis: złoto dla ZSRR w 1988, brąz w 1992). Reżyser 1.12
  przysłał ocenę Gemini, która wzięła A i B za jeden wstęp i go pochwaliła („Mocny start”, hak 0:00–0:06, puenta przejścia
  1988 → 1992 w 0:10–0:15), z poprawkami: dynamika 0:06–0:10 (wejście w historię Sabonisa statyczne), napisy nad przyciskami
  Shorts, medale od razu do rozróżnienia; reżyser: „Zawsze się słuchaj osądu Gemini”. Dlatego zostają oba, jedno po
  drugim: hak A, potem paradoks B (już bez kurtyny, z ruchem od pierwszej klatki i z podpisanymi medalami).
- **Klamra i pętla** (zasada 3): pierwszy i ostatni kadr to to samo podium; ostatnia klatka wraca do pierwszej.

ujęcie: (klucz, kadr, ruch, sekundy, opis wydarzenia, dźwięk)
- klucz — funkcja ujęcia `s_<klucz>` w output/litwa-1992/ujecia.py;
- kadr: PO plan ogólny, PP plan pełny, PŚ plan średni, Z zbliżenie, D detal; ruch: stat, naj, odj, pan, jaz;
- sekundy None: z kwestii (oddech + nagranie lektora albo słowa / TEMPO_EN + pauza + WYDLUZ);
- dźwięk zaczynający się od „L:” to kwestia lektora po angielsku; sekundy w opisie liczone od początku ujęcia z tempa
  lektora — w rysunku wydarzenia stoją na słowach prawdziwego nagrania (`<klucz>.slowa.json`, scena_lt.sl).
"""
import json
from pathlib import Path

N = None
AKTY = [
 (1, "Brąz w koszulkach zespołu rockowego",
  "8 sierpnia 1992 r. w Barcelonie Litwini odbierają olimpijski brąz w psychodelicznych koszulkach tie-dye z kościotrupem, "
  "który wsadza piłkę do kosza. Dlaczego? W 1990 r. Litwa ogłosiła niepodległość, Moskwa odpowiedziała blokadą, a nowe państwo "
  "nie miało pieniędzy. Gwiazda NBA Šarūnas Marčiulionis szukał sponsorów w San Francisco i zapukał do garażu, w którym "
  "próbowali Grateful Dead. Zespół wypisał czek (5000 dolarów) i pozwolił drużynie sprzedawać koszulki w barwach Litwy "
  "(projekt Grega Speirsa) — przebój igrzysk. W półfinale Dream Team rozbił Litwę 127:76, a o brąz grała z Drużyną Zjednoczoną, "
  "czyli resztą drużyny ZSRR, w której stało czterech ich kolegów ze złotej drużyny ZSRR z Seulu 1988. Litwa wygrała 82:78 "
  "i medale odebrała w koszulkach Grateful Dead.",
  [("Podium w Barcelonie, 8 sierpnia 1992", "Hala Palau Sant Jordi w Barcelonie: granatowe tło z trybunami (rzędy "
    "papierowych główek z flagami), reflektory z góry, szarfa „BARCELONA 1992”, trzy maszty flag, podium 2–1–3", [
     ("Otwarcie (próbka: A albo B)", [
      ("podium_a", "PO", "naj", N,
       "HAK — Litwini zrywają dresy na podium; pierwsza klatka — kurtyna uchylona, za nią podium w hali, reflektory omiatają scenę; na stopniu 1 trzech Amerykanów "
       "w granatowych dresach „USA”, na stopniu 2 trzech Chorwatów w czerwonych dresach z szachownicą, na stopniu 3 trzech "
       "Litwinów w szarozielonych dresach zapiętych pod szyję. Kurtyna rozsuwa się w 0,35 s, kamera powoli najeżdża na stopień "
       "3. 0,5 s (ChatGPT 1.12, reżyser: „zrób to co mówią”: koszulki już w pierwszej sekundzie): trzej Litwini jednym ruchem "
       "zrywają kurtki — kurtki koziołkują w górę za kadr, pod spodem koszulki tie-dye z kościotrupem, pierścienie światła. 0,6 s „1992”: zjeżdża zawieszka „BARCELONA 1992”, flesze w tłumie. "
       "(Reżyser 1.12 „popraw 1–4 s”: gest na każdym słowie, krótkie pchnięcia kamery; numer „3” i stopy Litwinów nad napisem — Gemini 1.12.) "
       "1,5 s „Lithuania”: na trzecim maszcie wystrzeliwuje w górę flaga Litwy (żółto-zielono-czerwona, fala i błysk), Litwini po kolei machają do trybun. "
       "2,6 s „went up”: Litwini podskakują falą od lewej do prawej z rękami w górę. 3,2 s „Olympic”: flesze fotoreporterów. "
       "3,5 s „bronze”: na szyje trzech Litwinów spadają po kolei brązowe medale na wstążkach, błysk, flesze. 3,9 s "
       "„dressed”: podskok w koszulkach, drugi pierścień światła, reflektory robią się kolorowe. 4,7 s „Grateful Dead”: na nitkach "
       "zjeżdża kosz, a zza rampy wyskakuje wielki papierowy kościotrup w spodenkach tie-dye i wsadza piłkę do kosza (piłka "
       "przelatuje przez obręcz, fala), potem chowa się z powrotem. GAG po kwestii: Amerykanin z prawej na stopniu 1 obraca się "
       "do Litwinów, obok niego tabliczka „WAIT… WHAT?”.",
       "L: In 1992, Lithuania went up for Olympic bronze dressed for a Grateful Dead concert."),
     ]),
   ]),
   ("Seul 1988 → Barcelona 1992: Sabonis", "Ciemna scena z aksamitną ścianą i jednym reflektorem z góry, maszt z boku", [
     ("Paradoks", [
      ("podium_b", "PŚ", "naj", N,
       "PARADOKS — Sabonis: złoto dla ZSRR, potem brąz z Litwą; przejście: przetarcie w bok z podium. Ciemna scena, jeden "
       "reflektor; od pierwszej klatki z prawej wjeżdża ze smugą ruchu bardzo wysoki Arvydas Sabonis (2,20 m) w czerwonym "
       "dresie „CCCP”, ląduje z podskokiem, rozbłysk za nim; kamera od razu najeżdża (reżyser 1.12 za Gemini: wejście w historię "
       "Sabonisa nie może stać). 0,4 s „1988”: zjeżdża zawieszka „SEOUL 1988”, podpis „ARVYDAS SABONIS”, Sabonis macha do trybun (Gemini 1.12: bez "
       "stania w miejscu, gest na każdym słowie). 1,2 s „won”: Sabonis podnosi ręce jak po zwycięstwie. 1,8 s „gold”: na nitce zjeżdża złoty medal na czerwonej wstążce i zawisa mu na "
       "szyi, błysk, tabliczka „1988 GOLD”, złoto świeci, Sabonis pochyla się do medalu. 2,4 s „Soviet Union”: wskazuje ręką "
       "maszt, na którym wjeżdża czerwona flaga ZSRR, scena czerwienieje. "
       "3,8 s „1992”: błysk — lalka obraca się jak kartka i stoi w koszulce tie-dye, „SEOUL 1988” odjeżdża, zjeżdża "
       "„BARCELONA 1992” (po lewej, tuż pod połową ekranu — reżyser 1.12), flaga ZSRR spada z masztu, Sabonis kołysze się w tie-dye. 4,4 s (zaraz po zmianie stroju; reżyser 1.12: „ta piłka ma szybciej spaść… lewo, prawo… zza tyłu jego głowy do końca "
       "lewej ręki i potem z końca lewej ręki do końca prawej ręki”): Sabonis rozkłada ręce jak na równoważni, lekki przechył "
       "całej postaci — lewa ręka niżej, prawa wyżej; złoto 1988 z szyi w prawej dłoni („1988 GOLD”), brąz na nitce spada do "
       "lewej („1992 BRONZE”); „BARCELONA 1992” odjeżdża. 4,7 s: zza kadru spada piłka podrzucona na „won”, przelatuje za "
       "głową i toczy się do końca lewej ręki. 5,4 s: przechył w drugą stronę — prawa niżej, lewa wyżej; piłka toczy się "
       "z końca lewej ręki za głową do końca prawej, spada z dłoni i wylatuje za kadr po prawej — za kadrem głuche uderzenie i wrzask trafionego kota (reżyser 1.12). 5,5 s „beat”: pod nogi "
       "spadają podarte kawałki czerwonej flagi. GAG: gdy piłka spada z prawej dłoni, wyskakuje tabliczka „IT'S COMPLICATED.” "
       "i stoi co najmniej 1,5 s przed przetarciem (Gemini 1.12: wchodziła 0,2 s przed końcem ujęcia).",
       "L: In 1988, he won Olympic gold for the Soviet Union. In 1992, he beat what was left of it."),
     ]),
   ]),
   ("Mapa: Litwa odchodzi od ZSRR, 1990", "Papierowa mapa Europy Wschodniej (pierwsze podejście do mapy: ZSRR jako jeden "
    "czerwony arkusz, Litwa nad Bałtykiem)", [
     ("Niepodległość i blokada", [
      ("mapa", "PO", "naj", N,
       "Przejście: przelot w głąb przez flagę Litwy na mapę. Mapa: ZSRR jako jeden czerwony arkusz (z Rosją także na zbliżeniu — reżyser 1.12), zawieszka „1990”. Od "
       "pierwszej klatki z prawej (wschodnie końce granicy) po całej granicy ZSRR biegną dwie białe świecące linie z jasną "
       "głową i ogonem — północna wzdłuż Arktyki, południowa przez Azję Środkową i Morze Czarne — i kończą się na wybrzeżu "
       "Litwy (reżyser 1.12: „od prawej do lewej, skończ obok Litwy”); granica pulsuje i gaśnie, gdy kamera nurkuje do Litwy. 0,6 s "
       "„broken away”: Litwa odrywa się od czerwonego arkusza (szarpnięcie, rozdarcie papieru), wyskakuje w górę i zmienia barwę "
       "na żółto-zielono-czerwoną, pierścień fali, podpis „LITHUANIA”. 2,2 s „new country”: z Moskwy kreśli się czerwona "
       "strzałka do Litwy, na granicy wyskakuje szlaban i tabliczka „BLOCKADE” (beczki z ropą zawracają). 3,4 s „broke”: nad "
       "Litwą wyskakuje skarbonka-świnka, licznik kasy spada do „$0”; GAG: ze skarbonki wylatuje ćma.",
       "L: Lithuania had just broken away from the Soviet Union, and the new country was broke."),
     ]),
   ]),
   ("San Francisco, zima 1991/92", "Strome ulice San Francisco: kolorowe wiktoriańskie domy, w tle Golden Gate we mgle, "
    "tramwaj linowy; potem garaż z bramą rolowaną", [
     ("Gwiazda NBA szuka pieniędzy", [
      ("drzwi", "PO", "jaz", N,
       "Przejście: przetarcie w bok. Stroma ulica, wiktoriańskie domy, Golden Gate we mgle; w ciemnym górnym oknie drugiego "
       "domu sąsiadka w różowym swetrze przez całe ujęcie macha ręką (reżyser 1.12). 0,3 s „NBA star”: od lewej wchodzi "
       "pod górę bardzo wysoki Šarūnas Marčiulionis w dresie z napisem „LITHUANIA” i z teczką, nad głową podpis „MARČIULIONIS "
       "· NBA STAR”; chodzi równym tempem od domu do domu (reżyser 2.12: do pierwszego szedł za wolno, do następnych za "
       "szybko). 1,2 s „NBA star”: puka do pierwszych drzwi — drzwi się otwierają i trzaskają, tabliczka „NO!”. 2,9 s "
       "„knocking on doors”: puka do drugich drzwi — wylatuje kot, „NOPE!”. 3,6 s „San Francisco”: za nim przejeżdża "
       "tramwaj linowy (dzwonek), Marčiulionis idzie pod żółty dom. GAG po kwestii (4,4 s, reżyser 1.12): "
       "przebieżka pod żółty dom — w ciemnym górnym oknie wynurza się chłopak i zrzuca mu piłkę łukiem na głowę, błysk, piłka "
       "odbija się w dół ulicy, Marčiulionis się odchyla, gwiazdki, „OUCH!”. (1.12: po nowym, "
       "krótszym nagraniu dwoje drzwi w kwestii zamiast trzech — słowa co 0,5 s.)",
       "L: So the team's NBA star went knocking on doors in San Francisco."),
      ("garaz", "PP", "naj", N,
       "Brama garażu. 0,4 s „garage door”: Marčiulionis puka, brama rolowana jedzie w górę; w środku czterech długowłosych "
       "muzyków z gitarami i perkusją, kolorowe światła, nuty wylatują z gitar, podpis „GRATEFUL DEAD”. 2,0 s „rehearsing”: "
       "grają (metal, machają głowami), nuty fruwają, muzyk z siwą brodą macha ręką „COME IN!”; na końcu słowa pałeczka zza "
       "zespołu wali w duży talerz crash nad głowami — talerz się chybocze, błysk, kamera drży (reżyser 1.12). GAG od końca kwestii (ok. 3,1 s): Marčiulionis szepcze "
       "do widza dymkiem „THESE GUYS? FAMOUS?” (wspomnienie Donniego Nelsona, NBC 2012: nie wyglądali na sławnych; 1.12 "
       "krócej, żeby dymek stał 1,5 s).",
       "L: Behind one garage door, the Grateful Dead were rehearsing."),
      ("czek", "PŚ", "stat", N,
       "Garaż z bliska. 0,3 s „wrote a check”: siwobrody muzyk wypisuje czek, licznik na czeku „$5,000”, czek przechodzi z dłoni "
       "do dłoni. 1,8 s „sell its shirts”: z góry zjeżdża karton, z którego wyskakują złożone koszulki tie-dye, tabliczka "
       "„LICENSE TO SELL”. GAG na końcu kwestii: czek robi się tie-dye, Marčiulionis podnosi go przy głowie do światła, „?”.",
       "L: The band signed a check and let the team sell its shirts."),
     ]),
   ]),
   ("Koszulki, Barcelona 1992", "Stragan pod halą w Barcelonie: sznurek z koszulkami tie-dye, tłum kibiców, palmy, Sagrada "
    "Família w tle", [
     ("Przebój igrzysk", [
      ("koszulki", "PO", "pan", N,
       "Przejście: spalenie papieru — z garażu na stragan. 0,3 s „Tie-dye”: na sznurku zjeżdżają koszulki, kolory się kręcą jak "
       "w barwniku (żółty, zielony, czerwony). 1,6 s „slam-dunking skeleton”: na środkowej koszulce kościotrup wsadza piłkę do "
       "kosza (wyskok). 3,0 s „Fans”: kibice z różnych krajów (flagi USA, Hiszpanii, Niemiec) sięgają po koszulki, koszulki "
       "znikają ze sznurka po kolei, licznik „20,000 SOLD”. GAG w „couldn't get enough” (1.12: żeby stał ok. 1,5 s): kibic "
       "w koszulce Dream Teamu obraca się jak kartka i stoi w tie-dye, „DREAM TEAM WHO?”.",
       "L: Tie-dye in Lithuania's colors, with a slam-dunking skeleton. Fans couldn't get enough."),
     ]),
   ]),
   ("Hala w Barcelonie: półfinał i mecz o brąz", "Parkiet Palau Sant Jordi z boku: kosz, tablica wyników, ławki, trybuny; "
    "drugie podejście do hali (z boku boiska, nie podium)", [
     ("Dream Team", [
      ("polfinal", "PO", "pan", N,
       "Przejście: pierścień światła. Kadr bliżej na Litwina, w plamie reflektora (Gemini 2.12: przy olbrzymach ginął na "
       "małym ekranie). Od początku mały Litwin z piłką robi mini dwutakt, wyskakuje i rzuca łukiem do kosza na "
       "stojaku — piłka przez siatkę, fala, „+2” nad nim, brawa (reżyser 1.12). 0,3 s „semifinal”: tablica wyników „SEMIFINAL”. 1,2 s „Dream Team”: wjeżdża pięciu "
       "ogromnych Amerykanów w białych strojach „USA”, gwiazdki nad nimi; 2,3 s „crushed”: tablica przeskakuje na „127–76”, "
       "kamera najeżdża na Litwina, a najbliższy z Dream Teamu bierze zamach i wali go z góry w głowę — Litwin wbity "
       "w parkiet po szyję (dziura, drzazgi, błysk, oczy X, gwiazdki; reżyser 1.12, dosłownie „crushed”); tablica z wynikiem "
       "„127–76” zjeżdża na sznurkach razem z najazdem i zostaje w kadrze, odjeżdża przy gagu. GAG po "
       "kwestii: Litwin wyskakuje z dziury i się otrzepuje, „*DUSTS OFF*” (Gemini 1.12: w zbliżeniu, bo przy "
       "olbrzymach ginął na małym ekranie).",
       "L: In the semifinal, the Dream Team crushed them."),
     ]),
     ("Mecz o brąz", [
      ("braz", "PO", "jaz", N,
       "0,3 s „bronze game”: na tablicy „BRONZE MEDAL GAME”, nad koszem zawisa brązowy medal. 1,4 s „a team”: z prawej "
       "wbiega drużyna w czerwonych strojach z napisem „UNIFIED TEAM”, za nią resztki czerwonej flagi ZSRR. 2,4 s „four of "
       "their old Soviet teammates”: nad czterema z nich i czterema Litwinami wyskakują po kolei złote medale z 1988 r., nad "
       "nimi błyska zdjęcie wspólnego podium z Seulu (wszyscy w CCCP) z tabliczką „SEOUL 1988” (1.12: osiem tabliczek „1988 "
       "GOLD” nachodziło na siebie). GAG na końcu kwestii: dwaj dawni koledzy niezręcznie machają do siebie, „HI…”.",
       "L: The bronze game was against a team with four of their old Soviet teammates."),
      ("wynik", "PP", "naj", N,
       "0,2 s „Lithuania won”: Sabonis wsadza piłkę do kosza, kosz się trzęsie, syrena, tablica „82–78”. 1,6 s „seventy-eight”: "
       "Litwini podskakują, z trybun spadają flagi Litwy. GAG w „to seventy-eight”: obok Sabonisa wyskakuje kościotrup "
       "z koszulki tie-dye, „+1 BRONZE”.",
       "L: And Lithuania won, eighty-two to seventy-eight."),
     ]),
   ]),
   ("Podium (powrót)", "To samo podium co w pierwszym ujęciu — klamra", [
     ("Klamra", [
      ("koniec", "PO", "odj", N,
       "Przejście: przelot. To samo podium co w pierwszym ujęciu, Litwini w tie-dye z medalami. 0,3 s „That's why”: kamera "
       "odjeżdża, kościotrup za podium wsadza piłkę jeszcze raz. 2,0 s „Grateful Dead concert”: hala kołysze się z flagami Litwy. "
       "Ostatnie 0,45 s: kurtyna uchyla się do tej samej szczeliny co w pierwszej klatce (pętla Shortsa).",
       "L: That's why they took their medals dressed for a Grateful Dead concert."),
     ]),
   ]),
  ]),
]

# Próbka otwarć (Podręcznik 12, etap 5): oba otwarcia stoją w rozpisce jedno po drugim, dopóki reżyser nie wybierze;
# WYBOR = "podium_a" albo "podium_b" zostawia jedno. Ostatnia kwestia dostaje klamrę z wybranym otwarciem.
OTWARCIA = ()  # po ocenie Gemini (1.12) oba otwarcia zostają jedno po drugim — nie są już wariantami do wyboru
WYBOR = None
KONIEC = {"podium_a": "L: That's why they took their medals dressed for a Grateful Dead concert.",
          "podium_b": "L: That's why he took his bronze in a Grateful Dead shirt."}

# Ujęcia akcji (konflikt na scenie) — mapa tempa (Podręcznik → Metoda filmu, 3)
AKCJA = ["podium_a", "podium_b", "mapa", "drzwi", "polfinal", "braz", "wynik"]
HAK = []
JEZYK = "en"
TEMPO_EN = 3.05  # angielski klon w tempie Shortsa (Zjednoczenie Włoch 30.11: TEATR_TEMPO=1.14)
SLOWNIE = {"1988": "nineteen eighty-eight", "1992": "nineteen ninety-two"}
# Shorts: gag na słowie albo w krótkiej pauzie — sekundy ponad pauzę po kwestii
# 1.12 po nagraniu całości: gagi z za krótkim czasem na przeczytanie dostają więcej (garaż, koszulki, półfinał, brąz),
# a ujęcia z zapasem oddają (paradoks: „IT'S COMPLICATED” wchodzi wcześniej, drzwi, wynik, koniec) — razem do 60 s
WYDLUZ = {"podium_a": 0.9, "podium_b": 0.7, "mapa": 0.3, "drzwi": 0.6, "garaz": 0.9, "czek": 0.5, "koszulki": 0.8,
          "polfinal": 1.2, "braz": 1.1, "wynik": 0.7, "koniec": 0.3}  # koniec: Gemini 1.12 — bez ogonka po puencie
PAUZA_PO = {"ujecie": 0.25, "beat": 0.3, "scena": 0.3, "akt": 0.4}
HAK_PAUZA = 1.0
# reżyser 1.12 (garaż, gra metal): „przy końcu kwestii ścisz lekko — tak jakby zrób ease-out narracji” — ostatnie `sek`
# sekund głosu łagodnie (ease) schodzą o `db` decybeli; studio_lt.lektor wgrywa tak przygotowany plik, efekty_lt miksuje
# tak samo (nagranie w lektor_en zostaje bez zmian)
LEKTOR_EASE_OUT = {"garaz": (0.8, -5.0)}
ODDECH_ZWYKLY = 0.2
ODDECH = {"podium_a": 0.3, "podium_b": 0.25}  # zimne otwarcie: kurtyna uchylona od klatki 0, lektor od 0,3 s
MAKS_S = 60.0
# przejście na początku ujęcia (render.PRZEJSCIA): rodzaj, długość w s
PRZEJSCIE = {"podium_b": ("przetarcie", 0.4), "mapa": ("zoom", 0.5), "drzwi": ("przetarcie", 0.4), "koszulki": ("spal", 0.7), "polfinal": ("pierscien", 0.5),
             "koniec": ("zoom", 0.5)}


def kwestia(dzwiek):
    return dzwiek[2:].strip() if dzwiek.startswith("L:") else ""


def slownie(txt):
    import re
    for k, v in sorted(SLOWNIE.items(), key=lambda kv: -len(kv[0])):
        txt = re.sub(rf"(?<![\w-]){re.escape(k)}(?![\w-])", v, txt)
    return txt


LEKTOR = Path(__file__).resolve().parents[4] / "output/litwa-1992/lektor_en"  # klon głosu autora (lektor_en.py), poza repo
BEZ_NAGRAN = [False]


def nagranie(dzwiek):
    """Długość nagranej kwestii (lektor_en/<klucz>.json) albo None, gdy jeszcze jej nie ma albo tekst się zmienił."""
    txt = kwestia(dzwiek)
    for f in LEKTOR.glob("*.json") if txt and LEKTOR.exists() and not BEZ_NAGRAN[0] else ():
        if f.name.endswith(".slowa.json"):
            continue
        try:
            meta = json.loads(f.read_text(encoding="utf-8"))
        except ValueError:
            continue
        if meta.get("text") == txt and "duration" in meta:
            return meta["duration"]
    return None


KLUCZ_KWESTII = {}


def okno_tempa(dzwiek, hak=False):
    """(start, długość) kwestii według tempa lektora."""
    txt = kwestia(dzwiek)
    if not txt:
        return (0.0, 0.0)
    if not KLUCZ_KWESTII:
        KLUCZ_KWESTII.update({kwestia(x[5]): x[0] for _n, _t, _o, sc in AKTY for _s, _p, bt in sc for _b, sh in bt for x in sh})
    return (ODDECH.get(KLUCZ_KWESTII.get(txt), ODDECH_ZWYKLY), len(slownie(txt).split()) / TEMPO_EN)


def okno_kwestii(dzwiek, hak=False):
    """(start, długość) kwestii w ujęciu: oddech, potem nagranie lektora — a zanim powstanie, tempo lektora."""
    start, dl = okno_tempa(dzwiek, hak)
    real = nagranie(dzwiek) if dl else None
    return (start, real if real else dl)


def _shots(shots):
    """Ujęcia beatu po wyborze otwarcia: bez otwarcia, którego reżyser nie wybrał, i z klamrą na końcu."""
    out = []
    for x in shots:
        if WYBOR and x[0] in OTWARCIA and x[0] != WYBOR:
            continue
        if x[0] == "koniec" and WYBOR:
            x = x[:5] + (KONIEC[WYBOR],)
        out.append(x)
    return out


def ujecia(akt=None):
    """Płaska lista ujęć: (akt, nr w akcie, klucz, kadr, ruch, sekundy, opis, dźwięk). Sąsiednie ujęcia różnią się co
    najmniej o ¼ s (Podręcznik, „Rytm” 2)."""
    out, prev = [], None
    for n, _, _, sceny in AKTY:
        k = 0
        for si, (_, _, beaty) in enumerate(sceny):
            for bi, (_, shots) in enumerate(beaty):
                shots = _shots(shots)
                for ui, (klucz, kadr, ruch, sec, opis, dzwiek) in enumerate(shots):
                    k += 1
                    if sec is None:
                        granica = ("ujecie" if ui < len(shots) - 1 else "beat" if bi < len(beaty) - 1
                                   else "scena" if si < len(sceny) - 1 else "akt")
                        start, mowa = okno_kwestii(dzwiek)
                        sec = round(start + mowa + PAUZA_PO[granica] + WYDLUZ.get(klucz, 0.0), 1)
                        if prev is not None and abs(sec - prev) < 0.25:
                            sec = round(prev + 0.3, 1)
                    prev = sec
                    if akt is None or akt == n:
                        out.append((n, k, klucz, kadr, ruch, sec, opis, dzwiek))
    return out


def dlugosc(rows=None):
    """Długość Shortsa po wyborze otwarcia: w próbce liczy się jedno otwarcie (dłuższe), nie oba."""
    rows = rows or ujecia()
    otw = [r[5] for r in rows if r[2] in OTWARCIA]
    return sum(r[5] for r in rows if r[2] not in OTWARCIA) + (max(otw) if otw else 0.0)


def kontrola_rytmu(rows=None):
    """Uwagi o rytmie: (1) samotne krótkie ujęcie (< 3 s) między dwoma długimi; (2) trzy ujęcia z rzędu o długościach
    w przedziale 0,6 s; (3) ujęcie z kwestią bez co najmniej dwóch chwil wydarzeń w sekundach; (4) Shorts dłuższy niż 60 s."""
    import re
    rows = rows or ujecia()
    uw = []
    for i, r in enumerate(rows):
        if 0 < i < len(rows) - 1 and r[5] < 3.0 and rows[i - 1][5] > 6.0 and rows[i + 1][5] > 6.0:
            uw.append(f"{r[2]}: samotne krótkie ujęcie {r[5]} s między {rows[i - 1][5]} a {rows[i + 1][5]} s")
        if i >= 2 and max(x[5] for x in rows[i - 2:i + 1]) - min(x[5] for x in rows[i - 2:i + 1]) < 0.6:
            uw.append(f"{r[2]}: trzy ujęcia z rzędu tej samej długości ({', '.join(str(x[5]) for x in rows[i - 2:i + 1])})")
        if kwestia(r[7]) and len(re.findall(r"\d+(?:,\d+)? s\b", r[6])) < 2:
            uw.append(f"{r[2]}: kwestia bez co najmniej dwóch wydarzeń w opisie")
    total = dlugosc(rows)
    if total > MAKS_S:
        uw.append(f"Shorts trwa {total:.1f} s — więcej niż {MAKS_S:.0f} s")
    return uw


if __name__ == "__main__":
    rows = ujecia()
    mowa = sum(okno_kwestii(r[7])[1] for r in rows)
    t = 0.0
    for r in rows:
        print(f"{r[1]:2d} {r[2]:12s} {r[5]:5.1f} s  od {t:5.1f}  {kwestia(r[7])}")
        t += r[5]
    total = dlugosc(rows)
    print(f"razem {len(rows)} ujęć, Shorts z jednym otwarciem {total:.1f} s, lektor {mowa:.0f} s, "
          f"słów (z otwarciem A) {sum(len(slownie(kwestia(r[7])).split()) for r in rows if r[2] != 'podium_b')}")
    uw = kontrola_rytmu(rows)
    print(f"kontrola rytmu: {len(uw)} uwag")
    for u in uw:
        print("  -", u)
