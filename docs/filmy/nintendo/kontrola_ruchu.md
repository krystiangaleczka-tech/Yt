# Kontrola ruchu — Nintendo

Wytyczne 1.35; skrypt `output/nintendo/kontrola_ruchu.py`. Ruch w ćwiartkach ujęcia (% ruchu całego ujęcia, bez klatek cięć) i pierwsza zmiana w kadrze w sekundach. Sceny poważne (plan_upadek, yo_droga, yo_odejscie, yo_stol) ruszają powoli: u nich liczy się zmiana od pierwszej klatki.

Błędów: 0. Uwag: 4.

| # | ujęcie | 1. ćw. | 2. ćw. | 3. ćw. | 4. ćw. | pierwsza zmiana (s) | ocena |
|---|---|---|---|---|---|---|---|
| 1 | zap_3 | 58 | 30 | 12 | 0 | 0.08 | OK |
| 5 | b_magazyn | 36 | 50 | 3 | 10 | 0.08 | OK |
| 6 | b_rodzina | 27 | 23 | 42 | 8 | 0.08 | OK |
| 7 | usa_telefon | 22 | 49 | 15 | 14 | 0.17 | OK |
| 8 | art_malarz | 24 | 51 | 2 | 23 | 0.08 | OK |
| 9 | d_niesie | 25 | 27 | 25 | 23 | 0.08 | OK |
| 10 | d_pytanie | 28 | 8 | 2 | 62 | 0.08 | **uwaga:** ostatnia ćwiartka 2.2× pierwszej |
| 11 | d_start | 60 | 17 | 8 | 15 | 0.08 | OK |
| 12 | d_klej | 24 | 11 | 20 | 46 | 0.08 | OK |
| 13 | gang_bankrut | 31 | 33 | 12 | 25 | 0.08 | OK |
| 14 | d_mala | 34 | 24 | 35 | 7 | 0.08 | OK |
| 15 | plan_taxi | 63 | 26 | 6 | 5 | 0.08 | OK |
| 16 | plan_ryz | 37 | 4 | 26 | 34 | 0.08 | OK |
| 17 | plan_upadek | 23 | 57 | 17 | 2 | 0.08 | OK |
| 18 | plan_zasiew | 46 | 3 | 44 | 6 | 0.08 | OK |
| 19 | reka_dyplom | 31 | 21 | 18 | 30 | 0.08 | OK |
| 20 | reka_warsztat | 34 | 17 | 36 | 14 | 0.08 | OK |
| 21 | reka_chwyt | 43 | 15 | 12 | 30 | 0.08 | OK |
| 22 | reka_wezwanie | 27 | 33 | 20 | 20 | 0.08 | OK |
| 23 | reka_drzwi | 29 | 47 | 12 | 12 | 0.08 | OK |
| 24 | reka_rozkaz | 30 | 13 | 29 | 28 | 0.08 | OK |
| 25 | reka_zaklad | 26 | 35 | 25 | 14 | 0.08 | OK |
| 26 | reka_nazwa | 17 | 10 | 40 | 34 | 0.08 | OK |
| 27 | reka_milion | 47 | 32 | 12 | 9 | 0.08 | OK |
| 28 | reka_dzieci | 61 | 20 | 14 | 5 | 0.08 | OK |
| 29 | reka_awans | 29 | 18 | 36 | 17 | 0.08 | OK |
| 30 | reka_milosc | 49 | 18 | 20 | 14 | 0.08 | OK |
| 31 | d_regal | 74 | 8 | 5 | 13 | 0.08 | OK |
| 32 | reka_koniec | 62 | 4 | 20 | 14 | 0.08 | OK |
| 33 | dlug_laser | 36 | 22 | 17 | 25 | 0.08 | OK |
| 34 | dlug_kredyt | 15 | 38 | 31 | 16 | 0.08 | OK |
| 35 | dlug_ropa | 19 | 28 | 26 | 26 | 0.08 | OK |
| 36 | dlug_suma | 57 | 1 | 35 | 7 | 0.25 | OK |
| 37 | dlug_lata | 34 | 34 | 23 | 9 | 0.08 | OK |
| 38 | auto_grypa | 55 | 41 | 0 | 4 | 0.08 | OK |
| 39 | auto_yokoi | 5 | 5 | 45 | 45 | 0.42 | **uwaga:** ostatnia ćwiartka 9.4× pierwszej |
| 40 | auto_pasazer | 21 | 20 | 22 | 37 | 0.17 | OK |
| 41 | auto_pociag | 33 | 22 | 30 | 16 | 0.08 | OK |
| 42 | auto_pomysl | 53 | 37 | 10 | 0 | 0.08 | OK |
| 43 | auto_sharp | 46 | 20 | 8 | 26 | 0.08 | OK |
| 44 | d_zebranie | 24 | 37 | 19 | 20 | 0.17 | OK |
| 45 | d_natychmiast | 35 | 21 | 26 | 17 | 0.08 | OK |
| 46 | auto_gra | 27 | 27 | 19 | 26 | 0.08 | OK |
| 47 | d_miliony | 32 | 3 | 15 | 50 | 0.08 | OK |
| 48 | d_zaufanie | 44 | 33 | 23 | 0 | 0.08 | OK |
| 49 | auto_splata | 40 | 23 | 36 | 1 | 0.08 | OK |
| 50 | auto_dwa | 31 | 37 | 30 | 2 | 0.08 | OK |
| 51 | auto_morze | 20 | 28 | 30 | 21 | 0.08 | OK |
| 52 | usa_test | 30 | 14 | 35 | 22 | 0.08 | OK |
| 53 | usa_zaklad | 42 | 21 | 14 | 23 | 0.08 | OK |
| 54 | usa_rejs | 24 | 42 | 32 | 2 | 0.08 | OK |
| 55 | d_magazyn | 12 | 40 | 22 | 26 | 0.08 | **uwaga:** ostatnia ćwiartka 2.1× pierwszej |
| 56 | d_wybor | 36 | 32 | 2 | 30 | 0.08 | OK |
| 57 | d_moneta | 23 | 23 | 36 | 18 | 0.08 | OK |
| 58 | art_szkice | 21 | 29 | 17 | 33 | 0.08 | OK |
| 59 | d_drzwi | 39 | 16 | 34 | 11 | 0.08 | OK |
| 60 | art_rym | 85 | 2 | 2 | 11 | 0.08 | OK |
| 61 | art_popeye | 44 | 23 | 18 | 14 | 0.08 | OK |
| 62 | art_goryl | 22 | 26 | 18 | 34 | 0.08 | OK |
| 63 | art_guzik | 32 | 25 | 26 | 18 | 0.08 | OK |
| 64 | art_kod | 36 | 9 | 31 | 24 | 0.08 | OK |
| 65 | usa_srubki | 43 | 26 | 21 | 10 | 0.08 | OK |
| 66 | d_licznik | 27 | 25 | 39 | 9 | 0.08 | OK |
| 67 | usa_mario | 25 | 34 | 38 | 3 | 0.08 | OK |
| 68 | usa_budzi | 21 | 39 | 39 | 1 | 0.08 | OK |
| 69 | usa_kolejka | 26 | 25 | 35 | 13 | 0.08 | OK |
| 70 | usa_bilans | 74 | 14 | 7 | 4 | 0.08 | OK |
| 71 | d_trzeci | 26 | 41 | 27 | 7 | 0.08 | OK |
| 72 | sl_slawa | 25 | 26 | 31 | 19 | 0.42 | OK |
| 73 | kz_kieszen | 16 | 36 | 5 | 43 | 0.08 | **uwaga:** ostatnia ćwiartka 2.7× pierwszej |
| 74 | kz_krzyz | 59 | 11 | 30 | 0 | 0.08 | OK |
| 75 | gb_czesci | 32 | 27 | 23 | 18 | 0.08 | OK |
| 76 | gb_motto | 62 | 12 | 23 | 2 | 0.08 | OK |
| 77 | gb_szary | 27 | 31 | 21 | 20 | 0.08 | OK |
| 78 | gb_sto | 33 | 26 | 32 | 9 | 0.08 | OK |
| 79 | vb_klapa | 22 | 25 | 45 | 8 | 0.08 | OK |
| 80 | yo_odejscie | 47 | 4 | 21 | 28 | 0.17 | OK |
| 81 | yo_droga | 4 | 39 | 57 | 0 | 0.25 | OK |
| 82 | yo_stol | 67 | 13 | 15 | 4 | 0.08 | OK |
| 83 | mu_fabryka | 25 | 16 | 19 | 40 | 0.08 | OK |
| 84 | mu_monety | 22 | 26 | 38 | 14 | 0.08 | OK |
| 85 | mu_koniec | 25 | 53 | 10 | 12 | 0.08 | OK |
