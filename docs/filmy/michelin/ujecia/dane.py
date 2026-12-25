"""Rozpiska filmu o Brasie i przewodniku Michelin — „He Quit the Michelin Guide. It Put Him Back.” (teatr papierowy, EN).

Źródło: szkic A (zatwierdzony przez reżysera 22.12.2026) i plan miejsc (zatwierdzony 24.12.2026: „Rób ten film”).
Fakty i źródła: ../KARTA.md. Od tej chwili jedynym źródłem ujęć, kwestii, czasów i ciągłości jest ten plik.

- 84 ujęcia, 8:12 (82 z lektorem, 2 nieme), 0 cięć w środku ujęcia, film zaczyna się od kucharza (bez zapowiedzi i bez tezy),
- nazwa beatu = odsłona z PLAN_MIEJSC.md (to samo miejsce w innym świetle, układzie albo stanie),
- w każdym ujęciu od pierwszej klatki stoi opona („Opona: …” na końcu opisu), finał je wylicza (pay_swiatla),
- kwestie brzmią tak, jak zatwierdził reżyser; zmiana słów tylko na jego polecenie.
"""
import difflib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
JEZYK = "en"  # film tylko po angielsku
LEKTOR = REPO / "output/michelin/lektor_en"
TEMPO_EN = 2.64  # słowa na sekundę (klon bez przyspieszania); po nagraniu liczą się prawdziwe długości
# Głos płynie łańcuchem (Retencja): kwestia wchodzi 0,3 s przed cięciem (ODDECH < 0), a obraz zostaje po ostatnim słowie.
ODDECH_START, ODDECH_AKT, ODDECH_HAK, ODDECH_DOM = 0.2, 0.30, -0.20, -0.30
PAUZA = {"u": 0.75, "b": 0.85, "s": 0.95, "a": 1.20}  # obraz po słowie: ujęcie, beat, scena, akt (kurtyna)
PAUZA_HAK, PAUZA_PUENTA, PAUZA_CISZA = 0.65, 1.0, 1.4

# Łańcuch napięcia (kontrola: scripts/kontrola_retencji.py docs/filmy/michelin/ujecia)
RETENCJA = {
    'idea': {'zdanie': 'Nie ta reklama działa najlepiej, która zachwala towar, tylko ta, która o nim milczy.',
     'proby': ['h2_cena', 'kasa_zostaje', 'mia_placa'],
     'dowod': 'pay_reklama',
     'bez_otwarcia': 'reżyser 22.12.2026: teza zostaje na payoff, film zaczyna się od kucharza'},
    'makro': ('hak_pytanie', 'pay_nalezy', "Why can't a chef say no to a company that sells tires?"),
    'petle': [('list_bras', 'wol_tak', 'Will the guide let him out?'), ('h1_droga', 'h1_ksiazki', 'How do you sell tires in a country without cars?'),
     ('f_jak', 'm_sedzia', 'Where does a free booklet get power over a chef?'),
     ('m_droga', 'pay_wskazowki', 'Why would a food critic measure stars in driving?'),
     ('list_talerz', 'wol_rok', 'Will he ever cook without fear of one bad plate?'),
     ('list_klienci', 't_towar', "If the book isn't for chefs, what are they to it?"),
     ('wol_cykl', 'pow_dwie', 'What happens when the next guide comes out?'), ('pow_dyrektor', 'pay_nalezy', 'Why did the guide change its mind?'),
     ('z_komu', 'str_duchy', 'Who are the people who judge?'), ('z_kto_placi', 'mia_placa', 'Who pays for all those dinners?'),
     ('kasa_po_co', 'mia_placa', 'Who will pick up the tab?'), ('t_trzynascie', 't_towar', 'What exactly are the cities buying?'),
     ('kl_licznik', 'mia_gora', "Can he get out for good, now that he's down to one?"),
     ('pay_plateau', 'pay_wskazowki', 'Why does everybody drive all the way up there?')],
    'obietnica': 'wol_cykl',
    'lacznik': {
        'hak_prosba': 'ale', 'hak_talerze': 'dlatego', 'hak_wolny': 'dlatego', 'hak_powrot': 'ale', 'hak_zaluzje': 'ale', 'hak_pytanie': 'dlatego',
        'list_bras': 'dlatego', 'h1_droga': 'ale', 'h1_auta': 'dlatego', 'f_garaz': 'dlatego', 'f_dokad': 'dlatego', 'h1_ksiazki': 'dlatego',
        'h1_srodek': 'dlatego', 'f_dom': 'dlatego', 'h1_guma': 'dlatego', 'f_ta_sama': 'ale', 'f_jak': 'dlatego', 'h1_warsztat': 'dlatego',
        'h1_szacunek': 'dlatego', 'h2_reklamy': 'ale', 'h2_cena': 'dlatego', 'm_jeden': 'dlatego', 'h2_inspektor': 'dlatego', 'm_sedzia': 'ale',
        'list_wizyty': 'dlatego', 'h2_gwiazdka': 'dlatego', 'm_droga': 'ale', 'pay_jedna': 'dlatego', 'pay_dwie': 'ale', 'pay_trzy': 'ale',
        'm_guma': 'dlatego', 'p_ktos': 'ale', 'list_ojciec': 'dlatego', 'list_salatka': 'dlatego', 'list_talerz': 'ale', 'str_winni': 'dlatego',
        'str_para': 'dlatego', 'list_post': 'dlatego', 'list_wolny': 'dlatego', 'list_klienci': 'ale', 'czek_zima': 'ale', 'wol_tak': 'ale',
        'wol_nikt': 'dlatego', 'wol_rok': 'dlatego', 'wol_cykl': 'ale', 'pow_dyrektor': 'ale', 'pow_dwie': 'dlatego', 'b_pozwolenie': 'ale',
        'pow_laska': 'dlatego', 'pow_watpliwosci': 'dlatego', 'pow_presja': 'dlatego', 'pow_alzacja': 'ale', 'z_komu': 'ale',
        'str_sasiedzi': 'dlatego', 'str_wizytowka': 'ale', 'str_duchy': 'ale', 'z_kto_placi': 'dlatego', 'kasa_rachunek': 'dlatego',
        'kasa_strata': 'dlatego', 'kasa_relikt': 'dlatego', 'kasa_zostaje': 'ale', 'kasa_po_co': 'dlatego', 'mia_placa': 'dlatego',
        't_trzynascie': 'dlatego', 't_teksas': 'dlatego', 't_kupuja': 'ale', 't_1900': 'dlatego', 'mia_uslugi': 'ale', 't_towar': 'dlatego',
        'mia_glos': 'dlatego', 'pay_nalezy': 'dlatego', 'pay_sprzedawca': 'dlatego', 'kl_licznik': 'ale', 'kl_gotuje': 'ale',
        'kl_spokoj': 'dlatego', 'mia_gora': 'ale', 'pay_plateau': 'dlatego', 'pay_linijki': 'dlatego', 'pay_wskazowki': 'dlatego',
        'pay_swiatla': 'dlatego', 'pay_reklama': 'dlatego',
    },
    'stawka': {'hak_prosba', 'hak_talerze', 'hak_powrot', 'hak_zaluzje', 'hak_pytanie', 'h1_auta', 'f_garaz', 'f_ta_sama', 'f_jak', 'h1_warsztat',
        'h2_cena', 'm_jeden', 'm_sedzia', 'list_wizyty', 'm_droga', 'm_guma', 'p_ktos', 'list_ojciec', 'list_talerz', 'str_winni', 'str_para',
        'list_post', 'czek_zima', 'wol_tak', 'wol_nikt', 'wol_cykl', 'pow_dyrektor', 'pow_dwie', 'b_pozwolenie', 'pow_laska', 'pow_watpliwosci',
        'pow_presja', 'pow_alzacja', 'z_komu', 'str_duchy', 'z_kto_placi', 'kasa_strata', 'kasa_relikt', 'kasa_zostaje', 'kasa_po_co', 'mia_placa',
        't_trzynascie', 't_teksas', 't_kupuja', 't_towar', 'mia_glos', 'pay_nalezy', 'kl_licznik', 'pay_linijki', 'pay_wskazowki', 'pay_reklama'},
    'puenta': {'h1_szacunek', 'm_sedzia', 'm_guma', 'list_klienci', 'wol_cykl', 'pow_laska', 'z_kto_placi', 't_towar', 'mia_glos',
        'pay_sprzedawca', 'mia_gora', 'pay_wskazowki', 'pay_swiatla', 'pay_reklama'},
    'cisza': {'hak_pytanie', 'wol_cykl', 'b_pozwolenie', 'pow_presja', 'pay_wskazowki'},
    'kurtyny': {'m_guma', 'mia_glos', 'wol_cykl', 'z_kto_placi'},
}

PRZERWA = {'m_guma': 'a', 'wol_cykl': 'a', 'pow_presja': 'b', 'z_kto_placi': 'a', 'mia_glos': 'a'}  # reszta: "u"
# dodatkowy obraz po słowie: zdarzenie z opisu dzieje się w pauzie (limit ciszy 2,5 s; reżyser 22.12.2026: jeśli po nagraniu film
# spadnie poniżej 8:02, najpierw cisza między zdaniami w b_pozwolenie i pay_wskazowki, na końcu koda_auto do 9,5 s)
WYDLUZ = {
    'hak_pytanie': 1.4,
    'h1_szacunek': 0.3,
    'h2_cena': 0.5,
    'm_sedzia': 0.3,
    'm_guma': 0.5,
    'list_talerz': 0.5,
    'wol_tak': 0.2,
    'wol_cykl': 0.8,
    'b_pozwolenie': 1.4,
    'pow_presja': 1.4,
    'z_kto_placi': 0.5,
    't_towar': 0.5,
    'mia_glos': 0.5,
    'pay_sprzedawca': 0.5,
    'mia_gora': 0.5,
    'pay_wskazowki': 1.4,
    'pay_swiatla': 0.3,
}

HAK = {
    'hak_gwiazdy', 'hak_prosba', 'hak_talerze', 'hak_wolny', 'hak_powrot', 'hak_zaluzje', 'hak_pytanie',
}
AKCJA = {
    'hak_gwiazdy', 'hak_prosba', 'hak_talerze', 'hak_powrot', 'hak_zaluzje', 'hak_pytanie', 'h1_auta', 'f_dokad', 'h1_ksiazki', 'h1_srodek',
    'f_dom', 'h1_guma', 'f_ta_sama', 'h1_warsztat', 'h2_cena', 'm_sedzia', 'list_wizyty', 'h2_gwiazdka', 'm_droga', 'pay_jedna', 'pay_dwie',
    'pay_trzy', 'm_guma', 'list_ojciec', 'list_salatka', 'list_talerz', 'list_post', 'wol_tak', 'pow_dyrektor', 'pow_dwie', 'b_pozwolenie',
    'z_komu', 'str_sasiedzi', 'str_wizytowka', 'z_kto_placi', 'kasa_rachunek', 'kasa_strata', 'kasa_relikt', 'kasa_zostaje', 'mia_placa',
    't_trzynascie', 't_teksas', 't_1900', 'mia_uslugi', 't_towar', 'pay_nalezy', 'kl_licznik', 'kl_gotuje', 'kl_spokoj', 'mia_gora', 'pay_linijki',
    'pay_swiatla', 'koda_auto',
}
POWAGA = {"pow_laska", "pow_watpliwosci", "pow_presja", "pow_alzacja"}  # bez gagów i bez muzycznych żartów
TEMATY = {  # temat muzyki → ujęcia (nowy bodziec przy każdej części filmu)
    "hak": {"hak_gwiazdy", "hak_prosba", "hak_talerze", "hak_wolny", "hak_powrot", "hak_zaluzje", "hak_pytanie"},
    "droga1900": {"list_bras", "h1_droga", "h1_auta", "f_garaz", "f_dokad", "h1_ksiazki", "h1_srodek", "f_dom", "h1_guma", "f_ta_sama", "f_jak",
                  "t_1900"},
    "maszyna": {"h1_warsztat", "h1_szacunek", "h2_reklamy", "h2_cena", "m_jeden", "h2_inspektor", "m_sedzia", "list_wizyty", "h2_gwiazdka",
                "m_droga", "pay_jedna", "pay_dwie", "pay_trzy", "m_guma"},
    "wolnosc": {"list_post", "list_wolny", "list_klienci", "czek_zima", "wol_tak", "wol_nikt", "wol_rok", "wol_cykl"},
    "duchy": {"pow_dyrektor", "pow_dwie", "b_pozwolenie", "z_komu", "str_sasiedzi", "str_wizytowka", "str_duchy", "z_kto_placi"},
    "miasta": {"kasa_rachunek", "kasa_strata", "kasa_relikt", "kasa_zostaje", "kasa_po_co", "mia_placa", "t_trzynascie", "t_teksas", "t_kupuja",
               "mia_uslugi", "t_towar", "mia_glos"},
    "payoff": {"pay_nalezy", "pay_sprzedawca", "mia_gora", "pay_plateau", "pay_linijki", "pay_wskazowki", "pay_swiatla", "pay_reklama",
               "koda_auto", "uklon_opon"},
}


def temat_muzyki(klucz):
    """Temat muzyki ujęcia (dzwiek_baza.py): nowy bodziec przy każdej części, jeden temat najwyżej ok. 90 s."""
    if klucz in POWAGA:
        return "cisza"
    for temat, klucze in TEMATY.items():
        if klucz in klucze:
            return temat
    return "kuchnia"


BEZ_NAGRAN = [False]
SLOWNIE = {"1900": "nineteen hundred", "1926": "nineteen twenty-six", "2011": "twenty eleven", "2017": "twenty seventeen",
           "2019": "twenty nineteen"}

# (akt, tytuł, opis, [(scena, miejsca, [(beat = odsłona, [(klucz, kadr, ruch, sekundy albo None, opis, dźwięk), …]), …]), …])
AKTY = [
    (0, "The Tire Company's Star", 'Hak: kucharz oddaje gwiazdy firmie od opon, wychodzi, a po roku jest z powrotem; pytanie filmu w 0:30.', [
        ('Hak', 'Kuchnia Brasa → Czarny blat w kuchni, z bliska → Sala jadalna → Płaskowyż Aubrac, dom na wzgórzu → Uliczka restauracji → Sień z drzwiami wejściowymi', [
            ('kuchnia_serwis', [
                ('hak_gwiazdy', 'PP', 'naj', None,
                 '0,0 s trzy gwiazdy już ciągną go za nitki w bok, a sos kipi; 1,3 s na „three” trzecia gwiazda dopina się do pęku, kolana się uginają; 3,6 s na „restaurant” siada na oponie i miesza dalej. Opona: siada na niej jak na taborecie.',
                 'Lektor EN: "This chef has three stars, the highest honor a restaurant can get." · Dźwięk: para, brzęk trzech gwiazd'),
            ]),
            ('blat_koperta', [
                ('hak_prosba', 'D', 'naj', None,
                 '0,0 s nóż już przecina pierwszą nitkę; 0,6 s na „asking” pękają druga i trzecia; 1,3 s na „tire” koperta odwraca się adresem do widza; 3,2 s na „back” dłoń dociska klapkę, róg gwiazdy wystaje. Opona: koperta stoi oparta o jej bieżnik.',
                 'Lektor EN: "But he\'s asking a tire company to take them back." · Dźwięk: trzy pęknięcia nitek, szelest papieru'),
            ]),
            ('sala_swiece', [
                ('hak_talerze', 'PO', 'pan', None,
                 '0,0 s talerze suną po nitkach nad stolikami, kamera płynie z nimi; 2,1 s na „plates” jeden talerz ląduje przed gościem; 4,3 s na „inspectors” wszyscy naraz zasłaniają twarze kartami dań; 4,7 s na „judge” nad kartami zostają same oczy. Opona: oprawia lustro nad kominkiem.',
                 'Lektor EN: "Because any of today\'s five hundred plates could be the one its inspectors judge." · Dźwięk: gwar, sztućce, jedno wspólne klapnięcie kart'),
            ]),
            ('plaskowyz_swit', [
                ('hak_wolny', 'PŚ', 'stat', None,
                 '0,0 s kucharz już wychodzi z mgły na łąkę; 1,3 s na „out” ostatnia nitka zsuwa się z ramion, a czapka sama się prostuje. Opona: leży w trawie jako kwietnik.',
                 'Lektor EN: "So they let him out." · Dźwięk: wiatr, jeden wydech'),
            ]),
            ('kuchnia_styczen', [
                ('hak_powrot', 'Z', 'szarp', None,
                 '0,0 s pierwsza gwiazda jest już w powietrzu nad blatem; 1,7 s na „back” uderza o blat; 3,6 s na „two” spada druga, garnki podskakują; 5,1 s na „want” pusta trzecia nitka kiwa mu się przed nosem. Opona: wisi na haku między patelniami.',
                 'Lektor EN: "But a year later he\'s back in the book, with two stars he didn\'t want." · Dźwięk: dwa uderzenia, drugie niżej'),
            ]),
            ('uliczka_zmierzch', [
                ('hak_zaluzje', 'PO', 'jaz', None,
                 '0,0 s pierwsza żaluzja leci w dół; 1,7 s na „closing” reszta zatrzaskuje się jak domino, na każdej ląduje CLOSED; 4,3 s na „keep” jazda staje przy ostatnim oknie: on dalej miesza. Opona: stoi pod szyldem jako stojak na rowery.',
                 'Lektor EN: "Other chefs got out by closing their restaurants. He just wanted to keep cooking." · Dźwięk: pięć coraz bliższych zatrzaśnięć, potem sama chochla'),
            ]),
            ('sien_noc', [
                ('hak_pytanie', 'Z', 'naj', None,
                 '0,0 s klucz już się obraca w zamku; 1,7 s na „say” łańcuch wskakuje na miejsce; 4,3 s na „tires” szparą pod drzwiami wsuwa się papierowa gwiazda; 4,7 s w pauzie: kucharz patrzy w dół, zjeżdża tytuł filmu. Opona: blokuje drzwi zamiast krzesła.',
                 'Lektor EN: "So why can\'t a chef say no to a company that sells tires?" · Dźwięk: klucz, łańcuch, szuranie papieru'),
            ]),
        ]),
    ]),
    (1, 'The Book That Sells Rubber', '1900 i maszyna zaufania: za mało zużytej gumy, darmowa książka z powodami do jazdy, tajni sędziowie i trzy gwiazdy, które mierzą drogę.', [
        ('1900: za mało zużytej gumy', 'Płaskowyż Aubrac, dom na wzgórzu → Kredowy trakt → Wozownia przy willi, 1900 → Mapa Francji → Drukarnia przewodnika → Kuchnia Brasa → Jeden stolik i szatnia', [
            ('plaskowyz_zachod', [
                ('list_bras', 'PO', 'naj', None,
                 '0,0 s krowa już idzie do okna, huśtawka się buja; 0,8 s na „Sébastien” przy oknie zjeżdża podpis SÉBASTIEN BRAS; 4,6 s na „plateau” krowa czyta kartę dań przez szybę. Opona: huśtawka na jedynym drzewie.',
                 'Lektor EN: "His name is Sébastien Bras, and his restaurant sits alone on a high plateau in France." · Dźwięk: wiatr, dzwonek krowy'),
            ]),
            ('trakt_wulkany', [
                ('h1_droga', 'PO', 'odj', None,
                 '0,0 s bracia już pchają wózek pod górę; 1,6 s na „once” zjeżdża zawieszka FRANCE, 1900; 3,9 s na „anyone” ślimak wyprzedza wózek, bracia patrzą po sobie. Opona: koło ich wózka.',
                 'Lektor EN: "But the company he\'s asking once had the opposite problem: hardly anyone to sell to." · Dźwięk: skrzypiące koło, świerszcze'),
            ]),
            ('trakt_pyl', [
                ('h1_auta', 'PP', 'jaz', None,
                 '0,0 s auto pędzi w chmurze pyłu, bracia biegną za nim; 0,8 s na „Michelin” nad biegnącymi podpisy ANDRÉ i ÉDOUARD; 4,6 s na „cars” auto kaszle i staje, bracia wpadają na zderzak. Opona: na aucie i na ramieniu Édouarda.',
                 'Lektor EN: "Two brothers named Michelin made tires, and France had fewer than three thousand cars." · Dźwięk: silnik, trzy kaszlnięcia, stuk'),
            ]),
            ('wozownia_kurz', [
                ('f_garaz', 'D', 'stat', None,
                 '0,0 s pająk dociąga ostatnią nitkę między szprychami; 1,6 s na „leaves” kura mości się na masce; 3,5 s na „replacing” sieć napina się i brzęczy jak struna. Opona: jej koło pod pajęczyną, w środku kadru.',
                 'Lektor EN: "And a tire that never leaves the garage never needs replacing." · Dźwięk: gdakanie, struna'),
            ]),
            ('mapa_sciana', [
                ('f_dokad', 'PP', 'naj', None,
                 '0,0 s Édouard już wbija pinezkę tuż obok domu; 2,4 s na „somewhere” André przekłada ją dalej; 3,9 s na „farther” Édouard jeszcze dalej; 4,6 s na „better” ostatnia trafia w ramę mapy. Opona: obciążnik na sznurku od mapy.',
                 'Lektor EN: "So the brothers had to give people somewhere to go, the farther the better." · Dźwięk: trzy stuknięcia, czwarte w drewno'),
            ]),
            ('drukarnia_prasa', [
                ('h1_ksiazki', 'PŚ', 'jaz', None,
                 '0,0 s prasa pracuje na pełnych obrotach; 1,2 s na „thousand” książki zlatują z taśmy łukiem; 3,5 s na „twelve” kierowca prosi o jedną, na kolana spada dwanaście; 5,0 s w pauzie: auto siada na osiach. Opona: koło zamachowe prasy.',
                 'Lektor EN: "They printed thirty-five thousand guides and gave them away, twelve for every car." · Dźwięk: rytm prasy, dwanaście klapnięć, jęk resorów'),
            ]),
            ('trakt_makieta', [
                ('h1_srodek', 'D', 'naj', None,
                 '0,0 s okładka już się unosi; 2,0 s na „tire” wstaje mechanik z kołem; 2,7 s na „gas” kupiec z blaszanką benzyny; 3,9 s na „bed” hotelik z łóżkiem; 5,0 s na „dinner” talerz, a spod niego wyjeżdża droga. Opona: leży na stronie jako rysunek.',
                 'Lektor EN: "Inside was how to change a tire, buy gas, find a bed, and find dinner." · Dźwięk: cztery papierowe kliknięcia'),
            ]),
            ('trakt_home', [
                ('f_dom', 'PO', 'jaz', None,
                 '0,0 s auto pędzi prosto na drogowskaz HOME; 1,6 s na „except” pasażer wychyla się z auta; 3,5 s na „back” przekręca HOME tak, że pokazuje przed siebie. Opona: zapasowa przypięta z tyłu auta.',
                 'Lektor EN: "Everything a driver could need, except a reason to turn back." · Dźwięk: gumowa trąbka, skrzypnięcie słupka'),
            ]),
            ('mapa_trasa', [
                ('h1_guma', 'D', 'stat', None,
                 '0,0 s opona już toczy się po mapie i sypie okruszkami; 0,8 s na „mile” chudnie z każdym obrotem; 3,1 s na „rubber” zostaje obrączka, André wsuwa ją na palec. Opona: sama gra główną rolę.',
                 'Lektor EN: "Because every extra mile wore away a little more rubber." · Dźwięk: szuranie coraz cieńsze, ding'),
            ]),
            ('kuchnia_chlodnia', [
                ('f_ta_sama', 'PŚ', 'szarp', None,
                 '0,0 s wielka okładka już napiera na framugę chłodni; 1,2 s na „book” Bras zapiera się o nią plecami; 4,6 s na „century” buty mu się ślizgają, kartki sypią szronem. Opona: wisi na haku obok drzwi chłodni.',
                 'Lektor EN: "But that\'s the very book Bras couldn\'t get out of, more than a century later." · Dźwięk: wiatr z chłodni, trzeszczenie grzbietu'),
            ]),
            ('stolik_ranek', [
                ('f_jak', 'Z', 'naj', None,
                 '0,0 s Bras już idzie z talerzem między krzesłami na stołach; 1,6 s na „booklet” przy stoliku siedzi chuda książeczka pod serwetą; 4,2 s na „power” Bras stawia talerz i mnie ścierkę; 5,4 s na „chef” książeczka przewraca kartkę, on podskakuje. Opona: podstawa parasola przy drzwiach.',
                 'Lektor EN: "So where does a free booklet for drivers get that kind of power over a chef?" · Dźwięk: kroki, kartka w ciszy'),
            ]),
        ]),
        ('Maszyna zaufania', 'Warsztat z oponami, ok. 1919 r. → Drukarnia przewodnika → Bistro, lata 20. → Jeden stolik i szatnia → Rynek z bistrami, 1926 → Mapa Francji → Rozstaje z drogowskazami', [
            ('garaz_stol', [
                ('h1_warsztat', 'PP', 'naj', None,
                 '0,0 s mechanik już wali młotkiem w blat; 3,9 s na „guides” najazd pod blat: trzy książki zamiast nogi; 5,8 s na „workbench” André wyciąga jedną, narzędzia zjeżdżają mechanikowi na stopę. Opona: stos pod ścianą.',
                 'Lektor EN: "The story goes that a tire shop was using the free guides to prop up a workbench." · Dźwięk: młotek, lawina narzędzi, jęk mechanika'),
                ('h1_szacunek', 'Z', 'naj', None,
                 '0,0 s André już zdmuchuje wióry z okładki; 2,4 s na „respect” dopisuje ołówkiem cenę; 3,5 s na „pay” mechanik wyciąga z kieszeni guzik; 4,2 s w pauzie: guzik dzwoni o blat. Opona: stos pod ścianą.',
                 'Lektor EN: "So André Michelin decided that people only respect what they pay for." · Dźwięk: dmuchnięcie, ołówek, guzik'),
            ]),
            ('drukarnia_strona', [
                ('h2_reklamy', 'PP', 'pan', None,
                 '0,0 s sprzedawcy już krzyczą z ramek jeden przez drugiego; 0,8 s na „editions” kamera płynie wzdłuż strony większej od człowieka; 3,5 s na „advertisers” najgłośniejszy wychyla się z ramki do pasa. Opona: koło zamachowe prasy.',
                 'Lektor EN: "But the early editions had been partly paid for by advertisers." · Dźwięk: ściana głosów, każdy inny'),
                ('h2_cena', 'PŚ', 'szarp', None,
                 '0,0 s Édouard już bierze zamach młotkiem; 2,0 s na „seven” przybija tabliczkę 7 FRANCS; 4,2 s na „threw” André wyrzuca krzyczące ramki przez okno; 5,8 s w pauzie: ostatni sprzedawca trzyma się framugi, a potem nie. Opona: koło zamachowe prasy.',
                 'Lektor EN: "So once people had to pay seven francs for it, the brothers threw the advertisements out." · Dźwięk: młotek, krzyki cichnące w dole'),
            ]),
            ('garaz_lada', [
                ('m_jeden', 'Z', 'naj', None,
                 '0,0 s chuda książka już się rozgląda, komu się ukłonić; 0,8 s na „customer” kłania się pustej ladzie; 2,4 s na „driver” podnoszą ją dwie dłonie w rękawiczkach do jazdy. Opona: okrągły dzwonek na ladzie, w miniaturze.',
                 'Lektor EN: "That left one customer to please: the driver holding the book." · Dźwięk: jeden dzwonek'),
            ]),
            ('bistro_krata', [
                ('h2_inspektor', 'Z', 'naj', None,
                 '0,0 s zza rozłożonej gazety już pracuje widelec; 3,1 s na „secret” w gazecie otwierają się dwie dziury na oczy; 4,6 s na „pay” ręka odsuwa darmowy deser i kładzie monety. Opona: okrągły cień na ścianie, od koła przed oknem.',
                 'Lektor EN: "So the brothers sent people out to eat in secret, and inspectors still pay for every meal." · Dźwięk: widelec, monety po jednej'),
                ('m_sedzia', 'PP', 'odj', None,
                 '0,0 s kucharz już przekrzykuje się z wąsatym szyldem; 1,6 s na „ad” szyld się poddaje i zwija w rulon; 4,2 s na „judge” kucharz odwraca się do gazety i zdejmuje czapkę; 6,1 s w pauzie: widelec odłożony na talerz. Opona: przewieszona przez oparcie krzesła.',
                 'Lektor EN: "You can argue with an ad. It\'s harder to argue with a judge who paid for dinner." · Dźwięk: kłótnia, potem zupełna cisza'),
            ]),
            ('stolik_stozek', [
                ('list_wizyty', 'PO', 'naj', None,
                 '0,0 s stożek światła już stoi, gość w kapeluszu kroi mięso; 0,8 s na „Bras” Bras zagląda zza kotary; 4,2 s na „year” światło gaśnie; 5,4 s na „when” zapala się: krzesło puste, tylko się buja. Opona: podstawa parasola przy drzwiach.',
                 'Lektor EN: "And that\'s who Bras was cooking for, two or three times a year, never knowing when." · Dźwięk: pstryk, skrzypienie krzesła'),
            ]),
            ('rynek_ranek', [
                ('h2_gwiazdka', 'PO', 'odj', None,
                 '0,0 s pierwsza mała gwiazda już spada na szyld; 1,6 s na „star” stuka o szyld, w drzwiach staje kucharz w szlafroku; 2,4 s na „forty-six” gwiazdy lecą na cały rynek, kucharze patrzą w niebo. Opona: wystawiona przed garażem na rogu.',
                 'Lektor EN: "The verdict was a small star, and forty-six restaurants got one in 1926." · Dźwięk: stuk, potem grad stuknięć'),
            ]),
            ('mapa_nic', [
                ('m_droga', 'PŚ', 'jaz', None,
                 '0,0 s pierwsza gwiazda już ciągnie czerwoną nić przez mapę; 1,2 s na „three” dochodzą dwie następne, każda dalej od domu; 3,9 s na „drive” nić napina się jak miarka krawiecka. Opona: szpulka, z której schodzi nić.',
                 'Lektor EN: "But one star became three, and what they measured was the drive." · Dźwięk: terkot szpulki, brzdęk nici'),
            ]),
            ('rozstaje_dzien', [
                ('pay_jedna', 'PP', 'jaz', None,
                 '0,0 s auto jedzie, drogowskaz już spada z góry; 0,1 s na „star” wbija się przy drodze; 2,4 s na „stop” auto grzecznie zwalnia. Opona: na aucie.',
                 'Lektor EN: "One star: high-quality cooking, worth a stop." · Dźwięk: wbicie słupka, hamulec'),
                ('pay_dwie', 'PŚ', 'szarp', None,
                 '0,0 s drugi słupek wbija się tuż przed autem; 2,0 s na „detour” droga wygina się jak makaron, auto skręca razem z nią. Opona: na aucie.',
                 'Lektor EN: "Two stars: excellent cooking, worth a detour." · Dźwięk: sprężyna'),
                ('pay_trzy', 'PO', 'odj', None,
                 '0,0 s trzeci słupek uderza i droga strzela do przodu; 2,0 s na „special” rozwija się po horyzont, aż pod samotny dom; 2,4 s na „journey” pasażer wyrzuca przez okno wszystkie inne plany. Opona: na aucie, już cieńsza.',
                 'Lektor EN: "Three stars: exceptional cuisine, worth a special journey." · Dźwięk: rozwijany rulon, fruwające kartki'),
            ]),
            ('mapa_okruszki', [
                ('m_guma', 'D', 'jaz', None,
                 '0,0 s czarne kółko już sunie po mapie; 2,0 s na „longer” trasa rośnie, a kółko chudnie; 5,4 s na „behind” okruszki układają się za nim jak po gumce, na końcu czeka widelec. Opona: samo czarne kółko, coraz cieńsze.',
                 'Lektor EN: "So the better the dinner, the longer the drive, and the more rubber you leave behind." · Dźwięk: szuranie, wiatr zza kurtyny'),
            ]),
        ]),
    ]),
    (2, 'The Perfect Plate', 'Pułapka doskonałości: gwiazda w spadku, sala pełna podejrzanych, prośba o wyjście i cztery miesiące ciszy.', [
        ('Pułapka doskonałości', 'Płaskowyż Aubrac, dom na wzgórzu → Kuchnia Brasa → Czarny blat w kuchni, z bliska → Sala jadalna → Sala przy wielkim oknie → Biuro z okienkiem podawczym → Archiwum roczników', [
            ('plaskowyz_kolejka', [
                ('p_ktos', 'PO', 'naj', None,
                 '0,0 s ostatnie auto już dojeżdża do kolejki; nad każdym autem buja się na nitce pusty żołądek; 1,8 s na „cook” w jedynym żółtym oknie pojawia się Bras z rondlem; 4,5 s na „journey” żołądki burczą i podskakują jeden po drugim aż do drzwi. Opona: na pierwszym aucie w kolejce.',
                 'Lektor EN: "But somebody has to cook at the end of that special journey." · Dźwięk: silnik gaśnie, trzy burczenia'),
            ]),
            ('kuchnia_1999', [
                ('list_ojciec', 'PP', 'pan', None,
                 '0,0 s ojciec już zdejmuje z haka ciężki pęk gwiazd; zawieszka 1999; 2,7 s na „father” zakłada go synowi na szyję jak medal; 4,2 s na „pressure” syn schodzi o pół metra w dół, a ojciec otrzepuje ręce. Opona: leży pod nogą krzywego stołu.',
                 'Lektor EN: "Bras had inherited that third star from his father, along with the pressure." · Dźwięk: brzęk gwiazd, jęk podłogi'),
            ]),
            ('blat_salatka', [
                ('list_salatka', 'D', 'stat', None,
                 '0,0 s pęseta Brasa już niesie listek nad talerz; 2,4 s na „sixty” z góry sypie się na talerz deszcz listków i płatków; 3,9 s na „changes” ostatni kwiatek pyli, Bras kicha i zdmuchuje pół sałatki. Opona: odbija się w srebrnej pokrywie.',
                 'Lektor EN: "The family\'s famous salad has up to sixty ingredients, and it changes every day." · Dźwięk: ciche pstryki listków, kichnięcie'),
            ]),
            ('sala_lina', [
                ('list_talerz', 'PŚ', 'naj', None,
                 '0,0 s kelner już stawia krok na linie nad salą, z jednym talerzem na wyciągniętej dłoni; 1,2 s na „plate” lina się kołysze, talerz przechyla się na palcach; 3,9 s na „reputation” łapie równowagę, druga ręka wyrzucona w bok; 4,2 s w pauzie: sala wstrzymuje oddech, świece przygasają. Opona: oprawia lustro nad kominkiem.',
                 'Lektor EN: "But a single bad plate, he said, could cost him his reputation." · Dźwięk: skrzypienie liny, zduszony wdech sali'),
                ('str_winni', 'PO', 'pan', None,
                 '0,0 s reflektor śledczy już przesuwa się po stolikach; 0,8 s na „dining” pierwszy gość w świetle podnosi ręce; 1,6 s na „everybody” za nim drugi i trzeci; 2,4 s na „guilty” pies też podnosi łapy. Opona: oprawia lustro nad kominkiem.',
                 'Lektor EN: "So in his dining room, everybody looked guilty." · Dźwięk: pstryk reflektora, trzy wdechy, pisk psa'),
            ]),
            ('okno_bulaj', [
                ('str_para', 'Z', 'naj', None,
                 '0,0 s w okrągłym okienku samotny gość już wącha widelec; 2,7 s na „couple” kamera przesuwa się do pary, która szepcze nad talerzem; 4,6 s na „bite” wszyscy naraz odwracają się prosto do nas. Opona: rama okrągłego okienka w drzwiach.',
                 'Lektor EN: "Was it the man eating alone, or the couple who whispered after every bite?" · Dźwięk: szept, nagła cisza'),
            ]),
            ('kuchnia_lodowka', [
                ('list_post', 'PP', 'naj', None,
                 '0,0 s Bras już szarpie stronę z grubej książki; 0,9 s na „2017” zjeżdża zawieszka SEPTEMBER 2017; 2,5 s na „asked” strona odrywa się z trzaskiem; 4,2 s na „leave” Bras przypina ją magnesem na lodówce, obok listy zakupów. Opona: wisi na haku między patelniami.',
                 'Lektor EN: "So in September 2017 he officially asked the guide to leave him out." · Dźwięk: rozdzierany papier, pstryk magnesu'),
            ]),
            ('okno_lato', [
                ('list_wolny', 'Z', 'naj', None,
                 '0,0 s Bras już ściąga przez głowę ciężką nitkę; 1,2 s na „famous” nitka spada, na szyi zostaje jasny ślad; 4,2 s na „free” za szybą przelatuje ptak, Bras prostuje się i patrzy za nim. Opona: za szybą, jako kwietnik w trawie.',
                 'Lektor EN: "He might be less famous, he said, but at least he\'d feel free." · Dźwięk: brzęk nitki o podłogę, skrzydła'),
            ]),
            ('okienko_kolejka', [
                ('list_klienci', 'Z', 'naj', None,
                 '0,0 s urzędnik już wychyla się z okienka i kręci głową nad stroną Brasa; 3,1 s na „restaurateurs” oddaje mu ją przez okienko; 4,6 s na „customers” wskazuje ponad jego ramieniem, a kolejka macha rękawiczkami. Opona: przycisk do papierów wielkości biurka.',
                 'Lektor EN: "But the guide said the book isn\'t meant for restaurateurs. It\'s meant for customers." · Dźwięk: stempel, szelest strony, chóralne „ahem”'),
            ]),
            ('plaskowyz_skrzynka', [
                ('czek_zima', 'PO', 'odj', None,
                 '0,0 s listonosz już brnie pod górę w pierwszych płatkach; 0,8 s na „snow” śnieg gęstnieje i zasypuje skrzynkę po klapkę; 3,1 s na „still” listonosz zagląda do pustej skrzynki; 3,9 s na „answer” siada na torbie i zjeżdża w dół. Opona: sanki dzieci przed domem.',
                 'Lektor EN: "Autumn turned to snow up there, and there was still no answer." · Dźwięk: kroki w śniegu, klapka skrzynki, zjazd'),
            ]),
            ('okienko_stol', [
                ('wol_tak', 'D', 'szarp', None,
                 '0,0 s nożyczki urzędnika już tną wielką stronę; zawieszka JANUARY 2018; 2,0 s na „gave” ostatnie ciach; 3,1 s na „left” urzędnik unosi wycięty domek, w stronie zostaje dziura tego samego kształtu; 4,2 s w pauzie: wycięty domek spada na blat. Opona: przycisk do papierów, na którym leży strona.',
                 'Lektor EN: "But after four months, the guide gave in and left him out." · Dźwięk: nożyczki, jedno ciach, stuk papieru'),
            ]),
            ('plaskowyz_biel', [
                ('wol_nikt', 'PP', 'naj', None,
                 '0,0 s Bras już idzie przez białe pole i zostawia jeden rząd śladów; 2,4 s na „ever” staje i ogląda się: za nim tylko jego własne ślady; 4,6 s na „stayed” krowa zza płotu kiwa mu głową, on jej odkiwuje. Opona: sanki oparte o płot.',
                 'Lektor EN: "No three-star chef in France had ever simply asked to leave and stayed open." · Dźwięk: skrzypienie śniegu, dzwonek krowy'),
            ]),
            ('kuchnia_lato', [
                ('wol_rok', 'PP', 'pan', None,
                 '0,0 s Bras już miesza sos przy otwartym oknie; 1,2 s na „year” próbuje z łyżki i dosypuje szczyptę ziół; 3,9 s na „watching” uśmiecha się do garnka, a drzwi za nim nikt nie pilnuje. Opona: stoi w niej doniczka z miętą.',
                 'Lektor EN: "So for a whole year he cooked without wondering who was watching." · Dźwięk: ciche bulgotanie, świerszcze'),
            ]),
            ('archiwum_lampa', [
                ('wol_cykl', 'Z', 'odj', None,
                 '0,0 s pod bujającą się lampą kamera już odjeżdża od rzędu grubych roczników; 2,0 s na „guide” ostatni rocznik sam dosuwa się do rzędu; 3,1 s na „every” obok otwiera się puste miejsce na następny; 3,9 s w pauzie: pstryk: lampa gaśnie, zostaje cisza. Opona: koło drabiny przy regale.',
                 'Lektor EN: "There was just one problem: the guide comes out every year." · Dźwięk: stuk książki, pstryk lampy, cisza, daleko rusza prasa'),
            ]),
        ]),
    ]),
    (3, 'One Year of Freedom', 'Zgoda trwała rok: nowy dyrektor, dwie gwiazdy, presja; duchy nie zostawiają wizytówek; kto płacił za kolacje.', [
        ('The permission lasted one year', 'Drzwi i gabinet dyrektora → Kuchnia Brasa → Ściana z kalendarzem → Sień z drzwiami wejściowymi → Sala przy wielkim oknie → Gospoda nad rzeką w Alzacji → Jeden stolik i szatnia → Domki na przedmieściu → Sala jadalna', [
            ('gabinet_drzwi', [
                ('pow_dyrektor', 'PP', 'naj', None,
                 '0,0 s majster już odkręca z drzwi tabliczkę DIRECTOR; zawieszka SEPTEMBER 2018; 2,2 s na „new” stara tabliczka spada, na jej miejsce wskakuje identyczna; 4,5 s na „changed” klamka przeskakuje na drugą stronę drzwi, majster łapie powietrze. Opona: wycieraczka przed drzwiami.',
                 'Lektor EN: "But the guide got a new director, and months later it changed its mind." · Dźwięk: śrubokręt, stuk, przeskok klamki'),
            ]),
            ('kuchnia_styczen', [
                ('pow_dwie', 'PŚ', 'szarp', None,
                 '0,0 s dwie gwiazdy już lecą z sufitu; zawieszka JANUARY 2019; 0,8 s na „back” uderzają o blat i odbijają się do garnka; 2,7 s na „two” sos chlapie na lodówkę i na wyrwaną stronę; 5,0 s na „surprised” Bras zakręca kran, choć nic z niego nie leci. Opona: wisi na haku między patelniami.',
                 'Lektor EN: "So Bras was back in the guide, with two stars, and nobody was more surprised." · Dźwięk: dwa uderzenia, chlust, pisk kranu'),
            ]),
            ('kalendarz_rok', [
                ('b_pozwolenie', 'Z', 'odj', None,
                 '0,0 s kartki już odrywają się z kalendarza i spadają jedna po drugiej; 0,8 s na „four” czwarta gruba kartka siada na papierowej zaspie; 4,2 s na „one” ostatnia kartka zwija się w rulon i chowa za ramę; 5,0 s w pauzie: jedna kartka spada w ciszy. Opona: rama zegara nad kalendarzem.',
                 'Lektor EN: "He had waited four months for permission to leave. The permission lasted one year." · Dźwięk: szelest kartek, tykanie, cisza'),
            ]),
            ('sien_swit', [
                ('pow_laska', 'PP', 'odj', None,
                 '0,0 s klucz w zamku już obraca się sam, od zewnątrz; 2,0 s na „next” łańcuch wysuwa się i zwisa; 3,1 s na „undo” klamka opada; Bras stoi po naszej stronie i nie rusza się. Opona: dalej blokuje drzwi, na nic.',
                 'Lektor EN: "What one director had allowed, the next could simply undo." · Dźwięk: klucz, łańcuch, klamka; bez muzyki'),
            ]),
            ('okno_zima', [
                ('pow_watpliwosci', 'Z', 'naj', None,
                 '0,0 s za szybą pada śnieg, kamera już dojeżdża do Brasa; 1,2 s na „contradictory” w szybie pojawia się odbicie dwóch gwiazd, dokładnie na jego ramionach; 4,2 s na „doubts” Bras powoli opuszcza głowę. Opona: za szybą, w trawie, prawie zarośnięta.',
                 'Lektor EN: "Bras called the decision contradictory, and said it had left him with doubts." · Dźwięk: wiatr za szybą, prawie cisza'),
            ]),
            ('kuchnia_zawor', [
                ('pow_presja', 'D', 'stat', None,
                 '0,0 s spod zaworu szybkowaru już wymyka się pierwsza nitka pary; 3,5 s na „choice” zawór zaczyna drżeć; 5,4 s na „pressure” drży mocniej, pokrywa napina się pod zatrzaskiem; 5,8 s w pauzie: zawór drży, bez muzyki. Opona: wisi w tle, nieostra.',
                 'Lektor EN: "He felt the message was that a restaurant has no choice but to live under pressure." · Dźwięk: syk, drżenie metalu, bez akcentu muzycznego'),
            ]),
            ('alzacja_rzeka', [
                ('pow_alzacja', 'PP', 'naj', None,
                 '0,0 s rodzina już stoi przed gospodą pod szyldem z trzema gwiazdami; 2,4 s na „lost” nitka napina się i zabiera trzecią gwiazdę w górę; 4,2 s na „fifty-one” wszyscy patrzą za nią, najstarszy zdejmuje czapkę. Opona: oparta o ścianę gospody, w cieniu.',
                 'Lektor EN: "That same day, a family in Alsace lost its third star after fifty-one years." · Dźwięk: woda, wiatr w wierzbach, cichy brzęk nitki'),
            ]),
            ('stolik_szatnia', [
                ('z_komu', 'PP', 'naj', None,
                 '0,0 s Bras z kopertą już idzie prosto na płaszcz w kapeluszu; 1,6 s na „argue” wyciąga kopertę i podnosi kapelusz, żeby spojrzeć w oczy; 3,1 s na „anyone” pod kapeluszem jest drugi kapelusz; 4,6 s na „inspector” płaszcz osuwa się z haka, w środku nikogo. Opona: podstawa parasola przy drzwiach.',
                 'Lektor EN: "But there was nobody to argue with, because hardly anyone ever meets an inspector." · Dźwięk: kroki, puknięcie kapelusza, szelest płaszcza'),
            ]),
            ('domki_wieczor', [
                ('str_sasiedzi', 'PO', 'jaz', None,
                 '0,0 s mężczyzna w kapeluszu już idzie z teczką wzdłuż żywopłotu; 2,0 s na „neighbors” nad żywopłotem wyskakują tabliczki SPY? i DENTIST?; 2,7 s na „knew” trzecia sąsiadka przebija je: SPY!. Opona: huśtawka w ogródku.',
                 'Lektor EN: "One former inspector says even his neighbors never knew what he did." · Dźwięk: zraszacz, trzy klapnięcia tabliczek'),
            ]),
            ('stolik_swieca', [
                ('str_wizytowka', 'D', 'stat', None,
                 '0,0 s wizytówka już zjeżdża po obrusie na pusty talerz; 2,0 s na „card” obraca się napisem do nas: NOT A GHOST; 3,9 s na „ghosts” kelner sięga po nią, a wizytówka przelatuje mu przez palce. Opona: podstawa parasola przy drzwiach.',
                 'Lektor EN: "Some used to leave a business card, to show they weren\'t ghosts." · Dźwięk: ślizg kartonika, cichy brzdęk'),
                ('str_duchy', 'PŚ', 'odj', None,
                 '0,0 s świeca już gaśnie, kelner znika w mroku razem ze stolikiem; 1,2 s na „gone” świeca zapala się: talerz czysty, serwetka złożona, nikogo; 3,9 s na „leave” kelner zagląda pod obrus. Opona: podstawa parasola przy drzwiach.',
                 'Lektor EN: "But that custom is gone, so now the ghosts don\'t even leave a card." · Dźwięk: dmuchnięcie, zapałka, szelest obrusa'),
            ]),
            ('sala_rachunek', [
                ('z_kto_placi', 'PŚ', 'pan', None,
                 '0,0 s Bras już idzie z rachunkiem do pierwszego stolika; 2,4 s na „say” pierwszy gość zjeżdża pod obrus; 3,5 s na „paying” za nim drugi i trzeci; 5,0 s na „dinners” ostatni znika, na krzesłach zostają same kapelusze; 5,4 s w pauzie: kurtyna, dzwonek kasy. Opona: oprawia lustro nad kominkiem.',
                 'Lektor EN: "So if the chef doesn\'t get a say, who\'s been paying for all those dinners?" · Dźwięk: kroki, cztery szurnięcia, dzwonek kasy'),
            ]),
        ]),
    ]),
    (4, 'Cities Pick Up the Tab', 'Miasta jako nowi klienci: przewodnik tracił pieniądze, teraz płacą rady turystyki, a kucharz jest towarem na mapie.', [
        ('Miasta jako nowi klienci', 'Pokój rachunków → Sala muzealna z gablotą → Drukarnia przewodnika → Płaskowyż Aubrac, dom na wzgórzu → Plac przed ratuszem → Stół z mapą Ameryki → Bulwar w Teksasie → Kredowy trakt → Mapa Francji → Biuro z okienkiem podawczym', [
            ('rachunki_lampa', [
                ('kasa_rachunek', 'PP', 'naj', None,
                 '0,0 s rachunek długi jak dywan już wjeżdża przez drzwi do pokoju księgowego; 2,2 s na „company” księgowy łapie jego koniec i czyta; 4,8 s na „bill” rachunek owija go po szyję. Opona: fotel księgowego.',
                 'Lektor EN: "For years it was the company, and ghosts run up quite a bill." · Dźwięk: szuranie papieru, maszyna do liczenia'),
                ('kasa_strata', 'D', 'szarp', None,
                 '0,0 s strzałka wykresu już zjeżdża po nitkach w dół; 2,1 s na „fifteen” przebija blat biurka, spada tabliczka −€15M; 4,6 s na „2011” przebija podłogę, z dziury bucha kurz. Opona: fotel księgowego.',
                 'Lektor EN: "The guide was losing more than fifteen million euros a year by 2011." · Dźwięk: gwizd w dół, dwa trzaski'),
            ]),
            ('gablota_muzeum', [
                ('kasa_relikt', 'PŚ', 'odj', None,
                 '0,0 s konsultanci już opuszczają szklany klosz na książkę; 0,8 s na „company” stawiają przed nią słupki ze sznurem; 3,9 s na „relic” książka puka od środka w szkło. Opona: eksponat w sąsiedniej gablocie.',
                 'Lektor EN: "Consultants warned the company that it could end up as a relic." · Dźwięk: szkło o drewno, trzy puknięcia'),
            ]),
            ('drukarnia_hala', [
                ('kasa_zostaje', 'PO', 'jaz', None,
                 '0,0 s dłoń kierownika już wisi nad dźwignią STOP; 2,0 s na „easy” kierownik cofa rękę; 3,5 s na „company” poleruje dźwignię rękawem; 4,6 s na „printing” maszyna rusza, książki jadą na taśmie. Opona: koło zamachowe prasy.',
                 'Lektor EN: "Closing it would have been the easy choice. But the company kept on printing." · Dźwięk: cisza hali, pisk polerowania, rozruch maszyny'),
            ]),
            ('plaskowyz_noc', [
                ('kasa_po_co', 'Z', 'naj', None,
                 '0,0 s książka w futrze i cylindrze już pozuje na sankach, błyska flesz; 0,8 s na „marketing” obraca się bokiem, a za nią ciągnie się po śniegu długi rachunek; 2,7 s na „someone” burmistrz wychyla się z ciemności i podnosi koniec rachunku; 5,0 s na „tab” Bras w oknie zasłania firankę. Opona: sanki, na których pozuje książka.',
                 'Lektor EN: "It was brand marketing. Years later, Michelin found someone else to pick up the tab." · Dźwięk: flesz, śnieg, szelest rachunku, kółka firanki'),
            ]),
            ('ratusz_poludnie', [
                ('mia_placa', 'PO', 'pan', None,
                 '0,0 s orkiestra już gra, burmistrz idzie z czekiem wielkim jak drzwi; 1,6 s na „pay” kładzie czek na tacy, kelner ugina się pod nim; 3,1 s na „guide” przewodnik na poduszce kłania się burmistrzowi. Opona: bęben orkiestry.',
                 'Lektor EN: "These days, tourism boards often pay to bring the guide to town." · Dźwięk: orkiestra dęta, jęk tacy'),
            ]),
            ('mapa_usa', [
                ('t_trzynascie', 'PO', 'pan', None,
                 '0,0 s pierwsze chorągiewki już wbijają się w mapę; 2,1 s na „America” sypią się następne, jest ich dwanaście; 4,9 s na „deal” przy każdej ląduje koperta; 5,7 s na „that” trzynasta wbija się w kanapkę. Opona: podkładka pod kawę na rogu mapy.',
                 'Lektor EN: "All thirteen guides started in North America since 2019 came with a deal like that." · Dźwięk: seria puknięć, trzynaste miękkie'),
            ]),
            ('teksas_bulwar', [
                ('t_teksas', 'PP', 'jaz', None,
                 '0,0 s pięciu burmistrzów w kapeluszach już idzie do jednego parkometru; 1,6 s na „five” pierwszy wrzuca worek monet; 2,7 s na „two” za nim po kolei cztery następne; 4,6 s na „dollars” parkometr dzwoni i drukuje menu. Opona: szyld warsztatu nad bulwarem.',
                 'Lektor EN: "For the one in Texas, five cities paid two hundred and seventy thousand dollars each." · Dźwięk: pięć ciężkich brzęków, dzwonek, drukarka'),
            ]),
            ('ratusz_poludnie', [
                ('t_kupuja', 'Z', 'naj', None,
                 '0,0 s burmistrz już zdejmuje wieko z wielkiego pudełka; 0,8 s na „stars” zagląda do środka: gwiazdy nie ma; 2,0 s na „inspectors” z pudełka wstaje sam kapelusz z płaszczem; 3,9 s na „tourists” za kapeluszem ustawia się wycieczka z aparatami. Opona: bęben orkiestry.',
                 'Lektor EN: "That doesn\'t buy stars. It buys inspectors, and the hope that tourists will follow." · Dźwięk: wieko, zdziwione tuby orkiestry, migawki'),
            ]),
            ('trakt_korek', [
                ('t_1900', 'PŚ', 'jaz', None,
                 '0,0 s burmistrz już pcha ten sam wózek z książkami wzdłuż korka; 1,7 s na „again” wrzuca książkę przez okno auta; 2,5 s na „pays” druga ląduje w następnym; 5,3 s na „go” wszyscy trąbią naraz, a ślimak dalej wyprzedza wózek. Opona: na każdym aucie w korku.',
                 'Lektor EN: "It\'s 1900 all over again: somebody pays so that you\'ll get up and go somewhere." · Dźwięk: skrzypiące koło jak w 1900, klaksony'),
            ]),
            ('ratusz_poludnie', [
                ('mia_uslugi', 'PŚ', 'naj', None,
                 '0,0 s Bras już stoi pierwszy w kolejce do okienka CUSTOMERS; 3,9 s na „user” strażnik bierze go pod ramię i przestawia do okienka MENU; 5,4 s na „industry” wręcza mu chochlę. Opona: podstawa słupka kolejkowego.',
                 'Lektor EN: "But the guide says it\'s still a service for the end user, not for the industry." · Dźwięk: gwizdek, kroki, stuk chochli'),
            ]),
            ('mapa_pinezka', [
                ('t_towar', 'Z', 'szarp', None,
                 '0,0 s kartograf już niesie małego Brasa za fartuch nad mapę; 2,0 s na „customer” stawia go na płaskowyżu i zawiesza mu metkę; 3,5 s na „pinned” przybija fartuch pinezką; 5,0 s w pauzie: pinezka siedzi, Bras w powietrzu dalej miesza w rondlu. Opona: pieczątka kartografa.',
                 'Lektor EN: "So the chef was never the customer. He\'s the merchandise, pinned to a map." · Dźwięk: stuk pinezki, dźwięk chochli'),
            ]),
            ('okienko_urna', [
                ('mia_glos', 'D', 'stat', None,
                 '0,0 s wielki czek już wsuwa się w szparę urny; 1,2 s na „bill” za nim wpada bilet parkingowy; 2,0 s na „merchandise” chochla Brasa staje w szparze; 3,5 s na „vote” Bras próbuje bokiem, też nie wchodzi; 3,9 s w pauzie: kurtyna, chochla spada obok urny. Opona: przycisk do papierów wielkości biurka.',
                 'Lektor EN: "And whoever pays the bill, the merchandise doesn\'t get a vote." · Dźwięk: szelest czeku, stuk chochli o drewno'),
            ]),
        ]),
    ]),
    (5, 'Driving Directions', 'Człowiek od opon i payoff: gwiazdy nie są kucharza, mierzą drogę; opona była w każdej scenie.', [
        ('Człowiek od opon', 'Drzwi i gabinet dyrektora → Płaskowyż Aubrac, dom na wzgórzu → Kuchnia Brasa → Czarny blat w kuchni, z bliska → Mapa Francji → Archiwum roczników', [
            ('gabinet_sciana', [
                ('pay_nalezy', 'PŚ', 'naj', None,
                 '0,0 s dyrektor już bierze z biurka kopertę z adresem TIRE COMPANY; 1,1 s na „director” zjeżdża podpis GWENDAL POULLENNEC; 4,1 s na „back” uprzejmie oddaje kopertę Brasowi; 5,6 s na „belong” Bras wpycha róg gwiazdy, róg znowu wyskakuje. Opona: wycieraczka przed drzwiami, teraz oświetlona.',
                 'Lektor EN: "The guide\'s director says a chef can\'t give his stars back, because they don\'t belong to him." · Dźwięk: szelest koperty, sprężynka'),
                ('pay_sprzedawca', 'Z', 'naj', None,
                 '0,0 s dyrektor już odwraca się do ściany ze zdjęciami; 1,6 s na „started” najazd na ramkę: on sam, młody, z wielką oponą pod pachą; 4,6 s na „salesman” dyrektor prostuje ramkę; 5,0 s w pauzie: ramka stuka o ścianę. Opona: na zdjęciu.',
                 'Lektor EN: "And he should know: he started out at the company as a tire salesman." · Dźwięk: krok, skrzypnięcie, stuk ramki'),
            ]),
            ('plaskowyz_odwilz', [
                ('kl_licznik', 'PŚ', 'naj', None,
                 '0,0 s Bras już zamiata śnieg pod wielką tabliczką na nitce; 0,5 s na „three” na tabliczce 3; 2,0 s na „none” wpada 0; 2,7 s na „two” wpada 2; 5,0 s na „one” wpada 1, a Bras nie podnosi głowy. Opona: sanki oparte o płot, nikt ich już nie chowa.',
                 'Lektor EN: "Bras had three stars, asked for none, got two, and today he\'s down to one." · Dźwięk: miotła, cztery klapnięcia tabliczek'),
            ]),
            ('kuchnia_serwis', [
                ('kl_gotuje', 'PP', 'pan', None,
                 '0,0 s Bras już miesza obiema rękami w parze, bez nitek; 1,6 s na „cooking” nakłada na talerz; 3,9 s na „door” podaje talerz prosto do nas. Opona: stoi obok kuchenki, on już na niej nie siada.',
                 'Lektor EN: "But he\'s still up there, cooking for whoever walks through the door." · Dźwięk: para, chochla, brzęk talerza'),
            ]),
            ('blat_spokoj', [
                ('kl_spokoj', 'D', 'stat', None,
                 "0,0 s pęseta Brasa już niesie ostatni kwiatek; 1,6 s na „worries” kwiatek siada na sałatce i nikt nie kicha; 3,9 s na „guide's” listek w kształcie gwiazdy ląduje w koszu. Opona: odbija się w srebrnej pokrywie.",
                 'Lektor EN: "He\'s said he no longer worries about the stars, or the guide\'s strategies." · Dźwięk: cichy pstryk, papier w koszu'),
            ]),
            ('mapa_gora', [
                ('mia_gora', 'PO', 'odj', None,
                 '0,0 s z wielkiej mapy już wypiętrza się góra z domem na szczycie; 0,8 s na „resign” góra podaje kartografowi wypowiedzenie I RESIGN; 3,9 s na „mountain” kartograf przybija je pinezką do jej zbocza; 5,8 s na „map” góra wzdycha, dom podskakuje; 6,1 s w pauzie: echo pinezki idzie po dolinie. Opona: pieczątka kartografa.',
                 'Lektor EN: "But he can\'t resign from the guide, any more than a mountain can resign from a map." · Dźwięk: papier jak lawina, stuk pinezki, echo'),
            ]),
            ('plaskowyz_lato', [
                ('pay_plateau', 'PP', 'naj', None,
                 '0,0 s drzwi auta już się otwierają, turysta wysiada przed domem; 2,4 s na „plateau” rozgląda się z miną, że to przypadek; 4,2 s na „accident” ślad opon ciągnie się za nim po horyzont, a krowa kręci głową. Opona: huśtawka na jedynym drzewie, teraz w słońcu.',
                 'Lektor EN: "And nobody ends up on a lonely plateau in southern France by accident." · Dźwięk: drzwi auta, dzwonek krowy, świerszcze'),
            ]),
            ('archiwum_latarka', [
                ('pay_linijki', 'PŚ', 'naj', None,
                 '0,0 s promień latarki już sunie po starej stronie; 3,1 s na „stop” WORTH A STOP odkleja się i odjeżdża na małych kołach; 3,5 s na „detour” WORTH A DETOUR skręca za nią; 4,2 s na „journey” WORTH A SPECIAL JOURNEY rusza ostatnia. Opona: koło drabiny przy regale.',
                 'Lektor EN: "So look again at what those three stars say: stop, detour, special journey." · Dźwięk: zapałkowe kółka, trzy małe silniki'),
            ]),
        ]),
        ('Payoff', 'Rozstaje z drogowskazami → Cała scena teatru → Serpentyna pod restaurację', [
            ('rozstaje_zmierzch', [
                ('pay_wskazowki', 'Z', 'naj', None,
                 '0,0 s Bras już zdejmuje z szyi drogowskaz z trzema gwiazdami, noszony jak medal; 2,0 s na „chef” patrzy na niego z bliska; 3,1 s na „driving” odwraca go: z tyłu jest strzałka i napis 600 KM; 3,9 s w pauzie: drogowskaz skrzypi i staje. Opona: za jego plecami, na aucie.',
                 'Lektor EN: "That isn\'t a grade for the chef. Those are driving directions." · Dźwięk: skrzypnięcie, cisza'),
            ]),
            ('scena_opony', [
                ('pay_swiatla', 'PO', 'odj', None,
                 '0,0 s kamera już odjeżdża od drogowskazu na ciemną scenę teatru; 0,8 s na „tire” pierwszy reflektor: taboret Brasa to opona; 1,2 s na „hiding” drugi: rama lustra; 2,4 s na „sight” trzeci: huśtawka; 3,1 s na „every” czwarty: fotel księgowego; 3,9 s na „scene” piąty: koło prasy. Opona: wszystkie naraz, każda na swoim miejscu.',
                 'Lektor EN: "There\'s been a tire hiding in plain sight in every single scene." · Dźwięk: pięć pstryknięć reflektorów, coraz wyżej'),
            ]),
            ('scena_gwiazda', [
                ('pay_reklama', 'PP', 'naj', None,
                 '0,0 s na środek pustej sceny już zjeżdża jedna papierowa gwiazda; 1,2 s na „best” za gwiazdą zapala się reflektor, na kurtynę pada cień; 3,9 s na „never” cień rośnie i okazuje się oponą. Opona: jako cień gwiazdy.',
                 'Lektor EN: "The star is the best tire ad ever made, and it never mentions a tire." · Dźwięk: nitka, pstryk, jeden akord'),
            ]),
            ('serpentyna_noc', [
                ('koda_auto', 'PO', 'jaz', 6.0,
                 '0,0 s auto z samym kapeluszem za kierownicą już bierze ostatni zakręt, światła omiatają zbocze; 2,4 s staje pod jedynym świecącym oknem; 3,4 s za nim widać ślad bieżnika pod same drzwi; 4,2 s w oknie Bras sięga po talerz; 4,8 s dzwonek przy wejściu. Opona: jej ślad na żwirze, w środku kadru.',
                 'Dźwięk: silnik, żwir, dzwonek przy wejściu'),
            ]),
            ('scena_uklon', [
                ('uklon_opon', 'PO', 'stat', 10.0,
                 '0,0 s pierwsze opony już wtaczają się na pustą scenę z obu stron; 2,6 s stają w rzędzie przy dolnej krawędzi; 3,2 s kłaniają się razem; 4,2 s prostują się i zostają, lekko kołysząc; górne trzy czwarte kadru zostaje czyste pod ekran końcowy, bez napisów. Opona: wszystkie, w ukłonie.',
                 'Dźwięk: toczenie gumy, skrzypnięcie ukłonu, motyw końcowy'),
            ]),
        ]),
    ]),
]

# ciąg = to samo miejsce i chwila idą dalej; skok = nowe miejsce, po dwukropku łącznik; dalej: pierwsza klatka i wyjście
CIAGLOSC_UJEC = {
    'hak_gwiazdy': ('skok: otwarcie filmu', 'Trzy gwiazdy już ciągną go za nitki w bok, a sos kipi', 'napięte nitki → te same nitki z bliska'),
    'hak_prosba': ('skok: napięte nitki → te same nitki z bliska', 'Nóż już przecina pierwszą nitkę', 'koperta wyjeżdża w prawo → z lewej wjeżdża talerz'),
    'hak_talerze': ('skok: koperta wyjeżdża w prawo → z lewej wjeżdża talerz', 'Talerze suną po nitkach nad stolikami, kamera płynie z nimi', 'gwar ucina się w pół tonu → cisza na łące'),
    'hak_wolny': ('skok: gwar ucina się w pół tonu → cisza na łące', 'Kucharz już wychodzi z mgły na łąkę', 'wydech → brzęk gwiazdy'),
    'hak_powrot': ('skok: wydech → brzęk gwiazdy', 'Pierwsza gwiazda jest już w powietrzu nad blatem', 'huk o blat → huk pierwszej żaluzji'),
    'hak_zaluzje': ('skok: huk o blat → huk pierwszej żaluzji', 'Pierwsza żaluzja leci w dół', 'jasne okno → jasna szpara pod drzwiami'),
    'hak_pytanie': ('skok: jasne okno → jasna szpara pod drzwiami', 'Klucz już się obraca w zamku', 'światło szpary → słońce nad wzgórzem'),
    'list_bras': ('skok: światło szpary → słońce nad wzgórzem', 'Krowa już idzie do okna, huśtawka się buja', 'łuk drogi pod domem → ten sam łuk, biały, w 1900 r.'),
    'h1_droga': ('skok: łuk drogi pod domem → ten sam łuk, biały, w 1900 r.', 'Bracia już pchają wózek pod górę', 'wózek znika w prawo → z lewej wyjeżdża auto'),
    'h1_auta': ('skok: wózek znika w prawo → z lewej wyjeżdża auto', 'Auto pędzi w chmurze pyłu, bracia biegną za nim', 'kłąb dymu zakrywa kadr → kurz w snopie słońca'),
    'f_garaz': ('skok: kłąb dymu zakrywa kadr → kurz w snopie słońca', 'Pająk dociąga ostatnią nitkę między szprychami', 'nitka pajęczyny → sznurek na mapie'),
    'f_dokad': ('skok: nitka pajęczyny → sznurek na mapie', 'Édouard już wbija pinezkę tuż obok domu', 'stuk pinezki → stuk prasy'),
    'h1_ksiazki': ('skok: stuk pinezki → stuk prasy', 'Prasa pracuje na pełnych obrotach', 'jedna książka spada na maskę → otwiera się'),
    'h1_srodek': ('skok: jedna książka spada na maskę → otwiera się', 'Okładka już się unosi', 'papierowa droga wyjeżdża w prawo → jedzie nią auto'),
    'f_dom': ('skok: papierowa droga wyjeżdża w prawo → jedzie nią auto', 'Auto pędzi prosto na drogowskaz HOME', 'koło auta → opona na mapie'),
    'h1_guma': ('skok: koło auta → opona na mapie', 'Opona już toczy się po mapie i sypie okruszkami', 'błysk obrączki → błysk chłodni'),
    'f_ta_sama': ('skok: błysk obrączki → błysk chłodni', 'Wielka okładka już napiera na framugę chłodni', 'trzask okładki → trzask rozkładanej serwety'),
    'f_jak': ('skok: trzask okładki → trzask rozkładanej serwety', 'Bras już idzie z talerzem między krzesłami na stołach', 'noga stolika → krzywa noga stołu w warsztacie'),
    'h1_warsztat': ('skok: noga stolika → krzywa noga stołu w warsztacie', 'Mechanik już wali młotkiem w blat', 'ciąg dalszy: André zostaje z książką w ręku'),
    'h1_szacunek': ('skok: książki pod nogą stołu → ta sama książka na stole', 'André zostaje z książką w ręku', 'wyjście: krzyk pierwszego sprzedawcy wchodzi przed obrazem'),
    'h2_reklamy': ('skok: krzyk pierwszego sprzedawcy wchodzi przed obrazem', 'Sprzedawcy już krzyczą z ramek jeden przez drugiego', 'ciąg dalszy: ten sam sprzedawca w kadrze'),
    'h2_cena': ('skok: ten sam sprzedawca na ścianie → ten sam sprzedawca na plakacie w biurze', 'ten sam sprzedawca w kadrze', 'wyjście: cisza po krzyku → cicha lada'),
    'm_jeden': ('skok: cisza po krzyku → cicha lada', 'Chuda książka już się rozgląda, komu się ukłonić', 'rękawiczka → rękawiczka z widelcem'),
    'h2_inspektor': ('skok: rękawiczka → rękawiczka z widelcem', 'Zza rozłożonej gazety już pracuje widelec', 'ciąg dalszy: ta sama gazeta z daleka'),
    'm_sedzia': ('skok: gazeta z bliska → ta sama gazeta z daleka', 'ta sama gazeta z daleka', 'wyjście: widelec na talerzu → pusty talerz w stożku światła'),
    'list_wizyty': ('skok: widelec na talerzu → pusty talerz w stożku światła', 'Stożek światła już stoi, gość w kapeluszu kroi mięso', 'ciemność → ranek na rynku'),
    'h2_gwiazdka': ('skok: ciemność → ranek na rynku', 'Pierwsza mała gwiazda już spada na szyld', 'gwiazda z nieba → gwiazda na nici'),
    'm_droga': ('skok: gwiazda z nieba → gwiazda na nici', 'Pierwsza gwiazda już ciągnie czerwoną nić przez mapę', 'napięta nić → prosta droga'),
    'pay_jedna': ('skok: napięta nić → prosta droga', 'Auto jedzie, drogowskaz już spada z góry', 'ciąg dalszy: auto rusza dalej'),
    'pay_dwie': ('skok: auto mija drogowskaz → to samo auto jedzie dalej', 'auto rusza dalej', 'wyjście: ciąg: zakręt prostuje się w dal'),
    'pay_trzy': ('skok: auto w zakręcie → to samo auto na prostej', 'zakręt prostuje się w dal', 'wyjście: okruszek gumy na drodze → kółko na mapie'),
    'm_guma': ('skok: okruszek gumy na drodze → kółko na mapie', 'Czarne kółko już sunie po mapie', 'kurtyna w 0,3 s → mgła na płaskowyżu'),
    'p_ktos': ('skok: kurtyna w 0,3 s → mgła na płaskowyżu', 'Ostatnie auto już dojeżdża do kolejki; nad każdym autem buja się na nitce pusty żołądek', 'żółte okno kuchni → słońce w tej samej kuchni, 1999'),
    'list_ojciec': ('skok: żółte okno kuchni → słońce w tej samej kuchni, 1999', 'Ojciec już zdejmuje z haka ciężki pęk gwiazd; zawieszka 1999', 'zioła na ścianie → listek w pęsecie'),
    'list_salatka': ('skok: zioła na ścianie → listek w pęsecie', 'Pęseta Brasa już niesie listek nad talerz', 'talerz na blacie → ten sam talerz na dłoni kelnera'),
    'list_talerz': ('skok: talerz na blacie → ten sam talerz na dłoni kelnera', 'Kelner już stawia krok na linie nad salą, z jednym talerzem na wyciągniętej dłoni', 'ciąg dalszy: ta sama sala, na dole zapala się reflektor'),
    'str_winni': ('skok: lina nad salą → ta sama lina, pod nią reflektor', 'ta sama sala, na dole zapala się reflektor', 'wyjście: krąg reflektora → okrągłe okienko w drzwiach'),
    'str_para': ('skok: krąg reflektora → okrągłe okienko w drzwiach', 'W okrągłym okienku samotny gość już wącha widelec', 'okrągła rama okienka → okrągły magnes na lodówce'),
    'list_post': ('skok: okrągła rama okienka → okrągły magnes na lodówce', 'Bras już szarpie stronę z grubej książki', 'strona na lodówce → nitka spadająca z szyi'),
    'list_wolny': ('skok: strona na lodówce → nitka spadająca z szyi', 'Bras już ściąga przez głowę ciężką nitkę', 'jasna szyba → jasne okienko urzędu'),
    'list_klienci': ('skok: jasna szyba → jasne okienko urzędu', 'Urzędnik już wychyla się z okienka i kręci głową nad stroną Brasa', 'machające rękawiczki → płatki śniegu'),
    'czek_zima': ('skok: machające rękawiczki → płatki śniegu', 'Listonosz już brnie pod górę w pierwszych płatkach', 'skrzynka na listy → stół urzędnika'),
    'wol_tak': ('skok: skrzynka na listy → stół urzędnika', 'Nożyczki urzędnika już tną wielką stronę; zawieszka JANUARY 2018', 'biała dziura w kartce → białe pole'),
    'wol_nikt': ('skok: biała dziura w kartce → białe pole', 'Bras już idzie przez białe pole i zostawia jeden rząd śladów', 'biel śniegu → biel letniej firanki'),
    'wol_rok': ('skok: biel śniegu → biel letniej firanki', 'Bras już miesza sos przy otwartym oknie', 'jasna kuchnia → jedna lampa w archiwum'),
    'wol_cykl': ('skok: jasna kuchnia → jedna lampa w archiwum', 'Pod bujającą się lampą kamera już odjeżdża od rzędu grubych roczników', 'ciemność → jasny korytarz'),
    'pow_dyrektor': ('skok: ciemność → jasny korytarz', 'Majster już odkręca z drzwi tabliczkę DIRECTOR; zawieszka SEPTEMBER 2018', 'stuk tabliczki → stuk gwiazd o blat'),
    'pow_dwie': ('skok: stuk tabliczki → stuk gwiazd o blat', 'Dwie gwiazdy już lecą z sufitu; zawieszka JANUARY 2019', 'krople sosu na stronie → kartki kalendarza'),
    'b_pozwolenie': ('skok: krople sosu na stronie → kartki kalendarza', 'Kartki już odrywają się z kalendarza i spadają jedna po drugiej', 'kartka na podłodze → zimne światło na podłodze sieni'),
    'pow_laska': ('skok: kartka na podłodze → zimne światło na podłodze sieni', 'Klucz w zamku już obraca się sam, od zewnątrz', 'świt w świetliku → świt za wielką szybą'),
    'pow_watpliwosci': ('skok: świt w świetliku → świt za wielką szybą', 'Za szybą pada śnieg, kamera już dojeżdża do Brasa', 'szara szyba → czerń kuchni'),
    'pow_presja': ('skok: szara szyba → czerń kuchni', 'Spod zaworu szybkowaru już wymyka się pierwsza nitka pary', 'para → mróz nad rzeką'),
    'pow_alzacja': ('skok: para → mróz nad rzeką', 'Rodzina już stoi przed gospodą pod szyldem z trzema gwiazdami', 'czapka w dłoni → kapelusz na wieszaku'),
    'z_komu': ('skok: czapka w dłoni → kapelusz na wieszaku', 'Bras z kopertą już idzie prosto na płaszcz w kapeluszu', 'kapelusz na wieszaku → kapelusz idący wzdłuż żywopłotu'),
    'str_sasiedzi': ('skok: kapelusz na wieszaku → kapelusz idący wzdłuż żywopłotu', 'Mężczyzna w kapeluszu już idzie z teczką wzdłuż żywopłotu', 'tabliczka sąsiadki → wizytówka na talerzu'),
    'str_wizytowka': ('skok: tabliczka sąsiadki → wizytówka na talerzu', 'Wizytówka już zjeżdża po obrusie na pusty talerz', 'ciąg dalszy: ten sam talerz, świeca gaśnie'),
    'str_duchy': ('ciąg', 'ten sam talerz, świeca gaśnie', 'wyjście: pusty stolik → sala pełna gości'),
    'z_kto_placi': ('skok: pusty stolik → sala pełna gości', 'Bras już idzie z rachunkiem do pierwszego stolika', 'rachunek w dłoni Brasa → rachunek długi jak dywan'),
    'kasa_rachunek': ('skok: rachunek w dłoni Brasa → rachunek długi jak dywan', 'Rachunek długi jak dywan już wjeżdża przez drzwi do pokoju księgowego', 'ciąg dalszy: księgowy zawinięty w rachunek patrzy na wykres'),
    'kasa_strata': ('skok: księgowy zawinięty w rachunek → ten sam księgowy pod wykresem', 'księgowy zawinięty w rachunek patrzy na wykres', 'wyjście: kurz z dziury → kurz w gablocie'),
    'kasa_relikt': ('skok: kurz z dziury → kurz w gablocie', 'Konsultanci już opuszczają szklany klosz na książkę', 'szkło gabloty → szyba nad maszyną drukarską'),
    'kasa_zostaje': ('skok: szkło gabloty → szyba nad maszyną drukarską', 'Dłoń kierownika już wisi nad dźwignią STOP', 'książka na taśmie → książka w futrze na sankach'),
    'kasa_po_co': ('skok: książka na taśmie → książka w futrze na sankach', 'Książka w futrze i cylindrze już pozuje na sankach, błyska flesz', 'rękawiczka z rachunkiem → ręce z wielkim czekiem'),
    'mia_placa': ('skok: rękawiczka z rachunkiem → ręce z wielkim czekiem', 'Orkiestra już gra, burmistrz idzie z czekiem wielkim jak drzwi', 'czek na tacy → koperty na mapie'),
    't_trzynascie': ('skok: czek na tacy → koperty na mapie', 'Pierwsze chorągiewki już wbijają się w mapę', 'chorągiewka na mapie → szyld nad bulwarem'),
    't_teksas': ('skok: chorągiewka na mapie → szyld nad bulwarem', 'Pięciu burmistrzów w kapeluszach już idzie do jednego parkometru', 'wydrukowane menu → pudełko z prezentem'),
    't_kupuja': ('skok: wydrukowane menu → pudełko z prezentem', 'Burmistrz już zdejmuje wieko z wielkiego pudełka', 'ruszająca wycieczka → ruszający korek'),
    't_1900': ('skok: ruszająca wycieczka → ruszający korek', 'Burmistrz już pcha ten sam wózek z książkami wzdłuż korka', 'kolejka aut → kolejka do okienka'),
    'mia_uslugi': ('skok: kolejka aut → kolejka do okienka', 'Bras już stoi pierwszy w kolejce do okienka CUSTOMERS', 'strażnik ustawia Brasa → kartograf ustawia go na mapie'),
    't_towar': ('skok: strażnik ustawia Brasa → kartograf ustawia go na mapie', 'Kartograf już niesie małego Brasa za fartuch nad mapę', 'główka pinezki → szpara urny'),
    'mia_glos': ('skok: główka pinezki → szpara urny', 'Wielki czek już wsuwa się w szparę urny', 'kurtyna → wycieczka po gabinecie dyrektora'),
    'pay_nalezy': ('skok: kurtyna → wycieczka po gabinecie dyrektora', 'Dyrektor już bierze z biurka kopertę z adresem TIRE COMPANY', 'ciąg dalszy: dyrektor odwraca się do ściany zdjęć'),
    'pay_sprzedawca': ('skok: krzywa ramka za dyrektorem → ta sama ramka z bliska', 'dyrektor odwraca się do ściany zdjęć', 'wyjście: ramka prostuje się → tabliczka zjeżdża na nitce'),
    'kl_licznik': ('skok: ramka prostuje się → tabliczka zjeżdża na nitce', 'Bras już zamiata śnieg pod wielką tabliczką na nitce', 'miotła → chochla'),
    'kl_gotuje': ('skok: miotła → chochla', 'Bras już miesza obiema rękami w parze, bez nitek', 'talerz do kamery → talerz na łupku'),
    'kl_spokoj': ('skok: talerz do kamery → talerz na łupku', 'Pęseta Brasa już niesie ostatni kwiatek', 'listek nad koszem → zbocze góry na mapie'),
    'mia_gora': ('skok: listek nad koszem → zbocze góry na mapie', 'Z wielkiej mapy już wypiętrza się góra z domem na szczycie', 'dom na papierowej górze → dom na płaskowyżu'),
    'pay_plateau': ('skok: dom na papierowej górze → dom na płaskowyżu', 'Drzwi auta już się otwierają, turysta wysiada przed domem', 'ślad opon → promień latarki'),
    'pay_linijki': ('skok: ślad opon → promień latarki', 'Promień latarki już sunie po starej stronie', 'litery na kołach → drogowskaz'),
    'pay_wskazowki': ('skok: litery na kołach → drogowskaz', 'Bras już zdejmuje z szyi drogowskaz z trzema gwiazdami, noszony jak medal', 'strzałka → reflektor na scenie'),
    'pay_swiatla': ('skok: strzałka → reflektor na scenie', 'Kamera już odjeżdża od drogowskazu na ciemną scenę teatru', 'gasną reflektory → jeden na kurtynie'),
    'pay_reklama': ('skok: gasną reflektory → jeden na kurtynie', 'Na środek pustej sceny już zjeżdża jedna papierowa gwiazda', 'krąg światła na kurtynie → reflektory auta w nocy'),
    'koda_auto': ('skok: krąg światła na kurtynie → reflektory auta w nocy', 'ruch od pierwszej klatki', 'gasną światła auta → półmrok sceny'),
    'uklon_opon': ('skok: gasną światła auta → półmrok sceny', 'ruch od pierwszej klatki', 'koniec filmu'),
}

# Przemiana stroju / wieku lalki w ujęciu (Wytyczne 1.35)
PRZEMIANY = {
    "m_sedzia": [("kucharz_bistro", "kucharz_bistro__bez_kapelusza")],  # czapka spada z głowy osobnym wycinkiem
}
# Kto wchodzi albo znika w trakcie ujęcia celowo (rekwizyt, drzwi, obrus, kapelusz)
WEJSCIA_W_UJECIU = {
    "list_wizyty": ["inspektor"],  # gaśnie lampa, zostaje puste krzesło
    "h2_gwiazdka": ["kucharz 1", "kucharz 2", "kucharz 3", "kucharz 4"],  # wychodzą z drzwi swoich restauracji
    "p_ktos": ["Bras"],  # wysuwa się zza parapetu w oświetlonym oknie
    "str_para": ["para 1", "samotny gość"],  # w okienku drzwi sala przesuwa się w okienku drzwi
    "str_duchy": ["inspektor"],  # zdmuchnięty jak dym
}
WEJSCIA_NA_CIECIU = {
    "str_duchy": ["inspektor"],  # siedzi przy stoliku od pierwszej klatki, bo to duch: kelner go zdmuchuje
}

_NAGRANIA = {}
_START = {}


def kwestia(dzwiek):
    m = re.search(r'Lektor EN:\s*"([^"]+)"', dzwiek or "")
    return m.group(1) if m else ""


def slowa_kwestii(t):
    for a, b in SLOWNIE.items():
        t = re.sub(rf"(?<!\w){re.escape(a)}(?!\w)", b, t)
    return re.findall(r"[\w']+", t)


def liczba_slow(t):
    """Rok czytany jako trzy słowa (tak liczył zatwierdzony szkic)."""
    return len(re.findall(r"[\w']+", re.sub(r"\b\d{4}\b", "x x x", t)))


def nagranie(dzwiek):
    """Długość nagranej kwestii (lektor_en/*.json) albo None."""
    txt = kwestia(dzwiek)
    if not txt or BEZ_NAGRAN[0] or not LEKTOR.exists():
        return None
    if not _NAGRANIA:
        for f in LEKTOR.glob("*.json"):
            if f.name.endswith(".slowa.json"):
                continue
            m = json.loads(f.read_text(encoding="utf-8"))
            dl = m.get("duration") or m.get("seconds")
            if m.get("text") and dl:
                _NAGRANIA[m["text"]] = float(dl)
    return _NAGRANIA.get(txt)


def _starty():
    """Sekunda ujęcia, w której zaczyna się głos (ujemna: J-cut); pierwsza kwestia aktu wchodzi po rozsunięciu kurtyny."""
    if not _START:
        for n, _t, _o, sceny in AKTY:
            byl = False
            for _s, _m, beaty in sceny:
                for _b, shots in beaty:
                    for x in shots:
                        txt = kwestia(x[5])
                        if not txt:
                            continue
                        _START[txt] = (ODDECH_START if not _START else ODDECH_AKT if n >= 2 and not byl
                                       else ODDECH_HAK if n == 0 else ODDECH_DOM)
                        byl = True
    return _START


def okno_tempa(dzwiek, hak=False):
    txt = kwestia(dzwiek)
    return (_starty()[txt], liczba_slow(txt) / TEMPO_EN) if txt else (0.0, 0.0)


def okno_kwestii(dzwiek, hak=False):
    start, dl = okno_tempa(dzwiek, hak)
    real = nagranie(dzwiek) if dl else None
    return (start, real if real else dl)


def _norm(s):
    return re.sub(r"[^\w']", "", s.lower())


def slowa_nagrania(dzwiek):
    """Początki słów nagranej kwestii (lektor_en/*.slowa.json), dopasowane do słów z rozpiski, albo None."""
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
        m = {a + j: rt[b + j][1] for a, b, n in sm.get_matching_blocks() for j in range(n)}
        if not m:
            return None
        dl = nagranie(dzwiek) or max(m.values()) + 0.4
        out, znane = [], sorted(m.items())
        for i in range(len(ws)):
            if i in m:
                out.append(m[i])
                continue
            lo = max(((k, v) for k, v in znane if k < i), default=(-1, 0.0))
            hi = min(((k, v) for k, v in znane if k > i), default=(len(ws), dl))
            out.append(lo[1] + (hi[1] - lo[1]) * (i - lo[0]) / (hi[0] - lo[0]))
        return out
    return None


def ujecia(akt=None):
    """Płaska lista ujęć: (akt, nr w akcie, klucz, kadr, ruch, sekundy, opis, dźwięk). Długość = głos + pauza (jak w zatwierdzonym
    szkicu), sąsiednie ujęcia różnią się co najmniej o 0,25 s."""
    out, prev = [], None
    for n, _t, _o, sceny in AKTY:
        k = 0
        for _s, _m, beaty in sceny:
            for _b, shots in beaty:
                for klucz, kadr, ruch, sec, opis, dzwiek in shots:
                    k += 1
                    if sec is None:
                        start, mowa = okno_kwestii(dzwiek)
                        pauza = max(PAUZA_HAK if n == 0 else PAUZA[PRZERWA.get(klucz, "u")],
                                    PAUZA_PUENTA if klucz in RETENCJA["puenta"] else 0.0,
                                    PAUZA_CISZA if klucz in RETENCJA["cisza"] else 0.0)
                        baza = round(start + mowa + pauza, 1)
                        s = baza
                        for krok in [0] + [z * d for d in range(1, 12) for z in (1, -1)]:
                            kand = round(baza + krok * 0.1, 1)
                            if kand < max(2.8, start + mowa + 0.45) or (prev is not None and abs(kand - prev) < 0.25):
                                continue
                            s = kand
                            break
                        prev = s
                        sec = round(s + WYDLUZ.get(klucz, 0.0), 1)
                    if akt is None or akt == n:
                        out.append((n, k, klucz, kadr, ruch, sec, opis, dzwiek))
    return out


def odslona(klucz):
    """Odsłona (beat) ujęcia, np. „kuchnia_serwis”."""
    return next(b for _n, _t, _o, sc in AKTY for _s, _m, bt in sc for b, sh in bt for x in sh if x[0] == klucz)


def kontrola_rytmu(rows=None):
    """Kontrola rytmu i kompletności rozpiski (Wytyczne 1.9, 1.35; Szybka pracownia, przepis)."""
    rows = rows or ujecia()
    uw = []
    for i, r in enumerate(rows):
        if 0 < i < len(rows) - 1 and r[5] < 3.0 and rows[i - 1][5] > 6.0 and rows[i + 1][5] > 6.0:
            uw.append(f"{r[2]}: samotne krótkie ujęcie {r[5]} s między {rows[i - 1][5]} a {rows[i + 1][5]} s")
        chwile = [float(x.replace(",", ".")) for x in re.findall(r"(\d+(?:,\d+)?)\s*s\b", r[6])]
        if len(chwile) < 2:
            uw.append(f"{r[2]}: mniej niż 2 chwile wydarzeń w opisie")
        if kwestia(r[7]) and chwile and max(chwile) > r[5] - 0.5:
            uw.append(f"{r[2]}: ostatnie zdarzenie {max(chwile)} s za blisko cięcia ({r[5]} s)")
        if r[2] not in CIAGLOSC_UJEC:
            uw.append(f"{r[2]}: brak wpisu w CIAGLOSC_UJEC")
        if "Opona:" not in r[6]:
            uw.append(f"{r[2]}: brak opony w opisie")
    sr = sum(r[5] for r in rows) / len(rows)
    if not 5.0 <= sr <= 6.5:
        uw.append(f"średnia długość ujęcia {sr:.2f} s poza 5,0–6,5 s")
    return uw


if __name__ == "__main__":
    rows = ujecia()
    total = sum(r[5] for r in rows)
    uw = kontrola_rytmu(rows)
    zd = sum(1 for r in rows if r[3] in ("Z", "D")) / len(rows) * 100
    print(f"Michelin, rozpiska: {len(rows)} ujęć, {int(total // 60)}:{total % 60:04.1f}, śr. {total / len(rows):.2f} s, Z+D {zd:.1f}%, uwagi: {len(uw)}")
    for u in uw:
        print("  UWAGA:", u)
    sys.exit(1 if uw else 0)
