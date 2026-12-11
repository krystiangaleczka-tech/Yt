"""Ujęcia prologu (kurtyna startu) i aktu I filmu o Warrenie Buffetcie „The Richest Man on Earth Lived in a $31,500 House”
(szkic B „Dom”, 8.12.2026): funkcja `s_<klucz>(st, w, t, T)` na ujęcie. Akt II dopisze się tutaj, akty III–IV są
w ujecia_b.py.

st — scena (papier.Stage), w — stan świata z początku ujęcia (scena.stan), t — czas akcji od początku ujęcia, T — długość.
Każde ujęcie z kwestią ma 2–4 wydarzenia na słowach lektora (`sl("klucz", "słowo")`), gag w pauzie po kwestii (`po_kw`).
Ujęcie dłuższe niż 5 s zmienia plan kamery na słowie z „CIĘCIE” w opisie rozpiski (`plany()`), a żaden kadr nie stoi bez
zmiany dłużej niż ok. 4,5 s. Zapowiedź (zap_*) render składa ze skrótów (render.WYCINEK). Lista elementów każdego ujęcia
(kto, co, gdzie, na którym słowie, gag) jest w docstringu funkcji (CLAUDE.md, Wytyczne 0). Lalki stawia silnik układu
(uklad_wb → uklad.py): ręce z łokciem, rzeczy w dłoni z właścicielem, kontrola każdej klatki (Wytyczne 1.32).
"""
import math
import random
import re

import uklad_wb as K
import zestaw_wb as J
from dane import HAK, kwestia, okno_kwestii, slowa_kwestii, slowa_nagrania, ujecia  # noqa: F401
from papier import Cam, back
from scena import (B50_DRZWI, B50_ZEGAR, BUDKA, COL_DRZWI, COL_DW, CX, DOM_B, DROGA_Y, DRZWI_KUCH, DRZWI_ZAKLAD, FASADA, I, KUCHENKA, P, P_BUDKA,  # noqa: F401
                   P_DOM, P_SKLEP, SKLEP_B, STOPY, SZEREG, TABLICA42, TABLICE_PARKIET, Z0, ark_pkt, biuro42_sc, biuro50_sc, blysk,
                   budka_pkt, clamp, columbia_sc, dom_drzwi, dom_okno, drive_sc, ease, ease_out, ganek, kam, kuchenka_blat,
                   kuchnia_sc, kurz, lerp, noise, omaha_sc, papiery, papiery_deszcz, para, parkiet_sc, plama, podpis, pr, PLOT_43,
                   P_GEICO, P_GEICO_IN, P_GEICO_SKRZ, geico_klamka, geico_otwor, geico_sc, P_B6, P_B6_DRZWI, biuro6_sc, P_GR_DRZWI, gabinet_gr_sc,
                   sklep_drzwi, sklep_sc, swiatlo, tablica42_pkt, waszyngton_sc, zaklad_sc, zawieszki)

_UJ = {u[2]: u for u in ujecia()}
SKORA = (238 / 255, 206 / 255, 172 / 255)  # barwa skóry lalek zestawu (zasłona oka przy mrugnięciu)
NOC = (0.66, 0.7, 0.86)  # nocne światło na lalkach i autach (jak scena.omaha_sc)


def _n(s):
    return re.sub(r"[^a-z0-9']", "", s.lower())


def _slowa(klucz):
    return [_n(s) for s in slowa_kwestii(kwestia(_UJ[klucz][7]))]


def sl(klucz, slowo, n=1):
    """Chwila (s od początku ujęcia), w której lektor zaczyna mówić `slowo` (n-te wystąpienie): z czasów słów prawdziwego
    nagrania (dane.slowa_nagrania), a zanim nagranie powstanie — z tempa rozpiski. Słowa liczone jak w dane.slowa_kwestii:
    liczby słownie, łącznik dzieli słowo („2008” → „two”, „thirty-one” → „thirty”)."""
    start, dl = okno_kwestii(_UJ[klucz][7], klucz in HAK)
    ws = _slowa(klucz)
    cel = _n(slowa_kwestii(slowo)[0])
    trafy = [i for i, s in enumerate(ws) if s.startswith(cel)]
    if not trafy:
        raise KeyError(f"{klucz}: słowa „{slowo}” nie ma w kwestii")
    i = trafy[min(n, len(trafy)) - 1]
    real = slowa_nagrania(_UJ[klucz][7])
    if real and len(real) == len(ws):
        return start + real[i]
    return start + dl * i / len(ws)


def po_kw(klucz, d=0.2):
    """Chwila `d` s po ostatnim słowie kwestii (koniec nagrania) — gag i puenta po kwestii."""
    start, dl = okno_kwestii(_UJ[klucz][7], klucz in HAK)
    return start + dl + d


def koniec(st, w, t, dim=1.0, extra=(1.0, 1.0, 1.0)):
    swiatlo(st, w, t, extra=extra, dim=dim)
    zawieszki(st, t, w)


def plany(st, t, klucz, *ustawienia, pf=0.8):
    """Kamera z cięciami na słowach: ustawienia = [(od, x, y, m[, pf]), …]; od — słowo, sekunda albo None (początek);
    x, y, m mogą być funkcjami czasu (jazda za postacią). Od chwili `od` kamera stoi w nowym planie (twarde cięcie),
    w obrębie planu lekko dojeżdża."""
    akt, t0 = ustawienia[0], 0.0
    for u in ustawienia:
        ts = 0.0 if u[0] is None else (u[0] if isinstance(u[0], (int, float)) else sl(klucz, u[0]))
        if t >= ts:
            akt, t0 = u, ts
    x, y, m = (v(t) if callable(v) else v for v in akt[1:4])
    kam(st, t, I[klucz] + int(t0 * 10), x, y, m * (1 + 0.025 * min(1.0, (t - t0) / 4.0)), akt[4] if len(akt) > 4 else pf)


def rzecz(st, t, nazwa, spr, szk, h, chwyt=(0.5, 0.2), rot=0.0, reka="przod", z=0.08, sx=None, napis=False, tint=None, alpha=1.0, p=None):
    """Rzecz w dłoni (punkt chwytu w ułamkach wycinka leży w dłoni; Wytyczne 1.28) z właścicielem w układzie.
    napis=True — rzecz z napisem nie odbija się z lalką zwróconą w lewo (Wytyczne 1.13). p — plan rzeczy (domyślnie lalki)."""
    if szk is None:
        return None
    u = K.uk(st, t)
    hx, hy = szk[reka]["dlon"]
    if napis and szk["flip"] < 0:
        chwyt, sx = (1 - chwyt[0], chwyt[1]), 1
    kw = {} if tint is None else dict(tint=tint)
    u.put(nazwa, spr, hx, hy, szk["p"] if p is None else p, "rzecz", h=h, anchor=chwyt, rot=rot * szk["flip"],
          sx=szk["flip"] if sx is None else sx, z=z, alpha=alpha, **kw)
    u.dotyka(nazwa, (hx, hy, szk["p"]), f"{nazwa}: w dłoni", 3.0)
    return hx, hy


def w_zasiegu(s, cel, reka="przod"):
    return K.w_zasiegu(s, cel, reka=reka)


def nie_przy_barku(s, c, reka="przod"):
    """Cel dłoni nie bliżej barku, niż sięga zgięta ręka (|L1 − L2|): bliższy cel ręka mija, a kontrola układu go nie uzna."""
    bx, by = s["bark_" + reka]
    lo = abs(s["L"][0] - s["L"][1]) + 1.0
    d = math.hypot(c[0] - bx, c[1] - by)
    return c if d >= lo or d == 0 else (bx + (c[0] - bx) * lo / d, by + (c[1] - by) * lo / d)


def _bump(t, t0, d=0.15):
    return max(0.0, 1.0 - abs(t - t0) / d)


def rzad(st, t, nazwa, p):
    """Własny rząd układu tej klatki (lalka w aucie, za autem, w drzwiach domu, na drabinie)."""
    K.uk(st, t).rzedy[nazwa] = p
    return nazwa


def mrug(st, szk, t, t0, dl=0.14):
    """Mrugnięcie: powieki (plamki w barwie skóry) zasłaniają oczy lalki przez dl s od t0."""
    if szk is None or not t0 <= t < t0 + dl:
        return
    for u_, v_ in ((137, 124), (171, 122)):
        x, y = szk["punkt"](u_, v_)
        st.put(Z0.prop("kulka"), x, y, szk["p"], h=15 * szk["sc"] * 1.6, anchor=(0.5, 0.5), tint=SKORA, shadow=None, z=0.02)


def gwiazdki(st, szk, t, k=1.0, n=4, r=60):
    """Gwiazdki oszołomienia nad głową (Wytyczne 1.20)."""
    if szk is None or k <= 0:
        return
    gx, gy = szk["punkt"](152, 40)
    for j in range(n):
        a = t * 6.0 + j * 2 * math.pi / n
        st.put(Z0.prop("gwiazdka"), gx + math.cos(a) * r * szk["sc"] / 0.5, gy - 10 + math.sin(a) * 14, szk["p"], h=26 * k,
               anchor=(0.5, 0.5), rot=t * 200 + j * 40, shadow=(2, 3, 3, 0.35), z=0.09 if math.sin(a) > 0 else -0.09, tint=(1.0, 0.86, 0.3))


def lot(t, t0, dl, a, b, wys=120):
    """Punkt rzutu łukiem z a do b (moneta, gazeta, kulka): (x, y, f) w chwili t, f 0..1; None przed i po locie."""
    f = (t - t0) / dl
    if not 0 <= f <= 1:
        return None
    return lerp(a[0], b[0], f), lerp(a[1], b[1], f) - wys * math.sin(math.pi * f), f


# ---------------------------------------------------------------- prolog i hak: parkiet giełdy jesienią 2008

MAKLERZY = (("makler 1", "wb_makler1", 250, 1), ("makler 2", "wb_makler2", 440, -1), ("makler 3", "wb_makler3", 860, 1),
            ("makler 4", "wb_makler4", 1050, -1))


def tlum(st, t, dx=None, kat=None, hop=1.0, flip=None, lean=None, tint=None):
    """Czterech maklerów na parkiecie: drepczą w miejscu i odwracają się w panice, w dłoni kartki zleceń (zasiew od kurtyny
    startu). dx(n), kat(n), flip(n), lean(n) — przesunięcie, kąt przedniej ręki, kierunek i pochylenie maklera n."""
    out = []
    for n, (nm, key, x0, f0) in enumerate(MAKLERZY):
        x = x0 + 18 * math.sin(t * (2.3 + 0.4 * n) + n) + (dx(n) if dx else 0.0)
        fl = flip(n) if flip else (f0 if math.cos(t * (1.1 + 0.3 * n) + 2 * n) > -0.55 else -f0)
        k_ = kat(n) if kat else 105 + 40 * math.sin(t * (5 + n) + n)
        s = K.lalka(st, t, nm, key, x, 300, flip=fl, hop=9 * hop, przod=k_, tyl=lambda s_, n=n: -15 + 15 * math.sin(t * 4 + n),
                    lean=lean(n) if lean else 0.0, glebia=0.2 * n, tint=tint)
        rzecz(st, t, f"kartki ({nm})", J.kartka_wb(n % 3), s, 46, chwyt=(0.3, 0.85), rot=-20)
        out.append(s)
    return out


def makler5(st, t, x, lean=0.0, sink=0.0, przod=150, tyl=120, flip=1, hop=10, narecze=True):
    """Makler z naręczem papierów (żółta marynarka): biegnie przez parkiet od kurtyny startu, potyka się w „b_panika”,
    w „b_banki” spada mu na plecy tablica kursów."""
    s = K.lalka(st, t, "makler 5", "wb_makler5", x, 300, flip=flip, lean=lean, sink=sink, hop=hop, przod=przod, tyl=tyl, glebia=0.9)
    if narecze and s:
        rzecz(st, t, "naręcze papierów", J.kartka_wb(1), s, 70, chwyt=(0.5, 0.6), rot=10)
        rzecz(st, t, "naręcze papierów 2", J.kartka_wb(2), s, 64, chwyt=(0.4, 0.5), rot=-14, reka="tyl", z=-0.04)
    return s


def banknoty_lot(st, t, t0, dl=1.6):
    """Kilka banknotów przelatuje na nitce nad parkietem z lewej w prawo i znika za kulisą."""
    for j in range(4):
        f = (t - t0 - 0.12 * j) / dl
        if not 0 < f < 1:
            continue
        x = lerp(-120, 1420, f)
        y = 150 + 30 * j + 18 * math.sin(f * 9 + j)
        st.line([(x, -240), (x, y)], P.rekwizyty, width=1.0, color=(70, 56, 44), alpha=0.6)
        st.put(J.banknot(), x, y, P.rekwizyty, h=34, anchor=(0.5, 0.0), rot=14 * math.sin(f * 7 + j), shadow=(3, 5, 5, 0.3))


def x_maklera5_tytul(t):
    """Makler z naręczem papierów w „tytul”: od 1,9 s wbiega z lewej (290 px/s); „b_panika” (ciąg) podejmuje go w miejscu,
    w którym „tytul” się skończył."""
    return -140 + 290 * (t - 1.9)


POTKNIECIE_X = 552  # „b_panika”: tu makler z naręczem potyka się przed tłumem (z tego miejsca „b_banki” zaczyna jego ucieczkę)


def s_tytul(st, w, t, T):
    """Kurtyna startu rozsuwa się na gotowy parkiet giełdy jesienią 2008 (kurtynę rysuje render, KURTYNA_START): tablice
    kursów migają na czerwono, kartki zleceń opadają z góry, fasada banku w głębi, czterech maklerów drepcze z kartkami
    w dłoni · »money« nad parkietem przelatuje na nitce kilka banknotów i znika za kulisą · 2,0 s makler z naręczem
    papierów wbiega z lewej (tak zaczyna się „b_panika”)."""
    kam(st, t, I["tytul"], 640, 380, 1.0 + 0.04 * ease(pr(t, 0.3, T)), 0.8)
    parkiet_sc(st, t, w)
    papiery_deszcz(st, t, P.lalki - 0.01, n=10, seed=2)
    tlum(st, t)
    if t > 1.9:
        makler5(st, t, x_maklera5_tytul(t))
    banknoty_lot(st, t, sl("tytul", "money") - 0.2)
    koniec(st, w, t)


def s_b_panika(st, w, t, T):
    """Ciąg „tytul”: ten sam parkiet, tablice migają na czerwono, kartki fruwają, czterech maklerów w tych samych miejscach
    · makler z naręczem papierów biegnie z lewej · »2008« zawieszka „Wall Street, 2008” zjeżdża na nitce nad parkietem
    · 1,8 s makler potyka się, papiery z naręcza fruwają nad tłumem i opadają · zawieszka odjeżdża przed cięciem; makler
    podnosi się."""
    t_trip = 1.8
    kam(st, t, I["b_panika"], 640, 380, 1.04 + 0.06 * ease(pr(t, 0.0, T)), 0.8)
    parkiet_sc(st, t, w)
    papiery_deszcz(st, t, P.lalki - 0.01, n=12, seed=3)
    tlum(st, t)
    x0 = x_maklera5_tytul(_UJ["tytul"][5])  # ciąg: biegnie dalej z miejsca, w którym skończył „tytul” (kontrola ciągłości 8.12)
    x5 = lerp(x0, POTKNIECIE_X, min(t, t_trip) / t_trip) + 40 * ease(pr(t, t_trip, 0.3))
    pada = ease(pr(t, t_trip, 0.22)) * (1 - ease(pr(t, 2.55, 0.4)))
    makler5(st, t, x5, lean=72 * pada, sink=0.32 * pada, przod=150 - 100 * pada, tyl=120 - 80 * pada, hop=10 * (t < t_trip),
            narecze=t < t_trip + 0.05)
    papiery(st, t, t_trip + 0.05, x5 + 60, 520, P.rekwizyty - 0.01, n=16, seed=4, rozrzut=420, czas=2.2, h=40, gora=(160, 320))
    podpis(w, t, "Wall Street, 2008", 640, 250, sl("b_panika", "2008"), T - sl("b_panika", "2008") - 0.75)
    koniec(st, w, t)


TABLICA_W = 500  # szerokość tablicy kursów (scena.parkiet_sc)


def s_b_banki(st, w, t, T):
    """Ciąg „b_panika”: tłum maklerów, papiery opadają, makler z naręczem podnosi się · »Banks« CIĘCIE na fasadę banku
    w głębi: kolumny pękają · »collapsing« fasada osuwa się za posadzkę w kłębie kurzu · »Wall Street« CIĘCIE: maklerzy
    tratują się pod lewą tablicą kursów, makler 5 dobiega pod nią · »selling« CIĘCIE na cały parkiet: wszyscy podnoszą
    ręce z kartkami, tabliczka „SELL! SELL! SELL!” · gag po kwestii: lewa tablica urywa się z nitek i spada maklerowi 5 na
    plecy — ucieka z nią w prawo za kulisę."""
    t_b, t_col, t_ws, t_sell = (sl("b_banki", s_) for s_ in ("banks", "collapsing", "wall", "selling"))
    t_gag = po_kw("b_banki", 0.1)
    plany(st, t, "b_banki", (None, 640, 380, 1.05), ("banks", 640, 400, 1.6, P.miasto), ("wall", 400, 350, 1.35), ("selling", 640, 380, 1.0))
    pekla = ease(pr(t, t_b, 0.5))
    osuwa = ease(pr(t, t_col, 1.1))
    spada = pr(t, t_gag, 0.28)  # tablica w locie: 0..1
    parkiet_sc(st, t, w, pekla=pekla, osuwa=osuwa, kurz_t0=t_col + 0.2, tablice=(spada <= 0, True))
    papiery_deszcz(st, t, P.lalki - 0.01, n=12, seed=5)
    tratuja = pr(t, t_ws, 0.3) * (1 - pr(t, t_sell, 0.2))
    rece = ease(pr(t, t_sell, 0.25))
    tlum(st, t, dx=lambda n: (-70 if n == 1 else 50 if n == 0 else 0) * tratuja, hop=1 + 2.5 * tratuja,
         kat=lambda n: lerp(105 + 40 * math.sin(t * (5 + n) + n), 168, rece),
         lean=lambda n: 14 * math.sin(t * 9 + n) * tratuja)
    # makler 5: wstaje, zbiera papiery, biegnie pod lewą tablicę; tablica spada mu na plecy i ucieka z nią w prawo
    x0 = 610
    biegnie = ease(pr(t, t_ws - 0.4, 0.7))
    ucieka = pr(t, t_gag + 0.45, T - t_gag - 0.45)
    x5 = lerp(lerp(x0, 330, biegnie), 1560, ucieka ** 1.3)
    kuca = ease(pr(t, t_gag + 0.25, 0.12)) * (1 - 0.5 * ease(pr(t, t_gag + 0.45, 0.2)))
    s5 = makler5(st, t, x5, lean=20 * kuca + 10 * (ucieka > 0), sink=0.12 * kuca, flip=1 if (biegnie <= 0 or biegnie >= 1) else -1,
                 przod=lerp(150, 168, rece) if spada <= 0 else 160, tyl=120, hop=10 * (0 < biegnie < 1 or ucieka > 0), narecze=True)
    tx, ty, _ = TABLICE_PARKIET[0]
    if spada > 0 and s5:  # tablica: najpierw spada (przyspiesza), potem leży maklerowi na plecach
        plecy = s5["punkt"](110, 250)
        if spada < 1:
            yy = lerp(ty, plecy[1] - 150, spada * spada)
            xx = lerp(tx, plecy[0], spada)
            rot = 6 * spada
            for k_ in (0.15, 0.85):  # urwane nitki podskakują w górę
                sx_ = tx + (k_ - 0.5) * TABLICA_W
                st.line([(sx_, -240), (sx_, ty - 60 * spada)], P.miasto + 0.02, width=1.1, color=(70, 56, 44), alpha=0.7 * (1 - spada))
        else:
            xx, yy, rot = plecy[0], plecy[1] - 150, 8 + 2 * math.sin(t * 20)
        K.uk(st, t).put("tablica kursów (spada)", J.tablica_kursow(0), xx, yy, P.lalki + 0.016, "rzecz", w=TABLICA_W, anchor=(0.5, 0.0),
                        rot=rot, shadow=(5, 8, 10, 0.4))
    if t > t_sell:
        podpis(w, t, "SELL! SELL! SELL!", 640, 250, t_sell, 1.4)
    koniec(st, w, t)


WOZEK_H = 180  # wózek sklepowy (arkusz 380 × 300): rączka po lewej, kosz po prawej — Warren pcha go w prawo


def wozek(st, t, szk, x, sy=1.0, rot=0.0, y=STOPY):
    """Pusty wózek sklepowy przed Warrenem: rączka w jego przedniej dłoni (kontrola „dłoń trzyma rączkę”)."""
    u = K.uk(st, t)
    p = szk["p"] - 0.002 if szk else P.lalki
    u.put("wózek", J.wozek_sklepowy(), x, y, p, "rzecz", h=WOZEK_H, sy=sy, anchor=(0.5, 1.0), rot=rot, shadow=(4, 6, 8, 0.35))
    return wozek_raczka(x, sy, y)


def wozek_raczka(x, sy=1.0, y=STOPY):
    """Rączka wózka w kadrze (wózek ugięty: sy < 1 ściska go tylko w pionie)."""
    return ark_pkt((380, 300), J.WOZEK_RACZKA[0], J.WOZEK_RACZKA[1], x, y, wd=WOZEK_H * 380 / 300, hd=WOZEK_H * sy)


def warren_z_wozkiem(st, t, x, lean=0.0, hop=8.0, sy=1.0, tint=None):
    """Warren W5 w swetrze pcha pusty wózek (rączka w przedniej dłoni); x — Warren, wózek 150 px przed nim."""
    xr, yr = wozek_raczka(x + 150, sy)
    s = K.lalka(st, t, "Warren", "wb_warren5", x, 300, flip=1, lean=lean, hop=hop, przod=lambda s_: w_zasiegu(s_, (xr, yr)),
                tyl=lambda s_: w_zasiegu(s_, (xr - 6, yr + 4), "tyl"), glebia=0.6, tint=tint)
    wozek(st, t, s, x + 150, sy=sy)
    return s


def s_b_zakupy(st, w, t, T):
    """Ciąg „b_banki”: lewej tablicy już nie ma, tłum maklerów z kartkami w górze · »old man« pod prąd tłumu wjeżdża z lewej
    siwy Warren w swetrze z pustym wózkiem sklepowym (podpis „Warren Buffett”) · »Omaha« maklerzy 1 i 2 biegną w lewo
    i odbijają się od wózka · »opposite« CIĘCIE: tłum rozstępuje się na boki jak morze, Warren z pustym wózkiem staje na
    środku parkietu."""
    t_old, t_om, t_op = (sl("b_zakupy", s_) for s_ in ("old", "omaha", "opposite"))
    plany(st, t, "b_zakupy", (None, 560, 400, 1.2), ("opposite", 640, 380, 1.0))
    parkiet_sc(st, t, w, tablice=(False, True), bank=False)
    papiery_deszcz(st, t, P.lalki - 0.01, n=10, seed=6)
    xw = lerp(-260, 420, ease_out(pr(t, t_old - 0.3, t_op + 0.2 - t_old)))
    biegna = ease(pr(t, 0.2, t_om - 0.2))
    odbicie = _bump(t, t_om + 0.1, 0.35)
    rozstep = ease(pr(t, t_op, 0.8))
    cele = (-170, -250, 210, 140)  # rozstęp: lewi na lewą krawędź, prawi na prawą
    dx = lambda n: (lerp(0, (-120, -170)[n] if n < 2 else 0, biegna) + (110, 90, 0, 0)[n] * odbicie) * (1 - rozstep) + cele[n] * rozstep
    tlum(st, t, dx=dx, flip=lambda n: (-1 if n < 2 else 1) if rozstep > 0.05 else (-1 if (n < 2 and biegna < 1) else MAKLERZY[n][3]),
         lean=lambda n: -20 * odbicie if n < 2 else 0.0, hop=1.0 + 1.2 * (0 < biegna < 1))
    warren_z_wozkiem(st, t, xw, hop=8 * (xw < 419))
    podpis(w, t, "Warren Buffett", 640, 200, t_old + 0.2, t_op - t_old - 0.1)
    koniec(st, w, t)


def wiezowiec_do_wozka(st, t, x_koszyk, t0, n, sy):
    """Wieżowiec banku zjeżdża na nitce do kosza wózka (nitka znika, kiedy stanie)."""
    k = ease(pr(t, t0, 0.45))
    if k <= 0:
        return
    h = 270
    dno = STOPY - WOZEK_H * sy + 150 * WOZEK_H * sy / 300  # dno wieżowca w połowie kosza (przód kosza go zasłania)
    xx = x_koszyk + (-34 if n == 0 else 30)
    J.hang(st, J.wiezowiec(n), xx, dno - h, P.lalki + 0.004, k, t, 300 + n, drop=520, sway=0.25 if k < 1 else 0.05, string=k < 0.999,
           h=h, shadow=(4, 6, 8, 0.35), rot0=(-3 if n == 0 else 4) * (1 - sy) * 8)


def s_b_miliardy(st, w, t, T):
    """Ciąg „b_zakupy”: tłum rozstąpiony na boki, Warren z pustym wózkiem na środku · od 1. klatki rusza, a przy »went
    shopping« pcha wózek wzdłuż tablic jak alejką w sklepie (kamera jedzie za nim; z każdym bankiem w koszu wolniej, 0,6 s
    przed cięciem stoi) · »five billion« CIĘCIE: do wózka zjeżdża na nitce wieżowiec banku,
    zawieszka „$5 BILLION” · »three billion« CIĘCIE: drugi wieżowiec ląduje obok — wózek się ugina, Warren pochyla się
    mocniej i pcha dalej w prawo; prawi maklerzy cofają się przed wózkiem. Lewi maklerzy w 0,25 s odwracają się od
    krawędzi kadru i patrzą za Warrenem."""
    t_5, t_3 = (sl("b_miliardy", s_) for s_ in ("five", "three"))
    pchanie = pr(t, 0.0, T - 0.6)  # od 1. klatki rusza z miejsca, z każdym bankiem w koszu wolniej; 0,6 s przed cięciem stoi
    xw = lerp(420, 860, ease_out(pchanie))
    plany(st, t, "b_miliardy", (None, lambda t_: xw + 170, 440, 1.35), ("five", lambda t_: xw + 150, 470, 1.75),
          ("three", lambda t_: xw + 130, 430, 1.45))
    parkiet_sc(st, t, w, tablice=(False, True), bank=False)
    papiery_deszcz(st, t, P.lalki - 0.01, n=10, seed=7)
    cofaja = ease(pr(t, t_5, 1.6))
    patrza = t >= 0.25  # lewi, rozstąpieni twarzą do krawędzi, odwracają się i patrzą za starcem z wózkiem (kartki w kadrze)
    tlum(st, t, dx=lambda n: (-170, -250, 210 + 120 * cofaja, 140 + 150 * cofaja)[n],
         flip=lambda n: (1 if patrza else -1) if n < 2 else (1 if cofaja < 0.05 else -1),
         lean=lambda n: -12 * cofaja if n >= 2 else 0.0, kat=lambda n: 60 + 20 * math.sin(t * 3 + n), hop=0.5)
    ugina = 0.5 * ease(pr(t, t_5 + 0.45, 0.2)) + 0.5 * ease(pr(t, t_3 + 0.45, 0.2))
    sy = 1 - 0.1 * ugina
    s = warren_z_wozkiem(st, t, xw, lean=6 + 10 * ugina, hop=6 * (0 < pchanie < 1), sy=sy)
    xk = xw + 150 + (215 / 380 - 0.5) * WOZEK_H * 380 / 300
    wiezowiec_do_wozka(st, t, xk, t_5 - 0.1, 0, sy)
    wiezowiec_do_wozka(st, t, xk, t_3 - 0.1, 1, sy)
    podpis(w, t, "$5 BILLION", xk - 60, 170, t_5 + 0.1, t_3 - t_5 - 0.1)
    podpis(w, t, "$3 BILLION", xk + 60, 170, t_3 + 0.1, T - t_3 - 0.6)
    koniec(st, w, t)


# ---------------------------------------------------------------- hak: dom przy Farnam Street nocą i rano, drive-thru

SEDAN_H = 200  # stary sedan Warrena (arkusz 640 × 240, przodem w prawo); Warren W5 h 230 siedzi w nim, głowa w przedniej szybie
LIMO_H = 165  # limuzyna (arkusz 972 × 198) w skali sedana: 810 px długości
LIMO_W = LIMO_H * 972 / 198
PASY = {"jazda": (P.auta + 0.004, DROGA_Y + 4), "postoj": (P.auta - 0.008, DROGA_Y - 6), "przeciwny": (P.auta + 0.012, DROGA_Y + 10)}
LIMO_LEWA, LIMO_PRAWA = 365 - LIMO_W / 2, 915 + LIMO_W / 2  # limuzyny sąsiadów zaparkowane przed domem; sedan wciska się między nie


def sedan_pkt(x, y, u_, v_, h=SEDAN_H):
    return ark_pkt((640, 240), u_, v_, x, y, hd=h)


def warren_w_aucie(st, t, x, y, p, tint=None, przod=20.0, wstaje=0.0, flip=1, lean=0.0, torebka=False):
    """Warren W5 w sedanie (rząd „w aucie” tuż za karoserią: widać go przez wycięte szyby) albo — wstaje > 0 — wysiada
    drugą stroną: głowa chowa się pod dach i wynurza nad dachem, a Warren stoi za autem (rząd „za autem”)."""
    hx, _ = sedan_pkt(x, y, 392, 0)
    if wstaje < 0.5:
        rzad(st, t, "w aucie", p - 0.004)
        szk = K.lalka(st, t, "Warren", "wb_warren5", hx, 230, rzad="w aucie", y=K.y_siedzi("wb_warren5", 230, y - 28) - 90 * wstaje,
                      flip=flip, siedzi=True, wejscie=False, przod=przod, tyl=10, tint=tint)
    else:
        rzad(st, t, "za autem", p - 0.006)
        szk = K.lalka(st, t, "Warren", "wb_warren5", hx + 10, 230, rzad="za autem", y=y - 6, flip=flip, sink=0.45 * (1 - (wstaje - 0.5) * 2),
                      lean=lean, wejscie=False, przod=przod, tyl=10, tint=tint)
    if torebka and szk:
        rzecz(st, t, "torebka ze śniadaniem", J.torebka(), szk, 46, chwyt=(0.5, 0.1))
    return szk


def sedan(st, t, x, pas="jazda", y=None, p=None, warren=True, jedzie=0.0, rot=0.0, tint=None, **kw):
    """Stary sedan Warrena (przodem w prawo) na pasie: karoseria z wyciętymi szybami, za nią Warren, na wierzchu szyby.
    jedzie 0..1 — podskakuje na jezdni. Zwraca szkielet Warrena (albo None)."""
    p0, y0 = PASY[pas]
    p, y = (p0 if p is None else p), (y0 if y is None else y)
    y -= 3 * abs(math.sin(t * 13)) * jedzie
    szk = warren_w_aucie(st, t, x, y, p, tint=tint, **kw) if warren else None
    u = K.uk(st, t)
    u.put("sedan", J.sedan_wb(True), x, y, p, "pojazd", h=SEDAN_H, anchor=(0.5, 1.0), rot=rot, tint=tint, shadow=(4, 6, 8, 0.35))
    u.put("szyby sedana", J.sedan_szyby(), x, y, p + 0.001, "pojazd", h=SEDAN_H, anchor=(0.5, 1.0), rot=rot, shadow=None, alpha=0.3)
    return szk


def limuzyna(st, t, x, pas="postoj", v=0, rot=0.0, dy=0.0, tint=None, nazwa="limuzyna", alarm=0.0, flip=1):
    """Limuzyna sąsiada (czarna v=0, biała v=1); alarm 0..1 — światła migają na pomarańczowo."""
    p, y = PASY[pas]
    K.uk(st, t).put(nazwa, J.limuzyna(v), x, y + dy, p, "pojazd", h=LIMO_H, anchor=(0.5, 1.0), rot=rot, sx=flip, tint=tint,
                    shadow=(4, 6, 8, 0.35))
    if alarm > 0 and (t * 5) % 1 < 0.5:
        for f in (-0.48, 0.48):
            st.put(J.glow(), x + f * LIMO_W, y + dy - 0.5 * LIMO_H, p + 0.001, w=120, anchor=(0.5, 0.5), mode="add", alpha=0.85 * alarm,
                   shadow=None, tint=(1.0, 0.6, 0.15))


def przejezdza_limo(st, t, t0=0.0, dl=2.2, tint=None):
    """Biała limuzyna przejeżdża nocą z prawej w lewo bliższym pasem (od pierwszej klatki)."""
    f = (t - t0) / dl
    if 0 <= f <= 1:
        limuzyna(st, t, lerp(1300 + LIMO_W / 2, -LIMO_W / 2 - 40, f), "przeciwny", v=1, flip=-1, tint=tint, nazwa="limuzyna przejeżdża")


def s_b_dom(st, w, t, T):
    """Skok: wózek wyjechał z parkietu w prawo — nocą z lewej wjeżdża stary sedan (Warren za kierownicą widoczny przez
    szyby) · od 1. klatki: w rezydencjach migają okna (przyjęcie), bliższym pasem przejeżdża biała limuzyna · »drove home«
    CIĘCIE: kamera jedzie z sedanem ulicą rezydencji · »house« CIĘCIE: sedan wciska się między dwie zaparkowane limuzyny
    przed skromnym domem · »1958« CIĘCIE na okno: za szybą zjeżdża na chwilę sepiowe zdjęcie młodej rodziny · »thirty-one«
    CIĘCIE: z trawnika wychyla się tabliczka „$31,500” · gag po kwestii: Warren wysiada drugą stroną, trzaska drzwiami —
    sedan stuka w limuzynę, alarm limuzyny wyje („WEE-OO!”), Warren kłania się limuzynie na przeprosiny."""
    t_dr, t_ho, t_19, t_31 = (sl("b_dom", s_) for s_ in ("drove", "house", "1958", "thirty"))
    t_g = po_kw("b_dom", 0.05)
    xs = lerp(-380, 640, ease_out(pr(t, 0.0, 3.7)))
    parkuje = ease(pr(t, 3.2, 0.5))
    plany(st, t, "b_dom", (None, 640, 400, 1.0, P.auta), ("drove", lambda t_: xs + 140, 560, 1.45, P.auta), ("house", 640, 440, 1.1, P.auta),
          ("1958", 740, 350, 3.0, P_DOM), ("thirty", 540, 500, 1.6, P.droga), (t_g - 0.1, 770, 540, 1.4, P.auta))
    foto = ease(pr(t, t_19, 0.45)) * (1 - ease(pr(t, t_19 + 1.35, 0.4)))
    omaha_sc(st, t, w, pora="noc", foto=foto, palik=ease(pr(t, t_31, 0.5)), otwor=True)
    trzask = t_g + 0.38
    stuk = _bump(t, trzask + 0.04, 0.12)
    alarm = 1.0 if t > trzask + 0.06 else 0.0
    limuzyna(st, t, LIMO_LEWA, v=0, tint=NOC, nazwa="limuzyna (lewa)")
    limuzyna(st, t, LIMO_PRAWA, v=0, tint=NOC, nazwa="limuzyna (prawa)", rot=1.6 * stuk, dy=-3 * stuk, alarm=alarm)
    przejezdza_limo(st, t, 0.0, 2.4, tint=NOC)
    pas_p = lerp(PASY["jazda"][0], PASY["postoj"][0] + 0.002, parkuje)
    pas_y = lerp(PASY["jazda"][1], PASY["postoj"][1], parkuje)
    wstaje = ease(pr(t, t_g, 0.35))
    klania = ease(pr(t, trzask + 0.3, 0.2)) * (1 - ease(pr(t, trzask + 0.8, 0.25)))
    sedan(st, t, xs + 9 * ease(pr(t, trzask, 0.06)), pas="jazda", y=pas_y, p=pas_p, jedzie=1 - parkuje, rot=-1.2 * stuk, tint=NOC,
          wstaje=wstaje, lean=32 * klania, przod=20 + 40 * klania)
    if t > trzask + 0.06:
        podpis(w, t, "WEE-OO! WEE-OO!", 1030, 330, trzask + 0.06, T - trzask - 0.2)
    koniec(st, w, t)


def kubki_na_ladzie(st, t, lada):
    """Dwa kubki kawy na ladzie okienka, z kubków bucha para (od pierwszej klatki)."""
    for n, dx in enumerate((50, 80)):
        x = lada[0] + dx
        st.put(J.kubek_kawy(), x, lada[1], P_BUDKA + 0.002, h=30, anchor=(0.5, 1.0), shadow=(2, 3, 3, 0.3))
        para(st, t, x, lada[1] - 30, P_BUDKA + 0.003, n=3, wys=60, szer=8, okres=1.4, alpha=0.4, seed=n, h=12)


def s_b_sniadanie(st, w, t, T):
    """Skok: rano ten sam sedan wjeżdża z lewej pod okienko drive-thru · od 1. klatki: niebieskie auto odjeżdża spod
    okienka w prawo, zielone kombi za sedanem posuwa się w kolejce, z kubków na ladzie bucha para · »Every morning« sedan
    staje pod okienkiem · »market« CIĘCIE na deskę rozdzielczą: na karcie z wykresem drży strzałka · »two sixty-one«
    CIĘCIE: strzałka w dół — Warren wyrzuca łukiem trzy monety na ladę, „$2.61” · »three seventeen« CIĘCIE: strzałka
    w górę — dorzuca dwie monety, „$3.17” · gag po kwestii: z okienka wyjeżdża kanapka dwa razy wyższa od zwykłej,
    Warren mruga dwa razy."""
    t_em, t_mk, t_261, t_317 = (sl("b_sniadanie", s_) for s_ in ("every", "market", "two", "three"))
    t_g = po_kw("b_sniadanie", 0.15)
    xs = lerp(-320, 640, ease_out(pr(t, 0.0, t_em + 0.8)))
    y = PASY["jazda"][1]
    plany(st, t, "b_sniadanie", (None, 700, 420, 1.05, P.auta), ("market", 735, 570, 3.0, P.auta), ("two", 740, 480, 1.7, P.auta),
          ("three", 700, 490, 1.9, P.auta), (t_g - 0.1, 770, 450, 1.6, P.auta))
    drive_sc(st, t, w)
    bx, by, bh = BUDKA
    lada = budka_pkt(*J.OKIENKO_LADA)
    kubki_na_ladzie(st, t, lada)
    u = K.uk(st, t)
    xa = lerp(1180, 2000, ease(pr(t, 0.0, 1.6)))  # niebieskie auto odjeżdża spod okienka
    u.put("niebieskie auto", J.auto_wb(0), xa, y - 2, PASY["jazda"][0] - 0.002, "pojazd", h=158, anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.35))
    xk = lerp(-760, 120, ease(pr(t, 0.4, 1.6)))  # zielone kombi posuwa się za sedanem
    u.put("zielone kombi", J.auto_wb(1), xk, y - 2, PASY["jazda"][0] - 0.002, "pojazd", h=158, anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.35))
    rzuca = max(_bump(t, t_261 + 0.35, 0.45), _bump(t, t_317 + 0.3, 0.4))
    szk = sedan(st, t, xs, jedzie=1 - pr(t, t_em, 0.8), przod=20 + 120 * rzuca)
    # karta z wykresem na desce rozdzielczej, strzałka drży, potem w dół (czerwona) i w górę (zielona)
    kx, ky = sedan_pkt(xs, y, 446, 92)
    p_d = PASY["jazda"][0] - 0.001
    st.put(J.wykres_karta(0), kx, ky, p_d, h=34, anchor=(0.5, 1.0), shadow=(2, 3, 3, 0.3))
    if t < t_261:
        rot, kol = 8 * math.sin(t * 31), (200, 160, 40)
    elif t < t_317:
        rot, kol = -90 + 6 * math.sin(t * 9), (200, 50, 44)
    else:
        rot, kol = 90 + 6 * math.sin(t * 9), (50, 160, 70)
    st.put(J.strzalka(kol), kx, ky - 17, p_d + 0.0002, h=16, anchor=(0.5, 0.5), rot=rot, shadow=None)
    # monety łukiem z okna sedana na ladę: trzy na »two sixty-one«, dwie na »three seventeen«
    if szk:
        okno = sedan_pkt(xs, y, 400, 60)
        rzuty = [t_261 + 0.25 + 0.18 * j for j in range(3)] + [t_317 + 0.25 + 0.2 * j for j in range(2)]
        for j, t0 in enumerate(rzuty):
            cel = (lada[0] - 30 + 9 * j, lada[1] - 2 - 3 * (j % 2))
            pt = lot(t, t0, 0.42, okno, cel, wys=70)
            if pt:
                st.put(J.moneta(j % 2), pt[0], pt[1], P_BUDKA + 0.004, h=16, anchor=(0.5, 0.5), rot=600 * pt[2], shadow=(2, 3, 3, 0.3))
            elif t > t0:
                st.put(J.moneta(j % 2), cel[0], cel[1], P_BUDKA + 0.002, h=16, anchor=(0.5, 1.0), shadow=(2, 3, 3, 0.3))
    if t > t_261 + 0.4:
        podpis(w, t, "$2.61", lada[0] - 90, 330, t_261 + 0.4, t_317 - t_261 - 0.6)
    if t > t_317 + 0.4:
        podpis(w, t, "$3.17", lada[0] - 90, 330, t_317 + 0.4, t_g - t_317 - 0.5)
    # gag: wielka kanapka wyjeżdża z okienka na ladę (najpierw w otworze, potem przed budką), Warren mruga dwa razy
    if t > t_g:
        f = ease(pr(t, t_g, 0.3))
        wyszla = t > t_g + 0.3
        u.put("wielka kanapka", J.kanapka(True), lerp(830, 790, f) if not wyszla else 790 - 6 * _bump(t, t_g + 0.4, 0.15), lada[1] + 4,
              P_BUDKA + (0.003 if wyszla else -0.003), "rzecz", h=180, anchor=(0.5, 1.0), rot=-4 * _bump(t, t_g + 0.38, 0.2),
              shadow=(4, 6, 8, 0.35))
        mrug(st, szk, t, t_g + 0.5)
        mrug(st, szk, t, t_g + 0.72)
    koniec(st, w, t)


# Stosy pieniędzy za domem („b_pytanie”): (x, wysokość, wariant); ostatni to malutki stosik na trawniku, który zostaje
STOSY = ((540, 430, 0), (640, 500, 1), (740, 440, 0))
STOSIK = (548, 506)


def stosy_pieniedzy(st, t, rosna, odjezdzaja):
    """Stosy banknotów wyrastają za domem aż do chmur (rosna 0..1) i odjeżdżają na nitkach za kulisy (odjezdzaja 0..1);
    malutki stosik na trawniku zostaje."""
    u = K.uk(st, t)
    for n, (x, h, v) in enumerate(STOSY):
        if rosna <= 0:
            continue
        if odjezdzaja <= 0:
            Z0.rise(st, J.stos_banknotow(v), x, 492, P.miasto - 0.02, rosna, t, 740 + n, h=h, wob=0.2)
        else:
            f = ease(odjezdzaja)
            xx = x + (-1 if n == 0 else 1 if n == 2 else -1) * f * (900 + 200 * n)
            yy = 492 - 220 * f
            st.line([(xx, -240), (xx, yy - h)], P.miasto - 0.019, width=1.2, color=(70, 56, 44), alpha=0.75)
            st.put(J.stos_banknotow(v), xx, yy, P.miasto - 0.02, h=h, anchor=(0.5, 1.0), rot=4 * math.sin(f * 6 + n), shadow=(4, 6, 8, 0.3))
    if rosna > 0:
        with u.obiekt("stosik"):
            Z0.rise(st, J.stosik(), STOSIK[0], STOSIK[1], P.droga + 0.002, rosna, t, 744, h=34, wob=0.2)


def s_b_pytanie(st, w, t, T):
    """Skok: sedan wraca z drive-thru pod dom (wjeżdża z lewej), rano; limuzyny sąsiadów stoją jak w nocy · Warren wysiada
    drugą stroną z torebką śniadania, idzie ścieżką przez trawnik do drzwi (maleje w głąb), drzwi otwierają się i zamykają
    za nim · »bought anything« CIĘCIE: za domem wyrastają stosy banknotów aż do chmur · »give away« CIĘCIE na inny plan:
    stosy odjeżdżają na nitkach za kulisy, na trawniku zostaje malutki stosik · »ninety-nine« CIĘCIE: nad dachem zjeżdża
    tabliczka „99%”."""
    t_bo, t_gv, t_99 = (sl("b_pytanie", s_) for s_ in ("bought", "give", "ninety"))
    xs = lerp(-380, 640, ease_out(pr(t, 0.0, 1.0)))
    plany(st, t, "b_pytanie", (None, 640, 430, 1.15, P.auta), ("bought", 640, 330, 1.0, P_DOM), ("give", 560, 300, 1.3, P_DOM),
          ("ninety", 640, 280, 1.5, P_DOM))
    dx0, dy0, dx1, dy1 = dom_drzwi()
    drzwi = ease(pr(t, 3.0, 0.3)) * (1 - ease(pr(t, 3.55, 0.3)))
    omaha_sc(st, t, w, pora="rano", okna_k=1.0, drzwi_k=drzwi, latarnie=True)
    stosy_pieniedzy(st, t, ease(pr(t, t_bo, 0.8)), pr(t, t_gv, 1.1))
    limuzyna(st, t, LIMO_LEWA, v=0, nazwa="limuzyna (lewa)")
    limuzyna(st, t, LIMO_PRAWA, v=0, nazwa="limuzyna (prawa)")
    wstaje = ease(pr(t, 1.0, 0.35))
    idzie = pr(t, 1.45, 1.6)  # od auta ścieżką do drzwi
    if idzie <= 0:
        sedan(st, t, xs, pas="postoj", jedzie=1 - pr(t, 0.0, 1.0), wstaje=wstaje, torebka=True, flip=1 if wstaje < 1 else -1)
    else:
        sedan(st, t, xs, pas="postoj", warren=False)
        if t < 3.75:  # w drzwiach znika za zamykanym skrzydłem
            f = ease(idzie)
            stopy = lerp(DROGA_Y - 12, dy1 - 2, f)
            h = lerp(230, 78, f)
            x = lerp(xs + 70, (dx0 + dx1) / 2, f)
            if t > 3.25:
                stopy, h, x = dy1 - 2, 78, (dx0 + dx1) / 2
            rz = (rzad(st, t, "za autem", PASY["postoj"][0] - 0.006) if stopy > 640 else
                  rzad(st, t, "ścieżka", P.droga + 0.012) if stopy > 484 else rzad(st, t, "drzwi domu", P_DOM + 0.010))
            szk = K.lalka(st, t, "Warren", "wb_warren5", x, h, rzad=rz, y=stopy, flip=-1, hop=5 * (0 < idzie < 1), wejscie=False,
                          przod=20, tyl=10)
            rzecz(st, t, "torebka ze śniadaniem", J.torebka(), szk, 46 * h / 230, chwyt=(0.5, 0.1))
    if t > t_99:
        J.hang(st, J.tablica_cenowa("99%"), 640, 96, P_DOM + 0.02, ease(pr(t, t_99, 0.6)), t, 745, drop=420, h=80, shadow=(4, 6, 8, 0.35))
    koniec(st, w, t)


def s_b_why(st, w, t, T):
    """Ciąg „b_pytanie”: ten sam dom rano, sedan i limuzyny stoją, na trawniku malutki stosik · od 1. klatki: kamera rusza
    ku domowi, zraszacz kręci się na trawniku, w rezydencjach gasną okna jedno po drugim, tabliczka „99%” odjeżdża
    w górę · »Why« CIĘCIE na okno (zbliżenie: okno na ponad 1/3 wysokości kadru): Warren w swetrze staje w oknie (od środka
    domu, twarz w prawej szybie) i dwa razy wzrusza ramionami, obok okna zjeżdża tabliczka „WHY?” · 1,2 s kamera powoli
    odjeżdża: mały dom wciśnięty między rezydencje — staje 0,45 s przed końcem, przed ściemnieniem na końcu haku
    (render.CIEMNO), żeby ten obraz wybrzmiał (odjazd potrzebuje czasu: WYDLUZ 1,0 s, Wytyczne 1.8)."""
    t_why = sl("b_why", "why")
    ox0, oy0, ox1, oy1 = dom_okno()
    okno = ((ox0 + ox1) / 2, (oy0 + oy1) / 2 - 12, 4.6)  # zbliżenie na okno (z miejscem na „WHY?” u góry z prawej)
    t_odj = t_why + 0.75
    odj = ease(pr(t, t_odj, T - 0.45 - t_odj))
    if t < t_why:
        k = ease(pr(t, 0.0, t_why + 0.25))  # od 1. klatki kamera łagodnie rusza ku domowi; cięcie na okno w ruchu
        kam(st, t, I["b_why"], lerp(640, okno[0], 0.25 * k), lerp(400, 385, k), lerp(1.12, 1.3, k), P_DOM)
    else:
        kam(st, t, I["b_why"] + 3, lerp(okno[0], 640, odj), lerp(okno[1], 380, odj), lerp(okno[2], 1.12, odj), P_DOM)
    omaha_sc(st, t, w, pora="rano", okna_k=1 - pr(t, 0.0, T), zraszacz_k=1.0, otwor=True)
    stosy_pieniedzy(st, t, 1.0, 1.0)
    limuzyna(st, t, LIMO_LEWA, v=0, nazwa="limuzyna (lewa)")
    limuzyna(st, t, LIMO_PRAWA, v=0, nazwa="limuzyna (prawa)")
    sedan(st, t, 640, pas="postoj", warren=False)
    J.hang(st, J.tablica_cenowa("99%"), 640, 96, P_DOM + 0.02, 1 - ease(pr(t, 0.0, 0.5)), t, 745, drop=420, h=80, shadow=(4, 6, 8, 0.35))
    if t >= t_why:  # Warren staje w oknie od środka domu (za ścianą domu, przed wnętrzem)
        wzrusza = _bump(t, t_why + 0.3, 0.25) + _bump(t, t_why + 0.7, 0.25)
        rzad(st, t, "w domu", P_DOM - 0.002)
        K.lalka(st, t, "Warren", "wb_warren5", (ox0 + ox1) / 2 + 12, 120, rzad="w domu", y=oy1 + 70, flip=-1, sink=1 - ease(pr(t, t_why, 0.2)),
                lift=7 * wzrusza, wejscie=False, przod=50 + 50 * wzrusza, tyl=50 + 50 * wzrusza)
        J.hang(st, J.tag("WHY?"), ox1 + 50, oy0 - 16, P_DOM + 0.02, ease(pr(t, t_why + 0.1, 0.35)), t, 746, drop=300, h=34,
               shadow=(3, 4, 5, 0.35))
    koniec(st, w, t)


# ---------------------------------------------------------------- akt I: Omaha 1936, sklep dziadka (cola, cola_butelki)

SKRZYNKA = (440, 652)  # skrzynka po napojach na chodniku: x, dół (szerokość SKRZ_W, rząd tuż przed chłopcem)
SKRZ_W = 150
SKRZ_GORA = SKRZYNKA[1] - 125 * SKRZ_W / 260  # górna krawędź skrzynki (arkusz pustej skrzynki 260 × 125)
SLOIK = (SKRZYNKA[0] + 50, SKRZ_GORA + 2)  # słoik na monety stoi na prawym końcu skrzynki
CHODNIK = ("chodnik", P.droga + 0.012)  # rząd na chodniku przed sklepem (przed płytą chodnika)
DRZWI_SKLEPU = ("drzwi sklepu", P_SKLEP + 0.008)  # między ciemnym wnętrzem a skrzydłem drzwi
STOPY_CHODNIK = 640
ZA_SKRZYNKA = ("za skrzynką", P.droga + 0.006)  # przechodzień idzie chodnikiem za skrzynką i sześciopakiem


def skrzynka(st, t, n, dy=0.0):
    K.uk(st, t).put("skrzynka", J.skrzynka_butelek(n), SKRZYNKA[0], SKRZYNKA[1] + dy, P.droga + 0.016, "rzecz", w=SKRZ_W,
                    anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.35))


def osa(st, t):
    """Osa krąży nad skrzynką (od pierwszej klatki „cola”)."""
    a = t * 3.1
    x, y = SKRZYNKA[0] + 50 * math.cos(a), SKRZ_GORA - 46 + 14 * math.sin(t * 5.3)
    st.put(J.osa(int(t * 24) % 2), x, y, P.droga + 0.02, h=16, anchor=(0.5, 0.5), sx=-1 if math.sin(a) > 0 else 1, shadow=(2, 3, 3, 0.3))


def sloik(st, t, n, xy=None, p=None, dy=0.0):
    x, y = xy or SLOIK
    K.uk(st, t).put("słoik", J.sloik(n), x, y + dy, P.droga + 0.018 if p is None else p, "rzecz", h=40, anchor=(0.5, 1.0),
                    shadow=(2, 3, 3, 0.3))


def chlopiec_ze_sklepu(st, t, f, x_stop=580, **kw):
    """Chłopiec W1 wychodzi z drzwi sklepu dziadka na chodnik (f 0..1): w drzwiach mały (daleko), na chodniku większy;
    rząd drzwi zamienia się na rząd chodnika, zanim stopy zejdą pod krawędź chodnika."""
    dx0, dy0, dx1, dy1 = sklep_drzwi()
    x = lerp((dx0 + dx1) / 2, x_stop, f)
    stopy = lerp(dy1, STOPY_CHODNIK, f)
    h = lerp(120, 170, f)
    rz = rzad(st, t, *DRZWI_SKLEPU) if stopy < 586 else rzad(st, t, *CHODNIK)
    return K.lalka(st, t, "Warren", "wb_warren1", x, h, rzad=rz, y=stopy, wejscie=False, **kw)


def s_cola(st, w, t, T):
    """Skok w czasie po haku (ściemnienie i zapalenie gotowej dekoracji): zawieszka „Omaha, 1936”; przemiana W5 → W1 na
    skoku daty · ulica przed sklepem dziadka w upale, od 1. klatki: upał drga nad jezdnią, osa krąży nad pustą skrzynką po
    napojach, na skrzynce pusty słoik · »At six« drzwi sklepu otwierają się, chłopiec wybiega z sześciopakiem butelek (bez
    etykiet, czerwone kapsle) i staje przy skrzynce · »Buffett« zawieszka „Warren Buffett” · »business« CIĘCIE: wkłada
    butelki do skrzynki — skrzynka podskakuje, butelki dzwonią."""
    t_6, t_bu, t_bi = (sl("cola", s_) for s_ in ("six", "buffett", "business"))
    plany(st, t, "cola", (None, 640, 400, 1.05, P.droga), ("business", 520, 520, 1.6, P.droga))
    drzwi = ease(pr(t, 0.25, 0.3)) * (1 - ease(pr(t, 1.6, 0.3)))
    sklep_sc(st, t, w, drzwi_k=drzwi)
    wklada = ease(pr(t, t_bi, 0.3))
    pelna = t > t_bi + 0.3
    skrzynka(st, t, 6 if pelna else 0, dy=-5 * _bump(t, t_bi + 0.35, 0.12))
    sloik(st, t, 0)
    osa(st, t)
    f = ease(pr(t, t_6 - 0.1, 1.1))
    kosz = (SKRZYNKA[0] + 10, SKRZ_GORA - 20)
    # przy zamkniętych drzwiach chłopca nie ma: stoi w sklepie (lalka w drzwiach rysuje się przed namalowanymi drzwiami)
    szk = chlopiec_ze_sklepu(st, t, f, flip=-1, hop=7 * (0 < f < 1),
                             przod=(lambda s_: w_zasiegu(s_, kosz)) if wklada > 0 and not pelna else 35, tyl=10) if drzwi > 0 or f > 0 else None
    if not pelna:
        rzecz(st, t, "sześciopak", J.szesciopak(), szk, 44, chwyt=(0.5, 0.05))
    podpis(w, t, "Omaha, 1936", 330, 110, 0.05, t_bu - 0.4)
    podpis(w, t, "Warren Buffett", 580, 380, t_bu, t_bi - t_bu)  # nad głową chłopca, z dala od szyldu „BUFFETT & SON”
    koniec(st, w, t)


def s_cola_butelki(st, w, t, T):
    """Ciąg „cola”: chłopiec przy skrzynce z sześcioma butelkami, pusty słoik na skrzynce, osa krąży, upał drga · od
    1. klatki drzwi sklepu się otwierają i staje w nich dziadek z drugim sześciopakiem; chłopiec odwraca się i podbiega ·
    »bought« dziadek podaje mu sześciopak, chłopiec płaci ćwierćdolarówką, drzwi się zamykają, chłopiec stawia sześciopak
    obok skrzynki · »sold« CIĘCIE: z lewej
    nadchodzi przechodzień w słomkowym kapeluszu i wyjmuje ze skrzynki butelkę (zostaje pięć) · »one bottle« rzuca monetę
    do słoika — brzdęk, słoik podskakuje; przechodzień odchodzi w lewo, pijąc · gag po kwestii: chłopiec wyławia monetę ze
    słoika, gryzie ją jak złoty medal i chowa słoik pod koszulę."""
    t_bo, t_so, t_on = (sl("cola_butelki", s_) for s_ in ("bought", "sold", "one"))
    t_g = po_kw("cola_butelki", 0.15)
    plany(st, t, "cola_butelki", (None, 650, 470, 1.55, P.droga), ("sold", 480, 500, 1.6, P.droga), (t_g - 0.1, 540, 500, 2.0, P.droga))
    dx0, dy0, dx1, dy1 = sklep_drzwi()
    xd = (dx0 + dx1) / 2
    drzwi = ease(pr(t, 0.1, 0.3)) * (1 - ease(pr(t, 3.0, 0.35)))  # otwierają się od pierwszej klatki (Wytyczne: ruch od 1. klatki)
    sklep_sc(st, t, w, drzwi_k=drzwi)
    sprzedana = t > t_so + 0.35
    skrzynka(st, t, 5 if sprzedana else 6)
    osa(st, t)
    # słoik: moneta wpada na »one bottle«; w gagu chłopiec zabiera słoik pod koszulę
    t_moneta = t_on + 0.35
    ile = 1 if t > t_moneta else 0
    # dziadek w drzwiach: widać go tylko przy otwartych drzwiach (zamknięte są namalowane na fasadzie, więc lalka w drzwiach
    # stałaby przed nimi) — wychodzi, kiedy skrzydło się otwiera, i wraca do środka, zanim się zamknie
    podaje = ease(pr(t, t_bo + 0.4, 0.4)) * (1 - ease(pr(t, 2.55, 0.35)))
    reka_d = (xd - 70, 512)
    rzad(st, t, *DRZWI_SKLEPU)
    dz = K.lalka(st, t, "dziadek", "wb_dziadek", xd, 178, rzad=DRZWI_SKLEPU[0], y=dy1, flip=-1, wejscie=False,
                 przod=(lambda s_: w_zasiegu(s_, reka_d)) if podaje > 0.05 else 15, tyl=10) if drzwi > 0 else None
    t_daje = t_bo + 1.0
    if t < t_daje:
        rzecz(st, t, "sześciopak (drugi)", J.szesciopak(), dz, 40, chwyt=(0.5, 0.05))
    # chłopiec: odwraca się do otwartych drzwi i podbiega, odbiera sześciopak, płaci, wraca i stawia go obok skrzynki
    do_drzwi = ease(pr(t, 0.2, 0.75))
    wraca = ease(pr(t, 2.6, 0.6))
    x = lerp(lerp(580, xd - 115, do_drzwi), 575, wraca)
    stawia = ease(pr(t, 3.3, 0.25))
    poloz = (SKRZYNKA[0] - 100, SKRZYNKA[1])
    # gag: moneta ze słoika do dłoni (lot), dłoń do ust, gryzie; tylna ręka chowa słoik pod koszulę
    t_ust, t_gryz, t_chowa = t_g + 0.25, t_g + 0.45, t_g + 0.6
    do_ust = ease(pr(t, t_ust, 0.2))
    chowa = ease(pr(t, t_chowa, 0.35))
    flip = 1 if (0 < do_drzwi and wraca <= 0) else -1

    def przod(s_):
        if t < 2.6:
            return w_zasiegu(s_, (reka_d[0] + 8, reka_d[1] + 4)) if do_drzwi >= 1 else 30
        if t < 3.6:
            return w_zasiegu(s_, (poloz[0] + 20, poloz[1] - 40)) if stawia > 0 else 40
        if t < t_g:
            return 20
        if t < t_ust:
            return w_zasiegu(s_, (SLOIK[0], SLOIK[1] - 30))
        return w_zasiegu(s_, s_["punkt"](178, 160)) if do_ust > 0 else 60

    def tyl(s_):
        if 2.05 < t < 2.5:  # płaci: ćwierćdolarówka do dłoni dziadka
            return w_zasiegu(s_, (reka_d[0] + 4, reka_d[1] + 10), "tyl")
        if t > t_chowa - 0.15:
            cel = lerp(SLOIK[0], s_["punkt"](150, 330)[0], chowa), lerp(SLOIK[1] - 20, s_["punkt"](150, 330)[1], chowa)
            return w_zasiegu(s_, cel, "tyl")
        return 10
    szk = K.lalka(st, t, "Warren", "wb_warren1", x, 170, rzad=rzad(st, t, *CHODNIK), y=STOPY_CHODNIK, flip=flip,
                  hop=6 * (0 < do_drzwi < 1 or 0 < wraca < 1) + 8 * _bump(t, t_gryz, 0.12), lean=-6 * _bump(t, t_gryz + 0.05, 0.2),
                  przod=przod, tyl=tyl)
    if t_daje <= t < 3.45:
        rzecz(st, t, "sześciopak (drugi)", J.szesciopak(), szk, 40, chwyt=(0.5, 0.05))
    elif t >= 3.45:
        K.uk(st, t).put("sześciopak (drugi)", J.szesciopak(), poloz[0], poloz[1], P.droga + 0.017, "rzecz", h=40, anchor=(0.5, 1.0),
                        shadow=(2, 3, 3, 0.3))
    pt = lot(t, 2.1, 0.25, szk["tyl"]["dlon"] if szk else reka_d, reka_d, wys=10)
    if pt:
        st.put(J.moneta(1), pt[0], pt[1], P_SKLEP + 0.013, h=12, anchor=(0.5, 0.5), shadow=None)
    if chowa <= 0:
        sloik(st, t, ile, dy=-5 * _bump(t, t_moneta + 0.03, 0.1))
    elif szk:  # słoik w tylnej dłoni wędruje pod koszulę: za tułów lalki
        hx, hy = szk["tyl"]["dlon"]
        K.uk(st, t).put("słoik", J.sloik(1), hx, hy + 20, szk["p"] - 0.0015, "rzecz", h=40 * (1 - 0.15 * chowa), anchor=(0.5, 1.0), shadow=None)
    # przechodzień: z lewej do skrzynki, wyjmuje butelkę, rzuca monetę do słoika, odchodzi pijąc
    idzie = ease(pr(t, t_so - 0.9, 0.9))
    odchodzi = pr(t, t_on + 0.7, 1.6)
    xp = lerp(lerp(-160, SKRZYNKA[0] - 60, idzie), -260, odchodzi)  # staje za lewym końcem skrzynki, nie na sześciopaku
    bierze = ease(pr(t, t_so, 0.25)) * (1 - ease(pr(t, t_so + 0.4, 0.25)))
    pije = ease(pr(t, t_on + 0.8, 0.3))
    pp = K.lalka(st, t, "przechodzień", "wb_przechodzien", xp, 230, rzad=rzad(st, t, *ZA_SKRZYNKA), y=STOPY_CHODNIK - 6,
                 flip=1 if odchodzi <= 0 else -1,
                 hop=6 * (0 < idzie < 1 or odchodzi > 0), glebia=0.5,
                 przod=lambda s_: (w_zasiegu(s_, (SKRZYNKA[0] - 30, SKRZ_GORA - 30)) if bierze > 0 else
                                   w_zasiegu(s_, s_["punkt"](178, 160)) if pije > 0 else 40),
                 tyl=lambda s_: 70 * _bump(t, t_on + 0.1, 0.25))
    if sprzedana and t < T:
        rzecz(st, t, "butelka", J.butelka(True), pp, 46, chwyt=(0.5, 0.75), rot=-110 * pije)
    if pp:
        pt = lot(t, t_on + 0.05, 0.3, pp["tyl"]["dlon"], (SLOIK[0], SLOIK[1] - 36), wys=40)
        if pt:
            st.put(J.moneta(0), pt[0], pt[1], P.droga + 0.019, h=12, anchor=(0.5, 0.5), rot=500 * pt[2], shadow=None)
    # moneta z gagu: ze słoika do przedniej dłoni chłopca, potem w dłoni przy ustach; błysk przy ugryzieniu
    if t > t_g and szk:
        pt = lot(t, t_g, 0.25, (SLOIK[0], SLOIK[1] - 30), szk["przod"]["dlon"], wys=40)
        if pt:
            st.put(J.moneta(0), pt[0], pt[1], szk["p"] + 0.002, h=14, anchor=(0.5, 0.5), rot=700 * pt[2], shadow=None)
        else:
            rzecz(st, t, "moneta", J.moneta(0), szk, 14, chwyt=(0.5, 0.5))
        blysk(st, *szk["przod"]["dlon"], szk["p"] + 0.003, t, t_gryz, r=90, kolor=(1.0, 0.95, 0.7), dl=0.18)
    koniec(st, w, t)


# ---------------------------------------------------------------- akt I: biuro maklerskie 1942 (akcje … cierpliwosc)

LADA = (330, 520)  # lada maklera: x środka, szerokość (arkusz 1000 × 360, rząd „przod”); krata kasy na prawym końcu
LADA_Y = STOPY - LADA[1] * 360 / 1000 + 150 * LADA[1] / 1000  # blat lady
DRABINA = (1010, 430)  # drabinka przy tablicy: x, wysokość
SZCZEBEL = STOPY - 250  # szczebel, na którym stoi urzędnik
LAWA = (1160, 300)  # ława dla klientów: x, szerokość (arkusz 520 × 220)
LAWA_Y = STOPY - LAWA[1] * 220 / 520 + 60 * LAWA[1] / 520  # siedzisko ławy
X_CHL, X_MAK = 690, 470  # chłopiec przy końcu lady, makler za kratą kasy
ZESZYT_H = 56  # zeszyt na ladzie (arkusz 360 × 240): napis „BE PATIENT” czytelny w zbliżeniu
ZESZYT = (530, STOPY - LADA[1] * 360 / 1000 + 150 * LADA[1] / 1000)  # na blacie (prawy koniec lady x 590)
WYCHYL = -18  # stopnie przechyłu urzędnika ku dalekiemu celowi na tablicy (ujemny = głowa w lewo; sprawdzone na klatce)
# kurs na tablicy: punkty wykresu kredą w polu wykresu (x, y) i cena przy końcu linii
WYKRES = [(910, 200, "38"), (945, 255, "27"), (975, 195, "40"), (1000, 150, "120"), (1025, 120, "202")]  # nad szczytem drabinki


def cena_xy(x, y, txt):
    """Środek ceny kredą: na wysokości końca linii, na lewo od niego (linia idzie w prawo, więc tam jest wolno)."""
    return x - (16 + 10 * len(txt)), y


def lada(st, t):
    u = K.uk(st, t)
    u.put("lada", J.lada42(), LADA[0], STOPY, u.p("przod"), "mebel", w=LADA[1], anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.35))


def drabina(st, t, rot=0.0, dx=0.0):
    """Drabinka przy tablicy; dx — przesunięcie w prawo (w „akcje” podjeżdża wzdłuż tablicy do wiersza CITIES SVC)."""
    K.uk(st, t).put("drabinka", J.drabinka(), DRABINA[0] + dx, STOPY, P.wzgorza, "mebel", h=DRABINA[1], anchor=(0.5, 1.0), rot=rot,
                    shadow=(3, 4, 6, 0.3))


def lawa(st, t):
    K.uk(st, t).put("ława", J.lawa42(), LAWA[0], STOPY, P.lalki - 0.004, "mebel", w=LAWA[1], anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.3))


def kreda(st, t, n_pkt, cena_alpha=1.0, cena=None):
    """Kurs akcji kredą na tablicy: linia wykresu do punktu n_pkt (ułamek — rysuje się) i cena przy końcu linii. Wiersz
    „CITIES SVC” jest w tabeli obok; etykieta nad wykresem wchodziła na nagłówek tabeli, a pod nim chowała się za drabinką."""
    p = P.miasto + 0.012
    n = int(n_pkt)
    pts = [(x, y) for x, y, _ in WYKRES[:n + 1]]
    if n + 1 < len(WYKRES) and n_pkt > n:
        (x0, y0, _), (x1, y1, _) = WYKRES[n], WYKRES[n + 1]
        pts.append((lerp(x0, x1, n_pkt - n), lerp(y0, y1, n_pkt - n)))
    if len(pts) > 1:
        st.line(pts, p, width=4.0, color=(236, 236, 228), alpha=0.9)
    kon = pts[-1]
    txt = cena if cena is not None else WYKRES[min(n, len(WYKRES) - 1)][2]
    if cena_alpha > 0:
        st.put(J.kreda_tekst(txt, 40), *cena_xy(kon[0], kon[1], txt), p, h=34, anchor=(0.5, 0.5), alpha=cena_alpha, shadow=None)
    return kon


def urzednik(st, t, cel=None, y=SZCZEBEL, x=None, lean=0.0, sink=0.0, siedzi=False, flip=-1, przod=None, hop=0.0, dx=0.0):
    """Urzędnik w zielonym daszku na drabince przy tablicy; przednia dłoń z kredą przy celu (x, y) na tablicy.
    dx — drabinka przesunięta w prawo (jedzie razem z nią)."""
    rz = rzad(st, t, "drabina", P.wzgorza + 0.004)
    if cel and x is None:  # wychyla się z drabinki w stronę dalekiego celu (cena „38” po lewej stronie wykresu)
        lean += WYCHYL * clamp((975 + dx - cel[0]) / 100)
    s = K.lalka(st, t, "urzędnik", "wb_urzednik42", DRABINA[0] + 30 + dx if x is None else x, 270, rzad=rz, y=y, flip=flip, lean=lean, sink=sink,
                hop=hop, wejscie=False, przod=przod if przod is not None else (lambda s_: w_zasiegu(s_, cel)) if cel else 30,
                tyl=lambda s_: w_zasiegu(s_, (DRABINA[0] + 10 + dx, y - 150), "tyl") if x is None else 20)
    if s and cel:
        st.put(Z0.prop("kulka"), *s["przod"]["dlon"], s["p"] + 0.001, h=7, anchor=(0.5, 0.5), tint=(0.97, 0.97, 0.94), shadow=None)
    return s


def siostra(st, t, cel=None, wstaje=0.0, krec=0.0):
    """Siostra na ławie dla klientów; cel — palec przedniej dłoni na tablicy: wskakuje na siedzisko ławy, bo z podłogi
    nie sięgnęłaby tablicy (dolna krawędź y 454)."""
    rz = rzad(st, t, "ława", P.lalki + 0.006)
    if wstaje < 0.5:
        return K.lalka(st, t, "siostra", "wb_siostra", LAWA[0], 200, rzad=rz, y=K.y_siedzi("wb_siostra", 200, LAWA_Y), flip=-1, siedzi=True,
                       nogi=STOPY, wejscie=False, przod=30, tyl=10, lean=4 * math.sin(t * 14) * krec)
    return K.lalka(st, t, "siostra", "wb_siostra", LAWA[0] - 20, 200, rzad=rz, y=LAWA_Y + 2, flip=-1, wejscie=False,
                   hop=10 * math.sin(math.pi * clamp((wstaje - 0.5) * 2)), lean=6 * math.sin(t * 14) * krec,
                   przod=(lambda s_: w_zasiegu(s_, cel)) if cel else 30, tyl=10)


def makler42(st, t, przod=20, tyl=10, flip=1, lean=0.0):
    return K.lalka(st, t, "makler", "wb_makler42", X_MAK, 300, flip=flip, wejscie=False, przod=przod, tyl=tyl, glebia=0.1, lean=lean)


def biuro42(st, t, w, rot_drabiny=0.0, olowek_na_ladzie=True, dx_drabiny=0.0):
    biuro42_sc(st, t, w)
    drabina(st, t, rot_drabiny, dx_drabiny)
    lawa(st, t)
    lada(st, t)
    zeszyt(st, t, olowek_na_ladzie)


def zeszyt(st, t, olowek=True):
    """Zeszyt (księga) maklera na prawym końcu lady, od pierwszej klatki „akcje”; ołówek leży przy jego dolnej krawędzi.
    Monety z słoika leżą przed zeszytem. W „cierpliwosc” chłopiec pisze w nim „BE PATIENT”."""
    u = K.uk(st, t)
    u.put("zeszyt", J.zeszyt_wb(False), *ZESZYT, u.p("przod") + 0.0015, "rzecz", h=ZESZYT_H, anchor=(0.5, 1.0), shadow=(2, 3, 3, 0.3))
    if olowek:
        u.put("ołówek", J.olowek(0), ZESZYT[0] - 4, ZESZYT[1] - 2, u.p("przod") + 0.0017, "rzecz", h=8, anchor=(0.5, 1.0), rot=-4,
              shadow=(1, 2, 2, 0.3))


def monety_na_ladzie(st, t, n, x0=560, zgarnia=0.0):
    """Kupka monet ze słoika na blacie lady (zgarnia 0..1 — monety jadą do słoika w dłoni)."""
    for j in range(n):
        x = x0 - 12 * (j % 4) + 4 * (j // 4)
        y = LADA_Y - 3 * (j // 4)
        if zgarnia > 0:
            x, y = lerp(x, X_CHL - 40, ease(zgarnia)), lerp(y, LADA_Y - 40, ease(zgarnia))
            if zgarnia >= 1:
                continue
        st.put(J.moneta(j % 2), x, y, K.uk(st, t).p("przod") + 0.002, h=13, anchor=(0.5, 1.0), shadow=(1, 2, 2, 0.3))


def s_akcje(st, w, t, T):
    """Skok: słoik monet przechodzi przez cięcie — z chodnika na ladę maklera; zawieszka „1942” · biuro maklerskie, od
    1. klatki: urzędnik na drabince podjeżdża wzdłuż tablicy do wiersza CITIES SVC i dopisuje kredą kurs „38”, siostra
    siedzi w ławie dla klientów, makler za kratą lady · »eleven« chłopiec (wyjął słoik spod koszuli) wysypuje monety na ladę · »first stock« CIĘCIE: makler przelicza
    monety palcem · »three shares« trzy papierowe akcje „SHARE” zjeżdżają mu na nitce do rąk."""
    t_11, t_fs, t_3 = (sl("akcje", s_) for s_ in ("eleven", "first", "three"))
    plany(st, t, "akcje", (None, 640, 400, 1.0), ("first", 520, 470, 1.6), ("three", 640, 440, 1.4))
    jedzie = ease_out(pr(t, 0.0, 0.9))  # drabinka podjeżdża od pierwszej klatki (ruch od 1. klatki)
    dx_d = 230 * (1 - jedzie)
    biuro42(st, t, w, dx_drabiny=dx_d)
    kreda(st, t, 0.0, cena_alpha=ease(pr(t, 0.85, 0.4)))  # „38” dopisuje, kiedy dojedzie
    cx, cy = cena_xy(*WYKRES[0])
    pisze = 1.0 if jedzie > 0.9 else 0.0
    urzednik(st, t, cel=(cx + 12 * math.sin(t * 6) * pisze, cy + 4 * math.cos(t * 7) * pisze), dx=dx_d)
    siostra(st, t)
    licz = pr(t, t_fs, 0.9)
    makler42(st, t, przod=(lambda s_: w_zasiegu(s_, (540 + 30 * math.sin(t * 9), LADA_Y - 6))) if 0 < licz < 1 else 25)
    sypie = ease(pr(t, t_11, 0.5))
    n_mon = int(10 * clamp(pr(t, t_11 + 0.2, 0.5)))
    monety_na_ladzie(st, t, n_mon)
    akcje = ease(pr(t, t_3, 0.6))
    szk = K.lalka(st, t, "Warren", "wb_warren1", X_CHL, 200, flip=-1, wejscie=False,
                  przod=(lambda s_: w_zasiegu(s_, (580, LADA_Y - 60))) if sypie < 1 or akcje <= 0 else 120, tyl=10)
    if t < t_11 + 0.9:
        rzecz(st, t, "słoik", J.sloik(max(0, 3 - n_mon // 3)), szk, 40, chwyt=(0.5, 0.3), rot=150 * sypie, napis=True)
    if akcje > 0 and szk:
        hx, hy = szk["przod"]["dlon"]
        for j in range(3):
            J.hang(st, J.akcja_papier(j % 2), hx - 14 + 14 * j, hy - 46 + 4 * j, szk["p"] + 0.003 + 0.0005 * j, akcje, t, 400 + j, drop=360,
                   h=46, sway=0.3, string=akcje < 0.999, rot0=-12 + 12 * j)
    podpis(w, t, "1942", 330, 120, 0.05, t_fs - 0.5)
    koniec(st, w, t)


def akcje_w_dloni(st, t, szk, opadaja=0.0, alpha=1.0):
    """Trzy akcje w przedniej dłoni (wachlarz); opadaja 0..1 — więdną i opadają chłopcu na nos."""
    if not szk:
        return
    hx, hy = szk["przod"]["dlon"]
    for j in range(3):
        K.uk(st, t).put(f"akcja {j + 1}", J.akcja_papier(j % 2), hx - 14 + 14 * j, hy + 4 * j, szk["p"] + 0.003 + 0.0005 * j, "rzecz",
                        h=46, anchor=(0.5, 1.0), rot=-12 + 12 * j - 70 * ease(opadaja) * (1 if j != 1 else 0.8), alpha=alpha,
                        shadow=(2, 3, 3, 0.3))


def s_akcje_spadek(st, w, t, T):
    """Ciąg „akcje”: chłopiec przy końcu lady z trzema akcjami w uniesionej dłoni, makler za kratą, siostra w ławie, urzędnik
    na drabince · od 1. klatki (do »Almost at once«) urzędnik ściera cenę „38” · »price fell« CIĘCIE: pisze niżej „27”, linia wykresu opada —
    akcje więdną i opadają chłopcu na nos · gag po kwestii: siostra wstaje z ławy, stuka palcem w tablicę i kręci głową."""
    t_al, t_pf = sl("akcje_spadek", "almost"), sl("akcje_spadek", "price")
    t_g = po_kw("akcje_spadek", 0.1)
    plany(st, t, "akcje_spadek", (None, 820, 330, 1.35), ("price", 760, 400, 1.25), (t_g - 0.05, 1000, 430, 1.5))
    biuro42(st, t, w)
    sciera = pr(t, 0.1, t_al + 0.8)  # od pierwszej klatki do 0,9 s po »Almost« (ruch od 1. klatki)
    rysuje = pr(t, t_pf, 0.5)
    kon = kreda(st, t, rysuje if rysuje > 0 else 0.0, cena_alpha=1 - sciera if rysuje <= 0 else ease(pr(t, t_pf + 0.4, 0.3)))
    if 0 < sciera < 1 and rysuje <= 0:
        cx, cy = cena_xy(*WYKRES[0])
        cel = (cx + 24 * math.sin(t * 18), cy)
    elif rysuje > 0:
        cel = kon
    else:
        cel = None
    urzednik(st, t, cel=cel)
    stuka = ease(pr(t, t_g, 0.25))
    siostra(st, t, cel=(1088, 430 + 6 * math.sin(t * 30)) if stuka > 0 else None, wstaje=stuka, krec=pr(t, t_g + 0.35, 0.1))
    makler42(st, t)
    monety_na_ladzie(st, t, 10)
    opada = ease(pr(t, t_pf + 0.25, 0.45))
    szk = K.lalka(st, t, "Warren", "wb_warren1", X_CHL, 200, flip=-1, wejscie=False,
                  przod=lambda s_: lerp(120, 0, 0) if opada <= 0 else w_zasiegu(s_, s_["punkt"](178, 140)), tyl=10)
    akcje_w_dloni(st, t, szk, opada)
    koniec(st, w, t)


def s_akcje2(st, w, t, T):
    """Ciąg „akcje_spadek” (ten sam plan na tablicę): siostra stoi na ławie z palcem na tablicy, urzędnik na drabince, akcje
    u chłopca · od 1. klatki siostra schodzi z ławy i siada, urzędnik prowadzi kredą linię kursu w górę do „40” · »sold«
    CIĘCIE na ladę: chłopiec oddaje akcje maklerowi i zgarnia monety z lady do słoika · »tiny profit« CIĘCIE: pokazuje maklerowi jedną monetę zysku
    (błysk) · »shot up« CIĘCIE: kurs na tablicy pnie się w górę (40 → 202), urzędnik wspina się wyżej i nie nadąża
    z kredą · gag po kwestii: drabinka przechyla się, urzędnik zjeżdża po tablicy jak po zjeżdżalni i ląduje na podłodze
    (gwiazdki)."""
    t_so, t_tp, t_su = (sl("akcje2", s_) for s_ in ("sold", "tiny", "shot"))
    t_g = po_kw("akcje2", 0.1)
    plany(st, t, "akcje2", (None, 1000, 430, 1.5), ("sold", 560, 430, 1.35), ("tiny", 580, 450, 1.8), ("shot", 900, 330, 1.3), (t_g - 0.05, 860, 420, 1.12))
    przechyl = ease(pr(t, t_g, 0.35))
    biuro42(st, t, w, rot_drabiny=22 * przechyl)
    rosnie = 2.0 + 2.0 * ease(pr(t, t_su, 1.4))
    kon = kreda(st, t, 1.0 + 1.0 * ease(pr(t, 0.2, 0.6)) if t < t_su else rosnie,
                cena=None if t < t_su else str(int(lerp(40, 202, ease(pr(t, t_su, 1.4))))))
    zjazd = ease(pr(t, t_g + 0.15, 0.55))
    if zjazd <= 0:
        urzednik(st, t, cel=(kon[0] + 4 * math.sin(t * 30), kon[1] + 3 * math.cos(t * 27)) if t > t_su else kon,
                 y=SZCZEBEL - 25 * ease(pr(t, t_su, 1.0)))
    else:
        s_u = urzednik(st, t, x=lerp(DRABINA[0] + 30, 900, zjazd), y=lerp(SZCZEBEL - 25, STOPY, zjazd), lean=-30 * (1 - zjazd) - 8,
                       sink=0.28 * ease(pr(t, t_g + 0.7, 0.15)))
        gwiazdki(st, s_u, t, ease(pr(t, t_g + 0.7, 0.2)))
    zejscie = ease(pr(t, 0.0, 0.5))  # siostra z ławy z powrotem na siedzisko (koniec gagu „akcje_spadek”)
    siostra(st, t, cel=(1088, 430) if zejscie < 0.15 else None, wstaje=1 - zejscie, krec=1 - pr(t, 0.0, 0.2))
    oddaje = ease(pr(t, t_so, 0.35))
    makler42(st, t, przod=(lambda s_: w_zasiegu(s_, (600, LADA_Y - 70))) if 0 < oddaje and t < t_so + 0.9 else 20,
             lean=12 * oddaje * (1 - ease(pr(t, t_so + 0.7, 0.25))))  # wychyla się zza kraty po akcje
    zgarnia = pr(t, t_so + 0.6, 0.4)
    monety_na_ladzie(st, t, 10, zgarnia=zgarnia)
    pokazuje = ease(pr(t, t_tp, 0.3))
    t_wrzuca = t_tp + 1.2  # moneta zysku do słoika (przed cięciem na tablicę »shot up«)
    wrzuca = ease(pr(t, t_wrzuca, 0.3))

    def przod2(s_):
        if t < t_so + 0.9:
            return w_zasiegu(s_, (610, LADA_Y - 70))
        if pokazuje <= 0:
            return 25
        uniesiona = (X_CHL - 70, LADA_Y - 120)
        nad_sloikiem = (s_["tyl"]["dlon"][0] - 6, s_["tyl"]["dlon"][1] - 30)
        if t < t_wrzuca + 0.3:
            return w_zasiegu(s_, (lerp(uniesiona[0], nad_sloikiem[0], wrzuca), lerp(uniesiona[1], nad_sloikiem[1], wrzuca)))
        return w_zasiegu(s_, nad_sloikiem) if t < t_wrzuca + 0.5 else 25
    szk = K.lalka(st, t, "Warren", "wb_warren1", X_CHL, 200, flip=-1, wejscie=False, przod=przod2,
                  lift=14 * _bump(t, t_so + 0.12, 0.15) + 10 * _bump(t, t_so + 0.75, 0.12),  # podskakuje: oddaje akcje, zgarnia monety
                  tyl=lambda s_: w_zasiegu(s_, (X_CHL - 30, LADA_Y - 20), "tyl") if t > t_so + 0.5 else 10)
    if t < t_so + 0.5:
        akcje_w_dloni(st, t, szk)
    elif t < t_so + 0.9 and szk:  # akcje przechodzą do maklera
        akcje_w_dloni(st, t, szk, alpha=1 - pr(t, t_so + 0.5, 0.4))
    if t > t_so + 0.5:
        rzecz(st, t, "słoik", J.sloik(3 if zgarnia >= 1 else 0), szk, 40, chwyt=(0.5, 0.3), reka="tyl", z=-0.04)
    if pokazuje > 0 and szk and t < t_wrzuca + 0.3:
        rzecz(st, t, "moneta zysku", J.moneta(0), szk, 15, chwyt=(0.5, 0.5))
        blysk(st, *szk["przod"]["dlon"], szk["p"] + 0.003, t, t_tp + 0.3, r=110, kolor=(1.0, 0.95, 0.7), dl=0.2)
    elif szk and t < t_wrzuca + 0.5:  # spada do słoika
        pt = lot(t, t_wrzuca + 0.3, 0.2, szk["przod"]["dlon"], (szk["tyl"]["dlon"][0], szk["tyl"]["dlon"][1] - 8), wys=6)
        if pt:
            st.put(J.moneta(0), pt[0], pt[1], szk["p"] + 0.002, h=15, anchor=(0.5, 0.5), shadow=None)
    koniec(st, w, t)


def drabina_pkt(rot, dx=-40.0, dy=-200.0):
    """Punkt na drabince (dx, dy od środka jej podstawy) po przechyleniu o rot stopni (dodatni — szczyt w prawo)."""
    a = math.radians(rot)
    return DRABINA[0] + dx * math.cos(a) - dy * math.sin(a), STOPY + dx * math.sin(a) + dy * math.cos(a)


def s_cierpliwosc(st, w, t, T):
    """Ciąg „akcje2”: urzędnik na podłodze (gwiazdki gasną), drabinka przechylona o tablicę — od pierwszej klatki urzędnik
    obraca się, prostuje drabinkę i wdrapuje się z powrotem; chłopiec przy ladzie ze słoikiem · »Lesson« CIĘCIE na
    zeszyt maklera na ladzie: chłopiec bierze leżący przy nim ołówek i pisze „BE PATIENT” · »patience« podkreśla dwa
    razy · gag po kwestii: ołówek łamie się od podkreślania, połówki odskakują."""
    t_le, t_pa = sl("cierpliwosc", "lesson"), sl("cierpliwosc", "patience")
    t_g = po_kw("cierpliwosc", 0.1)
    zx, zy = ZESZYT  # chłopiec stoi obok zeszytu, nie przed nim
    zk = ZESZYT_H / 44  # przesunięcia pisania liczone dla zeszytu h 44
    plany(st, t, "cierpliwosc", (None, 760, 420, 1.15), ("lesson", 575, 540, 2.6))
    przy_zeszycie = t >= t_le
    prostuje = ease(pr(t, 0.2, 0.35))
    rot_d = 22 * (1 - prostuje)
    biuro42(st, t, w, rot_drabiny=rot_d, olowek_na_ladzie=not przy_zeszycie)
    kreda(st, t, 4.0)
    # urzędnik: wstaje (0–0.2), krok do drabinki i prostuje ją (0.2–0.55), wdrapuje się na szczebel (0.6–1.6)
    krok = ease(pr(t, 0.0, 0.25))
    wspina = ease(pr(t, 0.6, 1.0))
    if wspina <= 0:
        s_u = urzednik(st, t, x=lerp(900, 950, krok), y=STOPY, lean=lerp(-8, 0, krok), sink=0.28 * (1 - ease(pr(t, 0.0, 0.2))), flip=1,
                       przod=(lambda s_: w_zasiegu(s_, drabina_pkt(rot_d))) if t > 0.15 else 20)
    else:
        s_u = urzednik(st, t, x=lerp(950, DRABINA[0] + 30, wspina), y=lerp(STOPY, SZCZEBEL, wspina), hop=6 * math.sin(math.pi * wspina))
    gwiazdki(st, s_u, t, 1 - ease(pr(t, 0.15, 0.3)))
    siostra(st, t)
    makler42(st, t)
    u = K.uk(st, t)
    pisze = pr(t, t_le, t_pa - t_le)
    if pisze > 0:
        u.put("napis w zeszycie", J.zeszyt_wb(True), zx, zy, u.p("przod") + 0.0022, "rzecz", h=ZESZYT_H, anchor=(0.5, 1.0), alpha=ease(pisze),
              shadow=None)
    kreski = [(t_pa + 0.05, 0.25), (t_pa + 0.4, 0.25)]
    for n, (t0, dl) in enumerate(kreski):
        f = pr(t, t0, dl)
        if f > 0:
            st.line([(zx - 30 * zk, zy - (13 - 3 * n) * zk), (zx + (-30 + 60 * f) * zk, zy - (13 - 3 * n) * zk)], u.p("przod") + 0.0025,
                    width=1.6 * zk, color=(60, 56, 60))
    peka = t > t_g
    if not peka:
        if pisze <= 0:
            cel = (zx + 40 * zk, zy - 30 * zk)
        elif t < t_pa:
            cel = (zx + (-30 + 60 * pisze) * zk, zy - (18 - 2 * math.sin(t * 40)) * zk)
        else:
            fk = max(pr(t, kreski[0][0], 0.25) if t < kreski[1][0] else pr(t, kreski[1][0], 0.25), 0.0)
            n_k = 0 if t < kreski[1][0] else 1
            cel = (zx + (-30 + 60 * fk) * zk, zy - (13 - 3 * n_k) * zk)
    else:  # po złamaniu dłoń odskakuje w prawo, z dala od napisu
        cel = (zx + 60 * zk, zy - 50 * zk)
    # w zbliżeniu (cięcie na »Lesson«) chłopiec stoi przy końcu lady przed nią, pochylony nad zeszytem: dłoń z ołówkiem
    # jest przed zeszytem, nie za nim
    dlon = (cel[0] + 9, cel[1] - 10)  # czubek ołówka (chwyt 0.8 przy kącie 130°) wypada w celu
    szk = K.lalka(st, t, "Warren", "wb_warren1", 632 if przy_zeszycie else X_CHL, 200, flip=-1, wejscie=False,
                  rzad=rzad(st, t, "przed ladą", u.p("przod") + 0.004) if przy_zeszycie else "lalki", lean=(-15 if not peka else -15 + 10 * ease(pr(t, t_g, 0.2))) if przy_zeszycie else 0,
                  przod=(lambda s_: w_zasiegu(s_, dlon)) if przy_zeszycie else 20,
                  tyl=lambda s_: w_zasiegu(s_, (s_["x"] + 30, LADA_Y - 10), "tyl"))
    rzecz(st, t, "słoik", J.sloik(3), szk, 40, chwyt=(0.5, 0.3), reka="tyl", z=-0.04)
    if szk and not peka and przy_zeszycie:
        rzecz(st, t, "ołówek", J.olowek(0), szk, 8, chwyt=(0.8, 0.5), rot=40)
    elif szk:  # połówki ołówka odskakują w górę i spadają
        hx, hy = szk["przod"]["dlon"]
        for n, (dx, v) in enumerate(((-40, 1), (50, 2))):
            pt = lot(t, t_g, 0.6, (hx, hy), (hx + dx, zy + 30), wys=70)
            if pt:
                st.put(J.olowek(v), pt[0], pt[1], u.p("przod") + 0.003, h=7, anchor=(0.5, 0.5), rot=900 * pt[2] * (1 if n else -1), shadow=None)
        blysk(st, hx, hy, u.p("przod") + 0.003, t, t_g, r=60, dl=0.1)
    koniec(st, w, t)


# ---------------------------------------------------------------- wspólne: brwi, rower (Waszyngton 1943, kuchnia 1944)

def brwi(st, szk, t, k=1.0):
    """Uniesione brwi (zdziwienie, Wytyczne 1.20): dwie kreski nad oczami lalki podjeżdżają w górę (k 0..1)."""
    if szk is None or k <= 0:
        return
    for u_, v_ in ((137, 124), (171, 122)):
        a = szk["punkt"](u_ - 10, v_ - 14 - 9 * k)
        b = szk["punkt"](u_ + 10, v_ - 17 - 9 * k)
        st.line([a, b], szk["p"] + 0.0005, width=max(1.4, 3.2 * szk["sc"] * 1.6), color=(64, 44, 34), alpha=min(1.0, 3 * k))


ROWER_ARK = (420, 270)  # arkusz roweru gazeciarza (przodem w prawo): tylne koło (90, 196), przednie (330, 196), r 70


def rower_pkt(u_, v_, rx, ry, a, s):
    """Punkt arkusza roweru (u, v) w świecie: rx, ry — środek tylnego koła, a — stopnie (dodatni: przód w górę), s — skala."""
    ar = math.radians(a)
    du, dv = (u_ - 90) * s, (v_ - 196) * s
    return rx + du * math.cos(ar) + dv * math.sin(ar), ry - du * math.sin(ar) + dv * math.cos(ar)


def rower(st, t, nazwa, rx, ry, h, p, a=0.0, kreci=0.0, gazety=True, rodzaj="pojazd"):
    """Rower na tylnym kole (rx, ry), przechylony o a stopni przodem w górę; kreci — szprychy się obracają."""
    s = h / ROWER_ARK[1]
    cx, cy = rower_pkt(210, 135, rx, ry, a, s)
    K.uk(st, t).put(nazwa, J.rower_wb(int(t * 14) % 2 if kreci else 0, gazety), cx, cy, p, rodzaj, h=h, anchor=(0.5, 0.5), rot=-a,
                    shadow=(3, 4, 6, 0.3))
    return s


# ---------------------------------------------------------------- akt I: Waszyngton 1943 (gazety, gazeciarz)

ROWER_H = 130  # rower gazeciarza na ulicy; chłopiec W1 h 200 na siodełku
ROWER_KOLO_Y = 694 - 74 * ROWER_H / 270  # środek kół (dół kół na y 694, jak koła aut na jezdni)
JEZDNIA = ("jezdnia", P.droga + 0.014)
RZUTY = (0.45, 0.95, 1.35)  # chwile rzutów gazet od »delivered« (na ganki 0, 1, 2); trzecia ląduje w zbliżeniu słońca


POCIAG_V = 330.0  # px/s: pociąg jedzie po torze nad dachami ze stałą prędkością
POCIAG_X0 = 40.0  # x środka pociągu w pierwszej klatce (kamera jedzie za nim od początku ujęcia)
POCIAG_DO_OKNA = 39  # od środka pociągu (h 96) do okna wagonu z ojcem


def pociag_x(t):
    """x środka pociągu: od pierwszej klatki jedzie w prawo (kamera za nim), przy »Congress« jest po prawej, przed
    »Washington« znika za prawą krawędzią."""
    return POCIAG_X0 + POCIAG_V * t


def s_gazety(st, w, t, T):
    """Skok w czasie (Omaha 1942 → Waszyngton 1943): od 1. klatki kamera jedzie za pociągiem, który po torze na nitce nad
    dachami jedzie w prawo; w oknie wagonu ojciec w kapeluszu · »father« ojciec macha z okna · »Congress« CIĘCIE: nad
    dachy zjeżdża na nitce kopuła Kapitolu, pociąg wyjeżdża w prawo · »Washington« CIĘCIE: szeroko ulica szeregowych domów
    o świcie, zawieszka „Washington, 1943”, lewa latarnia gaśnie (prawa zgaśnie w „gazeciarz”), para bucha z kratki
    ściekowej."""
    t_fa, t_co, t_wa = (sl("gazety", s_) for s_ in ("father", "congress", "washington"))
    plany(st, t, "gazety", (None, lambda t_: pociag_x(t_) + POCIAG_DO_OKNA, 180, 2.5, P.gory),
          ("congress", 780, 285, 1.3, P.gory), ("washington", 640, 380, 1.0, P.droga))
    px = pociag_x(t)
    waszyngton_sc(st, t, w, latarnie_k=(1 - ease(pr(t, t_wa + 0.35, 0.35)), 1.0), kapitol_k=ease(pr(t, t_co, 0.9)),
                  pociag_x=px if -500 < px < 1740 else None, macha=ease(pr(t, t_fa, 0.3)))
    podpis(w, t, "Washington, 1943", 420, 100, t_wa, 9.0)
    koniec(st, w, t)


def gazeciarz_x(t, t_de, t_g):
    """x środka roweru: od pierwszej klatki wjeżdża zza lewej krawędzi i zwalnia przy gankach (rzuty od »delivered«) do
    x 430 (gag), potem ucieka przed psem."""
    if t < t_g:
        return lerp(-220, 430, 1 - (1 - pr(t, 0.0, t_g)) ** 2.2)
    return 430 + 1150 * pr(t, t_g, 1.15) ** 1.3


def s_gazeciarz(st, w, t, T):
    """Ciąg „gazety”: ta sama ulica o świcie, zawieszka „Washington, 1943” odjeżdża w górę, kopuła nad dachami, prawa
    latarnia gaśnie (0,4 s), para z kratki; od 1. klatki zza lewej krawędzi wjeżdża chłopiec na rowerze z koszykiem gazet ·
    »delivered« rzuca zwinięte gazety długim łukiem na trzy ganki · »before dawn« CIĘCIE: zza dachów wschodzi na nitce słońce,
    trzecia gazeta ląduje na ganku · gag po kwestii: pies wyskakuje zza białego płotu („WOOF!”) i goni rower przez cały
    kadr — chłopiec pedałuje ile sił i ucieka w prawo."""
    t_de, t_be = sl("gazeciarz", "delivered"), sl("gazeciarz", "before")
    t_g = po_kw("gazeciarz", 0.3)
    plany(st, t, "gazeciarz", (None, 640, 390, 1.0, P.droga), ("before", 1000, 320, 1.5, P.miasto), (t_g - 0.2, 640, 390, 1.0, P.droga))
    waszyngton_sc(st, t, w, latarnie_k=(0.0, 1 - ease(pr(t, 0.4, 0.35))), slonce_k=ease(pr(t, t_be + 0.05, 0.7)), kapitol_k=1.0)
    podpis(w, t, "Washington, 1943", 420, 100, -0.9, 0.9)
    u = K.uk(st, t)
    p_r = rzad(st, t, *JEZDNIA)
    xb = gazeciarz_x(t, t_de, t_g)
    ucieka = t > t_g
    if -330 < xb < 1640:
        s = ROWER_H / ROWER_ARK[1]
        rx = xb - 120 * s
        ry = ROWER_KOLO_Y + 1.5 * math.sin(t * 30)
        rower(st, t, "rower", rx, ry, ROWER_H, u.p(p_r) - 0.001, kreci=1.0)
        siod = rower_pkt(150, 68, rx, ry, 0, s)
        kier = rower_pkt(335, 48, rx, ry, 0, s)
        kosz = rower_pkt(370, 70, rx, ry, 0, s)
        rzut = [t_de + d for d in RZUTY]

        def przod(s_):
            for tr in rzut:
                if tr - 0.22 <= t < tr:  # sięga do koszyka
                    return w_zasiegu(s_, kosz)
                if tr <= t < tr + 0.2:  # zamach w górę, w stronę ganków
                    return w_zasiegu(s_, (s_["x"] - 20, s_["yy"] - 40))
            return w_zasiegu(s_, kier)
        szk = K.lalka(st, t, "Warren", "wb_warren1", siod[0] + 6, 200, rzad=p_r, y=K.y_siedzi("wb_warren1", 200, siod[1]),
                      siedzi=True, nogi=ROWER_KOLO_Y - 2, wejscie=False, lean=(34 if ucieka else 22), przod=przod,
                      tyl=lambda s_: w_zasiegu(s_, kier, "tyl"), glebia=0.4)
    else:
        szk = None
    # gazety lecą łukiem z koszyka na ganki
    for n, d in enumerate(RZUTY):
        tr = t_de + d
        start = rower_pkt(370, 30, gazeciarz_x(tr, t_de, t_g) - 120 * ROWER_H / 270, ROWER_KOLO_Y, 0, ROWER_H / 270)
        gx, gy = ganek(n)
        pt = lot(t, tr, 0.6, start, (gx, gy - 6), wys=170)
        if pt:
            st.put(J.gazeta_rulon(), pt[0], pt[1], lerp(P.droga + 0.015, P.miasto + 0.006, pt[2]), h=lerp(16, 12, pt[2]),
                   anchor=(0.5, 0.5), rot=-700 * pt[2], shadow=None)
        elif t > tr + 0.6:
            st.put(J.gazeta_rulon(), gx, gy, P.miasto + 0.006, h=12, anchor=(0.5, 1.0), shadow=(1, 2, 2, 0.3))
    # pies: za płotem do gagu, skok przez płot, pogoń tuż za rowerem
    px, py = PLOT_43[0], PLOT_43[1]
    if t >= t_g:
        skok = lot(t, t_g, 0.35, (px + 20, py - 20), (gazeciarz_x(t_g + 0.35, t_de, t_g) - 150, 694), wys=70)
        if skok:
            x_p, y_p, f = skok
            p_p = P.droga + 0.002 if f < 0.4 else u.p("jezdnia") - 0.001
        else:
            x_p, y_p, p_p = gazeciarz_x(t, t_de, t_g) - 150 - 30 * math.sin(t * 9), 694, u.p("jezdnia") - 0.001
        if x_p < 1700:
            u.put("pies", J.pies_wb(int(t * 12) % 2), x_p, y_p, p_p, "zwierze", h=52, anchor=(0.5, 1.0), shadow=(2, 3, 4, 0.3))
        podpis(w, t, "WOOF!", 520, 330, t_g + 0.05, 0.6)
    koniec(st, w, t)


# ---------------------------------------------------------------- akt I: kuchnia 1944 (podatki)

STOL_K = (600, 360)  # stół kuchenny: x środka, szerokość (arkusz 640 × 280, blat 20 px od góry)
STOL_K_Y = STOPY - STOL_K[1] * 280 / 640 + 20 * STOL_K[1] / 640
FORM = (650, 96)  # formularz „TAX RETURN 1944” stoi na tylnym skraju blatu (za chłopcem): x, wysokość (arkusz 280 × 220)
ODCISK = (16, 19)  # odcisk „BICYCLE $35” na prawej połowie formularza: przesunięcie od środka, wysokość (lewą krawędź zakrywa koło)
KRZESLO_K = (790, 205)  # krzesło chłopca za prawym końcem stołu (arkusz 220 × 400; siedzisko 224 od góry), odwrócone
KRZESLO_K_Y = STOPY - KRZESLO_K[1] + 224 * KRZESLO_K[1] / 400
ROWER_K_H = 190  # rower w kuchni (większy chłopiec, 14 lat): staje dęba i opiera przednie koło na formularzu
ROWER_K_R = 70 * ROWER_K_H / 270
ROWER_K_Y = 700 - ROWER_K_R  # środek kół na podłodze
PIECZATKA = (744, 36)  # pieczątka na blacie przy chłopcu: x, wysokość (arkusz 90 × 150)


def rower_kuchnia(t, t_bi):
    """Tylne koło roweru (rx, ry) i kąt a w kuchni: wtacza się drzwiami (z daleka, mniejszy), toczy do stołu, staje dęba
    przednim kołem na formularzu; zwraca też skalę i plan (rząd drzwi albo rząd przed stołem)."""
    f_d = ease(pr(t, t_bi + 0.05, 0.45))  # przez drzwi
    f_s = ease(pr(t, t_bi + 0.5, 0.45))  # do stołu
    f_a = ease(pr(t, t_bi + 0.95, 0.35))  # dęba
    dx, dy, dh = DRZWI_KUCH
    k = lerp(0.6, 1.0, f_d)
    h = ROWER_K_H * k
    s = h / ROWER_ARK[1]
    przod_x = FORM[0] - 100  # środek przedniego koła na blacie: koło zachodzi na lewy margines formularza, napisów nie zasłania
    przod_y = STOL_K_Y - ROWER_K_R
    a_max = math.degrees(math.asin(min(1.0, (ROWER_K_Y - przod_y) / (240 * ROWER_K_H / 270))))
    rx_stol = przod_x - 240 * ROWER_K_H / 270 * math.cos(math.radians(a_max))
    rx = lerp(lerp(dx - 30, 200, f_d), rx_stol, f_s)
    ry = lerp(dy - 70 * s, ROWER_K_Y, f_d)
    return rx, ry, a_max * f_a, h, s, f_d


def s_podatki(st, w, t, T):
    """Skok w czasie (Waszyngton 1943 → 1944): kuchnia przy lampie, zawieszka „1944”; od 1. klatki: drzwi kuchni zamykają
    się za chłopcem, który właśnie wszedł z ulicy i idzie wzdłuż stołu do krzesła; firanka faluje, zegar tyka, mama przy
    kuchence miesza łyżką w garnku (para), na stole formularz „TAX RETURN 1944” i pieczątka · »fourteen« chłopiec siada przy
    stole nad formularzem · »bicycle« CIĘCIE: drzwi kuchni otwierają się znowu, wtacza się nimi rower z ulicy (sam, za
    chłopcem), toczy do stołu i staje dęba, przednim kołem na lewym marginesie formularza · »tax return«
    CIĘCIE: chłopiec bierze pieczątkę z blatu i wbija w formularz „BICYCLE $35” · gag po kwestii: rower sam dzwoni dzwonkiem
    („DING-DING!”), mama odwraca się od garnka z łyżką w dłoni — „OH!” nad nią (zaskoczenie, słownik znaków 1.20)."""
    t_14, t_bi, t_tx = (sl("podatki", s_) for s_ in ("fourteen", "bicycle", "tax"))
    t_g = po_kw("podatki", 0.1)
    plany(st, t, "podatki", (None, 640, 400, 1.05), ("bicycle", 400, 450, 1.35), ("tax", 656, 515, 2.3), (t_g - 0.1, 780, 420, 1.2))
    # drzwi: od 1. klatki zamykają się za chłopcem, który właśnie wszedł; na »bicycle« otwierają się znowu dla roweru
    kuchnia_sc(st, t, w, drzwi_k=max(1 - ease(pr(t, 0.05, 0.4)), ease(pr(t, t_bi - 0.1, 0.3)) * (1 - ease(pr(t, t_bi + 1.2, 0.35)))))
    u = K.uk(st, t)
    p_stol = rzad(st, t, "stół", P.lalki + 0.015)
    u.put("stół", J.stol_kuchenny(), STOL_K[0], STOPY, u.p(p_stol), "mebel", w=STOL_K[1], anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.35))
    u.put("krzesło", J.krzeslo_wb(0), KRZESLO_K[0], STOPY, P.lalki - 0.004, "mebel", h=KRZESLO_K[1], anchor=(0.5, 1.0), sx=-1,
          shadow=(3, 4, 6, 0.3))
    fx, fh = FORM
    ox, oy = fx + ODCISK[0], STOL_K_Y - fh * 0.42  # środek odcisku pieczątki
    wbija = t_tx + 0.28  # chwila uderzenia pieczątki
    u.put("formularz", J.formularz(), fx, STOL_K_Y + 2 * _bump(t, wbija, 0.08), P.lalki - 0.002, "rzecz", h=fh, anchor=(0.5, 1.0),
          shadow=(2, 3, 3, 0.3))
    if t >= wbija:
        u.put("odcisk BICYCLE $35", J.stempel("BICYCLE $35"), ox, oy, P.lalki - 0.0015, "rzecz", h=ODCISK[1], anchor=(0.5, 0.5),
              rot=-7, shadow=None)
        blysk(st, ox, oy, P.lalki - 0.001, t, wbija, r=140, kolor=(1.0, 0.6, 0.5), dl=0.12)
    # rower: przez drzwi, do stołu, dęba
    if t >= t_bi:
        rx, ry, a, h, s, f_d = rower_kuchnia(t, t_bi)
        p_rower = P.miasto + 0.014 if f_d < 0.25 else u.p(p_stol) + 0.004
        rower(st, t, "rower", rx, ry, h, p_rower, a=a + 3 * math.sin(t * 40) * _bump(t, t_g + 0.1, 0.4), kreci=float(f_d < 1 or a < 1),
              gazety=False)
        dzw = rower_pkt(330, 40, rx, ry, a, s)
        dz = _bump(t, t_g + 0.1, 0.45)
        st.put(J.rower_dzwonek(), dzw[0], dzw[1], p_rower + 0.001, h=12 * h / ROWER_K_H, anchor=(0.5, 1.0), rot=18 * math.sin(t * 60) * dz,
               shadow=None)
        if t > t_g:
            podpis(w, t, "DING-DING!", 470, 300, t_g + 0.05, 1.2)
    # chłopiec: od 1. klatki idzie od drzwi za stołem do krzesła, odwraca się i na »fourteen« siada; przed »tax return«
    # bierze pieczątkę z blatu i wbija ją
    siedzi = t >= t_14
    trzonek = PIECZATKA[1] * 0.85  # od dłoni (chwyt 0.15) do gumki pieczątki
    if not siedzi:
        idzie = ease_out(pr(t, 0.0, 0.85))
        szk = K.lalka(st, t, "Warren", "wb_warren1", lerp(400, KRZESLO_K[0] - 18, idzie), 230, flip=1 if idzie < 1 else -1,
                      wejscie=False, hop=8 * (idzie < 1), przod=15, tyl=10)
    else:
        def przod(s_):
            if t < t_tx - 0.3:
                return w_zasiegu(s_, (fx + 20 + 14 * math.sin(t * 3), STOL_K_Y - 34))  # wodzi dłonią po rubrykach
            if t < t_tx:
                return w_zasiegu(s_, (PIECZATKA[0], STOL_K_Y - trzonek))  # sięga po pieczątkę
            if t < wbija - 0.1:
                return w_zasiegu(s_, (ox + 45, oy - trzonek - 12))  # pieczątka uniesiona z boku: tytułu nie zasłania
            if t < wbija + 0.25:
                return w_zasiegu(s_, (ox, oy - trzonek + 6))  # wbija
            return w_zasiegu(s_, (s_["x"] - 34, STOL_K_Y - trzonek + 4))  # odkłada rękę z pieczątką przy sobie: odcisk widać cały
        szk = K.lalka(st, t, "Warren", "wb_warren1", KRZESLO_K[0] - 30, 230, y=K.y_siedzi("wb_warren1", 230, KRZESLO_K_Y), flip=-1,
                      siedzi=True, nogi=STOPY, wejscie=False, lean=-6, lift=14 * (1 - ease(pr(t, t_14, 0.2))), przod=przod, tyl=8)
    if t >= t_tx:
        rzecz(st, t, "pieczątka", J.pieczatka(), szk, PIECZATKA[1], chwyt=(0.5, 0.15))
    else:
        u.put("pieczątka", J.pieczatka(), PIECZATKA[0], STOL_K_Y, u.p(p_stol) + 0.002, "rzecz", h=PIECZATKA[1], anchor=(0.5, 1.0),
              shadow=(2, 3, 3, 0.3))
    # mama przy kuchence: miesza łyżką w garnku; w gagu odwraca się i unosi brwi
    bx, by = kuchenka_blat()
    gx = bx - 40
    odwraca = t >= t_g
    mama = K.lalka(st, t, "mama", "wb_mama", 1010, 290, flip=-1 if odwraca else 1, wejscie=False, lift=8 * _bump(t, t_g + 0.08, 0.15),
                   przod=(lambda s_: w_zasiegu(s_, (gx - 6 + 14 * math.cos(t * 7), by - 40 + 4 * math.sin(t * 7)))) if not odwraca else 25,
                   tyl=10 if not odwraca else 60)
    rzecz(st, t, "łyżka", J.lyzka(), mama, 54, chwyt=(0.5, 0.12), rot=-12)
    if odwraca:  # zaskoczenie: tabliczka z okrzykiem nad mamą (słownik znaków 1.20)
        podpis(w, t, "OH!", 1010, 330, t_g + 0.4, 1.0)
    podpis(w, t, "1944", 230, 100, 0.05, t_bi - 0.5)
    koniec(st, w, t)


# ---------------------------------------------------------------- akt I: zakład fryzjerski 1944 (flipper)

FLIPPER_X = 470  # flipper na wózku-platformie pod oknem zakładu (scena.OKNO_ZAKLAD 300..640)
WOZEK_P = (260, 500, 120)  # wózek-platforma: szerokość w kadrze, arkusz w × h (blat na y 30 arkusza)
WOZEK_P_BLAT = STOPY - WOZEK_P[0] * WOZEK_P[2] / WOZEK_P[1] + 30 * WOZEK_P[0] / WOZEK_P[1]
FLIPPER_H = 260  # flipper (arkusz 420 × 480, FLIPPER_LAMPY)
FOTEL = (900, 230)  # fotel fryzjerski: x, wysokość (arkusz 380 × 440, siedzisko FOTEL_SIEDZISKO; przodem w prawo)
FOTEL_Y = STOPY - FOTEL[1] + J.FOTEL_SIEDZISKO * FOTEL[1] / 440


def flipper_pkt(u_, v_, x):
    return ark_pkt((420, 480), u_, v_, x, WOZEK_P_BLAT, hd=FLIPPER_H)


def wozek_flipper(st, t, x, lampki=0.0):
    """Wózek-platforma z flipperem (x — środek); lampki 0..1 — lampki nadstawki i pola się zapalają."""
    u = K.uk(st, t)
    u.put("wózek", J.wozek_platforma(), x, STOPY, P.lalki + 0.012, "pojazd", w=WOZEK_P[0], anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.3))
    u.put("flipper", J.flipper_wb(), x, WOZEK_P_BLAT, P.lalki + 0.011, "mebel", h=FLIPPER_H, anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.35))
    if lampki > 0:
        for j, (lu, lv) in enumerate(J.FLIPPER_LAMPY):
            mig = 0.6 + 0.4 * math.sin(t * 11 + j * 1.7)
            lx, ly = flipper_pkt(lu, lv, x)
            st.put(J.glow(), lx, ly, P.lalki + 0.0115, w=44, anchor=(0.5, 0.5), mode="add", alpha=0.75 * lampki * mig, shadow=None,
                   tint=(1.0, 0.85, 0.5) if lv < 120 else (1.0, 0.45, 0.4))


def kulka_w_polu(t, t0, x):
    """Kulka flippera skacze po polu gry od t0 (odbicia między grzybkami)."""
    f = (t - t0) * 1.6
    u_ = 210 + 150 * math.sin(f * 2.3) * math.cos(f * 0.7)
    v_ = 240 + 50 * math.sin(f * 3.1 + 1.0)
    return flipper_pkt(u_, v_, x)


def nozyczki(st, szk, t, p):
    """Nożyczki fryzjera w przedniej dłoni: dwa ostrza kłapią."""
    if szk is None:
        return
    hx, hy = szk["przod"]["dlon"]
    kier = -1 if szk["flip"] < 0 else 1
    rozw = 8 + 12 * abs(math.sin(t * 13))
    for zn in (1, -1):
        a = math.radians(180 * (kier < 0) + zn * rozw)
        st.line([(hx, hy), (hx + 26 * math.cos(a), hy - 26 * math.sin(a))], p, width=2.6, color=(196, 198, 206))
    st.put(Z0.prop("kulka"), hx, hy, p + 0.0002, h=7, anchor=(0.5, 0.5), tint=(0.5, 0.5, 0.56), shadow=None)


def s_flipper(st, w, t, T):
    """Skok (kuchnia → zakład fryzjerski, dzwonek roweru przechodzi w dzwonek drzwi): od 1. klatki fryzjer strzyże klienta
    w fotelu, nożyczki kłapią, w drugiej dłoni miska piany; słupek fryzjerski się kręci · 0,3 s drzwi zakładu się otwierają
    („DING!” dzwonka), chłopcy wtaczają z lewej wózek-platformę z flipperem · »friend« CIĘCIE: chłopiec z kolegą pchają wózek
    w drzwiach, potem pod okno · »twenty-five«
    CIĘCIE: na szybę flippera zjeżdża na nitce metka „$25” · »pinball« chłopiec wciska przycisk — lampki się zapalają,
    kulka strzela po polu · »barbershop« CIĘCIE: klient i fryzjer odwracają się od luster w stronę flippera · gag po
    kwestii: kulka wylatuje z flippera łukiem do miski — „SPLAT!”, klient ma twarz w pianie."""
    t_fr, t_tw, t_pi, t_ba = (sl("flipper", s_) for s_ in ("friend", "twenty", "pinball", "barbershop"))
    t_g = po_kw("flipper", 0.1)
    plany(st, t, "flipper", (None, 640, 400, 1.12), ("friend", 400, 440, 1.25), ("twenty", FLIPPER_X + 20, 470, 1.9),
          ("barbershop", 700, 400, 1.08))
    zaklad_sc(st, t, w, drzwi_k=ease(pr(t, 0.3, 0.3)) * (1 - ease(pr(t, t_tw - 0.2, 0.35))))
    podpis(w, t, "DING!", DRZWI_ZAKLAD[0], 150, 0.3, 0.8)  # dzwonek nad drzwiami (skok: dzwonek roweru → dzwonek zakładu)
    u = K.uk(st, t)
    # klient w fotelu i fryzjer z nożyczkami i miską
    u.put("fotel", J.fotel_fryzjerski(), FOTEL[0], STOPY, P.lalki - 0.004, "mebel", h=FOTEL[1], anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.3))
    patrza = t >= t_ba
    kl = K.lalka(st, t, "klient", "wb_klient", FOTEL[0] + 4, 280, y=K.y_siedzi("wb_klient", 280, FOTEL_Y), siedzi=True, nogi=STOPY - 24,
                 flip=-1 if patrza else 1, wejscie=False, przod=25, tyl=10, lift=6 * _bump(t, t_ba + 0.05, 0.12))
    glowa = kl["punkt"](150, 96) if kl else (FOTEL[0], 440)
    fr = K.lalka(st, t, "fryzjer", "wb_fryzjer", 1040, 300, flip=-1, wejscie=False, lift=5 * _bump(t, t_ba + 0.1, 0.12),
                 przod=(lambda s_: w_zasiegu(s_, (glowa[0] + 14 + 10 * math.sin(t * 5), glowa[1] + 4))) if not patrza else 30,
                 tyl=lambda s_: w_zasiegu(s_, (s_["x"] + 10, 560), "tyl"))
    if fr:
        nozyczki(st, fr, t, fr["p"] + 0.002)
    miska = rzecz(st, t, "miska piany", J.miska_piany(), fr, 40, chwyt=(0.5, 0.75), reka="tyl", z=0.06)
    # wózek z flipperem: chłopcy wtaczają go drzwiami pod okno
    w_drzwiach = 300  # x wózka na »friend«: chłopcy jeszcze w drzwiach, wózek już w środku
    xw = (lerp(-260, w_drzwiach, ease_out(pr(t, 0.5, t_fr - 0.5))) if t < t_fr
          else lerp(w_drzwiach, FLIPPER_X, ease(pr(t, t_fr + 0.05, t_tw - t_fr - 0.3))))
    jedzie = pr(t, 0.5, t_tw - 0.75)  # 0 < jedzie < 1: pchają
    lampki = ease(pr(t, t_pi, 0.25))
    wozek_flipper(st, t, xw, lampki)
    reczka = (xw - WOZEK_P[0] / 2 + 6, WOZEK_P_BLAT - 30)
    gra = t >= t_pi - 0.3
    przycisk = flipper_pkt(26, 250, xw)
    K.lalka(st, t, "kolega", "wb_kolega", xw - WOZEK_P[0] / 2 - 70, 220, rzad=rzad(st, t, "za wózkiem", P.lalki + 0.006), wejscie=False,
            lean=10 * (0 < jedzie < 1), przod=lambda s_: w_zasiegu(s_, (reczka[0] - 10, reczka[1] + 10)) if jedzie < 1 else 20, tyl=10,
            glebia=0.3)
    K.lalka(st, t, "Warren", "wb_warren1", xw - WOZEK_P[0] / 2 - 28, 230, rzad=rzad(st, t, "przy wózku", P.lalki + 0.016), wejscie=False,
            lean=12 * (0 < jedzie < 1),
            przod=lambda s_: w_zasiegu(s_, przycisk) if gra else w_zasiegu(s_, reczka) if jedzie < 1 else 20, tyl=10)
    if t >= t_tw - 0.05:
        J.hang(st, J.tablica_cenowa("$25"), FLIPPER_X, flipper_pkt(210, 196, FLIPPER_X)[1] - 4, P.lalki + 0.0118, ease(pr(t, t_tw, 0.8)), t,
               990, drop=420, h=34, sway=0.4)
    # kulka: od »pinball« skacze po polu; w gagu wylatuje do miski
    t_lot, dl_lot = t_g, 0.62
    if t_pi + 0.1 <= t < t_lot:
        kx, ky = kulka_w_polu(t, t_pi, xw)
        st.put(Z0.prop("kulka"), kx, ky, P.lalki + 0.0117, h=9, anchor=(0.5, 0.5), tint=(0.85, 0.86, 0.9), shadow=(1, 2, 2, 0.4))
    cel = (miska[0], miska[1] - 8) if miska else (1060, 560)
    for j, a_ in enumerate((1.0, 0.45, 0.25, 0.12)):  # kulka w locie ze smugą (pęd, słownik znaków 1.20)
        pt = lot(t - 0.035 * j, t_lot, dl_lot, kulka_w_polu(t_lot, t_pi, FLIPPER_X), cel, wys=240)
        if pt:
            st.put(Z0.prop("kulka"), pt[0], pt[1], P.lalki + 0.02 - 0.0005 * j, h=15 - 2 * j, anchor=(0.5, 0.5), tint=(0.8, 0.82, 0.88),
                   alpha=a_, shadow=(2, 3, 3, 0.4) if j == 0 else None)
    t_splat = t_lot + dl_lot
    if t >= t_splat and kl:
        twarz = kl["punkt"](160, 130)
        blysk(st, cel[0], cel[1], P.lalki + 0.03, t, t_splat, r=160, kolor=(1.0, 1.0, 1.0), dl=0.12)
        f = ease(pr(t, t_splat, 0.18))
        st.put(J.piana(0), lerp(cel[0], twarz[0], f), lerp(cel[1], twarz[1], f), kl["p"] + 0.003, h=lerp(20, 46, f), anchor=(0.5, 0.5),
               shadow=None)
        for j, (dx, dy) in enumerate(((-60, -50), (50, -70), (90, -20))):
            pk = lot(t, t_splat, 0.5, cel, (cel[0] + dx, cel[1] + 40 + dy * 0.2), wys=60 - dy)
            if pk:
                st.put(J.piana(1 + j % 2), pk[0], pk[1], P.lalki + 0.03, h=16, anchor=(0.5, 0.5), shadow=None)
        podpis(w, t, "SPLAT!", 900, 300, t_splat + 0.02, 1.2)
    koniec(st, w, t)


# ---------------------------------------------------------------- akt I: pokój rozmów w Chicago 1950 (harvard, odrzucony)

BIURKO = (700, 460)  # biurko rozmów: x, szerokość (arkusz 600 × 300, blat J.BIURKO_BLAT od góry)
BIURKO_Y = STOPY - BIURKO[1] * 300 / 600 + J.BIURKO_BLAT * BIURKO[1] / 600
KRZ_B = 250  # krzesła biurowe (krzeslo_wb(1), arkusz 220 × 400, siedzisko 224 od góry)
KRZ_B_Y = STOPY - KRZ_B + 224 * KRZ_B / 400
REKR_X, STUD_X = 440, 960  # rekruter po lewej (przodem w prawo), student po prawej (przodem w lewo)
TECZKA = (560, 52)  # teczka rekrutera na blacie: x, wysokość (napis HARVARD czytelny w zbliżeniu)
PLIK = (810, 34)  # plik dokumentów studenta na blacie: x, wysokość
STOS = (1850, 110)  # stos teczek kandydatów na korytarzu: x, wysokość (arkusz 460 × 230)


def biuro50(st, t, w, drzwi_k=0.0, wskazowka=0.0, krzeslo_studenta=True, sprezyna=0.0):
    biuro50_sc(st, t, w, drzwi_k=drzwi_k, wskazowka=wskazowka)
    u = K.uk(st, t)
    p_b = rzad(st, t, "biurko", P.lalki + 0.015)
    u.put("biurko", J.biurko50(), BIURKO[0], STOPY, u.p(p_b), "mebel", w=BIURKO[1], anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.35))
    u.put("krzesło rekrutera", J.krzeslo_wb(1), REKR_X - 10, STOPY, P.lalki - 0.004, "mebel", h=KRZ_B, anchor=(0.5, 1.0),
          shadow=(3, 4, 6, 0.3))
    if krzeslo_studenta:
        u.put("krzesło studenta", J.krzeslo_wb(1), STUD_X + 10, STOPY, P.lalki - 0.004, "mebel", h=KRZ_B, anchor=(0.5, 1.0), sx=-1,
              shadow=(3, 4, 6, 0.3))
    if sprezyna > 0:  # sprężyna wyskakuje z siedziska
        st.put(J.sprezyna(), STUD_X, KRZ_B_Y + 6, P.lalki - 0.003, h=20 + 90 * back(sprezyna, 1.6), anchor=(0.5, 1.0), shadow=(2, 3, 3, 0.3))
    u.put("stos teczek", J.stos_teczek(), STOS[0], STOPY, P.lalki - 0.002, "mebel", h=STOS[1], anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.3))
    return p_b


def rekruter(st, t, przod=None, lean=0.0, lift=0.0):
    return K.lalka(st, t, "rekruter", "wb_rekruter", REKR_X, 300, y=K.y_siedzi("wb_rekruter", 300, KRZ_B_Y), siedzi=True, nogi=STOPY,
                   flip=1, wejscie=False, lean=lean, lift=lift, przod=przod if przod is not None else (lambda s_: w_zasiegu(s_, (TECZKA[0] - 30, BIURKO_Y - 8))),
                   tyl=lambda s_: w_zasiegu(s_, (s_["x"] + 50, BIURKO_Y - 4), "tyl"))


def teczka(st, t, p_b, otwarta):
    # kotwica na środku napisu HARVARD: otwarta teczka rozkłada kartki w prawo, a napis zostaje na miejscu
    K.uk(st, t).put("teczka", J.teczka50(otwarta), TECZKA[0], BIURKO_Y, K.uk(st, t).p(p_b) + 0.002, "rzecz", h=TECZKA[1],
                    anchor=(0.25 if otwarta else 110 / 230, 1.0), shadow=(2, 3, 3, 0.3))


def s_harvard(st, w, t, T):
    """ZWROT. Skok w czasie (1944 → 1950), zawieszka „Chicago, 1950”; przemiana chłopiec W1 → student W2 na skoku daty ·
    pokój rozmów: od 1. klatki drzwi z korytarza się otwierają i wchodzi nimi student w za dużym garniturze z grubym
    plikiem dokumentów, idzie do krzesła, drzwi zamykają się za nim; wentylator sufitowy kręci łopatami, zegar na ścianie,
    rekruter za lewym końcem biurka z zamkniętą teczką · »nineteen« student siada naprzeciw rekrutera · »applied« kładzie plik na biurku · »Harvard« CIĘCIE: rekruter otwiera teczkę i unosi brew."""
    t_19, t_ap, t_ha = (sl("harvard", s_) for s_ in ("nineteen", "applied", "harvard"))
    kam1 = (850, 400, 1.08)  # pierwszy plan: od rekrutera do drzwi na korytarz
    plany(st, t, "harvard", (None, *kam1), ("harvard", 600, 450, 1.9))
    p_b = biuro50(st, t, w, drzwi_k=ease(pr(t, 0.0, 0.25)) * (1 - ease(pr(t, 0.55, 0.3))))
    otwiera = t >= t_ha + 0.1
    teczka(st, t, p_b, otwiera)
    rek = rekruter(st, t, przod=(lambda s_: w_zasiegu(s_, (TECZKA[0] - 10, BIURKO_Y - 14 - 10 * _bump(t, t_ha + 0.1, 0.15)))))
    if otwiera:
        brwi(st, rek, t, ease(pr(t, t_ha + 0.35, 0.15)))
    siedzi = t >= t_19
    kladzie = ease(pr(t, t_ap, 0.35))
    dx_, dy_, _ = B50_DRZWI
    if not siedzi and t < 0.35:  # w drzwiach: rząd między korytarzem a skrzydłem, więc zamknięte skrzydło go zasłania
        stu = K.lalka(st, t, "Warren", "wb_warren2", lerp(dx_ + 15, dx_ - 25, pr(t, 0.0, 0.35)), 290, rzad=rzad(st, t, "drzwi biura", P.miasto + 0.012),
                      y=dy_, flip=-1, wejscie=False, hop=8, przod=40, tyl=10)
    elif not siedzi:  # krok z drzwi w pokój (to samo miejsce na ekranie co w drzwiach) i do krzesła; siada na »nineteen«
        x0, y0, h0 = _na_lalki_h(kam1, dx_ - 25, dy_, 290, P.miasto + 0.012)
        f = ease_out(pr(t, 0.35, 0.55))
        stu = K.lalka(st, t, "Warren", "wb_warren2", lerp(x0, STUD_X + 12, f), lerp(h0, 290, f), y=lerp(y0, STOPY, f), flip=-1,
                      wejscie=False, hop=8 * (f < 1), przod=40, tyl=10)
    else:
        stu = K.lalka(st, t, "Warren", "wb_warren2", STUD_X, 290, y=K.y_siedzi("wb_warren2", 290, KRZ_B_Y), siedzi=True, nogi=STOPY, flip=-1,
                      wejscie=False, lift=16 * (1 - ease(pr(t, t_19, 0.2))), lean=-8 * kladzie * (1 - ease(pr(t, t_ap + 0.5, 0.3))),
                      przod=lambda s_: (w_zasiegu(s_, (lerp(s_["x"] - 40, PLIK[0], kladzie), lerp(BIURKO_Y - 40, BIURKO_Y - 4, kladzie)))
                                        if t < t_ap + 0.5 else 30), tyl=10)
    if t < t_ap + 0.35:
        rzecz(st, t, "plik dokumentów", J.plik_dok(), stu, PLIK[1], chwyt=(0.5, 0.6), napis=True)
    else:
        K.uk(st, t).put("plik dokumentów", J.plik_dok(), PLIK[0], BIURKO_Y, K.uk(st, t).p(p_b) + 0.002, "rzecz", h=PLIK[1], anchor=(0.5, 1.0),
                        shadow=(2, 3, 3, 0.3))
    podpis(w, t, "Chicago, 1950", 300, 110, 0.05, t_ha - 0.6)
    koniec(st, w, t)


def s_odrzucony(st, w, t, T):
    """Ciąg „harvard” (to samo zbliżenie): rekruter nad otwartą teczką z uniesionymi brwiami — od 1. klatki unosi się
    z krzesła, zagląda do niej z bliska i siada · »interview« CIĘCIE: szeroko, student siedzi naprzeciw, plik na biurku, wentylator się
    kręci; student mówi z zapałem (gestykuluje, podskakuje na krześle), rekruter zerka na zegar (wychyla się ku niemu) · »ten minutes« CIĘCIE: wskazówka zegara przeskakuje
    o 10 minut, rekruter zamyka teczkę · »Rejected« z siedziska wyskakuje sprężyna i wystrzeliwuje studenta łukiem
    w prawo przez drzwi na korytarz (kamera szarpnięciem za nim); w locie pieczątka „REJECTED” na marynarce · gag po
    kwestii: ląduje na korytarzu na stosie teczek innych kandydatów, kartki fruwają."""
    t_in, t_te, t_re = (sl("odrzucony", s_) for s_ in ("interview", "ten", "rejected"))
    t_g = po_kw("odrzucony", 0.1)
    t_start, dl = t_re + 0.1, 0.55  # lot studenta: ląduje na stosie teczek w chwili gagu (ok. 3,8 s)
    plany(st, t, "odrzucony", (None, 600, 450, 1.9), ("interview", 740, 400, 1.25), ("ten", 780, 340, 1.4),
          ("rejected", lambda t_: lerp(780, STOS[0], ease(pr(t_, t_start - 0.05, dl + 0.05))), 400, 1.05),  # szarpnięcie za lecącym
          (t_start + dl + 0.35, STOS[0], 440, 1.35))
    przeskok = ease(pr(t, t_te, 0.12))
    lot_f = pr(t, t_start, dl)
    p_b = biuro50(st, t, w, drzwi_k=ease(pr(t, t_start + 0.05, 0.12)) * (1 - ease(pr(t, t_start + 0.6, 0.4))), wskazowka=10 * przeskok,
                  sprezyna=pr(t, t_re, 0.2))
    zamyka = t >= t_te + 0.3
    teczka(st, t, p_b, not zamyka)
    K.uk(st, t).put("plik dokumentów", J.plik_dok(), PLIK[0], BIURKO_Y, K.uk(st, t).p(p_b) + 0.002, "rzecz", h=PLIK[1], anchor=(0.5, 1.0),
                    shadow=(2, 3, 3, 0.3))
    zerka = _bump(t, t_in + 0.35, 0.45)
    czyta = ease(pr(t, 0.0, 0.17)) * (1 - ease(pr(t, 0.5, 0.18)))  # od 1. klatki unosi się z krzesła nad teczkę i siada
    rek = rekruter(st, t, lean=10 * min(1.0, 1.6 * zerka) + 7 * czyta + 6 * czyta * math.sin(t * 16),  # czyta: głowa wodzi po wierszach
                   lift=46 * czyta + 12 * _bump(t, 0.76, 0.08),  # siada z podskokiem na sprężynach krzesła
                   przod=lambda s_: w_zasiegu(s_, (TECZKA[0] + (12 if zamyka else -10), BIURKO_Y - 14 - 12 * _bump(t, t_te + 0.3, 0.12))))
    brwi(st, rek, t, 1 - ease(pr(t, 0.6, 0.25)))  # brwi uniesione z końca „harvard” opadają, kiedy się prostuje
    # student: siedzi do »Rejected«, potem leci łukiem przez drzwi na stos teczek
    rz_lot = rzad(st, t, "lot", P.lalki + 0.02)
    if t < t_start:  # od »interview« mówi z zapałem: obie ręce gestykulują, podskakuje na krześle; cichnie przed »ten«
        gada = ease(pr(t, t_in - 0.02, 0.08)) * (1 - ease(pr(t, t_te - 0.2, 0.2)))
        stu = K.lalka(st, t, "Warren", "wb_warren2", STUD_X, 290, y=K.y_siedzi("wb_warren2", 290, KRZ_B_Y), siedzi=True, nogi=STOPY, flip=-1,
                      wejscie=False, lift=30 * ease(pr(t, t_re, 0.15)) + 14 * gada * abs(math.sin(t * 7)),
                      przod=30 + gada * (60 + 55 * math.sin(t * 9)), tyl=10 + gada * (55 + 45 * math.sin(t * 8 + 1.3)))
    else:
        f = min(1.0, lot_f)
        cel_y = STOPY - STOS[1] + 14
        hx = lerp(STUD_X, STOS[0], f)
        hy = lerp(KRZ_B_Y - 30, cel_y, f) - 150 * math.sin(math.pi * f)
        obrot = 40 * math.sin(math.pi * f)  # odchyla się do tyłu w locie, ląduje prosto
        stu = K.lalka(st, t, "Warren", "wb_warren2", hx, 290, rzad=rz_lot, y=K.y_siedzi("wb_warren2", 290, hy), siedzi=True,
                      nogi=K.y_siedzi("wb_warren2", 290, hy) - 4, flip=-1, wejscie=False, lean=-obrot,
                      lift=10 * _bump(t, t_start + dl + 0.08, 0.1), przod=150 if f < 1 else 60, tyl=160 if f < 1 else 40)
    if stu and t >= t_start + 0.25:  # pieczątka „REJECTED” na marynarce
        ox, oy = stu["punkt"](150, 300)
        st.put(J.stempel("REJECTED"), ox, oy, stu["p"] + 0.002, h=30, anchor=(0.5, 0.5), rot=-10, shadow=None)
        blysk(st, ox, oy, stu["p"] + 0.003, t, t_start + 0.25, r=180, kolor=(1.0, 0.55, 0.5), dl=0.12)
    if t >= t_start + dl:
        papiery(st, t, t_start + dl, STOS[0], STOPY - STOS[1], P.lalki + 0.025, n=6, seed=7, rozrzut=220, czas=0.75, h=26, gora=(90, 200))  # opadają przed cięciem
    koniec(st, w, t)


# ---------------------------------------------------------------- akt I: Columbia 1950 (columbia, przyjety)

# Drzwi sali stoją na planie dekoracji (P.miasto + 0,016), lalki przed nimi (P.lalki): przy kamerze daleko od środka sceny
# paralaksa rozsuwa oba plany o ok. 100–290 px, więc miejsca lalek przy drzwiach liczymy z kamery ujęcia (_na_lalki).
P_DRZWI_COL = P.miasto + 0.016
KAM_UCHO = (1365, 428, 2.2)  # »learned«: ucho przy lewym skrzydle
KAM_OKIENKO = (1413, 441, 2.0)  # »Columbia« i początek „przyjety”: twarz przy okienku
KAM_SALA = (1960, 410, 1.1)  # „przyjety” »got in«: sala od drzwi do Grahama


def _na_lalki(kam, x, y, p_z=P_DRZWI_COL):
    """Punkt (x, y) planu p_z przeniesiony na plan lalek tak, że przy kamerze kam = (x, y, m) wypada w tym samym miejscu ekranu."""
    c = Cam(*kam, P.lalki)
    a0, ax, ay = c.screen(0, 0, P.lalki), c.screen(1, 0, P.lalki), c.screen(0, 1, P.lalki)
    sx, sy = c.screen(x, y, p_z)
    return (sx - a0[0]) / (ax[0] - a0[0]), (sy - a0[1]) / (ay[1] - a0[1])


def _na_lalki_h(kam, x, y, h, p_z):
    """Lalka o wysokości h stojąca w (x, y) na planie p_z → (x, y, h) na planie lalek, ten sam ślad na ekranie przy kamerze kam."""
    x1, y1 = _na_lalki(kam, x, y, p_z)
    return x1, y1, y1 - _na_lalki(kam, x, y - h, p_z)[1]


OKIENKO = (COL_DRZWI[0] - COL_DW + 90 * COL_DW / 180, COL_DRZWI[1] - COL_DRZWI[2] + 140 * COL_DRZWI[2] / 500)  # okienko lewego skrzydła
OCZY_W2 = (J.figura("wb_warren2").stopa - 123) * 290 / J.figura("wb_warren2").wys  # oczy studenta (h 290) nad linią stóp
UCHO_X = _na_lalki(KAM_UCHO, COL_DRZWI[0] - COL_DW, 420)[0] - 62  # x studenta pochylonego o 12°: ucho na lewym skrzydle
_OKO = _na_lalki(KAM_OKIENKO, *OKIENKO)
OKO_X, OKO_LIFT = _OKO[0] - 20, max(0.0, STOPY - OCZY_W2 - _OKO[1])  # na palcach: oczy na wysokości okienka
WEJSCIE_SALA = _na_lalki(KAM_SALA, COL_DRZWI[0], 600)[0]  # oś drzwi widziana z sali: stąd student wbiega
# Sala na planie lalek przy kamerach z sali (drzwi wypadają na ok. 1540..1810): ławki za drzwiami, Graham przy tablicy (~2300..3370)
LAWKI = (1980, 2250)  # ławki z pulpitami w sali (x środka; szerokość LAWKA_W), pierwsza ławka bliżej Grahama: 2250
LAWKA_W = 260
LAWKA_SIEDZ = 640  # siedzisko za pulpitem (ukryte za ławką)
STUDENCI = (("student 1", "wb_student1", 1920), ("student 2", "wb_student2", 2040), ("student 3", "wb_student3", 2190))
WOLNE_MIEJSCE = 2305  # wolne miejsce w pierwszej ławce (tu siada Warren w „przyjety”)
GRAHAM_X = 2470  # Graham przy lewym końcu tablicy


def sala(st, t, graham_flip=1.0, kreda_t=None, graham_przod=None, graham_lift=0.0, graham=True):
    """Ławki z trzema studentami (od 1. klatki, w sali za drzwiami) i Graham przy tablicy (graham=False: Grahama stawia
    ujęcie — akt II, „graham”, w którym idzie do katedry)."""
    u = K.uk(st, t)
    p_l = rzad(st, t, "ławki", P.lalki + 0.015)
    for n, x in enumerate(LAWKI):
        u.put(f"ławka {n + 1}", J.lawka_szkolna(), x, STOPY, u.p(p_l), "mebel", w=LAWKA_W, anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.3))
    for nazwa, key, x in STUDENCI:
        K.lalka(st, t, nazwa, key, x, 280, y=K.y_siedzi(key, 280, LAWKA_SIEDZ), siedzi=True, nogi=STOPY, flip=1, wejscie=False,
                przod=lambda s_: w_zasiegu(s_, (s_["x"] + 50, STOPY - 100)), tyl=10)
    if not graham:
        return None
    g = K.lalka(st, t, "Graham", "wb_graham", GRAHAM_X, 300, flip=graham_flip, wejscie=False, lift=graham_lift,
                przod=graham_przod if graham_przod is not None else (
                    (lambda s_: w_zasiegu(s_, (GRAHAM_X + 60 + 6 * math.sin(t * 9), 250 + 4 * (int(t / 0.4) % 2)))) if graham_flip > 0 else 20),
                tyl=10)
    if g and graham_flip > 0:
        rzecz(st, t, "kreda", Z0.prop("kulka"), g, 7, chwyt=(0.5, 0.5), tint=(0.96, 0.96, 0.92))
    return g


def student_columbia(st, t, x, rzad_=None, lean=0.0, lift=0.0, ksiazka=0.0, przod=20, flip=1, hop=0.0):
    """Student W2 na korytarzu Columbii z zaczytaną książką „BENJAMIN GRAHAM”: ksiazka 0 — w tylnej kieszeni (wystaje róg),
    0..0,4 — tylna dłoń sięga do kieszeni, od 0,4 — trzyma ją przy piersi okładką do widza (napis czytelny, 1.32)."""
    def kieszen(s_):
        return s_["punkt"](92 if flip > 0 else 208, 420)
    def tyl(s_):
        if ksiazka <= 0:
            return 10
        if ksiazka < 0.4:
            return w_zasiegu(s_, kieszen(s_), "tyl")
        return w_zasiegu(s_, (s_["x"] - 74 * flip, s_["yy"] - 150 - 30 * ease((ksiazka - 0.4) / 0.6)), "tyl")
    s = K.lalka(st, t, "Warren", "wb_warren2", x, 290, rzad=rzad_ or "lalki", flip=flip, wejscie=False, lean=lean, lift=lift, hop=hop,
                przod=przod, tyl=tyl)
    if s:
        if ksiazka < 0.4:
            kx, ky = kieszen(s)
            K.uk(st, t).put("książka", J.ksiazka_wb(), kx, ky, s["p"] - 0.0008, "rzecz", h=70, anchor=(0.5, 0.75), rot=-10 * flip,
                            shadow=None)
        else:
            rzecz(st, t, "książka", J.ksiazka_wb(), s, 70, chwyt=(0.5, 0.8), reka="tyl", napis=True)
    return s


def s_columbia(st, w, t, T):
    """ZWROT (nauczyciel). Skok (Chicago → Nowy Jork): korytarz Columbii, od 1. klatki student wchodzi w kadr z lewej
    (w Chicago wyleciał drzwiami w prawo) i idzie ku drzwiom wahadłowym sali; przez okienka drzwi widać, jak kreda stuka
    o tablicę · »learned«
    CIĘCIE: student pod drzwiami sali przykłada ucho do drzwi · »favorite author« z tylnej kieszeni wysuwa mu się zaczytana
    książka „B. GRAHAM” · »Benjamin Graham« CIĘCIE: w sali Graham przy tablicy odwraca się od tablicy do studentów
    w ławkach; zawieszka „Benjamin Graham” · »Columbia« CIĘCIE: na korytarzu student staje na palcach i zagląda przez
    okienko w drzwiach."""
    t_le, t_fa, t_be, t_co = (sl("columbia", s_) for s_ in ("learned", "favorite", "benjamin", "columbia"))
    w_sali = t_be <= t < t_co
    plany(st, t, "columbia", (None, 900, 430, 1.35), ("learned", *KAM_UCHO), ("benjamin", 1990, 400, 1.05), ("columbia", *KAM_OKIENKO))
    columbia_sc(st, t, w, za="korytarz" if w_sali else "sala")
    sala(st, t, graham_flip=-1 if t >= t_be + 0.1 else 1, graham_lift=4 * _bump(t, t_be + 0.1, 0.1))
    dlon_drzwi = _na_lalki(KAM_UCHO, COL_DRZWI[0] - COL_DW + 24, 470)  # przednia dłoń oparta o skrzydło
    if t < t_le:  # od 1. klatki wchodzi zza lewej krawędzi kadru i idzie korytarzem ku drzwiom sali
        x = lerp(440, 980, ease_out(pr(t, 0.0, t_le + 0.3)))  # w pierwszej klatce już do połowy w kadrze
        student_columbia(st, t, x, hop=8)
    elif t < t_be:
        student_columbia(st, t, UCHO_X, lean=12, ksiazka=pr(t, t_fa - 0.1, 0.45), przod=lambda s_: w_zasiegu(s_, dlon_drzwi))
    elif t < t_co:  # kamera w sali: student czeka na korytarzu za zamkniętymi drzwiami, poza kadrem sali
        student_columbia(st, t, UCHO_X - 80, ksiazka=1.0)
    else:
        dlon_okienko = _na_lalki(KAM_OKIENKO, OKIENKO[0] - 30, OKIENKO[1] + 60)  # dłoń na skrzydle pod okienkiem
        student_columbia(st, t, OKO_X, lift=OKO_LIFT * ease(pr(t, t_co, 0.2)), ksiazka=1.0, przod=lambda s_: w_zasiegu(s_, dlon_okienko))
    if w_sali:
        podpis(w, t, "Benjamin Graham", GRAHAM_X, 120, t_be + 0.1, t_co - t_be - 0.2)
    koniec(st, w, t)


def s_przyjety(st, w, t, T):
    """Ciąg „columbia”: student na palcach przy okienku drzwi, przez okienko kreda stuka o tablicę · od 1. klatki pcha
    skrzydło, drzwi wahadłowe się rozchylają · »got in« CIĘCIE: student wpada do sali, biegnie do pierwszej ławki i siada na wolnym miejscu; skrzydła
    wahają się i stają · gag po kwestii: Graham odwraca się do sali z pytaniem — zawieszka „?” dopiero zjeżdża, a student
    już podrywa rękę w górę."""
    t_go = sl("przyjety", "got")
    t_g = po_kw("przyjety", 0.2)
    w_sali = t >= t_go
    plany(st, t, "przyjety", (None, *KAM_OKIENKO), ("got", *KAM_SALA), (t_g - 0.1, 2200, 430, 1.35))
    if t < t_go:  # od 1. klatki student pcha skrzydło: drzwi otwierają się do cięcia
        wahanie = ease(pr(t, 0.1, 0.7))
    else:  # otwarte na cięciu, potem wahają się i stają
        f = t - t_go
        wahanie = math.exp(-2.6 * f) * abs(math.cos(f * 7.5))
    columbia_sc(st, t, w, drzwi_k=wahanie, za="korytarz" if w_sali else "sala")
    pyta = t >= t_g
    g = sala(st, t, graham_flip=-1, graham_przod=(lambda s_: w_zasiegu(s_, (s_["x"] - 50, s_["yy"] + 30))) if pyta else None)
    if not w_sali:  # dłoń jedzie razem ze skrzydłem (lewe skrzydło zwęża się ku zawiasowi po lewej, jak w columbia_sc)
        zawias = COL_DRZWI[0] - COL_DW
        sk = max(0.05, 1 - 0.9 * ease(wahanie))
        dlon_okienko = _na_lalki(KAM_OKIENKO, zawias + (OKIENKO[0] - 30 - zawias) * sk, OKIENKO[1] + 60)
        student_columbia(st, t, OKO_X, lift=OKO_LIFT, lean=10 * ease(wahanie), ksiazka=1.0, przod=lambda s_: w_zasiegu(s_, dlon_okienko))
    else:
        t_bieg, dl_bieg = t_go + 0.05, 0.55
        biegnie = ease(pr(t, t_bieg, dl_bieg))
        if biegnie < 1:  # biegnie przejściem przed ławkami
            student_columbia(st, t, lerp(WEJSCIE_SALA, WOLNE_MIEJSCE, biegnie), rzad_=rzad(st, t, "przejście", P.lalki + 0.02), ksiazka=1.0,
                             hop=10, lean=8)
        else:  # przeskakuje do ławki i siada (ten sam wzrost co na korytarzu), książka dalej w tylnej dłoni (1.28)
            reka = ease(pr(t, t_g + 0.12, 0.12))
            s = K.lalka(st, t, "Warren", "wb_warren2", WOLNE_MIEJSCE, 290, y=K.y_siedzi("wb_warren2", 290, LAWKA_SIEDZ), siedzi=True, nogi=STOPY,
                        flip=1, wejscie=False, lift=30 * (1 - ease(pr(t, t_bieg + dl_bieg, 0.22))) + 8 * _bump(t, t_g + 0.14, 0.1),
                        przod=lambda s_: w_zasiegu(s_, (lerp(s_["x"] + 40, s_["x"] + 16, reka),  # dłoń z kolan prosto w górę
                                                        lerp(STOPY - 100, s_["bark_przod"][1] - 100, reka))),
                        tyl=lambda s_: w_zasiegu(s_, (s_["x"] - 40, s_["yy"] - 180), "tyl"))
            rzecz(st, t, "książka", J.ksiazka_wb(), s, 70, chwyt=(0.5, 0.8), reka="tyl", napis=True)
    if pyta and g:
        podpis(w, t, "?", GRAHAM_X, 340, t_g, 2.0)  # nad Grahamem, który pyta
    koniec(st, w, t)


# ================================================================ AKT II: Uczeń Grahama (1950–1964)

def _plan_na_plan(cam, x, y, p_z, p_na):
    """Punkt (x, y) planu p_z przeniesiony na plan p_na tak, że przy kamerze cam wypada w tym samym miejscu ekranu."""
    a0, ax, ay = cam.screen(0, 0, p_na), cam.screen(1, 0, p_na), cam.screen(0, 1, p_na)
    sx, sy = cam.screen(x, y, p_z)
    return (sx - a0[0]) / (ax[0] - a0[0]), (sy - a0[1]) / (ay[1] - a0[1])


def _z_lalek(kam, x, y, p_na):
    """Punkt planu lalek przy kamerze kam = (x, y, m) → ten sam ślad na ekranie na planie p_na (np. na tablicy)."""
    return _plan_na_plan(Cam(*kam, P.lalki), x, y, P.lalki, p_na)


def _skala(cam, p_z, p_na):
    """Ile razy rzecz na planie p_z jest większa na ekranie niż ta sama liczba pikseli na planie p_na."""
    return (cam.screen(1, 0, p_z)[0] - cam.screen(0, 0, p_z)[0]) / (cam.screen(1, 0, p_na)[0] - cam.screen(0, 0, p_na)[0])


def na_lalki_teraz(st, x, y, p_z):
    """Punkt planu p_z (tablica, ściana) na planie lalek przy kamerze tej klatki (z dryfem kamery)."""
    return _plan_na_plan(st.cam, x, y, p_z, P.lalki)


# ---------------------------------------------------------------- akt II: sala Columbii, 1951 (graham)
# Graham przechodzi z miejsca, w którym skończył „przyjety”, na katedrę pod prawą częścią tablicy (tej części sali akt I nie
# pokazał), bo dolny brzeg tablicy jest dla lalki stojącej na podłodze za wysoko (zasięg ręki 93 px, brzeg tablicy y 360).
# Rzeczy na tablicy (banknot, „=”, monety na półce, most) stoją na planie tablicy; ich miejsca liczy się z kamery planu,
# w którym dłoń ich dotyka (_z_lalek), tak jak drzwi Columbii w akcie I (_na_lalki).

KATEDRA = (2720, 820, 100)  # katedra: lewa krawędź, szerokość, wysokość (plan lalek, tuż za lalkami)
KAT_Y = STOPY - KATEDRA[2] + 6  # linia stóp na blacie katedry
GX1, GX2, GXB = 2780, 2845, 2745  # Graham na katedrze: przy banknocie, przy monetach i „=”, cofnięty (odsłania „$1 = 40¢”)
KAM_G1 = (2700, 385, 1.3)  # koniec jazdy za Grahamem: Graham na katedrze, z lewej Warren w ławce, z prawej most kredą
KAM_G2 = (2850, 390, 1.9)  # »dollar«: dolny pas tablicy, Graham od pasa
KAM_G3 = (3200, 230, 1.5)  # »margin of safety«: most na tablicy, Graham z lewej
P_TABL = P.miasto + 0.006  # rzeczy na tablicy i na jej półce (przed tablicą, za lalkami)
BILL = _z_lalek(KAM_G2, GX1 + 52, 322, P_TABL)  # środek przypiętego banknotu „$1” (w lalkach 2780..2884)
EQ = _z_lalek(KAM_G2, GX2 + 61, 330, P_TABL)  # środek znaku „=” kredą, w odstępie między banknotem a monetami
MONETY = _z_lalek(KAM_G2, GX2 + 88, 351, P_TABL)  # dół stosiku 40 centów na półce tablicy
KREDA_POL = _z_lalek(KAM_G2, GX2 - 20, 351, P_TABL)  # kreda odłożona na półkę pod banknotem
STUK = _z_lalek(KAM_G1, GX1 + 55, 318, P_TABL)  # »idea«: tu stuka kredą (zostają kropki)
H_BILL_L = 44  # banknot w dłoni (plan lalek); na tablicy ta sama wielkość na ekranie przy KAM_G2
H_BILL = H_BILL_L * _skala(Cam(*KAM_G2, P.lalki), P.lalki, P_TABL)
H_MON_L = 30
H_MON = H_MON_L * _skala(Cam(*KAM_G2, P.lalki), P.lalki, P_TABL)
_STOPA = _z_lalek(KAM_G2, 2995, 330, P_TABL)  # podstawa lewego filara mostu (na prawo od monet)
MOST_W = 560  # szerokość mostu na tablicy (plan tablicy); arkusz 940 × 430
MOST_X0 = _STOPA[0] - (J.MOST_FILARY[0][0] + 30) * MOST_W / 940  # lewa krawędź arkusza mostu
MOST_Y = 342  # dół mostu (nad półką tablicy)
MOST_POMOST_Y = MOST_Y - (430 - J.MOST_POMOST[0]) * MOST_W / 940  # górna krawędź pomostu: po niej jedzie ciężarówka


def katedra(st, t):
    x0, w_, h_ = KATEDRA
    K.uk(st, t).put("katedra", J.katedra(), x0 + w_ / 2, STOPY, P.lalki - 0.006, "mebel", w=w_, h=h_, anchor=(0.5, 1.0),
                    shadow=(3, 4, 6, 0.3))


def most_na_tablicy(st, t, ozyl=0.0):
    """Most kredą na prawej części tablicy (od zawsze — akt I tej części tablicy nie pokazał); ozyl 0..1 — ożywa:
    błysk, wypełnia się kamieniem i lekko odstaje od tablicy (cień)."""
    k = 1.0 + 0.04 * math.sin(math.pi * min(1.0, ozyl * 2.5)) if 0 < ozyl < 0.4 else 1.0
    if ozyl < 1:
        st.put(J.most_kreda(False), MOST_X0 + MOST_W / 2, MOST_Y, P_TABL, w=MOST_W * k, anchor=(0.5, 1.0), shadow=None, alpha=1 - ozyl)
    if ozyl > 0:
        st.put(J.most_kreda(True), MOST_X0 + MOST_W / 2, MOST_Y, P_TABL + 0.001, w=MOST_W * k, anchor=(0.5, 1.0),
               shadow=(4, 6, 8, 0.4 * ozyl), alpha=ozyl)


def s_graham(st, w, t, T):
    """AKT II · Uczeń Grahama. Ciąg „przyjety”: w sali student w pierwszej ławce z ręką w górze, Graham pyta salę (zawieszka
    „?” odjeżdża) · od 1. klatki student opuszcza rękę, a Graham odwraca się do tablicy i idzie na katedrę pod jej prawą
    częścią (kamera jedzie za nim; tam od zawsze wisi most narysowany kredą) · »idea« stuka kredą w tablicę (trzy kropki,
    pył) · odwraca się do sali z kredą w górze, potem odkłada kredę na półkę i wyjmuje z kieszeni banknot · »dollar«
    CIĘCIE: przypina do tablicy banknot „$1” (czerwona pinezka) · »forty cents« przesuwa się w prawo i kładzie na półce
    stosik czterdziestu centów, bierze kredę z półki i rysuje „=” między banknotem a monetami · »leave« cofa się w lewo
    (odsłania „$1 = 40¢”), pokazuje równanie dłonią i wskazuje kredą most · »margin of safety« CIĘCIE: most na tablicy
    ożywa (błysk, wypełnia się kamieniem), z lewej wjeżdża na niego malutka ciężarówka · gag po kwestii: ciężarówka staje
    na środku, trąbi („HONK!”) i podskakuje — most nawet nie drgnie."""
    t_id, t_do, t_fo, t_le, t_ma = (sl("graham", s_) for s_ in ("idea", "dollar", "forty", "leave", "margin"))
    t_g = po_kw("graham", 0.25)
    t_cofa = t_fo + 1.0  # po „=” cofa się w lewo
    plany(st, t, "graham", (None, lambda t_: lerp(2200, KAM_G1[0], ease(pr(t_, 0.1, 0.8))),
                            lambda t_: lerp(430, KAM_G1[1], ease(pr(t_, 0.1, 0.8))), lambda t_: lerp(1.35, KAM_G1[2], ease(pr(t_, 0.1, 0.8)))),
          ("dollar", *KAM_G2), ("margin", *KAM_G3))
    columbia_sc(st, t, w, za="korytarz")
    sala(st, t, graham=False)
    katedra(st, t)
    u = K.uk(st, t)
    # student z pierwszej ławki (koniec gagu „przyjety”): ręka z góry opada na pulpit, książka w tylnej dłoni
    opada = ease(pr(t, 0.0, 0.3))
    s = K.lalka(st, t, "Warren", "wb_warren2", WOLNE_MIEJSCE, 290, y=K.y_siedzi("wb_warren2", 290, LAWKA_SIEDZ), siedzi=True, nogi=STOPY,
                flip=1, wejscie=False,
                przod=lambda s_: w_zasiegu(s_, (lerp(s_["x"] + 16, s_["x"] + 40, opada), lerp(s_["bark_przod"][1] - 100, STOPY - 100, opada))),
                tyl=lambda s_: w_zasiegu(s_, (s_["x"] - 40, s_["yy"] - 180), "tyl"))
    rzecz(st, t, "książka", J.ksiazka_wb(), s, 70, chwyt=(0.5, 0.8), reka="tyl", napis=True)
    # Graham: obrót do tablicy, przejście, wejście na katedrę
    if t < 0.12:
        gx, gy, flip, hop = GRAHAM_X, STOPY, -1, 0.0
    elif t < 0.6:
        gx, gy, flip, hop = lerp(GRAHAM_X, KATEDRA[0] + 10, ease(pr(t, 0.12, 0.48))), STOPY, 1, 9.0
    elif t < 0.75:
        f = ease(pr(t, 0.6, 0.15))
        gx, gy, flip, hop = lerp(KATEDRA[0] + 10, GX1, f), lerp(STOPY, KAT_Y, f) - 24 * math.sin(math.pi * f), 1, 0.0
    elif t < t_do + 0.4:
        gx, gy, flip, hop = GX1, KAT_Y, (-1 if 1.25 <= t < 2.0 else 1), 0.0
    elif t < t_le:  # krok w prawo do monet i „=”
        gx, gy, flip, hop = lerp(GX1, GX2, ease(pr(t, t_do + 0.4, 0.3))), KAT_Y, 1, 5.0 * (pr(t, t_do + 0.4, 0.3) < 1)
    else:  # cofa się w lewo, przodem do tablicy: odsłania „$1 = 40¢”
        gx, gy, flip, hop = lerp(GX2, GXB, ease(pr(t, t_cofa, 0.4))), KAT_Y, 1, 4.0 * (pr(t, t_cofa, 0.4) < 1)
    # chwile czynności dłonią
    t_odklada, t_kieszen, t_pin = 2.05, 2.35, t_do + 0.15
    t_mon0, t_mon1 = t_fo - 0.25, t_fo + 0.1  # z kieszeni na półkę
    t_bierze = t_fo + 0.35  # kreda z półki
    t_eq0, t_eq1 = t_fo + 0.6, t_fo + 0.9  # dwie kreski „=”
    t_wskaz = t_ma - 0.4  # wskazuje kredą most
    kreda_w_dloni = t < t_odklada + 0.12 or t >= t_bierze
    pkt = lambda xy: na_lalki_teraz(st, *xy, P_TABL)

    def przod(s_):
        x, y = s_["x"], s_["yy"]
        if t < 0.75:
            return 20
        if t < 1.25:  # trzy stuknięcia kredą
            sx_, sy_ = pkt(STUK)
            return w_zasiegu(s_, (sx_ + 12 * (int((t - 0.8) / 0.16) % 3), sy_ - 8 * _bump(t, 0.88, 0.06)))
        if t < 2.0:  # do sali: kreda w górze
            return w_zasiegu(s_, (x - 40, y - 260))
        if t < t_odklada + 0.15:  # odkłada kredę na półkę
            return w_zasiegu(s_, pkt(KREDA_POL))
        if t < t_kieszen + 0.2:  # do wewnętrznej kieszeni marynarki
            return w_zasiegu(s_, s_["punkt"](140, 330))
        if t < t_do:  # z banknotem ku tablicy
            return w_zasiegu(s_, (x + 40, y - 230))
        if t < t_pin + 0.2:  # przyciska banknot do tablicy
            bx, by = pkt(BILL)
            return w_zasiegu(s_, (bx, by + 8 - 4 * _bump(t, t_pin, 0.08)))
        if t < t_mon0 + 0.1:  # do kieszeni kamizelki po monety
            return w_zasiegu(s_, s_["punkt"](150, 380))
        if t < t_mon1 + 0.1:  # kładzie monety na półce
            mx, my = pkt(MONETY)
            return w_zasiegu(s_, (mx, lerp(y - 220, my - 10, ease(pr(t, t_mon0 + 0.1, t_mon1 - t_mon0 - 0.1)))))
        if t < t_bierze + 0.1:  # bierze kredę z półki
            return w_zasiegu(s_, pkt(KREDA_POL))
        if t < t_eq1 + 0.1:  # rysuje „=”: dwie kreski od lewej do prawej
            ex, ey = pkt(EQ)
            dy_ = -7 if t < (t_eq0 + t_eq1) / 2 else 7
            f = pr(t, t_eq0 if dy_ < 0 else (t_eq0 + t_eq1) / 2, (t_eq1 - t_eq0) / 2)
            return w_zasiegu(s_, (ex - 14 + 28 * f, ey + dy_))
        if t < t_wskaz:  # otwarta dłoń z kredą pokazuje równanie
            ex, ey = pkt(EQ)
            return w_zasiegu(s_, (ex, ey + 40))
        return w_zasiegu(s_, (x + 300, y - 245))  # kredą jak wskaźnikiem w stronę mostu (poziomo, pod banknotem)

    g = K.lalka(st, t, "Graham", "wb_graham", gx, 300, y=gy, flip=flip, wejscie=False, hop=hop, lean=6 * (0.8 <= t < 1.25) - 5 * ease(pr(t, t_cofa, 0.3)),
                lift=8 * _bump(t, 0.68, 0.07), przod=przod, tyl=10)
    if g and kreda_w_dloni:
        rzecz(st, t, "kreda", J.kreda_patyk(), g, 9, chwyt=(0.3, 0.5), rot=-30)
    # rzeczy na tablicy
    if t >= 0.82:  # kropki po stuknięciach
        for j in range(min(3, 1 + int((t - 0.82) / 0.16))):
            st.put(Z0.prop("kulka"), STUK[0] + 10 * j, STUK[1] + 4 * (j % 2), P_TABL, h=6, anchor=(0.5, 0.5), tint=(0.95, 0.95, 0.9), shadow=None)
        for j, t0 in enumerate((0.88, 1.04, 1.2)):
            blysk(st, STUK[0] + 10 * j, STUK[1], P_TABL + 0.001, t, t0, r=60, kolor=(1.0, 1.0, 0.95), dl=0.1)
    if t_odklada + 0.12 <= t < t_bierze:
        st.put(J.kreda_patyk(), KREDA_POL[0], KREDA_POL[1], P_TABL, h=9 / _skala(st.cam, P_TABL, P.lalki) * 1.0, anchor=(0.5, 1.0), shadow=(1, 2, 2, 0.3))
    if g and t_kieszen + 0.1 <= t < t_do:  # banknot w dłoni (przed tablicą)
        rzecz(st, t, "banknot", J.banknot(0, "1"), g, H_BILL_L, chwyt=(0.5, 0.75), napis=True)
    if t >= t_do:  # banknot na tablicy; pinezka od chwili przypięcia
        st.put(J.banknot(0, "1"), BILL[0], BILL[1], P_TABL, h=H_BILL, anchor=(0.5, 0.5), rot=-3, shadow=(2, 3, 3, 0.3))
        if t >= t_pin:
            st.put(Z0.prop("kulka"), BILL[0], BILL[1] - H_BILL * 0.38, P_TABL + 0.001, h=8 * (1 + 0.5 * _bump(t, t_pin, 0.08)), anchor=(0.5, 0.5),
                   tint=(0.85, 0.15, 0.12), shadow=(1, 2, 2, 0.4))
    if g and t_mon0 + 0.05 <= t < t_mon1:  # 40 centów w dłoni
        rzecz(st, t, "40 centów", J.monety_stos(4), g, H_MON_L, chwyt=(0.5, 0.5))
    if t >= t_mon1:  # stosik na półce
        st.put(J.monety_stos(4), MONETY[0], MONETY[1] - 2 * _bump(t, t_mon1 + 0.05, 0.05), P_TABL, h=H_MON, anchor=(0.5, 1.0), shadow=(1, 2, 2, 0.35))
    for n_, (a, b) in enumerate(((t_eq0, (t_eq0 + t_eq1) / 2), ((t_eq0 + t_eq1) / 2, t_eq1))):  # „=” kredą, kreska po kresce
        f = pr(t, a, b - a)
        if f > 0:
            y_ = EQ[1] + (-7 if n_ == 0 else 7) * 0.62
            st.line([(EQ[0] - 9, y_), (EQ[0] - 9 + 18 * f, y_)], P_TABL + 0.001, width=3.2, color=J.KREDA, alpha=0.95)
    # most: od zawsze na tablicy; po stuknięciu w podstawę ożywa na cięciu »margin«
    most_na_tablicy(st, t, ozyl=ease(pr(t, t_ma, 0.35)))
    if t >= t_ma:
        blysk(st, MOST_X0 + MOST_W / 2, MOST_Y - 120, P_TABL + 0.002, t, t_ma, r=520, kolor=(1.0, 1.0, 0.9), dl=0.18)
        t_wj, t_stop = t_ma + 0.25, t_g - 0.05
        f = ease_out(pr(t, t_wj, t_stop - t_wj))
        cx = lerp(MOST_X0 - 10, MOST_X0 + MOST_W * 0.5, f)
        skok = 10 * (_bump(t, t_g + 0.35, 0.1) + _bump(t, t_g + 0.6, 0.1))
        st.put(J.ciezarowka_kreda(), cx, MOST_POMOST_Y - skok, P_TABL + 0.003, h=26, anchor=(0.5, 1.0), shadow=(2, 3, 3, 0.4),
               rot=2 * math.sin(t * 30) * (f < 1))
        if t >= t_g:  # „HONK!” nad ciężarówką (zawieszka na planie rekwizytów nad punktem tablicy)
            hx, hy = _plan_na_plan(st.cam, cx, MOST_POMOST_Y - 60, P_TABL, P.rekwizyty + 0.02)
            podpis(w, t, "HONK!", hx, hy - 60, t_g, 0.9)
    if t < 0.8:  # „?” z końca „przyjety” odjeżdża w górę
        podpis(w, t, "?", GRAHAM_X, 340, -1.0, 1.0)
    koniec(st, w, t)


# ---------------------------------------------------------------- akt II: siedziba GEICO w Waszyngtonie, zimowa sobota 1951
# Fasada stoi tuż za lalkami (scena.P_GEICO), więc drzwi są w skali lalek; klamkę i miejsce uderzeń na skrzydle (plan skrzydła
# w otworze) przelicza się na plan lalek kamerą tej klatki (na_lalki_teraz). Kto wchodzi do środka, przechodzi w otworze
# na rząd za fasadą (P_GEICO_IN) w tym samym miejscu ekranu i znika za ścianą; skrzydło zamyka się za nim.

ZIMA = (0.9, 0.94, 1.05)  # chłodne światło zimowej soboty
GEICO_STUD_X = 760  # student przed drzwiami GEICO (zwrócony w prawo): przednia dłoń sięga klamki także przy odchyleniu (zasięg 97 px)
STUD_H = 290
KAM_CHODNIK = (700, 545, 1.6)  # „geico_drzwi” do »1951«: zamknięte drzwi i chodnik (szyld nad kadrem); kamera jedzie za gazetą
KAM_ULICA = (640, 360, 1.0)  # »1951«: pusta ulica w głąb z lewej, fasada z szyldem z prawej
KAM_TOR = (330, 360, 1.3)  # »train«: dachy w głębi, tor na nitce (plan ostrości kamienic), z lewej wchodzi student
KAM_SZYLD = (720, 400, 1.45)  # »insurance company«: student pod szyldem przed drzwiami
KAM_KLAMKA = (790, 480, 2.1)  # „zamkniete”: twarz studenta i klamka (szyld cały nad kadrem)
KAM_DRZWI = (760, 400, 1.25)  # „wozny” do »janitor«: student przed drzwiami, nad nimi szyld
KAM_SZPARA = (790, 470, 1.6)  # »janitor«: szpara w drzwiach — woźny mruży oczy, miotła stoi na progu; szyld cały u góry kadru
UDERZENIE = (840, 520)  # tu pięść wali w skrzydło (plan skrzydła): prosto przed barkiem, pod kartką „CLOSED”
WOZNY_X = 818  # woźny za uchylonym skrzydłem: twarz w szparze (zwrócony w lewo)


def _nos(x, h=STUD_H, key="wb_warren2"):
    """Czubek nosa lalki stojącej prosto, zwróconej w prawo (tu zjeżdża kartka „CLOSED”)."""
    f = J.figura(key)
    sc = h / f.wys
    return x + (186 - 150) * f.s["szer"] * sc, STOPY - (f.stopa - 140) * sc


KARTKA_H = 48
# kartka „CLOSED” wisi tuż przed czubkiem nosa: lewy górny róg przy nosie, oczy studenta nad kartką (widać, jak na nią
# patrzy i mruga), a woźny w szparze drzwi patrzy znad niej; punkt zawieszenia = środek górnej krawędzi
KARTKA = (_nos(GEICO_STUD_X)[0] + KARTKA_H * 220 / 110 / 2 + 2, _nos(GEICO_STUD_X)[1] - 2)


def kartka_closed(st, t, k=1.0, rot0=0.0):
    J.hang(st, J.kartka_closed(), KARTKA[0], KARTKA[1], P.lalki + 0.02, k, t, 1141, drop=360, h=KARTKA_H, sway=0.4, rot0=rot0,
           shadow=(3, 4, 5, 0.35))


def gazeta_wiatr(st, t, t0, dl, x0, x1, y, p=None, h=54, seed=4, lot=0.0):
    """Gazeta niesiona wiatrem: w chwili t0 jest w x0, w dl s dociera do x1, koziołkując i podskakując po chodniku
    (lot > 0 — podmuch podrywa ją na wysokość piersi i fruwa)."""
    f = (t - t0) / dl
    if not 0 <= f <= 1:
        return
    p = P.lalki + 0.012 if p is None else p
    hop = abs(math.sin(f * math.pi * 4)) * 24 + lot * 30 * math.sin(f * 9)
    st.put(J.gazeta_1951(), lerp(x0, x1, f), y - hop, p, h=h, anchor=(0.5, 0.5), rot=-640 * f,  # własna gazeta filmu (11.12), nie z B&C
           sx=0.6 + 0.4 * math.cos(t * 7), shadow=(3, 4, 4, 0.3))  # w 1. klatce rozłożona (sx 1), potem się przewraca


def mruzy(st, szk, k=1.0):
    """Zmrużone oczy: powieki (plamki w barwie skóry) zasłaniają górną część oczu."""
    if szk is None or k <= 0:
        return
    for u_, v_ in ((137, 124), (171, 122)):
        x, y = szk["punkt"](u_, v_ - 4 * k)
        st.put(Z0.prop("kulka"), x, y, szk["p"], h=15 * szk["sc"] * 1.6, sy=0.8, anchor=(0.5, 0.5), tint=SKORA, shadow=None, z=0.02)


def student_geico(st, t, x, rz="lalki", y=STOPY, h=STUD_H, lean=0.0, hop=0.0, lift=0.0, przod=10, tyl=6, krok=0.0):
    """Student W2 przed GEICO (zwrócony w prawo); krok > 0 — idzie: ręce wahają się w rytm kroku."""
    mach = 14 * krok * math.sin(t * 9)
    return K.lalka(st, t, "Warren", "wb_warren2", x, h, rzad=rz, y=y, flip=1, wejscie=False, lean=lean, hop=hop, lift=lift,
                   przod=przod if not isinstance(przod, (int, float)) else przod + mach, tyl=tyl if not isinstance(tyl, (int, float)) else tyl - mach)


def s_geico_drzwi(st, w, t, T):
    """ZWROT (zamknięte drzwi). Skok (sala Columbii → Waszyngton, zimowa sobota 1951): od 1. klatki kamera jedzie za gazetą,
    którą wiatr niesie po zaśnieżonym chodniku pod zamkniętymi drzwiami, pada śnieg · »1951« CIĘCIE: pusta ulica — z lewej w głąb kamienice ze
    śniegiem na dachach i kopuła Kapitolu, z prawej kamienna fasada z szyldem „GEICO” (sama nazwa); zawieszka
    „Washington, 1951”; gazeta przelatuje przez kadr · »train« CIĘCIE: nad dachami po torze na nitce wjeżdża z lewej malutki
    pociąg z pióropuszem pary, z lewej wchodzi student (przyjechał pociągiem) · »insurance company« CIĘCIE: student dochodzi
    pod szyld, staje przed zamkniętymi drzwiami i zadziera głowę na szyld."""
    t_19, t_tr, t_in = (sl("geico_drzwi", s_) for s_ in ("1951", "train", "insurance"))
    plany(st, t, "geico_drzwi", (None, lambda t_: KAM_CHODNIK[0] - 120 + 130 * t_, *KAM_CHODNIK[1:]), ("1951", *KAM_ULICA),
          ("train", *KAM_TOR, P.miasto), ("insurance", *KAM_SZYLD))
    px = -330 + 470 * (t - t_tr)  # na cięciu »train« parowóz wjeżdża zza lewej krawędzi
    geico_sc(st, t, w, pociag_x=px if t >= t_tr - 0.05 and px < 1500 else None)
    gazeta_wiatr(st, t, -0.6, 4.0, 120, 1500, 652)
    podpis(w, t, "Washington, 1951", 560, 40, t_19, t_in - t_19 + 0.6)  # nad fasadą: kopuła Kapitolu zostaje odsłonięta
    if t >= t_tr:  # od »train« wchodzi z lewej, na »insurance« dochodzi pod szyld i staje przed drzwiami
        idzie = pr(t, t_tr, 2.65)
        x = lerp(-200, GEICO_STUD_X, 1 - (1 - idzie) ** 1.35)
        patrzy = ease(pr(t, t_tr + 2.75, 0.3)) * (1 - ease(pr(t, T - 0.9, 0.35)))  # zadziera głowę na szyld
        student_geico(st, t, x, hop=7 * (idzie < 1), krok=1.0 if idzie < 1 else 0.0, lean=-8 * patrzy)
    koniec(st, w, t, extra=ZIMA)


def s_zamkniete(st, w, t, T):
    """Ciąg „geico_drzwi”: student przed zamkniętymi drzwiami pod szyldem, pada śnieg, zawieszka z datą odjeżdża · od 1. klatki
    podmuch niesie gazetę na wysokości piersi, student sięga klamki · »door« szarpie klamkę raz za razem, odchylając się
    (kamera drga) — drzwi ani drgną · »locked« puszcza klamkę · gag po kwestii: na sznurku zjeżdża mu przed nos kartka
    „CLOSED”; student powoli mruga."""
    t_do, t_lo = sl("zamkniete", "door"), sl("zamkniete", "locked")
    t_g = po_kw("zamkniete", 0.25)
    szarpy = [t_do + 0.2 * n for n in range(4)]
    drga = sum(_bump(t, s_ + 0.05, 0.07) for s_ in szarpy)
    plany(st, t, "zamkniete", (None, lambda t_: KAM_KLAMKA[0] + 6 * drga * math.sin(t_ * 70), KAM_KLAMKA[1], KAM_KLAMKA[2]))
    geico_sc(st, t, w)
    gazeta_wiatr(st, t, -0.5, 2.4, 300, 1300, 560, lot=1.0)
    podpis(w, t, "Washington, 1951", 560, 40, -0.9, 0.9)
    kx, ky = na_lalki_teraz(st, *geico_klamka(), P_GEICO_SKRZ)
    szarp = sum(_bump(t, s_ + 0.05, 0.08) for s_ in szarpy)
    puszcza = ease(pr(t, t_lo + 0.15, 0.3))
    siega = ease(pr(t, 0.0, t_do - 0.05))

    def przod(s_):
        if puszcza >= 1:
            return 10
        x0_, y0_ = s_["x"] + 24, s_["yy"] - 110  # dłoń przy biodrze
        if t < t_do - 0.05:  # sięga klamki od 1. klatki
            return w_zasiegu(s_, (lerp(x0_, kx, siega), lerp(y0_, ky, siega)))
        return w_zasiegu(s_, (lerp(kx, x0_, puszcza), lerp(ky, y0_, puszcza)))
    s = student_geico(st, t, GEICO_STUD_X, lean=-4.5 * szarp, przod=przod)
    if s and t_do - 0.05 <= t < t_lo + 0.15:  # dłoń na klamce (skrzydło ani drgnie)
        K.uk(st, t).kontakt((*s["przod"]["dlon"], s["p"]), (*geico_klamka(), P_GEICO_SKRZ), "Warren: dłoń na klamce", 4.0)
    if t >= t_g:  # GAG: kartka „CLOSED” zjeżdża na sznurku przed nos
        kartka_closed(st, t, pr(t, t_g, 0.55))
    mrug(st, s, t, t_g + 0.9, 0.3)
    koniec(st, w, t, extra=ZIMA)


def s_wozny(st, w, t, T):
    """AKCJA. Ciąg „zamkniete”: student przed drzwiami, przed nosem kartka „CLOSED” na sznurku · od 1. klatki wiatr niesie
    gazetę po chodniku, a student wali pięścią w drzwi raz za razem (kamera drga przy każdym uderzeniu) — szyld nad drzwiami
    podskakuje, kartka się trzęsie; jedno uderzenie dokładnie na »pounded« · »janitor« CIĘCIE: drzwi się uchylają, w szparze woźny w uniformie z miotłą
    mruży oczy; student zastyga z pięścią w górze · »in« woźny otwiera drzwi na oścież i odsuwa się w głąb, student wchodzi
    do środka, mijając kartkę — kartka kołysze się na sznurku; skrzydło zamyka się za nimi, szyld podskakuje ostatni raz."""
    t_po, t_ja, t_in = (sl("wozny", s_) for s_ in ("pounded", "janitor", "in"))
    walenie = [t_po + 0.21 * n for n in range(-3, 5)]  # wali od 1. klatki; jedno uderzenie dokładnie na »pounded«
    t_uchyla, t_otwiera, t_wchodzi, t_zamyka = t_ja - 0.07, t_in - 0.2, t_in - 0.05, t_in + 0.8
    jolt = sum(_bump(t, p_ + 0.02, 0.05) for p_ in walenie)  # kamera stoi, ale drga przy każdym uderzeniu
    plany(st, t, "wozny", (None, lambda t_: KAM_DRZWI[0] + 4 * jolt, *KAM_DRZWI[1:]), ("janitor", *KAM_SZPARA))
    uchyl = 0.47 * ease(pr(t, t_uchyla, 0.25))
    drzwi = lerp(uchyl, 1.0, ease(pr(t, t_otwiera, 0.3))) * (1 - ease(pr(t, t_zamyka, 0.35)))
    trzask = t_zamyka + 0.35
    dy = sum(14 * _bump(t, p_ + 0.03, 0.07) for p_ in walenie) + 18 * _bump(t, trzask + 0.03, 0.08)
    rot = sum((3 if n % 2 else -3) * _bump(t, p_ + 0.03, 0.08) for n, p_ in enumerate(walenie)) + 4 * _bump(t, trzask + 0.04, 0.1)
    geico_sc(st, t, w, drzwi_k=drzwi, szyld_dy=dy, szyld_rot=rot)
    gazeta_wiatr(st, t, -0.4, 3.2, 150, 1500, 652)
    u = K.uk(st, t)
    # woźny: od uchylenia za skrzydłem (twarz w szparze), na »in« odsuwa się w prawo, w głąb, za ścianę
    if t_uchyla <= t < t_otwiera + 0.45:
        wx = lerp(WOZNY_X, 960, ease(pr(t, t_otwiera, 0.4)))
        g = K.lalka(st, t, "woźny", "wb_wozny", wx, 300, rzad=rzad(st, t, "hol GEICO", P_GEICO_IN), flip=-1, wejscie=False,
                    hop=6 * (0 < pr(t, t_otwiera, 0.4) < 1),
                    przod=lambda s_: w_zasiegu(s_, (s_["x"] - 26, STOPY - 175)), tyl=8)
        rzecz(st, t, "miotła", J.miotla(), g, 270, chwyt=(0.5, 0.35))  # miotła stoi na progu: witki w szparze drzwi
        mruzy(st, g, ease(pr(t, t_ja + 0.12, 0.15)) * (1 - ease(pr(t, t_otwiera - 0.1, 0.1))))
    # student: wali pięścią, zastyga, wchodzi
    ux, uy = na_lalki_teraz(st, *UDERZENIE, P_GEICO_SKRZ)

    def piesc(s_):
        bx, by = s_["bark_przod"]
        up = (bx + 16, by + 22)  # zamach: pięść cofnięta pod bark (pod kartką, widać ją)
        if t < walenie[0] - 0.105:  # od 1. klatki unosi pięść do zamachu
            f = ease(pr(t, 0.0, walenie[0] - 0.105))
            return w_zasiegu(s_, (lerp(s_["x"] + 24, up[0], f), lerp(s_["yy"] - 110, up[1], f)))
        if t < walenie[-1] + 0.105:
            ph = ((t - walenie[0]) / 0.21) % 1.0
            a = clamp((min(ph, 1 - ph) - 0.1) / 0.4) ** 0.8  # przy uderzeniu pięść chwilę leży na skrzydle (±0,02 s), potem zamach
            return w_zasiegu(s_, (lerp(ux, up[0], a), lerp(uy, up[1], a)))
        if t < t_wchodzi:  # zastyga z pięścią w górze
            return w_zasiegu(s_, up)
        return 10
    if t < t_wchodzi:
        s = student_geico(st, t, GEICO_STUD_X, przod=piesc, lean=4 * sum(_bump(t, p_, 0.08) for p_ in walenie))
        if s and any(abs(t - p_) < 0.02 for p_ in walenie):
            u.kontakt((*s["przod"]["dlon"], s["p"]), (*UDERZENIE, P_GEICO_SKRZ), "Warren: pięść uderza w skrzydło", 4.0)
    else:  # wchodzi: w otworze przechodzi na rząd za fasadą (to samo miejsce ekranu) i znika za ścianą
        f = pr(t, t_wchodzi, 1.0)
        x = lerp(GEICO_STUD_X, 990, ease(f))
        if f < 1:
            if x < 768:
                student_geico(st, t, x, hop=7, krok=1.0)
            else:
                xi, yi = _plan_na_plan(st.cam, x, STOPY, P.lalki, P_GEICO_IN)
                student_geico(st, t, xi, rz=rzad(st, t, "hol GEICO", P_GEICO_IN), y=yi, h=STUD_H * _skala(st.cam, P.lalki, P_GEICO_IN),
                              hop=7, krok=1.0)
    # kartka „CLOSED”: trzęsie się od uderzeń, a kiedy student przechodzi przez nią, kołysze się na sznurku
    dt = t - (t_wchodzi + 0.1)
    rot0 = 3 * math.sin(t * 40) * sum(_bump(t, p_, 0.1) for p_ in walenie) + (20 * math.exp(-0.6 * dt) * math.sin(6.0 * dt) if dt > 0 else 0.0)
    kartka_closed(st, t, 1.0, rot0)
    koniec(st, w, t, extra=ZIMA)


# ---------------------------------------------------------------- akt II: biuro na szóstym piętrze GEICO (szoste_pietro)

KAM6_POKOJ = (640, 380, 1.0)  # od 1. klatki: cały pokój — drzwi z lewej, zegar, okno, biurko z dyrektorem
KAM6_DYREKTOR = (1040, 450, 2.0)  # »executive«: dyrektor nad papierami, za nim okno ze śniegiem i bordowa zasłona
KAM6_ROZMOWA = (905, 470, 1.75)  # »talked«: obaj przy biurku (zegar poza kadrem)
KAM6_ZEGAR = (600, 290, 2.5)  # »four hours«: zegar i skraj okna (woźny za lewą krawędzią kadru) …
KAM6_ODJAZD = (600, 390, 1.12)  # … i odjazd na cały pokój: woźny w drzwiach, obaj przy biurku
B6_BIURKO = (880, 340)  # biurko przy oknie: x środka, szerokość (arkusz 520 × 300)
B6_BIURKO_Y = STOPY - B6_BIURKO[1] * 300 / 520 + J.BIURKO6_BLAT * B6_BIURKO[1] / 520  # linia blatu
B6_STUD_X, B6_DYR_X = 680, 1080  # student przy lewym końcu biurka (przodem w prawo), dyrektor przy prawym (przodem w lewo)
B6_DRZWI_X = 250  # oś otworu drzwi: tu student staje w progu
B6_WOZNY_X = 262  # woźny w drzwiach (zwrócony w prawo, do pokoju)
B6_STOS = (985, 26)  # plik papierów dyrektora na blacie: x, wysokość
B6_LAMPA = (965, 64)  # lampka na blacie (w zasięgu dyrektora): x, wysokość
B6_KARTKA_H = 46  # kartki raportu (raport6, 120 × 84)
B6_KARTKI = ((1, 850, 0.15), (0, 922, 0.45))  # kartki, które dyrektor przesuwa po blacie: wariant, dokąd, start po »talked«
B6_GODZINA = 12 * 60 + 40  # zegar na początku: 12:40; po »four hours« pędzi o cztery godziny, do 16:40 (zmierzch)


def _plateau(t, t0, dl, r=0.2):
    """1 w [t0, t0 + dl], łagodne zbocza r s."""
    return clamp((t - t0) / r) * clamp((t0 + dl - t) / r)


def _wahadlo6(t, t0, dl, szybciej=6.0, okres=1.5, amp=10.0):
    """Kąt wahadła zegara: zwykły chód, a od t0 przez dl s chodzi `szybciej` razy szybciej (zegar pędzi)."""
    n = 240
    dt = t / n
    faza = sum(dt * (1 + (szybciej - 1) * _plateau((i + 0.5) * dt, t0, dl)) for i in range(n))
    return amp * math.sin(2 * math.pi * faza / okres)


def oczy_zamkniete(st, szk, k=1.0):
    """Zamknięte oczy (sen): powieki w barwie skóry zasłaniają oczy, na nich krótka ciemna kreska."""
    if szk is None or k <= 0:
        return
    for u_, v_ in ((137, 124), (171, 122)):
        x, y = szk["punkt"](u_, v_)
        st.put(Z0.prop("kulka"), x, y, szk["p"], h=15 * szk["sc"] * 1.6, anchor=(0.5, 0.5), tint=SKORA, shadow=None, z=0.02, alpha=k)
        st.line([szk["punkt"](u_ - 7, v_ + 1), szk["punkt"](u_ + 7, v_ + 1)], szk["p"] + 0.0005, width=max(1.2, 2.2 * szk["sc"] * 1.6),
                color=(64, 44, 34), alpha=k)


def litery_z(st, szk, t, t0, n=3, co=0.4, p=None):
    """Słownik znaków (1.20): „Z” unoszą się po kolei znad głowy śpiącego i bledną."""
    if szk is None:
        return
    gx, gy = szk["punkt"](152, 40)
    p = P_B6 + 0.01 if p is None else p
    for i in range(n):
        f = (t - (t0 + co * i)) / 1.1
        if 0 <= f <= 1:
            st.put(J.litera_z(), gx + 20 + 50 * f + 6 * math.sin(f * 7), gy - 10 - 100 * f, p, h=26 + 18 * f, anchor=(0.5, 0.5),
                   alpha=min(1.0, 6 * f) * (1 - f) ** 0.4, rot=-12 + 22 * f, shadow=(2, 3, 3, 0.35))


def s_szoste_pietro(st, w, t, T):
    """ZWROT (cztery godziny). Skok (drzwi GEICO → szóste piętro tego samego budynku, nadświetle „GEICO · 6”): od 1. klatki za
    oknem prószy śnieg, wahadło zegara chodzi, drzwi z lewej się otwierają — w progu student, wchodzi do pokoju i idzie do
    krzesła, za nim w drzwiach staje woźny z miotłą; przy oknie za biurkiem dyrektor w koszuli z podwiniętymi rękawami pisze,
    pochylony nad papierami · »executive« CIĘCIE: dyrektor podnosi głowę znad papierów i unosi brwi; podpis „GEICO
    executive” · »talked« CIĘCIE: student siada naprzeciw, dyrektor przesuwa ku niemu po blacie kartki z wykresem i tabelą,
    student przyciąga wykres do siebie, obaj gestykulują · »four hours« CIĘCIE: zegar pędzi (wskazówki obracają się o cztery
    godziny, wahadło przyspiesza), za oknem zapada zmrok; kamera odjeżdża na cały pokój, dyrektor zapala lampkę, obaj wciąż
    rozmawiają · po kwestii GAG: woźny w drzwiach zasypia na stojąco, wsparty o miotłę, nad głową unoszą się „Z”."""
    k = "szoste_pietro"
    t_ex, t_ta, t_fo = (sl(k, s_) for s_ in ("executive", "talked", "four"))
    t_g = po_kw(k, 0.25)
    t_lampa = t_fo + 0.85
    odj = lambda t_: ease(pr(t_, t_fo + 0.35, 0.8))  # noqa: E731
    plany(st, t, k, (None, *KAM6_POKOJ), ("executive", *KAM6_DYREKTOR), ("talked", *KAM6_ROZMOWA),
          ("four", *(lambda t_, i=i: lerp(KAM6_ZEGAR[i], KAM6_ODJAZD[i], odj(t_)) for i in range(3))))
    zmrok = ease(pr(t, t_fo + 0.15, 1.4))
    biuro6_sc(st, t, w, drzwi_k=ease(pr(t, 0.0, 0.3)), zmrok=zmrok, minuty=B6_GODZINA + 240 * ease(pr(t, t_fo + 0.05, 1.5)),
              wahadlo=_wahadlo6(t, t_fo + 0.05, 1.5))
    u = K.uk(st, t)
    p_b = rzad(st, t, "biurko", P.lalki + 0.015)
    meble = (0.8, 0.72, 0.68)  # krzesła biurowe w tonie orzecha
    u.put("biurko", J.biurko6(), B6_BIURKO[0], STOPY, u.p(p_b), "mebel", w=B6_BIURKO[1], anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.35))
    u.put("krzesło studenta", J.krzeslo_wb(1), B6_STUD_X - 10, STOPY, P.lalki - 0.004, "mebel", h=KRZ_B, anchor=(0.5, 1.0),
          shadow=(3, 4, 6, 0.3), tint=meble)
    u.put("krzesło dyrektora", J.krzeslo_wb(1), B6_DYR_X + 10, STOPY, P.lalki - 0.004, "mebel", h=KRZ_B, anchor=(0.5, 1.0), sx=-1,
          shadow=(3, 4, 6, 0.3), tint=meble)
    swieci = t >= t_lampa
    u.put("lampka", J.lampa6(swieci), B6_LAMPA[0], B6_BIURKO_Y, u.p(p_b) + 0.001, "rzecz", h=B6_LAMPA[1], anchor=(0.5, 1.0),
          shadow=(2, 3, 3, 0.3))
    if swieci:
        st.put(J.glow(), B6_LAMPA[0], B6_BIURKO_Y - 36, u.p(p_b) + 0.0012, w=460, anchor=(0.5, 0.5), mode="add",
               alpha=0.34 * ease(pr(t, t_lampa, 0.15)), shadow=None, tint=(1.0, 0.85, 0.55))
    u.put("plik papierów", J.plik_dok(), B6_STOS[0], B6_BIURKO_Y, u.p(p_b) + 0.002, "rzecz", h=B6_STOS[1], anchor=(0.5, 1.0),
          shadow=(2, 3, 3, 0.3))
    top = B6_BIURKO_Y

    # dyrektor: pisze pochylony; na »executive« prostuje się i unosi brwi; od »talked« przesuwa kartki i gestykuluje;
    # przy zmierzchu sięga do lampki i ją zapala
    pochyl = 1 - ease_out(pr(t, t_ex + 0.12, 0.3))
    pchniecia = [t_ta + s_ for _, _, s_ in B6_KARTKI]
    gest_d = 0.5 - 0.5 * math.cos(2 * math.pi * (t - t_ta - 0.9) / 0.9)

    def dyr_przod(s_):
        if t < t_ex + 0.12:  # pisze ołówkiem po pliku
            return w_zasiegu(s_, (B6_STOS[0] + 6 * math.sin(t * 21), top - B6_STOS[1] - 4 + 2 * math.sin(t * 33)))
        oprze = (s_["x"] - 52, top - 8)  # dłoń wsparta na blacie
        if t < pchniecia[0] - 0.12:
            return w_zasiegu(s_, oprze)
        for tp in pchniecia:  # pchnięcie kartki: dłoń zza prawej krawędzi kartki przesuwa się w lewo i wraca
            if tp - 0.12 <= t < tp + 0.28:
                f = ease(pr(t, tp - 0.12, 0.3))
                return w_zasiegu(s_, (lerp(B6_STOS[0] + 30, 950, f), top - 20))
        if t_lampa - 0.25 <= t < t_lampa + 0.3:  # sięga do włącznika lampki
            f = ease(pr(t, t_lampa - 0.25, 0.25)) * (1 - ease(pr(t, t_lampa + 0.08, 0.22)))
            return w_zasiegu(s_, (lerp(oprze[0], B6_LAMPA[0] + 18, f), lerp(oprze[1], top - 8, f)))
        if t < t_ta + 0.9:
            return w_zasiegu(s_, oprze)
        bx, by = s_["bark_przod"]  # mówi: dłoń raz unosi się przed piersią, raz stuka w kartkę z tabelą
        return w_zasiegu(s_, (lerp(B6_KARTKI[1][1] + 34, bx - 46, gest_d), lerp(top - 14, by + 4, gest_d)))
    lean_d = -16 * pochyl - 6 * sum(_bump(t, tp + 0.05, 0.25) for tp in pchniecia) - 3 * gest_d * (t > t_ta + 0.9)
    d = K.lalka(st, t, "dyrektor", "wb_dyrektor", B6_DYR_X, 290, y=K.y_siedzi("wb_dyrektor", 290, KRZ_B_Y), siedzi=True, nogi=STOPY,
                flip=-1, wejscie=False, lean=lean_d, przod=dyr_przod,
                tyl=lambda s_: w_zasiegu(s_, (s_["x"] - 30, top - 4), "tyl"))
    if t < t_ex + 0.12:  # pisze; prostując się, odkłada ołówek na plik
        rzecz(st, t, "ołówek", J.olowek(0), d, 8, chwyt=(0.8, 0.5), rot=40)
    else:
        u.put("ołówek", J.olowek(0), B6_STOS[0] - 6, top - B6_STOS[1], u.p(p_b) + 0.0025, "rzecz", h=8, anchor=(0.5, 1.0), rot=-3,
              shadow=(2, 2, 2, 0.3))
    if t >= t_ex + 0.25:
        brwi(st, d, t, ease(pr(t, t_ex + 0.3, 0.15)) * (1 - 0.7 * ease(pr(t, t_ta - 0.4, 0.3))))
    mrug(st, d, t, t_ta + 1.25)
    podpis(w, t, "GEICO executive", B6_DYR_X - 20, 300, t_ex + 0.3, t_ta - t_ex - 0.7)

    # kartki przesuwane po blacie (dyrektor wysuwa je z pliku i pcha ku środkowi); wykres student przyciąga potem do siebie
    t_ciag = t_ta + 0.75
    kartki_x = []
    for i, (v, dokad, s_) in enumerate(B6_KARTKI):
        tp = t_ta + s_
        x = lerp(B6_STOS[0], dokad, ease_out(pr(t, tp, 0.45))) - (60 * ease(pr(t, t_ciag, 0.4)) if i == 0 else 0.0)
        kartki_x.append(x if t >= tp - 0.12 else None)

    # student: od 1. klatki w progu, wchodzi do pokoju i idzie do krzesła; na »talked« siada, przyciąga wykres, gestykuluje
    gest_s = 0.5 - 0.5 * math.cos(2 * math.pi * (t - t_ta - 1.35) / 0.9 + math.pi)
    if t < 0.3:  # w progu: rząd za ścianą, przed korytarzem — odsłania go otwierające się skrzydło
        s = student_geico(st, t, lerp(B6_DRZWI_X - 15, B6_DRZWI_X, pr(t, 0.0, 0.3)), rz=rzad(st, t, "drzwi biura", P_B6_DRZWI), hop=7,
                          krok=1.0)
    elif t < t_ta:  # krok z progu w pokój (to samo miejsce na ekranie) i do krzesła
        x0_, y0_, h0_ = _na_lalki_h(KAM6_POKOJ, B6_DRZWI_X, STOPY, STUD_H, P_B6_DRZWI)
        f = pr(t, 0.3, t_ta - 0.45)
        s = student_geico(st, t, lerp(x0_, B6_STUD_X, 1 - (1 - f) ** 1.35), y=lerp(y0_, STOPY, f), h=lerp(h0_, STUD_H, f),
                          hop=7 * (f < 1), krok=1.0 if f < 1 else 0.0)
    else:
        siega = ease(pr(t, t_ciag - 0.25, 0.2)) * (1 - ease(pr(t, t_ciag + 0.4, 0.25)))
        chwyt = t_ciag - 0.05 <= t < t_ciag + 0.45

        def stud_przod(s_):
            if t < t_ciag - 0.25:
                return w_zasiegu(s_, (s_["x"] + 50, top - 6))
            if t < t_ciag + 0.45:  # sięga do lewej krawędzi wykresu i ciągnie go do siebie
                return w_zasiegu(s_, (kartki_x[0] - 26, top - 18))
            bx, by = s_["bark_przod"]  # mówi: dłoń raz unosi się przed piersią, raz wskazuje wykres
            return w_zasiegu(s_, (lerp(kartki_x[0] - 26, bx + 44, gest_s), lerp(top - 18, by + 6, gest_s)))
        s = K.lalka(st, t, "Warren", "wb_warren2", B6_STUD_X, STUD_H, y=K.y_siedzi("wb_warren2", STUD_H, KRZ_B_Y), siedzi=True, nogi=STOPY,
                    flip=1, wejscie=False, lift=16 * (1 - ease(pr(t, t_ta, 0.2))), lean=12 * siega + 3 * gest_s * (t > t_ta + 1.35),
                    przod=stud_przod, tyl=10)
        if s and chwyt:
            u.kontakt((*s["przod"]["dlon"], s["p"]), (kartki_x[0] - 26, top - 18, s["p"]), "Warren: dłoń na wykresie", 4.0)
    mrug(st, s, t, t_ta + 1.6)
    for (v, dokad, s_), x in zip(B6_KARTKI, kartki_x):
        if x is not None:
            u.put(f"kartka {v}", J.raport6(v), x, top, u.p(p_b) + 0.003, "rzecz", h=B6_KARTKA_H, anchor=(0.5, 1.0), shadow=(2, 3, 3, 0.3))

    # woźny: za studentem staje w drzwiach z miotłą i patrzy; po kwestii zasypia na stojąco, wsparty o miotłę („Z” nad głową)
    if t >= 0.42:  # wchodzi w otwór zza ściany korytarza, kiedy student już wyszedł z progu
        f = ease_out(pr(t, 0.42, 0.75))
        wx = lerp(B6_WOZNY_X - 74, B6_WOZNY_X, f)
        spi = ease(pr(t, t_g, 0.3))
        lean_w = 7 * spi + 1.5 * math.sin((t - t_g) * 3.2) * spi
        g = K.lalka(st, t, "woźny", "wb_wozny", wx, 300, rzad=rzad(st, t, "drzwi biura", P_B6_DRZWI), flip=1, wejscie=False,
                    hop=6 * (f < 1), lean=lean_w, przod=lambda s_: w_zasiegu(s_, (wx + 62, 500)),
                    tyl=lambda s_: w_zasiegu(s_, (wx + 60, 494), "tyl"))  # kij przed twarzą: śpiąc, opiera o niego głowę
        rzecz(st, t, "miotła", J.miotla(), g, 270, chwyt=(0.5, 0.23))
        mrug(st, g, t, t_g - 0.55, 0.22)  # klei mu się oko
        oczy_zamkniete(st, g, spi)
        litery_z(st, g, t, t_g + 0.12)
    koniec(st, w, t, dim=lerp(1.0, 0.84, zmrok), extra=tuple(lerp(a, b, zmrok) for a, b in zip(ZIMA, (1.0, 0.92, 0.86))))



# ---------------------------------------------------------------- akt II: gabinet Grahama na Wall Street, 1951 (za_darmo, odmowa)
# Student staje przy lewym końcu biurka, Graham siedzi w fotelu za biurkiem, zwrócony w lewo; kartka „$0” stoi na blacie
# między nimi: student kładzie ją pochylony, Graham dosięga jej palcem (zasięg ręki ok. 97 px).

LATO51 = (1.04, 1.0, 0.94)  # ciepłe czerwcowe światło
KAM_GR_POKOJ = (640, 380, 1.0)  # od 1. klatki: cały gabinet — drzwi, regał, okno z ruchem ulicznym, Graham za biurkiem …
KAM_GR_NAJAZD = (720, 405, 1.16)  # … i najazd do »work«
KAM_GR_BIURKO = (950, 465, 1.9)  # »work for Graham«: student przy biurku, Graham w fotelu, plakietka z nazwiskiem
KAM_GR_KARTKA = (915, 470, 2.3)  # „odmowa”: obie twarze, palec Grahama na kartce
KAM_GR_TWARZ = (792, 446, 5.0)  # »joked«: twarz studenta (krzywy uśmiech, pieczątka, zez); fotel Grahama za prawą krawędzią
GR_BIURKO = (1040, 360, 380)  # biurko: x środka, szerokość arkusza 560 × 300 w kadrze, szerokość po rozciągnięciu (lewy róg 850)
GR_BIURKO_Y = STOPY - GR_BIURKO[1] * 300 / 560 + J.BIURKO_GR_BLAT * GR_BIURKO[1] / 560  # linia, na której stoją rzeczy
GR_STUD_X, GR_GRAHAM_X = 790, 1000  # student przed lewym rogiem biurka (850); Graham w fotelu
GR_GRAHAM_H = 300
GR_FOTEL_H = 290
GR_FOTEL_Y = STOPY - GR_FOTEL_H + J.FOTEL_GR[2] * GR_FOTEL_H / J.FOTEL_GR[1]  # siedzisko fotela
GR_KARTKA = (915, 880, 40)  # kartka „$0”: tu ją kładzie student, tu odsuwa ją Graham (lewy róg biurka 850); wysokość
GR_PLAKIETKA = (1118, 22)  # plakietka „BENJAMIN GRAHAM”: x, wysokość
GR_GAZETA_H = 96
GR_GAZETA_X = GR_GRAHAM_X - 72  # tu Graham opuszcza gazetę na blat (dłoń przy lewym brzegu) i tu ją kładzie płasko
GR_DRZWI_X = (J.GR_DRZWI[0] + J.GR_DRZWI[2]) / 2  # oś otworu drzwi: tu student staje w progu


def absolwent(st, t, x, rz="lalki", y=STOPY, h=STUD_H, lean=0.0, hop=0.0, lift=0.0, przod=10, tyl=6, krok=0.0):
    """Student W2 w birecie (absolwent Columbii 1951, zwrócony w prawo); krok > 0 — idzie: ręce wahają się w rytm kroku."""
    mach = 14 * krok * math.sin(t * 9)
    return K.lalka(st, t, "Warren", "wb_warren2_biret", x, h, rzad=rz, y=y, flip=1, wejscie=False, lean=lean, hop=hop, lift=lift,
                   przod=przod if not isinstance(przod, (int, float)) else przod + mach, tyl=tyl if not isinstance(tyl, (int, float)) else tyl - mach)


def _jedn(szk):
    """Ile pikseli planu ma jednostka arkusza głowy lalki (odstęp oczu na arkuszu: 34 j.)."""
    (ax, ay), (bx, by) = szk["punkt"](137, 124), szk["punkt"](171, 122)
    return math.hypot(bx - ax, by - ay) / math.hypot(34, 2)


def usmiech_krzywy(st, szk, k=1.0):
    """Krzywy uśmiech (żart z samego siebie): od przedniego kącika ust kreska podjeżdża w górę, obok fałdka policzka."""
    if szk is None or k <= 0:
        return
    j = _jedn(szk)
    st.line([szk["punkt"](175, 160.5), szk["punkt"](180, 157 - 2 * k), szk["punkt"](183, 152 - 3 * k)], szk["p"] + 0.0005,
            width=max(1.4, 3 * j), color=(40, 30, 28), alpha=min(1.0, 3 * k))
    st.line([szk["punkt"](186, 148 - 2 * k), szk["punkt"](189, 154 - 2 * k)], szk["p"] + 0.0005, width=max(1.0, 1.8 * j),
            color=(150, 96, 80), alpha=0.8 * min(1.0, 3 * k))


def zez(st, szk, k=1.0):
    """Zez (gag): źrenice zjeżdżają do nosa i w górę — lalka patrzy na własne czoło."""
    if szk is None or k <= 0:
        return
    j = _jedn(szk)
    for (x0, x1, yy), cel in (((130, 144, 124), 143), ((164, 178, 122), 166)):
        x, y = szk["punkt"]((x0 + x1) / 2 + 2, yy + 3.5)
        st.put(Z0.prop("kulka"), x, y, szk["p"], h=11 * j, anchor=(0.5, 0.5), tint=SKORA, shadow=None, z=0.02)
        st.line([szk["punkt"](x0, yy), szk["punkt"](x1, yy)], szk["p"] + 0.0005, width=max(1.2, 3 * j), color=(40, 30, 28))
        px, py = szk["punkt"](lerp((x0 + x1) / 2 + 2, cel, k), yy + 3.5 - 6.5 * k)
        st.put(Z0.prop("kulka"), px, py, szk["p"], h=8.5 * j, anchor=(0.5, 0.5), tint=(0.16, 0.12, 0.11), shadow=None, z=0.03)


def s_za_darmo(st, w, t, T):
    """ZWROT (odmowa). Skok (biuro GEICO w Waszyngtonie → Nowy Jork, czerwiec 1951; zawieszka „New York, 1951” zjeżdża od
    1. klatki): gabinet Grahama na Wall Street — za łukowym oknem fasada z piaskowca, ulicą od 1. klatki jadą w obie strony
    taksówka, sedany i autobus; regał z popiersiem, Graham w zielonym fotelu za biurkiem czyta gazetę z kursami; kamera
    najeżdża · »graduating« drzwi z lewej się otwierają (Graham opuszcza gazetę i kładzie ją na blacie), w progu student
    w birecie z kartką w dłoni, wchodzi i idzie do biurka · »work for Graham« CIĘCIE: student staje przy biurku, Graham
    w fotelu, na blacie plakietka „BENJAMIN GRAHAM” · »for free« student pochyla się i stawia na blacie kartkę „$0”;
    Graham pochyla się nad kartką, unosi brwi i patrzy na studenta."""
    k = "za_darmo"
    t_gr, t_wo, t_ff = sl(k, "graduating"), sl(k, "work"), sl(k, "for", 2)
    najazd = lambda t_: ease(pr(t_, 0.0, t_wo))  # noqa: E731
    plany(st, t, k, (None, *(lambda t_, i=i: lerp(KAM_GR_POKOJ[i], KAM_GR_NAJAZD[i], najazd(t_)) for i in range(3))),
          ("work", *KAM_GR_BIURKO))
    t_drzwi = t_gr - 0.3
    gabinet_gr_sc(st, t, w, drzwi_k=ease(pr(t, t_drzwi, 0.3)))
    podpis(w, t, "New York, 1951", 780, 40, 0.0, 1.5)
    u = K.uk(st, t)
    p_b = rzad(st, t, "biurko", P.lalki + 0.015)
    top = GR_BIURKO_Y
    u.put("biurko", J.biurko_gr(), GR_BIURKO[0], STOPY, u.p(p_b), "mebel", w=GR_BIURKO[1], sx=GR_BIURKO[2] / GR_BIURKO[1], anchor=(0.5, 1.0),
          shadow=(4, 6, 8, 0.35))
    u.put("fotel", J.fotel_gr(), GR_GRAHAM_X + 12, STOPY, P.lalki - 0.004, "mebel", h=GR_FOTEL_H, anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.3))
    u.put("plakietka", J.tabliczka_gr(), GR_PLAKIETKA[0], top, u.p(p_b) + 0.003, "rzecz", h=GR_PLAKIETKA[1], anchor=(0.5, 1.0),
          shadow=(2, 3, 3, 0.3))

    # Graham: czyta gazetę zasłaniającą twarz; kiedy drzwi skrzypią, opuszcza ją na blat i kładzie płasko; po »for free«
    # pochyla się nad kartką, unosi brwi i patrzy na studenta
    t_op = t_drzwi + 0.05
    opusc = ease(pr(t, t_op, 0.3))
    t_plask = t_op + 0.34
    plask = ease(pr(t, t_plask, 0.25))
    t_patrzy = t_ff + 0.2
    pochyl = ease(pr(t, t_patrzy, 0.25)) * (1 - ease(pr(t, t_patrzy + 0.85, 0.3)))
    gaz = {}

    def g_przod(s_):
        bx, by = s_["bark_przod"]
        if t < t_plask:  # trzyma gazetę: przed twarzą, potem opuszczoną na blat
            cel = (lerp(bx - 64, GR_GAZETA_X, opusc), lerp(by - 58, top - GR_GAZETA_H / 2, opusc) + 2 * math.sin(t * 5) * (1 - opusc))
            gaz["cel"] = cel
            return w_zasiegu(s_, cel)
        return w_zasiegu(s_, (s_["x"] - 50 - 22 * pochyl, top - 8))  # dłoń wsparta na blacie

    def g_tyl(s_):
        if t < t_plask and "cel" in gaz:  # druga dłoń na drugim brzegu gazety
            return w_zasiegu(s_, (gaz["cel"][0] + 0.76 * GR_GAZETA_H * 260 / 180, gaz["cel"][1]), "tyl")
        return w_zasiegu(s_, (s_["x"] - 42 - 22 * pochyl, top - 3), "tyl")  # druga dłoń płasko na blacie (dalej, kiedy się pochyla)
    g = K.lalka(st, t, "Graham", "wb_graham", GR_GRAHAM_X, GR_GRAHAM_H, y=K.y_siedzi("wb_graham", GR_GRAHAM_H, GR_FOTEL_Y), siedzi=True,
                nogi=STOPY, flip=-1, wejscie=False, lean=-11 * pochyl + 1.5 * math.sin(t * 2.1), przod=g_przod, tyl=g_tyl)
    if g and t < t_plask:
        rzecz(st, t, "gazeta", J.gazeta_gr(), g, GR_GAZETA_H, chwyt=(0.88, 0.5))
    if t >= t_plask:  # gazeta pochyla się i kładzie płasko na blacie (tam, gdzie ją opuścił)
        u.put("gazeta", J.gazeta_gr(), GR_GAZETA_X, top + 4, u.p(p_b) + 0.001, "rzecz", h=GR_GAZETA_H, anchor=(0.88, 1.0), sx=-1,
              sy=lerp(1.0, 0.1, plask), shadow=(2, 3, 3, 0.3))
    if t >= t_patrzy + 0.1:
        brwi(st, g, t, ease(pr(t, t_patrzy + 0.15, 0.15)))
    mrug(st, g, t, 1.75)
    mrug(st, g, t, t_patrzy + 1.0)

    # student: w progu za otwierającym się skrzydłem, z kartką „$0”; wchodzi i idzie do biurka; na »for free« stawia kartkę
    t_wej, t_staje = t_gr + 0.02, t_wo - 0.2
    t_kl = t_ff  # kartka staje na blacie
    kart_h = GR_KARTKA[2]
    poloz = ease(pr(t, t_kl - 0.35, 0.35))
    cofa = ease(pr(t, t_kl + 0.12, 0.3))

    def s_przod(s_):
        piers = (s_["x"] + 26, s_["yy"] - 200)  # kartka przed piersią, przed lewym rogiem biurka
        if t < t_kl:
            return w_zasiegu(s_, (lerp(piers[0], GR_KARTKA[0], poloz), lerp(piers[1], top - kart_h * 0.4, poloz)))
        return w_zasiegu(s_, (lerp(GR_KARTKA[0], s_["x"] + 22, cofa), lerp(top - kart_h * 0.4, s_["yy"] - 112, cofa)))
    s = None
    if t >= t_drzwi - 0.3:
        if t < t_wej:  # w progu: rząd za ścianą, przed sekretariatem — odsłania go otwierające się skrzydło
            s = absolwent(st, t, GR_DRZWI_X - 8 + 8 * pr(t, t_drzwi, 0.4), rz=rzad(st, t, "drzwi gabinetu", P_GR_DRZWI), hop=6, krok=1.0,
                          przod=s_przod)
        elif t < t_staje:  # krok z progu w pokój (ten sam punkt ekranu) i do biurka
            kam_w = tuple(lerp(KAM_GR_POKOJ[i], KAM_GR_NAJAZD[i], najazd(t_wej)) for i in range(3))
            x0_, y0_, h0_ = _na_lalki_h(kam_w, GR_DRZWI_X, STOPY, STUD_H, P_GR_DRZWI)
            f = pr(t, t_wej, t_staje - t_wej)
            s = absolwent(st, t, lerp(x0_, GR_STUD_X, 1 - (1 - f) ** 1.3), y=lerp(y0_, STOPY, f), h=lerp(h0_, STUD_H, f), hop=7 * (f < 1),
                          krok=1.0, przod=s_przod)
        else:  # przy biurku; na »for free« pochyla się i stawia kartkę, potem prostuje się z nadzieją w oczach
            s = absolwent(st, t, GR_STUD_X, lean=19 * poloz * (1 - cofa), hop=5 * _bump(t, t_kl + 0.55, 0.15), przod=s_przod)
    if s is not None:
        if t < t_kl:
            rzecz(st, t, "kartka $0", J.kartka_zero(), s, kart_h, chwyt=(0.5, 0.6), napis=True,
                  p=u.p(p_b) + 0.003 if poloz > 0.5 else None)
        if t_kl - 0.03 <= t < t_kl + 0.08:
            u.kontakt((*s["przod"]["dlon"], s["p"]), (GR_KARTKA[0], top - kart_h * 0.4, s["p"]), "Warren: dłoń na kartce", 5.0)
    if t >= t_kl:
        u.put("kartka $0", J.kartka_zero(), GR_KARTKA[0], top, u.p(p_b) + 0.003, "rzecz", h=kart_h, anchor=(0.5, 1.0), shadow=(2, 3, 3, 0.3))
    mrug(st, s, t, t_wo + 0.5)
    koniec(st, w, t, extra=LATO51)


GR_STEMPEL_H = 19  # odcisk „OVERVALUED” na czole: wysokość w jednostkach arkusza głowy (czoło między biretem a brwiami)


def s_odmowa(st, w, t, T):
    """Ciąg „za_darmo” (ten sam gabinet, ta sama chwila; ulicą za oknem jadą dalej te same auta): zbliżenie — z lewej
    student w birecie, z prawej Graham w fotelu, między nimi na blacie kartka „$0”; od 1. klatki Graham sięga do niej
    palcem · »said no« jednym palcem odsuwa kartkę z powrotem ku studentowi (kamera szarpie się za kartką) i kręci głową,
    student mruga · »joked« CIĘCIE: twarz studenta, uśmiecha się krzywo i wzrusza ramionami · »overvalued« z góry na
    nitce spada pieczątka i stempluje mu czoło: „OVERVALUED” · po kwestii GAG: student zezuje na pieczątkę na własnym
    czole."""
    k = "odmowa"
    t_no, t_jo, t_ov = sl(k, "said"), sl(k, "joked"), sl(k, "overvalued")
    t_g = po_kw(k, 0.25)
    t_pch = t_no + 0.02  # palec pcha kartkę
    t_hit = t_ov + 0.14  # pieczątka uderza w czoło
    drga = _bump(t, t_hit + 0.03, 0.12)
    plany(st, t, k, (None, lambda t_: KAM_GR_KARTKA[0] - 30 * ease(pr(t_, t_pch, 0.12)), KAM_GR_KARTKA[1],
                     lambda t_: lerp(2.08, KAM_GR_KARTKA[2], ease_out(pr(t_, 0.0, t_pch)))),  # dojazd do kartki aż do »said no«
          ("joked", lambda t_: KAM_GR_TWARZ[0] + 5 * _bump(t_, t_hit + 0.03, 0.12) * math.sin(t_ * 90), KAM_GR_TWARZ[1], KAM_GR_TWARZ[2]))
    gabinet_gr_sc(st, t, w, drzwi_k=1.0, t_ruch=t + _UJ["za_darmo"][5])
    u = K.uk(st, t)
    p_b = rzad(st, t, "biurko", P.lalki + 0.015)
    top = GR_BIURKO_Y
    u.put("biurko", J.biurko_gr(), GR_BIURKO[0], STOPY, u.p(p_b), "mebel", w=GR_BIURKO[1], sx=GR_BIURKO[2] / GR_BIURKO[1], anchor=(0.5, 1.0),
          shadow=(4, 6, 8, 0.35))
    u.put("fotel", J.fotel_gr(), GR_GRAHAM_X + 12, STOPY, P.lalki - 0.004, "mebel", h=GR_FOTEL_H, anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.3))
    u.put("plakietka", J.tabliczka_gr(), GR_PLAKIETKA[0], top, u.p(p_b) + 0.003, "rzecz", h=GR_PLAKIETKA[1], anchor=(0.5, 1.0),
          shadow=(2, 3, 3, 0.3))
    u.put("gazeta", J.gazeta_gr(), GR_GAZETA_X, top + 4, u.p(p_b) + 0.001, "rzecz", h=GR_GAZETA_H, anchor=(0.88, 1.0), sx=-1, sy=0.1,
          shadow=(2, 3, 3, 0.3))

    # kartka „$0”: odsunięta jednym palcem od lewego rogu biurka ku studentowi
    kart_h = GR_KARTKA[2]
    kart_w = kart_h * 120 / 84
    kx = lerp(GR_KARTKA[0], GR_KARTKA[1], ease_out(pr(t, t_pch, 0.32)))
    u.put("kartka $0", J.kartka_zero(), kx, top, u.p(p_b) + 0.003, "rzecz", h=kart_h, anchor=(0.5, 1.0), shadow=(2, 3, 3, 0.3))

    # Graham: od 1. klatki pochyla się i sięga palcem do prawego brzegu kartki, pcha ją, kręci głową, opiera się w fotelu
    siega = ease(pr(t, 0.0, 0.5))  # od 1. klatki pochyla się i sięga palcem do kartki; na »said no« pcha
    cofa = ease(pr(t, t_pch + 0.4, 0.35))
    palec = (kx + kart_w / 2 + 3, top - kart_h * 0.45)

    def g_przod(s_):
        oprze = (s_["x"] - 50, top - 8)
        if t < t_pch + 0.4:
            cel = (lerp(oprze[0], palec[0], siega), lerp(oprze[1], palec[1], siega))
        else:
            cel = (lerp(palec[0], oprze[0], cofa), lerp(palec[1], oprze[1], cofa))
        bx, by = s_["bark_przod"]  # w połowie pochylenia bark schodzi nad dłoń: ręka nie złoży się ciaśniej niż łokieć
        d, dmin = math.hypot(cel[0] - bx, cel[1] - by), abs(s_["L"][0] - s_["L"][1]) + 1.5
        if 0 < d < dmin:
            cel = (bx + (cel[0] - bx) * dmin / d, by + (cel[1] - by) * dmin / d)
        return w_zasiegu(s_, cel)
    kreci = math.sin((t - t_pch) * 18) * _plateau(t, t_pch + 0.1, 0.5, 0.12)  # kręci głową: „nie”
    g = K.lalka(st, t, "Graham", "wb_graham", GR_GRAHAM_X, GR_GRAHAM_H, y=K.y_siedzi("wb_graham", GR_GRAHAM_H, GR_FOTEL_Y), siedzi=True,
                nogi=STOPY, flip=-1, wejscie=False, lean=-12 * siega * (1 - cofa) + 3.5 * kreci + 4 * cofa, przod=g_przod,
                tyl=lambda s_: w_zasiegu(s_, (s_["x"] - 42, top - 3), "tyl"))
    if g and 0.5 <= t < t_pch + 0.36:
        u.kontakt((*g["przod"]["dlon"], g["p"]), (*palec, g["p"]), "Graham: palec na kartce", 6.0)
    mrug(st, g, t, t_pch + 0.62)

    # student: przy biurku; kartka wraca, mruga; na »joked« krzywy uśmiech i wzruszenie ramion; pieczątka; zez
    wzrusza = _bump(t, t_jo + 0.55, 0.22)
    odrzut = _bump(t, t_hit + 0.06, 0.16)
    s = absolwent(st, t, GR_STUD_X, lean=-5 * odrzut + 3 * _bump(t, t_pch + 0.3, 0.2), lift=9 * wzrusza - 4 * odrzut,
                  przod=lambda s_: w_zasiegu(s_, (s_["x"] + 22, s_["yy"] - 112)), tyl=6)
    mrug(st, s, t, t_pch + 0.36)
    if t >= t_jo + 0.08:
        usmiech_krzywy(st, s, ease(pr(t, t_jo + 0.08, 0.2)))
    mrug(st, s, t, t_hit + 0.02, 0.2)  # mruży przy uderzeniu
    if s is not None:
        j = _jedn(s)
        cx, cy = s["punkt"](154, 99)  # środek czoła pod biretem
        if t >= t_hit:  # odcisk na czole (jedzie z głową)
            u.put("odcisk OVERVALUED", J.stempel("OVERVALUED"), cx, cy, s["p"] + 0.0006, "rzecz", h=GR_STEMPEL_H * j, anchor=(0.5, 0.5), rot=-6,
                  shadow=None)
            blysk(st, cx, cy, s["p"] + 0.003, t, t_hit, r=150, kolor=(1.0, 0.55, 0.5), dl=0.12)
        # pieczątka na nitce: spada z góry kadru, stempluje, odjeżdża w górę
        if t_hit - 0.3 <= t < t_hit + 0.6:
            spada = ease(pr(t, t_hit - 0.3, 0.3)) ** 2
            wraca = ease(pr(t, t_hit + 0.12, 0.45))
            dy = (1 - spada) * 260 + wraca * 300
            ph = GR_STEMPEL_H * j * 362 / 80 * 150 / 74  # podstawa pieczątki (74 z 78 px arkusza) tak szeroka jak odcisk (362 × 80)
            px, py = cx, cy + GR_STEMPEL_H * j / 2 - dy
            st.line([(px, py - ph - 400), (px, py - ph + 4)], s["p"] + 0.01, width=1.6, color=(60, 48, 40))
            st.put(J.pieczatka(), px, py, s["p"] + 0.01, h=ph, anchor=(0.5, 1.0), rot=-6, shadow=(4, 6, 6, 0.35))
    if t >= t_g:
        zez(st, s, ease(pr(t, t_g, 0.14)))
    koniec(st, w, t, extra=LATO51)


# ---------------------------------------------------------------- akt II: kurs przemawiania, Omaha 1952

from scena import kurs_sc  # noqa: E402

KAM_KU_SALA = (640, 380, 1.0)
KAM_KU_NAJAZD = (700, 392, 1.12)
KAM_KU_MOWNICA = (905, 488, 1.75)
KAM_KU_PULPIT = (878, 462, 3.0)
KAM_KU_LOT = (700, 400, 1.18)
KU_STOI = 654  # linia stóp mówcy na podeście (pas deski na wierzchu: 646–660)
KU_MOWNICA_X, KU_MOWNICA_Y = 872, 658
KU_PULPIT = (KU_MOWNICA_X - J.MOWNICA[0] / 2 + 4, KU_MOWNICA_Y - J.MOWNICA[1] + 4, 142, 20)  # lewy górny róg pulpitu, długość, spadek
KU_PULPIT_KAT = math.degrees(math.atan2(KU_PULPIT[3], KU_PULPIT[2]))
KU_W_X, KU_W_KUC_X, KU_W_H = 962, 922, 300
KU_KUC_BIODRO = 610  # biodro mówcy w przysiadzie za mównicą
KU_BANKNOT_X = 832
# słuchacze: nazwa, lalka, x, wysokość, bliżej (pełny rząd) czy dalej, wariant krzesła
KU_SLUCHACZE = (("słuchacz w 1. rzędzie", "wb_kurs1", 652, 272, True, 0), ("łysy słuchacz", "wb_kurs3", 604, 256, False, 1),
                ("słuchaczka w kapeluszu", "wb_kurs2", 452, 264, True, 2), ("słuchaczka", "wb_kurs4", 414, 250, False, 0),
                ("słuchacz w 3. rzędzie", "wb_kurs5", 238, 268, True, 1))


def ku_pulpit_y(x):
    x0, y0, dl, sp = KU_PULPIT
    return y0 + (x - x0) * sp / dl


def sluchacz(st, t, spec, lean=0.0, hop=0.0, przod=None, tyl=12):
    """Słuchacz kursu na składanym krześle, zwrócony w prawo, ku mównicy; dłonie na kolanach."""
    nazwa, key, x, h, blisko, v = spec
    u = K.uk(st, t)
    podl = STOPY if blisko else STOPY - 12
    rz = rzad(st, t, "widownia" if blisko else "widownia dal", P.lalki + (0.024 if blisko else 0.002))  # aktorzy: P.lalki + 0,01
    hc = 0.47 * h  # siedzisko na ¼ wzrostu
    u.put(f"krzesło: {nazwa}", J.krzeslo_skl(v), x - 6, podl, u.p(rz) - 0.001, "mebel", h=hc, anchor=(82 / 145, 1.0), shadow=(3, 4, 6, 0.3))
    seat = podl - hc * (J.KRZ_SKL[1] - J.KRZ_SKL[2]) / J.KRZ_SKL[1]
    return K.lalka(st, t, nazwa, key, x, h, rzad=rz, y=K.y_siedzi(key, h, seat), siedzi=True, nogi=podl, flip=1, wejscie=False,
                   lean=lean, hop=hop, przod=przod if przod is not None else (lambda s_: w_zasiegu(s_, (s_["x"] + 46, seat - 6))), tyl=tyl)


def oczy_drzemka(st, szk):
    """Zamknięte oczy (drzemka, ziewanie): oko zakryte skórą, powieka jako łuk."""
    if szk is None:
        return
    j = _jedn(szk)
    for x0, x1, yy in ((130, 144, 124), (164, 178, 122)):
        x, y = szk["punkt"]((x0 + x1) / 2 + 2, yy + 3.5)
        st.put(Z0.prop("kulka"), x, y, szk["p"], h=12 * j, anchor=(0.5, 0.5), tint=SKORA, shadow=None, z=0.02)
        st.line([szk["punkt"](x0, yy + 2), szk["punkt"]((x0 + x1) / 2 + 1, yy + 5), szk["punkt"](x1, yy + 2)], szk["p"] + 0.0005,
                width=max(1.2, 2.6 * j), color=(40, 30, 28))


def usta_otwarte(st, szk, k):
    """Szeroko otwarte usta (ziewnięcie, krzyk): ciemny owal pod nosem, k 0..1."""
    if szk is None or k <= 0:
        return
    j = _jedn(szk)
    x, y = szk["punkt"](170, 164)
    st.put(Z0.prop("kulka"), x, y, szk["p"], h=(4 + 12 * k) * j, sx=0.8, anchor=(0.5, 0.5), tint=(0.34, 0.1, 0.1), shadow=None, z=0.03)


def kaszel(st, szk, t, t0, n=2):
    """Kaszel: przed ustami trzy krótkie kreski rozchodzą się i gasną, n razy co 0,22 s."""
    if szk is None:
        return
    j = _jedn(szk)
    for i in range(n):
        a = t0 + 0.22 * i
        if a <= t < a + 0.24:
            f = (t - a) / 0.24
            x, y = szk["punkt"](200 + 14 * f, 164)
            for dy in (-9, 0, 9):
                L = (8 + 10 * f) * j
                st.line([(x, y + dy * j), (x + L, y + dy * j * 1.7)], szk["p"] + 0.001, width=max(1.2, 2.6 * j), color=(70, 58, 50), alpha=1 - f)


def kolana(st, szk, t, k):
    """Kolana stukają (strach): po obu stronach kolan migają nawiasy drżenia."""
    if szk is None or k <= 0.05 or int(t * 16) % 2:
        return
    ky = szk["yy"] - 0.25 * KU_W_H
    for s_ in (-1, 1):
        cx = szk["x"] + s_ * 22
        st.line([(cx, ky - 10), (cx + s_ * 6, ky), (cx, ky + 10)], szk["p"] + 0.002, width=2.4, color=(70, 58, 50), alpha=k)


def warren3(st, t, x, y=KU_STOI, lean=0.0, hop=0.0, lift=0.0, siedzi=False, nogi=None, przod=None, tyl=None, rz="lalki"):
    """Warren W3 (młody inwestor, 1952) zwrócony w lewo, ku sali; domyślnie trzyma kartkę oburącz przed piersią."""
    if przod is None:
        przod = lambda s_: w_zasiegu(s_, (s_["bark_przod"][0] - 40, s_["bark_przod"][1] + 58))  # noqa: E731
    if tyl is None:
        tyl = lambda s_: w_zasiegu(s_, (s_["bark_tyl"][0] - 44, s_["bark_tyl"][1] + 62), "tyl")  # noqa: E731
    return K.lalka(st, t, "Warren", "wb_warren3", x, KU_W_H, rzad=rz, y=y, flip=-1, wejscie=False, lean=lean, hop=hop, lift=lift,
                   siedzi=siedzi, nogi=nogi, przod=przod, tyl=tyl)


def _catmull(pts, s):
    """Punkt na gładkiej krzywej przez punkty pts (Catmull-Rom), s 0..1."""
    n = len(pts) - 1
    f = clamp(s) * n
    i = min(int(f), n - 1)
    u_ = f - i
    p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, n)]
    return tuple(0.5 * ((2 * p1[c]) + (-p0[c] + p2[c]) * u_ + (2 * p0[c] - 5 * p1[c] + 4 * p2[c] - p3[c]) * u_ ** 2
                        + (-p0[c] + 3 * p1[c] - 3 * p2[c] + p3[c]) * u_ ** 3) for c in range(2))


def kartka_ptak(st, x, y, p, rozwarcie, tilt=0.0, h=70):
    """Kartka z przemówieniem jako ptak: dwie połówki zgięte w V wokół grzbietu (x, y); rozwarcie — kąt między skrzydłami
    (40 wąskie V, 160 prawie płasko, ponad 180 — skrzydła opadają, jak czapka na głowie)."""
    for i, s_ in ((0, -1), (1, 1)):
        st.put(J.kartka_mowa_pol(i), x, y, p + 0.0002 * i, h=h, anchor=(1.0 if i == 0 else 0.0, 1.0), rot=s_ * rozwarcie / 2 + tilt,
               shadow=(3, 5, 5, 0.3), tint=(1.0, 1.0, 1.0) if i else (0.9, 0.9, 0.88))


def s_carnegie(st, w, t, T):
    """ZWROT (strach przed mówieniem). Skok (gabinet Grahama → Omaha, 1952; zawieszka „Omaha, 1952”; student przemienia się
    w młodego inwestora W3): sala kursu przemawiania wieczorem — miętowe ściany, transparent „PUBLIC SPEAKING”, ciemnoturkusowa
    kurtyna; Warren przy mównicy na podeście czyta z kartki, reflektor na statywie od 1. klatki drga i migocze, słuchacz
    w pierwszym rzędzie przeciąga się i ziewa, potem drzemie; kamera najeżdża · »terrified« CIĘCIE: przy mównicy kolana mu
    stukają, kartka w dłoniach drży · »public speaking« łysy słuchacz kaszle, Warren podskakuje i chowa się w przysiadzie
    za mównicą · »hundred dollars« CIĘCIE: pulpit z bliska, znad pulpitu zerkają okulary — na nitce zjeżdża banknot „$100”
    i ląduje na pulpicie; Warren powoli wstaje · po kwestii GAG (CIĘCIE: sala): kartka z przemówieniem trzepocze mu
    w dłoniach jak ptak, wyfruwa, robi kółko nad salą i siada śpiącemu słuchaczowi na głowie; ten budzi się z uniesionymi
    brwiami."""
    k = "carnegie"
    t_te, t_pu, t_hu, t_co = sl(k, "terrified"), sl(k, "public"), sl(k, "hundred"), sl(k, "course")
    t_g = po_kw(k, 0.0)
    t_kaszel = t_pu - 0.02
    t_chowa = t_pu + 0.34
    t_ban, t_lad = t_hu + 0.05, t_hu + 0.6
    t_wstaje = t_co - 0.5
    t_trzep = t_g + 0.12  # kartka trzepocze w dłoniach
    t_lot0 = t_g + 0.34  # wyfruwa
    t_land = T - 0.42  # siada na głowie
    najazd = lambda t_: ease(pr(t_, 0.0, t_te))  # noqa: E731
    plany(st, t, k, (None, *(lambda t_, i=i: lerp(KAM_KU_SALA[i], KAM_KU_NAJAZD[i], najazd(t_)) for i in range(3))),
          ("terrified", *KAM_KU_MOWNICA), ("hundred", *KAM_KU_PULPIT), (t_g, *KAM_KU_LOT))
    kurs_sc(st, t, w)
    podpis(w, t, "Omaha, 1952", 640, 40, 0.0, 1.5)
    u = K.uk(st, t)
    rz_po = rzad(st, t, "podest", P.lalki + 0.006)  # za mówcą
    u.put("podest", J.podest_kurs(), 1220, STOPY, u.p(rz_po), "mebel", w=J.PODEST[0], anchor=(0.5, 1.0), shadow=(3, 5, 6, 0.3))
    rz_mo = rzad(st, t, "mównica", P.lalki + 0.016)  # przed mówcą
    u.put("mównica", J.mownica_kurs(), KU_MOWNICA_X, KU_MOWNICA_Y, u.p(rz_mo), "mebel", h=J.MOWNICA[1], anchor=(0.5, 1.0),
          shadow=(3, 5, 6, 0.3))

    # banknot „$100” zjeżdża na nitce na pulpit i zostaje na nim (nitka odjeżdża w górę)
    if t >= t_ban:
        f = ease_out(pr(t, t_ban, t_lad - t_ban))
        yb = lerp(ku_pulpit_y(KU_BANKNOT_X) - 460, ku_pulpit_y(KU_BANKNOT_X) + 1, f)
        bw = 80
        bh = bw * 86 / 200
        u.put("banknot $100", J.banknot(0, "100"), KU_BANKNOT_X, yb, u.p(rz_mo) + 0.002, "rzecz", w=bw, anchor=(0.5, 1.0),
              rot=KU_PULPIT_KAT * f, shadow=(2, 3, 4, 0.3))
        odjazd = ease(pr(t, t_lad + 0.12, 0.4))
        if odjazd < 1:
            dol = yb - bh - 2 - 360 * odjazd
            st.line([(KU_BANKNOT_X, dol - 700), (KU_BANKNOT_X, dol)], u.p(rz_mo) + 0.002, width=1.6, color=(60, 48, 40))

    # słuchacze: pierwszy rząd ziewa i zasypia (budzi go kartka), łysy kaszle, reszta słucha
    yk = _plateau(t, 0.05, 1.0, 0.3)
    budzi = ease(pr(t, t_land + 0.1, 0.2))
    s1 = sluchacz(st, t, KU_SLUCHACZE[0], lean=(3 + 2 * math.sin(t * 2.2)) * (1 - yk) * (t < t_land) - 4 * yk - 3 * budzi,
                  hop=10 * _bump(t, t_land + 0.1, 0.14),
                  przod=(20 + 140 * yk) if yk > 0.02 else ((lambda s_: w_zasiegu(s_, (lerp(s_["x"] + 46, s_["x"] + 30, budzi),
                                                                                       lerp(s_["yy"] - 88, s_["punkt"](186, 84)[1], budzi))))
                                                             if budzi > 0 else None),
                  tyl=12 + 130 * yk)
    spi = 0.2 <= t < t_land + 0.06
    if spi:
        oczy_drzemka(st, s1)
    usta_otwarte(st, s1, yk)
    if t >= t_land + 0.06:
        brwi(st, s1, t, ease(pr(t, t_land + 0.06, 0.12)))
    kaszle = _bump(t, t_kaszel + 0.06, 0.12) + _bump(t, t_kaszel + 0.28, 0.12)
    reka_ust = _plateau(t, t_kaszel - 0.12, 0.62, 0.1)
    s3 = sluchacz(st, t, KU_SLUCHACZE[1], lean=9 * kaszle,
                  przod=(lambda s_: w_zasiegu(s_, s_["punkt"](188, 172))) if reka_ust > 0.5 else None)
    kaszel(st, s3, t, t_kaszel)
    s2 = sluchacz(st, t, KU_SLUCHACZE[2], lean=1.2 * math.sin(t * 1.4 + 1))
    s4 = sluchacz(st, t, KU_SLUCHACZE[3], lean=1.0 * math.sin(t * 1.2 + 2))
    s5 = sluchacz(st, t, KU_SLUCHACZE[4], lean=1.4 * math.sin(t * 1.1 + 3))

    # Warren: czyta z kartki; od »terrified« drży; po kaszlu podskakuje i chowa się za mównicą; po banknocie wstaje
    y_kuc = K.y_siedzi("wb_warren3", KU_W_H, KU_KUC_BIODRO)
    drzy = _plateau(t, t_te, t_chowa - t_te, 0.06)
    kartka_drz = 7 * math.sin(t * 61) * drzy + 1.5 * math.sin(t * 3.1)
    if t < t_chowa:
        szk = warren3(st, t, KU_W_X + 2.4 * math.sin(t * 74) * drzy, hop=7 * _bump(t, t_kaszel + 0.16, 0.12), lean=1.5 * math.sin(t * 1.7))
        brwi(st, szk, t, ease(pr(t, t_te, 0.15)))
        kolana(st, szk, t, drzy)
    elif t < t_wstaje:  # schowany za mównicą w przysiadzie, kartkę przyciska do piersi (pod pulpitem, przy kolumnie)
        szk = warren3(st, t, KU_W_KUC_X, y=y_kuc, siedzi=True, nogi=KU_STOI, lean=-5 + 1.5 * math.sin(t * 9) * (t < t_hu),
                      przod=lambda s_: w_zasiegu(s_, (s_["bark_przod"][0] - 24, s_["bark_przod"][1] + 66)),
                      tyl=lambda s_: w_zasiegu(s_, (s_["bark_tyl"][0] - 30, s_["bark_tyl"][1] + 70), "tyl"))
        brwi(st, szk, t, 1.0)
        kartka_drz = 2.0 * math.sin(t * 23)
    else:  # wstaje
        wst = ease(pr(t, t_wstaje, 0.45))
        szk = warren3(st, t, lerp(KU_W_KUC_X, KU_W_X, wst), y=lerp(y_kuc, KU_STOI, wst), lean=-5 * (1 - wst) + 1.2 * math.sin(t * 1.7))
        brwi(st, szk, t, 1.0 - 0.6 * ease(pr(t, t_wstaje + 0.5, 0.3)) + ease(pr(t, t_trzep, 0.1)))
        kartka_drz = 1.5 * math.sin(t * 3.1)
    if t < t_trzep:
        rzecz(st, t, "kartka z przemówieniem", J.kartka_mowa(), szk, 66, chwyt=(0.5, 0.97), rot=kartka_drz)
    elif szk is not None:
        # GAG: kartka trzepocze w dłoniach jak ptak, wyfruwa, robi kółko nad salą i siada słuchaczowi na głowie
        hx, hy = szk["przod"]["dlon"]
        glowa = s1["punkt"](156, 66) if s1 is not None else (690, 430)
        pts = [(hx, hy - 30), (hx - 80, hy - 130), (760, 250), (560, 220), (400, 290), (440, 380), (580, 360), (glowa[0], glowa[1] - 70), glowa]
        s_lot = ease(pr(t, t_lot0, t_land - t_lot0))
        x_, y_ = _catmull(pts, s_lot) if t >= t_lot0 else (hx, hy - 30)
        trzep = 46 + 34 * math.sin(t * 28)
        rozw = lerp(trzep, 280, ease(pr(t, t_land - 0.08, 0.12)))  # siada: skrzydła opadają po bokach głowy
        if t >= t_lot0 and s_lot < 1:
            x2, y2 = _catmull(pts, min(1.0, s_lot + 0.02))
            tilt = clamp(math.degrees(math.atan2(y2 - y_, x2 - x_ + 1e-6)) * 0.0 + (x2 - x_) * 0.6, -18, 18)
        else:
            tilt = 0.0
        p_ptak = (s1["p"] + 0.002) if (t >= t_land - 0.08 and s1 is not None) else P.lalki + 0.032
        kartka_ptak(st, x_, y_, p_ptak, rozw, tilt=tilt, h=lerp(70, 50, ease(pr(t, t_land - 0.08, 0.12))))
        for s_ in (s2, s3, s4, s5):  # słuchacze, nad którymi przelatuje, unoszą brwi
            if s_ is not None and t_lot0 <= t < t_land:
                gx, gy = s_["punkt"](152, 90)
                brwi(st, s_, t, clamp(1.6 - math.hypot(x_ - gx, y_ - gy) / 140))
    koniec(st, w, t, extra=(1.04, 0.98, 0.9))


# ---------------------------------------------------------------- akt II: małe biuro w Omaha, 1952

from scena import P_B64, biuro64_sc, wentylator  # noqa: E402

KAM_B64_RAMA = (800, 380, 2.0)
KAM_B64_BIURKO = (790, 440, 1.45)
B64_BIURKO_X0 = 742  # lewy brzeg arkusza biurka (uchwyty szuflad); korpus od 760
B64_BLAT = STOPY - J.B64_BIURKO[1]  # 508
B64_SZUF_Y = B64_BLAT + J.B64_SZUFLADY[0][0]  # góra górnej szuflady (538)
B64_RAMA = (760, 250)  # gwóźdź / środek górnej krawędzi ramy
B64_W_X, B64_W_H = 668, 300
B64_OTWOR = (18, 22, 88, 116)  # otwór ramy na arkuszu 124 × 160


def b64_rama_pkt(u_, v_, rot):
    """Punkt arkusza ramy (124 × 160) w kadrze, gdy rama wisi na gwoździe w B64_RAMA obrócona o rot."""
    dx, dy = u_ - 62, v_
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return B64_RAMA[0] + c * dx - s * dy, B64_RAMA[1] + s * dx + c * dy


def b64_pchniecie(dx):
    """Gdzie dłoń pcha szufladę wysuniętą o dx: górna krawędź skrzynki, nie dalej niż do brzegu biurka."""
    return min(B64_BIURKO_X0 + 2 - dx + 44, B64_BIURKO_X0 + 10), B64_SZUF_Y + 4


def b64_rama(st, u, rot, dyplom=True, p=None):
    """Rama na ścianie biura (wisi w B64_RAMA, obrót rot wokół gwoździa); dyplom=True — w środku dyplom kursu."""
    p = P_B64 + 0.004 if p is None else p
    u.put("rama", J.rama64(), B64_RAMA[0], B64_RAMA[1], p, "dekoracja", w=124, anchor=(0.5, 0.0), rot=rot, shadow=(3, 5, 6, 0.35))
    if dyplom:
        ox, oy, ow, oh = B64_OTWOR
        u.put("dyplom kursu", J.dyplom_kursu(), B64_RAMA[0], B64_RAMA[1], p + 0.0005, "rzecz", w=ow, anchor=(0.5, -oy / oh), rot=rot, shadow=None)


def s_dyplom(st, w, t, T):
    """Skok przedmiotem (kartka, która na kursie odfrunęła jak ptak, wlatuje z lewej przez cięcie): małe biuro w Omaha —
    gołębioszara ściana, kalendarz „1952”, na stalowym biurku maszyna do pisania i wentylator, który od 1. klatki obraca
    głowicę; Warren W3 stoi przy biurku i patrzy w górę: kartka trzepocze i układa się w pustej ramie na ścianie ·
    »only diploma« z lewej wpada gwóźdź i przybija ją do ściany — błysk, kartka staje się dyplomem kursu, rama przekrzywia
    się i kołysze · »office wall« CIĘCIE (biurko): Warren prostuje ramę, a dyplomy uczelni („NEBRASKA”, „COLUMBIA”) wrzuca
    do wysuniętej szuflady i zasuwa ją dłonią · po kwestii GAG: szuflada się nie domyka — Warren dopycha ją kolanem."""
    k = "dyplom"
    t_on, t_of = sl(k, "only"), sl(k, "office")
    t_g = po_kw(k, 0.0)
    t_lad = t_on - 0.25  # kartka siada w ramie
    t_gw = t_on + 0.05  # gwóźdź uderza
    t_pros0, t_pros1 = t_of + 0.12, t_of + 0.4  # prostuje ramę
    t_upusc = t_of + 0.5  # dyplomy uczelni wpadają do szuflady
    t_zasuw0, t_zasuw1 = t_of + 0.6, t_of + 0.8  # zasuwa szufladę dłonią — staje 24 px przed końcem
    t_kolano = max(t_g + 0.45, t_zasuw1 + 0.4)  # patrzy na wystającą szufladę, potem dopycha ją kolanem
    plany(st, t, k, (None, *KAM_B64_RAMA), ("office", *KAM_B64_BIURKO))
    biuro64_sc(st, t, w)
    u = K.uk(st, t)

    # rama: pusta, po gwoździu przekrzywiona i kołysze się; Warren ją prostuje
    if t < t_gw:
        rot = 0.0
    else:
        d = t - t_gw
        rot = 6.0 + 5.0 * math.exp(-d * 4.5) * math.sin(d * 20)
        rot *= 1 - ease(pr(t, t_pros0, t_pros1 - t_pros0))
    b64_rama(st, u, rot, dyplom=t >= t_gw)

    # kartka z kursu wlatuje z lewej jak ptak i układa się w otworze ramy (składa skrzydła w płaską kartkę)
    if t < t_gw:
        ox, oy, ow, oh = B64_OTWOR
        cel = (B64_RAMA[0], B64_RAMA[1] + oy + oh)
        pts = [(470, 340), (560, 410), (620, 310), (700, 340), (cel[0], cel[1] - 50), cel]
        s_ = ease(pr(t, 0.0, t_lad))
        x_, y_ = _catmull(pts, s_)
        sklada = ease(pr(t, t_lad - 0.35, 0.35))
        rozw = lerp(46 + 34 * math.sin(t * 28), 0.0, sklada)
        x2, y2 = _catmull(pts, min(1.0, s_ + 0.02))
        tilt = clamp((x2 - x_) * 0.6, -18, 18) * (1 - sklada)
        kartka_ptak(st, x_, y_, P_B64 + 0.006, rozw, tilt=tilt, h=lerp(80, oh, sklada))
    # gwóźdź wpada z lewej, wbija się w górną krawędź dyplomu; błysk
    gw_x, gw_y = B64_RAMA[0], B64_RAMA[1] + B64_OTWOR[1] + 6
    if t_gw - 0.14 <= t < t_gw:
        f = (t - (t_gw - 0.14)) / 0.14
        hx, hy = lerp(gw_x - 230, gw_x - 14, f), lerp(gw_y - 70, gw_y, f)
        st.line([(hx, hy), (hx + 16, hy + 5)], P_B64 + 0.008, width=2.4, color=(120, 120, 126))
        st.put(Z0.prop("kulka"), hx, hy, P_B64 + 0.0082, h=7, anchor=(0.5, 0.5), tint=(0.45, 0.45, 0.48), shadow=None)
    elif t >= t_gw:
        nx, ny = b64_rama_pkt(62, B64_OTWOR[1] + 6, rot)
        st.put(Z0.prop("kulka"), nx, ny, P_B64 + 0.006, h=7, anchor=(0.5, 0.5), tint=(0.45, 0.45, 0.48), shadow=(1, 1, 2, 0.4))
        blysk(st, nx, ny, P_B64 + 0.01, t, t_gw, r=180)

    # biurko z boku: środkowa szuflada wysunięta; maszyna do pisania, wentylator
    rz_b = rzad(st, t, "biurko", P.lalki + 0.016)  # przed aktorami (P.lalki + 0,01)
    if t < t_zasuw0:
        dx = 100.0
    elif t < t_kolano:
        dx = lerp(100.0, 24.0, ease_out(pr(t, t_zasuw0, t_zasuw1 - t_zasuw0)))
    else:
        dx = lerp(24.0, 0.0, ease(pr(t, t_kolano, 0.08)))
    drga = 2.0 * _bump(t, t_zasuw1, 0.08) + 3.0 * _bump(t, t_kolano + 0.08, 0.08)
    u.put("szuflada", J.szuflada64(), B64_BIURKO_X0 + 2 - dx + drga, B64_SZUF_Y, u.p(rz_b) - 0.002, "mebel", w=200, anchor=(0.0, 0.0),
          shadow=(2, 3, 4, 0.3))
    u.put("biurko", J.biurko64(), B64_BIURKO_X0, STOPY, u.p(rz_b), "mebel", w=J.B64_BIURKO[0], anchor=(0.0, 1.0), shadow=(4, 6, 8, 0.35))
    u.put("maszyna do pisania", J.maszyna64(), 890, B64_BLAT + 2, u.p(rz_b) + 0.001, "rzecz", w=122, anchor=(0.5, 1.0), shadow=(2, 3, 4, 0.3))
    wentylator(st, t, 1012, B64_BLAT + 2, u.p(rz_b) + 0.002)
    if t_kolano + 0.06 <= t < t_kolano + 0.3:  # szuflada trzasnęła: kreski uderzenia przy froncie
        f = (t - t_kolano - 0.06) / 0.24
        for dy in (-14, 0, 14):
            x0 = B64_BIURKO_X0 - 10 - 10 * f
            st.line([(x0, B64_SZUF_Y + 26 + dy * (1 + 0.4 * f)), (x0 - 16, B64_SZUF_Y + 26 + dy * (1.3 + 0.4 * f))], u.p(rz_b) + 0.003,
                    width=2.4, color=(60, 54, 50), alpha=1 - f)

    # Warren: patrzy, jak kartka wlatuje; przy gwoździu się wzdryga; prostuje ramę, wrzuca dyplomy do szuflady, zasuwa ją,
    # dopycha kolanem i otrzepuje dłonie
    kolano = _bump(t, t_kolano + 0.04, 0.1)
    x_w = B64_W_X + 22 * ease(pr(t, t_kolano - 0.12, 0.12)) * (1 - ease(pr(t, t_kolano + 0.3, 0.3)))
    rama_rog = b64_rama_pkt(4, 150, rot)

    def przod(s_):
        if t_pros0 - 0.12 <= t < t_pros1 + 0.1:
            return w_zasiegu(s_, rama_rog)
        if t_zasuw0 - 0.1 <= t < t_zasuw1 + 0.05:
            return w_zasiegu(s_, b64_pchniecie(dx))  # dłoń na górnej krawędzi szuflady
        return w_zasiegu(s_, (s_["x"] + 36, s_["yy"] - 112 + 6 * _bump(t, t_kolano + 0.5, 0.15)))

    upusc = ease(pr(t, t_upusc - 0.25, 0.22))
    def tyl(s_):
        a_ = (s_["x"] + 26, s_["yy"] - 120)
        b_ = (B64_BIURKO_X0 + 2 - 100 + 50, B64_SZUF_Y - 30)
        return w_zasiegu(s_, (lerp(a_[0], b_[0], upusc), lerp(a_[1], b_[1], upusc)) if t < t_upusc + 0.15 else a_, "tyl")
    szk = K.lalka(st, t, "Warren", "wb_warren3", x_w, B64_W_H, flip=1, wejscie=False, przod=przod, tyl=tyl,
                  lean=-3 * _bump(t, t_gw + 0.03, 0.12) + 4 * kolano + 2 * ease(pr(t, t_upusc - 0.3, 0.2)) * (1 - ease(pr(t, t_upusc + 0.2, 0.3)))
                  + 8 * _plateau(t, t_zasuw0 - 0.18, t_zasuw1 - t_zasuw0 + 0.24, 0.12),
                  hop=6 * kolano + 4 * _bump(t, t_gw + 0.03, 0.1))
    brwi(st, szk, t, ease(pr(t, 0.1, 0.2)) * (1 - ease(pr(t, t_of, 0.2))) + _plateau(t, t_zasuw1 + 0.04, t_kolano - t_zasuw1 - 0.08, 0.08)
         + _bump(t, t_kolano + 0.5, 0.3))
    if szk is not None and t_pros0 <= t < t_pros1:
        u.kontakt((*szk["przod"]["dlon"], szk["p"]), (*rama_rog, szk["p"]), "Warren: dłoń na rogu ramy", 6.0)
    if szk is not None and t_zasuw0 + 0.02 <= t < t_zasuw1:
        u.kontakt((*szk["przod"]["dlon"], szk["p"]), (*b64_pchniecie(dx), szk["p"]), "Warren: dłoń na szufladzie", 6.0)
    if t < t_upusc:
        rzecz(st, t, "dyplomy uczelni", J.dyplomy_uczelni(), szk, 54, chwyt=(0.5, 0.15), reka="tyl", napis=True)
    else:  # wpadają do szuflady i jadą z nią
        f = ease_out(pr(t, t_upusc, 0.14))
        hx, hy = (B64_BIURKO_X0 + 2 - 100 + 50, B64_SZUF_Y - 30 + 0.15 * 54)
        y_d = lerp(hy - 0.15 * 54 + 54, B64_SZUF_Y + 46, f)
        u.put("dyplomy uczelni", J.dyplomy_uczelni(), hx + (100 - dx) + drga, y_d, u.p(rz_b) - 0.0025, "rzecz", h=54, anchor=(0.5, 1.0),
              shadow=None)
    koniec(st, w, t, extra=(1.02, 1.0, 0.98))


# ---------------------------------------------------------------- akt II: salon w Omaha, 1956 (spolka, sto_dolarow)
from scena import P_SA, P_SA_DRZWI, salon_plama, salon_sc  # noqa: E402

KAM_SA_POKOJ = (470, 400, 1.15)  # salon od drzwi: drzwi, okno z lampą, lewa część stołu
KAM_SA_WJAZD = (470, 400, 1.08)  # pierwsza klatka: kamera wjeżdża do salonu przed otwarciem drzwi
KAM_SA_PAN = (700, 410, 1.15)  # panorama za Warrenem do stołu
KAM_SA_STOL = (840, 470, 1.5)  # stół: wszyscy wspólnicy, stos kopert, klosz nad stołem
SA_BLAT = STOPY - J.SA_STOL[2]  # tylna krawędź wierzchu blatu (dłonie na stole)
SA_STOS = (J.SA_STOL[0], SA_BLAT + 9)  # podstawa stosu kopert: środek, dół
SA_W_X, SA_W_H = 806, 300  # Warren za stołem, za stosem
SA_KOP_W, SA_KOP_SY, SA_KOP_KROK = 64, 0.42, 5.5  # koperta leżąca: szerokość, spłaszczenie, przyrost stosu
SA_KOP_H = SA_KOP_W * J.KOPERTA_SP[1] / J.KOPERTA_SP[0] * SA_KOP_SY  # wysokość leżącej koperty w kadrze
SA_STOS_JIT = ((0, -2.0), (-5, 3.0), (4, -1.5), (-3, 2.5), (6, -3.0), (-6, 1.5), (2, -2.5), (0, 1.0))  # przesunięcie i obrót kolejnych kopert
# wspólnicy: nazwa, lalka, x, wysokość, zwrot, mebel (krzesło / fotel / stoi)
SA_WSPOLNICY = (("siostra", "wb_doris", 492, 256, 1, "krzeslo"), ("przyjaciel", "wb_peterson", 610, 270, 1, "krzeslo"),
                ("matka przyjaciela", "wb_peterson_m", 694, 258, 1, "krzeslo"), ("szwagier", "wb_wood", 918, 272, -1, "krzeslo"),
                ("prawnik", "wb_monen", 1000, 266, -1, "krzeslo"), ("teść", "wb_thompson", 1082, 284, -1, "stoi"),
                ("ciotka", "wb_alice", 1170, 254, -1, "fotel"))


def sa_stos_pkt(n):
    """Miejsce n-tej koperty na stosie: (x środka, y spodu, obrót)."""
    dx, rot = SA_STOS_JIT[n % len(SA_STOS_JIT)]
    return SA_STOS[0] + dx, SA_STOS[1] - SA_KOP_KROK * n, rot


def sa_seat(h):
    return STOPY - 0.26 * h  # siedzisko krzesła i fotela: ¼ wzrostu nad podłogą


def sa_wspolnik(st, t, spec, lean=0.0, hop=0.0, przod=None, tyl=None):
    """Wspólnik przy stole: na krześle z tiku, w fotelu albo stojący (rząd za siedzącymi); dłonie domyślnie na stole
    (za stołem) albo na kolanach (przy końcach stołu)."""
    nazwa, key, x, h, f, mebel = spec
    u = K.uk(st, t)
    if mebel == "stoi":
        rz = rzad(st, t, "za siedzącymi", P.lalki + 0.002)
        return K.lalka(st, t, nazwa, key, x, h, rzad=rz, flip=f, wejscie=False, lean=lean, hop=hop,
                       przod=8 if przod is None else przod, tyl=-4 if tyl is None else tyl)
    seat = sa_seat(h)
    if mebel == "krzeslo":
        hc = 0.26 * h * J.KRZ_TIK[1] / (J.KRZ_TIK[1] - J.KRZ_TIK[2])
        u.put(f"krzesło: {nazwa}", J.krzeslo_tik(), x - 4 * f, STOPY, P.lalki + 0.009, "mebel", h=hc, anchor=(56 / J.KRZ_TIK[0], 1.0), sx=f,
              shadow=(3, 4, 6, 0.3))
    else:
        hf = 0.26 * h * J.FOTEL_TIK[1] / (J.FOTEL_TIK[1] - J.FOTEL_TIK[2])
        u.put(f"fotel: {nazwa}", J.fotel_tik(), x - 6 * f, STOPY, P.lalki + 0.009, "mebel", h=hf, anchor=(80 / J.FOTEL_TIK[0], 1.0), sx=f,
              shadow=(3, 4, 6, 0.3))
    przy_stole = J.SA_STOL[0] - J.SA_STOL[1] / 2 < x < J.SA_STOL[0] + J.SA_STOL[1] / 2
    if przod is None:
        przod = (lambda s_: w_zasiegu(s_, (s_["x"] + 34 * f, SA_BLAT - 2))) if przy_stole else (lambda s_: w_zasiegu(s_, (s_["x"] + 44 * f, seat - 6)))
    if tyl is None:
        tyl = (lambda s_: w_zasiegu(s_, (s_["x"] + 20 * f, SA_BLAT), "tyl")) if przy_stole else 12
    return K.lalka(st, t, nazwa, key, x, h, y=K.y_siedzi(key, h, seat), siedzi=True, nogi=STOPY, flip=f, wejscie=False, lean=lean, hop=hop,
                   przod=przod, tyl=tyl)


def sa_koperta(st, u, nazwa, v, x, y, p, rot=0.0, lezy=1.0, w=None):
    """Koperta wspólnika: lezy 1 — płasko na stole (spłaszczona), 0 — stoi w dłoni (pełna)."""
    w = SA_KOP_W if w is None else w
    u.put(nazwa, J.koperta_sp(v), x, y, p, "rzecz", w=w, sy=lerp(1.0, SA_KOP_SY, lezy), anchor=(0.5, 1.0), rot=rot, shadow=(2, 3, 3, 0.3))


def sa_warren(st, t, x, rz, y=STOPY, h=SA_W_H, lean=0.0, hop=0.0, przod=None, tyl=None, krok=0.0):
    """Warren W3 w salonie, zwrócony w prawo; krok > 0 — idzie (ręce w rytm kroku); domyślnie dłonie na stole."""
    mach = 14 * krok * math.sin(t * 9)
    if przod is None:
        przod = (10 + mach) if krok else (lambda s_: w_zasiegu(s_, (s_["x"] + 30, SA_BLAT - 2)))
    if tyl is None:
        tyl = (6 - mach) if krok else (lambda s_: w_zasiegu(s_, (s_["x"] + 18, SA_BLAT), "tyl"))
    return K.lalka(st, t, "Warren", "wb_warren3", x, h, rzad=rz, y=y, flip=1, wejscie=False, lean=lean, hop=hop, przod=przod, tyl=tyl)


def sa_ruch_kopert(t, t_pa, t_fa):
    """Gdzie jest każda koperta w chwili t (stan, x, y spodu, obrót, leży, rząd: 'stol' albo 'dlon') i gdzie jest dłoń, która
    ją trzyma albo pcha (albo None). Przyjaciele od »partnership«: matka przyjaciela i szwagier kładą koperty na stos, przyjaciel
    i prawnik pchają swoje po blacie — suną i wskakują na stos; rodzina od »family«: siostra, teść i ciotka wyciągają koperty
    z kieszeni i rzucają je na stos jak karty. Zwraca listę (spec, stan, koperta, dłoń, n na stosie, chwila lądowania,
    rodzaj ruchu, jego początek)."""
    plan = {1: ("sunie", t_pa + 0.29, 2), 2: ("kladzie", t_pa + 0.05, 0), 3: ("kladzie", t_pa + 0.17, 1), 4: ("sunie", t_pa + 0.41, 3),
            0: ("rzuca", t_fa, 4), 6: ("rzuca", t_fa + 0.1, 5), 5: ("rzuca", t_fa + 0.2, 6)}
    out = []
    for i, spec in enumerate(SA_WSPOLNICY):
        nazwa, key, x, h, f, mebel = spec
        rodzaj, ts, n = plan[i]
        sx_, sy_, srot = sa_stos_pkt(n)
        if rodzaj in ("kladzie", "sunie"):
            xr, yr = x + 58 * f, SA_STOS[1]
            if rodzaj == "kladzie":
                t_l = ts + 0.34
                if t < ts + 0.1:
                    kop = (xr, yr, 0.0)
                elif t < t_l:
                    g = ease(pr(t, ts + 0.1, 0.24))
                    kop = (lerp(xr, sx_, g), lerp(yr, sy_, g) - 18 * math.sin(math.pi * g), srot * g)
                else:
                    kop = (sx_, sy_, srot)
                trzyma = t < t_l
            else:
                t_p, t_l = ts + 0.12, ts + 0.5
                if t < ts:
                    kop = (xr, yr, 0.0)
                elif t < t_p:
                    kop = (xr + 20 * f * ease(pr(t, ts, 0.12)), yr, 0.0)
                elif t < ts + 0.42:
                    g = ease_out(pr(t, t_p, 0.3))
                    kop = (lerp(xr + 20 * f, sx_ - 12 * f, g), yr, 0.0)
                elif t < t_l:
                    g = ease(pr(t, ts + 0.42, 0.08))
                    kop = (lerp(sx_ - 12 * f, sx_, g), lerp(yr, sy_, g) - 6 * math.sin(math.pi * g), srot * g)
                else:
                    kop = (sx_, sy_, srot)
                trzyma = t < t_p
            stan = "stos" if t >= t_l else "stol"
            dlon = (kop[0] - 26 * f, kop[1] - SA_KOP_H + 2) if trzyma else None
            out.append((spec, stan, (*kop, 1.0, "stol"), dlon, n, t_l, rodzaj, ts))
        else:  # z kieszeni: sięga, wyciąga, zamach, rzut łukiem na stos
            seat = sa_seat(h)
            if mebel == "stoi":
                bark_y = STOPY - (J.STOPA - 222) * h / J.FIG_H
                kiesz, piers = (x - 4 * f, bark_y + 44), (x + 30 * f, bark_y + 22)
            else:
                kiesz, piers = (x + 22 * f, seat - 12), (x + 44 * f, seat - 52)
            t_w, t_r = ts + 0.15, ts + 0.5  # dłoń w kieszeni; rzut
            t_l = t_r + 0.42
            if t < t_w:
                out.append((spec, "kieszen", None, None, n, t_l, rodzaj, ts))
                continue
            if t < t_r:
                g = ease(pr(t, t_w, 0.25))
                zam = ease(pr(t, t_w + 0.27, 0.08))
                hx, hy = lerp(kiesz[0], piers[0], g) - 12 * f * zam, lerp(kiesz[1], piers[1], g) - 6 * zam
                kop = (hx + 22 * f, hy + 10, -24 * f * g, 0.0, "dlon")
                out.append((spec, "dlon", kop, (hx, hy), n, t_l, rodzaj, ts))
                continue
            if t < t_l:
                s_ = pr(t, t_r, 0.42)
                x0_, y0_ = piers[0] + 22 * f, piers[1] + 10
                xk, yk = lerp(x0_, sx_, s_), lerp(y0_, sy_, s_) - 110 * 4 * s_ * (1 - s_)
                kop = (xk, yk, lerp(-24 * f, srot - 360 * f, s_), ease(s_), "stol")
                out.append((spec, "leci", kop, None, n, t_l, rodzaj, ts))
                continue
            out.append((spec, "stos", (sx_, sy_, srot, 1.0, "stol"), None, n, t_l, rodzaj, ts))
    return out


def sa_dlon_rzutu(t, spec, ts):
    """Dłoń rodzinnego wspólnika (siostra, teść, ciotka) w chwili t: odpoczynek → kieszeń → pierś → zamach → rzut → odpoczynek."""
    nazwa, key, x, h, f, mebel = spec
    seat = sa_seat(h)
    if mebel == "stoi":
        bark_y = STOPY - (J.STOPA - 222) * h / J.FIG_H
        spocz, kiesz, piers = None, (x - 4 * f, bark_y + 44), (x + 30 * f, bark_y + 22)
    else:
        spocz, kiesz, piers = (x + 44 * f, seat - 6), (x + 22 * f, seat - 12), (x + 44 * f, seat - 52)
    t_w, t_r = ts + 0.15, ts + 0.5
    if t < ts:
        return spocz
    if t < t_w:
        a_ = spocz if spocz else (x + 10 * f, bark_y + 90)
        g = ease(pr(t, ts, 0.15))
        return (lerp(a_[0], kiesz[0], g), lerp(a_[1], kiesz[1], g))
    if t < t_r:
        g = ease(pr(t, t_w, 0.25))
        zam = ease(pr(t, t_w + 0.27, 0.08))
        return (lerp(kiesz[0], piers[0], g) - 12 * f * zam, lerp(kiesz[1], piers[1], g) - 6 * zam)
    g = ease_out(pr(t, t_r, 0.12))  # wyrzut ku stosowi
    wr = ease(pr(t, t_r + 0.25, 0.4))
    cel = (piers[0] + 40 * f, piers[1] - 14)
    a_ = (lerp(piers[0] - 12 * f, cel[0], g), lerp(piers[1] - 6, cel[1], g))
    b_ = spocz if spocz else (x + 10 * f, bark_y + 90)
    return (lerp(a_[0], b_[0], wr), lerp(a_[1], b_[1], wr))


def s_spolka(st, w, t, T):
    """ZWROT (własna spółka). Skok (małe biuro 1952 → salon 1956; zawieszka „1956” zjeżdża nad stół): salon w Omaha
    wieczorem — koralowa tapeta w atomowe gwiazdki, okno z oliwkowymi zasłonami, zegar-słońce; od 1. klatki klosz lampy
    z wysięgnikiem kołysze się nad stołem, światło i cień klosza chodzą po tapecie i blacie; przy stole z tiku czeka
    siedmioro wspólników · »1956« drzwi z lewej się otwierają, w progu Warren W3, wchodzi i idzie za krzesłami do stołu,
    kamera jedzie za nim · »partnership« CIĘCIE (stół): przyjaciele oddają koperty — matka przyjaciela i szwagier kładą je
    na środku stołu, przyjaciel i prawnik pchają swoje po blacie, a te suną i wskakują na stos · »family and friends«
    siostra, ciotka i teść wyciągają koperty z kieszeni i rzucają je na stos."""
    k = "spolka"
    t_56, t_pa, t_fa = sl(k, "1956"), sl(k, "partnership"), sl(k, "family")
    t_g = po_kw(k, 0.0)
    pan = lambda t_: ease(pr(t_, 1.0, 1.9))  # noqa: E731
    wjazd = lambda t_: ease_out(pr(t_, 0.0, 1.0))  # od 1. klatki: kamera powoli wjeżdża do salonu  # noqa: E731
    kam_0 = lambda t_: tuple(lerp(KAM_SA_WJAZD[i], KAM_SA_POKOJ[i], wjazd(t_)) for i in range(3))  # noqa: E731
    kam_a = lambda t_: tuple(lerp(kam_0(t_)[i], KAM_SA_PAN[i], pan(t_)) for i in range(3))  # noqa: E731
    plany(st, t, k, (None, *(lambda t_, i=i: kam_a(t_)[i] for i in range(3))), ("partnership", *KAM_SA_STOL))
    t_drzwi = t_56 - 0.22
    lampa = salon_sc(st, t, w, drzwi_k=ease(pr(t, t_drzwi, 0.3)))
    podpis(w, t, "1956", J.SA_STOL[0], 40, t_56 - 0.12, t_pa - t_56 - 0.3)
    u = K.uk(st, t)
    rz_st = rzad(st, t, "stół", P.lalki + 0.016)  # przed siedzącymi (P.lalki + 0,01)
    u.put("stół", J.stol_tik(), J.SA_STOL[0], STOPY, u.p(rz_st), "mebel", w=J.SA_STOL[1], anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.35))
    salon_plama(st, t, lampa, SA_BLAT + 8, u.p(rz_st) + 0.004)

    # koperty i wspólnicy
    ruch = sa_ruch_kopert(t, t_pa, t_fa)
    t_wej = t_56 + 0.12
    for i, (spec, stan, kop, dlon, n, t_l, rodzaj, ts) in enumerate(ruch):
        nazwa, key, x, h, f, mebel = spec
        hop = 4 * _bump(t, t_wej + 0.15 + 0.05 * i, 0.12) + 3 * _bump(t, t_l + 0.06, 0.1) * (stan == "stos")
        lean = 1.5 * math.sin(t * 1.7 + i) - 2 * f * ease(pr(t, t_g + 0.1 + 0.05 * i, 0.3))  # lean · zwrot: pochylenie w przód
        przod = None
        if rodzaj in ("kladzie", "sunie"):  # przyjaciele: dłoń na kopercie, potem wraca na blat
            if dlon is not None:
                przod = (lambda s_, d=dlon: w_zasiegu(s_, d))
                if rodzaj == "kladzie":
                    lean += 9 * f * ease(pr(t, ts + 0.04, 0.12))
            else:
                t_pusc = t_l if rodzaj == "kladzie" else ts + 0.12
                pusc = (sa_stos_pkt(n)[0] - 26 * f, sa_stos_pkt(n)[1] - SA_KOP_H + 2) if rodzaj == "kladzie" else (x + 52 * f, SA_STOS[1] - SA_KOP_H + 2)
                odd = ease(pr(t, t_pusc, 0.25))
                przod = (lambda s_, f=f, odd=odd, a_=pusc: w_zasiegu(s_, (lerp(a_[0], s_["x"] + 34 * f, odd), lerp(a_[1], SA_BLAT - 2, odd))))
                if rodzaj == "kladzie":
                    lean += 9 * f * (1 - odd)
        else:  # rodzina: kieszeń, rzut
            d_ = sa_dlon_rzutu(t, spec, ts)
            if d_ is not None:
                przod = (lambda s_, d=d_: w_zasiegu(s_, d))
            lean += 5 * f * _bump(t, ts + 0.56, 0.16)
        szk = sa_wspolnik(st, t, spec, lean=lean, hop=hop, przod=przod)
        if szk is None:
            continue
        if nazwa in ("siostra", "matka przyjaciela"):
            brwi(st, szk, t, _plateau(t, t_wej + 0.1, 0.9, 0.15))
        mrug(st, szk, t, 2.1 + 0.37 * i)
        if kop is not None:
            kx, ky, krot, lezy, gdzie = kop
            p_k = u.p(rz_st) + 0.003 if gdzie == "stol" else szk["p"] + 0.0006
            sa_koperta(st, u, f"koperta: {nazwa}", i, kx, ky, p_k, rot=krot, lezy=lezy, w=lerp(52, SA_KOP_W, lezy))
            if dlon is not None and stan == "stol":
                u.kontakt((*szk["przod"]["dlon"], szk["p"]), (*dlon, szk["p"]), f"{nazwa}: dłoń na kopercie", 6.0)

    # Warren: drzwi się otwierają, staje w progu, wchodzi i idzie za krzesłami do stołu; staje za stosem
    t_staje = t_wej + 1.6
    if t >= t_drzwi - 0.25:
        if t < t_wej:  # w progu: za ścianą, przed przedpokojem — odsłania go otwierające się skrzydło
            sa_warren(st, t, (J.SA_DRZWI[0] + J.SA_DRZWI[2]) / 2 - 10 + 10 * pr(t, t_drzwi, 0.4), rzad(st, t, "drzwi salonu", P_SA_DRZWI),
                      y=704, hop=5, krok=1.0)
        else:
            rz_w = rzad(st, t, "za siedzącymi (Warren)", P.lalki + 0.006)
            x0_, y0_, h0_ = _na_lalki_h(kam_a(t_wej), (J.SA_DRZWI[0] + J.SA_DRZWI[2]) / 2, 704, SA_W_H, P_SA_DRZWI)
            f = pr(t, t_wej, t_staje - t_wej)
            if f < 1:
                sa_warren(st, t, lerp(x0_, SA_W_X, ease(f)), rz_w, y=lerp(y0_, STOPY, min(1.0, f * 4)), h=lerp(h0_, SA_W_H, min(1.0, f * 4)),
                          hop=7 * abs(math.sin(t * 9)), krok=1.0)
            else:
                szw = sa_warren(st, t, SA_W_X, rz_w, lean=2 * math.sin(t * 1.3), hop=3 * _bump(t, t_staje + 0.05, 0.12))
                mrug(st, szw, t, t_staje + 0.6)
                brwi(st, szw, t, _plateau(t, t_l_max(ruch) + 0.05, 0.8, 0.15))
    koniec(st, w, t, extra=(1.05, 0.98, 0.9))


def t_l_max(ruch):
    return max(r[5] for r in ruch)


KAM_SA_DETAL = (806, 530, 2.3)  # stos kopert, Warren za nim, sąsiedzi przy brzegach kadru
KAM_SA_DETAL2 = (806, 540, 2.6)
KAM_SA_STOS = (802, 560, 3.4)  # sam stos i dłonie
SA_BANKNOT_W = 66


def sa_spokoj(st, t, u, rz_st, brwi_na=None):
    """Stół po zbiórce (ciąg „spolka”): siedem kopert na stosie, wspólnicy siedzą z dłońmi na stole i na kolanach, teść
    stoi. brwi_na — chwila, w której matka przyjaciela i szwagier unoszą brwi."""
    for i, spec in enumerate(SA_WSPOLNICY):
        szk = sa_wspolnik(st, t, spec, lean=1.5 * math.sin((t + 6.5) * 1.7 + i) - 2 * spec[4])
        if szk is not None and brwi_na is not None and spec[0] in ("matka przyjaciela", "szwagier"):
            brwi(st, szk, t, _plateau(t, brwi_na, 0.9, 0.15))
        mrug(st, szk, t, 0.7 + 0.41 * i)


def s_sto_dolarow(st, w, t, T):
    """Ciąg „spolka” (ten sam salon, ta sama chwila; klosz lampy kołysze się dalej, plama światła chodzi po stosie): detal —
    stos kopert, za nim Warren; kamera najeżdża · »put in« Warren wyjmuje z kieszeni marynarki portfel, otwiera go i wyciąga
    jeden banknot · »hundred dollars« CIĘCIE (sam stos): kładzie banknot „$100” na szczycie stosu · po kwestii GAG: banknot
    zsuwa się ze stosu, Warren łapie go dłonią, wsuwa z powrotem i przyklepuje dwa razy."""
    k = "sto_dolarow"
    t_pu, t_hu = sl(k, "put"), sl(k, "hundred")
    t_g = po_kw(k, 0.0)
    najazd = lambda t_: ease_out(pr(t_, 0.0, t_hu))  # od 1. klatki  # noqa: E731
    plany(st, t, k, (None, *(lambda t_, i=i: lerp(KAM_SA_DETAL[i], KAM_SA_DETAL2[i], najazd(t_)) for i in range(3))), ("hundred", *KAM_SA_STOS))
    T0 = _UJ["spolka"][5]
    lampa = salon_sc(st, t, w, drzwi_k=1.0, t_lampa=t + T0)
    u = K.uk(st, t)
    rz_st = rzad(st, t, "stół", P.lalki + 0.016)
    u.put("stół", J.stol_tik(), J.SA_STOL[0], STOPY, u.p(rz_st), "mebel", w=J.SA_STOL[1], anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.35))
    salon_plama(st, t, lampa, SA_BLAT + 8, u.p(rz_st) + 0.004)
    sa_spokoj(st, t, u, rz_st, brwi_na=t_hu + 0.45)

    # czasy Warrena
    t_kiesz, t_wyj = 0.05, 0.35  # dłoń do kieszeni marynarki; wyciąga portfel
    t_otw = t_pu  # otwiera portfel
    t_bn0, t_bn1 = t_pu + 0.08, t_pu + 0.38  # druga dłoń sięga do portfela; wyciąga banknot i unosi go
    t_kl0, t_kl1 = t_hu + 0.06, t_hu + 0.36  # kładzie banknot na stosie
    t_chowa0, t_chowa1 = t_hu + 0.1, t_hu + 0.5  # portfel wraca do kieszeni
    t_zs0, t_zs1 = t_g + 0.3, t_g + 0.52  # banknot zsuwa się ze stosu
    t_lap = t_g + 0.48  # dłoń łapie banknot
    t_wsuw1 = t_lap + 0.2  # wsuwa go z powrotem na szczyt
    klep = (t_wsuw1 + 0.12, t_wsuw1 + 0.28)  # dwa klepnięcia
    t_pusc = klep[1] + 0.12

    bark_y = STOPY - (J.STOPA - 222) * SA_W_H / J.FIG_H
    kiesz = (SA_W_X + 4, bark_y + 46)
    trzym = (SA_W_X + 40, bark_y + 42)  # portfel przed piersią
    otw = ease(pr(t, t_otw, 0.15))
    szczyt = sa_stos_pkt(7)
    bw = SA_BANKNOT_W
    ZS_DX, ZS_DY, ZS_ROT = 34, 9, 14  # banknot zsuwa się w prawo i przechyla przez krawędź stosu
    # banknot: w portfelu → w dłoni (uniesiony) → na stosie → zsuwa się → wsunięty → przyklepany
    pat = max(_bump(t, klep[0], 0.06), _bump(t, klep[1], 0.06))
    if t < t_zs0:
        b_x, b_y, b_rot = szczyt[0], szczyt[1] + 1.5 * pat, szczyt[2]
    elif t < t_lap:
        g = ease(pr(t, t_zs0, t_zs1 - t_zs0))
        b_x, b_y, b_rot = lerp(szczyt[0], szczyt[0] + ZS_DX, g), lerp(szczyt[1], szczyt[1] + ZS_DY, g), lerp(szczyt[2], ZS_ROT, g)
    else:
        g = ease(pr(t, t_lap + 0.04, t_wsuw1 - t_lap - 0.04))
        g_l = ease(pr(t_lap, t_zs0, t_zs1 - t_zs0))
        z_ = (szczyt[0] + ZS_DX * g_l, szczyt[1] + ZS_DY * g_l)
        b_x, b_y, b_rot = lerp(z_[0], szczyt[0], g), lerp(z_[1], szczyt[1], g) + 1.5 * pat, lerp(lerp(szczyt[2], ZS_ROT, g_l), szczyt[2], g)
    lezy_pkt = (b_x - bw * 0.36, b_y - SA_KOP_H + 3)  # dłoń kładąca banknot trzyma go za lewy koniec

    def przod(s_):
        if t < t_kiesz:
            return w_zasiegu(s_, (s_["x"] + 30, SA_BLAT - 2))
        if t < t_wyj:
            g = ease(pr(t, t_kiesz, t_wyj - t_kiesz))
            return w_zasiegu(s_, (lerp(s_["x"] + 30, kiesz[0], g), lerp(SA_BLAT - 2, kiesz[1], g)))
        if t < t_chowa0:
            g = ease(pr(t, t_wyj, 0.25))
            return w_zasiegu(s_, (lerp(kiesz[0], trzym[0], g), lerp(kiesz[1], trzym[1], g)))
        if t < t_chowa1:
            g = ease(pr(t, t_chowa0, 0.22))
            r_ = ease(pr(t, t_chowa0 + 0.22, 0.18))
            a_ = (lerp(trzym[0], kiesz[0], g), lerp(trzym[1], kiesz[1], g))
            return w_zasiegu(s_, (lerp(a_[0], s_["x"] + 30, r_), lerp(a_[1], SA_BLAT - 2, r_)))
        spocz = (s_["x"] + 30, SA_BLAT - 2)
        if t < t_zs0 + 0.06:
            return w_zasiegu(s_, spocz)
        if t < t_lap:  # rzuca się za banknotem
            g = ease(pr(t, t_zs0 + 0.06, t_lap - t_zs0 - 0.06))
            return w_zasiegu(s_, (lerp(spocz[0], chwyt[0], g), lerp(spocz[1], chwyt[1], g)))
        if t < t_pusc:  # na banknocie: wsuwa go i klepie
            return w_zasiegu(s_, (chwyt[0], chwyt[1] - unies))
        g = ease(pr(t, t_pusc, 0.3))
        return w_zasiegu(s_, (lerp(chwyt[0], spocz[0], g), lerp(chwyt[1], spocz[1], g)))

    # banknot łapany i klepany przednią dłonią za górną krawędź (z jego przechyłem) — tylna chowa się za tułowiem
    r_b = math.radians(b_rot)
    gx, gy = 6, -(SA_KOP_H - 2)
    chwyt = (b_x + gx * math.cos(r_b) - gy * math.sin(r_b), b_y + gx * math.sin(r_b) + gy * math.cos(r_b))
    unies = 10 * max(_bump(t, klep[0] - 0.07, 0.07), _bump(t, klep[1] - 0.07, 0.07))  # dłoń unosi się do klepnięcia

    def b_dlon():
        """Dłoń z banknotem (tylna) w chwili t: wyjmuje go z portfela i kładzie na stosie."""
        slot = (trzym[0] + 22, trzym[1] - 8)
        pokaz = (SA_W_X + 44, bark_y + 10)
        spocz = (SA_W_X + 18, SA_BLAT)
        if t < t_bn0:
            return spocz
        if t < t_bn0 + 0.15:
            g = ease(pr(t, t_bn0, 0.15))
            return (lerp(SA_W_X + 18, slot[0], g), lerp(SA_BLAT, slot[1], g))
        if t < t_kl0:
            g = ease(pr(t, t_bn0 + 0.15, t_bn1 - t_bn0 - 0.15))
            return (lerp(slot[0], pokaz[0], g), lerp(slot[1], pokaz[1], g) + 2 * math.sin(t * 6) * g)
        if t < t_kl1:
            g = ease(pr(t, t_kl0, t_kl1 - t_kl0))
            return (lerp(pokaz[0], lezy_pkt[0], g), lerp(pokaz[1], lezy_pkt[1], g) - 14 * math.sin(math.pi * g))
        g = ease(pr(t, t_kl1, 0.3))
        return (lerp(lezy_pkt[0], spocz[0], g), lerp(lezy_pkt[1], spocz[1], g))

    bd = b_dlon()
    szw = sa_warren(st, t, SA_W_X, rzad(st, t, "za siedzącymi (Warren)", P.lalki + 0.006),
                    lean=2 * math.sin((t + T0) * 1.3) + 4 * _plateau(t, t_bn0, t_bn1 - t_bn0, 0.1) + 5 * ease(pr(t, t_kl0, 0.2)) * (1 - ease(pr(t, t_kl1, 0.25)))
                    + 6 * _plateau(t, t_zs0 + 0.06, t_pusc - t_zs0, 0.1),
                    hop=3 * _bump(t, t_zs1, 0.1), przod=przod, tyl=lambda s_: w_zasiegu(s_, bd, "tyl"))
    brwi(st, szw, t, _plateau(t, t_bn1, t_hu - t_bn1, 0.15) * 0.6 + _plateau(t, t_zs0 + 0.05, t_pusc - t_zs0, 0.08))
    mrug(st, szw, t, t_pusc + 0.25)

    # stos: siedem kopert; przy klepnięciu lekko się ugina
    for n in range(7):
        x_, y_, r_ = sa_stos_pkt(n)
        sa_koperta(st, u, f"koperta {n + 1} na stosie", (0, 6, 1, 2, 3, 4, 5)[n], x_, y_ + 1.2 * pat * n / 6, u.p(rz_st) + 0.003 + 0.0001 * n, rot=r_)
    # portfel w przedniej dłoni (zamknięty: złożony do połowy; otwiera się na »put in«)
    if szw is not None and t_wyj - 0.05 <= t < t_chowa0 + 0.22:
        rzecz(st, t, "portfel", J.portfel(), szw, 22, chwyt=(0.2, 0.6), sx=lerp(0.5, 1.0, otw) * (1 - ease(pr(t, t_chowa0, 0.18)) * 0.5))
    # banknot „$100”: wyłania się z portfela, w uniesionej dłoni, kładziony płasko na szczycie stosu
    p_b = u.p(rz_st) + 0.0042
    if szw is not None and t_bn0 + 0.15 <= t < t_kl1:
        lez = ease(pr(t, t_kl0 + 0.12, t_kl1 - t_kl0 - 0.12))
        hx, hy = szw["tyl"]["dlon"]
        u.put("banknot $100", J.banknot(0, "100"), hx, hy, p_b if lez > 0.3 else szw["p"] + 0.0008, "rzecz", w=lerp(46, bw, lez),
              sy=lerp(1.0, SA_KOP_SY, lez), anchor=(0.14, lerp(0.5, 0.8, lez)), rot=lerp(-10, b_rot, lez), shadow=(2, 3, 3, 0.3))
        u.dotyka("banknot $100", (hx, hy, szw["p"]), "banknot $100: w dłoni", 3.0)
    elif t >= t_kl1:
        u.put("banknot $100", J.banknot(0, "100"), b_x, b_y, p_b, "rzecz", w=bw, sy=SA_KOP_SY, anchor=(0.5, 1.0), rot=b_rot, shadow=(2, 3, 3, 0.3))
    if szw is not None and t_lap <= t < t_pusc and unies < 0.5:  # dłoń leży na banknocie (nie w zamachu klepnięcia)
        u.kontakt((*szw["przod"]["dlon"], szw["p"]), (*chwyt, szw["p"]), "Warren: dłoń na banknocie", 12.0)
    koniec(st, w, t, extra=(1.05, 0.98, 0.9))


# ---------- akt II: dom przy Farnam Street w 1958, dzień (dom_b, cena_znasz) ----------
from scena import OM_DRZEWO, OM_HUSTAWKA_L  # noqa: E402,F401

DB_AUTO, DB_AUTO_H = 860, 190  # auto Buffettów parkuje na prawo od ścieżki: tył auta przy ścieżce, dach — blat do rachunków
DB_ZA_Y = PASY["postoj"][1] - 6  # stopy za autem (po stronie domu)
DB_PROG = DROGA_Y - 12 - 214  # próg domu na trawniku (skala 0,34; jak w „b_pytanie”)
DB_W_X, DB_W_H = 836, 230  # Warren za autem, przy tylnej części dachu (kartony stoją na przedniej)
DB_S_X, DB_S_H = 800, 218  # żona wysiada przed Warrenem
DB_C_X, DB_C_H, DB_Y_X, DB_Y_H = 742, 140, 704, 130  # córka i syn wysiadają z tyłu
DB_ZONA_STOP = (614, 622)  # żona z lampą zatrzymuje się na ścieżce
DB_DZIECI_STOP = ((676, 556), (640, 568))  # córka i syn na ścieżce przed żoną (cięcie na »Omaha«)
DB_SERWETKA_X = 822  # serwetka na tylnej części dachu auta
KLUCZE_CHWYT = (0.29, 0.1)  # klucze trzymane za obręcz kółka (w środku kółka jest dziurka)
DB_TABLICZKA = (470, 528)  # tabliczka „$31,500” — to samo miejsce i ta sama tabliczka co w haku (omaha_sc, palik)


def db_skala(y):
    """Skala lalki idącej w głąb trawnika: 1 za autem, 0,34 w progu domu (ta sama perspektywa ścieżki co w „b_pytanie”)."""
    return lerp(1.0, 78 / 230, clamp((DB_ZA_Y - y) / (DB_ZA_Y - DB_PROG)))


def db_rzad(st, t, nazwa, y):
    """Rząd lalki na trawniku: za autem albo na trawniku — głębiej (wyżej w kadrze) wcześniej w kolejności rysowania,
    zawsze przed młodym drzewem i huśtawką (P.droga + 0,004…0,005)."""
    if y > 650:
        return rzad(st, t, f"za autem: {nazwa}", PASY["postoj"][0] - 0.006)
    return rzad(st, t, f"trawnik: {nazwa}", P.droga + 0.0062 + 0.00004 * (y - 500))


def db_hustawka(tt, siada):
    """Kąt huśtawki (°) w chwili tt od początku „dom_b”: od 1. klatki pusta kołysze się na wietrze, od `siada` córka się
    huśta — wahania rosną."""
    a = 5 * math.sin(tt * 2.2)
    if tt > siada:
        a = lerp(a, 17 * math.sin((tt - siada) * 3.3), ease(pr(tt, siada, 1.0)))
    return a


def db_auto(st, t, x, jedzie=0.0, silnik=0.0):
    """Auto Buffettów (1958: gołębi błękit, kremowy dach) na pasie postoju, na przedniej części dachu dwa kartony jeden na
    drugim (tylna zostaje wolna — Warren liczy na niej na serwetce); jedzie — podskakuje na
    jezdni, silnik — drży na postoju („jakby chciało jechać”). Zwraca y wierzchu dachu."""
    p, y = PASY["postoj"]
    y -= 2.5 * abs(math.sin(t * 13)) * jedzie + 0.9 * abs(math.sin(t * 37)) * silnik
    rot = 0.35 * math.sin(t * 29) * silnik
    u = K.uk(st, t)
    u.put("auto Buffettów", J.auto51(3), x, y, p, "pojazd", h=DB_AUTO_H, anchor=(0.5, 1.0), rot=rot, shadow=(4, 6, 8, 0.35))
    k = DB_AUTO_H / J.AUTO51[1]
    # cień pod podwoziem (między kołami): za karoserią, ale przed rodziną za autem — nie widać pod autem nóg wysiadających
    plama(st, x + (40 - 260) * k, y - (200 - 160) * k, x + (490 - 260) * k, y - 2, p - 0.001, (58, 58, 62))
    dach = y - (J.AUTO51[1] - 40) * k
    for n, (dx, dy, v, r) in enumerate(((37, 0, 0, -1.0), (34, 44, 2, 1.5))):
        u.put(f"karton na dachu {n + 1}", J.karton(v), x + dx, dach - dy + 1, p + 0.001 + 0.0002 * n, "rzecz", h=48, anchor=(0.5, 1.0),
              rot=r + rot, shadow=(2, 3, 3, 0.3))
    return dach


def db_idzie(t, trasa):
    """Położenie na trasie [(chwila, x, y), …] w chwili t (odcinki z łagodnym startem i hamowaniem) i czy postać idzie."""
    if t <= trasa[0][0]:
        return trasa[0][1], trasa[0][2], False
    for (t0, x0, y0), (t1, x1, y1) in zip(trasa, trasa[1:]):
        if t < t1:
            g = ease(pr(t, t0, t1 - t0))
            return lerp(x0, x1, g), lerp(y0, y1, g), (x0, y0) != (x1, y1)
    return trasa[-1][1], trasa[-1][2], False


def db_wysiada(t, t0):
    """Wysiadanie drugą stroną: lalka wynurza się zza auta (sink 1 → 0)."""
    return 1 - ease(pr(t, t0, 0.3))


# trasy (czas od początku „dom_b”): żona i dzieci obchodzą tył auta i idą ścieżką; w „cena_znasz” żona wraca do auta
DB_T_ZONA = [(2.8, DB_S_X, DB_ZA_Y), (3.6, 616, DB_ZA_Y), (4.5, *DB_ZONA_STOP)]
DB_T_CORKA = [(2.65, DB_C_X, DB_ZA_Y), (3.35, 596, DB_ZA_Y), (4.6, *DB_DZIECI_STOP[0])]
DB_T_SYN = [(2.75, DB_Y_X, DB_ZA_Y), (3.45, 574, DB_ZA_Y), (4.7, *DB_DZIECI_STOP[1])]


def db_rodzina(st, t, tt, sied, t_om, warren_przod=None, warren_tyl=None, warren_lean=0.0, zona=None):
    """Rodzina Buffettów w dniu przeprowadzki (tt — czas od początku „dom_b”; sied — deska huśtawki (x, y, kąt);
    t_om — chwila »Omaha« na osi „dom_b”: dzieci rzucają kartony i biegną do huśtawki). zona — dict z kluczami trasa,
    flip, przod (gag w „cena_znasz”). Zwraca szkielety (warren, zona, corka, syn) i miejsca rzuconych kartonów."""
    u = K.uk(st, t)
    out = {}
    # Warren: wysiada za przednią szybą, przeciąga się, patrzy na dom; potem rachunki na dachu
    sink = db_wysiada(tt, 2.35)
    przeciaga = _plateau(tt, 2.75, 0.4, 0.15)
    out["w"] = K.lalka(st, t, "Warren", "wb_warren3", DB_W_X, DB_W_H, rzad=db_rzad(st, t, "Warren", DB_ZA_Y), y=DB_ZA_Y, flip=-1,
                       sink=sink, wejscie=False, lean=warren_lean - 3 * przeciaga,
                       przod=warren_przod if warren_przod is not None else 8 + 150 * przeciaga,
                       tyl=warren_tyl if warren_tyl is not None else 4 + 150 * przeciaga)
    # żona: wysiada, z lampą przy piersi (przednia dłoń) i kluczami w tylnej obchodzi tył auta i staje na ścieżce
    zt = zona or {}
    x, y, idzie = db_idzie(tt, zt.get("trasa", DB_T_ZONA))
    fl = zt.get("flip", -1 if tt < 4.65 else 1)  # na ścieżce odwraca się: Warren nie idzie
    h = DB_S_H * db_skala(y)
    s = K.lalka(st, t, "żona", "wb_susie", x, h, rzad=db_rzad(st, t, "żona", y), y=y, flip=fl, sink=db_wysiada(tt, 2.45), wejscie=False,
                hop=5 * idzie, lean=1.2 * math.sin(tt * 1.6), przod=lambda s_, f=fl: (s_["x"] + 14 * f * s_["h"] / DB_S_H, s_["yy"] - 0.5 * s_["h"]),
                tyl=zt.get("tyl", 8))
    out["s"] = s
    if s is not None:
        rzecz(st, t, "lampa w dłoni żony", J.lampka58(), s, 64 * h / DB_S_H, chwyt=(0.5, 0.5))
        if zt.get("klucze", True):
            rzecz(st, t, "klucze w dłoni żony", J.klucze58(), s, 18 * h / DB_S_H, chwyt=KLUCZE_CHWYT, reka="tyl", z=-0.04)
    # dzieci: wysiadają z tyłu z kartonami, idą ścieżką przed matką; na »Omaha« rzucają kartony i biegną do huśtawki
    kartony = []
    for nazwa, key, hb, trasa, sl_, dx_h, v in (("córka", "wb_corka", DB_C_H, DB_T_CORKA, 0, 20, 0), ("syn", "wb_syn", DB_Y_H, DB_T_SYN, 1, -38, 1)):
        t_rzut = t_om + 0.08 + 0.06 * sl_
        cel = (sied[0] + dx_h, OM_DRZEWO[1] + 4 + 3 * sl_)
        t_bieg1 = t_rzut + 0.58 + 0.08 * sl_
        tr = trasa + [(t_rzut + 0.06, *trasa[-1][1:]), (t_bieg1, *cel)]
        x, y, idzie = db_idzie(tt, tr)
        h = hb * db_skala(y)
        biegnie = t_rzut < tt < t_bieg1
        fl = -1 if tt < t_bieg1 + 0.1 or sl_ == 0 else 1
        k_x = (trasa[-1][1] + 6 * fl, trasa[-1][2] + 2)
        kartony.append((nazwa, v, k_x, t_rzut))
        siedzi = sl_ == 0 and tt >= t_bieg1 + 0.25  # córka siada na huśtawce
        if siedzi:
            hs = hb * db_skala(cel[1])
            sx_, sy_, sa_ = sied
            szk = K.lalka(st, t, nazwa, key, sx_, hs, rzad=db_rzad(st, t, nazwa, cel[1]), y=K.y_siedzi(key, hs, sy_ - 4), flip=1, siedzi=True,
                          wejscie=False, lean=-sa_, przod=(lambda s_, z_=sied: (z_[0] + 14 + 6 * math.sin(math.radians(-z_[2])), sy_ - 40 * hs / 81)), tyl=150)
        else:
            wsiada = sl_ == 0 and tt >= t_bieg1  # chwyta liny i podskakuje na deskę
            przod = (lambda s_, f=fl: (s_["x"] + 18 * f * s_["sc"] * 3, s_["yy"] - 0.42 * s_["h"])) if tt < t_rzut else (60 + 80 * wsiada if biegnie or wsiada else 10)
            szk = K.lalka(st, t, nazwa, key, x, h, rzad=db_rzad(st, t, nazwa, y), y=y, flip=fl, sink=db_wysiada(tt, 2.5 + 0.05 * sl_),
                          wejscie=False, hop=(9 if biegnie else 4) * idzie + 6 * _bump(tt, t_bieg1 + 0.12, 0.12) * wsiada,
                          lean=(-6 * fl if biegnie else 0.0), przod=przod, tyl=(-30 if biegnie else 4))
        out["c" if sl_ == 0 else "y"] = szk
        if szk is not None and tt < t_rzut:
            rzecz(st, t, f"karton w rękach: {nazwa}", J.karton(v), szk, 34 * h / hb, chwyt=(0.5, 0.35))
    return out, kartony


def db_kartony_rzucone(st, t, tt, kartony):
    """Kartony rzucone przez dzieci na ścieżkę: spadają i zostają na trawniku."""
    u = K.uk(st, t)
    for nazwa, v, (kx, ky), t_rzut in kartony:
        if tt < t_rzut:
            continue
        g = ease(pr(tt, t_rzut, 0.16))
        sk = db_skala(ky)
        u.put(f"karton rzucony: {nazwa}", J.karton(v), kx, ky - 16 * sk * (1 - g) - 10 * sk * math.sin(math.pi * g), db_rzad_p(ky) + 0.0003, "rzecz",
              h=34 * sk * (DB_C_H if nazwa == "córka" else DB_Y_H) / 140, anchor=(0.5, 1.0), rot=lerp(0, 8 if nazwa == "córka" else -10, g),
              shadow=(2, 3, 3, 0.3))


def db_rzad_p(y):
    return PASY["postoj"][0] - 0.006 if y > 650 else P.droga + 0.0062 + 0.00004 * (y - 500)


def s_dom_b(st, w, t, T):
    """ZWROT (dom). Skok (salon 1956 → ten sam dom w 1958; zawieszka „1958”): dzień przy Farnam Street — ten sam skromny dom,
    obok parterowe domki sąsiadów, w ogródku młode drzewo z huśtawką; od 1. klatki płyną chmury, pusta huśtawka kołysze się
    na wietrze, kamera odjeżdża · z lewej wjeżdża błękitne auto z kremowym dachem, na dachu trzy kartony, i staje za ścieżką
    (»1958«) · rodzina wysiada drugą stroną: Warren W3 przeciąga się i patrzy na dom, żona z lampą i kluczami, dzieci
    z kartonami · »five-bedroom« CIĘCIE (ścieżka i auto): żona i dzieci idą ścieżką do domu, Warren zostaje przy aucie
    i wyjmuje z kieszeni serwetkę i ołówek · »Omaha« CIĘCIE na inny plan (trawnik): dzieci rzucają kartony na ścieżkę
    i biegną do huśtawki, córka wskakuje na deskę, syn ją rozhuśtuje; żona na ścieżce odwraca się do auta."""
    k = "dom_b"
    t_58, t_fi, t_om = sl(k, "1958"), sl(k, "five"), sl(k, "omaha")
    odj = lambda t_: ease_out(pr(t_, 0.0, t_fi))  # noqa: E731
    plany(st, t, k, (None, lambda t_: lerp(740, 690, odj(t_)), lambda t_: lerp(440, 415, odj(t_)), lambda t_: lerp(1.3, 1.04, odj(t_))),
          ("five", 730, 548, 1.7, P.auta), ("omaha", 440, 488, 2.25, P.droga))
    siada = t_om + 0.08 + 0.58 + 0.25 + 0.05
    sied = omaha_sc(st, t, w, pora="dzien", rok=1958, latarnie=False, okna_k=0.0, hustawka=db_hustawka(t, siada))
    podpis(w, t, "1958", 640, 40, t_58 - 0.12, t_fi - t_58 - 0.3)
    xa = lerp(-330, DB_AUTO, ease_out(pr(t, 0.0, 2.2)))
    db_auto(st, t, xa, jedzie=1 - pr(t, 1.6, 0.6), silnik=1 - pr(t, 2.2, 0.35))

    # Warren: po wyjściu wyjmuje serwetkę (przednia dłoń z kieszeni marynarki na dach), potem ołówek i zaczyna liczyć
    t_s0, t_s1, t_o0 = t_fi + 0.3, t_fi + 0.75, t_fi + 0.95
    w_przod = None
    if t >= t_s0 - 0.3:
        def w_przod(s_):
            kiesz = s_["punkt"](185, 300)
            dach = (DB_SERWETKA_X + 10, db_dach_y() - 3)
            if t < t_s0:
                g = ease(pr(t, t_s0 - 0.3, 0.3))
                return w_zasiegu(s_, (lerp(s_["x"] - 20, kiesz[0], g), lerp(s_["yy"] - 0.45 * s_["h"], kiesz[1], g)))
            if t < t_s1:
                g = ease(pr(t, t_s0, t_s1 - t_s0))
                return w_zasiegu(s_, (lerp(kiesz[0], dach[0], g), lerp(kiesz[1], dach[1], g) - 12 * math.sin(math.pi * g)))
            if t < t_o0 + 0.3:
                g = ease(pr(t, t_s1, 0.25)) * (1 - ease(pr(t, t_o0, 0.3)))
                return w_zasiegu(s_, (lerp(dach[0], kiesz[0], 1 - g), lerp(dach[1], kiesz[1], 1 - g)))
            return w_zasiegu(s_, db_pisze(t))
    out, kartony = db_rodzina(st, t, t, sied, t_om, warren_przod=w_przod, warren_lean=4 * ease(pr(t, t_o0, 0.3)))
    db_serwetka_olowek(st, t, t, out["w"], t_s0, t_s1, t_o0)
    db_kartony_rzucone(st, t, t, kartony)
    mrug(st, out["w"], t, 3.05)
    brwi(st, out["s"], t, _plateau(t, 4.7, 1.0, 0.15))
    for key_, t_m in (("c", 2.95), ("y", 3.3)):
        mrug(st, out[key_], t, t_m)
    koniec(st, w, t)


def db_dach_y():
    return PASY["postoj"][1] - (J.AUTO51[1] - 40) * DB_AUTO_H / J.AUTO51[1]


def db_pisze(t):
    """Grafit ołówka na serwetce: krótkie zakrętasy w rzędach (cel przedniej dłoni Warrena)."""
    return (DB_SERWETKA_X + 8 + 7 * math.sin(t * 21), db_dach_y() - 6 + 1.5 * math.sin(t * 7.3))


def db_wiersze(tt):
    """Ile wierszy rachunku jest już na serwetce (tt — czas od początku „dom_b”): co 0,75 s wiersz, trzeci z sumą."""
    return int(clamp((tt - 4.4) / 0.75, 0, 3))


def db_serwetka_olowek(st, t, tt, szw, t_s0, t_s1, t_o0, serwetka_do=None, olowek_do=None):
    """Serwetka: z kieszeni w dłoni na dach (leży płasko, przybywa na niej wierszy); ołówek w dłoni Warrena od t_o0 (t, tt —
    czas ujęcia i czas od początku „dom_b”). serwetka_do — od tej chwili serwetki na dachu nie ma (zabiera ją żona);
    olowek_do — od tej chwili ołówek leży na dachu (Warren dostał klucze)."""
    if szw is None:
        return
    u = K.uk(st, t)
    p_d = PASY["postoj"][0] + 0.0016
    if t_s0 <= t < t_s1:
        rzecz(st, t, "serwetka", J.serwetka(0), szw, 26, chwyt=(0.2, 0.5))
    elif t >= t_s1 and (serwetka_do is None or t < serwetka_do):
        u.put("serwetka", J.serwetka(db_wiersze(tt)), DB_SERWETKA_X, db_dach_y() + 1, p_d, "rzecz", w=46, sy=0.42, anchor=(0.5, 1.0), rot=-2,
              shadow=(1, 2, 2, 0.3))
    if olowek_do is not None and t >= olowek_do:
        g = ease(pr(t, olowek_do, 0.15))
        u.put("ołówek", J.olowek58(), DB_SERWETKA_X + 22, db_dach_y() - 3 * (1 - g), p_d + 0.0002, "rzecz", h=22, anchor=(0.5, 0.5),
              rot=lerp(-30, -84, g), shadow=(1, 2, 2, 0.3))
    elif t >= t_o0:
        rzecz(st, t, "ołówek", J.olowek58(), szw, 22, chwyt=(0.5, 0.95), rot=-30)


def s_cena_znasz(st, w, t, T):
    """Ciąg „dom_b” (ten sam dzień przy domu; chmury płyną, córka huśta się na huśtawce, syn ją rozhuśtuje): od 1. klatki
    kamera szarpnięciem doskakuje do Warrena — za autem pisze ołówkiem rachunek na serwetce położonej na dachu · »already«
    stawia kreskę i pisze sumę, unosi brwi; żona z lampą wraca ścieżką do auta · »price« CIĘCIE: z góry spada tabliczka
    „$31,500” (ta sama co w haku, w tym samym miejscu) i wbija się w trawnik, kamera drga od uderzenia · po kwestii GAG:
    żona zabiera mu serwetkę spod ołówka i wkłada w dłoń klucze — ołówek upada na dach, Warren ogląda klucze i mruga."""
    k = "cena_znasz"
    T0 = _UJ["dom_b"][5]
    tt = t + T0
    t_al, t_pr = sl(k, "already"), sl(k, "price")
    t_g = po_kw(k, 0.0)
    t_om = sl("dom_b", "omaha")
    t_fi = sl("dom_b", "five")
    siada = t_om + 0.08 + 0.58 + 0.25 + 0.05
    t_wbija = t_pr + 0.16  # tabliczka uderza w trawnik
    trzes = 6 * _bump(t, t_wbija + 0.03, 0.1) * math.sin(t * 90)  # kamera drga od uderzenia
    szarp = lambda t_: back(clamp(pr(t_, 0.0, 0.26)), 1.4)  # noqa: E731
    plany(st, t, k, (None, lambda t_: lerp(812, 830, szarp(t_)), lambda t_: lerp(512, 500, szarp(t_)), lambda t_: lerp(2.0, 2.65, szarp(t_)), P.auta),
          ("price", 640, lambda t_: 474 + trzes, 2.1, 0.7))
    sied = omaha_sc(st, t, w, pora="dzien", rok=1958, latarnie=False, okna_k=0.0, hustawka=db_hustawka(tt, siada))
    db_auto(st, t, DB_AUTO)

    # tabliczka „$31,500”: spada z góry i wbija się w trawnik (plan tuż za trawnikiem, jak w haku), chwieje się
    if t >= t_pr:
        g = pr(t, t_pr, t_wbija - t_pr)
        y_ = lerp(-260, DB_TABLICZKA[1], g * g)
        chw = 7 * math.exp(-5 * max(0.0, t - t_wbija)) * math.sin(max(0.0, t - t_wbija) * 26)
        K.uk(st, t).put("tabliczka $31,500", J.tabliczka_palik(), DB_TABLICZKA[0], y_ + 10 * _bump(t, t_wbija + 0.04, 0.08), P.droga - 0.003,
                        "rzecz", h=170, anchor=(0.5, 1.0), rot=chw, shadow=(3, 4, 6, 0.3))

    # gag: żona przy aucie zabiera serwetkę i wkłada Warrenowi klucze
    t_wraca0, t_wraca1 = 1.15, 2.45
    t_siega, t_zamiana = t_g + 0.16, t_g + 0.36
    t_odciaga = t_zamiana + 0.32
    serw = (DB_SERWETKA_X - 2, db_dach_y() - 4)
    zona_x = DB_SERWETKA_X - 58

    def z_tyl(s_):
        if t < t_siega:
            return w_zasiegu(s_, (s_["x"] + 14, s_["yy"] - 0.34 * s_["h"]), "tyl")
        if t < t_zamiana:  # dłoń dochodzi do serwetki i chwilę na niej leży
            g = ease(pr(t, t_siega, t_zamiana - 0.07 - t_siega))
            return w_zasiegu(s_, (lerp(s_["x"] + 14, serw[0], g), lerp(s_["yy"] - 0.34 * s_["h"], serw[1], g)), "tyl")
        g = ease(pr(t, t_zamiana + 0.04, 0.3))
        return w_zasiegu(s_, (lerp(serw[0], s_["x"] + 30, g), lerp(serw[1], s_["yy"] - 0.62 * s_["h"], g) - 10 * math.sin(math.pi * g)), "tyl")

    def w_przod(s_):
        if t < t_al - 0.12 or t_al + 0.3 <= t < t_zamiana:
            return w_zasiegu(s_, db_pisze(tt))
        if t < t_al + 0.3:  # unosi ołówek nad serwetką, liczy w myślach
            return w_zasiegu(s_, (DB_SERWETKA_X + 2, db_dach_y() - 4 - 18 * _plateau(t, t_al - 0.12, 0.42, 0.1)))
        g = ease(pr(t, t_zamiana + 0.06, 0.3))  # dostał klucze: unosi je przed oczy
        twarz = s_["punkt"](150, 150)
        return w_zasiegu(s_, (lerp(serw[0] + 10, twarz[0] - 34, g), lerp(serw[1], twarz[1] + 30, g)))

    out, kartony = db_rodzina(st, t, tt, sied, t_om, warren_przod=w_przod, warren_lean=4.0,
                              zona=dict(trasa=[(t_wraca0 + T0, *DB_ZONA_STOP), (t_wraca1 + T0, zona_x, DB_ZA_Y)], flip=1, tyl=z_tyl,
                                        klucze=t < t_zamiana))
    szw, zs = out["w"], out["s"]
    db_serwetka_olowek(st, t, tt, szw, -1, -1, -1, serwetka_do=t_zamiana, olowek_do=t_zamiana)
    if zs is not None and t >= t_zamiana:  # serwetka w dłoni żony
        rzecz(st, t, "serwetka w dłoni żony", J.serwetka(3), zs, 24, chwyt=(0.3, 0.3), reka="tyl", z=-0.04)
    if szw is not None and t >= t_zamiana:
        rzecz(st, t, "klucze w dłoni Warrena", J.klucze58(), szw, 18, chwyt=KLUCZE_CHWYT)
    if szw is not None and zs is not None and t_zamiana - 0.05 <= t < t_zamiana:
        K.uk(st, t).kontakt((*zs["tyl"]["dlon"], zs["p"]), (*serw, zs["p"]), "żona: dłoń przy serwetce", 10.0)
    db_kartony_rzucone(st, t, tt, kartony)
    brwi(st, szw, t, _plateau(t, t_al - 0.1, 0.55, 0.1) + _plateau(t, t_zamiana + 0.1, 0.6, 0.1))
    mrug(st, szw, t, t_zamiana + 0.5)
    mrug(st, szw, t, t_zamiana + 0.72)
    brwi(st, zs, t, _plateau(t, t_zamiana + 0.05, 0.6, 0.12))
    mrug(st, out["c"], t, 0.8)
    koniec(st, w, t)


# ---------- akt II: przędzalnia Berkshire Hathaway w New Bedford, zima 1962 (berkshire, niedopalek) ----------
from papier import CY  # noqa: E402
from scena import NB_X, NB_Y, P_NB, nb_sc, nb_szyld_sruby, nb_wylot  # noqa: E402,F401

NB_W_X, NB_W_H = 443, 240  # Warren W3 w kapeluszu pod lewą śrubą szyldu
NB_BELA_H = 92
NB_BELE = ((562, 650), (652, 650))  # dolne bele w bramie (środek, dół); górna leży na nich
NB_BELA_GORA = (607, 650 - 0.87 * NB_BELA_H)
NB_BELA_STOP = 896  # górna bela po stoczeniu się (x środka)
NB_BELA_P = P.droga + 0.003
NB_SRUBA_H = 26
NB_SRUBA_LEZY = (540, 664)  # śruba po odbiciu od kapelusza leży na chodniku (plan chodnika)
NB_SZYLD_KAT = -7.0  # szyld po przekrzywieniu (° — lewy koniec opadł)


def na_plan(st, x, y, p1, p2):
    """Punkt (x, y) planu p1 przeniesiony na plan p2 tak, żeby w kadrze tej klatki leżał w tym samym miejscu."""
    c = st.cam
    sx, sy = c.screen(x, y, p1)
    g = c.mag(p2)
    return (CX + p2 * ((sx - CX + c.ox) / (p2 * g) - (CX - c.X)), CY + p2 * ((sy - CY + c.oy) / (p2 * g) - (CY - c.Y)))


def nb_szyld_kat(t, t_bk):
    """Przechył szyldu: na »Berkshire« lewa śruba wyrywa się z muru, szyld opada lewym końcem i chwieje się na prawej."""
    if t < t_bk:
        return 0.0
    d = t - t_bk
    return NB_SZYLD_KAT * back(pr(t, t_bk, 0.28), 2.2) + 1.6 * math.sin(d * 13) * math.exp(-d * 3.2) * (d > 0.28)


def nb_otwor(kat):
    """Lewy otwór szyldu (gdzie tkwi wyrwana śruba) po obrocie o kąt wokół prawej śruby — plan szyldu."""
    (lx, ly), (rx, ry) = nb_szyld_sruby()
    a = math.radians(kat)
    dx, dy = lx - rx, ly - ry
    return rx + dx * math.cos(a) - dy * math.sin(a), ry + dx * math.sin(a) + dy * math.cos(a)


def nb_bela(t, t_st):
    """Górna bela: na »struggling« stacza się z dwóch dolnych przez prawą, spada na próg i toczy się w prawo po chodniku.
    Zwraca (x, y dołu, obrót °, kurz 0..1 przy lądowaniu, toczy się)."""
    r = NB_BELA_H / 2
    gx, gy = NB_BELA_GORA
    (px, py) = NB_BELE[1]
    t0 = t_st + 0.12
    if t < t0:
        return gx, gy, 0.0, 0.0, False
    # łuk po prawej beli: środek po okręgu promienia 2r wokół jej środka
    a0 = math.atan2((gy - r) - (py - r), gx - px)
    if t < t0 + 0.34:
        a = lerp(a0, math.radians(-38), ease(pr(t, t0, 0.34)))
        cx, cy = px + 2 * r * math.cos(a), (py - r) + 2 * r * math.sin(a)
        return cx, cy + r, (cx - gx) / r * 57.3, 0.0, True
    a = math.radians(-38)
    x1, y1 = px + 2 * r * math.cos(a), (py - r) + 2 * r * math.sin(a) + r
    t1 = t0 + 0.34
    if t < t1 + 0.18:  # spada na próg
        f = pr(t, t1, 0.18)
        cx = x1 + 70 * f
        return cx, lerp(y1, py, f * f), (cx - gx) / r * 57.3, 0.0, True
    t2 = t1 + 0.18
    x2 = x1 + 70
    f = ease_out(pr(t, t2, 0.75))
    cx = lerp(x2, NB_BELA_STOP, f)
    hop = 10 * math.sin(math.pi * pr(t, t2, 0.16))
    kolys = 2.5 * math.sin((t - t2 - 0.75) * 12) * math.exp(-(t - t2 - 0.75) * 4) if t > t2 + 0.75 else 0.0
    return cx, py - hop, (cx - gx) / r * 57.3 + kolys, _bump(t, t2 + 0.05, 0.35), f < 1


def nb_bele(st, t, t_st):
    """Niesprzedane bele w bramie: dwie na progu, trzecia na nich (na »struggling« stacza się, za nią kurz)."""
    for x, y in NB_BELE:
        st.put(J.bela_nb(0), x, y, NB_BELA_P, h=NB_BELA_H, anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.35))
    cx, cy, rot, kurz, toczy = nb_bela(t, t_st)
    x_lad = nb_bela(t_st + 0.12 + 0.34 + 0.18, t_st)[0]
    if cx > x_lad:  # toczy się po chodniku i rozwija za sobą pas płótna
        plama(st, x_lad, cy - 5, cx, cy, NB_BELA_P + 0.0005, (222, 210, 182))
    st.put(J.bela_nb(0), cx, cy - NB_BELA_H / 2, NB_BELA_P + 0.001, h=NB_BELA_H, anchor=(0.5, 0.5), rot=rot, shadow=(3, 4, 6, 0.35))
    for j in range(5):  # kurz spod beli: przy lądowaniu i w toczeniu
        f = ((t - t_st) * 1.7 + j / 5) % 1.0
        a = max(kurz, 0.6 * toczy * (t > t_st + 0.64))
        if a > 0:
            st.put(Z0.prop("kulka"), cx - 30 - 50 * f + 12 * math.sin(j * 2.1), cy - 8 - 34 * f, NB_BELA_P + 0.002, h=18 + 40 * f,
                   anchor=(0.5, 0.5), alpha=0.55 * a * (1 - f), tint=(0.74, 0.7, 0.62), shadow=None)
    return cx, cy


def palce(st, szk, n, t_in=1.0):
    """Liczenie na palcach: nad przednią dłonią prostuje się n palców (wąskie listki w barwie skóry, wachlarzem)."""
    if szk is None or n <= 0:
        return
    j = _jedn(szk)
    hx, hy = szk["przod"]["dlon"]
    for i in range(n):
        k = t_in if i == n - 1 else 1.0
        a = math.radians(-27 + 18 * i) * szk["flip"]
        L = 26 * j * (0.3 + 0.7 * k)
        bx, by = hx + math.sin(a) * 9 * j, hy - math.cos(a) * 9 * j  # nasada palca na brzegu dłoni
        x, y = bx + math.sin(a) * L * 0.5, by - math.cos(a) * L * 0.5
        st.put(Z0.prop("kulka"), x, y, szk["p"], h=L, sx=8 * j / L, anchor=(0.5, 0.5), rot=math.degrees(a), tint=SKORA,
               shadow=(1, 2, 2, 0.3), z=0.09)


def nb_uderzenie(st, x, y, p, t, t0, dl=0.24, r=30):
    """Stuk: krótkie promienie rozchodzą się wokół punktu uderzenia i gasną."""
    if not t0 <= t < t0 + dl:
        return
    f = (t - t0) / dl
    for kat in (-150, -110, -70, -30):
        a = math.radians(kat)
        r0, r1 = r * (0.5 + 0.6 * f), r * (1.0 + 0.9 * f)
        st.line([(x + math.cos(a) * r0, y + math.sin(a) * r0), (x + math.cos(a) * r1, y + math.sin(a) * r1)], p, width=3.4,
                color=(250, 240, 210), alpha=1 - f)


def s_berkshire(st, w, t, T):
    """ZWROT (młyn). Skok (dom w Omaha 1958 → New Bedford 1962; zawieszka „New Bedford, 1962”): zima, długa ceglana hala
    przędzalni, nad dachem kominy — od 1. klatki dym kładzie się na wietrze, w oknach stukają czółenka krosien, kamera
    najeżdża; Warren W3 w kapeluszu, z teczką, wchodzi w kadr z lewej i staje pod lewą śrubą szyldu (»1962«) · »cheap«
    CIĘCIE (zbliżenie): liczy na palcach i kiwa głową · »struggling« CIĘCIE (brama): z trzech niesprzedanych bel w bramie
    górna stacza się i wytacza na chodnik w kłębach kurzu · »Berkshire« lewa śruba wyrywa się z muru, szyld „BERKSHIRE
    HATHAWAY” opada lewym końcem i chwieje się na prawej śrubie · gag po kwestii: śruba wysuwa się z szyldu i stuka
    Warrena w kapelusz; Warren przysiada, mruga i pociera kapelusz."""
    k = "berkshire"
    t_62, t_ch, t_st, t_bk = sl(k, "nineteen"), sl(k, "cheap"), sl(k, "struggling"), sl(k, "berkshire")
    t_g = po_kw(k, 0.3)
    naj = lambda t_: ease_out(pr(t_, 0.0, t_ch))  # noqa: E731
    plany(st, t, k, (None, lambda t_: lerp(640, 560, naj(t_)), lambda t_: lerp(360, 400, naj(t_)), lambda t_: lerp(1.0, 1.15, naj(t_))),
          ("cheap", 450, 575, 2.2), ("struggling", 600, 500, 1.45))
    kat = nb_szyld_kat(t, t_bk)
    nb_sc(st, t, w, szyld_rot=kat)
    podpis(w, t, "New Bedford, 1962", 640, 40, t_62 - 0.12, t_ch - t_62 - 0.3)
    nb_bele(st, t, t_st)
    u = K.uk(st, t)

    # Warren: wchodzi z lewej (od 1. klatki w marszu), staje pod lewą śrubą szyldu
    idzie = pr(t, 0.0, 1.6)
    x = lerp(-70, NB_W_X, 1 - (1 - idzie) ** 2)
    krok = (idzie < 1) * (1 - ease(pr(t, 1.25, 0.35)))
    # liczy na palcach (»cheap«): przednia dłoń przed piersią, co 0,3 s prostuje się kolejny palec; potem kiwa głową
    t_p = [t_ch + 0.1 + 0.3 * i for i in range(4)]
    liczy = ease(pr(t, t_ch - 0.05, 0.2)) * (1 - ease(pr(t, t_st - 0.2, 0.25)))
    kiwa = 3.0 * (_bump(t, t_p[-1] + 0.4, 0.12) + _bump(t, t_p[-1] + 0.68, 0.12))
    patrzy = -4 * ease(pr(t, t_bk + 0.1, 0.3))  # odchyla się i patrzy na szyld
    stuk = t_g + 0.3  # chwila, gdy śruba trafia w kapelusz (dokładnie liczona niżej)
    traf = _bump(t, stuk + 0.06, 0.12)
    pociera = pr(t, stuk + 0.3, 0.2)
    lean = 3 * krok + kiwa + patrzy * (1 - pociera) - 2 * traf

    def nie_przy_barku(s_, c):
        """Droga dłoni z dołu na kapelusz mija bark: cel nie bliżej barku, niż sięga zgięta ręka."""
        bx, by = s_["bark_przod"]
        lo = abs(s_["L"][0] - s_["L"][1]) + 1.0
        d = math.hypot(c[0] - bx, c[1] - by)
        return c if d >= lo or d == 0 else (bx + (c[0] - bx) * lo / d, by + (c[1] - by) * lo / d)

    def przod(s_):
        spocz = spocz_dloni(s_, -12 * math.sin(t * 9) * krok)
        pierś = s_["punkt"](222, 300)
        if liczy > 0:
            return w_zasiegu(s_, (lerp(spocz[0], pierś[0], liczy), lerp(spocz[1], pierś[1], liczy)))
        if pociera > 0:
            kap = s_["punkt"](166, 44)
            cel = (kap[0] + 6 * math.cos(t * 15), kap[1] + 3 * math.sin(t * 15))
            return nie_przy_barku(s_, w_zasiegu(s_, (lerp(spocz[0], cel[0], pociera), lerp(spocz[1], cel[1], pociera))))
        return spocz

    s = K.lalka(st, t, "Warren", "wb_warren3k", x, NB_W_H, flip=1, lean=lean, sink=0.05 * traf, hop=7 * krok,
                przod=przod, tyl=10 * math.sin(t * 9) * krok, wejscie=False)
    rzecz(st, t, "teczka", J.teczka_nb(), s, 60, chwyt=(0.5, 0.05), reka="tyl", z=-0.04)
    n = sum(t >= tp for tp in t_p)
    if liczy > 0.5 and n:
        palce(st, s, n, ease(pr(t, t_p[n - 1], 0.12)))
    mrug(st, s, t, 2.2)
    mrug(st, s, t, stuk + 0.05)
    mrug(st, s, t, stuk + 0.3)

    # śruba: po »Berkshire« tkwi w lewym otworze szyldu, po kwestii wysuwa się, spada na kapelusz i odskakuje na chodnik
    p_sz, p_sr = P_NB + 0.004, P.lalki + 0.02
    if t >= t_bk:
        ox, oy = nb_otwor(kat)
        if t < t_g:  # wyrwana z muru, wisi w szyldzie
            st.put(J.sruba(), ox, oy, p_sz, h=NB_SRUBA_H, anchor=(0.5, 0.15), rot=kat - 8 * ease(pr(t, t_g - 0.5, 0.5)), shadow=(2, 3, 3, 0.4))
        else:
            sx0, sy0 = na_plan(st, ox, oy, p_sz, p_sr)
            kap = s["punkt"](160, 34)
            g = 2600.0
            d_spad = math.sqrt(max(1e-4, 2 * (kap[1] - sy0) / g))
            if t < t_g + d_spad:
                f = (t - t_g) / d_spad
                st.put(J.sruba(), lerp(sx0, kap[0], f), sy0 + 0.5 * g * (t - t_g) ** 2, p_sr, h=NB_SRUBA_H, anchor=(0.5, 1.0),
                       rot=kat + 40 * f, shadow=(2, 3, 3, 0.4))
            else:  # odbija się od kapelusza w górę i w prawo (przed twarzą nie przelatuje) i spada na chodnik
                lx, ly = na_plan(st, *NB_SRUBA_LEZY, P.droga + 0.004, p_sr)
                vy0 = -320.0
                d_odb = (-vy0 + math.sqrt(vy0 * vy0 + 2 * g * (ly - kap[1]))) / g
                tau = t - (t_g + d_spad)
                if tau < d_odb:
                    bx = kap[0] + (lx - kap[0]) * tau / d_odb
                    by = kap[1] + vy0 * tau + 0.5 * g * tau * tau
                    st.put(J.sruba(), bx, by, p_sr, h=NB_SRUBA_H, anchor=(0.5, 0.5), rot=kat + 40 + 900 * tau, shadow=(2, 3, 3, 0.4))
                else:
                    st.put(J.sruba(), *NB_SRUBA_LEZY, P.droga + 0.004, h=NB_SRUBA_H, anchor=(0.5, 0.5), rot=90, shadow=(2, 2, 2, 0.4))
            nb_uderzenie(st, kap[0], kap[1], p_sr, t, t_g + d_spad)
            gwiazdki(st, s, t, k=_plateau(t, t_g + d_spad + 0.05, 0.5, 0.12), n=3, r=34)
    koniec(st, w, t)


def spocz_dloni(s_, kat):
    """Dłoń przy kącie ręki `kat` (spoczynek w marszu)."""
    return K.U.Uklad.dlon_z_kata(s_, kat)


NB_NIEDOP = (522, 668)  # niedopałek cygara na chodniku (plan chodnika), tli się od 1. klatki
NB_NIEDOP_H = 9


def nb_po_berkshire(st, t):
    """Stan po „berkshire”: bela leży na chodniku, śruba obok Warrena (szyld przekrzywiony stawia nb_sc)."""
    for x, y in NB_BELE:
        st.put(J.bela_nb(0), x, y, NB_BELA_P, h=NB_BELA_H, anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.35))
    r = NB_BELA_H / 2
    x_lad = nb_bela(99.0 + 0.12 + 0.34 + 0.18, 99.0)[0]
    plama(st, x_lad, NB_BELE[1][1] - 5, NB_BELA_STOP, NB_BELE[1][1], NB_BELA_P + 0.0005, (222, 210, 182))  # rozwinięty pas płótna
    st.put(J.bela_nb(0), NB_BELA_STOP, NB_BELE[1][1] - r, NB_BELA_P + 0.001, h=NB_BELA_H, anchor=(0.5, 0.5),
           rot=(NB_BELA_STOP - NB_BELA_GORA[0]) / r * 57.3, shadow=(3, 4, 6, 0.35))
    st.put(J.sruba(), *NB_SRUBA_LEZY, P.droga + 0.004, h=NB_SRUBA_H, anchor=(0.5, 0.5), rot=90, shadow=(2, 2, 2, 0.4))


def nitka_dymu(st, x, y, p, t, k=1.0, dl=46, seed=0):
    """Cienka smużka dymu z tlącego się końca: trzy kłaczki wznoszą się i rozwiewają."""
    for j in range(3):
        f = (t * 0.9 + j / 3 + 0.3 * seed) % 1.0
        st.put(Z0.prop("kulka"), x + 6 * math.sin(f * 7 + j) + 10 * f, y - dl * f, p, h=5 + 12 * f, anchor=(0.5, 0.5),
               alpha=0.7 * k * (1 - f), tint=(0.84, 0.84, 0.86), shadow=None)


def s_niedopalek(st, w, t, T):
    """Ciąg „berkshire” (zbliżenie na Warrena pod szyldem): od 1. klatki dym z kominów, czółenka w oknach, u stóp
    Warrena tli się niedopałek cygara; Warren kończy pocierać kapelusz i dostrzega smużkę dymu · »cigar« CIĘCIE: schyla
    się i podnosi niedopałek z chodnika, ogląda go · »free« CIĘCIE (twarz): zaciąga się — żar rozbłyska — i zanosi
    kaszlem · »throw« CIĘCIE szeroki plan: rzuca niedopałek przez ramię wysokim łukiem — ten wpada prosto w wylot
    wysokiego komina · gag po kwestii: komin się krztusi, bucha czarnym kłębem i kaszle razem z Warrenem."""
    k = "niedopalek"
    t_st, t_cg, t_fr, t_pf, t_th = sl(k, "stocks"), sl(k, "cigar"), sl(k, "free"), sl(k, "puff"), sl(k, "throw")
    t_g = po_kw(k, 0.3)
    plany(st, t, k, (None, 470, 560, 2.1), ("cigar", 480, 585, 2.0), ("free", 455, 522, 2.9), ("throw", 700, 335, 1.0))
    # gag: komin krztusi się (trzy szarpnięcia) i bucha czarnym kłębem
    kaszle_k = [t_g + 0.26 * i for i in range(3)]
    komin_k = max(_bump(t, tk + 0.06, 0.1) for tk in kaszle_k)
    czarny = ease(pr(t, t_g, 0.25)) * (1 - 0.4 * pr(t, t_g + 1.0, 0.6))
    nb_sc(st, t, w, szyld_rot=NB_SZYLD_KAT, komin_kaszel=komin_k, dym_czarny=czarny)
    nb_po_berkshire(st, t)

    # ruch: pociera kapelusz (do 0,5 s) · patrzy w dół na smużkę · schyla się po niedopałek · ogląda · do ust, zaciąga się,
    # kaszle · zamach i rzut przez ramię
    pociera = 1 - ease(pr(t, 0.3, 0.3))
    patrzy = ease(pr(t, t_st, 0.35))
    schyla = ease(pr(t, t_cg + 0.02, 0.38)) * (1 - ease(pr(t, t_cg + 0.62, 0.38)))
    t_chwyt = t_cg + 0.42
    ogl = ease(pr(t, t_cg + 0.62, 0.4)) * (1 - ease(pr(t, t_fr - 0.05, 0.22)))
    usta = ease(pr(t, t_fr - 0.05, 0.22)) * (1 - ease(pr(t, t_th - 0.05, 0.12)))
    zaciaga = _plateau(t, t_pf - 0.1, 0.3, 0.08)
    kaszle_w = [t_pf + 0.3 + 0.24 * i for i in range(3)]
    trzes = sum(_bump(t, tk + 0.05, 0.1) for tk in kaszle_w) + sum(_bump(t, tk + 0.05, 0.1) for tk in kaszle_k)
    zamach = ease(pr(t, t_th - 0.02, 0.22))
    t_rzut = t_th + 0.3
    rzut = ease_out(pr(t, t_rzut - 0.08, 0.16))
    # od 1. klatki: jeszcze oszołomiony po śrubie, otrząsa się jak pies (0,04–0,46 s)
    otrzas = 6 * math.sin(math.pi * pr(t, 0.04, 0.42)) * math.sin(2 * math.pi * 5.5 * (t - 0.04))
    lean = (-3 * patrzy * (1 - schyla) + 4 * patrzy + 24 * schyla + 3 * ogl - 3 * zaciaga + 4 * trzes - 6 * zamach * (1 - rzut)
            + 8 * rzut * (1 - pr(t, t_rzut + 0.4, 0.3)) + otrzas)

    cel_n = na_plan(st, *NB_NIEDOP, P.droga + 0.004, P.lalki)  # niedopałek na chodniku, przeniesiony na plan lalek

    def przod(s_):
        spocz = spocz_dloni(s_, 0)
        if t < 0.6 and pociera > 0:
            kap = s_["punkt"](166, 44)
            cel = (kap[0] + 6 * math.cos(t * 15), kap[1] + 3 * math.sin(t * 15))
            return w_zasiegu(s_, (lerp(spocz[0], cel[0], pociera), lerp(spocz[1], cel[1], pociera)))
        if t < t_cg + 0.62:
            cel = cel_n
            g = ease(pr(t, t_cg + 0.05, 0.37)) * (1 - ease(pr(t, t_chwyt + 0.05, 0.35)))
            return w_zasiegu(s_, (lerp(spocz[0], cel[0], g), lerp(spocz[1], cel[1], g)))
        oko = s_["punkt"](232, 250)
        warga = s_["punkt"](196, 166)
        if t < t_th - 0.05:
            a = w_zasiegu(s_, (lerp(spocz[0], oko[0], ogl), lerp(spocz[1], oko[1], ogl)))
            return w_zasiegu(s_, (lerp(a[0], warga[0] + 4, usta), lerp(a[1], warga[1] + 6, usta)))
        # zamach do tyłu nad ramię, rzut w przód i w górę
        za = s_["punkt"](110, 120)
        przed = s_["punkt"](300, 60)
        if rzut <= 0:
            a = w_zasiegu(s_, (lerp(warga[0], za[0], zamach), lerp(warga[1], za[1], zamach)))
            return a
        g = pr(t, t_rzut + 0.25, 0.5)
        return w_zasiegu(s_, (lerp(lerp(za[0], przed[0], rzut), spocz[0], ease(g)), lerp(lerp(za[1], przed[1], rzut), spocz[1], ease(g))))

    s = K.lalka(st, t, "Warren", "wb_warren3k", NB_W_X, NB_W_H, flip=1, lean=lean, sink=0.22 * schyla, przod=przod, tyl=0, wejscie=False)
    rzecz(st, t, "teczka", J.teczka_nb(), s, 60, chwyt=(0.5, 0.05), reka="tyl", z=-0.04)
    mrug(st, s, t, 0.5)
    mrug(st, s, t, 1.1)
    if zaciaga > 0.5:
        oczy_drzemka(st, s)
    for tk in kaszle_w:
        kaszel(st, s, t, tk, n=1)
    for tk in kaszle_k:
        kaszel(st, s, t, tk, n=1)

    # niedopałek: tli się na chodniku · w dłoni (ogląda, w ustach) · w locie łukiem do wylotu komina
    p_n = P.lalki + 0.02
    if t < t_chwyt:
        st.put(J.niedopalek(), *NB_NIEDOP, P.droga + 0.004, h=NB_NIEDOP_H, anchor=(0.5, 0.9), rot=-6, shadow=(1, 2, 2, 0.4))
        nitka_dymu(st, NB_NIEDOP[0] + 14, NB_NIEDOP[1] - 4, P.droga + 0.004, t)
    elif t < t_rzut:
        hx, hy = s["przod"]["dlon"]
        rot = -20 + 10 * ogl - 10 * usta
        rzecz(st, t, "niedopałek", J.niedopalek(), s, NB_NIEDOP_H, chwyt=(0.3, 0.5), rot=rot)
        zar = 0.35 + 0.65 * zaciaga
        rr = math.radians(rot * s["flip"])
        tx, ty = hx + math.cos(rr) * 0.7 * 37 * NB_NIEDOP_H / 9 * s["flip"], hy + math.sin(rr) * 0.7 * 37 * NB_NIEDOP_H / 9
        st.put(Z0.prop("kulka"), tx, ty, s["p"] + 0.001, h=4 + 3 * zaciaga, anchor=(0.5, 0.5), tint=(1.0, 0.5 + 0.2 * zar, 0.2), alpha=zar,
               shadow=None, z=0.1)
        nitka_dymu(st, tx, ty - 3, s["p"] + 0.001, t, k=1 - zaciaga)
        if zaciaga > 0 or t_pf < t < t_pf + 1.2:  # wypuszczony dym i kaszel: kłąb przed ustami
            ux, uy = s["punkt"](205, 168)
            f = pr(t, t_pf + 0.2, 1.0)
            if f > 0:
                st.put(Z0.prop("kulka"), ux + 40 * f, uy - 20 * f, s["p"] + 0.002, h=14 + 40 * f, anchor=(0.5, 0.5), alpha=0.6 * (1 - f),
                       tint=(0.82, 0.82, 0.84), shadow=None)
    else:
        wx, wy = na_plan(st, *nb_wylot(), P_NB - 0.005, p_n)
        hx, hy = w_zasiegu(s, s["punkt"](300, 60))  # dłoń w chwili wyrzutu
        d = 0.75
        f = pr(t, t_rzut, d)
        if f < 1:
            x = lerp(hx, wx, f)
            y = lerp(hy, wy, f) - 230 * math.sin(math.pi * f) * (1 - 0.3 * f)
            st.put(J.niedopalek(), x, y, p_n, h=15 * (1.0 - 0.3 * f), anchor=(0.5, 0.5), rot=720 * f, shadow=(1, 2, 2, 0.3))
            for i in range(1, 9):  # smuga dymu za niedopałkiem rysuje łuk lotu
                fi = f - 0.035 * i
                if fi > 0:
                    xi = lerp(hx, wx, fi)
                    yi = lerp(hy, wy, fi) - 230 * math.sin(math.pi * fi) * (1 - 0.3 * fi)
                    st.put(Z0.prop("kulka"), xi, yi, p_n, h=8 + 2.2 * i, anchor=(0.5, 0.5), alpha=0.75 * (1 - i / 9), tint=(0.9, 0.9, 0.92), shadow=None)
        elif t < t_rzut + d + 0.3:  # iskierka w wylocie
            g = pr(t, t_rzut + d, 0.3)
            st.put(Z0.prop("kulka"), wx, wy - 4, p_n, h=8 + 10 * g, anchor=(0.5, 0.5), tint=(1.0, 0.7, 0.3), alpha=1 - g, shadow=None)
    koniec(st, w, t)


# ---------- gabinet prezesa 1964 (akt 2c) ----------

from scena import gb_sc, gb_dym, gb_wentylator, P_GB_BIURKO, P_GB_FOTEL, GB_BIURKO_X, GB_BLAT_Y, GB_FOTEL_X, GB_WENT  # noqa: E402

GB_SIEDZ = STOPY - J.GB_FOTEL[1] + J.GB_FOTEL[2]  # siedzisko fotela (fotel stoi kółkami na linii stóp)
GB_ST_H = 290  # prezes (siedzi)
GB_W_X = 452  # Warren przed biurkiem, z lewej
GB_POPIEL = (742, GB_BLAT_Y + 2)


def gb_meble(st, t, fotel_x=GB_FOTEL_X, fotel_sx=1.0, fotel_dy=0.0):
    """Fotel za prezesem i biurko przed nim z popielniczką; fotel_dy — fotel zjeżdża w dół (tonie)."""
    u = K.uk(st, t)
    fw, fh, _ = J.GB_FOTEL
    u.put("fotel", J.fotel_gb(), fotel_x, STOPY + fotel_dy, P_GB_FOTEL, "mebel", w=fw, anchor=(108 / fw, 1.0), sx=fotel_sx, shadow=(3, 5, 6, 0.3))
    u.put("biurko", J.biurko_gb(), GB_BIURKO_X, STOPY, P_GB_BIURKO, "mebel", w=J.GB_BIURKO[0], anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.35))
    st.put(J.popielniczka_gb(), *GB_POPIEL, P_GB_BIURKO + 0.002, w=70, anchor=(0.5, 1.0), shadow=(2, 3, 3, 0.3))
    return gb_wentylator(st, t, GB_WENT[0], GB_BLAT_Y + 2, P_GB_BIURKO + 0.003, h=GB_WENT[1])


def gb_prezes(st, t, przod=20, tyl=0, lean=0.0, cygaro=True, cygaro_rot=-10, wejscie=False, lift=0.0, dx=0.0, siedzi=True):
    """Prezes w fotelu za biurkiem (zwrócony w lewo, do gości); cygaro w przedniej dłoni tli się i dymi. Wstaje: siedzi=False
    i lift — tułów wyżej, nogi stoją za blatem (biurko je zasłania); dx — krok wzdłuż biurka."""
    s = K.lalka(st, t, "prezes", "wb_stanton", GB_FOTEL_X - 12 + dx, GB_ST_H, y=K.y_siedzi("wb_stanton", GB_ST_H, GB_SIEDZ),
                siedzi=siedzi, nogi=STOPY, flip=-1, lean=lean, przod=przod, tyl=tyl, wejscie=wejscie, lift=lift)
    if cygaro and s is not None:
        rzecz(st, t, "cygaro", J.rek("cygaro"), s, 13, chwyt=(0.3, 0.5), rot=cygaro_rot)
        hx, hy = s["przod"]["dlon"]
        a = math.radians(cygaro_rot * s["flip"])
        L = 0.7 * 120 * 13 / 26
        tx, ty = hx + math.cos(a) * L * s["flip"], hy + math.sin(a) * L * s["flip"] * s["flip"]
        st.put(Z0.prop("kulka"), tx, ty, s["p"] + 0.001, h=4, anchor=(0.5, 0.5), tint=(1.0, 0.55, 0.2), alpha=0.8, shadow=None, z=0.1)
        nitka_dymu(st, tx, ty - 2, s["p"] + 0.001, t, k=1.0, dl=60)
    return s


def gb_klab_przejscie(st, t, t1=0.9):
    """Łącznik z „niedopalek”: czarny dym komina wypełnia kadr i rzednie, jaśniejąc w szary dym cygara; wentylator na
    biurku od 1. klatki zwiewa go w lewo."""
    k = 1 - ease(pr(t, 0.05, t1))
    if k <= 0:
        return
    jas = ease(pr(t, 0.0, t1))
    for j in range(9):
        x = 140 + 140 * j + 30 * math.sin(j * 2.3) - (520 + 60 * (j % 3)) * t
        y = 360 + 160 * math.sin(j * 1.7) - 90 * t
        st.put(Z0.prop("kulka"), x, y, P.rekwizyty + 0.01, h=520 - 40 * (j % 3), sx=1.4, anchor=(0.5, 0.5), alpha=0.95 * k,
               tint=(lerp(0.18, 0.7, jas), lerp(0.17, 0.69, jas), lerp(0.18, 0.68, jas)), shadow=None)


def klab_z_ust(st, szk, t, t0, dl=1.2, h=40, dx=-1):
    """Kłąb dymu wypuszczony z ust w chwili t0: rośnie, wznosi się, płynie w stronę dx, rzednie."""
    f = pr(t, t0, dl)
    if szk is None or not 0 < f < 1:
        return
    x, y = szk["punkt"](205, 166)
    st.put(Z0.prop("kulka"), x + dx * 50 * f, y - 40 * f, szk["p"] + 0.003, h=h * (0.4 + 1.2 * f), sx=1.3, anchor=(0.5, 0.5),
           alpha=0.7 * (1 - f), tint=(0.86, 0.86, 0.88), shadow=None)


def kolko_dymu(st, x, y, p, t, t0, dl=1.6, r=14, dx=-90):
    """Kółko dymu: elipsa płynie w stronę dx, rośnie i rzednie."""
    f = pr(t, t0, dl)
    if not 0 < f < 1:
        return
    cx, cy, rr = x + dx * f, y - 30 * f, r * (1 + 1.4 * f)
    pts = [(cx + rr * 0.6 * math.cos(a / 12 * math.pi), cy + rr * math.sin(a / 12 * math.pi)) for a in range(25)]
    st.line(pts, p, width=4.5 * (1 - 0.4 * f), color=(214, 212, 210), alpha=0.8 * (1 - f))


def s_stanton(st, w, t, T):
    """Skok (New Bedford, zima 1962 → gabinet prezesa przędzalni, 1964; łącznik: czarny dym komina wypełnia kadr i rzednie
    w szary dym cygara; zawieszka „1964”): gabinet z dębową boazerią, za wewnętrznym oknem od 1. klatki chodzą krosna,
    mosiężny wentylator na biurku obraca głowę i rozgania dym · prezes W kamizelce, siwy, w wysokim bordowym fotelu za
    mahoniowym biurkiem zaciąga się cygarem i wypuszcza kłąb (»1964«); Warren W3 w kapeluszu, z teczką, stoi przed biurkiem
    i krztusi się dymem · »mill's boss« CIĘCIE (prezes): zawieszka „Seabury Stanton”, prezes puszcza kółko dymu w stronę
    Warrena · »sell« CIĘCIE na inny plan (obaj): prezes wskazuje cygarem na Warrena, dźga nim powietrze · »shares« Warren
    przekłada teczkę do przedniej ręki i przyciska ją do piersi, unosi brwi."""
    k = "stanton"
    t_64, t_mb, t_sl, t_sh = sl(k, "nineteen"), sl(k, "mill's"), sl(k, "sell"), sl(k, "shares")
    naj = lambda t_: ease_out(pr(t_, 0.0, t_mb))  # noqa: E731
    plany(st, t, k, (None, lambda t_: lerp(700, 760, naj(t_)), lambda t_: lerp(400, 440, naj(t_)), lambda t_: lerp(1.12, 1.3, naj(t_))),
          ("mill's", 800, 465, 1.9), ("sell", 640, 480, 1.38))
    gb_sc(st, t, w)
    gb_meble(st, t)
    gb_dym(st, t, gestosc=1.0 + 1.5 * (1 - ease(pr(t, 0.6, 2.0))))
    podpis(w, t, "1964", 640, 40, t_64 - 0.12, t_mb - t_64 - 0.3)
    podpis(w, t, "Seabury Stanton", 640, 40, t_mb + 0.05, t_sl - t_mb - 0.4)

    # prezes: zaciąga się (do ust) i wypuszcza kłąb · rozparty · na »mill's boss« zaciąga się i puszcza kółko · na »sell«
    # wskazuje cygarem na Warrena i dźga nim powietrze na »sell« i »shares«
    t_kolko = t_mb + 0.55
    do_ust = max(_plateau(t, -0.2, 0.55, 0.25), _plateau(t, t_kolko - 0.45, 0.3, 0.15))
    wskaz = ease(pr(t, t_sl - 0.1, 0.22))
    dzga = 8 * (_bump(t, t_sl + 0.15, 0.12) + _bump(t, t_sh + 0.05, 0.12))
    lean_p = -4 * ease(pr(t, 0.7, 0.5)) * (1 - wskaz) + 9 * wskaz + 0.6 * dzga

    def p_przod(s_):
        spocz = s_["punkt"](238, 330)  # dłoń z cygarem oparta przed brzuchem
        usta = s_["punkt"](196, 172)
        cel = (lerp(spocz[0], usta[0] + 6 * s_["flip"], do_ust), lerp(spocz[1], usta[1] + 4, do_ust))
        if wskaz > 0:
            przod = (s_["x"] - 150 - dzga, s_["yy"] - 0.62 * s_["h"])
            cel = (lerp(cel[0], przod[0], wskaz), lerp(cel[1], przod[1], wskaz))
        return w_zasiegu(s_, cel)

    sp = gb_prezes(st, t, przod=p_przod, tyl=lambda s_: s_["punkt"](150, 340), lean=lean_p, cygaro_rot=lerp(-10, 6, wskaz))
    klab_z_ust(st, sp, t, 0.45, dl=1.4, h=70)
    if sp is not None:
        ux, uy = sp["punkt"](205, 166)
        kolko_dymu(st, ux - 8, uy, sp["p"] + 0.003, t, t_kolko, dl=1.4, r=12, dx=-150)
    mrug(st, sp, t, 1.9)
    brwi(st, sp, t, _plateau(t, t_sl, 1.4, 0.15))

    # Warren: krztusi się dymem · na »shares« przekłada teczkę do przedniej ręki i przyciska ją do piersi
    t_prz = t_sh - 0.25
    tul = ease(pr(t, t_prz + 0.12, 0.25))

    def w_przod(s_):
        spocz = spocz_dloni(s_, 8)
        bok = s_["punkt"](180, 420)
        piers = s_["punkt"](200, 300)
        if t < t_prz:
            return spocz
        g = ease(pr(t, t_prz - 0.15, 0.27))
        a = (lerp(spocz[0], bok[0], g), lerp(spocz[1], bok[1], g))
        return w_zasiegu(s_, (lerp(a[0], piers[0], tul), lerp(a[1], piers[1], tul)))

    def w_tyl(s_):
        bok = s_["punkt"](170, 430)
        if t < t_prz - 0.15:
            return K.U.Uklad.dlon_z_kata(s_, 0, "tyl")
        g = ease(pr(t, t_prz - 0.15, 0.2))
        spocz = K.U.Uklad.dlon_z_kata(s_, 0, "tyl")
        piers = s_["punkt"](186, 312)
        a = (lerp(spocz[0], bok[0], g), lerp(spocz[1], bok[1], g))
        return w_zasiegu(s_, (lerp(a[0], piers[0], tul), lerp(a[1], piers[1], tul)), reka="tyl")

    kaszle = 3 * (_bump(t, 1.75, 0.1) + _bump(t, 1.97, 0.1))
    s = K.lalka(st, t, "Warren", "wb_warren3k", GB_W_X, NB_W_H, flip=1, lean=kaszle - 3 * tul, przod=w_przod, tyl=w_tyl, wejscie=False)
    if t < t_prz:
        rzecz(st, t, "teczka", J.teczka_nb(), s, 60, chwyt=(0.5, 0.05), reka="tyl", z=-0.04)
    else:
        rzecz(st, t, "teczka", J.teczka_nb(), s, 60, chwyt=(0.4, 0.02 + 0.43 * tul), reka="przod", z=0.08)  # u = 0,4: lewy słupek rączki, nie jej otwór
    kaszel(st, s, t, 1.7, n=2)
    mrug(st, s, t, 3.4)
    brwi(st, s, t, _plateau(t, t_sh, 2.0, 0.15))
    gb_klab_przejscie(st, t)
    koniec(st, w, t)


UM_TAB = (622, GB_BLAT_Y)  # tabliczka „$11.50” staje na blacie po stronie Warrena
UM_TAB_H = 46
UM_W_X = (500, 520)  # Warren: krok do biurka na »Eleven«, drugi krok — do brzegu blatu przed uściskiem
UM_PREZES_WSTAJE = 60
UM_UCISK = (600, 492)  # uścisk dłoni nad blatem (plan lalek)
UM_TAB_P = P.lalki - 0.003  # tabliczka stoi na blacie za rękami (ręce przy uścisku i stuknięciu idą przed nią)  # o ile unosi się tułów prezesa, kiedy wstaje zza wysokiego biurka


def palce_wachlarz(st, szk, k, drzy=0.0, t=0.0):
    """Zmiażdżone palce rozkładają się wachlarzem nad przednią dłonią: pięć spłaszczonych palców, od złożonych (k=0) do
    szerokiego wachlarza (k=1, z przestrzeleniem przy back); drzy — drżenie palców."""
    if szk is None or k <= 0:
        return
    j = _jedn(szk)
    hx, hy = szk["przod"]["dlon"]
    for i in range(5):
        a = math.radians((-80 + 40 * i) * k + drzy * 7 * math.sin(t * 40 + i * 1.7)) * szk["flip"]
        L = (46 + 10 * (i == 2) - 8 * (i in (0, 4))) * j
        bx, by = hx + math.sin(a) * 6 * j, hy - math.cos(a) * 6 * j
        x, y = bx + math.sin(a) * L * 0.5, by - math.cos(a) * L * 0.5
        st.put(Z0.prop("kulka"), x, y, szk["p"], h=L, sx=15 * j / L, anchor=(0.5, 0.5), rot=math.degrees(a), tint=SKORA,
               shadow=(1, 2, 2, 0.3), z=0.09)


def s_umowa(st, w, t, T):
    """Ciąg „stanton” (gabinet prezesa): od 1. klatki wentylator mieli dym cygara, za szybą chodzą krosna; kamera
    szarpnięciem doskakuje do Warrena, który robi krok ku biurku z teczką przy piersi · »Eleven and a half« CIĘCIE (obaj
    nad biurkiem): z góry spada tabliczka „$11.50” i staje na blacie z hukiem, Warren stuka w nią palcem na »half« ·
    prezes unosi brwi, zaciąga się, wypuszcza dym na tabliczkę i kiwa głową · »Fine« CIĘCIE (prezes): odkłada cygaro do
    popielniczki i podnosi się zza biurka, kamera jedzie za jego ręką · »deal« uścisk dłoni nad wysokim biurkiem: prezes
    przechyla się nad blatem, Warren sięga na palcach; prezes potrząsa trzy razy i miażdży mu palce · gag po kwestii:
    kamera szarpnięciem do dłoni Warrena — zmiażdżone palce rozkładają się jak wachlarz i drżą."""
    k = "umowa"
    t_el, t_hf, t_fn, t_dl = sl(k, "eleven"), sl(k, "half"), sl(k, "fine"), sl(k, "deal")
    t_g = po_kw(k, 0.05)
    t_land = t_el + 0.2  # tabliczka uderza o blat
    t_puf = t_hf + 0.25  # prezes zaciąga się
    t_odklada = t_fn + 0.42  # cygaro leży w popielniczce
    t_wst = t_odklada - 0.05  # prezes wstaje
    t_puszcza = t_dl + 0.56  # koniec uścisku
    t_wach = t_puszcza + 0.1

    szarp0 = lambda t_: back(clamp(pr(t_, 0.0, 0.26)), 1.4)  # noqa: E731
    jazda = lambda t_: ease(pr(t_, t_wst + 0.15, t_dl - t_wst - 0.35))  # noqa: E731
    szarp1 = lambda t_: back(clamp(pr(t_, t_puszcza + 0.02, 0.26)), 1.4)  # noqa: E731
    wh = {}

    def kx(t_):
        return lerp(lerp(800, 676, jazda(t_)), wh.get("x", 560), szarp1(t_))

    def ky(t_):
        return lerp(lerp(432, 460, jazda(t_)), wh.get("y", 470), szarp1(t_))

    def km(t_):
        return lerp(lerp(1.85, 1.5, jazda(t_)), 2.9, szarp1(t_))

    # dłoń Warrena w gagu (cel kamery) — z poprzedniej klatki nie bierzemy: liczymy z pozycji, którą dłoń zajmie
    wh["x"], wh["y"] = 556, 470
    plany(st, t, k, (None, lambda t_: lerp(640, 545, szarp0(t_)), lambda t_: lerp(480, 440, szarp0(t_)), lambda t_: lerp(1.38, 1.9, szarp0(t_))),
          ("eleven", 690, 452, 1.42), ("fine", kx, ky, km))
    gb_sc(st, t, w)
    went = gb_meble(st, t)  # noqa: F841
    gb_dym(st, t, gestosc=1.0)

    # tabliczka „$11.50”: spada z góry (nad kadrem) na blat, podskakuje i chwieje się
    g = pr(t, t_el, t_land - t_el)
    ty = lerp(-260, UM_TAB[1], g * g) - 10 * _bump(t, t_land + 0.07, 0.07)
    chw = 6 * math.exp(-5 * max(0.0, t - t_land)) * math.sin(max(0.0, t - t_land) * 24) * (t > t_land)
    stuki = [t_hf - 0.3, t_hf + 0.02]
    chw += sum(2.5 * _bump(t, s_ + 0.04, 0.08) for s_ in stuki)
    K.uk(st, t).put("tabliczka $11.50", J.tabliczka("$11.50", 60), UM_TAB[0], ty + 3, UM_TAB_P, "rzecz", h=UM_TAB_H,
                    anchor=(0.5, 1.0), rot=chw, shadow=(3, 4, 5, 0.35))
    nb_uderzenie(st, UM_TAB[0], UM_TAB[1] - 4, UM_TAB_P, t, t_land, r=40)

    # ---- prezes ----
    wstaje = ease(pr(t, t_wst, 0.5))
    opusc = ease(pr(t, 0.0, 0.4))  # opuszcza cygaro wycelowane w Warrena (koniec „stanton”)
    do_ust = _plateau(t, t_puf - 0.3, 0.35, 0.2)
    kiwa = 3 * (_bump(t, t_hf + 0.95, 0.12) + _bump(t, t_hf + 1.2, 0.12))
    reka_u = ease(pr(t, t_wst + 0.3, t_dl - t_wst - 0.3))  # wyciąga rękę nad biurkiem
    pompa = (t_dl <= t < t_puszcza) * math.sin((t - t_dl) / (t_puszcza - t_dl) * 3 * 2 * math.pi)
    miazdzy = _plateau(t, t_dl + 0.1, t_puszcza - t_dl - 0.1, 0.08)
    # lalka zwrócona w lewo: ujemny lean — pochyla się do przodu (ku Warrenowi), dodatni — odchyla się w fotelu
    lean_p = (lerp(9, 3, opusc) * (1 - wstaje) + 3 * _bump(t, t_land + 0.05, 0.15) - kiwa - 6 * wstaje * (1 - reka_u)
              - 30 * reka_u * (1 - ease(pr(t, t_puszcza, 0.4))) + 4 * ease(pr(t, t_puszcza + 0.1, 0.4)))
    ucisk = (UM_UCISK[0] + 3 * pompa, UM_UCISK[1] + 8 * pompa)
    popiel_p = na_plan(st, GB_POPIEL[0] + 6, GB_POPIEL[1] - 8, P_GB_BIURKO + 0.003, P.lalki)

    def p_przod(s_):
        spocz = s_["punkt"](238, 330)
        wskaz = (s_["x"] - 150, s_["yy"] - 0.62 * s_["h"])
        cel = (lerp(wskaz[0], spocz[0], opusc), lerp(wskaz[1], spocz[1], opusc))
        usta = s_["punkt"](196, 172)
        cel = (lerp(cel[0], usta[0] - 6, do_ust), lerp(cel[1], usta[1] + 4, do_ust))
        odk = _plateau(t, t_fn + 0.05, t_odklada - t_fn + 0.05, 0.3)
        cel = (lerp(cel[0], popiel_p[0], odk), lerp(cel[1], popiel_p[1], odk))
        if reka_u > 0:
            puszcza = ease(pr(t, t_puszcza, 0.35))
            u_ = (lerp(ucisk[0], spocz[0], puszcza), lerp(ucisk[1], spocz[1], puszcza))
            cel = (lerp(cel[0], u_[0], reka_u), lerp(cel[1], u_[1], reka_u))
        return w_zasiegu(s_, cel)

    sp = gb_prezes(st, t, przod=p_przod, tyl=lambda s_: s_["punkt"](150, 340), lean=lean_p, cygaro=t < t_odklada,
                   cygaro_rot=lerp(6, -10, opusc), lift=UM_PREZES_WSTAJE * wstaje, dx=-60 * wstaje, siedzi=wstaje < 0.5)
    if t >= t_odklada:  # cygaro w popielniczce, dalej się tli
        cx, cy = GB_POPIEL[0] + 6, GB_POPIEL[1] - 8
        st.put(J.rek("cygaro"), cx, cy, P_GB_BIURKO + 0.003, h=13, anchor=(0.3, 0.5), rot=10, sx=-1, shadow=(1, 2, 2, 0.3))
        nitka_dymu(st, cx - 22, cy - 4, P_GB_BIURKO + 0.003, t, dl=60)
    klab_z_ust(st, sp, t, t_puf + 0.2, dl=1.3, h=60)
    mrug(st, sp, t, t_land + 0.03)
    mrug(st, sp, t, t_g + 0.6)
    brwi(st, sp, t, _plateau(t, t_land + 0.1, 1.1, 0.12))

    # ---- Warren ----
    k1 = ease(pr(t, 0.05, 0.4))
    k2 = ease(pr(t, t_fn + 0.7, 0.4))
    x = lerp(lerp(GB_W_X, UM_W_X[0], k1), UM_W_X[1], k2)
    krok = _bump(t, 0.25, 0.2) + _bump(t, t_fn + 0.9, 0.2)
    stuka = sum(_bump(t, s_, 0.12) for s_ in stuki)
    pokaz = _plateau(t, t_land + 0.05, t_hf + 0.35 - t_land, 0.25)
    siega = ease(pr(t, t_dl - 0.45, 0.4)) * (1 - ease(pr(t, t_puszcza, 0.12)))
    do_twarzy = ease(pr(t, t_puszcza, 0.18))
    zbol = miazdzy
    palce_k = back(clamp(pr(t, t_wach, 0.3)), 1.6)

    def w_przod(s_):
        spocz = spocz_dloni(s_, 8 - 14 * krok)
        tab = na_plan(st, UM_TAB[0] - 36, UM_TAB[1] - UM_TAB_H - 2 + 6 * stuka, UM_TAB_P, P.lalki)  # stuka w górny brzeg
        cel = (lerp(spocz[0], tab[0], pokaz), lerp(spocz[1], tab[1], pokaz))
        cel = (lerp(cel[0], ucisk[0], siega), lerp(cel[1], ucisk[1], siega))
        twarz = s_["punkt"](250, 60)  # dłoń uniesiona przed twarzą, nad tabliczką
        cel = (lerp(cel[0], twarz[0], do_twarzy), lerp(cel[1], twarz[1], do_twarzy))
        return w_zasiegu(s_, cel)

    piers = lambda s_: s_["punkt"](200, 300)  # noqa: E731
    s = K.lalka(st, t, "Warren", "wb_warren3k", x, NB_W_H, flip=1, lean=-3 + 3 * krok + 4 * pokaz + 6 * siega + 3 * do_twarzy,
                lift=10 * siega, sink=0.03 * zbol, hop=4 * krok, przod=w_przod, tyl=piers, wejscie=False)
    rzecz(st, t, "teczka", J.teczka_nb(), s, 60, chwyt=(0.5, 0.45), reka="tyl", z=0.08)
    if zbol > 0.3:
        oczy_drzemka(st, s)
        usta_otwarte(st, s, 0.5 * zbol)
    if t >= t_dl + 0.1 and t < t_puszcza:
        nb_uderzenie(st, ucisk[0], ucisk[1], P.lalki + 0.01, t, t_dl + 0.12, dl=0.3, r=26)
    palce_wachlarz(st, s, palce_k, drzy=1 - pr(t, t_wach + 0.3, 0.9), t=t)
    brwi(st, s, t, _plateau(t, t_wach, 1.5, 0.12))
    mrug(st, s, t, t_land + 0.02)
    koniec(st, w, t)

# ---------------------------------------------------------------- akt II: list prezesa w biurze w Omaha, 1964

L64_MASZ_X = 830  # maszyna do pisania (w 1952 stała przy 890; Warren pisze na niej na stojąco)
L64_W_X = 700
L64_SZPARA = (155, 575)  # szpara na listy w drzwiach (plan ściany)
L64_LAD = (788, B64_BLAT)  # koperta ląduje przy klawiszach i opiera się o maszynę
L64_NOZ = (782, B64_BLAT - 1)  # nożyk leży na blacie
L64_KOP_W = 40  # koperta w kadrze (76 × 38 → 40 × 20)
L64_LIST_H = 104


def b64_rok(st, rok):
    """Kartka kalendarza z rokiem na namalowanym nagłówku „1952”."""
    k0, l0, _, _ = J.B64_KALENDARZ
    st.put(J.kalendarz64_rok(rok), k0, l0, P_B64 + 0.0005, w=100, anchor=(0.0, 0.0), shadow=None)


CZ_X, CZ_H = 932, 64  # czajnik na elektrycznej płytce, na prawo od maszyny (od 1964; w 1952 go nie było)
CZ_HZ = 3.0  # gwizd czajnika pulsuje 3 razy na sekundę (para z uszu Warrena w tym samym rytmie)


def czajnik_puls(t, t0):
    return 0.55 + 0.45 * abs(math.sin(math.pi * CZ_HZ * (t - t0)))


def czajnik_b64(st, t, u, p, gwizd=0.0, t0=0.0, para_k=0.0):
    """Emaliowany czajnik na elektrycznej płytce (lampka świeci). gwizd 0..1 (od t0) — pokrywka podskakuje, gwizdek drży,
    z gwizdka bije para w lewo i w górę, przy gwizdku kreski dźwięku; para_k — cienka nitka pary, zanim zagwiżdże.
    Zwraca otwór gwizdka (x, y)."""
    k = CZ_H / J.CZAJNIK[1]
    st.put(J.plytka64(), CZ_X + 6, B64_BLAT, p, w=58, anchor=(0.5, 1.0), shadow=(2, 3, 4, 0.3))
    g = gwizd * czajnik_puls(t, t0) if gwizd > 0 else 0.0
    hop = 2.2 * g * abs(math.sin(2 * math.pi * 2 * CZ_HZ * (t - t0)))
    by = B64_BLAT - 9 - hop
    rot = 1.6 * g * math.sin((t - t0) * 53)
    u.put("czajnik", J.czajnik64(), CZ_X, by, p + 0.0005, "rzecz", h=CZ_H, anchor=(0.5, 0.96), rot=rot, shadow=(2, 3, 4, 0.3))

    def pk(sx, sy):
        return CZ_X + (sx - 55) * k, by + (sy - 96) * k
    lx, ly = pk(*J.CZAJNIK_POKR)
    unies = 3.5 * g * abs(math.sin(2 * math.pi * 2 * CZ_HZ * (t - t0) + 0.9))
    st.put(J.pokrywka64(), lx, ly + 2 - unies, p + 0.0006, h=16 * k, anchor=(0.5, 14 / 16), rot=9 * g * math.sin((t - t0) * 41),
           shadow=None)
    dx_, dy_ = pk(*J.CZAJNIK_DZIOB)
    grot = -135 + 12 * g * math.sin((t - t0) * 71)
    st.put(J.gwizdek64(), dx_, dy_, p + 0.0007, h=12 * k * 1.3, anchor=(0.2, 0.5), rot=grot, shadow=None)
    ox, oy = dx_ + 11 * k * 1.3 * math.cos(math.radians(grot)), dy_ + 11 * k * 1.3 * math.sin(math.radians(grot))
    if para_k > 0 and gwizd <= 0:
        para(st, t, ox, oy, p + 0.0008, n=3, wys=40, szer=5, okres=1.3, alpha=0.3 * para_k, seed=4, h=7)
    if gwizd > 0:
        for j in range(7):  # strumień pary z gwizdka: w lewo i w górę, rośnie i rzednie
            f = ((t - t0) / 0.5 + j / 7) % 1.0
            if t - t0 < f * 0.5:
                continue
            a = g * (1 - f)
            st.put(Z0.prop("kulka"), ox - 70 * f - 3 * (j % 3), oy - 34 * f - 30 * f * f, p + 0.0008, h=6 + 22 * f, anchor=(0.5, 0.5),
                   alpha=min(0.85, 0.9 * a), tint=(1.0, 1.0, 1.0), shadow=None)
        for i_ in range(3):  # kreski gwizdu nad gwizdkiem
            r_ = 9 + 6 * i_ + 3 * ((t - t0) * 6 % 1)
            pts = [(ox + r_ * math.cos(math.radians(a_)), oy + r_ * math.sin(math.radians(a_))) for a_ in range(-150, -60, 15)]
            st.line(pts, p + 0.0009, width=1.6, color=(60, 44, 34), alpha=0.8 * g * (1 - i_ * 0.25))
    return ox, oy


def b64_biurko(st, t, u, masz_x=L64_MASZ_X, czajnik=None):
    """Biurko z boku (szuflada domknięta), maszyna do pisania, wentylator obracający głowicę, czajnik na płytce (czajnik:
    słownik argumentów czajnik_b64); zwraca rząd biurka."""
    rz_b = rzad(st, t, "biurko", P.lalki + 0.016)
    u.put("szuflada", J.szuflada64(), B64_BIURKO_X0 + 2, B64_SZUF_Y, u.p(rz_b) - 0.002, "mebel", w=200, anchor=(0.0, 0.0), shadow=(2, 3, 4, 0.3))
    u.put("biurko", J.biurko64(), B64_BIURKO_X0, STOPY, u.p(rz_b), "mebel", w=J.B64_BIURKO[0], anchor=(0.0, 1.0), shadow=(4, 6, 8, 0.35))
    u.put("maszyna do pisania", J.maszyna64(), masz_x, B64_BLAT + 2, u.p(rz_b) + 0.001, "rzecz", w=122, anchor=(0.5, 1.0), shadow=(2, 3, 4, 0.3))
    czajnik_b64(st, t, u, u.p(rz_b) + 0.001, **(czajnik or {}))
    wentylator(st, t, 1012, B64_BLAT + 2, u.p(rz_b) + 0.002)
    return rz_b


def rzecz_przed(st, t, nazwa, spr, szk, h, p, chwyt=(0.5, 0.2), rot=0.0, reka="przod", napis=False, z=0.0, sy=1.0):
    """Rzecz w dłoni narysowana na planie p bliżej widza (list przed maszyną do pisania): punkt chwytu przeniesiony na plan p
    tak, żeby w kadrze leżał w dłoni, a wysokość przeliczona — rzecz ma w kadrze ten sam rozmiar co na planie lalki."""
    if szk is None:
        return None
    u = K.uk(st, t)
    hx, hy = szk[reka]["dlon"]
    x, y = na_plan(st, hx, hy, szk["p"], p)
    h_ = h * st.cam.mag(szk["p"]) / st.cam.mag(p)
    sx = szk["flip"]
    if napis and szk["flip"] < 0:
        chwyt, sx = (1 - chwyt[0], chwyt[1]), 1
    u.put(nazwa, spr, x, y, p, "rzecz", h=h_, anchor=chwyt, rot=rot * szk["flip"], sx=sx, sy=sy, z=z)
    u.dotyka(nazwa, (hx, hy, szk["p"]), f"{nazwa}: w dłoni", 3.0)
    return hx, hy


def brwi_gniew(st, szk, k=1.0):
    """Zmarszczone brwi (złość): kreski nad oczami opadają ku nasadzie nosa (k 0..1)."""
    if szk is None or k <= 0:
        return
    for u_, v_, s_ in ((137, 124, 1), (171, 122, -1)):
        a = szk["punkt"](u_ - 11 * s_, v_ - 18)
        b = szk["punkt"](u_ + 11 * s_, v_ - 18 + 7 * k)
        st.line([a, b], szk["p"] + 0.0005, width=max(1.6, 3.6 * szk["sc"] * 1.6), color=(54, 36, 28), alpha=min(1.0, 3 * k))


def s_list(st, w, t, T):
    """ZWROT. Skok kierunkiem (koperta z gabinetu prezesa leci w prawo — tu wpada z lewej): małe biuro w Omaha, 1964
    (kalendarz „1964”); od 1. klatki wentylator obraca głowicę, Warren W3 pisze na stojąco na maszynie, kamera najeżdża ·
    »written offer« klapka szpary w drzwiach odskakuje, koperta wystrzeliwuje łukiem przez pokój nad głową Warrena i
    ląduje mu przy klawiszach · »arrived« Warren chwyta nożyk i jednym ruchem rozcina kopertę, pasek papieru odfruwa,
    nożyk ląduje na blacie, Warren wyjmuje złożony list i rozkłada go przed sobą · »three-eighths« CIĘCIE (zbliżenie):
    w liście „$11 3/8” — Warren przysuwa list do okularów i marszczy brwi; list zaczyna mu drżeć w ręce."""
    k = "list"
    t_wr, t_ar, t_th = sl(k, "written"), sl(k, "arrived"), sl(k, "three")
    t_wyl = t_wr - 0.04  # koperta wyskakuje ze szpary
    t_lad = t_wr + 0.46  # ląduje przy klawiszach
    t_chw = t_lad + 0.16  # Warren chwyta kopertę (tylna ręka) i nożyk (przednia)
    t_tnie0, t_tnie1 = t_ar, t_ar + 0.28
    t_rzut = t_tnie1 + 0.06  # nożyk odrzucony na blat
    t_wyj0, t_wyj1 = t_rzut + 0.08, t_rzut + 0.45  # wyjmuje złożony list
    t_rozl = t_wyj1 + 0.16  # list rozłożony
    naj1 = lambda t_: ease_out(pr(t_, 0.0, 1.3))  # noqa: E731  # od 1. klatki najazd na pokój (drzwi zostają w kadrze)
    naj2 = lambda t_: ease(pr(t_, t_lad + 0.05, t_th - t_lad - 0.1))  # noqa: E731  # po wylądowaniu koperty — do Warrena
    plany(st, t, k, (None, lambda t_: lerp(lerp(500, 560, naj1(t_)), 700, naj2(t_)), lambda t_: lerp(440, 430, naj2(t_)),
                     lambda t_: lerp(lerp(1.06, 1.16, naj1(t_)), 1.55, naj2(t_))),
          ("three", 786, 466, 3.0))
    biuro64_sc(st, t, w)
    b64_rok(st, "1964")
    u = K.uk(st, t)
    b64_rama(st, u, 0.0)  # dyplom kursu wisi tam, gdzie go w 1952 przybił gwóźdź
    rz_b = b64_biurko(st, t, u)
    p_r = u.p(rz_b) + 0.0015  # rzeczy na blacie

    # klapka szpary odskakuje, kiedy koperta przez nią przelatuje
    kl = _bump(t, t_wyl + 0.05, 0.14)
    sx0, sy0 = L64_SZPARA
    st.put(Z0.prop("kulka"), sx0, sy0 - 5, P_B64 + 0.001, h=14, sx=5.2, sy=1.0 - 0.8 * kl, anchor=(0.5, 0.0), tint=(0.78, 0.64, 0.36),
           shadow=None)

    # koperta: przez szparę, łukiem nad Warrenem, ląduje przy klawiszach i opiera się o maszynę
    kop_h = L64_KOP_W * J.KOPERTA_BH[1] / J.KOPERTA_BH[0]
    if t_wyl <= t < t_lad:
        f = (t - t_wyl) / (t_lad - t_wyl)
        ax, ay = na_plan(st, sx0, sy0, P_B64, p_r)
        bx, by = L64_LAD[0], L64_LAD[1] - kop_h / 2
        x_ = lerp(ax, bx, f)
        y_ = lerp(ay, by, f) - 300 * math.sin(math.pi * f)
        st.put(J.koperta_bh(), x_, y_, p_r, w=L64_KOP_W, anchor=(0.5, 0.5), rot=-720 * f * (1 - 0.15 * f), shadow=(2, 3, 4, 0.35))
    elif t_lad <= t < t_chw:
        d_ = t - t_lad
        rot = -18 * ease_out(clamp(d_ / 0.1)) + 4 * math.exp(-8 * d_) * math.sin(d_ * 30)
        st.put(J.koperta_bh(), L64_LAD[0], L64_LAD[1], p_r, w=L64_KOP_W, anchor=(0.9, 1.0), rot=rot, shadow=(2, 3, 4, 0.35))
    if t_lad <= t < t_lad + 0.2:
        nb_uderzenie(st, L64_LAD[0] - 10, L64_LAD[1] - 12, p_r, t, t_lad, r=26)

    # Warren: pisze na maszynie · podskakuje, kiedy koperta ląduje · bierze kopertę i nożyk, tnie, odrzuca nożyk, wyjmuje list
    klaw = na_plan(st, 800, 482, p_r, P.lalki)
    pisze = 1 - ease(pr(t, t_lad - 0.02, 0.1))
    stuk1 = abs(math.sin(t * 22)) * pisze
    stuk2 = abs(math.sin(t * 22 + 1.6)) * pisze
    wzdryga = _bump(t, t_lad + 0.05, 0.12)
    kop_lad = na_plan(st, L64_LAD[0] - 8, L64_LAD[1] - 12, p_r, P.lalki)
    noz_lad = na_plan(st, L64_NOZ[0] - 18, L64_NOZ[1] - 4, p_r, P.lalki)
    bierze = ease(pr(t, t_chw - 0.12, 0.12))
    trzyma = ease(pr(t, t_chw, 0.16))
    przed = lambda s_: s_["punkt"](236, 232)  # noqa: E731  # koperta przed piersią, na lewo od maszyny
    tnie = ease(pr(t, t_tnie0, t_tnie1 - t_tnie0))
    wyjmuje = ease(pr(t, t_wyj0, t_wyj1 - t_wyj0))
    rozl = ease(pr(t, t_wyj1, t_rozl - t_wyj1))
    czyta = lambda s_: s_["punkt"](300, 150)  # noqa: E731  # list przed twarzą
    blizej = ease(pr(t, t_th + 0.35, 0.3))
    drzy = pr(t, t_th + 0.75, 0.6)
    gniew = ease(pr(t, t_th + 0.2, 0.3))

    def w_tyl(s_):
        k_ = (klaw[0] + 14, klaw[1] + 4 - 5 * stuk2)
        if t < t_chw - 0.12:
            return w_zasiegu(s_, (k_[0], k_[1] - 10 * wzdryga), "tyl")
        a = (lerp(k_[0], kop_lad[0], bierze), lerp(k_[1], kop_lad[1], bierze))
        p_ = przed(s_)
        c = (lerp(a[0], p_[0], trzyma), lerp(a[1], p_[1], trzyma))
        opusc = ease(pr(t, t_wyj1, 0.3))  # z kopertą w dół, kiedy list wyszedł
        spocz = K.U.Uklad.dlon_z_kata(s_, 10, "tyl")
        return w_zasiegu(s_, (lerp(c[0], spocz[0], opusc), lerp(c[1], spocz[1], opusc)), "tyl")

    def w_przod(s_):
        k_ = (klaw[0], klaw[1] - 5 * stuk1)
        if t < t_chw - 0.12:
            return w_zasiegu(s_, (k_[0], k_[1] - 12 * wzdryga))
        a = (lerp(k_[0], noz_lad[0], bierze), lerp(k_[1], noz_lad[1], bierze))
        p_ = przed(s_)
        nad = (p_[0] - 34 + 46 * tnie, p_[1] - 16)  # ostrze idzie wzdłuż górnej krawędzi koperty
        c = (lerp(a[0], nad[0], trzyma), lerp(a[1], nad[1], trzyma))
        if t >= t_rzut:
            wyrzut = _bump(t, t_rzut, 0.08)
            c = (c[0] + 12 * wyrzut, c[1] - 10 * wyrzut)
            z_kop = (p_[0] - 4, p_[1] - 14 - 40 * wyjmuje)  # chwyta list wystający z koperty i wyciąga go w górę
            c = (lerp(c[0], z_kop[0], ease(pr(t, t_rzut + 0.02, 0.1))), lerp(c[1], z_kop[1], ease(pr(t, t_rzut + 0.02, 0.1))))
            cz = czyta(s_)
            cz = (cz[0] - 10 * blizej + 2 * drzy * math.sin(t * 47), cz[1] + 1.5 * drzy * math.sin(t * 61))
            c = (lerp(c[0], cz[0], rozl), lerp(c[1], cz[1], rozl))
        c = w_zasiegu(s_, c)
        bx, by = s_["bark_przod"]  # dłoń z nożykiem przy kopercie tuż przy piersi: nie bliżej barku, niż sięga zgięta ręka
        lo = abs(s_["L"][0] - s_["L"][1]) + 1.0
        d = math.hypot(c[0] - bx, c[1] - by)
        return c if d >= lo or d == 0 else (bx + (c[0] - bx) * lo / d, by + (c[1] - by) * lo / d)

    s = K.lalka(st, t, "Warren", "wb_warren3", L64_W_X, B64_W_H, flip=1, wejscie=False, przod=w_przod, tyl=w_tyl,
                lean=6 * pisze - 3 * wzdryga + 3 * blizej, hop=5 * wzdryga)
    brwi(st, s, t, _plateau(t, t_lad, 0.7, 0.1))
    brwi_gniew(st, s, gniew)
    mrug(st, s, t, 0.9)
    mrug(st, s, t, t_th + 0.1)

    # koperta w tylnej dłoni; nożyk w przedniej, potem na blacie
    if t >= t_chw:
        rzecz(st, t, "koperta", J.koperta_bh(), s, kop_h, chwyt=(0.12, 0.5), reka="tyl", z=0.08, rot=-6 * (1 - trzyma))
        if t_tnie1 - 0.02 <= t < t_tnie1 + 0.5 and s is not None:  # odcięty pasek papieru odfruwa
            f = (t - t_tnie1 + 0.02) / 0.52
            hx, hy = s["tyl"]["dlon"]
            st.line([(hx + 4 + 50 * f + dx_, hy - 11 - 40 * f + 160 * f * f + 3 * math.sin(dx_ * 0.3 + t * 20)) for dx_ in range(0, 32, 4)],
                    s["p"] + 0.002, width=2.2, color=(240, 232, 212), alpha=1 - f * f)
    if t < t_chw:
        st.put(J.nozyk64(), *L64_NOZ, p_r, w=40, anchor=(0.5, 1.0), shadow=(1, 2, 2, 0.35))
    elif t < t_rzut:
        rzecz(st, t, "nożyk", J.nozyk64(), s, 40 * 12 / 64, chwyt=(0.2, 0.5), z=0.1)
    else:  # odrzucony nożyk leci łukiem z dłoni na blat
        g = pr(t, t_rzut, 0.22)
        ax, ay = na_plan(st, *s["przod"]["dlon"], s["p"], p_r) if s is not None and g < 1 else L64_NOZ
        x_ = lerp(ax, L64_NOZ[0], ease_out(g))
        y_ = lerp(ay, L64_NOZ[1], ease_out(g)) - 40 * math.sin(math.pi * g)
        st.put(J.nozyk64(), x_, y_, p_r, w=40, anchor=(0.5, 1.0), rot=-260 * (1 - g), shadow=(1, 2, 2, 0.35))
    # list: złożony wychodzi z koperty, rozkłada się, przed twarzą
    if t >= t_rzut + 0.06 and s is not None:
        sy = lerp(0.3, 1.0, rozl)
        rzecz_przed(st, t, "list", J.list_bh(), s, L64_LIST_H, p_r + 0.003, chwyt=(0.08, 0.3), napis=True, sy=sy)  # złożony: sy
    koniec(st, w, t, extra=(1.02, 1.0, 0.98))


# ---------------------------------------------------------------- akt II: dłuto (gabinet prezesa, 1964)
DL_H = 60  # wielka moneta w kadrze (promień otoku ok. 29 px)
DL_C = (690, GB_BLAT_Y - 8 - DL_H * 96 / 200)  # środek monety stojącej w podstawce na biurku
DL_P = P_GB_BIURKO - 0.002  # rzeczy na biurku za frontem blatu (to, co spada niżej blatu, chowa biurko)
DL_KOP = (636, GB_BLAT_Y + 1)  # koperta stoi otwarta na brzegu biurka, z lewej od podstawki
DL_PREZES_DX = -60  # prezes stoi przy biurku (jak po uścisku w „umowa”)


def iskry(st, x, y, p, t, t0, n=12, dl=0.32, seed=0):
    """Snop iskier z punktu uderzenia: krótkie jasne kreski rozlatują się w górę i na boki, opadają i gasną."""
    f = (t - t0) / dl
    if not 0 <= f < 1:
        return
    r = random.Random(seed)
    for _ in range(n):
        a = math.radians(r.uniform(-170, -10))
        v = r.uniform(140, 320)
        d0, d1 = v * dl * max(0.0, f - 0.12), v * dl * f
        g = 420 * (dl * f) ** 2
        p0 = (x + math.cos(a) * d0, y + math.sin(a) * d0 + g * 0.8)
        p1 = (x + math.cos(a) * d1, y + math.sin(a) * d1 + g)
        st.line([p0, p1], p, width=2.4 * (1 - 0.5 * f), color=(255, 226, 140), alpha=1 - f * f)


def s_dluto(st, w, t, T):
    """Skok równoległy (gabinet w New Bedford, kiedy w Omaha czyta się list): od 1. klatki wentylator mieli dym, za szybą
    chodzą krosna; kamera szarpnięciem doskakuje do biurka — prezes stoi z cygarem w zębach, przystawia dłuto pionowo do
    górnego brzegu wielkiego srebrnego dolara w drewnianej podstawce i bierze zamach młotkiem · »chiseled« uderza: iskry
    (jeszcze dwa razy) · »eighth« CIĘCIE bliżej: ósemka monety odskakuje i brzęczy na blacie; prezes odkłada narzędzia,
    chowa klinik do kieszonki kamizelki, robi krok w lewo · »dollar« wrzuca monetę z wycięciem do koperty · po kwestii
    klepie się po kieszonce i puszcza kółko dymu."""
    k = "dluto"
    t_ch, t_e, t_d = sl(k, "chiseled"), sl(k, "eighth"), sl(k, "dollar")
    t_g = po_kw(k, 0.1)
    uderz = [t_ch + 0.28, t_ch + 0.72, t_ch + 1.08]
    t_klin = t_e + 0.04  # klin odskakuje
    t_odl = t_e + 0.12  # odkłada narzędzia
    t_klin_b, t_kiesz = t_e + 0.42, t_e + 0.72  # bierze klinik z blatu, klinik w kieszonce
    t_mon0, t_mon1 = t_kiesz + 0.12, t_d + 0.12  # przednia dłoń wyjmuje monetę z podstawki, puszcza ją nad kopertą
    szarp0 = lambda t_: back(clamp(pr(t_, 0.0, 0.26)), 1.4)  # noqa: E731
    plany(st, t, k, (None, lambda t_: lerp(640, 724, szarp0(t_)), lambda t_: lerp(440, 436, szarp0(t_)), lambda t_: lerp(1.3, 2.6, szarp0(t_))),
          ("eighth", 704, 468, 2.2))
    gb_sc(st, t, w)
    gb_meble(st, t)
    gb_dym(st, t, gestosc=1.0)
    u = K.uk(st, t)

    R = DL_H * 96 / J.MONETA_W
    kk = DL_H / J.MONETA_W
    st.put(J.podstawka_monety(), DL_C[0], GB_BLAT_Y + 1, DL_P - 0.0005, w=56, anchor=(0.5, 1.0), shadow=(2, 3, 4, 0.3))
    drga = sum(2.0 * _bump(t, ud + 0.02, 0.08) for ud in uderz)
    wbite = 4 * sum(ease(pr(t, ud, 0.05)) for ud in uderz)  # o ile dłuto weszło w monetę
    ostrze = (DL_C[0], DL_C[1] - R + wbite)  # dłuto pionowo na górnym brzegu (linia cięcia klina)
    chwyt_dl = (ostrze[0], ostrze[1] - 62)  # rączka dłuta (dłuto 80 px)
    obuch = (ostrze[0], ostrze[1] - 76)  # koniec rączki — tu trafia młotek
    if t < t_mon0 + 0.1:
        u.put("moneta", J.moneta_wielka(t >= t_klin), DL_C[0] + drga, DL_C[1], DL_P, "rzecz", h=DL_H, anchor=(0.5, 0.5), rot=drga,
              shadow=(2, 3, 4, 0.3))
    x0, y0, x1, y1 = J.klinik_box()
    kl_c0 = (DL_C[0] + ((x0 + x1) / 2 - 100) * kk, DL_C[1] + ((y0 + y1) / 2 - 100) * kk)  # środek klina w monecie
    kl_lez = (734, GB_BLAT_Y - (y1 - y0) * kk / 2 + 3)
    if t_klin <= t < t_klin_b:
        f = pr(t, t_klin, 0.26)
        x_ = lerp(kl_c0[0], kl_lez[0], f)
        y_ = lerp(kl_c0[1], kl_lez[1], f) - 40 * math.sin(math.pi * f) - 5 * _bump(t, t_klin + 0.32, 0.06)
        u.put("klinik", J.klinik_monety(), x_, y_, DL_P, "rzecz", h=(y1 - y0) * kk, anchor=(0.5, 0.5), rot=180 * f, shadow=(2, 3, 4, 0.3))

    # prezes stoi; przednia dłoń trzyma dłuto, tylna młotek (zamach w górę, uderzenie w koniec rączki)
    zamach = 0.0
    for i, ud in enumerate(uderz):
        k_ = 1.0 if i == 0 else 0.7
        zamach = max(zamach, k_ * ease(pr(t, ud - (0.8 if i == 0 else 0.3), (0.62 if i == 0 else 0.22))) * (1 - ease_out(pr(t, ud - 0.06, 0.06))))
    odklada = ease(pr(t, t_odl, 0.2))
    krok = ease(pr(t, t_mon0, 0.3))  # krok w lewo, nad kopertę
    lean_p = -8 * (1 - odklada) + 3 * drga - 3 * krok * (1 - ease(pr(t, t_mon1 + 0.1, 0.3))) + 3 * ease(pr(t, t_g, 0.3))
    m_rot = lerp(-90, -25, zamach)  # młotek: rączka w prawo, obuch w lewo; w zamachu obuch w górę
    a_m = math.radians(m_rot)
    m_dl = 39.2  # od dłoni do środka obucha (młotek 52 px)
    glowa = (obuch[0] + 2, obuch[1] - 9)
    m_reka = (glowa[0] - m_dl * math.sin(math.radians(-90)), glowa[1] + m_dl * math.cos(math.radians(-90)))
    m_reka = (m_reka[0] + 6 * zamach, m_reka[1] - 34 * zamach)

    def p_przod(s_):  # dłuto · odkłada je · klinik z blatu do kieszonki · moneta z podstawki nad kopertę · klepie kieszonkę
        cel = chwyt_dl
        lezy_d = (760, GB_BLAT_Y - 6)
        cel = (lerp(cel[0], lezy_d[0], odklada), lerp(cel[1], lezy_d[1], odklada))
        kl = (kl_lez[0], kl_lez[1])
        kiesz = s_["punkt"](186, 262)
        b = ease(pr(t, t_klin_b - 0.16, 0.16))
        c = (lerp(cel[0], kl[0], b), lerp(cel[1], kl[1], b))
        d = ease(pr(t, t_klin_b + 0.04, t_kiesz - t_klin_b - 0.04))
        c = (lerp(c[0], kiesz[0], d), lerp(c[1], kiesz[1], d))
        m = (DL_C[0] + 10, DL_C[1] - R + 2)
        e = ease(pr(t, t_kiesz + 0.02, t_mon0 - t_kiesz))
        c = (lerp(c[0], m[0], e), lerp(c[1], m[1], e))
        nad = (DL_KOP[0] + 10, DL_KOP[1] - 40)
        g = ease(pr(t, t_mon0 + 0.08, t_mon1 - t_mon0 - 0.08))
        c = (lerp(c[0], nad[0], g), lerp(c[1], nad[1], g))
        klep = 5 * (_bump(t, t_g + 0.15, 0.08) + _bump(t, t_g + 0.4, 0.08))
        h_ = ease(pr(t, t_mon1 + 0.08, 0.3))
        c = (lerp(c[0], kiesz[0], h_), lerp(c[1], kiesz[1] - klep, h_))
        return w_zasiegu(s_, c)

    def p_tyl(s_):  # młotek · odkłada go na blat za sobą · dłoń wraca
        lezy_m = (822, GB_BLAT_Y - 8)
        c = (lerp(m_reka[0], lezy_m[0], odklada), lerp(m_reka[1], lezy_m[1], odklada))
        spocz = s_["punkt"](150, 340)
        e = ease(pr(t, t_odl + 0.25, 0.25))
        return w_zasiegu(s_, (lerp(c[0], spocz[0], e), lerp(c[1], spocz[1], e)), "tyl")

    sp = gb_prezes(st, t, przod=p_przod, tyl=p_tyl, lean=lean_p, cygaro=False, lift=UM_PREZES_WSTAJE, dx=DL_PREZES_DX - 34 * krok, siedzi=False)
    if sp is not None:  # cygaro w zębach: żar i smużka
        ux_, uy_ = sp["punkt"](192, 170)
        st.put(J.rek("cygaro"), ux_, uy_, sp["p"] + 0.002, h=12, anchor=(0.04, 0.5), rot=12, sx=-1, shadow=None)
        nitka_dymu(st, ux_ - 44, uy_ + 6, sp["p"] + 0.002, t, dl=50)
        kolko_dymu(st, ux_ - 6, uy_, sp["p"] + 0.003, t, t_g + 0.55, dl=1.2, r=10, dx=-120)
    brwi_gniew(st, sp, 0.7 * (1 - odklada))
    mrug(st, sp, t, t_e + 0.3)
    mrug(st, sp, t, t_g + 0.45)

    # narzędzia w dłoniach, potem na blacie
    if t < t_odl + 0.2:
        rzecz(st, t, "dłuto", J.dluto(), sp, 14 * 80 / 90, chwyt=(0.2, 0.5), rot=90 * (sp["flip"] if sp else 1), sx=1, z=0.09)
        rzecz(st, t, "młotek", J.mlotek(), sp, 52, chwyt=(0.5, 0.92), reka="tyl", rot=m_rot * (sp["flip"] if sp else 1), sx=1, z=-0.04)
    else:
        st.put(J.dluto(), 760, GB_BLAT_Y - 1, DL_P, w=80, anchor=(0.5, 1.0), shadow=(1, 2, 3, 0.3))
        st.put(J.mlotek(), 822, GB_BLAT_Y - 1, DL_P, h=52, anchor=(0.5, 0.92), rot=-90, shadow=(2, 3, 4, 0.3))
    for i, ud in enumerate(uderz):
        iskry(st, ostrze[0], ostrze[1], DL_P + 0.001, t, ud, n=14 if i == 0 else 9, seed=i)
        nb_uderzenie(st, obuch[0], obuch[1] - 4, DL_P + 0.001, t, ud, r=22)
    # klinik w dłoni do kieszonki; moneta z wycięciem w dłoni nad kopertą i do środka
    if t_klin_b <= t < t_kiesz and sp is not None:
        rzecz(st, t, "klinik", J.klinik_monety(), sp, (y1 - y0) * kk, chwyt=(0.5, 0.5), z=0.09, sx=1)
    if t_mon0 + 0.1 <= t < t_mon1 and sp is not None:
        rzecz(st, t, "moneta", J.moneta_wielka(True), sp, DL_H, chwyt=(0.4, 0.04), z=0.09, sx=1)  # u = 0,4: otok obok wyciętego klina
    kop_p = P_GB_BIURKO + 0.004
    if t >= t_mon1:  # spada w kopertę (niżej blatu chowa ją biurko)
        f = pr(t, t_mon1, 0.18)
        cx0 = DL_KOP[0] + 10 + DL_H * (0.5 - 0.4)
        cy0 = DL_KOP[1] - 40 - DL_H * 0.04 + DL_H / 2
        if f < 1:
            st.put(J.moneta_wielka(True), cx0, lerp(cy0, DL_KOP[1] + DL_H, f * f), DL_P, h=DL_H, anchor=(0.5, 0.5), shadow=None)
    wob = 5 * math.exp(-7 * max(0.0, t - t_mon1 - 0.12)) * math.sin(max(0.0, t - t_mon1 - 0.12) * 28) * (t > t_mon1 + 0.12)
    st.put(J.koperta_bh(), DL_KOP[0], DL_KOP[1], kop_p, w=L64_KOP_W, anchor=(0.5, 1.0), rot=wob, shadow=(2, 3, 4, 0.3))
    koniec(st, w, t)


# ---------------------------------------------------------------- akt II: wściekłość (biuro w Omaha, 1964)
WS_LIST = (800, B64_BLAT)  # list oparty o maszynę do pisania (stoi na blacie, pochylony w prawo)
WS_LIST_ROT = 7
WS_KOP_W = 40


def para_z_uszu(st, s, t, t0, puls=None, k=1.0):
    """Para bucha z obu uszu lalki (od t0): kłęby lecą w bok i w górę, rosną i rzedną; puls(t) — siła w rytmie gwizdu."""
    if s is None or t < t0 or k <= 0:
        return
    sc = s["sc"] / 0.489
    for u_, kier in ((104, -1), (200, 1)):
        ex, ey = s["punkt"](u_, 136)
        kier *= s["flip"]
        for j in range(5):
            f = ((t - t0) / 0.45 + j / 5) % 1.0
            if t - t0 < f * 0.45:
                continue
            a = k * (1 - f) * (1.0 if puls is None else puls(t - f * 0.45)) * (1 + 0.6 * (1 - pr(t - f * 0.45, t0, 0.3)))
            st.put(Z0.prop("kulka"), ex + kier * (8 + 56 * f) * sc, ey - (4 + 26 * f * f) * sc, s["p"] + 0.0012, h=(9 + 22 * f) * sc,
                   anchor=(0.5, 0.5), alpha=min(0.9, 0.95 * a), tint=(1.0, 1.0, 1.0), shadow=None)


def rumieniec(st, s, k, key="wb_warren3"):
    """Twarz czerwienieje od szyi w górę (k 0..1): maska skóry lalki w trybie mul, przycięta od dołu do wiersza v."""
    if s is None or k <= 0:
        return
    g, f = s["korpus"], J.figura(key)
    v_od = int(round(lerp(200, 60, k) / 10) * 10)
    st.put(J.maska_skory(key, v_od), g.x, g.y, g.p, h=f.ch * g.k, anchor=(g.kotw[0] / f.cw, g.kotw[1] / f.ch), rot=g.rot, sx=g.sx,
           mode="mul", tint=(1.0, 0.44, 0.36), alpha=0.55 + 0.25 * k, shadow=None, z=0.03)


def s_wscieklosc(st, w, t, T):
    """Skok z powrotem do biura w Omaha (łącznik: moneta z wycięciem z koperty prezesa). Od 1. klatki: Warren potrząsa
    odwróconą kopertą (list zwisa mu z tylnej ręki), wyskakuje z niej wielka moneta z wyciętą ósemką — puszcza kopertę,
    łapie monetę i patrzy przez wycięcie jak przez lunetę (oko w szczelinie, drugie zmrużone); czajnik na płytce zaczyna
    parować · »made« opuszcza monetę (wypada mu z ręki), twarz czerwienieje od szyi w górę, podnosi list · »mad« CIĘCIE:
    para bucha mu z uszu, gniecie list oburącz w kulkę · po kwestii GAG: czajnik zaczyna gwizdać razem z nim — para z
    uszu w rytmie gwizdu."""
    k = "wscieklosc"
    t_ma, t_md = sl(k, "made"), sl(k, "mad", 2)
    t_g = po_kw(k, 0.2)  # gwizd
    t_wyp0, t_wyp1 = 0.06, 0.2  # moneta wyskakuje z koperty
    t_kop = 0.15  # puszcza kopertę
    t_lap = 0.26  # łapie monetę
    t_oko0, t_oko1 = 0.32, 0.6  # do oka
    t_pusc = t_ma + 0.18  # puszcza monetę
    t_pod0, t_pod1 = t_ma + 0.1, t_ma + 0.5  # tylna ręka podnosi list przed pierś
    t_chw = t_md - 0.1  # przednia dłoń chwyta list
    t_gn0, t_gn1 = t_md + 0.02, t_md + 0.32  # gniecie
    naj = lambda t_: ease(pr(t_, 0.0, 1.2))  # noqa: E731
    plany(st, t, k, (None, lambda t_: lerp(716, 736, naj(t_)), lambda t_: lerp(452, 456, naj(t_)), lambda t_: lerp(2.5, 2.9, naj(t_))),
          (t_md, 812, 456, 2.5))
    biuro64_sc(st, t, w)
    b64_rok(st, "1964")
    u = K.uk(st, t)
    b64_rama(st, u, 0.0)
    rz_b = b64_biurko(st, t, u, czajnik=dict(gwizd=ease(pr(t, t_g, 0.12)), t0=t_g, para_k=ease(pr(t, 0.0, 2.0))))
    p_r = u.p(rz_b) + 0.0015

    oko = lambda s_: s_["punkt"](171, 122)  # noqa: E731  # przednie oko
    CHW = (0.96, 0.55)  # moneta trzymana za prawy brzeg otoku
    SZCZ = (0.615, 0.223)  # środek wyciętego klina na arkuszu monety
    trz = lambda s_: (oko(s_)[0] + (CHW[0] - SZCZ[0]) * DL_H, oko(s_)[1] + (CHW[1] - SZCZ[1]) * DL_H)  # noqa: E731
    otrz = 5 * math.sin(2 * math.pi * 7 * t) * (1 - pr(t, 0.0, t_kop))  # potrząsa kopertą od 1. klatki
    gniew = ease(pr(t, t_ma, 0.3))
    drzy = pr(t, t_md, 0.2)
    gn = ease(pr(t, t_gn0, t_gn1 - t_gn0))
    LW, LH = L64_LIST_H * J.LIST_BH[0] / J.LIST_BH[1], L64_LIST_H

    def w_tyl(s_):  # list: zwisa w opuszczonej ręce → przed pierś → gnieciony → pięść z kulką drży
        spocz = K.U.Uklad.dlon_z_kata(s_, 10, "tyl")
        g = s_["punkt"](214, 196)
        o = ease(pr(t, t_pod0, t_pod1 - t_pod0))
        c = (lerp(spocz[0], g[0], o) + 4 * gn, lerp(spocz[1], g[1], o) + 1.5 * drzy * math.sin(t * 57))
        piesc = s_["punkt"](236, 176)  # pięść z kulką uniesiona, drży w rytmie gwizdu
        o = ease(pr(t, t_gn1 + 0.05, 0.25))
        trz_ = 3 * ease(pr(t, t_g, 0.1)) * math.sin(2 * math.pi * 2 * CZ_HZ * (t - t_g))
        c = (lerp(c[0], piesc[0], o), lerp(c[1], piesc[1], o) + trz_)
        return w_zasiegu(s_, c, "tyl")

    def w_przod(s_):
        g = s_["punkt"](262, 200)  # koperta otworem w dół, nad piersią
        c = (g[0], g[1] + otrz)
        lap = s_["punkt"](262, 246)  # łapie monetę niżej
        o = ease(pr(t, t_kop, t_lap - t_kop))
        c = (lerp(c[0], lap[0], o), lerp(c[1], lap[1], o) + 5 * _bump(t, t_lap, 0.1))
        o = ease(pr(t, t_oko0, t_oko1 - t_oko0))
        c = (lerp(c[0], trz(s_)[0], o), lerp(c[1], trz(s_)[1], o))
        nad = s_["punkt"](290, 290)  # opuszcza monetę
        o = ease(pr(t, t_ma, t_pusc - t_ma))
        c = (lerp(c[0], nad[0], o), lerp(c[1], nad[1], o))
        if s_.get("tyl"):
            hx, hy = s_["tyl"]["dlon"]  # prawy brzeg listu w tylnej dłoni; przy gnieceniu obie dłonie się schodzą
            lc = (hx + 0.72 * LW * (1 - gn), hy + 0.36 * LH * (1 - gn) - 4 * gn)
            o = ease(pr(t, t_pusc + 0.06, t_chw - t_pusc - 0.06))
            c = (lerp(c[0], lc[0], o), lerp(c[1], lc[1], o))
        c = (c[0] + 2 * drzy * math.sin(t * 61), c[1] + 2 * drzy * math.sin(t * 47))
        return nie_przy_barku(s_, w_zasiegu(s_, c))

    s = K.lalka(st, t, "Warren", "wb_warren3", L64_W_X, B64_W_H, flip=1, wejscie=False, przod=w_przod, tyl=w_tyl,
                lean=4 * ease(pr(t, t_oko0, 0.3)) * (1 - ease(pr(t, t_ma, 0.3))) + 2 * drzy * math.sin(t * 39),
                hop=3 * _bump(t, t_md, 0.12))
    brwi_gniew(st, s, gniew)
    rumieniec(st, s, ease(pr(t, t_ma + 0.02, 0.6)))
    if s is not None and t_oko1 - 0.05 <= t < t_ma + 0.1:  # przez szczelinę: wielkie oko, drugie zmrużone
        ox, oy = oko(s)
        zrenica = 2.2 * math.sin((t - t_oko1) * 9)
        st.put(Z0.prop("kulka"), ox, oy, s["p"], h=11, anchor=(0.5, 0.5), tint=(0.97, 0.96, 0.93), shadow=None, z=0.045)
        st.put(Z0.prop("kulka"), ox + zrenica, oy + 0.5, s["p"], h=5.5, anchor=(0.5, 0.5), tint=(0.12, 0.1, 0.1), shadow=None, z=0.046)
        zx, zy = s["punkt"](137, 124)
        st.put(Z0.prop("kulka"), zx, zy, s["p"], h=15 * s["sc"] * 1.6, anchor=(0.5, 0.5), tint=SKORA, shadow=None, z=0.02)  # zmrużone
    mrug(st, s, t, t_ma + 0.45)
    para_z_uszu(st, s, t, t_md, puls=(lambda t_: czajnik_puls(t_, t_g) if t_ >= t_g else 1.0), k=1.0)

    kop_h = WS_KOP_W * J.KOPERTA_BH[1] / J.KOPERTA_BH[0]
    if s is not None:
        # koperta w przedniej dłoni, otworem w dół; puszczona spada za dolną krawędź kadru
        if t < t_kop:
            rzecz(st, t, "koperta", J.koperta_bh(), s, kop_h, chwyt=(0.12, 0.5), z=0.08, rot=96)
        elif t < t_kop + 0.6:
            g = (t - t_kop) / 0.6
            hx, hy = s["punkt"](262, 200)
            st.put(J.koperta_bh(), hx + 6 - 40 * g, hy + kop_h * 0.5 + 700 * g * g, s["p"], h=kop_h, anchor=(0.12, 0.5), rot=96 + 200 * g, z=0.06,
                   shadow=None)
        # moneta: wyskakuje z koperty, w dłoni do oka, wypada z ręki za dolną krawędź kadru
        if t < t_lap:
            g = pr(t, t_wyp0, t_wyp1 - t_wyp0)
            kx, ky = s["punkt"](262, 200)
            kx, ky = kx + 4, ky + 0.85 * WS_KOP_W
            px_, py_ = s["przod"]["dlon"]
            cx_, cy_ = px_ - (CHW[0] - 0.5) * DL_H, py_ - (CHW[1] - 0.5) * DL_H
            if g > 0:
                sk = lerp(0.5, 1.0, back(g, 1.6))
                st.put(J.moneta_wielka(True), lerp(kx, cx_, ease_out(pr(t, t_wyp0, t_lap - t_wyp0))), lerp(ky, cy_, pr(t, t_wyp0, t_lap - t_wyp0) ** 2), s["p"],
                       h=DL_H * sk, anchor=(0.5, 0.5), rot=-90 * (1 - g), z=0.07, shadow=None)
        elif t < t_pusc:
            rzecz(st, t, "moneta", J.moneta_wielka(True), s, DL_H, chwyt=CHW, z=0.09, sx=1)
        elif t < t_pusc + 0.6:
            g = (t - t_pusc) / 0.6
            nx, ny = s["punkt"](290, 290)
            cx0, cy0 = nx - (CHW[0] - 0.5) * DL_H, ny - (CHW[1] - 0.5) * DL_H
            st.put(J.moneta_wielka(True), cx0 - 20 * g, cy0 + 800 * g * g, s["p"], h=DL_H, anchor=(0.5, 0.5), rot=-140 * g, z=0.07, shadow=None)
    # list w tylnej dłoni: zwisa → przed piersią → zgnieciony oburącz w kulkę
    if t < t_gn1:
        sz = lerp(1.0, 0.28, gn)
        rot = lerp(-8, 0, ease(pr(t, t_pod0, t_pod1 - t_pod0))) + 12 * gn * math.sin(t * 50)
        rzecz_przed(st, t, "list", J.list_bh(), s, LH * sz, p_r + 0.003, chwyt=(lerp(0.1, 0.5, gn), lerp(0.08, 0.5, gn)), rot=rot,
                    reka="tyl", napis=True, sy=lerp(1.0, 0.85, gn))
    else:
        sc_ = 1 - 0.14 * abs(math.sin((t - t_gn1) * 14)) * (1 - pr(t, t_gn1, 0.8))
        rzecz_przed(st, t, "list", J.kulka_listu(), s, 34 * sc_, p_r + 0.003, chwyt=(0.5, 0.5), rot=8 * math.sin(t * 9), reka="tyl")
    koniec(st, w, t, extra=(1.02, 1.0, 0.98))


# ---------------------------------------------------------------- akt II: przejęcie (gabinet prezesa, 1965)
from scena import P_GB  # noqa: E402
PJ_DRZWI = ((J.GB_DRZWI[0] + J.GB_DRZWI[2]) / 2, J.GB_DRZWI[3])  # próg drzwi gabinetu
P_PJ_PROG = P_GB - 0.008  # rząd w progu: za ścianą, przed korytarzem (otwierające się skrzydło go odsłania)
PJ_W_X = 470  # Warren z workiem przed lewym końcem biurka
PJ_STOS = (632, GB_BLAT_Y + 2)  # stos akcji na blacie (zostaje do końca sekwencji)
PJ_PREZES_DX = 232  # prezes ucieka zza biurka za jego prawy koniec, przed okno
PJ_N = 18  # akcji w deszczu


def pj_stos(st, k=1.0):
    """Stos akcji na blacie (k 0..1 — ile już spadło)."""
    if k > 0:
        st.put(J.stos_akcji(), *PJ_STOS, P_GB_BIURKO + 0.0025, w=140, sy=max(0.05, k), anchor=(0.5, 1.0), shadow=(2, 3, 4, 0.3))


def pj_akcje(st, t, t0):
    """Deszcz akcji z sufitu na biurko (od t0): każda spada kołysząc się; zwraca, ile już leży (0..1)."""
    r = random.Random(77)
    lezy = 0
    for i in range(PJ_N):
        ts = t0 + 0.022 * i + r.uniform(0, 0.03)
        xl = r.uniform(570, 700)
        sp = r.uniform(700, 820)
        dl = (GB_BLAT_Y - 10 - 100) / sp
        f = t - ts
        if f < 0:
            continue
        if f >= dl:
            lezy += 1
            continue
        y = 100 + sp * f
        x = xl + 26 * math.sin(f * 7 + i) * (1 - f / dl)
        st.put(J.akcja_papier(i % 3), x, y, P_GB_BIURKO - 0.003, w=46, anchor=(0.5, 0.5), rot=40 * math.sin(f * 6 + i * 1.7),
               sy=0.55 + 0.45 * abs(math.cos(f * 5 + i)), shadow=(2, 3, 4, 0.25))
    return lezy / PJ_N


def s_przejecie(st, w, t, T):
    """Skok do gabinetu w New Bedford (łącznik: Warren wchodzi drzwiami z lewej, z workiem akcji — kierunek koperty).
    Od 1. klatki: wentylator mieli dym cygara, prezes w fotelu, drzwi z lewej się otwierają; w progu Warren W3 w kapeluszu z
    jutowym workiem na plecach, wchodzi i idzie do biurka · »more shares« CIĘCIE: Warren wyrzuca akcje z worka w górę —
    sypią się z sufitu na biurko, prezes zasłania głowę i wyskakuje z fotela na prawy koniec biurka · »took control«
    CIĘCIE: Warren przechodzi za biurkiem, siada w fotelu prezesa i kręci się w nim dwa razy, potem rozpiera się z dłońmi
    za głową · »fired« CIĘCIE: hak zza prawej kulisy łapie prezesa za kołnierz i ściąga go ze sceny · po kwestii GAG:
    z kieszonki prezesa wyleciał klinik monety — spada z góry na blat i toczy się pod ręce Warrena."""
    k = "przejecie"
    t_mo, t_tk, t_co, t_fi = sl(k, "more"), sl(k, "took"), sl(k, "control"), sl(k, "fired")
    t_g = po_kw(k, 0.28)  # klinik spada
    t_prog = 0.32  # krok z progu w pokój
    t_staje = 1.15
    t_rzut0, t_rzut1 = t_mo + 0.02, t_mo + 0.18  # wyrzut worka w górę
    t_deszcz = t_mo + 0.1
    t_wor = t_mo + 0.55  # odrzuca pusty worek
    t_skok = t_mo + 0.5  # prezes wyskakuje z fotela
    t_siad = t_tk + 0.34
    t_krec0, t_krec1 = t_co + 0.08, t_co + 0.98
    t_hak0, t_hak1 = t_fi, t_fi + 0.16  # hak wjeżdża i łapie
    t_ciag0, t_ciag1 = t_fi + 0.2, t_fi + 0.68
    t_klin_l = t_g + 0.16  # klinik ląduje na blacie
    pan = lambda t_: ease(pr(t_, 0.0, t_staje))  # noqa: E731
    jazda = lambda t_: ease(pr(t_, t_g - 0.2, 0.5))  # noqa: E731
    plany(st, t, k, (None, lambda t_: lerp(500, 560, pan(t_)), 420, lambda t_: lerp(1.08, 1.14, pan(t_))),
          (t_mo, 720, 400, 1.45), (t_tk, 900, 440, 1.8),
          (t_fi, lambda t_: lerp(960, 850, jazda(t_)), lambda t_: lerp(410, 450, jazda(t_)), lambda t_: lerp(1.35, 1.9, jazda(t_))))
    gb_sc(st, t, w, drzwi_k=ease(pr(t, 0.02, 0.3)))
    krec = ease_out(pr(t, t_krec0, t_krec1 - t_krec0))
    kat = math.radians(720 * krec)
    gb_meble(st, t, fotel_sx=math.copysign(max(0.08, abs(math.cos(kat))), math.cos(kat)))
    gb_dym(st, t, gestosc=1.0)
    lezy = pj_akcje(st, t, t_deszcz) if t >= t_deszcz else 0.0
    pj_stos(st, lezy)

    # ---- prezes: w fotelu → wyskakuje na prawy koniec biurka → hak ściąga go za prawą kulisę ----
    skok = ease(pr(t, t_skok, 0.4))
    zaslania = _plateau(t, t_deszcz + 0.08, t_skok - t_deszcz - 0.05, 0.1)
    ciag = pr(t, t_ciag0, t_ciag1 - t_ciag0)
    dx = PJ_PREZES_DX * skok + 900 * ciag * ciag
    lean_p = 8 * zaslania + 26 * ease(pr(t, t_hak1, 0.12)) + 4 * math.sin(t * 31) * (t >= t_hak1) - 10 * _bump(t, t_skok, 0.2)
    zlosc = ease(pr(t, t_co, 0.4))
    p_przod = (lambda s_: w_zasiegu(s_, s_["punkt"](150, 40))) if zaslania > 0.5 else (
        110 + 60 * math.sin(t * 23) if t >= t_hak1 else 20 + 30 * _bump(t, t_skok, 0.3))
    p_tyl = (lambda s_: w_zasiegu(s_, s_["punkt"](130, 50), "tyl")) if zaslania > 0.5 else (
        100 + 60 * math.sin(t * 19 + 1) if t >= t_hak1 else 0)
    sp = None
    if t < t_ciag1 + 0.3:
        sp = gb_prezes(st, t, przod=p_przod, tyl=p_tyl, lean=lean_p, cygaro=True, lift=UM_PREZES_WSTAJE * skok + 8 * ciag, dx=dx,
                       siedzi=skok < 0.5)
        brwi(st, sp, t, ease(pr(t, t_mo, 0.2)) * (1 - zlosc))
        brwi_gniew(st, sp, zlosc * (1 - ease(pr(t, t_hak1, 0.1))))
        mrug(st, sp, t, 0.8)
    # hak: zza prawej kulisy do kołnierza, łapie i ciągnie
    if t >= t_hak0 and sp is not None:
        kx, ky = sp["punkt"](150, 214)
        wj = ease_out(pr(t, t_hak0, t_hak1 - t_hak0))
        hx, hy = lerp(kx + 640, kx, wj), lerp(ky - 30, ky, ease(pr(t, t_hak0 + 0.08, t_hak1 - t_hak0 - 0.08)))
        hw = J.HAK[0] * 0.5
        st.put(J.hak_teatralny(), hx, hy, sp["p"] + 0.004, w=hw, anchor=(J.HAK_CHWYT[0] / J.HAK[0], J.HAK_CHWYT[1] / J.HAK[1]),
               rot=-4 * wj * (1 - ciag), shadow=(3, 4, 5, 0.3))
    # klinik: wylatuje z kieszonki przy szarpnięciu, wraca z góry po kwestii, toczy się po blacie pod ręce Warrena
    kk = DL_H / J.MONETA_W
    x0, y0, x1, y1 = J.klinik_box()
    kh = (y1 - y0) * kk
    if t_ciag0 + 0.04 <= t < t_ciag0 + 0.4 and sp is not None:
        g = (t - t_ciag0 - 0.04) / 0.36
        px_, py_ = sp["punkt"](186, 262)
        st.put(J.klinik_monety(), px_ - 160 * g, py_ - 900 * g + 500 * g * g, sp["p"] + 0.002, h=kh, anchor=(0.5, 0.5), rot=-540 * g, shadow=None)
    if t >= t_g:
        g = pr(t, t_g, t_klin_l - t_g)
        if t < t_klin_l:
            xk, yk, rk = 880, lerp(-40, GB_BLAT_Y - kh / 2, g * g), -300 * g
        else:
            d = pr(t, t_klin_l, 0.5)
            xk = lerp(880, 774, ease_out(d))
            yk = GB_BLAT_Y - kh / 2 - 14 * abs(math.sin(math.pi * 2 * d)) * (1 - d)
            rk = -300 - 360 * ease_out(d) + 8 * math.exp(-6 * max(0.0, t - t_klin_l - 0.5)) * math.sin((t - t_klin_l) * 30) * (d >= 1)
        K.uk(st, t).put("klinik", J.klinik_monety(), xk, yk, P_GB_BIURKO + 0.003, "rzecz", h=kh, anchor=(0.5, 0.5), rot=rk, shadow=(2, 3, 4, 0.3))
        if t_klin_l <= t < t_klin_l + 0.2:
            nb_uderzenie(st, xk, GB_BLAT_Y - 4, P_GB_BIURKO + 0.003, t, t_klin_l, r=26)

    # ---- Warren: próg → do biurka z workiem → wyrzut → za biurkiem do fotela → kręci się → rozpiera się ----
    s = None
    worek_pelny = t < t_rzut1
    rzut = ease(pr(t, t_rzut0, t_rzut1 - t_rzut0)) * (1 - ease(pr(t, t_wor, 0.12)))

    def w_tyl(s_):  # worek na plecach → wyrzut w górę i do przodu → ręka opada
        if t >= t_wor + 0.1:
            return 10
        bark = s_["punkt"](140, 168)
        gora = s_["punkt"](236, -40)
        return w_zasiegu(s_, (lerp(bark[0], gora[0], rzut), lerp(bark[1], gora[1], rzut)), "tyl")

    def w_przod(s_):
        if t < t_tk:
            gora = s_["punkt"](250, -30)
            return w_zasiegu(s_, gora) if rzut > 0.5 else 24 + 20 * rzut
        if t < t_krec1 + 0.1:
            return 12
        glowa = s_["punkt"](116, 92)  # dłonie splecione za głową
        o = ease(pr(t, t_krec1 + 0.1, 0.3)) * (1 - ease(pr(t, t_g + 0.1, 0.3)))
        sp_ = K.U.Uklad.dlon_z_kata(s_, 12)
        return nie_przy_barku(s_, w_zasiegu(s_, (lerp(sp_[0], glowa[0], o), lerp(sp_[1], glowa[1], o))))

    def w_tyl_f(s_):
        glowa = s_["punkt"](110, 104)
        o = ease(pr(t, t_krec1 + 0.1, 0.3)) * (1 - ease(pr(t, t_g + 0.1, 0.3)))
        sp_ = K.U.Uklad.dlon_z_kata(s_, 10, "tyl")
        return nie_przy_barku(s_, w_zasiegu(s_, (lerp(sp_[0], glowa[0], o), lerp(sp_[1], glowa[1], o)), "tyl"), "tyl")

    if t < t_prog:
        s = K.lalka(st, t, "Warren", "wb_warren3k", PJ_DRZWI[0] - 6 + 12 * pr(t, 0.0, t_prog), NB_W_H, y=PJ_DRZWI[1],
                    rzad=rzad(st, t, "próg gabinetu", P_PJ_PROG), flip=1, wejscie=False, hop=6, przod=24, tyl=w_tyl)
    elif t < t_tk:
        xd, yd = na_plan(st, PJ_DRZWI[0] + 6, PJ_DRZWI[1], P_PJ_PROG, P.lalki)
        hd = yd - na_plan(st, PJ_DRZWI[0] + 6, PJ_DRZWI[1] - NB_W_H, P_PJ_PROG, P.lalki)[1]
        f = pr(t, t_prog, t_staje - t_prog)
        s = K.lalka(st, t, "Warren", "wb_warren3k", lerp(xd, PJ_W_X, 1 - (1 - f) ** 1.4), lerp(hd, NB_W_H, f), y=lerp(yd, STOPY, f),
                    flip=1, wejscie=False, hop=8 * (f < 1), lean=-4 * (f < 1) + 6 * rzut, przod=w_przod, tyl=w_tyl)
    elif t < t_siad:  # za biurkiem do fotela (biurko zasłania nogi), w fotelu obraca się do gości
        f = pr(t, t_tk, t_siad - 0.1 - t_tk)
        s = K.lalka(st, t, "Warren", "wb_warren3k", lerp(PJ_W_X, GB_FOTEL_X - 12, ease(f)), NB_W_H, flip=1 if f < 1 else -1, wejscie=False,
                    hop=9 * (f < 1), lean=-6 * (f < 1), przod=w_przod, tyl=10)
    else:
        lw = (-14 * ease(pr(t, t_g + 0.12, 0.25)) + 9 * ease(pr(t, t_krec1 + 0.1, 0.3)) * (1 - ease(pr(t, t_g + 0.05, 0.2))))
        s = K.lalka(st, t, "Warren", "wb_warren3k", GB_FOTEL_X - 12, NB_W_H, y=K.y_siedzi("wb_warren3k", NB_W_H, GB_SIEDZ), siedzi=True,
                    nogi=STOPY, flip=-math.cos(kat), wejscie=False, lift=14 * (1 - ease(pr(t, t_siad, 0.15))), lean=lw,
                    przod=w_przod, tyl=w_tyl_f)
        brwi(st, s, t, ease(pr(t, t_klin_l + 0.1, 0.15)))
    mrug(st, s, t, 1.0)
    # worek: na plecach → wyrzucony w górę (akcje wylatują) → pusty, odrzucony za plecy na podłogę
    if s is not None and t < t_wor:
        rzecz(st, t, "worek akcji", J.worek_akcji(worek_pelny), s, 110, chwyt=(0.5, 0.33 if worek_pelny else 0.48), reka="tyl", rot=lerp(28, 158, rzut),
              z=-0.06 if rzut < 0.5 else 0.08)
    elif t < t_wor + 0.5:
        g = (t - t_wor) / 0.5
        st.put(J.worek_akcji(False), PJ_W_X - 30 - 160 * g, lerp(330, STOPY + 160, g * g), P.lalki, h=110, anchor=(0.5, 0.48), rot=158 - 300 * g,
               shadow=None)
    if t_rzut0 + 0.06 <= t < t_rzut0 + 0.5 and s is not None:  # akcje wylatują z worka w górę, za górną krawędź kadru
        hx, hy = s["tyl"]["dlon"]
        for i in range(5):
            g = (t - t_rzut0 - 0.06 - 0.03 * i) / 0.34
            if 0 <= g < 1:
                st.put(J.akcja_papier(i % 3), hx + 20 + (40 + 22 * i) * g, hy - 20 - 520 * g, P.lalki + 0.003, w=46, anchor=(0.5, 0.5),
                       rot=200 * g * (1 if i % 2 else -1), shadow=None)
    koniec(st, w, t)


# ---------------------------------------------------------------- akt II: m200 (gabinet prezesa: dziesięciolecia później)
M2_KAL = (566, 252)  # zrywany kalendarz na nitce: środek górnej krawędzi
M2_KAL_W = 76
M2_LATA = (1965, 1975, 1985, 1995, 2005, 2010)
M2_TAB_W = 250  # tabliczka „$200,000,000,000”
M2_TAB_X = GB_FOTEL_X - 12
M2_TAB_DOL = 470  # dół tabliczki wiszącej na sznurkach nad blatem


def pj_klinik(st, t):
    """Klinik monety leży na blacie przed Warrenem (koniec „przejecie”)."""
    kk = DL_H / J.MONETA_W
    x0, y0, x1, y1 = J.klinik_box()
    kh = (y1 - y0) * kk
    K.uk(st, t).put("klinik", J.klinik_monety(), 774, GB_BLAT_Y - kh / 2, P_GB_BIURKO + 0.003, "rzecz", h=kh, anchor=(0.5, 0.5), rot=-660,
                    shadow=(2, 3, 4, 0.3))


def m2_tabliczka(st, t, yb, rot=0.0):
    """Tabliczka „$200,000,000,000” na dwóch sznurkach z góry: yb — dół tabliczki."""
    tab = J.tabliczka("$200,000,000,000", 34)
    th = M2_TAB_W * tab.h / tab.w
    p = P_GB_BIURKO + 0.004
    st.put(tab, M2_TAB_X, yb, p, w=M2_TAB_W, anchor=(0.5, 1.0), rot=rot, shadow=(3, 5, 6, 0.35))
    for dx in (-0.36, 0.36):
        x = M2_TAB_X + dx * M2_TAB_W
        st.line([(x, -300), (x + rot * 0.5, yb - th + 4)], p, width=1.2, color=(70, 56, 44), alpha=0.8)


def s_m200(st, w, t, T):
    """Ciąg „przejecie” (Warren w fotelu prezesa, klinik na blacie): od 1. klatki wentylator mieli dym, za szybą chodzą
    krosna, Warren prostuje się znad klinika · »Decades later« na nitce zjeżdża zrywany kalendarz i zrzuca kartki z
    latami 1965 → 2010, Warren wodzi za nimi wzrokiem i podpiera brodę · »two-hundred-billion-dollar« CIĘCIE: z góry
    zjeżdża tabliczka „$200,000,000,000”, spłaszcza mu kapelusz i wpycha go za biurko — tabliczka zawisa nad blatem ·
    po kwestii GAG: Warren wystawia głowę spod tabliczki jak żółw spod skorupy i rozgląda się."""
    k = "m200"
    t_de, t_ca, t_two, t_mi = sl(k, "decades"), sl(k, "called"), sl(k, "two"), sl(k, "mistake")
    t_g = po_kw(k, 0.33)
    t_kal = t_de + 0.02  # kalendarz zjeżdża
    t_zryw = [t_kal + 0.32 + 0.2 * i for i in range(len(M2_LATA) - 1)]
    t_hit = t_two + 0.16  # tabliczka uderza w kapelusz
    t_dol = t_hit + 0.12  # tabliczka zawisa
    t_skryty = t_dol + 0.2  # Warren schował się za biurkiem
    naj = lambda t_: ease(pr(t_, 0.0, 0.8))  # od 1. klatki kamera dojeżdża do Warrena prostującego się nad klinikiem
    plany(st, t, k, (None, lambda t_: lerp(780, 820, naj(t_)), lambda t_: lerp(410, 430, naj(t_)), lambda t_: lerp(1.42, 1.6, naj(t_))),
          (t_two, 838, 468, 2.1))
    gb_sc(st, t, w)
    gb_meble(st, t)
    gb_dym(st, t, gestosc=1.0)
    pj_stos(st, 1.0)
    pj_klinik(st, t)

    # kalendarz na nitce: zjeżdża, kartki zrywają się i odlatują w lewo, zostaje „2010”
    if t >= t_kal:
        ky = M2_KAL[1] - 520 * (1 - back(clamp(pr(t, t_kal, 0.3)), 1.3))
        kh = M2_KAL_W * J.KAL_Z[1] / J.KAL_Z[0]
        kk = M2_KAL_W / J.KAL_Z[0]
        st.line([(M2_KAL[0], -300), (M2_KAL[0], ky + 18 * kk)], P_GB + 0.002, width=1.1, color=(70, 56, 44), alpha=0.8)
        kol = 2.5 * math.sin(max(0.0, t - t_kal) * 4) * math.exp(-1.2 * max(0.0, t - t_kal))
        st.put(J.kalendarz_zrywany(), M2_KAL[0], ky, P_GB + 0.002, w=M2_KAL_W, anchor=(0.5, 0.0), rot=kol, shadow=(3, 4, 5, 0.3))
        k0, l0, k1, l1 = J.KAL_Z_KARTKA
        ile = sum(t >= tz for tz in t_zryw)
        px_, py_ = M2_KAL[0] + (k0 - J.KAL_Z[0] / 2) * kk, ky + l0 * kk
        st.put(J.kartka_kalendarza(M2_LATA[ile]), px_, py_, P_GB + 0.0025, w=(k1 - k0) * kk, anchor=(0.0, 0.0), rot=kol, shadow=None)
        for i, tz in enumerate(t_zryw):  # zerwane kartki odlatują w lewo i opadają, kołysząc się
            g = (t - tz) / 1.1
            if 0 <= g < 1:
                st.put(J.kartka_kalendarza(M2_LATA[i]), px_ - 150 * g - 20 * math.sin(g * 9), py_ + 380 * g * g + 20 * g, P_GB + 0.003,
                       w=(k1 - k0) * kk, anchor=(0.0, 0.0), rot=-30 * g + 25 * math.sin(g * 11), sy=0.6 + 0.4 * abs(math.cos(g * 7)),
                       alpha=1 - g ** 3, shadow=None)

    # tabliczka: zjeżdża, uderza w kapelusz, wpycha Warrena za biurko, zawisa nad blatem i buja się na sznurkach
    y_kap0 = 432.0  # czubek kapelusza siedzącego Warrena (zmierzony w klatce przed uderzeniem)
    zgn = 0.45  # kapelusz po zgnieceniu (sy)
    kap_h = 22.0
    if t < t_hit:
        yb = lerp(-120, y_kap0, pr(t, t_two, t_hit - t_two) ** 2) if t >= t_two else -400
        nacisk = 0.0
    else:
        yb = lerp(y_kap0 + kap_h * (1 - zgn), M2_TAB_DOL, ease(pr(t, t_hit + 0.04, t_dol - t_hit - 0.04)))
        nacisk = yb - y_kap0 - kap_h * (1 - zgn)
        yb += 7 * math.exp(-5 * max(0.0, t - t_dol)) * math.sin(max(0.0, t - t_dol) * 16) * (t >= t_dol)
    if t >= t_two:
        m2_tabliczka(st, t, yb, rot=1.5 * math.sin(max(0.0, t - t_dol) * 5) * math.exp(-0.8 * max(0.0, t - t_dol)) * (t >= t_dol))
    if t >= t_hit:
        nb_uderzenie(st, M2_TAB_X, y_kap0 - 6, P_GB_BIURKO + 0.004, t, t_hit, r=34)

    # Warren w fotelu
    sq = lerp(1.0, zgn, ease(pr(t, t_hit, 0.05)))
    skryj = ease(pr(t, t_dol, t_skryty - t_dol))
    zolw = ease(pr(t, t_g, 0.45))
    lift = -nacisk - 75 * skryj + 71 * zolw  # schowany: czubek pod blatem; żółw: czubek tuż pod tabliczką
    rozgl = 4 * math.sin((t - t_g - 0.5) * 5) * pr(t, t_g + 0.45, 0.2)
    prost = ease(pr(t, 0.0, 0.45))
    broda = _plateau(t, t_ca - 0.05, t_two - t_ca - 0.05, 0.25)
    lean = -14 * (1 - prost) + 5 * ease(pr(t, t_kal + 0.1, 0.3)) * (1 - broda) - 6 * broda + rozgl

    def w_przod(s_):
        sp_ = K.U.Uklad.dlon_z_kata(s_, 12)
        c = s_["punkt"](170, 186)  # dłoń pod brodą
        return nie_przy_barku(s_, w_zasiegu(s_, (lerp(sp_[0], c[0], broda), lerp(sp_[1], c[1], broda))))

    s = K.lalka(st, t, "Warren", "wb_warren3k", GB_FOTEL_X - 12, NB_W_H, y=K.y_siedzi("wb_warren3k", NB_W_H, GB_SIEDZ), siedzi=True,
                nogi=STOPY, flip=-1, wejscie=False, lean=lean, lift=lift, przod=w_przod, tyl=10, kapelusz={"gdzie": "glowa", "sy": sq})
    brwi(st, s, t, max(1 - ease(pr(t, 0.0, 0.4)), ease(pr(t, t_kal + 0.1, 0.2)) * (1 - broda), zolw))
    mrug(st, s, t, 0.9)
    mrug(st, s, t, t_g + 0.75)
    koniec(st, w, t)


# ---------------------------------------------------------------- akt II: tonie (gabinet prezesa: pętla 2)
def s_tonie(st, w, t, T):
    """PĘTLA 2 (pytanie, bez gagu). Ciąg „m200” (Warren z głową spod tabliczki): od 1. klatki tabliczka odjeżdża na
    sznurkach w górę, Warren prostuje się w fotelu, kapelusz wraca do kształtu; kamera szarpnięciem w plan ogólny
    gabinetu, światło gaśnie · »sinking mill« CIĘCIE (okno): za szybą tkalnia przechyla się jak tonący statek, krosna
    zjeżdżają · »dragging him under« CIĘCIE: Warren łapie się krawędzi biurka, fotel zjeżdża z nim w dół o piętro —
    dłonie zsuwają się z blatu i znikają za biurkiem; zostaje puste biurko i przechylona tkalnia."""
    k = "tonie"
    t_si, t_dr, t_un = sl(k, "sinking"), sl(k, "dragging"), sl(k, "under")
    t_zjazd0, t_zjazd1 = t_dr + 0.12, t_un + 0.45
    szarp0 = lambda t_: back(clamp(pr(t_, 0.0, 0.3)), 1.3)  # noqa: E731
    plany(st, t, k, (None, lambda t_: lerp(838, 800, szarp0(t_)), lambda t_: lerp(468, 400, szarp0(t_)), lambda t_: lerp(2.1, 1.25, szarp0(t_))),
          (t_si, 940, 300, 1.75), (t_dr, 830, 478, 1.85))
    przechyl = -11 * ease(pr(t, t_si + 0.05, 1.3)) + 0.8 * math.sin(max(0.0, t - t_si) * 2.2) * ease(pr(t, t_si, 0.6))
    gb_sc(st, t, w, przechyl=przechyl)
    # fotel opada najpierw o kawałek (Warren wisi na krawędzi blatu, oczy nad blatem), na »under« palce się zsuwają
    zjazd = 0.12 * back(clamp(pr(t, t_zjazd0, 0.22)), 1.4) + 0.88 * ease(pr(t, t_un, t_zjazd1 - t_un)) ** 1.4
    DOL = 330  # o piętro w dół
    gb_meble(st, t, fotel_dy=DOL * zjazd + 2 * math.sin(t * 37) * pr(t, t_dr, 0.2) * (1 - zjazd))
    gb_dym(st, t, gestosc=1.0)
    pj_stos(st, 1.0)
    pj_klinik(st, t)
    # tabliczka odjeżdża w górę (koniec „m200”)
    if t < 0.6:
        m2_tabliczka(st, t, M2_TAB_DOL - 700 * ease(pr(t, 0.0, 0.55)) ** 1.6)

    wstaje = ease(pr(t, 0.08, 0.4))
    lapie = ease(pr(t, t_dr - 0.1, 0.18))
    lift = -30 * (1 - wstaje) - DOL * zjazd
    sq = lerp(0.45, 1.0, ease(pr(t, 0.12, 0.3)))
    lean = -8 * lapie * (1 - zjazd) + 2.5 * math.sin(t * 29) * lapie * (1 - zjazd)

    def chwyt(dx):
        def f(s_):
            spocz = K.U.Uklad.dlon_z_kata(s_, 10 if dx < 0 else 12, "przod" if dx < 0 else "tyl")
            cel = (GB_FOTEL_X - 12 - 30 + dx, GB_BLAT_Y - 7)  # palce na krawędzi blatu przed nim (nad blatem, obok klinika)
            c = (lerp(spocz[0], cel[0], lapie), lerp(spocz[1], cel[1], lapie))
            return w_zasiegu(s_, c, "przod" if dx < 0 else "tyl")
        return f

    s = K.lalka(st, t, "Warren", "wb_warren3k", GB_FOTEL_X - 12, NB_W_H, y=K.y_siedzi("wb_warren3k", NB_W_H, GB_SIEDZ), siedzi=True,
                nogi=STOPY + DOL * zjazd, flip=-1, wejscie=False, lean=lean, lift=lift, przod=chwyt(-4), tyl=chwyt(24),
                kapelusz={"gdzie": "glowa", "sy": sq})
    brwi(st, s, t, max(1 - ease(pr(t, 0.2, 0.4)), ease(pr(t, t_si + 0.2, 0.3))))
    mrug(st, s, t, 1.1)
    koniec(st, w, t, dim=lerp(1.0, 0.74, ease(pr(t, 0.2, 1.2))))
