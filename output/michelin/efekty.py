"""Efekty filmu o Brasie: kod wyzwala prawdziwe nagrania z paczki (paczka.py) → dzwiek_en/efekty.wav.

ZD: ujęcie → zdarzenia (chwila, kategoria, dB, opcje). Chwila to sekunda ujęcia albo ("słowo", przesunięcie) — wtedy
idzie za nagraniem lektora — albo ("po", przesunięcie) od końca kwestii, albo ("koniec", −przesunięcie) od końca ujęcia.
Opcje: dl (najdłużej sekund), wyj (wyciszenie na końcu), nr (podejście), pan (−1…1), dolno (filtr dolnoprzepustowy Hz),
petla (dźwięk ciągły z tła), do (chwila końca dla pętli), ile/co/spad (seria: liczba, odstęp, zmiana dB na krok).
TLO: ujęcie → tła miejsca (kategoria, dB, od, do); wchodzą 0,3 s przed cięciem, razem z głosem (Podręcznik → Dźwięk, 11).
POWAGA (50–53): bez gagów, tylko dźwięki rzeczy z kadru.

  python3 -I efekty.py            → cały film
  python3 -I efekty.py --lista    → zdarzenia z czasem na osi filmu (do sprawdzenia bez dźwięku)
"""
import math
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "docs/filmy/michelin/ujecia"))

import dane  # noqa: E402
import lektor as L  # noqa: E402
import paczka as P  # noqa: E402

SR = P.SR
OUT = HERE / "dzwiek_en"
POD_LEKTOREM_DB = -9.0
EFEKTY_DB = 0.5

UJ = dane.ujecia()
START, _t = {}, 0.0
for _u in UJ:
    START[_u[2]] = (_t, _t + _u[5])
    _t += _u[5]
DLUGOSC = _t


def okna():
    out = []
    for u in UJ:
        if dane.kwestia(u[7]):
            s, d = dane.okno_kwestii(u[7], u[2] in dane.HAK)
            out.append((START[u[2]][0] + s, START[u[2]][0] + s + d))
    return out


def chwila(klucz, t):
    if isinstance(t, (int, float)):
        return float(t)
    if t[0] == "po":
        return L.po_kw(klucz, 0.0) + t[1]
    if t[0] == "koniec":
        return START[klucz][1] - START[klucz][0] + t[1]
    return L.sl(klucz, t[0], t[2] if len(t) > 2 else 1) + (t[1] if len(t) > 1 else 0.0)


def z(t, kat, db=0.0, **kw):
    return (t, kat, db, kw)


TLO = {
    "hak_gwiazdy": [("wrzenie", -6), ("para_ciagla", -14)],
    "hak_prosba": [("wrzenie", -8), ("para_ciagla", -16)],
    "hak_talerze": [("gwar_sali", 0, 0, ("inspectors", 0.02))],
    "hak_wolny": [("lato", 2), ("wiatr_zima", -8)],
    "hak_powrot": [("wrzenie", -8)],
    "hak_zaluzje": [("lato", -6, 0, ("keep", 0)), ("wrzenie", -4, ("keep", -0.4), None)],
    "hak_pytanie": [("tykanie", -8)],
    "list_bras": [("lato", 0), ("wiatr_zima", -8)],
    "h1_droga": [("swierszcze", -8), ("lato", -4), ("woz", -6, 0, ("anyone", 0.1))],
    "h1_auta": [("lato", -4)],
    "f_garaz": [("swierszcze", -8)],
    "f_dokad": [("tykanie", -8)],
    "h1_ksiazki": [("prasa", 0)],
    "h1_srodek": [("lato", -2)],
    "f_dom": [("lato", -4)],
    "h1_guma": [("wiatr_zima", -12)],
    "f_ta_sama": [("wiatr_zima", -2)],
    "f_jak": [("tykanie", -6)],
    "h1_warsztat": [("hala", -12)],
    "h1_szacunek": [("hala", -14)],
    "h2_reklamy": [("targ", 4)],
    "h2_cena": [("targ", 2, 0, ("threw", 0.1)), ("lato", -10)],
    "m_jeden": [("tykanie", -4)],
    "h2_inspektor": [("gwar_sali", -8)],
    "m_sedzia": [("klotnia", 4, 0, ("ad", 0.1)), ("tykanie", -6, ("ad", 0.2), None)],
    "list_wizyty": [("tykanie", -8)],
    "h2_gwiazdka": [("lato", -3)],
    "m_droga": [("wiatr_zima", -12)],
    "pay_jedna": [("lato", -4), ("auto1900_idle", -2)],
    "pay_dwie": [("lato", -4), ("auto1900_idle", -2)],
    "pay_trzy": [("lato", -4), ("auto1900_idle", -2)],
    "m_guma": [("wiatr_zima", -8)],
    "p_ktos": [("wiatr_zima", 0)],
    "list_ojciec": [("wrzenie", -12), ("lato", -6)],
    "list_salatka": [("wrzenie", -14)],
    "list_talerz": [("gwar_sali", -6, 0, ("reputation", 0))],
    "str_winni": [("tykanie", -10)],
    "str_para": [("gwar_sali", -4, 0, ("bite", 0))],
    "list_post": [("tykanie", -8)],
    "list_wolny": [("lato", -1)],
    "list_klienci": [("gwar_sali", -10)],
    "czek_zima": [("wiatr_zima", 1)],
    "wol_tak": [("tykanie", -8)],
    "wol_nikt": [("wiatr_zima", 1)],
    "wol_rok": [("wrzenie", 0), ("swierszcze", -6), ("lato", 0)],
    "wol_cykl": [("wiatr_zima", -14)],
    "pow_dyrektor": [("tykanie", -10)],
    "pow_dwie": [("wrzenie", -6)],
    "b_pozwolenie": [("tykanie", -2)],
    "pow_laska": [("wiatr_zima", -8)],
    "pow_watpliwosci": [("wiatr_zima", 2)],
    "pow_presja": [("syk", 0)],
    "pow_alzacja": [("strumien", 0), ("wiatr_zima", -4)],
    "z_komu": [("wiatr_zima", -14)],
    "str_sasiedzi": [("zraszacz", -3), ("lato", -4)],
    "str_wizytowka": [("gwar_sali", -14)],
    "str_duchy": [("wiatr_zima", -12)],
    "z_kto_placi": [("gwar_sali", -6, 0, ("paying", 0.4))],
    "kasa_rachunek": [("maszyna_biurowa", 0)],
    "kasa_strata": [("maszyna_biurowa", -8)],
    "kasa_relikt": [("tykanie", -8)],
    "kasa_zostaje": [("hala", -4), ("prasa", 4, ("printing", 0.25), None)],
    "kasa_po_co": [("wiatr_zima", 0)],
    "mia_placa": [("piknik", 2), ("flaga", -6)],
    "t_trzynascie": [("lato", -8)],
    "t_teksas": [("lato", -7), ("swierszcze", -10)],
    "t_kupuja": [("piknik", -2)],
    "t_1900": [("lato", -4), ("woz", -4)],
    "mia_uslugi": [("piknik", -2)],
    "t_towar": [("tykanie", -8)],
    "mia_glos": [("piknik", -8)],
    "pay_nalezy": [("tykanie", -6)],
    "pay_sprzedawca": [("tykanie", -6)],
    "kl_licznik": [("wiatr_zima", 0)],
    "kl_gotuje": [("wrzenie", 0), ("para_ciagla", -10)],
    "kl_spokoj": [("lato", 0)],
    "mia_gora": [("wiatr_zima", -2)],
    "pay_plateau": [("lato", 0), ("swierszcze", -8)],
    "pay_linijki": [("wiatr_zima", -12)],
    "pay_wskazowki": [("lato", -2), ("wiatr_zima", -8)],
    "pay_swiatla": [("hala", -12)],
    "pay_reklama": [("hala", -14)],
    "koda_auto": [("swierszcze", 2), ("auto_zwir", 6, 0, 2.5)],
    "uklon_opon": [("hala", -14)],
}

_KROK = dict(dl=0.28, wyj=0.08)
ZD = {
    "hak_gwiazdy": [z(0.25, "gwiazda", -7), z(0.8, "gwiazda", -8), z(("three", 0.05), "gwiazda", 0, nr=0), z(("restaurant", 0.0), "skrzyp_drewna", -9, dl=0.7), z(("restaurant", 0.5), "chochla", -4, dl=0.7)],
    "hak_prosba": [z(0.05, "nitka_pek", 0, dl=0.6), z(("asking", 0), "nitka_pek", 0, dl=0.6), z(("asking", 0.26), "nitka_pek", 1, dl=0.6), z(("tire", -0.1), "papier", -2, dl=0.8), z(("back", 0), "papier", 0, dl=0.5), z(("back", 0.2), "gwiazda", -9)],
    "hak_talerze": [z(0.3, "sztucce", -8, dl=0.8), z(1.2, "sztucce", -10, dl=0.8), z(("plates", 0), "talerz", -2, dl=0.6), z(("inspectors", 0), "tektura", 5, nr=1), z(("inspectors", 0.04), "gazeta", -4, dl=0.5)],
    "hak_wolny": [z(("out", 0), "papier", -8, dl=0.6), z(("out", 0.3), "wydech", -4, dl=1.2)],
    "hak_powrot": [z(("back", 0), "uderzenie", 0, dl=0.6), z(("back", 0.02), "gwiazda", 0), z(("two", 0.1), "uderzenie", 3, dl=0.7, dolno=2500), z(("two", 0.12), "gwiazda", -1), z(("two", 0.18), "metal_brzek", -5, dl=0.9), z(("want", 0.2), "nitka_brzdek", -9, dl=0.7)],
    "hak_zaluzje": [z(0.12, "zaluzja", -7, dl=0.9, pan=-0.5), z(("closing", 0), "zaluzja", -5, dl=0.9, pan=-0.3), z(("closing", 0.3), "zaluzja", -3, dl=0.9), z(("closing", 0.62), "zaluzja", -1, dl=0.9, pan=0.2), z(("closing", 0.98), "zaluzja", 2, dl=1.2, pan=0.4), z(("keep", 0.1), "chochla", -3, dl=0.5, ile=3, co=0.42)],
    "hak_pytanie": [z(0.05, "klucz", 0, dl=1.1), z(("say", 0), "lancuch", 1, dl=0.9), z(("tires", 0), "ciagniecie", -8, dl=0.5), z(("tires", 0.05), "papier", 0, dl=0.7), z(("po", 0.05), "szpulka", -10, dl=0.6), z(("po", 0.6), "tabliczka", -6)],
    "list_bras": [z(0.3, "dzwonek_krowy", -2, dl=0.9), z(2.3, "dzwonek_krowy", -5, dl=0.9), z(("Sébastien", 0), "tabliczka", -10), z(("plateau", 0.1), "krowa", -8, dl=1.4)],
    "h1_droga": [z(0.0, "kolo_skrzyp", 3, petla=1, do=("anyone", 0.05)), z(("once", 0), "tabliczka", -8)],
    "h1_auta": [z(0.0, "auto1900_idle", 2, petla=1, do=("cars", -0.4)), z(("Michelin", 0), "tabliczka", -10), z(("Michelin", 0.3), "tabliczka", -11), z(("cars", -0.55), "auto1900_kaszel", 0, dl=1.0), z(("cars", 0.35), "uderzenie", 0, dl=0.6)],
    "f_garaz": [z(0.4, "kury", -6, dl=0.9), z(("leaves", 0), "kury", -2, dl=1.0), z(("leaves", 1.2), "kury", -9, dl=0.7), z(("replacing", 0), "nitka_brzdek", 2, dl=1.2)],
    "f_dokad": [z(0.15, "tabliczka", 0), z(("somewhere", 0), "tabliczka", 0), z(("farther", 0), "tabliczka", 0), z(("better", 0), "strzala", 5)],
    "h1_ksiazki": [z(("thousand", 0), "ksiazka", -8, dl=0.4, ile=4, co=0.34), z(("twelve", 0.02), "ksiazka", -3, dl=0.3, ile=12, co=0.115, dolno=3500), z(("po", 0.02), "sprezyna", -3, nr=5, dl=1.0), z(("po", 0.05), "skrzyp_drewna", -4, dl=0.8)],
    "h1_srodek": [z(0.0, "kartka", -2, dl=0.9), z(("tire", 0), "tektura", 0, dl=0.35), z(("gas", 0), "tektura", 0, dl=0.35), z(("bed", 0), "tektura", 0, dl=0.35), z(("dinner", 0), "talerz", 0, dl=0.7)],
    "f_dom": [z(0.0, "auto1900_idle", 2, petla=1), z(0.55, "trabka_gumowa", -2, dl=0.5), z(("except", 0.1), "trabka_gumowa", -3, dl=0.5), z(("back", -0.1), "skrzyp_drewna", 2, dl=0.8)],
    "h1_guma": [z(0.0, "ciagniecie", 4, petla=1, do=("mile", 0.4)), z(("mile", 0.4), "ciagniecie", 0, petla=1, do=("little", 0)), z(("little", 0), "ciagniecie", -4, petla=1, do=("rubber", 0)), z(("rubber", 0.05), "ding", 0)],
    "f_ta_sama": [z(0.0, "lodowka", -2, dl=0.6), z(("book", 0), "skrzyp_drewna", 0, dl=1.6), z(("century", 0), "guma", -4, dl=0.7), z(("century", 0.5), "papier", -3, dl=1.0), z(("later", 0), "skrzyp_drewna", -2, dl=0.8)],
    "f_jak": [z(0.1, "kroki_drewno", -6, ile=9, co=0.46, **_KROK), z(("power", 0), "talerz", -3, dl=0.6), z(("chef", 0), "kartka", 3, dl=0.8), z(("chef", 0.35), "krzeslo", -5, dl=0.6)],
    "h1_warsztat": [z(0.12, "mlotek", 0, dl=0.4, ile=8, co=0.72, nr=8), z(("workbench", 0.05), "skrzyp_drewna", -2, dl=0.6), z(("workbench", 0.38), "narzedzia", 0, dl=0.7), z(("workbench", 0.46), "narzedzia", -2, dl=0.7), z(("workbench", 0.55), "narzedzia", 1, dl=0.8), z(("workbench", 0.68), "metal_brzek", -3, dl=0.8), z(("workbench", 0.95), "wydech", 0, dl=1.0)],
    "h1_szacunek": [z(0.0, "dmuchniecie", 0, dl=0.8), z(("respect", 0), "olowek", 14, petla=1, do=("respect", 0.9)), z(("pay", 0.78), "tabliczka", 2), z(("pay", 0.96), "tabliczka", -5), z(("pay", 1.08), "tabliczka", -10)],
    "h2_reklamy": [z(("advertisers", 0), "gwizdek_suwak", -9, dl=0.8)],
    "h2_cena": [z(("seven", 0), "mlotek", 2, dl=0.4, nr=9), z(("seven", 0.42), "mlotek", 0, dl=0.4, nr=10), z(("threw", 0.05), "tektura", 0, dl=0.4, ile=4, co=0.36), z(("threw", 0.15), "targ", 12, petla=1, do=("po", 0.1), dolno=1100, wyj=1.4), z(("po", 0.05), "gwizdek_suwak", -6, dl=0.9)],
    "m_jeden": [z(("customer", 0.05), "ding", 2), z(("driver", 0), "papier", -4, dl=0.8), z(("holding", 0), "kartka", -8, dl=0.7)],
    "h2_inspektor": [z(0.2, "sztucce", -4, dl=0.8), z(1.3, "sztucce", -6, dl=0.8), z(("secret", 0), "papier_rozdarcie", 0, dl=0.4), z(("secret", 0.22), "papier_rozdarcie", -2, dl=0.4), z(("pay", 0), "ciagniecie", -9, dl=0.4), z(("pay", 0.5), "monety", 0, dl=0.7), z(("pay", 0.95), "monety", 0, dl=0.7), z(("pay", 1.4), "monety", 0, dl=0.9)],
    "m_sedzia": [z(("ad", 0), "papier_zgniot", 0, dl=0.9), z(("ad", 0.8), "tabliczka", -3), z(("po", 0.1), "sztucce", -4, dl=0.6)],
    "list_wizyty": [z(0.4, "sztucce", -9, dl=0.7), z(1.5, "sztucce", -10, dl=0.7), z(("year", 0), "pstryk", 1, dl=0.35), z(("when", 0), "pstryk", 2, dl=0.35), z(("when", 0.15), "skrzyp_drewna", -2, dl=0.9)],
    "h2_gwiazdka": [z(("star", 0), "tabliczka", 3), z(("star", 0.02), "gwiazda", -4), z(("forty-six", 0.1), "tabliczka", -7, ile=16, co=0.14), z(("forty-six", 0.17), "gwiazda", -9, dl=0.6, ile=7, co=0.31)],
    "m_droga": [z(0.0, "szpulka", -3, dl=1.0), z(("three", 0), "tabliczka", 0), z(("three", 0.1), "szpulka", -4, dl=1.4), z(("three", 0.6), "tabliczka", 0), z(("drive", 0), "nitka_brzdek", 3, dl=1.0)],
    "pay_jedna": [z(("star", 0), "strzala", 4), z(("stop", 0), "hamulec", -4, dl=0.9)],
    "pay_dwie": [z(0.12, "strzala", 4), z(("detour", 0.02), "sprezyna", 0, nr=0, dl=1.0)],
    "pay_trzy": [z(0.1, "strzala", 4), z(("special", 0), "rulon", 0, dl=1.2), z(("journey", 0.1), "kartka", -3, dl=0.7, ile=3, co=0.17)],
    "m_guma": [z(0.0, "ciagniecie", 6, petla=1, do=("longer", 0)), z(("longer", 0), "ciagniecie", 0, petla=1, do=("behind", 0.2)), z(("behind", 0.35), "sztucce", -6, dl=0.5), z(("koniec", -1.1), "kurtyna", 2, dl=1.1)],
    "p_ktos": [z(0.0, "auto_idle", 6, petla=1, do=1.6, wyj=0.5), z(("journey", 0.0), "burczenie", -5, nr=2, dl=0.6, pan=-0.6), z(("journey", 0.3), "burczenie", -5, nr=1, dl=0.7, pan=-0.2), z(("journey", 0.62), "burczenie", -3, nr=0, dl=0.9, pan=0.3)],
    "list_ojciec": [z(0.1, "gwiazda", -4), z(0.45, "gwiazda", -6), z(("father", 0), "gwiazda", 0), z(("father", 0.05), "metal_brzek", -7, dl=0.9), z(("pressure", 0.02), "skrzyp_drewna", 3, dl=1.0), z(("pressure", 0.1), "ksiazka", -4, dl=0.6, dolno=1500)],
    "list_salatka": [z(0.5, "tabliczka", -12), z(("sixty", 0.05), "tabliczka", -9, ile=11, co=0.13), z(("changes", 0.05), "kichniecie", 1), z(("changes", 0.3), "papier", -4, dl=0.9)],
    "list_talerz": [z(0.1, "skrzyp_drewna", -2, dl=1.0), z(("plate", 0), "skrzyp_drewna", 1, dl=1.4), z(("cost", 0), "skrzyp_drewna", -3, dl=0.9), z(("reputation", 0.05), "skrzyp_drewna", 2, dl=0.8), z(("po", -0.15), "wdech_sali", -2, dl=1.2)],
    "str_winni": [z(0.0, "pstryk_duzy", 2, dl=0.4), z(("dining", 0), "wdech", -4, dl=0.6, nr=1), z(("everybody", 0), "wdech", -4, dl=0.6, nr=3), z(("everybody", 0.45), "wdech", -4, dl=0.6, nr=4), z(("guilty", 0.02), "pies", -2, dl=0.9)],
    "str_para": [z(0.5, "sztucce", -10, dl=0.6), z(("couple", 0), "szept", 8, petla=1, do=("bite", -0.02)), z(("bite", 0.05), "krzeslo", -9, dl=0.4)],
    "list_post": [z(0.05, "papier", 0, dl=1.0), z(("2017", 0), "tabliczka", -8), z(("asked", -0.2), "papier_rozdarcie", 4, nr=2, dl=0.9), z(("leave", 0), "magnes", 0, dl=0.4)],
    "list_wolny": [z(0.1, "nitka_brzdek", -8, dl=0.8), z(("famous", 0.25), "metal_brzek", -4, dl=0.9), z(("free", 0), "skrzydla", 0, dl=1.2)],
    "list_klienci": [z(0.3, "stempel", 2, dl=0.4), z(("restaurateurs", 0), "papier", 0, dl=0.8), z(("customers", 0.12), "odchrzakniecie", -4, nr=0), z(("customers", 0.3), "odchrzakniecie", -5, nr=1), z(("customers", 0.52), "odchrzakniecie", -4, nr=2, dl=1.0)],
    "czek_zima": [z(0.05, "snieg", -2, dl=0.45, ile=6, co=0.5), z(("still", -0.3), "skrzynka", 0, dl=1.0), z(("answer", 0.05), "gwizdek_suwak", -3, dl=1.2), z(("answer", 0.1), "ciagniecie", -6, dl=0.9)],
    "wol_tak": [z(0.1, "nozyczki", 2, dl=0.5, ile=3, co=0.55), z(("gave", 0), "nozyczki", 5, nr=0, dl=0.6), z(("left", 0), "papier", -2, dl=0.7), z(("po", 0.12), "tektura", 1, dl=0.4)],
    "wol_nikt": [z(0.05, "snieg", -2, dl=0.45, ile=5, co=0.55), z(("stayed", 0.05), "dzwonek_krowy", 0, dl=0.8), z(("stayed", 0.6), "dzwonek_krowy", -2, dl=0.8)],
    "wol_rok": [z(0.2, "chochla", -7, dl=0.5, ile=2, co=0.5), z(("year", 0.5), "chochla", -8, dl=0.5), z(("wondering", 0), "chochla", -9, dl=0.5, ile=2, co=0.55)],
    "wol_cykl": [z(("guide", 0), "ciagniecie", -6, dl=0.5), z(("guide", 0.5), "ksiazka", 1, dl=0.5, dolno=3000), z(("every", 0), "skrzyp_drewna", -8, dl=0.6), z(("po", 0.02), "pstryk", 4, dl=0.4), z(("po", 1.0), "prasa", 0, petla=1, dolno=600)],
    "pow_dyrektor": [z(0.0, "srubokret", 0, dl=1.6), z(("new", 0), "metal_brzek", 0, dl=0.9), z(("new", 0.4), "tabliczka", 2), z(("changed", 0), "klamka", 5, nr=0), z(("changed", 0.35), "drzwi_skrzyp", -8, dl=0.7)],
    "pow_dwie": [z(("back", 0), "uderzenie", 1, dl=0.5), z(("back", 0.02), "gwiazda", 0), z(("back", 0.26), "gwiazda", -2), z(("two", 0.02), "chlust", 0, dl=0.9), z(("surprised", 0), "kran", 4, nr=1, dl=1.0)],
    "b_pozwolenie": [z(0.1, "kartka", -4, dl=0.7), z(("four", 0), "kartka", 0, dl=0.8), z(("permission", 0), "kartka", -4, dl=0.7), z(("leave", 0), "kartka", -5, dl=0.7), z(("one", 0), "papier", -2, dl=0.8), z(("po", 0.35), "kartka", 0, dl=1.0)],
    "pow_laska": [z(0.0, "klucz", 0, dl=1.3), z(("next", 0), "lancuch", 0, dl=1.0), z(("undo", 0), "klamka", 4, nr=1, dl=0.7)],
    "pow_watpliwosci": [],
    "pow_presja": [z(("choice", 0), "grzechot_metalu", 0, petla=1, do=("pressure", 0)), z(("pressure", 0), "grzechot_metalu", 7, petla=1)],
    "pow_alzacja": [z(("lost", 0), "nitka_brzdek", -8, dl=1.0)],
    "z_komu": [z(0.1, "kroki_drewno", -5, ile=4, co=0.45, **_KROK), z(("argue", 0.1), "tektura", -6, dl=0.4), z(("anyone", 0), "tektura", -5, dl=0.4), z(("inspector", 0), "recznik", 1, dl=0.9), z(("inspector", 0.4), "ksiazka", -8, dl=0.5, dolno=1200)],
    "str_sasiedzi": [z(0.1, "kroki_drewno", -12, ile=4, co=0.48, dolno=1500, **_KROK), z(("neighbors", 0), "tektura", 0, dl=0.4), z(("neighbors", 0.35), "tektura", 1, dl=0.4), z(("knew", 0), "tektura", 5, nr=1, dl=0.5)],
    "str_wizytowka": [z(0.0, "ciagniecie", -10, dl=0.7), z(("card", 0), "kartka", -3, dl=0.6), z(("ghosts", 0), "kartka", -8, dl=0.6), z(("ghosts", 0.25), "talerz_brzek", -4)],
    "str_duchy": [z(0.1, "dmuchniecie", 0, dl=0.8), z(("gone", -0.15), "zapalka", 3, dl=0.9), z(("leave", 0), "recznik", -2, dl=0.9)],
    "z_kto_placi": [z(0.1, "kroki_drewno", -6, ile=4, co=0.45, **_KROK), z(("say", 0), "krzeslo", -3, dl=0.7, nr=1), z(("paying", 0), "krzeslo", -3, dl=0.6, nr=2), z(("paying", 0.45), "krzeslo", -3, dl=0.6, nr=3), z(("dinners", 0), "krzeslo", -1, dl=0.7, nr=4), z(("po", 0.15), "kurtyna", -2, dl=1.0), z(("po", 0.2), "kasa", 3, dl=1.1)],
    "kasa_rachunek": [z(0.2, "papier", -2, dl=1.4), z(("company", 0), "papier", -3, dl=0.8), z(("quite", 0), "papier_zgniot", 0, dl=1.3)],
    "kasa_strata": [z(0.2, "gwizdek_suwak", -9, dl=1.6), z(("fifteen", 0), "trzask_drewna", 3, dl=0.8), z(("fifteen", 0.02), "uderzenie", 0, dl=0.5), z(("2011", 0), "trzask_drewna", 4, dl=0.9), z(("2011", 0.02), "uderzenie", 3, dl=0.8, dolno=2000)],
    "kasa_relikt": [z(0.5, "szklo", -1, dl=0.6, nr=0), z(("company", 0), "tabliczka", 0), z(("company", 0.35), "tabliczka", 0), z(("relic", 0.05), "szklo", 0, dl=0.25, ile=3, co=0.24, nr=1)],
    "kasa_zostaje": [z(("company", 0), "guma", -6, dl=1.0), z(("printing", 0), "rozruch", 3, dl=1.6), z(("printing", 0), "pstryk_duzy", 2, dl=0.4)],
    "kasa_po_co": [z(0.02, "flesz", 3), z(("marketing", 0), "papier", -4, dl=1.0), z(("someone", 0), "papier", -1, dl=0.8), z(("tab", 0), "kolka", 0, dl=0.8)],
    "mia_placa": [z(0.0, "kroki_drewno", -9, ile=5, co=0.42, **_KROK), z(("pay", 0), "metal_brzek", -2, dl=0.9), z(("pay", 0.25), "skrzyp_drewna", 0, dl=0.9), z(("guide", 0.1), "oklaski", -6, dl=1.8, wyj=0.8)],
    "t_trzynascie": [z(0.1, "tabliczka", -1, ile=2, co=0.4), z(("America", 0), "tabliczka", -2, ile=10, co=0.15), z(("deal", 0), "kartka", -8, dl=0.4, ile=4, co=0.12), z(("that", 0.05), "ksiazka", -2, dl=0.4, dolno=900)],
    "t_teksas": [z(0.1, "kroki_drewno", -8, ile=3, co=0.45, **_KROK), z(("five", 0), "monety", 3, dl=0.9), z(("five", 0), "ksiazka", -4, dl=0.4), z(("two", 0), "monety", 2, dl=0.8, ile=4, co=0.42), z(("two", 0), "ksiazka", -5, dl=0.4, ile=4, co=0.42), z(("dollars", 0.02), "ding", 3), z(("dollars", 0.3), "drukarka", 2)],
    "t_kupuja": [z(0.1, "wieko", 0, dl=0.6), z(("inspectors", 0), "recznik", 0, dl=0.8), z(("tourists", 0), "flesz", -2, dl=0.4, ile=4, co=0.31)],
    "t_1900": [z(0.0, "kolo_skrzyp", 3, petla=1), z(("again", 0), "ksiazka", -3, dl=0.5), z(("pays", 0), "ksiazka", -3, dl=0.5), z(("go", 0), "klakson1900", 0, dl=0.8), z(("go", 0.15), "ahooga", 0, dl=1.3, pan=0.5), z(("go", 0.4), "trabka_gumowa", -2, dl=0.5, pan=-0.5), z(("go", 0.75), "klakson1900", -1, dl=0.8, pan=0.2)],
    "mia_uslugi": [z(0.3, "tektura", -8, dl=0.3), z(("user", -0.35), "gwizdek", -4, dl=0.6), z(("user", 0.2), "kroki_drewno", -4, ile=3, co=0.3, **_KROK), z(("industry", 0), "chochla", 0, dl=0.6)],
    "t_towar": [z(("customer", 0), "tabliczka", -1), z(("customer", 0.4), "kartka", -8, dl=0.5), z(("pinned", 0), "strzala", 5), z(("po", 0.0), "chochla", -2, dl=0.5, ile=3, co=0.36)],
    "mia_glos": [z(0.0, "papier", -1, dl=1.0), z(("bill", 0), "kartka", -3, dl=0.6), z(("merchandise", 0), "chochla", 0, dl=0.5), z(("vote", 0), "chochla", 1, dl=0.4, ile=2, co=0.25), z(("po", 0.3), "kurtyna", 0, dl=1.0), z(("po", 0.45), "chochla", 2, dl=0.9)],
    "pay_nalezy": [z(0.1, "papier", -2, dl=0.9), z(("director", 0), "tabliczka", -10), z(("back", 0), "papier", -2, dl=0.7), z(("belong", 0.05), "sprezyna", -3, nr=0, dl=0.8)],
    "pay_sprzedawca": [z(0.1, "kroki_drewno", -3, ile=2, co=0.45, **_KROK), z(("started", 0), "skrzyp_drewna", -6, dl=0.8), z(("salesman", 0), "ciagniecie", -10, dl=0.4), z(("po", 0.12), "tabliczka", 3)],
    "kl_licznik": [z(0.0, "miotla", 4, petla=1), z(("three", 0), "tektura", 0, dl=0.4), z(("none", 0), "tektura", 0, dl=0.4), z(("two", 0), "tektura", 0, dl=0.4), z(("one", 0), "tektura", 2, dl=0.4)],
    "kl_gotuje": [z(0.2, "chochla", -4, dl=0.5, ile=3, co=0.45), z(("cooking", 0), "talerz", -4, dl=0.7), z(("door", 0), "talerz_brzek", 0)],
    "kl_spokoj": [z(("worries", 0), "tabliczka", -8), z(("guide's", 0), "kosz", -3, dl=0.7)],
    "mia_gora": [z(0.0, "papier_zgniot", 3, dl=2.6, nr=1), z(("resign", 0), "tektura", -3, dl=0.4), z(("mountain", 0), "strzala", 3), z(("map", 0), "wydech", 0, nr=1, dl=1.3), z(("map", 0.25), "uderzenie", -7, dl=0.4), z(("po", 0.15), "strzala", -10, dolno=2200), z(("po", 0.5), "strzala", -16, dolno=1400)],
    "pay_plateau": [z(0.1, "drzwi_auta", -3, nr=1), z(1.5, "drzwi_auta", -1, nr=0), z(("plateau", 0.5), "dzwonek_krowy", -4, dl=0.8), z(("accident", 0.1), "dzwonek_krowy", -1, dl=0.9)],
    "pay_linijki": [z(0.1, "kartka", -4, dl=0.8), z(("stop", 0), "nakrecana", -4, dl=1.4, nr=0), z(("detour", 0), "nakrecana", -3, dl=1.2, nr=1), z(("special", 0), "nakrecana", -1, dl=1.6, nr=2)],
    "pay_wskazowki": [z(0.2, "nitka_brzdek", -10, dl=0.7), z(("driving", 0), "skrzyp_drewna", 1, dl=0.9), z(("po", 0.3), "skrzyp_drewna", -3, dl=0.8)],
    "pay_swiatla": [z(("tire", 0), "pstryk_duzy", 0, dl=0.4, nr=2), z(("hiding", 0), "pstryk_duzy", 1, dl=0.4, nr=2), z(("sight", 0), "pstryk_duzy", 2, dl=0.4, nr=2), z(("every", 0), "pstryk_duzy", 3, dl=0.4, nr=2), z(("scene", 0), "pstryk_duzy", 5, dl=0.5, nr=2)],
    "pay_reklama": [z(0.0, "szpulka", -8, dl=1.0), z(("best", 0), "pstryk_duzy", 4, dl=0.5, nr=2)],
    "koda_auto": [z(2.3, "hamulec", -10, dl=0.5), z(4.8, "dzwonek_sklep", 2, dl=1.4)],
    "uklon_opon": [z(0.0, "ciagniecie", 6, petla=1, do=2.4, dolno=900, wyj=0.5), z(1.75, "ksiazka", -8, dl=0.3, ile=4, co=0.27, dolno=900), z(3.05, "skrzyp_drewna", 1, dl=1.0), z(3.5, "oklaski", 2, dl=6.3, wyj=2.2, nr=1), z(("koniec", -2.6), "kurtyna", -4, dl=1.4)],
}


def _dolno(x, hz):
    """Dolnoprzepustowy filtr okienkowy (dźwięk zza ściany albo z dołu)."""
    n = 2 * int(SR / hz) + 1
    w = np.hanning(n + 2)[1:-1].astype(np.float32)
    return np.convolve(x, w / w.sum(), mode="same").astype(np.float32)


def _dodaj(buf, x, t, db=0.0, pan=0.0):
    i = int(round(t * SR))
    a, b = max(0, -i), min(len(x), len(buf) - i)
    if b <= a:
        return
    g, ang = 10 ** (db / 20) * math.sqrt(2), (pan + 1) * math.pi / 4
    buf[i + a:i + b, 0] += x[a:b] * (g * math.cos(ang))
    buf[i + a:i + b, 1] += x[a:b] * (g * math.sin(ang))


def _obwiednia(x, wej, wyj):
    x = x.copy()
    n, m = min(len(x) // 2, int(wej * SR)), min(len(x) // 2, int(wyj * SR))
    if n:
        x[:n] *= np.linspace(0, 1, n, dtype=np.float32)
    if m:
        x[len(x) - m:] *= np.linspace(1, 0, m, dtype=np.float32)
    return x


def zdarzenia():
    """(chwila na osi filmu, ujęcie, kategoria, dB, opcje) — rozwinięte serie, po kolei."""
    out = []
    for u in UJ:
        klucz = u[2]
        for t, kat, db, kw in ZD.get(klucz, ()):
            t0 = chwila(klucz, t)
            for i in range(kw.get("ile", 1)):
                out.append((START[klucz][0] + t0 + i * kw.get("co", 0), klucz, kat, db + i * kw.get("spad", 0), kw, i))
    return sorted(out, key=lambda e: e[0])


def miksuj():
    n = int(math.ceil(DLUGOSC * SR))
    buf, tla, uzyte = np.zeros((n, 2), np.float32), np.zeros((n, 2), np.float32), set()
    for k, u in enumerate(UJ):  # tła miejsc: przez cięcie, bez cyfrowej ciszy
        klucz, (a, b) = u[2], START[u[2]]
        for j, wpis in enumerate(TLO.get(klucz, ())):
            kat, db, od, do = (*wpis, 0, None)[:4] if len(wpis) == 2 else wpis
            s = a + (chwila(klucz, od) if od else -0.3)
            e = a + chwila(klucz, do) if do is not None else b + 0.25
            x, plik = P.tlo(kat, e - s, f"{kat}{k}", nr=0)
            uzyte.add(plik)
            _dodaj(tla, _obwiednia(x, 0.3, 0.12 if do is not None else 0.45), s, db)
    for t, klucz, kat, db, kw, i in zdarzenia():
        if kw.get("petla"):
            e = START[klucz][0] + chwila(klucz, kw["do"]) if "do" in kw else START[klucz][1] + 0.1
            x, plik = P.tlo(kat, max(0.1, e - t), f"{klucz}{kat}")
            x = _obwiednia(x, 0.05, kw.get("wyj", 0.12))
        else:
            nr = kw.get("nr")
            x, atak, plik = P.podejscie(kat, f"{klucz}{kat}{t:.2f}{i}", nr)
            t -= atak
            if "dl" in kw and len(x) > kw["dl"] * SR:
                x = _obwiednia(x[:int(kw["dl"] * SR)], 0, kw.get("wyj", min(0.25, kw["dl"] * 0.4)))
        uzyte.add(plik)
        if "dolno" in kw:
            x = _dolno(x, kw["dolno"])
        _dodaj(buf, x, t, db, kw.get("pan", 0.0))
    g = L.sciszanie(okna(), n, SR, POD_LEKTOREM_DB)
    mix = (buf + tla) * g[:, None] * 10 ** (EFEKTY_DB / 20)
    return mix, uzyte


def zapisz(x, p):
    p.parent.mkdir(parents=True, exist_ok=True)
    x = np.tanh(x * 1.0 / 0.92) * 0.92  # miękki ogranicznik szczytów
    with wave.open(str(p), "wb") as w:
        w.setnchannels(2), w.setsampwidth(2), w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())


if __name__ == "__main__":
    braki = [k for u in UJ for k in [u[2]] if k not in ZD or k not in TLO]
    zle = sorted({kat for v in ZD.values() for _t, kat, _d, _k in v} | {w[0] for v in TLO.values() for w in v} - set(P.KAT))
    zle = [k for k in zle if k not in P.KAT]
    if braki or zle:
        raise SystemExit(f"ujęcia bez dźwięku: {braki}; kategorie spoza spisu: {zle}")
    if "--lista" in sys.argv:
        for t, klucz, kat, db, kw, _i in zdarzenia():
            print(f"{int(t // 60)}:{t % 60:05.2f}  {klucz:16} {kat:16} {db:+.0f} dB")
        sys.exit()
    mix, uzyte = miksuj()
    zapisz(mix, OUT / "efekty.wav")
    spis = {e["plik"] for e in P.SPIS["efekty"]}
    print(f"efekty.wav: {len(mix) / SR:.1f} s, {len(zdarzenia())} zdarzeń, {len(uzyte)} nagrań (wszystkie w spisie: {uzyte <= spis}), "
          f"RMS {10 * np.log10(float((mix ** 2).mean()) + 1e-12):.1f} dB, szczyt {20 * np.log10(float(np.abs(mix).max()) + 1e-9):.1f} dB")
