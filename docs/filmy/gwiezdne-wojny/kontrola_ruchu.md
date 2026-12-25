# Kontrola ruchu — „Star Wars Was Never Planned”

Wytyczne 1.35; skrypt `output/gwiezdne-wojny/kontrola_ruchu.py`. Ruch w ćwiartkach ujęcia (% ruchu całego ujęcia, bez klatek cięć) i pierwsza zmiana w kadrze w sekundach.

Błędów: 1. Uwag: 1.

| # | ujęcie | 1. ćw. | 2. ćw. | 3. ćw. | 4. ćw. | pierwsza zmiana (s) | ocena |
|---|---|---|---|---|---|---|---|
| 1 | d_maszyna | 46 | 23 | 12 | 19 | 0.08 | OK |
| 2 | d_jeden | 37 | 19 | 44 | 0 | 0.08 | OK |
| 3 | d_dwa | 39 | 33 | 28 | 0 | 0.17 | OK |
| 4 | d_cztery | 34 | 8 | 32 | 26 | 0.17 | OK |
| 5 | d_pytanie | 22 | 6 | 45 | 27 | 0.08 | OK |
| 6 | d_tytul | 43 | 15 | 32 | 10 | 0.08 | OK |
| 7 | flash_chce | 60 | 11 | 18 | 11 | 0.08 | OK |
| 8 | serial_srodek | 62 | 3 | 34 | 1 | 0.08 | OK |
| 9 | flash_odmowa | 52 | 25 | 23 | 0 | 0.08 | OK |
| 10 | flash_wlasny | 29 | 30 | 40 | 0 | 0.08 | OK |
| 11 | d_agent | 45 | 27 | 11 | 17 | 0.08 | OK |
| 12 | forteca | 21 | 29 | 39 | 10 | 0.08 | OK |
| 13 | studia_nie | 30 | 24 | 28 | 18 | 0.17 | OK |
| 14 | ladd_tak | 57 | 25 | 6 | 13 | 0.33 | OK |
| 15 | prawa_zabawki | 29 | 28 | 24 | 19 | 0.33 | OK |
| 16 | szkice_krew | 18 | 22 | 41 | 19 | 0.42 | OK |
| 17 | szkic_general | 52 | 28 | 12 | 8 | 0.08 | OK |
| 18 | szkic_syn | 29 | 30 | 28 | 12 | 0.08 | OK |
| 19 | szkic_dziewczyna | 59 | 16 | 18 | 7 | 0.08 | OK |
| 20 | d_trzy | 45 | 36 | 15 | 4 | 0.08 | OK |
| 21 | fox_efekty | 64 | 30 | 5 | 1 | 0.42 | OK |
| 22 | ilm_magazyn | 27 | 50 | 20 | 3 | 0.08 | OK |
| 23 | fox_stop | 46 | 27 | 26 | 1 | 0.08 | OK |
| 24 | d_budzet | 54 | 37 | 3 | 6 | 0.25 | OK |
| 25 | d_lampa | 46 | 19 | 28 | 8 | 0.08 | OK |
| 26 | d_kokpit | 53 | 15 | 29 | 4 | 0.08 | OK |
| 27 | pustynia_deszcz | 40 | 31 | 16 | 14 | 0.42 | OK |
| 28 | hala_smiech | 32 | 30 | 23 | 15 | 0.08 | OK |
| 29 | ilm_garstka | 35 | 35 | 22 | 9 | 0.08 | OK |
| 30 | szpital | 34 | 7 | 30 | 28 | 0.08 | OK |
| 31 | montaz_kosz | 24 | 18 | 25 | 33 | 0.08 | OK |
| 32 | montaz_troje | 33 | 26 | 26 | 14 | 0.08 | OK |
| 33 | kurtz_pomysl | 24 | 39 | 27 | 10 | 0.08 | OK |
| 34 | kurtz_srodek | 24 | 39 | 11 | 26 | 0.08 | OK |
| 35 | kurtz_serial | 78 | 5 | 4 | 14 | 0.08 | OK |
| 36 | fox_nie | 66 | 20 | 14 | 0 | 0.33 | OK |
| 37 | kina32 | 53 | 27 | 19 | 1 | 0.33 | OK |
| 38 | premiera_kolejka | 25 | 27 | 22 | 26 | 0.33 | OK |
| 39 | fox_drugi | 33 | 26 | 9 | 32 | 0.42 | OK |
| 40 | finansuje | 48 | 14 | 29 | 9 | 0.08 | OK |
| 41 | brackett_wejscie | 25 | 20 | 30 | 25 | 0.08 | OK |
| 42 | brackett_duch | 54 | 37 | 8 | 1 | 0.08 | OK |
| 43 | brackett_smierc | 97 | 0 | 3 | 0 | 0.17 | OK |
| 44 | lucas_sam | 33 | 16 | 24 | 27 | 0.25 | OK |
| 45 | lucas_ojciec | 50 | 12 | 31 | 6 | 0.08 | OK |
| 46 | d_skok | 58 | 0 | 9 | 32 | 0.08 | OK |
| 47 | d_wniosek | 44 | 43 | 6 | 6 | 0.08 | OK |
| 48 | liczenie | 43 | 24 | 32 | 1 | 0.08 | OK |
| 49 | trzy_puste | 64 | 25 | 0 | 11 | 0.08 | OK |
| 50 | dopis | 42 | 17 | 12 | 28 | 0.08 | OK |
| 51 | lucas_wersja | 16 | 11 | 29 | 43 | 0.25 | **uwaga:** ostatnia ćwiartka 2.7× pierwszej |
| 52 | kurtz_nieprawda | 42 | 23 | 31 | 4 | 0.25 | OK |
| 53 | d_szostka | 25 | 26 | 31 | 17 | 0.25 | OK |
| 54 | uczciwie | 33 | 25 | 39 | 4 | 1.00 | **błąd:** pierwsza zmiana w kadrze po 1.0 s (najpóźniej 0.5 s) |
| 55 | d_notatki | 65 | 14 | 18 | 3 | 0.08 | OK |
| 56 | czekanie | 55 | 18 | 25 | 2 | 0.42 | OK |
| 57 | czekanie_dzieci | 28 | 11 | 51 | 10 | 0.08 | OK |
| 58 | wielkie | 44 | 17 | 38 | 1 | 0.08 | OK |
| 59 | dinozaury | 41 | 28 | 23 | 8 | 0.08 | OK |
| 60 | jeden_1999 | 21 | 13 | 28 | 38 | 0.08 | OK |
| 61 | d_nie2008 | 16 | 41 | 23 | 20 | 0.42 | OK |
| 62 | d_dwanascie | 65 | 19 | 8 | 8 | 0.08 | OK |
| 63 | d_sniadanie | 48 | 14 | 18 | 19 | 0.08 | OK |
| 64 | d_telefon | 35 | 32 | 23 | 10 | 0.08 | OK |
| 65 | d_sterowanie | 16 | 34 | 26 | 24 | 0.08 | OK |
| 66 | d_zmiana | 44 | 22 | 30 | 4 | 0.08 | OK |
| 67 | d_corka | 49 | 23 | 8 | 20 | 0.08 | OK |
| 68 | d_sprzedaz | 23 | 48 | 26 | 2 | 0.08 | OK |
| 69 | d_prawa | 10 | 52 | 37 | 1 | 0.08 | OK |
| 70 | d_ochrona | 77 | 22 | 1 | 0 | 0.08 | OK |
| 71 | d_doradca | 7 | 59 | 28 | 6 | 0.08 | OK |
| 72 | d_siodemka | 25 | 45 | 12 | 18 | 0.08 | OK |
| 73 | d_koperty | 22 | 37 | 32 | 9 | 0.42 | OK |
| 74 | d_konspekty | 16 | 54 | 27 | 3 | 0.08 | OK |
| 75 | d_akapity | 55 | 18 | 22 | 5 | 0.08 | OK |
| 76 | d_obietnica | 34 | 21 | 35 | 11 | 0.08 | OK |
| 77 | d_spotkanie | 43 | 13 | 32 | 12 | 0.08 | OK |
| 78 | d_zdrada | 34 | 0 | 39 | 27 | 0.08 | OK |
| 79 | d_nowego | 73 | 14 | 9 | 4 | 0.08 | OK |
| 80 | d_trzy2026 | 26 | 23 | 43 | 8 | 0.08 | OK |
| 81 | d_bilans | 39 | 40 | 16 | 5 | 0.17 | OK |
| 82 | d_plan | 16 | 42 | 33 | 10 | 0.08 | OK |
| 83 | d_koniec | 36 | 23 | 33 | 7 | 0.08 | OK |
