"""Jednorazowy generator rozpiski B (Warren Buffett) -> docs/filmy/warren-buffett/ujecia/dane.py.

Decyzja reżysera 8.12.2026: „co najmniej 80 ujęć” przy ok. 7:30 -> krótszy tekst (ok. 10 % słów mniej, poboczne szczegóły),
każda kwestia pełnym zdaniem, lista cięć w rozpisce.
"""
import difflib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
FILM = ROOT / "docs/filmy/warren-buffett"
TEMPO = 2.64
SLOWNIE = {"1943": "nineteen forty-three", "1951": "nineteen fifty-one", "1956": "nineteen fifty-six",
           "1958": "nineteen fifty-eight", "1962": "nineteen sixty-two", "1964": "nineteen sixty-four",
           "1967": "nineteen sixty-seven", "1972": "nineteen seventy-two", "1973": "nineteen seventy-three",
           "1983": "nineteen eighty-three", "1985": "nineteen eighty-five", "1988": "nineteen eighty-eight",
           "1996": "nineteen ninety-six", "2006": "two thousand six", "2008": "two thousand eight",
           "2023": "twenty twenty-three", "2026": "twenty twenty-six"}

MIEJSCA = {
    "parkiet08": ("Krach 2008", "parkiet giełdy jesienią 2008, tablice kursów, fasada banku w głębi",
                  "tablice migają na czerwono, papiery fruwają"),
    "dom08": ("Dom przy Farnam Street", "dom w Omaha nocą 2008: skromny dom wśród rezydencji",
              "w rezydencjach migają okna, przejeżdża limuzyna"),
    "drive": ("Krach 2008", "okienko drive-thru o poranku (bez logo)", "kolejka aut posuwa się, para bucha z kubków"),
    "dom08_rano": ("Dom przy Farnam Street", "ten sam dom rano (2008), poranne światło",
                   "zraszacz kręci się na trawniku, w rezydencjach gasną okna"),
    "sklep36": ("Omaha, dzieciństwo", "ulica przed sklepem spożywczym dziadka w upale 1936, skrzynka po napojach",
                "upał drga nad jezdnią, osa krąży nad skrzynką"),
    "makler42": ("Omaha, dzieciństwo", "biuro maklerskie 1942: kredowa tablica kursów, lada, ława dla klientów",
                 "urzędnik na drabince ściera i dopisuje kursy"),
    "waszyngton": ("Waszyngton 1943–1951", "ulica szeregowych domów o świcie, w tle tor na nitce",
                   "latarnie gasną jedna po drugiej, para bucha z kratki ściekowej"),
    "kuchnia44": ("Waszyngton 1943–1951", "kuchnia przy lampie, stół z formularzem", "firanka faluje, zegar tyka"),
    "fryzjer": ("Waszyngton 1943–1951", "zakład fryzjerski z miejscem na flipper przy oknie",
                "fryzjer strzyże klienta, nożyczki kłapią"),
    "chicago50": ("Uczelnie", "pokój rozmów w Chicago 1950: biurko, dwa krzesła, zegar, drzwi na korytarz",
                  "wentylator sufitowy się kręci"),
    "columbia": ("Uczelnie", "korytarz pod drzwiami sali i sala wykładowa Columbii: tablica, ławki",
                 "przez okienko w drzwiach widać, jak kreda stuka o tablicę"),
    "geico51": ("GEICO", "drzwi siedziby GEICO w zimową sobotę 1951, pusta ulica", "wiatr niesie gazetę po chodniku"),
    "geico_biuro": ("GEICO", "biuro na szóstym piętrze 1951: biurko przy oknie, zegar ścienny",
                    "za oknem prószy śnieg, wahadło zegara chodzi"),
    "graham": ("Uczelnie", "gabinet Grahama na Wall Street: biurko, regał, okno na ulicę",
               "za oknem przesuwa się ruch uliczny"),
    "kurs": ("Omaha, początki", "sala kursu przemawiania: mównica, rzędy krzeseł",
             "reflektor drga, słuchacz w pierwszym rzędzie ziewa"),
    "biuro64": ("Omaha, początki", "małe biuro w Omaha 1952–1964: maszyna do pisania, szpara na listy w drzwiach",
                "wentylator na biurku obraca głowę"),
    "salon56": ("Omaha, początki", "salon 1956, stół z kopertami wspólników", "lampa stojąca kołysze cieniem"),
    "dom58": ("Dom przy Farnam Street", "ten sam dom w 1958, dzień: młode drzewo, huśtawka na gałęzi",
              "chmury płyną, huśtawka się kołysze"),
    "mlyn62": ("Młyn w New Bedford", "fabryka z zewnątrz: ceglane hale, kominy, szyld nad bramą",
               "dym z kominów, w oknach stukają krosna"),
    "zarzad64": ("Młyn w New Bedford", "gabinet prezesa 1964: biurko, fotel, okno na halę z krosnami",
                 "wentylator mieli dym cygara, za szybą chodzą krosna"),
    "ubezp67": ("Firmy Berkshire", "biuro ubezpieczalni 1967 z wielką beczką na środku", "telefony dzwonią, wentylator się kręci"),
    "stolik": ("Firmy Berkshire", "stolik w restauracji w Omaha wieczorem", "kelner przechodzi z tacą, świeca migocze"),
    "sees": ("Firmy Berkshire", "fabryka czekoladek: taśma, polewarka (bez logo)", "taśma jedzie, polewarka leje czekoladę"),
    "redakcja": ("Gazeta", "redakcja i drukarnia gazety w Waszyngtonie, 1973", "prasa drukarska chodzi, maszyny stukają"),
    "meble": ("Pani B", "hala sklepu meblowego, kanapy po horyzont", "klienci przysiadają na kanapach, sprzedawca macha metką"),
    "ring": ("Pani B", "ring zapaśniczy (wyobrażenie z listu z 1983)", "flesze błyskają, tłum faluje"),
    "mlyn85": ("Młyn w New Bedford", "hala młyna 1985: większość krosien pod płachtami, smugi światła",
               "kurz wiruje w smugach światła, ostatni rząd krosien jeszcze stuka"),
    "biuro88": ("Gabinet w Omaha", "gabinet 1988: biurko, ticker, drzwi z lewej", "taśma tickera się przesuwa"),
    "ulica_meble": ("Pani B", "ulica z dwoma sklepami naprzeciw siebie (1989–1992)", "auta przejeżdżają, szyld się kołysze"),
    "geico96": ("GEICO", "te same drzwi GEICO w słońcu 1996, otwarte na oścież", "flagi łopoczą nad wejściem"),
    "hala": ("Zgromadzenie akcjonariuszy", "hala pełna ludzi, stół na scenie, czerwony chodnik", "flesze błyskają, tłum faluje"),
    "biuro06": ("Gabinet w Omaha", "ten sam gabinet w 2006: biurko z listami, za oknem zima", "pióro skrzypi, za oknem pada śnieg"),
    "hala24": ("Zgromadzenie akcjonariuszy", "ta sama scena przy pustej sali, jedno puste krzesło przy stole",
               "reflektor powoli przesuwa się po stole"),
    "biuro26": ("Gabinet w Omaha", "ten sam gabinet 1.01.2026", "konfetti sypie się za szybą"),
    "scena": ("Teatr i zima", "pusta scena teatru, reflektor, krzesło ze swetrem i butelką coli",
              "reflektor lekko drży nad pustym krzesłem"),
    "zbocze": ("Teatr i zima", "długie zbocze zimą", "wiatr niesie płatki śniegu"),
    "dom26": ("Dom przy Farnam Street", "ten sam dom zimą 2026 o zmierzchu: śnieg na dachu, światło w oknie",
              "śnieg pada, z komina idzie dym"),
}
WIEK = {"W1": "chłopiec 6–16 lat (krótkie spodnie, kaszkiet)", "W2": "student 19–21 lat (za duża marynarka, okulary)",
        "W3": "młody inwestor 21–34 lata (garnitur, okulary w grubych oprawkach)",
        "W4": "dojrzały 37–62 lata (siwiejące skronie, szeroki krawat)",
        "W5": "starszy pan 65–96 lat (siwe włosy, krzaczaste brwi, sweter albo garnitur)"}


def slowa(kw):
    t = kw
    for k, v in sorted(SLOWNIE.items(), key=lambda kv: -len(kv[0])):
        t = t.replace(k, v)
    return re.findall(r"[A-Za-zÀ-ž0-9']+", t)


def U(k, kadr, ruch, m, w, kw, ev=(), gag=None, akcja=False, powaga=False, puenta=False, cg="ciąg", we="", wy="",
      od=None, zn="", plus=0.0, src=None, sek=None, wejscia=()):
    return dict(k=k, kadr=kadr, ruch=ruch, m=m, w=w, kw=kw, ev=list(ev), gag=gag, akcja=akcja, powaga=powaga,
                puenta=puenta, cg=cg, we=we, wy=wy, od=od, zn=zn, plus=plus, src=src or k, sek=sek, wejscia=list(wejscia))


# ------------------------------------------------------------------ prolog: zapowiedź 6,1 s i kurtyna startu 2,8 s
ZAP = [("zap_dom", "najbogatszy_b", "mały dom nocą, rezydencje wokół rosną w górę"),
       ("zap_pies", "gazeciarz", "pies goni rower z gazetami"),
       ("zap_katapulta", "odrzucony", "krzesło wystrzeliwuje studenta przez drzwi"),
       ("zap_dluto", "dluto", "dłuto odcina klinik z monety, iskry"),
       ("zap_hak", "przejecie", "hak ściąga prezesa ze sceny"),
       ("zap_beczka", "beczka", "Warren biegnie z wiadrem monet od beczki"),
       ("zap_grizzly", "grizzly", "niedźwiedź ucieka z ringu przed wózkiem pani B"),
       ("zap_flipper", "flipper", "kulka wylatuje z flippera, klient dostaje pianą"),
       ("zap_czekoladki", "czekoladki", "co trzecia czekoladka znika Warrenowi w ustach"),
       ("zap_kula", "zbocze", "śnieżka toczy się w dół i rośnie")]
ZAP_DL = [0.7, 0.4, 0.7, 0.4, 0.7, 0.4, 0.7, 0.4, 0.7, 1.0]


def zapowiedz():
    out = []
    for i, ((k, zr, co), dl) in enumerate(zip(ZAP, ZAP_DL)):
        opis = f"skrót ujęcia „{zr}”: {co}; uderzenie na cięciu"
        if i == 0:
            opis += " · pierwsza klatka = obraz, który obiecuje tytuł · lektor od 0,2 s, kwestia biegnie przez całą zapowiedź"
        if i == len(ZAP) - 1:
            opis += "; przyciemnienie na kurtynę"
        out.append(dict(k=k, kadr="PP", ruch="szarp", sek=dl, opis=opis,
                        dzwiek="L: One of the richest men on Earth never moved out of his first house." if i == 0 else "uderzenie"))
    return out


TYTUL_OPIS = ("kurtyna startu rozsuwa się na gotową dekorację haka (bez pustej sceny) · 0,1 s kurtyna rusza: za nią parkiet "
              "giełdy jesienią 2008, tablice kursów migają na czerwono, maklerzy biegają z papierami · 1,3 s »money«: nad "
              "parkietem przelatuje na nitce kilka banknotów i znika za kulisą · 2,0 s makler z naręczem papierów wbiega z lewej "
              "(tak zaczyna się „b_panika”)")

# ------------------------------------------------------------------ akty
A1 = [
 ("Krach 2008", "Parkiet giełdy jesienią 2008; dom przy Farnam Street nocą i rano; okienko drive-thru", [
  ("Wszyscy sprzedają", [
   U("b_panika", "PO", "naj", "parkiet08", None, "Fall 2008.",
     [("2008", "zawieszka „Wall Street, 2008” zjeżdża na nitce nad parkietem"),
      ("@1.8", "makler z naręczem papierów potyka się, papiery fruwają nad tłumem")],
     akcja=True, zn="HAK · PIERWSZY KONFLIKT",
     we="parkiet jak na końcu „tytul”: tablice migają na czerwono, makler z naręczem papierów wbiega z lewej",
     wy="zawieszka odjeżdża w górę, papiery opadają na tłum maklerów"),
   U("b_banki", "PP", "szarp", "parkiet08", None, "Banks are collapsing, and everyone on Wall Street is selling.",
     [("Banks", "CIĘCIE na fasadę banku w głębi parkietu: kolumny pękają"),
      ("collapsing", "fasada osuwa się za rampę w kłębie kurzu"),
      ("Wall Street", "CIĘCIE: maklerzy tratują się przy tablicy kursów"),
      ("selling", "wszyscy naraz podnoszą ręce z papierami; tabliczka „SELL!”")],
     gag="makler ucieka z tablicą kursów na plecach", akcja=True, plus=0.4, src="b_panika",
     we="ten sam parkiet: tłum maklerów, papiery opadają", wy="tłum maklerów z papierami w górze, makler z tablicą ucieka w prawo"),
  ]),
  ("Pod prąd", [
   U("b_zakupy", "PP", "jaz", "parkiet08", "W5", "One old man from Omaha did the opposite.",
     [("old man", "pod prąd tłumu wjeżdża siwy Warren w swetrze z pustym wózkiem sklepowym"),
      ("Omaha", "maklerzy z naręczami odbijają się od wózka"),
      ("opposite", "CIĘCIE: tłum rozstępuje się przed nim jak morze")],
     akcja=True, src="b_zakupy",
     we="tłum maklerów z papierami w górze", wy="tłum rozstąpiony, Warren z pustym wózkiem na środku parkietu"),
   U("b_miliardy", "PŚ", "jaz", "parkiet08", "W5", "He went shopping: five billion here, three billion there.",
     [("went shopping", "Warren pcha wózek wzdłuż tablic jak alejką w sklepie"),
      ("five billion", "CIĘCIE: do wózka spada z nitki wieżowiec banku"),
      ("three billion", "drugi wieżowiec ląduje obok — wózek się ugina")],
     akcja=True, src="b_zakupy",
     we="Warren z pustym wózkiem na środku parkietu", wy="wózek z dwoma wieżowcami, ugięty; Warren pcha go w prawo"),
  ]),
  ("Dom i śniadanie", [
   U("b_dom", "PO", "pan", "dom08", "W5",
     "Then he drove home, to the house he'd bought in 1958 for thirty-one thousand five hundred dollars.",
     [("drove home", "stary sedan jedzie nocą ulicą rezydencji"),
      ("house", "CIĘCIE: sedan wciska się między dwie limuzyny przed skromnym domem"),
      ("1958", "w oknie na chwilę sepiowe zdjęcie młodej rodziny"),
      ("thirty-one", "CIĘCIE: z trawnika wychyla się tabliczka „$31,500”")],
     gag="Warren wysiada — drzwi sedana stukają o limuzynę, alarm limuzyny piszczy, Warren kłania się jej na przeprosiny",
     plus=0.5, zn="ZWROT · dom",
     cg="skok: kierunek — wózek wyjeżdża z parkietu w prawo, stary sedan wjeżdża nocą z lewej",
     we="sedan jedzie nocą ulicą rezydencji", wy="sedan między limuzynami przed domem, tabliczka „$31,500” na trawniku, Warren przy sedanie"),
   U("b_sniadanie", "PŚ", "stat", "drive", "W5",
     "Every morning, the market picked his breakfast: two sixty-one on a bad day, three seventeen on a good one.",
     [("Every morning", "rano: stary sedan podjeżdża pod okienko drive-thru"),
      ("market", "CIĘCIE: na desce rozdzielczej drży strzałka wykresu"),
      ("two sixty-one", "CIĘCIE: strzałka w dół — Warren odlicza na ladę monety: „$2.61”"),
      ("three seventeen", "CIĘCIE: strzałka w górę — dokłada monetę: „$3.17”")],
     gag="z okienka wyjeżdża kanapka dwa razy wyższa, Warren mruga",
     cg="skok: rano — ten sam sedan wjeżdża z lewej pod okienko drive-thru",
     we="sedan w kolejce do okienka", wy="Warren w sedanie z wysoką kanapką"),
  ]),
  ("Pytanie", [
   U("b_pytanie", "PO", "odj", "dom08_rano", "W5",
     "He could have bought anything, but he promised to give away over ninety-nine percent of it.",
     [("bought anything", "CIĘCIE: za domem wyrastają na nitkach stosy banknotów aż do chmur"),
      ("give away", "stosy odjeżdżają na nitkach za kulisy, zostaje jeden malutki stosik"),
      ("ninety-nine", "CIĘCIE: nad dachem zjeżdża tabliczka „99%”")],
     od="sedan staje pod domem, Warren z torebką śniadania wchodzi do domu, drzwi się zamykają", zn="HOOK · pytanie",
     cg="skok: sedan wraca z drive-thru pod dom (wjeżdża z lewej), rano",
     we="sedan staje pod domem, Warren z torebką wchodzi do domu", wy="Warren w domu, malutki stosik za domem, tabliczka „99%” nad dachem"),
   U("b_why", "Z", "naj", "dom08_rano", "W5", "Why?",
     [("Why", "CIĘCIE na okno: Warren w swetrze staje w oknie i wzrusza ramionami; tabliczka „WHY?”"),
      ("@1.6", "kamera powoli odjeżdża: mały dom wciśnięty między rezydencje")],
     plus=0.4, src="b_pytanie", wejscia=["Warren W5 (staje w oknie od środka domu)"],
     we="ten sam dom rano, tabliczka „99%” odjeżdża", wy="Warren w oknie, tabliczka „WHY?”, mały dom między rezydencjami"),
  ]),
 ]),
 ("Omaha, dzieciństwo", "Ulica przed sklepem dziadka w upale 1936; biuro maklerskie 1942", [
  ("Cola", [
   U("cola", "PP", "naj", "sklep36", "W1", "At six, Warren Buffett was already in business.",
     [("At six", "chłopiec wybiega z drzwi sklepu dziadka z sześciopakiem butelek (bez etykiet, czerwone kapsle)"),
      ("Buffett", "podpis „Warren Buffett” (zawieszka z nazwiskiem)"),
      ("business", "CIĘCIE: stawia skrzynkę na chodniku, butelki dzwonią")],
     zn="AKT I · Chłopiec, który liczył (1936–1950)",
     cg="skok: data „Omaha, 1936” zjeżdża na nitce; przemiana W5 → W1 na skoku daty",
     we="chłopiec wybiega z drzwi sklepu z sześciopakiem", wy="chłopiec przy skrzynce na chodniku"),
   U("cola_butelki", "Z", "stat", "sklep36", "W1", "He bought Coca-Cola by the six-pack and sold it one bottle at a time.",
     [("bought", "przez drzwi sklepu dziadek podaje mu sześciopak za ćwierćdolarówkę"),
      ("sold", "CIĘCIE: pierwszy przechodzień sięga po butelkę"),
      ("one bottle", "moneta wpada do słoika — brzdęk")],
     gag="chłopiec gryzie monetę jak złoty medal i chowa słoik pod koszulę", plus=0.3, src="cola",
     wejscia=["dziadek (w drzwiach sklepu)"],
     we="chłopiec przy skrzynce", wy="chłopiec z zeszytem, słoik z monetą na skrzynce"),
  ]),
  ("Pierwsze akcje", [
   U("akcje", "PŚ", "naj", "makler42", "W1", "At eleven, he bought his first stock: three shares.",
     [("eleven", "chłopiec wysypuje słoik monet na ladę maklera"),
      ("first stock", "CIĘCIE: makler przelicza monety palcem"),
      ("three shares", "trzy papierowe akcje zjeżdżają mu na nitce do rąk")],
     od="urzędnik na drabince ściera i dopisuje kursy; siostra siedzi w ławie dla klientów",
     cg="skok: słoik monet przechodzi przez cięcie — z chodnika na ladę maklera; data „1942”",
     we="chłopiec stawia słoik na ladzie, siostra w ławie", wy="chłopiec z trzema akcjami przy ladzie"),
   U("akcje_spadek", "Z", "szarp", "makler42", "W1", "Almost at once, the price fell.",
     [("Almost", "urzędnik na drabince ściera kurs na tablicy"),
      ("price fell", "CIĘCIE: pisze niżej — akcje opadają chłopcu na nos")],
     gag="siostra w ławie stuka palcem w tablicę i kręci głową", plus=0.4, src="akcje",
     we="chłopiec z akcjami przy ladzie, siostra w ławie", wy="akcje na nosie chłopca, siostra stuka w tablicę"),
   U("akcje2", "PŚ", "pan", "makler42", "W1", "He sold at a tiny profit, and the stock shot up without him.",
     [("sold", "chłopiec oddaje akcje i zgarnia monety do słoika"),
      ("tiny profit", "CIĘCIE: pokazuje maklerowi jedną monetę zysku"),
      ("shot up", "CIĘCIE: kurs na tablicy pnie się w górę, urzędnik nie nadąża z kredą")],
     gag="drabinka urzędnika przechyla się i urzędnik zjeżdża po tablicy jak po zjeżdżalni", akcja=True, plus=0.4,
     we="chłopiec przy ladzie, siostra w ławie, urzędnik na drabince", wy="urzędnik na podłodze pod tablicą, chłopiec ze słoikiem"),
   U("cierpliwosc", "D", "naj", "makler42", "W1", "Lesson learned: patience.",
     [("Lesson", "CIĘCIE na zeszyt: chłopiec pisze „BE PATIENT”"),
      ("patience", "podkreśla dwa razy")],
     gag="ołówek łamie się od podkreślania", src="akcje2",
     we="chłopiec przy ladzie otwiera zeszyt", wy="zeszyt z „BE PATIENT”, złamany ołówek"),
  ]),
 ]),
 ("Waszyngton", "Ulica szeregowych domów o świcie; kuchnia przy lampie; zakład fryzjerski", [
  ("Gazety", [
   U("gazety", "PO", "pan", "waszyngton", "W1", "When his father was elected to Congress, the family moved to Washington.",
     [("father", "w tle po nitce przejeżdża z lewej pociąg, ojciec w kapeluszu macha z okna"),
      ("Congress", "CIĘCIE: nad dachami zjeżdża na nitce kopuła Kapitolu"),
      ("Washington", "CIĘCIE: zawieszka „Washington, 1943” nad ulicą")],
     cg="skok: pociąg wjeżdża z lewej (kierunek); data na słowie »Washington«",
     we="ulica o świcie, pociąg na nitce w tle", wy="zawieszka „Washington, 1943”, kopuła nad dachami"),
   U("gazeciarz", "PP", "jaz", "waszyngton", "W1", "He delivered newspapers there before dawn.",
     [("delivered newspapers", "chłopiec na rowerze wypada zza rogu i rzuca gazety na ganki"),
      ("before dawn", "CIĘCIE: zza dachów wschodzi słońce na nitce")],
     gag="pies wyskakuje zza płotu i goni rower przez cały kadr", akcja=True, plus=0.5, src="gazety",
     we="ta sama ulica o świcie", wy="chłopiec na rowerze ucieka w prawo przed psem"),
  ]),
  ("Interesy", [
   U("podatki", "PŚ", "naj", "kuchnia44", "W1", "At fourteen, he wrote off his bicycle on his first tax return.",
     [("fourteen", "chłopiec siada przy kuchennym stole nad formularzem"),
      ("bicycle", "CIĘCIE: rower wtacza się przez drzwi kuchni i staje kołem na formularzu"),
      ("tax return", "CIĘCIE: pieczątka wbija w formularz „BICYCLE $35”")],
     gag="mama przy kuchni unosi brwi, rower sam dzwoni dzwonkiem", plus=0.3, od="firanka faluje, zegar tyka, mama miesza w garnku",
     cg="skok: rower z ulicy wtacza się drzwiami do kuchni (kierunek z lewej); data „1944”",
     we="chłopiec siada przy stole, mama przy kuchni", wy="rower kołem na formularzu, pieczątka „BICYCLE $35”, mama z uniesionymi brwiami"),
   U("flipper", "PŚ", "pan", "fryzjer", "W1",
     "With a friend, he put a twenty-five-dollar pinball machine in a barbershop.",
     [("friend", "dwaj chłopcy pchają przez drzwi wózek z flipperem"),
      ("twenty-five-dollar", "CIĘCIE: na szybie flippera tabliczka „$25”"),
      ("pinball machine", "lampki flippera zapalają się, kulka strzela"),
      ("barbershop", "CIĘCIE: klienci odwracają się od luster")],
     gag="kulka wylatuje z flippera i ląduje w misce z pianą — klient na fotelu dostaje pianą w twarz", akcja=True, plus=0.4,
     cg="skok: dzwonek roweru przechodzi w dzwonek drzwi zakładu (dźwięk); chłopcy wchodzą drzwiami z lewej",
     we="chłopcy pchają przez drzwi wózek z flipperem", wy="flipper przy oknie, klient w pianie"),
  ]),
 ]),
 ("Uczelnie", "Pokój rozmów w Chicago 1950; korytarz i sala wykładowa Columbii", [
  ("Harvard", [
   U("harvard", "PŚ", "naj", "chicago50", "W2", "At nineteen, he applied to Harvard Business School.",
     [("nineteen", "student w za dużym garniturze siada naprzeciw rekrutera"),
      ("applied", "kładzie na biurku gruby plik dokumentów"),
      ("Harvard", "CIĘCIE: rekruter otwiera teczkę i unosi brew")],
     zn="ZWROT · odrzucony", cg="skok: data „Chicago, 1950”; przemiana chłopiec → student na skoku daty",
     we="student siada naprzeciw rekrutera", wy="rekruter z otwartą teczką"),
   U("odrzucony", "PP", "szarp", "chicago50", "W2", "The interview in Chicago took ten minutes. Rejected.",
     [("interview", "rekruter zerka na zegar"),
      ("ten minutes", "CIĘCIE: wskazówka zegara przeskakuje, rekruter zamyka teczkę"),
      ("Rejected", "krzesło wystrzeliwuje studenta przez drzwi; w locie pieczątka „REJECTED”")],
     gag="ląduje na korytarzu na stosie teczek innych kandydatów", akcja=True, plus=0.4, src="harvard",
     we="student naprzeciw rekrutera", wy="student na stosie teczek na korytarzu"),
  ]),
  ("Columbia", [
   U("columbia", "PP", "jaz", "columbia", "W2",
     "Then he learned that his favorite author, Benjamin Graham, taught at Columbia.",
     [("learned", "student na korytarzu przykłada ucho do drzwi sali wykładowej"),
      ("favorite author", "z kieszeni wystaje mu zaczytana książka"),
      ("Benjamin Graham", "CIĘCIE: w sali Graham przy tablicy odwraca się do studentów; podpis „Benjamin Graham”"),
      ("Columbia", "CIĘCIE: student zagląda przez okienko w drzwiach")],
     zn="ZWROT · nauczyciel", cg="skok: kierunek — w Chicago wylatuje drzwiami w prawo, tu wchodzi w kadr z lewej",
     we="student na korytarzu pod drzwiami sali", wy="student przy okienku w drzwiach, Graham przy tablicy"),
   U("przyjety", "PŚ", "stat", "columbia", "W2", "He got in.",
     [("got in", "drzwi wahadłowe — student wpada do sali i siada w pierwszej ławce")],
     gag="podnosi rękę, zanim Graham skończy pytanie", plus=0.5, src="columbia",
     we="student pod drzwiami, Graham przy tablicy", wy="student w pierwszej ławce z ręką w górze"),
  ]),
 ]),
]

A2 = [
 ("Columbia i GEICO", "Sala Columbii; drzwi GEICO w zimową sobotę 1951 i biuro na szóstym piętrze; gabinet Grahama", [
  ("Lekcja Grahama", [
   U("graham", "PŚ", "naj", "columbia", "W2",
     "Graham's idea was simple: buy a dollar for forty cents, and leave yourself a margin of safety.",
     [("idea", "Graham stuka kredą w tablicę"),
      ("dollar", "CIĘCIE: przypina do tablicy banknot dolarowy"),
      ("forty cents", "obok kładzie czterdzieści centów i rysuje kredą znak „=”"),
      ("margin of safety", "CIĘCIE: rysunek mostu na tablicy ożywa — ogromny most, po nim jedzie malutka ciężarówka")],
     gag="ciężarówka trąbi, most nawet nie drgnie", plus=0.2, zn="AKT II · Uczeń Grahama (1950–1964)",
     we="ta sama sala: student w pierwszej ławce, Graham przy tablicy", wy="most na tablicy, ciężarówka trąbi"),
  ]),
  ("Zamknięte drzwi", [
   U("geico_drzwi", "PO", "naj", "geico51", "W2",
     "One Saturday in 1951, he took a train to visit an insurance company Graham chaired.",
     [("1951", "zawieszka „Washington, 1951”"),
      ("train", "CIĘCIE: w tle po nitce przejeżdża z lewej malutki pociąg z pióropuszem pary"),
      ("insurance company", "CIĘCIE: student staje pod szyldem „GEICO” (sama nazwa, bez znaku firmowego)")],
     zn="ZWROT · zamknięte drzwi", cg="skok: data „Washington, 1951”; pociąg wjeżdża z lewej",
     we="pusta ulica w zimową sobotę", wy="student pod szyldem przed zamkniętymi drzwiami"),
   U("zamkniete", "Z", "szarp", "geico51", "W2", "The door was locked.",
     [("door", "student szarpie klamkę — drzwi ani drgną")],
     gag="na sznurku zjeżdża mu przed nos kartka „CLOSED”", src="geico_drzwi",
     we="student pod drzwiami", wy="kartka „CLOSED” przed nosem studenta"),
   U("wozny", "PP", "stat", "geico51", "W2", "He pounded until a janitor let him in.",
     [("pounded", "pięść wali w drzwi, szyld nad drzwiami podskakuje"),
      ("janitor", "CIĘCIE: woźny z miotłą uchyla drzwi i mruży oczy"),
      ("@3.2", "woźny wpuszcza go do środka, drzwi zamykają się za nimi, kartka „CLOSED” kołysze się na sznurku")],
     akcja=True, wejscia=["woźny (z otwieranych drzwi)"],
     we="student pod drzwiami, kartka „CLOSED” na sznurku", wy="drzwi zamknięte, kartka kołysze się"),
   U("szoste_pietro", "PŚ", "odj", "geico_biuro", "W2",
     "The one executive working that day talked with him for four hours.",
     [("executive", "mężczyzna przy biurku podnosi głowę znad papierów"),
      ("talked", "CIĘCIE: student siada, obaj rozkładają papiery i gestykulują"),
      ("four hours", "CIĘCIE: zegar ścienny pędzi, za oknem zapada zmrok")],
     gag="woźny w drzwiach zasypia na stojąco, wsparty o miotłę", plus=0.4, src="wozny", zn="ZWROT · cztery godziny",
     cg="skok: szóste piętro tego samego budynku — student wchodzi drzwiami z lewej, za nim woźny z miotłą",
     we="student i woźny w drzwiach biura, mężczyzna przy biurku", wy="zmrok za oknem, woźny śpi wsparty o miotłę"),
  ]),
  ("Za darmo", [
   U("za_darmo", "PŚ", "naj", "graham", "W2", "After graduating, he offered to work for Graham for free.",
     [("graduating", "student w birecie wchodzi do gabinetu"),
      ("work for Graham", "CIĘCIE: staje przed biurkiem Grahama"),
      ("for free", "kładzie na biurku kartkę „$0”")],
     zn="ZWROT · odmowa",
     cg="skok: data „New York, 1951”; wejście przez drzwi — wychodzi z biura GEICO w prawo, wchodzi drzwiami gabinetu z lewej",
     we="student w birecie wchodzi do gabinetu, Graham za biurkiem", wy="kartka „$0” na biurku Grahama"),
   U("odmowa", "Z", "szarp", "graham", "W2", "Graham said no. Buffett joked that he'd been overvalued.",
     [("said no", "Graham odsuwa kartkę jednym palcem"),
      ("joked", "CIĘCIE: student uśmiecha się krzywo"),
      ("overvalued", "pieczątka „OVERVALUED” ląduje studentowi na czole")],
     gag="student zezuje na pieczątkę na własnym czole", plus=0.4, src="za_darmo",
     we="student przed biurkiem, Graham za biurkiem, kartka „$0”", wy="pieczątka „OVERVALUED” na czole studenta"),
  ]),
 ]),
 ("Omaha, początki", "Sala kursu przemawiania; małe biuro; salon ze stołem; dom przy Farnam Street w 1958", [
  ("Strach przed mówieniem", [
   U("carnegie", "PP", "naj", "kurs", "W3",
     "Back in Omaha, terrified of public speaking, he paid a hundred dollars for a course.",
     [("terrified", "CIĘCIE: przy mównicy kolana mu stukają, kartka w dłoni drży"),
      ("public speaking", "z sali dochodzi kaszel, Warren chowa się za mównicę"),
      ("hundred dollars", "CIĘCIE: banknot „$100” zjeżdża na mównicę na nitce")],
     gag="kartka z przemówieniem wyfruwa mu z rąk jak ptak, robi kółko nad salą i siada słuchaczowi na głowie", plus=0.4,
     zn="ZWROT · strach przed mówieniem", cg="skok: data „Omaha, 1952”; przemiana student → młody inwestor na skoku daty",
     we="Warren W3 przy mównicy w sali kursu", wy="kartka z przemówieniem na głowie słuchacza"),
   U("dyplom", "Z", "stat", "biuro64", "W3", "It became the only diploma on his office wall.",
     [("only diploma", "dyplom kursu wbija się gwoździem w ścianę biura"),
      ("office wall", "CIĘCIE: Warren prostuje ramę i chowa dyplomy uczelni do szuflady")],
     gag="szuflada się nie domyka, Warren dopycha ją kolanem", plus=0.3,
     cg="skok: kartka, która wyfrunęła na kursie, przelatuje przez cięcie i wpada w ramkę na ścianie biura (przedmiot)",
     we="ściana małego biura, dyplom w locie", wy="dyplom kursu na ścianie, szuflada dopchnięta kolanem"),
  ]),
  ("Spółka", [
   U("spolka", "PŚ", "pan", "salon56", "W3", "In 1956, he opened an investment partnership with family and friends.",
     [("1956", "zawieszka „1956” zjeżdża nad stół, Warren wchodzi drzwiami z lewej"),
      ("partnership", "CIĘCIE: przy stole siedmioro wspólników kładzie koperty na stos"),
      ("family and friends", "siostra, ciotka i teść wyciągają koperty z kieszeni")],
     zn="ZWROT · własna spółka", cg="skok: data „1956”; Warren wchodzi do salonu drzwiami z lewej",
     we="salon, przy stole siedmioro wspólników", wy="stos kopert na stole, Warren przy stole"),
   U("sto_dolarow", "D", "naj", "salon56", "W3", "He put in a hundred dollars himself.",
     [("put in", "Warren wyjmuje z portfela jeden banknot"),
      ("hundred dollars", "CIĘCIE: kładzie na szczycie stosu banknot „$100”")],
     gag="banknot zsuwa się ze stosu, Warren przyklepuje go dłonią", plus=0.3, src="spolka",
     we="stos kopert, Warren przy stole", wy="banknot „$100” przyklepany na szczycie stosu"),
  ]),
  ("Dom", [
   U("dom_b", "PO", "odj", "dom58", "W3", "In 1958, he bought that five-bedroom house in Omaha.",
     [("1958", "auto z kartonami podjeżdża pod dom"),
      ("five-bedroom", "CIĘCIE: rodzina wnosi kartony, żona niesie lampę"),
      ("Omaha", "dzieci biegną przez trawnik do huśtawki")],
     zn="ZWROT · dom", cg="skok: data „1958”; auto z kartonami wjeżdża z lewej",
     we="auto z kartonami podjeżdża pod dom", wy="rodzina na trawniku, Warren z serwetką przy aucie"),
   U("cena_znasz", "Z", "szarp", "dom58", "W3", "You already know the price.",
     [("already", "Warren przy aucie liczy coś na serwetce"),
      ("price", "CIĘCIE: tabliczka „$31,500” wbija się w trawnik — ta sama co w haku")],
     gag="żona zabiera mu serwetkę i podaje klucze", plus=0.3, src="dom_b",
     we="Warren z serwetką, żona obok", wy="tabliczka „$31,500” w trawniku, Warren z kluczami"),
  ]),
 ]),
 ("Młyn w New Bedford", "Fabryka z zewnątrz; gabinet prezesa; małe biuro w Omaha", [
  ("Niedopałek", [
   U("berkshire", "PO", "naj", "mlyn62", "W3",
     "In 1962, he started buying cheap shares of a struggling textile mill, Berkshire Hathaway.",
     [("1962", "Warren z teczką staje przed bramą fabryki"),
      ("cheap shares", "CIĘCIE: liczy na palcach, kiwa głową"),
      ("struggling", "CIĘCIE: z bramy wytacza się zakurzona bela materiału"),
      ("Berkshire", "nad bramą szyld „BERKSHIRE HATHAWAY” przekrzywia się")],
     gag="z szyldu odpada śruba i stuka go w kapelusz", plus=0.3, zn="ZWROT · młyn",
     cg="skok: data „New Bedford, 1962”; Warren wychodzi z domu w prawo, tu wchodzi w kadr z lewej",
     we="Warren z teczką przed bramą fabryki", wy="szyld przekrzywiony, Warren pociera kapelusz"),
   U("niedopalek", "Z", "stat", "mlyn62", "W3",
     "He called stocks like that cigar butts: one last free puff, then you throw them away.",
     [("cigar butts", "CIĘCIE: Warren podnosi z chodnika niedopałek cygara"),
      ("free puff", "CIĘCIE: zaciąga się i zanosi kaszlem"),
      ("throw them away", "CIĘCIE: rzuca niedopałek — ten wpada prosto w komin fabryki")],
     gag="komin bucha czarnym kłębem i kaszle razem z nim", plus=0.3,
     we="Warren przed bramą", wy="komin bucha czarnym kłębem, Warren kaszle"),
  ]),
  ("Ósemka", [
   U("stanton", "PŚ", "naj", "zarzad64", "W3", "In 1964, the mill's boss asked what he'd sell his shares for.",
     [("1964", "prezes w kłębach cygara za biurkiem"),
      ("mill's boss", "CIĘCIE: podpis „Seabury Stanton”"),
      ("sell", "prezes wskazuje cygarem na Warrena"),
      ("shares", "Warren przyciska teczkę z akcjami do piersi")],
     cg="skok: dym z komina przechodzi w dym cygara prezesa (przedmiot); data „1964”",
     we="prezes za biurkiem w kłębach cygara, Warren przed biurkiem", wy="prezes wskazuje cygarem, Warren z teczką"),
   U("umowa", "PP", "szarp", "zarzad64", "W3", "Eleven and a half, Buffett said. Fine, we have a deal.",
     [("Eleven and a half", "CIĘCIE: tabliczka „$11.50” staje na biurku"),
      ("Fine", "CIĘCIE: prezes odkłada cygaro i podnosi się zza biurka"),
      ("deal", "uścisk dłoni nad biurkiem (inscenizacja umowy) — prezes miażdży Warrenowi palce")],
     gag="Warren rozprostowuje zmiażdżone palce jak wachlarz", plus=0.4, src="stanton",
     we="prezes za biurkiem, Warren przed nim", wy="uścisk zakończony, Warren z palcami jak wachlarz"),
   U("list", "Z", "naj", "biuro64", "W3", "Then the written offer arrived: eleven and three-eighths.",
     [("written offer", "koperta wpada przez szparę w drzwiach biura w Omaha"),
      ("arrived", "Warren rozcina kopertę nożykiem"),
      ("three-eighths", "CIĘCIE: w liście cena „$11 3/8”")],
     zn="ZWROT · list",
     cg="skok: kierunek — koperta wylatuje z gabinetu prezesa w prawo i wpada przez szparę w drzwiach w Omaha z lewej",
     we="koperta w locie przez szparę", wy="Warren z listem „$11 3/8” w rękach"),
   U("dluto", "D", "szarp", "zarzad64", None, "He had chiseled Buffett for an eighth of a dollar.",
     [("chiseled", "prezes przykłada dłuto do brzegu wielkiej monety i uderza młotkiem — iskry"),
      ("eighth", "CIĘCIE: klinik monety odpada na biurko"),
      ("dollar", "prezes chowa klinik do kieszeni kamizelki, a monetę z wycięciem wrzuca do koperty")],
     akcja=True, src="list",
     cg="skok: równolegle w gabinecie w New Bedford (kwestia „He had chiseled…”) — ten sam prezes przy biurku",
     we="prezes z dłutem nad wielką monetą", wy="klinik w kieszeni prezesa, moneta z wycięciem w kopercie"),
   U("wscieklosc", "Z", "naj", "biuro64", "W3", "It made Buffett mad.",
     [("made", "opuszcza monetę, twarz mu czerwienieje"),
      ("mad", "CIĘCIE: para bucha mu z uszu, gniecie list w kulkę")],
     gag="czajnik na biurku zaczyna gwizdać razem z nim", plus=0.3, src="przejecie",
     od="z koperty wypada moneta z wyciętą ósemką; Warren patrzy przez wycięcie jak przez lunetę",
     cg="skok: z powrotem w biurze w Omaha — moneta z wycięciem z koperty prezesa (przedmiot)",
     we="Warren z monetą przy oku", wy="Warren z parą z uszu, czajnik gwiżdże"),
  ]),
  ("Przejęcie", [
   U("przejecie", "PP", "pan", "zarzad64", "W3",
     "He bought more shares, took control of the company, and fired the boss.",
     [("more shares", "Warren wchodzi z workiem, akcje sypią się z sufitu na biurko prezesa"),
      ("took control", "CIĘCIE: Warren siada w fotelu prezesa i obraca się w nim, prezes stoi obok"),
      ("fired", "CIĘCIE: hak zza kulis łapie prezesa za kołnierz i ściąga go ze sceny")],
     gag="z kieszeni prezesa wypada klinik monety i toczy się pod nogi Warrena", akcja=True, plus=0.4,
     od="wentylator mieli dym cygara, prezes za biurkiem; drzwi z lewej się otwierają",
     cg="skok: Warren wchodzi drzwiami gabinetu w New Bedford z lewej, z workiem akcji (kierunek koperty)",
     we="prezes za biurkiem, Warren wchodzi z workiem", wy="Warren w fotelu prezesa, klinik u jego stóp, prezesa nie ma"),
   U("m200", "PŚ", "stat", "zarzad64", "W3", "Decades later, he called it his two-hundred-billion-dollar mistake.",
     [("Decades later", "na nitce zjeżdża kalendarz i zrzuca kartki"),
      ("two-hundred-billion-dollar", "CIĘCIE: tabliczka „$200,000,000,000” zjeżdża i spłaszcza mu kapelusz")],
     gag="Warren wystawia głowę spod tabliczki jak żółw spod skorupy", plus=0.3,
     we="Warren w fotelu prezesa", wy="Warren z głową spod tabliczki"),
   U("tonie", "PO", "szarp", "zarzad64", "W3", "What kept the sinking mill from dragging him under?",
     [("sinking mill", "CIĘCIE: za szybą hala przechyla się jak tonący statek"),
      ("dragging him under", "Warren łapie się biurka, fotel zjeżdża z nim w dół o piętro")],
     zn="PĘTLA 2 · dlaczego młyn go nie zatopił?", src="m200",
     we="Warren w fotelu, tabliczka odjechała w górę", wy="fotel zjechał o piętro, hala za szybą przechylona"),
  ]),
 ]),
]

A3 = [
 ("Pieniądze z młyna", "Brama fabryki jesienią 1967; biuro ubezpieczalni z beczką; stolik w restauracji; fabryka czekoladek", [
  ("Float", [
   U("mlyn_traci", "PO", "jaz", "mlyn62", "W4",
     "Because in 1967, he took cash from the losing mill and bought an insurance company.",
     [("1967", "zawieszka „1967” zjeżdża nad bramę"),
      ("took cash", "CIĘCIE: z dziury w murze sypią się monety, Warren łapie je do worka"),
      ("losing mill", "w oknach hali gasną krosna, jedno po drugim"),
      ("insurance company", "CIĘCIE: Warren niesie worek do budynku z szyldem „INSURANCE”")],
     gag="worek przecieka — za Warrenem ścieżka monet, gołębie je dziobią", plus=0.3,
     od="jesień: liście lecą na bramę fabryki, z kominów idzie rzadki dym", zn="AKT III · Maszyna z młyna (1965–1989)",
     cg="skok: data „1967”; przemiana młody → dojrzały za bramą fabryki",
     we="jesień przed bramą fabryki", wy="Warren z cieknącym workiem idzie w prawo, gołębie dziobią monety"),
   U("float", "PŚ", "naj", "ubezp67", "W4", "Insurance came with float.",
     [("Insurance", "Warren wchodzi drzwiami z workiem i stawia go obok wielkiej beczki"),
      ("float", "CIĘCIE: tabliczka „FLOAT” zjeżdża nad beczkę")],
     gag="beczka unosi się nad podłogą i dryfuje jak boja — Warren łapie ją za obręcz", plus=0.4, zn="ZWROT · pieniądze z beczki",
     cg="skok: worek monet przechodzi przez cięcie — Warren wchodzi drzwiami z lewej z workiem",
     we="Warren z workiem w drzwiach biura z beczką", wy="beczka dryfuje, Warren trzyma ją za obręcz"),
   U("beczka", "PŚ", "pan", "ubezp67", "W4",
     "Customers pay today, claims come years later, and the money in between can be invested.",
     [("Customers pay", "klienci wrzucają monety do beczki"),
      ("years later", "CIĘCIE: z kranika beczki kapie po monecie do rąk klientów w gipsie"),
      ("money in between", "CIĘCIE: beczka pełna po brzegi"),
      ("invested", "Warren czerpie z beczki wiadro i biegnie z nim za kulisy")],
     gag="beczka sama się dopełnia, zanim Warren wróci z pustym wiadrem", plus=0.3, src="float",
     we="beczka osiadła, Warren przy niej", wy="beczka pełna, Warren wraca z pustym wiadrem"),
  ]),
  ("Munger", [
   U("munger", "PŚ", "naj", "stolik", "W4", "His friend Charlie Munger pushed him to stop hunting for cigar butts.",
     [("Charlie Munger", "Munger siada naprzeciw Warrena; podpis „Charlie Munger”"),
      ("stop hunting", "CIĘCIE: Warren z lupą wypatruje niedopałków pod stolikiem"),
      ("cigar butts", "Munger wyjmuje mu niedopałek z ust i gasi w popielniczce")],
     zn="ZWROT · Munger",
     cg="skok: wiadro z beczki przechodzi w kubełek z lodem przy stoliku (przedmiot); wejście przez drzwi restauracji",
     we="Warren przy stoliku, Munger podchodzi", wy="niedopałek zgaszony w popielniczce"),
   U("wspaniale", "Z", "stat", "stolik", "W4", "Instead, buy wonderful businesses at fair prices.",
     [("wonderful businesses", "CIĘCIE: Munger otwiera przed nim pudełko czekoladek"),
      ("fair prices", "Warren zagląda do pudełka i kiwa głową")],
     gag="Warren sięga jeszcze po niedopałek z popielniczki — Munger podnosi tabliczkę „NO.”", src="munger",
     we="Warren i Munger przy stoliku", wy="Munger z tabliczką „NO.”, pudełko czekoladek na stole"),
  ]),
  ("Czekoladki", [
   U("sees", "PŚ", "pan", "sees", "W4", "In 1972, he paid twenty-five million for See's Candies.",
     [("1972", "Warren wchodzi z pudełkiem czekoladek między taśmy"),
      ("twenty-five million", "CIĘCIE: nad taśmą tabliczka „$25,000,000”"),
      ("See's", "CIĘCIE: polewarka leje czekoladę na rzędy pralinek")],
     cg="skok: pudełko czekoladek z restauracji przechodzi przez cięcie (przedmiot); data „1972”",
     we="fabryka czekoladek, taśma rusza", wy="polewarka nad rzędami pralinek, Warren przy taśmie"),
   U("czekoladki", "PP", "stat", "sees", "W4", "The chocolate kept paying him back for decades.",
     [("chocolate", "pudełka czekoladek zjeżdżają z taśmy"),
      ("paying him back", "CIĘCIE: pudełka brzęczą jak skarbonki i sypią monetami"),
      ("decades", "taśma przyspiesza, kolejne pudełka wpadają mu w ramiona")],
     gag="Warren pakuje czekoladki — co trzecia znika mu w ustach", plus=0.3, src="sees",
     we="Warren przy taśmie", wy="Warren z pudełkami w ramionach, usta pełne czekoladek"),
  ]),
 ]),
 ("Gazeta i pani B", "Redakcja i drukarnia w Waszyngtonie; hala sklepu meblowego; ring", [
  ("Gazeta", [
   U("post", "PP", "jaz", "redakcja", "W4", "In 1973, he bought into the Washington Post, the paper he'd delivered as a boy.",
     [("1973", "gazety spadają z prasy na stos"),
      ("bought into", "CIĘCIE: Warren wchodzi między maszyny z teczką pod pachą"),
      ("Washington Post", "podnosi gazetę ze stosu (winieta nieczytelna)"),
      ("delivered", "CIĘCIE: przez redakcję przejeżdża chłopiec z 1943 na rowerze z torbą gazet")],
     gag="za rowerem biegnie ten sam pies, już siwy", akcja=True, plus=0.3, zn="PĘTLA · gazeta wraca",
     cg="skok: data „Washington, 1973”; gazeta z prasy wpada w kadr z lewej",
     wejscia=["chłopiec W1 na rowerze (wywołanie z aktu I, wjeżdża zza kulisy)", "pies (za rowerem)"],
     we="prasa w ruchu, stos gazet", wy="chłopiec i siwy pies znikają za prawą kulisą, Warren z gazetą"),
  ]),
  ("Pani B", [
   U("pani_b", "PP", "naj", "meble", "W4", "In 1983, he bought most of Rose Blumkin's furniture store on a handshake.",
     [("bought most", "CIĘCIE: Warren wchodzi między kanapy"),
      ("Rose Blumkin", "pani B wjeżdża na wózku elektrycznym; podpis „Rose Blumkin, »Mrs. B«”"),
      ("handshake", "CIĘCIE: uścisk dłoni — tym razem to ona miażdży mu palce")],
     gag="Warren rozprostowuje palce jak wachlarz, drugi raz w życiu", plus=0.3, zn="ZWROT · pani B",
     cg="skok: data „Omaha, 1983”; wózek pani B wjeżdża z lewej",
     we="hala z kanapami, klienci", wy="Warren rozprostowuje palce, pani B na wózku"),
   U("grizzly", "PO", "szarp", "ring", "W4", "He wrote that he'd rather wrestle grizzlies than compete with Mrs. B.",
     [("wrote", "ring: Warren w trykocie, gong"),
      ("wrestle grizzlies", "CIĘCIE: naprzeciw niego staje niedźwiedź"),
      ("Mrs. B", "CIĘCIE: do ringu wjeżdża z lewej pani B na wózku — niedźwiedź ucieka przez liny")],
     gag="sędzia unosi rękę pani B", akcja=True, plus=0.3,
     cg="skok: do wyobrażenia z listu (kwestia „He wrote…”) — ring; pani B wjedzie z lewej, tak jak jechała w sklepie",
     we="Warren w trykocie na ringu, gong", wy="sędzia unosi rękę pani B, niedźwiedź za linami"),
  ]),
 ]),
 ("Koniec młyna i cola", "Hala młyna 1985; gabinet w Omaha 1988; ulica z dwoma sklepami", [
  ("Koniec młyna", [
   U("koniec_mlyna", "PO", "odj", "mlyn85", "W4", "In 1985, twenty years after the takeover, he finally shut down the mills.",
     [("1985", "zawieszka „1985”, hala prawie pusta"),
      ("twenty years", "CIĘCIE: Warren wchodzi między krosna"),
      ("shut down", "CIĘCIE: Warren przekręca wielki wyłącznik — krosna stają, światła gasną rzędami")],
     gag="ostatnie krosno stęka i zamiera z nitką w zębach", plus=0.2,
     cg="skok: data „1985” zjeżdża na nitce",
     we="hala, ostatni rząd krosien stuka", wy="ciemna hala, krosno z nitką w zębach"),
  ]),
  ("Cola", [
   U("cola88", "PŚ", "naj", "biuro88", "W4", "In 1988, he started buying Coca-Cola stock, the drink he'd sold at six.",
     [("1988", "na biurko wjeżdża skrzynka butelek z czerwonymi kapslami"),
      ("Coca-Cola", "CIĘCIE: ticker wyrzuca taśmę z kursem"),
      ("sold", "CIĘCIE: w drzwiach staje chłopiec z 1936 z sześciopakiem"),
      ("six", "chłopiec podaje mu butelkę przez biurko")],
     gag="obaj otwierają butelki jednym ruchem i stukają się", plus=0.3, zn="PĘTLA 3 · cola wraca",
     cg="skok: data „1988”", wejscia=["chłopiec W1 (staje w drzwiach, wywołanie z aktu I)"],
     we="gabinet, skrzynka butelek wjeżdża na biurko", wy="Warren i chłopiec stukają się butelkami"),
   U("cwierc", "Z", "naj", "biuro88", "W4", "He drank five Cokes a day and called himself one-quarter Coca-Cola.",
     [("five Cokes", "CIĘCIE: pięć butelek staje rzędem na biurku"),
      ("called himself", "CIĘCIE: Warren unosi butelkę jak do toastu"),
      ("one-quarter", "jego sylwetka napełnia się do ćwierci ciemnym płynem z bąbelkami, jak termometr")],
     gag="z ucha ulatuje mu bąbelek i pęka", plus=0.3,
     we="Warren z butelką przy biurku (zbliżenie, chłopiec poza kadrem)", wy="bąbelek pęka nad uchem Warrena"),
  ]),
  ("Sklep naprzeciwko", [
   U("naprzeciwko", "PO", "pan", "ulica_meble", "W4",
     "At ninety-five, Mrs. B fell out with her family, quit, and opened a rival store across the street.",
     [("ninety-five", "pani B na wózku przed sklepem"),
      ("fell out", "CIĘCIE: wnukowie wychodzą za nią i wymachują rękami"),
      ("quit", "CIĘCIE: pani B trzaska drzwiami sklepu"),
      ("rival store", "CIĘCIE: po drugiej stronie ulicy wyrasta szyld „MRS. B'S”")],
     akcja=True, cg="skok: data „1989”; wózek pani B wjeżdża z lewej przed jej sklep",
     we="pani B na wózku przed sklepem, wnukowie w drzwiach", wy="szyld „MRS. B'S” po drugiej stronie ulicy"),
   U("kupil_tez", "PP", "szarp", "ulica_meble", "W4", "He bought that one too.",
     [("bought", "CIĘCIE: Warren przechodzi przez ulicę z książeczką czekową; zawieszka „1992”"),
      ("too", "podaje pani B czek")],
     gag="pani B przejeżdża mu wózkiem po stopie", plus=0.4, src="naprzeciwko",
     we="ta sama ulica, pani B przy swoim nowym sklepie", wy="Warren skacze na jednej nodze, pani B z czekiem"),
  ]),
 ]),
]

A4 = [
 ("Wyrocznia", "Drzwi GEICO w słońcu 1996; hala zgromadzenia akcjonariuszy", [
  ("Drzwi wracają", [
   U("geico96", "PP", "naj", "geico96", "W5",
     "In 1996, Berkshire took over all of GEICO, forty-five years after that Saturday.",
     [("1996", "te same drzwi co w 1951, w słońcu, otwarte na oścież"),
      ("GEICO", "CIĘCIE: siwy Warren wchodzi pod szyldem „GEICO”"),
      ("that Saturday", "CIĘCIE: ten sam woźny, siwy, rozwija przed nim czerwony dywan")],
     gag="woźny salutuje miotłą", plus=0.3, zn="AKT IV · Wyrocznia (1996–2026) · PĘTLA 4 · drzwi wracają",
     cg="skok: data „1996”; przemiana dojrzały → starszy pan za drzwiami",
     we="te same drzwi, otwarte, w słońcu", wy="woźny salutuje miotłą na czerwonym dywanie"),
  ]),
  ("Oracle", [
   U("oracle", "PO", "naj", "hala", "W5", "By then they called him the Oracle of Omaha.",
     [("called him", "Warren idzie po czerwonym chodniku na scenę"),
      ("Oracle of Omaha", "CIĘCIE: na nitce zjeżdża tabliczka „ORACLE OF OMAHA”")],
     cg="skok: czerwony dywan z GEICO przechodzi w czerwony chodnik na scenę (przedmiot)",
     we="Warren na czerwonym chodniku w hali", wy="Warren przy stole na scenie obok Mungera, tabliczka nad sceną"),
   U("tysiace", "PO", "odj", "hala", "W5", "Every spring, thousands flew in to hear him answer questions for hours.",
     [("thousands", "CIĘCIE: hala zapełnia się falami głów"),
      ("answer questions", "CIĘCIE: Warren odpowiada, a Munger obok podnosi tabliczkę „NOTHING TO ADD.”"),
      ("hours", "zegar nad sceną pędzi")],
     gag="Warren otwiera kolejną colę, kapsel trafia Mungera w okulary", plus=0.3, src="oracle",
     we="Warren i Munger przy stole na scenie", wy="kapsel trafił Mungera w okulary"),
  ]),
 ]),
 ("Majątek i dom", "Gabinet w Omaha zimą 2006; dom przy Farnam Street nocą 2008", [
  ("Oddaje", [
   U("rozdaje_b", "PŚ", "naj", "biuro06", "W5", "In 2006, he pledged most of his fortune to charity.",
     [("2006", "Warren siada przy biurku z listem; na biurku stosy akcji"),
      ("pledged", "CIĘCIE: podpisuje list wiecznym piórem"),
      ("charity", "CIĘCIE: stosy akcji odjeżdżają z biurka na wózkach za drzwi")],
     zn="ZWROT · odpowiedź na »Why?« z haka", cg="skok: data „2006”",
     we="gabinet zimą, Warren siada przy biurku", wy="stosy odjechały, na biurku jeden malutki stosik"),
   U("jeden_procent", "Z", "stat", "biuro06", "W5",
     "His reason: more than one percent wouldn't make his family any happier.",
     [("reason", "Warren odkłada pióro"),
      ("one percent", "CIĘCIE: na biurku zostaje jeden malutki stosik"),
      ("family", "CIĘCIE: ramka ze zdjęciem rodziny, wszyscy się uśmiechają")],
     gag="z ostatniego stosika wyjmuje butelkę coli i chowa ją do szuflady", plus=0.3, src="rozdaje_b",
     we="Warren przy biurku, jeden stosik", wy="butelka coli schowana do szuflady"),
  ]),
  ("Najbogatszy", [
   U("najbogatszy_b", "PO", "odj", "dom08", "W5", "In 2008, Forbes ranked him the richest man in the world.",
     [("2008", "mały dom nocą, w oknie niebieskie światło telewizora"),
      ("Forbes", "CIĘCIE: magazyn z jego twarzą spada na wycieraczkę (okładka bez winiety)"),
      ("richest", "CIĘCIE: rezydencje wokół rosną w górę jak na drożdżach"),
      ("world", "drzwi domu się uchylają")],
     zn="ZWROT · najbogatszy", cg="skok: data „2008”; noc, ten sam dom co w haku",
     we="mały dom nocą wśród rezydencji", wy="rezydencje wyrosły, drzwi uchylone, magazyn na wycieraczce"),
   U("zostal", "PP", "stat", "dom08", "W5", "He stayed put.",
     [("stayed", "Warren w swetrze zabiera magazyn z wycieraczki i zamyka drzwi")],
     gag="w rezydencji obok strzelają fajerwerki, a w jego oknie gaśnie światło", plus=0.5, src="najbogatszy_b",
     wejscia=["Warren W5 (z uchylonych drzwi)"],
     we="drzwi uchylone, magazyn na wycieraczce", wy="okno ciemne, fajerwerki u sąsiadów"),
  ]),
 ]),
 ("Pożegnania", "Pusta sala zgromadzenia 2023; gabinet 1.01.2026; pusta scena teatru", [
  ("Munger", [
   U("krzeslo", "PŚ", "naj", "hala24", None, "In 2023, Charlie Munger died, weeks before turning one hundred.",
     [("2023", "na scenie przy stole puste krzesło"),
      ("Charlie Munger", "CIĘCIE: reflektor zatrzymuje się na krześle"),
      ("one hundred", "CIĘCIE: na krześle leży odwrócona tabliczka „NO.” (bez żartu)")],
     powaga=True, cg="skok: data „2023”",
     we="pusta sala, puste krzesło przy stole na scenie", wy="tabliczka „NO.” odwrócona na krześle w reflektorze"),
   U("architekt", "Z", "stat", "hala24", "W5", "Buffett called him the architect of Berkshire.",
     [("called him", "Warren wchodzi z lewej w krąg reflektora"),
      ("architect", "CIĘCIE: kładzie dłoń na oparciu krzesła")],
     powaga=True, src="krzeslo",
     we="puste krzesło w reflektorze", wy="Warren z dłonią na oparciu krzesła"),
  ]),
  ("Przekazanie", [
   U("przekazanie", "PŚ", "pan", "biuro26", "W5",
     "On New Year's Day 2026, at ninety-five, he handed the CEO job to Greg Abel.",
     [("New Year's Day", "Warren przy biurku, za oknem wybuchają noworoczne konfetti"),
      ("ninety-five", "CIĘCIE: Warren wstaje zza biurka i zdejmuje z kołka płaszcz"),
      ("handed", "wyjmuje z szuflady pęk kluczy, w drzwiach staje następca"),
      ("Greg Abel", "CIĘCIE: podaje mu klucze; podpis „Greg Abel”")],
     gag="Warren zabiera z biurka tylko butelkę coli i jedną czekoladkę", plus=0.3,
     cg="skok: data „1.01.2026”", wejscia=["Greg Abel (staje w drzwiach gabinetu)"],
     we="gabinet, konfetti za oknem, Warren przy biurku", wy="Greg Abel z kluczami, Warren z colą i czekoladką"),
  ]),
  ("Koniec", [
   U("smierc", "PP", "stat", "scena", None, "Warren Buffett died on December first, 2026, at ninety-six.",
     [("died", "CIĘCIE: reflektor nad krzesłem z jego swetrem przygasa do połowy"),
      ("ninety-six", "CIĘCIE: z rusztu sceny zaczyna sypać śnieg")],
     powaga=True, zn="PĘTLA 5 · koniec życia",
     cg="skok: bez daty — pusta scena teatru, na krześle sweter i butelka coli",
     we="pusta scena, reflektor nad krzesłem", wy="śnieg sypie się z rusztu, reflektor przygaszony"),
  ]),
 ]),
 ("Śnieżka i dom", "Długie zbocze zimą; dom przy Farnam Street zimą 2026", [
  ("Śnieżka", [
   U("kula", "PO", "naj", "zbocze", "W1", "He once said: life is like a snowball.",
     [("once said", "na szczycie zbocza chłopiec z 1936 lepi śnieżkę"),
      ("snowball", "CIĘCIE: śnieżka rośnie mu w rękach")],
     cg="skok: śnieg z rusztu sceny przechodzi w śnieg na zboczu (przedmiot)",
     we="szczyt zbocza zimą, chłopiec lepi śnieżkę", wy="chłopiec z dużą śnieżką na szczycie"),
   U("zbocze", "PO", "jaz", "zbocze", "W1", "The important thing is finding wet snow and a really long hill.",
     [("important", "chłopiec chucha w rękawiczki"),
      ("wet snow", "CIĘCIE: kładzie śnieżkę na zboczu i popycha"),
      ("really long hill", "CIĘCIE: śnieżka toczy się w dół, rośnie i mija w tle dekoracje z całego filmu (sklep dziadka, młyn, beczka, sklep meblowy)")],
     plus=0.3, src="kula",
     we="chłopiec ze śnieżką na szczycie", wy="śnieżka toczy się w prawo w dół zbocza"),
  ]),
  ("Puenta", [
   U("b_koniec", "PO", "naj", "dom26", "W5", "He called that house the third best investment he ever made.",
     [("that house", "śnieżka ze zbocza wtacza się z lewej i zatrzymuje na trawniku przed domem"),
      ("third best", "CIĘCIE: na trawniku tabliczka „#3” wbija się w śnieg"),
      ("ever made", "w oknie zapala się lampa, siwy Warren siada przy parapecie")],
     zn="PUENTA", cg="skok: śnieżka ze zbocza toczy się pod dom (przedmiot, kierunek)",
     we="dom zimą o zmierzchu, śnieżka wtacza się z lewej", wy="Warren przy parapecie, tabliczka „#3” w śniegu"),
   U("obraczki", "Z", "naj", "dom26", "W5", "His top two? Wedding rings.",
     [("top two", "CIĘCIE: zbliżenie na parapet przy jego dłoni"),
      ("Wedding rings", "na parapecie błyskają dwie obrączki; twarde cięcie, kurtyna na ostatniej klatce")],
     puenta=True, src="b_koniec",
     we="Warren przy parapecie", wy="dwie obrączki błyskają na parapecie; kurtyna"),
  ]),
 ]),
]

AKTY_DEF = [
 (1, "The Boy Who Counted",
  "Hak w akcji: jesień 2008, wszyscy sprzedają, jeden starszy pan idzie na zakupy i wraca do domu za $31,500; śniadanie "
  "według giełdy; pytanie: mógł kupić wszystko, a obiecał oddać ponad 99 % — dlaczego? Potem dzieciństwo: cola, pierwsze "
  "akcje i lekcja cierpliwości, gazety w Waszyngtonie, rower w zeznaniu podatkowym, flipper; odrzucony przez Harvard, "
  "dostaje się do Grahama na Columbii.", A1),
 (2, "Graham's Student",
  "Margines bezpieczeństwa; zamknięte drzwi GEICO i cztery godziny rozmowy; praca za darmo — odmowa; strach przed "
  "mówieniem i jedyny dyplom na ścianie; spółka i 100 $; dom za 31 500 $; niedopałki i młyn Berkshire; ósemka dolara, "
  "przejęcie na złość, „błąd za 200 mld”; pętla: czemu tonący młyn go nie zatopił?", A2),
 (3, "The Machine from the Mill",
  "Odpowiedź: pieniądze z młyna idą w ubezpieczenia, a ubezpieczenia dają float; Munger: wspaniałe firmy po uczciwej "
  "cenie; See's; udziały w gazecie, którą roznosił; pani B i grizzly; koniec młyna; Coca-Cola wraca; sklep naprzeciwko.", A3),
 (4, "The Oracle",
  "GEICO po 45 latach, Wyrocznia z Omaha i zgromadzenia; oddaje majątek (odpowiedź na „Why?”), najbogatszy na świecie — "
  "zostaje w domu; śmierć Mungera, przekazanie firmy Abelowi, śmierć Buffetta; śnieżka i puenta: trzecia najlepsza "
  "inwestycja, dwie lepsze to obrączki.", A4),
]
HAK = ["b_panika", "b_banki", "b_zakupy", "b_miliardy", "b_dom", "b_sniadanie", "b_pytanie", "b_why"]
PAUZA_UJ = {"b_why": 1.3, "tonie": 1.3, "krzeslo": 1.3, "architekt": 1.3, "smierc": 1.3, "obraczki": 0.6}


def plaskie():
    out = []
    for n, _t, _o, sceny in AKTY_DEF:
        for _s, _p, beaty in sceny:
            for _b, shots in beaty:
                for u in shots:
                    out.append((n, u))
    return out


def oddech(u):
    if u["k"] in HAK:
        return 0.4
    if u["k"] == "b_koniec":
        return 0.4
    return 0.5 if u["cg"] == "ciąg" else 0.6


def napis(desc):
    c = re.findall(r"„([^”]+)”", desc)
    return c[-1] if c else None


def czytanie(n):
    return max(1.5, 0.25 * len(n.split()) + 0.8)


def chwile(u):
    """[(t, słowo albo None, opis, czy_gag)]"""
    st = oddech(u)
    w = slowa(u["kw"])
    out = []
    low = u["kw"].lower()
    for slowo, co in u["ev"]:
        if slowo.startswith("@"):
            out.append((float(slowo[1:]), None, co, False))
            continue
        # całe słowo, nie fragment innego („mad” nie może trafić w „made”); po słowie może stać „'s” („Rose Blumkin's”)
        m = re.search(r"(?<![a-z0-9\u00c0-\u017e])" + re.escape(slowo.lower()) + r"(?![a-z0-9\u00c0-\u017e])", low)
        assert m, (u["k"], slowo)
        i = m.start()
        n = len(slowa(u["kw"][:i]))
        out.append((round(st + n / TEMPO, 1), slowo, co, False))
    if u["gag"]:
        out.append((round(st + len(w) / TEMPO + 0.3, 1), None, u["gag"], True))
    out.sort(key=lambda x: x[0])
    return out


def dlugosci(rows, plus):
    """Tak samo jak dane.ujecia(): round(oddech + mowa + pauza + WYDLUZ, 1); sąsiednie różnią się o ≥ ¼ s."""
    out, prev = [], 6.1 * 0 + 2.8  # poprzednie = kurtyna startu
    for n, u in rows:
        sec = round(oddech(u) + len(slowa(u["kw"])) / TEMPO + PAUZA_UJ.get(u["k"], 1.0) + plus.get(u["k"], 0.0), 1)
        if prev is not None and abs(sec - prev) < 0.25:
            sec = round(prev + 0.3, 1)
        out.append(sec)
        prev = sec
    return out


def strojenie(rows):
    plus = {u["k"]: u["plus"] for _, u in rows if u["plus"]}
    for _ in range(60):
        dl = dlugosci(rows, plus)
        zmiana = False
        for i, (n, u) in enumerate(rows):
            ch = chwile(u)
            # czas czytania tabliczek przed cięciem
            potrzeba = 0.0
            for t, _w, co, gag in ch:
                nap = napis(co)
                if nap:
                    potrzeba = max(potrzeba, t + czytanie(nap) - dl[i])
            # ostatnie wydarzenie co najmniej 0,7 s przed cięciem
            potrzeba = max(potrzeba, max(t for t, *_ in ch) + 0.7 - dl[i])
            # samotne krótkie ujęcie między dwoma długimi
            if 0 < i < len(rows) - 1 and dl[i] < 3.0 and dl[i - 1] > 6.0 and dl[i + 1] > 6.0:
                potrzeba = max(potrzeba, 3.0 - dl[i])
            if potrzeba > 0.04:
                plus[u["k"]] = round(plus.get(u["k"], 0.0) + max(0.1, round(potrzeba + 0.05, 1)), 1)
                zmiana = True
                break
            # trzy z rzędu w przedziale 0,6 s
            if i >= 2 and max(dl[i - 2:i + 1]) - min(dl[i - 2:i + 1]) < 0.6:
                plus[u["k"]] = round(plus.get(u["k"], 0.0) + 0.4, 1)
                zmiana = True
                break
        if not zmiana:
            return plus, dl
    raise SystemExit("strojenie się nie zbiega")


def ciecia(u, dl):
    """CIĘCIE na inny plan na słowie w ujęciu dłuższym niż 6 s (co najmniej 1,2 s od poprzedniego cięcia), w ujęciu 5–6 s
    jedno cięcie w połowie (szkic, Gemini 3.12)."""
    ch = chwile(u)
    out = []
    ost = 0.0
    if dl > 6.0:
        for t, w, co, gag in ch:
            if w and "CIĘCIE" not in co and 1.0 <= t <= dl - 0.7 and t - ost >= 1.2:
                co = "CIĘCIE na inny plan: " + co
                ost = t
            elif "CIĘCIE" in co:
                ost = t
            out.append((t, w, co, gag))
    else:
        out = list(ch)
        if dl > 5.0 and not any("CIĘCIE" in c[2] for c in out):
            kand = [j for j, c in enumerate(out) if c[1] and 1.0 < c[0] < dl - 1.0]
            if kand:
                j = min(kand, key=lambda j: abs(out[j][0] - dl / 2))
                t, w, co, gag = out[j]
                out[j] = (t, w, "CIĘCIE na inny plan: " + co, gag)
    return out


def sek(t):
    return f"{t:.1f}".replace(".", ",") + " s"


def opis(u, dl):
    m = MIEJSCA[u["m"]]
    od = u["od"] or m[2]
    cz = []
    if u["zn"]:
        cz.append(u["zn"])
    cz.append(f"od 1. klatki: {od}")
    cz.append("ciągłość: " + ("ciąg" if u["cg"] == "ciąg" else "skok — łącznik: " + u["cg"][6:]))
    if u["w"]:
        cz.append(f"Buffett {u['w']}")
    cz.append(m[1])
    for t, w, co, gag in ciecia(u, dl):
        if gag:
            cz.append(f"{sek(t)} po kwestii: GAG: {co}")
        elif w:
            cz.append(f"{sek(t)} »{w}«: {co}")
        else:
            cz.append(f"{sek(t)}: {co}")
    if u["akcja"]:
        cz.append("AKCJA")
    if u["powaga"]:
        cz.append("POWAGA: bez gagu, bez muzycznego akcentu")
    if u["puenta"]:
        cz.append("PUENTA: twarde cięcie zaraz po błysku")
    return " · ".join(cz)


def biegi(a, b):
    """Słowa z `a`, których nie ma w `b`, zebrane w ciągłe odcinki. Najpierw dopasowanie po kolejności (difflib),
    żeby skreślić właściwe wystąpienie słowa (np. „in” z „in Omaha”, a nie z „In 1967”); słowo, które tylko zmieniło
    miejsce (jest w `b` poza dopasowaniem), nie jest cięciem."""
    import difflib
    from collections import Counter
    la, lb = [x.lower() for x in a], [x.lower() for x in b]
    ops = difflib.SequenceMatcher(None, la, lb, autojunk=False).get_opcodes()
    w_b = Counter(lb[j] for t, i1, i2, j1, j2 in ops if t in ("insert", "replace") for j in range(j1, j2))
    wyciete = set()
    for t, i1, i2, j1, j2 in ops:
        if t in ("delete", "replace"):
            for i in range(i1, i2):
                if w_b[la[i]] > 0:
                    w_b[la[i]] -= 1
                else:
                    wyciete.add(i)
    out, bieg = [], []
    for i, x in enumerate(a):
        if i in wyciete:
            bieg.append(x)
        elif bieg:
            out.append(" ".join(bieg))
            bieg = []
    if bieg:
        out.append(" ".join(bieg))
    return out


def q(s):
    return json.dumps(s, ensure_ascii=False)


# ogony szybkich gagów krócej (reżyser 8.12: ok. 7:30; Gemini 3.12: „wytnij martwe sekundy”)
PLUS_OVR = {"b_banki": 0.3, "b_dom": 0.4, "akcje_spadek": 0.2, "podatki": 0.2, "odrzucony": 0.3, "szoste_pietro": 0.2,
            "odmowa": 0.2, "dyplom": 0.2, "sto_dolarow": 0.2, "cena_znasz": 0.2, "berkshire": 0.2, "niedopalek": 0.2,
            "umowa": 0.3, "wscieklosc": 0.2, "przejecie": 0.3, "m200": 0.2, "mlyn_traci": 0.2, "beczka": 0.2,
            "czekoladki": 0.2, "post": 0.2, "pani_b": 0.2, "grizzly": 0.2, "cola88": 0.2, "cwierc": 0.1, "kupil_tez": 0.3,
            "geico96": 0.2, "tysiace": 0.2, "przekazanie": 0.2, "jeden_procent": 0.2}


def main():
    rows = plaskie()
    for _, u in rows:
        if u["k"] in PLUS_OVR:
            u["plus"] = PLUS_OVR[u["k"]]
    keys = [u["k"] for _, u in rows]
    assert len(keys) == len(set(keys)), "powtórzony klucz"
    plus, dl = strojenie(rows)
    DL = dict(zip(keys, dl))
    total = 6.1 + 2.8 + sum(dl)
    words = sum(len(slowa(u["kw"])) for _, u in rows) + len(slowa("One of the richest men on Earth never moved out of his first house.")) + len(slowa("Where did all that money go?"))
    print(f"ciało {len(rows)} ujęć, razem {len(rows) + 11}, {int(total // 60)}:{total % 60:04.1f}, słów lektora {words}")
    for n, t, *_ in AKTY_DEF:
        a = [DL[u["k"]] for m, u in rows if m == n]
        print(f"  akt {n} {t:26s} {len(a):3d} ujęć {sum(a):6.1f} s")
    print("WYDLUZ:", plus)

    # ---- lista cięć tekstu (szkic B -> rozpiska)
    sz = json.loads((FILM / "szkice/b/szkic.json").read_text(encoding="utf-8"))["ujecia"]
    stare = {x["klucz"]: x.get("kwestia") or "" for x in sz}
    zmiany = []
    for k_szk in [x["klucz"] for x in sz]:
        if not stare[k_szk] or k_szk.startswith("zap_") or k_szk == "tytul":
            continue
        nowe = [u for _, u in rows if u["src"] == k_szk]
        assert nowe, k_szk
        jest = " ".join(u["kw"] for u in nowe)
        a = re.findall(r"[A-Za-z0-9'$-]+", stare[k_szk])
        b = re.findall(r"[A-Za-z0-9'$-]+", jest)
        minus, plus_ = biegi(a, b), biegi(b, a)
        d = len(slowa(stare[k_szk])) - len(slowa(jest))
        zmiany.append((k_szk, stare[k_szk], jest, [u["k"] for u in nowe], minus, plus_, d))
    sl_szkic = sum(len(slowa(v)) for v in stare.values())
    print(f"słów w szkicu B: {sl_szkic}, teraz: {words}, mniej o {sl_szkic - words}")

    # ---- zapis dane.py
    L = []
    L.append(DOC)
    L.append("import json\nimport re\nfrom pathlib import Path\n\n\nN = None\nAKTY = [")
    L.append(f' (0, "Prologue",\n  {q(PROLOG_OPIS)},\n  [')
    L.append(f'   ("Zapowiedź", "Skróty najmocniejszych ujęć filmu", [\n     ("Zapowiedź — skróty", [')
    for z in zapowiedz():
        L.append(f'      ({q(z["k"])}, {q(z["kadr"])}, {q(z["ruch"])}, {z["sek"]},\n       {q(z["opis"])},\n       {q(z["dzwiek"])}),')
    L.append("     ]),\n   ]),")
    L.append('   ("Kurtyna", "Kurtyna startu rozsuwa się na parkiet giełdy jesienią 2008", [\n     ("Kurtyna startu", [')
    L.append(f'      ("tytul", "TYT", "naj", 2.8,\n       {q(TYTUL_OPIS)},\n       "L: Where did all that money go?"),')
    L.append("     ]),\n   ]),\n  ]),")
    for n, t, o, sceny in AKTY_DEF:
        L.append(f" ({n}, {q(t)},\n  {q(o)},\n  [")
        for s, p, beaty in sceny:
            L.append(f"   ({q(s)}, {q(p)}, [")
            for b, shots in beaty:
                L.append(f"     ({q(b)}, [")
                for u in shots:
                    L.append(f'      ({q(u["k"])}, {q(u["kadr"])}, {q(u["ruch"])}, N,\n       {q(opis(u, DL[u["k"]]))},\n       {q("L: " + u["kw"])}),')
                L.append("     ]),")
            L.append("   ]),")
        L.append("  ]),")
    L.append("]\n")
    L.append(CIAG_DOC)
    L.append("CIAGLOSC_UJEC = {")
    L.append(f' "tytul": ({q("skok: kurtyna startu po zapowiedzi rozsuwa się na parkiet giełdy jesienią 2008")}, {q("zasunięta kurtyna")},\n           {q("parkiet w panice, makler z naręczem papierów wbiega z lewej")}),')
    for _, u in rows:
        L.append(f' {q(u["k"])}: ({q(u["cg"])}, {q(u["we"])},\n  {q(u["wy"])}),')
    L.append("}")
    L.append("# Zamiana lalki albo arkusza na oczach widza (obłok, błysk) — pary nazw; przemiany wieku Buffetta są tylko na skoku daty.\nPRZEMIANY = {}")
    L.append("WEJSCIA_NA_CIECIU = {}  # klucz → lalki, które na cięciu „ciąg” mogą wejść (opisane w wejściu)")
    L.append("# Lalki, które w ujęciu wchodzą zza przeszkody, której kontrola nie widzi (drzwi, okno) — z powodem.\nWEJSCIA_W_UJECIU = {")
    for _, u in rows:
        if u["wejscia"]:
            L.append(f" {q(u['k'])}: {q(u['wejscia'])},")
    L.append("}\n")
    L.append("# Ujęcia akcji (konflikt na scenie) — mapa tempa: pierwsza najpóźniej 0:30 (tu ok. 0:09), trzy przed 3:00")
    L.append(f"AKCJA = {q([u['k'] for _, u in rows if u['akcja']])}")
    L.append(f"HAK = {q(HAK)}  # w haku oddech 0,4 s i pauza 1,0 s")
    L.append('JEZYK = "en"')
    L.append("TEMPO_EN = 2.64  # klon z przepisem teatru (jak Joulupukki) — do pierwszego nagrania")
    L.append(f"SLOWNIE = {q(SLOWNIE)}")
    L.append("# czas po kwestii na gag, na tabliczkę do przeczytania (0,25 s na słowo + 0,8 s, najmniej 1,5 s) albo na rytm (samotne krótkie")
    L.append("# ujęcie, trzy równe z rzędu) — wyliczone przy rozpisaniu (8.12.2026)")
    L.append(f"WYDLUZ = {q({k: v for k, v in plus.items() if v})}")
    L.append('PAUZA_PO = {"ujecie": 1.0, "beat": 1.0, "scena": 1.0, "akt": 1.0}  # film krótszy niż 8 min: bez kurtyn aktów, po kwestii 1,0 s')
    L.append("PAUZA_PO_AKT = {}")
    L.append(f"PAUZA_UJ = {q(PAUZA_UJ)}  # pytanie haka i pętli, powaga: 1,3 s; puenta: twarde cięcie zaraz po błysku")
    L.append("HAK_PAUZA = 1.0")
    L.append("# oddech przed kwestią: 0,4 s w haku i w puencie, 0,5 s w ujęciu-ciągu (lektor kończy myśl), 0,6 s po skoku")
    odd = {"zap_dom": 0.2, "tytul": 0.2}
    for _, u in rows:
        o = oddech(u)
        if u["k"] not in HAK and o != 0.6:
            odd[u["k"]] = o
    L.append(f"ODDECH = {q(odd)}")
    L.append(ZM_DOC)
    L.append("ZMIANY_TEKSTU = [")
    for k_szk, bylo, jest, nowe, minus, plus_, d in zmiany:
        L.append(f" ({q(k_szk)}, {q(bylo)},\n  {q(jest)},\n  {q(nowe)}, {q(minus)}, {q(plus_)}, {d}),")
    L.append("]\n")
    L.append(FUNKCJE)
    (FILM / "ujecia").mkdir(exist_ok=True)
    (FILM / "ujecia/dane.py").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("zapisano", FILM / "ujecia/dane.py")


PROLOG_OPIS = ("Zapowiedź 6,1 s z lektorem od pierwszej sekundy (skróty najmocniejszych ujęć) i kurtyna startu 2,8 s z pytaniem; "
               "za kurtyną stoi gotowy parkiet 2008 (bez kurtyn aktów — film krótszy niż 8 min).")

DOC = '''"""Rozpiska filmu o Warrenie Buffetcie — teatr papierowy, lektor EN, ok. 7:30: akt → scena → beat → ujęcie.

Źródło: szkic B „Dom” (wybór reżysera 7.12.2026: „Weź ten co będzie się lepiej ogladal”), fakty i źródła: ../KARTA.md.
Reżyser 8.12.2026: „To przy takiej długości musi być co najmniej 80 ujęć” → wybrał „Krótszy tekst, ok. 7:30”: ujęć 86
(zapowiedź 10, kurtyna 1, ciało 75), tekst lektora krótszy o poboczne szczegóły, każda kwestia pełnym zdaniem; zdania szkicu
rozcięte na osobne ujęcia na granicy zdań. Lista cięć tekstu: ZMIANY_TEKSTU (pokazuje ją ROZPISKA.md). Wygenerowana raz;
od teraz to jest jedyne źródło (szkic się z niej nie odbudowuje).
- **Ujęcie = kwestia + 1–4 wydarzenia na słowach** (sekundy w opisie, Wytyczne 1.9), gag w pauzie po kwestii; zapowiedź
  i kurtyna bez wydarzeń na słowach; ujęcie dłuższe niż 6 s ma „CIĘCIE na inny plan” na słowach.
- Pierwszy konflikt ok. 0:09 (parkiet w panice), akcje w `AKCJA`, pętle: „Why?” (ok. 0:55), tonący młyn (koniec aktu II),
  cola wraca, drzwi GEICO wracają, koniec życia.
- **Słowa liczy `slowa_kwestii`** (liczby z SLOWNIE, łącznik dzieli słowo: „thirty-one” to dwa słowa, tak jak mówi lektor);
  silnik (`sl`, `slowa_nagrania`) musi liczyć tak samo.

ujęcie: (klucz, kadr, ruch, sekundy, opis wydarzenia, dźwięk)
- klucz — nazwa funkcji ujęcia w output/warren-buffett (`s_<klucz>`);
- kadr: TYT karta, PO plan ogólny, PP plan pełny, PŚ plan średni, Z zbliżenie, D detal;
  ruch: stat, naj (najazd), odj (odjazd), pan (panorama), jaz (jazda za postacią), szarp (szarpnięcie);
- sekundy — None: długość z kwestii (oddech + słowa / TEMPO_EN + pauza + WYDLUZ); liczba: zapowiedź i kurtyna;
- dźwięk zaczynający się od „L:” to kwestia lektora po angielsku;
- sekundy wydarzeń w opisie to czas akcji w tempie lektora (tak liczy kod ujęć: `sl`, `po_kw`).
"""'''

CIAG_DOC = '''# ---- Ciągłość ujęć (Wytyczne 1.35). Dla każdego ujęcia: (rodzaj, wejście, wyjście).
#  "ciąg" — to samo miejsce i ta sama chwila: pierwsza klatka = ostatnia klatka poprzedniego ujęcia; cięcie zmienia tylko plan;
#  "skok: <łącznik>" — inne miejsce albo czas; łącznik mówi, co przenosi widza (data, kierunek, przedmiot, drzwi, dźwięk).
# Przemiany wieku Buffetta (W1–W5) tylko na skoku daty. Sprawdza: output/warren-buffett/kontrola_ciaglosci.py.'''

ZM_DOC = '''# ---- Cięcia tekstu (reżyser 8.12.2026: „co najmniej 80 ujęć” przy ok. 7:30 → krótszy tekst, lista cięć w rozpisce):
# (klucz w szkicu B, było, jest, nowe ujęcia, wycięte, dopisane, słów mniej)'''

FUNKCJE = r'''

def kwestia(dzwiek):
    return dzwiek[2:].strip() if dzwiek.startswith("L:") else ""


def slownie(txt):
    for k, v in sorted(SLOWNIE.items(), key=lambda kv: -len(kv[0])):
        txt = txt.replace(k, v)
    return txt


def slowa_kwestii(txt):
    """Słowa kwestii tak, jak mówi je lektor: liczby słownie, łącznik dzieli słowo („thirty-one” → thirty, one)."""
    return re.findall(r"[A-Za-zÀ-ž0-9']+", slownie(txt))


LEKTOR = Path(__file__).resolve().parents[4] / "output/warren-buffett/lektor_en"  # klon głosu autora, poza repo
BEZ_NAGRAN = [False]  # True: długości z tempa lektora (TEMPO_EN), w którym ułożono akcję ujęć


def nagranie(dzwiek):
    """Długość nagranej kwestii (lektor_en/<klucz>.json) albo None, gdy jeszcze jej nie ma albo tekst się zmienił."""
    txt = kwestia(dzwiek)
    for f in LEKTOR.glob("*.json") if txt and LEKTOR.exists() and not BEZ_NAGRAN[0] else ():
        if f.name.endswith(".slowa.json"):
            continue
        meta = json.loads(f.read_text(encoding="utf-8"))
        if meta.get("text") == txt and "duration" in meta:
            return meta["duration"]
    return None


KLUCZ_KWESTII = {}


def okno_tempa(dzwiek, hak=False):
    """(start, długość) kwestii według tempa lektora — rytm, w którym ułożono akcję."""
    txt = kwestia(dzwiek)
    if not txt:
        return (0.0, 0.0)
    if not KLUCZ_KWESTII:
        KLUCZ_KWESTII.update({kwestia(x[5]): x[0] for _n, _t, _o, sc in AKTY for _s, _p, bt in sc for _b, sh in bt for x in sh})
    return (ODDECH.get(KLUCZ_KWESTII.get(txt), 0.4 if hak else 0.6), len(slowa_kwestii(txt)) / TEMPO_EN)


def okno_kwestii(dzwiek, hak=False):
    """(start, długość) kwestii w ujęciu: oddech, potem nagranie lektora — a zanim powstanie, tempo lektora."""
    start, dl = okno_tempa(dzwiek, hak)
    real = nagranie(dzwiek) if dl else None
    return (start, real if real else dl)


def _norm(s):
    return re.sub(r"[^a-z0-9']", "", s.lower())


def slowa_nagrania(dzwiek):
    """Początki słów nagranej kwestii (s od początku nagrania), po jednym na słowo `slowa_kwestii(kwestia)` — z Whispera
    (lektor_en/<klucz>.slowa.json). None, gdy nagrania albo czasów słów nie ma (Joulupukki, reżyser 4.12.2026: zdarzenie
    na słowie stoi w chwili, w której lektor naprawdę to słowo mówi)."""
    import difflib
    txt = kwestia(dzwiek)
    if not txt or BEZ_NAGRAN[0] or not LEKTOR.exists():
        return None
    for f in LEKTOR.glob("*.slowa.json"):
        meta = json.loads(f.read_text(encoding="utf-8"))
        if meta.get("text") != txt:
            continue
        ws = [_norm(s) for s in slowa_kwestii(txt)]
        rt = [(_norm(p), w["a"]) for w in meta["slowa"] for p in slowa_kwestii(w["w"])]
        sm = difflib.SequenceMatcher(a=ws, b=[x[0] for x in rt], autojunk=False)
        m = {}
        for a, b, n in sm.get_matching_blocks():
            for j in range(n):
                m[a + j] = rt[b + j][1]
        if not m:
            return None
        dl = nagranie(dzwiek) or max(m.values()) + 0.4
        out, znane = [], sorted(m.items())
        for i in range(len(ws)):  # słowo bez dopasowania: między sąsiadami z dopasowaniem
            if i in m:
                out.append(m[i])
                continue
            lo = max(((k, v) for k, v in znane if k < i), default=(-1, 0.0))
            hi = min(((k, v) for k, v in znane if k > i), default=(len(ws), dl))
            out.append(lo[1] + (hi[1] - lo[1]) * (i - lo[0]) / (hi[0] - lo[0]))
        return out
    return None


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
                        hak = klucz in HAK
                        granica = ("ujecie" if ui < len(shots) - 1 else "beat" if bi < len(beaty) - 1
                                   else "scena" if si < len(sceny) - 1 else "akt")
                        start, mowa = okno_kwestii(dzwiek, hak)
                        pauza = PAUZA_UJ.get(klucz, HAK_PAUZA if hak else PAUZA_PO_AKT.get(n, PAUZA_PO)[granica])
                        sec = round(start + mowa + pauza + WYDLUZ.get(klucz, 0.0), 1)
                        if prev is not None and abs(sec - prev) < 0.25:
                            sec = round(prev + 0.3, 1)
                    prev = sec
                    if akt is None or akt == n:
                        out.append((n, k, klucz, kadr, ruch, sec, opis, dzwiek))
    return out


def kontrola_rytmu(rows=None):
    """Uwagi o rytmie (Wytyczne 1.9): (1) samotne krótkie ujęcie (< 3 s) między dwoma długimi (> 6 s) poza zapowiedzią;
    (2) trzy ujęcia z rzędu o długościach w przedziale 0,6 s; (3) ujęcie z kwestią bez co najmniej dwóch chwil wydarzeń
    w sekundach; (4) odcinek bez zmiany w kadrze (cięcie, wydarzenie, gag) dłuższy niż 4,5 s w akcie I, 3,5 s dalej."""
    rows = rows or ujecia()
    uw = []
    for i, r in enumerate(rows):
        if r[2].startswith("zap_"):
            continue
        if 0 < i < len(rows) - 1 and r[5] < 3.0 and rows[i - 1][5] > 6.0 and rows[i + 1][5] > 6.0:
            uw.append(f"{r[2]}: samotne krótkie ujęcie {r[5]} s między {rows[i - 1][5]} a {rows[i + 1][5]} s")
        if i >= 2 and not rows[i - 2][2].startswith("zap_") and max(x[5] for x in rows[i - 2:i + 1]) - min(x[5] for x in rows[i - 2:i + 1]) < 0.6:
            uw.append(f"{r[2]}: trzy ujęcia z rzędu tej samej długości ({', '.join(str(x[5]) for x in rows[i - 2:i + 1])})")
        chwile = sorted(float(x.replace(",", ".")) for x in re.findall(r"(\d+(?:,\d+)?) s\b", r[6]))
        if kwestia(r[7]) and len(chwile) < 2:
            uw.append(f"{r[2]}: kwestia bez co najmniej dwóch wydarzeń w opisie")
        if kwestia(r[7]) and r[2] != "tytul":
            pkt = [0.0] + [c for c in chwile if c < r[5]] + [r[5]]
            najd = max(b - a for a, b in zip(pkt, pkt[1:]))
            limit = 3.5 if r[0] >= 2 else 4.5
            if najd > limit:
                uw.append(f"{r[2]}: {najd:.1f} s bez zmiany w kadrze (najwyżej {limit} s)")
    return uw


if __name__ == "__main__":
    rows = ujecia()
    total = sum(r[5] for r in rows)
    mowa = sum(okno_kwestii(r[7])[1] for r in rows)
    for n, t, *_ in AKTY:
        a = [r for r in rows if r[0] == n]
        print(f"akt {n} {t:28s} {len(a):3d} ujęć {sum(r[5] for r in a):6.1f} s")
    print(f"razem {len(rows)} ujęć, {int(total // 60)}:{total % 60:04.1f}, lektor {mowa:.0f} s ({mowa / total:.0%}), "
          f"bez słów {sum(1 for r in rows if not kwestia(r[7]))} ujęć, słów {sum(len(slowa_kwestii(kwestia(r[7]))) for r in rows)}")
    uw = kontrola_rytmu(rows)
    print(f"kontrola rytmu: {len(uw)} uwag")
    for u in uw:
        print("  -", u)
'''

if __name__ == "__main__":
    main()
