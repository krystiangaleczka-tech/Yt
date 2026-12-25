"""Szkice ujęć filmu o Kevinie w różnych krajach: trzy szkielety tej samej prawdziwej historii (pula ujęć: pula.py).

A · The Tape's Passport   — podróż: kaseta zbiera pieczątki, a rubryka „miejsce urodzenia” zostaje pusta do końca
B · Holy Here, Shameful There — pojedynek dwóch sąsiadów: Polska kontra Niemcy, reszta krajów zeznaje jako świadkowie
C · Four Stolen Notes     — zagadka: rabuś z 1921 r. i pieśń, która siedemdziesiąt lat później wraca w komedii o włamywaczach
"""
from pula import IDEA_EN, PULA

IDEA_PL = "Wielki film nie pokazuje światu Ameryki, tylko każdemu krajowi jego samego."


def w(k, **zmiany):
    """Ujęcie z puli ze zmienioną kwestią, opisem albo łącznikiem."""
    assert k in PULA, k
    return {**PULA[k], **zmiany}


def n(k, m, kadr, ruch, kw, opis, lacz="", *, st=0, ak=0, gag=0, pow_=0, pu=0, ci=0, p="u", sec=None):
    """Ujęcie nowe, tylko w tym szkicu."""
    assert k not in PULA, k
    return dict(k=k, m=m, kadr=kadr, ruch=ruch, kw=kw, opis=opis, lacz=lacz, st=st, ak=ak, gag=gag, pow=pow_, pu=pu, ci=ci,
                p=p, sec=sec, bt=k)


def pula(*klucze):
    return [w(k) for k in klucze]


def od_do(pierwszy, ostatni, bez=()):
    ks = list(PULA)
    return [w(k) for k in ks[ks.index(pierwszy):ks.index(ostatni) + 1] if k not in bez]


def zapowiedz(*kolejnosc):
    """Pięć skrótów w podanej kolejności; ideę mówi zawsze pierwszy, długości zostają na miejscach 0,9/1,3/0,9/1,3/1,7."""
    return [w(f"zap_{nr}", kw=IDEA_EN if i == 0 else "", sec=sec)
            for i, (nr, sec) in enumerate(zip(kolejnosc, (0.9, 1.3, 0.9, 1.3, 1.7)))]


# ───────────────────────────── A · The Tape's Passport ─────────────────────────────
A = dict(
    kod="a", tytul="A · The Tape's Passport",
    podejscie="Idziemy za kasetą. Celnik nie wie, co z nią zrobić: każdy kraj wpisał jej do paszportu co innego, a rubryka „miejsce urodzenia” "
              "budzi podejrzenia. Jedziemy przez Amerykę, Węgry, Polskę, Francję i Niemcy, a pieczątki robią się coraz mniej zabawne. "
              "Ostatnia, ukraińska, wypełnia pustą rubrykę.",
    mocne="najprostsza droga widza i najwięcej krajów na oczach; paszport z pustą rubryką to jasne pytanie i mocna klamra; dużo gagów z celnikiem",
    slabe="najbliżej wyliczanki: kraje idą jeden po drugim i napięcie musi trzymać sama rubryka; Polska wchodzi przed połową, więc bunt z 2010 r. "
          "nie jest kulminacją",
    akty=[
        (0, "Zapowiedź", zapowiedz(1, 4, 3, 2, 5)),
        (0, "Celnik", [
            n("a_celnik", "granica", "PO", "naj", "A small videotape has reached a border, and the guards can't agree what it is.",
              "Okienko celne: trzej strażnicy wyrywają sobie kasetę i świecą jej latarką w szpulki; alarm wyje, bo ktoś usiadł na guziku.",
              st=1, ak=1, gag=1),
            n("a_obelga", "granica", "Z", "naj", "Its German stamp says insult, and the Polish one says sacred.",
              "Zbliżenie paszportu: czerwona pieczątka i złota pieczątka przepychają się na jednej stronie.", "dlatego", st=1, ak=1, gag=1),
            n("a_wegry", "granica_noc", "PP", "pan", "But the Hungarian one is torn, since two television channels both wanted it.",
              "Most nocą: dwaj kamerzyści trzymają po połówce kartki i udają, że to nie oni.", "ale", st=1, ak=1, gag=1),
            n("a_rubryka", "granica", "D", "naj", "And under place of birth it says Hollywood, which isn't the whole truth.",
              "Detal rubryki PLACE OF BIRTH: słowo HOLLYWOOD jest dopisane innym atramentem; cztery dzwonki przy walizce drgają.",
              "ale", st=1, p="b"),
            n("a_pytanie", "granica_noc", "PO", "odj", "How could one Christmas comedy turn into a different film in every country?",
              "Kaseta siada na walizce na środku mostu, z obu stron schodzą się ludzie i każdy pokazuje palcem co innego. Na nitkach zjeżdża tytuł.",
              "dlatego", st=1, gag=1, ci=1),
        ]),
        (1, "Ameryka i chrzest", pula("us_warner", "us_fox", "us_kino", "us_wyjazd", "t_granica", "t_francja", "t_wlochy", "t_brazylia", "t_meksyk",
                                       "t_wegry", "t_chiny", "t_wniosek")),
        (2, "Kraje, które go kochają", [w("hu_wojna", kw="Hungary loved him so much that two television channels fought over him.",
                                          lacz="dlatego"), *od_do("hu_dubbing", "bg_orkiestra"),
                                        *od_do("pl_polki", "pl_mniej")]),
        (3, "Kraje, które się go wstydzą", [w("de_tytul", kw="But Germany had looked at the name tag, and put Kevin right in the title.", lacz="ale", st=1),
                                            *od_do("de_kino", "de_doktor"), *od_do("fr_tonie", "fr_sejm"),
                                            w("lustro", kw="So every stamp was a mirror, and the West didn't enjoy its reflection.")]),
        (4, "Lustro", [w("od_lustro", kw="Nobody at any border was really watching Kevin; every country was watching itself."),
                       *od_do("od_zachod", "dis_klapa")]),
        (5, "Miejsce urodzenia", [w("ua_nuty", kw="But one box in the passport was still wrong: the place of birth."),
                                  *od_do("ua_bazar", "ua_dom"),
                                  n("a_wpis", "granica_swit", "PP", "naj", "So the guard crossed out one word, and left room for all of them.",
                                    "Świt na moście: celnik skreśla HOLLYWOOD, zastanawia się, i rysuje w rubryce mały dom z zapalonym oknem.",
                                    "dlatego", ak=1),
                                  w("k_koniec")]),
    ],
    makro=("a_pytanie", "od_lustro", "How could one Christmas comedy turn into a different film in every country?"),
    petle=[
        ("a_rubryka", "ua_szczedryk", "Why isn't Hollywood the whole truth about where it was born?"),
        ("us_warner", "us_fox", "Will the film survive its own studio?"),
        ("us_wyjazd", "t_wniosek", "What will other countries turn him into?"),
        ("hu_wojna", "hu_hit", "Who gets Kevin for Christmas?"),
        ("pl_polki", "pl_rekord", "Why does Poland fall so hard for him?"),
        ("pl_plan", "pl_ustapil", "Will the channel really cancel Christmas?"),
        ("de_tytul", "de_lista", "What does a name on a poster do to real children?"),
        ("de_test", "de_klasa", "Do the Kevins really get worse marks?"),
        ("fr_tonie", "fr_sejm", "Can anyone save the French Kevins?"),
        ("dis_nowy", "dis_klapa", "Can Disney replace him?"),
        ("ua_nuty", "ua_dom", "Who do the four notes belong to?"),
        ("ua_parodia", "ua_komik", "Who is the comedian under the mask?"),
        ("ua_gosc", "ua_ocalala", "What will the stranger steal?"),
    ],
    obietnica="de_szkola", proby=["us_warner", "pl_plan", "de_ocena", "dis_nowy"], dowod="ua_dom",
)

# ───────────────────────────── B · Holy Here, Shameful There ─────────────────────────────
B = dict(
    kod="b", tytul="B · Holy Here, Shameful There",
    podejscie="Pojedynek przez jedną granicę. W Polsce za zdjęcie Kevina z ramówki wybucha bunt, w Niemczech nauczycielka pisze, że Kevin to diagnoza. "
              "Kaseta stoi na moście i nie wie, w którą stronę iść. Inne kraje zeznają po drodze jako świadkowie, a odpowiedź pada dopiero wtedy, "
              "gdy poznamy obie strony. Finał na Ukrainie dowodzi idei: jeden kraj w tym filmie usłyszał siebie naprawdę.",
    mocne="konflikt w pierwszym zdaniu i jedno pytanie na dwie trzecie filmu; bunt z 2010 r. stoi w kulminacji; tytuł, miniatura i pierwsza minuta "
          "mówią to samo; najwięcej faktów spoza Wikipedii w haku i puencie",
    slabe="Węgry, Rumunia, Bułgaria, Włochy, Meksyk, Brazylia i Chiny są epizodami; środek (Niemcy i Francja) robi się poważny, gagi muszą go unieść; podział "
          "nie jest czysty, bo i w Polsce mało kto daje synowi Kevin (mówimy to wprost)",
    akty=[
        (0, "Zapowiedź", zapowiedz(2, 3, 4, 1, 5)),
        (0, "Święty i obelga", od_do("h_wigilia", "h_kaseta")),
        (1, "Każdy patrzy na co innego", od_do("us_warner", "t_wniosek")),
        (2, "Co Niemcy zrobili z imieniem", od_do("de_tytul", "de_doktor")),
        (3, "Rok Kevinów", od_do("fr_tonie", "lustro")),
        (4, "Kraj, który nie oddał Kevina", od_do("hu_wojna", "pl_mniej")),
        (5, "Lustro", od_do("od_pytanie", "dis_klapa")),
        (6, "Czyje są cztery nuty", od_do("ua_nuty", "k_koniec")),
    ],
    makro=("h_pytanie", "od_lustro", "How can one Christmas comedy be sacred here, and shameful next door?"),
    petle=[
        ("h_kaseta", "ua_szczedryk", "Where do the four notes come from?"),
        ("us_warner", "us_fox", "Will the film survive its own studio?"),
        ("us_wyjazd", "t_wniosek", "What will other countries turn him into?"),
        ("de_tytul", "de_lista", "What does a name on a poster do to real children?"),
        ("de_test", "de_klasa", "Do the Kevins really get worse marks?"),
        ("fr_tonie", "fr_sejm", "Can anyone save the French Kevins?"),
        ("hu_wojna", "hu_hit", "Who gets Kevin for Christmas?"),
        ("pl_polki", "pl_rekord", "Why does Poland fall so hard for him?"),
        ("pl_plan", "pl_ustapil", "Will the channel really cancel Christmas?"),
        ("dis_nowy", "dis_klapa", "Can Disney replace him?"),
        ("ua_nuty", "ua_dom", "Who do the notes belong to?"),
        ("ua_parodia", "ua_komik", "Who is the comedian under the mask?"),
        ("ua_gosc", "ua_ocalala", "What will the stranger steal?"),
    ],
    obietnica="lustro", proby=["us_warner", "de_ocena", "pl_plan", "dis_nowy"], dowod="ua_dom",
)

# ───────────────────────────── C · Four Stolen Notes ─────────────────────────────
C = dict(
    kod="c", tytul="C · Four Stolen Notes",
    podejscie="Zagadka. Zimą 1921 r. rodzina na Ukrainie wpuszcza na noc obcego, a ten o świcie strzela do ich syna, kompozytora, i okrada dom. "
              "Nie zabiera jednej rzeczy: pieśni z czterech nut. Siedemdziesiąt lat później gra ona w komedii o włamywaczach, o którą kłócą się "
              "całe kraje. Idziemy przez te kraje po odpowiedź, czyj właściwie jest ten film.",
    mocne="najmocniejsze i najmniej znane otwarcie, którego nie ma żaden film o Kevinie; włamywacz na początku i na końcu to gotowa klamra",
    slabe="film o komedii zaczyna się od śmierci, więc widz z miniatury o Kevinie może poczuć się oszukany; żart rusza dopiero po ok. 0:25",
    akty=[
        (0, "Zapowiedź", zapowiedz(5, 1, 3, 4, 2)),
        (0, "Obcy na noc", [
            n("c_obcy", "dom1921", "PO", "naj", "A family in Ukraine lets a stranger sleep in their house for one night.",
              "Zawieszka „UKRAINE, 1921”: chata w śniegu, jedno okno; ciemna sylwetka puka, drzwi się otwierają, na śnieg pada światło.",
              st=1, ak=1, pow_=1),
            n("c_strzal", "izba1921", "D", "stat", "At dawn he shoots their son, a composer, and robs the house.",
              "Teatr cieni: gaśnie świeca, na podłogę spada kartka z nutami, cień z workiem mija okno. Śmierci nie pokazujemy.",
              "ale", st=1, ak=1, pow_=1),
            n("c_nuty", "izba1921", "Z", "naj", "But he leaves behind the best thing there: a song built on four notes.",
              "Zbliżenie: na kartce drgają cztery nuty; jaskółka z papieru podnosi się z nich i wylatuje oknem.", "ale", st=1, pow_=1),
            n("c_komedia", "salon10", "PO", "szarp", "The song escaped, and nearly seventy years later it was playing in a comedy about burglars.",
              "Cięcie: wigilijny stół w pełnym świetle, telewizor tyłem; z ekranu wylatuje papierowa puszka farby i cała rodzina uchyla się naraz.",
              "dlatego", ak=1, gag=1),
            n("c_swiat", "granica_noc", "PP", "pan", "That comedy is Home Alone, and whole countries now quarrel over who owns it.",
              "Most nocą: mała papierowa kaseta z walizką, z obu stron ciągną ją za ręce ludzie w szalikach w różnych barwach.",
              "dlatego", st=1, ak=1, gag=1),
            n("c_pytanie", "granica_noc", "PO", "odj", "So why do people so far from Hollywood swear this film is theirs?",
              "Kaseta zostaje sama na środku mostu i rozkłada ręce; cztery dzwonki przy walizce drgają. Na nitkach zjeżdża tytuł.",
              "dlatego", st=1, gag=1, ci=1),
        ]),
        (1, "Każdy patrzy na co innego", od_do("us_warner", "t_wniosek")),
        (2, "Kraje, które go kochają", [w("hu_wojna", kw="Hungary loved him so much that two television channels fought over him."),
                                        *od_do("hu_dubbing", "bg_orkiestra"), w("pl_polki", lacz="dlatego"),
                                        *od_do("pl_dom", "pl_mniej")]),
        (3, "Kraje, które się go wstydzą", [
            w("h_niemcy", kw="But one border away, in Germany, the boy's name turned into an insult."),
            w("de_tytul", kw="It began innocently, when Germany put Kevin right in the film's title.", lacz="ale"),
            *od_do("de_kino", "de_doktor", bez=("de_alfa",)), *pula("fr_tonie", "fr_rok"),
            w("fr_film", kw="One French Kevin got tired of the jokes, and made a documentary called Let's Save the Kevins."),
            *od_do("fr_500", "fr_sejm"), *pula("lustro")]),
        (4, "Lustro", [w("od_lustro"), *pula("od_zachod", "od_polska", "dis_nowy", "dis_klapa")]),
        (5, "Pieśń wraca do domu", [
            w("ua_nuty", kw="But one country didn't need a mirror, because it had been inside the film from the start."),
            *od_do("ua_bazar", "ua_slychac"),
            w("ua_szczedryk", kw="The world calls it Carol of the Bells, but it was Shchedryk, by Mykola Leontovych.",
              opis="Zawieszka „KYIV, 1916”: chór w cieniu świec; ta sama jaskółka co w pierwszej minucie krąży nad głowami."),
            n("c_gosc", "izba1921", "PP", "naj", "He was the composer shot at dawn, and the guest who shot him was a Soviet agent.",
              "Izba z pierwszej minuty: kartka z nutami leży na podłodze, światło wraca na nią powoli.", "dlatego", st=1, pow_=1, ci=1, p="b"),
            w("ua_ocalala"), w("ua_nowyjork"), w("ua_dom"), w("k_okna"),
            n("c_koniec", "salon_ua", "Z", "naj", "The burglar took everything he could carry, and the song still got home for Christmas.",
              "Zbliżenie: kaseta zasypia pod choinką, jaskółka składa skrzydła na dzwonkach; za oknem mija nas cień z pustym workiem. Kurtyna.",
              "ale", pu=1, ci=1, p="a"),
        ]),
    ],
    makro=("c_pytanie", "od_lustro", "Why do people so far from Hollywood swear this film is theirs?"),
    petle=[
        ("c_nuty", "ua_szczedryk", "What happened to the song?"),
        ("us_warner", "us_fox", "Will the film survive its own studio?"),
        ("us_wyjazd", "t_wniosek", "What will other countries turn him into?"),
        ("pl_polki", "pl_rekord", "Why does Poland fall so hard for him?"),
        ("pl_plan", "pl_ustapil", "Will the channel really cancel Christmas?"),
        ("h_niemcy", "de_lista", "How does a name become an insult?"),
        ("de_test", "de_klasa", "Do the Kevins really get worse marks?"),
        ("fr_tonie", "fr_sejm", "Can anyone save the French Kevins?"),
        ("dis_nowy", "dis_klapa", "Can Disney replace him?"),
        ("ua_nuty", "ua_dom", "Which country was inside the film from the start?"),
        ("ua_parodia", "ua_komik", "Who is the comedian under the mask?"),
    ],
    obietnica="de_ankieta", proby=["us_warner", "pl_plan", "de_ocena", "dis_nowy"], dowod="c_koniec",
)

WARIANTY = {"a": A, "b": B, "c": C}
