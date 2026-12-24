"""Zdarzenia dźwiękowe filmu o Jobsie i Gatesie: co słychać w każdym ujęciu i kiedy (Podręcznik → Dźwięk).

Same wskazania — żadnego liczenia dźwięku. Kod (efekty.py) bierze stąd kategorię i chwilę, a plik wybiera ze spisu
dzwieki_spis.json (warianty losowane ziarnem ujęcia).

ZDARZENIA[klucz] = funkcja (s, T) → lista (chwila, kategoria, dB, opcje); s("słowo") to chwila słowa lektora w ujęciu, T — długość.
Opcje: pan −1…1, dl — najdłużej s, ile/co — powtórzenia i odstęp, wej/wyj — narastanie i wygaszenie, od — odkąd w pliku.
TLA[klucz] = lista (kategoria, dB): tło miejsca; gdy sąsiednie ujęcie ma tę samą kategorię, gra dalej przez cięcie.
"""


def E(t, kat, db=0.0, **o):
    return (t, kat, db, o)


def kroki(kat, a, b, db=-9.0, co=0.36, pan=0.0, pan2=None):
    """Kroki od a do b co `co` sekund; pan → pan2 idzie za postacią."""
    n = max(1, int(round((b - a) / co)))
    return [E(a + i * co, kat, db - 1.5 * (i % 2), pan=pan + ((pan2 if pan2 is not None else pan) - pan) * i / max(1, n - 1)) for i in range(n)]


ZDARZENIA = {
    # --- zapowiedź: uderzenie na każdym cięciu
    "zap_1": lambda s, T: [E(0, "buch", -2), E(0.05, "krzyk", -7, pan=-0.2, dl=1.2), E(0.3, "papier", -10, pan=0.3)],
    "zap_2": lambda s, T: [E(0, "buch", -5), E(0, "zegar_szybko", -6, dl=0.9)],
    "zap_3": lambda s, T: [E(0, "buch", -3), E(0.05, "westchnienie", -9, dl=1.2)],
    "zap_4": lambda s, T: [E(0, "buch", -5), E(0.1, "lod", -5, dl=0.8)],
    "zap_5": lambda s, T: [E(0, "buch", -4), E(0.1, "drzwi_otw", -10, dl=1.3)],
    "kurtyna": lambda s, T: [E(0, "buch", -8), E(0.05, "kotara", -4, dl=2.6), E(1.0, "lina", -13, pan=0.2, dl=1.2),
                             E(s("proving"), "struna", -3), E(s("proving") + 0.35, "struna", -10)],
    # --- hak
    "hak_krzyk": lambda s, T: kroki("krok_drewno", 0.05, s("scream") - 0.2, -8, 0.3, -0.5, 0) + [
        E(s("scream"), "krzyk", -7, pan=-0.2, dl=1.6), E(s("scream") + 0.05, "gluchy", -5), E(s("scream") + 0.15, "papier", -7, pan=0.3),
        E(s("scream") + 0.6, "kartka", -11, pan=0.5), E(s("robbed"), "westchnienie", -8, dl=1.0), E(s("robbed") + 0.2, "krzeslo", -13, pan=0.6)],
    "hak_zdanie": lambda s, T: [E(0.1, "skrzyp", -9, pan=0.3, dl=0.8), E(1.3, "skrzyp", -11, pan=0.3, dl=0.8), E(s("shout"), "kartka", -6, pan=0.3),
                                E(s("shout") + 0.6, "papier", -13, pan=0.3, dl=0.6), E(s("calm"), "pop", -7, pan=0.2),
                                E(s("quote"), "oddech", -8, pan=-0.4, dl=0.8)],
    "hak_nigdy": lambda s, T: [E(s("never") + 0.1, "pstryk", -4, pan=-0.6), E(s("never") + 0.32, "pstryk", -5, pan=0.6), E(s("truth"), "struna", -2),
                               E(s("truth") + 0.15, "pstryk", -7, pan=-0.6), E(s("truth") + 0.3, "pstryk", -7, pan=0.6),
                               E(s("calling"), "swist_wolny", -8, pan=-0.7), E(s("calling") + 0.05, "struna", -7, pan=-0.6), E(s("calling") + 0.75, "struna", -8, pan=0.6)],
    "hak_obelgi": lambda s, T: [E(0.0, "tv_wlacz", -6, pan=-0.6, dl=0.8), E(0.25, "pstryk", -6, pan=-0.2), E(0.5, "pstryk", -6, pan=0.2), E(0.75, "pstryk", -6, pan=0.6)]
        + [E(s("insulted") + 0.42 * i, "swist", -8 - (i % 2), pan=(-0.6, 0.6)[i % 2]) for i in range(6)]
        + [E(s("insulted") + 0.42 * i + 0.22, "puk", -11, pan=(0.6, -0.6)[i % 2]) for i in range(6)]
        + [E(s("court"), "mlotek", 0), E(s("court") + 0.02, "gluchy", -5), E(s("court") + 0.22, "rumor", -12, dl=0.8)],
    "hak_list": lambda s, T: [E(0.3, "swist_wolny", -16), E(s("letter"), "pstryk", -9), E(s("Gates") - 0.1, "koperta", -6, dl=1.0)],
    "hak_pytanie": lambda s, T: [E(s("hard"), "oddech", -7, pan=-0.6, dl=0.8), E(s("hard") + 0.06, "oddech", -7, pan=0.6, dl=0.8), E(s("talk") + 0.3, "sznur", -12, dl=0.9),
                                 E(s("talk") + 0.9, "kubek", -12, pan=-0.6)],
    # --- akt 1
    "bas_fix": lambda s, T: [E(0.0, "klawiatura", -8, dl=max(0.5, s("basic") - 0.6)), E(s("basic"), "bip", -7), E(s("decimals"), "bip", -5), E(s("decimals") + 0.1, "blad", -5),
                             E(s("decimals") + 0.75, "gluchy", -1), E(s("decimals") + 0.8, "puk", -4)],
    "bas_kupno": lambda s, T: [E(0.0, "drzwi_otw", -8, pan=0.6, dl=1.0), E(0.3, "karton", -9, pan=0.4), E(s("Microsoft"), "karton", -5, dl=0.9), E(s("Microsoft") + 0.7, "kartka", -9),
                               E(s("older") - 0.6, "dyskietka", -9, dl=0.6), E(s("older"), "szum_linki", -10, dl=0.7, pan=0.4), E(s("older") + 0.4, "szum_linki", -12, dl=0.7, pan=-0.4), E(s("older") + 0.9, "dzwonek", -7)],
    "sea_lot": lambda s, T: kroki("krok_mokry", 0.1, 5.2, -7, 0.4, -0.3, 0.2) + [E(s("Macintosh"), "dzyn", -9), E(s("Macintosh") + 0.1, "buczenie", -18, dl=2.5), E(s("lamp") - 0.55, "zamek", -11, dl=0.7),
                                                                       E(s("lamp"), "latarka", -4)],
    "sea_pokaz": lambda s, T: kroki("krok_drewno", 0.0, 0.8, -9, 0.3, -0.5) + [E(s("charm") - 0.05, "trzepot", -3), E(s("charm") + 0.05, "talerz", -10, dl=1.6), E(s("charm") + 0.15, "dzyn", -7), E(s("charm") + 0.4, "papier", -13),
                                                                      E(s("weird"), "krzeslo", -4, pan=0.5), E(s("weird") + 0.45, "puk", -10, pan=0.5)],
    "sea_potrzeba": lambda s, T: [E(s("pitch") + 0.05, "swist", -11, pan=-0.3), E(s("pitch") + 0.35, "kubek", -4, pan=0.2), E(s("don't") + 0.05, "swist", -8, pan=0.2), E(s("don't") + 0.35, "kubek", -9, pan=-0.3),
                                  E(s("might"), "swist", -10, pan=0), E(s("might") + 0.35, "kubek", -4, pan=0.2), E(s("might") + 1.0, "skrzyp", -13, pan=0.5, dl=0.6)],
    "sea_ludzie": lambda s, T: [E(s("yes") + 0.05, "kubek", -6, pan=0.3), E(s("yes") + 0.2, "struna", -3)] + [E(s("people") + 0.16 * i, "pop", -5 - i * 0.4, pan=-0.7 + 0.28 * i) for i in range(6)]
        + [E(s("people") + 0.2, "krzeslo", -11), E(s("people") + 0.35, "wiwat", -14, dl=1.6), E(s("Jobs"), "swist", -11, pan=-0.3), E(s("Jobs") + 0.55, "dzwonek", -11, pan=-0.6)],
    "haw_randka": lambda s, T: [E(0.05, "skrzyp", -12, pan=-0.3, dl=0.8), E(1.0, "skrzyp", -13, pan=0.3, dl=0.8), E(s("dating"), "reflektor", -4), E(s("dating") + 0.05, "talerz", -13, dl=1.4), E(s("dating") + 0.1, "oklaski", -14, dl=2.2),
                                E(s("Gates"), "reflektor", -4, pan=0.4), E(s("Gates") + 0.5, "smiech", -13, dl=1.4), E(s("date") - 0.1, "kotara", -6, dl=1.0, pan=0.6), E(s("date") + 0.1, "kolka", -9, dl=1.2, pan=0.5), E(s("date") + 0.8, "dzyn", -8, pan=0.3)],
    "pyt_pytania": lambda s, T: [E(0.05 + 0.22 * i, "pop", -6, pan=-0.2 + 0.08 * i) for i in range(6)] + [E(0.15 + 0.4 * i, "kartka", -14) for i in range(3)]
        + [E(s("nervous") + 0.05, "kubek", -5, pan=-0.1), E(s("nervous") + 0.15, "gluchy", -10), E(s("nervous") + 0.8, "westchniecie", -13, dl=0.8), E(s("inside") - 0.1, "monitor", -6, pan=0.4, dl=1.1), E(s("inside") + 0.9, "pop", -9, pan=0.4)],
    "win_pokaz": lambda s, T: [E(0.05, "lina", -7, pan=0.4, dl=1.4), E(s("months") + 0.5, "kartka", -7, pan=-0.4), E(s("unveiled") - 1.2, "werbel", -13, dl=1.15, wej=0.4), E(s("unveiled"), "kotara", -3, dl=1.5), E(s("unveiled") + 0.3, "westchnienie", -11, dl=1.0),
                               E(s("Windows"), "okiennice", -2), E(s("Windows") + 0.05, "talerz", -12, dl=1.5), E(s("Windows") + 0.25, "flesz", -8, pan=-0.5), E(s("Windows") + 0.5, "flesz", -9, pan=0.5), E(s("Windows") + 0.85, "flesz", -9, pan=-0.1), E(s("Windows") + 0.3, "oklaski", -13, dl=1.7)],
    "wez_krzyk": lambda s, T: [E(0.0, "kartka", -8), E(s("exploded"), "zgniot", -2, dl=1.0), E(s("exploded") + 0.8, "kubek", -8, pan=-0.2), E(s("down"), "krzyk", -7, dl=1.3), E(s("down") + 0.05, "struna", -3),
                               E(s("immediately") + 0.05, "swist", -5, pan=0.5), E(s("immediately") + 0.15, "struna", -8, pan=0.7)],
    # --- akt 2
    "sas_sam": lambda s, T: [E(0.0, "drzwi_otw", -5, pan=-0.6, dl=1.2)] + kroki("krok_drewno", 0.4, 2.8, -6, 0.42, -0.5, -0.1) + [E(s("alone") + 0.05, "szmer", -13, dl=1.2), E(s("alone") + 0.1, "bieg", -12, dl=0.7),
                             E(s("ten") + 0.05, "swist", -11), E(s("destroyed"), "karton", -9, pan=0.6, dl=0.5), E(s("destroyed") + 0.4, "korek", -5, pan=0.6, dl=0.9)],
    "sas_zdanie": lambda s, T: [E(0.0, "sznur", -14, dl=1.2), E(s("calm") + 0.1, "puk", -5, pan=0.3), E(s("neighbor"), "pop", -7, pan=0.2), E(s("neighbor") + 0.15, "kartka", -10, pan=0.2), E(s("Xerox"), "pstryk", -4, pan=0.2), E(s("Xerox") + 0.05, "buczenie", -17, dl=1.2, pan=0.2)],
    "sas_telewizor": lambda s, T: [E(max(0, s("broke") - 0.1), "drewno_lamie", -4, pan=-0.2), E(s("broke") + 0.25, "gluchy", -7), E(s("broke") + 0.5, "latarka", -4), E(s("TV") + 0.9, "swist_wolny", -15)] + kroki("krok_drewno", s("taken") - 0.9, s("taken") + 0.35, -12, 0.3, 0.7, 0.4)
        + [E(s("taken") - 0.2, "skrzyp", -9, pan=0.6, dl=0.7), E(s("taken") + 0.45, "sprezyna", -7)],
    "par_bilet": lambda s, T: kroki("krok_drewno", 0.0, 1.5, -7, 0.22, -0.7, -0.1) + [E(s("opened"), "dzwig", -10, pan=0.2, dl=0.8), E(s("opened") + 0.75, "metal", -12, pan=0.2, dl=0.6), E(s("shares") + 0.05, "stos_papieru", -4, pan=0.1), E(s("shares") + 0.12, "metal", -11, dl=0.6),
                               E(s("shares") + 0.3, "dzwonek", -6), E(s("shares") + 0.15, "dzwig", -10, pan=0.2, dl=0.8)],
    "par_mysz": lambda s, T: [E(s("windows") + 0.18 * i, "pop", -6, pan=0.1 * i) for i in range(3)] + [E(s("icons") + 0.14 * i, "bip", -10, pan=-0.2 + 0.15 * i) for i in range(4)] + [E(s("mouse"), "kolka", -11, dl=1.0), E(s("mouse") + 0.7, "pstryk", -5), E(s("mouse") + 0.52, "gluchy", -8, pan=-0.4), E(s("mouse") + 1.05, "gluchy", -9, pan=-0.4), E(s("mouse") + 1.57, "gluchy", -11, pan=-0.4),
                              E(s("selling") + 0.15, "trzepot", -5, pan=0.2)],
    "par_pol": lambda s, T: kroki("krok_drewno", 0.0, 0.5, -9, 0.3) + [E(s("half"), "rozdarcie", -1, dl=1.1), E(s("ticket"), "kartka", -5), E(s("ticket") + 0.2, "pieczatka", -6)] + kroki("krok_drewno", s("rebuilt") - 0.4, s("rebuilt") + 0.6, -10, 0.24, 0.5, 0.2)
        + [E(s("rebuilt") + 0.38 + 0.22 * i, "puk", -6, pan=0.1 * i - 0.1) for i in range(4)] + [E(s("rebuilt") + 1.4, "dzyn", -8)],
    "sas_remis": lambda s, T: [E(0.0, "sznur", -7, dl=1.4), E(1.5, "sznur", -10, dl=1.4), E(s("innocent"), "swist", -9, pan=-0.4), E(s("innocent") + 0.12, "swist", -9, pan=0.4), E(s("innocent") + 0.3, "gluchy", -11), E(s("Windows"), "skrzyp", -6, pan=0.4, dl=0.9), E(s("Windows") + 0.3, "gluchy", -10, pan=0.4),
                               E(s("Mac"), "gluchy", -8, pan=-0.4), E(s("Mac") + 0.15, "struna", -5)],
    "mac_spadek": lambda s, T: [E(s("hot"), "swist_wolny", -9), E(s("hot") + 0.05, "kasa", -6, dl=1.2)] + [E(0.2 + 0.25 * i, "karton", -10, pan=-0.5 + 0.25 * i, dl=0.4) for i in range(4)] + [E(s("collapsed"), "drewno_lamie", -2), E(s("collapsed") + 0.15, "swist_wolny", -8), E(s("collapsed") + 0.6, "pudla_spadaja", -3, dl=1.8),
                                E(s("collapsed") + 0.5, "krok_drewno", -13, ile=5, co=0.24, pan=0.6), E(s("blame"), "pop", -5)],
    # --- akt 3
    "syb_winny": lambda s, T: kroki("krok_drewno", 0.0, 2.8, -7, 0.4, -0.5, 0.3) + [E(s("Sculley"), "kartka", -9), E(s("hired") + 0.12, "gluchy", -8, pan=0.2), E(s("throw") - 0.05, "krzeslo", -4, pan=0.2), E(s("throw") + 0.4, "westchniecie", -9, dl=0.8), E(s("throw") + 0.7, "skrzyp", -9, dl=0.6)],
    "syb_glosowanie": lambda s, T: [E(0.05 + 0.16 * i, "swist", -9, pan=-0.6 + 0.4 * i) for i in range(4)] + [E(s("chose") + 0.3 + 0.1 * i, "puk", -9, pan=-0.6 + 0.4 * i) for i in range(4)] + [E(s("took"), "krzeslo", -5, pan=0.1), E(s("took") + 0.7, "puk", -7, pan=0.6), E(s("took") + 1.1, "skrzyp", -11, pan=-0.5, dl=0.7)],
    "syb_budynek": lambda s, T: kroki("krok_ulica", 0.2, 3.6, -9, 0.48, -0.6, -0.1) + [E(s("empty"), "pstryk", -8, pan=0.6), E(s("Siberia"), "snieg", -11, dl=1.2, pan=0.5)],
    "syb_telefon": lambda s, T: [E(s("calls"), "kubek", -8, pan=0.5), E(s("calls") + 1.5, "westchniecie", -9, dl=1.2, pan=0.5), E(s("calls") + 1.9, "kubek", -8, pan=0.5), E(s("home"), "krzeslo", -10, pan=0.5), E(s("home") + 0.45, "trzepot", -13, pan=0.6), E(s("depressed"), "pstryk", -5, pan=0.5)],
    "syb_odejscie": lambda s, T: kroki("krok_liscie", 0.1, s("founded") - 0.1, -8, 0.46, -0.3, 0.3) + kroki("krok_liscie", s("founded") + 0.7, T - 0.2, -10, 0.46, 0.4, 0.7) + [E(s("founded") - 0.2, "drzwi_zamk", -8, pan=-0.5)],
    # --- akt 4
    "pod_grozba": lambda s, T: [E(0.05 + 0.18 * i, "kubek", -8, dl=0.25) for i in range(3)] + [E(0.75, "kubek", -10), E(s("threat"), "pop", -4), E(s("sue"), "kartka", -5, pan=0.3), E(s("stop"), "karton", -7, dl=0.5), E(s("stop") + 0.2, "swist", -11), E(s("stop") + 0.7, "przelyk", -7, pan=0.3), E(T - 0.4, "pop", -9)],
    "pod_podpis": lambda s, T: [E(0.0, "kartka", -6), E(s("signed") + 0.1, "pioro", -3, dl=1.2)] + [E(s("pieces") + 0.5 + 0.22 * i, "pop", -7, pan=-0.3 + 0.08 * i) for i in range(8)] + [E(s("pieces") + 0.05, "rozdarcie", -12, dl=0.7), E(s("week"), "karton", -4, dl=0.6), E(s("week") + 0.6, "tasma", -9, dl=1.8, pan=0.5), E(s("week") + 2.0, "drzwi_zamk", -9, pan=0.7)],
    "sad_pozew": lambda s, T: [E(0.1, "liczydlo", -6, dl=1.6)] + [E(s("counted") + 0.13 * i, "puk", -11, pan=-0.4 + 0.1 * i, dl=0.12) for i in range(8)] + [E(s("189"), "dzwonek", -7), E(s("189") + 0.1, "mlotek", -5), E(s("covered") + 0.35, "mlotek", 0), E(s("covered") + 0.4, "buch", -10, dl=1.4), E(s("covered") + 0.55, "pudla_spadaja", -7, dl=1.3, pan=0.4)],
    "sad_kat": lambda s, T: [E(0.1, "papier", -12, dl=0.5), E(s("nothing") + 0.05, "puk", -5), E(s("signed"), "kartka", -4, pan=-0.4), E(s("signed") + 0.6, "papier", -11, pan=-0.4, dl=0.6), E(s("door") - 1.0, "swist_wolny", -13), E(s("door") - 0.1, "drzwi_otw", -8, dl=1.2)],
    "sad_pytanie": lambda s, T: [E(0.0, "klotnia", -14, dl=1.5), E(0.05, "struna", -7), E(s("stole"), "trzepot", -6), E(s("stole") + 0.3, "swist_wolny", -10)] + [E(s("fighting") + 0.17 * i, "gluchy", -7, pan=(-0.7, 0.7)[i % 2]) for i in range(5)] + [E(s("twenty") + 0.13 * i, "kartka", -8, pan=-0.6 + 0.2 * i, dl=0.5) for i in range(7)] + [E(s("twenty"), "wiatr", -12, dl=2.0, wej=0.3, wyj=0.6)],
    "next_dwie": lambda s, T: [E(0.35, "karton", -8, pan=-0.4, dl=0.5), E(0.7, "wezel", -9, pan=-0.4, dl=0.8), E(s("whole"), "gluchy", -11, pan=-0.4)] + [E(s("Gates") + 0.1 + 0.3 * i, "swist", -12, pan=0.2 + 0.12 * i, dl=0.3) for i in range(5)] + [E(s("Gates") + 0.55 + 0.3 * i, "dyskietka", -8, pan=0.2 + 0.12 * i, dl=0.4) for i in range(5)]
        + [E(s("everyone"), "tv_wlacz", -5, pan=0.4, dl=0.8), E(s("everyone") + 0.05, "dzyn", -7, pan=0.4)],
    "next_prosba": lambda s, T: [E(0.05, "krzeslo", -8, dl=0.6), E(0.6, "gluchy", -7), E(s("cube"), "krok_drewno", -9), E(s("cube") + 0.7, "krzeslo", -12, dl=0.35), E(s("cube") + 0.7, "zoladz", -8), E(s("Gates") - 0.05, "westchniecie", -12, dl=0.7, pan=-0.2), E(s("programs"), "skrzyp", -5, dl=0.6), E(s("programs") + 0.35, "skrzydla", -4, dl=1.0, pan=0.2)],
    "next_hol": lambda s, T: kroki("krok_ulica", 0.0, 1.2, -8, 0.4, -0.6, -0.2) + [E(1.05, "skrzyp", -9, pan=-0.1, dl=0.5), E(s("lobby") + 0.1, "drzwi_zamk", -4, pan=-0.7), E(s("hour"), "zegar_szybko", -5, dl=1.5), E(s("hour") + 0.1, "skrzyp", -11, dl=0.5), E(s("hour") + 0.5, "skrzyp", -10, dl=0.4), E(s("hour") + 0.2, "papier", -9, pan=0.1, dl=1.0)],
    "next_zajety": lambda s, T: [E(0.05, "skrzyp", -9, dl=0.7), E(0.45, "swist", -13), E(s("engineer"), "drzwi_otw", -8, pan=0.6, dl=0.7), E(s("busy") - 0.1, "pop", -10), E(s("busy") + 0.45, "nozyczki", -1, dl=0.6), E(s("busy") + 0.52, "struna", -6)],
    "next_odmowa": lambda s, T: [E(0.0, "drzwi_zamk", -6)] + kroki("krok_ulica", 0.1, 0.5, -9, 0.3) + [E(s("asked") + 0.05 * i, "swist", -12, pan=-0.6 + 0.4 * i) for i in range(4)] + [E(s("asked") + 0.2 + 0.45 * i, "flesz", -8, pan=(-0.5, 0.5, 0.1, -0.3)[i % 4]) for i in range(4)]
        + [E(s("answer"), "oddech", -4, dl=0.8), E(s("show") + 0.1, "kotara", -4, dl=0.5), E(s("show") + 0.18, "gluchy", -2), E(s("show") + 0.25, "blad", -4, dl=0.5), E(s("show") + 0.3, "sprezyna", -7), E(s("show") + 0.55, "westchnienie", -7, dl=1.0), E(s("show") + 0.75, "stos_papieru", -13)],
    "sal_kanapa": lambda s, T: [E(0.0, "skrzyp", -7, pan=-0.5, dl=0.7), E(0.15, "skrzyp", -8, pan=0.5, dl=0.7), E(s("bickered"), "klotnia", -8, dl=1.4), E(s("bickered") + 0.1, "sznur", -8, dl=1.0), E(s("bickered") + 0.8, "trzepot", -9), E(s("couple"), "rozdarcie", -2, dl=0.8), E(s("couple") + 0.1, "pop", -4), E(s("couple") + 0.5, "skrzydla", -10, dl=0.9)],
    # --- akt 5
    "w95_kolejka": lambda s, T: [E(0.1 + 0.3 * i, "krok_ulica", -11, pan=-0.4 + 0.2 * (i % 5)) for i in range(8)] + [E(s("midnight"), "zegar_bije", -2, dl=2.4), E(s("midnight") + 0.08, "drzwi_otw", -8, dl=0.8), E(s("Windows") - 0.05, "wiwat", -5, dl=2.4), E(s("Windows") + 0.1, "bieg", -9, dl=2.0), E(s("Windows") + 0.3, "flesz", -11, pan=0.5)],
    "next_koniec": lambda s, T: [E(0.05 + 0.42 * i, "reflektor", -6 - i, pan=-0.6 + 0.4 * i) for i in range(4)] + kroki("krok_ulica", s("company"), s("company") + 1.4, -10, 0.42, 0, 0.7) + [E(s("company") + 0.05, "krzeslo", -10, dl=0.6), E(s("computers") - 0.1, "trzepot", -12), E(s("computers") + 0.55, "gluchy", -8), E(s("computers") + 0.9, "westchniecie", -7, dl=1.2)],
    "sma_tv": lambda s, T: [E(0.05, "monitor", -12, dl=1.0, pan=0.5), E(s("television"), "reflektor", -4), E(s("television") + 0.02, "bip", -9), E(s("problem"), "skrzyp", -9, dl=0.6), E(s("taste") - 0.1, "tv_wlacz", -6, dl=0.7), E(s("taste") + 0.15, "blad", -11, dl=0.4), E(s("taste") + 0.45, "westchnienie", -10, pan=0.6, dl=0.8)],
    "sma_telefon": lambda s, T: [E(0.05, "szuflada", -4, pan=-0.3), E(0.8, "sznur", -13, dl=0.8), E(s("called") - 0.1, "wezel", -7, dl=0.7), E(s("called") + 0.4, "struna", -2), E(s("apologize") - 0.05, "kubek", -5, pan=0.5, dl=0.3), E(s("apologize") + 0.12, "kubek", -6, pan=0.5, dl=0.3), E(s("apologize") + 0.45, "kubek", -9, pan=0.5)],
    "sma_powod": lambda s, T: [E(0.1, "chichot", -10, dl=1.2, pan=0.2), E(s("saying"), "struna", -11), E(s("public"), "trzepot", -14, pan=-0.5, dl=0.4), E(s("public") + 0.5, "zoladz", -9, pan=0.3), E(s("public") + 0.95, "sprezyna", -8, pan=0.3)],
    "sma_numer": lambda s, T: [E(0.05, "sznur", -14, dl=0.5), E(s("kept") + 0.25, "kubek", -6), E(s("number") + 0.12, "szuflada", -3), E(s("number") + 0.42, "puk", -8)],
    "app_tonie": lambda s, T: [E(0.05 + 0.55 * i, "plask", -8, pan=(-0.6, 0.6)[i % 2]) for i in range(5)] + [E(0.0, "bable", -12, dl=5.6), E(s("losing"), "sznur", -5, dl=1.4), E(s("losing") + 0.1, "buch", -7, dl=1.6), E(s("billion"), "swist_wolny", -6), E(s("billion") + 0.1, "banknoty", -6, dl=1.6)],
    "app_powrot": lambda s, T: [E(0.0, "dzwig", -8, dl=0.6), E(s("NeXT") + 0.05, "buch", -4, dl=1.6), E(s("NeXT") + 0.05, "metal", -9, dl=0.7), E(s("home") - 0.05, "skrzyp", -8, dl=0.5)] + kroki("krok_drewno", s("home") + 0.2, s("home") + 1.2, -9, 0.34, 0, 0.2) + [E(s("Siberia"), "trzepot", -8, dl=0.5), E(s("Siberia") + 0.55, "zamek", -7, dl=0.7, pan=0.3)],
    "app_wojna": lambda s, T: [E(0.0, "bieg", -7, dl=2.6), E(0.1, "kartka", -10), E(0.9, "kartka", -11, pan=0.4), E(s("patents"), "sznur", -6, dl=1.4), E(s("patents") + 0.4, "struna", -9), E(s("weak") + 0.05, "krzeslo", -6), E(s("weak") + 0.35, "rumor", -1, dl=1.3), E(s("weak") + 0.6, "stos_papieru", -8)],
    "app_telefon": lambda s, T: [E(s("swallowed") + 0.1, "przelyk", -2), E(s("called") - 0.3, "sznur", -8, dl=0.5), E(s("called") + 0.15, "struna", -2), E(s("called") + 0.85, "kubek", -9)],
    "app_umowa": lambda s, T: [E(0.1, "zamek", -11, dl=0.4, pan=0.6), E(0.5, "metal", -13, dl=0.4, pan=0.6), E(s("million"), "szum_linki", -5, dl=1.2, pan=0.2), E(s("million") + 1.0, "monety", -5, pan=-0.3, dl=1.2), E(s("promised"), "szum_linki", -7, dl=0.8, pan=0.2), E(s("promised") + 0.98, "karton", -7, pan=-0.3, dl=0.5),
                               E(s("making"), "westchniecie", -9, pan=-0.4, dl=0.7), E(s("making") + 0.35, "gluchy", -3, pan=-0.4), E(s("making") + 0.38, "krzeslo", -10, pan=-0.4)],
    "bos_twarz": lambda s, T: kroki("krok_ulica", 0.0, 2.1, -7, 0.42, -0.6, 0) + [E(0.1, "oklaski", -13, dl=2.2, wyj=0.8), E(s("screen"), "reflektor", -2), E(s("screen") + 0.05, "buch", -4, dl=2.0), E(s("screen") + 0.3, "westchnienie", -5, dl=1.2), E(s("ant") - 0.3, "monitor", -10, dl=0.6), E(s("ant") + 0.2, "pstryk", -6)],
    "bos_buczenie": lambda s, T: [E(0.0, "buczenie_tlumu", -7, dl=2.95, wyj=0.4), E(0.5, "kubek_pusty", -9, pan=-0.5), E(0.9, "swist", -10, pan=0.3), E(1.05, "kubek_pusty", -10, pan=0.5), E(s("saving") - 0.25, "swist", -7), E(s("saving"), "plask", 0)],
    "bos_zero": lambda s, T: [E(0.0, "buczenie_tlumu", -8, dl=1.2, wyj=0.8), E(s("drop") - 0.22, "swist", -11), E(s("lose") + 0.05, "drewno_lamie", 0), E(s("lose") + 0.85, "puk", -5), E(s("lose") + 0.95, "oklaski", -11, dl=1.4, wej=0.3, wyj=0.3)],
    # --- akt 6
    "rek_pc": lambda s, T: [E(0.55, "krzeslo", -8, pan=0.4, dl=0.5), E(0.8, "gluchy", -6, pan=0.4), E(s("strong") + 0.1, "westchniecie", -13, pan=-0.4, dl=0.6), E(s("clumsy") - 0.1, "kichniecie", -3, pan=0.4, dl=1.0), E(s("clumsy") + 0.35, "zoladz", -5, pan=0.4), E(s("clumsy") + 0.6, "monety", -15, dl=0.4, pan=0.5), E(s("suit"), "stos_papieru", -3, pan=0.4), E(s("suit") + 0.1, "pudla_spadaja", -8, dl=1.0, pan=0.4), E(s("suit") + 0.6, "szklo", -9, pan=0.4)],
    "pie_woda": lambda s, T: [E(0.6, "smiech", -13, dl=1.6), E(s("like") + 0.05, "reflektor", -5), E(s("like") + 0.1, "ogien", -4, dl=T - s("like") - 0.1, wej=0.5, wyj=0.2), E(s("water"), "lod", -2, dl=1.0), E(s("hell"), "skrzyp", -7, dl=0.5), E(s("hell") + 0.15, "westchnienie", -8, dl=1.0)],
    "pie_rep": lambda s, T: kroki("krok_drewno", 0.0, 1.6, -8, 0.4, -0.6, -0.1) + [E(s("due"), "reflektor", -7, pan=0.4), E(s("due") + 0.02, "bip", -10, pan=0.4), E(s("representative"), "dzyn", -9), E(s("representative") + 0.1, "ogien", -11, dl=1.2), E(s("representative") + 0.15, "bieg", -11, dl=0.6, pan=0.6), E(s("representative") + 0.65, "gluchy", -10, pan=0.7)],
    "pie_butelka": lambda s, T: [E(0.0, "westchnienie", -9, dl=0.8), E(s("just") + 0.1, "lod", -2, dl=0.9), E(s("cold"), "butelka", -5, dl=0.6), E(s("water"), "gluchy", -7), E(s("water") + 0.05, "lod", -8, dl=0.5), E(s("water") + 0.6, "chichot", -4, dl=1.0, pan=-0.3), E(s("water") + 0.8, "chichot", -5, dl=0.9, pan=0.3)],
    "d5_dwoje": lambda s, T: kroki("krok_drewno", 0.0, 1.6, -8, 0.4, -0.7, -0.3) + kroki("krok_drewno", 0.2, 1.8, -9, 0.4, 0.7, 0.3) + [E(0.1, "oklaski", -10, dl=2.4, wyj=0.9), E(s("second"), "szum_linki", -13, dl=0.6), E(s("second") + 0.5, "puk", -10), E(2.0, "skrzyp", -11, pan=-0.3, dl=0.5), E(2.2, "skrzyp", -11, pan=0.3, dl=0.5),
                              E(s("threw"), "papier", -6, dl=1.0), E(s("threw") + 0.25, "trzepot", -8, pan=0.5), E(s("threw") + 0.5, "smiech", -10, dl=1.1)],
    "d5_piosenka": lambda s, T: [E(0.2, "skrzyp", -12, dl=0.6, pan=0.4), E(s("friendship") + 1.0, "skrzyp", -13, dl=0.6, pan=0.4), E(s("song"), "reflektor", -9), E(s("road"), "papier", -5, dl=1.6), E(s("road") + 0.6, "swist_wolny", -10), E(s("road") + 1.6, "westchniecie", -11, dl=1.0, pan=0.4)],
    # --- akt 7
    "k_furtka": lambda s, T: kroki("krok_trawa", 0.0, s("Gates") - 0.1, -8, 0.48, -0.6, 0.1) + [E(s("dying"), "trzepot", -13, pan=0.5, dl=0.6), E(s("Gates") + 0.4, "oddech", -11, dl=1.0)],
    "k_drzwi": lambda s, T: [E(0.05, "furtka", -4, dl=1.2, pan=-0.3)] + kroki("krok_trawa", 0.7, 4.4, -9, 0.48, -0.3, 0.2) + [E(s("gate"), "furtka", -8, dl=0.8, pan=-0.4), E(s("gate") + 0.7, "puk", -9, pan=-0.4), E(s("open") - 0.1, "drzwi_otw", -9, dl=1.2, pan=0.5)],
    "k_trzy": lambda s, T: [E(0.1, "kubek", -9, pan=-0.2), E(s("talked") + 0.3, "chichot", -6, dl=1.3, pan=-0.3), E(s("hours") + 0.3, "kubek", -11, pan=0.3)],
    "k_gates": lambda s, T: [E(0.1, "kubek", -6, pan=0.3), E(s("whole"), "karton", -11, dl=0.4, pan=0.3), E(s("whole") + 1.2, "puk", -7, pan=-0.1), E(s("work"), "oddech", -9, dl=0.7, pan=-0.3)],
    "k_jobs": lambda s, T: [E(0.05, "szuflada", -5, pan=-0.3, dl=0.7), E(s("model"), "zoladz", -6), E(s("worked"), "dyskietka", -2, dl=0.9), E(s("worked") + 0.3, "dzyn", -7), E(s("worked") + 0.45, "buczenie", -17, dl=1.2)],
    "k_odp": lambda s, T: [E(s("hard"), "sznur", -16, dl=0.6), E(s("only"), "swist_wolny", -13), E(s("wrong") + 0.05, "pstryk", -8, pan=-0.6), E(s("wrong") + 0.35, "pstryk", -8, pan=0.6)],
    "k_ale": lambda s, T: [E(0.05, "tasma_mag", -6, pan=-0.5), E(0.2, "tasma_mag", -7, pan=0.5), E(s("quietly"), "skrzyp", -12, dl=0.5, pan=-0.5), E(s("added"), "szum_linki", -9, dl=0.5), E(s("added") + 0.4, "swist", -11), E(s("added") + 0.75, "puk", -2), E(s("added") + 0.8, "dzwonek", -9)],
    "k_list": lambda s, T: [E(0.05, "pioro", -4, dl=max(0.6, s("proud") - 0.3)), E(s("proud"), "zoladz", -12), E(s("kids") - 0.32, "kartka", -7), E(s("kids") + 0.05, "koperta", -5, dl=0.9), E(s("kids") + 0.65, "gluchy", -14)],
    "k_koniec": lambda s, T: [E(0.6, "swist_wolny", -18), E(s("bed") + 0.2, "papier", -15, dl=0.6), E(s("argued") + 0.2, "westchniecie", -13, dl=1.4)],
}

TLA = {
    "kurtyna": [("swierszcze", -9)], "hak_krzyk": [("szmer", -8)], "hak_zdanie": [("pokoj", -6)], "hak_nigdy": [("swierszcze", -9)],
    "hak_obelgi": [("tv_szum", -13)], "hak_list": [("zegar", -10), ("pokoj", -8)], "hak_pytanie": [("swierszcze", -7)],
    "bas_fix": [("biuro", -7)], "bas_kupno": [("biuro", -7)], "sea_lot": [("deszcz", -3)], "sea_pokaz": [("deszcz", -14)], "sea_potrzeba": [("deszcz", -14)],
    "sea_ludzie": [("deszcz", -14), ("biuro", -9)], "haw_randka": [("fale", -8)], "pyt_pytania": [("biuro", -7)], "win_pokaz": [("szmer", -8)], "wez_krzyk": [("pokoj", -6)],
    "sas_sam": [("szmer", -9)], "sas_zdanie": [("pokoj", -6)], "sas_telewizor": [("swierszcze", -8)], "par_bilet": [("biuro", -7)], "par_mysz": [("biuro", -7)], "par_pol": [("biuro", -7)],
    "sas_remis": [("pokoj", -6)], "mac_spadek": [("wrzawa", -11)], "syb_winny": [("pokoj", -6)], "syb_glosowanie": [("pokoj", -6)],
    "syb_budynek": [("wiatr", -4)], "syb_telefon": [("wiatr", -14), ("zegar", -11)], "syb_odejscie": [("wiatr", -7)],
    "pod_grozba": [("biuro", -7)], "pod_podpis": [("biuro", -7)], "sad_pozew": [("hol", -6)], "sad_kat": [("hol", -6)], "sad_pytanie": [("swierszcze", -11)],
    "next_dwie": [("pokoj", -6)], "next_prosba": [("pokoj", -6)], "next_hol": [("hol", -5), ("zegar", -8)], "next_zajety": [("pokoj", -6)], "next_odmowa": [("ulica", -8), ("ptaki", -14)],
    "sal_kanapa": [("zegar", -12), ("pokoj", -6)], "w95_kolejka": [("wrzawa", -6)], "next_koniec": [("hol", -4)], "sma_tv": [("buczenie", -20), ("pokoj", -6)], "sma_telefon": [("pokoj", -6)],
    "sma_powod": [("pokoj", -6)], "sma_numer": [("pokoj", -6)], "app_tonie": [("deszcz", -8)], "app_powrot": [("deszcz", -9)], "app_wojna": [("biuro", -7)], "app_telefon": [("biuro", -7)],
    "app_umowa": [("pokoj", -6)], "bos_twarz": [("szmer", -8)], "bos_buczenie": [("szmer", -8)], "bos_zero": [("szmer", -11)], "rek_pc": [("pokoj", -6)], "pie_woda": [("szmer", -11)],
    "pie_rep": [("biuro", -7)], "pie_butelka": [("biuro", -7)], "d5_dwoje": [("szmer", -10)], "d5_piosenka": [("szmer", -15)], "k_furtka": [("ptaki", -8)], "k_drzwi": [("ptaki", -8)],
    "k_trzy": [("zegar", -13), ("pokoj", -7)], "k_gates": [("zegar", -13), ("pokoj", -7)], "k_jobs": [("zegar", -13), ("pokoj", -7)], "k_odp": [("swierszcze", -6)], "k_ale": [("pokoj", -6)],
    "k_list": [("zegar", -12), ("pokoj", -7)], "k_koniec": [("zegar", -12), ("pokoj", -7)],
}
