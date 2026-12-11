"""Szkice ujęć A, B, C filmu o Warrenie Buffetcie (1930–2026): całe życie w ok. 7:15 (etap Studio „Szkice ujęć”).

  python3 -I docs/filmy/warren-buffett/szkice/buduj_szkice.py        — zapisuje a|b|c/szkic.json i SZKICE.md

Polecenie reżysera (7.12.2026): „Dobra, to robimy Warrena Buffetta, całą jego historię i zróbmy to w 7 minut z hakiem.
Pamiętaj o wszystkich wytycznych. Oraz musimy polepszyć jeszcze retencję.” oraz „wytyczne i wzór szkiców z Mikołaja
i z Shortsa o USA vs Litwa”. Wzór budowy: docs/filmy/joulupukki/szkice/buduj_szkice.py (gałąź joulupukki). Fakty i ich
źródła: ../KARTA.md, rozdział 2 — w kwestiach nie ma liczby bez źródła.

Nowe wobec wzoru (Wytyczne 1.26–1.35, Dziennik poprawek, ocena Gemini z 3.12, uwagi reżysera z 3–4.12):
- bez kurtyn aktów (film 6–8 min, 1.26): twarde cięcie na gotową dekorację, pytanie aktu mówi lektor; ostra kurtyna
  (0,3 s) tylko na prośbę reżysera;
- pauza po kwestii 1,0 s, ogon po kwestii najwyżej 1,3 s, dłużej tylko pod gagiem; ostatnie wydarzenie co najmniej
  0,7 s przed cięciem; coś rusza się od pierwszej klatki (pole „od”, domyślnie ruch tła dekoracji);
- ujęcie dłuższe niż ok. 6 s: cięcie na każdym wydarzeniu i drugi ruch w tle; najwyżej 3,5 s bez nowej rzeczy w kadrze;
- jedna tabliczka naraz, czas czytania 0,25 s na słowo + 0,8 s (najmniej 1,5 s przed cięciem); co drugi gag bez napisu;
- ciągłość każdego ujęcia: ciąg albo skok z łącznikiem (data, kierunek, przedmiot, drzwi, dźwięk); przemiany Buffetta
  (wiek W1–W5) tylko na skoku albo za zasłoną;
- podpisy z nazwiskami nie w 0:06–0:30 i co najmniej ok. 20 s od siebie; pytanie albo zwrot co 45–60 s po 3:00,
  akcja albo zwrot co 15–25 s w 1:40–3:00;
- zwroty powtórzone z innymi filmami kanału (3 słowa, jak scripts/powtorzenia_kwestii.py): kwestie lektora i szkiców
  innych filmów z gita (wszystkie gałęzie) i z output/*/lektor*/*.json, jeśli są na dysku.

Wspólna pula ujęć (POOL) to życie po kolei w czterech aktach; warianty różnią się hakiem, zakończeniem i tym, co z puli
już opowiedział hak:
- A · Na złość — 1964: uścisk dłoni na 11,50 $, list na 11 3/8, dłuto, przejęcie, hak wodewilowy, „200 mld”; koniec:
  młyn wart bilion, „odzyskał swoją ósemkę”.
- B · Dom — październik 2008: wszyscy sprzedają, jeden starszy pan idzie na zakupy i wraca do domu za 31 500 $; koniec:
  dom jako trzecia najlepsza inwestycja po dwóch obrączkach.
- C · Kółko — chłopiec z gazetami (1943) → udziały w tej gazecie, cola na ulicy → akcje Coca-Coli, zamknięte drzwi
  GEICO → cała GEICO; koniec: starszy pan i chłopiec stukają się butelkami na ganku.
"""
import glob
import json
import math
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
FILM = "warren-buffett"
TEMPO = 2.64          # słowa/s klonu lektora z przepisem teatru (jak Joulupukki)
ODDECH, ODDECH_HAK = 0.6, 0.4
PAUZA = {"u": 1.0, "b": 1.1, "s": 1.3, "a": 1.3, "h": 1.0, "cut": 0.6}   # Gemini 3.12: 1,0 s po kwestii
OGON_MAX, OGON_GAG_MAX, OGON_MIN = 1.3, 2.3, 0.95
CEL = (425, 455)      # 7:05–7:35 („7 minut z hakiem”)
KADR = {"PO": "plan ogólny", "PP": "plan pełny", "PŚ": "plan średni", "Z": "zbliżenie", "D": "detal", "TYT": "karta"}
SLOWNIE = {"1943": "nineteen forty-three", "1951": "nineteen fifty-one", "1956": "nineteen fifty-six",
           "1958": "nineteen fifty-eight", "1962": "nineteen sixty-two", "1964": "nineteen sixty-four",
           "1967": "nineteen sixty-seven", "1972": "nineteen seventy-two", "1973": "nineteen seventy-three",
           "1983": "nineteen eighty-three", "1985": "nineteen eighty-five", "1988": "nineteen eighty-eight",
           "1996": "nineteen ninety-six", "2006": "two thousand six", "2008": "two thousand eight",
           "2023": "twenty twenty-three", "2026": "twenty twenty-six"}
WIEK = {"W1": "chłopiec 6–16 lat (krótkie spodnie, kaszkiet)", "W2": "student 19–20 lat (za duża marynarka, okulary)",
        "W3": "młody inwestor 21–34 lata (garnitur, okulary w grubych oprawkach)",
        "W4": "dojrzały 37–62 lata (siwiejące skronie, szeroki krawat)",
        "W5": "starszy pan 65–96 lat (siwe włosy, krzaczaste brwi, sweter albo garnitur)"}

# Dekoracje: id → (sceneria, podejście, ruch od pierwszej klatki). Sceneria = rodzaj; trzy podejścia na rodzaj (Metoda 4).
MIEJSCA = {
    "sklep36": ("Omaha, dzieciństwo", "1 · ulica przed sklepem spożywczym dziadka w upale 1936, skrzynka po napojach",
                "upał drga nad jezdnią, osa krąży nad skrzynką"),
    "makler42": ("Omaha, dzieciństwo", "2 · biuro maklerskie 1942: kredowa tablica kursów, ława dla klientów",
                 "urzędnik na drabince ściera i dopisuje kursy"),
    "ganek": ("Omaha, dzieciństwo", "3 · ganek domu z huśtawką o zachodzie (hak i koniec C)",
              "huśtawka kołysze się, świetliki zapalają się w trawie"),
    "waszyngton": ("Waszyngton 1943–1951", "1 · ulica szeregowych domów o świcie, w tle kopuła Kapitolu",
                   "latarnie gasną jedna po drugiej, para bucha z kratki ściekowej"),
    "kuchnia44": ("Waszyngton 1943–1951", "2 · kuchnia przy lampie, stół z formularzem", "firanka faluje, zegar tyka"),
    "fryzjer": ("Waszyngton 1943–1951", "3 · zakład fryzjerski z flipperem przy oknie",
                "fryzjer strzyże klienta, lampki flippera mrugają"),
    "chicago50": ("Uczelnie", "1 · pokój rozmów w Chicago 1950: biurko, dwa krzesła, zegar", "wentylator sufitowy się kręci"),
    "columbia": ("Uczelnie", "2 · sala wykładowa Columbii: tablica, ławki amfiteatralne",
                 "kreda stuka o tablicę, studenci przewracają kartki"),
    "graham": ("Uczelnie", "3 · gabinet Grahama na Wall Street: biurko, regał, okno na ulicę",
               "za oknem przesuwa się ruch uliczny"),
    "geico51": ("GEICO", "1 · drzwi siedziby w zimową sobotę 1951, pusta ulica; za cięciem biuro na szóstym piętrze",
                "wiatr niesie gazetę po chodniku"),
    "geico96": ("GEICO", "2 · te same drzwi w słońcu 1996, otwarte na oścież", "flagi łopoczą nad wejściem"),
    "redakcja": ("GEICO i gazeta", "3 · redakcja i drukarnia gazety, 1973", "prasa drukarska chodzi, maszyny stukają"),
    "kurs": ("Omaha, początki", "1 · sala kursu przemawiania: mównica, rzędy krzeseł",
             "reflektor drga, słuchacz w pierwszym rzędzie ziewa"),
    "salon56": ("Omaha, początki", "2 · salon 1956, stół z kopertami wspólników", "lampa stojąca kołysze cieniem"),
    "biuro64": ("Omaha, początki", "3 · małe biuro 1952–1964: maszyna do pisania, szpara na listy w drzwiach",
                "wentylator na biurku obraca głowę"),
    "dom58": ("Dom przy Farnam Street", "1 · 1958, dzień: młode drzewo, rower na trawniku",
              "chmury płyną, huśtawka na gałęzi się kołysze"),
    "dom08": ("Dom przy Farnam Street", "2 · 2008, noc: skromny dom wśród wyrastających rezydencji",
              "w rezydencjach migają okna, przejeżdża limuzyna"),
    "dom26": ("Dom przy Farnam Street", "3 · 2026, zimowy zmierzch: śnieg na dachu, światło w oknie",
              "śnieg pada, z komina idzie dym"),
    "mlyn62": ("Młyn w New Bedford", "1 · fabryka z zewnątrz: ceglane hale, kominy, szyld nad bramą (1962, 1967 jesienią)",
               "dym z kominów, w oknach stukają krosna"),
    "zarzad64": ("Młyn w New Bedford", "2 · gabinet prezesa 1964: biurko, fotel, okno na halę z krosnami",
                 "wentylator mieli dym cygara, za szybą chodzą krosna"),
    "mlyn85": ("Młyn w New Bedford", "3 · pusta hala 1985: krosna pod płachtami, smugi światła",
               "kurz wiruje w smugach światła"),
    "ubezp67": ("Firmy Berkshire", "1 · biuro ubezpieczalni 1967 z wielką beczką na środku", "telefony dzwonią, wentylator"),
    "stolik": ("Firmy Berkshire", "2 · stolik w restauracji w Omaha wieczorem", "kelner przechodzi z tacą, świeca migocze"),
    "sees": ("Firmy Berkshire", "3 · fabryka czekoladek: taśma, polewarka", "taśma jedzie, polewarka leje czekoladę"),
    "meble": ("Pani B", "1 · hala sklepu meblowego, kanapy po horyzont", "klienci przysiadają na kanapach"),
    "ring": ("Pani B", "2 · ring zapaśniczy (wyobrażenie z listu z 1983)", "flesze błyskają, tłum faluje"),
    "ulica_meble": ("Pani B", "3 · ulica z dwoma sklepami naprzeciw siebie", "auta przejeżdżają, szyld się kołysze"),
    "biuro88": ("Gabinet w Omaha", "1 · 1988: biurko, ticker, skrzynka butelek", "taśma tickera się przesuwa"),
    "biuro06": ("Gabinet w Omaha", "2 · 2006: biurko z listami, za oknem zima", "pióro skrzypi, za oknem pada śnieg"),
    "biuro26": ("Gabinet w Omaha", "3 · 1.01.2026: pusty gabinet, konfetti za oknem", "konfetti sypie się za szybą"),
    "hala": ("Zgromadzenie akcjonariuszy", "1 · hala pełna ludzi, stół na scenie", "flesze błyskają, tłum faluje"),
    "hala24": ("Zgromadzenie akcjonariuszy", "2 · ta sama scena przy pustej sali, jedno puste krzesło",
               "reflektor powoli przesuwa się po stole"),
    "parkiet08": ("Krach 2008", "1 · parkiet giełdy, tablice na czerwono", "tablice migają na czerwono, papiery fruwają"),
    "drive": ("Krach 2008", "2 · okienko drive-thru o poranku (bez logo)", "kolejka aut posuwa się, para z kubków"),
    "scena": ("Teatr i zima", "1 · pusta scena teatru, reflektor, krzesło ze swetrem", "śnieg sypie się z rusztu sceny"),
    "zbocze": ("Teatr i zima", "2 · długie zbocze zimą (finał)", "wiatr niesie płatki śniegu"),
}


def U(k, kadr, m, kw="", ev=(), gag=None, akcja=False, pauza="u", sek=None, plus=0.0, zn="", opis="", od=None, pod=(),
      lacz=None, skok=False, w=None, powaga=False):
    return dict(k=k, kadr=kadr, m=m, kw=kw, ev=list(ev), gag=gag, akcja=akcja, pauza=pauza, sek=sek, plus=plus, zn=zn,
                opis=opis, od=od, pod=list(pod), lacz=lacz, skok=skok, w=w, powaga=powaga)


# ---------------------------------------------------------------- zapowiedź (6 s, 10 cięć 0,4 / 0,7, Wytyczne 1.26)
ZAP_ZRODLA = {  # skrót: (ujęcie, z którego jest, co widać) — żadne nie pochodzi z haka swojego wariantu
    "zap_mlyn": ("koniec_mlyna", "krosna stają, światła hali gasną rzędami"),
    "zap_dom": ("najbogatszy_b", "mały dom nocą, rezydencje wokół rosną w górę"),
    "zap_ganek": ("c_koniec", "siwy Warren i chłopiec stukają się butelkami na ganku"),
    "zap_pies": ("gazety", "pies goni rower z gazetami"),
    "zap_katapulta": ("harvard", "krzesło wystrzeliwuje studenta przez drzwi"),
    "zap_flipper": ("flipper", "kulka wylatuje z flippera, klient dostaje pianą"),
    "zap_beczka": ("float", "Warren biegnie z wiadrem monet od beczki"),
    "zap_grizzly": ("grizzly", "niedźwiedź ucieka z ringu przed wózkiem pani B"),
    "zap_czekoladki": ("sees", "czekoladki znikają z taśmy"),
    "zap_parkiet": ("kryzys", "maklerzy tratują się, papiery fruwają"),
    "zap_most": ("graham", "malutka ciężarówka na ogromnym moście"),
    "zap_dluto": ("list", "dłuto zeskrobuje brzeg monety, iskry"),
    "zap_hak": ("przejecie", "hak ściąga prezesa ze sceny"),
    "zap_kula": ("kula", "śnieżka toczy się w dół i rośnie"),
}
ZAP_DL = [0.7, 0.4, 0.7, 0.4, 0.7, 0.4, 0.7, 0.4, 0.7, 1.0]


def zapowiedz(klucze, kw):
    out = []
    for i, (k, dl) in enumerate(zip(klucze, ZAP_DL)):
        zr, co = ZAP_ZRODLA[k]
        ost = i == len(klucze) - 1
        out.append(U(k, "PP", "zapowiedz", kw if i == 0 else "", sek=dl, zn="ZAPOWIEDŹ" if i == 0 else "",
                     opis=f"skrót ujęcia „{zr}”: {co}; uderzenie na cięciu" + ("; przyciemnienie na kurtynę" if ost else "")
                     + (" · pierwsza klatka = obraz, który obiecuje tytuł · lektor od 0,2 s, kwestia biegnie przez "
                        "całą zapowiedź" if i == 0 else "")))
    return out


def kurtyna(kw):
    return U("tytul", "TYT", "kurtyna", kw, pauza="h", plus=0.6, zn="KURTYNA STARTU",
             opis="kurtyna rozsuwa się na tytuł teatru (ok. 3 s); za nią stoi już gotowa dekoracja haka, bohater w ruchu")


# ---------------------------------------------------------------- wspólna pula (akty I–IV)
POOL = {u["k"]: u for u in [
    # AKT I · Chłopiec, który liczył (1936–1950)
    U("cola", "PP", "sklep36", "At six, Warren Buffett was already in business: he bought Coca-Cola by the six-pack and sold it "
      "one bottle at a time.",
      [("At six", "chłopiec wybiega z drzwi sklepu dziadka z sześciopakiem butelek (bez etykiet, czerwone kapsle)"),
       ("in business", "stawia skrzynkę na chodniku, butelki dzwonią"),
       ("six-pack", "pierwszy przechodzień sięga po butelkę"),
       ("one bottle", "moneta wpada do słoika — brzdęk")],
      gag="chłopiec dopisuje w zeszycie „+5¢” i podkreśla dwa razy", w="W1", pod=["Warren Buffett"], plus=0.8,
      lacz="data „Omaha, 1936” zjeżdża na nitce", opis="ulica przed sklepem dziadka w upale"),
    U("akcje", "PŚ", "makler42", "At eleven, he bought his first stock: three shares. Almost at once, the price fell.",
      [("eleven", "chłopiec wysypuje słoik monet na ladę maklera"),
       ("first stock", "makler przelicza monety palcem"),
       ("three shares", "trzy papierowe akcje zjeżdżają mu na nitce do rąk"),
       ("fell", "urzędnik ściera kurs na tablicy i pisze niżej — akcje opadają chłopcu na nos")],
      gag="siostra w ławie stuka palcem w tablicę i kręci głową", w="W1",
      lacz="słoik monet przechodzi przez cięcie (z ulicy na ladę maklera); data „1942”", opis="biuro maklerskie"),
    U("akcje2", "Z", "makler42", "He sold the moment he was slightly ahead, and the stock shot up without him. Lesson learned: "
      "patience.",
      [("sold", "chłopiec oddaje akcje i zgarnia monety do słoika"),
       ("slightly ahead", "pokazuje makler'owi jedną monetę zysku"),
       ("shot up", "kurs na tablicy pnie się w górę, urzędnik nie nadąża z kredą"),
       ("patience", "chłopiec zapisuje w zeszycie „BE PATIENT”")],
      gag="drabinka urzędnika przechyla się i urzędnik zjeżdża po tablicy jak po zjeżdżalni", akcja=True, w="W1", plus=0.6,
      opis="ten sam kąt bliżej: chłopiec przy ladzie"),
    U("gazety", "PO", "waszyngton", "When his father was elected to Congress, the family moved to Washington, and he started "
      "delivering newspapers before dawn.",
      [("father", "ojciec w kapeluszu macha z okna pociągu"),
       ("Congress", "na nitce zjeżdża kopuła Kapitolu"),
       ("Washington", "zawieszka „Washington, 1943”"),
       ("delivering newspapers", "chłopiec na rowerze wypada zza rogu i rzuca gazety na ganki"),
       ("dawn", "zza dachów wschodzi słońce na nitce")],
      gag="pies wyskakuje zza płotu i goni rower przez cały kadr", akcja=True, w="W1", plus=0.6,
      lacz="data „Washington, 1943”; pociąg, a potem rower wjeżdżają z lewej", opis="ulica szeregowych domów o świcie"),
    U("podatki", "PŚ", "kuchnia44", "At fourteen, he filed his first tax return, and wrote off his bicycle as a business expense.",
      [("fourteen", "chłopiec siada przy kuchennym stole nad formularzem"),
       ("tax return", "pisze, język na brodzie"),
       ("bicycle", "rower wjeżdża przez drzwi kuchni i staje kołem na formularzu"),
       ("business expense", "pieczątka wbija w formularz „BICYCLE $35”")],
      gag="mama przy kuchni unosi brwi, rower dzwoni dzwonkiem", w="W1", plus=0.6,
      lacz="rower z ulicy wjeżdża drzwiami do kuchni (wejście przez drzwi, kierunek z lewej); data „1944”",
      opis="kuchnia przy lampie wieczorem"),
    U("flipper", "PŚ", "fryzjer", "As a teenager, he and a friend bought a twenty-five-dollar pinball machine and put it in a "
      "barbershop.",
      [("teenager", "dwaj chłopcy pchają przez drzwi wózek"),
       ("twenty-five-dollar", "na szybie flippera tabliczka „$25”"),
       ("pinball machine", "na wózku flipper, lampki zapalają się"),
       ("barbershop", "klienci odwracają się od luster, kulka strzela")],
      gag="kulka wylatuje z flippera i ląduje w misce z pianą — klient na fotelu dostaje pianą w twarz", akcja=True,
      w="W1", plus=0.6, lacz="dzwonek roweru przechodzi w dzwonek drzwi zakładu (dźwięk); chłopcy wchodzą drzwiami",
      opis="zakład fryzjerski z flipperem przy oknie"),
    U("harvard", "PŚ", "chicago50", "At nineteen, he applied to Harvard Business School. The interview in Chicago took ten "
      "minutes. Rejected.",
      [("nineteen", "student w za dużym garniturze siada naprzeciw rekrutera"),
       ("Harvard", "rekruter otwiera teczkę"),
       ("ten minutes", "wskazówka zegara przeskakuje, rekruter zamyka teczkę"),
       ("Rejected", "krzesło wystrzeliwuje studenta przez drzwi, w locie pieczątka „REJECTED”")],
      gag="ląduje na korytarzu na stosie teczek innych kandydatów", akcja=True, w="W2", plus=0.6,
      lacz="data „Chicago, 1950”; przemiana chłopiec → student na skoku daty", zn="ZWROT · odrzucony",
      opis="pokój rozmów w Chicago"),
    U("columbia", "PP", "columbia", "Then he learned that the author of his favorite book, Benjamin Graham, was teaching at "
      "Columbia. He got in.",
      [("learned", "student pod drzwiami sali wykładowej przykłada ucho do drzwi"),
       ("favorite book", "z kieszeni wystaje mu zaczytana książka"),
       ("Benjamin Graham", "CIĘCIE: Graham przy tablicy odwraca się do sali; podpis „Benjamin Graham”"),
       ("got in", "drzwi wahadłowe — student wpada do sali i siada w pierwszej ławce")],
      gag="podnosi rękę, zanim Graham skończy pytanie", w="W2", pod=["Benjamin Graham"], plus=0.4,
      od="przez okienko w drzwiach sali widać, jak kreda stuka o tablicę",
      lacz="kierunek: w Chicago wylatuje drzwiami w prawo, tu wchodzi w kadr z lewej", zn="ZWROT · nauczyciel",
      opis="korytarz pod drzwiami sali, potem sala wykładowa"),
    # AKT II · Uczeń Grahama (1950–1964)
    U("graham", "PŚ", "columbia", "Graham's idea was simple: buy a dollar for forty cents, and leave yourself a margin of "
      "safety.",
      [("idea", "Graham stuka kredą w tablicę"),
       ("dollar", "przypina do tablicy banknot dolarowy"),
       ("forty cents", "obok kładzie monety i rysuje kredą znak „=”"),
       ("margin of safety", "rysunek mostu na tablicy ożywa: ogromny most, po nim jedzie malutka ciężarówka")],
      gag="ciężarówka trąbi, most nawet nie drgnie", w="W2", plus=0.5, opis="ta sama sala, bliżej tablicy"),
    U("geico_drzwi", "PP", "geico51", "One Saturday in 1951, he took a train to Washington to visit an insurance company Graham "
      "chaired. The door was locked.",
      [("Saturday", "pusta ulica, wiatr niesie gazetę"),
       ("train", "w tle na nitce przejeżdża z lewej malutki pociąg z pióropuszem pary"),
       ("insurance company", "student staje pod szyldem „GEICO”"),
       ("locked", "szarpie klamkę — drzwi ani drgną")],
      gag="na sznurku zjeżdża mu przed nos kartka „CLOSED”", w="W2", plus=0.8,
      lacz="data „Washington, 1951”; pociąg wjeżdża z lewej, w tę stronę, w którą student szedł",
      zn="ZWROT · zamknięte drzwi", opis="drzwi siedziby w zimową sobotę"),
    U("wozny", "PŚ", "geico51", "He pounded until a janitor let him in, and the one executive working that day talked with him "
      "for four hours.",
      [("pounded", "pięść wali w drzwi, szyld nad drzwiami podskakuje"),
       ("janitor", "woźny z miotłą uchyla drzwi i mruży oczy"),
       ("executive", "szóste piętro: mężczyzna przy biurku podnosi głowę znad papierów"),
       ("four hours", "zegar ścienny pędzi, za oknem zapada zmrok")],
      gag="woźny w drzwiach zasypia na stojąco, wsparty o miotłę", akcja=True, w="W2", plus=0.4,
      zn="ZWROT · cztery godziny", opis="drzwi, potem biuro na szóstym piętrze"),
    U("za_darmo", "PŚ", "graham", "After graduating, he offered to work for Graham for free. Graham said no. Buffett joked that "
      "he'd been overvalued.",
      [("graduating", "student w birecie wchodzi do gabinetu"),
       ("for free", "kładzie na biurku Grahama kartkę „$0”"),
       ("said no", "Graham odsuwa kartkę jednym palcem"),
       ("overvalued", "pieczątka „OVERVALUED” ląduje studentowi na czole")],
      gag="student zezuje na pieczątkę na własnym czole", w="W2", plus=0.8,
      lacz="wejście przez drzwi: wychodzi z biura GEICO w prawo, wchodzi drzwiami gabinetu z lewej; data „New York, 1951”",
      zn="ZWROT · odmowa", opis="gabinet Grahama na Wall Street"),
    U("carnegie", "PP", "kurs", "Back home in Omaha, he was so terrified of public speaking that he paid a hundred dollars for "
      "a course.",
      [("Omaha", "zawieszka „Omaha, 1952”"),
       ("terrified", "przy mównicy kolana mu stukają, kartka w dłoni drży"),
       ("hundred dollars", "banknot „$100” zjeżdża na mównicę na nitce")],
      gag="kartka z przemówieniem wyfruwa mu z rąk jak ptak, robi kółko nad salą i siada słuchaczowi na głowie", w="W3",
      plus=1.1,
      lacz="data „Omaha, 1952”; przemiana student → młody inwestor na skoku daty", zn="ZWROT · strach przed mówieniem",
      opis="sala kursu przemawiania"),
    U("dyplom", "Z", "biuro64", "It became the only diploma on his office wall.",
      [("only diploma", "dyplom kursu wbija się gwoździem w ścianę biura"),
       ("office wall", "Warren prostuje ramę i chowa dyplomy uczelni do szuflady")],
      gag="szuflada się nie domyka, Warren dopycha ją kolanem", w="W3", plus=0.6,
      lacz="kartka, która wyfrunęła na kursie, przelatuje przez cięcie i wpada w ramkę na ścianie biura (przedmiot)",
      opis="ściana małego biura w Omaha"),
    U("spolka", "PŚ", "salon56", "In 1956, he opened an investment partnership with family and friends. He put in a hundred "
      "dollars himself.",
      [("1956", "zawieszka „1956” zjeżdża nad stół"),
       ("partnership", "przy stole siedmioro wspólników kładzie koperty na stos"),
       ("family and friends", "siostra, ciotka i teść wyciągają koperty z kieszeni"),
       ("hundred dollars", "Warren kładzie na szczycie stosu jeden banknot „$100”")],
      gag="banknot zsuwa się ze stosu, Warren przyklepuje go dłonią", w="W3", plus=0.6,
      lacz="data „1956”; Warren wchodzi do salonu drzwiami z lewej (wejście przez drzwi)", zn="ZWROT · własna spółka",
      opis="salon, stół z kopertami"),
    U("dom", "PO", "dom58", "In 1958, he bought a house in Omaha for thirty-one thousand five hundred dollars, and "
      "never moved out.",
      [("1958", "auto z kartonami podjeżdża pod dom"),
       ("house", "rodzina wnosi kartony"),
       ("thirty-one thousand five hundred", "tabliczka „$31,500” wbija się w trawnik"),
       ("never moved out", "drzewo przed domem rośnie, pory roku przelatują: liście, śnieg, liście")],
      gag="Warren liczy coś na serwetce, żona zabiera mu serwetkę i podaje klucze (dom 1/3)", w="W3", plus=0.4,
      lacz="data „1958”; auto wjeżdża z lewej", zn="ZWROT · dom", opis="dom przy Farnam Street, dzień"),
    U("berkshire", "PO", "mlyn62", "In 1962, he started buying a cheap stock: a struggling textile mill in Massachusetts called "
      "Berkshire Hathaway.",
      [("1962", "Warren z teczką staje przed bramą fabryki"),
       ("cheap stock", "liczy na palcach, kiwa głową"),
       ("textile mill", "w oknach stukają krosna, z kominów idzie dym"),
       ("Berkshire Hathaway", "nad bramą szyld „BERKSHIRE HATHAWAY” przekrzywia się")],
      gag="z szyldu odpada śruba i stuka go w kapelusz", w="W3", plus=0.6,
      lacz="data „New Bedford, 1962”; Warren wychodzi z domu w prawo, tu wchodzi w kadr z lewej", zn="ZWROT · młyn",
      opis="fabryka z zewnątrz"),
    U("niedopalek", "Z", "mlyn62", "He called stocks like that cigar butts: one last free puff, and then you throw them away.",
      [("cigar butts", "Warren podnosi z chodnika niedopałek cygara"),
       ("free puff", "zaciąga się i zanosi kaszlem"),
       ("throw them away", "rzuca niedopałek — ten wpada prosto w komin fabryki")],
      gag="komin bucha czarnym kłębem i kaszle razem z nim", w="W3", plus=0.4, opis="brama fabryki z bliska"),
    U("stanton", "PŚ", "zarzad64", "In 1964, the mill's boss asked what he'd sell his shares for. Eleven and a half, "
      "Buffett said. Fine, we have a deal.",
      [("1964", "prezes w kłębach cygara za biurkiem"),
       ("mill's boss", "podpis „Seabury Stanton”"),
       ("what he'd sell", "prezes wskazuje cygarem na Warrena"),
       ("Eleven and a half", "tabliczka „$11.50” staje na biurku"),
       ("Fine", "prezes odkłada cygaro i podnosi się zza biurka"),
       ("deal", "uścisk dłoni nad biurkiem (inscenizacja umowy) — prezes miażdży Warrenowi palce")],
      gag="Warren rozprostowuje zmiażdżone palce jak wachlarz", w="W3", pod=["Seabury Stanton"], plus=0.4,
      lacz="dym z komina przechodzi w dym cygara prezesa (przedmiot); data „1964”", opis="gabinet prezesa"),
    U("list", "Z", "biuro64", "Then the written offer arrived: eleven and three-eighths. He had chiseled Buffett for an eighth "
      "of a dollar.",
      [("written offer", "koperta wpada przez szparę w drzwiach biura w Omaha"),
       ("three-eighths", "w liście cena „$11 3/8”"),
       ("chiseled", "CIĘCIE: w gabinecie w New Bedford dłuto prezesa odcina klinik z monety — iskry; prezes chowa klinik "
        "do kieszeni")],
      gag="w Omaha Warren wyjmuje z koperty monetę z wyciętą ósemką i patrzy przez wycięcie jak przez lunetę", akcja=True,
      w="W3", plus=0.4,
      lacz="kierunek: koperta wylatuje z gabinetu prezesa w prawo i wpada przez szparę z lewej", zn="ZWROT · list",
      opis="biuro w Omaha, drzwi ze szparą na listy"),
    U("przejecie", "PP", "biuro64", "It made Buffett mad. He bought more shares, took control of the company, and fired the "
      "boss.",
      [("Buffett mad", "Warren gniecie list w kulkę, para bucha mu z uszu"),
       ("more shares", "akcje sypią się z sufitu na biurko"),
       ("took control", "gabinet w New Bedford: Warren obraca się w fotelu prezesa"),
       ("fired", "hak zza kulis łapie prezesa za kołnierz i ściąga go ze sceny")],
      gag="z kieszeni prezesa wypada zeskrobany klinik monety i toczy się pod nogi Warrena", akcja=True, w="W3", plus=0.5,
      opis="biuro w Omaha, potem gabinet prezesa"),
    U("m200", "PŚ", "zarzad64", "Decades later, he called it his two-hundred-billion-dollar mistake. What kept the sinking "
      "mill from dragging him under?",
      [("Decades later", "na nitce zjeżdża kalendarz i zrzuca kartki"),
       ("two-hundred-billion-dollar", "tabliczka „$200,000,000,000” zjeżdża i spłaszcza mu kapelusz"),
       ("sinking mill", "za szybą hala przechyla się jak tonący statek"),
       ("dragging him under", "Warren łapie się biurka, fotel zjeżdża z nim w dół o piętro")],
      pauza="a", w="W3", lacz="fotel prezesa przechodzi przez cięcie: przejęcie kończy się w gabinecie w New Bedford, tu "
      "Warren siedzi w tym fotelu (przedmiot)", zn="PĘTLA 2 · dlaczego młyn go nie zatopił?",
      opis="gabinet prezesa; Warren w fotelu"),
    # AKT III · Maszyna z młyna (1965–1989)
    U("mlyn_traci", "PO", "mlyn62", "Because in 1967, he took cash out of the losing mill and bought an insurance company in "
      "Omaha.",
      [("Because", "jesień: liście lecą na bramę fabryki"),
       ("1967", "zawieszka „1967”"),
       ("losing mill", "z dziury w murze sypią się monety"),
       ("insurance company", "Warren wynosi z bramy worek monet i niesie go do budynku z szyldem „INSURANCE”")],
      gag="worek przecieka — za Warrenem ścieżka monet, gołębie je dziobią", w="W4", skok=True, plus=0.4,
      lacz="data „1967”; przemiana młody → dojrzały za bramą fabryki", opis="fabryka z zewnątrz jesienią"),
    U("float", "PŚ", "ubezp67", "Insurance came with float: customers pay today, claims come years later, and the money in "
      "between can be invested.",
      [("Insurance", "Warren stawia worek obok wielkiej beczki"),
       ("customers pay", "klienci wrzucają monety do beczki"),
       ("years later", "kalendarz na nitce zrzuca kartki"),
       ("invested", "Warren czerpie z beczki wiadro i biegnie z nim za kulisy")],
      gag="beczka sama się dopełnia, zanim Warren wróci z pustym wiadrem", w="W4", plus=0.4,
      lacz="worek monet przechodzi przez cięcie: Warren wchodzi drzwiami z workiem", zn="ZWROT · pieniądze z beczki",
      opis="biuro ubezpieczalni z beczką"),
    U("munger", "PŚ", "stolik", "His friend Charlie Munger pushed him to stop hunting for cigar butts, and buy wonderful "
      "businesses at fair prices.",
      [("Charlie Munger", "Munger siada naprzeciw; podpis „Charlie Munger”"),
       ("cigar butts", "wyjmuje Warrenowi niedopałek z ust i gasi w popielniczce"),
       ("wonderful businesses", "otwiera przed nim pudełko czekoladek")],
      gag="Warren sięga po kolejny niedopałek, Munger podnosi tabliczkę „NO.”", w="W4", pod=["Charlie Munger"],
      plus=1.2, lacz="wiadro z beczki przechodzi w kubełek z lodem przy stoliku (przedmiot); wejście przez drzwi restauracji",
      zn="ZWROT · Munger", opis="stolik w restauracji w Omaha wieczorem"),
    U("sees", "PŚ", "sees", "In 1972, he paid twenty-five million dollars for a candy company, See's, and the chocolate kept "
      "paying him back for decades.",
      [("1972", "taśma z czekoladkami rusza"),
       ("twenty-five million", "nad taśmą tabliczka „$25,000,000”"),
       ("candy company", "polewarka leje czekoladę"),
       ("paying him back", "pudełka czekoladek brzęczą jak skarbonki i spadają mu w ramiona")],
      gag="Warren pakuje czekoladki — co trzecia znika mu w ustach", w="W4", plus=0.4,
      lacz="pudełko czekoladek z restauracji przechodzi przez cięcie (przedmiot); data „1972”", opis="fabryka czekoladek"),
    U("post", "PP", "redakcja", "In 1973, he bought a big stake in the Washington Post, the very paper he'd once delivered on "
      "his bike.",
      [("1973", "prasa drukarska rusza, gazety spadają na stos"),
       ("big stake", "Warren wchodzi między maszyny z teczką pod pachą"),
       ("Washington Post", "Warren podnosi gazetę ze stosu"),
       ("delivered", "przez redakcję przejeżdża chłopiec z 1943 na rowerze z torbą gazet"),
       ("bike", "dzwonek roweru, redaktorzy podnoszą głowy")],
      gag="za rowerem biegnie ten sam pies, już siwy", akcja=True, w="W4", plus=0.4,
      lacz="data „Washington, 1973”; gazeta z prasy wpada w kadr z lewej", opis="redakcja i drukarnia gazety"),
    U("pani_b", "PP", "meble", "In 1983, he bought most of a huge furniture store from Rose Blumkin, an eighty-nine-year-old "
      "immigrant, on a handshake.",
      [("1983", "hala z kanapami po horyzont"),
       ("bought most", "Warren wchodzi między kanapy"),
       ("furniture store", "klienci przysiadają na kanapach, sprzedawca macha metką"),
       ("Rose Blumkin", "pani B wjeżdża na wózku elektrycznym; podpis „Rose Blumkin, »Mrs. B«”"),
       ("immigrant", "na oparciu wózka kołysze się stara walizka podróżna"),
       ("handshake", "uścisk dłoni — tym razem to ona miażdży mu palce")],
      gag="Warren rozprostowuje palce jak wachlarz, drugi raz w życiu", w="W4", pod=["Rose Blumkin"], plus=0.4,
      lacz="data „Omaha, 1983”; wózek pani B wjeżdża z lewej", zn="ZWROT · pani B", opis="hala sklepu meblowego"),
    U("grizzly", "PO", "ring", "He wrote that he'd rather wrestle grizzlies than compete with Mrs. B.",
      [("wrote", "ring: Warren w trykocie, gong"),
       ("wrestle grizzlies", "naprzeciw niego staje niedźwiedź"),
       ("Mrs. B", "do ringu wjeżdża pani B na wózku — niedźwiedź ucieka przez liny")],
      gag="sędzia unosi rękę pani B", akcja=True, w="W4", plus=0.6,
      lacz="kierunek: wózek pani B wyjeżdża ze sklepu w prawo i wjeżdża na ring z lewej", opis="ring — wyobrażenie z listu"),
    U("naprzeciwko", "PO", "ulica_meble", "At ninety-five, Mrs. B fell out with her family, quit, and opened a rival store "
      "across the street. He bought that one too.",
      [("ninety-five", "pani B na wózku przed sklepem"),
       ("fell out", "wnukowie wychodzą za nią, wymachują rękami"),
       ("quit", "pani B trzaska drzwiami"),
       ("rival store", "po drugiej stronie ulicy wyrasta szyld „MRS. B'S”"),
       ("bought that one", "Warren przechodzi przez ulicę z książeczką czekową, szyld się przekręca")],
      gag="pani B przejeżdża mu wózkiem po stopie", akcja=True, w="W4", plus=0.4,
      lacz="data „1989”; wózek pani B wjeżdża z lewej przed jej sklep", opis="ulica z dwoma sklepami"),
    U("koniec_mlyna", "PO", "mlyn85", "In 1985, twenty years after the takeover, he finally shut down the mills.",
      [("1985", "zawieszka „1985”, pusta hala"),
       ("twenty years", "kalendarz zrzuca kartki"),
       ("shut down", "krosna stają, światła gasną rzędami")],
      gag="ostatnie krosno stęka i zamiera z nitką w zębach", w="W4", plus=0.4,
      lacz="data „1985” zjeżdża na nitce", opis="pusta hala młyna"),
    U("cola88", "PŚ", "biuro88", "In 1988, he started buying Coca-Cola stock, the same drink he'd sold as a boy of six.",
      [("1988", "na biurko wjeżdża skrzynka butelek z czerwonymi kapslami"),
       ("Coca-Cola", "ticker wyrzuca taśmę z kursem"),
       ("sold", "w drzwiach staje chłopiec z 1936 z sześciopakiem"),
       ("boy of six", "chłopiec podaje mu butelkę przez biurko")],
      gag="obaj otwierają butelki jednym ruchem i stukają się (cola 2/3)", w="W4", plus=0.4,
      lacz="data „1988”; chłopiec wchodzi drzwiami (wywołanie z aktu I)", zn="PĘTLA 3 · cola wraca",
      opis="gabinet w Omaha"),
    U("cwierc", "Z", "biuro88", "He drank about five Cokes a day, and liked to say he was one-quarter Coca-Cola.",
      [("drank", "Warren otwiera butelkę"),
       ("five Cokes", "pięć butelek staje rzędem na biurku"),
       ("liked to say", "Warren unosi butelkę jak do toastu"),
       ("one-quarter", "jego sylwetka napełnia się czerwonym płynem do ćwierci, jak termometr")],
      gag="z ucha ulatuje mu bąbelek i pęka", w="W4", plus=0.4, opis="Warren przy biurku z bliska"),
    # AKT IV · Wyrocznia (1996–2026)
    U("geico96", "PP", "geico96", "In 1996, Berkshire took over all of GEICO, forty-five years after a janitor let a student in "
      "on a Saturday.",
      [("1996", "te same drzwi w słońcu, otwarte na oścież"),
       ("GEICO", "siwy Warren wchodzi pod szyldem „GEICO”"),
       ("janitor", "ten sam woźny, siwy, rozwija przed nim czerwony dywan")],
      gag="woźny salutuje miotłą", w="W5", plus=0.4,
      lacz="data „1996”; przemiana dojrzały → starszy pan za drzwiami", zn="PĘTLA 4 · drzwi wracają",
      opis="te same drzwi co w 1951, inne światło"),
    U("oracle", "PO", "hala", "By then they called him the Oracle of Omaha, and every spring thousands flew in to hear him answer "
      "questions for hours.",
      [("Oracle of Omaha", "na nitce zjeżdża tabliczka „ORACLE OF OMAHA”"),
       ("thousands", "hala zapełnia się falami głów"),
       ("answer questions", "Warren mówi, a Munger obok podnosi tabliczkę „NOTHING TO ADD.” (Munger 2/3)"),
       ("hours", "zegar nad sceną pędzi")],
      gag="Warren otwiera kolejną colę, kapsel trafia Mungera w okulary", w="W5", plus=0.4,
      lacz="czerwony dywan z GEICO przechodzi w czerwony chodnik na scenę (przedmiot); data „1990s”",
      opis="hala zgromadzenia, stół na scenie"),
    U("sniadanie", "PŚ", "drive", "Every morning, the stock market picked his breakfast: two sixty-one on a bad day, three "
      "seventeen on a good one.",
      [("Every morning", "stary sedan podjeżdża pod okienko drive-thru"),
       ("stock market", "na desce rozdzielczej strzałka wykresu"),
       ("two sixty-one", "strzałka w dół — Warren odlicza monety: „$2.61”"),
       ("three seventeen", "strzałka w górę — dokłada monetę: „$3.17”")],
      gag="kanapka za $3.17 jest dwa razy wyższa, Warren mruga", w="W5", plus=0.6,
      lacz="kierunek: sedan wjeżdża z lewej", opis="okienko drive-thru o poranku, bez logo"),
    U("kryzys", "PO", "parkiet08", "In the fall of 2008, banks were collapsing and everyone was selling. He went shopping.",
      [("fall", "zawieszka „Wall Street, 2008”"),
       ("collapsing", "kolumny banku pękają, fasada się chwieje"),
       ("selling", "maklerzy tratują się, papiery fruwają"),
       ("shopping", "siwy Warren z wózkiem sklepowym wjeżdża pod prąd tłumu")],
      gag="makler wskakuje mu do wózka", akcja=True, w="W5", plus=0.4,
      lacz="data „Wall Street, 2008”; wózek sklepowy wjeżdża z lewej pod prąd tłumu", zn="ZWROT · krach",
      opis="parkiet giełdy, tablice na czerwono"),
    U("buy", "Z", "parkiet08", "He put billions into Goldman Sachs and General Electric, and wrote in the New York Times: Buy "
      "American. I am.",
      [("billions", "do wózka spadają z nitek dwa wieżowce"),
       ("General Electric", "wózek się ugina, Warren poprawia okulary"),
       ("New York Times", "gazeta rozkłada się przed kamerą"),
       ("Buy American", "nagłówek „BUY AMERICAN. I AM.”")],
      w="W5", opis="Warren z wózkiem z bliska"),
    U("najbogatszy", "PO", "dom08", "Forbes had ranked him the richest man in the world that year. He still lived in the house "
      "he'd bought in 1958.",
      [("Forbes", "magazyn z jego twarzą spada na wycieraczkę małego domu"),
       ("richest", "rezydencje wokół rosną w górę jak na drożdżach"),
       ("still lived", "w oknie Warren w swetrze ogląda telewizję"),
       ("1958", "tabliczka „$31,500” wychyla się z trawnika (dom 2/3)")],
      gag="w rezydencji obok strzelają fajerwerki, a w jego oknie gaśnie światło", w="W5", plus=0.6,
      lacz="kierunek: wózek wyjeżdża w prawo, sedan wjeżdża pod dom z lewej; noc", zn="ZWROT · najbogatszy",
      opis="dom nocą wśród rezydencji"),
    U("rozdaje", "PŚ", "biuro06", "In 2006, he pledged most of his fortune to charity, and later promised to give away more than "
      "ninety-nine percent.",
      [("2006", "Warren siada przy biurku z listem"),
       ("pledged", "podpisuje list wiecznym piórem"),
       ("charity", "stosy akcji odjeżdżają z magazynu na wózkach"),
       ("ninety-nine percent", "zostaje jeden malutki stosik")],
      gag="z ostatniego stosika wyjmuje butelkę coli i chowa ją do szuflady (cola 3/3)", w="W5", plus=0.4,
      lacz="data „2006”", zn="ZWROT · oddaje", opis="gabinet w Omaha, za oknem zima"),
    U("krzeslo", "PŚ", "hala24", "In 2023, Charlie Munger died, weeks before turning one hundred. Buffett called him the "
      "architect of Berkshire.",
      [("2023", "na scenie przy stole puste krzesło"),
       ("Charlie Munger", "reflektor zatrzymuje się na krześle"),
       ("one hundred", "na krześle leży odwrócona tabliczka „NO.” (Munger 3/3, bez żartu)"),
       ("architect", "Warren kładzie dłoń na oparciu krzesła")],
      powaga=True, w="W5", lacz="data „2023”", opis="ta sama scena zgromadzenia, pusta sala"),
    U("przekazanie", "PŚ", "biuro26", "On New Year's Day 2026, at ninety-five, he stepped down as CEO and handed the keys to "
      "Greg Abel.",
      [("New Year's Day", "za oknem gabinetu sypie się konfetti"),
       ("ninety-five", "Warren wstaje zza biurka"),
       ("stepped down", "zdejmuje z kołka płaszcz"),
       ("Greg Abel", "podaje klucze następcy; podpis „Greg Abel”")],
      gag="zabiera z biurka tylko butelkę coli i jedną czekoladkę", w="W5", pod=["Greg Abel"], plus=0.4,
      lacz="data „1.01.2026”", opis="gabinet w Omaha, ten sam co w 1988"),
    U("smierc", "PP", "scena", "Warren Buffett died on December first, 2026, at ninety-six.",
      [("died", "reflektor nad pustym krzesłem z jego swetrem przygasa do połowy"),
       ("ninety-six", "z rusztu sceny zaczyna sypać śnieg")],
      powaga=True, lacz="bez daty: pusta scena teatru, na krześle sweter i butelka coli", zn="PĘTLA 5 · koniec życia",
      opis="pusta scena teatru"),
    U("kula", "PO", "zbocze", "He once said: life is like a snowball. The important thing is finding wet snow and a really long "
      "hill.",
      [("snowball", "na szczycie zbocza chłopiec z 1936 lepi śnieżkę"),
       ("important", "chucha w rękawiczki"),
       ("wet snow", "śnieżka klei się i rośnie mu w rękach"),
       ("really long hill", "śnieżka toczy się w dół, rośnie i mija w tle dekoracje z całego filmu")],
      w="W1", lacz="śnieg z rusztu sceny przechodzi w śnieg na zboczu (przedmiot)", opis="długie zbocze zimą"),
]}

# odmiany ujęć puli dla wariantów, w których hak już coś opowiedział
ODMIANY = {
    "dom_b": dict(POOL["dom"], k="dom_b", kw="In 1958, he bought that five-bedroom house in Omaha. You already know the price.",
                  ev=[("1958", "auto z kartonami podjeżdża pod dom"), ("five-bedroom house", "rodzina wnosi kartony"),
                      ("Omaha", "huśtawka na gałęzi się kołysze"),
                      ("price", "tabliczka „$31,500” wbija się w trawnik — ta sama co w haku")]),
    "najbogatszy_b": dict(POOL["najbogatszy"], k="najbogatszy_b",
                          kw="In 2008, the year he went shopping in the crash, Forbes ranked him the richest man in the world. "
                             "He stayed put.",
                          ev=[("2008", "mały dom nocą, w oknie niebieskie światło telewizora"),
                              ("crash", "w oknie przelatuje odbicie czerwonych tablic z giełdy"),
                              ("went shopping", "przed dom zajeżdża sedan z wózkiem sklepowym na dachu"),
                              ("Forbes", "magazyn z jego twarzą spada na wycieraczkę"),
                              ("richest", "rezydencje wokół rosną w górę jak na drożdżach"),
                              ("stayed put", "Warren w swetrze zabiera magazyn i zamyka drzwi")],
                          lacz="data „2008”; noc, ten sam dom co w haku"),
    "rozdaje_b": dict(POOL["rozdaje"], k="rozdaje_b",
                      kw="In 2006, he pledged most of his fortune to charity. His reason: more than one percent wouldn't make "
                         "his family any happier.",
                      ev=[("2006", "Warren siada przy biurku z listem"),
                          ("pledged", "podpisuje list wiecznym piórem"),
                          ("charity", "stosy akcji odjeżdżają z magazynu na wózkach"),
                          ("one percent", "zostaje jeden malutki stosik"),
                          ("family", "na biurku ramka ze zdjęciem rodziny, wszyscy się uśmiechają")],
                      zn="ZWROT · odpowiedź na »Why?« z haka"),
    "wozny_c": dict(POOL["wozny"], k="wozny_c",
                    kw="That locked door in 1951? A janitor let him in, and an executive talked with him for four hours.",
                    ev=[("locked door", "pięść wali w drzwi, szyld podskakuje"),
                        ("janitor", "woźny z miotłą uchyla drzwi i mruży oczy"),
                        ("executive", "szóste piętro: mężczyzna przy biurku podnosi głowę znad papierów"),
                        ("four hours", "zegar ścienny pędzi, za oknem zapada zmrok")],
                    lacz="data „Washington, 1951”; te same drzwi co w haku, pociąg wjeżdża z lewej"),
    "akcje_c": dict(POOL["akcje"], pod=["Warren Buffett"],
                    lacz="data „Omaha, 1942”; chłopiec z ganku wchodzi drzwiami biura ze słoikiem monet"),
    "cola_a": dict(POOL["cola"], k="cola_a", lacz="moneta z dziedzińca młyna toczy się przez cięcie i wpada do słoika "
                   "chłopca — brzdęk (przedmiot); data „Omaha, 1936”"),
    "podatki_c": dict(POOL["podatki"], k="podatki_c", lacz="data „Washington, 1944”; rower gazeciarza z haka wjeżdża drzwiami "
                      "do kuchni z lewej (przedmiot, wejście przez drzwi)"),
    "post_c": U("post_c", "PO", "redakcja", "In 1973, the paperboy came back to the Washington Post, this time with a checkbook.",
                [("1973", "prasa drukarska rusza, gazety spadają na stos"),
                 ("paperboy", "przez redakcję przejeżdża chłopiec z 1943 na rowerze z torbą gazet"),
                 ("Washington Post", "dorosły Warren podnosi gazetę ze stosu"),
                 ("checkbook", "wyjmuje książeczkę czekową i podpisuje czek na kolanie")],
                gag="chłopiec podaje mu świeżą gazetę, dorosły Warren daje mu monetę napiwku", w="W4", plus=0.4,
                lacz="data „Washington, 1973”; gazeta z prasy wpada w kadr z lewej", zn="PĘTLA · gazeta wraca",
                opis="redakcja i drukarnia gazety, szerzej niż w haku"),
    "cwierc_c": dict(POOL["cwierc"], k="cwierc_c", kadr="PŚ",
                     ev=[("drank", "chłopiec z 1936 wchodzi drzwiami gabinetu i stawia na biurku sześciopak"),
                         ("five Cokes", "pięć butelek staje rzędem na biurku"),
                         ("liked to say", "siwiejący Warren unosi butelkę jak do toastu"),
                         ("one-quarter", "jego sylwetka napełnia się czerwonym płynem do ćwierci, jak termometr")],
                     lacz="data „1988”; chłopiec z 1936 wchodzi drzwiami gabinetu (wywołanie z haka)",
                     zn="PĘTLA · cola wraca", opis="gabinet w Omaha"),
    "geico96_c": dict(POOL["geico96"], k="geico96_c",
                      gag="woźny zamyka za nim drzwi i wręcza mu klucz na czerwonej poduszce"),
}


def akt(rows, nr, tytul):
    """Pierwsze ujęcie aktu dostaje znacznik aktu (bez kurtyny — Wytyczne 1.26: pytanie aktu mówi lektor)."""
    out = [dict(u) for u in rows]
    out[0]["zn"] = f"AKT {nr} · {tytul}" + (f" · {out[0]['zn']}" if out[0]["zn"] else "")
    return out


def pula(*klucze):
    return [ODMIANY[k] if k in ODMIANY else POOL[k] for k in klucze]


AKTY = {1: "Chłopiec, który liczył (1936–1950)", 2: "Uczeń Grahama (1950–1964)", 3: "Maszyna z młyna (1965–1989)",
        4: "Wyrocznia (1996–2026)"}


# ---------------------------------------------------------------- warianty


def wariant_a():
    """A · Na złość: hak w 1964 — uścisk dłoni, list, dłuto, przejęcie; koniec: młyn wart bilion."""
    hak = [
        U("a_list", "PP", "zarzad64", "He gave his word to sell at eleven fifty a share. Then the boss's letter came in at eleven "
          "and three-eighths.",
          [("gave his word", "dwie dłonie nad biurkiem — uścisk (inscenizacja danego słowa) miażdży palce młodego"),
           ("eleven fifty", "tabliczka „$11.50” staje na biurku"),
           ("letter", "CIĘCIE: prezes, już sam, wkłada do koperty list i monetę jednodolarową"),
           ("three-eighths", "dłuto odcina z monety klinik, iskry; na liście zostaje „$11 3/8”, koperta odlatuje w prawo")],
          akcja=True, pauza="h", w="W3", zn="HAK · PIERWSZY KONFLIKT",
          lacz="kurtyna odsłania gotowy gabinet prezesa, dwie postacie już w uścisku", opis="gabinet prezesa młyna, 1964"),
        U("a_wsciekly", "PŚ", "biuro64", "Warren Buffett had been chiseled for an eighth of a dollar. So he bought more shares, "
          "and took control of the company.",
          [("chiseled", "Warren gniecie list w kulkę, para bucha mu z uszu"),
           ("eighth", "z koperty wypada moneta z wyciętą ósemką — brzdęk"),
           ("bought more shares", "akcje sypią się z sufitu na biurko"),
           ("took control", "gabinet w New Bedford: Warren obraca się w fotelu prezesa")],
          akcja=True, pauza="h", w="W3",
          lacz="kierunek: koperta wylatuje z gabinetu w prawo i wpada do biura w Omaha z lewej", opis="biuro w Omaha"),
        U("a_hak", "PP", "zarzad64", "Then he fired the man who had shaved off that eighth.",
          [("fired", "hak zza kulis łapie prezesa za kołnierz i ściąga go ze sceny"),
           ("shaved off", "z kieszeni prezesa wypada klinik monety i toczy się po podłodze")],
          gag="Warren rzuca się po klinik, ale ten wpada w szparę w podłodze", akcja=True, pauza="h", w="W3", plus=0.4,
          lacz="fotel prezesa z poprzedniego ujęcia obraca się dalej (ciąg ruchu)", opis="gabinet prezesa"),
        U("a_200", "PŚ", "zarzad64", "The company he'd grabbed out of spite was Berkshire Hathaway, and he later called it a "
          "two-hundred-billion-dollar mistake.",
          [("company", "Warren rozsiada się w fotelu"),
           ("out of spite", "za szybą krosna zgrzytają i stają"),
           ("Berkshire Hathaway", "za oknem na kominie szyld „BERKSHIRE HATHAWAY”"),
           ("two-hundred-billion-dollar", "tabliczka „$200,000,000,000” zjeżdża i spłaszcza mu kapelusz")],
          pauza="h", w="W3", opis="gabinet prezesa"),
        U("a_pytanie", "PO", "mlyn62", "How does a fight over pennies become a trillion-dollar company?",
          [("fight over pennies", "moneta z wyciętą ósemką wylatuje przez okno i toczy się przez dziedziniec"),
           ("become", "Warren wychodzi z bramy i patrzy w górę"),
           ("trillion-dollar", "kominy młyna rosną na nitkach w wieżowce")],
          pauza="s", w="W3", zn="HOOK · pytanie",
          lacz="moneta wypada z gabinetu przez okno na dziedziniec (przedmiot)", opis="fabryka z zewnątrz"),
    ]
    zap = zapowiedz(["zap_mlyn", "zap_pies", "zap_katapulta", "zap_flipper", "zap_beczka", "zap_grizzly",
                     "zap_czekoladki", "zap_parkiet", "zap_most", "zap_kula"],
                    "A grudge over one eighth of a dollar cost Warren Buffett two hundred billion.")
    most = U("a_most", "PŚ", "zarzad64", "Then came 1964: the deal, the letter, the eighth. Now he owned a sinking mill. "
             "What stopped it from sinking him?",
             [("1964", "na nitkach przelatują: uścisk dłoni"),
              ("letter", "koperta i dłuto (skrót haka)"),
              ("sinking mill", "za szybą hala przechyla się jak tonący statek"),
              ("sinking him", "Warren w fotelu łapie się biurka, fotel zjeżdża z nim w dół o piętro")],
             pauza="a", w="W3", skok=True, lacz="data „1964”; dym z komina przechodzi w dym cygara (przedmiot)",
             zn="PĘTLA 2 · dlaczego młyn go nie zatopił?", opis="gabinet prezesa")
    koniec = U("a_koniec", "PP", "mlyn85", "And the dying mill he bought to get even? It became a trillion-dollar company. "
               "He got his eighth back, with interest.",
               [("dying mill", "kula śniegu wtacza się w pustą halę i rozpada"),
                ("get even", "spod śniegu wytacza się moneta z wyciętą ósemką"),
                ("trillion-dollar", "przez dach hali wyrasta na nitkach wieżowiec"),
                ("eighth back", "z wieżowca spada klinik; siwy Warren łapie go i wstawia w wycięcie monety — moneta znów cała")],
               gag="mruga do widza; twarde cięcie", pauza="cut", plus=0.4, w="W5", zn="PUENTA",
               lacz="kula śniegu toczy się ze zbocza i wtacza drzwiami do hali (przedmiot, kierunek)",
               opis="pusta hala młyna w słońcu; koniec na geście")
    rows = (zap + [kurtyna("New Bedford, Massachusetts, 1964.")] + hak
            + akt(pula("cola_a", "akcje", "akcje2", "gazety", "podatki", "flipper", "harvard", "columbia"), "I", AKTY[1])
            + akt(pula("graham", "geico_drzwi", "wozny", "za_darmo", "carnegie", "dyplom", "spolka", "dom", "berkshire",
                       "niedopalek") + [most], "II", AKTY[2])
            + akt(pula("mlyn_traci", "float", "munger", "sees", "post", "pani_b", "grizzly", "koniec_mlyna", "cola88",
                       "cwierc", "naprzeciwko"), "III", AKTY[3])
            + akt(pula("geico96", "oracle", "sniadanie", "rozdaje", "kryzys", "buy", "najbogatszy", "krzeslo",
                       "przekazanie", "smierc", "kula") + [koniec], "IV", AKTY[4]))
    return ("A · Na złość", rows, "The Man Who Chiseled Warren Buffett",
            "Młody Warren (1964, okulary w grubych oprawkach) z bliska na ok. 65 % wysokości kadru, wściekły, w uniesionej dłoni "
            "cała moneta z wyciętą ósemką; obok czerwone dłuto (rekwizyt w kontrastowym kolorze), chłodne szaroniebieskie tło "
            "młyna; jedna tabliczka z napięciem nad ramieniem, nie na twarzy: AN EIGHTH?!",
            "dane słowo (uścisk dłoni), list na 11 3/8, dłuto i hak ściągający prezesa w 0:10–0:40")


def wariant_b():
    """B · Dom: hak w październiku 2008 — wszyscy sprzedają, on idzie na zakupy i wraca do domu za 31 500 $."""
    hak = [
        U("b_panika", "PO", "parkiet08", "Fall 2008. Banks are collapsing, and on Wall Street, everyone is selling everything "
          "they own.",
          [("Fall", "parkiet w ruchu, tablice migają na czerwono"),
           ("Banks", "kolumny banku pękają, fasada się chwieje"),
           ("Wall Street", "zawieszka „Wall Street, 2008”"),
           ("selling", "maklerzy tratują się, papiery fruwają")],
          gag="makler ucieka z tablicą kursów na plecach", akcja=True, pauza="h", w="W5", plus=0.4,
          zn="HAK · PIERWSZY KONFLIKT", lacz="kurtyna odsłania parkiet już w panice", opis="parkiet giełdy"),
        U("b_zakupy", "PP", "parkiet08", "One old man from Omaha did the opposite. He went shopping: five billion here, three "
          "billion there.",
          [("old man", "siwy Warren z wózkiem sklepowym wchodzi pod prąd tłumu"),
           ("opposite", "tłum rozstępuje się przed nim"),
           ("five billion", "do wózka spada z nitki wieżowiec banku"),
           ("three billion", "drugi wieżowiec ląduje obok — wózek się ugina")],
          akcja=True, pauza="h", w="W5", opis="parkiet giełdy bliżej"),
        U("b_dom", "PO", "dom08", "Then he drove home, to the same house he'd bought in 1958 for thirty-one thousand five "
          "hundred dollars.",
          [("drove home", "stary sedan jedzie nocą przez ulicę"),
           ("same house", "skromny dom wśród rezydencji"),
           ("1958", "w oknie na chwilę zdjęcie młodej rodziny"),
           ("thirty-one thousand five hundred", "tabliczka „$31,500” wychyla się z trawnika (dom 1/3)")],
          gag="sedan ledwo mieści się między limuzynami sąsiadów", pauza="h", w="W5", plus=0.4,
          lacz="kierunek: wózek wyjeżdża z parkietu w prawo, sedan wjeżdża z lewej", zn="ZWROT · dom",
          opis="dom nocą wśród rezydencji"),
        dict(POOL["sniadanie"], k="b_sniadanie", pauza="h",
             lacz="rano: sedan wyjeżdża spod domu w prawo i wjeżdża pod okienko z lewej"),
        U("b_pytanie", "PO", "dom08", "He could have bought anything, and he promised to give away more than ninety-nine percent "
          "of it. Why?",
          [("bought anything", "za domem wyrastają stosy pieniędzy aż do chmur"),
           ("give away", "stosy odjeżdżają na nitkach za kulisy"),
           ("Why", "Warren w oknie wzrusza ramionami; tabliczka „WHY?”")],
          pauza="s", w="W5", zn="HOOK · pytanie", lacz="sedan wraca pod dom (kierunek z lewej)", opis="dom o świcie"),
    ]
    zap = zapowiedz(["zap_dom", "zap_pies", "zap_katapulta", "zap_dluto", "zap_hak", "zap_beczka", "zap_grizzly",
                     "zap_flipper", "zap_czekoladki", "zap_kula"],
                    "One of the richest men on Earth never moved out of his first house.")
    koniec = U("b_koniec", "PO", "dom26", "He called that house the third best investment he ever made. His top two? Wedding "
               "rings.",
               [("that house", "dom zimą o zmierzchu, światło w oknie, śnieg na dachu (dom 3/3)"),
                ("third best", "na trawniku tabliczka „#3” wbija się w śnieg"),
                ("top two", "w oknie zapala się lampa, siwy Warren siada przy parapecie"),
                ("wedding rings", "na parapecie błyskają dwie obrączki")],
               pauza="cut", w="W5", zn="PUENTA", lacz="śnieżka ze zbocza toczy się pod dom (przedmiot, kierunek)",
               opis="dom przy Farnam Street zimą; koniec na błysku obrączek")
    rows = (zap + [kurtyna("Where did all that money go?")] + hak
            + akt(pula("cola", "akcje", "akcje2", "gazety", "podatki", "flipper", "harvard", "columbia"), "I", AKTY[1])
            + akt(pula("graham", "geico_drzwi", "wozny", "za_darmo", "carnegie", "dyplom", "spolka", "dom_b", "berkshire",
                       "niedopalek", "stanton", "list", "przejecie", "m200"), "II", AKTY[2])
            + akt(pula("mlyn_traci", "float", "munger", "sees", "post", "pani_b", "grizzly", "koniec_mlyna", "cola88",
                       "cwierc", "naprzeciwko"), "III", AKTY[3])
            + akt(pula("geico96", "oracle", "rozdaje_b", "najbogatszy_b", "krzeslo", "przekazanie", "smierc", "kula") + [koniec],
                  "IV", AKTY[4]))
    return ("B · Dom", rows, "The Richest Man on Earth Lived in a $31,500 House",
            "Siwy Warren w swetrze z bliska na ok. 65 % wysokości kadru przed małym domem nocą; za nim świecące rezydencje; "
            "na domu czerwona metka z ceną $31,500 (rekwizyt w kontrastowym kolorze) na chłodnym granatowym tle; jedna "
            "tabliczka z napięciem nad dachem, nie na twarzy: WHY HERE?",
            "parkiet 2008, zakupy pod prąd, powrót do domu za $31,500 i śniadanie za $2.61 w 0:10–0:50")


def wariant_c():
    """C · Kółko: chłopiec z gazetami, cola i zamknięte drzwi — wszystko to dorosły Buffett odkupuje."""
    hak = [
        U("c_gazeta", "PO", "waszyngton", "Washington, 1943. Before dawn, a boy of thirteen races his bike down the street, "
          "throwing newspapers onto porches.",
          [("Washington", "ulica o świcie, latarnie gasną"),
           ("dawn", "zza dachów wschodzi słońce na nitce"),
           ("races", "chłopiec na rowerze wypada zza rogu, pies rusza za nim"),
           ("throwing newspapers", "gazeta leci łukiem i trafia w drzwi"),
           ("porches", "pies dopada pedału, chłopiec przyspiesza")],
          gag="pies zostaje z gazetą w zębach i siada zawiedziony", akcja=True, pauza="h", w="W1", plus=0.4,
          zn="HAK · PIERWSZY KONFLIKT", lacz="kurtyna odsłania ulicę o świcie, rower już w ruchu",
          opis="ulica szeregowych domów o świcie"),
        U("c_post", "PŚ", "redakcja", "Thirty years on, he owned a big piece of that very newspaper: the Washington Post.",
          [("Thirty years on", "prasa drukarska rusza, dorosły Warren w redakcji"),
           ("big piece", "Warren kładzie dłoń na stosie świeżych gazet"),
           ("newspaper", "gazeta z prasy ląduje mu w rękach"),
           ("Washington Post", "Warren rozkłada gazetę, uśmiecha się")],
          gag="ten sam pies, już siwy, szczeka na niego spod biurka", pauza="h", w="W4", plus=0.4,
          lacz="gazeta z ganku przechodzi przez cięcie i ląduje w rękach dorosłego (przedmiot)", opis="redakcja"),
        U("c_cola", "PŚ", "sklep36", "At six, he'd sold Coca-Cola for a nickel a bottle. In 1988, he started buying the "
          "company's stock.",
          [("At six", "chłopiec stawia butelki na skrzynce przed sklepem dziadka"),
           ("Coca-Cola", "przechodzień sięga po butelkę"),
           ("nickel", "moneta wpada do słoika — brzdęk"),
           ("1988", "CIĘCIE: ta sama butelka w dłoni dorosłego Warrena w gabinecie"),
           ("started buying", "dorosły Warren otwiera butelkę o kant biurka"),
           ("stock", "akcje spadają na biurko obok butelki")],
          gag="chłopiec i dorosły stukają się butelkami przez cięcie", pauza="h", w="W1", plus=0.4,
          lacz="stukot prasy drukarskiej przechodzi w brzęk butelek w skrzynce (dźwięk); data „Omaha, 1936”",
          opis="ulica przed sklepem dziadka"),
        U("c_geico", "PP", "geico51", "And at twenty, he pounded on the locked door of an insurance company. Decades later, he "
          "owned all of it.",
          [("twenty", "student wbiega po schodach"),
           ("pounded", "pięść wali w zamknięte drzwi, szyld podskakuje"),
           ("locked", "klamka nie puszcza"),
           ("Decades later", "te same drzwi w słońcu, otwarte na oścież"),
           ("owned all of it", "siwy Warren wchodzi po czerwonym dywanie")],
          gag="woźny salutuje miotłą", akcja=True, pauza="h", w="W2", plus=0.4,
          lacz="data „Washington, 1951”; kierunek: chłopiec wybiega ze sklepu w prawo, student wbiega po schodach z lewej",
          opis="drzwi GEICO"),
        U("c_pytanie", "PO", "ganek", "Why would a man who could buy anything keep buying back his own past?",
          [("Why", "siwy Warren siada na huśtawce na ganku"),
           ("buy anything", "za nim zjeżdżają na nitkach wieżowce"),
           ("own past", "zza huśtawki wychodzi chłopiec z 1936 z butelką")],
          pauza="s", w="W5", zn="HOOK · pytanie", lacz="czerwony dywan przechodzi w czerwony zachód nad gankiem",
          opis="ganek o zachodzie"),
    ]
    zap = zapowiedz(["zap_ganek", "zap_katapulta", "zap_flipper", "zap_dluto", "zap_hak", "zap_beczka", "zap_grizzly",
                     "zap_parkiet", "zap_most", "zap_kula"],
                    "Warren Buffett spent his life buying back the things he loved when he was young.")
    koniec = U("c_koniec", "PŚ", "ganek", "He only bought businesses he understood, and he'd understood newspapers, Coke and "
               "insurance since he was young.",
               [("only bought", "siwy Warren siada na huśtawce na ganku"),
                ("understood", "kołysze się powoli, patrzy na zachód"),
                ("newspapers", "na huśtawkę spada zwinięta gazeta"),
                ("Coke", "obok staje butelka z czerwonym kapslem"),
                ("insurance", "na gazecie ląduje klucz od drzwi z 1951"),
                ("young", "obok siada chłopiec z 1936 z butelką")],
               gag="stukają się butelkami, kapsle odskakują, huśtawka skrzypi do taktu; twarde cięcie", pauza="cut", plus=0.4,
               w="W5", zn="PUENTA",
               lacz="śnieżka ze zbocza toczy się pod ganek i topnieje (przedmiot)", opis="ten sam ganek co w haku")
    rows = (zap + [kurtyna("What would you buy back?")] + hak
            + akt(pula("akcje_c", "akcje2", "podatki_c", "flipper", "harvard", "columbia"), "I", AKTY[1])
            + akt(pula("graham", "wozny_c", "za_darmo", "carnegie", "dyplom", "spolka", "dom", "berkshire", "niedopalek",
                       "stanton", "list", "przejecie", "m200"), "II", AKTY[2])
            + akt(pula("mlyn_traci", "float", "munger", "sees", "post_c", "pani_b", "grizzly", "koniec_mlyna", "cwierc_c",
                       "naprzeciwko"), "III", AKTY[3])
            + akt(pula("geico96_c", "oracle", "sniadanie", "rozdaje", "kryzys", "buy", "najbogatszy", "krzeslo", "przekazanie",
                       "smierc", "kula") + [koniec], "IV", AKTY[4]))
    return ("C · Kółko", rows, "Warren Buffett Bought Back His Childhood",
            "Siwy Warren z bliska na ok. 65 % wysokości kadru stuka się butelką z małym sobą (6 lat) na ganku; czerwona "
            "skrzynka po napojach (rekwizyt w kontrastowym kolorze) na chłodnym niebieskim zmierzchu; jedna tabliczka "
            "z napięciem nad głowami, nie na twarzach: HE BOUGHT IT ALL BACK",
            "chłopiec z gazetami i gazeta kupiona 30 lat później, cola za 5 centów i akcje Coca-Coli, zamknięte drzwi i cała "
            "GEICO w 0:10–0:50")


# ---------------------------------------------------------------- liczenie i kontrole


def slowa(kw):
    t = kw
    for k, v in sorted(SLOWNIE.items(), key=lambda kv: -len(kv[0])):
        t = t.replace(k, v)
    return re.findall(r"[A-Za-zÀ-ž']+", t)


def napisy(tekst):
    """Napisy na ekranie w opisie wydarzenia: ostatni cytat „…” (tabliczka, zawieszka, podpis)."""
    c = re.findall(r"„([^”]+)”", tekst)
    return c[-1] if c else None


def czytanie(napis):
    return max(1.5, 0.25 * len(napis.split()) + 0.8)


def czasy(u):
    """Długość ujęcia i chwile wydarzeń (od początku ujęcia)."""
    hak = u["pauza"] in ("h", "cut") or u["k"] == "tytul"
    start = 0.2 if u["k"] == "tytul" or u["m"] == "zapowiedz" else (ODDECH_HAK if hak else ODDECH)
    w = slowa(u["kw"])
    mowa = len(w) / TEMPO
    dl = u["sek"] if u["sek"] is not None else start + mowa + PAUZA[u["pauza"]] + u["plus"]
    chwile = []
    low = u["kw"].lower()
    for slowo, co in u["ev"]:
        i = low.find(slowo.lower())
        assert i >= 0, (u["k"], slowo)
        n = len(slowa(u["kw"][:i]))
        chwile.append((round(start + n / TEMPO, 1), slowo, co))
    if u["gag"]:
        chwile.append((round(start + mowa + 0.3, 1), None, "GAG: " + u["gag"]))
    return round(dl, 1), round(start, 1), round(mowa, 1), chwile


def plan(rows):
    out, t = [], 0.0
    poprz = None
    for i, u in enumerate(rows):
        dl, start, mowa, chwile = czasy(u)
        cialo = u["m"] not in ("zapowiedz", "kurtyna")
        if out and cialo and out[-1]["m"] != "zapowiedz" and abs(dl - out[-1]["dl"]) < 0.25:
            # sąsiednie ujęcia różnią się co najmniej o ¼ s (Rytm 2): bliższa z dwóch długości, przy której ogon po kwestii
            # zostaje w granicach (bez gagu 0,95–1,3 s, pod gagiem do 2,3 s)
            gora = OGON_GAG_MAX if u["gag"] else OGON_MAX
            kand = [round(out[-1]["dl"] + s_, 1) for s_ in (0.3, -0.3)]
            dobre = [c for c in kand if not u["kw"] or "PUENTA" in u["zn"] or OGON_MIN <= c - start - mowa <= gora + 0.05]
            dl = min(dobre or kand[:1], key=lambda c: abs(c - dl))
        if u["kw"] and cialo and u["m"] != "kurtyna":
            if dl > 6.0:   # Gemini 3.12: ujęcie dłuższe niż ok. 6 s — cięcie na każdym wydarzeniu (co najmniej 1,2 s od siebie)
                ost = 0.0
                for j, (t_, w_, co_) in enumerate(chwile):
                    if w_ and "CIĘCIE" not in co_ and 1.0 <= t_ <= dl - 0.7 and t_ - ost >= 1.2:
                        chwile[j] = (t_, w_, "CIĘCIE na inny plan: " + co_)
                        ost = t_
                    elif w_ and "CIĘCIE" in co_:
                        ost = t_
            elif dl > 5.0 and not any("CIĘCIE" in c[2] for c in chwile):
                kand = [j for j, c in enumerate(chwile) if c[1] and 1.0 < c[0] < dl - 1.0]
                if kand:
                    j = min(kand, key=lambda j: abs(chwile[j][0] - dl / 2))
                    t_, w_, co_ = chwile[j]
                    chwile[j] = (t_, w_, "CIĘCIE na inny plan: " + co_)
        # ciągłość (Wytyczne 1.35, CIAGLOSC_UJEC): ciąg albo skok z łącznikiem
        cg = None
        if cialo:
            if poprz is None or poprz["m"] == "kurtyna":
                cg = ("skok", u["lacz"])
            elif u["skok"] or poprz["m"] != u["m"]:
                cg = ("skok", u["lacz"])
            else:
                cg = ("ciąg", None)
        od = u["od"] or (MIEJSCA[u["m"]][2] if u["m"] in MIEJSCA else None)
        out.append(dict(u, nr=i + 1, t0=round(t, 1), dl=dl, start=start, mowa=mowa, chwile=chwile, cg=cg, od_=od))
        t += dl
        if u["m"] != "zapowiedz":
            poprz = u
    return out


def tc(t):
    return f"{int(t // 60)}:{t % 60:04.1f}"


STOP = {"the", "a", "of", "and", "to", "in", "his", "was", "he", "it", "that", "on", "for", "with", "as", "at", "by", "from",
        "her", "is", "an", "this", "had", "were", "they", "their", "him", "she", "be", "or", "but", "so", "who", "not", "its"}


def ngramy(t, n=3):
    ws = re.findall(r"[a-z']+", t.lower())
    return {tuple(ws[i:i + n]) for i in range(len(ws) - n + 1)} if len(ws) >= n else set()


def kwestie_innych_filmow():
    """Kwestie innych filmów kanału: nagrania lektora (output/<film>/lektor*/*.json) i szkice (docs/filmy/<film>/szkice/*/
    szkic.json) ze wszystkich gałęzi gita i z dysku. Zwraca {film: [kwestie]}."""
    teksty, shas = {}, {}
    try:
        refs = subprocess.check_output(["git", "for-each-ref", "--format=%(refname)", "refs/heads", "refs/remotes"],
                                       cwd=ROOT, text=True).split()
    except Exception:
        refs = []
    for r in refs:
        try:
            lst = subprocess.check_output(["git", "ls-tree", "-r", r], cwd=ROOT, text=True)
        except Exception:
            continue
        for line in lst.splitlines():
            meta, path = line.split("\t", 1)
            m = (re.match(r"output/([^/]+)/lektor[^/]*/[^/]+\.json$", path)
                 or re.match(r"docs/filmy/([^/]+)/szkice/[^/]+/szkic\.json$", path))
            if m and m.group(1) != FILM:
                shas.setdefault(meta.split()[2], m.group(1))

    def dodaj(film, dane):
        if isinstance(dane, dict) and dane.get("text"):
            teksty.setdefault(film, set()).add(dane["text"])
        elif isinstance(dane, dict) and isinstance(dane.get("ujecia"), list):
            teksty.setdefault(film, set()).update(u.get("kwestia", "") for u in dane["ujecia"] if u.get("kwestia"))

    if shas:
        p = subprocess.run(["git", "cat-file", "--batch"], input=("\n".join(shas) + "\n").encode(), cwd=ROOT,
                           capture_output=True)
        dane, i = p.stdout, 0
        while i < len(dane):
            nl = dane.index(b"\n", i)
            naglowek = dane[i:nl].decode().split()
            if len(naglowek) < 3:
                i = nl + 1
                continue
            sha, rozmiar = naglowek[0], int(naglowek[2])
            tresc = dane[nl + 1:nl + 1 + rozmiar]
            i = nl + 1 + rozmiar + 1
            try:
                dodaj(shas[sha], json.loads(tresc.decode("utf-8")))
            except Exception:
                pass
    for f in glob.glob(str(ROOT / "output/*/lektor*/*.json")):
        film = Path(f).parts[-3]
        if film != FILM:
            try:
                dodaj(film, json.loads(Path(f).read_text(encoding="utf-8")))
            except Exception:
                pass
    return teksty


INNE = None


def powtorzenia(p):
    """Wspólne ciągi 3 słów (co najmniej 2 nie są funkcyjne) z kwestiami innych filmów i wewnątrz wariantu."""
    global INNE
    if INNE is None:
        INNE = {}
        for film, kw in kwestie_innych_filmow().items():
            for t in kw:
                for g in ngramy(t):
                    if sum(w not in STOP for w in g) >= 2:
                        INNE.setdefault(g, set()).add(film)
    zew, wew, moje = [], [], {}
    for u in p:
        if not u["kw"]:
            continue
        for g in sorted(ngramy(u["kw"])):
            if sum(w not in STOP for w in g) < 2:
                continue
            if g in INNE:
                zew.append(f"{u['k']}: „{' '.join(g)}” ({', '.join(sorted(INNE[g]))})")
            moje.setdefault(g, []).append(u["k"])
    for g, ks in moje.items():
        if len(set(ks)) > 1:
            wew.append(f"„{' '.join(g)}” ({', '.join(dict.fromkeys(ks))})")
    return zew, wew


def kontrole(p, hak_klucze):
    total = p[-1]["t0"] + p[-1]["dl"]
    bledy, uwagi = [], []
    cialo = [u for u in p if u["m"] not in ("zapowiedz", "kurtyna")]
    akcje = [(u["t0"] + min(c[0] for c in u["chwile"] if c[1]), u["k"]) for u in cialo if u["akcja"]]
    pierwsza = akcje[0][0] if akcje else 999
    przed3 = [a for a in akcje if a[0] < 180]
    luki = [b[0] - a[0] for a, b in zip([(0, "")] + przed3, przed3 + [(180, "")])]
    if not CEL[0] <= total <= CEL[1]:
        bledy.append(f"długość {tc(total)} poza celem {tc(CEL[0])}–{tc(CEL[1])}")
    if pierwsza > 20.5:
        bledy.append(f"pierwszy konflikt dopiero {tc(pierwsza)} (najpóźniej ok. 0:20)")
    if len(przed3) < 3:
        bledy.append(f"tylko {len(przed3)} akcji przed 3:00")
    if max(luki) > 75:
        bledy.append(f"{max(luki):.0f} s bez akcji w pierwszych 3 min")
    # akcja albo zwrot co 15–25 s w 1:40–3:00
    zwroty = [u["t0"] for u in cialo if re.search(r"PĘTLA|ZWROT|pytanie|PUENTA", u["zn"])]
    mom = sorted([a[0] for a in akcje] + zwroty)
    okno = [100.0] + [m for m in mom if 100 < m < 180] + [180.0]
    luka_140 = max(b - a for a, b in zip(okno, okno[1:]))
    if luka_140 > 25.5:
        bledy.append(f"w 1:40–3:00 {luka_140:.0f} s bez akcji i zwrotu (najwyżej 25)")
    po3 = [180.0] + [m for m in zwroty if m > 180] + [total]
    luka_petli = max(b - a for a, b in zip(po3, po3[1:]))
    if luka_petli > 60.5:
        bledy.append(f"po 3:00 {luka_petli:.0f} s bez pytania albo zwrotu (najwyżej 60)")

    def sceneria(u):
        return None if u["m"] in ("zapowiedz", "kurtyna") else u["m"]
    okna, s = [], 0.0
    while s + 120 <= total + 0.01:
        okna.append((s, len({sceneria(u) for u in p if u["t0"] < s + 120 and u["t0"] + u["dl"] > s} - {None})))
        s += 10
    min_okno = min(okna, key=lambda x: x[1]) if okna else (0, 0)
    if min_okno[1] < 4:
        bledy.append(f"tylko {min_okno[1]} dekoracje w 2 min od {tc(min_okno[0])}")
    # gagi: przerwy, napisy co drugi raz, powaga
    gagi = [(u["t0"] + c[0], "„" in c[2], u["k"]) for u in cialo for c in u["chwile"] if c[1] is None]
    luki_gag = [b - a for a, b in zip([0] + [g[0] for g in gagi], [g[0] for g in gagi] + [total])]
    for a, b in zip(gagi, gagi[1:]):
        if a[1] and b[1]:
            bledy.append(f"dwa gagi z napisem z rzędu: {a[2]} i {b[2]} (co drugi gag bez napisu)")
    for u in cialo:
        if u["powaga"] and u["gag"]:
            bledy.append(f"gag w ujęciu poważnym {u['k']}")
    # ujęcie po ujęciu
    statyczne = []
    for u in cialo:
        pkt = sorted([0.0] + [c[0] for c in u["chwile"]] + [u["dl"]])
        najd = max(b - a for a, b in zip(pkt, pkt[1:]))
        if najd > 3.55:
            statyczne.append((u["nr"], u["k"], round(najd, 1)))
            bledy.append(f"{u['k']}: {najd:.1f} s bez nowej rzeczy w kadrze (najwyżej 3,5 — Gemini 3.12)")
        if not u["od_"]:
            bledy.append(f"{u['k']}: nic nie rusza się od pierwszej klatki")
        if u["kw"]:
            ogon = u["dl"] - u["start"] - u["mowa"]
            puenta = "PUENTA" in u["zn"]
            if not puenta and ogon < OGON_MIN:
                bledy.append(f"{u['k']}: pauza po kwestii {ogon:.1f} s (co najmniej 1,0)")
            if not puenta and ogon > (OGON_GAG_MAX if u["gag"] else OGON_MAX) + 0.05:
                bledy.append(f"{u['k']}: ogon po kwestii {ogon:.1f} s (najwyżej {OGON_GAG_MAX if u['gag'] else OGON_MAX})")
            if u["plus"] and not u["gag"]:
                bledy.append(f"{u['k']}: przedłużenie bez gagu")
            if sum(1 for c in u["chwile"] if c[1] is not None) < 2:
                uwagi.append(f"kwestia bez dwóch wydarzeń: {u['nr']} {u['k']}")
        for t_, _, co in u["chwile"]:
            if u["dl"] - t_ < 0.69:
                bledy.append(f"{u['k']}: wydarzenie {t_} s za blisko cięcia ({u['dl']} s)")
        # napisy: czas czytania i jeden naraz
        nap = [(t_, napisy(co)) for t_, _, co in u["chwile"] if napisy(co)]
        for (t1, n1), nxt in zip(nap, nap[1:] + [None]):
            koniec_n = u["dl"] if nxt is None else nxt[0]
            if koniec_n - t1 < czytanie(n1) - 0.05:
                kto = "cięcie" if nxt is None else f"następny napis „{nxt[1]}”"
                bledy.append(f"{u['k']}: napis „{n1}” ma {koniec_n - t1:.1f} s, potrzebuje {czytanie(n1):.1f} s ({kto})")
    # ciągłość i przemiany
    przemiany, ost_w = [], None
    for u in cialo:
        if u["cg"][0] == "skok" and not u["cg"][1]:
            bledy.append(f"{u['k']}: skok bez łącznika")
        if u["w"] and ost_w and u["w"] != ost_w:
            przemiany.append(f"{ost_w}→{u['w']} w {u['k']} ({'skok' if u['cg'][0] == 'skok' else 'CIĄG!'})")
            if u["cg"][0] != "skok":
                bledy.append(f"{u['k']}: przemiana {ost_w}→{u['w']} na ciągu (tylko na skoku albo za zasłoną)")
        ost_w = u["w"] or ost_w
    # podpisy z nazwiskami
    nazwy = []
    for u in cialo:
        for n in u["pod"]:
            t_ = u["t0"] + next((c[0] for c in u["chwile"] if c[1] and "podpis" in c[2]), 0.0)
            nazwy.append((t_, n))
            if 6 <= t_ <= 30:
                bledy.append(f"podpis „{n}” w {tc(t_)} (w 0:06–0:30 bez przedstawiania)")
    for a, b in zip(nazwy, nazwy[1:]):
        if b[0] - a[0] < 19.5:
            bledy.append(f"podpisy „{a[1]}” i „{b[1]}” tylko {b[0] - a[0]:.0f} s od siebie (co najmniej ok. 20)")
    # zapowiedź: źródła spoza haka, kurtyna krótka
    zap = [u for u in p if u["m"] == "zapowiedz"]
    for u in zap:
        if ZAP_ZRODLA[u["k"]][0] in hak_klucze:
            bledy.append(f"zapowiedź {u['k']} pochodzi z haka")
    if ZAP_ZRODLA[zap[0]["k"]][0] not in {u["k"] for u in p}:
        bledy.append("pierwsze cięcie zapowiedzi z ujęcia, którego nie ma w filmie")
    zap_czas = sum(u["dl"] for u in zap)
    zap_mowa = 0.2 + len(slowa(zap[0]["kw"])) / TEMPO
    if zap_mowa > zap_czas - 0.1:
        bledy.append(f"kwestia zapowiedzi trwa {zap_mowa:.1f} s, a zapowiedź {zap_czas:.1f} s")
    kurt = [u for u in p if u["m"] == "kurtyna"]
    if kurt and len(slowa(kurt[0]["kw"])) > 7:
        bledy.append("kwestia kurtyny startu dłuższa niż 7 słów")
    # rytm (Wytyczne 1.9)
    for a, b, c in zip(cialo, cialo[1:], cialo[2:]):
        if b["dl"] < 3 and a["dl"] > 6 and c["dl"] > 6:
            uwagi.append(f"samotne krótkie ujęcie {b['nr']} {b['k']} ({b['dl']} s)")
        if max(a["dl"], b["dl"], c["dl"]) - min(a["dl"], b["dl"], c["dl"]) <= 0.6:
            uwagi.append(f"trzy równe {a['nr']}–{c['nr']} ({a['dl']}/{b['dl']}/{c['dl']} s)")
    zmiany_1min = len({u["m"] for u in cialo if u["t0"] < 60})
    ciecia = sorted([u["t0"] for u in p] + [u["t0"] + c[0] for u in p for c in u["chwile"] if "CIĘCIE" in c[2]] + [total])
    odstepy = [b - a for a, b in zip(ciecia, ciecia[1:])]
    najdl = sorted(((round(b - a, 1), tc(a)) for a, b in zip(ciecia, ciecia[1:])), reverse=True)[:3]
    zew, wew = powtorzenia(p)
    return dict(total=total, pierwsza=pierwsza, przed3=len(przed3), luka=max(luki), okno=min_okno, gagi=len(gagi),
                luka_gag=max(luki_gag), statyczne=statyczne, bledy=bledy, uwagi=uwagi, ujec=len(p),
                ciecie_sr=sum(odstepy) / len(odstepy), ciecie_max=max(odstepy), najdl=najdl, luka_140=luka_140,
                luka_petli=luka_petli, slow=sum(len(slowa(u["kw"])) for u in p), zmiany_1min=zmiany_1min,
                przemiany=przemiany, nazwy=nazwy, powt_zew=zew, powt_wew=wew,
                skoki=sum(1 for u in cialo if u["cg"][0] == "skok"), ciagi=sum(1 for u in cialo if u["cg"][0] == "ciąg"),
                petle=[(u["t0"], u["zn"]) for u in cialo if re.search(r"PĘTLA|pytanie", u["zn"])])


def opis_ujecia(u):
    czesci = []
    if u["m"] not in ("zapowiedz",):
        if u["od_"]:
            czesci.append(f"od 1. klatki: {u['od_']}")
        if u["cg"]:
            czesci.append("ciągłość: ciąg" if u["cg"][0] == "ciąg" else f"ciągłość: skok — łącznik: {u['cg'][1]}")
        if u["w"]:
            czesci.append(f"Buffett {u['w']}")
    if u["opis"]:
        czesci.append(u["opis"])
    for n in u["pod"]:
        if not any(n in co for _, _, co in u["chwile"]):
            czesci.append(f"podpis „{n}” na pierwszym wydarzeniu (zawieszka z nazwiskiem)")
    for t, slowo, co in u["chwile"]:
        czesci.append(f"{t:.1f} s".replace(".", ",") + (f" »{slowo}«: " if slowo else " po kwestii: ") + co)
    if u["akcja"]:
        czesci.append("AKCJA")
    if u["powaga"]:
        czesci.append("POWAGA: bez gagu, bez muzycznego akcentu")
    return " · ".join(czesci)


def main():
    wszystkie = {"a": wariant_a, "b": wariant_b, "c": wariant_c}
    wybrane = [a for a in sys.argv[1:] if a in wszystkie] or list(wszystkie)
    warianty = {w: wszystkie[w]() for w in wybrane}
    md = ["# Szkice ujęć — Warren Buffett (7.12.2026)", "",
          "Plik generowany: `python3 -I docs/filmy/warren-buffett/szkice/buduj_szkice.py`. Tempo lektora "
          f"{TEMPO} słowa/s (klon, przepis teatru), oddech {ODDECH} s (w haku {ODDECH_HAK} s), pauzy po kwestii {PAUZA}; "
          "ogon po kwestii najwyżej 1,3 s, pod gagiem najwyżej 2,3 s. Bez kurtyn aktów (Wytyczne 1.26) — pytanie aktu "
          "mówi lektor. Fakty i źródła: `../KARTA.md`, rozdział 2.", "",
          "| Szkic | Długość | Ujęć | Słów | Pierwszy konflikt | Akcje przed 3:00 | Najdł. bez akcji (3 min) | "
          "1:40–3:00 bez akcji/zwrotu | Po 3:00 bez pytania/zwrotu | Min. dekoracji / 2 min | Miejsc w 1. min | "
          "Gagi (najdł. przerwa) | Cięcie średnio / najdłużej | Kadry > 3,5 s bez zmiany | Ciągi / skoki | Błędy | Uwagi |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    szczegoly, wynik = [], 0
    for w, (tytul, rows, yt, miniatura, obietnica) in warianty.items():
        hak_klucze = {u["k"] for u in rows if u["zn"].startswith(("HAK", "HOOK")) or u["k"] in
                      {"a_wsciekly", "a_hak", "a_200", "b_zakupy", "b_sniadanie", "c_post", "c_cola", "c_geico"}}
        hak_klucze |= {ZAP for ZAP in ("stanton", "list", "przejecie") if w == "a"}
        hak_klucze |= {"kryzys", "sniadanie"} if w == "b" else set()
        hak_klucze |= {"gazety", "post", "cola88", "geico_drzwi", "geico96"} if w == "c" else set()
        p = plan(rows)
        k = kontrole(p, hak_klucze)
        wynik += len(k["bledy"])
        md.append(f"| {tytul} | {tc(k['total'])} | {k['ujec']} | {k['slow']} | {tc(k['pierwsza'])} | {k['przed3']} | "
                  f"{k['luka']:.0f} s | {k['luka_140']:.0f} s | {k['luka_petli']:.0f} s | {k['okno'][1]} | "
                  f"{k['zmiany_1min']} | {k['gagi']} ({k['luka_gag']:.0f} s) | {k['ciecie_sr']:.1f} / {k['ciecie_max']:.1f} s | "
                  f"{len(k['statyczne'])} | {k['ciagi']} / {k['skoki']} | {len(k['bledy'])} | {len(k['uwagi'])} |")
        mapa = []
        for u in p:
            if re.match(r"(ZAPOWIEDŹ|KURTYNA|HAK|PIERWSZY|PĘTLA|HOOK|AKT|PUENTA)", u["zn"]):
                mapa.append(f"- {tc(u['t0'])} · {u['zn']} — `{u['k']}`")
        szczegoly += ["", f"## {tytul} — {tc(k['total'])}", "",
                      f"Tytuł: **{yt}** · miniatura: {miniatura} · pierwsza minuta obiecuje: {obietnica}.", "",
                      "Mapa tempa:", *mapa, "",
                      "Podpisy z nazwiskami: " + ", ".join(f"{n} {tc(t)}" for t, n in k["nazwy"]) + ".",
                      "Przemiany Buffetta (wiek): " + "; ".join(k["przemiany"]) + ".",
                      f"Ciągłość: {k['ciagi']} ciągów, {k['skoki']} skoków — każdy skok ma łącznik (data, kierunek, przedmiot, "
                      "drzwi albo dźwięk; opis ujęcia w szkic.json).", "",
                      "Kontrole: " + ("**0 błędów**" if not k["bledy"] else "**błędy:** " + "; ".join(k["bledy"]))
                      + (" · uwagi rytmu: " + "; ".join(k["uwagi"]) if k["uwagi"] else " · rytm bez uwag")
                      + (" · kadry > 3,5 s bez zmiany: " + ", ".join(f"{n} {kk} ({s} s)" for n, kk, s in k["statyczne"])
                         if k["statyczne"] else " · żaden kadr nie stoi bez nowej rzeczy dłużej niż 3,5 s"), "",
                      "Zwroty wspólne z innymi filmami kanału (3 słowa): "
                      + ("; ".join(k["powt_zew"]) if k["powt_zew"] else "brak") + ".",
                      "Zwroty powtórzone wewnątrz wariantu (zamierzone wywołania albo do przepisania): "
                      + ("; ".join(k["powt_wew"]) if k["powt_wew"] else "brak") + "."]
        scen = [f"Wariant {tytul}. Długość {tc(k['total'])}, {k['ujec']} ujęć. Pierwszy konflikt {tc(k['pierwsza'])}, "
                f"{k['przed3']} akcji przed 3:00, gag średnio co {k['total'] / max(k['gagi'], 1):.0f} s. Tytuł: {yt}. "
                f"Miniatura: {miniatura}.", ""]
        uj = []
        for u in p:
            scen.append(f"{tc(u['t0'])} [{u['k']}] " + (u["kw"] or "(bez słów)") + (f"  — {u['zn']}" if u["zn"] else ""))
            d = {"nr": u["nr"], "klucz": u["k"], "sekundy": u["dl"], "opis": opis_ujecia(u), "kwestia": u["kw"],
                 "kadr": KADR[u["kadr"]]}
            if u["zn"]:
                d["znacznik"] = u["zn"]
            uj.append(d)
        (HERE / w).mkdir(exist_ok=True)
        (HERE / w / "szkic.json").write_text(json.dumps({"film": FILM, "wariant": w.upper(), "tytul": tytul,
                                                          "scenariusz": "\n".join(scen), "ujecia": uj},
                                                         ensure_ascii=False, indent=1) + "\n")
        print(f"{tytul}: {tc(k['total'])}, {k['ujec']} ujęć, konflikt {tc(k['pierwsza'])}, akcje<3:00 {k['przed3']}, "
              f"luka {k['luka']:.0f} s, 1:40–3:00 {k['luka_140']:.0f} s, po 3:00 {k['luka_petli']:.0f} s, "
              f"dekoracje/2 min ≥{k['okno'][1]}, gagi {k['gagi']} (luka {k['luka_gag']:.0f} s), cięcie śr. "
              f"{k['ciecie_sr']:.1f} s / max {k['najdl']}, statyczne {k['statyczne']}")
        for b in k["bledy"]:
            print("   BŁĄD:", b)
        for b in k["uwagi"]:
            print("   uwaga:", b)
        for b in k["powt_zew"]:
            print("   powtórka z innym filmem:", b)
    md += szczegoly
    md += ["", "## Wersje Buffetta (przemiany — Wytyczne 1.35)", "", "| Wersja | Wygląd |", "|---|---|"]
    md += [f"| {k} | {v} |" for k, v in WIEK.items()]
    md += ["", "Wiek zmienia się tylko na skoku z datą albo za zasłoną (brama, drzwi, oparcie fotela) — raz na wersję.",
           "", "## Plan scenografii (trzy podejścia do każdej scenerii)", "", "| Sceneria | Podejścia (id) | Ruch od 1. klatki |",
           "|---|---|---|"]
    rodzaje = {}
    for mid, (rodz, opis, ruch) in MIEJSCA.items():
        rodzaje.setdefault(rodz, []).append((f"`{mid}` {opis}", ruch))
    for rodz, lst in rodzaje.items():
        md.append(f"| {rodz} | " + "<br>".join(a for a, _ in lst) + " | " + "<br>".join(b for _, b in lst) + " |")
    (HERE / ("SZKICE.md" if len(warianty) == 3 else f"SZKICE_{''.join(warianty)}.md")).write_text("\n".join(md) + "\n")
    return wynik


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
