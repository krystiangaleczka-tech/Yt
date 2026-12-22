"""Trzy szkice filmu o Brasie i przewodniku: ten sam zatwierdzony hak i ten sam payoff, trzy różne drogi między nimi (pula: pula.py).

A · Let Me Out      — przeplot: Bras i historia przewodnika na zmianę, najbliżej osi z karty
B · Four Months     — zegar: jesień czekania na jedną odpowiedź, każdy miesiąc to osobna zagadka
C · Table for One   — oczami inspektora bez twarzy, który jedzie do Brasa
"""
from pula import PULA

IDEA_PL = "Nie ta reklama działa najlepiej, która zachwala towar, tylko ta, która o nim milczy."
BEZ_OTWARCIA = "reżyser 22.12.2026: teza zostaje na payoff, film zaczyna się od kucharza"


def w(k, **zmiany):
    """Ujęcie z puli ze zmienioną kwestią, opisem albo łącznikiem."""
    assert k in PULA, k
    return {**PULA[k], **zmiany}


def n(k, m, kadr, ruch, kw, opis, op, lacz="", *, br=0, hi=0, st=0, ak=0, gag=0, pow_=0, pu=0, ci=0, p="u"):
    """Ujęcie nowe, tylko w tym szkicu."""
    assert k not in PULA, k
    return dict(k=k, m=m, kadr=kadr, ruch=ruch, kw=kw, opis=opis, op=op, lacz=lacz, br=br, hi=hi, st=st, ak=ak, gag=gag, pow=pow_,
                pu=pu, ci=ci, p=p)


def pula(*klucze):
    return [w(k) for k in klucze]


def od_do(pierwszy, ostatni, bez=()):
    ks = list(PULA)
    return [w(k) for k in ks[ks.index(pierwszy):ks.index(ostatni) + 1] if k not in bez]


HAK = [(0, "Hak", od_do("hak_gwiazdy", "hak_pytanie"))]

# ───────────────────────────── A · Let Me Out ─────────────────────────────
A = dict(
    kod="a", tytul="A · Let Me Out",
    podejscie="Przeplot z karty. Bras prosi, żeby go wypisać, i czeka; między jego scenami w dwóch krótkich wejściach powstaje książka, od której "
              "zależy. W połowie dowiadujemy się, że powód powrotu od dawna jest w niej wydrukowany, ale nie wiemy jaki.",
    mocne="najczytelniejszy: jeden człowiek, jedno pytanie, historia wchodzi tylko wtedy, gdy tłumaczy jego kłopot; strach przed inspektorem i "
          "strata pieniędzy stoją w drugiej połowie, więc środek nie siada",
    slabe="najbliżej tego, czego widz się spodziewa; Bras znika na trzy czwarte minuty przy pieniądzach",
    akty=[
        *HAK,
        (1, "List", od_do("list_bras", "list_klienci")),
        (1, "Dwanaście książek na auto", od_do("h1_droga", "h1_szacunek")),
        (1, "Bez odpowiedzi", od_do("czek_nerwy", "czek_zima")),
        (1, "Książka, która umie milczeć", od_do("h2_milczy", "h2_nadawca")),
        (2, "Wolny", od_do("wol_nikt", "wol_obietnica")),
        (3, "Duchy przy stolikach", [
            *pula("str_linijki", "str_sasiedzi", "str_klamstwo", "str_300", "str_winni", "str_para", "str_wizytowka", "str_duchy")]),
        (3, "Rachunek", od_do("kasa_rachunek", "kasa_po_co")),
        (3, "Z powrotem", od_do("pow_dyrektor", "pow_laska")),
        (4, "Trzy linijki", od_do("pay_linijki", "pay_sprzedawca")),
        (4, "Kto płaci", od_do("mia_placa", "mia_gora")),
        (4, "Auto pod górę", od_do("kl_licznik", "kl_koniec")),
    ],
    makro=("hak_pytanie", "pay_nalezy", "Why can't a chef say no to a company that sells tires?"),
    petle=[
        ("list_talerz", "wol_rok", "Will he ever cook without fear of one bad plate?"),
        ("list_biuro", "wol_tak", "Will the guide let him go?"),
        ("list_klienci", "pay_wskazowki", "If the book isn't for chefs, what does it want from them?"),
        ("h1_droga", "h1_ksiazki", "How do you sell tires in a country without cars?"),
        ("h1_warsztat", "h2_cena", "What happens to a free book nobody respects?"),
        ("czek_nerwy", "wol_tak", "How long will they keep him waiting?"),
        ("h2_milczy", "pay_reklama", "What is this book keeping quiet about?"),
        ("h2_nadawca", "pay_nalezy", "Can a star be sent back at all?"),
        ("wol_obietnica", "pay_trzy", "What do the three short lines say?"),
        ("str_linijki", "str_duchy", "Who are the people who judge?"),
        ("kasa_rachunek", "kasa_zostaje", "Will the losses kill the guide?"),
        ("kasa_po_co", "pay_reklama", "What other job is the book doing?"),
        ("pow_dyrektor", "pay_nalezy", "Why did the guide change its mind?"),
        ("pow_laska", "mia_uslugi", "Does the guide answer to anyone at all?"),
        ("mia_placa", "mia_gora", "If cities pay, who is the guide really for?"),
        ("kl_auto", "kl_koniec", "Who is driving up to the restaurant?"),
    ],
    obietnica="wol_obietnica", proby=["h2_cena", "kasa_zostaje", "mia_placa"], dowod="pay_reklama",
)

# ───────────────────────────── B · Four Months ─────────────────────────────
B = dict(
    kod="b", tytul="B · Four Months",
    podejscie="Film jest zegarem. Pierwsza połowa to jedna jesień: z kalendarza spadają miesiące, a odpowiedzi nie ma. W każdym miesiącu Bras "
              "zgaduje coś innego: kim są ci ludzie, kto siedzi przy stoliku, czemu milczą. Potem zegar rusza drugi raz, bo wolność ma termin.",
    mocne="najwięcej napięcia w pierwszej połowie: strach przed inspektorem pada wtedy, gdy Bras jeszcze naprawdę może być oceniony; dwa zegary "
          "dają najostrzejszy powrót („The permission lasted one year”)",
    slabe="hak już zdradził, że go wypuszczą, więc pytanie jest „dlaczego to tyle trwa”, a nie „czy”; na to źródła nie dają odpowiedzi",
    akty=[
        *HAK,
        (1, "Wrzesień", [
            *pula("list_bras", "list_ojciec", "list_salatka", "list_talerz", "list_post", "list_wolny", "list_biuro"),
            n("b_wrzesien", "kalendarz", "PP", "naj", "So he returned to his stove and waited.",
              "Ściana z kalendarzem na nitkach: Bras wiesza czapkę na SEPTEMBER, siada pod nim i splata ręce; kartka drży, ale nie spada.",
              "zegar nad kalendarzem ma jej ramę", "dlatego", br=1, st=1, gag=1, p="s"),
        ]),
        (1, "Październik: kto właściwie milczy", [
            n("b_pazdziernik", "kalendarz", "D", "szarp", "October went by without a decision.",
              "Detal: kartka OCTOBER odrywa się, spada i przykrywa stos poprzednich; Bras łapie ją i sprawdza, czy na odwrocie nic nie ma.",
              "rama zegara nad kalendarzem", "ale", br=1, st=1, ak=1, gag=1),
            n("b_kto", "sortownia", "PO", "pan", "But the people keeping him waiting had once been the ones with nobody to write to.",
              "Sortownia nocą: listonosz szuka listu od przewodnika, zagląda do worków i wpada w worek z datą 1900; światło przechodzi w sepię.",
              "koło wózka z listami", "ale", br=1, st=1, ak=1, gag=1),
            w("h1_droga", kw="There were hardly any drivers in France to read a guide for drivers.", lacz="dlatego"),
            *od_do("h1_auta", "h1_guma"),
        ]),
        (1, "Listopad: kto siedzi przy stoliku", [
            n("b_listopad", "kalendarz", "PŚ", "szarp", "By November, he still couldn't tell who was sitting in his own dining room.",
              "Kartka NOVEMBER spada Brasowi na twarz i zostaje jak maska; przez dwie dziury na oczy patrzy na salę.",
              "rama zegara nad kalendarzem", "ale", br=1, st=1, ak=1, gag=1),
            w("str_winni", kw="So everybody in there looked guilty to him."),
            w("str_para", kw="Was it the man eating alone, or the couple who whispered after every bite?"),
            w("str_sasiedzi", kw="Not that he'd ever know: one former inspector says even his neighbors never did.", lacz="ale"),
            w("str_klamstwo"),
            w("str_300", kw="On average, an inspector eats three hundred meals like this a year.", lacz="ale"),
            w("list_wizyty", kw="And two or three of those meals, every year, were his.", br=1, lacz="dlatego",
              opis="Jeden stolik w stożku światła: gość w kapeluszu kroi mięso; światło gaśnie i zapala się, a krzesło jest puste, tylko się buja."),
        ]),
        (1, "Grudzień: książka, która umie milczeć", [
            w("czek_zima", kw="Snow came, December came, and the book still kept quiet."),
            w("h2_milczy", kw="But it had learned to do that long ago, thanks to a wobbly table.", lacz="ale"),
            w("h1_warsztat", kw="The story goes that a tire shop was using the free guides to prop up its workbench.", lacz="dlatego"),
            w("h1_szacunek"),
            *pula("h2_reklamy", "h2_cena"),
            w("h2_obiad", kw="What readers really wanted to know, it turned out, was where to eat.", lacz="dlatego"),
            *pula("h2_gwiazdka", "h2_nadawca"),
        ]),
        (2, "Styczeń: odpowiedź", [
            w("wol_nikt"),
            w("wol_tak"),
            w("wol_trudno"),
            n("b_drugi_zegar", "kalendarz", "PO", "odj", "But the guide comes out every year, so a second clock had just started ticking.",
              "Bras z ulgą zdejmuje pusty kalendarz ze ściany; pod nim wisi drugi, nowy i gruby, i sam zrzuca pierwszą kartkę.",
              "rama zegara nad kalendarzem", "ale", br=1, st=1, ak=1, gag=1),
            w("wol_rok"),
            w("wol_obietnica"),
        ]),
        (3, "Rachunek", [
            w("kasa_rachunek", kw="It was a strange book to be so stubborn, because it wasn't even making money.", lacz="ale"),
            *od_do("kasa_strata", "kasa_po_co"),
        ]),
        (3, "Dwanaście kartek później", [
            w("pow_dyrektor"),
            n("b_pozwolenie", "kalendarz", "Z", "szarp", "He had waited four months for permission to leave. The permission lasted one year.",
              "Zbliżenie: ostatnia kartka drugiego kalendarza odrywa się; pod nią zamiast ściany jest strona przewodnika z jego nazwiskiem.",
              "rama zegara nad kalendarzem", "dlatego", br=1, st=1, ak=1, pu=1),
            w("pow_dwie"),
            *od_do("pow_alzacja", "pow_laska"),
        ]),
        (4, "Trzy linijki", od_do("pay_linijki", "pay_sprzedawca")),
        (4, "Kto płaci", od_do("mia_placa", "mia_gora")),
        (4, "Następne wydanie", [
            w("kl_licznik"),
            n("b_nastepne", "kalendarz", "PP", "stat", "But a new guide comes out every year, so the clock never really stops.",
              "Kalendarz bez kartek, sama rama; Bras wiesza na niej ścierkę i wychodzi do kuchni, a rama zegara tyka dalej.",
              "rama zegara, tyka dalej", "ale", br=1, st=1, ak=1, gag=1),
            *od_do("kl_spokoj", "kl_koniec"),
        ]),
    ],
    makro=("hak_pytanie", "pay_nalezy", "Why can't a chef say no to a company that sells tires?"),
    petle=[
        ("list_talerz", "wol_rok", "Will he ever cook without fear of one bad plate?"),
        ("list_biuro", "wol_tak", "Why does the answer take so long?"),
        ("b_kto", "h1_ksiazki", "How do you sell tires in a country without cars?"),
        ("b_listopad", "list_wizyty", "Who is sitting in his dining room?"),
        ("h2_milczy", "pay_reklama", "What is this book keeping quiet about?"),
        ("h1_warsztat", "h2_cena", "What happens to a free book nobody respects?"),
        ("h2_nadawca", "pay_nalezy", "Can a star be sent back at all?"),
        ("b_drugi_zegar", "b_pozwolenie", "What happens when the second clock runs out?"),
        ("wol_obietnica", "pay_trzy", "What do the three short lines say?"),
        ("kasa_rachunek", "kasa_zostaje", "Will the losses kill the guide?"),
        ("kasa_po_co", "pay_reklama", "What other job is the book doing?"),
        ("pow_dyrektor", "pay_nalezy", "Why did the guide change its mind?"),
        ("pow_laska", "mia_uslugi", "Does the guide answer to anyone at all?"),
        ("mia_placa", "mia_gora", "If cities pay, who is the guide really for?"),
        ("kl_auto", "kl_koniec", "Who is driving up to the restaurant?"),
    ],
    obietnica="wol_obietnica", proby=["h2_cena", "kasa_zostaje", "mia_placa"], dowod="pay_reklama",
)

# ───────────────────────────── C · Table for One ─────────────────────────────
C = dict(
    kod="c", tytul="C · Table for One",
    podejscie="Po haku wsiadamy do auta z kimś, kogo Bras nigdy nie pozna: z inspektorem bez twarzy. Jedziemy z nim do restauracji, poznajemy "
              "zasady jego pracy i ludzi, którzy ją wymyślili. Na końcu okazuje się, że najważniejszy był nie kucharz ani inspektor, tylko auto.",
    mocne="najbardziej filmowy i najdalszy od konkurencji: kapelusz bez twarzy prowadzi widza od pierwszej minuty, a payoff z autem sam wynika z "
          "podróży; ostatnie auto na wzgórzu ma najmocniejsze znaczenie",
    slabe="Bras dostaje imię najpóźniej; kapelusz to postać wymyślona, a relacje, na których stoi, pochodzą od dwojga byłych "
          "inspektorów pracujących w USA, nie u Brasa; widz może to skleić w jedną osobę",
    akty=[
        *HAK,
        (1, "Człowiek bez twarzy", [
            n("c_wstep", "auto", "PP", "naj", "To answer that, follow the one person he could never recognize.",
              "Wnętrze auta w deszczu: za kierownicą kapelusz, płaszcz i rękawiczki, w środku nikogo; wycieraczka zmywa z szyby napis INSPECTOR.",
              "zapasowa na tylnym siedzeniu, zapięta pasem", "dlatego", br=1, st=1, ak=1, gag=1),
            w("str_sasiedzi", lacz="dlatego"),
            w("str_klamstwo"),
            w("str_300", kw="On average, an inspector eats three hundred restaurant meals a year.", lacz="ale"),
            n("c_walizka", "domki", "D", "szarp", "Another former inspector spent three weeks of every month on the road.",
              "Detal: walizka na ganku sama się zamyka, dostaje nalepkę za nalepką i odjeżdża na kółkach; kapelusz biegnie za nią.",
              "huśtawka w ogródku", "dlatego", ak=1, gag=1),
            w("list_bras", kw="One such road led up to a lonely French plateau, and a chef named Sébastien Bras.", lacz="dlatego"),
        ]),
        (1, "Stolik dla jednej osoby", [
            w("list_wizyty", kw="Two or three times a year, he was inspected, and he never knew when.", lacz="ale"),
            w("list_salatka", kw="His family's famous salad has up to sixty ingredients, and it changes every day."),
            w("list_talerz"),
            w("str_winni", kw="So every night, everybody in the room looked guilty."),
            w("str_para", kw="Was it the man eating alone, or the couple who whispered after every bite?"),
            w("list_post", kw="So he announced that he was opening a new chapter, without the guide and its visitors."),
            w("list_biuro"),
            w("list_klienci"),
        ]),
        (1, "Kto wymyślił tę pracę", [
            *pula("h1_droga", "h1_auta", "h1_ksiazki", "h1_srodek", "h1_guma", "h1_warsztat", "h1_szacunek"),
        ]),
        (1, "Bez odpowiedzi", [
            w("czek_nerwy"),
            w("czek_zima"),
        ]),
        (1, "Jeść po cichu", [
            *od_do("h2_milczy", "h2_obiad"),
            w("h2_inspektor", kw="So the brothers invented our man in the hat: somebody who eats in secret and reports back.",
              opis="Zbliżenie: André zakłada kapelusz na pusty płaszcz, płaszcz wstaje, kłania się i idzie na obiad."),
            *pula("h2_gwiazdka", "h2_nadawca"),
        ]),
        (2, "Wolny stolik", [
            *od_do("wol_nikt", "wol_trudno"),
            w("wol_rok"),
            w("wol_obietnica"),
        ]),
        (3, "Duch z rachunkiem", [
            w("str_wizytowka", kw="Some inspectors used to leave a business card, to show they weren't ghosts."),
            w("str_duchy"),
            *od_do("kasa_rachunek", "kasa_po_co"),
        ]),
        (3, "Z powrotem", od_do("pow_dyrektor", "pow_laska")),
        (4, "Trzy linijki", [
            *od_do("pay_linijki", "pay_wskazowki"),
            n("c_kierowca", "auto", "Z", "naj", "So the man in the hat was never there for the chef, but for the next driver.",
              "Zbliżenie: kapelusz zjeżdża na pobocze, wychyla się przez okno i podaje mapę następnemu autu; w tym aucie też siedzi kapelusz.",
              "zapasowa na tylnym siedzeniu, już bez pasa", "dlatego", st=1, gag=1, ak=1),
            *od_do("pay_guma", "pay_sprzedawca"),
        ]),
        (4, "Kto płaci", od_do("mia_placa", "mia_gora")),
        (4, "Auto pod górę", od_do("kl_licznik", "kl_koniec")),
    ],
    makro=("hak_pytanie", "pay_nalezy", "Why can't a chef say no to a company that sells tires?"),
    petle=[
        ("c_wstep", "c_kierowca", "Who is the man in the hat, and whom does he work for?"),
        ("list_talerz", "wol_rok", "Will he ever cook without fear of one bad plate?"),
        ("list_biuro", "wol_tak", "Will the guide let him go?"),
        ("list_klienci", "pay_wskazowki", "If the book isn't for chefs, what does it want from them?"),
        ("h1_droga", "h1_ksiazki", "How do you sell tires in a country without cars?"),
        ("h1_warsztat", "h2_cena", "What happens to a free book nobody respects?"),
        ("h2_milczy", "pay_reklama", "What is this book keeping quiet about?"),
        ("h2_nadawca", "pay_nalezy", "Can a star be sent back at all?"),
        ("wol_obietnica", "pay_trzy", "What do the three short lines say?"),
        ("kasa_rachunek", "kasa_zostaje", "Will the losses kill the guide?"),
        ("kasa_po_co", "pay_reklama", "What other job is the book doing?"),
        ("pow_dyrektor", "pay_nalezy", "Why did the guide change its mind?"),
        ("pow_laska", "mia_uslugi", "Does the guide answer to anyone at all?"),
        ("mia_placa", "mia_gora", "If cities pay, who is the guide really for?"),
        ("kl_auto", "kl_koniec", "Is it the man in the hat again?"),
    ],
    obietnica="wol_obietnica", proby=["h2_cena", "kasa_zostaje", "mia_placa"], dowod="pay_reklama",
)

WARIANTY = {"a": A, "b": B, "c": C}
