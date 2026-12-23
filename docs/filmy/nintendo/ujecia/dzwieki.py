"""Dźwięk filmu o Nintendo, ujęcie po ujęciu: co i kiedy brzmi. Czyta to output/nintendo/efekty_wg_rysunku.py (efekty i tła miejsc)
i output/nintendo/muzyka_proba.py (przystanki na gagach i cisze). Brzmienia efektów opisuje słownik EFEKTY w efekty_wg_rysunku.py.

Chwila zdarzenia: s("słowo", przesunięcie) — względem słowa lektora, jak w kodzie ujęcia; liczba — sekunda ujęcia;
od_konca(x) — x sekund przed cięciem; po_kwestii(x) — x sekund po ostatnim słowie. Zdarzenie: (chwila, efekt, dB, panorama −1…1[, długość s]).
0 dB to zwykła czynność w kadrze; +3…+6 to uderzenie, na które czeka ujęcie; −4 i mniej to tło gry.

  python3 docs/filmy/nintendo/ujecia/dzwieki.py          — kontrola (każde ujęcie, każde słowo, każdy efekt, sceny poważne)
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FILM = HERE.parents[3] / "output/nintendo"
sys.path[:0] = [str(HERE), str(FILM)]

import dane  # noqa: E402
import os_lektora as L  # noqa: E402


def s(slowo, d=0.0, n=1):
    return ("slowo", slowo, d, n)


def od_konca(d):
    return ("koniec", d)


def po_kwestii(d):
    return ("po", d)


def seria(chwila, krok, ile, efekt, db=0.0, pan=0.0, pan2=None, narasta=0.0):
    """Ten sam efekt `ile` razy co `krok` s; panorama od `pan` do `pan2`, głośność rośnie łącznie o `narasta` dB."""
    out = []
    for i in range(ile):
        q = i / max(1, ile - 1)
        out.append((_plus(chwila, i * krok), efekt, db + narasta * q, pan if pan2 is None else pan + (pan2 - pan) * q))
    return out


def _plus(ch, d):
    if isinstance(ch, tuple):
        return (ch[0], ch[1], ch[2] + d, ch[3]) if ch[0] == "slowo" else (ch[0], ch[1] - d) if ch[0] == "koniec" else (ch[0], ch[1] + d)
    return ch + d


# ---------- tło miejsca: co słychać, kiedy nikt nic nie robi ----------
TLA = {
    "hala_noc": "pusty magazyn nocą: buczenie świetlówek i powietrze w wielkiej hali", "ulica_noc": "nocne miasto w oddali i świerszcze",
    "pracownia": "pokój w biurze: cisza z zegarem", "korytarz": "długi korytarz: powietrze i głuchy pogłos", "hala_maszyn": "rytm pras i lecące karty",
    "gabinet": "gabinet: zegar ścienny", "gabinet_noc": "gabinet nocą: wolny zegar i świerszcze za oknem", "slonce": "wiatr na otwartym terenie i ptaki",
    "ulica_dzien": "miasto w dzień: silniki w oddali i ptaki", "kuchnia": "fabryczna kuchnia: okap i para", "warsztat": "warsztat po godzinach: brzęczenie lampy",
    "zima": "zimowa ulica: wiatr i gwar kolejki", "sypialnia": "noc w domu: budzik", "kregielnia": "hala kręgielni: głuche echo", "stacja": "świt: wiatr i silniki na jałowym biegu",
    "limuzyna": "wnętrze jadącego auta", "pociag": "wagon: stukot szyn", "sala": "sala narad: powietrze i szmer", "ocean": "morze i trzeszczący statek",
    "salon_gier": "salon gier: pikanie automatów i gwar", "targi": "hala targowa: gwar zwiedzających", "premiera": "tłum przed kinem", "droga": "wiatr we mgle",
    "muzeum_zewn": "poranek: ptaki i dzieci w oddali", "muzeum": "sala muzeum: gwar i toczące się piłki", "tlum_lato": "letnia ulica pełna ludzi"}

TLO = {}
for _t, _k in {
    "hala_noc": "zap_3 b_magazyn usa_telefon d_magazyn usa_srubki d_licznik usa_mario usa_budzi usa_bilans", "ulica_noc": "b_rodzina usa_kolejka",
    "pracownia": "art_malarz d_wybor art_szkice art_goryl art_guzik kz_kieszen kz_krzyz gb_czesci gb_motto auto_pomysl reka_milosc",
    "korytarz": "zap_5 d_niesie d_pytanie reka_drzwi d_zaufanie d_drzwi yo_odejscie", "hala_maszyn": "d_start d_klej reka_dyplom reka_chwyt reka_wezwanie reka_awans",
    "gabinet": "gang_bankrut reka_rozkaz d_regal reka_koniec dlug_suma d_natychmiast auto_splata auto_dwa art_rym art_popeye d_trzeci",
    "gabinet_noc": "plan_upadek reka_zaklad dlug_lata", "slonce": "d_mala auto_grypa", "ulica_dzien": "plan_taxi", "kuchnia": "zap_1 plan_ryz",
    "warsztat": "zap_2 plan_zasiew reka_warsztat reka_nazwa yo_stol", "zima": "reka_milion", "sypialnia": "reka_dzieci", "kregielnia": "dlug_laser dlug_kredyt",
    "stacja": "dlug_ropa", "limuzyna": "auto_yokoi auto_pasazer", "pociag": "auto_pociag auto_gra gb_sto", "sala": "auto_sharp d_zebranie",
    "ocean": "auto_morze usa_rejs art_kod", "salon_gier": "usa_test usa_zaklad d_moneta", "targi": "gb_szary vb_klapa", "premiera": "sl_slawa",
    "droga": "yo_droga", "muzeum_zewn": "mu_fabryka", "muzeum": "mu_monety mu_koniec", "tlum_lato": "d_miliony"}.items():
    for _u in _k.split():
        TLO[_u] = _t

# ---------- zdarzenia ----------
ZDARZENIA = {
    # prolog
    "zap_3": [*seria(0.12, 0.16, 6, "wylacznik", -3, -0.3, 0.3), (1.1, "uderzenie_dol", 5, 0)],
    "zap_1": [(0.0, "wrzenie", -2, 0, 0.6), *seria(0.05, 0.13, 3, "pokrywka_stuka", -4), (0.49, "wybuch_pokrywki", 5, 0), (0.83, "brzek_blachy", 0, 0.2)],
    "zap_2": [(0.0, "ramie_wysuw", 2, -0.4), (0.35, "pilka_skok", -2, 0.3), (0.9, "chwyt", 5, 0.1), (0.9, "uderzenie_lekkie", 2, 0)],
    "zap_5": [(0.0, "ubranie", 0, -0.1), (0.78, "swiatlo", -4, 0.2), (0.95, "uderzenie_dol", 4, 0)],
    "b_magazyn": [(0.0, "nitka", -4, -0.4), (0.34, "dzwignia", 3, 0.3), *seria(s("nearly", -0.1), 0.17, 7, "lampa", 0, 0.4, -0.4, -5), (s("brand", -0.1), "dzwignia", -1, 0.3),
                  (s("brand", 0.16), "dzwignia", 2, 0.3), (s("brand", 0.2), "prad", -2, 0), (s("dead", 0.08), "dzwignia", 2, 0.3), *seria(s("dead", 0.1), 0.05, 6, "wylacznik", -5, -0.4, 0.3, 5),
                  (s("dead", 0.36), "uderzenie_dol", 3, 0)],
    "b_rodzina": [(0.0, "szuranie_ciezkie", 0, 0.2, 0.95), (0.3, "kartka", -6, 0.2), (0.96, "stuk_ciezki", 0, 0.1), (s("them", -0.4), "szuranie_ciezkie", -1, -0.6, 1.3), (s("them", 0.96), "stuk_ciezki", 0, -0.2),
                  (s("sink", 0.02), "peka_plyta", 5, 0), (s("american", 0.05), "gwozdz", 2, 0.3), (s("american", 0.12), "skrzyp_szyldu", 1, 0.3), (s("american", 0.4), "blacha_stuk", 0, 0.3)],
    "usa_telefon": [(0.1, "ubranie", -3, 0), (s("son"), "polysk", -5, -0.2), (s("begs", 0.05), "ubranie", 0, 0), (s("begs", 0.3), "drewno_stuk", -5, 0.1), (s("new", 0.12), "ubranie", 0, 0), (s("new", 0.5), "kabel_napiety", 2, 0.3)],
    "art_malarz": [(0.0, "telefon", -3, -0.6, 1.3), (0.2, "swist_dlugi", 0, -0.4, 1.8), (s("staff", -0.02), "klap_drewna", 3, 0.1), *seria(s("whose"), 0.16, 5, "kartka", -4, 0.3, 0.4), (s("turned", 0.02), "peka_kosz", 5, 0.3),
                   *seria(s("turned", 0.14), 0.09, 9, "kartka", 0, 0.5, -0.4), (s("turned", 0.2), "papier_sypie", 0, 0)],
    "d_niesie": [(0.0, "nitka", -4, -0.4), *seria(0.2, 0.543, 11, "krok_dywan", -2, -0.05, 0.05), (s("sketches"), "kartka", -1, -0.2), (s("sketches", 0.65), "ubranie", -2, -0.2), *seria(s("look"), 0.54, 4, "kropla", 0, 0.1)],
    "d_pytanie": [(0.12, "krok_dywan", 0, -0.1), (0.55, "krok_dywan", 0, 0), (s("fate"), "swiatlo", -2, 0.3), (s("repairman's", 0.02), "ubranie", -4, 0.2), (po_kwestii(0.1), "gasnie_cicho", 0, 0.2), (po_kwestii(0.2), "szyld_zjazd", -1, 0),
                  (po_kwestii(0.62), "gong", 4, 0)],
    # akt 1
    "d_start": [(0.0, "nitka", -5, -0.4), (0.32, "kropla", -1, 0), (1.0, "kropla", -1, 0), (1.75, "metal_stuk", -2, 0.1), (s("playing", -0.25), "szyld_zjazd", -2, 0.2), *seria(s("kept", 0.05), 0.13, 5, "krok_drewno", 0, -0.2, 0.4),
                (s("kept", 0.74), "lap_karte", 3, 0.4), (s("kept", 0.95), "linijka", 0, 0.4)],
    "d_klej": [(0.0, "mieszadlo", 0, 0, 3.4), (s("unglued", -0.05), "odklejanie", 3, 0.2), (s("drew", -0.2), "ubranie", -3, 0), (s("drew", 0.1), "olowek_dlugi", 2, 0.1), (s("better", -0.6), "metal_stuk", -2, 0), (s("better", 0.24), "zamek_klik", 2, 0),
               (s("better", 0.5), "mieszadlo_gladko", -2, 0, 1.4), *seria(od_konca(1.13), 0.185, 5, "papier_szarp", 1, 0.1, -0.1)],
    "gang_bankrut": [(0.0, "odklejanie", -2, -0.2), (0.7, "odklejanie", -2, 0.2), (s("unglued"), "ksiega_peka", 4, 0), *seria(s("unglued", 0.12), 0.09, 7, "kartka", -1, -0.5, 0.5), (s("going", -0.02), "kalamarz", 4, 0.3),
                     (s("going", 0.08), "rozlewa", 1, 0.2, 1.2)],
    "d_mala": [(0.0, "nitka", -5, -0.4), *seria(0.12, 0.43, 6, "krok_zwir", 0, -0.4, 0), (s("biggest", 0.1), "zamek_klik", -3, 0), (s("biggest", 0.3), "oddala", -3, 0, 2.2), (s("small", 0.05), "male_ping", 3, 0.1), (s("small", 0.2), "ubranie", -4, 0)],
    "plan_taxi": [(0.0, "nitka", -6, -0.4), (0.0, "silnik_jedzie", -1, 0.1, 1.7), (s("ended", -0.02), "pisk_opon", 3, 0.2), (s("ended", 0.1), "nadwozie", 1, 0.1), (s("ended", 0.5), "klakson", 0, 0.4),
                  *seria(s("drivers", -0.14), 0.09, 5, "drzwi_auta", -1, -0.2, 0.6), *seria(s("drivers", 0.27), 0.09, 5, "siada_na_masce", 1, -0.2, 0.6)],
    "plan_ryz": [(0.0, "wrzenie", 0, -0.2, 3.5), *seria(0.1, 0.24, 13, "pokrywka_stuka", -7, -0.2, narasta=5), (0.5, "lyzka", 0, 0), (s("instant", 0.18), "lyzka", -2, 0), *seria(s("nobody", 0.15), 0.13, 4, "miska_szur", 0, 0.2, 0.6),
                 (s("seconds"), "wybuch_pokrywki", 6, -0.1), (s("seconds", 0.34), "brzek_blachy", 3, 0), *seria(s("seconds", 0.32), 0.07, 7, "plask", 0, 0.1, 0.6), (s("seconds", 0.72), "brzek_garnka", 4, -0.2)],
    "plan_upadek": [(0.95, "talia_na_stos", 0, 0.2), (s("quietly", 0.1), "ubranie", -6, 0), (s("bankruptcy", 0.42), "wylacznik_lampki", 1, 0)],
    "plan_zasiew": [(0.0, "zjazd_w_dol", 0, 0, 1.2), *seria(s("carry", -0.05), 0.37, 7, "papier_scierny", 0, 0.1), (s("payroll"), "kartka", -5, 0.4), (s("time", -0.12), "drewno_stuk", 0, 0), (s("time", 0.02), "srubka", 1, 0, 0.75),
                    (s("time", 0.98), "nozyce_drewno", 2, 0), (s("time", 1.45), "nozyce_drewno", 0, 0), (s("time", 1.92), "nozyce_drewno", 1, 0)],
    # akt 2
    "reka_dyplom": [*seria(s("hired", -0.5), 0.27, 5, "krok_drewno", -1, -0.8, -0.2), (s("new", -0.02), "teczka", 1, -0.1), (s("new", 0.4), "metal_stuk", -5, -0.1), (s("electrical", -0.02), "stempel", 5, 0.1),
                    *seria(s("electrical", 0.26), 0.21, 4, "krok_drewno", -1, 0, 0.7), (s("electrical", 0.72), "kubek", 1, 0.3)],
    "reka_warsztat": [*seria(0.05, 0.28, 3, "krok_drewno", -1, -0.7, -0.4), (0.82, "ubranie", -4, -0.3), *seria(1.85, 0.3, 4, "krok_drewno", -2, -0.4, 0), (s("machine", 0.3), "stolek", 0, 0), (s("built"), "nozyce_drewno", 0, 0),
                      (s("toy", -0.1), "ramie_wysuw", 4, 0), (s("toy", 0.45), "ramie_powrot", 1, 0)],
    "reka_chwyt": [(0.05, "ramie_wolno", 0, -0.4, 1.8), (s("snatched", -0.02), "chwyt", 5, 0.4), (s("from"), "ramie_powrot", 2, 0.3), (s("across", 0.15), "swist_dlugi", -3, 0, 0.8), (s("room", 0.12), "klap_drewna", 4, 0.4)],
    "reka_wezwanie": [(0.0, "ramie_wysuw", 2, -0.2), (0.52, "chwyt", 5, 0.1), (0.56, "ubranie", 0, 0.1), (s("saw", 0.4), "naprezenie", -1, 0), (s("bring", -0.05), "swist_reki", -2, 0.2), (s("office", -0.22), "swist_reki", -2, 0.2),
                      (s("office", -0.05), "sprezyna", 4, 0.1), (s("office", 0.15), "harmonijka", 1, 0.1)],
    "reka_drzwi": [*seria(0.1, 0.3, 3, "krok_dywan", 0), *seria(s("fully"), 0.3, 5, "drzwi_rosna", 0, 0, narasta=5), (s("chewed", -0.02), "drzwi_szczeka", 6, 0)],
    "reka_rozkaz": [*seria(0.3, 0.55, 3, "nozyce_drewno", -5, 0.2), (s("announced", 0.05), "nozyce_drewno", 1, 0.2), (s("sell", -0.27), "ramie_wysuw", 3, 0.2), (s("sell", 0.1), "chwyt", 3, -0.4), (s("sell", 0.14), "kartka_zrywa", 3, -0.4),
                    (s("sell", 0.62), "pinezka", 1, -0.4)],
    "reka_zaklad": [(0.05, "papier_szarp", -1, 0), (0.62, "kartka", 0, 0), (0.98, "kosz", 1, 0), (s("betting", 0.12), "drewno_stuk", 2, 0.1), (s("christmas"), "janczary", -2, 0.4), (s("repairman's", -0.2), "cien_rosnie", 1, 0.2, 1.1)],
    "reka_nazwa": [*seria(0.35, 0.36, 3, "szczypce", -2, 0), (s("balls", -0.02), "chwyt", 3, 0), (s("balls", 0.3), "drewno_stuk", 0, 0.1), (2.5, "pilka_toczy", 0, 0.2, 0.85), *seria(3.68, 0.22, 4, "pilka_skok", 1, 0.3, 0.5, -4),
                   (s("heroic", -0.05), "ramie_wolno", 2, 0, 1.0), (s("ultra", -0.1), "chwyt", 6, 0.3), (s("ultra", -0.1), "uderzenie_lekkie", 1, 0), (s("ultra", 0.08), "szyld_zjazd", 0, 0), (s("ultra", 0.6), "karton_stuk", 1, 0)],
    "reka_milion": [(0.0, "nitka", -6, -0.4), (0.0, "ramie_strzal", 4, 0.5), (1.2, "ramie_strzal", 3, 0.3), (2.2, "ramie_strzal", 3, 0.5), (3.2, "ramie_strzal", 2, 0.6), (0.5, "dzwonek_sklepu", -2, 0.1), (s("first"), "licznik", 1, 0, 0.75),
                    (s("seller"), "kasa", 4, 0), (s("seller", 0.33), "snieg_spada", 4, 0.1)],
    "reka_dzieci": [(0.05, "ramie_wolno", -5, 0, 0.3), (0.3, "szczypce", 1, 0.3), (0.36, "okulary", 0, 0.3), (0.5, "ramie_powrot", -3, 0), (s("playing"), "ramie_wysuw", -2, 0), (s("playing", 0.34), "szczypce", 0, 0.3), (s("playing", 0.44), "gazeta", 1, 0.2),
                    (s("arming", -0.42), "ramie_wysuw", -2, 0), (s("arming", -0.02), "chwyt", 2, 0.3), *seria(s("children"), 0.33, 3, "krok_dywan", 1, 0.3), (s("children", 0.05), "ramie_wysuw", 1, -0.3)],
    "reka_awans": [(0.0, "ubranie_dlugie", 0, -0.1), *seria(1.2, 0.27, 4, "krok_drewno", -2, -0.1, -0.3), (s("machines", 0.13), "metal_brzek", 0, -0.3), (s("machines", 0.2), "ubranie", 0, -0.3), *seria(s("new", -0.02), 0.2, 6, "krok_drewno", 0, -0.2, 0.8),
                   (s("inventing", -0.75), "ramie_wolno", -1, 0.7, 0.7), (s("inventing"), "chwyt", 3, 0.2), (s("inventing", 0.14), "metal_brzek", 1, 0.2), (s("inventing", 0.35), "ramie_powrot", 1, 0.5)],
    "reka_milosc": [(0.0, "prad_brzeczy", -4, 0, 3.5), (s("meter"), "zamek_klik", -1, 0), *seria(s("measured", 0.02), 0.32, 3, "podmuch", 1, 0.2), (s("their", -0.02), "dzwonek_milosci", 4, 0), (s("their", 0.3), "janczary", -6, 0)],
    "d_regal": [(0.42, "polka", 1, 0), (s("one", 0.1), "lampka", 1, -0.2), (s("warehouse"), "wspomnienie", 0, 0.3), (s("third", -0.02), "puk", 2, 0), (s("third", 0.42), "puk", 4, 0.3), (s("third", 0.68), "puk", 3, 0.3)],
    "reka_koniec": [(0.28, "papier_rozwija", 3, 0), (s("dangerous", 0.1), "skrzyp_maly", -2, 0), (s("had", -0.15), "pinezki", 0, 0.1), (s("plan"), "pinezka_wbita", 6, 0)],
    # akt 3
    "dlug_laser": [(0.0, "nitka", -5, -0.4), (0.0, "kula_toczy", 2, -0.3, 2.5), *seria(s("bowling", -0.03), 0.05, 6, "kregiel", 0, 0.2, 0.5), (s("bowling", 0.72), "stuk_ciezki", 0, 0.6), (s("laser", -0.1), "nitka", -2, 0), (s("ranges", -0.6), "mechanizm", 0, 0),
                   *seria(s("ranges"), 0.28, 3, "laser", 1, -0.3, 0.3), *seria(s("ranges", 0.14), 0.28, 3, "rzutka", 4, -0.2, 0.4)],
    "dlug_kredyt": [(0.5, "drewno_stuk", 0, -0.2), *seria(s("orders", -0.15), 0.085, 13, "kartka", -1, -0.5, 0.5), (s("borrowed", 0.02), "stempel", 4, 0.3), *seria(s("keep", 0.02), 0.248, 6, "stempel", 2, 0.3, 0.3, 3), (s("keep", 0.45), "syk", 0, 0.3, 1.2)],
    "dlug_ropa": [(0.0, "nitka", -5, -0.4), (0.45, "blacha_stuk", -2, 0.1), (s("hit", -0.02), "kropla_echo", 5, 0.1), (s("orders", -0.5), "poryw_wiatru", 1, -0.3, 2.6), *seria(s("one", -0.12), 0.12, 10, "plask_papieru", 1, -0.4, 0.5)],
    "dlug_suma": [(0.2, "ksiega_spada", 7, 0), (s("five", -0.08), "ksiega_otwarcie", 1, 0), *seria(s("five", 0.3), 0.09, 9, "maszyna_zero", 0, 0, 0.6), (s("one", -0.03), "peka_drewno", 7, 0), (s("one", 0.12), "drzazgi", 1, 0.2)],
    "dlug_lata": [(0.0, "szuranie_ciezkie", -3, -0.3, 5.3), *seria(0.25, 0.425, 12, "krok_ciezki", -3, -0.3, 0.2), *seria(s("six"), 0.416, 7, "kartka_zrywa", 0, 0.3), *seria(s("seven"), 0.1, 3, "maszyna_zero", 3, -0.2), (s("or", 0.05), "puk", 3, 0.5),
                  (s("or", 0.36), "puk", 4, 0.5), (s("or", 0.68), "puk", 4, 0.5)],
    "auto_grypa": [(s("day", -1.05), "kichniecie_wdech", 1, 0.2), (s("day", -0.1), "kichniecie", 6, 0.2), (s("day", 0.35), "ubranie", 1, 0.1), (s("chauffeur", 0.1), "osuwa_sie", 0, 0.3), *seria(s("called", -0.1), 0.25, 4, "zegarek", 2, -0.4)],
    "auto_yokoi": [(0.2, "ubranie", 1, 0.3), (s("drive", -0.1), "ubranie", -3, 0.3), (s("drive", 0.05), "silnik_start", 3, 0.2), (s("boss"), "fotel", 1, -0.4), (s("across", -0.1), "silnik_jedzie", 0, 0, 1.5), *seria(s("across", 0.2), 0.33, 4, "mija", -3, 0.6, 0.6)],
    "auto_pasazer": [(s("walk", -0.1), "klamka", 0, -0.3), (s("walk", 0.36), "zamek_auta", 6, -0.3), (s("started", -0.05), "swist_reki", -4, 0.3), (s("started", 0.2), "klamka", -4, -0.3)],
    "auto_pociag": [(0.0, "gazeta", -4, 0.3), (s("businessman"), "gazeta", 2, 0.3), (s("playing", -0.35), "ubranie", -4, 0.3), *seria(s("playing", 0.1), 0.24, 5, "klawisz", 2, 0.2), (s("pocket"), "polysk", 0, 0.4)],
    "auto_pomysl": [*seria(0.1, 0.32, 5, "skrob_metal", -2, 0), (s("game", -0.36), "peka_plastik", 4, 0), *seria(s("game", -0.25), 0.045, 9, "klawisz_pada", 0, -0.5, 0.5), (s("hide", -0.05), "ubranie", 0, 0), (s("hide", 0.25), "zamek_klik", 0, 0),
                    (s("his", -0.05), "swiatlo", 4, 0)],
    "auto_sharp": [*seria(0.0, 0.34, 5, "winietka", -1, -0.6, -0.2), (s("president"), "winietka", 3, -0.2), (s("president", 0.15), "stolek", 0, -0.2), *seria(s("head", -1.0), 0.34, 3, "winietka", -1, 0.7, 0.4), (s("head"), "winietka", 3, 0.3),
                   (s("head", 0.15), "stolek", 0, 0.3), (s("calculator", -0.4), "ubranie", -3, -0.1), (s("calculator", 0.12), "kladzie_plastik", 4, 0)],
    "d_zebranie": [*seria(0.1, 0.72, 6, "pudelko_szur", 1, -0.5, 0.5), (s("never", -0.3), "pomruk", -2, 0, 1.6), *seria(s("never", -0.08), 0.07, 5, "kartka_w_gore", 1, -0.4, 0.4), (s("sell", 0.08), "chwyt_dlonie", 4, 0.5)],
    "d_natychmiast": [(0.1, "ubranie", -3, 0), (s("right"), "stempel", 7, -0.1), (s("nobody", 0.05), "skrzyp_maly", 1, 0), (s("with", -0.02), "pieta", 2, 0.4), *seria(s("with", 0.22), 0.1, 11, "krok_drewno", -1, 0.4, 0.8, -8)],
    "auto_gra": [(0.0, "nitka", -5, -0.4), (s("game"), "gazeta", 2, -0.1), (s("game", 0.4), "gra_pika", -1, -0.1, 4.4), *seria(s("something"), 0.13, 4, "gazeta", 0, -0.4, 0.5), (s("something", 0.4), "gra_pika", 0, 0.4, 2.1), (s("newspapers", 0.02), "kasownik", 6, 0.4)],
    "d_miliony": [(0.42, "karton_stuk", 2, -0.1), (s("hundred", 0.15), "karton_szur", 1, -0.1), *seria(s("tens", -0.3), 0.07, 18, "krok_zwir", -5, -0.8, 0.8, 4), (s("tens"), "gra_pika", -2, 0, 2.0), (s("millions", -0.05), "tlum_radosc", 3, 0, 1.4),
                  (s("millions"), "karton_szur", 1, 0)],
    "d_zaufanie": [*seria(0.15, 0.545, 6, "krok_dywan", 0), (s("door", 0.05), "drzwi_skrzyp", 1, 0), (s("dark", -0.15), "swist_dlugi", 0, 0, 1.0), (s("dark", 0.3), "gasnie_cicho", 1, 0), (s("warehouse", 0.25), "uderzenie_dol", 2, 0)],
    "auto_splata": [(s("gone"), "stempel", 7, 0.1), (s("about", -0.05), "kartka_zrywa", 2, 0.4), *seria(s("about", 0.05), 0.11, 8, "kartka", -1, -0.6, 0.6), (s("yokoi", -0.3), "ksiazka_szur", 1, 0.5), (s("billions", -0.1), "drewno_prostuje", 2, 0),
                    *seria(s("billions"), 0.13, 6, "paczka_banknotow", 3, -0.4, 0.4)],
    "auto_dwa": [(0.42, "kladzie_plastik", 1, 0), (s("two", 0.1), "lampka", 2, 0), *seria(s("neither", 0.05), 0.33, 4, "krok_dywan", -2, 0, -0.2), (s("plan"), "gasnie_cicho", 1, 0.3)],
    "auto_morze": [(0.0, "skrzynie_jada", 0, 0, 0.6), (0.55, "skrzynie_stop", 3, -0.4), (s("warehouse"), "deska", 4, 0), (s("already", 0.1), "skrzynie_jada", 1, 0, 0.75), (s("already", 0.85), "skrzynie_stop", 4, 0.4), (s("america", -0.05), "syrena", 3, 0.3)],
    # akt 4
    "usa_test": [(s("radar", -0.25), "nitka", -3, -0.4), *seria(s("hit", -0.2), 0.125, 15, "moneta", 0, 0.1, 0.2), (s("seattle", -0.1), "neon", 2, 0), (s("seattle", 0.15), "monety_garsc", 1, 0.2)],
    "usa_zaklad": [(0.0, "nitka", -4, 0), (0.25, "pioro", 1, 0.1), (0.7, "pioro", 1, 0.1), (s("bet", -0.05), "skarbonka_szur", 2, 0, 0.8), (s("bet", 0.78), "monety_garsc", 2, -0.3), *seria(s("three", -0.02), 0.17, 3, "maszyna_zero", 3, 0), (s("machines", 0.1), "naprezenie", 1, 0)],
    "usa_rejs": [(0.15, "rosnie", -2, -0.2), *seria(s("four", -0.05), 0.3, 4, "kartka", 1, -0.6, 0.7), (s("four"), "mewa", 1, 0.3), *seria(s("then", 0.02), 0.14, 3, "jajko", 3, 0.2, 0.3), (s("players"), "piskleta", 3, 0.3), (s("players", 0.3), "neon_gasnie", 0, 0.6)],
    "d_magazyn": [(0.3, "ubranie", -5, 0), *seria(s("nearly"), 0.1, 7, "lampa", -2, 0.1, 0.4, -6), (s("no"), "poryw_wiatru", -3, 0.6, 1.0), *seria(s("buyers", -0.05), 0.075, 3, "wylacznik", -5, 0), (s("buyers", 0.18), "wylacznik", 3, 0),
                  (s("buyers", 0.25), "uderzenie_dol", 0, 0)],
    "d_wybor": [(0.05, "ubranie", 0, 0), (s("chance", 0.05), "ubranie", 0, 0), *seria(s("chance", 0.12), 0.12, 3, "kartka", 1, 0.3), (s("landed", 0.05), "stuk_miekki", 1, 0), *seria(s("shigeru", -0.95), 0.085, 13, "kartka", 0, 0.4, -0.3, 3),
                (s("shigeru", -0.6), "papier_sypie", 2, 0.2)],
    "d_moneta": [(0.0, "nitka", -5, -0.4), *seria(0.1, 0.21, 11, "drazek", 0, -0.2), (s("losing"), "przegrana", 4, -0.2), (s("always", -0.05), "ubranie", 0, -0.2), (s("reaches", 0.08), "ubranie", 2, -0.2), (s("more"), "monety_garsc", 5, 0.2)],
    "art_szkice": [(0.0, "olowek_dlugi", 1, 0), (s("idea", 0.2), "kartka", 1, 0), (s("after", 0.48), "kartka", 1, 0.1), (s("after", 1.05), "kartka", 1, 0.1), (s("drawings", 0.02), "papier_szarp", 0, 0.1), *seria(s("drawings", 0.28), 0.11, 4, "kroczek", 1, 0.1, 0.3),
                   (s("walk", -0.24), "hop", 1, 0.3), (s("walk", 0.12), "kroczek", 3, 0.4), *seria(s("walk", 0.22), 0.11, 8, "kroczek", 1, 0.4, 0.6), (s("themselves"), "hop", 2, 0.6), (s("themselves", 0.28), "plask_papieru", 5, 0.6)],
    "d_drzwi": [(0.25, "kartka", 1, 0), *seria(0.75, 0.5, 5, "krok_dywan", 0, 0), (s("walked", -0.25), "swist_dlugi", -2, 0, 0.7), *seria(s("towards", 0.02), 0.22, 3, "drzwi_rosna", 1, 0, narasta=-5), (s("knew", -0.05), "ubranie", -3, 0.2),
                (s("knew", 0.45), "klamka", 5, 0.2), (s("knew", 0.62), "drzwi_skrzyp", 1, 0.2)],
    "art_rym": [(0.42, "papier_na_biurko", 1, 0.2), (s("once", -0.1), "cien_rosnie", 1, -0.3, 1.1), (s("with"), "nozyce_drewno", 0, -0.3), (s("shouted"), "cien_kuli", 1, -0.3)],
    "art_popeye": [(0.05, "ubranie", -4, 0), (s("approved"), "stempel", 7, -0.1), (s("end", -0.5), "liny", 0, 0.1, 1.2), (s("couldn't", -0.12), "swist_reki", 0, -0.2), (s("couldn't"), "stempel_duzy", 8, 0), (s("couldn't", 0.44), "papier_szarp", 0, 0)],
    "art_goryl": [*seria(0.1, 0.24, 4, "olowek", 1, -0.1), (s("swapped", 0.3), "polysk", -3, 0.4), (s("carpenter", -0.2), "ubranie", -2, 0), (s("carpenter", 0.1), "drewno_stuk", 1, 0), (s("bully"), "balon", 2, 0), (s("gorilla", -0.42), "olowek", 2, 0),
                  (s("gorilla", -0.2), "olowek", 2, 0), *seria(s("gorilla", 0.18), 0.17, 7, "beben_piers", 3, 0), (s("gorilla", 0.92), "szklo_upada", 6, 0.4)],
    "art_guzik": [(0.3, "ubranie", -4, 0), (s("one", 0.02), "guzik_swieci", 2, 0), (s("turned", -0.02), "guzik", 6, 0), (s("jump"), "skok", 6, 0.1), (s("jump", 0.5), "ladowanie", 2, 0.1), (s("jump", 0.56), "stol_laduje", 4, 0), (s("jump", 0.61), "kubek", 3, -0.3),
                  (s("jump", 0.68), "drewno_stuk", 1, 0.5)],
    "art_kod": [(s("ikegami", -0.1), "liny", -1, 0.1, 0.8), (s("parts", -0.1), "wieko", 3, 0), (s("parts"), "polysk", 0, 0), (s("parts", 0.28), "drewno_stuk", 1, 0), (s("america", -0.1), "syrena", 1, 0.4)],
    "usa_srubki": [(0.0, "kolka", 1, -0.3, 0.9), *seria(0.5, 0.36, 6, "wkretak", -1, 0.4, -0.4), *seria(s("by"), 0.16, 9, "srubka_pada", 1, 0, 0.1), (s("president's", -0.45), "kolka", 1, 0.7, 0.9), (s("president's", 0.88), "srubka_pada", 2, 0.1)],
    "d_licznik": [(0.3, "gabka", 1, 0.1, 0.75), *seria(s("two", -0.02), 0.22, 3, "kreda_kreska", 2, 0.1), (s("two", 0.59), "kreda_peka", 7, 0.1), (s("two", 0.9), "kreda_pada", 2, 0.1), (s("no", 0.32), "krok_beton", 0, 0.2), (s("no", 0.57), "krok_beton", 0, 0.3),
                  (s("no", 0.1), "oddala", -3, 0, 1.4), (s("play"), "ubranie", 0, 0.2), (s("play", 0.05), "uderzenie_dol", -1, 0)],
    "usa_mario": [*seria(0.05, 0.24, 3, "wkretak", 1, -0.3), (0.78, "metal_brzek", 1, -0.3), (s("little", 0.02), "kubek", 1, 0), (s("hero", 0.02), "metal_stuk", 1, 0.1), *seria(s("hero", 0.55), 0.22, 3, "krok_beton", -2, 0.1, 0.3), (s("landlord"), "metal_stuk", -1, 0.3),
                  (s("mario"), "pasuje", 5, 0.3)],
    "usa_budzi": [(0.15, "skrzyp_dzwigni", -1, 0.3), (s("donkey", -0.3), "nitka", -2, -0.4), (s("donkey", 0.7), "skrzyp_dzwigni", 0, 0.3), (s("dead", -0.02), "dzwignia", 6, 0.3), *seria(s("dead", 0.03), 0.17, 8, "automat_budzi", 1, 0.4, -0.4, -2),
                  (s("woke", 0.05), "fala_kolorow", 2, 0), (s("woke", 0.45), "metal_stuk", -2, 0.2)],
    "usa_kolejka": [(0.0, "ciezarowka", 1, 0.5, 2.0), (2.3, "ciezarowka", 3, 0, 2.4), (s("american"), "skrzyp_szyldu", 2, 0.2), (s("american", 0.28), "gwozdz", 4, 0.2), (s("american", 0.5), "gwozdz", 4, 0.3), *seria(s("safe", -0.5), 0.13, 6, "krok_beton", 0, -0.7, -0.1),
                    (s("safe", 0.05), "tlum_radosc", 1, 0, 1.0)],
    "usa_bilans": [(0.05, "skrzyp_dzwigni", -3, 0.3), (s("filled", -0.04), "dzwignia", 4, 0.3), (s("filled", 0.02), "lampa", 3, 0), (s("painter", -0.05), "olowek", 0, -0.2), (s("repairman", -0.05), "kropla_echo", 0, 0.2), (od_konca(1.05), "wydech_hali", 0, 0)],
    "d_trzeci": [(0.38, "papier_na_biurko", 0, 0.1), *seria(s("rescues"), 0.1, 3, "lampka", 1, -0.1, 0.3), *seria(s("none", -0.2), 0.3, 4, "krok_dywan", 0, 0, -0.3), (s("none", 0.95), "drewno_stuk", 1, -0.4), (s("none", 1.9), "stuk_ciezki", 2, -0.1), (s("plans"), "polysk", -3, -0.4)],
    # akt 5
    "sl_slawa": [*[(x, "flesz", d, p) for x, d, p in ((0.03, 2, -0.5), (0.24, 0, 0.4), (0.52, 1, -0.2), (0.81, 0, 0.6), (1.1, 1, -0.6), (1.46, 0, 0.2), (1.9, 1, 0.5), (2.35, 0, -0.4), (2.9, 1, 0.3), (3.4, 0, -0.6), (4.1, 1, 0.5), (4.7, 0, -0.3))],
                 (0.0, "oklaski", -4, 0, 5.0), (s("most", -0.1), "szyld_zjazd", 0, 0), (s("world", -0.45), "oddala", -3, 0, 1.2)],
    "kz_kieszen": [*seria(0.1, 0.45, 3, "ubranie", 1, 0.1), (s("smaller"), "klepniecie", 2, 0.1), (s("smaller", 0.3), "klepniecie", 1, 0.1), (s("smaller", 0.35), "sprezyna_mala", 0, 0.1), (s("joystick", 0.02), "stolek", 1, 0.1), (s("joystick", 0.24), "sprezyna_mala", 3, 0.1),
                   (s("pocket"), "skok", 6, 0), (s("pocket", 0.46), "ladowanie", 3, 0.2)],
    "kz_krzyz": [(0.0, "swist_reki", -2, 0), (s("flattened"), "mlotek", 7, 0), (s("little"), "zamek_klik", 2, 0), (s("little", 0.05), "polysk", 0, 0), *seria(s("most", -0.15), 0.07, 6, "nitka", 0, -0.7, 0.7), *seria(s("still"), 0.08, 6, "lampka_gora", 2, -0.7, 0.7)],
    "gb_czesci": [(0.0, "szuflada", 2, 0.1), (s("cheap", 0.05), "swist_reki", -5, 0), (s("cheap", 0.6), "srubka_pada", 1, 0), *seria(s("overlooked", -0.32), 0.2, 4, "przeciera", 1, 0), (s("overlooked", 0.44), "polysk", 3, 0)],
    "gb_motto": [(0.0, "podlewanie", 1, 0, 1.8), (s("withered", -0.1), "rosnie", 3, 0), (s("withered", 0.45), "guzik_swieci", 2, 0)],
    "gb_szary": [(0.0, "nitka", 0, -0.3), (0.12, "nitka", 0, 0.3), (0.74, "drewno_stuk", 1, -0.3), (0.86, "drewno_stuk", 1, 0.3), (s("game", -0.25), "nitka", -4, -0.4), (s("grey"), "gra_szara", 1, -0.3), (s("rival"), "tecza", 4, 0.4), *seria(s("colour", 0.02), 0.075, 12, "krok_drewno", 0, -0.2, 0.6)],
    "gb_sto": [(0.0, "gra_pika", 0, -0.2, 6.0), (s("grey", 0.12), "gasnie_zabawka", 4, 0.5), (s("family", -0.12), "kladzie_plastik", 0, 0.5), (s("family", 0.45), "ubranie", 0, 0.3), (s("hundred", -0.95), "licznik", 0, 0.1, 0.9), (s("hundred", 0.2), "kasa", 4, 0.1)],
    "vb_klapa": [(0.0, "nitka", -6, -0.4), (s("red", 0.02), "kladzie_plastik", 0, 0), (s("red", 0.2), "kladzie_plastik", 0, 0.2), *seria(s("red", 0.3), 0.21, 8, "krok_drewno", -2, 0, 0.8, -5), (s("virtual", -0.2), "nitka", -3, 0), (s("flopped", 0.02), "gasnie_hala", 3, 0)],
    "yo_odejscie": [*seria(0.1, 0.61, 7, "krok_dywan", 0, 0, 0.25, 3), (s("flop", 0.52), "drzwi_cicho", 0, 0)],
    "yo_droga": [(s("october", 0.02), "lisc", -3, 0.1), (s("fifty", 0.02), "lisc", -4, 0)],
    "yo_stol": [(s("leave", 0.1), "drewno_cicho", -4, 0.1)],
    "mu_fabryka": [(0.0, "brama", 2, 0.1, 1.95), (0.0, "nitka", -6, -0.4), (s("turned", -0.1), "szyld_zjazd", 0, 0), *seria(s("museum", -0.42), 0.055, 24, "krok_beton", -2, -0.7, 0.7), (s("museum", -0.3), "tlum_radosc", 0, -0.2, 1.4), (s("museum", 0.12), "swist_reki", 0, 0.4),
                   (s("museum", 0.64), "chwyt_dlonie", 4, 0.5)],
    "mu_monety": [(0.0, "pilka_toczy", -1, 0, 4.6), *seria(s("coins", -0.02), 0.13, 5, "zeton", 2, -0.4, 0.5), *seria(s("rolling", -0.04), 0.24, 5, "ramie_strzal", 1, -0.4, 0.4), *seria(s("rolling", 0.21), 0.24, 5, "chwyt", 0, -0.4, 0.4),
                  *seria(s("folding", -0.7), 0.14, 12, "krok_drewno", 0, 0.1, 0.5), *seria(s("folding", 0.1), 0.26, 4, "pilka_skok", 1, 0.4, -0.2)],
    "mu_koniec": [(0.05, "ramie_wolno", -2, 0, 0.5), (s("plans", -0.38), "szyld_zjazd", 0, 0), (s("nobody", -0.28), "ramie_wysuw", 2, 0), (s("nobody", 0.02), "szczypce", 5, 0), *seria(s("still", -0.05), 0.15, 7, "wylacznik", 2, -0.5, 0.5, -4), (od_konca(1.0), "gasnie_cicho", 1, 0)],
}

# puenty gagów, na których muzyka robi krok w tył (−9 dB na 0,6 s); poza scenami poważnymi
PRZYSTANKI = {
    "b_rodzina": s("sink"), "art_malarz": s("turned"), "gang_bankrut": s("going"), "plan_ryz": s("seconds"), "reka_dyplom": s("electrical"), "reka_chwyt": s("room"), "reka_wezwanie": s("office", -0.05),
    "reka_drzwi": s("chewed"), "reka_milion": s("seller", 0.3), "reka_milosc": s("their"), "dlug_laser": s("ranges"), "dlug_suma": s("one"), "auto_grypa": s("day", -0.1), "auto_pasazer": s("walk", 0.3), "d_zebranie": s("sell"),
    "d_natychmiast": s("right"), "auto_gra": s("newspapers"), "auto_splata": s("gone"), "d_moneta": s("losing"), "art_szkice": s("themselves"), "art_popeye": s("couldn't"), "art_goryl": s("gorilla", 0.9), "art_guzik": s("jump"),
    "d_licznik": s("two", 0.55), "kz_kieszen": s("pocket"), "kz_krzyz": s("flattened"), "gb_sto": s("grey", 0.1)}

GAGOWE = {"skok", "sprezyna", "sprezyna_mala", "kichniecie", "male_ping", "przegrana", "balon", "hop", "gong", "dzwonek_milosci"}  # nie w scenach poważnych


# ---------- oś filmu ----------

def starty():
    out, t = {}, 0.0
    for u in dane.ujecia():
        out[u[2]] = t
        t += u[5]
    return out


def chwila(klucz, ch):
    """Chwila zdarzenia w sekundach od początku ujęcia."""
    if isinstance(ch, tuple):
        if ch[0] == "slowo":
            return L.sl(klucz, ch[1], ch[3]) + ch[2]
        return L.dlugosc(klucz) - ch[1] if ch[0] == "koniec" else L.koniec_kwestii(klucz) + ch[1]
    return float(ch)


def przystanki():
    st = starty()
    return [st[k] + chwila(k, ch) for k, ch in PRZYSTANKI.items()]


def cisze():
    """Celowe cisze z RETENCJA["cisza"]: muzyka milknie po ostatnim słowie, najpóźniej 2,5 s przed cięciem, i wraca na cięciu."""
    st = starty()
    return [(st[k] + max(L.koniec_kwestii(k) + 0.05, L.dlugosc(k) - 2.5), st[k] + L.dlugosc(k)) for k in dane.RETENCJA["cisza"]]


def kontrola(efekty=None):
    bledy = []
    for k in dane.KOLEJNOSC:
        if k not in TLO:
            bledy.append(f"{k}: brak tła miejsca")
        if not ZDARZENIA.get(k):
            bledy.append(f"{k}: brak zdarzeń")
        for z in ZDARZENIA.get(k, []):
            try:
                t = chwila(k, z[0])
            except KeyError as e:
                bledy.append(str(e.args[0]))
                continue
            if not -0.01 <= t <= L.dlugosc(k) + 0.02:
                bledy.append(f"{k}: {z[1]} w {t:.2f} s, a ujęcie trwa {L.dlugosc(k):.2f} s")
            if efekty is not None and z[1] not in efekty:
                bledy.append(f"{k}: nieznany efekt {z[1]}")
            if k in dane.POWAGA and z[1] in GAGOWE:
                bledy.append(f"{k}: scena poważna, a gra gag {z[1]}")
        if k in PRZYSTANKI:
            chwila(k, PRZYSTANKI[k])
            if k in dane.POWAGA:
                bledy.append(f"{k}: przystanek na gagu w scenie poważnej")
    bledy += [f"{k}: takiego ujęcia nie ma" for k in {*ZDARZENIA, *TLO, *PRZYSTANKI} - set(dane.KOLEJNOSC)]
    if efekty is not None:
        uzyte = {z[1] for v in ZDARZENIA.values() for z in v}
        bledy += [f"efekt {e} nigdzie nieużyty" for e in sorted(set(efekty) - uzyte)]
    st = starty()
    bl = [(st[k], n) for k, n in dane.MUZYKA] + [(st[dane.KOLEJNOSC[-1]] + L.dlugosc(dane.KOLEJNOSC[-1]), "")]
    bledy += [f"temat {n} gra {b - a:.0f} s pod rząd (najwyżej 90)" for (a, n), (b, _) in zip(bl, bl[1:]) if b - a > 90]
    return bledy


if __name__ == "__main__":
    import efekty_wg_rysunku as E
    b = kontrola(E.EFEKTY)
    print("\n".join(b) or f"Dźwięk: {len(dane.KOLEJNOSC)}/{len(dane.KOLEJNOSC)} ujęć, {sum(map(len, ZDARZENIA.values()))} zdarzeń, {len(E.EFEKTY)} efektów, {len(TLA)} teł, 0 błędów.")
    sys.exit(1 if b else 0)
