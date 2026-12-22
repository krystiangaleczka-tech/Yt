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
| 11 | d_start | 60 | 13 | 11 | 16 | 0.08 | OK |
| 12 | d_klej | 23 | 19 | 24 | 34 | 0.08 | OK |
| 13 | gang_bankrut | 31 | 33 | 11 | 25 | 0.08 | OK |
| 14 | d_mala | 34 | 24 | 35 | 7 | 0.08 | OK |
| 15 | plan_taxi | 63 | 26 | 6 | 5 | 0.08 | OK |
| 16 | plan_ryz | 37 | 3 | 25 | 34 | 0.08 | OK |
| 17 | plan_upadek | 25 | 56 | 17 | 2 | 0.08 | OK |
| 18 | plan_zasiew | 44 | 3 | 46 | 7 | 0.17 | OK |
| 19 | reka_dyplom | 35 | 20 | 15 | 30 | 0.08 | OK |
| 20 | reka_warsztat | 34 | 17 | 36 | 14 | 0.08 | OK |
| 21 | reka_chwyt | 47 | 15 | 12 | 26 | 0.08 | OK |
| 22 | reka_wezwanie | 30 | 31 | 20 | 19 | 0.08 | OK |
| 23 | reka_drzwi | 29 | 47 | 12 | 12 | 0.08 | OK |
| 24 | reka_rozkaz | 29 | 13 | 29 | 29 | 0.08 | OK |
| 25 | reka_zaklad | 25 | 40 | 16 | 19 | 0.08 | OK |
| 26 | reka_nazwa | 17 | 10 | 40 | 34 | 0.08 | OK |
| 27 | reka_milion | 47 | 32 | 12 | 9 | 0.08 | OK |
| 28 | reka_dzieci | 61 | 20 | 14 | 5 | 0.08 | OK |
| 29 | reka_awans | 30 | 15 | 38 | 17 | 0.08 | OK |
| 30 | reka_milosc | 54 | 19 | 13 | 14 | 0.08 | OK |
| 31 | d_regal | 73 | 8 | 5 | 14 | 0.08 | OK |
| 32 | reka_koniec | 58 | 16 | 13 | 13 | 0.08 | OK |
| 33 | dlug_laser | 30 | 22 | 17 | 31 | 0.08 | OK |
| 34 | dlug_kredyt | 16 | 39 | 29 | 16 | 0.08 | OK |
| 35 | dlug_ropa | 19 | 28 | 26 | 26 | 0.08 | OK |
| 36 | dlug_suma | 57 | 1 | 35 | 7 | 0.25 | OK |
| 37 | dlug_lata | 34 | 34 | 23 | 9 | 0.08 | OK |
| 38 | auto_grypa | 54 | 40 | 0 | 5 | 0.08 | OK |
| 39 | auto_yokoi | 8 | 4 | 43 | 44 | 0.33 | **uwaga:** ostatnia ćwiartka 5.3× pierwszej |
| 40 | auto_pasazer | 17 | 21 | 26 | 36 | 0.17 | **uwaga:** ostatnia ćwiartka 2.1× pierwszej |
| 41 | auto_pociag | 33 | 22 | 30 | 16 | 0.08 | OK |
| 42 | auto_pomysl | 53 | 37 | 10 | 0 | 0.08 | OK |
| 43 | auto_sharp | 46 | 20 | 8 | 26 | 0.08 | OK |
| 44 | d_zebranie | 24 | 37 | 19 | 20 | 0.17 | OK |
| 45 | d_natychmiast | 32 | 22 | 29 | 17 | 0.08 | OK |
| 46 | auto_gra | 27 | 27 | 19 | 26 | 0.08 | OK |
| 47 | d_miliony | 32 | 3 | 15 | 50 | 0.08 | OK |
| 48 | d_zaufanie | 45 | 34 | 21 | 0 | 0.08 | OK |
| 49 | auto_splata | 40 | 23 | 36 | 1 | 0.08 | OK |
| 50 | auto_dwa | 26 | 35 | 38 | 2 | 0.08 | OK |
| 51 | auto_morze | 20 | 28 | 30 | 21 | 0.08 | OK |
| 52 | usa_test | 30 | 14 | 35 | 22 | 0.08 | OK |
| 53 | usa_zaklad | 42 | 21 | 14 | 23 | 0.08 | OK |
| 54 | usa_rejs | 24 | 42 | 32 | 2 | 0.08 | OK |
| 55 | d_magazyn | 12 | 40 | 22 | 26 | 0.08 | **uwaga:** ostatnia ćwiartka 2.1× pierwszej |
| 56 | d_wybor | 37 | 29 | 1 | 34 | 0.08 | OK |
| 57 | d_moneta | 23 | 23 | 36 | 18 | 0.08 | OK |
| 58 | art_szkice | 16 | 10 | 60 | 13 | 0.08 | OK |
| 59 | d_drzwi | 39 | 16 | 34 | 11 | 0.08 | OK |
| 60 | art_rym | 84 | 2 | 2 | 12 | 0.08 | OK |
| 61 | art_popeye | 69 | 0 | 23 | 8 | 0.08 | OK |
| 62 | art_goryl | 22 | 26 | 18 | 34 | 0.08 | OK |
| 63 | art_guzik | 31 | 25 | 26 | 18 | 0.08 | OK |
| 64 | art_kod | 36 | 9 | 31 | 24 | 0.08 | OK |
| 65 | usa_srubki | 43 | 26 | 21 | 10 | 0.08 | OK |
| 66 | d_licznik | 31 | 16 | 47 | 6 | 0.08 | OK |
| 67 | usa_mario | 25 | 34 | 38 | 3 | 0.08 | OK |
| 68 | usa_budzi | 21 | 39 | 39 | 1 | 0.08 | OK |
| 69 | usa_kolejka | 24 | 25 | 38 | 14 | 0.08 | OK |
| 70 | usa_bilans | 74 | 14 | 7 | 4 | 0.08 | OK |
| 71 | d_trzeci | 24 | 41 | 28 | 7 | 0.08 | OK |
| 72 | sl_slawa | 25 | 26 | 31 | 19 | 0.42 | OK |
| 73 | kz_kieszen | 25 | 35 | 3 | 37 | 0.08 | OK |
| 74 | kz_krzyz | 60 | 11 | 29 | 0 | 0.08 | OK |
| 75 | gb_czesci | 32 | 27 | 23 | 18 | 0.08 | OK |
| 76 | gb_motto | 62 | 12 | 23 | 2 | 0.08 | OK |
| 77 | gb_szary | 27 | 31 | 21 | 21 | 0.08 | OK |
| 78 | gb_sto | 37 | 28 | 23 | 12 | 0.08 | OK |
| 79 | vb_klapa | 18 | 23 | 39 | 19 | 0.08 | OK |
| 80 | yo_odejscie | 45 | 4 | 22 | 29 | 0.17 | OK |
| 81 | yo_droga | 4 | 39 | 57 | 0 | 0.25 | OK |
| 82 | yo_stol | 67 | 13 | 15 | 4 | 0.08 | OK |
| 83 | mu_fabryka | 24 | 15 | 19 | 42 | 0.08 | OK |
| 84 | mu_monety | 23 | 27 | 35 | 14 | 0.08 | OK |
| 85 | mu_koniec | 62 | 21 | 11 | 6 | 0.08 | OK |
