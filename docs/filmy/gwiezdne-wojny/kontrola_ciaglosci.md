# Kontrola ciągłości ujęć — „Star Wars Was Never Planned”

Zapis ciągłości: `docs/filmy/gwiezdne-wojny/ujecia/dane.py` → `CIAGLOSC_UJEC`; kontrola: `output/gwiezdne-wojny/kontrola_ciaglosci.py`.

Błędów: 0.

## 1. d_maszyna — skok: film zaczyna się w środku uderzenia, bez zapowiedzi i bez kurtyny

- wejście: Czcionka E jest już w powietrzu; EPISODE wybija się litera po literze
- wyjście: Filiżanka, która jechała od uderzeń, staje z połową spodka za krawędzią biurka
- OK

## 2. d_jeden — skok: te same dwa słowa: z kartki w maszynie na stronę tytułową

- wejście: Ciężka czerwona okładka już się otwiera, tym samym ruchem w górę, którym kartka wyszła z maszyny
- wyjście: Światło lampy przesuwa się po stronie: reszta liter jest zatarta, czytelne zostaje tylko EPISODE ONE
- OK

## 3. d_dwa — ciąg

- wejście: ten sam scenariusz, od pierwszej strony do ostatniej; Strony już się kartkują, jakby od przeciągu
- wyjście: Ostatnia strona staje, EPISODE TWO wyskakuje na papierowej sprężynce; kartka pod spodem jest pusta
- OK

## 4. d_cztery — skok: ta sama okładka, teraz w dłoniach człowieka przy okienku

- wejście: Lucas (bez podpisu) już trzyma okładkę na ladzie i odrywa róg ONE; naklejka puszcza z trzaskiem
- wyjście: ostatnia, największa pieczątka spada na okładkę i okładka zwija się jak naleśnik na przedramionach Lucasa
- OK

## 5. d_pytanie — skok: ta sama naklejka, powiększona na całą scenę

- wejście: Spod krzywego FOUR już wystaje róg ONE
- wyjście: oba rogi naklejki ONE odskakują naraz; Lucas zastyga z dłońmi na dwóch końcach okładki, muzyka milczy
- OK

## 6. d_tytul — skok: pstryknięcie rogu naklejki staje się stuknięciem drzwi

- wejście: Skrzydło ogromnych drzwi domyka się, a tytuł wisi na nim na dwóch gwoździach i jeszcze się kołysze
- wyjście: Tytuł zrywa się z drugiego gwoździa i spada na marmur jeszcze pod ostatnimi słowami, bez pauzy po kwestii
- OK
