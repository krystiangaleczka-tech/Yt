"""Ujęcia aktów III–IV filmu o Warrenie Buffetcie (szkic B „Dom”, 8.12.2026): funkcja `s_<klucz>(st, w, t, T)` na ujęcie,
te same zasady i pomocnicze funkcje co w ujecia_a.py. Rysowane po kolei z aktami; ujęcie bez funkcji render pokazuje
jako kartkę „do narysowania”. Wcześniej narysowane: „najbogatszy_b” (z niego zapowiedź otwiera film, render.WYCINEK).
"""
import math  # noqa: F401

import uklad_wb as K  # noqa: F401
import zestaw_wb as J
from scena import P, P_DOM, dom_drzwi, ease, lerp, omaha_sc, pr
from ujecia_a import LIMO_LEWA, LIMO_PRAWA, NOC, kam, koniec, limuzyna, plany, przejezdza_limo, sedan, sl  # noqa: F401


def s_najbogatszy_b(st, w, t, T):
    """Skok (akt IV): data „2008”, noc, ten sam dom co w haku; sedan Warrena stoi między limuzynami sąsiadów · od 1. klatki:
    w rezydencjach migają okna, bliższym pasem przejeżdża biała limuzyna · »2008« mały dom nocą, w oknie niebieskie
    światło telewizora · »Forbes« CIĘCIE na drzwi: magazyn z jego twarzą spada na wycieraczkę (okładka bez winiety)
    · »richest« CIĘCIE: rezydencje wokół rosną w górę jak na drożdżach · »world« CIĘCIE na inny plan: drzwi domu się
    uchylają, na wycieraczkę pada ciepłe światło."""
    t_08, t_fo, t_ri, t_wo = (sl("najbogatszy_b", s_) for s_ in ("2008", "forbes", "richest", "world"))
    dx0, dy0, dx1, dy1 = dom_drzwi()
    plany(st, t, "najbogatszy_b", (None, 640, 400, 1.0, P.auta), ("forbes", (dx0 + dx1) / 2, 440, 3.0, P_DOM), ("richest", 640, 300, 1.0, P_DOM),
          ("world", (dx0 + dx1) / 2 + 20, 430, 2.2, P_DOM))
    omaha_sc(st, t, w, pora="noc", rosna=ease(pr(t, t_ri, 1.2)), tv=ease(pr(t, t_08, 0.4)), drzwi_k=0.22 * ease(pr(t, t_wo, 0.6)))
    limuzyna(st, t, LIMO_LEWA, v=0, tint=NOC, nazwa="limuzyna (lewa)")
    limuzyna(st, t, LIMO_PRAWA, v=0, tint=NOC, nazwa="limuzyna (prawa)")
    przejezdza_limo(st, t, 0.0, 2.4, tint=NOC)
    sedan(st, t, 640, pas="postoj", warren=False, tint=NOC)
    f = pr(t, t_fo, 0.4)  # magazyn spada z góry na wycieraczkę (przyspiesza), odbija się i leży
    if f > 0:
        y = lerp(-120, dy1 + 8, f * f) - 6 * max(0.0, 1 - abs(t - t_fo - 0.5) / 0.1)
        K.uk(st, t).put("magazyn", J.magazyn(), (dx0 + dx1) / 2 + 8, y, P_DOM + 0.013, "rzecz", h=34, anchor=(0.5, 1.0),
                        rot=lerp(40, 8, f), tint=NOC, shadow=(2, 3, 3, 0.35))
    koniec(st, w, t)


# ---------------------------------------------------------------- akt III: młyn jesienią 1967 (mlyn_traci)
from ujecia_a import (NB_W_H, _bump, _plateau, brwi, na_plan, nie_przy_barku, po_kw, podpis, rzad, rzecz, spocz_dloni,  # noqa: E402,F401
                      mrug, w_zasiegu)
from scena import NB_SK, NB_X, NB_Y, P_NB, STOPY, back, clamp, ease_out, nb_brama, nb_pkt, nb_sc, plama  # noqa: E402,F401

P_MT = P.droga + 0.004  # rząd Warrena na chodniku przed murem (jak bele w bramie): stopy widać nad rampą
MT_Y0, MT_Y = 650, 658  # stopy: w bramie i na chodniku
MT_DZ = nb_pkt(1075, 425)  # dziura w murze między bramą a oknem parteru (plan hali)
MT_STOI = 716  # Warren stoi przy dziurze z workiem
MT_WOR_H = 64
P_UB = P_NB + 0.02  # ubezpieczalnia przed prawym skrzydłem hali
UB_X, UB_SK = 1240, 1.49  # środek fasady, skala arkusza (drzwi na wzrost Warrena)
P_UB_PROG = P_UB - 0.003  # rząd w progu: za fasadą, przed ciemną sienią


def ub_drzwi():
    dx0, dy0, dx1, dy1 = J.UB_DRZWI
    x0 = UB_X - J.UB[0] * UB_SK / 2
    y0 = NB_Y - J.UB[1] * UB_SK
    return x0 + dx0 * UB_SK, y0 + dy0 * UB_SK, x0 + dx1 * UB_SK, y0 + dy1 * UB_SK


def ubezpieczalnia_sc(st, t, drzwi_k=0.0):
    """Ubezpieczalnia z jasnego wapienia przed prawym skrzydłem hali; drzwi uchylają się do środka (drzwi_k 0..1)."""
    x0, y0, x1, y1 = ub_drzwi()
    plama(st, x0, y0, x1, y1, P_UB - 0.006, (40, 34, 30))  # ciemna sień za drzwiami
    st.put(J.ubezpieczalnia(), UB_X, NB_Y, P_UB, w=J.UB[0] * UB_SK, anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.3))
    st.put(J.drzwi_ub(), x0, y1, P_UB - 0.001, w=(x1 - x0), h=(y1 - y0), anchor=(0.0, 1.0), sx=max(0.08, math.cos(drzwi_k * 1.35)),
           shadow=None, tint=lerp(1.0, 0.7, drzwi_k))


def mt_okna_czas(t_los):
    """Okna gasną jedno po drugim od prawego skrzydła do lewego (»losing mill«)."""
    o = sorted(range(len(J.NB_OKNA)), key=lambda i: -J.NB_OKNA[i][0] - 0.3 * J.NB_OKNA[i][1])
    n = len(o)
    return {i: t_los + 0.1 + 1.6 * r / n for r, i in enumerate(o)}


def s_mlyn_traci(st, w, t, T):
    """AKT III · Maszyna z młyna. Skok (gabinet prezesa → New Bedford jesienią 1967; przemiana W3 → W4 w cieniu bramy):
    od 1. klatki liście lecą przez kadr, z kominów idzie rzadki dym, w oknach stukają krosna; z ciemnej bramy wychodzi
    dojrzały Warren W4 z pustym workiem i idzie w prawo pod dziurę w murze · »1967« CIĘCIE (plan ogólny): nad bramę zjeżdża
    zawieszka „1967”; Warren staje pod dziurą, rozwiera worek i stuka knykciem w mur · »took cash« CIĘCIE (dziura): z dziury
    sypią się monety prosto do worka, worek pęcznieje, Warren unosi brwi i zawiązuje go · »losing mill« CIĘCIE (plan ogólny):
    w oknach hali gasną krosna, jedno po drugim od prawego skrzydła, dym z kominów rzednie i staje; Warren idzie w prawo
    z ciężkim workiem · »insurance company« CIĘCIE: Warren dochodzi do biura z jasnego wapienia z szyldem „INSURANCE”,
    otwiera drzwi i wchodzi · po kwestii GAG: worek przeciekał — za Warrenem ścieżka monet, zlatują gołębie i dziobią."""
    k = "mlyn_traci"
    t_67, t_tk, t_los, t_ins = sl(k, "1967"), sl(k, "took"), sl(k, "losing"), sl(k, "insurance")
    t_g = po_kw(k, 0.05)
    t_stuk = (t_tk - 0.5, t_tk - 0.28)  # dwa stuknięcia w mur
    t_sypie0, t_sypie1 = t_tk + 0.05, t_tk + 1.15  # monety lecą z dziury
    t_wiaz = t_los - 0.12  # zawiązuje worek
    t_idzie = t_los + 0.1
    t_cieknie = t_los + 0.55
    dx0, dy0, dx1, dy1 = ub_drzwi()
    x_drzwi = dx0 + 30  # przed drzwiami
    t_dojdzie = t_ins + 0.75
    t_otw = t_dojdzie + 0.05
    t_wch = t_otw + 0.3
    plany(st, t, k, (None, lambda t_: lerp(612, 650, ease(pr(t_, 0.0, t_67))), 520, lambda t_: lerp(1.75, 1.85, pr(t_, 0.0, t_67)), P_MT),
          (t_67, 640, 420, 1.12, P_MT), (t_tk, MT_DZ[0] - 24, 528, 2.3, P_MT), (t_los, 640, 360, 1.0, P_MT),
          (t_ins, lambda t_: lerp(1010, 1050, ease(pr(t_, t_ins, 1.4))), 548, 1.45, P_MT))
    gas = mt_okna_czas(t_los)
    nb_sc(st, t, w, pora="jesien", zgas=lambda i: ease(pr(t, gas[i], 0.14)), dym_k=1 - ease(pr(t, t_los + 0.5, 1.2)))
    st.put(J.dziura_muru(), MT_DZ[0], MT_DZ[1], P_NB + 0.002, w=42, anchor=(0.5, 0.5), shadow=None)
    ubezpieczalnia_sc(st, t, drzwi_k=ease(pr(t, t_otw, 0.3)))
    podpis(w, t, "1967", 640, 70, t_67 - 0.1, t_tk - t_67 - 0.35)
    rz = rzad(st, t, "chodnik przed młynem", P_MT)

    # Warren: z bramy pod dziurę → stoi z workiem → idzie w prawo do drzwi ubezpieczalni → wchodzi
    if t < t_idzie:
        f = pr(t, 0.0, 1.6)
        x = lerp(604, MT_STOI, ease(f))
        y = lerp(MT_Y0, MT_Y, ease(f))
        krok = (f < 1) * 1.0
    elif t < t_dojdzie:
        f = pr(t, t_idzie, t_dojdzie - t_idzie)
        x, y, krok = lerp(MT_STOI, x_drzwi, f), MT_Y, 1.0
    else:
        x, y, krok = x_drzwi, MT_Y, 0.0
    ciezar = ease(pr(t, t_sypie0 + 0.3, 0.8))  # pełny worek ciągnie w dół
    sypie = t_sypie0 <= t < t_sypie1
    pelny = 0 if t < t_sypie0 + 0.3 else (1 if t < t_sypie0 + 0.75 else 2)
    otwarty = t < t_wiaz
    lean = 4 * krok * (t > 1.5) - 3 * ciezar * (t >= t_idzie) + 2 * _bump(t, t_stuk[0], 0.08) + 2 * _bump(t, t_stuk[1], 0.08)

    hx, hy = na_plan(st, MT_DZ[0], MT_DZ[1] + 8, P_NB, P_MT)  # wylot dziury na rzędzie Warrena
    wyl = (hx, hy + 48 + 6 * ciezar)  # środek wylotu worka pod dziurą

    def przod(s_):
        sp = spocz_dloni(s_, 14 * math.sin(t * 9) * krok)
        if otwarty and t >= 1.1:  # trzyma dalszy brzeg wylotu
            k_ = ease(pr(t, 1.1, 0.35))
            c = (wyl[0] + 16, wyl[1])
            return w_zasiegu(s_, (lerp(sp[0], c[0], k_), lerp(sp[1], c[1], k_)))
        return w_zasiegu(s_, (sp[0] + 4, sp[1] - 6 * ciezar))

    def tyl(s_):
        sp = K.U.Uklad.dlon_z_kata(s_, -10 * math.sin(t * 9) * krok, "tyl")
        if otwarty and t >= 1.1:
            k_ = ease(pr(t, 1.1, 0.35))
            c = (wyl[0] - 16, wyl[1])
            stuk = max(_bump(t, t_stuk[0], 0.1), _bump(t, t_stuk[1], 0.1))
            if stuk > 0:  # puka knykciem w mur obok dziury
                c = (lerp(c[0], hx - 6, stuk), lerp(c[1], hy - 30, stuk))
            return w_zasiegu(s_, (lerp(sp[0], c[0], k_), lerp(sp[1], c[1], k_)), "tyl")
        return sp

    if t < t_wch:
        s = K.lalka(st, t, "Warren", "wb_warren4", x, NB_W_H, y=y, rzad=rz, flip=1, wejscie=False, lean=lean, hop=7 * krok,
                    sink=0.03 * ciezar * (t < t_idzie), przod=przod, tyl=tyl)
    else:  # krok w próg: rząd za fasadą (otwór drzwi go odsłania), dalej w głąb sieni — znika za ścianą
        xp, yp = na_plan(st, x_drzwi, MT_Y, P_MT, P_UB_PROG)
        hp = yp - na_plan(st, x_drzwi, MT_Y - NB_W_H, P_MT, P_UB_PROG)[1]
        f = pr(t, t_wch, 0.7)
        s = K.lalka(st, t, "Warren", "wb_warren4", xp + 150 * f, hp, y=lerp(yp, dy1, ease(pr(t, t_wch, 0.2))),
                    rzad=rzad(st, t, "próg ubezpieczalni", P_UB_PROG), flip=1, wejscie=False, lean=4 - 3 * ciezar, hop=7 * (f < 1),
                    przod=przod, tyl=tyl)
    if s is not None:
        if otwarty:
            if t >= 1.1:
                rzecz(st, t, "worek monet", J.worek_monet(pelny, True), s, MT_WOR_H, chwyt=(0.8, 0.13), z=0.06)
            else:
                rzecz(st, t, "worek monet", J.worek_monet(0, False), s, MT_WOR_H * 0.8, chwyt=(0.5, 0.1), z=0.06)
        else:
            rzecz(st, t, "worek monet", J.worek_monet(2, False), s, MT_WOR_H, chwyt=(0.5, 0.1), z=0.06)
        brwi(st, s, t, _plateau(t, t_sypie0 + 0.2, 0.7, 0.15))
        mrug(st, s, t, 0.8)
        mrug(st, s, t, t_ins + 0.3)

    # monety z dziury: strumień od rantu dziury do wylotu worka (za workiem — znikają w nim)
    if t_sypie0 <= t < t_sypie1 + 0.4:
        for j in range(26):
            t0 = t_sypie0 + j * (t_sypie1 - t_sypie0) / 26
            g = (t - t0) / 0.36
            if 0 <= g < 1:
                xx = hx + 4 * math.sin(j * 2.3) + 10 * g * math.sin(j)
                yy = hy - 2 + (wyl[1] + 6 - hy) * g * g - 10 * g * (1 - g)
                st.put(J.moneta(j % 3 == 0), xx, yy, P_MT + 0.0005, h=11, anchor=(0.5, 0.5), sx=math.cos(t * 30 + j), shadow=None)

    # ślad monet z dziurawego worka (od »losing« co 0,16 s) i gołębie
    if t >= t_cieknie:
        n = int(min(t, t_dojdzie) - t_cieknie) * 0 + int((min(t, t_dojdzie) - t_cieknie) / 0.16)
        for j in range(n + 1):
            td = t_cieknie + j * 0.16
            if td > min(t, t_dojdzie):
                break
            xd = lerp(MT_STOI, x_drzwi, pr(td, t_idzie, t_dojdzie - t_idzie)) - 8
            g = clamp((t - td) / 0.22)
            yy = lerp(MT_Y - 70, MT_Y - 2, g * g)
            st.put(J.moneta(j % 3 == 0), xd + 3 * math.sin(j * 1.7), yy, P_MT - 0.0005, h=19, anchor=(0.5, 0.5), sy=1 if g < 1 else 0.5,
                   shadow=None)
    for j, (xg, tz) in enumerate(((880, 0.0), (960, 0.18), (1030, 0.32))):
        f = pr(t, t_g + tz, 0.5)
        if f > 0:
            dz = math.sin(t * 7 + j * 2) > 0.2 and f >= 1
            st.put(J.golab(dz), lerp(xg - 260, xg, f), lerp(200, MT_Y, f ** 1.6) - 10 * math.sin(f * math.pi) * (f < 1), P_MT - 0.0004, h=60,
                   anchor=(30 / 64, 50 / 52), rot=-18 * (1 - f) * (f < 1), shadow=(2, 3, 3, 0.25))
    koniec(st, w, t)


# ---------------------------------------------------------------- akt III: biuro ubezpieczalni w Omaha, 1967 (float, beczka)
from scena import P_UI_PROG, ui_sc  # noqa: E402
from ujecia_a import _na_lalki_h, mrug  # noqa: E402,F811

UI_SWIATLO = (1.03, 1.0, 0.95)  # jesienne światło przez żaluzje
UI_W_H = 300
UI_DRZWI_X = (J.UI_DRZWI[0] + J.UI_DRZWI[2]) / 2
UI_BECZKA_X = 650
P_UI_BECZKA = P.lalki - 0.004  # beczka za Warrenem (dłoń na obręczy przed nią)
UI_WOR_H = MT_WOR_H * UI_W_H / NB_W_H  # worek w tej samej skali względem Warrena co pod młynem
UI_WOR_X = 478  # worek stoi przy beczce
KAM_UI_A0, KAM_UI_A1 = (640, 360, 1.0), (590, 400, 1.12)
KAM_UI_B = (620, 446, 1.36)


def ui_beczka(st, t, pelna=0, dx=0.0, dy=0.0, rot=0.0):
    u = K.uk(st, t)
    u.put("beczka", J.beczka_ub(pelna), UI_BECZKA_X + dx, STOPY - dy, P_UI_BECZKA, "mebel", h=J.UI_BECZKA[1], anchor=(0.5, 1.0), rot=rot,
          shadow=(4, 6 + dy * 0.2, 8 + dy * 0.1, 0.35 * (1 - min(dy, 90) / 180)))


def ui_obrecz(i, dx=0.0, dy=0.0, strona=-1):
    """Punkt na lewym (strona −1) brzegu obręczy i beczki stojącej w (UI_BECZKA_X + dx, STOPY − dy)."""
    yo = J.UI_OBRECZE[i]
    return UI_BECZKA_X + dx + strona * (J.ui_beczka_hw(yo) + 2), STOPY - dy - J.UI_BECZKA[1] + yo


UI_W_X, UI_W_CIAG = 380, 26  # Warren przy beczce; o ile beczka pociąga go w prawo
UI_PLYWA = (46, 108)  # beczka na końcu »float«: przesunięcie w prawo i wysokość nad podłogą (bujanie w fazie z końcem ujęcia)


def ui_bob(t, T):
    return 7 * math.sin((t - T) * 5.2)


def ui_kolys(t, T):
    return 3.5 * math.sin((t - T) * 3.4)


def s_float(st, w, t, T):
    """ZWROT · pieniądze z beczki. Skok (brama młyna jesienią → biuro ubezpieczalni w Omaha, 1967): od 1. klatki dzwonią
    na zmianę dwa czerwone telefony, pod sufitem kręci się wiatrak, drzwi z lewej się otwierają · »Insurance« w progu
    staje Warren W4 z ciężkim workiem monet spod młyna, wchodzi i idzie do wielkiej dębowej beczki pośrodku biura, pochyla
    się i stawia worek obok niej · »float« CIĘCIE (bliżej): nad beczkę zjeżdża tabliczka „FLOAT”, Warren prostuje się
    i na nią patrzy · po kwestii GAG: beczka odrywa się od podłogi i kołysze jak boja, dryfując w prawo — Warren łapie ją
    za obręcz i daje się pociągnąć na palce."""
    k = "float"
    t_ins, t_fl = sl(k, "Insurance"), sl(k, "float")
    t_g = po_kw(k, 0.1)
    t_drzwi = 0.0
    t_wej, t_stoi = t_ins - 0.15, t_ins + 0.65
    t_poloz = t_stoi + 0.35
    t_chw = t_g + 0.4
    naj = lambda t_: ease(pr(t_, 0.0, t_fl))  # noqa: E731
    kam_a = lambda t_: tuple(lerp(KAM_UI_A0[i], KAM_UI_A1[i], naj(t_)) for i in range(3))  # noqa: E731
    plany(st, t, k, (None, *(lambda t_, i=i: kam_a(t_)[i] for i in range(3))), (t_fl, *KAM_UI_B))
    ui_sc(st, t, w, drzwi_k=ease(pr(t, t_drzwi, 0.4)))
    podpis(w, t, "FLOAT", 640, 40, t_fl - 0.05, 5.0)

    # beczka: stoi; po kwestii odrywa się od podłogi, kołysze jak boja i dryfuje w prawo
    g = pr(t, t_g, 0.7)
    dy = UI_PLYWA[1] * back(g, 1.3) + ui_bob(t, T) * min(1.0, g * 2)
    dx = UI_PLYWA[0] * ease(pr(t, t_g + 0.2, min(1.0, T - t_g - 0.3)))
    rot = ui_kolys(t, T) * min(1.0, g * 2)
    ui_beczka(st, t, 0, dx, dy, rot)

    # Warren: w progu (rząd za ścianą) → krok w biuro i do beczki → pochyla się, stawia worek → prostuje się, patrzy na
    # tabliczkę → łapie beczkę za obręcz, ciągnie go na palce
    pochyl = _plateau(t, t_stoi, t_poloz + 0.12 - t_stoi, 0.25)
    chwyc = ease(pr(t, t_chw - 0.2, 0.25))
    ciag = ease(pr(t, t_chw + 0.05, 0.45))
    cel_obr = ui_obrecz(2, dx, dy)

    def przod(s_):
        sp = spocz_dloni(s_, 14 * math.sin(t * 9) * (t < t_stoi))
        if t < t_poloz:  # trzyma worek; przy beczce opuszcza go do podłogi
            c = (UI_WOR_X, STOPY - UI_WOR_H * 0.9)
            return w_zasiegu(s_, (lerp(sp[0] + 4, c[0], pochyl), lerp(sp[1], c[1], pochyl)))
        if chwyc > 0:
            return w_zasiegu(s_, (lerp(sp[0], cel_obr[0], chwyc), lerp(sp[1], cel_obr[1], chwyc)))
        return sp

    def tyl(s_):
        return K.U.Uklad.dlon_z_kata(s_, -10 * math.sin(t * 9) * (t < t_stoi) + 10 * ciag, "tyl")

    x_stoi = UI_W_X
    s = None
    lean = 4 * (t < t_stoi) + 24 * pochyl + 10 * ciag + 2 * math.sin((t - T) * 6) * ciag
    if t < t_wej:  # w progu: odsłania go otwierające się skrzydło
        s = K.lalka(st, t, "Warren", "wb_warren4", UI_DRZWI_X - 10 + 16 * pr(t, 0.0, t_wej), UI_W_H, rzad=rzad(st, t, "próg biura", P_UI_PROG),
                    flip=1, wejscie=False, lean=lean, hop=7, przod=przod, tyl=tyl)
    else:
        x0_, y0_, h0_ = _na_lalki_h(kam_a(t_wej), UI_DRZWI_X + 6, STOPY, UI_W_H, P_UI_PROG)
        f = pr(t, t_wej, t_stoi - t_wej)
        s = K.lalka(st, t, "Warren", "wb_warren4", lerp(x0_, x_stoi, 1 - (1 - f) ** 1.3) + UI_W_CIAG * ciag, UI_W_H * lerp(h0_ / UI_W_H, 1.0, f),
                    y=lerp(y0_, STOPY, f), flip=1, wejscie=False, lean=lean, hop=7 * (f < 1), lift=14 * ciag, przod=przod, tyl=tyl)
    if s is not None:
        if t < t_poloz:
            rzecz(st, t, "worek monet", J.worek_monet(2, False), s, UI_WOR_H, chwyt=(0.5, 0.1), z=0.06)
        brwi(st, s, t, ease(pr(t, t_g + 0.05, 0.2)))
        mrug(st, s, t, 0.9)
        mrug(st, s, t, t_fl + 0.3)
    if t >= t_poloz:
        K.uk(st, t).put("worek monet", J.worek_monet(2, False), UI_WOR_X, STOPY, P.lalki + 0.003, "rzecz", h=UI_WOR_H, anchor=(0.5, 1.0),
                        shadow=(2, 3, 4, 0.3))
    koniec(st, w, t, extra=UI_SWIATLO)


UI_BX = UI_BECZKA_X + UI_PLYWA[0]  # beczka osiadła tam, dokąd dopłynęła
UI_RANT = (UI_BX, STOPY - J.UI_BECZKA[1] + J.UI_BECZKA_WYLOT[1])  # środek wylotu beczki
UI_KRAN = (UI_BX, STOPY - J.UI_BECZKA[1] + J.UI_KRANIK[1])  # wylot kranika
UI_KLIENCI = (("klientka", "wb_klientka67", 830, 0.0), ("robotnik", "wb_robotnik67", 960, 0.25), ("emeryt", "wb_emeryt67", 1090, 0.5))
KAM_BE_A = (790, 440, 1.45)  # klienci wchodzą z prawej i wrzucają monety
UI_KL_ZA = 500  # klienci zaczynają w prawej kulisie (poza sceną), o tyle na prawo od swojego miejsca
KAM_BE_B = (800, 560, 1.7)  # »years later«: kranik, ręce klientów
KAM_BE_C = (700, 420, 2.0)  # »money in between«: pełna beczka
KAM_BE_D = (560, 420, 1.3)  # »invested«: całe biuro, drzwi


def _rzut(st, t, t0, x0, y0, x1, y1, h=60, dl=0.42, p=None, rozmiar=22, j=0):
    """Moneta w locie z (x0, y0) do (x1, y1) łukiem o wysokości h; znika, kiedy doleci (wpada do beczki)."""
    f = (t - t0) / dl
    if 0 <= f < 1:
        st.put(J.moneta(j % 3 == 0), lerp(x0, x1, f), lerp(y0, y1, f) - 4 * h * f * (1 - f), p or P.lalki + 0.004, h=rozmiar, anchor=(0.5, 0.5),
               sx=math.cos(t * 26 + j), shadow=None)


def s_beczka(st, w, t, T):
    """Ciąg „float” (to samo biuro, ta sama chwila; telefony dzwonią dalej, wiatrak się kręci): od 1. klatki beczka osiada
    na podłodze, Warren puszcza obręcz i staje na piętach · »Customers pay« z prawej wchodzą jeden za drugim trzej klienci
    (kobieta w kapelusiku, robotnik w kaszkiecie, starszy pan w okularach) i w biegu rzucają monety łukiem do beczki ·
    »years later« CIĘCIE (kranik): ci sami klienci lata później — kobieta z bandażem na głowie, robotnik w kołnierzu
    ortopedycznym, starszy pan o kuli — stoją w kolejce z wyciągniętymi dłońmi, z kranika kapie po jednej monecie ·
    »money in between« CIĘCIE: beczka pełna po brzegi, srebro skrzy się, monety zsuwają się z kopca · »invested« CIĘCIE
    (całe biuro): Warren zanurza w beczce ocynkowane wiadro, wyciąga je pełne i wybiega z nim drzwiami · po kwestii GAG:
    beczka sama dopełnia się do brzegów — monety wyskakują ze środka — zanim Warren wróci drzwiami z pustym wiadrem; staje
    i unosi brwi."""
    k = "beczka"
    t_cu, t_ye, t_mo, t_in = sl(k, "Customers"), sl(k, "years"), sl(k, "money"), sl(k, "invested")
    t_g = po_kw(k, 0.1)
    plany(st, t, k, (None, *KAM_BE_A), (t_ye, *KAM_BE_B), (t_mo, *KAM_BE_C), (t_in, *KAM_BE_D))
    ui_sc(st, t, w, drzwi_k=1.0)
    u = K.uk(st, t)
    lata = t >= t_ye

    # beczka: osiada (ostatnie centymetry z »float«); pełni się od rzutów; Warren czerpie wiadro; sama się dopełnia
    osiad = ease(pr(t, 0.05, 0.32) ** 1.6)
    dy = UI_PLYWA[1] * (1 - osiad) + ui_bob(t, 0.0) * (1 - ease(pr(t, 0.0, 0.2))) + 5 * _bump(t, 0.4, 0.08)
    rot = ui_kolys(t, 0.0) * (1 - ease(pr(t, 0.0, 0.3)))
    t_czerp, t_wyn = t_in + 0.06, t_in + 0.3  # wiadro w beczce, wiadro wyciągnięte (pełne)
    t_wyb0, t_wyb1 = t_wyn + 0.02, t_wyn + 0.52  # bieg do drzwi
    t_dop0, t_dop1 = t_wyb1 - 0.1, t_wyb1 + 0.35  # beczka sama się dopełnia
    if t < t_cu + 1.0:
        pelna = 0
    elif t < t_mo:
        pelna = 1
    elif t < t_wyn or t >= t_dop1:
        pelna = 2
    else:
        pelna = 1
    ui_beczka(st, t, pelna, UI_PLYWA[0], dy, rot)

    # Warren: trzyma obręcz, aż beczka osiądzie; staje obok worka; z wiadrem czerpie i wybiega drzwiami; wraca z pustym
    x_w = UI_W_X + UI_W_CIAG
    pusc = ease(pr(t, 0.3, 0.2))
    t_wraca0, t_wraca1 = t_dop1 - 0.05, t_dop1 + 0.35
    czerp = _plateau(t, t_in, t_wyn - t_in, 0.12) if t < t_wyb0 else 0.0

    def w_przod(s_):
        sp = spocz_dloni(s_, 18 * math.sin(t * 14) * (t_wyb0 <= t < t_wyb1 or t_wraca0 <= t < t_wraca1))
        if t < 0.5:  # dłoń na obręczy, póki beczka nie osiądzie
            c = ui_obrecz(2, UI_PLYWA[0], dy)
            return w_zasiegu(s_, (lerp(c[0], sp[0], pusc), lerp(c[1], sp[1], pusc)))
        if t_in <= t < t_wyb0:  # wiadro nad wylotem beczki i w dół, do monet
            c = (UI_RANT[0] - 46, UI_RANT[1] - 40 + 34 * czerp)
            return w_zasiegu(s_, (lerp(sp[0], c[0], min(1.0, pr(t, t_in, 0.12) * 1.0)), lerp(sp[1], c[1], min(1.0, pr(t, t_in, 0.12)))))
        return sp

    def w_tyl(s_):
        return K.U.Uklad.dlon_z_kata(s_, -14 * math.sin(t * 14) * (t_wyb0 <= t < t_wyb1 or t_wraca0 <= t < t_wraca1), "tyl")

    s = None
    lift = UI_W_CIAG and 14 * (1 - pusc)
    lean = 10 * (1 - pusc) + 22 * czerp
    if t < t_wyb0:
        s = K.lalka(st, t, "Warren", "wb_warren4", x_w, UI_W_H, flip=1, wejscie=False, lean=lean, lift=lift, przod=w_przod, tyl=w_tyl)
    elif t < t_wyb1:  # biegnie w lewo do drzwi (przed workiem), w progu przechodzi na rząd za ścianą i znika w sieni
        f = pr(t, t_wyb0, t_wyb1 - t_wyb0)
        if f < 0.7:
            s = K.lalka(st, t, "Warren", "wb_warren4", lerp(x_w, UI_DRZWI_X + 6, ease(f / 0.7)), UI_W_H, flip=-1, wejscie=False, lean=-8, hop=9,
                        przod=w_przod, tyl=w_tyl)
        else:
            xp, yp, hp = _na_lalki_h(KAM_BE_D, UI_DRZWI_X + 6, STOPY, UI_W_H, P.lalki)
            g2 = (f - 0.7) / 0.3
            x_p, y_p = UI_DRZWI_X + 6, STOPY
            s = K.lalka(st, t, "Warren", "wb_warren4", x_p - 90 * g2, UI_W_H, y=y_p, rzad=rzad(st, t, "próg biura", P_UI_PROG), flip=-1,
                        wejscie=False, lean=-8, hop=9, przod=w_przod, tyl=w_tyl)
    elif t >= t_wraca0:  # wraca z sieni z pustym wiadrem, staje przy worku i patrzy na pełną beczkę
        f = pr(t, t_wraca0, t_wraca1 - t_wraca0)
        if f < 0.3:
            s = K.lalka(st, t, "Warren", "wb_warren4", UI_DRZWI_X - 90 + 96 * f / 0.3, UI_W_H, rzad=rzad(st, t, "próg biura", P_UI_PROG), flip=1,
                        wejscie=False, hop=9, przod=w_przod, tyl=w_tyl)
        else:
            s = K.lalka(st, t, "Warren", "wb_warren4", lerp(UI_DRZWI_X + 6, x_w - 40, ease_out((f - 0.3) / 0.7)), UI_W_H, flip=1, wejscie=False,
                        hop=9 * (f < 1), lean=-4 * (f >= 1), przod=w_przod, tyl=w_tyl)
    if s is not None:
        if t_in <= t < t_wraca0 + 1:
            pelne = t_wyn <= t < t_wraca0
            rzecz(st, t, "wiadro", J.wiadro_ub(pelne), s, 70, chwyt=(0.5, 0.04), z=0.06)
        mrug(st, s, t, 1.2)
        if t >= t_wraca1 - 0.1:
            brwi(st, s, t, ease(pr(t, t_wraca1 - 0.1, 0.15)))
    u.put("worek monet", J.worek_monet(2, False), UI_WOR_X, STOPY, P.lalki + 0.003, "rzecz", h=UI_WOR_H, anchor=(0.5, 1.0), shadow=(2, 3, 4, 0.3))

    # klienci: wchodzą z prawej i w biegu rzucają monety; lata później z urazami stoją z wyciągniętymi dłońmi pod kranikiem
    rzuty = {"klientka": (t_cu + 0.05, t_cu + 0.65, t_cu + 1.2), "robotnik": (t_cu + 0.35, t_cu + 0.95, t_cu + 1.45),
             "emeryt": (t_cu + 0.7, t_cu + 1.3)}
    krople = (t_ye + 0.3, t_ye + 0.85, t_ye + 1.4)
    for i, (imie, key, xk, t0) in enumerate(UI_KLIENCI):
        if lata:
            key = key + "_gips"
            x, krok = xk, 0.0
        else:
            f = pr(t, t0, 0.95)
            x, krok = lerp(xk + UI_KL_ZA, xk, ease_out(f)), (f < 1) * 1.0
        rz = rzuty.get(imie, ())

        def k_przod(s_, rz=rz, i=i):
            sp = spocz_dloni(s_, 14 * math.sin(t * 9 + i) * krok)
            if not lata:
                b = max([_bump(t, tr, 0.16) for tr in rz] + [0.0])
                if b > 0:  # zamach do rzutu: dłoń w górę i w przód
                    bx, by = s_["bark_przod"]
                    return w_zasiegu(s_, (lerp(sp[0], bx - 60, b), lerp(sp[1], by - 70, b)))
                return sp
            if i == 0:  # pierwsza w kolejce: dłoń złożona w łódkę pod kranikiem
                return w_zasiegu(s_, (UI_KRAN[0] + 12, UI_KRAN[1] + 24))
            bx, by = s_["bark_przod"]  # reszta kolejki wyciąga dłonie przed siebie
            return w_zasiegu(s_, (bx - 70, by + 50 + 6 * math.sin(t * 3 + i)))

        def k_tyl(s_, i=i):
            if lata and i == 2:  # starszy pan opiera się na kuli
                bx, by = s_["bark_tyl"]
                return w_zasiegu(s_, (bx + 6, by + 96), "tyl")
            return K.U.Uklad.dlon_z_kata(s_, -10 * math.sin(t * 9 + i) * krok, "tyl")
        lean_k = (10 if i == 0 else 4) * lata
        c = K.lalka(st, t, imie, key, x, UI_W_H * (0.94 if i == 0 else 1.0), flip=-1, wejscie=False, lean=lean_k, hop=7 * krok,
                    przod=k_przod, tyl=k_tyl)
        if c is not None:
            if lata and i == 2:
                rzecz(st, t, "kula", J.kula_ortop(), c, 150, chwyt=J.KULA_UCHWYT, reka="tyl", z=0.05)
            if lata and i == 0 and t >= krople[0] + 0.12:
                mrug(st, c, t, krople[1] + 0.2)
        if not lata:  # monety w locie z dłoni do beczki
            for j, tr in enumerate(rz):
                f_ = pr(tr, t0, 0.95)
                xr = lerp(xk + UI_KL_ZA, xk, ease_out(f_)) - 50
                _rzut(st, t, tr + 0.02, xr, STOPY - 0.8 * UI_W_H, UI_RANT[0] + 8 * j, UI_RANT[1] + 4, h=50 + 15 * i, p=P_UI_BECZKA + 0.002,
                      j=j + 3 * i)
    if lata and t < t_mo:  # z kranika kapie po monecie do złożonej dłoni
        for j, tk in enumerate(krople):
            g_ = (t - tk) / 0.18
            if g_ >= 0:
                yk = lerp(UI_KRAN[1] + 2, UI_KRAN[1] + 20, min(1.0, g_ * g_))
                st.put(J.moneta(j == 1), UI_KRAN[0] + 10, yk, P.lalki + 0.006, h=22, anchor=(0.5, 0.5), sx=1 if g_ >= 1 else math.cos(t * 30),
                       sy=0.5 if g_ >= 1 else 1, shadow=None)
                break  # w dłoni widać tylko ostatnią (poprzednią chowa do kieszeni)

    # pełna beczka: srebro skrzy się, monety zsuwają się z kopca
    if t_mo <= t < t_in or t >= t_dop1:
        for j in range(3):
            f_ = ((t - t_mo) / 0.9 + j / 3) % 1.0
            xs = UI_RANT[0] + (-1 if j % 2 else 1) * lerp(20, 104, f_)
            ys = UI_RANT[1] - 22 * (1 - f_) + 30 * max(0.0, f_ - 0.8) ** 2 * 25
            st.put(J.moneta(j == 0), xs, ys, P_UI_BECZKA + 0.001, h=14, anchor=(0.5, 0.5), rot=600 * f_ * (-1 if j % 2 else 1), shadow=None)
        for j in range(4):  # błyski
            f_ = ((t * 1.7 + j * 0.37) % 1.0)
            if f_ < 0.25:
                a_ = math.sin(f_ / 0.25 * math.pi)
                xb, yb = UI_RANT[0] - 60 + 40 * j, UI_RANT[1] - 18 + 6 * (j % 2)
                st.line([(xb - 9 * a_, yb), (xb + 9 * a_, yb)], P_UI_BECZKA + 0.002, width=2, color=(255, 252, 236))
                st.line([(xb, yb - 9 * a_), (xb, yb + 9 * a_)], P_UI_BECZKA + 0.002, width=2, color=(255, 252, 236))
    if t_dop0 <= t < t_dop1 + 0.2:  # monety wyskakują ze środka beczki i opadają na kopiec
        for j in range(12):
            f_ = (t - t_dop0 - j * 0.03) / 0.38
            if 0 <= f_ < 1:
                st.put(J.moneta(j % 3 == 0), UI_RANT[0] + (j - 5.5) * 13, UI_RANT[1] - 4 - 110 * 4 * f_ * (1 - f_), P_UI_BECZKA + 0.001, h=21,
                       anchor=(0.5, 0.5), sx=math.cos(t * 30 + j), shadow=None)
    koniec(st, w, t, extra=UI_SWIATLO)
