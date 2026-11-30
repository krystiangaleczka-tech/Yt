"""Rozpiska Shortsa „Italy Didn't Exist — How 7 States Became One” (teatr papierowy w pionie 9:16, EN, ≤ 60 s, kanał
„Paper History”).

Reżyser 30.11.2026: „Chcę teraz zrobić shorts dla Paper History na temat Zjednoczenie Włoch… na pewno chcę, abyś dał więcej
shotów z mapy świata, bo jest jej za mało, więcej animacji takich a'la after effectsowych, np. z tego filmu .mp4
(France vs England, GeoGlobeTales) i możesz te animacje zrobić (szczególnie przejść, postaci, mowy i inne). Chcę, abyś przy
okazji zawarł jakiś jeden shot, w którym dwa ludziki włoskie, jeden jest po jednej stronie wioski, a drugi po drugiej, próbują
się dogadać po włosku te same zdania, ale nie potrafią, bo Włosi mieli tak zróżnicowane dialekty, że nawet wieś obok wsi,
miasto obok miasta nie były w stanie się ze sobą dogadać, i dopiero niedawno (sprawdź kiedy) ustanowili jeden dialekt jako
główny.”

Wnioski z wyników „Grunwaldu” i „Białego Domu” (Studio YouTube 30.11: obejrzało 58,9 % i 51,6 %, przesunęło 41,1 % i 48,5 %;
kto został, oglądał do końca i w pętli — średnio 0:58 z 0:58 i 1:11 z 0:59): tracimy widzów w pierwszej sekundzie, nie w
środku. Dlatego (Podręcznik → Shortsy, eksperymenty 1 i 3): **zimne otwarcie** — od klatki 0 kamera leci nad mapą świata na
Półwysep, kurtyna jest uchylona i rozsuwa się w 0,35 s, lektor od 0,3 s, zwrot w pierwszym zdaniu (1,4 s „Italy didn't
exist”). Pętla: Shorts kończy się odlotem na tę samą mapę świata i uchyleniem kurtyny — ostatnia klatka = pierwsza.

Przepis Shortsa jak w „Grunwaldzie” i „Białym Domu” (Podręcznik → Publikacja, „Shorts rysowany od zera w pionie”):
- **najwyżej 60 s**; lektor prawie bez przerw (oddech 0,2 s, pauza 0,25–0,6 s), gag na słowie albo w krótkiej pauzie;
- obraz pionowy 9:16: scena w otworze ramy (y 118–1000 kadru 720 × 1280), u góry zaczepka na lambrekinie, pod lampkami rampy
  duże napisy; napisy w kadrze grube i duże (pod telefon).
- **Nowe (reżyser 30.11): animacje „à la After Effects”** z filmu wzorcowego — wyskok z odbiciem (pop), licznik liczb,
  dymki mowy z tekstem pisanym na oczach, kreślona strzałka, „+1” z poświatą, pierścień fali przy zmianie koloru krainy,
  usta i ręce lalki w mowie; **przejścia między ujęciami** (render.PRZEJSCIA): przelot w głąb (zoom), spalenie papieru,
  pierścień światła, przetarcie z rozmyciem ruchu, odlot do mapy świata.

ujęcie: (klucz, kadr, ruch, sekundy, opis wydarzenia, dźwięk)
- klucz — funkcja ujęcia `s_<klucz>` w output/zjednoczenie-wloch/ujecia.py;
- kadr: PO plan ogólny, PP plan pełny, PŚ plan średni, Z zbliżenie, D detal; ruch: stat, naj, odj, pan, jaz;
- sekundy None: z kwestii (oddech + nagranie lektora albo słowa / TEMPO_EN + pauza + WYDLUZ);
- dźwięk zaczynający się od „L:” to kwestia lektora po angielsku; sekundy w opisie liczone od początku ujęcia z tempa
  lektora — w rysunku wydarzenia stoją na słowach prawdziwego nagrania (`<klucz>.slowa.json`, scena_it.sl).
"""
import json
from pathlib import Path

N = None
AKTY = [
 (1, "Jak siedem państw stało się Włochami",
  "W 1850 r. nie ma Włoch: siedem państw, Austria na północy, papież w Rzymie i dialekty, w których sąsiedzi się nie rozumieją. "
  "Metternich drwi z „wyrażenia geograficznego”; Cavour w Plombières kupuje pomoc Napoleona III za Niceę i Sabaudię; w 1859 r. "
  "Austria przegrywa, Piemont bierze Lombardię i sąsiadów; w 1860 r. Garibaldi z Tysiącem zdobywa Sycylię i Neapol i oddaje je "
  "królowi pod Teano; w 1861 r. powstaje Królestwo Włoch, potem Wenecja (1866) i Rzym (1870). Ale Włosi się nie rozumieją: "
  "może jeden na czterdziestu mówi po włosku. Wybrano dialekt Florencji, uczy go szkoła i telewizja — a jeszcze w 2015 r. "
  "mniej niż połowa Włochów mówi w domu głównie po włosku (ISTAT).",
  [("Mapa świata i Półwysep", "Papierowa mapa świata → Europa → Półwysep Apeniński w 1850 r. (pierwsze podejście do mapy: "
    "lot z całego świata, siedem kolorowych państw)", [
     ("Nie ma Włoch", [
      ("swiat", "PO", "naj", N,
       "Pierwsza klatka: kurtyna uchylona, za nią papierowa mapa świata (kontynenty z jasnego papieru na niebieskim morzu, "
       "siatka południków); kurtyna rozsuwa się w 0,35 s, a kamera od 0,0 s leci przez Atlantyk nad Europę i na Półwysep "
       "Apeniński. 0,6 s „1850”: zjeżdża zawieszka „1850”. 1,4 s „didn't exist”: nad butem wyskakuje tabliczka „ITALY?” i "
       "przekreśla ją czerwony X (pop z dźwiękiem). 2,3 s „seven states”: but pęka na siedem kolorowych kawałków (Sardynia-"
       "Piemont, Lombardia-Wenecja, Parma, Modena, Toskania, Państwo Kościelne, Obojga Sycylii), każdy podskakuje po kolei "
       "z cieniem, a licznik nad nimi liczy 1…7. 3,6 s „hardly anyone spoke Italian”: nad kawałkami wyskakują dymki z "
       "powitaniami w dialektach („CERÈA!”, „BONDÌ!”, „AÒ!”, „UÈ!”, „SABBINIDICA!”). GAG 4,9 s: dwa dymki zderzają się "
       "nad Apeninami, nad nimi „???”.",
       "L: In 1850, Italy didn't exist: just seven states, and hardly anyone spoke Italian."),
      ("metternich", "PŚ", "odj", N,
       "Ciągłość mapy: kamera odjeżdża na północ, nad Alpami żółknie Cesarstwo Austriackie z napisem „AUSTRIA”. 0,4 s "
       "„chancellor”: w Wiedniu wyskakuje z odbiciem lalka kanclerza Metternicha (ciemny frak, wysoki kołnierz, siwe "
       "włosy, order na szarfie), podpis „METTERNICH, AUSTRIA”. 1,3 s „geographical expression”: z ust wylatuje dymek "
       "„JUST A GEOGRAPHICAL EXPRESSION!”, pisany literami na oczach; Metternich śmieje się (usta, ręce w górę, „HA HA!”). "
       "GAG 3,1 s: nad Turynem wyskakuje mała błękitna chorągiewka Piemontu, a nad nią tabliczka „HOLD MY WINE.”.",
       "L: Austria's chancellor called it a geographical expression."),
     ]),
   ]),
   ("Plombières, lipiec 1858", "Salon w uzdrowisku Plombières: tapeta w pasy, zasłony, okno na sosny Wogezów, okrągły stolik "
    "z mapą Włoch", [
     ("Tajna umowa", [
      ("plombieres", "PŚ", "jaz", N,
       "Przejście: przelot w głąb przez kropkę Turynu na mapie (zoom z błyskiem) do salonu. 0,3 s „Cavour”: zza stolika "
       "wyskakuje Cavour (okrągła twarz, okrągłe okulary, broda pod brodą, ciemny surdut), podpis „CAVOUR, PIEDMONT”; "
       "nad nimi okno czatu „SECRET CHAT · PLOMBIÈRES 1858”. 1,3 s „secret deal”: z prawej wyskakuje Napoleon III (długie podkręcone wąsy, bródka, granatowy "
       "mundur, czerwone spodnie), podpis „NAPOLEON III, FRANCE”; między nimi papierowy czat — wiadomości wyskakują po "
       "kolei: Cavour „HELP ME BEAT AUSTRIA?”, 2,2 s Napoleon „PRICE: NICE + SAVOY.”, 3,0 s Cavour „…DEAL.”. Usta mówiącego "
       "ruszają się przy każdej wiadomości. GAG 3,8 s: kropla potu i tabliczka „GULP.” nad Cavourem; podchodzą i "
       "podają sobie ręce (dłoń w dłoń), błysk, „DEAL!”.",
       "L: So Piedmont's Cavour made a secret deal with Napoleon the Third."),
     ]),
   ]),
   ("Wojna 1859", "Mapa północnych Włoch z bliska (drugie podejście do mapy: Lombardia, Alpy, Pad)", [
     ("Austria przegrywa", [
      ("wojna", "PO", "pan", N,
       "Przejście: spalenie papieru — salon pali się od brzegów, spod spodu mapa północnych Włoch. 0,3 s „1859”: zawieszka "
       "„1859”. 0,9 s „crushed Austria”: pod Magentą i Solferino wyskakują skrzyżowane szable z wybuchem; francuscy piechurzy "
       "(granatowe kurtki, czerwone spodnie) i piemonccy bersalierzy (kapelusze z kogucimi piórami) napierają z zachodu, "
       "austriaccy żołnierze w białych kurtkach uciekają na wschód w kurzu. 2,4 s „grabbed Lombardy”: Lombardia zmienia kolor "
       "z żółtego na błękit Piemontu — pierścień fali i zielone „+1”. 3,4 s „its neighbours”: Parma, Modena, Toskania i Romania "
       "przełączają się na błękit po kolei, każda z „+1”. GAG 4,6 s: Nicea i Sabaudia odrywają się od Piemontu i lecą do "
       "Francji, w Paryżu łapie je mały Napoleon III, tabliczka „THE PRICE.”.",
       "L: In 1859, they crushed Austria, and Piedmont grabbed Lombardy and its neighbours."),
     ]),
   ]),
   ("Wyprawa Tysiąca, maj 1860", "Morze Liguryjskie: fale w trzech planach, dwa parowce kołowe z dymem, wybrzeże Genui", [
     ("Czerwone koszule", [
      ("tysiac", "PO", "jaz", N,
       "Przejście: przetarcie w bok z rozmyciem ruchu z mapy na morze. Zawieszka „MAY 1860”. 0,3 s „Garibaldi”: na pokładzie "
       "parowca „PIEMONTE” wyskakuje Giuseppe Garibaldi (czerwona koszula, szary poncho, okrągły kapelusz, broda), podpis "
       "„GIUSEPPE GARIBALDI”. 1,0 s „sailed south”: dwa parowce płyną w prawo, dym z kominów, koła mielą wodę. 1,8 s „a "
       "thousand”: licznik nad statkami liczy 0 → 1000, a na pokładach wyskakują ochotnicy w czerwonych koszulach. 2,9 s "
       "„red shirts”: koszule błyskają czerwienią. GAG 3,6 s: licznik przeskakuje na „1,089”, tabliczka „TO BE EXACT.”.",
       "L: Then Garibaldi sailed south with a thousand volunteers in red shirts."),
     ]),
   ]),
   ("Południe, maj–październik 1860", "Mapa Południa z bliska (trzecie podejście do mapy: Sycylia, Cieśnina, Neapol)", [
     ("Pięć miesięcy", [
      ("poludnie", "PO", "pan", N,
       "Przejście: pierścień światła z Marsali. Mapa Południa: Sycylia i Królestwo Obojga Sycylii w szarozielonym kolorze "
       "Burbonów. 0,2 s: czerwona strzałka kreśli się od Genui do Marsali, po niej mały parowiec. 0,8 s „five months”: "
       "wyskakuje tabliczka „MAY – OCT 1860”. 1,4 s „Sicily”: Sycylia przełącza się na czerwień "
       "Garibaldiego z pierścieniem fali, żołnierze Burbonów (granatowe kurtki, białe pasy) uciekają. 2,1 s „Naples”: "
       "strzałka kreśli się przez Cieśninę Mesyńską do Neapolu, cały Neapol robi się czerwony, „+1”. GAG 2,9 s: burboński "
       "żołnierz upuszcza muszkiet, tabliczka „BYE!”.",
       "L: In five months, they took Sicily, then Naples."),
     ]),
   ]),
   ("Teano, 26 października 1860", "Droga pod Teano: dęby, kamienny mur, wzgórza z winnicami, jesienne słońce", [
     ("Uścisk dłoni", [
      ("teano", "PP", "jaz", N,
       "Przejście: pierścień światła. Droga pod Teano, zawieszka „TEANO, OCT 1860”. 0,2 s „Garibaldi”: z lewej wchodzi "
       "Garibaldi z czerwonym kawałkiem mapy Południa w dłoni. 0,8 s: z prawej wchodzi król Wiktor Emanuel II "
       "(ogromne podkręcone wąsy, bródka, granatowy mundur generała, kapelusz z piórami), podpis „KING VICTOR EMMANUEL II”. "
       "1,5 s „handed it all”: Garibaldi podaje kawałek mapy dłoń w dłoń, kawałek zmienia kolor z czerwonego na błękit "
       "(błysk). 2,5 s „to the King”: nad królem „THANKS!”. 2,9 s „left for his farm”: Garibaldi odwraca się i odchodzi w lewo "
       "z workiem ziarna na plecach (wraca na swoją wyspę Caprera). GAG 3,7 s: tabliczka „NO REWARD!” nad Garibaldim, król zostaje z mapą i drapie się po "
       "głowie.",
       "L: Garibaldi handed it all to the King and left for his farm."),
     ]),
   ]),
   ("Królestwo Włoch, 1861–1870", "Cała mapa Półwyspu (czwarte podejście do mapy: but w całości, granice znikają)", [
     ("Wenecja i Rzym", [
      ("krolestwo", "PO", "odj", N,
       "Przejście: przelot z drogi w głąb na mapę. 0,3 s „1861”: zawieszka „1861”. 0,9 s „Kingdom of Italy”: na Turyn "
       "spada korona z pierścieniem fali, granice między błękitnymi kawałkami znikają, zjeżdża szarfa „KINGDOM OF ITALY”. "
       "2,7 s „Venice”: Wenecja przełącza się z żółtego na błękit, „+1” i zawieszka „1866”. 3,5 s „Rome”: przy Rzymie wybuch "
       "w murze (Porta Pia), Lacjum przełącza się na błękit, „+1” i „1870”. GAG 4,4 s: w Watykanie wyskakuje papież Pius IX "
       "(biała sutanna, czerwona peleryna, piuska), zatrzaskuje drzwi, tabliczka „NOPE.”.",
       "L: In 1861, the Kingdom of Italy was born. Venice followed, then Rome."),
     ]),
   ]),
   ("Dwie wioski za wzgórzem", "Wzgórza Piemontu i Lombardii: w środku wzgórze z drogą, z lewej wioska z dzwonnicą, z prawej "
    "wioska z wieżą, winnice, rano", [
     ("Te same słowa", [
      ("wioska", "PO", "naj", N,
       "Przejście: spalenie papieru. Dwie wioski, jedno wzgórze między nimi (reżyser 30.11: „jeden po jednej stronie, drugi "
       "po drugiej”). 0,3 s „villages”: domy obu wiosek wyrastają, przed każdą wyskakuje chłop — z lewej Piemontczyk "
       "w kapeluszu z rondem i czerwonej chuście, z prawej Lombardczyk w czapce i fartuchu. 1,6 s „said the same thing”: "
       "z ust wylatują dymki pisane na oczach — z lewej „CÒS IT FAS?”, z prawej „COSA TE FET?”, pod każdym mała tabliczka "
       "„= WHAT ARE YOU DOING?”. 3,3 s „couldn't understand”: drugie dymki „I CAPISSO NEN!” i „CAPISSI MINGA!” (oba: „nie "
       "rozumiem”), nad oboma duże „???”, wzruszają ramionami. Dymki zostają dłużej (reżyser 30.11: „chcę, żeby było chociaż o 1 s dłuższe, bo za szybko to "
       "przelatuje”). GAG 5,0 s: przez wzgórze przechodzi osioł „HEE-HAW!”, obaj kiwają głowami, tabliczka „FINALLY!”.",
       "L: But villages one hill apart said the same thing and couldn't understand each other."),
     ]),
   ]),
   ("Mapa dialektów", "Cała mapa Półwyspu w błękicie, nad nią dymki (piąte podejście do mapy: infografika)", [
     ("Zrobić Włochów", [
      ("dialekty", "PO", "odj", N,
       "Przejście: wioska maleje w kropkę na mapie (odlot). 0,3 s: nad całym butem wyskakują dziesiątki dymków w dialektach "
       "(„COSSA FASTU?”, „CHE STAJE FACENNO?”, „CHI STAI FACENNU?”, „CHE STAI A FÀ?”, „CHE FAI?”). 1,0 s „one in forty”: dymki zjeżdżają, wyskakuje plansza z czterdziestoma główkami (5 × 8), zapala się tylko jedna, licznik „1 IN 40”. "
       "2,3 s „Italy was made”: zjeżdża wstęga „ITALY” i wyskakuje zielony "
       "ptaszek. 3,2 s „Italians weren't”: druga wstęga „ITALIANS” i czerwony X (lista zadań), główki podskakują (reżyser 30.11: "
       "ujęcie o 1 s krótsze, więc kwestia krótsza — zamiast cytatu d'Azeglia „Now we must make Italians”).",
       "L: Maybe one in forty spoke Italian. Italy was made. Italians weren't."),
     ]),
   ]),
   ("Szkoła i telewizja", "Klasa: tablica, ławki, mapa na ścianie; potem telewizor z lat 50.", [
     ("Dialekt Florencji", [
      ("szkola", "PŚ", "jaz", N,
       "Przejście: pierścień światła. Klasa: tablica, ławki z dziećmi. 0,3 s „Florence's dialect”: na tablicy wypisuje się "
       "kredą „CHE FAI?”, obok wyskakuje pieczątka „FLORENCE” z koroną; nauczyciel w okularach wskazuje tablicę. 1,6 s „in "
       "schools”: dzieci powtarzają (dymki „CHE FAI?”). 2,6 s „on TV”: z prawej wjeżdża telewizor z lat 50. na nóżkach, na "
       "ekranie spikerka: dymek „BUONASERA!”, zawieszka „1954”. GAG 3,6 s: jedno dziecko odpowiada „UÈ!”, nauczyciel łapie się "
       "za głowę.",
       "L: They picked Florence's dialect, taught in schools, then on TV."),
      ("dom", "PŚ", "odj", N,
       "Przejście: przetarcie. Kuchnia, wieczór: stół z makaronem, rodzina, telewizor gra. 0,3 s „2015”: zawieszka „2015”. "
       "1,2 s „under half”: nad stołem wyskakuje wykres-pierścień, wypełnia się do 45,9 %, napis „45.9%”. 0,5 s „2015”: spiker "
       "w telewizorze „BUONASERA!”; 1,5 s „half”: babcia odpowiada „AÒ, CHE STAI A FÀ?”; 3,6 s „home”: wnuk łapie się za głowę, "
       "tabliczka „NONNA!”. Ostatnie 1,4 s: "
       "kuchnia maleje w kropkę nad Włochami, kamera odlatuje na mapę świata, kurtyna uchyla się jak w pierwszej klatce "
       "(pętla Shortsa).",
       "L: Yet even in 2015, under half of Italians spoke mostly Italian at home."),
     ]),
   ]),
  ]),
]

# Ujęcia akcji (konflikt na scenie) — mapa tempa (Podręcznik → Metoda filmu, 3)
AKCJA = ["swiat", "wojna", "tysiac", "poludnie", "krolestwo", "wioska"]
HAK = []
JEZYK = "en"
TEMPO_EN = 3.05  # angielski klon w tempie Shortsa (Grunwald 29.11: 136 słów w 43,8 s nagrań po TEATR_TEMPO=1.08)
SLOWNIE = {"1850": "eighteen fifty", "1859": "eighteen fifty-nine", "1861": "eighteen sixty-one", "2015": "twenty fifteen"}
# Shorts: gag na słowie albo w krótkiej pauzie — sekundy ponad pauzę po kwestii
WYDLUZ = {"swiat": 0.3, "metternich": 0.4, "plombieres": 0.4, "wojna": 0.6, "tysiac": 0.4, "poludnie": 0.4, "teano": 0.4,
          "krolestwo": 0.0, "wioska": 1.6, "dialekty": 0.0, "szkola": 0.3, "dom": 1.0}
PAUZA_PO = {"ujecie": 0.25, "beat": 0.3, "scena": 0.3, "akt": 0.4}
HAK_PAUZA = 1.0
ODDECH_ZWYKLY = 0.2
ODDECH = {"swiat": 0.3}  # zimne otwarcie: kurtyna uchylona od klatki 0, szelest krótki i cichy, lektor od 0,3 s
MAKS_S = 60.0
# przejście na początku ujęcia (render.PRZEJSCIA): rodzaj, długość w s; ciągłość mapy bez przejścia (Wytyczne 1.27)
PRZEJSCIE = {"plombieres": ("zoom", 0.5), "wojna": ("spal", 0.7), "tysiac": ("przetarcie", 0.4), "poludnie": ("pierscien", 0.5),
             "teano": ("pierscien", 0.5), "krolestwo": ("zoom", 0.5), "wioska": ("spal", 0.7), "dialekty": ("zoom", 0.5),
             "szkola": ("pierscien", 0.5), "dom": ("przetarcie", 0.4)}


def kwestia(dzwiek):
    return dzwiek[2:].strip() if dzwiek.startswith("L:") else ""


def slownie(txt):
    import re
    for k, v in sorted(SLOWNIE.items(), key=lambda kv: -len(kv[0])):
        txt = re.sub(rf"(?<![\w-]){re.escape(k)}(?![\w-])", v, txt)
    return txt


LEKTOR = Path(__file__).resolve().parents[4] / "output/zjednoczenie-wloch/lektor_en"  # klon głosu autora (lektor_en.py), poza repo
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


def ujecia(akt=None):
    """Płaska lista ujęć: (akt, nr w akcie, klucz, kadr, ruch, sekundy, opis, dźwięk). Sąsiednie ujęcia różnią się co
    najmniej o ¼ s (Podręcznik, „Rytm” 2)."""
    out, prev = [], None
    for n, _, _, sceny in AKTY:
        k = 0
        for si, (_, _, beaty) in enumerate(sceny):
            for bi, (_, shots) in enumerate(beaty):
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
    total = sum(r[5] for r in rows)
    if total > MAKS_S:
        uw.append(f"Shorts trwa {total:.1f} s — więcej niż {MAKS_S:.0f} s")
    return uw


if __name__ == "__main__":
    rows = ujecia()
    total = sum(r[5] for r in rows)
    mowa = sum(okno_kwestii(r[7])[1] for r in rows)
    t = 0.0
    for r in rows:
        print(f"{r[1]:2d} {r[2]:12s} {r[5]:5.1f} s  od {t:5.1f}  {kwestia(r[7])}")
        t += r[5]
    print(f"razem {len(rows)} ujęć, {total:.1f} s, lektor {mowa:.0f} s ({mowa / total:.0%}), "
          f"słów {sum(len(slownie(kwestia(r[7])).split()) for r in rows)}")
    uw = kontrola_rytmu(rows)
    print(f"kontrola rytmu: {len(uw)} uwag")
    for u in uw:
        print("  -", u)
