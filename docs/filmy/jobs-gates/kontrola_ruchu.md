# Kontrola ruchu — Jobs i Gates

Wytyczne 1.35; skrypt `output/jobs-gates/kontrola_ruchu.py`. Ruch w ćwiartkach ujęcia (% ruchu całego ujęcia, bez klatek cięć) i pierwsza zmiana w kadrze w sekundach.

Błędów: 33. Uwag: 18.

| # | ujęcie | 1. ćw. | 2. ćw. | 3. ćw. | 4. ćw. | pierwsza zmiana (s) | ocena |
|---|---|---|---|---|---|---|---|
| 6 | kurtyna | 88 | 6 | 5 | 1 | 0.17 | OK |
| 7 | hak_krzyk | 26 | 22 | 26 | 26 | 0.08 | OK |
| 8 | hak_zdanie | 45 | 47 | 7 | 1 | 0.17 | OK |
| 9 | hak_nigdy | 29 | 55 | 3 | 13 | 2.17 | **błąd:** pierwsza zmiana w kadrze po 2.1666666666666665 s (najpóźniej 0.5 s) |
| 10 | hak_obelgi | 25 | 33 | 18 | 24 | 0.17 | OK |
| 11 | hak_list | 7 | 52 | 40 | 2 | 1.00 | **błąd:** pierwsza zmiana w kadrze po 1.0 s (najpóźniej 0.5 s) |
| 12 | hak_pytanie | 28 | 21 | 30 | 21 | 0.83 | **błąd:** pierwsza zmiana w kadrze po 0.8333333333333334 s (najpóźniej 0.5 s) |
| 13 | bas_fix | 19 | 49 | 2 | 30 | 0.92 | **błąd:** pierwsza zmiana w kadrze po 0.9166666666666666 s (najpóźniej 0.5 s) |
| 14 | bas_kupno | 65 | 19 | 15 | 2 | 0.08 | OK |
| 15 | sea_lot | 48 | 29 | 10 | 13 | 0.08 | OK |
| 16 | sea_pokaz | 30 | 49 | 14 | 7 | 0.08 | OK |
| 17 | sea_potrzeba | 37 | 36 | 16 | 11 | 0.75 | **błąd:** pierwsza zmiana w kadrze po 0.75 s (najpóźniej 0.5 s) |
| 18 | sea_ludzie | 26 | 66 | 7 | 1 | 0.75 | **błąd:** pierwsza zmiana w kadrze po 0.75 s (najpóźniej 0.5 s) |
| 19 | haw_randka | 22 | 39 | 22 | 17 | 0.33 | OK |
| 20 | pyt_pytania | 38 | 42 | 17 | 4 | 0.08 | OK |
| 21 | win_pokaz | 7 | 12 | 21 | 60 | 2.75 | **błąd:** pierwsza zmiana w kadrze po 2.75 s (najpóźniej 0.5 s); **uwaga:** ostatnia ćwiartka 8.7× pierwszej |
| 22 | wez_krzyk | 51 | 20 | 15 | 13 | 0.08 | OK |
| 23 | sas_sam | 14 | 29 | 30 | 27 | 3.08 | **błąd:** pierwsza zmiana w kadrze po 3.0833333333333335 s (najpóźniej 0.5 s) |
| 24 | sas_zdanie | 2 | 69 | 28 | 1 | 0.42 | OK |
| 25 | sas_telewizor | 54 | 4 | 41 | 1 | 0.50 | OK |
| 26 | par_bilet | 56 | 16 | 11 | 17 | 0.08 | OK |
| 27 | par_mysz | 17 | 17 | 48 | 17 | 0.17 | OK |
| 28 | par_pol | 12 | 20 | 65 | 3 | 0.08 | OK |
| 29 | sas_remis | 64 | 11 | 12 | 13 | 0.33 | OK |
| 30 | mac_spadek | 11 | 43 | 40 | 5 | 0.17 | OK |
| 31 | syb_winny | 7 | 12 | 37 | 43 | 1.92 | **błąd:** pierwsza zmiana w kadrze po 1.9166666666666667 s (najpóźniej 0.5 s); **uwaga:** ostatnia ćwiartka 6.0× pierwszej |
| 32 | syb_glosowanie | 14 | 85 | 0 | 0 | 0.08 | OK |
| 33 | syb_budynek | 75 | 18 | 7 | 0 | 0.08 | OK |
| 34 | syb_telefon | 11 | 2 | 87 | 0 | 4.75 | **błąd:** pierwsza zmiana w kadrze po 4.75 s (najpóźniej 0.5 s) |
| 35 | syb_odejscie | 12 | 16 | 19 | 53 | 1.92 | **błąd:** pierwsza zmiana w kadrze po 1.9166666666666667 s (najpóźniej 0.5 s); **uwaga:** ostatnia ćwiartka 4.3× pierwszej |
| 36 | pod_grozba | 30 | 34 | 29 | 7 | 0.33 | OK |
| 37 | pod_podpis | 16 | 18 | 58 | 8 | 0.08 | OK |
| 38 | sad_pozew | 13 | 32 | 55 | 1 | 6.25 | **błąd:** pierwsza zmiana w kadrze po 6.25 s (najpóźniej 0.5 s) |
| 39 | sad_kat | 2 | 4 | 81 | 12 | 2.67 | **błąd:** pierwsza zmiana w kadrze po 2.6666666666666665 s (najpóźniej 0.5 s); **uwaga:** ostatnia ćwiartka 4.9× pierwszej |
| 40 | sad_pytanie | 6 | 10 | 22 | 61 | 2.83 | **błąd:** pierwsza zmiana w kadrze po 2.8333333333333335 s (najpóźniej 0.5 s); **uwaga:** ostatnia ćwiartka 9.6× pierwszej |
| 41 | next_dwie | 2 | 84 | 9 | 6 | 3.00 | **błąd:** pierwsza zmiana w kadrze po 3.0 s (najpóźniej 0.5 s); **uwaga:** ostatnia ćwiartka 3.8× pierwszej |
| 42 | next_prosba | 2 | 93 | 2 | 3 | 2.25 | **błąd:** pierwsza zmiana w kadrze po 2.25 s (najpóźniej 0.5 s) |
| 43 | next_hol | 35 | 2 | 6 | 57 | 0.08 | OK |
| 44 | next_zajety | 20 | 12 | 63 | 5 | 0.08 | OK |
| 45 | next_odmowa | 17 | 39 | 5 | 39 | 0.50 | **uwaga:** ostatnia ćwiartka 2.3× pierwszej |
| 46 | sal_kanapa | 11 | 48 | 6 | 34 | 0.33 | **uwaga:** ostatnia ćwiartka 3.0× pierwszej |
| 47 | w95_kolejka | 11 | 21 | 27 | 41 | 0.08 | **uwaga:** ostatnia ćwiartka 3.8× pierwszej |
| 48 | next_koniec | 44 | 52 | 4 | 0 | 0.25 | OK |
| 49 | sma_tv | 10 | 32 | 5 | 53 | 1.25 | **błąd:** pierwsza zmiana w kadrze po 1.25 s (najpóźniej 0.5 s); **uwaga:** ostatnia ćwiartka 5.4× pierwszej |
| 50 | sma_telefon | 4 | 66 | 29 | 1 | 2.08 | **błąd:** pierwsza zmiana w kadrze po 2.0833333333333335 s (najpóźniej 0.5 s) |
| 51 | sma_powod | 3 | 2 | 87 | 8 | 2.58 | **błąd:** pierwsza zmiana w kadrze po 2.5833333333333335 s (najpóźniej 0.5 s); **uwaga:** ostatnia ćwiartka 3.0× pierwszej |
| 52 | sma_numer | 78 | 18 | 5 | 0 | 0.17 | OK |
| 53 | app_tonie | 11 | 15 | 44 | 31 | 0.33 | **uwaga:** ostatnia ćwiartka 2.9× pierwszej |
| 54 | app_powrot | 27 | 56 | 7 | 10 | 0.08 | OK |
| 55 | app_wojna | 28 | 30 | 31 | 11 | 0.08 | OK |
| 56 | app_telefon | 4 | 26 | 69 | 0 | — | **błąd:** pierwsza zmiana w kadrze po — s (najpóźniej 0.5 s) |
| 57 | app_umowa | 23 | 58 | 18 | 0 | 1.33 | **błąd:** pierwsza zmiana w kadrze po 1.3333333333333333 s (najpóźniej 0.5 s) |
| 58 | bos_twarz | 16 | 51 | 0 | 32 | 0.33 | OK |
| 59 | bos_buczenie | 19 | 31 | 28 | 22 | 0.08 | OK |
| 60 | bos_zero | 9 | 2 | 11 | 78 | 0.83 | **błąd:** pierwsza zmiana w kadrze po 0.8333333333333334 s (najpóźniej 0.5 s); **uwaga:** ostatnia ćwiartka 8.6× pierwszej |
| 61 | rek_pc | 25 | 0 | 40 | 35 | 0.08 | OK |
| 62 | pie_woda | 3 | 3 | 47 | 47 | 4.17 | **błąd:** pierwsza zmiana w kadrze po 4.166666666666667 s (najpóźniej 0.5 s); **uwaga:** ostatnia ćwiartka 16.7× pierwszej |
| 63 | pie_rep | 23 | 1 | 75 | 1 | 0.42 | OK |
| 64 | pie_butelka | 0 | 79 | 12 | 8 | 1.08 | **błąd:** pierwsza zmiana w kadrze po 1.0833333333333333 s (najpóźniej 0.5 s); **uwaga:** ostatnia ćwiartka 43.1× pierwszej |
| 65 | d5_dwoje | 66 | 18 | 2 | 14 | 0.33 | OK |
| 66 | d5_piosenka | 7 | 6 | 74 | 13 | 4.58 | **błąd:** pierwsza zmiana w kadrze po 4.583333333333333 s (najpóźniej 0.5 s) |
| 67 | k_furtka | 24 | 44 | 28 | 4 | 0.50 | OK |
| 68 | k_drzwi | 17 | 35 | 42 | 7 | — | **błąd:** pierwsza zmiana w kadrze po — s (najpóźniej 0.5 s) |
| 69 | k_trzy | 12 | 47 | 12 | 30 | — | **błąd:** pierwsza zmiana w kadrze po — s (najpóźniej 0.5 s); **uwaga:** ostatnia ćwiartka 2.6× pierwszej |
| 70 | k_gates | 14 | 67 | 15 | 4 | 1.25 | **błąd:** pierwsza zmiana w kadrze po 1.25 s (najpóźniej 0.5 s) |
| 71 | k_jobs | 2 | 30 | 66 | 2 | 1.83 | **błąd:** pierwsza zmiana w kadrze po 1.8333333333333333 s (najpóźniej 0.5 s) |
| 72 | k_odp | 0 | 57 | 25 | 18 | 2.50 | **błąd:** pierwsza zmiana w kadrze po 2.5 s (najpóźniej 0.5 s); **uwaga:** ostatnia ćwiartka 701.0× pierwszej |
| 73 | k_ale | 3 | 23 | 64 | 10 | 1.25 | **błąd:** pierwsza zmiana w kadrze po 1.25 s (najpóźniej 0.5 s); **uwaga:** ostatnia ćwiartka 3.9× pierwszej |
| 74 | k_list | 22 | 27 | 28 | 24 | — | **błąd:** pierwsza zmiana w kadrze po — s (najpóźniej 0.5 s) |
| 75 | k_koniec | 30 | 13 | 47 | 9 | — | **błąd:** pierwsza zmiana w kadrze po — s (najpóźniej 0.5 s) |
