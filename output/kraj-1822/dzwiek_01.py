"""Dźwięk pierwszego ujęcia (nagrania.py). Dziura w mapie = słychać dżunglę; pałac wraca na miejsce, dżungla milknie."""
import ujecie_01 as U


def dz_zap_idea(S):
    from dzwieki import cykady, dzwon, komar, papier, pop, rzecz, skrzyp, stuk, swist
    for i in range(18):  # dalekie kopyta
        S.dodaj(rzecz("stuk_jasny", stuk(420 if i % 2 else 360, 0.05), nr=14 + i % 2), 0.2 + i * 0.36 + (0.10 if i % 2 else 0), 0.028, 1100)
    S.dodaj(dzwon(196, 3.2, 1.3), 0.02, 0.11, -200)
    # mapa z wałka, odbicie
    S.dodaj(papier(0.36), 0.02, 0.40, U.MX)
    S.dodaj(swist(0.32, 500, 3000), 0.04, 0.40, U.MX)
    S.dodaj(stuk(130, 0.22), U.ROZW, 0.62, U.MX)
    S.dodaj(stuk(190, 0.10), U.ROZW + 0.13, 0.20, U.MX)
    # lupa
    S.dodaj(swist(0.22, 900, 3600), 0.86, 0.20, 960)
    S.dodaj(dzwon(2093, 0.5, 9), 1.12, 0.09, 960)
    # „pay”: ręce z banknotami
    for _, x, od, _s in U.KL:
        S.dodaj(swist(0.18, 900, 5200), U.PLACI + od, 0.26, x)
        S.dodaj(papier(0.09), U.PLACI + od + 0.11, 0.24, x)
    S.dodaj(dzwon(1568, 0.9, 5), U.PLACI + 0.12, 0.16)
    S.dodaj(dzwon(2093, 0.9, 5), U.PLACI + 0.20, 0.16)
    # pałac się odkleja, spada na jeden róg, kołysze się
    S.dodaj(rzecz("rozdarcie", papier(0.3)), U.ODKL - 0.28, 0.34, U.PX)
    S.dodaj(stuk(150, 0.16), 3.80, 0.50, U.ZX)
    for j, g in enumerate((0.16, 0.11, 0.07)):
        S.dodaj(skrzyp(300 - 20 * j, 0.14), 3.95 + j * 0.24, g, U.ZX)
    # dżungla słyszalna tylko przez dziurę, komar wylatuje i milknie przy lądowaniu
    S.dodaj(cykady(U.CHLAST - 3.60), 3.60, 0.20, U.PX)
    S.dodaj(komar(U.SIADA - 3.98), 3.98, 0.18, 560)
    # łapie i zatrzaskuje
    S.dodaj(swist(0.2, 400, 2600), 4.62, 0.28, 400)
    S.dodaj(swist(0.2, 700, 4200), 4.86, 0.55, 460)
    S.dodaj(stuk(92, 0.32), U.CHLAST, 1.0, U.PX)
    S.dodaj(papier(0.12), U.CHLAST, 0.40, U.PX)
    S.dodaj(pop(520), U.CHLAST + 0.34, 0.10, U.HX)
