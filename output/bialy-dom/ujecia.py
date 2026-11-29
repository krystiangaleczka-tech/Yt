"""Ujęcia Shortsa „USA vs Great Britain — When the White House Burned”: funkcja `s_<klucz>(st, t, T)` na ujęcie
(t — sekundy od początku ujęcia, T — długość).

Każde ujęcie ma w docstringu listę elementów z opisu i kwestii (CLAUDE.md, Wytyczne 0.1), a wydarzenia stoją na słowach
lektora: `sl("słowo")` daje chwilę, w której lektor je mówi (znaczniki słów z nagrania), `po_kw()` — pauzę po kwestii.
"""
import math

import zestaw_bd as J
from scena_bd import (KWESTIA, NAPISY_MAPY, ZNAKI, P, Z0, back, blysk, chmury_przod, clamp, deszcz, dymy, ease, ease_out, glowa,  # noqa: F401
                      kam, koniec, lalka, lerp, mapa, niebo_nocne, noise, ogien, po_kw, pr, przod, salon, settle, sl, swiatlo,
                      wysun, zawieszka)
from zestaw_bd import mp

PM = P.mapa + 0.005  # plan lalek i rekwizytów na mapie


def _kepa(st, t, lon, lat, v, w=60, k=1.0, z=0.6):
    """Kępa sosen na mapie: stoi bliżej niż lalki za nią (wyskakują zza niej)."""
    x, y = mp(lon, lat)
    Z0.rise(st, J.las_kepka(v), x, y, P.mapa, k, t, 200 + v, w=w, anchor=(0.5, 1.0), shadow=(2, 3, 3, 0.35), z=z, wob=0.2)


def _kurz(st, t, x, y, t0, p, z=0.4, h=26):
    u = pr(t, t0, 0.6)
    if 0 < u < 1:
        st.put(J.rek("kurz"), x, y + 4, p, h=h + h * u, anchor=(0.5, 1.0), alpha=0.75 * (1 - u), shadow=None, z=z)


def _choragiewka(st, t, kraj, lon, lat, k, seed):
    x, y = mp(lon, lat)
    Z0.rise(st, J.choragiewka(kraj), x, y, PM, k, t, seed, h=58, anchor=(0.0, 1.0), wob=0.6, shadow=(2, 3, 3, 0.35), z=0.2)


MUSZKIET = lambda h=1.0: (J.rek("muszkiet"), 64 * h, (0.5, 0.62), 0, False)  # muszkiet pionowo przy boku (Wytyczne 1.27)


def s_kanada(st, t, T):
    """Elementy (opis + kwestia): kurtyna rozsuwa się na mapę (render) · USA granatowe, Kanada czerwona, jeziora, Atlantyk,
    napisy UNITED STATES, CANADA (BRITISH), LAKE ERIE, LAKE ONTARIO, ATLANTIC · chorągiewki USA i Wielkiej Brytanii
    · gwiazdka Waszyngtonu · „1812” — zawieszka z rokiem · „declared war” — trzech żołnierzy USA wysuwa się zza lasu
    w stanie Nowy Jork, tabliczka WAR! · „invaded Canada” — maszerują na północny zachód przez Niagarę na czerwoną Kanadę
    · GAG po kwestii: zza sosen w Kanadzie wyskakują kanadyjski milicjant (tuque, tabliczka SORRY!) i redcoat, Amerykanie
    zawracają i uciekają na południe w kurzu · kamera jedzie z całej mapy na Niagarę."""
    kam(st, t, T, *mp(-78.3, 42.0), 1.15, side=1, x1=mp(-79.05, 42.9)[0], y1=mp(-79.05, 42.9)[1], m1=1.75,
        ease_fn=lambda k: ease(clamp((k - 0.25) / 0.6)))
    swiatlo(st, t)
    mapa(st, t, NAPISY_MAPY)
    _choragiewka(st, t, "usa", -76.4, 41.3, pr(t, 0.5, 0.6), 11)
    _choragiewka(st, t, "uk", -80.4, 45.15, pr(t, 0.7, 0.6), 12)
    wx, wy = mp(-77.04, 38.9)
    Z0.rise(st, J.gwiazda_stolicy(), wx, wy + 14, PM, pr(t, 0.9, 0.5), t, 13, h=30, anchor=(0.5, 1.0), shadow=(2, 3, 3, 0.35))
    zawieszka(st, t, "1812", *mp(-84.6, 45.2), sl("1812") - 0.3, dur=2.4, size=44, p=P.mapa + 0.05)
    _kepa(st, t, -78.55, 42.42, 0, w=64, z=0.6)
    _kepa(st, t, -79.55, 43.08, 1, w=58, z=0.6)
    _kepa(st, t, -79.95, 42.98, 2, w=52, z=0.6)
    # żołnierze USA: wysuwają się zza lasu, maszerują przez Niagarę, po gagu uciekają na południe
    t_w, t_i = sl("declared"), sl("invaded")
    t_g = po_kw(-0.25)
    for n in range(3):
        x0, y0 = mp(-78.55 + 0.16 * (n - 1), 42.42 + 0.02 * n)
        x1, y1 = mp(-79.2 + 0.13 * (n - 1), 42.98 + 0.03 * n)
        x2, y2 = mp(-78.2 + 0.18 * (n - 1), 41.9 - 0.04 * n)
        mar = ease(pr(t, t_i - 0.2 + 0.1 * n, 1.2))
        ucieka = pr(t, t_g + 0.45 + 0.08 * n, 0.9)
        x, y = lerp(x0, x1, mar), lerp(y0, y1, mar)
        if ucieka > 0:
            x, y = lerp(x1, x2, ease(ucieka)), lerp(y1, y2, ease(ucieka))
        flip = 1 if ucieka > 0 else -1
        lalka(st, t, ("jankes", "jankes2", "jankes3")[n], x, y, h=66, p=PM, k=pr(t, t_w - 0.3 + 0.1 * n, 0.5), flip=flip,
              hop=7 if 0 < mar < 1 or 0 < ucieka < 1 else 0, rece=(10, 4), trzyma=MUSZKIET(), z=0.3 + 0.01 * n)
        if 0 < ucieka < 1:
            _kurz(st, t, x, y, t_g + 0.45 + 0.08 * n, PM, z=0.35)
    gx, gy = mp(-78.6, 42.42)
    zawieszka(st, t, "WAR!", gx - 20, gy - 170, sl("war") - 0.1, dur=t_i - sl("war") + 0.4, size=40, p=P.mapa + 0.05, drop=240)
    # GAG: kanadyjski milicjant i redcoat wyskakują zza sosen
    for n, (key, lon, lat) in enumerate((("kanadyjczyk", -79.55, 43.1), ("redcoat", -79.95, 43.0))):
        x, y = mp(lon, lat)
        kk = pr(t, t_g + 0.1 * n, 0.45)
        zam = math.sin(max(0.0, t - t_g - 0.4) * 10) if t > t_g + 0.4 else 0.0
        lalka(st, t, key, x, y, h=70, p=PM - 0.001, k=kk, flip=1, rece=(60 + 40 * zam, 10), trzyma=MUSZKIET() if n else None,
              lean=4 * zam, z=0.2)
    cx, cy = mp(-79.55, 43.1)
    zawieszka(st, t, "SORRY!", cx - 30, cy - 190, t_g + 0.25, size=40, p=P.mapa + 0.05, drop=220)
    chmury_przod(st, t)


def s_york(st, t, T):
    """Elementy: kamera najeżdża na York nad jeziorem Ontario · dwa ceglane budynki parlamentu i domki stoją na brzegu,
    nad nimi tabliczka YORK · „1813” — zawieszka z rokiem · „Americans” — łódź z dwoma żołnierzami USA płynie przez jezioro
    · „burned the parliament” — wyskakują z pochodniami, parlament płonie, dym · „today's Toronto” — tabliczka YORK obraca
    się na nitce na TORONTO · GAG po kwestii: zza lasu wysuwa się brytyjski oficer z notesem, pisze piórem, tabliczka
    NOTED."""
    kam(st, t, T, *mp(-79.1, 43.25), 1.75, side=-1, x1=mp(-79.33, 43.55)[0], y1=mp(-79.33, 43.55)[1], m1=2.35)
    swiatlo(st, t)
    mapa(st, t, NAPISY_MAPY)
    t_a, t_b, t_t = sl("Americans"), sl("burned"), sl("Toronto")
    t_g = sl("Toronto") - 0.3
    yx, yy = mp(-79.38, 43.7)
    for n, (dx, v) in enumerate(((-34, 0), (26, 1))):
        Z0.rise(st, J.parlament_york(v), yx + dx, yy + 4 * n, PM, pr(t, 0.1 + 0.15 * n, 0.5), t, 300 + n, h=34, anchor=(0.5, 1.0),
                shadow=(2, 3, 3, 0.35), z=0.3 + 0.01 * n)
        plon = pr(t, t_b + 0.1 + 0.25 * n, 1.2)
        if plon > 0:
            ogien(st, t, yx + dx, yy + 4 * n - 22, PM, k=plon, h=46, seed=n * 3, z=0.4, n=3, szer=20)
            dymy(st, t, yx + dx, yy - 40, PM - 0.002, k=plon, seed=n, w=90, z=0.1)
    for n, (dx, v) in enumerate(((-70, 0), (62, 1), (90, 2))):
        Z0.rise(st, J.domek(v), yx + dx, yy - 6 + 3 * n, PM - 0.001, pr(t, 0.3 + 0.1 * n, 0.5), t, 310 + n, h=24, anchor=(0.5, 1.0),
                shadow=(2, 3, 3, 0.35), z=0.2)
    _kepa(st, t, -79.0, 43.86, 3, w=46, z=0.6)
    zawieszka(st, t, "1813", *mp(-78.3, 42.95), sl("1813") - 0.3, dur=2.2, size=44, p=P.mapa + 0.05)
    # tabliczka YORK obraca się na TORONTO
    obr = pr(t, t_t - 0.15, 0.5)
    napis = "YORK" if obr < 0.5 else "TORONTO"
    kk = pr(t, 0.4, 0.8)
    if kk > 0:
        spr = J.tag(napis, 60)
        hh = 60 * 1.7 * 0.62
        sx = max(0.05, abs(math.cos(math.pi * obr)))
        Z0.hang(st, spr, yx - 4, yy - 150, P.mapa + 0.05, kk, t, 321, drop=300, sway=1.2, h=hh, sx=sx, shadow=(4, 6, 6, 0.4))
        ZNAKI.add((KWESTIA["klucz"], round(t_t - 0.15, 3), "TORONTO"))
    # łódź z żołnierzami USA przez jezioro, potem wyskakują z pochodniami
    bx0, by0 = mp(-79.05, 43.3)
    bx1, by1 = mp(-79.33, 43.6)
    plyn = ease(pr(t, t_a - 0.6, 1.0))
    bx, by = lerp(bx0, bx1, plyn), lerp(by0, by1, plyn) + 1.5 * math.sin(t * 5)
    wyskok = pr(t, t_b - 0.35, 0.5)
    st.put(J.lodz(), bx, by, PM + 0.001, h=16, anchor=(0.5, 1.0), sx=-1, z=0.5, shadow=(2, 3, 3, 0.3))
    for n in range(2):
        if wyskok <= 0:
            lalka(st, t, ("jankes", "jankes2")[n], bx - 10 + 20 * n, by - 4, h=56, p=PM + 0.001, flip=-1, rece=(20, 4), z=0.45)
        else:
            tx, ty = yx - 50 + 70 * n, yy + 20
            x = lerp(bx - 10 + 20 * n, tx, ease(wyskok))
            y = lerp(by - 4, ty, ease(wyskok)) - 30 * math.sin(math.pi * wyskok)
            dl = lalka(st, t, ("jankes", "jankes2")[n], x, y, h=56, p=PM + 0.001, flip=-1 if n == 0 else 1, rece=(150 if wyskok >= 1 else 90, 4),
                       trzyma=(J.rek("pochodnia"), 34, (0.5, 0.7), 0, False), z=0.55)
            if dl:
                gx_, gy_ = koniec(dl, 34, 0.7, 0)
                ogien(st, t, gx_, gy_ + 4, PM + 0.002, k=1.0, h=16, seed=7 + n, z=0.6, n=2, szer=6)
    # GAG: brytyjski oficer notuje zemstę
    ox, oy = mp(-79.0, 43.88)
    kz = pr(t, t_g, 0.45)
    pis = 12 * math.sin(max(0.0, t - t_g - 0.4) * 14) if t > t_g + 0.4 else 0.0
    lalka(st, t, "oficer", ox, oy, h=62, p=PM + 0.0005, k=kz, flip=-1, rece=(70 + pis, 60),
          trzyma=(J.rek("pioro"), 14, (0.5, 0.95), -20, False), trzyma_tyl=(J.rek("notes"), 14, (0.5, 0.2), 0, False), z=0.55)
    zawieszka(st, t, "NOTED.", ox + 30, oy - 40, t_g + 0.55, size=40, p=P.mapa + 0.05, drop=220)


def s_zemsta(st, t, T):
    """Elementy: kamera jedzie po mapie na południe do Zatoki Chesapeake · „1814” — zawieszka AUGUST 1814 · „British” —
    z Atlantyku do zatoki wpływają trzy brytyjskie okręty z banderami · „Washington” — nad Waszyngtonem wyrasta mały Biały Dom
    z tabliczką WASHINGTON · „return the favour” — redcoat na pierwszym okręcie unosi ogromną zapałkę · GAG: zapałka trze
    o burtę i zapala się, tabliczka PAYBACK! · mewa nad zatoką."""
    kam(st, t, T, *mp(-78.6, 42.2), 1.45, side=1, x1=mp(-76.55, 38.6)[0], y1=mp(-76.55, 38.6)[1], m1=2.05,
        ease_fn=lambda k: ease(clamp(k / 0.45)))
    swiatlo(st, t)
    mapa(st, t, NAPISY_MAPY)
    t_y, t_b, t_w, t_f = sl("1814"), sl("British"), sl("Washington"), sl("favour")
    t_g = po_kw(-0.3)
    pierwszy = mp(-76.2, 38.2)
    zawieszka(st, t, "AUGUST 1814", *mp(-74.6, 40.3), t_y - 0.2, dur=max(0.8, t_w - t_y - 0.4), size=40, p=P.mapa + 0.05)
    # Waszyngton: gwiazdka i mały Biały Dom
    wx, wy = mp(-77.04, 38.9)
    st.put(J.gwiazda_stolicy(), wx, wy + 12, PM, h=26, anchor=(0.5, 1.0), shadow=(2, 3, 3, 0.35), z=0.1)
    Z0.rise(st, J.bialy_dom("dzien"), wx - 6, wy - 4, PM, pr(t, t_w - 0.2, 0.6), t, 330, h=22, anchor=(0.5, 1.0), shadow=(2, 3, 3, 0.35), z=0.3)
    zawieszka(st, t, "WASHINGTON", wx - 60, wy - 120, t_w, size=36, p=P.mapa + 0.05, drop=240)
    # okręty wpływają do zatoki
    tor = [mp(-74.9, 36.5), mp(-75.85, 37.05), mp(-76.05, 37.55), mp(-76.15, 37.9)]
    for n in range(3):
        u = clamp(ease_out(pr(t, t_b - 0.5 + 0.25 * n, 2.6)) - 0.22 * n)
        u = max(0.0, u)
        seg = min(2, int(u * 3))
        f = u * 3 - seg
        (ax, ay), (bx, by) = tor[seg], tor[seg + 1]
        x, y = lerp(ax, bx, f) + 6 * n, lerp(ay, by, f) + 1.2 * math.sin(t * 3 + n)
        if pr(t, t_b - 0.5 + 0.25 * n, 0.3) <= 0:
            continue
        st.put(J.okret(), x, y, PM + 0.001, h=44, anchor=(0.5, 1.0), rot=2 * math.sin(t * 2 + n), z=0.4 + 0.01 * n, shadow=(2, 3, 3, 0.35))
        st.put(J.bandera_uk(), x - 22, y - 27, PM + 0.001, h=9, anchor=(1.0, 0.0), rot=3 * math.sin(t * 4 + n), z=0.41 + 0.01 * n,
               shadow=None)
        if n == 0:
            # redcoat na pokładzie pierwszego okrętu z ogromną zapałką
            unies = ease(pr(t, t_f - 0.2, 0.4))
            zapalona = t >= t_g + 0.3
            dl = lalka(st, t, "redcoat", x + 4, y - 9, h=38, p=PM + 0.0015, flip=1, rece=(lerp(10, 165, unies), 4),
                       trzyma=(J.rek("zapalka"), 40, (0.5, 0.8), 0, False) if unies > 0 else None, z=0.45)
            if dl and zapalona:
                gx_, gy_ = koniec(dl, 40, 0.8, 0)
                ogien(st, t, gx_, gy_ + 6, PM + 0.002, k=pr(t, t_g + 0.3, 0.3), h=22, seed=3, z=0.5, n=2, szer=6)
                blysk(st, gx_, gy_, PM + 0.003, t, t_g + 0.3, r=60)
            pierwszy = (x, y)
    if t >= t_g + 0.3:
        zawieszka(st, t, "PAYBACK!", pierwszy[0] + 60, pierwszy[1] - 60, t_g + 0.35, size=40, p=P.mapa + 0.05, drop=220)
    # mewa nad zatoką
    u = pr(t, 1.0, 4.0)
    if 0 < u < 1:
        mx_, my_ = lerp(mp(-73.8, 37.5)[0], mp(-77.5, 39.8)[0], u), lerp(mp(-73.8, 37.5)[1], mp(-77.5, 39.8)[1], u) - 20 * math.sin(u * 7)
        st.put(Z0.bird(int(t * 8) % 2), mx_, my_, PM + 0.02, h=14, anchor=(0.5, 0.5), sx=-1, shadow=(5, 8, 5, 0.3), z=0.9)


# ---------- Bladensburg ----------

def _bladensburg(st, t, budowa=None):
    bk = (lambda d, dur=0.5: 1.0) if budowa is None else (lambda d, dur=0.5: pr(budowa, d, dur))
    st.put(J.niebo("dzien"), J.CX, 420, 0.14, w=1500, anchor=(0.5, 0.5), shadow=None)
    Z0.hang(st, J.slonce(), 600, 200, 0.17, bk(0.0, 0.7), t, 1, h=110, shadow=(5, 7, 9, 0.3), drop=500)
    Z0.rise(st, J.wzgorze(5, (150, 170, 140), w=1500, h=240, base=70, amp=40), J.CX, 600, 0.3, bk(0.05), t, 11, w=1500, anchor=(0.5, 1.0),
            wob=0, lift=300, haze=0.25, shadow=(4, 4, 8, 0.2))
    for n, (x, v) in enumerate(((430, 0), (520, 1), (640, 2), (130, 3))):
        Z0.rise(st, J.domek(v), x, 614, 0.38, bk(0.12 + 0.04 * n), t, 340 + n, h=90, anchor=(0.5, 1.0), wob=0, lift=200, haze=0.12)
    Z0.rise(st, J.kosciol(), 580, 618, 0.37, bk(0.1), t, 345, h=170, anchor=(0.5, 1.0), wob=0, lift=260, haze=0.12)
    for n, x in enumerate((40, 250, 700)):
        Z0.rise(st, J.drzewo(n), x, 660, 0.42, bk(0.15 + 0.05 * n), t, 350 + n, h=180, anchor=(0.5, 1.0), wob=0.3, lift=260, haze=0.08)
    Z0.rise(st, J.pole((150, 160, 84), w=1600, h=300), J.CX, 900, 0.48, bk(0.2), t, 13, w=1600, anchor=(0.5, 1.0), wob=0, lift=300)
    Z0.rise(st, J.woda((80, 120, 150), w=1600, h=110, seed=5), J.CX, 790, 0.5, bk(0.25), t, 14, w=1600, anchor=(0.5, 1.0), wob=0, lift=160)
    Z0.rise(st, J.most(), 300, 770, 0.52, bk(0.3), t, 15, w=380, anchor=(0.5, 1.0), wob=0, lift=200)
    Z0.rise(st, J.pole((166, 166, 90), w=1600, h=400, ), J.CX, 1150, 0.6, bk(0.35), t, 16, w=1600, anchor=(0.5, 1.0), wob=0, lift=400,
            shadow=(4, -4, 8, 0.25))


def s_bladensburg(st, t, T):
    """Elementy: dekoracja buduje się (niebo, słońce, wzgórza, domy i kościół Bladensburga, drzewa, pole, rzeka z mostem)
    · zawieszka BLADENSBURG · 24 AUG 1814 · z lewej trzech redcoatów przy stojaku rakiet, rakiety Congreve’a lecą łukiem nad
    rzeką z dymem · „militia” — milicjanci USA w cywilnych ubraniach i kapeluszach na prawym brzegu · „ran so fast” — rakieta
    pęka nad nimi, zawracają i biegną w prawo, kapelusze lecą w górę · „Bladensburg Races” — meta: dwa słupki wyrastają, między
    nimi taśma, z góry zjeżdża wstęga BLADENSBURG RACES · GAG: pierwszy milicjant zrywa taśmę, zjeżdża flaga w szachownicę,
    tabliczka NEW RECORD!"""
    kam(st, t, T, 300, 600, 1.12, side=1, x1=420, m1=1.05)
    swiatlo(st, t)
    _bladensburg(st, t, budowa=t)
    t_m, t_r, t_R = sl("militia"), sl("ran"), sl("Races")
    t_g = po_kw(-0.2)
    zawieszka(st, t, "BLADENSBURG · 24 AUG 1814", 360, 170, 0.5, dur=2.4, size=34, p=0.86)
    # redcoaci i rakiety
    for n, x in enumerate((70, 150, 230)):
        lalka(st, t, ("redcoat", "redcoat2", "redcoat3")[n], x, 850 + 10 * n, h=200, p=0.66, k=pr(t, 0.3 + 0.1 * n, 0.5), flip=1,
              rece=(20, 6), trzyma=MUSZKIET(2.6) if n != 1 else None, z=0.1 * n)
    st.line([(170, 830), (196, 760), (222, 830)], 0.665, width=3, color=(110, 80, 52), alpha=1.0, z=0.4)  # stojak rakiet
    for n, t0 in enumerate((0.7, 1.6, t_r - 0.5, t_r + 0.4)):
        u = pr(t, t0, 1.1)
        if 0 < u < 1:
            x0_, y0_ = 200, 770
            x1_, y1_ = 560 + 40 * (n % 2), 560 - 30 * n % 60
            x = lerp(x0_, x1_, u)
            y = lerp(y0_, y1_, u) - 220 * math.sin(math.pi * u)
            ang = math.degrees(math.atan2((lerp(y0_, y1_, u + 0.02) - 220 * math.sin(math.pi * (u + 0.02))) - y, (x1_ - x0_) * 0.02))
            st.put(J.rek("rakieta"), x, y, 0.62, w=150, anchor=(0.9, 0.5), rot=ang, shadow=(3, 4, 4, 0.3), z=0.5)
            for m in range(5):
                uu = max(0.0, u - 0.05 * (m + 1))
                xx = lerp(x0_, x1_, uu)
                yy = lerp(y0_, y1_, uu) - 220 * math.sin(math.pi * uu)
                st.put(J.dym(m % 3, (200, 196, 190)), xx, yy, 0.61, w=60 + 16 * m, anchor=(0.5, 0.5), alpha=0.6 * (1 - m / 5), shadow=None, z=0.3)
            blysk(st, x, y, 0.63, t, t0 + 0.02 * int(t * 30 % 3), r=50, dl=1.2)
        if 1.0 <= (t - t0) / 1.1 < 1.3:
            bx, by = 560 + 40 * (n % 2), 560 - 30 * n % 60
            st.put(J.bomba_wybuch(n), bx, by, 0.64, h=120 * (1 - 0.5 * pr(t, t0 + 1.1, 0.33)), anchor=(0.5, 0.5),
                   alpha=1 - pr(t, t0 + 1.2, 0.2), shadow=None, z=0.6)
    # milicja USA: stoi, zawraca i biegnie w prawo; kapelusze lecą w górę
    for n, (key, x0) in enumerate((("milicja1", 380), ("milicja2", 450), ("milicja3", 520))):
        k = pr(t, t_m - 0.4 + 0.12 * n, 0.5)
        bieg = pr(t, t_r + 0.05 * n, 2.2)
        x = x0 + 520 * ease(bieg) ** 1.2 if n == 2 else x0 + 470 * (bieg ** 1.15)
        y = 860 + 12 * n
        uciekl = bieg > 0
        lalka(st, t, key, x, y, h=210, p=0.67 + 0.01 * n, k=k, flip=1 if uciekl else -1, hop=14 if 0 < bieg < 1 else 0,
              rece=(-60 + 50 * math.sin(t * 14 + n), 60 * math.sin(t * 14 + n + 1)) if uciekl else (10, 4),
              trzyma=MUSZKIET(2.6) if not uciekl else None, bez_nakrycia=uciekl, lean=-8 if 0 < bieg < 1 else 0, z=0.2 + 0.1 * n)
        if uciekl:  # kapelusz leci w górę i spada za kadr
            u = t - t_r - 0.05 * n
            hx, hy = glowa(key, x0, y, 210)
            st.put(J.nakrycie(key), hx + 60 * u, hy - 30 - 380 * u + 420 * u * u, 0.69, h=J.nakrycie(key).h * 210 / 614, anchor=(0.5, 0.6),
                   rot=200 * u * (1 if n % 2 else -1), shadow=(3, 4, 4, 0.3), z=0.8)
    # meta wyścigu
    meta = pr(t, t_R - 0.4, 0.6)
    zerwana = t >= t_g
    for x in (560, 690):
        Z0.rise(st, J.slupek(), x, 900, 0.72, meta, t, 360 + x, h=190, anchor=(0.5, 1.0), wob=0.2, lift=220, z=0.2)
    if meta >= 1:
        if not zerwana:
            st.line([(560, 770), (690, 770)], 0.721, width=3, color=(196, 40, 40), alpha=1.0, z=0.21)
        else:
            u = ease_out(pr(t, t_g, 0.4))
            st.line([(560, 770), (600, 790 + 50 * u)], 0.721, width=3, color=(196, 40, 40), alpha=1.0, z=0.21)
            st.line([(690, 770), (660, 790 + 50 * u)], 0.721, width=3, color=(196, 40, 40), alpha=1.0, z=0.21)
    Z0.hang(st, J.wstega("BLADENSBURG RACES"), 520, 300, 0.74, pr(t, t_R - 0.2, 0.8), t, 361, h=92, drop=420, sway=1.0,
            strings=(0.15, 0.85), shadow=(4, 6, 6, 0.4))
    if zerwana:
        Z0.hang(st, J.rek("flaga_meta"), 240, 330, 0.75, pr(t, t_g + 0.1, 0.6), t, 362, h=150, drop=300, sway=4.0,
                rot0=12 * math.sin(t * 9), shadow=(4, 6, 6, 0.4))
        zawieszka(st, t, "NEW RECORD!", 420, 420, t_g + 0.25, size=38, p=0.86, drop=220)
    przod(st, t)


# ---------- Dom Prezydenta ----------

PORTRET = (430, 700)  # środek dołu ramy portretu na ścianie (plan 0.55)
RAMA_H = 360


def _portret(st, t, plotno=True, rama_k=1.0, pek=0, przekrzyw=0.0, oczy=(0.0, 0.0)):
    px, py = PORTRET
    if plotno:
        ph = RAMA_H * 452 / 520
        cy = py - RAMA_H / 2
        st.put(J.plotno_washington(), px, cy, 0.549, h=ph, anchor=(0.5, 0.5), shadow=None, z=0.0)
        s = ph / 460
        for ex in (138, 162):  # źrenice: patrzą w stronę (oczy = przesunięcie -1..1)
            st.put(J.zrenica(), px + (ex - 150) * s + 3.5 * oczy[0] * s, cy + (109 - 230) * s + 1.5 * oczy[1] * s, 0.5491, h=9 * s,
                   anchor=(0.5, 0.5), shadow=None, z=0.01)
    if rama_k > 0:
        st.put(J.rama_obrazu(pusta=not plotno, pekniecie=pek), px, py - RAMA_H / 2, 0.55, h=RAMA_H, anchor=(0.5, 0.5), rot=przekrzyw,
               shadow=(4, 6, 8, 0.35), z=0.1)


def s_portret(st, t, T):
    """Elementy: salon buduje się (ściana z pilastrami, okno z zasłonami i dymem za szybą, parkiet) · złota rama z portretem
    Washingtona na ścianie, odźwierny z młotkiem przy portrecie · „Dolley Madison” — wchodzi z prawej Dolley (turban z piórem),
    podpis DOLLEY MADISON · „wouldn't leave” — z lewej wbiega żołnierz USA, tabliczka RUN!, Dolley kręci głową i wskazuje
    portret, tabliczka NOT WITHOUT GEORGE! · Washington na płótnie zerka na okno z dymem · „portrait” — odźwierny uderza
    młotkiem w ramę (TRZASK), rama pęka, płótno wypada · GAG: Dolley porywa płótno i wybiega w lewo, pusta rama przekrzywia się,
    tabliczka PHEW!"""
    kam(st, t, T, 400, 620, 1.12, side=-1, x1=380, m1=1.18)
    swiatlo(st, t, grade=(1.02, 0.98, 0.92))
    salon(st, t, k=pr(t, 0.0, 0.6), okno_x=150)
    t_d, t_l, t_wo, t_p = sl("Dolley"), sl("leave"), sl("without"), sl("portrait")
    t_g = po_kw(-0.2)
    rama_k = pr(t, 0.35, 0.4)
    zabrane = t >= t_g + 0.15
    peka = t >= t_p
    oczy = (-1.0, 0.3) if t_l <= t < t_p else ((1.0, 0.0) if t >= t_p else (0.0, 0.0))
    przek = 0.0 if not zabrane else 9 * ease_out(pr(t, t_g + 0.15, 0.4)) + 2 * math.sin((t - t_g) * 12) * math.exp(-(t - t_g) * 3)
    if rama_k > 0:
        _portret(st, t, plotno=not zabrane, rama_k=rama_k, pek=1 if peka else 0, przekrzyw=przek, oczy=oczy)
    if peka and t < t_p + 0.4:  # odłamek ramy odpada
        u = t - t_p
        st.put(J.rek("kurz"), PORTRET[0] - RAMA_H * 0.36, PORTRET[1] - RAMA_H * 0.6 + 400 * u * u, 0.56, h=50, anchor=(0.5, 0.5),
               alpha=1 - u / 0.4, shadow=None, z=0.3)
        blysk(st, PORTRET[0] - RAMA_H * 0.36, PORTRET[1] - RAMA_H * 0.55, 0.56, t, t_p, r=130)
    # odźwierny z młotkiem po lewej stronie portretu
    zamach = pr(t, t_p - 0.35, 0.3)
    reka_o = lerp(20, 170, ease(zamach)) if t < t_p else lerp(170, 95, ease(pr(t, t_p, 0.15)))
    lalka(st, t, "odzwierny", 250, 900, h=290, p=0.68, k=pr(t, 0.4, 0.5), flip=1, rece=(reka_o, 6),
          trzyma=(J.rek("mlotek"), 80, (0.5, 0.85), 0, True), z=0.1)
    # żołnierz wbiega z lewej
    wx = lerp(-140, 130, ease(pr(t, t_l - 0.7, 0.6)))
    lalka(st, t, "jankes", wx, 910, h=290, p=0.7, flip=1, hop=12 if t < t_l - 0.1 else 0,
          rece=(lerp(20, 120, pr(t, t_l - 0.2, 0.3)) if not t > t_l + 1.4 else 20, 4), trzyma_tyl=MUSZKIET(4.2), z=0.2)
    zawieszka(st, t, "RUN!", 150, 470, t_l - 0.05, dur=1.3, size=40, p=0.86, drop=220)
    # Dolley: wchodzi z prawej, kręci głową, wskazuje portret, porywa płótno i wybiega w lewo
    dx_wej = lerp(820, 590, ease(pr(t, t_d - 0.5, 0.8)))
    krec = 6 * math.sin((t - t_l) * 16) * (1 - pr(t, t_l + 0.6, 0.2)) if t >= t_l else 0.0
    if not zabrane:
        wsk = ease(pr(t, t_wo - 0.2, 0.3))
        lalka(st, t, "dolley", dx_wej, 905, h=280, p=0.69, flip=-1, rece=(lerp(10, 100, wsk), 6), lean=krec, hop=10 if pr(t, t_d - 0.5, 0.8) < 1 else 0,
              z=0.3)
    else:
        bieg = pr(t, t_g + 0.15, 1.3)
        x = lerp(590, -260, ease(bieg) ** 1.1)
        dl = lalka(st, t, "dolley", x, 905, h=280, p=0.69, flip=-1, rece=(60, 40), hop=12, z=0.3)
        if dl:
            ph = 170
            rot_ = -8 + 3 * math.sin(t * 12)
            st.put(J.plotno_washington(), dl[0] - 10, dl[1] + 20, 0.695, h=ph, anchor=(0.5, 0.6), rot=rot_, shadow=(3, 5, 6, 0.35), z=0.31)
            # środek płótna (kotwica 0.6 → środek 0,1 wysokości wyżej) i źrenice, które idą za płótnem
            ccx = dl[0] - 10 + 0.1 * ph * math.sin(math.radians(rot_))
            ccy = dl[1] + 20 - 0.1 * ph * math.cos(math.radians(rot_))
            J.zrenice(st, ccx, ccy, 0.695, ph, rot_, look=(-1.0, -0.3), z=0.32)
        zawieszka(st, t, "PHEW!", max(200, x - 40), 330, t_g + 0.35, size=40, p=0.86, drop=220)
    zawieszka(st, t, "DOLLEY MADISON", 560, 170, t_d - 0.1, dur=t_wo - t_d - 0.2, size=28, p=0.86, drop=260)
    zawieszka(st, t, "NOT WITHOUT GEORGE!", 400, 170, t_wo - 0.1, dur=t_g - t_wo + 0.25, size=32, p=0.86, drop=220)


def s_obiad(st, t, T):
    """Elementy: jadalnia wieczorem (ściana w innym kolorze, okno z nocą, żyrandol) · długi stół z obrusem: indyk, chleb, wino,
    świeczniki z płomykami, karteczka MR. PRESIDENT, krzesła za stołem · „British” — z lewej wchodzą admirał Cockburn (podpis
    ADMIRAL COCKBURN) i dwóch oficerów · „dinner” — z indyka unosi się para · „ate it” — siadają i jedzą: indyk w trzech kęsach
    zostaje kośćmi, chleb znika · „toasted him” — unoszą kieliszki, tabliczka TO THE PRESIDENT! · GAG: gruby oficer czka (HIC!)
    i odchyla się z krzesłem do tyłu."""
    kam(st, t, T, 360, 700, 1.22, side=1, m1=1.32)
    swiatlo(st, t, grade=(1.04, 0.94, 0.82), dim=0.96)
    salon(st, t, kolor=(186, 204, 182), pilastry=True, k=pr(t, 0.0, 0.6), widok="noc", okno_x=600)
    Z0.hang(st, J.zyrandol(), 360, 140, 0.6, pr(t, 0.2, 0.7), t, 620, h=110, drop=400, sway=0.6, shadow=(4, 6, 8, 0.3))
    t_b, t_d, t_a, t_to = sl("British"), sl("dinner"), sl("ate"), sl("toasted")
    t_g = po_kw(-0.15)
    stol_k = pr(t, 0.3, 0.5)
    miejsca = (200, 360, 520)
    goscie = ("cockburn", "oficer", "oficer_gruby")
    # goście: wchodzą z lewej za stół, siadają, jedzą, wznoszą toast
    siada = t >= t_a - 0.45
    for n, (key, x1) in enumerate(zip(goscie, miejsca)):
        wej = ease(pr(t, t_b - 0.5 + 0.2 * n, 1.3))
        x = lerp(-150 - 90 * n, x1, wej)
        jedz = 30 * math.sin((t - t_a) * 16 + n) if t_a <= t < t_to - 0.2 else 0.0
        toast = ease(pr(t, t_to - 0.15, 0.3))
        rece = (lerp(lerp(20, 140, pr(t, t_a - 0.1, 0.2)) + jedz, 165, toast), 8)
        kieliszek = (J.rek("kieliszek"), 34, (0.5, 0.75), 0, False) if t >= t_to - 0.2 else None
        lean = 0.0
        lift = 0.0
        if n == 2 and t >= t_g:
            lift = 18 * math.sin(math.pi * pr(t, t_g, 0.25))
            lean = -18 * ease_out(pr(t, t_g + 0.3, 0.3))
        if siada:
            lalka(st, t, key, x1, 900 + 50 * ease(pr(t, t_a - 0.45, 0.25)), h=270, p=0.68, flip=1 if n < 2 else -1, rece=rece,
                  trzyma=kieliszek, siedzi=True, lean=lean, lift=lift, z=0.1 * n)
        else:
            lalka(st, t, key, x, 900, h=270, p=0.68, flip=1, hop=10 if 0 < wej < 1 else 0, rece=(10, 4), z=0.1 * n)
    # stół z jedzeniem (przed gośćmi)
    Z0.rise(st, J.stol_obiadowy(), 360, 960, 0.7, stol_k, t, 640, w=660, anchor=(0.5, 1.0), wob=0, lift=260)
    blat = 960 - (260 - 20) * 660 / 900
    if stol_k >= 1:
        kesy = int(clamp((t - t_a) / 0.3, 0, 3)) if t >= t_a else 0
        if kesy < 3:
            st.put(J.indyk(), 360, blat + 6, 0.705, h=90 * (1 - 0.22 * kesy), anchor=(0.5, 1.0), shadow=(2, 3, 4, 0.3), z=0.1)
        else:
            st.put(J.rek("kosci"), 360, blat + 6, 0.705, h=50, anchor=(0.5, 1.0), shadow=(2, 3, 4, 0.3), z=0.1)
        if t < t_a + 0.5:
            st.put(J.chleb(), 230, blat + 4, 0.705, h=40, anchor=(0.5, 1.0), shadow=(2, 3, 4, 0.3), z=0.1)
        for n, x in enumerate((470, 505)):
            st.put(J.butelka(), x, blat + 4, 0.705, h=74, anchor=(0.5, 1.0), shadow=(2, 3, 4, 0.3), z=0.11 + 0.01 * n)
        for x in (130, 590):
            st.put(J.swiecznik(), x, blat + 4, 0.705, h=84, anchor=(0.5, 1.0), shadow=(2, 3, 4, 0.3), z=0.12)
            for dx in (-28, 0, 28):
                ogien(st, t, x + dx * 84 / 160 * 1.0, blat + 4 - 84 * (140 / 160), 0.7055, k=1.0, h=13, seed=int(x + dx), z=0.2, n=1,
                      szer=0)
        st.put(J.karteczka(), 300, blat + 40, 0.706, h=26, anchor=(0.5, 1.0), shadow=(2, 3, 3, 0.3), z=0.2)
        if t_d <= t < t_a + 0.9:  # para z indyka
            for m in range(3):
                u = ((t - t_d) * 0.9 + m / 3) % 1.0
                st.put(J.rek("para"), 360 + 10 * math.sin(u * 6 + m), blat - 60 - u * 120, 0.706, h=40 + 30 * u, anchor=(0.5, 0.5),
                       alpha=0.75 * (1 - u), shadow=None, z=0.3)
    zawieszka(st, t, "ADMIRAL COCKBURN", 230, 270, t_b, dur=1.9, size=28, p=0.86, drop=260)
    zawieszka(st, t, "TO THE PRESIDENT!", 360, 300, t_to + 0.05, dur=1.1, size=34, p=0.86, drop=220)
    if t >= t_g:
        zawieszka(st, t, "HIC!", 560, 360, t_g + 0.05, size=40, p=0.86, drop=180)


# ---------- Waszyngton nocą i w burzy ----------

def s_pozar(st, t, T):
    """Elementy: noc nad Waszyngtonem — księżyc i gwiazdy na nitkach, ciemny trawnik i drzewa · Biały Dom z 1814 r. (bez
    portyków) pośrodku, Kapitol z dwoma skrzydłami po prawej na wzgórzu · „Then” — redcoaci z pochodniami wbiegają z lewej
    · „burned the White House” — okna płoną, z dachu buchają płomienie · „the Capitol” — kamera odjeżdża, płonie Kapitol,
    ogień rośnie do końca, iskry, dym, kamera drży · GAG: redcoat wychodzi z kapeluszem prezydenta i wkłada go na głowę,
    tabliczka SOUVENIR!"""
    t_th, t_w, t_c = sl("Then"), sl("White"), sl("Capitol")
    t_g = po_kw(-0.2)
    drz = 5 * pr(t, t_c, 1.0) * noise(t, 70, 6.0)  # kamera drży, kiedy płonie wszystko (Wytyczne 1.23)
    kam(st, t, T, 330, 640, 1.3, side=-1, x1=400, y1=620, m1=1.0, ease_fn=lambda k: ease(clamp((k - 0.3) / 0.5)), dx0=drz, dy0=0.6 * drz)
    swiatlo(st, t, grade=(0.92 + 0.12 * pr(t, t_w, 1.5), 0.86, 0.9 - 0.1 * pr(t, t_w, 1.5)))
    niebo_nocne(st, t, ksiezyc=(140, 200), gwiazd=10)
    Z0.rise(st, J.wzgorze(9, (40, 52, 50), w=1500, h=300, base=80, amp=30), 640, 780, 0.4, 1.0, t, 21, w=1200, anchor=(0.5, 1.0), wob=0, lift=0)
    plon_k = pr(t, t_c - 0.1, 0.9)
    st.put(J.kapitol("ogien" if plon_k > 0.2 else "noc"), 560, 650, 0.42, w=340, anchor=(0.5, 1.0), shadow=(4, 5, 8, 0.3))
    for n, x in enumerate((440, 500, 620, 680)):
        ogien(st, t, x, 590, 0.425, k=plon_k * (0.7 + 0.1 * n), h=60 + 40 * plon_k, seed=20 + n, z=0.2, n=2, szer=24)
    dymy(st, t, 560, 560, 0.41, k=plon_k, seed=5, kolor=(60, 54, 56), w=260, z=0.1)
    for n, x in enumerate((40,)):
        Z0.rise(st, J.drzewo(n, (30, 50, 40)), x, 860, 0.5, 1.0, t, 380 + n, h=300, anchor=(0.5, 1.0), wob=0.3, lift=0)
    Z0.rise(st, J.pole((40, 60, 44), w=1600, h=400), J.CX, 1150, 0.56, 1.0, t, 22, w=1600, anchor=(0.5, 1.0), wob=0, lift=0)
    plon = pr(t, t_w + 0.1, 0.9)
    st.put(J.bialy_dom("ogien" if plon > 0.15 else "noc"), 270, 860, 0.55, w=500, anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.35))
    dach = 860 - 440 * 500 / 900 + 56
    for n, x in enumerate((80, 170, 270, 370, 460)):
        ogien(st, t, x, dach + 6, 0.555, k=plon * (0.6 + 0.4 * pr(t, t_w + 0.3 * n, 1.5)), h=70 + 60 * pr(t, t_c, 1.5), seed=n, z=0.3,
              n=2, szer=30)
    dymy(st, t, 270, dach - 40, 0.545, k=plon, seed=1, w=340, n=4, z=0.1)
    for m in range(14):  # iskry
        u = ((t * 0.6 + m / 14) % 1.0)
        if plon > 0.3:
            st.put(J.glow(), 60 + (m * 53) % 420 + 20 * math.sin(t * 3 + m), dach - u * 360, 0.556, w=16, anchor=(0.5, 0.5), mode="add",
                   alpha=0.9 * (1 - u), shadow=None, tint=(1.0, 0.7, 0.3), z=0.5)
    # redcoaci z pochodniami
    for n, (key, x1) in enumerate((("redcoat", 110), ("redcoat2", 220), ("redcoat3", 420))):
        bieg = ease(pr(t, t_th - 0.4 + 0.15 * n, 1.0))
        x = lerp(-120 - 80 * n, x1, bieg)
        if n == 2 and t >= t_g:  # GAG: kapelusz prezydenta
            na_glowie = t >= t_g + 0.55
            dl = lalka(st, t, key, x1, 900, h=200, p=0.62, flip=-1, rece=(lerp(30, 175, pr(t, t_g, 0.4)), 4),
                       bez_nakrycia=True, z=0.3)
            hx, hy = glowa(key, x1, 900, 200, -1)
            if na_glowie:
                st.put(J.rek("kapelusz_prezydenta"), hx - 2, hy + 8, 0.621, w=70, anchor=(0.5, 0.75), rot=-4, shadow=(2, 3, 3, 0.3), z=0.32)
            elif dl:
                st.put(J.rek("kapelusz_prezydenta"), dl[0], dl[1] - 4, 0.621, w=70, anchor=(0.5, 0.5), shadow=(2, 3, 3, 0.3), z=0.32)
            continue
        dl = lalka(st, t, key, x, 900, h=200, p=0.62, flip=1, hop=10 if 0 < bieg < 1 else 0, rece=(150, 4),
                   trzyma=(J.rek("pochodnia"), 110, (0.5, 0.7), 0, False), z=0.1 * n)
        if dl:
            gx_, gy_ = koniec(dl, 110, 0.7, 0)
            ogien(st, t, gx_, gy_ + 10, 0.625, k=1.0, h=46, seed=30 + n, z=0.5, n=2, szer=12)
    if t >= t_g + 0.5:
        zawieszka(st, t, "SOUVENIR!", 420, 470, t_g + 0.6, size=38, p=0.86, drop=200)


def s_tornado(st, t, T):
    """Elementy: następny dzień, zielonkawe niebo burzy, ciemne chmury · osmalony Biały Dom bez dachu, resztki płomieni i dym ·
    redcoaci stoją przed domem · „next day” — zawieszka 25 AUGUST · „tornado” — z góry zjeżdża papierowa trąba powietrzna
    i wiruje, leje deszcz, płomienie gasną · „hit the city” — trąba porywa dwóch redcoatów i armatę, kręcą się w górze ·
    „British left” — reszta ucieka w lewo, trzymając czaka · GAG: porwany redcoat spada z nieba na uciekających i biegnie
    z nimi, tabliczka TIME TO GO!"""
    kam(st, t, T, 380, 600, 1.08, side=-1, x1=330, m1=1.12)
    t_n, t_t, t_h, t_l = sl("next"), sl("tornado"), sl("hit"), sl("left")
    t_g = po_kw(-0.2)
    swiatlo(st, t, grade=(0.86, 0.92, 0.88))
    st.put(J.niebo("burza"), J.CX, 420, 0.14, w=1500, anchor=(0.5, 0.5), shadow=None)
    for n, (x, y) in enumerate(((120, 160), (420, 120), (650, 200))):
        Z0.hang(st, J.chmura(n, (110, 116, 112)), x + 10 * noise(t, 60 + n, 0.3), y, 0.2 + 0.01 * n, 1.0, t, 70 + n, w=360, sway=1.2,
                strings=(0.3, 0.7), shadow=(6, 8, 10, 0.3))
    Z0.rise(st, J.pole((70, 84, 60), w=1600, h=420), J.CX, 1150, 0.5, 1.0, t, 23, w=1600, anchor=(0.5, 1.0), wob=0, lift=0)
    st.put(J.bialy_dom("spalony"), 360, 800, 0.46, w=580, anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.35))
    gasnie = 1 - pr(t, t_t + 0.2, 1.4)
    for n, x in enumerate((180, 300, 420, 540)):
        ogien(st, t, x, 800 - 440 * 580 / 900 + 90, 0.465, k=0.6 * gasnie, h=90, seed=40 + n, z=0.3, n=2, szer=40)
    dymy(st, t, 360, 520, 0.455, k=1.0, seed=3, kolor=(80, 80, 80), w=320, n=4, z=0.1)
    zawieszka(st, t, "25 AUGUST", 200, 190, t_n - 0.1, dur=2.0, size=38, p=0.86)
    # trąba powietrzna: zjeżdża z góry, jedzie z prawej w lewo, wiruje
    tk = pr(t, t_t - 0.3, 0.8)
    tx = lerp(640, 470, ease(pr(t, t_t, 2.6))) + 20 * math.sin(t * 3)
    if tk > 0:
        faza = int(t / 0.07) % 4
        Z0.hang(st, J.tornado(faza), tx, 60, 0.6, tk, t, 80, h=860, drop=900, sway=2.0, strings=(0.4, 0.6), shadow=(6, 8, 10, 0.35))
    deszcz(st, t, k=pr(t, t_t, 0.5))
    # redcoaci: dwaj porwani przez trąbę, reszta ucieka w lewo
    for n, (key, x0) in enumerate((("redcoat", 120), ("redcoat2", 230), ("redcoat3", 520), ("redcoat", 600))):
        if n >= 2 and t >= t_h - 0.1:  # porwani: krążą wokół trąby
            u = t - t_h + 0.1
            if n == 3 and t >= t_g:  # GAG: spada z nieba na uciekających i biegnie z nimi
                f = pr(t, t_g, 0.45)
                bieg = pr(t, t_g + 0.45, 1.2)
                x = lerp(lerp(tx, 300, f), -200, ease(bieg))
                y = lerp(160, 920, f * f)
                lalka(st, t, key, x, y, h=200, p=0.66, flip=-1, lean=-360 * (1 - f) if f < 1 else -10, hop=12 if bieg > 0 else 0,
                      rece=(150, 150), bez_nakrycia=True, z=0.4)
                continue
            r = 90 + 30 * n
            a = u * 7 + n * 2
            x = tx + r * math.cos(a)
            y = 920 - 520 * ease_out(clamp(u / 1.2)) + 30 * math.sin(a)
            lalka(st, t, key, x, y, h=190, p=0.6 + (0.02 if math.sin(a) > 0 else -0.02), flip=1 if math.cos(a) > 0 else -1, lean=u * 400,
                  rece=(150, 150), bez_nakrycia=True, z=0.3)
            continue
        bieg = pr(t, t_l - 0.2 + 0.1 * n, 1.4)
        x = x0 - 520 * ease(bieg) ** 1.1
        lalka(st, t, key, x, 920 + 8 * n, h=200, p=0.66 + 0.01 * n, flip=-1 if bieg > 0 else 1, hop=12 if 0 < bieg < 1 else 0,
              rece=(175, 10) if bieg > 0 else (10, 4), lean=-10 * (1 if bieg > 0 else 0) + 4 * noise(t, n, 3.0), z=0.2 + 0.05 * n)
    if t >= t_h - 0.1:  # armata w powietrzu
        u = t - t_h + 0.1
        a = u * 6
        st.put(J.armata(), tx + 140 * math.cos(a + 1), 900 - 600 * ease_out(clamp(u / 1.4)) + 40 * math.sin(a), 0.6, w=150, anchor=(0.5, 0.5),
               rot=u * 300, shadow=(4, 6, 6, 0.3), z=0.35)
    else:
        st.put(J.armata(), 600, 940, 0.64, w=150, anchor=(0.5, 1.0), shadow=(4, 6, 6, 0.3), z=0.1)
    if t >= t_g:
        zawieszka(st, t, "TIME TO GO!", 260, 330, t_g + 0.4, size=40, p=0.86, drop=220)
    przod(st, t, kolor=(70, 84, 56))


# ---------- Baltimore ----------

def s_mchenry(st, t, T):
    """Elementy: port w Baltimore nocą — księżyc i gwiazdy, woda, na cyplu po prawej Fort McHenry, z lewej brytyjskie okręty
    · zawieszka BALTIMORE · SEPTEMBER 1814 · „shelled Fort McHenry” — okręty strzelają (błysk, dym), bomby lecą łukiem i pękają nad fortem,
    czerwone smugi rakiet · „25 hours” — księżyc odjeżdża na nitce w lewo, z prawej zjeżdża słońce, niebo jaśnieje (świt)
    · „the flag was still there” — na maszcie fortu wjeżdża w górę ogromna flaga USA (15 gwiazd, 15 pasów) i łopocze · GAG:
    brytyjski marynarz na okręcie patrzy przez lunetę, tabliczka STILL THERE?!, luneta mu opada."""
    kam(st, t, T, 380, 600, 1.06, side=1, x1=390, m1=1.16)
    t_s, t_h, t_f = sl("shelled"), sl("hours"), sl("flag")
    t_g = po_kw(-0.25)
    swit = ease(pr(t, t_h - 0.1, 1.2))
    swiatlo(st, t, grade=(lerp(0.8, 1.04, swit), lerp(0.82, 0.96, swit), lerp(1.0, 0.9, swit)))
    st.put(J.niebo("noc"), J.CX, 420, 0.14, w=1500, anchor=(0.5, 0.5), shadow=None)
    if swit > 0:
        st.put(J.niebo("swit"), J.CX, 420, 0.141, w=1500, anchor=(0.5, 0.5), shadow=None, alpha=swit)
    # księżyc odjeżdża w lewo, słońce zjeżdża z prawej (jedna linia, w jedną stronę — Wytyczne 1.6)
    kx = lerp(430, -160, ease(pr(t, t_h - 0.3, 1.0)))
    Z0.hang(st, J.ksiezyc(), kx, 200, 0.17, 1.0, t, 3, h=100, drop=500, shadow=(4, 6, 8, 0.3))
    sx_ = lerp(900, 560, ease(pr(t, t_h + 0.2, 1.1)))
    if sx_ < 880:
        Z0.hang(st, J.slonce((250, 190, 90)), sx_, 210, 0.17, 1.0, t, 4, h=110, drop=500, shadow=(4, 6, 8, 0.3))
    for i in range(9):
        gx_, gy_ = 60 + i * 74 % 640, 170 + (i * 97) % 200
        odj = pr(t, t_h + 0.05 * i, 0.6)
        Z0.hang(st, J.gwiazdka_nieba(), gx_, gy_ - 400 * ease(odj), 0.175, 1.0, t, 90 + i, h=16, drop=300, sway=0.6, shadow=None)
    Z0.rise(st, J.woda((40, 60, 96), w=1700, h=520, fale=90, seed=7), J.CX, 1160, 0.5, 1.0, t, 31, w=1700, anchor=(0.5, 1.0), wob=0, lift=0,
            tint=(lerp(0.8, 1.15, swit), lerp(0.85, 1.1, swit), 1.0))
    st.put(J.fort_mchenry("noc" if swit < 0.5 else "swit"), 520, 730, 0.52, w=520, anchor=(0.5, 1.0), shadow=(4, 5, 8, 0.3))
    maszt_x, maszt_y = 520, 730 - 260 * 520 / 760
    # flaga wjeżdża na maszt i łopocze
    fl = ease(pr(t, t_f - 0.25, 0.8))
    if fl > 0:
        fy = lerp(maszt_y + 120, maszt_y + 6, fl)
        st.put(J.flaga_usa(), maszt_x + 2, fy, 0.521, w=170, anchor=(0.0, 0.0), sx=0.9 + 0.1 * math.sin(t * 6), rot=-2 + 3 * math.sin(t * 4),
               shadow=(3, 4, 6, 0.3), z=0.2)
    # okręty strzelają, bomby pękają nad fortem
    for n, (x, y, h) in enumerate(((160, 800, 150), (300, 760, 110))):
        st.put(J.okret(), x, y + 4 * math.sin(t * 1.5 + n), 0.55 + 0.02 * n, h=h, anchor=(0.5, 1.0), rot=1.5 * math.sin(t * 1.3 + n), shadow=(4, 5, 8, 0.3),
               z=0.1)
        st.put(J.bandera_uk(), x - h * 0.46, y - h * 0.62, 0.551 + 0.02 * n, h=h * 0.2, anchor=(1.0, 0.0), rot=3 * math.sin(t * 4 + n), shadow=None, z=0.11)
    # ostrzał zaczyna się po słowach „shelled Fort McHenry” — wystrzał na „shelled” zagłuszał nazwę fortu (Whisper w miksie 29.11)
    # przed nimi same rakiety z czerwoną smugą (ciche — „the rockets' red glare” nocą)
    t_m = sl("McHenry", koniec=True)
    strzaly = [(0.7, "rakieta"), (1.5, "rakieta")] + [(t_m + 0.05 + 0.5 * i, "rakieta" if i == 2 else "kula") for i in range(4)
                                                    if t_m + 0.05 + 0.5 * i < t_h + 0.6]
    for i, (t0, rodzaj) in enumerate(strzaly):
        zx, zy = (200, 660) if i % 2 == 0 else (330, 660)
        if rodzaj == "kula":
            blysk(st, zx, zy, 0.57, t, t0, r=140, dl=0.25)
        u = pr(t, t0, 1.0)
        if 0 < u < 1:
            bx = lerp(zx, 520 + 30 * (i % 3), u)
            by = lerp(zy, 380 - 20 * (i % 2), u) - 160 * math.sin(math.pi * u)
            if rodzaj == "rakieta":  # rakieta z czerwoną smugą
                for m in range(6):
                    uu = max(0.0, u - 0.04 * m)
                    st.put(J.glow(), lerp(zx, 520, uu), lerp(zy, 380, uu) - 160 * math.sin(math.pi * uu), 0.5, w=26 - 3 * m, anchor=(0.5, 0.5),
                           mode="add", alpha=0.9 - 0.12 * m, shadow=None, tint=(1.0, 0.25, 0.15), z=0.5)
            else:
                st.put(J.rek("kula"), bx, by, 0.5, h=16, anchor=(0.5, 0.5), shadow=None, z=0.5)
        w_ = pr(t, t0 + 1.0, 0.35)
        if 0 < w_ < 1:
            st.put(J.bomba_wybuch(i), 520 + 30 * (i % 3), 380 - 20 * (i % 2), 0.5, h=150 * (0.6 + 0.4 * w_), anchor=(0.5, 0.5), alpha=1 - w_ ** 2,
                   shadow=None, z=0.6)
        d_ = pr(t, t0, 1.5)
        if 0 < d_ < 1 and rodzaj == "kula":
            st.put(J.dym(i % 3, (180, 176, 170)), zx + 20 * d_, zy - 40 * d_, 0.571, w=120 + 80 * d_, anchor=(0.5, 0.5), alpha=0.7 * (1 - d_),
                   shadow=None, z=0.4)
    # GAG: marynarz z lunetą za relingiem bliższego okrętu (reling w przedplanie)
    st.put(J.poklad(), 200, 1110, 0.76, w=620, anchor=(0.5, 1.0), shadow=(0, -6, 10, 0.4), z=0.5)
    opada = ease(pr(t, t_g + 0.4, 0.4))
    if t >= t_f - 0.6:
        dl = lalka(st, t, "marynarz", 170, 980, h=250, p=0.74, k=pr(t, t_f - 0.6, 0.4), flip=1, rece=(lerp(95, 30, opada), lerp(80, 20, opada)),
                   z=0.3)
        if dl:
            st.put(J.rek("luneta"), dl[0] - 10, dl[1] - 6, 0.741, w=120, anchor=(0.12, 0.5), rot=-6 + 50 * opada, shadow=(3, 4, 4, 0.3), z=0.35)
    if t >= t_g:
        zawieszka(st, t, "STILL THERE?!", 300, 330, t_g + 0.15, size=40, p=0.86, drop=220)
    zawieszka(st, t, "BALTIMORE · SEPTEMBER 1814", 360, 160, 0.35, dur=2.6, size=30, p=0.86)


def s_hymn(st, t, T):
    """Elementy: pokład statku rozejmowego o poranku: reling, maszt z żaglem, woda, w oddali Fort McHenry z wielką flagą ·
    „lawyer” — wysuwa się Francis Scott Key w czarnym fraku, podpis FRANCIS SCOTT KEY, LAWYER, patrzy na flagę · „wrote
    a poem” — pisze piórem na kartce, z kartki wylatują nuty · „national anthem” — nuty krążą, nad fortem wybuchają fajerwerki,
    z góry zjeżdża tabliczka THE STAR-SPANGLED BANNER · GAG: brytyjski marynarz obok zaczyna nucić melodię (nuty z ust),
    łapie się na tym, milknie i rozgląda się, tabliczka OOPS. · kurtyna się zasuwa (render)."""
    kam(st, t, T, 380, 640, 1.18, side=-1, x1=360, m1=1.04)
    t_l, t_w, t_a = sl("lawyer"), sl("wrote"), sl("anthem")
    t_g = po_kw(0.1)
    swiatlo(st, t, grade=(1.04, 1.0, 0.94))
    st.put(J.niebo("rano"), J.CX, 420, 0.14, w=1500, anchor=(0.5, 0.5), shadow=None)
    Z0.hang(st, J.slonce(), 150, 190, 0.17, 1.0, t, 2, h=100, shadow=(4, 6, 8, 0.3))
    Z0.rise(st, J.woda((70, 110, 150), w=1700, h=500, fale=80, seed=9), J.CX, 1100, 0.4, 1.0, t, 41, w=1700, anchor=(0.5, 1.0), wob=0, lift=0)
    st.put(J.fort_mchenry("dzien"), 520, 650, 0.42, w=300, anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.3))
    mx_, my_ = 520, 650 - 260 * 300 / 760
    st.put(J.flaga_usa(), mx_ + 2, my_ + 4, 0.421, w=110, anchor=(0.0, 0.0), sx=0.9 + 0.1 * math.sin(t * 6), rot=-2 + 3 * math.sin(t * 4),
           shadow=(2, 3, 4, 0.3), z=0.2)
    for n, (t0, x, y, kol) in enumerate(((t_a - 0.1, 470, 330, (230, 60, 60)), (t_a + 0.3, 600, 280, (240, 240, 230)), (t_a + 0.7, 400, 260, (70, 110, 220)),
                                         (t_a + 1.1, 560, 360, (240, 200, 80)))):
        u = pr(t, t0, 0.9)
        if 0 < u < 1:
            st.put(J.fajerwerk(kol), x, y, 0.45, h=200 * ease_out(u), anchor=(0.5, 0.5), alpha=1 - u ** 3, shadow=None, z=0.3)
            st.put(J.glow(), x, y, 0.45, w=260 * u, anchor=(0.5, 0.5), mode="add", alpha=0.5 * (1 - u), shadow=None, tint=tuple(c / 255 for c in kol), z=0.29)
    st.put(J.maszt(), 70, 1000, 0.7, h=900, anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.35))
    # Key przy relingu
    pis = 18 * math.sin((t - t_w) * 13) if t_w <= t < t_a + 0.6 else 0.0
    dl = lalka(st, t, "key", 360, 930, h=330, p=0.74, k=pr(t, t_l - 0.4, 0.5), flip=1, rece=(lerp(10, 60, pr(t, t_w - 0.3, 0.3)) + pis, 70),
               trzyma=(J.rek("pioro"), 50, (0.5, 0.95), -25, False) if t >= t_w - 0.3 else None,
               trzyma_tyl=(J.rek("kartka"), 70, (0.5, 0.25), 0, False) if t >= t_w - 0.3 else None, z=0.2)
    zawieszka(st, t, "FRANCIS SCOTT KEY, LAWYER", 360, 280, t_l - 0.05, dur=t_w - t_l + 0.6, size=26, p=0.86, drop=260)
    if dl and t >= t_w:
        for m in range(7):  # nuty wylatują z kartki i krążą
            u = (t - t_w - 0.25 * m)
            if u <= 0:
                continue
            a = u * 2.2 + m
            nx = dl[0] + 40 + 150 * math.sin(a) * min(1.0, u)
            ny = dl[1] - 60 - 120 * u + 20 * math.cos(a * 1.3)
            if ny < 200:
                continue
            st.put(J.rek("nuta" if m % 2 else "nuta2"), nx, ny, 0.8, h=34, anchor=(0.5, 0.5), rot=12 * math.sin(a * 2), shadow=(2, 3, 3, 0.3),
                   alpha=min(1.0, u * 4), z=0.6)
    zawieszka(st, t, "THE STAR-SPANGLED BANNER", 380, 230, t_a + 0.2, size=30, p=0.86, drop=300)
    # GAG: brytyjski marynarz zaczyna nucić melodię hymnu (nuty z ust), łapie się na tym, milknie i rozgląda się
    nuci = t_g <= t < t_g + 1.0
    zlapal = t >= t_g + 1.0
    rozglada = zlapal and t < t_g + 2.2
    lalka(st, t, "marynarz2", 600, 940, h=300, p=0.72, k=pr(t, 0.3, 0.5),
          flip=(1 if (t - t_g - 1.0) % 0.6 < 0.3 else -1) if rozglada else -1, rece=(8, 6), lean=3 * math.sin(t * 6) if nuci else 0.0, z=0.1)
    if t >= t_g:
        gx_, gy_ = glowa("marynarz2", 600, 940, 300, -1)
        for m in range(4):
            u = t - t_g - 0.22 * m
            if 0 < u < 1.2 and t_g + 0.22 * m < t_g + 1.0:
                st.put(J.rek("nuta" if m % 2 else "nuta2"), gx_ - 30 - 40 * u, gy_ + 40 - 110 * u + 10 * math.sin(u * 8), 0.73, h=26,
                       anchor=(0.5, 0.5), alpha=1 - pr(u, 0.8, 0.4), shadow=(2, 3, 3, 0.3), z=0.5)
    if t >= t_g + 0.9:
        zawieszka(st, t, "OOPS.", 600, 420, t_g + 0.95, size=40, p=0.86, drop=180)
    Z0.rise(st, J.poklad(), J.CX, 1160, 0.8, 1.0, t, 42, w=1500, anchor=(0.5, 1.0), wob=0, lift=0, shadow=(0, -6, 10, 0.4))
