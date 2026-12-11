# Uwagi reżysera 11.12.2026 — dom w Omaha, okno z Warrenem

| Uwaga reżysera | Co zmienione | Ujęcia |
|---|---|---|
| „masz po prostu te okno z Warrenem przesunąć w miejsce tego niebieskiego […], bo nie może być coś takiego, że nachodzi okno na okno” | `DOM_WB_OKNO` = trzecie okno piętra (440, 200, 540, 300); okna arkusza w jednej liście `DOM_WB_OKNA`, bez podwójnego okna; wnętrze za oknem dopasowane do kwadratowego okna; dłoń i obrączki w `obraczki` przesunięte do środka węższego okna | wszystkie z domem: b_dom, b_pytanie, b_why, dom_b, cena_znasz, najbogatszy_b, zostal, b_koniec, obraczki |
| „Dlaczego tutaj podświetliłeś ramę okna? Ono ma być tak jak te ramy obok […], a nie, że ona jest też podświetlona i ma inny kolor” | krzyż ramy był osobnym wycinkiem na wierzchu, bez nocnego przyciemnienia, a brzeg otworu świecił jasnym rąbkiem (silnik: Pillow drugi raz mnoży kolor przez alfę przy skalowaniu RGBA). Teraz w domu jest wycięty większy prostokąt, a ramę z krzyżem kładzie łata tej samej ściany (`zestaw_wb.okno_dom_wb`, mipmapy RGBa, ten sam `tint`, `z=1`); szyba to samo szkło w czterech szybkach, bez krzyża i bez rąbka | b_dom, b_why, b_koniec, obraczki (okno z otworem) |
| „Trochę bardziej odznacz, że się świeci w tym pokoju” | poświata w pokoju nocą 0,35 → 0,8 (`scena.omaha_sc`); rama zostaje w świetle ściany | b_dom |

Wytyczne: 1.29 — „Elementy arkusza nie nachodzą na siebie”, „Otwór wygląda jak to samo okno obok”; wiersz w „Skąd te zasady”.

Kontrole po zmianach (11.12): ruch 0 błędów w 9 ujęciach z domem (b_dom także po rozjaśnieniu pokoju); układ 0 błędów (b_pytanie, dom_b, cena_znasz, zostal, b_koniec, obraczki; cały film 68 ujęć, 0); krawędzie (`kontrola_ujec`) OK w 9 ujęciach; ciągłość całego filmu 0 błędów.
