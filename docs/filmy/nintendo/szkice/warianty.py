"""Szkice ujęć filmu o Nintendo: różne szkielety tej samej prawdziwej historii (pula ujęć: pula.py).

A · The Repairman            — za konserwatorem: dwa ratunki, a trzeci niesie do prezesa cudzą kartkę
B · Two Thousand Dead Machines — jedna noc 1981 i pytanie „kto zaniósł szkice?”, przeszłość wchodzi między jej sceny
C · The President's Bad Ideas — za prezesem: mecz „plan kontra przypadek”, trzy rundy i tablica wyników
D · The Repairman, od magazynu — hybryda B + A wskazana przez reżysera 21.12.2026: start B, potem jedna oś Yokoia do muzeum

A, B i C zostają do porównania; hotele na godziny wycięte wszędzie (decyzja reżysera, 21.12.2026).
"""
from pula import IDEA_EN, PULA

IDEA_PL = "Firmy nie ratuje plan prezesa, tylko człowiek, na którego nikt nie liczył."


def w(k, **zmiany):
    """Ujęcie z puli ze zmienioną kwestią, opisem albo łącznikiem."""
    assert k in PULA, k
    return {**PULA[k], **zmiany}


def n(k, m, kadr, ruch, kw, opis, lacz="", *, st=0, ak=0, gag=0, pow_=0, pu=0, ci=0, p="u", sec=None):
    """Ujęcie nowe, tylko w tym szkicu."""
    assert k not in PULA, k
    return dict(k=k, m=m, kadr=kadr, ruch=ruch, kw=kw, opis=opis, lacz=lacz, st=st, ak=ak, gag=gag, pow=pow_, pu=pu, ci=ci,
                p=p, sec=sec, bt=k)


def w_z(wariant, k, **zmiany):
    """Ujęcie w brzmieniu z innego wariantu (hybryda bierze start z B)."""
    return {**next(x for _a, _s, uj in wariant["akty"] for x in uj if x["k"] == k), **zmiany}


def pula(*klucze):
    return [w(k) for k in klucze]


def od_do(pierwszy, ostatni, bez=()):
    ks = list(PULA)
    return [w(k) for k in ks[ks.index(pierwszy):ks.index(ostatni) + 1] if k not in bez]


def zapowiedz(*kolejnosc):
    """Pięć skrótów w podanej kolejności; ideę mówi zawsze pierwszy, długości zostają na miejscach 0,9/1,3/0,9/1,3/1,7."""
    out = []
    for i, (nr, sec) in enumerate(zip(kolejnosc, (0.9, 1.3, 0.9, 1.3, 1.7))):
        out.append(w(f"zap_{nr}", kw=IDEA_EN if i == 0 else "", sec=sec))
    return out


# ───────────────────────────── A · The Repairman ─────────────────────────────
A = dict(
    kod="a", tytul="A · The Repairman",
    podejscie="Idziemy za konserwatorem maszyn. Wściekli gangsterzy, bankrutująca fabryka kart i człowiek, który z nudów robi sobie "
              "składane ramię. Ratuje firmę raz, potem drugi raz przypadkiem jako kierowca, a w 1981 r. zanosi prezesowi szkice "
              "grafika, na którego też nikt nie liczył. Kończymy przy tym samym ramieniu w muzeum.",
    mocne="najprostsza droga widza (jeden bohater od pierwszej do ostatniej minuty), najmocniejsza klamra, tytuł i obraz mówią to samo",
    slabe="najbardziej chronologiczny; połowa filmu dzieje się przed Donkey Kongiem, którego widz się spodziewa",
    akty=[
        (0, "Zapowiedź", zapowiedz(1, 2, 3, 4, 5)),
        (0, "Kurtyna", [n("kurtyna", "brama65", "TYT", "stat", "This one was saved by a repairman, again and again.",
                          "Kurtyna rozsuwa się na nocną ulicę przed fabryką kart; karta tytułowa THE REPAIRMAN WHO SAVED NINTENDO "
                          "na nitkach, krój własny, bez logo.")]),
        (0, "Gangsterzy przed fabryką", [w("gang_brama", lacz="ale")] + od_do("gang_karty", "gang_most")),
        (1, "Plany prezesa", od_do("plan_rodzina", "plan_zasiew")),
        (2, "Składane ramię", od_do("reka_dyplom", "reka_koniec")),
        (3, "Dług i chory szofer", od_do("dlug_laser", "auto_morze")),
        (4, "Dwa tysiące martwych automatów", od_do("usa_test", "usa_bilans")),
        (5, "Czego nikt nie chciał", od_do("sl_slawa", "mu_koniec")),
    ],
    makro=("gang_pytanie", "usa_bilans", "How did a repairman end up saving the whole company?"),
    petle=[
        ("gang_bankrut", "usa_bilans", "Will the company go under?"),
        ("gang_most", "plan_upadek", "What happens when the president runs out of ideas?"),
        ("plan_wszystko", "plan_ryz", "Can he really sell anything?"),
        ("plan_zasiew", "reka_milion", "Who on the payroll is the rescue?"),
        ("reka_wezwanie", "reka_rozkaz", "Will Yokoi be fired for the toy?"),
        ("reka_koniec", "dlug_suma", "What will the president's new plan cost?"),
        ("dlug_suma", "auto_splata", "How will they ever pay the debt back?"),
        ("auto_dwa", "art_yokoi", "Whose accident fills the third empty spot?"),
        ("auto_morze", "usa_magazyn", "What is sailing towards disaster?"),
        ("usa_telefon", "usa_budzi", "Will anyone find a game for the dead machines?"),
        ("art_niesie", "art_yokoi", "Who carried the sketches upstairs?"),
        ("art_rym", "yo_odejscie", "What becomes of the man who keeps saving them?"),
        ("art_wolny", "sl_slawa", "What will become of the artist nobody picked?"),
        ("usa_czynsz", "usa_mario", "Will the landlord throw them out?"),
        ("usa_nienawisc", "usa_kolejka", "Will anyone play a game its own seller hates?"),
        ("gb_czesci", "gb_sto", "Can cheap grey parts beat colour?"),
        ("yo_stol", "mu_koniec", "What did Yokoi leave behind?"),
    ],
    obietnica="auto_grypa", proby=["reka_drzwi", "reka_zaklad", "art_niesie", "gb_szary"], dowod="mu_koniec",
)

# ───────────────────────────── B · Two Thousand Dead Machines ─────────────────────────────
B = dict(
    kod="b", tytul="B · Two Thousand Dead Machines",
    podejscie="Zaczynamy od największego kłopotu: Ameryka, 1981, ciemny magazyn i 2000 automatów, których nikt nie chce. Zostaje "
              "początkujący grafik z plikiem szkiców i pytanie, kto odważy się zanieść je prezesowi. Odpowiedź układa się "
              "z dwóch wejść w przeszłość, a między nimi wracamy do kartek leżących na biurku.",
    mocne="najmocniejszy start dla widza, który zna Donkey Konga; jedno pytanie trzyma dwie trzecie filmu; dwie linie czasu się przeplatają",
    slabe="fabryka kart i yakuza wchodzą dopiero w 0:43; skoki w czasie wymagają bardzo czytelnych zawieszek",
    akty=[
        (0, "Zapowiedź", zapowiedz(3, 5, 1, 2, 4)),
        (0, "Kurtyna", [n("kurtyna", "magazyn_usa", "TYT", "stat", "Nintendo needed two of them, and only one ever got famous.",
                          "Kurtyna rozsuwa się na ciemny magazyn; karta tytułowa na nitkach, krój własny, bez logo.")]),
        (0, "Magazyn, 1981", [
            n("b_magazyn", "magazyn_usa", "PO", "odj", "In an American warehouse, nearly two thousand brand-new arcade machines are already dead.",
              "Zawieszka „AMERICA, 1981”: Minoru Arakawa (podpis) pociąga dźwignię; rzędy automatów zapalają się po horyzont i gasną "
              "jeden po drugim, ostatni tuż przy jego nosie.", "ale", st=1, ak=1),
            n("b_rodzina", "ulica_usa", "PP", "naj", "Nobody wants them, and they could sink Nintendo's whole American branch.",
              "Nocna ulica: Arakawa wystawia automat na chodnik z kartką FREE; przechodzień dokłada obok drugi, identyczny.",
              "dlatego", st=1, ak=1, gag=1),
            w("usa_telefon", kw="The boss's son-in-law begs Kyoto for a new game to put inside them."),
            w("usa_zajeci", kw="But Kyoto's main designers are all busy with a hit of their own."),
            w("art_malarz", kw="That leaves a staff artist with a pile of sketches and no experience."),
            n("b_pytanie", "korytarz", "PO", "naj", "So who would dare carry a beginner's drawings to the president?",
              "Pusty, bardzo długi korytarz do drzwi prezesa; kartka zjeżdża po podłodze, staje w połowie drogi i wraca.",
              "dlatego", st=1, gag=1, ci=1),
        ]),
        (1, "Gangsterzy i konserwator", [
            w("gang_brama", kw="The answer begins sixteen years earlier, with furious gangsters at a factory gate.", lacz="dlatego"),
            w("gang_karty", kw="Nintendo made playing cards, and these men had lost money on defective ones."),
            w("gang_yokoi", kw="So a young repairman named Gunpei Yokoi had to watch over the card machines."),
            w("plan_nora", kw="The company had sold handmade cards since 1889, but its best customers were gamblers."),
            w("plan_talia"),
            w("plan_rodziny", kw="But president Hiroshi Yamauchi wanted respectable customers, so he put Disney on the cards."),
            w("plan_przesyt"),
            *pula("plan_wszystko", "plan_taxi", "plan_ryz", "plan_1964", "plan_upadek", "plan_zasiew"),
        ]),
        (2, "Składane ramię", od_do("reka_dyplom", "reka_milosc")),
        (2, "Powrót do 1981: skąd te automaty", [
            w("usa_test", kw="But the machines dying in 1981 had once looked like a hit.", lacz="ale"),
            *pula("usa_zaklad", "usa_rejs"),
            n("b_powrot1", "deska81", "D", "naj", "Now the branch is dying, and the artist's drawings are still waiting for somebody to carry them.",
              "Zawieszka „KYOTO, 1981”: na desce leży plik kartek (rewersem do nas), obok stygnie herbata, a cień drzwi prezesa sięga aż do "
              "krawędzi blatu.", "ale", st=1, p="a"),
        ]),
        (3, "Dług i chory szofer", [
            w("dlug_laser", kw="The boss, meanwhile, had a new plan: laser shooting ranges in old bowling alleys.", lacz="ale"),
            *pula("dlug_kredyt", "dlug_ropa", "dlug_suma", "dlug_lata", "auto_grypa", "auto_yokoi", "auto_pasazer", "auto_pociag",
                  "auto_pomysl", "auto_sharp", "auto_gra", "auto_splata", "auto_dwa"),
            w("art_zart", kw="The third surprise was the artist, hired by a boss who reportedly wanted engineers, not painters.", lacz="dlatego"),
            w("art_wolny", kw="Shigeru Miyamoto's ideas were usually turned down, but now, by chance, he had a whole game."),
            n("b_powrot2", "korytarz", "PP", "naj", "But at last somebody picks his drawings up and heads for the president's door.",
              "Ten sam korytarz: czyjeś plecy, plik kartek pod pachą, krok coraz szybszy; twarzy nie widać.", "ale", st=1, ak=1),
            w("art_yokoi", kw="It's the repairman, once again."),
        ]),
        (4, "Jeden guzik", [
            w("art_rym", kw="He had once stood in that office with a toy, waiting to be shouted at."),
            n("b_ryzyko", "gabinet81", "Z", "naj", "Now he was vouching for a beginner, and his own name was on the line.",
              "Zbliżenie: Yokoi trzyma kartki o chwilę za długo; prezes ciągnie za drugi koniec, papier się napina.", "ale", st=1, gag=1),
            *pula("art_popeye", "art_goryl", "art_guzik"),
            w("art_kod", m="statek80", kadr="PO",
              opis="Noc na oceanie: na dziobie frachtowca jedno małe pudełko z układami, przywiązane jak skarb; fale z listew "
                   "ustępują mu z drogi."),
            *pula("usa_srubki", "usa_czynsz", "usa_mario", "usa_nienawisc", "usa_bar",
                  "usa_budzi", "usa_kolejka", "usa_bilans"),
        ]),
        (5, "Ten, który nie został sławny", [
            *pula("sl_slawa", "kz_kieszen", "kz_krzyz", "gb_czesci", "gb_motto", "gb_szary", "gb_sto", "vb_klapa", "yo_odejscie", "yo_droga", "yo_stol", "mu_fabryka", "mu_monety", "mu_koniec"),
        ]),
    ],
    makro=("b_pytanie", "art_yokoi", "Who would carry a beginner's drawings to the president?"),
    petle=[
        ("b_magazyn", "usa_bilans", "Will anyone empty the warehouse?"),
        ("kurtyna", "yo_stol", "Which of the two never got famous?"),
        ("gang_brama", "reka_milion", "What do gangsters have to do with a video game?"),
        ("plan_wszystko", "plan_upadek", "Can the president sell anything?"),
        ("plan_zasiew", "reka_milion", "Who on the payroll is the rescue?"),
        ("reka_wezwanie", "reka_rozkaz", "Will Yokoi be fired for the toy?"),
        ("b_powrot1", "art_yokoi", "Who will pick the drawings up?"),
        ("dlug_suma", "auto_splata", "How will they pay the debt back?"),
        ("auto_dwa", "art_yokoi", "What fills the third empty spot on the shelf?"),
        ("art_popeye", "usa_budzi", "Can they save the game without Popeye?"),
        ("usa_nienawisc", "usa_kolejka", "Will anyone play a game its own seller hates?"),
        ("gb_szary", "gb_sto", "Can the grey machine beat colour?"),
        ("yo_stol", "mu_koniec", "What did Yokoi leave behind?"),
    ],
    obietnica="dlug_suma", proby=["reka_drzwi", "auto_pasazer", "b_ryzyko", "gb_szary"], dowod="mu_koniec",
)

# ───────────────────────────── C · The President's Bad Ideas ─────────────────────────────
C = dict(
    kod="c", tytul="C · The President's Bad Ideas",
    podejscie="Idziemy za prezesem Yamauchim. Film jest meczem: plan prezesa kontra przypadek, trzy rundy, tablica wyników na sznurkach. "
              "W każdej rundzie prezes przegrywa z kimś z zaplecza: konserwatorem, kierowcą, grafikiem. Na końcu okazuje się, "
              "że miał jeden talent: poznawał cudzy dobry pomysł.",
    mocne="najśmieszniejszy i najbardziej nietypowy (bohaterem jest ten, kto się myli); tablica wyników daje wyraźny rytm i trzy finały",
    slabe="tytuł o konserwatorze pasuje słabiej (lepszy byłby inny); widz lubi Yokoia, a tu wchodzi on dopiero w 1:35",
    akty=[
        (0, "Zapowiedź", zapowiedz(1, 4, 2, 3, 5)),
        (0, "Kurtyna", [n("kurtyna", "gabinet", "TYT", "stat", "Nintendo's president learned that the hard way, three times.",
                          "Kurtyna rozsuwa się na gabinet; karta tytułowa na nitkach, krój własny, bez logo.")]),
        (0, "Prezes i jego pomysły", [
            n("c_plany", "kuchnia61", "PP", "szarp", "His instant rice blew up in his face.",
              "Biała fabryka: Hiroshi Yamauchi (podpis) nachyla się nad garnkiem, pokrywka wylatuje, ryż oblepia mu okulary; "
              "przeciera dwa kółka i patrzy dalej.", "dlatego", st=1, ak=1, gag=1),
            n("c_taxi", "taxi61", "PO", "jaz", "His taxi drivers revolted, and his laser guns left a mountain of debt.",
              "Postój: kierowcy siadają na maskach z założonymi rękami; czerwona smuga lasera przecina kadr i strąca tablicę TAXI.",
              "dlatego", st=1, ak=1, gag=1),
            n("c_gra", "salon_usa", "Z", "naj", "He reportedly never played a video game in his life.",
              "Zbliżenie: w neonowym salonie Yamauchi ogląda automat (tyłem do nas) od spodu, z boku, po czym odkłada na niego kapelusz.",
              "ale", gag=1),
            n("c_pytanie", "gabinet", "PŚ", "naj", "So how did a man with such bad ideas build Nintendo?",
              "Yamauchi stoi między stosem skreślonych planów a zdjęciem firmy, które na jego oczach rozrasta się poza ramę.",
              "dlatego", st=1, gag=1, ci=1),
            n("c_mecz", "gabinet", "PO", "odj", "Let's keep score: the president's plans against pure accident.",
              "Z sufitu gabinetu zjeżdża tablica wyników: PLAN 0 : 0 ACCIDENT; prezes poprawia krawat jak przed meczem.",
              "dlatego", ak=1, gag=1),
        ]),
        (1, "Runda pierwsza: karty", [
            w("plan_rodzina", kw="Yamauchi took over the family card business at twenty-two.", lacz="dlatego"),
            *pula("plan_nora", "plan_talia", "plan_rodziny", "plan_przesyt", "plan_wszystko"),
            w("plan_ryz", kw="But the taxis ended in a fight, and almost nobody wanted seconds of the rice.", lacz="ale"),
            *pula("plan_1964", "plan_upadek"),
            w("gang_brama", kw="But he had another problem: furious gangsters were banging on the factory gate.", lacz="ale"),
            w("gang_karty", kw="They had lost serious money, and they blamed defective cards."),
            w("gang_yokoi", kw="So a young repairman, Gunpei Yokoi, had to watch over the machines."),
            w("reka_dyplom"), w("reka_warsztat"),
            *pula("reka_chwyt", "reka_wezwanie", "reka_drzwi", "reka_rozkaz", "reka_zaklad", "reka_nazwa", "reka_milion", "reka_dzieci",
                  "reka_awans"),
            n("c_wynik1", "gabinet", "D", "naj", "One point to accident, and none to the president.",
              "Detal tablicy: składane ramię samo przekłada cyfrę, PLAN 0 : 1 ACCIDENT; prezes udaje, że szuka czegoś w szufladzie.",
              "dlatego", gag=1, pu=1, p="a"),
        ]),
        (2, "Runda druga: dług", [
            w("dlug_laser", kw="But he wanted a rematch, so he turned old bowling alleys into laser shooting ranges.", lacz="ale"),
            *pula("dlug_kredyt", "dlug_ropa", "dlug_suma", "dlug_lata", "auto_grypa", "auto_yokoi", "auto_pasazer", "auto_pociag",
                  "auto_pomysl", "auto_sharp", "auto_gra", "auto_splata"),
            n("c_wynik2", "gabinet81", "D", "naj", "Two points to accident, and the president was still on zero.",
              "Detal tablicy: cyfra zmienia się od kichnięcia szofera za drzwiami, PLAN 0 : 2 ACCIDENT.", "dlatego", gag=1, pu=1),
            w("auto_morze", kw="But the family's biggest bet was already at sea."),
        ]),
        (3, "Runda trzecia: magazyn", [
            *pula("usa_test", "usa_zaklad", "usa_rejs", "usa_magazyn", "usa_telefon", "usa_zajeci", "art_malarz", "art_zart", "art_wolny",
                  "art_szkice", "art_niesie", "art_yokoi", "art_rym", "art_popeye", "art_goryl", "art_guzik", "art_kod", "usa_srubki",
                  "usa_czynsz", "usa_mario",
                  "usa_nienawisc", "usa_bar", "usa_budzi", "usa_kolejka"),
            n("c_wynik3", "gabinet81", "PP", "odj", "Three nil, and every single time the winner had to pass through his door.",
              "Tablica PLAN 0 : 3 ACCIDENT; pod nią w drzwiach mijają się konserwator, kierowca w czapce i grafik; pierwsi dwaj to ten "
              "sam człowiek.", "dlatego", gag=1, pu=1),
            n("c_talent", "gabinet_noc", "Z", "naj", "He couldn't invent a rescue, but he knew one when he saw it.",
              "Zbliżenie: Yamauchi sam gasi tablicę wyników, a na biurko stawia złożone ramię i długo na nie patrzy.",
              "ale", st=1, pu=1, p="a"),
        ]),
        (4, "Po gwizdku", [
            w("sl_slawa"),
            w("gb_czesci", kw="But Yokoi stayed backstage, building a handheld out of old, cheap parts.", lacz="ale"),
            *pula("gb_motto", "gb_szary", "gb_sto", "vb_klapa", "yo_odejscie", "yo_droga", "yo_stol"),
            n("c_prezes", "gabinet_noc", "PO", "odj", "The president stepped down in 2002, after fifty-three years in that chair.",
              "Scena poważna: pusty fotel, w którym nogi dziecka-prezesa kiedyś nie sięgały podłogi; lampa gaśnie.", "dlatego", st=1, pow_=1),
            *pula("mu_fabryka", "mu_monety"),
            w("mu_koniec", kw="His own plans are long gone, but the toy he never planned is still reaching."),
        ]),
    ],
    makro=("c_pytanie", "c_talent", "How did a man with such bad ideas build Nintendo?"),
    petle=[
        ("c_gra", "c_talent", "What was he good at, if not games?"),
        ("c_mecz", "c_wynik3", "Who wins: the plan or the accident?"),
        ("plan_wszystko", "plan_upadek", "Can he really sell anything?"),
        ("gang_brama", "reka_milion", "What will stop the gangsters and the losses?"),
        ("reka_wezwanie", "reka_rozkaz", "Will Yokoi be fired for the toy?"),
        ("dlug_laser", "dlug_suma", "Will the rematch pay off?"),
        ("dlug_suma", "auto_splata", "How will they pay the debt back?"),
        ("auto_morze", "usa_magazyn", "What is sailing towards disaster?"),
        ("usa_telefon", "usa_budzi", "Will anyone find a game for the dead machines?"),
        ("art_niesie", "art_yokoi", "Who carried the sketches upstairs?"),
        ("art_wolny", "sl_slawa", "What will become of the artist nobody picked?"),
        ("usa_nienawisc", "usa_kolejka", "Will anyone play a game its own seller hates?"),
        ("gb_szary", "gb_sto", "Can the grey machine beat colour?"),
        ("yo_droga", "mu_koniec", "What is left of the two of them?"),
    ],
    obietnica="auto_grypa", proby=["reka_drzwi", "auto_pasazer", "art_niesie", "gb_szary"], dowod="mu_koniec",
)

# ───────────────────────────── D · hybryda B + A ─────────────────────────────
D = dict(
    kod="d", tytul="D · The Repairman, from the Warehouse",
    podejscie="Hybryda wskazana przez reżysera. Zaczynamy w ciemnym magazynie w 1981 r.: prawie 2000 martwych automatów i konserwator, "
              "który niesie prezesowi rysunki początkującego. Potem cofamy się o szesnaście lat i idziemy już tylko za nim: zabawka z listewek, "
              "dług, kieszonkowa gra, magazyn, a na końcu to samo ramię w muzeum.",
    mocne="martwe automaty na pierwszej klatce i w pierwszej minucie, jeden bohater do końca; na regale prezesa przybywają kolejne ratunki, więc widz wie, "
          "ile zostało do magazynu",
    slabe="między 0:38 a 4:21 magazyn wraca tylko w kwestiach z 1:17, 2:29 i 4:03 oraz na obrazie w 3:01, więc środek muszą unieść gra Yokoia i prezesa oraz gagi",
    akty=[
        # Reżyser 21.12.2026: hak od pierwszej sekundy. Bez kurtyny startu; tytuł wisi na nitkach w d_pytanie.
        (0, "Zapowiedź", [w(f"zap_{nr}", kw=IDEA_EN if nr == 3 else "", sec=sec)
                          for nr, sec in ((3, 1.7), (5, 1.2), (2, 1.7), (1, 1.4))]),
        (0, "Magazyn, 1981", [
            w_z(B, "b_magazyn", lacz="",
                opis="Zawieszka „AMERICA, 1981”: Minoru Arakawa (podpis) szarpie dźwignię światła w górę i w dół; rzędy automatów mrugają po "
                     "horyzont i znowu gasną, ostatni tuż przy jego nosie."),
            w_z(B, "b_rodzina"),
            w_z(B, "usa_telefon", kw="The boss's son-in-law begs Kyoto for a new game."), 
            w("art_malarz", kw="But the job lands on a staff artist whose ideas are usually turned down.", lacz="ale",
              opis="Słuchawka z Ameryki przelatuje na długim kablu przez całą pracownię i spada na deskę kreślarską; Shigeru Miyamoto (podpis) "
                   "łapie ją pędzlem w zębach, a kosz obok pęka od odrzuconych kartek (rewersem do nas)."),
            n("d_niesie", "korytarz", "PP", "jaz", "And the man carrying his sketches to the president was hired to look after machines.",
              "Zawieszka „KYOTO, 1981”: bardzo długi korytarz; mężczyzna w garniturze niesie plik kartek, z tylnej kieszeni wystaje mu "
              "oliwiarka i kapie na dywan.", "ale", st=1, ak=1, gag=1),
            n("d_pytanie", "korytarz", "Z", "naj", "So how did Nintendo's fate end up in a repairman's hands?",
              "Zbliżenie: dłoń ze smugą smaru zatrzymuje się tuż przed klamką drzwi prezesa; światło zza drzwi gaśnie do jednej kreski, "
              "a na nitkach zjeżdża tytuł THE REPAIRMAN WHO SAVED NINTENDO (krój własny, bez logo).",
              "dlatego", st=1, ci=1),
        ]),
        (1, "Człowiek od maszyn", [
            n("d_start", "hala65", "PP", "jaz", "Sixteen years earlier, Nintendo made playing cards, and Gunpei Yokoi kept the machines running.",
              "Zawieszka „KYOTO, 1965”: ta sama dłoń, młodsza, z tą samą oliwiarką; Yokoi (podpis) biegnie od maszyny do maszyny, łapie kartę "
              "w locie i mierzy ją linijką; nad halą szyld PLAYING CARDS, SINCE 1889 (krój własny).", "dlatego", ak=1),
            n("d_klej", "hala65", "D", "naj", "The cards were coming unglued, so he drew the glue mixer a better blade.",
              "Detal: w kadzi z klejem kręci się krzywa łopatka; dłoń Yokoia wkłada nową, wirująca masa robi się gładka, a karta, która "
              "przed chwilą rozłaziła się na dwie, trzyma się jak drzwi sejfu.", "dlatego", ak=1, gag=1),
            w("gang_bankrut", kw="But the accounts were coming unglued too: Nintendo was going broke.",
              opis="Detal blatu prezesa: księga rozkleja się dokładnie tak jak karty, a czerwony atrament sam zalewa stronę po stronie."),
            # plany prezesa: 58 s → ok. 26 s (reżyser 21.12.2026), na końcu powrót do szkiców z 1981 r.
            n("d_mala", "usa56", "PO", "odj", "Its president, Hiroshi Yamauchi, had toured the world's biggest card company and found it disappointingly small.",
              "Zawieszka „USA, 1956”: Yamauchi (podpis) z walizką i lornetką staje pod szyldem WORLD'S BIGGEST; kamera odjeżdża, a drzwi fabryki "
              "sięgają mu do kolan.", "dlatego", st=1, gag=1, ak=1),
            w("plan_taxi", kw="So he tried taxis, and ended up fighting the drivers' union."),
            w("plan_ryz", kw="Next he cooked up instant rice, and almost nobody wanted seconds."),
            w("plan_upadek", kw="When even the cards stopped selling, he quietly braced himself for bankruptcy."),
            w("plan_zasiew", kw="But the man who'd carry those sketches was already on the payroll, with time to kill."),
        ]),
        (2, "Ratunek pierwszy: składane ramię", [
            *od_do("reka_dyplom", "reka_milion"),
            w("reka_dzieci", kw="So a quiet playing-card factory was now arming children."),
            *pula("reka_awans", "reka_milosc"),
            n("d_regal", "gabinet", "PŚ", "naj", "So that's one rescue, and the warehouse is going to need the third.",
              "Yamauchi stawia złożone ramię na pustym regale z trzema wgłębieniami; ramię samo wysuwa się i puka w drugie i trzecie.",
              "dlatego", st=1, gag=1, pu=1),
            w("reka_koniec"),
        ]),
        (3, "Ratunek drugi: dług i chory szofer", [
            *od_do("dlug_laser", "dlug_suma"),
            w("dlug_lata", opis="Yamauchi idzie przez gabinet, za nim na linie jedzie księga jak kotwica, z każdą zrzuconą kartką kalendarza grubsza; "
                                "za jego plecami ramię na regale puka w puste trzecie miejsce, gdzie na sekundę zapala się i gaśnie malutki automat."),
            w("auto_grypa"),
            w("auto_yokoi", kw="So Yokoi himself had to drive the boss across town."),
            *od_do("auto_pasazer", "auto_sharp"),
            n("d_zebranie", "warsztat80", "PO", "pan", "But over half of sales and marketing said a thing like that would never sell.",
              "Zebranie: pudełeczko jedzie na nitce wzdłuż długiego stołu, każdy handlowiec odsuwa je dalej jednym palcem, aż spada z "
              "końca prosto w dłonie Yokoia.", "ale", st=1, ak=1, gag=1),
            n("d_natychmiast", "gabinet81", "Z", "naj", "Luckily, Yamauchi had already said do it right away, and nobody argued with Yamauchi.",
              "Zbliżenie: brew prezesa unosi się o milimetr; za szybą drzwi cały dział sprzedaży odwraca się na pięcie.", "dlatego", ak=1, gag=1),
            w("auto_gra", kw="So one sick day became the Game and Watch, and businessmen had something to hide behind newspapers."),
            n("d_miliony", "zabawki66", "PO", "odj", "Yokoi would've been happy with a hundred thousand, but it sold tens of millions.",
              "Ta sama ulica co przy ramieniu, teraz lato 1980: Yokoi wystawia przed sklep jeden skromny kartonik; ulica zapełnia się po "
              "dachy ludźmi z nosami w dłoniach, a kartonik niesie tłum.", "ale", ak=1, gag=1, pu=1),
            # most do 1981 r. w bloku 2:35–4:20 (reżyser 21.12.2026)
            n("d_zaufanie", "korytarz", "PP", "jaz", "So the president's door stood open for Yokoi, and that dark warehouse would soon depend on it.",
              "Ten sam korytarz co w prologu: drzwi prezesa uchylają się same, zanim Yokoi zapuka, a dyrektorzy z teczkami stoją w kolejce pod "
              "ścianą; smuga światła zza drzwi biegnie po podłodze i na końcu wydobywa z mroku pierwszy rząd martwych automatów.",
              "dlatego", st=1, gag=1),
            *pula("auto_splata", "auto_dwa"),
            w("auto_morze", kw="But the machines from that warehouse were already on their way to America."),
        ]),
        (4, "Ratunek trzeci: magazyn", [
            w("usa_test", kw="The game inside them, Radar Scope, had looked like a hit in test arcades in Seattle."),
            *pula("usa_zaklad", "usa_rejs"),
            n("d_magazyn", "magazyn_usa", "PO", "odj", "So here's that warehouse again, with nearly two thousand machines and no buyers.",
              "Ten sam magazyn co na początku: Arakawa siedzi na skrzyni z latarką, rzędy automatów stoją po horyzont; latarka też gaśnie.",
              "dlatego", st=1),
            n("d_wybor", "deska81", "PP", "naj", "By pure chance, its rescue had landed on that staff artist, Shigeru Miyamoto.",
              "Miyamoto ze słuchawką w dłoni ogląda się przez jedno i drugie ramię, czy na pewno mowa o nim; stos odrzuconych kartek "
              "(rewersem do nas) zsuwa się z deski.", "dlatego", gag=1),
            n("d_moneta", "salon_usa", "Z", "naj", "So Yokoi explained to him why a losing player always reaches for one more coin.",
              "Zbliżenie: przy automacie stojącym tyłem do nas Miyamoto przegrywa, zaciska zęby i sam sięga do kieszeni; Yokoi bez słowa "
              "podsuwa mu dłoń pełną monet.", "dlatego", gag=1, ak=1),
            w("art_szkice", kw="The artist drew idea after idea, but drawings can't walk upstairs by themselves."),
            n("d_drzwi", "korytarz", "PO", "jaz", "So the repairman picked them up and walked towards a door he knew.",
              "Ten sam korytarz i ta sama oliwiarka w kieszeni co w prologu; drzwi, które w 1965 r. rosły z każdym krokiem, teraz "
              "maleją do zwykłych rozmiarów.", "dlatego", st=1, ak=1, pu=1),
            *pula("art_rym", "art_popeye", "art_goryl", "art_guzik"),
            w("art_kod", m="statek80", kadr="PO",
              opis="Noc na oceanie: na dziobie frachtowca jedno małe pudełko z układami, przywiązane jak skarb; fale z listew "
                   "ustępują mu z drogi."),
            w("usa_srubki", kw="There, a tiny crew opened the machines by hand, the president's own daughter included.",
              opis="Magazyn: sześć osób z wkrętakami; Arakawa i Yoko, córka prezesa (podpis), mijają się pod automatami na deskach na kółkach, "
                   "stos śrubek rośnie."),
            n("d_licznik", "magazyn_usa", "PO", "odj", "But they had nearly two thousand to do, and no proof that anyone would play.",
              "Tablica przy drzwiach: DONE 3; Arakawa ściera trójkę i z dumą pisze 4, a za nim rzędy czekających automatów ciągną się po "
              "horyzont.", "ale", st=1, gag=1),
            w("usa_mario", kw="They even named the game's little hero after the warehouse landlord, Mario Segale.",
              opis="Zbliżenie: ktoś z ekipy odkręca z drzwi magazynu tabliczkę LANDLORD: MARIO SEGALE i przymierza ją po kolei do kubka, do "
                   "wkrętaka i do pustej ramki HERO: ?; tam pasuje. Bohatera gry nie widać."),
            *pula("usa_budzi", "usa_kolejka", "usa_bilans"),
            n("d_trzeci", "gabinet81", "PŚ", "naj", "That's three rescues, and none of them came from the president's plans.",
              "Regał z trzema wgłębieniami: ramię, kieszonkowa gra i teraz zwinięty plik kartek (rewersem do nas); Yamauchi zdejmuje ze ściany "
              "starą tablicę planów, żeby zrobić miejsce na większy regał.", "dlatego", gag=1, pu=1),
        ]),
        (5, "Czego nikt nie chciał", [
            *od_do("sl_slawa", "yo_stol"),
            w("mu_fabryka", opis="Jasny poranek, zawieszka „UJI, KYOTO, 2024”: szeroko otwarta brama dawnej fabryki kart; tłum dzieci wbiega "
                                 "do środka, a strażnik w ostatniej chwili ratuje czapkę."),
            *pula("mu_monety", "mu_koniec"),
        ]),
    ],
    makro=("d_pytanie", "d_drzwi", "How did Nintendo's fate end up in a repairman's hands?"),
    petle=[
        ("b_magazyn", "usa_bilans", "Will anyone empty the warehouse?"),
        ("gang_bankrut", "reka_milion", "Will the card factory go broke?"),
        ("plan_zasiew", "reka_milion", "How does a bored repairman rescue a factory?"),
        ("reka_wezwanie", "reka_rozkaz", "Will Yokoi be fired for the toy?"),
        ("d_regal", "d_trzeci", "What will fill the other two places on the shelf?"),
        ("auto_pasazer", "auto_gra", "Will the boss, stuck in the back seat, listen to him?"),
        ("d_zebranie", "d_miliony", "Is the sales team right that it will never sell?"),
        ("auto_morze", "d_magazyn", "What went wrong with those machines on the way?"),
        ("usa_zaklad", "usa_budzi", "Will the son-in-law's bet ever pay off?"),
        ("reka_koniec", "dlug_suma", "What will the president's new plan cost?"),
        ("dlug_suma", "auto_splata", "How will they ever pay the debt back?"),
        ("art_rym", "yo_odejscie", "What becomes of the man who keeps saving them?"),
        ("art_popeye", "usa_budzi", "Can they save the game without Popeye?"),
        ("d_licznik", "usa_kolejka", "Will anyone play the thing they are building?"),
        ("gb_czesci", "gb_sto", "Can cheap grey parts beat colour?"),
        ("yo_stol", "mu_koniec", "What did Yokoi leave behind?"),
    ],
    obietnica="auto_grypa", proby=["reka_drzwi", "reka_zaklad", "d_drzwi", "gb_szary"], dowod="mu_koniec",
)

WARIANTY = {"d": D, "a": A, "b": B, "c": C}
