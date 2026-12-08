# Kontrola ruchu — Warren Buffett

Wytyczne 1.35; skrypt `output/warren-buffett/kontrola_ruchu.py`. Ruch w ćwiartkach ujęcia (% ruchu całego ujęcia, bez klatek cięć) i pierwsza zmiana w kadrze w sekundach.

Błędów: 10. Uwag: 5.

| # | ujęcie | 1. ćw. | 2. ćw. | 3. ćw. | 4. ćw. | pierwsza zmiana (s) | ocena |
|---|---|---|---|---|---|---|---|
| 20 | cola | 35 | 36 | 8 | 22 | 0.33 | OK |
| 21 | cola_butelki | 18 | 30 | 26 | 26 | 0.58 | **błąd:** pierwsza zmiana w kadrze po 0.5833333333333334 s (najpóźniej 0.5 s) |
| 22 | akcje | 18 | 15 | 56 | 11 | 3.42 | **błąd:** pierwsza zmiana w kadrze po 3.4166666666666665 s (najpóźniej 0.5 s) |
| 23 | akcje_spadek | 21 | 22 | 16 | 41 | 0.58 | **błąd:** pierwsza zmiana w kadrze po 0.5833333333333334 s (najpóźniej 0.5 s) |
| 24 | akcje2 | 7 | 44 | 11 | 39 | 2.08 | **błąd:** pierwsza zmiana w kadrze po 2.0833333333333335 s (najpóźniej 0.5 s); **uwaga:** ostatnia ćwiartka 5.9× pierwszej |
| 25 | cierpliwosc | 30 | 20 | 45 | 5 | 0.08 | OK |
| 26 | gazety | 15 | 76 | 6 | 3 | 1.50 | **błąd:** pierwsza zmiana w kadrze po 1.5 s (najpóźniej 0.5 s) |
| 27 | gazeciarz | 16 | 23 | 12 | 49 | 0.42 | **uwaga:** ostatnia ćwiartka 3.0× pierwszej |
| 28 | podatki | 9 | 12 | 45 | 34 | 3.00 | **błąd:** pierwsza zmiana w kadrze po 3.0 s (najpóźniej 0.5 s); **uwaga:** ostatnia ćwiartka 3.9× pierwszej |
| 29 | flipper | 28 | 40 | 19 | 13 | 0.42 | OK |
| 30 | harvard | 49 | 27 | 24 | 0 | — | **błąd:** pierwsza zmiana w kadrze po — s (najpóźniej 0.5 s) |
| 31 | odrzucony | 1 | 1 | 44 | 53 | 3.25 | **błąd:** pierwsza zmiana w kadrze po 3.25 s (najpóźniej 0.5 s); **uwaga:** ostatnia ćwiartka 37.5× pierwszej |
| 32 | columbia | 36 | 17 | 29 | 18 | 2.58 | **błąd:** pierwsza zmiana w kadrze po 2.5833333333333335 s (najpóźniej 0.5 s) |
| 33 | przyjety | 0 | 81 | 15 | 3 | 1.00 | **błąd:** pierwsza zmiana w kadrze po 1.0 s (najpóźniej 0.5 s); **uwaga:** ostatnia ćwiartka 16.1× pierwszej |
