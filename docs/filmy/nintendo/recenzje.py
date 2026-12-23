"""Dziennik i recenzje aktów filmu o Nintendo po narysowaniu ujęć — do wgrania w Studio: `studio_projekt.py recenzje`.

Recenzje są robocze: pisze je Claude, a zatwierdza reżyser. Akt 1 w planie Studio obejmuje też prolog.
"""
DZIENNIK_PRZED = [
    ("reżyser (z czatu, zapisał Claude)", "decyzja", "Styl prologu i lalek przyjęty, rysujemy cały film", "„Rysuj cały film” (22.12.2026).",
     ["docs/filmy/nintendo/KARTA.md"]),
]
# numer aktu: (co narysowane, tła, na co patrzeć przy ocenie)
AKTY = {
    1: ("Prolog i akt 1: magazyn, człowiek od maszyn (18 ujęć)",
        "magazyn ulica_usa pracownia81 korytarz hala_kart ksiega_z_gory usa56 postoj ryz gabinet warsztat".split(),
        "Do oceny reżysera: czy zapowiedź i pierwsza minuta ciągną do tytułu; czy powaga plan_upadek nie gasi tempa. Uwaga kontroli ruchu: d_pytanie ma większość ruchu na końcu, bo na nitkach zjeżdża tytuł."),
    2: ("Akt 2: składane ramię (14 ujęć)",
        "hala_kart warsztat korytarz gabinet sklep_toys koldra konstruktor".split(),
        "Do oceny reżysera: czy droga od kanapki brygadzisty do miliona sztuk gra jako jeden żart, który rośnie; zmniejszający się Yokoi w reka_rozkaz."),
    3: ("Akt 3: dług i chory szofer (19 ujęć)",
        "strzelnica stacja ksiega_z_gory gabinet podjazd limuzyna pociag konstruktor spotkanie sklep_toys korytarz statek".split(),
        "Do oceny reżysera: najdłuższy akt; gdyby siadało tempo, pierwsze do skrócenia jest auto_pociag. Uwagi kontroli ruchu: auto_yokoi i auto_pasazer mają najwięcej ruchu na końcu (oczy prezesa w lusterku)."),
    4: ("Akt 4: ratunek magazynu (20 ujęć)",
        "salon statek magazyn pracownia81 korytarz gabinet ulica_usa".split(),
        "Do oceny reżysera: czy obudzenie magazynu (usa_budzi) jest wystarczająco wielkie po cichym d_licznik; goryl i cieśla są tylko w słowach, w kadrze młotek i brwi w lusterku. Uwaga kontroli ruchu: d_magazyn, drzwi i śnieg na końcu."),
    5: ("Akt 5: czego nikt nie chciał i finał (14 ujęć)",
        "ulica_usa konstruktor targi pociag korytarz droga warsztat muzeum_fasada muzeum".split(),
        "Do oceny reżysera: przejście z czerwieni vb_klapa w trzy sceny poważne (yo_odejscie, yo_droga, yo_stol) i powrót humoru na fasadzie muzeum; pusta tablica PLANS w mu_koniec jako znak teatru."),
}
WYNIK = "Zero błędów kontroli znaczy tylko, że rysunek trzyma zasady pracowni; gra i rytm czekają na ocenę reżysera."
PUNKTY = {
    "scenario": "Kwestie i kolejność ze szkicu D, bez zmian.",
    "chronology": "Bez zmian wobec zatwierdzonej rozpiski.",
    "beats": "Każde ujęcie kończy zdarzenie na oczach widza.",
    "tempo": "Średnio 5,4 s na ujęcie; czasy ze słów, przeliczą się po nagraniu lektora.",
    "narration": "Lektor nienagrany; ocena po nagraniu.",
    "continuity": "Kontrola ciągłości planu i cięć: bez błędów.",
    "frames": "Kontrola układu, ruchu i dziur: bez błędów. Dźwięku jeszcze nie ma.",
}
DZIENNIK_PO = [
    ("Claude", "decyzja", "Sześć łączników zmienionych z ciągu na skok",
     "Dlaczego: w reka_zaklad, plan_zasiew, dlug_kredyt, d_licznik, usa_mario i usa_budzi ludzie stoją w tym samym miejscu już inaczej, więc to "
     "skok w czasie, nie ciągły ruch.\nWynik kontroli: ciągłość bez błędów.",
     ["docs/filmy/nintendo/ujecia/dane.py", "docs/filmy/nintendo/ROZPISKA.md"]),
    ("Claude", "decyzja", "Kontrola ruchu: osobna miara dla scen poważnych",
     "Dlaczego: plan_upadek, yo_odejscie, yo_droga i yo_stol ruszają celowo powoli. Zamiast skoku między sąsiednimi klatkami liczy się u nich "
     "zmiana od pierwszej klatki, z tym samym progiem 2% w 0,5 s.\nWynik kontroli: 0 błędów, 4 uwagi.",
     ["output/nintendo/kontrola_ruchu.py"]),
    ("Claude", "poprawka", "Lista reżysera po podglądzie 480p: 7 błędów krytycznych, 17 usterek, 4 drobiazgi",
     "Dlaczego: reżyser obejrzał cały film i wkleił listę błędów z kodami ujęć (22.12.2026).\n"
     "Co: lalki odwracają się twardo w całym filmie; regał w gabinecie wyżej niż głowy; limuzyna z kanapą, drzwiami i lusterkiem na szybie; "
     "zdarzenia za krótkie albo poza kadrem dostały czas i miejsce (stempel, kartka na rogach, kreda, linijka, kropki oliwy, stos kartek); "
     "ramię w finale takie jak w całym filmie.\n"
     "Spoza listy, znalezione przy przeglądzie: łuk kart w hali leci nad głowami, a pasy maszyn są za lalkami (d_start, reka_dyplom, reka_chwyt, "
     "reka_wezwanie, reka_awans); Yokoi nie zasłania kartki RICE (reka_rozkaz); stempel nie zasłania litery w DO IT NOW (d_natychmiast); "
     "krzyżaki na padach trafiają w narysowane miejsca (kz_krzyz).\nKwestie, kolejność i czasy ujęć bez zmian. Nowe zasady: Wytyczne 1.42–1.46.\n"
     "Wynik kontroli: układ, ruch, ciągłość, dziury i scenografia bez błędów, 4 uwagi o ruchu. To znaczy tylko, że rysunek trzyma zasady; poprawki ocenia reżyser.",
     ["output/nintendo/miejsca", "output/nintendo/uklad_nt.py", "docs/WYTYCZNE_UJEC.md", "docs/filmy/nintendo/ujecia/dane.py"]),
    ("Claude", "poprawka", "Druga tura reżysera: finał, złamana kreda i obrazek w muzeum",
     "Dlaczego: reżyser obejrzał poprawiony film i zostawił trzy rzeczy (22.12.2026).\n"
     "Co: mu_koniec — pusta tablica PLANS wisi cała w kadrze aż do zaciemnienia, kamera odjeżdża szerzej, żeby zmieścić ją razem z całym ramieniem; "
     "d_licznik — kreda łamie się przy ostatniej kresce czwórki, Arakawa odwraca się do automatów i zostaje ze złamaną kredą, nie wraca do tablicy; "
     "mu_monety i mu_koniec — w gablocie wisi wymyślona szara płytka, przodu znanej konsoli nie ma już w żadnym ujęciu.\n"
     "Kwestie, kolejność i czasy ujęć bez zmian. Nowa zasada: Wytyczne 1.47.\n"
     "Wynik kontroli: układ, ruch, ciągłość i dziury bez błędów. To znaczy tylko, że rysunek trzyma zasady; poprawki ocenia reżyser.",
     ["output/nintendo/miejsca/muzeum.py", "output/nintendo/miejsca/magazyn.py", "output/nintendo/miejsca/wspolne.py", "docs/WYTYCZNE_UJEC.md"]),
    ("reżyser (z czatu, zapisał Claude)", "decyzja", "Po trzech poprawkach: przejście do lektora i dźwięku",
     "Słowa reżysera (22.12.2026): „Po tych trzech zmianach wgrywaj wpis do Studio i możemy przejść do lektora/dźwięku.” "
     "Licznik w reka_milion zostaje bez przecinków („jako mechaniczne klapki wygląda naturalnie — zostaw”).",
     ["docs/filmy/nintendo/KARTA.md"]),
]
