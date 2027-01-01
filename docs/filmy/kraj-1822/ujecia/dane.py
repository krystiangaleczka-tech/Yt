"""Rozpiska filmu „Kraj 1822” (Poyais). Kwestie i łańcuch retencji są w ../scenariusz.py (jedyne źródło tekstu); tu: jednostki, miejsca, kadry, czasy, opisy.

Czas ujęcia = kwestia (2,6 słowa/s) + przerwa głosu (kolumna „przerwa”: 1,0 s, po puencie 1,2 s, cisza do 2,5 s). Głos wchodzi `J_CUT` s przed cięciem, więc po kwestii zostaje jeszcze przerwa + J_CUT na gag. Opis: co widać, w kolejności zdarzeń. `CIAGLOSC` mówi, jak ujęcie wynika z poprzedniego.
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE.parent))
from scenariusz import FILM, S  # noqa: E402

_T = S.Rozpiska(FILM).txt
J_CUT = 0.42  # głos wchodzi tyle sekund przed cięciem na swoje ujęcie
_SL = re.compile(r"[\w'’-]+")
# Długie kwestie rozłożone na kilka ujęć (reżyser 1.01.2027: „dorysuj te 10 ujęć i skróć długie sceny”). Tekst lektora zostaje w scenariuszu w całości.
# kwestia ze scenariusza: [(ujęcie, ile słów, chwila cięcia w sekundach od początku kwestii)]; głos płynie przez cięcia bez przerwy
CZESCI = {
    "przewodnik": [("przewodnik", 6, 0), ("plan", 7, 2.3), ("opera", 9, 5.0)],
    "szewc": [("szewc", 7, 0), ("prasa", 4, 2.7), ("ambasada", 14, 4.6)],
    "drozej": [("drozej", 7, 0), ("schody", 4, 2.6)],
    "zamiana": [("zamiana", 17, 0), ("stol", 3, 6.4), ("zloto", 1, 8.0)],
    "macgregor": [("macgregor", 6, 0), ("rekawiczka", 4, 2.2), ("kapelusz", 12, 3.9)],
    "czekaja": [("czekaja", 11, 0), ("namiot", 5, 4.3), ("swiece", 8, 6.3)],
    "bronia": [("bronia", 6, 0), ("podpisy", 6, 2.4), ("portret", 9, 4.4)],
    "paryz": [("powoz", 5, 0), ("paryz", 15, 2.0)],
    "urzednik": [("urzednik", 4, 0), ("globus", 5, 1.7), ("pieczatka", 11, 3.7)],
    "odpowiedz": [("odpowiedz", 19, 0), ("rzad", 7, 7.3), ("dziura", 3, 9.9)],
}
_CZ, _ILE, _TX = {}, lambda x: len(_SL.findall(x)), {}  # ujęcie: (kwestia, pierwsze słowo, chwila cięcia, następne cięcie)
for _k, _v in _T.items():
    if _k not in CZESCI:
        _TX[_k] = _v
        continue
    _m, _i = list(_SL.finditer(_v)), 0
    assert sum(c[1] for c in CZESCI[_k]) == len(_m), _k
    for _j, (_u, _n, _t) in enumerate(CZESCI[_k]):
        _TX[_u] = _v[_m[_i].start():_m[_i + _n].start() if _i + _n < len(_m) else len(_v)].strip()
        _CZ[_u] = (_k, _i, _t, CZESCI[_k][_j + 1][2] if _j + 1 < len(CZESCI[_k]) else None)
        _i += _n
kwestia = lambda k: _TX.get(k.removeprefix("L:"), k.removeprefix("L:"))
mowa = lambda k: len(_SL.findall(kwestia(k))) / 2.6


def dlugosc(k, przerwa):
    """Sekundy ujęcia: cała kwestia z przerwą albo jej część między cięciami."""
    if k == "zap_idea":
        return 7.0
    if k not in _CZ:
        return round(mowa(k) + przerwa, 1)
    cala, _, t, nast = _CZ[k]
    return round((nast if nast is not None else len(_SL.findall(_T[cala])) / 2.6 + przerwa) - t, 1)

# klucz | kadr | ruch | przerwa głosu po kwestii (s) | ciąg/skok: łącznik | opis
PLAN = """
# 0 | Hak | Kraj na sprzedaż i pytanie, co będzie, gdy kupujący dopłyną
@ stoisko | Stoisko w Londynie
zap_idea | PO | naj | 2.5 | otwarcie | Bohater rozwija mapę Poyais; klient sprawdza lupą cenę; wszyscy podnoszą pieniądze; pałac odpada i widać dziurę z dżunglą; bohater zatrzaskuje go krzywo
@ salon | Kanapa, potem mokry bruk
budzisz | PP | jaz | 1.0 | skok: noc i sam bohater, tylko w salonie | Bohater śpi na kanapie z telefonem; salon otwiera się jak okładki książki, on wisi w powietrzu, spada przez chmury i dachy, ląduje w kałuży; zjeżdża tabliczka LONDON, 1822; wywraca kieszenie, jedyny guzik toczy się do kałuży; wiatr przykleja mu mapę do twarzy, patrzy przez dziurę w środku; z dziury wylatuje komar, bohater klaszcze w niego mapą, mapa leci na kamerę i przez dziurę wchodzimy w następne ujęcie
@ ksiazka | Dwie strony otwartej książki
stawka | PO | pan | 1.0 | skok: mapa staje się książką | Kartki się przewracają, bohater wbiega na książkę, wyskakuje bank; klienci rzucają worki, rosną mu wieżą na głowie, tabliczka pędzi od £0 do £200,000; na „debt” wylatuje obligacja, wieża się wali, on goni papier; obligacja zmienia się w statek, SPRING, trap, rodzina z walizkami; ojciec rozkłada mapę z dziurą, bohater pokazuje im drogę, robi zamach i wybiega w lewo za kadr; mgła zabiera rodzinę po kolei, dziecko na końcu
@ mapa_ameryki | Ścienna mapa Ameryki
pytanie | PŚ | naj | 1.0 | skok: mgła ze stawki rozsuwa się i odsłania mapę, statek z książki płynie po niej | Bohater wskakuje i wbija flagę POYAIS, spada FOR SALE, z dołu ręce z pieniędzmi; mapa pęka, flaga wpada w dziurę, z dżungli patrzą trzy pary oczu; komar prowadzi kamerę do Londynu, statek pełen ludzi płynie do dziury i staje na jej brzegu; bohater łapie go za rufę i patrzy na nas; mapa spada jak kurtyna
# 1 | Zbuduj kraj z papieru | Papier, przewodnik i pieniądze udają państwo
@ ulica_banku | Ulica przed bankiem
glupcy | PP | jaz | 1.0 | skok: mapa odwija się na ulicę | Mapa się podnosi; bohater maszeruje, mija trzech błaznów: żongluje, robi gwiazdy, skacze; na „no money” wywracają kieszenie jeden po drugim, z ostatniej wylatuje ćma; biegnie do drzwi BANK, wyskakują trzej panowie i lustrują go przez lupy; na „paperwork” strzela harmonijka umowy, panowie skaczą z radości, sypie się lawina kartek
@ wybrzeze | Wybrzeże Moskitów, dzień
krol | PŚ | jaz | 1.0 | skok: ten sam papier, dwa lata wcześniej | Bohater wbiega z rulonem i rozwija nadanie; z piasku wyskakują palmy i słońce, spada tabliczka MOSQUITO COAST, kokos trafia go w głowę; król w angielskim mundurze podpisuje; pieczęć większa od tekstu wgniata bohatera w piasek; toczy się beczka rumu, bohater przez nią skacze, król ją zatrzymuje; naszyjnik ląduje królowi na szyi; król odchodzi zadowolony, bo to on zrobił lepszy interes; komar siada na pieczęci
dzungla | PP | jaz | 1.2 | ciąg miejsca: ten sam dokument z pieczęcią, bohater wchodzi na swoją ziemię | Bohater maszeruje przez liście i wbija tabliczkę MY COUNTRY w bagno; plusk, zapada się po pas; jeden komar, potem cały rój dziurawi dokument; najazd: bohater w bagnie z komarem na nosie patrzy na nas
@ pracownia | Pracownia drukarska
przewodnik | PO | odj | 1.2 | skok: komar z nosa leci przodem | Przewodnik z prawdziwym tytułem, większy od bohatera, spada mu przed nos, prosto na komara; on popycha okładkę, książka pada i otwiera się, wbiega na kartki
plan | Z | jaz | 1.2 | rzecz: ta sama książka, widok z góry | Widok z góry: na rozkładówce plan miasta, którego nie ma; bohater biegnie bulwarami, kartki przewracają się pod nim aż do strony 355, staje na rysunku opery
opera | PO | odj | 1.2 | rzecz: rysunek opery wyskakuje z kartki | Opera wystrzeliwuje go na dach, skacze na katedrę, z niej salto do rzeki ze złotem; odjazd: opera obraca się tyłem, stoi na patyku, pada na katedrę, a on łapie ją jedną ręką
szewc | PP | pan | 1.0 | ciąg miejsca: ta sama pracownia, prasa obok | Bohater wnosi operę nad głową i wbija w nią flagę; biegnie do prasy i łapie dźwignię
prasa | Z | jaz | 1.0 | ruch: dźwignia rusza walce | Wnętrze prasy: bohater jedzie na taśmie między wielkimi walcami, czysty papier wchodzi z lewej, z prawej wychodzą banknoty Poyais, jeden drukuje mu się na plecach
ambasada | PP | pan | 1.0 | miejsce: ta sama pracownia, banknoty leżą na podłodze | Nad drzwi spada godło EMBASSY OF POYAIS; wychodzi szewc z niedokończonym pantofelkiem; bohater zawiesza mu order większy od niego, szewc promienieje, siada pod ciężarem i dalej się śmieje
# 2 | Działa za dobrze | Im drożej, tym więcej chętnych, aż ktoś chce tam zamieszkać
@ stoisko | Stoisko w Londynie, dzień
drozej | PŚ | stat | 1.0 | rzecz: banknoty z prasy lądują na ladzie | Plik banknotów ląduje na ladzie obok worka funtów; odjazd: trzech panów w kolejce; bohater biegnie do tablicy i przybija wyższą cenę, wszyscy zamierają, kolejka wiwatuje
schody | PO | jaz | 1.0 | rzecz: karta z ceną staje się stopniem | Ceny są schodami: 2s 3d, 2s 6d, 4s; bohater wbiega, każdy stopień wyrasta mu pod nogą, kolejka wspina się za nim z pieniędzmi; na szczycie stoją drzwi banku
@ bank | Sala banku
bank | PO | naj | 1.0 | poza: ci sami panowie z początku kolejki | Drzwi otwierają się same, kamera wpada za panami do sali; bohater na podium wkłada kapelusz z piórami; trzej panowie biją się o ostatnie krzesło; młotek, licznik pędzi do £200,000; spada 6%; bohater podnosi obligację do kamery
@ mapa_ameryki | Ścienna mapa Ameryki
polowa | PŚ | stat | 1.2 | rzecz: obligacja z sali banku przypięta do mapy | Obligacja przypięta do mapy; bohater zrywa ją i odsłania Amerykę Południową; nowe flagi wyskakują jedna po drugiej, on odskakuje; wbija flagę Poyais, drzewiec pęka, dwa kawałki taśmy, flaga i tak opada krzywo; zerka na nas
@ stoisko | Stoisko w Londynie, dzień
mieszkac | PŚ | stat | 1.0 | rzecz: krzywa flaga na taśmie, teraz na ladzie | Krzywa flaga na ladzie, bohater liczy pieniądze; puk, puk; na ladę wjeżdżają trzy walizki, wyrasta uśmiechnięta rodzina; z walizki wyskakuje tekturowy domek HOME; jego uśmiech gaśnie; za nim odpada pałac, zasłania dziurę plecami
@ nabrzeze | Nabrzeże o świcie
zamiana | D | stat | 1.0 | rzecz: walizki rodziny | Rodzina w kolejce na pomoście, na statku machają; ojciec wysypuje złoto ze skarpety, matka z fartucha, dziecko jedną monetę ze skarbonki; bohater kładzie na drugiej szali plik za plikiem, waga ani drgnie
stol | Z | stat | 1.0 | rzecz: to samo złoto, widok z góry | Stół z góry: równe rzędy złotych monet; od lewej wjeżdżają banknoty Poyais i zakrywają rząd za rzędem; na końcu zostaje jedna mała moneta ze skarbonki, ją też przykrywa banknot
zloto | PŚ | stat | 1.0 | miejsce: z powrotem przy wadze | Rodzina odchodzi na statek z papierem, bohater zostaje ze złotem i patrzy na nas
macgregor | PŚ | naj | 1.2 | ciąg miejsca: ta sama kolejka przy statku | Dziecko macha do bohatera; on zdejmuje kapelusz, kładzie go na polerze i cofa się
rekawiczka | Z | stat | 1.2 | rzecz: ten sam kapelusz na polerze, bliżej | Pod światło: kapelusz wielki na pierwszym planie, za nim czarna sylwetka mężczyzny na tle słońca; biała rękawiczka kładzie się na rondzie i podnosi kapelusz
kapelusz | PŚ | naj | 1.2 | poza: kapelusz w tej samej dłoni | MacGregor wkłada kapelusz; spada tabliczka z nazwiskiem; podaje rękę każdemu, kłania się; statek odbija, bohater zostaje na nabrzeżu z gołą głową, kamera płynie z rodziną
# 3 | Kupujący dopływają | Na miejscu nie ma nic; bez gagów
@ brzeg | Brzeg i obóz
brzeg | PO | odj | 1.2 | rzecz: walizki pasażerów, już na piasku | Rodzina na piasku, uśmiechy gasną; dziecko podnosi papierową operę i szuka jej w krajobrazie, opuszcza; odjazd: stoją w dziurze mapy, patrzymy na nich z dżungli; w dole omszałe kamienie dawnej osady; ojciec stawia walizkę
czekaja | PP | stat | 1.0 | ciąg miejsca: zmierzch, deszcz | Rodzina ogląda przewodnik; stają cztery namioty; zmierzch, siedzą na walizkach i patrzą w morze, zapala się pierwsza świeca
namiot | Z | stat | 1.0 | rzecz: świeca w namiocie, teraz w środku | Wnętrze namiotu: dziecko trzyma papierową operę przed świecą, na płótnie rośnie jej cień, rodzice patrzą; pierwsza kropla spada na przewodnik
swiece | PP | stat | 1.0 | ruch: krople → deszcz | Deszcz, wchodzą do środka; banknoty rozmiękają na piasku; świece gasną jedna po drugiej, zostaje ostatnia
prawda | PŚ | stat | 1.0 | ciąg miejsca: wiosna, statek na horyzoncie | Wiosna: dwa miejsca przy walizkach są puste; żagiel na horyzoncie, wstają; urzędnik z Belize rozkłada mapę, dziecko przystawia operę do dziury po pałacu; urzędnik składa mapę na pół, opera znika w zgięciu; nikt się nie rusza
ofiary | Z | stat | 0.6 | ciąg miejsca: plaża pusta | Pusta plaża: dwadzieścia pięć walizek (po jednej na dziesięć osób), ślady butów, dwa statki odpływają; jedna fala przechodzi przez całą plażę; zostaje siedem walizek; cisza i niedokończony pantofelek; jedna fala podnosi się na cały kadr
@ mapa_ameryki | Ścienna mapa Ameryki
flota | PO | pan | 1.0 | rzecz: ta sama fala zakrywa plażę i odsłania mapę | Fala opada i odsłania mapę; pięć papierowych statków płynie z Londynu w stronę dziury; okręt staje im w poprzek i podnosi proporzec; zatrzymują się jeden za drugim i zawracają
# 4 | Najdziwniejszy zwrot | Oszukani go bronią, urzędnik od paszportów nie wierzy, sąd go puszcza
@ londyn_szary | Londyn po powrocie
bronia | PŚ | stat | 1.0 | rzecz: statek dobija do Londynu | Statek dobija do szarego Londynu, wysiada sześcioro; portret MacGregora, dookoła gazety FRAUD! i HOAX!; stają przy stole
podpisy | Z | stat | 1.0 | miejsce: ten sam stół, widok z góry | Widok z góry: sześć głów dookoła arkusza STATEMENT, podpisy pojawiają się jeden po drugim
portret | PŚ | stat | 1.0 | rzecz: podpisany arkusz | Razem unoszą arkusz i zasłaniają nim portret, gazety się odbijają; ojciec opuszcza rękę i sięga do kieszeni
wstyd | Z | naj | 1.2 | miejsce: ten sam mur, bliżej ojca | Ojciec wyjmuje banknot Poyais, patrzy na niego, odwraca wzrok, składa go na pół i chowa przy sercu; dłoń zostaje na piersi
@ paryz | Paryż
powoz | PP | jaz | 1.0 | poza: dłoń na sercu jak u ojca | Powóz pędzi, na dachu złożone stoisko; w oknie MacGregor z dłonią na sercu; za nim Londyn zmienia się w pola i w Paryż, szyld COUNTRY FOR SALE obraca się na PAYS À VENDRE
paryz | PP | stat | 1.0 | rzecz: to samo stoisko, rozłożone w Paryżu | Stoisko w Paryżu: MacGregor pokazuje ten sam pałac i stuka go, żeby wisiał prosto; kolejka rośnie, nieruchomieje i biegnie do okienka PASSEPORTS; żaluzja w górę, pierwszy klient wsuwa paszport
urzednik | PŚ | stat | 1.0 | rzecz: paszport wsuwany pod okienko | Urzędnik bierze paszport, czyta i sięga do globusa
globus | Z | stat | 1.0 | rzecz: ten sam globus, na cały kadr | Globus wypełnia kadr, pędzi i staje na Wybrzeżu Moskitów: tam, gdzie ma być kraj, siedzi komar; odlatuje i nie ma nic
pieczatka | PŚ | stat | 1.0 | miejsce: z powrotem w okienku | Urzędnik patrzy na globus, na paszport, na nas; zamach pieczątką, NON; za oknem przed statkiem opada łańcuch; najazd na okrągłą pieczątkę
@ stoisko | Stoisko w Londynie, zmierzch
odpowiedz | Z | odj | 1.2 | rzecz: okrągła pieczątka → pieczęć pod lupą; kadr z pierwszej sekundy | Pieczęć na umowie pod lupą; odjazd: trzej panowie z lupami tyłem do mapy, bohater obok; pałac odpada, za nim dżungla, nikt się nie odwraca; lupy do oczu; cena, bank, umowa: ptaszek przy każdym
rzad | PO | jaz | 1.2 | poza: pan z lupą, teraz pierwszy z wielu | Rząd panów w cylindrach bez końca, każdy wskazuje kciukiem następnego; kamera jedzie wzdłuż, ostatni wskazuje puste krzesło
dziura | PP | naj | 1.2 | rzecz: mapa, której nikt nie sprawdził | Stoisko: najazd na dziurę w mapie nad głowami panów, mrugają ślepia; powrót na pieczęć
@ katedra | Sąd i katedra w Caracas
pogrzeb | PO | naj | 1.0 | rzecz: pieczęć na umowie → pieczęć na wyroku | Czerwona pieczęć na wyroku; sędzia rozkłada ręce, bramka ławy się otwiera; sala składa się jak strona książki, kartka 1839, Wenezuela; stary MacGregor dostaje sakiewkę z emeryturą; trumna z kapeluszem, papierowa katedra pada, za nią stoi kamienna; bruk zaczyna się zamykać
@ salon | Mokry bruk, potem kanapa
kanapa | PP | stat | 1.0 | przejście: bruk zamyka się jak książka | Bruk zamyka się jak książka i otwiera na salonie; bohater spada z góry na kanapę i podskakuje; klepie siedzenie: prawdziwa; telefon spada mu w dłoń; na ekran wskakują palmy, pałac, SALE i BUY NOW; uśmiecha się do reklamy
klamra | Z | naj | 2.5 | rzecz: telefon, bliżej | Najazd na telefon: wszystko rysowane; palec nad BUY NOW; na „no photographs” pałac odpada jak na stoisku, za nim dżungla i ślepia; odjazd: bohater podnosi wzrok na nas; z telefonu wylatuje komar; cisza
"""

AKTY, MIEJSCE, CIAGLOSC = [], {}, {}
for _l in PLAN.strip().splitlines():
    if _l.startswith("#"):
        n, tyt, op = (x.strip() for x in _l[1:].split("|"))
        AKTY.append((int(n), tyt, op, []))
    elif _l.startswith("@"):
        m, tyt = (x.strip() for x in _l[1:].split("|"))
        AKTY[-1][3].append((tyt, m, [("beat", [])]))
    else:
        k, kadr, ruch, przerwa, ciag, opis = (x.strip() for x in _l.split("|"))
        AKTY[-1][3][-1][2][0][1].append((k, kadr, ruch, dlugosc(k, float(przerwa)), opis, "L:" + kwestia(k)))
        MIEJSCE[k], CIAGLOSC[k] = AKTY[-1][3][-1][1], ciag


def ujecia(akt=None):
    """(akt, nr, klucz, kadr, ruch, sekundy, opis, dźwięk = „L:” + kwestia lektora)"""
    out = []
    for n, _, _, sceny in AKTY:
        i = 0
        for _, _, beaty in sceny:
            for u in beaty[0][1]:
                i += 1
                if akt in (None, n):
                    out.append((n, i, *u))
    return out


assert [u[2] for u in ujecia()] == list(_TX), "rozpiska i scenariusz mają inne sceny"
CZAS = {u[2]: u[5] for u in ujecia()}

# ---------- głos na osi filmu (dla scripts/kontrola_retencji.py i montażu) ----------
_R = S.Rozpiska(FILM)
HAK, RETENCJA = (), _R.RETENCJA
RETENCJA["cisza"] = {"zap_idea", "ofiary", "klamra"}  # zap_idea: po idei sam gag z dziurą, w zatwierdzonym ujęciu
RETENCJA["puenta"] = (RETENCJA["puenta"] | {"dzungla"}) - RETENCJA["cisza"]
for _k, _v in CZESCI.items():  # kolejne ujęcia tej samej kwestii dziedziczą jej znaczenie, a przerwa należy do ostatniego
    if _v[0][0] != _k:
        RETENCJA["lacznik"][_v[0][0]] = RETENCJA["lacznik"][_k]
    for _u, *_ in _v[1:]:
        RETENCJA["lacznik"][_u] = "dlatego"
    if _k in RETENCJA["puenta"]:
        RETENCJA["puenta"] = RETENCJA["puenta"] - {_k} | {_v[-1][0]}
RETENCJA["makro"] = (RETENCJA["makro"][0], "dziura", *RETENCJA["makro"][2:])


def okno_kwestii(dzwiek, hak=False):
    """(początek głosu względem ujęcia, długość w sekundach); ujemny początek = głos przed cięciem."""
    k = next(k for k, v in _TX.items() if v == kwestia(dzwiek))
    od = -J_CUT if k not in _CZ else _CZ[k][1] / 2.6 - J_CUT - _CZ[k][2]
    return (0.20 if k == "zap_idea" else od), mowa(k)
