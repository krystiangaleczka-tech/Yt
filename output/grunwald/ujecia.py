"""Ujęcia Shortsa „Grunwald 1410”: funkcja `s_<klucz>(st, t, T)` na ujęcie (t — sekundy od początku ujęcia, T — długość).

Każde ujęcie ma w docstringu listę elementów z opisu i kwestii (CLAUDE.md, Wytyczne 0.1), a wydarzenia stoją na słowach
lektora: `sl("słowo")` daje chwilę, w której lektor je mówi (znaczniki słów z nagrania), `po_kw()` — pauzę po kwestii.
"""
import math

import zestaw_gr as J
from scena_gr import (KWESTIA, P, Z0, back, blysk, chmury_przod, clamp, ease, ease_out, glowa, jezdziec, kam, lalka, lerp, mapa, noise,  # noqa: F401
                      po_kw, pr, przod, scena_pola, settle, sl, swiatlo, wysun, zawieszka)
from zestaw_gr import mp

WSZYSTKIE = ("polska", "mazowsze", "chelmno", "pomorze", "prusy", "litwa")


def _kepa(st, t, lon, lat, v, w=56, k=1.0, z=0.6):
    """Kępa lasu na mapie: stoi bliżej niż lalki za nią (wyskakują zza niej)."""
    x, y = mp(lon, lat)
    Z0.rise(st, J.las_kepka(v), x, y, P.mapa, k, t, 200 + v, w=w, anchor=(0.5, 1.0), shadow=(2, 3, 3, 0.35), z=z, wob=0.2)


def s_zaproszenie(st, t, T):
    """Elementy (opis + kwestia): kurtyna rozsuwa się na mapę (render) · Mazowsze, Prusy z lasami, Bałtyk, napisy MASOVIA,
    PRUSSIA, BALTIC SEA · „1226” — zawieszka z rokiem · „Polish prince” — Konrad wysuwa się zza kępy na Mazowszu i macha na
    zachód · „German knights” — trzech krzyżaków zjeżdża na nitkach na ziemię chełmińską, z nimi kufer · „fight” — rycerze
    unoszą miecze · „pagan neighbours” — dwaj Prusowie wyskakują zza lasu z maczugami, potem chowają się · GAG „never left”:
    kufer się otwiera, wyskakuje zameczek na sprężynie (BOING), Konrad zastyga, tabliczka „?!”."""
    kam(st, t, T, *mp(20.1, 53.55), 1.32, side=1, x1=mp(20.0, 53.5)[0], m1=1.4)
    swiatlo(st, t)
    mapa(st, t, WSZYSTKIE, napisy=[("MASOVIA", 21.0, 52.2, 100), ("PRUSSIA", 21.35, 54.3, 100), ("BALTIC SEA", 17.6, 55.95, 88),
                                   ("LITHUANIA", 23.2, 55.95, 72)])
    _kepa(st, t, 21.35, 52.75, 0, w=66)
    _kepa(st, t, 20.5, 53.95, 1)
    _kepa(st, t, 21.9, 53.9, 2)
    _kepa(st, t, 22.3, 54.65, 3, w=46)
    zawieszka(st, t, "1226", *mp(16.9, 54.9), sl("1226") - 0.3, dur=sl("invited") - sl("1226") + 0.1, size=44, p=P.mapa + 0.05)
    # Konrad
    kx, ky = mp(21.35, 52.78)
    k_kon = pr(t, sl("Polish") - 0.25, 0.6)
    t_inv = sl("invited")
    machanie = 0.0 if t < t_inv else (-120 + 30 * math.sin((t - t_inv) * 9)) * (1 - pr(t, t_inv + 1.4, 0.4))
    zastyga = t >= sl("never")
    lalka(st, t, "konrad", kx, ky, h=98, p=P.mapa + 0.005, k=k_kon, flip=-1, rece=(machanie if not zastyga else -20, 8), z=0.3,
          lean=-6 * pr(t, sl("never"), 0.15) if zastyga else 0.0)
    if t >= sl("left"):
        gx, gy = glowa("konrad", kx, ky, 98, -1)
        zawieszka(st, t, "?!", gx, gy - 56, sl("left") + 0.1, size=40, p=P.mapa + 0.05, drop=200)
    # GAG: Konrad wita gości (zawieszka „WELCOME!” na słowie „invited”)
    zawieszka(st, t, "WELCOME!", kx - 70, ky - 190, t_inv + 0.1, dur=1.5, size=30, p=P.mapa + 0.05, drop=220)
    # krzyżacy zjeżdżają na nitkach na ziemię chełmińską
    t_g = sl("German") - 0.2
    miecze = pr(t, sl("fight") - 0.1, 0.35)
    for n, (lon, lat) in enumerate(((18.55, 53.3), (18.95, 53.2), (19.35, 53.32))):
        x, y = mp(lon, lat)
        zj = pr(t, t_g + 0.15 * n, 0.8)
        reka = lerp(10, -150, ease(miecze)) if n != 1 else lerp(10, -40, ease(miecze))
        lalka(st, t, "krzyzak", x, y, h=92, p=P.mapa + 0.004, zjazd=zj, flip=1, rece=(reka, 6),
              trzyma=(J.rek("miecz"), 58, (0.5, 0.9), 0, True) if n != 1 else None, z=0.25 + 0.01 * n)
        if zj >= 1:  # lądowanie na mapie: kłąb kurzu spod stóp
            u = pr(t, t_g + 0.15 * n + 0.8, 0.6)
            if 0 < u < 1:
                st.put(J.rek("kurz"), x, y + 4, P.mapa + 0.007, h=22 + 22 * u, anchor=(0.5, 1.0), alpha=0.75 * (1 - u), shadow=None, z=0.4)
    # kufer (zjeżdża razem z rycerzami) i gag: zameczek na sprężynie
    kfx, kfy = mp(18.95, 53.02)
    t_nev = sl("never")
    otw = t >= t_nev
    Z0.hang(st, J.kufer(otw), kfx, kfy - 32, P.mapa + 0.006, pr(t, t_g + 0.3, 0.8), t, 77, h=32, drop=300, sway=0.4, z=0.35,
            string=not otw, shadow=(2, 3, 3, 0.4))
    if otw:
        ks = back(pr(t, t_nev, 0.45), 2.6)
        sp_h = 44 * ks
        st.put(J.sprezyna(), kfx, kfy - 18, P.mapa + 0.006, h=max(2.0, sp_h), anchor=(0.5, 1.0), z=0.33, shadow=None)
        st.put(J.zameczek(), kfx, kfy - 16 - sp_h, P.mapa + 0.006, h=60 * clamp(ks, 0.05, 1.3), anchor=(0.5, 1.0), z=0.34,
               rot=6 * math.sin((t - t_nev) * 14) * math.exp(-(t - t_nev) * 3), shadow=(2, 3, 3, 0.4))
        zawieszka(st, t, "BOING!", kfx - 50, kfy - 190, t_nev + 0.05, dur=1.0, size=30, p=P.mapa + 0.05, drop=150)
    # Prusowie wyskakują zza lasu i chowają się
    t_pag = sl("pagan") - 0.2
    for n, (key, lon, lat) in enumerate((("prus", 20.5, 54.0), ("prus2", 21.9, 53.95))):
        x, y = mp(lon, lat)
        kp = pr(t, t_pag + 0.12 * n, 0.5)
        sink = pr(t, sl("neighbours") + 0.7 + 0.1 * n, 0.5)
        lalka(st, t, key, x, y, h=86, p=P.mapa + 0.003, k=kp, sink=sink, flip=-1,
              rece=(-130 + 25 * math.sin(t * 11 + n), 10), trzyma=(J.rek("maczuga"), 40, (0.5, 0.85), 0, True), z=0.2)
    # tło: mewa leci nad Bałtykiem (gag w tle)
    u = pr(t, 1.2, 5.5)
    if 0 < u < 1:
        bx, by = lerp(-60, 780, u), mp(17.5, 56.2)[1] - 40 * math.sin(u * 6)
        st.put(Z0.bird(int(t * 8) % 2), bx, by, P.mapa + 0.08, h=20, anchor=(0.5, 0.5), shadow=(6, 10, 6, 0.3), z=0.9)
    chmury_przod(st, t)


def s_panstwo(st, t, T):
    """Elementy: kamera odjeżdża nad Prusy · „built a state” — biały arkusz Zakonu z czarnymi krzyżami kładzie się pasami
    na Prusy i ziemię chełmińską · „largest castle” — Malbork wyrasta nad Nogatem i rośnie · GAG: wieża uderza o lambrekin
    ramy (BONK, gwiazdki), zamek kurczy się zawstydzony do zwykłej wielkości · „grabbed Gdańsk” — krzyżak zarzuca linę na
    Gdańsk i ciągnie go do siebie, biały arkusz kładzie się na Pomorze."""
    kam(st, t, T, *mp(19.6, 53.95), 1.5, side=-1, x1=mp(19.4, 53.85)[0], y1=mp(19.4, 53.85)[1], m1=1.32)
    swiatlo(st, t)
    t_b, t_c, t_g = sl("built"), sl("largest"), sl("grabbed")
    zak = {"prusy": pr(t, t_b, 1.0), "chelmno": pr(t, t_b + 0.4, 0.5), "pomorze": pr(t, t_g + 0.35, 0.7)}
    mapa(st, t, WSZYSTKIE, zakon=zak, napisy=[("PRUSSIA", 21.35, 54.3, 100), ("BALTIC SEA", 17.6, 55.95, 88)])
    _kepa(st, t, 22.3, 54.65, 3, w=46)
    # Malbork rośnie, aż wieża uderzy w lambrekin; potem kurczy się do zwykłej wielkości
    mx_, my_ = mp(19.2, 53.95)
    sx, sy = st.cam.screen(mx_, my_, P.mapa + 0.006)
    g = st.cam.mag(P.mapa + 0.006)
    h_max = (sy - 136) / g
    rost = pr(t, t_c - 0.1, 0.9)
    t_bonk = t_c + 0.8
    h = lerp(10, h_max, ease_out(rost))
    rot = 0.0
    if t >= t_bonk:
        u = t - t_bonk
        skurcz = ease(pr(t, t_bonk + 0.55, 0.45))
        h = lerp(h_max * (1 - 0.06 * math.exp(-u * 6) * abs(math.sin(u * 18))), 96, skurcz)
        rot = (4.0 * ease_out(pr(t, t_bonk, 0.25)) + 1.5 * math.sin(u * 16) * math.exp(-u * 4)) * (1 - skurcz)
    if rost > 0:
        st.put(J.malbork(), mx_, my_, P.mapa + 0.006, h=h, anchor=(0.5, 1.0), rot=rot, z=0.5, shadow=(3, 5, 5, 0.4))
    if t_bonk <= t < t_bonk + 1.2:
        top_x, top_y = mx_, my_ - h_max
        blysk(st, top_x, top_y + 10, P.mapa + 0.01, t, t_bonk, r=120)
        for n in range(3):
            a = (t - t_bonk) * 5 + n * 2.1
            st.put(Z0.prop("gwiazdka"), top_x + math.cos(a) * 30, top_y + 30 + math.sin(a) * 9, P.mapa + 0.01, h=max(0.5, 18 * (1 - pr(t, t_bonk + 0.7, 0.4))),
                   anchor=(0.5, 0.5), rot=t * 200 + n * 40, shadow=(2, 3, 3, 0.35), z=0.7)
        zawieszka(st, t, "BONK!", top_x + 80, top_y + 36, t_bonk, dur=0.9, size=34, p=P.mapa + 0.05, drop=160)
    # Gdańsk i lina: krzyżak na wybrzeżu Prus ciągnie miasto do siebie
    gx, gy = mp(18.6, 54.38)
    ciag = pr(t, t_g + 0.2, 0.9)
    dx = 26 * ease(ciag) + (1.5 * math.sin(t * 40) if 0 < ciag < 1 else 0)
    st.put(J.gdansk(), gx + dx, gy + 8, P.mapa + 0.006, h=62, anchor=(0.5, 1.0), z=0.45, shadow=(2, 3, 3, 0.4))
    zawieszka(st, t, "HEY!", gx + dx - 40, gy - 110, t_g + 0.3, dur=1.1, size=30, p=P.mapa + 0.05, drop=200)
    kx, ky = mp(19.85, 54.35)
    kz = pr(t, t_g - 0.7, 0.6)
    reka = lalka(st, t, "krzyzak", kx, ky, h=100, p=P.mapa + 0.006, k=kz, flip=-1, lean=-12 * ease(ciag), rece=(70, 50), z=0.55)
    if reka and t >= t_g:
        rzut = pr(t, t_g, 0.25)
        ex, ey = lerp(reka[0], gx + dx + 14, ease(rzut)), lerp(reka[1], gy - 24, ease(rzut))
        st.line([(reka[0], reka[1]), ((reka[0] + ex) / 2, max(reka[1], ey) + 10 * (1 - ciag)), (ex, ey)], P.mapa + 0.006, width=3.2,
                color=(186, 150, 96), alpha=0.95, z=0.56)
    chmury_przod(st, t)


def s_slub(st, t, T):
    """Elementy: kamera odjeżdża na całą mapę: Polska, Litwa, białe Prusy między nimi · „queen” — Jadwiga wysuwa się na
    Polsce (podpis JADWIGA) · „ruler of Lithuania” — Jagiełło wysuwa się na Litwie (podpis JOGAILA) · GAG po kwestii: arkusze
    Polski i Litwy dosuwają się do siebie, nad granicą zjeżdża wstęga JUST MARRIED · krzyżak w Prusach ściśnięty między nimi:
    kropla potu i tabliczka UH-OH."""
    kam(st, t, T, *mp(21.6, 53.5), 1.3, side=1, x1=mp(21.8, 53.4)[0], y1=mp(21.8, 53.4)[1], m1=1.1)
    swiatlo(st, t)
    t_q, t_r = sl("queen"), sl("ruler")
    g0 = po_kw(-0.2)
    zbl = ease(pr(t, g0, 0.5))
    x0, y0 = J.MAPA_XY
    w = J.MAPA_W * J.MAPA_S
    # mapa: Prusy, Pomorze i ziemia chełmińska już białe (stały arkusz), Polska i Litwa osobno — dosuwają się do siebie
    zak = {"prusy": 1.0, "chelmno": 1.0, "pomorze": 1.0}
    mapa(st, t, ("chelmno", "pomorze", "prusy"), zakon=zak, napisy=[("BALTIC SEA", 18.6, 55.95, 88)])
    for i, name in enumerate(("polska", "mazowsze")):
        st.put(J.kraina(name), x0 + 6 * zbl, y0 - 4 * zbl, P.mapa, w=w, anchor=(0, 0), shadow=(2, 3, 3, 0.35), z=0.01 * i)
    st.put(J.kraina("litwa"), x0 - 7 * zbl, y0 + 3 * zbl, P.mapa, w=w, anchor=(0, 0), shadow=(2, 3, 3, 0.35), z=0.02)
    for txt, lon, lat, size, d in (("POLAND", 20.6, 51.0, 120, (6, -4)), ("LITHUANIA", 24.5, 53.75, 70, (-7, 3))):
        x, y = mp(lon, lat)
        st.put(J.napis_mapy(txt, size), x + d[0] * zbl, y + d[1] * zbl, P.mapa, h=size * 1.5 * J.MAPA_S, anchor=(0.5, 0.5),
               shadow=(1, 2, 2, 0.3), z=0.4)
    _kepa(st, t, 20.0, 52.2, 4, w=62)
    _kepa(st, t, 25.0, 54.75, 5, w=66)
    jx, jy = mp(20.0, 52.25)
    lalka(st, t, "jadwiga", jx + 6 * zbl + 16 * zbl, jy - 4 * zbl, h=112, p=P.mapa + 0.004, k=pr(t, t_q - 0.25, 0.6), flip=1,
          rece=(-30 * zbl, 6), z=0.5)
    lx, ly = mp(25.0, 54.8)
    lalka(st, t, "jogaila", lx - 7 * zbl - 16 * zbl, ly + 3 * zbl, h=116, p=P.mapa + 0.004, k=pr(t, t_r - 0.25, 0.6), flip=-1,
          rece=(-30 * zbl, 6), z=0.5)
    zawieszka(st, t, "JADWIGA", jx - 4, jy + 18, t_q, size=28, p=P.mapa + 0.05, drop=300)
    zawieszka(st, t, "JOGAILA", lx - 6, ly - 140, t_r, size=28, p=P.mapa + 0.05, drop=300)
    # GAG: serca unoszą się nad Jadwigą i Jagiełłą
    if t > g0 + 0.1:
        for n, (hx0, hy0) in enumerate(((jx + 22, jy - 130), (lx - 22, ly - 135), (jx + 40, jy - 150), (lx - 40, ly - 150))):
            u = pr(t, g0 + 0.1 + 0.18 * n, 1.3)
            if 0 < u < 1:
                st.put(J.serce(), hx0 + 8 * math.sin(u * 9 + n), hy0 - 60 * u, P.mapa + 0.06, h=14 + 10 * back(min(1.0, u * 3), 2),
                       anchor=(0.5, 0.5), alpha=1 - pr(u, 0.75, 0.25), shadow=(2, 3, 3, 0.3), z=0.8)
    # wstęga nad granicą Polski i Litwy
    wx, wy = mp(23.25, 52.35)
    Z0.hang(st, J.wstega("JUST MARRIED"), wx, wy - 80, P.mapa + 0.05, pr(t, g0 + 0.1, 0.7), t, 301, h=84, drop=420, sway=1.0,
            strings=(0.15, 0.85), shadow=(4, 6, 6, 0.4))
    # krzyżak w Prusach: pot i UH-OH
    kx, ky = mp(21.2, 54.1)
    lalka(st, t, "krzyzak", kx, ky, h=100, p=P.mapa + 0.004, k=1.0, flip=1, rece=(10, 6), z=0.45,
          lean=-3 * math.sin(max(0.0, t - g0) * 20) * (1 - pr(t, g0 + 0.6, 0.4)) if t > g0 else 0.0)
    if t > g0 + 0.3:
        hx, hy = glowa("krzyzak", kx, ky, 100)
        u = pr(t, g0 + 0.3, 0.8)
        st.put(J.rek("kropla"), hx + 22, hy + 14 + 30 * ease(u), P.mapa + 0.006, h=16, anchor=(0.5, 0.5), alpha=1 - pr(u, 0.85, 0.15),
               shadow=(1, 2, 2, 0.3), z=0.6)
        zawieszka(st, t, "UH-OH", hx - 4, hy - 58, g0 + 0.4, size=34, p=P.mapa + 0.05, drop=200)
    chmury_przod(st, t)


# ---------- pole pod Grunwaldem ----------

def _rzedy(st, t, strona, x, y0, k, n=5, w=430, warstwy=3, seed=0, tint=None, przesun=0.0):
    """Rzędy wojska jednej strony: od najdalszego (mniejszy, wyżej) do najbliższego; wysuwają się zza pola po kolei."""
    for j in range(warstwy):
        p = 0.58 + 0.05 * j
        sc = 0.62 + 0.19 * j
        Z0.rise(st, J.rzad_wojska(strona, n, w, 300, seed + j), x + (12 * j - 10) * (1 if strona == "zakon" else -1) + przesun, y0 + 46 * j,
                p, clamp(k * 3 - j * 0.6), t, 300 + j + seed, w=w * sc, anchor=(0.5, 1.0), wob=0.4, lift=220, tint=tint,
                shadow=(4, 4, 6, 0.3))


def s_grunwald(st, t, T):
    """Elementy: mapa schodzi, dekoracja pola buduje się (niebo, wzgórza, las, pole) · „1410” — zawieszka „GRUNWALD · 1410”
    · „lined up” — zza lewej krawędzi pola wyłaniają się rzędy krzyżaków z wielką chorągwią Zakonu, zaraz potem z prawej Polacy
    i Litwini z chorągwiami z orłem i Pogonią · „biggest battles” — kamera odjeżdża na potęgę, chorągwie łopoczą · gag w tle:
    spóźniony krzyżak biegnie dogonić swoich."""
    kam(st, t, T, 360, 600, 1.28, side=-1, y1=590, m1=1.0, ease_fn=lambda k: ease(clamp((k - 0.45) / 0.55)))
    swiatlo(st, t)
    scena_pola(st, t, "dzien", budowa=t)
    t_l = sl("lined")
    kz, kp = pr(t, t_l - 0.3, 1.0), pr(t, t_l + 0.25, 1.0)
    # chorągwie za rzędami
    for x, herb, kol, k, ph in ((150, "mistrz", BIEL_, kz, 0), (470, "orzel", J.CZERWIEN, kp, 1), (610, "pogon", (150, 34, 36), kp, 2)):
        wysun(st, J.choragiew(herb, kol), x, 760, 0.6, k, t, 400 + ph, h=300, anchor=(0.06, 1.0), wob=1.2, lift=320,
                rot=2 * math.sin(t * 3 + ph))
    _rzedy(st, t, "zakon", 170, 742, kz, seed=1)
    _rzedy(st, t, "polska", 520, 742, kp, n=3, w=260, seed=4)
    _rzedy(st, t, "litwa", 640, 742, kp, n=3, w=260, seed=7, przesun=-10)
    zawieszka(st, t, "GRUNWALD · 1410", 360, 250, sl("1410") - 0.2, size=40, p=0.7)
    # spóźniony krzyżak (gag w tle)
    t_b = sl("biggest")
    if t > t_b - 0.4:
        x = lerp(-40, 190, pr(t, t_b - 0.5, 2.0))
        lalka(st, t, "krzyzak", x, 870, h=150, p=0.84, flip=1, hop=10, rece=(30 * math.sin(t * 14), -30 * math.sin(t * 14)), z=0.1)
        zawieszka(st, t, "WAIT!", x + 30, 640, t_b - 0.2, dur=1.6, size=30, p=0.86, drop=200)
    przod(st, t)


BIEL_ = J.BIEL


def s_miecze(st, t, T):
    """Elementy: wzgórze z namiotem króla i chorągwią z orłem · Jagiełło w zbroi i koronie (podpis KING JOGAILA), sekretarz
    Oleśnicki w czarnej sutannie · „sent” — z lewej wchodzi dwóch heroldów z nagimi mieczami · „two swords” — unoszą miecze,
    błysk · „insult” — zadzierają nosy · „said thanks” — król bierze oba miecze, tabliczka „THANKS!” · GAG: król podaje miecze
    sekretarzowi, ten ugina się pod ich ciężarem, tabliczka „OOF”."""
    kam(st, t, T, 380, 600, 1.12, side=1, x1=340, m1=1.18)
    swiatlo(st, t)
    scena_pola(st, t, "dzien", wzgorze_srodek=(470, 900, (120, 140, 80)), slonce_xy=(160, 220))
    st.put(J.namiot(), 520, 690, 0.64, h=250, anchor=(0.5, 1.0), shadow=(4, 5, 8, 0.35))
    wysun(st, J.choragiew("orzel", J.CZERWIEN), 650, 720, 0.65, 1.0, t, 410, h=300, anchor=(0.06, 1.0), wob=1.0, lift=300,
            rot=2 * math.sin(t * 3))
    t_s, t_2, t_i, t_th = sl("sent"), sl("two"), sl("insult"), sl("thanks")
    t_gag = po_kw(-0.1)
    # heroldowie
    unies = ease(pr(t, t_2 - 0.1, 0.35))
    oddane = t >= t_th
    for n, key in enumerate(("herold1", "herold2")):
        x = lerp(-120 - 90 * n, 190 - 110 * n, ease(pr(t, t_s - 0.6 + 0.15 * n, 1.1)))
        lean = -9 * ease(pr(t, t_i - 0.1, 0.3)) * (1 - pr(t, t_th, 0.4))
        reka = lerp(30, -150, unies) if not oddane else lerp(-150, 20, pr(t, t_th, 0.4))
        dl = lalka(st, t, key, x, 800, h=240, p=0.8, flip=1, rece=(reka, 10), lean=lean, hop=6 if x < 180 - 110 * n else 0,
                   trzyma=None if oddane else (J.rek("miecz"), 150, (0.5, 0.92), 0, True), z=0.1 * n)
        if dl and not oddane and t_2 <= t < t_2 + 0.5:
            blysk(st, dl[0] + 8, dl[1] - 110, 0.82, t, t_2 + 0.05 * n, r=120)
    zawieszka(st, t, "HMPH!", 150, 380, t_i - 0.1, dur=1.2, size=32, p=0.85, drop=200)
    # król
    kx = 470
    if not oddane:
        krol_rece = (-10, 6)
        tr_p = tr_t = None
    elif t < t_gag:
        krol_rece = (-60, -40)
        tr_p, tr_t = (J.rek("miecz"), 150, (0.5, 0.92), 0, True), (J.rek("miecz"), 150, (0.5, 0.92), 0, True)
    else:
        krol_rece = (lerp(-60, 70, pr(t, t_gag, 0.3)), lerp(-40, 50, pr(t, t_gag, 0.3)))
        tr_p = tr_t = None
    flip_k = -1 if t < t_gag else 1
    lalka(st, t, "jagiello", kx, 790, h=260, p=0.78, flip=flip_k, rece=krol_rece, trzyma=tr_p, trzyma_tyl=tr_t, z=0.2)
    zawieszka(st, t, "KING JOGAILA", kx, 330, 0.3, dur=2.0, size=28, p=0.85, drop=260)
    if oddane:
        gx, gy = (kx - 10, 400)
        zawieszka(st, t, "THANKS!", gx - 70, gy - 70, t_th + 0.1, dur=t_gag - t_th + 0.2, size=34, p=0.85, drop=200)
    # sekretarz: dostaje oba miecze i ugina się
    ox = 610
    if t < t_gag + 0.15:
        lalka(st, t, "olesnicki", ox, 796, h=220, p=0.76, flip=-1, rece=(-10, 6), z=0.15)
    else:
        u = t - t_gag - 0.15
        ugn = ease(pr(t, t_gag + 0.15, 0.25))
        lalka(st, t, "olesnicki", ox - 10 * ugn, 796, h=220, p=0.76, flip=-1, rece=(-40 + 20 * math.sin(u * 8), -30), lean=-14 * ugn
              + 7 * math.sin(u * 7), sink=0.12 * ugn, trzyma=(J.rek("miecz"), 120, (0.5, 0.92), 70, True),
              trzyma_tyl=(J.rek("miecz"), 120, (0.5, 0.92), 80, True), z=0.15)
        zawieszka(st, t, "OOF", ox - 40, 380, t_gag + 0.3, size=34, p=0.85, drop=200)
    przod(st, t, y=940)


def s_upal(st, t, T):
    """Elementy: rzędy krzyżaków w hełmach garnczkowych na polu · słońce na nitce zjeżdża niżej i rośnie, niebo żółknie ·
    „full armour” — z hełmów unosi się para · „for hours” — z góry zjeżdża klepsydra i się obraca · GAG: środkowy rycerz
    sztywno przewraca się do tyłu (CLONK), tabliczka „HOT!”."""
    kam(st, t, T, 360, 560, 1.08, side=-1, x1=390, m1=1.14)
    swiatlo(st, t, grade=(1.04, 1.0, 0.9))
    gr = ease(pr(t, 0.1, 1.2))
    scena_pola(st, t, "upal", slonce_xy=(lerp(560, 520, gr), lerp(170, 240, gr)), slonce_h=lerp(110, 230, gr))
    wysun(st, J.choragiew("krzyz", J.BIEL), 110, 700, 0.6, 1.0, t, 420, h=300, anchor=(0.06, 1.0), wob=0.4, lift=300, rot=1.0 * math.sin(t))
    _rzedy(st, t, "zakon", 250, 700, 1.0, n=6, w=520, seed=11)
    _rzedy(st, t, "zakon", 560, 700, 1.0, n=4, w=360, seed=15)
    t_a, t_h = sl("armour"), sl("hours")
    t_gag = po_kw(-0.15)
    for n, x in enumerate((150, 360, 570)):
        lean = 0.0
        if n == 1 and t >= t_gag:
            lean = -82 * ease(pr(t, t_gag + 0.15, 0.4)) + 4 * math.sin((t - t_gag) * 30) * (1 - pr(t, t_gag, 0.15))
        lalka(st, t, "krzyzak", x, 830, h=280, p=0.8, flip=1 if n < 2 else -1, rece=(8, 4), lean=lean, z=0.1 * n)
        # para z hełmu
        if t >= t_a:
            for m in range(3):
                u = ((t - t_a) * 0.8 + m / 3 + n * 0.17) % 1.0
                st.put(J.rek("para"), x + 10 * math.sin(u * 6 + n), 830 - 270 - u * 120, 0.82, h=40 + 30 * u, anchor=(0.5, 0.5),
                       alpha=0.8 * (1 - u) * pr(t, t_a, 0.3), shadow=None, z=0.5)
    # GAG: na słowie „sun” z góry spada jajko na hełm lewego rycerza i smaży się (SIZZLE w dźwięku)
    t_e = sl("sun") - 0.2
    if t >= t_e:
        hx, hy = glowa("krzyzak", 150, 830, 280)
        u = pr(t, t_e, 0.45)
        if u < 1:
            st.put(J.jajko(), hx, lerp(130, hy - 6, u * u), 0.82, h=26, anchor=(0.5, 1.0), shadow=(2, 3, 3, 0.35), z=0.6)
        else:
            st.put(J.jajko(True), hx, hy + 4, 0.82, h=22, anchor=(0.5, 1.0), shadow=None, z=0.6, rot=2 * math.sin(t * 20))
            for m in range(2):
                uu = ((t - t_e) * 1.4 + m / 2) % 1.0
                st.put(J.rek("para"), hx + 8 * m - 4, hy - 10 - 40 * uu, 0.83, h=20 + 14 * uu, anchor=(0.5, 0.5), alpha=0.7 * (1 - uu),
                       shadow=None, z=0.61)
    Z0.hang(st, J.rek("klepsydra"), 600, 250, 0.84, pr(t, t_h - 0.3, 0.8), t, 431, h=90, drop=400, rot0=180 * ease(pr(t, t_h + 0.4, 0.5)),
            shadow=(4, 6, 6, 0.4))
    if t >= t_gag + 0.45:
        zawieszka(st, t, "CLONK", 300, 620, t_gag + 0.45, size=32, p=0.86, drop=150)
        zawieszka(st, t, "HOT!", 420, 330, t_gag + 0.6, size=40, p=0.86, drop=220)
    przod(st, t, y=960, kolor=(150, 140, 70))


def s_pogon(st, t, T):
    """Elementy: pole w pełnym słońcu, kurz · „fled” — litewscy jeźdźcy z Pogonią zawracają i galopują w prawo za kadr ·
    „chased them” — krzyżacy na koniach gonią ich, jeden unosi tabliczkę „WE WON!” · „came back” — Litwini wpadają z powrotem
    z prawej, za nimi polska chorągiew; krzyżacy hamują · GAG: tabliczka obraca się na „UH-OH”."""
    kam(st, t, T, 360, 600, 1.05, side=1)
    swiatlo(st, t)
    scena_pola(st, t, "dzien", slonce_xy=(130, 200))
    t_f, t_c, t_b = sl("fled"), sl("chased"), sl("came")
    # Litwini: stoją, zawracają i uciekają w prawo; potem wracają z prawej
    for n in range(3):
        y = 800 + 30 * n
        p = 0.74 + 0.03 * n
        if t < t_b - 0.1:
            x = lerp(420 + 70 * n, 920 + 70 * n, ease(pr(t, t_f - 0.1 + 0.12 * n, 1.3)))
            galop = 1.0 if t > t_f - 0.1 + 0.12 * n else 0.0
            flip = 1
        else:
            x = lerp(900 + 60 * n, 470 + 70 * n, ease_out(pr(t, t_b - 0.1 + 0.1 * n, 0.9)))
            galop = 1.0 - pr(t, t_b + 0.8 + 0.1 * n, 0.3)
            flip = -1
        jezdziec(st, t, "litwin", x, y, h=150, p=p, flip=flip, masc="gniady", czaprak=((150, 34, 36), "pogon"), galop=galop,
                 rece=(-60, 20), z=0.1 * n)
    if t >= t_b - 0.1:
        wysun(st, J.choragiew("orzel", J.CZERWIEN), lerp(900, 640, ease_out(pr(t, t_b, 0.9))), 760, 0.7, 1.0, t, 440, h=280,
                anchor=(0.06, 1.0), wob=1.5, lift=0, rot=3 * math.sin(t * 5))
    # krzyżacy gonią i hamują
    zn = t >= t_b + 0.5
    for n in range(2):
        y = 790 + 34 * n
        x = lerp(-200 - 90 * n, 200 + 120 * n, ease(pr(t, t_c - 0.3 + 0.12 * n, 1.8)))
        galop = (1.0 if t > t_c - 0.3 + 0.12 * n else 0.0) * (1 - pr(t, t_b + 0.2, 0.4))
        trz = None
        if n == 1:
            napis = "UH-OH" if zn else "WE WON!"
            sxk = abs(math.cos(math.pi * pr(t, t_b + 0.3, 0.4))) if t_b + 0.3 <= t < t_b + 0.7 else 1.0
            trz = (J.tabliczka_kij(napis), 210, (0.5, 0.96), 0, False)
            if sxk < 0.99:
                trz = None
                saddle = jezdziec(st, t, "krzyzak", x, y, h=150, p=0.72 + 0.03 * n, flip=1, masc="siwy", czaprak=(J.BIEL, "krzyz"),
                                  galop=galop, rece=(-150, 20), lean=-8 * pr(t, t_b + 0.2, 0.3), z=0.1 * n)
                continue
        jezdziec(st, t, "krzyzak", x, y, h=150, p=0.72 + 0.03 * n, flip=1, masc="siwy", czaprak=(J.BIEL, "krzyz"), galop=galop,
                 rece=(-150 if n == 1 else 50, 20), trzyma=trz, lean=-8 * pr(t, t_b + 0.2, 0.3), z=0.1 * n)
    zawieszka(st, t, "BYE!", 560, 560, t_f + 0.2, dur=1.0, size=32, p=0.86, drop=200)
    # kurz spod kopyt
    for n in range(3):
        u = (t * 0.7 + n / 3) % 1
        st.put(J.rek("kurz"), 200 + 160 * n + 30 * u, 860, 0.86, h=70 + 30 * u, anchor=(0.5, 1.0), alpha=0.6 * (1 - u) * pr(t, t_f, 0.5),
               shadow=None, z=0.2)
    przod(st, t, y=960)


def s_sekretarz(st, t, T):
    """Elementy: król na wzgórzu, w tle dym bitwy · „charged” — z lewej szarżuje rycerz Zakonu na koniu z kopią · „secretary”
    — przed króla wyskakuje sekretarz z ułamaną kopią · „knocked him off” — uderza, rycerz wylatuje z siodła do tyłu
    z gwiazdkami, koń ucieka · GAG: król klepie sekretarza po ramieniu, tabliczka „PROMOTED!”."""
    kam(st, t, T, 400, 600, 1.15, side=-1, x1=380, m1=1.22)
    swiatlo(st, t, grade=(1.0, 0.96, 0.9))
    scena_pola(st, t, "dzien", wzgorze_srodek=(500, 920, (110, 128, 74)), slonce_xy=(600, 200), slonce_h=90)
    for n in range(3):
        st.put(J.dym(n), 120 + 230 * n + 20 * math.sin(t * 0.5 + n), 640, 0.5, h=200, anchor=(0.5, 1.0), alpha=0.85, shadow=None,
               tint=(0.8, 0.76, 0.72))
    st.put(J.namiot(), 600, 690, 0.64, h=230, anchor=(0.5, 1.0), shadow=(4, 5, 8, 0.35))
    t_c, t_s, t_k = sl("charged"), sl("secretary"), sl("knocked")
    t_gag = po_kw(-0.1)
    # szarżujący rycerz
    zrzucony = t >= t_k
    hx = lerp(-260, 230, ease_out(pr(t, t_c - 0.4, t_k - t_c + 0.4))) if not zrzucony else lerp(230, -300, ease(pr(t, t_k + 0.3, 1.2)))
    jezdziec(st, t, "krzyzak", hx, 820, h=200, p=0.78, flip=1 if not zrzucony else -1, masc="siwy", czaprak=(J.BIEL, "krzyz"),
             galop=1.0, rece=(70, 20), trzyma=None if zrzucony else (J.rek("kopia"), 20, (0.12, 0.5), 0, False), bez_jezdzca=zrzucony,
             z=0.05)
    if zrzucony:
        u = t - t_k
        fx = 300 - 160 * ease_out(pr(t, t_k, 0.7))
        fy = 700 - 160 * math.sin(math.pi * clamp(u / 0.7)) + 120 * pr(t, t_k + 0.35, 0.35)
        lalka(st, t, "krzyzak", fx, fy, h=220, p=0.79, flip=1, lean=-120 * ease_out(pr(t, t_k, 0.6)), rece=(-120, 100),
              gwiazdki=pr(t, t_k + 0.4, 0.3), z=0.3)
        blysk(st, 330, 560, 0.8, t, t_k, r=200)
        zawieszka(st, t, "BONK!", 260, 380, t_k + 0.05, dur=1.1, size=36, p=0.86, drop=160)
        zawieszka(st, t, "NOPE.", 120, 560, t_k + 0.55, dur=1.2, size=30, p=0.86, drop=200)
    # król i sekretarz
    kx = 520
    pat = pr(t, t_gag, 0.3)
    lalka(st, t, "jagiello", kx, 800, h=250, p=0.76, flip=-1 if t < t_gag else -1, rece=(lerp(-8, 60, pat), 6), z=0.2)
    sx = lerp(620, 420, ease(pr(t, t_s - 0.3, 0.35)))
    zamach = pr(t, t_k - 0.25, 0.25)
    reka = lerp(-150, 40, ease(zamach)) if t >= t_k - 0.25 else lerp(10, -150, ease(pr(t, t_s - 0.1, 0.3)))
    lalka(st, t, "olesnicki", sx, 806, h=215, p=0.8, flip=-1, rece=(reka, 10), hop=8 if 0 < pr(t, t_s - 0.3, 0.35) < 1 else 0,
          trzyma=(J.rek("kopia_ulamana"), 110, (0.5, 0.9), 0, True), z=0.3)
    if t >= t_s - 0.2:
        zawieszka(st, t, "SECRETARY", sx, 330, t_s - 0.2, dur=1.6, size=28, p=0.86, drop=200)
    if t >= t_gag + 0.2:
        zawieszka(st, t, "PROMOTED!", 470, 340, t_gag + 0.2, size=36, p=0.86, drop=220)
    przod(st, t, y=950)


def s_mistrz(st, t, T):
    """Elementy: pole o zachodzie, czerwone niebo · „Grand Master” — na wzgórzu sylwetka Wielkiego Mistrza na koniu
    z chorągwią (teatr cieni) · „dead” — sylwetka osuwa się z konia; wielka chorągiew Zakonu przechyla się i powoli pada,
    za nią po kolei padają mniejsze chorągwie · cisza, bez gagu."""
    kam(st, t, T, 360, 620, 1.0, side=1, m1=1.12)
    swiatlo(st, t, grade=(1.0, 0.86, 0.8), dim=0.92)
    scena_pola(st, t, "wieczor", slonce_xy=(360, 520), slonce_h=260, las=True)
    cien = (0.08, 0.06, 0.06)
    Z0.rise(st, J.wzgorze(31, (60, 40, 40), w=1100, h=280, base=70, amp=30), 360, 1060, 0.66, 1.0, t, 31, w=1100, anchor=(0.5, 1.0),
            wob=0, lift=300, tint=cien)
    t_g, t_d = sl("Grand"), sl("dead")
    # mniejsze chorągwie padają po kolei
    for n, x in enumerate((110, 200, 520, 610)):
        upad = ease(pr(t, t_d + 0.6 + 0.25 * n, 0.6))
        wysun(st, J.choragiew("krzyz", J.BIEL, w=110, h=150, drzewce=300), x, 830, 0.68, 1.0, t, 450 + n, h=200, anchor=(0.06, 1.0),
                wob=0.3, lift=0, rot=(85 if n < 2 else -85) * upad, tint=cien, blur=1.2)
    spada = pr(t, t_d - 0.1, 0.6)
    jezdziec(st, t, "mistrz", 330, 806, h=210, p=0.7, flip=1, masc="kary", galop=0.0, tint=cien, shadow=None, blur=1.4,
             bez_jezdzca=spada > 0, rece=(-140, 10))
    if spada > 0:
        lalka(st, t, "mistrz", 330 + 70 * ease(spada), 730 + 120 * ease(spada), h=230, p=0.71, flip=1, lean=95 * ease(spada),
              tint=cien, shadow=None, blur=1.4, rece=(-60, 10), alpha=1 - pr(t, t_d + 0.8, 0.6))
    upad = ease(pr(t, t_d + 0.1, 1.2))
    wysun(st, J.choragiew("mistrz", J.BIEL, w=200, h=260, drzewce=480), 400, 830, 0.72, 1.0, t, 460, h=430, anchor=(0.06, 1.0),
            wob=0.2, lift=0, rot=80 * upad * upad, tint=cien, blur=1.2)
    przod(st, t, y=960, kolor=(96, 60, 48), tint=(0.45, 0.32, 0.3))


def s_hold(st, t, T):
    """Elementy: z dołu wyrastają Sukiennice i kamienice Rynku · „1525” — zawieszka „KRAKÓW · 1525” · na podwyższeniu
    z baldachimem król Zygmunt Stary (podpis) z chorągwią z czarnym orłem · „last Grand Master” — z lewej wchodzi Albrecht
    w czarnym płaszczu z krzyżem (podpis) · „knelt” — klęka przed królem · GAG: z góry zjeżdża tabliczka „FINALLY.” ·
    kurtyna się zasuwa (render)."""
    kam(st, t, T, 360, 600, 1.05, side=-1, m1=1.18)
    swiatlo(st, t)
    st.put(J.niebo("krakow"), J.CX, 420, 0.14, w=1500, anchor=(0.5, 0.5), shadow=None)
    for n, x in enumerate((40, 200, 360, 520, 680)):
        Z0.rise(st, J.kamienica(n), x, 700, 0.4, pr(t, 0.05 * n, 0.6), t, 500 + n, h=320, anchor=(0.5, 1.0), wob=0, lift=330, haze=0.1)
    Z0.rise(st, J.sukiennice(), 360, 740, 0.5, pr(t, 0.25, 0.7), t, 510, w=760, anchor=(0.5, 1.0), wob=0, lift=380)
    Z0.rise(st, J.pole((168, 150, 120), w=1600, h=520), J.CX, 1180, 0.58, pr(t, 0.35, 0.6), t, 511, w=1600, anchor=(0.5, 1.0), wob=0, lift=400)
    for j, (x, w_) in enumerate(((140, 300), (590, 300))):
        wiwat = 16 * math.sin(math.pi * pr(t, sl("knelt") + 0.15 + 0.1 * j, 0.5))  # straż podrzuca włócznie (gag)
        Z0.rise(st, J.rzad_wojska("polska", 3, w_, 300, 40 + j, wlocznie=True), x, 790 - wiwat, 0.66, pr(t, 0.45, 0.6), t, 520 + j, w=w_ * 0.8,
                anchor=(0.5, 1.0), wob=0.3, lift=240)
    Z0.rise(st, J.tron(), 470, 800, 0.7, pr(t, 0.5, 0.6), t, 530, h=330, anchor=(0.5, 1.0), wob=0, lift=330)
    t_y, t_g, t_k = sl("1525"), sl("Grand"), sl("knelt")
    zawieszka(st, t, "KRAKÓW · 1525", 360, 250, t_y - 0.2, dur=3.0, size=40, p=0.86)
    # chorągiew lenna stoi przy tronie po prawej stronie króla — w dłoni płat zasłaniał mu głowę (reżyser 29.11: „popraw
    # ujęcie 10, bo królowi nie widać głowy, bo jest zasłonięta przez tę białą chustę z ptakiem”)
    wysun(st, J.flaga_prus(), 560, 800, 0.72, pr(t, 0.6, 0.6), t, 531, h=280, anchor=(0.06, 0.98), wob=0.6, lift=280,
          rot=1.5 * math.sin(t * 2))
    lalka(st, t, "zygmunt", 470, 790, h=250, p=0.74, k=pr(t, 0.7, 0.6), flip=-1,
          rece=(lerp(-10, -60, ease(pr(t, sl("knelt"), 0.4))), 10), z=0.1)
    zawieszka(st, t, "KING SIGISMUND", 500, 410, 1.0, dur=2.6, size=26, p=0.86, drop=240)
    ax = lerp(-120, 300, ease(pr(t, t_g - 0.6, 1.2)))
    kleczy = t >= t_k
    lalka(st, t, "albrecht", ax, 800 + (0 if not kleczy else 0), h=240, p=0.76, flip=1, kleczy=kleczy, rece=(-40 if kleczy else 20, 10),
          lift=-0 if not kleczy else -0, hop=8 if not kleczy and 0 < pr(t, t_g - 0.6, 1.2) < 1 else 0, z=0.2)
    if t >= t_g - 0.4:
        zawieszka(st, t, "ALBRECHT, LAST GRAND MASTER", 230, 420, t_g - 0.3, dur=2.2, size=24, p=0.86, drop=220)
    zawieszka(st, t, "FINALLY.", 360, 300, sl("king") - 0.1, size=44, p=0.88, drop=400)
    # konfetti z góry przy „FINALLY.”
    t_f = sl("king") + 0.2
    if t > t_f:
        for n in range(22):
            r = (n * 7919) % 97 / 97.0
            u = (t - t_f) * (0.55 + 0.3 * r)
            st.put(J.konfetti(n), 60 + 600 * ((n * 37) % 22) / 22 + 20 * math.sin(t * 3 + n), 140 + 520 * u - 40 * r, 0.88, h=9,
                   anchor=(0.5, 0.5), rot=(t * 300 + n * 40) % 360, shadow=(2, 3, 3, 0.3), z=0.7)
    przod(st, t, y=960, kolor=(140, 120, 100))
