"""Szkice ujęć A, B, C filmu o Joulupukki — fiński Mikołaj, którego imię znaczy „świąteczny kozioł” (etap Studio „Szkice ujęć”).

  python3 -I docs/filmy/joulupukki/szkice/buduj_szkice.py        — zapisuje a|b|c/szkic.json i SZKICE.md (mapa tempa, kontrole)

Punkt wyjścia: rozmowa reżysera z Gemini (2.12.2026) — film ok. 5:30 zamiast 10–18 min, „żadnego statycznego kadru powyżej
4–5 sekund”, mikro-pętla napięcia co 45–60 s, akty: kozioł z drzwi → prawdziwy Mikołaj z Miry → zmiana maski → dzisiejszy
paradoks → finał. Gemini jest wiążące (Dziennik poprawek, rozdz. 12); fakty poprawione według źródeł w KARCIE (bez „bił kijem”
— żadne źródło tego nie mówi; czerwony płaszcz nie z reklamy, tylko od Nasta). Do tego Podręcznik → Metoda: zapowiedź 6 s
z lektorem od 1 s, kurtyna startu, pierwszy konflikt najpóźniej ok. 0:20, trzy akcje przed 3:00, kwestia + 2–4 wydarzenia
na słowach, gag co ok. 20–25 s, co najmniej 4 dekoracje na 2 minuty, trzy podejścia do każdej scenerii.

Wspólna pula ujęć (POOL), warianty różnią się hakiem, kolejnością i zakończeniem:
- A · Według Gemini — uśmiechnięty Mikołaj, trzask, rogaty kozioł zrzuca go ze sceny, JOULUPUKKI = CHRISTMAS GOAT,
  kamera w głąb teatru do drzwi chaty; akty w kolejności Gemini; na końcu szybki montaż i rogi pod czapką.
- B · Puk, puk — dzisiejsza Wigilia: Mikołaj w Finlandii puka do drzwi; dzieci otwierają, a w progu kozioł sprzed
  150 lat po piwo; cała opowieść wraca do tych samych drzwi („Are there any good children here?”).
- C · Mikołaj kontra kozioł — Gävle 2005: ktoś przebrany za Mikołaja strzela płonącą strzałą w słomianego kozła; zwrot:
  w Finlandii Mikołaj JEST kozłem; akty jak rundy; na końcu nowy kozioł stoi po dwóch dniach.
"""
import json
import math
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEMPO = 2.64          # słowa/s klonu lektora z przepisem teatru (Imam / Diuna, TEATR_TEMPO 1.06, 28.11.2026)
ODDECH, ODDECH_HAK = 0.6, 0.4
PAUZA = {"u": 1.1, "b": 1.4, "s": 1.8, "a": 2.3, "h": 1.0, "cut": 0.6}
KURTYNA_AKTU = 1.2    # dodatkowy czas na tytuł aktu na kurtynie (nachodzi na pauzę po ostatniej kwestii aktu)
KADR = {"PO": "plan ogólny", "PP": "plan pełny", "PŚ": "plan średni", "Z": "zbliżenie", "D": "detal", "TYT": "karta"}
SLOWNIE = {"1823": "eighteen twenty-three", "1863": "eighteen sixty-three", "1087": "ten eighty-seven",
           "1927": "nineteen twenty-seven", "1950": "nineteen fifty", "1966": "nineteen sixty-six", "2005": "two thousand five",
           "1930s": "nineteen thirties", "1800s": "eighteen hundreds", "300s": "three hundreds", "mid-1800s": "mid eighteen hundreds"}

# Dekoracje: id miejsca → (sceneria, podejście). Sceneria = rodzaj (trzy podejścia na rodzaj, Metoda 4).
MIEJSCA = {
    "scena": ("Teatr", "pusta scena teatru z kulisami, reflektor (hak A)"),
    "wies": ("Fińska wieś zimą", "1 · droga przez wieś o zmierzchu, domy w trzech planach, jazda bokiem"),
    "obora": ("Fińska wieś zimą", "2 · obora przy latarni: przebieranie (wnętrze gospodarskie, ciepłe światło)"),
    "jezioro": ("Fińska wieś zimą", "3 · zamarznięte jezioro nocą z zorzą na nitkach (plan ogólny, chłodne światło)"),
    "chata": ("Chata chłopska XIX w.", "1 · chata z zewnątrz nocą, drzwi z latarnią, zaspy"),
    "izba": ("Chata chłopska XIX w.", "2 · izba przy stole z resztkami uczty, beczka, świece"),
    "podworze": ("Chata chłopska XIX w.", "3 · podwórze z boku: stos drew, sanie, stodoła"),
    "pracownia": ("Pracownia", "biurko ludoznawcy XIX w. przy świecy, księgi"),
    "myra_port": ("Myra, IV w.", "1 · port w słońcu: białe domy, morze, łodzie"),
    "myra_noc": ("Myra, IV w.", "2 · nocna uliczka, dom ubogiego ojca z oknem"),
    "myra_izba": ("Myra, IV w.", "3 · wnętrze domu ojca: palenisko, pończochy na sznurku"),
    "sobor": ("Kościół", "1 · sala soboru: ławy biskupów, kolumny"),
    "krypta": ("Kościół", "2 · kościół w Myrze nocą, sarkofag; z tyłu łódź w porcie"),
    "dzielona": ("Teatr", "scena przedzielona w pół: lewo Myra w słońcu, prawo Finlandia w śniegu (Gemini 1:15)"),
    "dachy": ("Ameryka XIX w.", "1 · dachy Nowego Jorku z kominami nocą"),
    "oboz": ("Ameryka XIX w.", "2 · obóz wojskowy w śniegu, namioty, ognisko"),
    "drukarnia": ("Ameryka XIX w.", "3 · drukarnia z prasą (wnętrze)"),
    "ulica30": ("Miasto lat 30.", "ulica z plakatami i tramwajem"),
    "izba1900": ("Dom fiński ok. 1900–1920", "1 · izba z pierwszą choinką"),
    "szkola": ("Dom fiński ok. 1900–1920", "2 · sala szkolna z zabawą gwiazdkową, ławki"),
    "radio": ("Radio 1927", "studio radiowe w Helsinkach, mikrofon, lampka ON AIR"),
    "korva": ("Laponia", "1 · fjeldy w dzień, Korvatunturi w kształcie ucha"),
    "krag": ("Laponia", "2 · koło podbiegunowe latem 1950: budowa chaty"),
    "wioska": ("Laponia", "3 · Wioska Świętego Mikołaja zimą nocą, poczta, lampki"),
    "dom_dzis": ("Dzisiejsza Finlandia", "1 · dom z zewnątrz w Wigilię, świeczki w oknach"),
    "pokoj": ("Dzisiejsza Finlandia", "2 · pokój z choinką i drzwiami wejściowymi"),
    "ulica_dzis": ("Dzisiejsza Finlandia", "3 · ulica w zachodniej Finlandii 13 stycznia w dzień"),
    "gavle": ("Gävle, Szwecja", "plac nocą, olbrzymi kozioł ze słomy"),
    "laty": ("Teatr", "stół krawiecki teatru: lalki zszywane w jedną (finał)"),
}


def U(k, kadr, m, kw="", ev=(), gag=None, akcja=False, pauza="u", sek=None, plus=0.0, zn="", opis=""):
    return dict(k=k, kadr=kadr, m=m, kw=kw, ev=list(ev), gag=gag, akcja=akcja, pauza=pauza, sek=sek, plus=plus, zn=zn, opis=opis)


# ---------------------------------------------------------------- zapowiedź (6 s, ok. 10 cięć 0,4 / 0,7, Wytyczne 1.26)
ZAP_ZRODLA = {  # skrót: (źródło w filmie, co widać) — żadne źródło nie jest w haku tego wariantu
    "zap_stroj": ("stroj", "rogi wskakują chłopakowi na głowę"),
    "zap_stol": ("stol", "kozioł przechyla beczkę"),
    "zap_dzieci": ("dzieci", "kozioł ryczy pod stół, dzieci w krzyk"),
    "zap_zloto": ("zloto", "sakiewka złota leci przez okno"),
    "zap_policzek": ("policzek", "PLASK! na soborze"),
    "zap_bari": ("bari", "marynarze uciekają z relikwiami"),
    "zap_komin": ("ameryka", "Mikołaj utyka w kominie"),
    "zap_korva": ("korva", "góra-ucho porusza się"),
    "zap_gavle": ("gavle", "słomiany kozioł staje w płomieniach"),
    "zap_puk": ("puk", "pięść puka w drzwi w Wigilię"),
    "zap_futro": ("futro", "kosmaty Mikołaj ryczy na dzieci"),
}
ZAP_DL = [0.7, 0.4, 0.7, 0.4, 0.7, 0.4, 0.7, 0.4, 0.7, 1.0]


def zapowiedz(klucze, kw):
    out = []
    for i, (k, dl) in enumerate(zip(klucze, ZAP_DL)):
        zr, co = ZAP_ZRODLA[k]
        ost = i == len(klucze) - 1
        out.append(U(k, "PP", "zapowiedz", kw if i == 0 else "", sek=dl, zn="ZAPOWIEDŹ" if i == 0 else "",
                     opis=f"skrót ujęcia „{zr}”: {co}; uderzenie na cięciu" + ("; ściemnienie" if ost else "")
                     + (" · lektor od 0,2 s, kwestia biegnie przez całą zapowiedź" if i == 0 else "")))
    return out


def kurtyna(kw):
    return U("tytul", "TYT", "kurtyna", kw, pauza="h", sek=None, plus=0.6, zn="KURTYNA STARTU",
             opis="kurtyna rozsuwa się na tytuł teatru (ok. 3 s); na scenie stoi już bohater haka")


# ---------------------------------------------------------------- wspólna pula (akty I–IV)
POOL = {u["k"]: u for u in [
    # AKT I · Kozioł z drzwi (Finlandia, XIX w.)
    U("wies", "PO", "wies", "When Christmas ended, on the thirteenth of January, young men across Finland turned into goats.",
      [("Christmas ended", "słońce na nitce zjeżdża za las, wieś szarzeje"),
       ("young men", "trzech chłopaków wybiega z obory na drogę"),
       ("turned into goats", "skok za zaspę — wyskakują już w rogach")],
      gag="najmniejszy wyskakuje z rogami założonymi tyłem i poprawia je", zn="zawieszka „Finland, 1800s” (B)",
      opis="jazda bokiem przez wieś o zmierzchu, domy w trzech planach"),
    U("stroj", "PŚ", "obora", "They wore fur coats inside out, masks of birch bark, horns on their heads, and sometimes a sauna "
      "whisk for a tail.",
      [("inside out", "kożuch obraca się futrem na wierzch"), ("birch bark", "maska z kory opada na twarz"),
       ("horns", "rogi zjeżdżają na nitce i wskakują na głowę"), ("sauna whisk", "pęk brzozowych witek przypina się jako ogon")],
      gag="ogon-witka merda i chlasta sąsiada po nosie", opis="obora przy latarni, chłopak przebiera się na oczach widza"),
    U("drzwi", "PP", "chata", "Then they marched from house to house, pounding on doors and demanding whatever was left of the "
      "feast.",
      [("marched", "trzy kozły brną przez zaspy pod chatę"), ("pounding", "trzy uderzenia w drzwi, drzwi drżą"),
       ("demanding", "gospodarz uchyla drzwi — w szparze talerz z ośćmi")],
      gag="z dachu zsuwa się czapa śniegu prosto na kozły", akcja=True, plus=0.5, opis="chata nocą, latarnia nad drzwiami"),
    U("stol", "PŚ", "izba", "What they wanted most was something to drink, down to the cloudy dregs at the bottom of the barrel.",
      [("drink", "kozioł chwyta dzban ze stołu"), ("dregs", "przechyla beczkę i wlewa w siebie mętny osad")],
      gag="beknięcie gasi świecę na stole", akcja=True, plus=0.6, opis="izba, stół z resztkami uczty (szynka, zapiekanki, śledź)"),
    U("dzieci", "Z", "izba", "And if a house refused to share, the goats made sure to scare the children.",
      [("refused", "gospodyni zabiera półmisek sprzed rogów"), ("scare", "kozioł nachyla się pod stół i ryczy"),
       ("children", "dzieci z wrzaskiem uciekają spod stołu")],
      gag="kot przelatuje przez kadr i ląduje kozłowi na rogach", akcja=True, plus=0.5, opis="zbliżenie pod stołem"),
    U("psoty", "PO", "podworze", "Folklore remembers these goats as troublemakers who made mischief wherever they were turned "
      "away.",
      [("troublemakers", "stos drew się sypie"), ("mischief", "sanie same suną z górki"),
       ("turned away", "gospodarz z miotłą goni kozły w zaspę")],
      gag="sanie zabierają po drodze gospodarza", akcja=True, plus=0.6, opis="podwórze z boku chaty nocą"),
    U("maska", "Z", "chata", "Nobody was supposed to know which neighbour was hiding under the mask.",
      [("Nobody", "kozłowi zsuwa się z nosa maska z kory"), ("neighbour", "gospodarz mruży oczy — tabliczka MATTI?!"),
       ("mask", "kozioł wciska maskę na miejsce i ucieka")],
      gag="MATTI?! (inscenizacja; źródła: przebrani zostawali anonimowi)", opis="drzwi chaty od środka, latarnia"),
    U("zapis", "PŚ", "pracownia", "People wrote about these goats from the mid-1800s on, and the custom was probably much older.",
      [("wrote", "ludoznawca w okularach notuje przy świecy"), ("goats", "kozioł zagląda mu przez ramię"),
       ("custom", "CIĘCIE: zbliżenie kartki z rysunkiem kozła"), ("much older", "kartki przewijają się wstecz")],
      gag="kozioł zjada róg kartki z notatkami", opis="pracownia ludoznawcy"),
    U("koniec1", "PO", "jezioro", "Yet this pushy goat was destined to become the kindest gift-giver of Christmas, thanks to a bishop "
      "from the warm south.",
      [("pushy goat", "kozły idą po lodzie z kuflami"), ("gift-giver", "zorza rozwija się na nitkach"),
       ("bishop", "na horyzoncie zamiast księżyca wschodzi sylwetka mitry")],
      pauza="a", plus=KURTYNA_AKTU, zn="PĘTLA 1 · kurtyna „Act II · Who was the real Saint Nicholas?”",
      opis="zamarznięte jezioro nocą; kurtyna aktu zasuwa się w pauzie"),
    # AKT II · Prawdziwy Mikołaj (Myra, IV w.)
    U("myra", "PO", "myra_port", "In the 300s, a bishop named Nicholas lived in the port of Myra, in what is now Turkey.",
      [("300s", "słońce zjeżdża nad morze, łodzie się kołyszą"),
       ("Nicholas", "biskup z pastorałem wchodzi z lewej; podpis „Nicholas of Myra”"),
       ("Turkey", "tabliczka „Myra · today's Turkey”")],
      gag="mewa siada mu na mitrze", opis="port w słońcu"),
    U("ojciec", "PP", "myra_noc", "Legend says a poor man in town had three daughters and no money for their dowries.",
      [("three daughters", "trzy głowy wyskakują w oknie jedna nad drugą"),
       ("no money", "ojciec odwraca pustą sakiewkę")],
      gag="z sakiewki wylatują mole", opis="nocna uliczka, dom z oknem"),
    U("zloto", "PŚ", "myra_noc", "So Nicholas crept up at night, tossed a bag of gold through their window, and slipped away.",
      [("crept", "biskup na palcach, pastorał zahacza o pranie"), ("gold", "sakiewka leci łukiem przez okno — brzdęk"),
       ("slipped away", "biskup chowa się za róg")],
      gag="pranie ciągnie się za pastorałem", akcja=True, plus=0.4, opis="ta sama uliczka, ciemniej, księżyc"),
    U("ponczochy", "Z", "myra_izba", "In later retellings, the gold landed in stockings drying by the fire.",
      [("later retellings", "druga sakiewka wpada przez okno"),
       ("stockings", "ląduje w pończosze nad paleniskiem, pończocha napina się")],
      gag="trzecia sakiewka trafia śpiącego ojca w głowę — BONK", plus=0.6, opis="wnętrze domu ojca, palenisko"),
    U("policzek", "PŚ", "sobor", "Another, much later legend claims he slapped a heretic in the middle of a church council.",
      [("much later legend", "biskupi w ławach kiwają się nad zwojami"),
       ("slapped", "Mikołaj robi zamach — PLASK!, tabliczka SLAP!"),
       ("church council", "biskupi łapią się za mitry")],
      gag="heretyk kręci się jak bąk", akcja=True, plus=0.6, opis="sala soboru (legenda, nie fakt — kwestia to mówi)"),
    U("bari", "PO", "krypta", "Even his bones had adventures: in 1087, sailors from Bari carried them off to Italy.",
      [("bones", "marynarze unoszą wieko sarkofagu"), ("sailors", "biegną z relikwiarzem do łodzi, mnich goni ich z miotłą"),
       ("Italy", "łódź odpływa, żagiel łopocze")],
      gag="mnich rzuca za łodzią sandałem", akcja=True, plus=1.0, opis="kościół w Myrze nocą, z tyłu port"),
    U("swiety", "PŚ", "myra_port", "Over the centuries, Nicholas became Europe's favourite saint of children and of secret gifts.",
      [("centuries", "kartki kalendarza zjeżdżają na nitce"), ("children", "dzieci biegną za biskupem"),
       ("secret gifts", "biskup chowa prezent za plecami")],
      gag="dziecko zagląda mu za plecy i wyjmuje prezent", opis="port, inna pora: złota godzina"),
    U("zderzenie", "PO", "dzielona", "So now winter had two visitors: a saint who gave in secret, and a goat who took out loud.",
      [("two visitors", "kurtyna środkowa dzieli scenę: lewo Myra, prawo śnieg"),
       ("saint", "lewa połowa: Mikołaj podrzuca monetę"), ("goat", "prawa połowa: kozioł łapie ją zębami")],
      gag="kozioł beka; Mikołaj grozi mu pastorałem przez szparę", opis="podział ekranu teatrzyku na pół (Gemini 1:15)"),
    U("koniec2", "PO", "dzielona", "Then the bishop went on a very long trip, to America, and came back with a new name, a new "
      "body and a new coat.",
      [("long trip", "biskup wsiada na statek, który odjeżdża za kulisy"), ("America", "statek wraca z drugiej strony"),
       ("new name", "na burcie tabliczka NICHOLAS przekręca się na SANTA CLAUS"),
       ("new coat", "wysiada krępy Mikołaj w futrze")],
      pauza="a", plus=KURTYNA_AKTU, zn="PĘTLA 2 · kurtyna „Act III · How did the goat get a red coat?”",
      opis="ta sama przedzielona scena; kurtyna aktu w pauzie"),
    # AKT III · Zmiana maski (Ameryka → Finlandia)
    U("ameryka", "PO", "dachy", "In America, Saint Nicholas became Santa Claus, and in 1823 a poem gave him a sleigh, eight "
      "reindeer and a chimney.",
      [("Santa Claus", "biskup wchodzi za komin, wychodzi Mikołaj w futrze"), ("sleigh", "sanie zjeżdżają na nitkach"),
       ("reindeer", "renifery wyskakują po kolei"), ("chimney", "Mikołaj wskakuje w komin i utyka")],
      gag="renifery ciągną go za nogi z komina", akcja=True, plus=0.5, opis="dachy Nowego Jorku nocą"),
    U("oboz", "PO", "oboz", "In 1863, the cartoonist Thomas Nast drew him bringing presents to Union soldiers in the Civil War.",
      [("Thomas Nast", "z boku Nast przy desce kreślarskiej; podpis „Thomas Nast”"),
       ("presents", "sanie lądują w obozie i przewracają namiot"), ("soldiers", "żołnierze łapią lecące skarpety")],
      gag="żołnierz z przewróconego namiotu wychodzi w skarpecie na głowie", akcja=True, plus=0.4, opis="obóz w śniegu"),
    U("drukarnia", "PŚ", "drukarnia", "Over the next twenty years, Nast's Santa grew rounder and jollier, and his coat turned "
      "from tan to red.",
      [("rounder", "lalka Mikołaja nadyma się"), ("jollier", "uśmiech rośnie od ucha do ucha"),
       ("red", "prasa zjeżdża — płaszcz z brązowego robi się czerwony")],
      gag="guzik odskakuje i trafia drukarza w czoło", plus=1.0, opis="drukarnia z prasą"),
    U("reklamy", "PO", "ulica30", "By the 1930s, magazine ads had printed that cheerful red Santa everywhere, and the whole "
      "world copied him.",
      [("ads", "plakaty spadają po kolei na ścianę"), ("everywhere", "plakaty oklejają przejeżdżający tramwaj"),
       ("copied", "z drzwi wychodzi dziesięciu jednakowych Mikołajów")],
      gag="dziesiąty Mikołaj jest za mały i biegnie za resztą", opis="ulica lat 30. (bez cudzych znaków towarowych)"),
    U("fin_zmiana", "PŚ", "izba1900", "Back in Finland, the goat changed jobs too: instead of taking food, the Christmas goat "
      "started bringing gifts.",
      [("changed jobs", "kozioł odkłada kufel"), ("taking food", "sięga po szynkę — gospodyni klepie go w łapę"),
       ("bringing gifts", "wyjmuje z worka paczkę")],
      gag="paczka jest owinięta w jego stary kożuch", opis="izba fińska ok. 1900 z pierwszą choinką"),
    U("futro", "PP", "szkola", "A century ago, Finnish Santa still came in a shaggy fur coat, and he made a point of scaring "
      "the kids before any gifts.",
      [("fur coat", "drzwi sali otwiera kosmaty Mikołaj w kożuchu"), ("scaring", "ryczy — dzieci uciekają na ławki"),
       ("gifts", "wyjmuje paczki, dzieci wracają ostrożnie")],
      gag="najmniejsza dziewczynka ryczy na niego głośniej", akcja=True, plus=0.5, opis="szkolna zabawa gwiazdkowa ok. 1920"),
    U("radio", "PŚ", "radio", "Then, in 1927, a radio host known as Uncle Markus told Finnish children where Santa really lived.",
      [("1927", "zapala się lampka ON AIR"), ("Uncle Markus", "podpis „Uncle Markus”"),
       ("really lived", "fale radiowe na nitkach płyną przez kadr")],
      gag="chłopiec przy radiu podskakuje i przewraca krzesło", opis="studio radiowe 1927"),
    U("korva", "PO", "korva", "His home was Korvatunturi, the Ear Fell, where Santa could hear every child's wish.",
      [("Korvatunturi", "fjeld wyrasta zza horyzontu"), ("Ear Fell", "zbocze składa się w kształt ucha i drga"),
       ("every child's wish", "głosiki „PONY!”, „SLED!” wlatują do ucha")],
      gag="ostatni głosik woła „MULLED WINE!” — w rogu sceny kozioł podnosi głowę", opis="fjeldy Laponii w dzień"),
    U("nagranie", "Z", "radio", "No recording of that broadcast survives, yet Santa's new address stuck for good.",
      [("recording", "pusta płyta kręci się na talerzu"), ("survives", "wujek Markus wzrusza ramionami"),
       ("stuck", "tabliczka KORVATUNTURI przykleja się do ściany z plaśnięciem")],
      gag="tabliczka odkleja się jednym rogiem i Markus dociska ją łokciem", opis="radio z bliska"),
    U("koniec3", "PO", "korva", "Santa now had a red coat, reindeer and an address. Then why does Finland still call him a goat?",
      [("red coat", "Mikołaj w czerwieni wjeżdża na sanie pod ucho"), ("reindeer", "renifery parskają"),
       ("goat", "na śniegu jego cień ma rogi")],
      pauza="a", plus=KURTYNA_AKTU, zn="PĘTLA 3 · kurtyna „Act IV · Why is he still a goat?”",
      opis="fjeldy o zmierzchu (inne światło niż „korva”); kurtyna aktu w pauzie"),
    # AKT IV · Dzisiejszy paradoks
    U("roosevelt", "PO", "krag", "In 1950, Eleanor Roosevelt visited the Arctic Circle near Rovaniemi, and locals built her a "
      "cabin in under two weeks.",
      [("Eleanor Roosevelt", "wysiada z auta; podpis „Eleanor Roosevelt”"),
       ("Arctic Circle", "na śniegu biała linia koła podbiegunowego, Eleanor staje nad nią okrakiem"),
       ("cabin", "cieśle wbijają gwoździe w przyspieszonym tempie, chata rośnie"),
       ("two weeks", "kalendarz na nitce zrzuca kartki")],
      gag="ostatni cieśla przybija sobie rękaw do ściany", akcja=True, plus=0.5, opis="koło podbiegunowe latem 1950"),
    U("wioska", "PŚ", "wioska", "That cabin grew into Santa Claus Village, where letters to Santa arrive from all over the world.",
      [("Santa Claus Village", "wokół chaty wyrastają domki z lampkami"), ("letters", "worki listów spadają z nieba")],
      gag="elf-listonosz znika pod workiem, wystaje tylko czapka", opis="wioska zimą nocą, poczta"),
    U("puk", "PP", "dom_dzis", "And on Christmas Eve, Joulupukki still does what the goats once did: he walks up to the house "
      "and knocks.",
      [("Christmas Eve", "w oknach zapalają się świeczki"), ("goats once did", "na śniegu za nim przez chwilę cień z rogami"),
       ("knocks", "puk, puk, puk")], opis="dzisiejszy dom z zewnątrz w Wigilię"),
    U("grzeczne", "PŚ", "pokoj", "Then he asks the question every Finnish child knows: are there any good children here?",
      [("question", "Mikołaj staje w drzwiach z workiem"), ("good children", "dzieci podnoszą ręce")],
      gag="tata też podnosi rękę, mama ściąga mu ją w dół", opis="dzisiejszy pokój z choinką"),
    U("nazwa", "Z", "pokoj", "His look is American and his kindness comes from a bishop, but his name still means Christmas goat.",
      [("American", "czerwony płaszcz błyska"), ("bishop", "na moment w dłoni pastorał zamiast laski"),
       ("Christmas goat", "tabliczka JOULUPUKKI obraca się na CHRISTMAS GOAT")], opis="Mikołaj w drzwiach z bliska"),
    U("nuutti_dzis", "PP", "ulica_dzis", "And every thirteenth of January, children in western Finland still dress up as goats "
      "and go knocking.",
      [("children", "dzieci w papierowych rogach biegną ulicą"), ("go knocking", "pukają; pani w drzwiach daje cukierki")],
      gag="najmniejszy wyciąga kubek po grzane wino — dostaje dziecięce glögi bez alkoholu i krzywi się",
      opis="ulica w zachodniej Finlandii w dzień"),
    U("gavle", "PO", "gavle", "Across the sea in Sweden, Gävle builds a giant straw goat each Christmas, and thirty of them have "
      "burned since 1966.",
      [("straw goat", "na placu wyrasta olbrzymi kozioł ze słomy"), ("burned", "zapala się — płomienie, strażak biegnie"),
       ("1966", "licznik na nitce przeskakuje do 30")],
      gag="strażak gasi pożar jednym wiaderkiem", akcja=True, plus=0.6, opis="plac w Gävle nocą"),
    U("jezyk", "PŚ", "dzielona", "Advertising smoothed the goat away, but the Finnish language quietly kept it.",
      [("Advertising", "plakat z Mikołajem zjeżdża na kozła"), ("language", "spod plakatu wystają rogi")],
      gag="kozioł przegryza plakat i wychyla głowę", pauza="b", opis="przedzielona scena po raz drugi (inna pora: noc)"),
]}

# ---------------------------------------------------------------- warianty


def wariant_a():
    """A · Według Gemini: kolejność i obrazy z rozmowy reżysera z Gemini (2.12), z poprawionymi faktami."""
    hak = [
        U("a_usmiech", "PŚ", "scena", "Everyone knows this Santa: red, round and generous.",
          [("Everyone", "szybki najazd na uśmiechniętego Mikołaja"), ("round", "klepie się po brzuchu"),
           ("generous", "rzuca paczki w stronę widza")],
          pauza="cut", zn="HAK (Gemini 0:00–0:04, bez zapowiedzi i kurtyny)",
          opis="lektor od 0,2 s; papierowy Mikołaj na scenie teatrzyku; na końcu TRZASK"),
        U("a_koziol", "Z", "scena", "But in Finland, his name is Joulupukki, and that literally means Christmas goat.",
          [("But", "twarde cięcie z trzaskiem: rogaty kozioł zrzuca Mikołaja ze sceny"),
           ("Joulupukki", "na nitce zjeżdża tabliczka JOULUPUKKI"), ("Christmas goat", "druga tabliczka „= CHRISTMAS GOAT”")],
          gag="kozioł gryzie róg tabliczki", akcja=True, pauza="h", zn="PIERWSZY KONFLIKT",
          opis="kozioł na tle śniegu i chaty (Gemini 0:04–0:12)"),
        U("a_drzwi", "PP", "chata", "Ages before the red suit, these goats didn't bring gifts. They banged on your door and "
          "demanded them.",
          [("red suit", "kamera jedzie w głąb warstw teatru: las, wieś, chata"),
           ("banged", "CIĘCIE: trzy kozły w skórach walą kijem w drzwi"),
           ("demanded", "CIĘCIE: drzwi się uchylają, kozioł wyrywa szynkę")],
          gag="z dachu zsuwa się czapa śniegu na kozły", akcja=True, pauza="h", plus=0.4,
          opis="dynamiczny najazd w głąb teatru do drzwi chaty, cięcia co 3–4 s (Gemini 0:12–0:25); kij tylko do walenia w drzwi"),
        U("a_pytanie", "PO", "wies", "Here's how a horned winter beast that came for your leftovers became the world's friendliest "
          "gift-giver.",
          [("horned winter beast", "kozły odchodzą drogą z łupem"), ("leftovers", "szynka wypada z worka w zaspę"),
           ("gift-giver", "nad wsią zjeżdża czerwona czapka na nitce")],
          pauza="s", zn="HOOK · obietnica (Gemini)", opis="droga przez wieś; ściemnienie i zawieszka „Finland, 1800s”"),
    ]
    zap = zapowiedz(["zap_stol", "zap_zloto", "zap_dzieci", "zap_bari", "zap_komin", "zap_policzek", "zap_korva",
                     "zap_futro", "zap_gavle", "zap_puk"],
                    "Before Finland's Santa brought presents, he was a goat banging on doors for beer.")
    akt1 = ["stroj", "stol", "dzieci", "psoty", "maska", "zapis", "koniec1"]
    akt2 = ["myra", "ojciec", "zloto", "ponczochy", "policzek", "zderzenie", "koniec2"]
    akt3 = ["ameryka", "oboz", "drukarnia", "reklamy", "fin_zmiana", "futro", "radio", "korva", "koniec3"]
    akt4 = ["roosevelt", "wioska", "puk", "grzeczne", "nazwa", "gavle", "jezyk"]
    final = [
        U("a_mont1", "PŚ", "montaz", "A bishop from Turkey, a beer-hungry goat and an American cartoon: Finland's Santa is "
          "stitched together from all three.", sek=1.8, zn="FINAŁ · montaż (Gemini 4:50–5:15)",
          opis="skrót ujęcia „zloto”: sakiewka leci przez okno; lektor biegnie przez cały montaż"),
        U("a_mont2", "PŚ", "montaz", sek=2.2, opis="skrót ujęcia „stol”: kozioł przechyla beczkę"),
        U("a_mont3", "PŚ", "montaz", sek=1.7, opis="skrót ujęcia „drukarnia”: płaszcz robi się czerwony"),
        U("a_mont4", "PŚ", "montaz", sek=2.6, opis="stół krawiecki: igła z nitką zszywa biskupa, kozła i Mikołaja w jedną lalkę"),
        U("a_czapka", "Z", "dom_dzis", "He may wear red now, but in Finland, Santa is still a goat at the door.",
          [("red", "Joulupukki w drzwiach mruga"), ("goat", "uchyla czapki — wyskakują dwa małe rogi")],
          gag="rogi pod czapką; twarde cięcie bez wygaszania", pauza="cut", plus=0.6, zn="PUENTA",
          opis="dzisiejsze drzwi z bliska; koniec na geście, kurtyna na ostatniej klatce"),
    ]
    return ("A · Według Gemini", hak
            + [POOL[k] for k in akt1 + akt2 + akt3 + akt4] + final,
            "Finland's Santa Was No Saint — His Name Means 'Christmas Goat'",
            "Po lewej uśmiechnięty papierowy Mikołaj, po prawej rogaty kozioł w czerwonej czapce z kopytem na drzwiach; "
            "napis NOT A SAINT (miniatura z rozmowy z Gemini)",
            "Mikołaj zrzucony ze sceny przez kozła i tabliczka CHRISTMAS GOAT w 0:15")


def wariant_b():
    """B · Puk, puk: te same drzwi na początku i na końcu."""
    hak = [
        U("b_wigilia", "PO", "pokoj", "On Christmas Eve in Finland, Santa doesn't come down the chimney. He knocks on the front "
          "door.",
          [("Christmas Eve", "świeczki zapalają się w oknie"), ("chimney", "z komina sypie się sadza na pusty dywan"),
           ("knocks", "PUK, PUK, PUK — dzieci biegną do drzwi")],
          pauza="h", zn="HAK", opis="dzisiejszy pokój z choinką i drzwiami; dziewczynka sięga do klamki"),
        U("b_prog", "PP", "pokoj", "But open that door a hundred and fifty years ago, and the visitor had horns, and came to take, "
          "not to give.",
          [("open", "drzwi się otwierają, wpada zamieć"),
           ("hundred and fifty years", "światło z ciepłego robi się sine, za progiem XIX-wieczna wieś"),
           ("horns", "w progu kozioł w kożuchu i masce z kory"),
           ("take", "wpycha się z pustym kubkiem prosto do parującego garnka grzanego wina; dzieci uciekają pod stół, tata "
                    "zastawia drogę miotłą")],
          gag="kozioł grzecznie odbiera tacie miotłę i wiesza ją na wieszaku", akcja=True, pauza="h", plus=0.5,
          zn="PIERWSZY KONFLIKT", opis="ten sam pokój; kozioł z XIX w. wchodzi w dzisiejszy dom"),
        U("b_nazwa", "PŚ", "pokoj", "Finland never forgot that goat. Its Santa is still called Joulupukki, which means Christmas "
          "goat.",
          [("never forgot", "kozioł chlipie grzane wino prosto z chochli"), ("Joulupukki", "tabliczka JOULUPUKKI na nitce"),
           ("Christmas goat", "drugi kozioł wpada przez okno, mama okłada go ręcznikiem")],
          gag="kozioł z garnkiem grzanego wina pod pachą kłania się w drzwiach jak gość", akcja=True, pauza="h", plus=0.4,
          opis="ten sam pokój"),
        U("b_pytanie", "PO", "dom_dzis", "How did a greedy goat turn into the kindest visitor of the year?",
          [("greedy goat", "kozły wychodzą w śnieżycę, garnek paruje im w rękach"), ("kindest visitor", "drzwi się zamykają, świeczka w oknie migocze"),
           ("year", "ściemnienie; na nitce zjeżdża zawieszka „Finland, 1800s”")],
          pauza="s", plus=1.0, zn="HOOK · pytanie", opis="dom z zewnątrz; ściemnienie i zawieszka „Finland, 1800s” — bez kurtyny"),
    ]
    zap = zapowiedz(["zap_stroj", "zap_stol", "zap_zloto", "zap_dzieci", "zap_bari", "zap_komin", "zap_policzek",
                     "zap_korva", "zap_gavle", "zap_futro"],
                    "Finland's Santa knocks on the front door. The first one who knocked was a goat.")
    zm = dict(POOL["zderzenie"], kw="So now winter had two visitors: a saint who came quietly through the window, and a goat "
              "who pounded on the door.",
              ev=[("two visitors", "kurtyna środkowa dzieli scenę: lewo Myra, prawo śnieg"),
                  ("window", "lewa połowa: sakiewka wpada przez okno"), ("door", "prawa połowa: kozioł wali w drzwi")])
    akt1 = ["wies", "stroj", "drzwi", "stol", "psoty", "maska", "koniec1"]
    akt2 = ["myra", "ojciec", "zloto", "ponczochy", "policzek", "bari"]
    akt3 = ["ameryka", "oboz", "drukarnia", "fin_zmiana", "futro", "radio", "korva", "koniec3"]
    akt4 = ["roosevelt", "wioska", "nuutti_dzis", "gavle", "puk", "grzeczne", "nazwa"]
    final = [
        U("b_koniec", "Z", "pokoj", "So if someone knocks on your door this Christmas Eve, check for horns.",
          [("knocks", "puk, puk"), ("horns", "Joulupukki uchyla czapki — wyskakują dwa małe rogi")],
          gag="rogi pod czapką; twarde cięcie", pauza="cut", plus=0.8, zn="PUENTA",
          opis="te same drzwi co w haku; koniec na geście, kurtyna na ostatniej klatce"),
    ]
    foto = U("foto", "PŚ", "chata", "In 1928, though, a folklorist's camera caught a few of them anyway.",
             [("1928", "nad sceną zjeżdża na nitkach pusta rama fotografii"),
              ("camera", "BŁYSK magnezji: prawdziwe zdjęcie nuuttipukki z 1928 na cały kadr przez ok. 1,8 s (Ken Burns, "
                         "Gemini: ostry akcent 1–2 s; do zgody na pobranie — do tego czasu karta zastępcza)"),
              ("anyway", "z powrotem w teatrze: kozioł zasłania twarz kopytem")],
             gag="kozioł robi do zdjęcia minę z wywalonym językiem", plus=1.8,
             opis="chata nocą; fakt: zdjęcia Toivo Kaukoranta, 1928, Lunkaa (Tammela) — Public Domain Review")
    rows = (zap + [kurtyna("And it didn't come with presents.")] + hak + [POOL[k] for k in akt1[:-1]] + [foto, POOL[akt1[-1]]]
            + [POOL[k] for k in akt2]
            + [zm, POOL["koniec2"]] + [POOL[k] for k in akt3 + akt4] + final)
    return ("B · Puk, puk (wybór reżysera 2.12: grzane wino zamiast piwa)", rows, "Before Santa, a Goat Knocked on Your Door",
            "Nocne drzwi w świetle z wnętrza: w progu wielki kozioł w masce z kory z parującym kubkiem grzanego wina, przy nim "
            "przerażone dziecko; tabliczka MULLED WINE?! (zbliżenie, biały obrys)",
            "kozioł w progu dzisiejszego domu w 0:15")


def wariant_c():
    """C · Mikołaj kontra kozioł: Gävle 2005 na start, akty jak rundy, koniec — kozioł wraca."""
    hak = [
        U("c_gavle1", "PO", "gavle", "December 2005, Sweden: someone dressed as Santa Claus creeps up on a giant straw goat.",
          [("2005", "zawieszka „Gävle, Sweden, 2005”"), ("Santa Claus", "Mikołaj z łukiem skrada się za piernikowym ludzikiem"),
           ("giant straw goat", "kamera odjeżdża: kozioł wysoki na kilka pięter")],
          gag="piernikowy ludzik niesie kołczan i potyka się o własne nogi", pauza="h", zn="HAK", opis="plac w Gävle nocą"),
        U("c_gavle2", "PP", "gavle", "He brought a gingerbread man and flaming arrows, and by morning only the goat's steel frame "
          "was left.",
          [("gingerbread man", "ludzik podaje płonącą strzałę"), ("flaming arrows", "strzała leci i trafia — płomień"),
           ("steel frame", "kozioł zapada się do stalowego szkieletu")],
          gag="Mikołaj i ludzik przybijają piątkę i uciekają w dwie strony", akcja=True, pauza="h", plus=0.6,
          zn="PIERWSZY KONFLIKT", opis="ten sam plac, ogień"),
        U("c_gavle3", "PŚ", "gavle", "The town has built that goat every Christmas since 1966, and thirty of them have gone up in "
          "flames.",
          [("built", "kozioł odrasta ze słomy"), ("thirty", "licznik na nitce przeskakuje do 30"),
           ("flames", "znów płonie; strażak biegnie z wiaderkiem")],
          gag="strażak gasi wszystko jednym wiaderkiem", akcja=True, pauza="h", plus=0.4, opis="plac rano"),
        U("c_zwrot", "Z", "scena", "It looks like Santa against the goat. But in Finland, Santa is the goat: his name, Joulupukki, "
          "means Christmas goat.",
          [("Santa against the goat", "Mikołaj z łukiem odwraca się do kamery"), ("is the goat", "wskakują mu rogi"),
           ("Joulupukki", "tabliczka JOULUPUKKI = CHRISTMAS GOAT")],
          gag="Mikołaj zezuje na własne rogi", pauza="h", opis="pusta scena, reflektor"),
        U("c_pytanie", "PO", "wies", "So who wore the horns first, and how did they end up under a red hat?",
          [("horns first", "zmierzch nad wsią, kozły w oddali"), ("red hat", "czerwona czapka spada z nieba na zaspę")],
          pauza="s", zn="HOOK · pytanie", opis="ściemnienie i zawieszka „Finland, 1800s” — bez kurtyny"),
    ]
    zap = zapowiedz(["zap_stroj", "zap_stol", "zap_dzieci", "zap_zloto", "zap_policzek", "zap_bari", "zap_komin",
                     "zap_korva", "zap_futro", "zap_puk"],
                    "Santa against a giant goat: a feud of saints, beer, cartoons and flaming arrows.")
    akt1 = ["stroj", "drzwi", "stol", "dzieci", "psoty", "maska", "koniec1"]
    akt2 = ["myra", "ojciec", "zloto", "ponczochy", "policzek", "bari", "zderzenie", "koniec2"]
    akt3 = ["ameryka", "oboz", "drukarnia", "reklamy", "fin_zmiana", "futro", "radio", "korva", "koniec3"]
    akt4 = ["roosevelt", "puk", "grzeczne", "nazwa", "nuutti_dzis"]
    final = [
        U("c_nowy", "PO", "gavle", "As for Gävle, two days after the 2005 fire, a brand-new goat was already standing.",
          [("Gävle", "plac w Gävle w dzień, zgliszcza"), ("two days", "kalendarz zrzuca dwie kartki"),
           ("brand-new goat", "nowy kozioł wyrasta ze słomy")], pauza="b", opis="plac w dzień (trzecie podejście do Gävle)"),
        U("c_koniec", "Z", "dom_dzis", "You can burn the goat, but in Finland, he simply changed coats and kept knocking.",
          [("burn", "Joulupukki w drzwiach z workiem"), ("changed coats", "mruga i uchyla czapki — rogi"),
           ("knocking", "puk, puk")], gag="rogi pod czapką; twarde cięcie", pauza="cut", plus=0.6, zn="PUENTA",
          opis="dzisiejsze drzwi; koniec na geście, kurtyna na ostatniej klatce"),
    ]
    curt = {"koniec1": "Round II · Who was the real Saint Nicholas?", "koniec2": "Round III · How did the goat get a red coat?",
            "koniec3": "Round IV · Why is he still a goat?"}
    rows = []
    for k in akt1 + akt2 + akt3 + akt4:
        u = dict(POOL[k])
        if k in curt:
            u["zn"] = re.sub(r"„Act [IV]+ · [^”]*”", "„" + curt[k] + "”", u["zn"])
        rows.append(u)
    return ("C · Mikołaj kontra kozioł", zap + [kurtyna("Guess which one is the saint.")] + hak + rows + final,
            "Santa Claus vs the Christmas Goat",
            "Po lewej Mikołaj z bliska z napiętym łukiem i płonącą strzałą (biały obrys, zła mina), po prawej olbrzymi "
            "słomiany kozioł w płomieniach na nocnym placu; tabliczka WHY?!",
            "Mikołaj strzela płonącą strzałą do kozła w 0:15")


# ---------------------------------------------------------------- liczenie i kontrole


def slowa(kw):
    t = kw
    for k, v in sorted(SLOWNIE.items(), key=lambda kv: -len(kv[0])):
        t = t.replace(k, v)
    return re.findall(r"[A-Za-zÀ-ž']+", t)


def czasy(u):
    """Długość ujęcia i chwile wydarzeń (od początku ujęcia)."""
    hak = u["pauza"] in ("h", "cut") or u["k"] == "tytul"
    start = 0.2 if u["k"] == "tytul" or u["m"] == "zapowiedz" else (ODDECH_HAK if hak else ODDECH)
    w = slowa(u["kw"])
    mowa = len(w) / TEMPO
    if u["sek"] is not None:
        dl = u["sek"]
    else:
        dl = start + mowa + PAUZA[u["pauza"]] + u["plus"]
    chwile = []
    low = u["kw"].lower()
    for slowo, co in u["ev"]:
        i = low.find(slowo.lower())
        assert i >= 0, (u["k"], slowo)
        n = len(slowa(u["kw"][:i]))
        chwile.append((round(start + n / TEMPO, 1), slowo, co))
    if u["gag"]:
        chwile.append((round(start + mowa + 0.3, 1), None, "GAG: " + u["gag"]))
    if u["pauza"] == "a":
        chwile.append((round(start + mowa + 0.9, 1), "", "kurtyna aktu zasuwa się, na niej tytuł-pytanie"))
    return round(dl, 1), round(start, 1), round(mowa, 1), chwile


def plan(rows):
    out, t = [], 0.0
    for i, u in enumerate(rows):
        dl, start, mowa, chwile = czasy(u)
        if out and u["m"] not in ("zapowiedz", "montaz") and abs(dl - out[-1]["dl"]) < 0.25:
            dl = round(out[-1]["dl"] + 0.3, 1)  # sąsiednie ujęcia różnią się co najmniej o ¼ s (Rytm 2)
        # Gemini: cięcie co 3–5 s → ujęcie z kwestią dłuższe niż 5 s dostaje cięcia (zmiana planu) na słowach najbliżej
        # równych odcinków; pętla, bo ujęcie może już mieć cięcie wpisane ręcznie
        n = math.ceil(dl / 5) - 1 - sum("CIĘCIE" in c[2] for c in chwile)
        if u["kw"] and u["m"] not in ("zapowiedz", "montaz") and n > 0:
            for cel in [dl * (i + 1) / (n + 1) for i in range(n)]:
                kand = [j for j, c in enumerate(chwile) if c[1] and "CIĘCIE" not in c[2] and 1.0 < c[0] < dl - 1.0]
                if kand:
                    j = min(kand, key=lambda j: abs(chwile[j][0] - cel))
                    t_, w_, co_ = chwile[j]
                    chwile[j] = (t_, w_, "CIĘCIE na inny plan: " + co_)
        out.append(dict(u, nr=i + 1, t0=round(t, 1), dl=dl, start=start, mowa=mowa, chwile=chwile))
        t += dl
    return out


def tc(t):
    return f"{int(t // 60)}:{t % 60:04.1f}"


def kontrole(p):
    total = p[-1]["t0"] + p[-1]["dl"]
    akcje = [(u["t0"] + (min(c[0] for c in u["chwile"] if c[1]) if any(c[1] for c in u["chwile"]) else 0), u["k"])
             for u in p if u["akcja"]]
    pierwsza = akcje[0][0] if akcje else None
    przed3 = [a for a in akcje if a[0] < 180]
    luki = [b[0] - a[0] for a, b in zip([(0, "")] + przed3, przed3 + [(180, "")])]
    # dekoracje w oknach 120 s
    def sceneria(u):
        return None if u["m"] in ("zapowiedz", "kurtyna", "montaz") else u["m"]
    okna = []
    s = 0.0
    while s + 120 <= total + 0.01:
        sety = {sceneria(u) for u in p if u["t0"] < s + 120 and u["t0"] + u["dl"] > s} - {None}
        okna.append((s, len(sety)))
        s += 10
    min_okno = min(okna, key=lambda x: x[1]) if okna else (0, 0)
    # gagi
    gagi = [u["t0"] + c[0] for u in p for c in u["chwile"] if c[1] is None]
    luki_gag = [b - a for a, b in zip([0] + gagi, gagi + [total])]
    # Gemini: kadr bez zmiany najwyżej ok. 4–5 s (cięcie, wydarzenie albo gag)
    statyczne = []
    for u in p:
        pkt = sorted([0.0] + [c[0] for c in u["chwile"]] + [u["dl"]])
        najd = max(b - a for a, b in zip(pkt, pkt[1:]))
        if najd > 4.5:
            statyczne.append((u["nr"], u["k"], round(najd, 1)))
    # rytm (Wytyczne 1.9): samotne krótkie, trzy równe, kwestia bez dwóch wydarzeń
    rytm = []
    ciało = [u for u in p if u["m"] not in ("zapowiedz", "montaz")]
    for a, b, c in zip(ciało, ciało[1:], ciało[2:]):
        if b["dl"] < 3 and a["dl"] > 6 and c["dl"] > 6:
            rytm.append(f"samotne krótkie ujęcie {b['nr']} {b['k']} ({b['dl']} s)")
        if max(a["dl"], b["dl"], c["dl"]) - min(a["dl"], b["dl"], c["dl"]) <= 0.6:
            rytm.append(f"trzy równe {a['nr']}–{c['nr']} ({a['dl']}/{b['dl']}/{c['dl']} s)")
    for u in ciało:
        if u["kw"] and u["k"] != "tytul" and sum(1 for c in u["chwile"] if c[1] is not None) < 2:
            rytm.append(f"kwestia bez dwóch wydarzeń: {u['nr']} {u['k']}")
    zmiany_1min = len({u["m"] for u in p if u["t0"] < 60} - {"zapowiedz", "kurtyna", "montaz"})
    ciecia = sorted([u["t0"] for u in p] + [u["t0"] + c[0] for u in p for c in u["chwile"] if "CIĘCIE" in c[2]] + [total])
    odstepy = [b - a for a, b in zip(ciecia, ciecia[1:])]
    najdl = sorted(((round(b - a, 1), tc(a)) for a, b in zip(ciecia, ciecia[1:])), reverse=True)[:4]
    return dict(total=total, pierwsza=pierwsza, przed3=len(przed3), luka=max(luki) if luki else 999, okno=min_okno,
                gagi=len(gagi), luka_gag=max(luki_gag), statyczne=statyczne, rytm=rytm, ujec=len(p),
                ciecie_sr=sum(odstepy) / len(odstepy), ciecie_max=max(odstepy), najdl=najdl,
                slow=sum(len(slowa(u["kw"])) for u in p), zmiany_1min=zmiany_1min,
                petle=[(u["t0"], u["zn"]) for u in p if "PĘTLA" in u["zn"] or "pytanie" in u["zn"]])


def opis_ujecia(u):
    kw = u["kw"]
    czesci = [u["opis"]] if u["opis"] else []
    for t, slowo, co in u["chwile"]:
        czesci.append(f"{t:.1f} s".replace(".", ",") + (f" »{slowo}«: " if slowo else " po kwestii: ") + co)
    if u["akcja"]:
        czesci.append("AKCJA")
    return " · ".join(czesci) if kw or u["chwile"] else (u["opis"] or "")


def main():
    wszystkie = {"a": wariant_a, "b": wariant_b, "c": wariant_c}
    wybrane = [a for a in sys.argv[1:] if a in wszystkie] or list(wszystkie)
    warianty = {w: wszystkie[w]() for w in wybrane}
    md = ["# Szkice ujęć — Joulupukki (2.12.2026)", "",
          "Plik generowany: `python3 -I docs/filmy/joulupukki/szkice/buduj_szkice.py`. Tempo lektora "
          f"{TEMPO} słowa/s (klon, przepis teatru), oddech {ODDECH} s, pauzy po kwestii {PAUZA}.", "",
          "| Szkic | Długość | Ujęć | Słów | Pierwszy konflikt | Akcje przed 3:00 | Najdł. bez akcji (3 min) | "
          "Min. dekoracji / 2 min | Miejsc w 1. min | Gagi (najdł. przerwa) | Cięcie średnio / najdłużej | "
          "Kadry > 4,5 s bez zmiany | Uwagi rytmu |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    szczegoly = []
    for w, (tytul, rows, yt, miniatura, obietnica) in warianty.items():
        p = plan(rows)
        k = kontrole(p)
        md.append(f"| {tytul} | {tc(k['total'])} | {k['ujec']} | {k['slow']} | {tc(k['pierwsza'])} | {k['przed3']} | "
                  f"{k['luka']:.0f} s | {k['okno'][1]} (od {tc(k['okno'][0])}) | {k['zmiany_1min']} | {k['gagi']} "
                  f"({k['luka_gag']:.0f} s) | {k['ciecie_sr']:.1f} / {k['ciecie_max']:.1f} s | {len(k['statyczne'])} | "
                  f"{len(k['rytm'])} |")
        akty = []
        for u in p:
            if u["zn"].startswith(("ZAPOWIEDŹ", "KURTYNA", "HAK", "PIERWSZY", "PĘTLA", "HOOK", "FINAŁ", "PUENTA")):
                akty.append(f"- {tc(u['t0'])} · {u['zn']} — {u['k']}")
        szczegoly += ["", f"## {tytul} — {tc(k['total'])}", "", f"Tytuł: **{yt}** · miniatura: {miniatura} · pierwsza "
                      f"minuta obiecuje: {obietnica}.", "", "Mapa tempa:", *akty,
                      f"- pętle i pytania: " + "; ".join(f"{tc(t)}" for t, _ in k["petle"]), "",
                      "Kontrole: " + ("rytm bez uwag" if not k["rytm"] else "; ".join(k["rytm"]))
                      + (" · kadry > 4,5 s: " + ", ".join(f"{n} {kk} ({s} s)" for n, kk, s in k["statyczne"])
                         if k["statyczne"] else " · żaden kadr nie stoi bez zmiany dłużej niż 4,5 s")]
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
        (HERE / w / "szkic.json").write_text(json.dumps({"film": "joulupukki", "wariant": w.upper(), "tytul": tytul,
                                                          "scenariusz": "\n".join(scen), "ujecia": uj},
                                                         ensure_ascii=False, indent=1) + "\n")
        print(f"{tytul}: {tc(k['total'])}, {k['ujec']} ujęć, konflikt {tc(k['pierwsza'])}, akcje<3:00 {k['przed3']}, "
              f"luka {k['luka']:.0f} s, dekoracje/2 min ≥{k['okno'][1]}, gagi {k['gagi']} (luka {k['luka_gag']:.0f} s), "
              f"cięcie śr. {k['ciecie_sr']:.1f} s / max {k['najdl']}, statyczne {k['statyczne']}, rytm {k['rytm']}")
    md += szczegoly
    md += ["", "## Plan scenografii (trzy podejścia do każdej scenerii)", "", "| Sceneria | Podejścia (id) |", "|---|---|"]
    rodzaje = {}
    for mid, (rodz, opis) in MIEJSCA.items():
        rodzaje.setdefault(rodz, []).append(f"`{mid}` {opis}")
    for rodz, lst in rodzaje.items():
        md.append(f"| {rodz} | " + "<br>".join(lst) + " |")
    (HERE / ("SZKICE.md" if len(warianty) == 3 else f"SZKICE_{''.join(warianty)}.md")).write_text("\n".join(md) + "\n")


if __name__ == "__main__":
    main()
