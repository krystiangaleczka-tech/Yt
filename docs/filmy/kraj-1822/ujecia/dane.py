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
kwestia = lambda k: _T.get(k.removeprefix("L:"), k.removeprefix("L:"))
mowa = lambda k: len(re.findall(r"[\w'’-]+", kwestia(k))) / 2.6

# klucz | kadr | ruch | przerwa głosu po kwestii (s) | ciąg/skok: łącznik | opis
PLAN = """
# 0 | Hak | Kraj na sprzedaż i pytanie, co będzie, gdy kupujący dopłyną
@ stoisko | Stoisko w Londynie
zap_idea | PO | naj | 2.5 | otwarcie | Bohater rozwija mapę Poyais; klient sprawdza lupą cenę; wszyscy podnoszą pieniądze; pałac odpada i widać dziurę z dżunglą; bohater zatrzaskuje go krzywo
@ salon | Kanapa, potem mokry bruk
budzisz | PP | jaz | 1.0 | skok: noc i sam bohater, tylko w salonie | Bohater śpi na kanapie z telefonem; salon otwiera się jak okładki książki, on wisi w powietrzu, spada przez chmury i dachy, ląduje w kałuży; zjeżdża tabliczka LONDON, 1822; wywraca kieszenie, jedyny guzik toczy się do kałuży; wiatr przykleja mu mapę do twarzy, patrzy przez dziurę w środku; z dziury wylatuje komar, bohater klaszcze w niego mapą, mapa leci na kamerę i przez dziurę wchodzimy w następne ujęcie
@ ksiazka | Dwie strony otwartej książki
stawka | PO | pan | 1.0 | skok: mapa staje się książką | Kartki się przewracają, bohater wbiega na książkę, wyskakuje bank; klienci rzucają worki, rosną mu wieżą na głowie, tabliczka pędzi od £0 do £200,000; na „debt” wylatuje obligacja, wieża się wali, on goni papier; obligacja zmienia się w statek, SPRING, trap, rodzina z walizkami; ojciec rozkłada mapę z dziurą, mgła zabiera ich po kolei, dziecko na końcu
@ mapa_ameryki | Ścienna mapa Ameryki
pytanie | PŚ | naj | 1.0 | skok: mgła ze stawki rozsuwa się i odsłania mapę, statek z książki płynie po niej | Bohater wskakuje i wbija flagę POYAIS, spada FOR SALE, z dołu ręce z pieniędzmi; mapa pęka, flaga wpada w dziurę, z dżungli patrzą trzy pary oczu; komar prowadzi kamerę do Londynu, statek pełen ludzi płynie do dziury i staje na jej brzegu; bohater łapie go za rufę i patrzy na nas; mapa spada jak kurtyna
# 1 | Zbuduj kraj z papieru | Papier, przewodnik i pieniądze udają państwo
@ ulica_banku | Ulica przed bankiem
glupcy | PP | jaz | 1.0 | skok: mapa odwija się na ulicę | Mapa się podnosi; bohater maszeruje, mija trzech błaznów: żongluje, robi gwiazdy, skacze; na „no money” wywracają kieszenie jeden po drugim, z ostatniej wylatuje ćma; biegnie do drzwi BANK, wyskakują trzej panowie i lustrują go przez lupy; na „paperwork” strzela harmonijka umowy, panowie skaczą z radości, sypie się lawina kartek
@ wybrzeze | Wybrzeże Moskitów, dzień
krol | PŚ | jaz | 1.0 | skok: ten sam papier, dwa lata wcześniej | Bohater wbiega z rulonem i rozwija nadanie; z piasku wyskakują palmy i słońce, spada tabliczka MOSQUITO COAST, kokos trafia go w głowę; król w angielskim mundurze podpisuje; pieczęć większa od tekstu wgniata bohatera w piasek; toczy się beczka rumu, bohater przez nią skacze, król ją zatrzymuje; naszyjnik ląduje królowi na szyi; król odchodzi zadowolony, bo to on zrobił lepszy interes; komar siada na pieczęci
dzungla | PP | jaz | 1.2 | ciąg miejsca: ten sam dokument z pieczęcią, bohater wchodzi na swoją ziemię | Bohater maszeruje przez liście i wbija tabliczkę MY COUNTRY w bagno; plusk, zapada się po pas; jeden komar, potem cały rój dziurawi dokument; najazd: bohater w bagnie z komarem na nosie patrzy na nas
@ pracownia | Pracownia drukarska
przewodnik | PO | odj | 1.2 | skok: komar z nosa leci przodem | Przewodnik z prawdziwym tytułem, większy od bohatera, spada mu przed nos, prosto na komara; on popycha okładkę i wbiega na kartki jak na bieżnię, tabliczka pędzi do PAGE 355; opera wystrzeliwuje go na dach, skacze na katedrę, z niej salto do rzeki ze złotem; odjazd: opera obraca się tyłem, stoi na patyku, pada na katedrę, a on łapie ją jedną ręką
szewc | PP | pan | 1.0 | ciąg miejsca: ta sama pracownia, prasa obok | Bohater wnosi operę nad głową i wbija w nią flagę; ujeżdża dźwignię prasy, banknoty tryskają fontanną; nad drzwi spada godło EMBASSY OF POYAIS; wychodzi szewc z niedokończonym pantofelkiem; bohater zawiesza mu order większy od niego, szewc promienieje, siada pod ciężarem i dalej się śmieje
# 2 | Działa za dobrze | Im drożej, tym więcej chętnych, aż ktoś chce tam zamieszkać
@ stoisko | Stoisko w Londynie, dzień
drozej | PŚ | stat | 1.0 | skok: banknoty z prasy leżą już na ladzie | Bohater dopisuje wyższą cenę, kolejka się wydłuża; dopisuje jeszcze raz, znowu dłuższa; patrzy w kamerę
@ bank | Sala banku
bank | PO | naj | 1.0 | skok: z kolejki prosto do banku | Drzwi otwierają się same; panowie w cylindrach walczą o ostatnie krzesło; licznik pędzi do 200 000
@ mapa_ameryki | Ścienna mapa Ameryki
polowa | PŚ | stat | 1.2 | skok: ta sama mapa co w haku | Nowe flagi wyskakują z Ameryki Południowej; jedna krzywa, na taśmie
@ stoisko | Stoisko w Londynie, dzień
mieszkac | PŚ | stat | 1.0 | skok: flaga z mapy stoi na ladzie | Rodzina z walizkami puka w ladę; uśmiech bohatera gaśnie
@ nabrzeze | Nabrzeże o świcie
zamiana | D | stat | 1.0 | skok: ta sama rodzina, walizki | Złoto spada na jedną szalę, papierowe dolary na drugą; waga ani drgnie
macgregor | PŚ | naj | 1.2 | ciąg miejsca: ta sama kolejka przy statku | Bohater odkłada kapelusz z piórami; bierze go dłoń w białej rękawiczce; MacGregor wkłada kapelusz i kłania się pasażerom
# 3 | Kupujący dopływają | Na miejscu nie ma nic; bez gagów
@ brzeg | Brzeg i obóz
brzeg | PO | odj | 1.2 | skok: statek dopłynął | Ta sama dziura w mapie widziana od strony dżungli; w niej stoją ludzie z walizkami
czekaja | PP | stat | 1.0 | ciąg miejsca: zmierzch, deszcz | Banknoty rozmiękają na piasku; świece w namiotach gasną po kolei
prawda | PŚ | stat | 1.0 | ciąg miejsca: wiosna, statek na horyzoncie | Urzędnik z Belize składa mapę na pół; opera znika w zgięciu
ofiary | Z | stat | 2.5 | ciąg miejsca: plaża pusta | Puste walizki i jeden niedokończony pantofelek; fale
@ mapa_ameryki | Ścienna mapa Ameryki
flota | PO | pan | 1.0 | skok: z plaży na morze na mapie | Pięć statków płynie w stronę dziury; okręt staje im w poprzek
# 4 | Najdziwniejszy zwrot | Oszukani go bronią, urzędnik od paszportów nie wierzy, sąd go puszcza
@ londyn_szary | Londyn po powrocie
bronia | PŚ | stat | 1.0 | skok: statek wrócił do Londynu | Sześcioro ocalałych podpisuje kartkę i zasłania nią portret MacGregora przed gazetami
wstyd | Z | naj | 1.2 | ciąg: jeden z sześciorga | Mężczyzna patrzy na banknot i chowa go do kieszeni przy sercu
@ paryz | Paryż
paryz | PP | stat | 1.0 | skok: to samo stoisko, szyld po francusku | MacGregor sprzedaje; kolejka do okienka PASSEPORTS rośnie
urzednik | PŚ | stat | 1.0 | ciąg: za okienkiem | Urzędnik kręci globusem raz, drugi, trzeci; wbija pieczątkę NON; łańcuch opada przed statkiem
@ stoisko | Stoisko w Londynie, zmierzch
odpowiedz | Z | odj | 1.2 | skok: kadr z pierwszej sekundy | Panowie oglądają przez lupy cenę, pieczęć i umowę; mapa z dziurą leży pod ich łokciami
@ katedra | Sąd i katedra w Caracas
pogrzeb | PO | naj | 1.0 | skok: pieczęć → sąd → katedra | Sędzia rozkłada ręce; generalski kapelusz na trumnie wjeżdża do prawdziwej katedry
@ salon | Mokry bruk, potem kanapa
kanapa | PP | stat | 1.0 | skok: odwrócony początek | Bruk rozkłada się z powrotem w kanapę; telefon świeci reklamą: palmy, pałac, SALE
klamra | Z | naj | 2.5 | ciąg | W reklamie jest mała dziura; kciuk wisi nad BUY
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
        AKTY[-1][3][-1][2][0][1].append((k, kadr, ruch, 7.0 if k == "zap_idea" else round(mowa(k) + float(przerwa), 1), opis, "L:" + kwestia(k)))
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


assert [u[2] for u in ujecia()] == list(_T), "rozpiska i scenariusz mają inne sceny"
CZAS = {u[2]: u[5] for u in ujecia()}

# ---------- głos na osi filmu (dla scripts/kontrola_retencji.py i montażu) ----------
_R = S.Rozpiska(FILM)
HAK, RETENCJA = (), _R.RETENCJA
RETENCJA["cisza"] = {"zap_idea", "ofiary", "klamra"}  # zap_idea: po idei sam gag z dziurą, w zatwierdzonym ujęciu
RETENCJA["puenta"] = (RETENCJA["puenta"] | {"dzungla"}) - RETENCJA["cisza"]


def okno_kwestii(dzwiek, hak=False):
    """(początek głosu względem ujęcia, długość w sekundach); ujemny początek = głos przed cięciem."""
    k = next(k for k, v in _T.items() if v == kwestia(dzwiek))
    return (0.20 if k == "zap_idea" else -J_CUT), mowa(k)
