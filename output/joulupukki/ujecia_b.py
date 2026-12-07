"""Ujęcia aktów II–IV filmu o Joulupukki (szkic B, 2.12.2026): funkcja `s_<klucz>(st, w, t, T)` na ujęcie.

Te same zasady co w ujecia_a.py: 2–4 wydarzenia na słowach lektora (`sl`), gag po kwestii (`po_kw`), cięcie na inny plan na
każdym wydarzeniu (`plany`, ocena Gemini 3.12: „częstsze zmiany kadru, zbliżenia, drobne rekwizyty”), lista elementów opisu
sceny w docstringu (CLAUDE.md, Wytyczne 0). Reżyser 3.12: „zrób dużo tych assetów, żeby się nie tak nie powtarzały” — każda
scena ma własne warianty domów, drzew i postaci.
"""
import math

import uklad_jp as K
from scena import (CX, I, J, KOMIN_NY, P, STOPY, Z0, back, blysk, bk, clamp, dachy_sc, drukarnia_sc, dzielona_sc, ease, ease_out,  # noqa: F401
                   fjeldy_sc, izba1900_sc, krypta_sc, lerp, myra_izba_sc, myra_noc_sc, myra_port_sc, noise, oboz_sc, podpis, pr, radio_sc,
                   sobor_sc, szkola_sc, krag_sc, wioska_sc, ulica_dzis_sc, ULICA_DRZWI, gavle_sc, dom_dzis_sc, pokoj_sc, stol_pokoju)
from ujecia_a import _bump, do_twarzy, gwiazdki_nad, koniec, plany, po_kw, puk_puls, rzecz, sl, w_zasiegu, worek_na_plecach  # noqa: F401


CZUBEK_MITRY = 24  # v arkusza korpusu (300 × 690) na czubku mitry biskupa (mikolaj_biskup)


def glowa(szk, du=0.0):
    """Punkt czubka głowy lalki w kadrze (z korpusu tej klatki)."""
    return szk["punkt"](152 + du, 70) if szk else None


# ---------------------------------------------------------------- akt II · prawdziwy Mikołaj (Myra, IV w.)

def s_myra(st, w, t, T):
    """Port Miry w słońcu · »300s« słońce zjeżdża nad morze, łodzie się kołyszą, rybak przy sieci · »Nicholas« CIĘCIE: biskup
    z pastorałem wchodzi z lewej; podpis „Nicholas of Myra” · »Turkey« CIĘCIE szeroko: tabliczka „Myra · today's Turkey” ·
    gag: mewa siada mu na mitrze — spodem (łapami) na samym czubku mitry (reżyser 3.12, marker 7,20 s: „tu masz być dół
    tego ptaka”).
    Reżyser 4.12 („na początku ujęcia mało się dzieje”): od pierwszej klatki nad portem krąży mewa (zasiew gagu), rybak wyciąga sieć."""
    t_3, t_n, t_po, t_tk = sl("myra", "three"), sl("myra", "nicholas"), sl("myra", "port"), sl("myra", "turkey")
    t_gag = po_kw("myra", 0.1)
    plany(st, t, "myra", (None, 640, 400, 1.0), ("nicholas", 520, 420, 1.35), ("port", 880, 430, 1.4), ("turkey", 640, 380, 1.05),
          (t_gag, 560, 330, 1.7))
    myra_port_sc(st, t, w, slonce_k=ease(pr(t, t_3 - 0.3, 1.2)))
    K.lalka(st, t, "rybak", "marynarz3", 1080, 330, flip=-1, przod=lambda s: 60 + 45 * math.sin(t * 4) + 100 * _bump(t, t_po + 0.5, 0.6),
            lean=8 * _bump(t, t_po + 0.5, 0.6))  # »port«: rybak kłania się biskupowi
    idzie = ease(pr(t, t_n - 0.2, t_po - t_n + 1.4))  # biskup idzie nabrzeżem aż do rybaka
    bis = K.lalka(st, t, "biskup Mikołaj", "mikolaj_biskup", lerp(-120, 760, idzie), 400, flip=1, hop=4 * (0 < idzie < 1), wejscie=False,
                  przod=lambda s: 20)
    rzecz(st, t, "pastorał", J.pastoral(), bis, 300, chwyt=(0.79, 0.55), rot=0)
    podpis(w, t, "Nicholas of Myra", 520, 120, t_n + 0.4, 3.0)
    podpis(w, t, "Myra · today's Turkey", CX, 40, t_tk, T)
    lot = pr(t, t_gag - 0.6, 0.9)  # mewa nadlatuje znad morza i siada na mitrze
    g = bis["punkt"](152, CZUBEK_MITRY) if bis else None  # czubek mitry w tej klatce (idzie razem z głową)
    a_m = 1.9 * min(t, t_gag - 0.6)  # 4.12 (reżyser: na początku mało się dzieje): mewa krąży nad portem od pierwszej klatki
    x0, y0 = 1000 + 190 * math.cos(a_m), 190 + 60 * math.sin(a_m)
    if lot <= 0:
        st.put(J.mewa(1 if int(t * 6) % 2 else 0), x0, y0, P.lalki + 0.02, h=46, anchor=(0.5, 1.0), sx=-1 if math.sin(a_m) > 0 else 1)
    if g and lot > 0:
        gx, gy = g[0], g[1] + 3 * _bump(t, t_gag + 0.32, 0.12)  # łapy na czubku; przysiad przy lądowaniu
        st.put(J.mewa(1 if lot < 1 else 0), lerp(x0, gx, ease(lot)), lerp(y0, gy, ease(lot)) - 60 * math.sin(math.pi * lot), P.lalki + 0.02,
               h=46, anchor=(0.5, 1.0), sx=-1)
    koniec(st, w, t)


def s_ojciec(st, w, t, T):
    """Nocna uliczka Miry, dom ubogiego ojca z oknem · ojciec przed domem · »three daughters« CIĘCIE na okno: trzy głowy
    córek wyskakują w oknie jedna nad drugą (widać je tylko w otworze okna) · »no money« CIĘCIE: ojciec odwraca pustą
    sakiewkę · gag: z sakiewki wylatują mole — duże, trzepoczące ćmy z plamkami na skrzydłach i czułkami, w obłoczku kurzu
    (reżyser 3.12: „zaznacz te mole, żeby było widać, że to mole”).
    Reżyser 4.12 („na początku ujęcia mało się dzieje”): od pierwszej klatki ojciec wbiega z prawej przed dom."""
    t_po, t_td, t_nm = sl("ojciec", "poor"), sl("ojciec", "three"), sl("ojciec", "no")
    t_gag = po_kw("ojciec", 0.1)
    wx, wy, p_okna = myra_noc_sc(st, t, w)
    plany(st, t, "ojciec", (None, 640, 380, 1.0), ("poor", 980, 420, 1.4), ("three", wx, wy + 40, 1.6), ("no", 1000, 420, 1.45),
          (t_gag, 1000, 360, 1.7))
    u = K.uk(st, t)
    u.rzedy["za_oknem"] = p_okna
    for n, (key, h) in enumerate((("corka1", 300), ("corka2", 280), ("corka3", 260))):
        wyskok = ease(pr(t, t_td + 0.25 * n, 0.35))
        glowa_y = wy + 50 - 46 * n
        K.lalka(st, t, f"córka {n + 1}", key, wx + (n - 1) * 22, h, y=glowa_y + 0.9 * h + (1 - wyskok) * 160, rzad="za_oknem",
                flip=1 if n % 2 else -1, wejscie=False, glebia=0.1 * n, k=1.0 if t > t_td - 0.05 else 0.0)
    wybiega = ease(pr(t, 0.0, 0.7))  # 4.12: od pierwszej klatki wbiega z prawej przed dom i liczy na palcach
    ojc = K.lalka(st, t, "ojciec", "ojciec_myra", lerp(1180, 1010, wybiega), 380, flip=-1, hop=6 * (0 < wybiega < 1),
                  przod=lambda s: 60 + 80 * ease(pr(t, t_nm, 0.4)) + 40 * abs(math.sin(t * 8)) * (0.5 < t < t_td))
    odwraca = ease(pr(t, t_nm, 0.5))
    rzecz(st, t, "sakiewka", J.sakiewka(1), ojc, 46, chwyt=(0.5, 0.15), rot=180 * odwraca)
    if ojc:
        hx, hy = ojc["przod"]["dlon"]
        for n in range(6):  # mole wylatują z pustej sakiewki: trzepot (dwie fazy skrzydeł), każdy w swoją stronę
            f = pr(t, t_gag + 0.14 * n, 1.8)
            if 0 < f < 1:
                kier = (-1.0, 0.6, -0.4, 1.0, -0.8, 0.3)[n]
                st.put(J.cma(int(t * 14 + n) % 2), hx + kier * 170 * f + 22 * math.sin(f * 11 + n), hy - 40 - 230 * f + 14 * math.sin(f * 17 + n),
                       P.lalki + 0.03, h=56 * min(1.0, 0.4 + 2 * f), anchor=(0.5, 0.5), rot=25 * math.sin(f * 13 + n) + 15 * kier)
        kurz = pr(t, t_gag, 0.8)
        if 0 < kurz < 1:  # obłoczek kurzu z sakiewki
            for n in range(5):
                st.put(Z0.prop("kulka"), hx + (n - 2) * 14 * kurz, hy - 30 - 50 * kurz, P.lalki + 0.029, h=10 + 26 * kurz, anchor=(0.5, 0.5),
                       tint=(0.75, 0.7, 0.62), alpha=0.6 * (1 - kurz), shadow=None)
    koniec(st, w, t, extra=(0.82, 0.86, 1.0))


def s_zloto(st, w, t, T):
    """Ciąg „ojciec”: ta sama uliczka, ojciec przed domem, córki w oknie · od pierwszej klatki córki chowają się w oknie,
    a ojciec z pustą sakiewką odwraca się i idzie w prawo do drzwi (wychodzi z kadru); z lewej wbiega biskup ·
    »crept« biskup skrada się na palcach, pastorał zahacza o sznur z praniem ·
    »gold« CIĘCIE na okno: sakiewka leci łukiem przez okno — brzdęk · »slipped away« CIĘCIE: biskup znika za rogiem ·
    gag: pranie ciągnie się za pastorałem."""
    t_cr, t_g, t_sa = sl("zloto", "crept"), sl("zloto", "gold"), sl("zloto", "slipped")
    t_gag = po_kw("zloto", 0.1)
    wx, wy, p_okna = myra_noc_sc(st, t, w, pranie_k=0.0)
    # 4.12 (reżyser: „scena n zaczyna się na nowo, a nie jest kontynuacją n-1”): rodzina z „ojciec” kończy swoją chwilę na oczach
    # widza — córki chowają się w oknie, ojciec wraca do domu — zanim biskup podkradnie się pod okno
    u = K.uk(st, t)
    u.rzedy["za_oknem"] = p_okna
    # Gemini 4.12 (próbka, akt II 00:16–00:18: „pusta ulica po wrzuceniu sakiewki”): po CLINK córki wyskakują w oknie,
    # środkowa unosi sakiewkę, a kamera zostaje szeroko — widać i okno, i biskupa uciekającego z praniem na pastorale
    t_g_ = sl("zloto", "gold")
    wyglad = ease(pr(t, t_g_ + 0.95, 0.3))
    for n, (key, h) in enumerate((("corka1", 300), ("corka2", 280), ("corka3", 260))):
        chowa = ease(pr(t, 0.25 + 0.2 * (2 - n), 0.4)) * (1 - wyglad)
        glowa_y = wy + 50 - 46 * n
        cor = K.lalka(st, t, f"córka {n + 1}", key, wx + (n - 1) * 22, h, y=glowa_y + 0.9 * h + chowa * 160, rzad="za_oknem",
                      flip=1 if n % 2 else -1, wejscie=False, glebia=0.1 * n, sink=chowa, hop=10 * _bump(t, t_g_ + 1.35 + 0.12 * n, 0.3),
                      przod=lambda s, n=n: 40 + 120 * wyglad * (n == 1))
        if n == 1 and wyglad > 0 and cor:
            rzecz(st, t, "sakiewka w oknie", J.sakiewka(0), cor, 40, chwyt=(0.5, 0.15))
    do_domu = pr(t, 0.0, 1.1)
    if do_domu < 1:
        ojc = K.lalka(st, t, "ojciec", "ojciec_myra", lerp(1010, 1480, ease(do_domu)), 380, flip=1, hop=6 * (do_domu > 0.1), wejscie=False,
                      przod=lambda s: 60, lean=-6)
        rzecz(st, t, "sakiewka", J.sakiewka(1), ojc, 46, chwyt=(0.5, 0.15), rot=180)
    # Gemini 3.12 („biskup wchodzi i wychodzi powoli”): wbiega na palcach do połowy uliczki w 1,5 s, potem skrada się
    # skokami „stop — krok” pod praniem (CIĘCIE bliżej), a po rzucie ucieka w 0,8 s
    t_pod = t_cr + 0.8
    plany(st, t, "zloto", (None, 560, 400, 1.1), (t_pod, 360, 350, 1.45), ("gold", wx - 60, wy + 60, 1.45), ("slipped", 480, 400, 1.05))
    wbiega = ease(pr(t, 0.15, t_cr + 0.25))
    kroki = pr(t, t_cr + 0.4, t_g - 0.25 - (t_cr + 0.4))
    skrada = (min(3, int(kroki * 4)) + ease((kroki * 4) % 1.0 if kroki < 1 else 1.0)) / 4 if kroki > 0 else 0.0
    ucieka = ease(pr(t, t_sa - 0.2, 1.5))  # 4.12: ucieka na oczach widza, pranie wlecze się za pastorałem (nie znika w 0,8 s)
    x = lerp(-60, 260, wbiega) + 210 * skrada - 650 * ucieka
    krok = (kroki * 4) % 1.0 if 0 < kroki < 1 else 0.0
    bis = K.lalka(st, t, "biskup Mikołaj", "mikolaj_biskup", x, 400, flip=1 if ucieka == 0 else -1, lean=6 * (ucieka == 0) - 4 * math.sin(math.pi * krok),
                  hop=6 * (0 < wbiega < 1) + 12 * math.sin(math.pi * krok) + 8 * (0 < ucieka < 1), wejscie=False,
                  przod=lambda s: 20 + 120 * _bump(t, t_g, 0.35) + 25 * math.sin(math.pi * krok))
    rzecz(st, t, "pastorał", J.pastoral(), bis, 300, chwyt=(0.79, 0.55), rot=0, reka="tyl")
    # sznur z praniem: zaczepiony o pastorał od chwili, kiedy biskup pod nim przechodzi, potem ciągnie się za nim
    zaczep = t > t_pod + 0.3
    px = 330 if not zaczep else min(330, x + 40)
    st.put(J.pranie(), px, 250 + 30 * zaczep, P.miasto + 0.03, w=780, anchor=(0.5, 0.0), rot=6 * zaczep * math.sin(t * 6))
    lot = pr(t, t_g, 0.7)
    if 0 < lot < 1 and bis:
        hx, hy = bis["przod"]["dlon"]
        st.put(J.sakiewka(0), lerp(hx, wx, lot), lerp(hy, wy, lot) - 140 * math.sin(math.pi * lot), P.lalki + 0.02, h=40, anchor=(0.5, 0.5),
               rot=360 * lot)
    if t_g + 0.7 < t < t_g + 1.6:
        podpis(w, t, "CLINK!", wx, wy - 150, t_g + 0.7, 0.9)
    koniec(st, w, t, extra=(0.72, 0.76, 0.95))


def s_ponczochy(st, w, t, T):
    """Wnętrze domu ojca, palenisko, nad nim sznur z trzema pończochami; ojciec drzemie na ławie · »later retellings«
    druga sakiewka wpada przez okienko · »stockings« CIĘCIE: ląduje w pończosze nad paleniskiem, pończocha napina się ·
    gag: trzecia sakiewka trafia śpiącego ojca w głowę — BONK, nad głową krążą gwiazdki, ojciec chwieje się na nogach.
    Reżyser 3.12 (marker 5,13 s): „dostaje tym w łeb i ma gwiazdki nad głową”; uwaga: „bardzo dziwnie i szybko obciąłeś ujęcie
    po 5:00” — bez cięcia w chwili trafienia (kamera zostaje na planie »stockings«), gwiazdki ok. 1,4 s, ujęcie dłuższe.
    Reżyser 4.12 („na początku ujęcia mało się dzieje”): ciąg „zloto”: od pierwszej klatki sakiewka rzucona przez okno spada na podłogę, turla się, monety się sypią."""
    t_lr, t_st = sl("ponczochy", "later"), sl("ponczochy", "stockings")
    t_gag = po_kw("ponczochy", 0.1)
    # Gemini 3.12 („pończochy statyczne”): CIĘCIE na okienko, sakiewka gramoli się przez parapet, chwieje i skacze;
    # lot do pończochy szybki (0,9 s), bez cięcia przy trafieniu w głowę (reżyser 3.12)
    plany(st, t, "ponczochy", (None, 640, 420, 1.2), ("later", 480, 380, 1.25), ("stockings", 760, 380, 1.7))
    myra_izba_sc(st, t, w)
    for n, x in enumerate((680, 760, 840)):  # pończochy na sznurze nad paleniskiem
        pelna = n == 1 and t > t_st + 0.2
        st.put(J.ponczocha(pelna), x, 300, P.miasto + 0.035, h=110 * (1 + 0.15 * pelna), anchor=(0.5, 0.0), rot=3 * noise(t, 760 + n, 0.5))
    st.put(J.pranie(), 760, 280, P.miasto + 0.034, w=380, anchor=(0.5, 0.0), alpha=0.0)
    # Gemini 4.12 (próbka, akt II 00:20–00:22: „moneta stoi w ramce okna, przyspiesz lot”): druga sakiewka nie czeka na
    # parapecie — od razu wpada przez okno, odbija się od pierwszej sakiewki na podłodze i drugim łukiem trafia w pończochę
    # na »stockings« (lot widać w jednym planie: okno, podłoga i pończochy)
    t0, t_st0 = t_lr + 0.1, t_st - 0.05
    t1 = (t0 + t_st0) / 2
    la, lb = pr(t, t0, t1 - t0), pr(t, t1, t_st0 - t1)
    lot = lb if la >= 1 else 0.0
    if 0 < la < 1:  # okno → odbicie od sakiewki na podłodze
        st.put(J.sakiewka(2), lerp(200, 490, la), lerp(260, STOPY - 40, la * la) - 60 * math.sin(math.pi * la), P.miasto + 0.04, h=40,
               anchor=(0.5, 0.5), rot=300 * la)
    elif 0 < lb < 1:  # odbicie wysokim łukiem do pończochy
        st.put(J.sakiewka(2), lerp(490, 760, lb), lerp(STOPY - 40, 360, lb) - 260 * math.sin(math.pi * lb), P.miasto + 0.04, h=40,
               anchor=(0.5, 0.5), rot=300 + 420 * lb)
    l1 = pr(t, 0.0, 0.55)  # 4.12 (ciąg z „zloto”): sakiewka rzucona przez okno spada na podłogę, monety się sypią
    s1x, s1y = lerp(200, 470, l1), lerp(300, STOPY - 14, l1 * l1) - 60 * math.sin(math.pi * l1)
    st.put(J.sakiewka(0), s1x + 25 * ease(pr(t, 0.55, 0.5)), s1y - 30 * _bump(t, 0.6, 0.22), P.lalki + 0.015, h=56, anchor=(0.5, 0.5),
           rot=360 * l1 + 200 * ease(pr(t, 0.55, 0.5)))
    for n in range(6):
        fm = pr(t, 0.55 + 0.04 * n, 0.6)
        if fm > 0:
            st.put(Z0.prop("kulka"), 495 + (n - 2.5) * 28 * ease_out(fm), STOPY - 10 - 70 * math.sin(math.pi * min(fm, 1)) * (0.5 + 0.1 * n),
                   P.lalki + 0.016, h=18, anchor=(0.5, 0.5), tint=(1.0, 0.82, 0.3), shadow=None)
    oszol = pr(t, t_gag, 1.8)  # po trafieniu: chwieje się, gwiazdki krążą
    chwiej = 9 * math.sin(t * 7) * (1 - oszol) * (oszol > 0)
    ojc = K.lalka(st, t, "ojciec", "ojciec_myra", 1000, 360, flip=-1, lean=-8 + 3 * math.sin(t * 1.5) + chwiej - 10 * _bump(t, t_gag, 0.12),
                  przod=lambda s: 10 + 30 * _bump(t, t_gag + 0.15, 0.3))
    g = glowa(ojc)
    lot3 = pr(t, t_gag - 0.5, 0.5)
    if g and lot3 > 0:
        if lot3 < 1:
            st.put(J.sakiewka(1), lerp(200, g[0], lot3), lerp(260, g[1], lot3) - 100 * math.sin(math.pi * lot3), P.lalki + 0.02, h=40,
                   anchor=(0.5, 0.5), rot=300 * lot3)
        else:  # sakiewka odbija się od głowy i spada mu pod nogi
            f = pr(t, t_gag, 0.5)
            if f < 1:
                st.put(J.sakiewka(1), g[0] + 60 * f, g[1] - 60 * math.sin(math.pi * f * 0.7) + 330 * f * f, P.lalki + 0.02, h=40,
                       anchor=(0.5, 0.5), rot=300 + 400 * f)
            else:
                st.put(J.sakiewka(1), g[0] + 60, STOPY, P.lalki + 0.02, h=40, anchor=(0.5, 1.0))
            podpis(w, t, "BONK!", g[0] - 130, 250, t_gag, 1.3)
    if 0 < oszol < 1:
        gwiazdki_nad(st, ojc, t, k=min(1.0, 4 * oszol, 4 * (1 - oszol)), r=42)
    if t < t_gag:
        podpis(w, t, "Zzz", 1040, 180, 0.6, t_gag - 0.6)
    koniec(st, w, t, extra=(1.0, 0.9, 0.78))


def s_policzek(st, w, t, T):
    """Sala soboru (legenda — kwestia to mówi) · »much later legend« biskupi w ławach kiwają się nad zwojami · »slapped«
    CIĘCIE: Mikołaj robi zamach — PLASK!, tabliczka SLAP! · »church council« CIĘCIE szeroko: biskupi łapią się za mitry ·
    gag: heretyk kręci się jak bąk."""
    t_ml, t_sl, t_cc = sl("policzek", "much"), sl("policzek", "slapped"), sl("policzek", "church")
    t_gag = po_kw("policzek", 0.1)
    plany(st, t, "policzek", (None, 640, 400, 1.0), ("slapped", 600, 340, 1.6), ("church", 640, 390, 1.05), (t_gag, 760, 340, 1.6))
    sobor_sc(st, t, w)
    u = K.uk(st, t)
    u.rzedy["lawy"] = P.lalki - 0.03
    for n, (key, x) in enumerate((("biskup2", 180), ("biskup3", 330), ("biskup4", 1100))):
        szk = K.lalka(st, t, f"biskup {n + 2}", key, x, 380, flip=1 if x < 640 else -1, rzad="lawy", lean=4 * math.sin(t * 2 + n) * (t > t_ml),
                      hop=10 * _bump(t, t_sl + 0.08 + 0.05 * n, 0.25),  # Gemini 3.12: podskakują na plask, nie stoją sztywno
                      przod=lambda s, n=n: 160 * ease(pr(t, t_cc + 0.1 * n, 0.3)) if t > t_cc else 50 + 14 * math.sin(t * 2.2 + 1.7 * n))
        if t < t_cc:
            rzecz(st, t, f"zwój {n + 2}", J.zwoj(), szk, 34, chwyt=(0.5, 0.5))
    u.put("ława", J.lawa_kamienna(), 640, 716, P.lalki - 0.02, "dekoracja", w=1300, anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.3))
    # Gemini 3.12 („policzek sztywny, wolne ręce”): zamach — ręka wysoko za głowę, szybkie uderzenie (0,12 s), heretyk odlatuje
    # w bok i zatacza się
    wzn = ease(pr(t, t_sl - 0.5, 0.35))
    cios = ease_out(pr(t, t_sl - 0.12, 0.12))
    bis = K.lalka(st, t, "biskup Mikołaj", "mikolaj_biskup", 560, 400, flip=1, lean=-6 * wzn * (1 - cios) + 8 * cios * (1 - pr(t, t_sl + 0.3, 0.5)),
                  przod=lambda s: lerp(20 + 150 * wzn, 75, cios) if t < t_sl + 0.5 else lerp(75, 20, ease(pr(t, t_sl + 0.5, 0.4))))
    krec = pr(t, t_gag, 1.2)
    odlot = ease_out(pr(t, t_sl, 0.25))
    K.lalka(st, t, "heretyk", "heretyk", 760 + 55 * odlot, 390, flip=math.cos(krec * 6 * math.pi) if 0 < krec < 1 else -1,
            lean=20 * _bump(t, t_sl + 0.12, 0.45), hop=12 * _bump(t, t_sl + 0.1, 0.25))  # odchyla się od ciosu (w prawo)
    blysk(st, 700, 330, P.lalki + 0.03, t, t_sl, r=260, kolor=(1.0, 0.95, 0.75), dl=0.12)
    if t > t_sl:
        podpis(w, t, "SLAP!", 680, 150, t_sl, 1.4)
    koniec(st, w, t)
    return bis


def s_bari(st, w, t, T):
    """Kościół w Mirze nocą, przez łuk port i czekająca łódź · trzej marynarze z Bari wbiegają na palcach z prawej i stają
    za sarkofagiem · »bones« CIĘCIE bliżej: unoszą wieko — jedna prosta płyta po skosie, obrót na lewym końcu, prawy koniec
    w ich dłoniach · drugi marynarz wyjmuje z wnętrza relikwiarz (złoty błysk), puszczają wieko — łoskot i kurz · na huk
    z lewej kulisy wbiega mnich z miotłą · »sailors« CIĘCIE szerzej: marynarze uciekają z relikwiarzem w prawo, do portu, mnich
    goni ich z miotłą · »Italy« CIĘCIE na łuk: w łodzi trzej marynarze z relikwiarzem odpływają w dal (łódź maleje ku
    horyzontowi), żagiel łopocze, marynarze machają · gag: mnich ciska za łodzią sandałem — sandał wpada do morza tuż za rufą,
    plusk.
    Reżyser 3.12 (marker 2,07 s): „wieko ma być tak” — prosta linia od lewego dołu (lewy koniec sarkofagu) w prawo w górę,
    ok. 22° (Wytyczne 1.32: wieko przyczepione do sarkofagu i do dłoni, marynarze za sarkofagiem). Gemini 3.12 (akt II
    0:34–0:41: „powolne przesunięcia elementów”): marynarze wbiegają i uciekają szybko, mnich wpada na huk wieka (wcześniej stał
    z uniesioną miotłą od pierwszej klatki), a łódź odpływa z marynarzami (wcześniej odpływała pusta, a oni biegli w drugą
    stronę — 1.2)."""
    t_b, t_s, t_it = sl("bari", "bones"), sl("bari", "sailors"), sl("bari", "italy")
    t_gag = po_kw("bari", 0.1)
    t_rel, t_pusc = t_b + 1.1, t_s - 0.45  # drugi marynarz sięga po relikwiarz · wszyscy puszczają wieko
    t_huk = t_pusc + 0.25
    plany(st, t, "bari", (None, 640, 400, 1.0), ("bones", 500, 460, 1.45), (t_s, 820, 400, 1.15), ("italy", 760, 430, 1.35))
    krypta_sc(st, t, w, lodz_k=0.0)
    u = K.uk(st, t)
    # łódź czeka w łuku od pierwszej klatki (zasiew); na »Italy« odpływa w dal: maleje i wspina się ku horyzontowi
    dal = ease(pr(t, t_it + 0.1, T - t_it - 0.3))
    LS = 1.0 - 0.55 * dal
    LX, LY = 700 + 70 * dal, 600 - 130 * dal + 4 * math.sin(t * 1.3)
    # Gemini 4.12 (próbka, akt II 00:34–00:40: „ciasno, żagiel zahacza o elementy, dużo drobnych rzeczy naraz”): w zbliżeniu
    # na sarkofag (od »bones« do cięcia szerzej na »sailors«) łodzi nie ma w kadrze — stoi niżej przy nabrzeżu, za murem
    if sl("bari", "bones") <= t < t_s:
        LY += 260
    LH = 200 * LS
    st.put(J.lodz(True, 1), LX, LY, P.gory + 0.01, h=LH, anchor=(0.5, 1.0), rot=3 * math.sin(t) + 4 * math.sin(t * 7) * (t > t_it))
    if t > t_it - 0.05:  # w łodzi: trzej marynarze (z lewej strony masztu, przed żaglem nie stoją) i relikwiarz
        u.rzedy["lodz"] = P.gory + 0.009
        sk = LH / 200
        for n, key in enumerate(("marynarz1", "marynarz2", "marynarz3")):
            K.lalka(st, t, f"marynarz {n + 1} (w łodzi)", key, LX + (-95 + 34 * n) * sk, 80 * sk, y=LY - 22 * sk, rzad="lodz", flip=1,
                    wejscie=False, shadow=False, przod=150 + 25 * math.sin(t * 9 + n) if n != 1 else 120)
        st.put(J.relikwiarz(), LX - 61 * sk, LY - 96 * sk, P.gory + 0.0095, h=26 * sk, anchor=(0.5, 1.0))
    P_SARK = P.lalki + 0.015  # sarkofag przed marynarzami (stoją za nim), wieko przed sarkofagiem
    u.put("sarkofag", J.sarkofag(False), 460, 716, P_SARK, "dekoracja", w=420, anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.3))
    if t < t_pusc:
        wieko = ease(pr(t, t_b, 0.45))
    else:  # wieko opada na sarkofag (łoskot) i podskakuje
        f = pr(t, t_pusc, 0.25)
        wieko = max(0.0, 1 - f * f) + 0.05 * _bump(t, t_huk + 0.08, 0.08)
    KAT = 22.3 * wieko
    LWX, LWY = 252, 576  # lewy koniec wieka (oś obrotu) na krawędzi sarkofagu
    tg = math.tan(math.radians(KAT))
    st.put(J.wieko(), LWX, LWY, P_SARK + 0.004, w=420, anchor=(0.0, 0.5), rot=-KAT, shadow=(3, 4, 6, 0.3))
    pod = lambda x: (x, LWY - (x - LWX) * tg + 16)  # spód wieka nad punktem x
    kurz = pr(t, t_huk, 0.7)
    if 0 < kurz < 1:  # łoskot: kurz spod wieka na obie strony
        for n in range(8):
            st.put(Z0.prop("kulka"), 460 + (n - 3.5) * 70 * (0.4 + kurz), 572 - 40 * kurz - 12 * (n % 2), P_SARK + 0.006, h=16 + 30 * kurz,
                   anchor=(0.5, 0.5), tint=(0.8, 0.77, 0.7), alpha=0.7 * (1 - kurz), shadow=None)

    def zasieg(S, cel, L=112):  # cel dłoni w zasięgu ręki (dłoń nie odrywa się od barku)
        dx_, dy_ = cel[0] - S[0], cel[1] - S[1]
        d = math.hypot(dx_, dy_)
        return cel if d <= L else (S[0] + dx_ * L / d, S[1] + dy_ * L / d)

    biegna = ease(pr(t, t_s - 0.1, 1.1))
    for n, key in enumerate(("marynarz1", "marynarz2", "marynarz3")):
        x0 = 330 + 130 * n
        x_h = x0 + 60
        wchodzi = ease(pr(t, 0.1 + 0.12 * n, 0.95))  # na palcach z prawej, jeden za drugim
        krok = abs(math.sin(t * 10 + n)) * (0 < wchodzi < 1)
        siega = ease(pr(t, t_b - 0.35, 0.3))

        def reka(s, n=n, x_h=x_h, siega=siega):
            S = s["bark_przod"]
            R0 = (S[0] + 25, S[1] + 112)
            if t >= t_s - 0.1:  # biegną: ręka z przodu
                return 70
            if t < t_b - 0.35:
                return 30 + 40 * krok
            if n == 1 and t >= t_rel:  # drugi: do wnętrza sarkofagu po relikwiarz, potem w górę
                f1, f2 = ease(pr(t, t_rel, 0.25)), ease(pr(t, t_rel + 0.35, 0.3))
                c = (lerp(x_h, 480, f1), lerp(pod(x_h)[1], 560, f1) - 90 * f2)
                return zasieg(S, c)
            if t >= t_pusc:
                return zasieg(S, pod(x_h))
            c = pod(x_h)
            return zasieg(S, (lerp(R0[0], c[0], siega), lerp(R0[1], c[1], siega)))

        x = lerp(1420 + 110 * n, x0, wchodzi) if biegna == 0 else lerp(x0, 1450 + 120 * n, biegna)
        szk = K.lalka(st, t, f"marynarz {n + 1}", key, x, 360, flip=-1 if wchodzi < 1 else 1, hop=8 * krok + 8 * (0 < biegna < 1),
                      wejscie=False, przod=reka, glebia=-1.0, lean=12 * siega * (1 - wieko) * (t < t_s) - 6 * krok)
        if n == 1 and t > t_rel + 0.3 and szk:  # relikwiarz wyłania się z wnętrza (dolna część za przednią ścianą sarkofagu)
            hx, hy = szk["przod"]["dlon"]
            wyj = ease(pr(t, t_rel + 0.3, 0.25))
            st.put(J.relikwiarz(), hx, hy + 50 * (1 - wyj), szk["p"], h=70, anchor=(0.5, 0.08), z=0.08)
            blysk(st, hx, hy - 30, szk["p"] + 0.01, t, t_rel + 0.45, r=200, kolor=(1.0, 0.85, 0.4), dl=0.35)
    # mnich wpada na huk wieka z lewej kulisy, goni marynarzy, staje przy łuku i odwraca się do odpływającej łodzi
    goni = ease(pr(t, t_huk + 0.05, 1.5))
    stoi = t > t_huk + 1.6
    rzut = ease(pr(t, t_gag - 0.15, 0.15))

    def reka_mn(s):
        if t < t_gag - 0.45:
            return 140 + 25 * math.sin(t * 9)  # wygraża pięścią
        if t < t_gag - 0.15:
            return lerp(140, 175, ease(pr(t, t_gag - 0.45, 0.3)))  # zamach za głowę
        return lerp(175, 70, rzut)

    if goni > 0:
        mn = K.lalka(st, t, "mnich", "mnich", lerp(-170, 990, goni), 380, flip=-1 if stoi else 1, hop=7 * (0 < goni < 1), wejscie=False,
                     przod=reka_mn, tyl=lambda s: 150 + 20 * math.sin(t * 9 + 1), lean=10 * (0 < goni < 1) - 6 * rzut)
        rzecz(st, t, "miotła", J.miotla(), mn, 190, chwyt=(0.5, 0.2), rot=-140, reka="tyl")
        if mn and t < t_gag:
            rzecz(st, t, "sandał", J.sandal(), mn, 26, chwyt=(0.5, 0.5))
        lot = pr(t, t_gag, 0.8)
        if mn and 0 < lot < 1:  # sandał łukiem przez łuk kościoła; maleje (leci w dal) i wpada do morza za rufą
            hx, hy = mn["przod"]["dlon"]
            cx_, cy_ = LX + 130 * LS, LY - 18
            gleboko = lot > 0.55
            st.put(J.sandal(), lerp(hx, cx_, ease_out(lot)), lerp(hy, cy_, lot) - 190 * math.sin(math.pi * lot),
                   (P.gory + 0.02) if gleboko else (P.lalki + 0.02), h=26 * (1 - 0.5 * lot), anchor=(0.5, 0.5), rot=600 * lot)
        plusk = pr(t, t_gag + 0.8, 0.6)
        if 0 < plusk < 1:  # plusk za rufą
            for n in range(6):
                a_ = math.pi * (0.15 + 0.7 * n / 5)
                st.put(Z0.prop("kulka"), LX + 130 * LS + 34 * plusk * math.cos(a_), LY - 18 - 40 * plusk * math.sin(a_) + 50 * plusk * plusk,
                       P.gory + 0.02, h=9, anchor=(0.5, 0.5), tint=(0.85, 0.92, 1.0), alpha=1 - plusk, shadow=None)
    koniec(st, w, t, extra=(0.74, 0.78, 0.98))


def podrzut(t, t0, dl=0.7, wys=210):
    """Kij podrzucony z dłoni i złapany z powrotem: (f 0..1, wysokość nad dłonią) w locie, None poza lotem."""
    f = (t - t0) / dl
    return (f, wys * math.sin(math.pi * f)) if 0 <= f < 1 else None


def s_zderzenie(st, w, t, T):
    """Scena przedzielona na pół (Gemini 1:15): z lewej Myra w słońcu (dom z trzema oknami), z prawej śnieg i chata · od
    pierwszej chwili pośrodku zjeżdża pas kurtyny i dzieli scenę · »two visitors« zza kurtyny wychodzą dwaj goście: w lewo,
    na palcach, biskup (staje na prawo od domu, przodem do okien), w prawo, tupiąc, kozioł z kijem (staje na lewo od drzwi
    chaty) · »saint« biskup wyjmuje zza pazuchy sakiewkę · »window« CIĘCIE na lewą połowę: zamach i sakiewka leci łukiem
    w środkowe okno — CLINK! · »goat« CIĘCIE na prawą połowę: kozioł podrzuca kij i łapie · »door« CIĘCIE bliżej: trzy razy wali
    końcem kija w drzwi chaty · gag: CIĘCIE szeroko: kozioł żongluje kijem — dwa podrzuty z obrotami, łapie i kłania się:
    „TA-DA!”.
    Reżyser 3.12: „zrób tę scenę od nowa, nie wiadomo, skąd co leci; kozioł ma żonglować kijem” — każda rzecz w locie ma
    widoczny początek (dłoń) i koniec (okno, drzwi, dłoń). Gemini 3.12 (akt II 0:42–0:49): „biskup przesuwa się w bok
    i zasłania elementy” i martwe sekundy na początku — goście wychodzą zza środkowej kurtyny i stoją z boku tego, w co rzucają
    i w co walą (okno i drzwi zostają odsłonięte, Wytyczne 1.32), kurtyna pada od pierwszej klatki."""
    t_tv, t_sa, t_wi = sl("zderzenie", "two"), sl("zderzenie", "saint"), sl("zderzenie", "window")
    t_go, t_do = sl("zderzenie", "goat"), sl("zderzenie", "door")
    t_gag = po_kw("zderzenie", 0.1)
    t_ck = t_go + 0.35  # cięcie na kozła dopiero, kiedy CLINK! chwilę powisi nad oknem
    plany(st, t, "zderzenie", (None, 640, 380, 1.0), ("window", 350, 430, 1.75), (t_ck, 945, 450, 1.75), ("door", 935, 475, 1.95),
          (t_gag, 760, 390, 1.15))
    strona = "lewa" if t_wi <= t < t_ck else ("prawa" if t_ck <= t < t_gag else None)  # bliski plan jednej połowy
    dzielona_sc(st, t, w, kurtyna_k=pr(t, 0.1, 0.7), strona=strona)
    OKNO = (330, 476)  # środkowe okno domu Miry (dom_myra(2), w = 460 przy x = 330)
    XB, XK = 505, 800  # biskup na prawo od domu (okna odsłonięte) · kozioł na lewo od drzwi chaty (drzwi x ≈ 913)

    # --- biskup: zza kurtyny na palcach, sakiewka zza pazuchy, rzut w okno (zwrócony w lewo)
    t_wyj, t_rz = t_sa + 0.25, t_wi + 0.12
    wych = ease(pr(t, t_tv - 0.25, 0.9))
    x_b = lerp(600, XB, wych)
    krok_b = abs(math.sin(t * 11)) * (0 < wych < 1)

    def reka_b(s):
        S = s["bark_przod"]
        R0 = (S[0] - 25, S[1] + 118)
        piers = s["punkt"](160, 300)
        if t < t_wyj:
            return 25 + 30 * krok_b
        if t < t_wyj + 0.5:  # dłoń za pazuchę i z powrotem z sakiewką
            f = ease(pr(t, t_wyj, 0.25)) - ease(pr(t, t_wyj + 0.3, 0.2)) * 0.6
            return (lerp(R0[0], piers[0], f), lerp(R0[1], piers[1], f))
        if t < t_rz:  # zamach w dół i do tyłu, potem rzut w górę do przodu
            f = ease(pr(t, t_rz - 0.45, 0.3))
            return lerp(40, -30, f) if t < t_rz - 0.12 else lerp(-30, 120, pr(t, t_rz - 0.12, 0.12))
        return lerp(120, 25, ease(pr(t, t_rz + 0.2, 0.5)))

    bis = K.lalka(st, t, "biskup Mikołaj", "mikolaj_biskup", x_b, 380, flip=-1, hop=5 * krok_b, wejscie=False,
                  k=ease(pr(t, t_tv - 0.35, 0.3)), lean=-4 * krok_b, przod=reka_b)
    rzecz(st, t, "pastorał", J.pastoral(), bis, 290, chwyt=(0.79, 0.55), rot=0, reka="tyl")
    if bis and t_wyj + 0.25 <= t < t_rz:
        rzecz(st, t, "sakiewka", J.sakiewka(0), bis, 36, chwyt=(0.5, 0.2))
    lot = pr(t, t_rz, 0.55)
    if bis and 0 < lot < 1:  # sakiewka łukiem z dłoni do okna; w otworze maleje i znika w środku
        wpada = pr(lot, 0.8, 0.2)
        st.put(J.sakiewka(0), lerp(XB - 75, OKNO[0], ease_out(lot)), lerp(400, OKNO[1], lot) - 120 * math.sin(math.pi * lot), P.lalki + 0.02,
               h=36 * (1 - 0.5 * wpada), anchor=(0.5, 0.5), rot=-300 * lot, alpha=1 - wpada)
    if t_rz + 0.55 < t < t_ck:
        podpis(w, t, "CLINK!", OKNO[0], 300, t_rz + 0.55, t_ck - t_rz - 0.55)

    # --- kozioł: zza kurtyny w prawo, podrzut kija na »goat«, pukanie w drzwi na »door«, żonglerka (gag)
    wych_k = ease(pr(t, t_tv - 0.15, 0.8))
    x_k = lerp(680, XK, wych_k)
    tup = abs(math.sin(t * 9)) * (0 < wych_k < 1)
    puk = max(_bump(t, t_do + 0.03 + k * 0.24, 0.11) for k in range(3))  # jak puk3_mocno na »door«
    gotow = ease(pr(t, t_do - 0.45, 0.35)) * (1 - ease(pr(t, t_do + 0.75, 0.4)))
    rzuty = [(t_go + 0.15, 0.6, 170)] + [(t_gag + 0.15, 0.75, 230), (t_gag + 1.0, 0.75, 230)]
    w_locie = next((r_ for r_ in ((podrzut(t, a_, d_, h_), a_) for a_, d_, h_ in rzuty) if r_[0]), None)
    rzut_k = max((_bump(t, a_ - 0.04, 0.12) + _bump(t, a_ + d_, 0.12) for a_, d_, h_ in rzuty), default=0)

    def reka_k(s, g=gotow, u=puk):
        S = s["bark_przod"]
        if g > 0:  # pukanie: cel od barku (kozioł zwrócony w prawo, drzwi po prawej; chata niska — kij w dół)
            return (S[0] + lerp(30, lerp(45, 65, u), g), S[1] + lerp(105, lerp(100, 95, u), g))
        return 60 + 80 * rzut_k

    koz = K.lalka(st, t, "kozioł", "koziol", x_k, 380, flip=1, hop=9 * tup, wejscie=False, k=ease(pr(t, t_tv - 0.25, 0.3)), przod=reka_k,
                  lean=4 * puk - 8 * _bump(t, t_gag + 1.95, 0.3) + 3 * tup)
    if koz:
        hx, hy = koz["przod"]["dlon"]
        if w_locie:
            (f, wys), a_ = w_locie
            obroty = 1 if a_ < t_gag else 2
            st.put(J.kij(), hx, hy - wys, koz["p"], h=160, anchor=(0.5, 0.72), rot=lerp(-8, -8 - 360 * obroty, f), z=0.08)
        else:
            rzecz(st, t, "kij", J.kij(), koz, 160, chwyt=(0.5, 0.72), rot=lerp(-8, lerp(95, 128, puk), gotow))
    if t > t_gag + 1.75:
        podpis(w, t, "TA-DA!", XK + 20, 170, t_gag + 1.75, max(0.6, min(1.2, T - t_gag - 2.5)))  # odjeżdża przed cięciem
    koniec(st, w, t)


def s_koniec2(st, w, t, T):
    """Ciąg „zderzenie”: ta sama przedzielona scena, biskup przy domu Miry, kozioł z kijem przy chacie (kłania się po TA-DA!) ·
    od pierwszej klatki kurtyna środkowa odjeżdża w górę, spod rampy wyjeżdża pas morza · z lewej kulisy wpływa statek i staje
    przy brzegu Miry · »long trip« biskup wskakuje na pokład, statek rusza powoli w lewo, kozioł macha mu kijem na pożegnanie
    · »America« na burcie tabliczka NICHOLAS · »new name« tabliczka obraca się na SANTA CLAUS · »new body« na prawym żaglu
    rośnie cień krępego, brzuchatego Mikołaja · »new coat« żagle robią się czerwone, statek odpływa za lewą kulisę (w „ameryka”
    wpływa z prawej — ten sam kierunek ruchu).
    Reżyser 4.12: kozioł nie może zniknąć na cięciu z „zderzenie” (był 2:37.96, a 2:38.16 już go nie było), a przemiana biskupa
    jest jedna — na dachu w „ameryka” (wcześniej biskup przemieniał się tu na pokładzie i drugi raz w Nowym Jorku)."""
    t_lt, t_am, t_nn, t_bd, t_nc = (sl("koniec2", s_) for s_ in ("long", "america", "name", "body", "coat"))
    plany(st, t, "koniec2", (None, 640, 400, 1.0), ("america", 600, 440, 1.2), ("coat", 640, 400, 1.0))
    dzielona_sc(st, t, w, kurtyna_k=1.0 - pr(t, 0.0, 0.6))
    morze_k = ease(pr(t, 0.3, 0.6))  # pas morza wyjeżdża spod rampy (nie wyłania się z przezroczystości)
    st.put(J.morze(), CX, 760 + 130 * (1 - morze_k), P.lalki + 0.03, w=2400, h=110, anchor=(0.5, 1.0), shadow=None)
    POKLAD = 627  # górna krawędź burty statku (statek h = 380 przy y = 740): tu stoją stopy pasażera
    # Gemini 4.12 (próbka, akt II 00:54–01:00): „łódka za długo przesuwa się na dole, żagiel zachodzi na drzewko po lewej” —
    # statek staje przy brzegu Miry i kołysze się (tabliczka, cień i żagle zmieniają się na stojącym statku), a na »new coat«
    # z czerwonymi żaglami odpływa szybko w lewo: żagiel mija drzewko w ułamku sekundy, nie wisi nad nim
    przyplywa = ease_out(pr(t, 0.5, t_lt - 0.8))
    znika = pr(t, t_nc + 0.3, 0.6) ** 2  # rusza z miejsca i przyspiesza
    sx = lerp(-520, 470, przyplywa) if znika == 0 else lerp(470, -700, znika)  # 470: żagle między drzewkiem a kozłem
    kol = 6 * math.sin(t * 1.6)
    rot_s = 2 * math.sin(t * 1.2)
    st.put(J.statek(), sx, 740 + kol, P.lalki + 0.025, h=380, anchor=(0.5, 1.0), rot=rot_s)
    czerw = ease(pr(t, t_nc, 0.5))
    if czerw > 0:  # „new coat”: żagle czerwienieją (ten sam statek w czerwonych żaglach przenika na wierzch)
        st.put(J.statek((196, 38, 36)), sx, 740 + kol, P.lalki + 0.0251, h=380, anchor=(0.5, 1.0), rot=rot_s, alpha=czerw, shadow=None)
    cien = ease(pr(t, t_bd - 0.1, 0.6))
    if cien > 0:  # „new body”: na prawym żaglu rośnie cień brzuchatego Mikołaja
        f = J.figura("mikolaj_usa1823")
        st.put(f.body, sx + 128, 712 + kol, P.lalki + 0.0252, h=lerp(90, 175, cien) * f.ch / f.wys, anchor=(0.5, f.stopa / f.ch),
               sx=lerp(0.7, 1.25, cien), tint=(0.12, 0.06, 0.05) if czerw < 0.5 else (0.3, 0.02, 0.02), alpha=0.55 * cien, shadow=None)
    if t_am < t:
        nap = "NICHOLAS" if t < t_nn + 0.2 else "SANTA CLAUS"
        obrot = abs(math.cos(math.pi * pr(t, t_nn - 0.1, 0.4))) if t_nn - 0.1 < t < t_nn + 0.3 else 1.0
        wjazd = ease(pr(t, t_am, 0.4))
        # tabliczka na burcie, nad rampą (Gemini 3.12: tabliczki NICHOLAS / SANTA CLAUS przy samym dole kadru, ucięte)
        st.put(J.tag(nap, 40), sx - 40, 652 + kol + 60 * (1 - wjazd), P.lalki + 0.034, h=44, anchor=(0.5, 0.5), sx=max(0.05, obrot),
               alpha=wjazd)
    # pasażer: biskup na brzegu (tam, gdzie stał w „zderzenie”) → skok na pokład → płynie
    skok = pr(t, t_lt - 0.15, 0.55)
    if t < t_lt - 0.15:
        f0 = ease(pr(t, t_lt - 1.0, 0.6))
        px, py = lerp(505, 520, f0), STOPY
    else:
        f = ease(skok)
        px, py = lerp(520, sx - 70, f), lerp(STOPY, POKLAD + kol, f) - 90 * math.sin(math.pi * skok)
    hop = 4 * (t < t_lt - 0.15 and 0 < pr(t, t_lt - 1.0, 0.6) < 1)
    gl = 6.0 if t >= t_lt + 0.15 else 0.0  # nad burtą: przed statkiem (żagiel za pasażerem), na brzegu za pasem morza
    bis = K.lalka(st, t, "biskup Mikołaj", "mikolaj_biskup", px, 380, y=py, flip=-1 if t < t_lt - 1.0 else (1 if t < t_lt + 0.5 else -1),
                  wejscie=False, hop=hop, przod=lambda s: 30 + 90 * _bump(t, t_lt + 0.1, 0.3) + 60 * _bump(t, t_lt + 1.2, 0.5),
                  rzad="lalki", glebia=gl)
    rzecz(st, t, "pastorał", J.pastoral(), bis, 290, chwyt=(0.79, 0.55), reka="tyl")
    # kozioł z „zderzenie” zostaje przy chacie: kończy ukłon, patrzy za statkiem i macha kijem na pożegnanie
    macha = ease(pr(t, t_lt + 0.6, 0.3))
    koz = K.lalka(st, t, "kozioł", "koziol", 800, 380, flip=-1 if t > t_lt - 0.4 else 1, wejscie=False,
                  lean=-8 * (1 - ease(pr(t, 0.0, 0.5))), przod=lambda s: 60 + macha * (70 + 35 * math.sin(t * 7)))
    rzecz(st, t, "kij", J.kij(), koz, 160, chwyt=(0.5, 0.72), rot=-8 + macha * (30 + 20 * math.sin(t * 7)))
    if t > t_lt + 0.9:
        podpis(w, t, "BYE!", 800, 200, t_lt + 0.9, 1.3)
    koniec(st, w, t)


# ---------------------------------------------------------------- akt III · czerwony płaszcz (Ameryka → Finlandia → Laponia)

def _po_srodku(cx, cy, th, hc):
    """Stopa lalki (punkt obrotu `lean`) tak, żeby środek ciała był w (cx, cy) przy obrocie th stopni (salto wokół środka)."""
    r = math.radians(th)
    return cx - hc * math.sin(r), cy + hc * math.cos(r)


RENIFERY_NY = ((935, 648, 0.016), (1015, 620, 0.012), (1095, 648, 0.016), (1175, 620, 0.012))  # x, stopy, plan nad P.lalki


def s_ameryka(st, w, t, T):
    """Dachy Nowego Jorku nocą, od pierwszej klatki (twarde cięcie z aktu II, bez kurtyny i budowy — Gemini 3.12) · od
    pierwszej klatki z prawej wlatuje nad dachy ten sam statek co w „koniec2” (czerwone żagle, SANTA CLAUS na burcie; odpłynął
    w lewo, wpływa z prawej — ten sam kierunek ruchu), biskup zeskakuje z pokładu na dach przy kominie, statek odlatuje w lewo
    nad kominem (reżyser 4.12: wcześniej 2,5 s stania przy kominie) · »Santa Claus« biskup obraca się trzy i pół raza (reżyser 3.12, marker 2,60 s:
    „3x go obróć i lepiej przekształć, lepsze efekty”) — co pół obrotu miga Mikołaj w czerwieni, spirala złotych gwiazdek,
    czerwona poświata, na koniec obłok i błysk; zostaje Mikołaj · »poem« CIĘCIE: przejazd w bok po dachach · »sleigh« sanie
    zjeżdżają na nitkach (przodem do Mikołaja) · »reindeer« renifery wskakują po kolei tuż obok Mikołaja, wyżej i więksi
    (marker 8,67 s: „niech będą bliżej Mikołaja i wyżej i większe mają być troszkę”), spięte lejcami · »chimney« CIĘCIE:
    Mikołaj skacze saltem do góry nogami, głową w komin, i utyka — wystają nogi (marker 9,10 s: „jak skacze obróć go do
    góry nogami, głową do komina”) · gag: renifery zawracają głowami naprzód, wolny lejc zaczepiają mu o pas i ciągną
    za tułów (marker 9,10 s: „przesuń te renifery, niech go ciągną głowami za tułów”) — trzy szarpnięcia, PYK! obłok sadzy,
    Mikołaj wylatuje saltem i ląduje na nogach, renifery padają na nosy."""
    t_sc, t_po, t_sl, t_rd, t_ch = (sl("ameryka", s_) for s_ in ("santa", "poem", "sleigh", "reindeer", "chimney"))
    t_gag = po_kw("ameryka", 0.1)
    t_obr, t_hak, t_ciag = t_gag + 0.05, t_gag + 0.4, t_gag + 0.65  # renifery zawracają · lejc na pas · ciągną
    t_pop = t_ciag + 0.8
    kx, ky = KOMIN_NY
    plany(st, t, "ameryka", (None, kx + 230, 420, 1.3), ("santa", kx + 110, 410, 1.95), ("poem", 560, 380, 1.1), ("sleigh", 760, 360, 1.05),
          ("chimney", 720, 450, 1.4), (t_gag, 840, 440, 1.2))
    dachy_sc(st, t, w)
    # statek z „koniec2” wlatuje z prawej, biskup zeskakuje z pokładu na dach, statek odlatuje w lewo (za kominem)
    t_sk = 1.0
    wlot, odlot = ease_out(pr(t, 0.0, t_sk)), ease(pr(t, t_sk + 0.5, 1.3))
    shx, shy = lerp(kx + 820, kx + 330, wlot) - 1250 * odlot, lerp(560, 712, wlot) - 330 * odlot
    if odlot < 1:
        kol = 5 * math.sin(t * 1.6)
        st.put(J.statek((196, 38, 36)), shx, shy + kol, P.lalki - 0.004, h=380, anchor=(0.5, 1.0), rot=2 * math.sin(t * 1.2) - 6 * odlot)
        st.put(J.tag("SANTA CLAUS", 40), shx - 40, shy - 88 + kol, P.lalki - 0.0035, h=44, anchor=(0.5, 0.5))
    skok_b = pr(t, t_sk, 0.5)
    if skok_b <= 0:
        bx, by = shx - 70, shy - 113 + 5 * math.sin(t * 1.6)
    else:
        f_ = ease(skok_b)
        bx, by = lerp(kx + 260, kx + 120, f_), lerp(712 - 113, 712, f_) - 110 * math.sin(math.pi * skok_b)
    H_M, HC = 330, 165  # Mikołaj: wysokość, środek ciała nad stopą
    # »Santa Claus«: 3,5 obrotu (kończy przodem do komina); co pół obrotu miga druga lalka, od 5. krawędzi już tylko Mikołaj
    # Gemini 4.12 (próbka, akt III 00:04–00:08: „skoki między stanami skokowe, połącz płynniej zmianę stroju”): 3,5 obrotu
    # w 1,7 s zamiast 1 s — przy 12 kl./s pół obrotu trwało mniej niż 2 klatki i lalki migały bez obrotu; teraz każda
    # zamiana wypada na krawędzi kartki (sx ≈ 0), a obrót widać
    t_ob, OB = t_sc - 0.15, 1.7
    ob = pr(t, t_ob, OB)
    fi = 3.5 * ease(ob)
    sx = math.cos(2 * math.pi * fi)
    kr = math.floor(2 * fi + 0.5)  # ile razy lalka stanęła bokiem
    santa = t >= t_ob + OB or (ob > 0 and (kr % 2 == 1 or kr >= 5))
    unies = 40 * math.sin(math.pi * ob) if 0 < ob < 1 else 0.0
    if 0 < ob < 1:
        st.put(J.glow(), kx + 120, 520 - unies, P.lalki + 0.005, w=520, anchor=(0.5, 0.5), mode="add", alpha=0.55 * math.sin(math.pi * ob),
               shadow=None, tint=(1.0, 0.45, 0.35))
        for j in range(14):  # spirala złotych gwiazdek wokół lalki, od stóp do głowy; z tyłu za lalką, z przodu przed nią
            a_ = 2 * math.pi * (j / 14 + 2.2 * fi)
            yy_ = lerp(690, 330, (j / 14 + 1.4 * ob) % 1.0) - unies
            st.put(Z0.prop("gwiazdka"), kx + 120 + 120 * math.cos(a_), yy_ + 18 * math.sin(a_), P.lalki + (0.02 if math.sin(a_) > 0 else 0.0),
                   h=26 + 10 * math.sin(a_), anchor=(0.5, 0.5), rot=400 * ob + 40 * j, alpha=min(1.0, 4 * math.sin(math.pi * ob)), shadow=None,
                   tint=(1.0, 0.85, 0.4))
    if not santa:
        bis = K.lalka(st, t, "biskup Mikołaj", "mikolaj_biskup", bx, 360, y=by, rzad="lalki", flip=sx if ob > 0 else -1, glebia=-0.5,
                      lift=unies, wejscie=False, przod=lambda s: 30 + 25 * math.sin(t * 2.2) + 80 * _bump(t, t_sk + 0.05, 0.4))
        rzecz(st, t, "pastorał", J.pastoral(), bis, 270, chwyt=(0.79, 0.55), reka="tyl")
    else:
        wy = pr(t, t_ch - 0.3, 0.5)         # salto do góry nogami nad komin
        nur = pr(t, t_ch + 0.2, 0.18)       # wsuwa się głową w komin
        ciag = pr(t, t_ciag, t_pop - t_ciag)  # trzy szarpnięcia renifery
        lot = pr(t, t_pop, 0.55)            # wylatuje saltem i ląduje na nogach
        szarp = sum(ease(pr(ciag, j / 3, 0.12)) for j in range(3)) / 3
        if lot > 0:
            th = -180 + 180 * ease(lot)
            cx, cy = lerp(kx, kx + 160, lot), lerp(580 - 45, 547, lot) - 250 * math.sin(math.pi * lot)
        elif nur > 0:
            th = -180 + (6 * math.sin(t * 16) * (t < t_ciag) + 4 * math.sin(t * 30) * (ciag > 0)) * (nur >= 1)
            cx, cy = kx, lerp(380, 580, nur * nur) - 8 * math.sin(math.pi * pr(t, t_ch + 0.38, 0.2)) - 45 * szarp
        elif wy > 0:
            th = -180 * ease(wy)
            cx, cy = lerp(kx + 120, kx, ease(wy)), lerp(712 - HC, 380, ease(wy)) - 150 * math.sin(math.pi * wy)
        else:
            th, cx, cy = 0.0, kx + 120, 712 - HC
        xf, yf = _po_srodku(cx, cy, th, HC)
        reka = (lambda s: 180) if 0 < wy and lot < 1 else (lambda s: 40 + 100 * _bump(t, t_sc + 1.3, 0.8) + 60 * _bump(t, t_ob + OB + 0.05, 0.3))
        mik = K.lalka(st, t, "Mikołaj w czerwieni", "mikolaj_nast_red", xf, H_M, y=yf, flip=sx if ob < 1 else -1, rzad="lalki", glebia=-0.5,
                      lean=th, lift=unies, przod=reka, tyl=(lambda s: 175) if 0 < wy and lot < 1 else 10, wejscie=False)
        pas = mik["punkt"](150, 420) if mik else None
    if 0.82 < ob < 1 or 0 < pr(t, t_ob + OB - 0.18, 0.5) < 1:  # obłok na końcu przemiany
        dym = pr(t, t_ob + OB - 0.18, 0.5)
        for n in range(14):
            a_ = n * 2 * math.pi / 14
            r_ = 80 + 100 * ease_out(dym)
            st.put(Z0.prop("kulka"), kx + 120 + r_ * math.cos(a_), 500 + 1.1 * r_ * math.sin(a_), P.lalki + 0.025, h=26 + 22 * dym, anchor=(0.5, 0.5),
                   tint=(0.97, 0.95, 0.95), alpha=min(1.0, 3 * (1 - dym)), shadow=None)
    blysk(st, kx + 120, 520, P.lalki + 0.03, t, t_ob + OB - 0.16, r=460, kolor=(1.0, 0.55, 0.45), dl=0.25)
    sanie = ease(pr(t, t_sl - 0.2, 0.9))
    if sanie > 0:  # sanie przodem w lewo — renifery stoją przed nimi, przy Mikołaju
        J.hang(st, J.sanie_mikolaja(), 1265, 470, P.lalki + 0.005, sanie, t, 970, h=170, drop=500, sway=0.6, strings=(0.2, 0.8), sx=-1)
    obrot = [pr(t, t_obr + 0.06 * n, 0.2) for n in range(4)]
    przes = ease(pr(t, t_obr + 0.1, 0.4))
    pada = [ease(pr(t, t_pop + 0.04 * n, 0.3)) for n in range(4)]
    obroze = []
    u = K.uk(st, t)
    for n, (x0, y0, dp) in enumerate(RENIFERY_NY):
        k = pr(t, t_rd + 0.18 * n, 0.45)
        if k <= 0:
            obroze.append(None)
            continue
        x = lerp(x0 + 340, x0, ease_out(k)) if k < 1 else x0
        y = (y0 - 260 * math.sin(math.pi * k) * (k < 1)) if k < 1 else y0
        # gag: zawracają (głowami w prawo, od komina) i stają w jednym rzędzie za kominem
        x, y = lerp(x, 885 + 90 * n, przes), lerp(y, 672, przes)
        kier = -math.cos(math.pi * obrot[n])
        biegna = ciag > 0 and lot <= 0 if santa else False
        faza = 1 if (k < 1 or (biegna and int(t * 9 + n) % 2)) else 0
        rot = (10 + 3 * math.sin(t * 20 + n)) * biegna + 30 * pada[n]  # po PYK! lecą do przodu na nosy
        x += 6 * math.sin(t * 18 + n) * biegna + 45 * pada[n]
        y += 10 * pada[n]
        hr = 230
        sk = hr / 300
        u.put(f"renifer {n + 1}", J.renifer(n, faza), x, y, P.lalki + dp, "rzecz", h=hr, anchor=(0.5, 1.0), sx=math.copysign(max(abs(kier), 0.04), kier),
              rot=rot * (1 if kier > 0 else -1))
        obroze.append((x + kier * (236 - 160) * sk, y - (300 - 165) * sk))
    if all(obroze):  # lejce: renifery spięte jeden za drugim
        LEJC = dict(width=3.4, color=(226, 184, 100), alpha=0.95)  # złocone lejce (widać je na ciemnej cegle)
        st.line(obroze, P.lalki + 0.02, **LEJC)
        c0 = obroze[0]
        if santa and pas and t > t_hak and lot <= 0.85:  # wolny lejc zaczepiony o pas Mikołaja — ciągną za tułów
            hak = ease(pr(t, t_hak, 0.25))
            kon = (lerp(c0[0] - 20, pas[0], hak), lerp(c0[1] + 60, pas[1], hak) - 90 * math.sin(math.pi * hak))
            st.line([c0, kon], P.lalki + 0.02, **LEJC)
        else:  # wolny koniec lejca zwisa u przedniego renifera
            st.line([c0, (c0[0] - 20 + 6 * math.sin(t * 3), c0[1] + 60)], P.lalki + 0.02, **LEJC)
    dym = pr(t, t_pop, 0.7)
    if 0 < dym < 1:  # PYK! — obłok sadzy z komina
        for n in range(16):  # kłąb, nie wieniec: kulki w różnej odległości i wielkości
            a_ = n * 2.4
            r_ = (0.25 + 0.75 * ((n * 7) % 10) / 10) * (15 + 80 * ease_out(dym))
            st.put(Z0.prop("kulka"), kx + r_ * math.cos(a_), ky - 20 - 70 * dym + 0.8 * r_ * math.sin(a_), P.lalki + 0.035,
                   h=(30 + 14 * (n % 3)) * (0.6 + 0.6 * dym), anchor=(0.5, 0.5), tint=(0.42, 0.4, 0.4), alpha=min(1.0, 2.5 * (1 - dym)), shadow=None)
    if t > t_pop:
        podpis(w, t, "POP!", kx - 70, 340, t_pop, 0.6)
    koniec(st, w, t, extra=(0.82, 0.84, 1.0))


def s_oboz(st, w, t, T):
    """Obóz Unii zimą o zmierzchu, rząd żołnierzy rozbity na szybkie cięcia (Gemini 3.12) · zbliżenie: Nast przy desce
    szkicuje; podpis „Thomas Nast” · »Nast« ołówek kreśli — na kartce wyrasta mały Mikołaj z workiem · »presents« CIĘCIE:
    sanie z parą reniferów w zaprzęgu (renifery przed saniami — reżyser 3.12, marker 4,10 s) zlatują długim łukiem zza
    prawego górnego rogu kadru („wydłuż to, jak on leci zza kadru”) i lądują w obozie · »soldiers« CIĘCIE bliżej: żołnierze
    łapią skarpety z dzwoneczkami · »rounder« CIĘCIE: Mikołaj w saniach nadyma się · »jollier« podskakuje i promienieje ·
    gag (Gemini 3.12: „sklejka bez celu” — teraz widać przyczynę i skutek): CIĘCIE na brzuch Mikołaja — guzik odskakuje
    z błyskiem · CIĘCIE na Nasta i żołnierzy przesuniętych w lewo, żeby byli w kadrze (marker 9,33 s) — guzik wlatuje z
    prawej i trafia Nasta w czoło, dopiero wtedy gwiazdki (marker 9,33 s: „tu dostaje w głowę i dopiero pokaż gwiazdki”);
    żołnierze machają skarpetami, dzwoneczki dzwonią."""
    t_na, t_pr, t_so, t_ro, t_jo = (sl("oboz", s_) for s_ in ("nast", "presents", "soldiers", "rounder", "jollier"))
    t_gag = po_kw("oboz", 0.1)
    t_ciecie, t_hit = t_gag + 0.35, t_gag + 0.75  # cięcie na Nasta · guzik trafia w czoło
    SX = 900  # sanie po wylądowaniu (środek płóz)
    # Gemini 4.12 (próbka, akt III 00:16–00:20: „zbyt dużo obiektów na jednym kadrze”): zbliżenie na żołnierzy łapiących
    # skarpety bez deski Nasta z lewej i sanek z prawej przy krawędziach (wyżej i bliżej: ręce, skarpety, głowy)
    plany(st, t, "oboz", (None, 200, 470, 1.8), ("nast", 235, 560, 2.3), ("presents", 880, 400, 1.15), ("soldiers", 450, 330, 2.3),
          ("rounder", 880, 440, 1.55), (t_gag - 0.05, 870, 520, 2.0), (t_ciecie, 360, 450, 1.38))
    oboz_sc(st, t, w)
    u = K.uk(st, t)
    u.put("deska Nasta", J.deska_kreslarska(), 220, 716, P.lalki + 0.01, "rzecz", h=230, anchor=(0.5, 1.0))
    trafiony = _bump(t, t_hit + 0.15, 0.35)
    nast = K.lalka(st, t, "Thomas Nast", "nast", 110, 360, flip=1, przod=lambda s: 70 + 28 * math.sin(t * 9) * (t < t_hit), lean=-14 * trafiony
                   + 4 * math.sin(t * 4.5) * (t < t_pr),  # szkicuje zamaszyście od pierwszej klatki
                   wejscie=False)
    gwiazdki_nad(st, nast, t, k=pr(t, t_hit, 0.15) * (1 - pr(t, t_hit + 1.3, 0.3)), r=46)
    podpis(w, t, "Thomas Nast", 150, 130, 0.2, 2.4)
    rys = ease(pr(t, t_na - 0.1, 0.8))  # na kartce wyrasta mały Mikołaj z workiem
    if rys > 0:
        st.put(J.worek(True), 262, 548, P.lalki + 0.013, h=26 * rys, anchor=(0.5, 1.0))
        K.lalka(st, t, "Mikołaj na rysunku", "mikolaj_nast_red", 238, 70 * rys + 1, y=552, flip=1, wejscie=False, rzad="rekwizyty")
    L = pr(t, t_pr - 0.25, 1.25)  # długi przelot zza prawego górnego rogu
    if L > 0:
        sx_ = lerp(1650, SX, ease_out(L))
        sy_ = lerp(40, 712, ease(L)) - 14 * _bump(t, t_pr + 1.05, 0.15)
        nachyl = -12 * (1 - ease(L))
        lata = L < 1
        renifery = []
        for n, (dx, dy, dp) in enumerate(((-195, 0, 0.022), (-245, -24, 0.018))):  # para w zaprzęgu przed saniami
            rx, ry = sx_ + dx * (1 - 0.15 * lata), sy_ + dy + (8 * math.sin(t * 9 + n) - 30) * lata
            st.put(J.renifer(n + 4, 1 if lata and int(t * 8 + n) % 2 else 0), rx, ry, P.lalki + dp, h=150, anchor=(0.5, 1.0), sx=-1,
                   rot=nachyl)
            renifery.append((rx - 38, ry - 68))
        przod_sanek = (sx_ - 112, sy_ - 112)
        for c in renifery:  # lejce od uprzęży reniferów do przodu sanek
            st.line([c, przod_sanek], P.lalki + 0.023, width=2.6, color=(226, 184, 100), alpha=0.95)
        st.put(J.sanie_mikolaja(), sx_, sy_, P.lalki + 0.02, h=150, anchor=(0.5, 1.0), sx=-1, rot=nachyl)
        key = "mikolaj_nast_red" if t < t_ro else "mikolaj_nast_red2"
        mik = K.lalka(st, t, "Mikołaj Nasta", key, sx_ - 20, 260 * (1 + 0.06 * ease(pr(t, t_ro, 0.5))), y=sy_ - 60, flip=-1, wejscie=False,
                      lean=nachyl, przod=lambda s: 120 * _bump(t, t_so, 0.5) + 30 + 90 * _bump(t, t_jo + 0.2, 0.4), hop=10 * _bump(t, t_jo + 0.2, 0.4))
        if t > t_jo:
            st.put(J.glow(), sx_ - 20, sy_ - 220, P.lalki + 0.025, w=300, anchor=(0.5, 0.5), mode="add", alpha=0.35 * _bump(t, t_jo + 0.3, 0.6),
                   shadow=None, tint=(1.0, 0.7, 0.6))
        brzuch = mik["punkt"](150, 360) if mik else (sx_ - 20, sy_ - 200)
        lot = pr(t, t_gag, t_hit - t_gag)  # guzik: z brzucha Mikołaja (PING!) prosto w czoło Nasta
        czolo = nast["punkt"](172, 112) if nast else (118, 300)
        if 0 < lot < 1:
            st.put(J.guzik(), lerp(brzuch[0], czolo[0], lot), lerp(brzuch[1], czolo[1], lot) - 150 * math.sin(math.pi * lot), P.lalki + 0.04, h=22,
                   anchor=(0.5, 0.5), rot=1100 * lot, shadow=None)
        elif lot >= 1:  # odbity guzik spada pod nogi Nasta
            od = pr(t, t_hit, 0.5)
            st.put(J.guzik(), czolo[0] + 60 * od, czolo[1] - 70 * math.sin(math.pi * min(od, 1) * 0.6) + 420 * od * od, P.lalki + 0.04, h=22,
                   anchor=(0.5, 0.5), rot=600 * od, shadow=None)
        blysk(st, brzuch[0], brzuch[1], P.lalki + 0.045, t, t_gag, r=160, kolor=(1.0, 0.95, 0.7), dl=0.12)  # PING! guzik odskakuje
    st.put(J.namiot_unii(1), 1060, 716, P.lalki + 0.005, h=220, anchor=(0.9, 1.0), rot=-80 * ease(pr(t, t_pr + 0.1, 0.4)))
    for n, (key, x) in enumerate((("zolnierz_unii", 450), ("zolnierz_unii2", 560), ("zolnierz_unii4", 340))):  # przesunięci w lewo (marker 9,33 s)
        lot = pr(t, t_so - 0.1 + 0.2 * n, 0.5)
        macha = 22 * math.sin(t * 10 + n * 1.7) * (lot >= 1)
        szk = K.lalka(st, t, f"żołnierz {n + 1}", key, x, 360, flip=1, przod=lambda s, n=n: 150 * ease(pr(t, t_so + 0.2 * n, 0.3)) + macha,
                      hop=10 * _bump(t, t_so + 0.4 + 0.2 * n, 0.3) + 6 * _bump(t, t_ciecie + 0.3 + 0.15 * n, 0.25))
        if szk and 0 < lot:
            hx, hy = szk["przod"]["dlon"]
            if lot < 1:
                st.put(J.skarpeta_dzwonek(n), lerp(SX - 80, hx, lot), lerp(540, hy, lot) - 120 * math.sin(math.pi * lot), P.lalki + 0.03, h=62,
                       anchor=(0.5, 0.5), rot=400 * lot)
            else:
                rzecz(st, t, f"skarpeta {n + 1}", J.skarpeta_dzwonek(n), szk, 62, chwyt=(0.3, 0.08), rot=1.6 * macha)
    koniec(st, w, t, extra=(1.0, 0.9, 0.86))


def s_drukarnia(st, w, t, T):
    """Drukarnia z prasą · Nast i drukarz przy prasie, na stole odbitka z lalką Mikołaja · »rounder« lalka Mikołaja nadyma się ·
    »jollier« CIĘCIE: „HO HO HO!” — Mikołaj promienieje · »red« CIĘCIE: płyta prasy zjeżdża — płaszcz z brązowego robi się
    czerwony · gag: guzik odskakuje i trafia drukarza w czoło („OUCH!”)."""
    t_ro, t_jo, t_rd = sl("drukarnia", "rounder"), sl("drukarnia", "jollier"), sl("drukarnia", "red")
    t_gag = po_kw("drukarnia", 0.1)
    plany(st, t, "drukarnia", (None, 640, 400, 1.05), ("rounder", 560, 420, 1.35), ("jollier", 540, 360, 1.7), ("red", 700, 400, 1.25),
          (t_gag, 860, 380, 1.5))
    plyta = _bump(t, t_rd, 0.4)
    drukarnia_sc(st, t, w)
    st.put(J.plyta_prasy(), 900, 470 + 120 * plyta, P.miasto + 0.025, w=300, anchor=(0.5, 0.0), alpha=bk(w, 0.5))
    key = "mikolaj_nast_tan" if t < t_ro else ("mikolaj_nast_tan2" if t < t_rd + 0.2 else "mikolaj_nast_red")
    K.lalka(st, t, "Mikołaj Nasta", key, 560, 360, flip=1, przod=lambda s: 40 + 80 * _bump(t, t_jo + 0.3, 0.6), hop=6 * _bump(t, t_jo + 0.3, 0.6))
    if t > t_jo:
        podpis(w, t, "HO HO HO!", 560, 110, t_jo, 1.8)
    K.lalka(st, t, "Nast", "nast", 260, 380, flip=1, przod=lambda s: 60 + 20 * math.sin(t * 5))
    dr = K.lalka(st, t, "drukarz", "drukarz_xix", 1040, 370, flip=-1, lean=-14 * _bump(t, t_gag + 0.4, 0.3), przod=lambda s: 140 * _bump(t, t_rd - 0.2, 0.5) + 30)
    lot = pr(t, t_gag, 0.4)
    g = glowa(dr)
    if g and 0 < lot < 1:
        st.put(J.guzik(), lerp(600, g[0], lot), lerp(470, g[1] + 30, lot) - 60 * math.sin(math.pi * lot), P.lalki + 0.03, h=18, anchor=(0.5, 0.5))
    if t > t_gag + 0.4:
        podpis(w, t, "OUCH!", 1040, 140, t_gag + 0.4, 1.0)
    koniec(st, w, t, extra=(1.0, 0.94, 0.86))


def s_fin_zmiana(st, w, t, T):
    """Fińska izba ok. 1900 z pierwszą choinką · dwoje dzieci przy choince · »changed jobs« kozioł odkłada dzban ·
    »taking food« CIĘCIE: sięga po szynkę — gospodyni klepie go w łapę · »bringing gifts« CIĘCIE: wyjmuje z worka paczkę ·
    gag: paczka jest owinięta w jego stary kożuch."""
    t_cj, t_tf, t_bg = sl("fin_zmiana", "changed"), sl("fin_zmiana", "taking"), sl("fin_zmiana", "bringing")
    t_gag = po_kw("fin_zmiana", 0.1)
    plany(st, t, "fin_zmiana", (None, 640, 400, 1.05), ("taking", 520, 430, 1.45), ("bringing", 640, 430, 1.4), (t_gag, 620, 470, 1.8))
    izba1900_sc(st, t, w)
    u = K.uk(st, t)
    u.put("stół", J.stol_dlugi(), 470, 716, P.lalki + 0.02, "dekoracja", w=520, anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.3))
    if bk(w, 0.6) >= 1:
        st.put(J.kosc_szynki(), 430, 716 - 205 * 520 / 1100 + 6, P.lalki + 0.021, h=40, anchor=(0.5, 1.0))
    koz = K.lalka(st, t, "kozioł", "koziol", 640, 380, flip=-1 if t < t_bg else 1,
                  przod=lambda s: (40 + 70 * ease(pr(t, t_tf, 0.4)) - 70 * _bump(t, t_tf + 0.7, 0.4)) if t < t_bg else 90)
    if t < t_cj + 0.3:
        rzecz(st, t, "dzban", J.dzban(3), koz, 60, chwyt=(0.88, 0.4))
    elif t < t_cj + 0.8:
        st.put(J.dzban(3), 560, 600, P.lalki + 0.021, h=60, anchor=(0.5, 1.0))
    if t > t_bg - 0.2:
        rzecz(st, t, "paczka", J.paczka_kozuch() if t > t_gag else J.paczka(0), koz, 56, chwyt=(0.5, 0.12))
    u.put("worek", J.worek(True), 760, 716, P.lalki + 0.01, "rzecz", h=130, anchor=(0.5, 1.0))
    K.lalka(st, t, "gospodyni", "gospodyni1900", 300, 370, flip=1, przod=lambda s: 40 + 110 * _bump(t, t_tf + 0.6, 0.3))
    if t > t_tf + 0.6:
        podpis(w, t, "SLAP!", 480, 160, t_tf + 0.6, 0.9)
    for n, (key, x) in enumerate((("dziecko1900a", 1000), ("dziecko1900b", 1120))):
        K.lalka(st, t, f"dziecko {n + 1}", key, x, 240, flip=-1, hop=6 * _bump(t, t_bg + 0.5, 0.5), przod=lambda s: 100 * ease(pr(t, t_bg + 0.3, 0.4)))
    koniec(st, w, t, extra=(1.0, 0.94, 0.84))


def s_futro(st, w, t, T):
    """Szkolna zabawa gwiazdkowa ok. 1920 · kosmaty Mikołaj w kożuchu od pierwszej klatki z workiem na plecach: sznur worka
    przez przednie ramię, dłoń trzyma go na piersi (reżyser 3.12: „już od początku Mikołaj ma mieć worek na plecach”,
    marker 0,40 s: „tak ma trzymać ten worek Mikołaj”); w drugiej ręce dzban · »swapped« w drzwiach sali — dzban wypada mu
    z ręki i turla się · »giving« CIĘCIE bliżej: sięga przez ramię do worka i wyjmuje paczkę · CIĘCIE na dzieci (Gemini 3.12:
    „zbyt długie stanie i czekanie na ruch”): dzieci wychylają się i wyciągają ręce po paczkę · »shaggy fur« CIĘCIE:
    zbliżenie, kożuch się jeży · »scared« CIĘCIE: ryczy z łapami w górze — dzieci uciekają na ławki · gag: najmniejsza
    dziewczynka ryczy na niego głośniej (ROAAAR!!), Mikołaj podskakuje.
    Reżyser 4.12 („na początku ujęcia mało się dzieje”): drzwi sali otwarte od pierwszej klatki, Mikołaj wychodzi z ciemnego otworu (nie stoi w sali przed zamkniętymi drzwiami)."""
    t_sw, t_gi, t_sh, t_sc = (sl("futro", s_) for s_ in ("swapped", "giving", "shaggy", "scared"))
    t_gag = po_kw("futro", 0.1)
    t_dz = t_gi + 1.6  # cięcie na dzieci
    # Gemini 3.12 (nic pół-kadrem przy krawędzi): plan »giving« ciaśniej, żeby pierwsza dziewczynka nie stała przecięta prawą
    # krawędzią; plan dzieci zaczyna się za Mikołajem — z lewej wchodzi tylko jego ręka z paczką, bez paska twarzy przy brzegu
    plany(st, t, "futro", (None, 520, 410, 1.15), ("swapped", 330, 420, 1.45), ("giving", 330, 440, 1.95), (t_dz, 870, 450, 1.6),
          ("shaggy", 330, 330, 2.0), ("scared", 640, 420, 1.15), (t_gag, 700, 440, 1.35))
    drzwi = 1.0  # 4.12: drzwi sali otwarte od pierwszej klatki — Mikołaj nie może stać w sali przed zamkniętymi drzwiami
    szkola_sc(st, t, w, drzwi_k=drzwi)
    u = K.uk(st, t)
    u.put("ławka", J.lawka_szkolna(), 820, 716, P.lalki + 0.02, "dekoracja", w=560, anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.3))
    # Gemini 4.12 (próbka, akt III 00:22–00:26: „ruch wolny i przewidywalny — przytnij powolne podejście”): wychodzi z drzwi
    # ciężkimi susami w 1,2 s (nie przez 2,9 s), staje, rozgląda się po sali i tupie, aż dzban wypada mu z ręki na »swapped«
    wchodzi = ease(pr(t, 0.0, 1.2))  # wychodzi z ciemnego otworu drzwi od pierwszej klatki
    ryk = _bump(t, t_sc + 0.2, 0.5)
    jezy = _bump(t, t_sh + 0.3, 0.5)
    mx = lerp(190, 400, wchodzi)

    def reka(s):  # sznur na piersi → przez ramię do worka → paczka do dzieci → łapy w górę (ryk)
        bx, by = s["bark_przod"]
        a_, b_ = ease(pr(t, t_gi, 0.25)), ease(pr(t, t_gi + 0.35, 0.3))
        x = lerp(lerp(bx - 28, bx - 62, a_), bx + 100, b_)
        y = lerp(lerp(by + 74, by - 18, a_), by + 30, b_) + 70 * math.sin(math.pi * b_)  # łukiem w dół, nie przez bark
        return w_zasiegu(s, (lerp(x, bx + 50, ryk), lerp(y, by - 110, ryk)))
    mik = K.lalka(st, t, "Mikołaj w kożuchu", "mikolaj_kozuch", mx, 400 * (1 + 0.05 * jezy), flip=1 + 0.12 * jezy, wejscie=False,
                  przod=reka, tyl=45 + 100 * ryk, lift=60 * _bump(t, t_gag + 0.5, 0.3),
                  hop=14 * abs(math.sin(math.pi * 3 * min(1.0, t / 1.2))) * (t < 1.2) + 8 * _bump(t, 1.55, 0.25),
                  lean=6 * math.sin(math.pi * 3 * min(1.0, t / 1.2)) * (t < 1.2) - 6 * _bump(t, 1.5, 0.5))

    def przy_lalce():  # worek na plecach: szyja przy tylnym barku, sznur przez przednie ramię do dłoni na piersi; wchodzi z lalką
        tb, pb = mik["bark_tyl"], mik["bark_przod"]
        szyja = (tb[0] - 18, tb[1] - 26)
        u.put("worek", J.worek(True), szyja[0], szyja[1], mik["p"] - 0.002, "rzecz", h=170, anchor=(0.5, 0.25), rot=25 + mik["rot"])
        ramie = (pb[0] + 26, pb[1] + 6)
        koniec_sznura = mik["przod"]["dlon"] if t < t_gi else (ramie[0] - 6, ramie[1] + 34)
        st.line([szyja, ramie, koniec_sznura], mik["p"] + 0.0005, width=3.0, color=(120, 64, 40), alpha=0.95)
    if mik:
        przy_lalce()
    if 1.25 < t < t_sw + 0.1:  # dzban w drugiej ręce, kiedy Mikołaj stoi już w drzwiach (wcześniej zasłania go futryna)
        rzecz(st, t, "dzban", J.dzban(2), mik, 56, chwyt=(0.88, 0.4), reka="tyl")
    elif t >= t_sw + 0.1:
        f = pr(t, t_sw + 0.1, 0.45)  # dzban wypada z ręki i turla się po podłodze
        x0 = lerp(190, 400, ease(pr(t_sw + 0.1, 0.3, t_gi - 0.3))) + 70
        st.put(J.dzban(2), x0 + 60 * f, lerp(560, 712, min(1.0, f * 1.4)), P.lalki + 0.02, h=56, anchor=(0.5, 1.0), rot=120 * f)
    if t > t_gi + 0.3:  # paczka wyjęta z worka
        rzecz(st, t, "paczka", J.paczka(1), mik, 50, chwyt=(0.5, 0.12))
    uciekaja = ease(pr(t, t_sc + 0.2, 0.5))
    ciekawe = ease(pr(t, t_dz + 0.1, 0.4)) * (1 - ease(pr(t, t_sh + 0.1, 0.25)))  # wychylają się po paczkę, kożuch ich płoszy
    wyskakuje = ease(pr(t, t_gag - 0.15, 0.3))  # najmniejsza wskakuje na ławkę przed resztę i ryczy
    for n, (key, x, h) in enumerate((("dziecko1920a", 700, 250), ("dziecko1920b", 800, 240), ("dziecko1920d", 900, 230), ("dziecko1920c", 1000, 200))):
        x = x - 25 * ciekawe * (n < 3) + (60 * uciekaja if n != 3 else lerp(60 * uciekaja, -110, wyskakuje))
        K.lalka(st, t, f"dziecko {n + 1}", key, x, h, flip=-1, lift=90 * uciekaja if n != 3 else lerp(90 * uciekaja, 90, wyskakuje),
                rzad="lalki", glebia=2.0 * (n == 3) * wyskakuje,
                hop=8 * _bump(t, t_sc + 0.3, 0.4) + 6 * _bump(t, t_dz + 0.3 + 0.12 * n, 0.25), lean=-9 * ciekawe * (n < 3) + 5 * jezy,
                przod=lambda s, n=n: (160 * uciekaja + 85 * ciekawe * (1 - uciekaja)) if n != 3 else 160 * _bump(t, t_gag, 0.5) + 40 + 50 * ciekawe)
    if t > t_gag:
        podpis(w, t, "ROAAAR!!", 890, 215, t_gag, 1.4)
    K.lalka(st, t, "nauczycielka", "nauczycielka1920", 1170, 380, flip=-1, lean=-6 * ryk, przod=lambda s: 40 + 50 * ciekawe)
    koniec(st, w, t, extra=(1.0, 0.95, 0.86))


def s_radio(st, w, t, T):
    """Z lewej studio radiowe 1927, z prawej kąt domu z radiem · »1927« zapala się lampka ON AIR · »Uncle Markus« CIĘCIE:
    wujek Markus przy mikrofonie, podpis „Uncle Markus” · »really lived« CIĘCIE szeroko: fale radiowe na nitkach płyną od
    mikrofonu do radia · gag: chłopiec przy radiu podskakuje i przewraca krzesło."""
    t_19, t_um, t_rl = sl("radio", "nineteen"), sl("radio", "uncle"), sl("radio", "really")
    t_gag = po_kw("radio", 0.1)
    plany(st, t, "radio", (None, 640, 400, 1.0), ("uncle", 400, 400, 1.45), ("really", 640, 390, 1.0), (t_gag, 1040, 440, 1.45))
    radio_sc(st, t, w, on_air=t > t_19)
    u = K.uk(st, t)
    u.put("mikrofon", J.mikrofon(), 470, 716, P.lalki + 0.015, "rzecz", h=330, anchor=(0.5, 1.0))
    K.lalka(st, t, "wujek Markus", "markus", 360, 380, flip=1, przod=lambda s: 60 + 40 * abs(math.sin(t * 4)) * (t > t_um))
    podpis(w, t, "Uncle Markus", 360, 120, t_um, 2.8)
    for n in range(4):  # fale radiowe na nitkach płyną przez kadr
        f = pr(t, t_rl + 0.25 * n, 1.4)
        if 0 < f < 1:
            J.hang(st, J.fala_radiowa(), lerp(520, 980, f), 260 + 30 * n, P.lalki + 0.03, 1.0, t, 980 + n, w=120, drop=300, sway=0.6)
    skacze = _bump(t, t_gag + 0.2, 0.35)
    krzeslo_rot = 85 * ease(pr(t, t_gag + 0.3, 0.3))
    u.put("krzesło", J.krzeslo_drewniane(), 1140, 716, P.lalki + 0.012, "rzecz", h=180, anchor=(0.2, 1.0), rot=krzeslo_rot)
    K.lalka(st, t, "chłopiec", "chlopiec1927", 1090, 250, flip=-1, lift=60 * skacze, przod=lambda s: 160 * skacze + 20)
    koniec(st, w, t)


UCHO_KANAL = (827, 372)  # kanał ucha Korvatunturi w kadrze (ucho_fjeld h=560 na 820/640)


def s_korva(st, w, t, T):
    """Fjeldy Laponii w dzień · od pierwszej klatki z góry na nitce zjeżdża radio z lampką ON AIR (reżyser 4.12: bez pustego
    początku) · »1927« fale płyną nad fjeldami · »host«
    obok radia zjeżdża na nitce wujek Markus i mówi · »Uncle Markus« CIĘCIE: zbliżenie na radio i Markusa, podpis „Uncle
    Markus”, z głośnika wylatują fale · »told« CIĘCIE (Gemini 3.12: „przez kilka sekund nic się nie dzieje”): zza zaspy
    wyskakują fińskie dzieci, fale do nich dolatują, przykładają dłonie do uszu · »Santa« CIĘCIE szeroko: fale płyną ku
    horyzontowi · »Korvatunturi« fjeld wyrasta zza horyzontu · »Ear Fell« CIĘCIE: zbocze składa się w ucho z profilu (obręcz
    w kształcie C, płatek — Gemini 3.12: „wielkie oko/okrąg”) i drga · CIĘCIE bliżej: głosiki „PONY!”, „SLED!”, „DOLL!”
    wlatują do ucha, ucho drga za każdym razem · gag: ostatni głosik woła „MULLED WINE!” — ucho się wzdryga, a w rogu sceny
    wyskakuje kozioł i podnosi głowę (wcześniej go nie ma: Gemini 3.12 — postacie przy brzegu kadru pół-kadrem)."""
    t_19, t_ho, t_um, t_to, t_sa, t_k, t_ef, t_cw = (sl("korva", s_) for s_ in ("nineteen", "host", "uncle", "told", "santa", "korvatunturi",
                                                                                "ear", "wish"))
    t_gag = po_kw("korva", -0.15)  # reżyser 4.12: gag nie upchnięty w ostatnią sekundę — MULLED WINE! zaraz po DOLL! (WYDLUZ)
    t_gl = t_ef + 0.9  # głosiki wlatują do ucha
    # Gemini 4.12 (próbka, akt III 00:30–00:42): „statyczne radio i Uncle Markus, w 00:38 znów sam odbiornik — wejdź szybciej
    # na wielkie ucho”: na »Santa« CIĘCIE na horyzont bez radia (radio i Markus odjechali za kadrem), fjeld rośnie od razu,
    # na »Korvatunturi« składa się w ucho, na »Ear Fell« ucho drga
    plany(st, t, "korva", (None, 640, 380, 1.0), ("uncle", 400, 270, 1.6), ("told", 960, 470, 1.6), ("santa", 760, 380, 1.0),
          ("korvatunturi", 820, 370, 1.25), (t_gl - 0.1, 790, 350, 1.35), (t_gag, 900, 420, 1.25))
    wejscia = [t_gl + 0.45 * n + 0.75 for n in range(3)] + [t_gag + 1.05]  # chwile, gdy głosik wpada do kanału
    drgnij = sum(_bump(t, tw, 0.18) for tw in wejscia[:3]) + 2.5 * _bump(t, wejscia[3], 0.3) + 1.5 * _bump(t, t_ef + 0.1, 0.3)
    fjeldy_sc(st, t, w, ucho_wys=ease(pr(t, t_sa, 1.0)), ucho_k=ease(pr(t, t_k, 1.4)), ucho_rot=4 * math.sin(t * 40) * min(1.0, drgnij))
    zniknij = 1.0 if t < t_sa else 0.0  # na »Santa« cięcie: radio i Markus zostają poza nowym planem
    zjezdza = ease(pr(t, -0.3, 1.0)) * zniknij  # w pierwszej klatce radio już zjeżdża
    markus = ease(pr(t, sl("korva", "radio") - 0.3, 0.6)) * zniknij  # zjeżdża już na »radio«, nie po nim
    if zjezdza > 0:  # radio na nitce nad fjeldami (wujek Markus mówi z radia, 1927)
        # radio wisi o 55 px niżej niż w PC: lampka ON AIR była ucięta górną krawędzią w zbliżeniu »Uncle Markus« i w planie
        # szerokim (ta sama klasa błędu co tabliczki przy krawędzi, Gemini 3.12)
        gada = sum(_bump(t, t_19 + 0.3 + 0.5 * n, 0.22) for n in range(7)) if t >= t_19 else 0.0  # podskakuje przy każdej fali
        J.hang(st, J.radio_szafka(), 300, 205 - 14 * gada, P.lalki + 0.02, zjezdza, t, 1990, h=200 * (1 + 0.05 * gada), drop=520, sway=0.5)
        # Gemini („ON AIR nic nie robi”): lampka zapala się na »1927« — z błyskiem rusza audycja i fale (dźwięk „radio” w tej chwili)
        nadaje = t >= t_19
        st.put(J.lampka_on_air(nadaje), 300, 155 - 520 * (1 - zjezdza), P.lalki + 0.021, w=120, anchor=(0.5, 0.5))
        if nadaje:
            st.put(J.glow(), 300, 155 - 520 * (1 - zjezdza), P.lalki + 0.0215, w=200, anchor=(0.5, 0.5), mode="add",
                   alpha=0.3 + 0.15 * math.sin(t * 6) + 0.5 * _bump(t, t_19 + 0.1, 0.3), shadow=None, tint=(1.0, 0.4, 0.3))
        for n in range(7):  # fale z głośnika: najpierw do dzieci (»told«), potem ku horyzontowi, gdzie wyrośnie Korvatunturi
            t0 = t_19 + 0.3 + 0.5 * n
            cel = (1010, 470) if t0 + 0.8 < t_sa else (820, 330)
            f = pr(t, t0, 1.5)
            if 0 < f < 1:
                st.put(J.fala_radiowa(), lerp(390, cel[0], f), lerp(355, cel[1], f) + 10 * math.sin(t * 5 + n), P.lalki + 0.022, w=150 * (1 - 0.4 * f),
                       anchor=(0.5, 0.5), alpha=1 - f * 0.6)
    for n in range(4):  # po cięciu na horyzont fale audycji wpływają z lewej i płyną ku rosnącemu fjeldowi
        f = pr(t, t_sa + 0.05 + 0.35 * n, 1.3)
        if 0 < f < 1:
            st.put(J.fala_radiowa(), lerp(-60, 820, f), lerp(300 + 30 * n, 330, f) + 10 * math.sin(t * 5 + n), P.lalki + 0.022, w=150 * (1 - 0.4 * f),
                   anchor=(0.5, 0.5), alpha=1 - f * 0.6)
    if markus > 0:  # wujek Markus zjeżdża na nitce obok radia i mówi
        my = lerp(-140, 460, back(min(markus, 1.0), 1.2))
        mk = K.lalka(st, t, "wujek Markus", "markus", 540, 300, y=my, flip=-1, wejscie=False,
                     przod=lambda s: 70 + 45 * abs(math.sin(t * 4.5)) * (t > t_ho), tyl=20 + 25 * abs(math.sin(t * 3.1 + 1)))
        if mk:
            g = mk["punkt"](152, 30)
            st.line([(g[0], -220), g], mk["p"] - 0.001, width=1.1, color=(70, 56, 44), alpha=0.7)
        podpis(w, t, "Uncle Markus", 560, 120, t_ho, 0.9)
    dzieci = ease(pr(t, t_to + 0.05, 0.35)) * (1 - ease(pr(t, t_sa - 0.35, 0.3)))  # nurkują za zaspę przed cięciem na horyzont
    for n, (key, x, h) in enumerate((("dziecko1920a", 900, 230), ("dziecko1920b", 1010, 220), ("dziecko1920c", 1110, 190))):
        if dzieci > 0:  # fińskie dzieci wyskakują zza zaspy i nasłuchują (dłoń przy uchu)
            K.lalka(st, t, f"dziecko {n + 1}", key, x, h, flip=-1, sink=0.75 * (1 - dzieci), wejscie=False, hop=6 * _bump(t, t_to + 0.8 + 0.15 * n, 0.25),
                    przod=lambda s: (s["punkt"](120, 120)) if t > t_to + 0.6 else 20)
    for n, txt in enumerate(("PONY!", "SLED!", "DOLL!")):  # głosiki wlatują z lewej prosto do kanału ucha
        f = pr(t, t_gl + 0.45 * n, 0.75)
        if 0 < f < 1:
            st.put(J.tag(txt, 30), lerp(-60, UCHO_KANAL[0], ease(f)), lerp(220 + 90 * n, UCHO_KANAL[1], ease(f)) - 60 * math.sin(math.pi * f),
                   P.lalki + 0.02, h=84 * (1 - 0.6 * f), anchor=(0.5, 0.5))
    # Gemini 4.12 (akt III 00:42: „MULLED WIN… przycięty po prawej”): tabliczka nie wlatuje zza prawej krawędzi — woła ją kozioł,
    # który wyskakuje w rogu sceny: rodzi się cała w kadrze nad nim (0,25 s), dopiero potem leci do kanału ucha
    koz = ease(pr(t, t_gag - 0.1, 0.35))
    krzyk = pr(t, t_gag + 0.2, 0.25)
    f = pr(t, t_gag + 0.45, 0.6)
    if krzyk > 0 and f < 1:
        st.put(J.tag("MULLED WINE!", 30), lerp(1000, UCHO_KANAL[0], ease(f)), lerp(250, UCHO_KANAL[1], ease(f)) - 50 * math.sin(math.pi * f),
               P.lalki + 0.02, h=84 * back(min(krzyk, 1.0), 1.4) * (1 - 0.7 * f), anchor=(0.5, 0.5))
    if koz > 0:  # kozioł wyskakuje w rogu sceny dopiero w gagu i woła z łapą przy pysku
        K.lalka(st, t, "kozioł w rogu sceny", "koziol6", 1150, 300, flip=-1, sink=1 - 0.75 * koz, wejscie=False,
                lean=-10 * _bump(t, t_gag + 0.25, 0.3) + 8 * _bump(t, t_gag + 1.1, 0.3),
                przod=lambda s: 40 + 110 * _bump(t, t_gag + 0.3, 0.45))
    koniec(st, w, t)


def _gora_listow(SY=650):
    """Kopiec listów wokół skrzynki w „koniec3”: (x, y, obrót, wzór, chwila lądowania od pierwszego listu, x startu, y startu),
    rzędy od dołu — każdy węższy, ostatni list na szczycie nad skrzynką."""
    import random as _r
    r = _r.Random(412)
    out = []
    rzedy = 9
    for k in range(rzedy):
        hw = 165 * (1 - k / (rzedy + 0.3))
        y = SY - 16 - 27 * k
        n = max(1, int(2 * hw / 40) + 1)
        for j in range(n):
            x = 1040 + (-hw + (2 * hw) * (j + 0.5) / n if n > 1 else 0) + r.uniform(-7, 7)
            out.append([x, y + r.uniform(-4, 4), r.uniform(-28, 28), r.randrange(3)])
    N_ = len(out)
    zr = ((560, 80), (1520, 120), (1040, -80), (700, -40), (1400, -20))
    for i, e in enumerate(out):
        x0, y0 = zr[i % len(zr)]
        e += [1.05 * (i / N_) ** 0.8, x0 + r.uniform(-60, 60), y0 + r.uniform(-30, 30)]
    return [tuple(e) for e in out]


GORA_LISTOW = _gora_listow()


def s_koniec3(st, w, t, T):
    """Ciąg „korva”: to samo zbocze pod uchem w tym samym dziennym świetle, kozioł z „korva” wystaje z zaspy · w ujęciu zapada
    zmierzch: słońce zachodzi za dalekie fjeldy, niebo różowieje · od pierwszych chwil Mikołaj w czerwieni wjeżdża saniami
    z lewej, a kozioł na jego widok nurkuje w zaspę (zasiew: za chwilę rogi wyrosną cieniowi Mikołaja) · reniferami pod
    ucho (»red coat« już stoi) — sanie i renifery wyżej, na śniegu, całe widoczne (reżyser 3.12: „wyżej te sanie, żeby było
    widać sanki, i wyżej te renifery”), renifery spięte lejcami z saniami · »reindeer« CIĘCIE na renifery (bez Mikołaja
    uciętego przy brzegu): parskają parą · »address« pod uchem ze śniegu wyskakuje skrzynka pocztowa, wlatują do niej listy
    z obu stron, coraz gęściej, aż skrzynkę zasypuje góra listów (reżyser 4.12) · »why« CIĘCIE na Mikołaja: rozkłada ręce, nad nim „?”; za saniami na śniegu kładzie się jego długi cień
    w zachodzącym słońcu · »still« drapie się po głowie i patrzy w dół, na cień · »goat« CIĘCIE na cień: z głowy cienia
    wyrastają rogi · gag: Mikołaj podskakuje z wrażenia — cień z rogami podskakuje razem z nim — potem łapie się obiema
    rękami za głowę i trzęsie ze strachu (reżyser 4.12) · twarde cięcie na akt IV.
    Gemini 3.12 (akt III 0:39–0:50): „motyw z rogami dobry, ale droga do niego zbyt powolna” — sanie wjeżdżają od początku,
    cień rośnie od »why«, a rogi wyrastają na słowie."""
    t_rc, t_rd, t_ad, t_wh, t_st, t_g = (sl("koniec3", s_) for s_ in ("red", "reindeer", "address", "why", "still", "goat"))
    t_gag = po_kw("koniec3", 0.05)
    SY = 650  # płozy sań i kopyta reniferów (wyżej niż rampa — reżyser 3.12)
    plany(st, t, "koniec3", (None, 640, 400, 1.0), ("reindeer", 1085, 470, 1.5), ("why", 520, 430, 1.55),
          ("goat", 400, 495, 1.45))  # na „goat” kamera na cieniu za saniami
    zachod = ease(pr(t, 0.2, 2.6))
    fjeldy_sc(st, t, w, pora="dzien", ucho_k=1.0, zachod=zachod)
    nurek = ease(pr(t, 0.9, 0.4))  # kozioł z „korva” patrzy na sanie i nurkuje w zaspę
    K.lalka(st, t, "kozioł w rogu sceny", "koziol6", 1150, 300, flip=-1, sink=0.25 + 0.75 * nurek, wejscie=False,
            lift=40 * math.sin(math.pi * pr(t, 0.9, 0.3)), lean=-25 * nurek, przod=lambda s: 40 + 60 * (1 - nurek))
    for n in range(8):  # śnieg pryska, kiedy kozioł znika w zaspie
        g = pr(t, 1.2, 0.6)
        if 0 < g < 1:
            st.put(Z0.prop("kulka"), 1150 + (n - 3.5) * 22 * (0.5 + g), 690 - 80 * math.sin(math.pi * g) * (0.6 + 0.08 * n), P.lalki + 0.03,
                   h=14, anchor=(0.5, 0.5), alpha=0.9 * (1 - g), tint=(1.0, 1.0, 1.0), shadow=None)
    wysk = pr(t, t_ad - 0.1, 0.45)  # »address«: pod uchem ze śniegu wyskakuje skrzynka pocztowa
    if wysk > 0:
        st.put(J.skrzynka(), 1040, SY + 160 * (1 - back(min(wysk, 1.0), 1.8)), P.lalki - 0.002, h=170, anchor=(0.5, 1.0))
    # reżyser 4.12 (akt III 0:48): „tak wrzucaj te listy do skrzynki, żeby ją po chwili zasypać górą listów” — listy lecą
    # z obu stron i z góry coraz gęściej, pierwsze wpadają w szczelinę, potem rośnie z nich kopiec, aż skrzynka (i nogi
    # reniferów) znika pod górą listów, zanim kamera wróci do Mikołaja na »why«
    for i_, (lx, ly, lrot, lv, lt, x0, y0) in enumerate(GORA_LISTOW):
        tl = t_ad + 0.25 + lt
        f = pr(t, tl - 0.42, 0.42)
        if f <= 0:
            continue
        if f < 1:
            st.put(J.koperta(lv), lerp(x0, lx, ease(f)), lerp(y0, ly, ease(f)) - 110 * math.sin(math.pi * f), P.lalki + 0.013 + 0.00004 * i_,
                   h=40, anchor=(0.5, 0.5), rot=lrot + 260 * (1 - f) * (1 if i_ % 2 else -1), shadow=(2, 3, 4, 0.3))
        else:
            st.put(J.koperta(lv), lx, ly - 7 * _bump(t, tl, 0.14), P.lalki + 0.013 + 0.00004 * i_, h=40, anchor=(0.5, 0.5), rot=lrot,
                   shadow=(2, 3, 4, 0.3))
    jedzie = ease_out(pr(t, 0.1, 2.1))
    sx = lerp(-300, 560, jedzie)
    skok = 22 * math.sin(math.pi * pr(t, t_gag, 0.35))  # gag: podskok z wrażenia (Mikołaj i jego cień)
    # reżyser 4.12 (akt III 0:51): „a św. Mikołaja po chwili, jak podskakuje, jeszcze potrząś z przerażenia, jak się łapie za
    # głowę” — po podskoku łapie się obiema rękami za głowę i trzęsie się (cień z rogami razem z nim); ujęcie dłuższe o 0,7 s
    trzes = ease(pr(t, t_gag + 0.18, 0.15))
    drz = trzes * 5 * math.sin(t * 71)
    cien = ease(pr(t, t_wh + 0.2, 0.9))  # cień kładzie się na śniegu w zachodzącym słońcu, coraz dłuższy
    if cien > 0:
        CW = 380 + 160 * cien
        cx_, cy_ = sx - 60 - CW / 2 + drz, SY - 6
        st.put(J.cien_kozla("cialo"), cx_, cy_ - 0.3 * skok, P.rekwizyty - 0.01, w=CW, anchor=(0.5, 0.5), alpha=0.72 * cien, shadow=None)
        rogi = back(pr(t, t_g - 0.05, 0.45), 1.6)  # rogi wyrastają z głowy cienia na »goat«
        if rogi > 0:
            RW = 0.62 * CW  # rogi w skali głowy cienia (pełny arkusz dawał rogi wyższe niż Mikołaj)
            st.put(J.cien_kozla("rogi"), cx_ + CW * (415 - 235) / 470, cy_ + CW * (146 - 105) / 470 - 0.3 * skok, P.rekwizyty - 0.009, w=RW,
                   sy=max(0.02, rogi), anchor=(415 / 470, 146 / 210), alpha=0.72, shadow=None)
    st.put(J.sanie_mikolaja(), sx, SY, P.lalki + 0.01, h=170, anchor=(0.5, 1.0))
    wzrusza = ease(pr(t, t_wh, 0.3)) * (1 - ease(pr(t, t_st - 0.1, 0.3)))
    drapie = ease(pr(t, t_st, 0.3)) * (1 - ease(pr(t, t_g + 0.3, 0.3)))

    def za_glowe(s, u):  # dłoń przy boku głowy (u: 225 — przód, 75 — tył), drży
        g = s["punkt"](u, 125)
        S = s["bark_przod" if u > 150 else "bark_tyl"]
        R0 = w_zasiegu(s, (S[0] + 30, S[1] + 100))
        G = w_zasiegu(s, (g[0] + 3 * math.sin(t * 63 + u), g[1] + 3 * math.sin(t * 57)))
        return (lerp(R0[0], G[0], trzes), lerp(R0[1], G[1], trzes))

    def reka_p(s):
        if trzes > 0:
            return za_glowe(s, 225)
        if drapie > 0:  # drapie się po głowie (dłoń do czubka czapki, ręka z łokciem)
            g = s["punkt"](170, 70)
            S = s["bark_przod"]
            R0 = w_zasiegu(s, (S[0] + 40, S[1] + 100))  # ręka w dół w zasięgu małej lalki (kontrola układu 4.12)
            return (lerp(R0[0], g[0] + 12 * math.sin(t * 22), drapie), lerp(R0[1], g[1], drapie))
        return lerp(70, 115, wzrusza)

    K.lalka(st, t, "Mikołaj w czerwieni", "mikolaj_nast_red", sx - 20 + drz, 270, y=SY - 74 - skok, flip=1, wejscie=False, przod=reka_p,
            tyl=(lambda s: za_glowe(s, 75)) if trzes > 0 else lerp(0, 115, wzrusza), hop=5 * _bump(t, t_wh + 0.15, 0.2),
            lean=10 * drapie + trzes * 4 * math.sin(t * 53), sink=0.03 * trzes)
    if t_wh < t < t_g - 0.2:
        podpis(w, t, "?", sx - 20, 150, t_wh, t_g - 0.2 - t_wh)
    przod_sanek = (sx + 130, SY - 130)
    obroze = []
    for n in range(3):
        rx = sx + 270 + 150 * n
        st.put(J.renifer(n + 4, int(t * 7 + n) % 2 if jedzie < 1 else 0), rx, SY, P.lalki + 0.012, h=165, anchor=(0.5, 1.0),
               rot=4 * _bump(t, t_rd + 0.15 * n, 0.25))
        obroze.append((rx + 42, SY - 74))
        for j in range(3):  # para z nozdrzy
            f = (t * 1.2 + j / 3 + n * 0.3) % 1.0
            if t > t_rd:
                st.put(Z0.prop("kulka"), rx + 78 + 40 * f, SY - 100 - 20 * f, P.lalki + 0.02, h=14 + 20 * f, anchor=(0.5, 0.5),
                       alpha=0.5 * (1 - f), tint=(1.0, 1.0, 1.0), shadow=None)
    st.line([przod_sanek] + obroze, P.lalki + 0.0125, width=2.6, color=(226, 184, 100), alpha=0.95)
    koniec(st, w, t, extra=(1.0, lerp(1.0, 0.82, zachod), lerp(1.0, 0.86, zachod)))


# ---------------------------------------------------------------- akt IV · wciąż kozioł (dziś)

def s_roosevelt(st, w, t, T):
    """Koło podbiegunowe pod Rovaniemi latem 1950 · auto podjeżdża · »Eleanor Roosevelt« wysiada; podpis „Eleanor Roosevelt” ·
    »Arctic Circle« CIĘCIE: na łące biała linia koła i słupek „ARCTIC CIRCLE”, Eleanor staje nad nią okrakiem · »cabin«
    CIĘCIE: zjeżdża papierowy pasek budowli (igloo, zamek, wieżowiec, chata), złota ramka przeskakuje i wybiera chatę, na łące
    niebieski plan w kratkę, chata staje w trzech skokach, cieśle walą młotkami (reżyser 4.12: „szybkie wybieranie domu jak
    w grze, dla śmiechu”) · »two weeks« kalendarz na nitce zrzuca kartki ·
    gag: ostatni cieśla przybija sobie rękaw do ściany („OOPS!”).
    Reżyser 4.12 („na początku ujęcia mało się dzieje”): auto jedzie już w pierwszej klatce (wjeżdża z lewej i hamuje)."""
    t_er, t_ac, t_cb, t_tw = (sl("roosevelt", s_) for s_ in ("eleanor", "arctic", "cabin", "two"))
    t_gag = po_kw("roosevelt", 0.1)
    plany(st, t, "roosevelt", (None, 520, 400, 1.05), ("arctic", 400, 480, 1.4), ("cabin", 790, 400, 1.1), (t_gag, 1130, 440, 1.5))  # 4.12: bez cięcia
    # na »two« w środku budowy (plan »cabin« trzyma pasek budowli, chatę i kalendarz)  # cabin szerzej: Eleanor (x 290) cała w kadrze; gag: ręka
    # pierwszego cieśli z młotkiem (x 575) poza kadrem, nie wystaje zza lewej krawędzi
    krag_sc(st, t, w)
    u = K.uk(st, t)
    # biała linia koła na łące, na wysokości stóp Eleanor (przy y 726 chowała się za rampą i jej nie było widać)
    st.put(J.zaspa(0, w=2200, h=40, kolor=(250, 250, 250)), CX, 668, P.droga + 0.02, w=2200, h=26, anchor=(0.5, 1.0), shadow=None,
           alpha=ease(pr(t, t_ac, 0.4)))
    # Gemini 4.12 (próbka, akt IV 00:00–00:04): „ARCTIC CIRCLE częściowo zasłonięty przez Roosevelt; skróć jej stanie przy aucie”
    # — słupek stoi za autem (x 450), a Eleanor zaraz po wyjściu idzie do linii koła i przeskakuje ją, machając
    u.put("słupek", J.slupek_kola(), 450, 716, P.lalki - 0.002, "rzecz", h=200, anchor=(0.5, 1.0))  # między Eleanor a cieślą (575), nikt go nie zasłania
    jedzie = ease_out(pr(t, 0.0, max(0.5, t_er - 0.2)))  # 4.12: auto już jedzie w pierwszej klatce
    u.put("auto", J.auto50(), lerp(-140, 110, jedzie) + 3 * math.sin(t * 25) * (jedzie < 1), 716, P.lalki + 0.02, "rzecz", h=150,
          anchor=(0.5, 1.0))
    idzie = ease(pr(t, t_er + 0.25, t_ac + 0.35 - t_er))
    K.lalka(st, t, "Eleanor Roosevelt", "eleanor", lerp(190, 290, idzie), 380, flip=1, k=ease(pr(t, t_er - 0.2, 0.5)), wejscie=False,
            hop=5 * (0 < idzie < 1) + 22 * _bump(t, t_ac + 0.75, 0.35),
            przod=lambda s: 40 + 90 * _bump(t, t_ac + 0.75, 0.5) + 70 * _bump(t, t_ac + 1.7, 0.6))
    podpis(w, t, "Eleanor Roosevelt", 330, 120, t_er, 2.6)
    # reżyser 4.12 (akt IV 0:07): „zrób szybkie wybieranie domu jak w grze, do zbudowania, w naszym stylu, tak dla śmiechu” —
    # na »cabin« zjeżdża na nitkach papierowy pasek budowli (igloo, zamek, wieżowiec, chata), złota ramka przeskakuje po
    # kartach i staje na chacie (klik), pasek odjeżdża, na łące pojawia się niebieski plan chaty w kratkę, a chata staje
    # w trzech skokach: dolne bale z drzwiami, ściany z oknem, dach — cieśle walą młotkami bez przerwy
    t_kl = t_cb + 0.62  # wybór chaty
    odjazd = ease(pr(t, t_cb + 0.78, 0.25)) ** 2
    for n_ in range(4):
        zj = back(pr(t, t_cb - 0.02 + 0.04 * n_, 0.24), 1.4)
        if zj <= 0 or odjazd >= 1:
            continue
        kx, ky = 790 + 140 * n_, lerp(-120, 178, zj) - 340 * odjazd
        st.line([(kx, -60), (kx, ky - 64)], P.rekwizyty + 0.009, width=1.6, color=(44, 38, 32), alpha=0.9)
        sk = 1 + 0.16 * _bump(t, t_kl, 0.22) * (n_ == 3)
        st.put(J.karta_budowy(n_), kx, ky, P.rekwizyty + 0.01, h=130 * sk, anchor=(0.5, 0.5), rot=3 * math.sin(t * 3 + n_),
               shadow=(3, 5, 7, 0.35))
    if t_cb + 0.15 <= t and odjazd < 1:
        wyb = 0 if t < t_cb + 0.28 else 1 if t < t_cb + 0.41 else 2 if t < t_cb + 0.54 else 3
        sk = 1 + 0.16 * _bump(t, t_kl, 0.22) * (wyb == 3)
        st.put(J.ramka_wyboru(), 790 + 140 * wyb, 178 - 340 * odjazd, P.rekwizyty + 0.012, h=152 * sk, anchor=(0.5, 0.5), shadow=None)
    t_e = (t_kl + 0.14, t_kl + 0.36, t_kl + 0.61)  # dolne bale · ściany · dach
    if t_kl <= t < t_e[2]:  # niebieski plan chaty w kratkę mruga jak duch budowli
        st.put(J.chata_plan(), 880, 716, P.miasto + 0.019, w=520, sy=max(0.05, ease(pr(t, t_kl, 0.12))), anchor=(0.5, 1.0),
               alpha=0.55 + 0.15 * math.sin(t * 30), shadow=None)
    etap = sum(t >= te for te in t_e)
    if etap > 0:
        pop = 1 + 0.07 * _bump(t, t_e[etap - 1], 0.16)
        st.put(J.chata(0) if etap == 3 else J.chata_etap(etap), 880, 716, P.miasto + 0.02, w=520 * pop, sy=pop, anchor=(0.5, 1.0),
               shadow=(4, 6, 8, 0.3))
    for n, (key, x) in enumerate((("ciesla1", 575), ("ciesla2", 1300), ("ciesla3", 1185))):  # po bokach chaty, żeby rosła na oczach
        bije = abs(math.sin(t * 14 + n)) * (t > t_cb - 0.3)
        utknal = n == 2 and t > t_gag + 0.2
        # wszyscy trzej wbiegają z prawej na »cabin«, pierwszy najdalej (wcześniej ręka z młotkiem wystawała zza kadru, a pierwszy
        # cieśla stał na łące od pierwszej klatki — Gemini 3.12, akt IV 0:00; Wytyczne 1.2)
        x = lerp(1600 + 90 * n, x, ease(pr(t, t_cb - 0.85 + 0.1 * n, 0.55 if n else 0.75)))
        szk = K.lalka(st, t, f"cieśla {n + 1}", key, x, 360, flip=1 if n == 0 and t > t_cb - 0.05 else -1, wejscie=False,
                      hop=8 * (0 < pr(t, t_cb - 0.85 + 0.1 * n, 0.75) < 1), przod=lambda s, b=bije: 90 + 50 * b if not utknal else 110,
                      lean=-10 * _bump(t, t_gag + 0.6, 0.4) if n == 2 else 0)
        rzecz(st, t, f"młotek {n + 1}", J.mlotek(), szk, 50, chwyt=(0.5, 0.9), rot=-30 * bije)
    if t > t_tw - 0.2:
        dzien = min(11, 1 + int((t - t_tw + 0.2) * 9))
        J.hang(st, J.kalendarz_dzien(dzien), 640, 112, P.rekwizyty + 0.01, ease(pr(t, t_tw - 0.2, 0.3)), t, 1040, h=110, drop=420, sway=0.5)  # 4.12: w planie »cabin« cały w kadrze
    if t > t_gag + 0.3:
        podpis(w, t, "OOPS!", 1040, 160, t_gag + 0.3, 1.2)
    koniec(st, w, t)


def s_wioska(st, w, t, T):
    """Wioska Mikołaja zimą nocą, poczta · »Santa Claus Village« wokół chaty wyrastają po kolei domki z lampkami · »letters«
    CIĘCIE: worki listów spadają z nieba, koperty fruwają · gag: elf-listonosz znika pod workiem, wystaje tylko czapka.
    Reżyser 4.12 („na początku ujęcia mało się dzieje”): domki wyrastają wokół chaty od pierwszej klatki."""
    t_sv, t_le = sl("wioska", "santa"), sl("wioska", "letters")
    t_gag = po_kw("wioska", 0.1)
    t_al = sl("wioska", "all")
    plany(st, t, "wioska", (None, 640, 400, 1.0), ("letters", 640, 440, 1.25), ("all", 640, 330, 1.7), (t_gag, 760, 480, 1.6))
    for n in range(6):  # »from all over the world«: koperty z różnymi znaczkami wirują tuż przed kamerą
        f = pr(t, t_al - 0.2 + 0.15 * n, 1.6)
        if 0 < f < 1:
            st.put(J.koperta(n + 3), 400 + 100 * n + 60 * math.sin(f * 6 + n), lerp(120, 560, f), P.rekwizyty + 0.02, h=70, anchor=(0.5, 0.5),
                   rot=200 * f * (1 if n % 2 else -1))
    wioska_sc(st, t, w, domki=ease(pr(t, 0.0, t_sv + 1.0)))  # 4.12: wokół chaty od pierwszej klatki wyrastają domki
    for n in range(4):
        f = pr(t, t_le + 0.3 * n, 0.8)
        if f > 0:
            x = 420 + 160 * n
            st.put(J.worek_listow(n), x, lerp(-200, 716, ease(min(f, 1))), P.lalki + 0.01 + 0.002 * n, h=130, anchor=(0.5, 1.0), rot=10 * (1 - min(f, 1)))
    for n in range(8):
        f = (t * 0.35 + n / 8) % 1.0
        if t > t_le:
            st.put(J.koperta(n), 200 + 120 * n + 30 * math.sin(t * 2 + n), -40 + 760 * f, P.rekwizyty, h=30, anchor=(0.5, 0.5), rot=40 * math.sin(t * 3 + n))
    zasypany = ease(pr(t, t_gag + 0.2, 0.4))
    K.lalka(st, t, "elf-listonosz", "elf", 900, 230, flip=-1, sink=0.8 * zasypany, przod=lambda s: 150 * (t > t_le + 0.6))
    if zasypany > 0:
        st.put(J.worek_listow(2), 900, lerp(-100, 716, zasypany), P.lalki + 0.02, h=150, anchor=(0.5, 1.0))
    koniec(st, w, t, extra=(0.84, 0.86, 1.0))


def s_nuutti_dzis(st, w, t, T):
    """Ulica w zachodniej Finlandii 13 stycznia w dzień · »children« CIĘCIE: dzieci w papierowych rogach wbiegają szybko
    z lewej (Gemini 3.12: „postacie wędrują powoli od lewej do prawej”) · »dress« podskakują, rogi się trzęsą · »goats«
    CIĘCIE: biegną pod drzwi · »knocking« pukają — trzy uderzenia · drzwi otwierają się na zawiasie i z sieni wychodzi pani
    (reżyser 3.12, marker 5,90 s: „otwórz te drzwi i z tych drzwi wychodzi ta babka”), rzuca dzieciom cukierki · gag:
    najmniejszy wyciąga kubek — pani nalewa dziecięce glögi bez alkoholu, łyk i krzywi się, zielenieje, wylewa do zaspy.
    Reżyser 4.12 („na początku ujęcia mało się dzieje”): dzieci wbiegają z lewej od pierwszej klatki."""
    t_ch, t_dr, t_gk, t_kn = (sl("nuutti_dzis", s_) for s_ in ("children", "dress", "goats", "knocking"))
    t_gag = po_kw("nuutti_dzis", 0.1)
    t_op = t_kn + 0.35  # drzwi się otwierają
    t_kb = t_op + 0.85  # kubek od pani do najmniejszego
    plany(st, t, "nuutti_dzis", (None, 640, 400, 1.0), ("children", 480, 440, 1.3), ("goats", 760, 440, 1.35), (t_op - 0.05, 760, 430, 1.5),
          (t_kb + 0.3, 900, 470, 1.6))
    otw = ease(pr(t, t_op, 0.4))
    ulica_dzis_sc(st, t, w, drzwi_k=otw)
    dx, _ = ULICA_DRZWI
    # Gemini 4.12 (próbka, akt IV 00:16–00:20: „przytnij powolny przemarsz obok żółtego domu”): wbiegają na środek ulicy
    # w 1,2 s (nie w 3 s) i do biegu pod drzwi dokazują w miejscu — podskakują i kręcą się, rogi im się trzęsą
    wbiega = ease_out(pr(t, 0.0, 1.2))  # 4.12: od pierwszej klatki wbiegają na środek ulicy
    podbiega = ease(pr(t, t_gk, 0.7))        # pod drzwi
    puk = puk_puls(t, t_kn - 0.25)
    for n, (key, h) in enumerate((("dziecko_koziol", 250), ("dziecko_koziol2", 240), ("dziecko_koziol3", 200))):
        fuj = ease(pr(t, t_kb + 0.75, 0.3)) * (n == 2)  # po łyku dziecięcych glögi zielenieje z niesmaku
        dokazuje = (wbiega >= 1) * (podbiega <= 0)
        x = lerp(lerp(40 - 170 * n, 470 - 120 * n, wbiega) + 28 * math.sin(t * 3.2 + 2 * n) * dokazuje, dx + 150 + 100 * n, podbiega)
        biegnie = (0 < wbiega < 1) or (0 < podbiega < 1)
        szk = K.lalka(st, t, f"dziecko-kozioł {n + 1}", key, x, h,
                      flip=(1 if math.cos(t * 3.2 + 2 * n) > 0 else -1) if dokazuje else (1 if podbiega < 1 else -1),
                      hop=10 * biegnie + 8 * abs(math.sin(t * 6 + n)) * dokazuje + 30 * _bump(t, t_dr + 0.2 * n, 0.3) + 12 * _bump(t, t_kb + 0.75, 0.2) * (n == 2),
                      tint=(1.0 - 0.3 * fuj, 1.0, 1.0 - 0.35 * fuj) if fuj > 0 else None, lean=-10 * fuj,
                      przod=lambda s, n=n: (40 + 80 * puk) if n == 0 else (40 + 70 * ease(pr(t, t_kb - 0.3, 0.3)) * (n == 2)))
        if n == 2 and t > t_kb + 0.25:  # kubek w dłoni: łyk, a potem wylewa do zaspy
            rzecz(st, t, "kubek", J.kubek(), szk, 34, chwyt=(0.9, 0.4), rot=-40 * _bump(t, t_kb + 0.55, 0.25) + 150 * ease(pr(t, t_kb + 1.15, 0.3)))
        if n == 2:
            dziecko3 = szk
    wyj = pr(t, t_op + 0.15, 0.8)
    if wyj > 0:  # pani: z sieni na próg (plan domu), potem schodzi do rzędu lalek i rośnie
        f = ease(wyj)
        p_ = lerp(P.miasto + 0.0105, P.lalki + 0.0085, f)
        jasn = 0.45 + 0.55 * ease(pr(wyj, 0.0, 0.35))
        pani = K.lalka(st, t, "sąsiadka", "sasiadka", lerp(dx, dx - 20, f), lerp(250, 340, f), y=lerp(712, STOPY, f), flip=1, wejscie=False,
                       rzad="sciana", glebia=(p_ - P.miasto) / 0.003, tint=(jasn, jasn, jasn),
                       przod=lambda s: 40 + 70 * ease(pr(wyj, 0.6, 0.4)) + 30 * _bump(t, t_kb, 0.3))
        if pani:
            hx, hy = pani["przod"]["dlon"]
            for n in range(3):  # cukierki z dłoni pani do dzieci
                fc = pr(t, t_op + 0.7 + 0.12 * n, 0.5)
                if 0 < fc < 1:
                    st.put(J.cukierek(n), lerp(hx, dx + 150 + 100 * n, fc), lerp(hy, 470, fc) - 100 * math.sin(math.pi * fc), P.lalki + 0.03, h=22,
                           anchor=(0.5, 0.5), rot=360 * fc)
            fk = pr(t, t_kb, 0.3)
            if 0 < fk < 1 and dziecko3:  # kubek glögi przechodzi z ręki pani do najmniejszego
                kx_, ky_ = dziecko3["przod"]["dlon"]
                st.put(J.kubek(), lerp(hx, kx_, fk), lerp(hy, ky_, fk) - 40 * math.sin(math.pi * fk), P.lalki + 0.03, h=34, anchor=(0.5, 0.5))
    koniec(st, w, t)


def s_gavle(st, w, t, T):
    """Plac w Gävle nocą · od pierwszych chwil na plac zjeżdżają na linach trzy snopy słomy · »Sweden« nad placem zjeżdża
    słomiana gwiazda · »straw goat« CIĘCIE: ze snopów wyrasta olbrzymi kozioł ze słomy z czerwonymi wstążkami ·
    »burned« CIĘCIE: zapala się — płomienie, strażak biegnie · »1966« licznik na nitce przeskakuje do 30 · gag: strażak
    gasi pożar jednym wiaderkiem."""
    t_sw, t_sg, t_bu, t_66 = sl("gavle", "sweden"), sl("gavle", "straw"), sl("gavle", "burned"), sl("gavle", "nineteen")
    gw = ease(pr(t, t_sw - 0.1, 0.7))  # »Sweden«: nad placem zjeżdża słomiana gwiazda i się kręci
    t_gag = po_kw("gavle", 0.1)
    plany(st, t, "gavle", (None, 640, 400, 1.0), ("straw", 640, 330, 0.95), ("burned", 600, 380, 1.15), (t_gag, 760, 460, 1.4))
    gavle_sc(st, t, w)
    if gw > 0:
        st.put(Z0.prop("gwiazdka"), 900, 200 - 420 * (1 - gw), P.miasto + 0.04, h=110, anchor=(0.5, 0.5), rot=40 * t, tint=(1.0, 0.85, 0.5))
    rosnie = ease(pr(t, t_sg - 0.4, 1.2))
    # od pierwszych chwil na plac zjeżdżają na linach snopy słomy i lądują z podskokiem (z nich wyrasta kozioł — Wytyczne 1.2;
    # Gemini 3.12: martwe sekundy na początku ujęć aktu IV)
    for n, (bx, t0) in enumerate(((560, 0.15), (720, 0.5), (640, 0.85))):
        f = pr(t, t0, 0.5)
        if f > 0 and rosnie < 0.55:
            by = lerp(-80, 716, ease(f) if f < 1 else 1.0) - 14 * _bump(t, t0 + 0.58, 0.1)
            st.put(J.siano(n), bx, by, P.miasto + 0.02 + 0.001 * n, h=130, anchor=(0.5, 1.0), rot=6 * math.sin(t * 5 + n) * (f < 1))
            if f < 1:
                st.line([(bx, -40), (bx, by - 120)], P.miasto + 0.0205, width=1.1, color=(70, 56, 44), alpha=0.7)
    if rosnie > 0:
        st.put(J.koziol_slomiany(), 640, 716, P.miasto + 0.03, h=560 * rosnie, anchor=(0.5, 1.0), shadow=(6, 8, 12, 0.4))
    plonie = ease(pr(t, t_bu - 0.2, 0.8)) * (1 - ease(pr(t, t_gag + 0.4, 0.4)))
    if plonie > 0:  # języki ognia z bibuły przed słomianym kozłem (od nóg po rogi), migoczą i rosną
        st.put(J.glow(), 640, 470, P.miasto + 0.031, w=1100, anchor=(0.5, 0.5), mode="add", alpha=0.55 * plonie, shadow=None, tint=(1.0, 0.55, 0.25))
        for n, (x, y, hh) in enumerate(((500, 716, 300), (580, 716, 360), (660, 716, 330), (740, 716, 290), (560, 520, 240),
                                         (700, 500, 260), (630, 380, 220), (540, 300, 160), (740, 300, 170))):
            mig = 0.85 + 0.15 * math.sin(t * 9 + n * 1.9)
            st.put(Z0.flame(n), x + 6 * math.sin(t * 7 + n), y, P.miasto + 0.034 + 0.0005 * n, h=hh * plonie * mig, anchor=(0.5, 1.0),
                   rot=5 * math.sin(t * 6 + n), alpha=0.95, shadow=None)
    if t > t_66 - 0.2:  # licznik na nitce (zawieszka trzyma się kadru): 1 → 30
        licz = min(30, max(1, int((t - t_66 + 0.2) * 40)))
        # licznik nad wolnym niebem z lewej (Gemini 4.12: przy prawej krawędzi był za blisko rogu, a z prawej wbiega strażak)
        podpis(w, t, f"BURNED: {licz}", 330, 110, t_66 - 0.2, T)
    biegnie = ease(pr(t, t_bu + 0.2, 1.4))  # wbiega zza kadru (wcześniej czerwone wiaderko wystawało przy prawej krawędzi — Gemini 3.12)
    leje = ease(pr(t, t_gag + 0.1, 0.2)) * (1 - ease(pr(t, t_gag + 0.95, 0.3)))
    sz = K.lalka(st, t, "strażak", "strazak", lerp(1600, 900, biegnie), 380, flip=-1, hop=8 * (0 < biegnie < 1),
                 przod=lambda s: 60 + 60 * leje)
    rzecz(st, t, "wiaderko", J.wiaderko(), sz, 84, chwyt=(0.5, 0.05), rot=-115 * leje)  # większe wiaderko (marker 7,47 s)
    if sz and t > t_gag + 0.2:  # z wiaderka leje się woda łukiem na ogień (marker 7,47 s: „jak będzie gasił, to ma wylać wodę”)
        hx, hy = sz["przod"]["dlon"]
        ox, oy = hx - 50, hy + 20
        for j in range(20):
            f = ((t - t_gag - 0.2) * 2.4 + j / 20) % 1.0
            nadal = t - t_gag - 0.2 - f / 2.4 < 0.75  # krople wylane, póki wiaderko przechylone
            if nadal and t - t_gag - 0.2 > f / 2.4:
                st.put(Z0.prop("kulka"), lerp(ox, 650, f), lerp(oy, 600, f) - 120 * math.sin(math.pi * f) * (1 - 0.4 * f), P.miasto + 0.04,
                       h=14 + 8 * (j % 3), anchor=(0.5, 0.5), tint=(0.55, 0.75, 1.0), alpha=0.9, shadow=None)
        para = pr(t, t_gag + 0.45, 1.2)
        if 0 < para < 1:  # para z gaszonej słomy
            for j in range(7):
                st.put(Z0.prop("kulka"), 560 + 30 * j + 20 * math.sin(t * 3 + j), 560 - 260 * para - 25 * (j % 3), P.miasto + 0.039,
                       h=50 + 50 * para, anchor=(0.5, 0.5), tint=(0.95, 0.95, 0.97), alpha=0.55 * (1 - para), shadow=None)
    if t > t_gag + 0.4:
        podpis(w, t, "PSSST!", 760, 200, t_gag + 0.4, 1.2)
    koniec(st, w, t, extra=(1.0, 0.9 + 0.1 * (1 - plonie), 0.9 + 0.1 * (1 - plonie)))


def s_puk(st, w, t, T):
    """Dzisiejszy czerwony dom z zewnątrz w Wigilię · Joulupukki idzie z workiem na plecach (sznur w dłoni na piersi; reżyser
    3.12: „popraw trzymanie worka”) i z laską w drugiej ręce · »Christmas Eve« w oknach zapalają się świeczki · »goats once
    did« CIĘCIE: na śniegu za nim przez chwilę cień z rogami · »walks« CIĘCIE: plan średni, kamera idzie z nim (Gemini 3.12:
    „kamera za nisko — deski, worek i nogi”) · »house« CIĘCIE na drzwi: staje przed drzwiami i puka w nie — puk, puk, puk;
    tabliczka KNOCK KNOCK KNOCK! zjeżdża razem z pierwszym uderzeniem (Gemini: „napis za późno”) · gag: od pukania
    bałwanowi odpada marchewka z nosa (reżyser 3.12, marker 5,97 s: „przesuń bałwana w lewo i niech mu odpadnie marchewka”).
    Reżyser 4.12 („na początku ujęcia mało się dzieje”): Joulupukki idzie już w pierwszej klatce, cały w kadrze."""
    t_ce, t_gd, t_wa, t_ho, t_kn = (sl("puk", s_) for s_ in ("christmas", "goats", "walks", "house", "knocks"))
    idzie = pr(t, 0.0, t_kn - 0.3)
    jx = lerp(70, 508, 1 - (1 - idzie) ** 1.5)  # 4.12: w pierwszej klatce już idzie, cały w kadrze  # staje tak blisko drzwi, żeby pięść sięgała skrzydła (kontrola układu 4.12)
    x_gd = lerp(70, 508, 1 - (1 - pr(t_gd, 0.0, t_kn - 0.3)) ** 1.5)
    plany(st, t, "puk", (None, 640, 400, 1.0), ("goats", x_gd - 170, 470, 1.45), ("walks", jx + 40, 440, 1.5), ("house", 600, 450, 1.55))
    puls = puk_puls(t, t_kn, 3, 0.24)
    dom_dzis_sc(st, t, w, zamiec=0.2, balwan_x=860, marchew=pr(t, t_kn + 0.55, 0.55) if t > t_kn + 0.55 else None)
    for x in (295, 875):  # świeczki w oknach zapalają się mocniej
        st.put(J.glow(), x, 440, P.miasto + 0.002, w=260, anchor=(0.5, 0.5), mode="add", alpha=0.4 * ease(pr(t, t_ce, 0.6)), shadow=None, tint=(1.0, 0.85, 0.5))
    DRZWI = (606, 530)  # drzwi domu (plan miasta) — tu trafia dłoń przy pukaniu
    pukanie = ease(pr(t, t_kn - 0.35, 0.3))

    def reka(s):  # sznur worka na piersi → do drzwi i puk, puk, puk
        bx, by = s["bark_przod"]
        x0, y0 = bx - 28, by + 74
        return lerp(x0, DRZWI[0] - 10 - 22 * (1 - puls), pukanie), lerp(y0, DRZWI[1], pukanie)
    jp = K.lalka(st, t, "Joulupukki", "joulupukki", jx, 400, flip=1, hop=5 * (0 < idzie < 1), wejscie=False, przod=reka, tyl=10,
                 lean=3 * (0 < idzie < 1))
    rzecz(st, t, "laska", J.laska(), jp, 300, chwyt=(0.5, 0.35), reka="tyl")
    worek_na_plecach(st, t, jp, h=160, sznur="dlon" if pukanie < 0.3 else "piers")
    cien = _bump(t, t_gd + 0.6, 1.0)
    if cien > 0:
        st.put(J.cien_kozla(), jx - 330, 655, P.rekwizyty - 0.01, w=360, anchor=(0.5, 0.5), alpha=0.7 * cien, shadow=None)  # na otwartym śniegu, w kadrze
    if t > t_ho:
        podpis(w, t, "KNOCK KNOCK KNOCK!", 800, 300, t_kn - 0.6, 1.9)  # nad drzwiami, nie na czapce
    koniec(st, w, t, extra=(0.86, 0.88, 1.0))


def s_grzeczne(st, w, t, T):
    """Dzisiejszy pokój z choinką, drzwi otwarte szeroko (reżyser 3.12, marker 2,60 s: „poszerz te drzwi żeby nie było
    szpary”) · Joulupukki wchodzi z workiem na plecach · »question« zamach — CIS worka na stół, worek ląduje z hukiem na
    obrusie (marker 3,20 s: „rzuć na ten stół ten worek”), dzieci podskakują · »knows« CIĘCIE: Mikołaj i dzieci, nad nim
    tabliczka WHO'S BEEN GOOD? (marker 4,93 s: „tabliczka po angielsku: Kto był grzeczny?”) · »good« CIĘCIE bliżej: dzieci
    podnoszą ręce · gag CIĘCIE: tata też podnosi rękę, mama robi krok, łapie go za przedramię i ściąga rękę w dół, a tata odchyla się zawstydzony.
    Reżyser 4.12 („na początku ujęcia mało się dzieje”): drzwi otwierają się od pierwszej klatki, Joulupukki wyrasta w progu dopiero za otwartym skrzydłem (wcześniej stał w pokoju, zanim drzwi się otworzyły); na stole kubek glögi, który w „nazwa” bierze mama."""
    t_q, t_kw, t_gc = sl("grzeczne", "question"), sl("grzeczne", "knows"), sl("grzeczne", "good")
    t_gag = sl("grzeczne", "here") + 0.05  # gag rusza na „here”: tata zdąży podnieść rękę i mama zdąży ją ściągnąć
    t_rz, t_la = t_q + 0.45, sl("grzeczne", "child")  # zamach i lądowanie worka na stole (marker 3,20 s)
    plany(st, t, "grzeczne", (None, 560, 400, 1.05), (t_kw, 470, 400, 1.25), (t_gc, 540, 420, 1.4), (t_gag, 1080, 400, 1.6))  # gag: sami rodzice, dzieci za kadrem (Gemini: nikt ucięty na krawędzi)
    pokoj_sc(st, t, w, drzwi_k=ease(pr(t, 0.0, 0.45)), kot=True)  # 4.12: drzwi, w które pukał w „puk”, otwierają się od pierwszej klatki
    blat = stol_pokoju(st, t, w, garnek=0.0)  # Gemini 3.12: jeden punkt uwagi — na stole bez etykiety
    kubek_na_stole(st, blat)  # zasiew: w „nazwa” mama bierze go ze stołu
    wchodzi = ease(pr(t, 0.45, 1.0))
    jx = lerp(250, 310, wchodzi)  # wyrasta w otwartych drzwiach (jak w „b_koniec”), potem robi krok do pokoju
    t_wej = 0.15
    zamach = _bump(t, t_rz + 0.05, 0.3)
    pyta = ease(pr(t, t_kw, 0.4))

    def reka(s):  # sznur na piersi → zamach nad barkiem → po rzucie dłoń przy ustach (woła pytanie) → dłoń otwarta do dzieci
        bx, by = s["bark_przod"]
        if t < t_rz - 0.1:
            return bx - 28, by + 74
        if t < t_kw:
            return 60 + 90 * zamach
        if t < t_gc + 0.2:
            return do_twarzy(s, 0.9 * pyta, 200, 200)
        return 70 + 65 * ease(pr(t, t_gc + 0.2, 0.3)) + 8 * math.sin(t * 9) * (t > t_gc + 0.5)
    jp = K.lalka(st, t, "Joulupukki", "joulupukki", jx, 410, flip=1, wejscie=False, k=ease_out(pr(t, t_wej, 0.35)),
                 hop=5 * (0 < wchodzi < 1), lean=-8 * zamach + 5 * pyta,
                 przod=reka, tyl=10)
    rzecz(st, t, "laska", J.laska(), jp, 300, chwyt=(0.5, 0.35), reka="tyl")
    if t < t_rz and t > t_wej:
        worek_na_plecach(st, t, jp, h=160, sznur="dlon")
    elif jp:
        f = pr(t, t_rz, t_la - t_rz)  # lot worka po łuku z pleców na stół
        tb = jp["bark_tyl"]
        x0, y0 = tb[0] - 42, tb[1] + 25  # środek worka, który wisiał na plecach
        x1, y1 = 800, blat - 62
        if f < 1:  # najpierw za plecami (zza barku), dopiero nad głową wychodzi przed lalkę
            st.put(J.worek(True), lerp(x0, x1, f), lerp(y0, y1, f) - 4 * 190 * f * (1 - f),
                   jp["p"] - 0.002 if f < 0.4 else P.lalki + 0.021, h=160, anchor=(0.5, 0.6), rot=lerp(25, 360, ease(f)), shadow=(4, 6, 6, 0.35))
        else:
            gniot = _bump(t, t_la, 0.25)
            st.put(J.worek(True), x1, blat + 4, P.lalki + 0.021, h=160 * (1 - 0.16 * gniot), anchor=(0.5, 1.0), sx=1 + 0.12 * gniot,
                   shadow=(3, 4, 6, 0.35))
            for n in range(6):  # kurz z obrusa przy uderzeniu
                g = pr(t, t_la, 0.6)
                if 0 < g < 1:
                    st.put(Z0.prop("kulka"), x1 + (n - 2.5) * 30 * (0.4 + g), blat - 10 - 30 * g * (n % 2), P.lalki + 0.022, h=16 + 22 * g,
                           anchor=(0.5, 0.5), alpha=0.5 * (1 - g), tint=(1.0, 1.0, 1.0), shadow=None)
    podpis(w, t, "WHO'S BEEN GOOD?", 312, 236, t_kw + 0.12, 1.75)
    for n, (key, x, h) in enumerate((("dziewczynka", 540, 262), ("chlopiec", 640, 248))):
        K.lalka(st, t, key, key, x, h, flip=-1, przod=lambda s, n=n: 170 * ease(pr(t, t_gc + 0.15 * n, 0.3)),
                hop=14 * _bump(t, t_la + 0.04 * n, 0.3) + 8 * _bump(t, t_gc + 0.3 + 0.1 * n, 0.3),
                lean=8 * _bump(t, t_la + 0.3, 1.0) * (n == 1) - 6 * _bump(t, t_la, 0.3))
    tata_reka = ease(pr(t, t_gag, 0.2)) * (1 - ease(pr(t, t_gag + 0.6, 0.3)))
    # tata podnosi rękę od strony mamy (tylną), a mama robi krok i łapie go za dłoń — wcześniej sięgała przez niego do ręki
    # po drugiej stronie i brakowało jej do 90 px (kontrola układu 4.12: „mama: dłoń sięga celu”)
    tata = K.lalka(st, t, "tata", "tata", 1000, 390, flip=-1, przod=20, tyl=lambda s: 20 + 160 * tata_reka,
                   hop=10 * _bump(t, t_gag + 0.1, 0.3), lean=-5 * ease(pr(t, t_gag + 0.9, 0.3)))  # zawstydzony odchyla się od mamy:
    # pochyleni ku sobie stykali się głowami i głowa mamy zasłaniała tacie twarz (Wytyczne 1.25)
    lapie = ease(pr(t, t_gag + 0.3, 0.25))

    def mama_cel(s):  # z ręki opuszczonej (w zasięgu) do przedramienia taty tuż nad łokciem — dłoń nad jego głową jest za wysoko
        L = 0.96 * sum(s["L"])
        bx, by = s["bark_przod"]
        lk, dl = tata["tyl"]["lokiec"], tata["tyl"]["dlon"]
        cel = (lerp(lk[0], dl[0], 0.2), lerp(lk[1], dl[1], 0.2))
        return lerp(bx - 0.17 * L, cel[0], lapie), lerp(by + 0.985 * L, cel[1], lapie)
    K.lalka(st, t, "mama", "mama", 1110 - 20 * lapie, 360, flip=-1, przod=mama_cel if (tata and lapie > 0) else 40, lean=-3 * lapie)
    koniec(st, w, t)


KUBEK_STOL = 1010  # kubek glögi na brzegu stołu w finale (grzeczne → nazwa)


def kubek_na_stole(st, blat):
    st.put(J.kubek_glogi(), KUBEK_STOL, blat + 2, P.lalki + 0.0215, h=70, anchor=(0.5, 1.0), shadow=(2, 3, 4, 0.3))


def worek_na_stole(st, blat):
    st.put(J.worek(True), 800, blat + 4, P.lalki + 0.021, h=160, anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.35))


def kot_finalu(st, t, x, faza=0, y=708, h=70, rot=0.0):
    K.uk(st, t).put("kot", J.kot(faza), x, y, P.lalki + 0.012, "rzecz", h=h, anchor=(0.5, 1.0), rot=rot)


def s_nazwa(st, w, t, T):
    """Ciąg „grzeczne”: ten sam pokój — worek na stole, kubek glögi na brzegu stołu, dzieci, tata, mama, kot na dywaniku ·
    od pierwszej klatki dzieci opuszczają ręce i podchodzą do worka, kot wstaje i przechodzi pod drzwi (tam śpi w „b_koniec”) ·
    Joulupukki w drzwiach z bliska, żongluje laską (reżyser 3.12: „do 3,60 zrób żonglowanie tą laską”): podrzuca ją,
    laska wiruje i wraca do dłoni · lampki choinki się mienią („niech światełka się mienią na choince”) · »American«
    czerwony płaszcz błyska · »bishop« CIĘCIE: w ostatnim podrzucie, w górze, laska z błyskiem zmienia się w pastorał —
    łapie go o 3,60 s Studio i trzyma jak biskup · »Christmas goat« tabliczka JOULUPUKKI obraca się na CHRISTMAS GOAT · gag:
    mama podaje mu kubek glögi z wielką etykietą ALCOHOL-FREE (marker 6,17 s: „popraw napisy na etykiecie”), tabliczka
    „HE'S DRIVING THE SLEIGH!” (powrót gagu z haku; Gemini 3.12: jedna tabliczka naraz, żadna nie ucięta u góry)."""
    t_am, t_bi, t_cg = sl("nazwa", "american"), sl("nazwa", "bishop"), sl("nazwa", "christmas")
    t_gag = po_kw("nazwa", 0.2)
    t_c = t_bi + 0.45  # = 3,60 s Studio: koniec żonglowania, pastorał złapany
    t_bk = t_bi + 1.4  # pastorał wraca do bycia laską
    plany(st, t, "nazwa", (None, 340, 400, 1.55), ("bishop", 420, 420, 1.5), ("christmas", 380, 380, 1.45), (t_gag, 420, 420, 1.4))
    pokoj_sc(st, t, w, drzwi_k=1.0, kot=False)
    blat = stol_pokoju(st, t, w, garnek=0.0)
    worek_na_stole(st, blat)
    t_bierze = t_gag - 0.9  # mama bierze kubek ze stołu i niesie go Joulupukkiemu
    if t < t_bierze:
        kubek_na_stole(st, blat)
    # kot z dywanika (grzeczne, x 930) wstaje i przechodzi pod drzwi (x 560), gdzie w „b_koniec” śpi
    idzie_k = pr(t, 1.4, 2.0)
    kot_finalu(st, t, lerp(930, 560, ease(idzie_k)), 1 if 0 < idzie_k < 1 else 0, y=708 - 6 * abs(math.sin(t * 9)) * (0 < idzie_k < 1))
    podchodza = ease(pr(t, 0.3, 0.9))
    for n, (key, x0, h) in enumerate((("dziewczynka", 540, 262), ("chlopiec", 640, 248))):
        K.lalka(st, t, key, key, lerp(x0, x0 + 80, podchodza), h, flip=-1, wejscie=False, hop=6 * (0 < podchodza < 1),
                przod=lambda s, n=n: 170 * (1 - ease(pr(t, 0.0, 0.4))) + 60 * _bump(t, t_bi + 0.5 + 0.1 * n, 0.5),
                lean=-10 * _bump(t, t_c + 0.4 + 0.1 * n, 0.6))  # dzieci kłaniają się przed „biskupem”
    K.lalka(st, t, "tata", "tata", 1000, 390, flip=-1, wejscie=False, przod=20, tyl=20, lean=-5 * (1 - ease(pr(t, 0.0, 0.6))))
    LOT, CYKL = 0.55, 0.8
    rzuty = [t_c - LOT - k * CYKL for k in range(6) if t_c - LOT - k * CYKL >= 0.6]
    ruch = sum(35 * _bump(t, r - 0.1, 0.18) - 14 * _bump(t, r + LOT + 0.04, 0.16) for r in rzuty)
    lot = next(((r, (t - r) / LOT) for r in rzuty if r <= t < r + LOT), None)

    def przod(s):
        if t < t_c:
            return 48 + ruch
        if t < t_bk:  # Gemini 4.12 (akt IV 00:46–00:58 „dość statyczny środek”): z pastorałem błogosławi jak biskup — unosi go
            return 25 + 70 * _bump(t, t_c + 0.35, 0.55)
        return 20 + 70 * ease(pr(t, t_gag + 0.4, 0.4))  # ręka opuszczona; po kubek sięga dopiero w gagu
    jp = K.lalka(st, t, "Joulupukki", "joulupukki", 300, 410, flip=1, przod=przod, lean=2 * math.sin(t * 5) * (t < t_c))
    st.put(J.glow(), 300, 520, P.lalki + 0.02, w=360, anchor=(0.5, 0.5), mode="add", alpha=0.4 * _bump(t, t_am + 0.2, 0.4), shadow=None, tint=(1.0, 0.5, 0.4))
    if jp:
        hx, hy = jp["przod"]["dlon"]
        if lot is not None:  # laska w powietrzu: wiruje wokół chwytu i wraca do dłoni
            r, f = lot
            ostatni = r == max(rzuty)
            pastoral = ostatni and f >= 0.5
            spr, h, ch = (J.pastoral(), 330, (0.81, 0.6)) if pastoral else (J.laska(), 300, (0.5, 0.35))
            # wiruje wokół środka i odlatuje przed lalkę, z dala od twarzy (w pionie środek leży tam, gdzie przy chwycie w dłoni)
            ox, oy = (0.5 - ch[0]) * spr.w * h / spr.h, (0.5 - ch[1]) * h
            st.put(spr, hx + ox + 130 * math.sin(math.pi * f), hy + oy - 4 * 150 * f * (1 - f), jp["p"] + 0.004, h=h, anchor=(0.5, 0.5),
                   rot=-360 * ease(f), shadow=(4, 6, 6, 0.3))
            if ostatni:
                blysk(st, hx + 130, hy - 150, P.lalki + 0.03, t, r + LOT / 2, r=260, kolor=(1.0, 0.85, 0.4), dl=0.18)
        elif t_c <= t < t_bk:  # na „bishop” pastorał w dłoni, wyraźnie przed płaszczem
            rzecz(st, t, "pastorał", J.pastoral(), jp, 330, chwyt=(0.81, 0.6))
        elif t < t_c:
            rzecz(st, t, "laska", J.laska(), jp, 300, chwyt=(0.5, 0.35))
        else:
            rzecz(st, t, "laska", J.laska(), jp, 300, chwyt=(0.5, 0.35), reka="tyl")
            blysk(st, jp["tyl"]["dlon"][0], jp["tyl"]["dlon"][1] - 60, P.lalki + 0.03, t, t_bk, r=200, kolor=(1.0, 0.85, 0.4), dl=0.14)
    # tabliczka nad Joulupukkim (zawieszka trzyma się kadru po najeździe kamery): JOULUPUKKI, na „Christmas goat” → CHRISTMAS GOAT
    podpis(w, t, "JOULUPUKKI", 470, 150, 0.5, t_cg + 0.3 - 0.5)
    podpis(w, t, "CHRISTMAS GOAT", 470, 150, t_cg + 0.35, t_gag - t_cg - 0.6)  # odjeżdża, zanim zjedzie tabliczka gagu (jedna naraz)
    # mama (z „grzeczne”, x 1090) bierze kubek ze stołu i niesie go Joulupukkiemu
    mx = lerp(1090, 540, ease(pr(t, t_bierze, 1.2)))
    mama = K.lalka(st, t, "mama", "mama", mx, 360, flip=-1, wejscie=False, hop=5 * (t_bierze < t < t_bierze + 1.2),
                   przod=lambda s: w_zasiegu(s, (KUBEK_STOL, blat - 20)) if t_bierze - 0.3 < t < t_bierze else (95 if t >= t_bierze else 30))
    if t >= t_bierze:
        rzecz(st, t, "kubek glögi", J.kubek_glogi(), mama, 104, chwyt=(0.95, 0.45), napis=True)
    if t > t_gag:
        podpis(w, t, "HE'S DRIVING THE SLEIGH!", 520, 150, t_gag + 0.4, min(2.4, T - t_gag - 1.1))  # odjeżdża przed cięciem
    koniec(st, w, t)


def s_b_koniec(st, w, t, T):
    """Puenta, ciąg „nazwa” (reżyser 4.12: ujęcie zaczyna się tam, gdzie skończyło się poprzednie): ten sam pokój, Joulupukki
    w otwartych drzwiach, mama z kubkiem glögi przy nim, dzieci przy stole z workiem, tata, kot śpi na dywaniku pod drzwiami ·
    od pierwszej klatki Joulupukki odmawia kubka (prowadzi sanie), macha na pożegnanie i wychodzi w zamieć, drzwi się
    zamykają, mama odstawia kubek · »knocks« drzwi puchną w rytm puk-puk-puk, tabliczka KNOCK KNOCK, kot strzyże uszami,
    wszyscy odwracają się do drzwi · »door« CIĘCIE szerzej: drzwi otwierają się na zamieć, zza rampy wyskakuje z powrotem
    Joulupukki · »Christmas« macha · »check« CIĘCIE: zbliżenie na czapkę, sięga do niej · »horns« uchyla czapki —
    wyskakują dwa małe rogi z błyskiem · gag CIĘCIE: dzieci odskakują, kot ucieka z sierścią na sztorc; twarde cięcie."""
    t_kn, t_dr, t_ch, t_cc, t_ho = (sl("b_koniec", s_) for s_ in ("knocks", "door", "christmas", "check", "horns"))
    t_gag = po_kw("b_koniec", 0.5)  # rogi zostają w zbliżeniu dłużej niż mgnienie, potem cięcie na uciekającego kota
    t_wy = 0.55  # wychodzi za próg (zapada się za rampę w otwartych drzwiach — tak samo wraca na »door«)
    plany(st, t, "b_koniec", (None, 380, 430, 1.3), ("knocks", 340, 440, 1.25), ("door", 330, 430, 1.5), ("check", 300, 360, 2.0),
          (t_gag, 520, 430, 1.2))
    puls = puk_puls(t, t_kn, 3, 0.24)
    zamyka = ease(pr(t, t_wy + 0.35, 0.4))
    otwiera = ease(pr(t, t_dr + 0.05, 0.45))
    pokoj_sc(st, t, w, drzwi_k=(1 - zamyka) if t < t_dr else otwiera, kot=False, puls=puls)
    blat = stol_pokoju(st, t, w, garnek=0.0)
    worek_na_stole(st, blat)
    if t_kn - 0.1 < t < t_dr:
        podpis(w, t, "KNOCK KNOCK", 300, 250, t_kn - 0.1, t_dr - t_kn - 0.2)
    # kot pod drzwiami (przyszedł tu w „nazwa”): śpi → strzyże uszami na puk → przy rogach skacze i ucieka w prawo
    ucieka = pr(t, t_gag + 0.05, 0.75)
    if ucieka <= 0:
        kot_finalu(st, t, 560, 0, y=708 - 8 * puls, rot=2 * math.sin(t * 2) + 8 * puls)
    elif ucieka < 1:
        kot_finalu(st, t, lerp(560, 1500, ucieka), 1, y=708 - 110 * abs(math.sin(ucieka * 3 * math.pi)), h=84, rot=-8)
    # rodzina: odwraca się do drzwi na pukanie; dzieci odskakują przy rogach
    odskok = ease(pr(t, t_ho + 0.15, 0.3))
    for n, (key, x0, h) in enumerate((("dziewczynka", 620, 262), ("chlopiec", 720, 248))):
        K.lalka(st, t, key, key, x0 + 60 * odskok, h, flip=-1, wejscie=False, hop=16 * _bump(t, t_ho + 0.15 + 0.05 * n, 0.3),
                przod=lambda s, n=n: 40 + 120 * _bump(t, t_ho + 0.2, 0.8), lean=6 * odskok)
    K.lalka(st, t, "tata", "tata", 1000, 390, flip=-1, wejscie=False, przod=20, tyl=20)
    odstawia = ease(pr(t, t_wy + 0.5, 0.6))
    mama = K.lalka(st, t, "mama", "mama", lerp(540, 600, odstawia), 360, flip=-1, wejscie=False,
                   przod=lambda s: lerp(95, 40, odstawia) + 30 * _bump(t, t_wy - 0.2, 0.5))
    rzecz(st, t, "kubek glögi", J.kubek_glogi(), mama, 104, chwyt=(0.95, 0.45), napis=True)
    wraca = ease_out(pr(t, t_dr + 0.3, 0.35))
    wychodzi = 1 - ease(pr(t, t_wy, 0.4))
    obecny = wychodzi if t < t_dr else wraca
    rogi = t > t_ho
    macha = _bump(t, t_ch + 0.4, 1.0)
    siega = ease(pr(t, t_cc + 0.1, 0.35))

    def przod(s):
        if t < t_wy + 0.4:  # nie, dziękuję — prowadzi sanie; macha na pożegnanie
            return 110 + 30 * math.sin(t * 12) * (t > 0.2)
        if t < t_cc:
            return 90 + 70 * macha + 18 * math.sin(t * 14) * macha
        if not rogi:
            gx, gy = s["punkt"](215, 25)  # za brzeg czapki z boku głowy — ręka nie zasłania twarzy
            return lerp(s["bark_przod"][0] + 60, gx, siega), lerp(s["bark_przod"][1] + 100, gy, siega)
        return 160
    jp = K.lalka(st, t, "Joulupukki", "joulupukki_rogi" if rogi else "joulupukki", 300, 410, flip=1 if t < t_wy else 1, wejscie=False,
                 k=obecny, przod=przod, lift=30 * _bump(t, t_ho + 0.05, 0.3), lean=-4 * _bump(t, t_ho + 0.05, 0.5))
    if jp and obecny > 0:
        rzecz(st, t, "laska", J.laska(), jp, 300, chwyt=(0.5, 0.35), reka="tyl")
    if rogi and jp:
        kap = J.figura("joulupukki").kapelusz
        if kap:
            hx, hy = jp["przod"]["dlon"]
            st.put(kap[0], hx, hy, P.lalki + 0.03, h=kap[0].h * 410 / J.figura("joulupukki").wys, anchor=(0.5, 0.7), rot=-20)
        gx, gy = jp["punkt"](150, 0)
        blysk(st, gx, gy, P.lalki + 0.03, t, t_ho + 0.02, r=220, kolor=(1.0, 0.95, 0.7), dl=0.16)
    koniec(st, w, t)
