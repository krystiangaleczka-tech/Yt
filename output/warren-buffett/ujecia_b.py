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
    plama(st, -700, -900, 1980, -30, P.niebo, (30, 33, 56))  # nocne niebo wyżej: kamera »richest« (plan domów) sięga nad arkusz nieba
    limuzyna(st, t, LIMO_LEWA, v=0, tint=NOC, nazwa="limuzyna (lewa)")
    limuzyna(st, t, LIMO_PRAWA, v=0, tint=NOC, nazwa="limuzyna (prawa)")
    przejezdza_limo(st, t, -0.5, 2.4, tint=NOC)  # w pierwszej klatce limuzyna już jedzie (Wytyczne 1.35)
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


# ---------------------------------------------------------------- akt III: restauracja w Omaha wieczorem (munger, wspaniale)
from papier import noise  # noqa: E402,F401
from scena import P_RE, P_RE_PROG, P_RE_ULICA, RE_KUBELEK_X, re_sc, re_swieca  # noqa: E402,F401
from ujecia_a import Z0, nitka_dymu  # noqa: E402

RE_SWIATLO = (1.06, 0.97, 0.86)  # wieczór: ciepłe światło kinkietów i świecy
RE_STOL_X = 670
RE_BLAT_Y = STOPY - J.RE_STOL[1] + J.RE_STOL_BLAT  # linia blatu (rzeczy na obrusie)
RE_W_X, RE_M_X = 816, 526  # Warren siedzi z prawej (przodem w lewo), Munger z lewej (przodem w prawo)
RE_W_H, RE_M_H = 300, 314
RE_KRZ_H = 250
RE_SIEDZ_Y = STOPY - RE_KRZ_H + J.RE_KRZ[2] * RE_KRZ_H / J.RE_KRZ[1]
RE_DRZWI_X = (J.RE_DRZWI[0] + J.RE_DRZWI[2]) / 2
RE_POPIEL_X = 604  # popielniczka bliżej Mungera
RE_SWIECA_X = 684
RE_LUPA_X = 764  # lupa odłożona na obrus przy dłoni Warrena
RE_NIEDOP = (474, 671)  # niedopałek na podłodze pod stolikiem (pod lupą, kiedy Warren leży)
NIEDOP_H = 10
NIEDOP_DL = 60 * NIEDOP_H / 16  # długość niedopałka w kadrze
KAM_RE_A = (640, 360, 1.0)
KAM_RE_B = (672, 450, 1.7)
KAM_RE_C = (690, 566, 2.2)
KAM_RE_D = (672, 486, 1.9)


def restauracja(st, t, w, drzwi_k=0.0, popielniczka=True):
    """Restauracja i stolik: tło (scena.re_sc), dwa krzesła naprzeciw siebie, stolik z obrusem przed lalkami, na obrusie
    świeca w czerwonym szkle i szklana popielniczka. Zwraca rząd stolika."""
    re_sc(st, t, w, drzwi_k=drzwi_k)
    u = K.uk(st, t)
    p_s = rzad(st, t, "stolik", P.lalki + 0.015)
    for kto, x in (("Mungera", RE_M_X), ("Warrena", RE_W_X)):
        u.put(f"krzesło {kto}", J.krzeslo_re(), x, STOPY, P.lalki - 0.004, "mebel", h=RE_KRZ_H, anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.3))
    u.put("stolik", J.stolik_re(), RE_STOL_X, STOPY, u.p(p_s), "mebel", w=J.RE_STOL[0], anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.35))
    re_swieca(st, t, RE_SWIECA_X, RE_BLAT_Y + 2, u.p(p_s) + 0.002)
    if popielniczka:
        u.put("popielniczka", J.popielniczka_re(), RE_POPIEL_X, RE_BLAT_Y + 3, u.p(p_s) + 0.002, "rzecz", w=64, anchor=(0.5, 1.0),
              shadow=(2, 3, 3, 0.3))
    return p_s


def kelner(st, t, x, flip=1, krok=True):
    """Kelner w białej marynarce za stolikami: tacę z kieliszkami niesie wysoko na dłoni."""
    s = K.lalka(st, t, "kelner", "wb_kelner", x, 296, rzad=rzad(st, t, "za stolikiem", P.lalki - 0.012), flip=flip, wejscie=False,
                hop=6 if krok else 0, lean=3 * flip, przod=lambda s_: w_zasiegu(s_, s_["punkt"](240, 70)),
                tyl=lambda s_: K.U.Uklad.dlon_z_kata(s_, -8 * math.sin(t * 9), "tyl"))
    rzecz(st, t, "taca", J.taca_re(), s, 54, chwyt=(0.5, 0.95), z=0.05)
    return s


def koniec_niedopalka(wx, wy, rot, flip=-1):
    """Tlący się koniec niedopałka trzymanego w ustach (wargi wx, wy; obrót rot; zwrócony w stronę flip)."""
    r = math.radians(rot)
    return wx + flip * NIEDOP_DL * 0.95 * math.cos(r), wy + flip * NIEDOP_DL * 0.95 * math.sin(r)


def s_munger(st, w, t, T):
    """ZWROT · Munger. Skok (biuro z beczką → restauracja w Omaha wieczorem): wiadro z beczki przechodzi w srebrny kubełek
    z lodem na trójnogu (to samo miejsce w kadrze) · od 1. klatki świeca w czerwonym szkle migocze, z prawej przechodzi
    kelner z tacą, Warren W4 czeka przy stoliku, drzwi z lewej się otwierają i wchodzi nimi Munger · »Charlie« CIĘCIE
    na stolik: Munger siada naprzeciw Warrena, podpis „Charlie Munger” · »pushed« Munger pochyla się nad stołem i dźga
    palcem powietrze przed Warrenem, Warren cofa się na oparcie, po czym nurkuje pod stolik · »stop« CIĘCIE pod stolik:
    Warren leży pod stolikiem i wypatruje przez lupę niedopałków, w szkle wielkie oko; trafia jeden, podnosi go i wynurza
    się z nim w ustach · »cigar« CIĘCIE: przy stoliku Warren odkłada lupę i pochyla się z niedopałkiem do świecy, żeby go
    odpalić — Munger wyjmuje mu niedopałek z ust i gasi go w popielniczce, kręcąc; żar gaśnie, ostatnia smużka; Warren
    patrzy na popielniczkę żałośnie."""
    k = "munger"
    t_ch, t_pu, t_st, t_hu, t_ci = (sl(k, s_) for s_ in ("Charlie", "pushed", "stop", "hunting", "cigar"))
    plany(st, t, k, (None, *KAM_RE_A), (t_ch, *KAM_RE_B), (t_st, *KAM_RE_C), (t_ci, *KAM_RE_D))
    t_wej, t_dojdzie = 0.42, t_ch - 0.02
    p_s = restauracja(st, t, w, drzwi_k=ease(pr(t, 0.0, 0.4)) * (1 - ease(pr(t, 0.95, 0.4))))
    podpis(w, t, "Charlie Munger", 330, 120, t_ch + 0.05, 1.9)

    # kelner: od 1. klatki przechodzi za stolikiem w prawo, z tacą wysoko
    xk = lerp(1010, 1500, pr(t, 0.0, 1.5))
    if xk < 1420:
        kelner(st, t, xk)

    # Warren: czeka · »pushed« cofa się na oparcie · nurkuje pod stolik (jeszcze w planie stolika) · pod stolikiem lupa,
    # trafia niedopałek, podnosi go · wynurza się z niedopałkiem w ustach · »cigar« pochyla się do świecy · niedopałek
    # mu zabrano: zostaje chwilę pochylony, potem siada żałośnie
    cofa = _plateau(t, t_pu, t_st - 0.34 - t_pu, 0.15)
    szuka = _plateau(t, t_st - 0.34, t_ci - 0.12 - (t_st - 0.34), 0.3)
    prost = ease(pr(t, t_ci - 0.38, 0.4))
    t_trafia = t_hu + 0.12
    skan = math.sin((t - t_st) * 7.5) * (1 - ease(pr(t, t_trafia - 0.1, 0.15)))
    t_podnosi = t_trafia + 0.25
    t_bierze, t_gasi = t_ci + 0.48, t_ci + 0.74
    do_swiecy = ease(pr(t, t_ci + 0.02, 0.25)) * (1 - ease(pr(t, t_bierze + 0.25, 0.4)))
    zal = ease(pr(t, t_gasi + 0.1, 0.4))
    pykniecie = _plateau(t, t_ci + 0.27, 0.22, 0.06)  # zaciąga się przy płomieniu: żar rozbłyska

    def w_przod(s_):  # dłoń z lupą; po wynurzeniu spoczywa na obrusie przy lupie
        sp = (RE_LUPA_X + 10, RE_BLAT_Y - 6)
        if szuka > 0.01 and t < t_ci:
            oko = s_["punkt"](150, 124)
            c = (oko[0] - 48 + 22 * skan, oko[1] + 26)
            g = min(1.0, szuka * 1.4)
            return nie_przy_barku(s_, w_zasiegu(s_, (lerp(sp[0], c[0], g), lerp(sp[1], c[1], g))))
        return nie_przy_barku(s_, w_zasiegu(s_, sp))

    def w_tyl(s_):  # dłoń po niedopałek i do ust
        sp = K.U.Uklad.dlon_z_kata(s_, 6, "tyl")
        if t < t_trafia:
            return sp
        c0 = (RE_NIEDOP[0] + 6, RE_NIEDOP[1] - 4)
        if t < t_podnosi:
            g = ease(min(1.0, (t - t_trafia) / 0.15))
            return w_zasiegu(s_, (lerp(sp[0], c0[0], g), lerp(sp[1], c0[1], g)), "tyl")
        warga = s_["punkt"](196, 166)
        f = ease(pr(t, t_podnosi, t_ci - 0.05 - t_podnosi))
        g = 1 - ease(pr(t, t_ci + 0.02, 0.25))
        c = (lerp(c0[0], warga[0] - 6, f), lerp(c0[1], warga[1] + 4, f))
        return w_zasiegu(s_, (lerp(sp[0], c[0], g), lerp(sp[1], c[1], g)), "tyl")

    w_lean = -(64 * szuka * (1 - prost) + 22 * do_swiecy + 6 * zal - 10 * cofa)  # zwrócony w lewo: w przód to obrót w lewo
    sw = K.lalka(st, t, "Warren", "wb_warren4", RE_W_X, RE_W_H, y=K.y_siedzi("wb_warren4", RE_W_H, RE_SIEDZ_Y), siedzi=True, nogi=STOPY,
                 flip=-1, wejscie=False, lean=w_lean, przod=w_przod, tyl=w_tyl)
    warga = sw["punkt"](196, 166)
    mrug(st, sw, t, 0.7)
    mrug(st, sw, t, t_pu + 0.6)
    if t_trafia < t < t_ci:
        brwi(st, sw, t, ease(pr(t, t_trafia, 0.12)))
    if t_bierze < t < t_gasi + 0.2:
        brwi(st, sw, t, 1.0)
    if szuka > 0.01 and t < t_ci:  # lupa: w szkle wielkie oko, kiedy zagląda; po wynurzeniu leży na obrusie
        rzecz(st, t, "lupa", J.lupa(szuka > 0.6), sw, 44, chwyt=J.LUPA_TRZONEK, rot=-10, z=0.06)
    elif t >= t_ci:
        K.uk(st, t).put("lupa", J.lupa(), RE_LUPA_X, RE_BLAT_Y + 2, K.uk(st, t).p(p_s) + 0.002, "rzecz", h=30, anchor=(0.5, 0.9), sy=0.5,
                        shadow=(2, 3, 3, 0.3))

    # Munger: w progu → krok w salę → do krzesła; siada na »Charlie«; »pushed« pochyla się i dźga palcem; »cigar« sięga
    # po niedopałek do ust Warrena (pochylonego nad świecą) i gasi go w popielniczce
    pcha = _plateau(t, t_pu - 0.05, t_st - 0.3 - t_pu, 0.2)
    dzga = 10 * math.sin((t - t_pu) * 26) * pcha
    siega = ease(pr(t, t_ci + 0.2, t_bierze - t_ci - 0.2))
    nad_pop = ease(pr(t, t_bierze, t_gasi - t_bierze))
    wraca = ease(pr(t, t_gasi + 0.5, 0.4))
    krec = math.sin((t - t_gasi) * 30) * _plateau(t, t_gasi, 0.5, 0.05)
    m_lean = 4 * (t < t_dojdzie) + 10 * pcha + 16 * siega * (1 - nad_pop) + 8 * nad_pop * (1 - wraca)

    def m_przod(s_):
        sp = (s_["x"] + 60, RE_BLAT_Y - 6)
        if pcha > 0:
            c = (s_["x"] + 150 + dzga, RE_BLAT_Y - 70)
            return w_zasiegu(s_, (lerp(sp[0], c[0], pcha), lerp(sp[1], c[1], pcha)))
        if t < t_ci + 0.2:
            return w_zasiegu(s_, sp)
        if t < t_bierze:
            c = (warga[0] - 4, warga[1] + 3)
            return w_zasiegu(s_, (lerp(sp[0], c[0], siega), lerp(sp[1], c[1], siega)))
        c0 = m_dlon_bierze[0] or warga
        c1 = (RE_POPIEL_X + 8 * krec, RE_BLAT_Y - 8)
        h = (lerp(c0[0], c1[0], nad_pop), lerp(c0[1], c1[1], nad_pop) - 30 * math.sin(math.pi * nad_pop))
        return w_zasiegu(s_, (lerp(h[0], sp[0], wraca), lerp(h[1], sp[1], wraca)))

    m_dlon_bierze = [None]
    if t >= t_bierze:  # gdzie były usta Warrena w chwili wyjęcia (ręka rusza stamtąd)
        m_dlon_bierze[0] = (warga[0] - 4, warga[1] + 3)
    if t < t_wej:  # w progu: odsłania go otwierające się skrzydło
        sm = K.lalka(st, t, "Munger", "wb_munger", RE_DRZWI_X - 14 + 18 * pr(t, 0.0, t_wej), RE_M_H, rzad=rzad(st, t, "próg restauracji", P_RE_PROG),
                     flip=1, wejscie=False, hop=7, lean=4, przod=30, tyl=-10)
    elif t < t_ch:
        x0_, y0_, h0_ = _na_lalki_h(KAM_RE_A, RE_DRZWI_X + 4, STOPY, RE_M_H, P_RE_PROG)
        f = pr(t, t_wej, t_dojdzie - t_wej)
        sm = K.lalka(st, t, "Munger", "wb_munger", lerp(x0_, RE_M_X + 6, 1 - (1 - f) ** 1.3), RE_M_H * lerp(h0_ / RE_M_H, 1.0, f),
                     y=lerp(y0_, STOPY, f), flip=1, wejscie=False, hop=7 * (f < 1), lean=4, przod=30 * math.sin(t * 9), tyl=-30 * math.sin(t * 9))
    else:
        sm = K.lalka(st, t, "Munger", "wb_munger", RE_M_X, RE_M_H, y=K.y_siedzi("wb_munger", RE_M_H, RE_SIEDZ_Y), siedzi=True, nogi=STOPY,
                     flip=1, wejscie=False, lift=16 * (1 - ease(pr(t, t_ch, 0.2))), lean=m_lean, przod=m_przod,
                     tyl=lambda s_: w_zasiegu(s_, (s_["x"] + 40, RE_BLAT_Y - 4), "tyl"))
    mrug(st, sm, t, 1.9)
    mrug(st, sm, t, 3.6)

    # niedopałek: na podłodze pod stolikiem · w dłoni Warrena · w ustach (przy świecy żar rozbłyska) · w dłoni Mungera ·
    # zgnieciony w popielniczce, żar gaśnie
    u = K.uk(st, t)
    if t < t_podnosi:
        u.put("niedopałek", J.niedopalek(), *RE_NIEDOP, P.lalki + 0.004, "rzecz", h=NIEDOP_H, anchor=(0.5, 0.9), rot=-6, shadow=(1, 2, 2, 0.4))
        nitka_dymu(st, RE_NIEDOP[0] - 14, RE_NIEDOP[1] - 4, P.lalki + 0.004, t, dl=30)
    elif t < t_ci + 0.02:
        rzecz(st, t, "niedopałek", J.niedopalek(), sw, NIEDOP_H, chwyt=(0.3, 0.5), reka="tyl", rot=-10, z=0.05)
    elif t < t_bierze:
        rot = 6 + w_lean
        u.put("niedopałek", J.niedopalek(), warga[0] + 2, warga[1] + 2, sw["p"] + 0.002, "rzecz", h=NIEDOP_H, anchor=(0.05, 0.5), sx=-1,
              rot=rot, shadow=(1, 2, 2, 0.3))
        tx, ty = koniec_niedopalka(warga[0] + 2, warga[1] + 2, rot)
        zar = 0.5 + 0.5 * pykniecie
        st.put(Z0.prop("kulka"), tx, ty, sw["p"] + 0.003, h=4 + 3 * pykniecie, anchor=(0.5, 0.5), tint=(1.0, 0.5 + 0.2 * zar, 0.2), alpha=zar,
               shadow=None)
        nitka_dymu(st, tx, ty - 3, sw["p"] + 0.003, t, k=0.6 + 0.4 * pykniecie, dl=36)
    elif t < t_gasi:
        rzecz(st, t, "niedopałek", J.niedopalek(), sm, NIEDOP_H, chwyt=(0.6, 0.5), rot=60 * nad_pop, z=0.05)
        hx, hy = sm["przod"]["dlon"]
        nitka_dymu(st, hx + 16, hy - 8, sm["p"] + 0.003, t, k=0.7, dl=30)
    else:
        u.put("niedopałek", J.niedopalek(), RE_POPIEL_X + 6, RE_BLAT_Y - 4, u.p(p_s) + 0.003, "rzecz",
              h=NIEDOP_H * (1 - 0.25 * ease(pr(t, t_gasi, 0.4))), anchor=(0.5, 0.8), rot=80 + 10 * krec, shadow=None)
        f = pr(t, t_gasi + 0.4, 1.2)
        if f < 1:
            nitka_dymu(st, RE_POPIEL_X + 4, RE_BLAT_Y - 10, u.p(p_s) + 0.004, t, k=1 - f, dl=40)
    koniec(st, w, t, extra=RE_SWIATLO)


PUD_X = 728  # pudełko czekoladek na obrusie (postawione przez kelnera)
KAM_WS_A = (700, 430, 1.35)
KAM_WS_B = (690, 500, 2.3)
KAM_WS_C = (672, 470, 1.75)


def pudelko(st, t, x, y, p, otw=0.0, nazwa="pudełko czekoladek"):
    """Pudełko czekoladek stojące dnem na y: otw 0..1 — wieko unosi się na zawiasie z tyłu (do połowy kantem, potem
    staje dęba wnętrzem do widza), odsłaniając rząd pralinek."""
    u = K.uk(st, t)
    sc = J.PUD_W / J.PUD[0]
    u.put(nazwa, J.pudelko_dno(otw > 0.02), x, y, p, "rzecz", w=J.PUD_W, anchor=(0.5, 1.0), shadow=(2, 3, 3, 0.3))
    zawias = y - (J.PUD[1] - 10) * sc
    if otw < 0.5:
        sy = 1 - 2 * otw
        if sy > 0.04:
            st.put(J.pudelko_wieko(False), x, zawias, p + 0.0005, w=J.PUD_W, sy=sy, anchor=(0.5, 0.0), shadow=None)
    else:
        sy = (2 * otw - 1) * 1.3
        if sy > 0.04:
            st.put(J.pudelko_wieko(True), x, zawias, p - 0.0005, w=J.PUD_W, sy=sy, anchor=(0.5, 1.0), shadow=None)
    return zawias


def s_wspaniale(st, w, t, T):
    """Ciąg „munger” (ten sam stolik): od 1. klatki świeca migocze, Warren siedzi struty nad popielniczką ze zgniecionym
    niedopałkiem; z prawej wchodzi kelner z tacą, na tacy białe pudełko z czerwoną wstążką · »Instead« Munger unosi palec
    jak nauczyciel · kelner pochyla się i stawia pudełko na obrusie przed Warrenem, odchodzi · »wonderful« CIĘCIE
    (bliżej): Munger sięga przez stół i otwiera przed nim pudełko — rząd pralinek w złotych papilotkach · »fair« Warren
    zagląda do pudełka i kiwa głową · po kwestii GAG (szerzej): ręka Warrena pełznie jeszcze do popielniczki
    po niedopałek — Munger podnosi tabliczkę „NO.”; Warren zamiera i cofa rękę."""
    k = "wspaniale"
    t_in, t_wo, t_fa = sl(k, "Instead"), sl(k, "wonderful"), sl(k, "fair")
    t_g = po_kw(k, 0.35)
    plany(st, t, k, (None, *KAM_WS_A), (t_wo, *KAM_WS_B), (t_g - 0.05, *KAM_WS_C))
    p_s = restauracja(st, t, w)
    u = K.uk(st, t)

    # kelner: wchodzi z prawej z pudełkiem na tacy, staje za krzesłem Warrena, pochyla się i stawia pudełko, odchodzi w prawo
    t_stoi, t_poloz, t_odch = 0.95, 1.12, 1.32
    x_stoi = 904
    if t < t_odch:
        xk = lerp(1336, x_stoi, ease_out(pr(t, 0.0, t_stoi)))
        fl = -1
    else:
        xk = lerp(x_stoi, 1500, pr(t, t_odch, 1.3))
        fl = 1
    opusc = _plateau(t, t_stoi - 0.05, t_odch + 0.05 - (t_stoi - 0.05), 0.17)
    pud_y = RE_BLAT_Y + 2
    if xk < 1420:
        def k_przod(s_):
            g = s_["punkt"](240, 70)
            return w_zasiegu(s_, (lerp(g[0], PUD_X, opusc), lerp(g[1], pud_y + 7, opusc)))
        sk = K.lalka(st, t, "kelner", "wb_kelner", xk, 296, rzad=rzad(st, t, "za stolikiem", P.lalki - 0.012), flip=fl, wejscie=False,
                     hop=6 * (t < t_stoi or t > t_odch), lean=-14 * opusc + 3 * fl * (1 - opusc), przod=k_przod,
                     tyl=lambda s_: K.U.Uklad.dlon_z_kata(s_, -8 * math.sin(t * 9) * (1 - opusc), "tyl"))
        rzecz(st, t, "taca", J.taca_re(True), sk, 54, chwyt=(0.5, 0.95), z=0.05)
        if t < t_poloz:
            hx, hy = sk["przod"]["dlon"]
            pudelko(st, t, hx, hy - 7, (u.p(p_s) + 0.003) if opusc > 0.6 else sk["p"] + 0.006)
    otw = ease(pr(t, t_wo + 0.2, 0.35))
    if t >= t_poloz:
        zawias = pudelko(st, t, PUD_X, pud_y, u.p(p_s) + 0.003, otw)
    else:
        zawias = pud_y - (J.PUD[1] - 10) * J.PUD_W / J.PUD[0]

    # Munger: »Instead« palec w górę · »wonderful« sięga przez stół i unosi wieko · po kwestii podnosi tabliczkę „NO.”
    palec = _plateau(t, t_in - 0.3, t_poloz - (t_in - 0.3), 0.2)
    siega = _plateau(t, t_wo, 1.0, 0.2)
    t_no = t_g + 0.28
    tabl = back(pr(t, t_no, 0.25), 1.6)

    def m_przod(s_):
        sp = (s_["x"] + 60, RE_BLAT_Y - 6)
        if palec > 0:
            g = s_["punkt"](262, 120)
            return w_zasiegu(s_, (lerp(sp[0], g[0], palec), lerp(sp[1], g[1] - 20 * math.sin((t - t_in) * 14) * (t > t_in), palec)))
        if siega > 0:
            c = (PUD_X - J.PUD_W * 0.35, lerp(zawias + 6, zawias - 24, otw))
            return w_zasiegu(s_, (lerp(sp[0], c[0], siega), lerp(sp[1], c[1], siega)))
        return w_zasiegu(s_, sp)

    def m_tyl(s_):
        sp = (s_["x"] + 40, RE_BLAT_Y - 4)
        c = (s_["x"] + 26, 392)  # tabliczka nad głową
        return w_zasiegu(s_, (lerp(sp[0], c[0], tabl), lerp(sp[1], c[1], tabl)), "tyl")

    sm = K.lalka(st, t, "Munger", "wb_munger", RE_M_X, RE_M_H, y=K.y_siedzi("wb_munger", RE_M_H, RE_SIEDZ_Y), siedzi=True, nogi=STOPY,
                 flip=1, wejscie=False, lean=4 * palec + 18 * siega - 3 * tabl, przod=m_przod, tyl=m_tyl)
    if tabl > 0.02:
        rzecz(st, t, "tabliczka „NO.”", J.tabliczka_no(), sm, 104, chwyt=J.TABL_NO_CHWYT, reka="tyl", z=0.07, napis=True)
    mrug(st, sm, t, 0.3)
    mrug(st, sm, t, 2.5)
    if tabl > 0:
        brwi(st, sm, t, -0.7 * min(1.0, tabl))

    # Warren: struty · pudełko: brwi w górę · »fair« zagląda i kiwa głową · gag: ręka pełznie do popielniczki, zamiera
    # pod tabliczką i wraca
    zaglada = _plateau(t, t_fa - 0.1, t_g - (t_fa - 0.1), 0.2)
    kiwa = sum(_bump(t, t_fa + 0.25 + 0.28 * i, 0.12) for i in range(3))
    pelznie = ease(pr(t, t_g, 0.35)) * (1 - ease(pr(t, t_no + 0.35, 0.4)))
    zamiera = t_no + 0.05 < t < t_no + 0.35
    w_lean = -(6 * (1 - zaglada) * (1 - pelznie) + 14 * zaglada + 5 * kiwa + 26 * pelznie)

    def w_przod(s_):
        sp = (RE_LUPA_X + 10, RE_BLAT_Y - 6)
        c = (RE_POPIEL_X + 10, RE_BLAT_Y - 12 + 3 * math.sin(t * 30) * (not zamiera) * pelznie)
        return w_zasiegu(s_, (lerp(sp[0], c[0], pelznie), lerp(sp[1], c[1], pelznie)))

    sw = K.lalka(st, t, "Warren", "wb_warren4", RE_W_X, RE_W_H, y=K.y_siedzi("wb_warren4", RE_W_H, RE_SIEDZ_Y), siedzi=True, nogi=STOPY,
                 flip=-1, wejscie=False, lean=w_lean, przod=w_przod, tyl=lambda s_: K.U.Uklad.dlon_z_kata(s_, 6, "tyl"))
    mrug(st, sw, t, 0.9)
    if otw > 0:
        brwi(st, sw, t, ease(pr(t, t_wo + 0.45, 0.15)) * (1 - ease(pr(t, t_g - 0.2, 0.2))))
    if t > t_no:
        brwi(st, sw, t, ease(pr(t, t_no, 0.1)))
    u.put("lupa", J.lupa(), RE_LUPA_X, RE_BLAT_Y + 2, u.p(p_s) + 0.002, "rzecz", h=30, anchor=(0.5, 0.9), sy=0.5, shadow=(2, 3, 3, 0.3))
    u.put("niedopałek", J.niedopalek(), RE_POPIEL_X + 6, RE_BLAT_Y - 4, u.p(p_s) + 0.003, "rzecz", h=NIEDOP_H * 0.75, anchor=(0.5, 0.8), rot=80,
          shadow=None)
    koniec(st, w, t, extra=RE_SWIATLO)


# ---------------------------------------------------------------- akt III: fabryka czekoladek See's, 1972 (sees, czekoladki)
from scena import FC_KARTON_X, FC_PRZOD, FC_TYL, P_FC_KARTON, P_FC_PRZOD, P_FC_TYL, fc_na_zsypie, fc_pudelko, fc_sc  # noqa: E402
from ujecia_a import SKORA, _jedn, lot  # noqa: E402

FC_SWIATLO = (1.0, 1.0, 0.98)
FC_V = 60  # prędkość taśm (px/s)
FC_W_X = 540  # Warren staje między taśmami, za polewarką
FC_W_H = 300
FC_CUK_X = 820  # cukierniczka za tylną taśmą
FC_TABL_X = 540
SEES_T = 6.1  # długość „sees” (taśmy w „czekoladkach” jadą dalej od tej chwili)


def pudelko_w_dloni(st, t, s, otw=1.0, reka="przod"):
    """Otwarte pudełko czekoladek w dłoni (trzymane od spodu): dno przez rzecz(), wieko stoi na zawiasie z tyłu."""
    h = J.PUD_W * J.PUD[1] / J.PUD[0]
    rzecz(st, t, "pudełko czekoladek", J.pudelko_dno(otw > 0.02), s, h, chwyt=(0.5, 0.95), reka=reka, z=0.06)
    hx, hy = s[reka]["dlon"]
    zawias = hy - (0.95 - 10 / J.PUD[1]) * h
    if otw >= 0.5:
        st.put(J.pudelko_wieko(True), hx, zawias, s["p"] + 0.0055, w=J.PUD_W, sy=(2 * otw - 1) * 1.3, anchor=(0.5, 1.0), shadow=None)
    elif 1 - 2 * otw > 0.04:  # wieko opada na zawiasie i zamyka pudełko
        st.put(J.pudelko_wieko(False), hx, zawias, s["p"] + 0.0055, w=J.PUD_W, sy=1 - 2 * otw, anchor=(0.5, 0.0), shadow=None)
    return hx, hy


def cukierniczka(st, t):
    """Cukierniczka za tylną taśmą przegląda polane pralinki: dłonie przesuwają się nad taśmą."""
    def przod(s_):
        return w_zasiegu(s_, nie_przy_barku(s_, (FC_CUK_X - 50 + 14 * math.sin(t * 2.6), FC_TYL[2] - 8 - 6 * abs(math.sin(t * 2.6)))))
    return K.lalka(st, t, "cukierniczka", "wb_cukierniczka", FC_CUK_X, 286, rzad=rzad(st, t, "za taśmą", P_FC_TYL - 0.01), flip=-1,
                   wejscie=False, lean=-5, przod=przod, tyl=lambda s_: w_zasiegu(s_, (FC_CUK_X - 30, FC_TYL[2] - 6), "tyl"))


def s_sees(st, w, t, T):
    """Skok (restauracja → fabryka czekoladek, 1972): otwarte pudełko z restauracji przechodzi przez cięcie — od
    1. klatki w dłoniach Warrena W4, który idzie przez halę; taśmy jadą, polewarka leje czekoladę na pralinki,
    cukierniczka przegląda polane · »1972« CIĘCIE szeroko: Warren wchodzi z pudełkiem między taśmy, podpis „1972” ·
    »twenty« CIĘCIE: nad taśmą zjeżdża na łańcuchach tabliczka „$25,000,000”, Warren zadziera głowę · »See's«
    CIĘCIE: polewarka leje czekoladę na rzędy pralinek, Warren przy taśmie pochyla się nad nimi."""
    k = "sees"
    t_19, t_tw, t_se = sl(k, "nineteen"), sl(k, "twenty"), sl(k, "see's")
    fw = 1 - (1 - pr(t, 0.0, 2.7)) ** 1.4
    wx = lambda t_: lerp(-110, FC_W_X, 1 - (1 - pr(t_, 0.0, 2.7)) ** 1.4)  # noqa: E731
    plany(st, t, k, (None, lambda t_: wx(t_) - 10, 478, 1.75), (t_19, 640, 380, 1.05), (t_tw, 560, 330, 1.45), (t_se, 400, 480, 2.1))
    fc_sc(st, t, w, pos_tyl=FC_V * t, pos_przod=FC_V * t)
    podpis(w, t, "1972", 300, 110, t_19 + 0.05, 1.6)
    cukierniczka(st, t)

    # tabliczka „$25,000,000” zjeżdża na łańcuchach nad taśmę i kołysze się
    g = pr(t, t_tw + 0.05, 0.45)
    if g > 0:
        ty = lerp(-160, 214, back(g, 1.4))
        rot = 4 * math.sin((t - t_tw) * 5) * math.exp(-(t - t_tw) * 1.2)
        for dx in (-110, 110):
            st.line([(FC_TABL_X + dx, ty - 40), (FC_TABL_X + dx * 0.9, -400)], P_FC_TYL - 0.004, width=3, color=(90, 92, 96))
        K.uk(st, t).put("tabliczka „$25,000,000”", J.tabliczka("$25,000,000", 54, (246, 240, 226), (40, 30, 26), (176, 40, 44)), FC_TABL_X, ty,
                        P_FC_TYL - 0.003, "rzecz", w=280, anchor=(0.5, 0.5), rot=rot, shadow=(3, 4, 6, 0.3))

    patrzy = ease(pr(t, t_tw + 0.3, 0.25)) * (1 - ease(pr(t, t_se - 0.1, 0.2)))
    pochyla = ease(pr(t, t_se + 0.1, 0.4))
    idzie = fw < 0.995
    fl = -1 if t >= t_se else 1  # przy polewarce odwraca się do niej (w lewo) i pochyla w przód
    lean = 3 * idzie - 7 * patrzy - 10 * pochyla

    def przod(s_):
        return w_zasiegu(s_, (s_["x"] + 46 * fl, STOPY - 152 - 3 * abs(math.sin(t * 9)) * idzie))

    def tyl(s_):
        return w_zasiegu(s_, (s_["x"] + 28 * fl, STOPY - 150), "tyl")

    sw = K.lalka(st, t, "Warren", "wb_warren4", wx(t), FC_W_H, flip=fl, wejscie=False, hop=7 * idzie, lean=lean, przod=przod, tyl=tyl)
    pudelko_w_dloni(st, t, sw)
    mrug(st, sw, t, 1.6)
    mrug(st, sw, t, t_se + 0.9)
    if patrzy > 0:
        brwi(st, sw, t, patrzy)
    koniec(st, w, t, extra=FC_SWIATLO)


def pudelko_luzem(st, x, y, p, otw=0.0, rot=0.0):
    """Pudełko czekoladek bez układu (w stosie na rękach, w locie): stoi dnem na y; otw 0..1 — wieko staje dęba."""
    sc = J.PUD_W / J.PUD[0]
    st.put(J.pudelko_dno(otw > 0.02), x, y, p, w=J.PUD_W, anchor=(0.5, 1.0), rot=rot, shadow=(2, 3, 3, 0.3))
    d, a = (J.PUD[1] - 10) * sc, math.radians(rot)
    zx, zy = x + math.sin(a) * d, y - math.cos(a) * d  # zawias obraca się razem z dnem
    if otw < 0.5:
        if 1 - 2 * otw > 0.04:
            st.put(J.pudelko_wieko(False), zx, zy, p + 0.0005, w=J.PUD_W, sy=1 - 2 * otw, anchor=(0.5, 0.0), rot=rot, shadow=None)
    elif (2 * otw - 1) > 0.03:
        st.put(J.pudelko_wieko(True), zx, zy, p - 0.0005, w=J.PUD_W, sy=(2 * otw - 1) * 1.3, anchor=(0.5, 1.0), rot=rot, shadow=None)


def tasma_droga(t, t_de, v_max=320.0):
    """Przesuw taśm od początku ujęcia (px): stała prędkość FC_V, od »decades« rozpędza się do v_max."""
    def v(u):
        return FC_V + (v_max - FC_V) * ease(pr(u, t_de, 0.35))
    n = max(1, int(t * 120))
    return sum(v((i + 0.5) * t / n) for i in range(n)) * t / n


CZ_LOT = (0.1, 0.25)  # od »decades«: pudełka odbijają się od pełnego kartonu i lecą Warrenowi w ramiona (0,25 s lotu)
CZ_WEZ = (0.55, 0.8, 1.05)  # od »decades«: dłoń bierze pralinkę z tylnej taśmy (0,22 s): do pudełka, do pudełka, do ust
CZ_DL = 0.22
CZ_ZLOTO = (1.0, 0.84, 0.42)  # monety złote (moneta srebrna z odcieniem)


def s_czekoladki(st, w, t, T):
    """Ciąg „sees” (ta sama hala, taśmy jadą dalej): od 1. klatki taśmy jadą, polewarka leje czekoladę; Warren prostuje
    się znad pralinek, odwraca do przedniej taśmy, zamyka pudełko i stawia je między pudełkami · »chocolate« jego pudełko
    zjeżdża z końca taśmy zsypem do kartonu · »paying« CIĘCIE (bliżej kartonu): pudełka w kartonie brzęczą jak skarbonki
    i sypią złotymi monetami, Warren unosi brwi · »decades« CIĘCIE (szerzej): taśmy przyspieszają, na wiszącej tabliczce
    lecą lata 1972 → 2020; karton jest pełny — pudełka odbijają się od kopca i lecą Warrenowi w ramiona, górne otwiera się ·
    po kwestii GAG: Warren pakuje pralinki z tylnej taśmy do otwartego pudełka — dwie do pudełka, trzecia do ust."""
    k = "czekoladki"
    t_pa, t_de = sl(k, "paying"), sl(k, "decades")
    plany(st, t, k, (None, 600, 520, 1.85), (t_pa, 680, 550, 2.3), (t_de, 600, 500, 1.7))
    d = tasma_droga(t, t_de)
    t_wpada = 0.82 + 0.75  # pudełko Warrena znika w kartonie
    w_k = 3 + (t >= t_wpada) + (t >= sl(k, "back")) + int(4 * pr(t, t_de, 0.9))
    fc_sc(st, t, w, pos_tyl=FC_V * SEES_T + d, pos_przod=FC_V * SEES_T + d, w_kartonie=w_k, drzenie=pr(t, t_pa, 0.1))
    sc_ = cukierniczka(st, t)
    if t >= t_de:
        podpis(w, t, str(1972 + int(round(48 * ease(pr(t, t_de + 0.15, 1.0))))), 300, 110, t_de, 9.0)

    # złote monety sypią się z pudełek w kartonie: od »paying« łukami w górę i w dół za krawędź kadru
    for i in range(22):
        t0 = t_pa + 0.08 + i * (0.1 if i < 12 else 0.07)
        dx = ((i * 37) % 7 - 3) * 12
        strona = 1 if i % 2 else -1
        pt = lot(t, t0, 0.7, (FC_KARTON_X + dx, 600), (FC_KARTON_X + dx * 3 + strona * (110 + (i % 4) * 30), 790), 130 + (i % 3) * 45)
        if pt:
            st.put(J.moneta(0), pt[0], pt[1], P_FC_KARTON + 0.004, h=20, anchor=(0.5, 0.5), rot=700 * pt[2] * strona, tint=CZ_ZLOTO,
                   shadow=(2, 3, 3, 0.3))

    # Warren: prostuje się, odwraca, zamyka pudełko i stawia je na taśmie; potem łapie pudełka i pakuje pralinki
    x = FC_W_X
    fl = -1 if t < 0.18 else 1
    otw = 1 - ease(pr(t, 0.2, 0.22))
    stawia = ease(pr(t, 0.42, 0.26))
    t_pusc = 0.72
    wraca = ease(pr(t, t_pusc, 0.23))
    lap = [t_de + a + 0.25 for a in CZ_LOT]
    n_lap = sum(t >= c for c in lap)
    lean = -10 * (1 - ease(pr(t, 0.0, 0.18))) + 5 * stawia * (1 - wraca) - sum(3 * _bump(t, c, 0.12) for c in lap)
    spocz = (x + 34, STOPY - 136)
    stos = (x + 38, STOPY - 142)  # tylna dłoń pod stosem pudełek
    pod_stosem = (stos[0] + 30, stos[1] - 4)  # przednia dłoń podtrzymuje stos z prawej
    tasma = (x + 110, FC_TYL[2] - 8)  # pralinki z tylnej taśmy, z prawej od stosu
    nad_pud = (stos[0] + 46, stos[1] - 35 * 2 - 10)  # z prawej nad otwartym pudełkiem (obok wieka)
    t_g = g_ = 0.0
    g = ease(pr(t, t_de, 0.2))

    def przod(s_):
        if t < t_pusc:
            c = (lerp(x + 46 * fl, 586, stawia), lerp(STOPY - 152, 598, stawia))
        elif t < t_de:
            c = (lerp(586, spocz[0], wraca), lerp(598, spocz[1], wraca))
        else:
            c = (lerp(spocz[0], pod_stosem[0], g), lerp(spocz[1], pod_stosem[1], g))
            for j, a in enumerate(CZ_WEZ):
                f = pr(t, t_de + a, CZ_DL)
                if 0 < f < 1 or (j == 2 and f >= 1):
                    if j == 2 and f >= 1:  # wpycha pralinkę, potem dłoń zostaje pod brodą, a on żuje
                        usta = s_["punkt"](170, 164)
                        e = ease(pr(t, t_de + a + CZ_DL + 0.06, 0.12))
                        c = nie_przy_barku(s_, (lerp(usta[0] + 4, usta[0] + 22, e), lerp(usta[1], usta[1] + 16, e)))
                    elif f < 0.4:
                        e = ease(f / 0.4)
                        c = (lerp(pod_stosem[0], tasma[0], e), lerp(pod_stosem[1], tasma[1], e))
                    elif j < 2:
                        e = ease((f - 0.4) / 0.6)
                        c = (lerp(tasma[0], nad_pud[0], e), lerp(tasma[1], nad_pud[1], e))
                    else:  # nad wiekiem do ust
                        usta = s_["punkt"](170, 164)
                        e = (f - 0.4) / 0.6
                        gora = (nad_pud[0] - 8, usta[1] - 16)
                        if e < 0.5:
                            c = (lerp(tasma[0], gora[0], ease(e / 0.5)), lerp(tasma[1], gora[1], ease(e / 0.5)))
                        else:
                            c = (lerp(gora[0], usta[0] + 4, ease((e - 0.5) / 0.5)), lerp(gora[1], usta[1], ease((e - 0.5) / 0.5)))
                        c = nie_przy_barku(s_, c)
                    break
        return w_zasiegu(s_, c)

    def tyl(s_):
        if t < t_pusc:
            c = (lerp(x + 28 * fl, 572, stawia), lerp(STOPY - 150, 600, stawia))
        elif t < t_de:
            c = (x + 22, STOPY - 136)
        else:
            c = (lerp(x + 22, stos[0], g), lerp(STOPY - 136, stos[1], g))
        return w_zasiegu(s_, c, "tyl")

    do_ust = t >= t_de + CZ_WEZ[2] + 0.4 * CZ_DL  # łokieć w przód, kiedy dłoń idzie do ust (nie przeskakuje za głowę)
    sw = K.lalka(st, t, "Warren", "wb_warren4", x, FC_W_H, flip=fl, wejscie=False, lean=lean, przod=przod, tyl=tyl,
                 lokiec=("przod" if do_ust else "dol", "dol"))
    if t < t_pusc:
        pudelko_w_dloni(st, t, sw, otw)
    else:  # jego pudełko jedzie do końca taśmy i zsuwa się zsypem do kartonu
        xb = 586 + FC_V * (t - t_pusc)
        if xb <= FC_PRZOD[1] - 8:
            fc_pudelko(st, xb, FC_PRZOD[2] + 1, P_FC_PRZOD + 0.0025)
        elif t < t_wpada:
            px, py, rot = fc_na_zsypie(min(1.0, ((t - t_pusc - 0.1) / 0.75) ** 1.6))
            fc_pudelko(st, px, py, P_FC_PRZOD + 0.0025, rot=rot)

    # pudełka odbite od kopca lecą w ramiona; górne, złapane, otwiera się
    h = J.PUD_W * J.PUD[1] / J.PUD[0]
    for j, a in enumerate(CZ_LOT):
        pt = lot(t, t_de + a, 0.25, (FC_KARTON_X - 6, 586), (stos[0], stos[1] + 2 - 35 * j), 90)
        if pt:
            pudelko_luzem(st, pt[0], pt[1], P_FC_KARTON + 0.003, rot=-300 * pt[2] * (1 - pt[2]))
    p_stos = sw["p"] + 0.0057
    if n_lap:
        hx, hy = sw["tyl"]["dlon"]
        rzecz(st, t, "pudełko czekoladek", J.pudelko_dno(False), sw, h, chwyt=(0.5, 0.95), reka="tyl", z=0.06)
        st.put(J.pudelko_wieko(False), hx, hy - (0.95 - 10 / J.PUD[1]) * h, sw["p"] + 0.0055, w=J.PUD_W, anchor=(0.5, 0.0), shadow=None)
        if n_lap > 1:
            pudelko_luzem(st, hx, hy + 0.05 * h - 35, p_stos, otw=ease(pr(t, lap[1] + 0.02, 0.14)))

    # pralinka w dłoni: od taśmy nad otwarte pudełko (puszczona, wpada do środka) albo do ust; policzek wypchany, Warren żuje
    for j, a in enumerate(CZ_WEZ):
        f = pr(t, t_de + a, CZ_DL)
        if 0.4 <= f < 1 or (j == 2 and 1 <= f and t < t_de + a + CZ_DL + 0.06):
            px, py = sw["przod"]["dlon"]
            st.put(J.pralinka(True), px, py, sw["p"] + 0.006, w=26, anchor=(0.5, 0.6), shadow=None)
        if j < 2 and n_lap > 1:
            pt = lot(t, t_de + a + CZ_DL, 0.12, nad_pud, (stos[0] + 14, stos[1] - 35 + 8), 6)
            if pt:
                st.put(J.pralinka(True), pt[0], pt[1], p_stos - 0.0002, w=26, anchor=(0.5, 0.6), shadow=None)
    t_usta = t_de + CZ_WEZ[2] + CZ_DL + 0.06
    if t >= t_usta:
        jd = _jedn(sw)
        cx, cy = sw["punkt"](186, 160)
        zuj = 1 + 0.14 * math.sin((t - t_usta) * 22)
        r = 30 * jd * zuj * min(1.0, (t - t_usta) / 0.06)
        st.put(Z0.prop("kulka"), cx, cy, sw["p"], h=r + 1.6, anchor=(0.5, 0.5), tint=(0.8, 0.66, 0.55), shadow=None, z=0.029)
        st.put(Z0.prop("kulka"), cx, cy, sw["p"], h=r, anchor=(0.5, 0.5), tint=SKORA, shadow=None, z=0.03)
    if t_pa + 0.15 <= t < t_de:
        brwi(st, sw, t, ease(pr(t, t_pa + 0.15, 0.2)))
    elif t >= t_usta:  # żuje i unosi brwi z zadowolenia
        brwi(st, sw, t, 0.7 * ease(pr(t, t_usta, 0.15)))
    mrug(st, sw, t, 1.2)
    if t >= t_usta + 0.05:
        brwi(st, sc_, t, ease(pr(t, t_usta + 0.05, 0.2)))
    koniec(st, w, t, extra=FC_SWIATLO)


# ---------------------------------------------------------------- akt III: drukarnia i redakcja gazety, Waszyngton 1973 (post)
from scena import P_PO_BIURKA, P_PO_DRUKARZ, P_PO_ROWER, P_PO_STOS, po_sc, po_stos_y, po_wyrzucone  # noqa: E402
from ujecia_a import ROWER_ARK, rower, rower_pkt  # noqa: E402

PO_SWIATLO = (1.0, 0.98, 0.93)
PO_W_X = 800  # Warren staje z prawej przy stosie gazet
PO_W_H = 300
PO_DR_X = 200  # drukarz przy pierwszej wieży
PO_RE_X = 1010  # reporter za pierwszym biurkiem
PO_STOS0 = 8
PO_WPADA = (-0.12, 0.76)  # łącznik skoku: lot pierwszej strony z lewej na stos (od, do); koniec w przerwie między gazetami ze składarki
PO_SEPIA = (1.03, 0.93, 0.78)  # chłopiec z 1943 — wspomnienie w barwie starej fotografii
PO_ROWER_H = 130
PO_PODLOGA = 668  # podłoga przejazdu w głębi za Warrenem (koła i łapy nad rampą)
PO_KOLO_Y = PO_PODLOGA - 70 * PO_ROWER_H / 270  # środek kół roweru


def po_rower_x(t, t_de):
    """x środka roweru: od »delivered« wjeżdża zza lewej kulisy i przejeżdża przez całą halę w prawo."""
    return lerp(260, 1560, pr(t, t_de + 0.05, 1.4))


def po_pies_x(t, t_po):
    return lerp(250, 1560, pr(t, t_po - 0.05, 1.15))


def s_post(st, w, t, T):
    """PĘTLA · Skok (fabryka czekoladek → Waszyngton 1973): od 1. klatki prasa chodzi — rola się odwija, walce kręcą,
    wstęga biegnie przez wieże, a składarka wyrzuca z lewej złożone gazety na stos; łącznik: z lewej wpada w kadr świeża
    gazeta — pierwsza strona koziołkuje nad prasą i kładzie się płasko na stosie · »nineteen« zawieszka
    „Washington, 1973” · »bought« CIĘCIE szerzej: z prawej, od redakcji, wchodzi Warren z teczką i staje przy stosie;
    drukarz przeciera wieżę, reporter stuka w maszynę · »Washington« bierze ze stosu gazetę i rozkłada ją — »Post«
    pierwsza strona do widza (winieta nieczytelna) · »delivered« CIĘCIE: przez halę przejeżdża chłopiec z 1943 na tym
    samym rowerze z koszykiem gazet (w barwie starej fotografii), rzuca zwiniętą gazetę na stos; Warren opuszcza gazetę
    i odwraca się za nim · po kwestii GAG: za rowerem biegnie ten sam pies, już siwy („woof.”)."""
    k = "post"
    t_19, t_bo, t_wa, t_po_, t_de = sl(k, "nineteen"), sl(k, "bought"), sl(k, "washington"), sl(k, "post"), sl(k, "delivered")
    t_gag = po_kw(k, 0.0)
    plany(st, t, k, (None, 440, 500, 1.5), (t_bo, 740, 470, 1.4), (t_de, 900, 450, 1.25))
    t_bierze = t_wa - 0.05  # dłoń na stosie
    zabrane = 1 if t >= t_bierze + 0.15 else 0
    t_rzut = t_de + 0.2
    rulon = t >= t_rzut + 0.4
    lezy = t >= PO_WPADA[1]  # strona, która wpadła w kadr, jest od tej chwili warstwą stosu
    po_sc(st, t, w, stos0=PO_STOS0 - 1 + lezy, zabrane=zabrane)
    n_str = PO_STOS0 - 1 + po_wyrzucone(PO_WPADA[1])  # warstwa stosu, na którą spada
    y_str = po_stos_y(n_str) + 1
    p_str = P_PO_STOS + 0.001 + 0.00002 * n_str + 0.00001  # nad złożoną gazetą tej warstwy, pod następnymi
    pt = lot(t, PO_WPADA[0], PO_WPADA[1] - PO_WPADA[0], (-90, 470), (J.PO_STOL[0] + 6, y_str), wys=90)
    if pt:  # koziołkuje (odwraca się w locie) i przy lądowaniu kładzie się płasko
        sy = lerp(1.0, 0.04, ease(clamp((pt[2] - 0.82) / 0.18)))
        st.put(J.gazeta_po_strona(), pt[0], pt[1] - 75 * sy, p_str, h=150, sx=math.cos(2 * math.pi * pt[2]), sy=sy, anchor=(0.5, 0.5),
               rot=(1 - pt[2]) * (-30 + 8 * math.sin(5 * pt[2])), shadow=(2, 3, 4, 0.3))
    elif lezy:
        st.put(J.gazeta_po_strona(), J.PO_STOL[0] + 6, y_str, p_str, h=150, sy=0.04, anchor=(0.5, 1.0), shadow=None)
    podpis(w, t, "Washington, 1973", 420, 100, t_19, 2.4)
    u = K.uk(st, t)

    # drukarz przeciera wieżę szmatą; reporter stuka w maszynę — obaj podnoszą wzrok za rowerem
    xb = po_rower_x(t, t_de)
    def dr_przod(s_):
        return w_zasiegu(s_, (s_["x"] + 50 + 10 * math.cos(t * 7), STOPY - 220 + 8 * math.sin(t * 7)))
    sdr = K.lalka(st, t, "drukarz", "wb_drukarz73", PO_DR_X, 296, rzad=rzad(st, t, "przed prasą", P_PO_DRUKARZ), flip=1, wejscie=False,
                  przod=dr_przod, tyl=lambda s_: w_zasiegu(s_, (s_["x"] + 14, STOPY - 140), "tyl"))
    if abs(xb - PO_DR_X) < 260 or t >= t_gag:
        brwi(st, sdr, t, 0.8)
    top = STOPY - 150
    p_re = rzad(st, t, "za biurkiem", P_PO_BIURKA - 0.004)
    y_re = K.y_siedzi("wb_reporter73", 280, STOPY - 110)
    stuk = (t * 9) % 1 < 0.5 and not (abs(xb - PO_RE_X) < 300)
    def re_przod(s_):
        return w_zasiegu(s_, (PO_RE_X - 48 + (6 if stuk else 0), top - 20 - (4 if stuk else 0)))
    def re_tyl(s_):
        return w_zasiegu(s_, (PO_RE_X - 66 - (6 if not stuk else 0), top - 18), "tyl")
    sre = K.lalka(st, t, "reporter", "wb_reporter73", PO_RE_X, 280, rzad=p_re, y=y_re, siedzi=True, nogi=STOPY, flip=-1, wejscie=False,
                  przod=re_przod, tyl=re_tyl)
    if abs(xb - PO_RE_X) < 300 or abs(po_pies_x(t, t_gag) - PO_RE_X) < 300:
        brwi(st, sre, t, 0.9)

    # Warren: wchodzi z prawej z teczką, bierze gazetę ze stosu i rozkłada ją; potem patrzy za chłopcem i psem
    wx = lerp(1180, PO_W_X, 1 - (1 - pr(t, t_bo - 0.35, 1.05)) ** 1.5)
    idzie = t_bo - 0.35 < t < t_bo + 0.68
    fl = 1 if t >= t_de and po_rower_x(t, t_de) > PO_W_X + 20 else -1  # odwraca się za chłopcem
    bierze = ease(pr(t, t_bierze - 0.25, 0.25)) * (1 - ease(pr(t, t_bierze + 0.15, 0.2)))
    rozklada = ease(pr(t, t_bierze + 0.2, 0.22))
    opuszcza = ease(pr(t, t_de + 0.1, 0.3))
    top_stosu = po_stos_y(PO_STOS0 + po_wyrzucone(t) - zabrane)
    czyta = (wx - 70, STOPY - 176)  # gazeta przed piersią, twarz nad nią widać
    w_dol = (wx - 40 * fl, STOPY - 150)

    def w_przod(s_):
        if t < t_bierze + 0.15:
            spocz = (s_["x"] - 30, STOPY - 150 - 3 * abs(math.sin(t * 9)) * idzie)
            return w_zasiegu(s_, (lerp(spocz[0], 752, bierze), lerp(spocz[1], top_stosu + 2, bierze)))
        c = (lerp(752, czyta[0], rozklada), lerp(top_stosu, czyta[1], rozklada))
        if opuszcza > 0:
            c = (lerp(c[0], w_dol[0], opuszcza), lerp(c[1], w_dol[1], opuszcza))
        return w_zasiegu(s_, nie_przy_barku(s_, c))

    sw = K.lalka(st, t, "Warren", "wb_warren4", wx, PO_W_H, flip=fl, wejscie=False, hop=7 * idzie, lean=(-3 if idzie else 0),
                 przod=w_przod, tyl=lambda s_: w_zasiegu(s_, (s_["x"] + 6 * fl, STOPY - 150), "tyl"))
    rzecz(st, t, "teczka", J.teczka_nb(), sw, 60, chwyt=(0.5, 0.05), reka="tyl", z=-0.04)
    if t >= t_bierze + 0.15:  # gazeta w dłoni: złożona, rozkłada się do pierwszej strony
        g = rozklada
        if g < 0.5:
            rzecz(st, t, "gazeta", J.gazeta_zlozona(), sw, 10, chwyt=(0.85, 0.5), napis=True)
        else:
            hx, hy = sw["przod"]["dlon"]
            h_g = 130 * (0.4 + 0.6 * ease((g - 0.5) / 0.5))
            rzecz(st, t, "gazeta", J.gazeta_po_strona(), sw, h_g, chwyt=(0.92, 0.25) if fl < 0 else (0.08, 0.25), napis=True,
                  rot=-8 * opuszcza)
    if t_bo + 0.8 < t < t_de:
        mrug(st, sw, t, t_po_ + 0.5)
    if t >= t_rzut + 0.35:
        brwi(st, sw, t, 0.8 * ease(pr(t, t_rzut + 0.35, 0.15)))

    # chłopiec z 1943 na rowerze (wspomnienie, sepia); rzuca zwiniętą gazetę na stos
    p_r = rzad(st, t, "przejazd", P_PO_ROWER)
    if xb < 1700 and t >= t_de:
        s_ = PO_ROWER_H / ROWER_ARK[1]
        rx = xb - 120 * s_
        ry = PO_KOLO_Y + 1.5 * math.sin(t * 30)
        rower(st, t, "rower", rx, ry, PO_ROWER_H, u.p(p_r) - 0.001, kreci=1.0)
        siod = rower_pkt(150, 68, rx, ry, 0, s_)
        kier = rower_pkt(335, 48, rx, ry, 0, s_)
        kosz = rower_pkt(370, 70, rx, ry, 0, s_)

        def b_przod(s2):
            if t_rzut - 0.22 <= t < t_rzut:
                return w_zasiegu(s2, kosz)
            if t_rzut <= t < t_rzut + 0.2:
                return w_zasiegu(s2, (s2["x"] + 30, s2["yy"] - 40))
            return w_zasiegu(s2, kier)
        K.lalka(st, t, "chłopiec (1943)", "wb_warren1", siod[0] + 6, 200, rzad=p_r, y=K.y_siedzi("wb_warren1", 200, siod[1]), siedzi=True,
                nogi=PO_KOLO_Y - 2, wejscie=False, lean=22, przod=b_przod, tyl=lambda s2: w_zasiegu(s2, kier, "tyl"), glebia=0.4, tint=PO_SEPIA)
    a = rower_pkt(370, 30, po_rower_x(t_rzut, t_de) - 120 * PO_ROWER_H / 270, PO_KOLO_Y, 0, PO_ROWER_H / 270)
    cel = (J.PO_STOL[0] - 30, po_stos_y(PO_STOS0 + po_wyrzucone(t_rzut + 0.4) - 1))
    pt = lot(t, t_rzut, 0.4, a, cel, wys=110)
    if pt:
        st.put(J.gazeta_rulon(), pt[0], pt[1], lerp(u.p(p_r), P_PO_STOS + 0.002, pt[2]), h=16, anchor=(0.5, 0.5), rot=-700 * pt[2], shadow=None)
    elif rulon:
        st.put(J.gazeta_rulon(), cel[0], po_stos_y(PO_STOS0 + po_wyrzucone(t) - 1) + 1, P_PO_STOS + 0.0016, h=16, anchor=(0.5, 1.0), shadow=(1, 2, 2, 0.3))

    # po kwestii: ten sam pies, już siwy, biegnie za rowerem
    if t >= t_gag - 0.05:
        xp = po_pies_x(t, t_gag)
        if xp < 1700:
            u.put("pies", J.pies_wb(int(t * 10) % 2, siwy=True), xp, PO_PODLOGA + 2 - 10 * abs(math.sin(t * 15)), u.p(p_r) - 0.0005, "zwierze", h=52,
                  anchor=(0.5, 1.0), shadow=(2, 3, 4, 0.3))
        podpis(w, t, "woof.", 905, 548, t_gag - 0.3, 1.15)  # nad drogą psa (plan tabliczki bliżej niż pies), póki on biegnie
    koniec(st, w, t, extra=PO_SWIATLO)


# ---------------------------------------------------------------- akt III: sklep meblowy pani B, Omaha 1983 (pani_b)
from scena import FM_ALEJKA_Y, FM_K1_W, FM_K2_W, FM_K2_Y, FM_PODLOGA, P_FM_ALEJKA, P_FM_K1, P_FM_K2, fm_sc, fm_siedzisko  # noqa: E402
from ujecia_a import nb_uderzenie, oczy_drzemka, palce_wachlarz, usmiech_krzywy, usta_otwarte  # noqa: E402

FM_SWIATLO = (1.0, 0.97, 0.92)
FM_W_X = 724  # Warren staje przed nosem wózka
FM_B_X = 560  # środek wózka pani B po zatrzymaniu
FM_WOZ_W = 200  # szerokość wózka w świecie
FM_B_H = 240  # pani B (drobna) — wysokość lalki stojącej
FM_KL = (300, 270)  # klientka na rdzawej kanapie bliższego rzędu: x, h
FM_KT = (815, 171)  # klient na winnej kanapie dalszego rzędu: x, h
FM_SP_X = 960  # sprzedawca z metką przy kanapie bliższego rzędu
FM_UCISK = (632, 548)  # uścisk dłoni nad nosem wózka


def fm_wozek_pkt(u, v, cx, y, w, flip=1):
    """Punkt arkusza wózka (u, v) w świecie: cx — środek arkusza, y — podłoga pod kołami, w — szerokość."""
    s = w / J.FM_WOZ[0]
    return cx + (u - J.FM_WOZ[0] / 2) * s * flip, y - (J.FM_WOZ[1] - v) * s


def fm_wozek(st, t, nazwa, cx, y, w, p, flip=1, droga=0.0):
    """Wózek elektryczny pani B bokiem; kółka obracają się z przejechaną drogą (px)."""
    s = w / J.FM_WOZ[0]
    u = K.uk(st, t)
    u.put(nazwa, J.wozek_b(), cx, y, p, "pojazd", w=w, anchor=(0.5, 1.0), sx=flip, shadow=(3, 4, 6, 0.3))
    for (ku, kv, r) in J.FM_WOZ_KOLA:
        kx, ky = fm_wozek_pkt(ku, kv, cx, y, w, flip)
        st.put(J.kolo_wozka(), kx, ky, p + 0.0004, w=2 * r * s, anchor=(0.5, 0.5), rot=math.degrees(droga / (r * s)) * flip, shadow=None)


def pani_b_na_wozku(st, t, cx, y, w, h, p, flip=1, droga=0.0, lean=0.0, przod=None, tyl=None, rzad_nazwa="wózek pani B"):
    """Pani B siedzi na wózku: wózek, a przed nim lalka (biodro na siedzisku, stopy na podeście, ręce na kierownicy)."""
    pr_ = rzad(st, t, rzad_nazwa, p)
    fm_wozek(st, t, "wózek pani B", cx, y, w, K.uk(st, t).p(pr_) - 0.001, flip, droga)
    sx, sy = fm_wozek_pkt(*J.FM_WOZ_SIEDZ, cx, y, w, flip)
    nogi = fm_wozek_pkt(*J.FM_WOZ_STOPY, cx, y, w, flip)[1]
    kier = fm_wozek_pkt(*J.FM_WOZ_KIER, cx, y, w, flip)
    przod = przod or (lambda s_: w_zasiegu(s_, kier))
    tyl = tyl or (lambda s_: w_zasiegu(s_, (kier[0] - 6 * flip, kier[1] + 2), "tyl"))
    s = K.lalka(st, t, "pani B", "wb_blumkin83", sx + 4 * flip, h, rzad=pr_, y=K.y_siedzi("wb_blumkin83", h, sy), siedzi=True, nogi=nogi,
                flip=flip, wejscie=False, lean=lean, przod=przod, tyl=tyl)
    return s, kier


def s_pani_b(st, w, t, T):
    """ZWROT · pani B · Skok (drukarnia 1973 → Omaha 1983): od 1. klatki tylną alejką między rzędami kanap przemyka z lewej
    czerwony wózek pani B (łącznik), klientka i klient podskakują na kanapach, sprawdzając sprężyny, sprzedawca macha metką;
    baner „SALE” i metki kołyszą się pod sufitem · »nineteen« zawieszka „Omaha, 1983” · »bought« CIĘCIE: z prawej wchodzi
    Warren — mija sprzedawcę, który wyciąga za nim metkę · »Rose« z lewej wjeżdża pani B na wózku, hamuje tuż przed nim
    (Warren odskakuje, klientka przestaje podskakiwać), podpis „Rose Blumkin, »Mrs. B«” · »on a« Warren podaje rękę ·
    »handshake« CIĘCIE (bliżej): uścisk nad nosem wózka — tym razem to ona miażdży mu palce, trzy potrząśnięcia, ona się
    uśmiecha, on mruży oczy · po kwestii GAG: Warren unosi dłoń — palce rozkładają się jak wachlarz i drżą, drugi raz
    w życiu (pierwszy: „umowa”, 1964)."""
    k = "pani_b"
    t_19, t_bo, t_ro, t_on, t_ha = sl(k, "nineteen"), sl(k, "bought"), sl(k, "rose"), sl(k, "on"), sl(k, "handshake")
    plany(st, t, k, (None, 640, 470, lambda t_: 1.28 + 0.1 * ease(pr(t_, 0.0, 2.5))), (t_bo, 640, 480, 1.5), (t_ha, 660, 520, 2.4))
    fm_sc(st, t, w)
    podpis(w, t, "Omaha, 1983", 400, 240, t_19, 2.4)
    t_stop = t_ro + 0.45  # wózek staje przed Warrenem
    t_puszcza = t_ha + 0.55  # koniec uścisku
    t_wach = t_puszcza + 0.15
    podpis(w, t, 'Rose Blumkin, "Mrs. B"', 470, 330, t_ro + 0.2, 1.7)

    # tylna alejka: pani B przemyka z lewej w 1. sekundzie (łącznik skoku)
    if t < 1.25:
        xf = lerp(420, 1560, pr(t, 0.0, 1.25))
        sf = FM_WOZ_W * 0.7
        pani_b_na_wozku(st, t, xf, FM_ALEJKA_Y, sf, FM_B_H * 0.7, P_FM_ALEJKA, droga=xf - 420, lean=6, rzad_nazwa="tylna alejka")

    # klienci podskakują na kanapach (sprawdzają sprężyny); klientka przestaje, kiedy przejeżdża pani B
    stop_kl = ease(pr(t, t_ro + 0.1, 0.2))
    x, h = FM_KL
    _, ys = fm_siedzisko(x, STOPY, FM_K1_W)
    skl = K.lalka(st, t, "klientka", "wb_klientka83", x, h, rzad=rzad(st, t, "na kanapie", P_FM_K1 + 0.002), y=K.y_siedzi("wb_klientka83", h, ys),
                  siedzi=True, nogi=STOPY, flip=1, wejscie=False, lift=9 * abs(math.sin(t * 6.5)) * (1 - stop_kl), przod=25, tyl=12)
    brwi(st, skl, t, stop_kl)
    x, h = FM_KT
    _, ys = fm_siedzisko(x, FM_K2_Y, FM_K2_W)
    K.lalka(st, t, "klient", "wb_klient83", x, h, rzad=rzad(st, t, "na dalszej kanapie", P_FM_K2 + 0.002), y=K.y_siedzi("wb_klient83", h, ys),
            siedzi=True, nogi=FM_K2_Y, flip=-1, wejscie=False, lift=6 * abs(math.sin(t * 5.7 + 1.0)) * (1 - stop_kl), przod=30, tyl=10)

    # Warren: wchodzi z prawej, odskakuje przed wózkiem, podaje rękę, miażdżone palce, wachlarz
    xw = lerp(1200, FM_W_X, ease(pr(t, t_bo - 0.1, 1.1)))
    idzie = t_bo - 0.1 < t < t_bo + 0.95
    siega = ease(pr(t, t_on, 0.45)) * (1 - ease(pr(t, t_puszcza, 0.12)))
    do_twarzy = ease(pr(t, t_puszcza, 0.2))
    pompa = (t_ha <= t < t_puszcza) * math.sin((t - t_ha) / (t_puszcza - t_ha) * 3 * 2 * math.pi)
    miazdzy = _plateau(t, t_ha + 0.1, t_puszcza - t_ha - 0.1, 0.08)
    ucisk = (FM_UCISK[0] + 3 * pompa, FM_UCISK[1] + 9 * pompa)
    odskok = _bump(t, t_stop + 0.05, 0.25)

    # sprzedawca: macha metką; wyciąga ją za Warrenem, który go minął; unosi brwi, kiedy wjeżdża pani B
    podsuwa = _plateau(t, t_bo + 0.6, 0.6, 0.2)  # Warren już go minął: sprzedawca wyciąga metkę za nim

    def sp_przod(s_):
        c = (s_["x"] - lerp(70, 100, podsuwa) + 14 * math.sin(t * 9) * (1 - podsuwa), lerp(STOPY - 236 + 10 * math.cos(t * 9), STOPY - 224, podsuwa))
        return w_zasiegu(s_, nie_przy_barku(s_, c))
    ssp = K.lalka(st, t, "sprzedawca", "wb_sprzedawca83", FM_SP_X, 296, rzad=rzad(st, t, "przy kanapie", P.lalki - 0.006),
                  flip=-1, wejscie=False, przod=sp_przod, tyl=6, lean=4 * _bump(t, t_stop, 0.3) - 6 * podsuwa)
    rzecz(st, t, "metka", J.metka_fm("$299"), ssp, 30, chwyt=(0.12, 0.5), napis=True)
    brwi(st, ssp, t, _plateau(t, t_ro + 0.2, 1.4, 0.2))

    def w_przod(s_):
        c = spocz_dloni(s_, 8)
        c = (lerp(c[0], ucisk[0], siega), lerp(c[1], ucisk[1], siega))
        twarz = s_["punkt"](250, 150)
        c = (lerp(c[0], twarz[0], do_twarzy), lerp(c[1], twarz[1], do_twarzy))
        return w_zasiegu(s_, c)
    sw = K.lalka(st, t, "Warren", "wb_warren4", xw, 300, flip=-1, wejscie=False, hop=7 * idzie, sink=0.03 * miazdzy,
                 lean=(-3 if idzie else 0) + 8 * odskok - 12 * siega + 3 * do_twarzy, przod=w_przod, tyl=4)
    if miazdzy > 0.3:
        oczy_drzemka(st, sw)
        usta_otwarte(st, sw, 0.5 * miazdzy)
    brwi(st, sw, t, max(odskok, _plateau(t, t_wach, 1.2, 0.12)))
    palce_wachlarz(st, sw, back(clamp(pr(t, t_wach, 0.3)), 1.6), drzy=1 - pr(t, t_wach + 0.3, 0.9), t=t)
    mrug(st, sw, t, t_bo + 1.3)

    # pani B: wjeżdża z lewej, hamuje z przestrzałem, puszcza kierownicę i ściska mu dłoń
    if t >= t_ro - 0.15:
        xb = lerp(-200, FM_B_X, back(clamp(pr(t, t_ro - 0.15, 0.75)), 1.3))
        reka = ease(pr(t, t_on + 0.15, 0.5)) * (1 - ease(pr(t, t_puszcza + 0.1, 0.3)))

        def b_przod(s_):
            kier = fm_wozek_pkt(*J.FM_WOZ_KIER, xb, FM_PODLOGA, FM_WOZ_W)
            return w_zasiegu(s_, (lerp(kier[0], ucisk[0], reka), lerp(kier[1], ucisk[1], reka)))
        sb, _ = pani_b_na_wozku(st, t, xb, FM_PODLOGA, FM_WOZ_W, FM_B_H, P.lalki + 0.004, droga=xb + 200,
                                lean=10 * _bump(t, t_stop, 0.2) + 6 * reka + 2 * pompa, przod=b_przod)
        usmiech_krzywy(st, sb, _plateau(t, t_ha, 1.6, 0.15))
        mrug(st, sb, t, t_stop + 0.5)
        if t_ha + 0.1 <= t < t_puszcza:
            nb_uderzenie(st, ucisk[0], ucisk[1], P.lalki + 0.01, t, t_ha + 0.12, dl=0.3, r=26)
    koniec(st, w, t, extra=FM_SWIATLO)


# ---------------------------------------------------------------- akt III: ring z listu, 1983 (grizzly)
from scena import P_RG_POZA, RG_PODLOGA, rg_sc  # noqa: E402

RG_SWIATLO = (0.96, 0.95, 1.0)
RG_W_X = (450, 540, 600, 760)  # Warren: swój narożnik, środek, zwarcie, ustępuje miejsca
RG_N_X = (1080, 1040, 720)  # niedźwiedź: narożnik (w cieniu, skulony), przed wstaniem, zwarcie
RG_N_H = 390
RG_S_X = (690, 770, 520, 525)  # sędzia: środek, między zawodnikami, z boku zwarcia, przy pani B
RG_B_X = 470  # środek wózka pani B po zatrzymaniu
RG_POZA_N = (990, 800)  # niedźwiedź za linami (stopy na podłodze hali, pod falbaną)
RG_PIESC = (454, 446)  # uniesiona pięść pani B


def rg_ku(s_, reka, a, d):
    """Cel dłoni pod kątem a od pionu w dół (0 — opuszczona, 90 — przed siebie, 180 — w górę), d px od barku."""
    bx, by = s_["bark_" + reka]
    return bx + math.copysign(1, s_["flip"]) * d * math.sin(math.radians(a)), by + d * math.cos(math.radians(a))


def s_grizzly(st, w, t, T):
    """AKCJA · wyobrażenie z listu (1983) · Skok (sklep pani B → ring): od 1. klatki po trybunach idzie fala, w tłumie
    błyskają flesze, drugi snop reflektora omiata halę (gaśnie przy dzwonku), kamera powoli najeżdża; Warren w bordowym trykocie podskakuje w swoim narożniku z pięściami w górze, w prawym narożniku
    w cieniu czai się coś dużego · »wrote« dzwonek rundy na słupku (trzy uderzenia, kamera szarpnięciem bliżej), Warren
    wychodzi na środek i staje w pozycji zapaśnika, z cienia wypełza niedźwiedź · »wrestle« CIĘCIE: niedźwiedź staje na
    tylnych łapach naprzeciw Warrena, sędzia daje znak · »grizzlies« ryk z otwartą paszczą, kamera szarpnięciem do niego ·
    »than« zwarcie: łapy na barkach, ręce na piersi niedźwiedzia, sędzia odsuwa się w bok · »Mrs.« CIĘCIE (szeroko):
    z lewej wjeżdża pani B na wózku, tak jak w sklepie — niedźwiedź puszcza Warrena, odwraca się i ucieka przez boczne
    liny, Warren leci do przodu, ogląda się i z rękami w górze ustępuje jej miejsca · po kwestii GAG: sędzia unosi rękę
    pani B (zwycięstwo), flesze błyskają gęściej, niedźwiedź zerka zza lin."""
    k = "grizzly"
    t_wr, t_wre, t_gr, t_th, t_mrs = sl(k, "wrote"), sl(k, "wrestle"), sl(k, "grizzlies"), sl(k, "than"), sl(k, "mrs")
    t_gag = po_kw(k, 0.25)
    plany(st, t, k, (None, lambda t_: 640 - 30 * ease(pr(t_, t_wr, 0.12)), 460,
                     lambda t_: 1.1 + 0.05 * pr(t_, 0.0, t_wr) + 0.1 * ease(pr(t_, t_wr, 0.12))),
          (t_wre, lambda t_: 770 + 50 * ease(pr(t_, t_gr, 0.1)) - 140 * ease(pr(t_, t_th, 0.5)), lambda t_: 470 - 10 * ease(pr(t_, t_gr, 0.1)),
           lambda t_: 1.45 + 0.15 * ease(pr(t_, t_gr, 0.1))),
          (t_mrs, 640, lambda t_: 430 + 30 * ease(pr(t_, t_gag, 0.12)), lambda t_: 1.05 + 0.25 * ease(pr(t_, t_gag, 0.12))))
    rg_sc(st, t, w, dzwon=(t_wr, t_wr + 0.13, t_wr + 0.26), flesze=1.0 + 2.0 * pr(t, t_gag, 0.3), omiata=1 - ease(pr(t, t_wr, 0.4)))

    zw = ease(pr(t, t_th, 0.4)) * (1 - ease(pr(t, t_mrs + 0.15, 0.12)))  # zwarcie (do »Mrs.«)
    t_skok, dl_skok = t_mrs + 0.3, 0.65

    # pani B: wjeżdża z lewej na »Mrs.«, hamuje z przestrzałem; po kwestii unosi pięść (sędzia trzyma ją za nadgarstek)
    sb = None
    if t >= t_mrs - 0.05:
        xb = lerp(-200, RG_B_X, back(clamp(pr(t, t_mrs - 0.05, 0.75)), 1.3))
        piesc = ease(pr(t, t_gag, 0.3))

        def b_przod(s_):
            kier = fm_wozek_pkt(*J.FM_WOZ_KIER, xb, RG_PODLOGA, FM_WOZ_W)
            return w_zasiegu(s_, (lerp(kier[0], RG_PIESC[0], piesc), lerp(kier[1], RG_PIESC[1], piesc)))
        sb, _ = pani_b_na_wozku(st, t, xb, RG_PODLOGA, FM_WOZ_W, FM_B_H, P.lalki + 0.004, droga=xb + 200,
                                lean=10 * _bump(t, t_mrs + 0.7, 0.2) - 3 * piesc, przod=b_przod)
        usmiech_krzywy(st, sb, _plateau(t, t_gag, 1.2, 0.15))
        mrug(st, sb, t, t_mrs + 1.0)

    # sędzia: środek ringu, znak na »wrestle«, odsuwa się w bok przy zwarciu, pochyla się i patrzy; po kwestii unosi rękę pani B
    xs_ = lerp(RG_S_X[0], RG_S_X[1], ease(pr(t, t_wre - 0.05, 0.3)))
    xs_ = lerp(xs_, RG_S_X[2], ease(pr(t, t_th, 0.5)))
    xs_ = lerp(xs_, RG_S_X[3], ease(pr(t, t_gag - 0.3, 0.3)))
    syg_up = ease(pr(t, t_wre + 0.05, 0.15)) * (1 - ease(pr(t, t_wre + 0.4, 0.06)))
    syg_dol = _plateau(t, t_wre + 0.4, 0.4, 0.06)  # ręka w górze, potem tnie w dół między zawodników: „walka!”
    pochyla = ease(pr(t, t_th + 0.5, 0.3)) * (1 - ease(pr(t, t_mrs + 0.1, 0.2)))
    unosi = ease(pr(t, t_gag, 0.3))

    def s_przod(s_):
        c = rg_ku(s_, "przod", lerp(lerp(12, 175, syg_up), 25, syg_dol), 80)
        c = (lerp(c[0], s_["punkt"](186, 520)[0], pochyla), lerp(c[1], s_["punkt"](186, 520)[1], pochyla))
        return w_zasiegu(s_, (lerp(c[0], RG_PIESC[0] + 4, unosi), lerp(c[1], RG_PIESC[1] + 8, unosi)))

    def s_tyl(s_):
        c = rg_ku(s_, "tyl", 8, 80)
        return w_zasiegu(s_, (lerp(c[0], s_["punkt"](160, 520)[0], pochyla), lerp(c[1], s_["punkt"](160, 520)[1], pochyla)), "tyl")
    ss = K.lalka(st, t, "sędzia", "wb_sedzia83", xs_, 285, rzad=rzad(st, t, "za zapaśnikami", P.lalki - 0.006), flip=-1, wejscie=False,
                 hop=5 * (t_th < t < t_th + 0.5 or t_wre - 0.05 < t < t_wre + 0.25), lean=-14 * pochyla - 4 * unosi, przod=s_przod, tyl=s_tyl)
    brwi(st, ss, t, _plateau(t, t_mrs + 0.3, 0.9, 0.15))

    # niedźwiedź: w cieniu prawego narożnika, wypełza na środek, na cięciu wstaje, ryczy, zwarcie, ucieka przez liny
    wstaje = back(clamp(pr(t, t_wre, 0.35)), 1.3)
    xn = lerp(RG_N_X[0], RG_N_X[1], ease(pr(t, 1.5, 0.9)))
    xn = lerp(xn, RG_N_X[2], ease(pr(t, t_th, 0.4)))
    ryk = _plateau(t, t_gr - 0.05, 0.5, 0.08)
    cien = 1 - ease(pr(t, 1.4, 1.0))
    tint = tuple(lerp(1.0, c, cien) for c in (0.3, 0.28, 0.4))
    wb_bx = lerp(RG_W_X[0], RG_W_X[1], ease(pr(t, t_wr + 0.15, 0.7)))
    wb_bx = lerp(wb_bx, RG_W_X[2], ease(pr(t, t_th, 0.4)))  # gdzie Warren (barki) — cel łap w zwarciu
    pt = lot(t, t_skok, dl_skok, (RG_N_X[2], STOPY), RG_POZA_N, wys=230)
    po_skoku = t > t_skok + dl_skok
    if pt:
        xn, yn, fl = pt[0], pt[1], 1
        nrz = rzad(st, t, "na ringu (niedźwiedź)", P.lalki - 0.002) if pt[2] < 0.7 else rzad(st, t, "za linami", P_RG_POZA)
    elif po_skoku:
        xn, yn, fl = RG_POZA_N[0], RG_POZA_N[1], -1
        nrz = rzad(st, t, "za linami", P_RG_POZA)
    else:
        yn, fl = STOPY, (1 if t > t_mrs + 0.25 else -1)
        nrz = rzad(st, t, "na ringu (niedźwiedź)", P.lalki - 0.002)
    strach = ease(pr(t, t_mrs + 0.12, 0.15))

    def n_reka(reka):
        def f_(s_):
            if po_skoku:  # łapy na górnej linie
                xr = 944 if reka == "przod" else 976
                return w_zasiegu(s_, (xr, J.rg_lina_y("p", 2, xr) + 2), reka)
            a = min(176, lerp(34 if reka == "przod" else 26, 166 if reka == "przod" else 150, wstaje) + 8 * ryk)
            c = rg_ku(s_, reka, a, 110)
            cel = (wb_bx + (16 if reka == "przod" else -12), 490)
            c = (lerp(c[0], cel[0], zw), lerp(c[1], cel[1], zw))
            c = (lerp(c[0], s_["bark_" + reka][0], 0), c[1])
            up = rg_ku(s_, reka, 170, 115)
            return w_zasiegu(s_, (lerp(c[0], up[0], strach), lerp(c[1], up[1], strach)), reka)
        return f_
    sn = K.lalka(st, t, "niedźwiedź", "wb_grizzly", xn, RG_N_H, rzad=nrz, y=yn, flip=fl, wejscie=False, tint=tint,
                 sink=0.28 * (1 - wstaje), hop=6 * (1.4 < t < 2.4) + 8 * (t_th < t < t_th + 0.4),
                 lean=(-38 * (1 - wstaje) + 8 * ryk - 6 * zw) * (1 if fl < 0 else -1) * (pt is None) + 25 * (pt is not None) * (1 - pt[2] if pt else 0)
                 + (-5 if po_skoku else 0),
                 przod=n_reka("przod"), tyl=n_reka("tyl"))
    if sn is not None and ryk > 0.05:
        px, py = sn["punkt"](*J.GR_PASZCZA_PKT)
        st.put(J.gr_paszcza(), px, py, sn["p"] + 0.0005, h=40 * sn["sc"] * ryk, sx=math.copysign(1, sn["flip"]), anchor=(0.5, 0.3),
               rot=sn["rot"], shadow=None, z=0.09)

    # Warren: podskakuje w narożniku z pięściami w górze, po dzwonku pozycja zapaśnika na środku, zwarcie, zwolniony leci
    # do przodu, ogląda się na pani B i z rękami w górze ustępuje jej miejsca
    xw = lerp(RG_W_X[0], RG_W_X[1], ease(pr(t, t_wr + 0.15, 0.7)))
    xw = lerp(xw, RG_W_X[2], ease(pr(t, t_th, 0.4)))
    xw += 30 * ease(pr(t, t_mrs + 0.2, 0.3))
    ustepuje = ease(pr(t, t_mrs + 0.55, 0.35))
    xw = lerp(xw, RG_W_X[3], ustepuje)
    w_flip = 1 if t < t_mrs + 0.5 else -1
    kibicuje = 1 - ease(pr(t, t_wr, 0.25))
    poleciał = _bump(t, t_mrs + 0.3, 0.25)

    def w_reka(reka):
        def f_(s_):
            a = lerp(158 if reka == "przod" else 148, 82 if reka == "przod" else 66, 1 - kibicuje)
            a = lerp(a, 165 if reka == "przod" else 155, ease(pr(t, t_mrs + 0.5, 0.25)))
            a = lerp(a, 30, ease(pr(t, t_gag + 0.4, 0.4)))
            c = rg_ku(s_, reka, a, lerp(82, 64, (1 - kibicuje) * (1 - ease(pr(t, t_mrs + 0.5, 0.25)))))
            if sn is not None and zw > 0:
                cel = sn["punkt"](206, 300) if reka == "przod" else sn["punkt"](222, 380)
                c = (lerp(c[0], cel[0], zw), lerp(c[1], cel[1], zw))
            return w_zasiegu(s_, nie_przy_barku(s_, c, reka), reka)
        return f_
    sw = K.lalka(st, t, "Warren", "wb_warren4_trykot", xw, 300, flip=w_flip, wejscie=False,
                 lift=7 * abs(math.sin(t * 8)) * kibicuje, hop=6 * (t_wr + 0.15 < t < t_wr + 0.85 or t_mrs + 0.55 < t < t_mrs + 0.9),
                 sink=0.035 * (1 - kibicuje) * (1 - ustepuje),
                 lean=(7 * (1 - kibicuje) * (1 - ustepuje) + 10 * zw + 16 * poleciał) * (1 if w_flip > 0 else 0) + 6 * ustepuje * (w_flip < 0),
                 przod=w_reka("przod"), tyl=w_reka("tyl"))
    brwi(st, sw, t, _plateau(t, t_mrs + 0.5, 1.4, 0.15))
    mrug(st, sw, t, 1.9)
    koniec(st, w, t, extra=RG_SWIATLO)


# ---------------------------------------------------------------- akt III: hala młyna, 1985 (koniec_mlyna)
from scena import HK_SWIATLO, hk_sc, hk_uchwyt  # noqa: E402

KM_W_X = (-60, 600, 970)  # Warren: za kulisą, między krosnami, przy wyłączniku


def km_faza(t, t_off, dl=0.7):
    """Przebyte cykle bidła krosna: 3 na sekundę do t_off, potem bieg gaśnie przez dl s."""
    if t < t_off:
        return 3.0 * t
    d = min(t - t_off, dl)
    return 3.0 * (t_off + d - d * d / (2 * dl))


def km_faza_ostatnie(t, t_off, t_st, dl=0.45):
    """Ostatnie krosno: po wyłączeniu bije jeszcze wolniej (1,5 cyklu/s), od t_st stęka i staje w dl s."""
    f = 3.0 * min(t, t_off) + 1.5 * clamp(t - t_off, 0, t_st - t_off)
    if t > t_st:
        d = min(t - t_st, dl)
        f += 1.5 * (d - d * d / (2 * dl))
    return f


def km_w_x(t, t_tw, t_he):
    x = lerp(KM_W_X[0], KM_W_X[1], ease(pr(t, t_tw - 0.05, 1.4)))
    return lerp(x, KM_W_X[2], ease(pr(t, t_he, 0.6)))


def s_koniec_mlyna(st, w, t, T):
    """Ciąg „młyn” (koniec) · Skok (ring z listu → hala 1985): od 1. klatki kurz wiruje w smugach światła z wysokich okien,
    ostatni rząd krosien jeszcze stuka (bidła biją, czółenka przelatują, koła się kręcą), reszta pod płachtami; kamera
    powoli odjeżdża · »nineteen« zawieszka „1985” · »twenty« CIĘCIE: z lewej wchodzi Warren i idzie wzdłuż pracujących
    krosien · »he finally« idzie do rozdzielni na słupie i chwyta dźwignię · »shut« CIĘCIE (dźwignia): ściąga dźwignię
    w dół — krosna stają, lampy gasną rzędami od najdalszego, hala ciemnieje, kamera odjeżdża na całą halę · Warren
    puszcza dźwignię, ogląda się na ostatnie krosno · po kwestii GAG (kamera do krosna): ostatnie krosno, które biło
    jeszcze wolniej, stęka, drży i zamiera — z zębów płochy zwisa zerwana nitka."""
    k = "koniec_mlyna"
    t_19, t_tw, t_he, t_sh, t_dn = sl(k, "nineteen"), sl(k, "twenty"), sl(k, "he"), sl(k, "shut"), sl(k, "down")
    t_gag = po_kw(k, 0.3)
    t_off = t_sh + 0.25  # dźwignia na dole: krosna tracą napęd
    t_st = t_gag - 0.3  # ostatnie krosno stęka
    plany(st, t, k, (None, lambda t_: lerp(730, 640, pr(t_, 0.0, t_tw)), 400,
                     lambda t_: lerp(1.34, 1.14, pr(t_, 0.0, t_tw))),  # odjazd z przesunięciem od 1. klatki, równym tempem
          (t_tw, lambda t_: clamp(km_w_x(t_, t_tw, t_he) + 60, 470, 830), 470, 1.4),
          (t_sh, lambda t_: lerp(lerp(990, 640, ease(pr(t_, t_dn, 1.0))), 520, ease(pr(t_, t_gag - 0.4, 0.4))),
           lambda t_: lerp(lerp(470, 420, ease(pr(t_, t_dn, 1.0))), 515, ease(pr(t_, t_gag - 0.4, 0.4))),
           lambda t_: lerp(lerp(1.9, 1.1, ease(pr(t_, t_dn, 1.0))), 2.5, ease(pr(t_, t_gag - 0.4, 0.4)))))
    pociag = ease(pr(t, t_sh + 0.02, 0.28))

    def lampa(t0):
        if t < t0:
            return 1.0
        return 0.0 if t > t0 + 0.14 or int((t - t0) * 40) % 2 else 1.0  # mrugnie i gaśnie
    lampy = (lampa(t_off + 0.25), lampa(t_off + 0.55), lampa(t_off + 0.85))
    fazy = (km_faza(t, t_off), km_faza_ostatnie(t, t_off, t_st), km_faza(t, t_off + 0.1))
    hk_sc(st, t, w, fazy=fazy, lampy=lampy, pociag=pociag, drzy=_plateau(t, t_st, 0.42, 0.06), nitka_t0=t_st + 0.42,
          smuga_k=ease(pr(t, t_off + 0.85, 0.6)))
    podpis(w, t, "1985", 330, 236, t_19, 2.0)

    xw = km_w_x(t, t_tw, t_he)
    idzie = t_tw - 0.05 < t < t_tw + 1.35 or t_he < t < t_he + 0.6
    chwyta = ease(pr(t, t_he + 0.4, 0.3)) * (1 - ease(pr(t, t_off + 0.45, 0.25)))

    def w_przod(s_):
        c = spocz_dloni(s_, 8)
        u = hk_uchwyt(pociag)
        return w_zasiegu(s_, nie_przy_barku(s_, (lerp(c[0], u[0], chwyta), lerp(c[1], u[1], chwyta))))
    ogl = t > t_off + 1.0
    sw = K.lalka(st, t, "Warren", "wb_warren4", xw, 300, flip=-1 if ogl else 1, wejscie=False, hop=7 * idzie,
                 lean=(-3 if idzie else 0) + 6 * chwyta * pociag + (-3 if ogl else 0), przod=w_przod, tyl=4)
    mrug(st, sw, t, t_tw + 1.6)
    mrug(st, sw, t, t_off + 1.4)
    koniec(st, w, t, dim=1 - 0.4 * ease(pr(t, t_off + 0.25, 0.9)), extra=HK_SWIATLO)


# ---------------------------------------------------------------- akt III: gabinet w Omaha, 1988 (cola88)
from scena import (GW_BIURKO_X, GW_BLAT_Y, GW_FOTEL_X, GW_SIEDZ, GW_SZCZ, GW_TELEFON_X, P_GW_BIURKO, P_GW_FOTEL, P_GW_PROG,  # noqa: E402
                   P_GW_TICKER, P_GW_ZA, gw_sc, gw_tasma, gw_ticker)

GW_W_H = 290  # Warren W4 w fotelu
GW_CH_H = 205  # chłopiec W1 (wywołanie z 1936)
GW_DRZWI_X = (J.GW_DRZWI[0] + J.GW_DRZWI[2]) / 2
GW_SKRZ_X = (1430, 1004)  # skrzynka butelek wjeżdża po blacie z prawej i staje przed Warrenem
GW_SKRZ_W = 180
GW_CH_X = 605  # chłopiec staje przed biurkiem (za nim opada taśma tickera)
GW_PODAJE = (662, 512)  # nad blatem: butelka przechodzi z ręki do ręki
GW_STUK = (668, 498)  # stuknięcie butelkami
KAM_GW_C = (440, 470, 1.32)


def gw_meble(st, t, sluchawka=True):
    """Fotel za Warrenem, długie biurko i telefon na blacie (sluchawka — leży na widełkach)."""
    u = K.uk(st, t)
    fw, fh = J.GW_FOTEL
    u.put("fotel", J.gw_fotel(), GW_FOTEL_X, STOPY, P_GW_FOTEL, "mebel", w=fw, anchor=(0.5, 1.0), shadow=(3, 5, 6, 0.3))
    u.put("biurko", J.gw_biurko(), GW_BIURKO_X, STOPY, P_GW_BIURKO, "mebel", w=J.GW_BIURKO[0], anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.35))
    st.put(J.gw_telefon(), GW_TELEFON_X, GW_BLAT_Y, P_GW_BIURKO + 0.002, w=96, anchor=(0.5, 1.0), shadow=(2, 3, 3, 0.3))
    if sluchawka:
        st.put(J.gw_sluchawka(), GW_TELEFON_X, GW_BLAT_Y - 38, P_GW_BIURKO + 0.003, w=100, anchor=(0.5, 0.5), shadow=(2, 3, 3, 0.25))


def gw_warren(st, t, flip=1, przod=None, tyl=None, lean=0.0):
    """Warren W4 w fotelu za biurkiem (nogi pod blatem)."""
    return K.lalka(st, t, "Warren", "wb_warren4", GW_FOTEL_X, GW_W_H, rzad=rzad(st, t, "za biurkiem", P_GW_ZA),
                   y=K.y_siedzi("wb_warren4", GW_W_H, GW_SIEDZ), siedzi=True, nogi=STOPY, flip=flip, lean=lean, przod=przod, tyl=tyl,
                   wejscie=False)


def gw_skrzynka(st, t, t0, n=6):
    """Skrzynka butelek z czerwonymi kapslami: od t0 wjeżdża po blacie z prawej, staje z podskokiem, butelki dzwonią."""
    f = ease_out(pr(t, t0, 0.45))
    if f <= 0:
        return
    x = lerp(GW_SKRZ_X[0], GW_SKRZ_X[1], f)
    drg = math.exp(-6 * max(0.0, t - t0 - 0.45)) * (t > t0 + 0.45)
    st.put(J.skrzynka_butelek(n), x, GW_BLAT_Y + 2, P_GW_BIURKO + 0.002, w=GW_SKRZ_W, anchor=(0.5, 1.0),
           rot=-4 * drg * math.sin((t - t0) * 30), shadow=(3, 4, 5, 0.3))


def gw_tasma_stan(t, t_co):
    """Taśma tickera: (długość, kąt). Do »Coca-Cola« pełznie ze szczeliny; na »Coca-Cola« ticker ją wyrzuca — sztywny
    język strzela do przodu, potem opada czołem na blat."""
    dl = 60 + 22 * min(t, t_co)
    if t < t_co:
        return dl, 22.0
    dl = min(200.0, dl + 200 * ease_out(pr(t, t_co, 0.45)))  # czoło nie dochodzi do fotela: taśma nie zasłania Warrena
    rot = lerp(lerp(22.0, -4.0, ease_out(pr(t, t_co, 0.3))), 40.0, ease(pr(t, t_co + 0.5, 1.4)))
    return dl, rot


def s_cola88(st, w, t, T):
    """Pętla 3 · cola wraca · Skok (hala młyna → gabinet Warrena w Omaha; zawieszka „1988”): szałwiowy gabinet, z lewej
    drzwi, ticker pod szklanym kloszem na postumencie, na ścianie dyplom kursu i proporczyk z Nebraski, za oknem
    płyną chmury; od 1. klatki taśma tickera pełznie ze szczeliny, a kamera dojeżdża · Warren W4 w koniakowym fotelu za
    długim orzechowym biurkiem · »1988« po blacie wjeżdża z prawej skrzynka butelek z czerwonymi kapslami, staje
    z podskokiem, Warren unosi brwi · »started buying« podnosi słuchawkę i mówi · »Coca-Cola« CIĘCIE (ticker): ticker
    wyrzuca taśmę z kursami „KO 41¾” — sztywny język, potem czoło opada na blat · »sold« CIĘCIE (drzwi i biurko):
    drzwi się otwierają, w progu stoi chłopiec z 1936 z sześciopakiem i butelką, podbiega do biurka · »six« podaje
    Warrenowi butelkę przez blat · po kwestii GAG: obaj jednym ruchem zrywają kapsle (lecą w górę) i stukają się."""
    k = "cola88"
    t_19, t_st, t_co, t_so, t_six = sl(k, "nineteen"), sl(k, "started"), sl(k, "coca"), sl(k, "sold"), sl(k, "six")
    t_gag = po_kw(k, 0.14)
    kam_c = lambda t_: (lerp(KAM_GW_C[0], 620, ease(pr(t_, t_gag - 0.25, 0.4))), lerp(KAM_GW_C[1], 490, ease(pr(t_, t_gag - 0.25, 0.4))),  # noqa: E731
                        lerp(KAM_GW_C[2], 1.8, ease(pr(t_, t_gag - 0.25, 0.4))))
    plany(st, t, k, (None, lambda t_: lerp(590, 780, pr(t_, 0.0, t_co)), lambda t_: lerp(440, 452, pr(t_, 0.0, t_co)),
                     lambda t_: lerp(1.3, 1.45, pr(t_, 0.0, t_co))),  # najazd od 1. klatki, równym tempem
          (t_co, lambda t_: lerp(450, 500, pr(t_, t_co, t_so - t_co)), 410, 2.2),
          (t_so, lambda t_: kam_c(t_)[0], lambda t_: kam_c(t_)[1], lambda t_: kam_c(t_)[2]))
    drzwi = ease(pr(t, t_so, 0.22)) * (t >= t_so)
    gw_sc(st, t, w, drzwi_k=drzwi)
    kolo = int(t * 6) / 12 + (3.0 * max(0.0, min(t, t_so) - t_co))  # stuka skokami, na »Coca-Cola« wiruje
    gw_ticker(st, t, kolo)
    dl, rot = gw_tasma_stan(t, t_co)
    gw_tasma(st, t, dl, rot)
    t_sl0, t_sl1 = t_st - 0.1, t_st + 0.15  # ręka do słuchawki, słuchawka do ucha
    w_rozmowie = t_sl1 <= t < t_so
    gw_meble(st, t, sluchawka=not (t_sl1 <= t < t_so))
    gw_skrzynka(st, t, t_19 + 0.02)
    podpis(w, t, "1988", 1026, 290, t_19 - 0.05, 1.5)

    # Warren: przy biurku, zwrócony w prawo (skrzynka, telefon) · od »sold« zwrócony w lewo, do drzwi
    lewo = t >= t_so
    t_daje = t_six + 0.22  # butelka przechodzi z ręki chłopca do ręki Warrena
    t_pop = t_gag  # kapsle w górę
    t_stuk = t_gag + 0.4
    do_stuku = ease(pr(t, t_gag + 0.12, 0.26)) * (1 - 0.6 * ease(pr(t, t_stuk + 0.15, 0.3)))
    podskok_pop = 8 * _bump(t, t_pop, 0.08)

    def w_przod(s_):
        blat = (s_["x"] + 70 * s_["flip"], GW_BLAT_Y - 14)
        if not lewo:
            if t < t_sl0:
                return w_zasiegu(s_, blat)
            sl_ = (GW_TELEFON_X, GW_BLAT_Y - 38)
            ucho = s_["punkt"](178, 150)
            if t < t_sl1:
                g = ease(pr(t, t_sl0, 0.12))
                c = (lerp(blat[0], sl_[0], g), lerp(blat[1], sl_[1], g))
                g2 = ease(pr(t, t_sl0 + 0.12, 0.13))
                return w_zasiegu(s_, nie_przy_barku(s_, (lerp(c[0], ucho[0], g2), lerp(c[1], ucho[1], g2))))
            return w_zasiegu(s_, nie_przy_barku(s_, ucho))
        siega = ease(pr(t, t_six - 0.05, 0.22))
        cel = (lerp(blat[0], GW_PODAJE[0] + 8, siega), lerp(blat[1], GW_PODAJE[1], siega))
        cof = ease(pr(t, t_daje + 0.05, 0.25))
        cel = (lerp(cel[0], GW_PODAJE[0] + 40, cof), lerp(cel[1], GW_PODAJE[1] + 6, cof))
        cel = (lerp(cel[0], GW_STUK[0] + 7, do_stuku), lerp(cel[1], GW_STUK[1], do_stuku) - podskok_pop)
        return w_zasiegu(s_, nie_przy_barku(s_, cel))

    lean_w = (-2 if not lewo else 0) + 3 * math.sin(t * 9) * (t_sl1 + 0.3 < t < t_co) - 4 * _plateau(t, t_19 + 0.4, 0.6, 0.15)
    sw = gw_warren(st, t, flip=-1 if lewo else 1, przod=w_przod, tyl=lambda s_: K.U.Uklad.dlon_z_kata(s_, 0, "tyl"), lean=lean_w)
    if sw is not None:
        if w_rozmowie:
            rzecz(st, t, "słuchawka", J.gw_sluchawka(), sw, 15, chwyt=(0.5, 0.5), rot=-70, z=0.1)
            hx, hy = sw["przod"]["dlon"]
            sp = [(GW_TELEFON_X - 30 + (hx - GW_TELEFON_X + 30) * i / 14 + 5 * math.sin(i * 2.2), lerp(GW_BLAT_Y - 24, hy + 18, i / 14) + 14 * math.sin(math.pi * i / 14))
                  for i in range(15)]
            st.line(sp, P_GW_BIURKO + 0.0025, width=3, color=(206, 194, 166))
            if t_sl1 + 0.25 < t < t_co:
                usta_otwarte(st, sw, 0.3 * abs(math.sin(t * 14)))
        if t >= t_daje:
            rzecz(st, t, "butelka", J.gw_butelka_otwarta() if t >= t_pop else J.butelka(True), sw, 50, chwyt=(0.5, 0.6),
                  rot=-14 * _bump(t, t_stuk, 0.2))
        brwi(st, sw, t, _plateau(t, t_19 + 0.45, 0.8, 0.12) + _plateau(t, t_so + 0.2, 0.7, 0.12))
        mrug(st, sw, t, 0.5)
        mrug(st, sw, t, t_so + 1.0)
        if t >= t_stuk:
            usmiech_krzywy(st, sw, ease(pr(t, t_stuk, 0.2)))

    # chłopiec W1: w progu, kiedy skrzydło się otwiera · podbiega do biurka · podaje butelkę przez blat · wyjmuje drugą
    # z sześciopaku · kapsel w górę i stuknięcie
    sb = None
    if t >= t_so:
        t_bieg = t_so + 0.28
        po_druga = ease(pr(t, t_daje + 0.1, 0.18))  # ręka do sześciopaku
        z_druga = ease(pr(t, t_daje + 0.3, 0.2))  # i z drugą butelką przed siebie

        def ch_przod(s_):
            if t < t_bieg + 0.4:
                return spocz_dloni(s_, 20)
            podaje = ease(pr(t, t_bieg + 0.4, 0.2))
            sp_ = spocz_dloni(s_, 20)
            cel = (lerp(sp_[0], GW_PODAJE[0] - 6, podaje), lerp(sp_[1], GW_PODAJE[1], podaje))
            szesc = s_["tyl"]["dlon"]
            cel = (lerp(cel[0], szesc[0] + 6, po_druga), lerp(cel[1], szesc[1] - 20, po_druga))
            przed = (GW_PODAJE[0] - 40, GW_PODAJE[1] + 10)
            cel = (lerp(cel[0], przed[0], z_druga), lerp(cel[1], przed[1], z_druga))
            cel = (lerp(cel[0], GW_STUK[0] - 7, do_stuku), lerp(cel[1], GW_STUK[1], do_stuku) - podskok_pop)
            return w_zasiegu(s_, nie_przy_barku(s_, cel))

        def ch_tyl(s_):
            return K.U.Uklad.dlon_z_kata(s_, 12, "tyl")

        if t < t_bieg:
            sb = K.lalka(st, t, "chłopiec", "wb_warren1", GW_DRZWI_X - 6, GW_CH_H, rzad=rzad(st, t, "próg gabinetu", P_GW_PROG), flip=1,
                         wejscie=False, przod=ch_przod, tyl=ch_tyl)
        else:
            x0_, y0_, h0_ = _na_lalki_h((KAM_GW_C[0], KAM_GW_C[1], KAM_GW_C[2] * (1 + 0.025 * (t_bieg - t_so) / 4)), GW_DRZWI_X - 6, STOPY,
                                        GW_CH_H, P_GW_PROG)
            f = ease_out(pr(t, t_bieg, 0.42))
            sb = K.lalka(st, t, "chłopiec", "wb_warren1", lerp(x0_, GW_CH_X, f), lerp(h0_, GW_CH_H, f), y=lerp(y0_, STOPY, min(1.0, f * 3)),
                         flip=1, wejscie=False, hop=7 * (f < 1), lean=-4 * (f < 1), przod=ch_przod, tyl=ch_tyl)
        if sb is not None:
            rzecz(st, t, "sześciopak", J.szesciopak(), sb, 56, chwyt=(0.5, 0.05), reka="tyl", z=-0.04)
            if t < t_daje:
                rzecz(st, t, "butelka", J.butelka(True), sb, 50, chwyt=(0.5, 0.6))
            elif t >= t_daje + 0.2:
                rzecz(st, t, "butelka chłopca", J.gw_butelka_otwarta() if t >= t_pop else J.butelka(True), sb, 50, chwyt=(0.5, 0.6),
                      rot=14 * _bump(t, t_stuk, 0.2))
            mrug(st, sb, t, t_so + 0.6)
            if t >= t_stuk:
                usmiech_krzywy(st, sb, ease(pr(t, t_stuk, 0.2)))

    # gag: kapsle strzelają w górę i spadają na blat; przy stuknięciu iskierka
    for szk, dx in ((sw, 70), (sb, -80)):
        if szk is None or t < t_pop:
            continue
        hx, hy = szk["przod"]["dlon"]
        a = (hx, hy - 50 * 0.6 - 2)
        lt = lot(t, t_pop, 0.55, a, (a[0] + dx, GW_BLAT_Y - 4), wys=110)
        if lt is not None:
            st.put(J.gw_kapsel(), lt[0], lt[1], P.lalki + 0.012, w=14, anchor=(0.5, 0.5), rot=900 * lt[2] * (1 if dx > 0 else -1), shadow=None)
        elif t > t_pop + 0.55 and t < t_pop + 0.55 + 10:
            st.put(J.gw_kapsel(), a[0] + dx, GW_BLAT_Y - 4, P_GW_BIURKO + 0.004, w=14, anchor=(0.5, 1.0), shadow=None)
        if t < t_pop + 0.16:
            st.put(Z0.prop("kulka"), a[0], a[1] - 4, P.lalki + 0.011, h=10 + 60 * pr(t, t_pop, 0.16), anchor=(0.5, 0.5),
                   alpha=0.7 * (1 - pr(t, t_pop, 0.16)), tint=(0.95, 0.93, 0.9), shadow=None)
    if t_stuk <= t < t_stuk + 0.32:
        f = pr(t, t_stuk, 0.32)
        cx, cy = GW_STUK[0], GW_STUK[1] - 24
        for i in range(8):
            an = math.radians(i * 45 + 10)
            r0, r1 = 8 + 22 * f, 20 + 34 * f
            st.line([(cx + r0 * math.cos(an), cy + r0 * math.sin(an)), (cx + r1 * math.cos(an), cy + r1 * math.sin(an))], P.lalki + 0.012,
                    width=5, color=(255, 252, 236), alpha=1 - f * f)
        st.put(J.glow(), cx, cy, P.lalki + 0.0115, w=150, anchor=(0.5, 0.5), mode="add", alpha=0.75 * (1 - f), tint=(1.0, 0.95, 0.75), shadow=None)
    koniec(st, w, t)


# ---------------------------------------------------------------- akt III: gabinet w Omaha, 1988 (cwierc)
CW_RZAD = tuple(1122 + 34 * i for i in range(5))  # pięć butelek w rzędzie na blacie, z prawej od skrzynki
CW_W_X = 186  # Warren w otwartych drzwiach (toast za chłopcem, który wyszedł na korytarz)
CW_W_H = 290
CW_SKALA_X = 286  # podziałka wisi przy opasce drzwi


def cw_tasma(t):
    """Taśma z cola88 pełznie dalej: czoło sunie po blacie (długość rośnie, kąt maleje, czoło zostaje na blacie)."""
    dl = 200 + 6 * t
    return dl, math.degrees(math.asin(min(1.0, 128.6 / dl)))


def cw_skok(t, i, t0):
    """Butelka i (od prawej w skrzynce) wyskakuje ze skrzynki w t0 i staje w rzędzie: (x, y spodu, obrót, f) albo None."""
    sk = GW_SKRZ_W / 260
    j = 5 - i  # wylatują od prawej
    a = (GW_SKRZ_X[1] - GW_SKRZ_W / 2 + (45 + 38 * j) * sk, GW_BLAT_Y + 2 - 170 * sk + 60 * sk)
    b = (CW_RZAD[i], GW_BLAT_Y + 2)
    lt = lot(t, t0, 0.3, a, b, wys=80)
    if lt is None:
        return None
    return lt[0], lt[1], 360 * lt[2], lt[2]


def s_cwierc(st, w, t, T):
    """Ciąg (gabinet 1988): od 1. klatki taśma tickera pełznie po blacie, zbliżenie na Warrena, który pije colę z butelki;
    chłopiec wybiega w lewo, do drzwi, i znika z kadru · »five Cokes« CIĘCIE (blat): ze skrzynki wyskakuje pięć butelek i staje rzędem obok niej ·
    »called himself« CIĘCIE (drzwi): Warren stoi w otwartych drzwiach i unosi butelkę jak do toastu za chłopcem
    · »one-quarter« jego sylwetka napełnia się od stóp do ćwierci ciemną colą z bąbelkami, obok zjeżdża na nitce
    podziałka jak na termometrze, „¼” zakreśla się na czerwono · po kwestii GAG: z ucha ulatuje mu bąbelek i pęka."""
    k = "cwierc"
    t_fi, t_ca, t_on = sl(k, "five"), sl(k, "called"), sl(k, "one")
    t_gag = po_kw(k, 0.08)
    kam_c = lambda t_: (lerp(215, 196, ease(pr(t_, t_gag - 0.2, 0.35))), lerp(520, 446, ease(pr(t_, t_gag - 0.2, 0.35))),  # noqa: E731
                        lerp(1.75, 2.4, ease(pr(t_, t_gag - 0.2, 0.35))))
    plany(st, t, k, (None, lambda t_: lerp(620, 666, pr(t_, 0.0, t_fi)), lambda t_: lerp(462, 452, pr(t_, 0.0, t_fi)),
                     lambda t_: lerp(2.05, 2.3, pr(t_, 0.0, t_fi))),  # najazd od 1. klatki
          (t_fi, lambda t_: lerp(1080, 1120, pr(t_, t_fi, t_ca - t_fi)), 505, 2.2),
          (t_ca, lambda t_: kam_c(t_)[0], lambda t_: kam_c(t_)[1], lambda t_: kam_c(t_)[2]))
    przy_drzwiach = t >= t_ca
    gw_sc(st, t, w, drzwi_k=1.0)
    gw_ticker(st, t, int(t * 6) / 12)
    gw_tasma(st, t, *cw_tasma(t))
    gw_meble(st, t)
    for xk in (GW_STUK[0] - 87, GW_STUK[0] + 77):  # kapsle zerwane przy stuknięciu (cola88) leżą na blacie
        st.put(J.gw_kapsel(), xk, GW_BLAT_Y - 4, P_GW_BIURKO + 0.004, w=14, anchor=(0.5, 1.0), shadow=None)
    t_sk = [t_fi + 0.04 + 0.14 * n for n in range(5)]  # kolejne butelki wylatują co 0,14 s
    wyszlo = sum(1 for t0 in t_sk if t >= t0)
    gw_skrzynka(st, t + 10.0, -10.0, n=6 - wyszlo)  # skrzynka stoi na blacie od początku (wjechała w cola88)
    for n, t0 in enumerate(t_sk):
        i = 4 - n  # pierwsza ląduje najdalej z prawej
        sk = cw_skok(t, i, t0)
        if sk is not None:
            st.put(J.butelka(True), sk[0], sk[1], P_GW_BIURKO + 0.003, h=52, anchor=(0.5, 1.0), rot=sk[2], shadow=None)
        elif t > t0:
            drg = math.exp(-9 * (t - t0 - 0.3)) * math.sin((t - t0 - 0.3) * 40)
            st.put(J.butelka(True), CW_RZAD[i], GW_BLAT_Y + 2, P_GW_BIURKO + 0.003, h=52, anchor=(0.5, 1.0), rot=5 * drg,
                   shadow=(2, 3, 3, 0.3))

    if not przy_drzwiach:
        # zbliżenie: Warren w fotelu, zwrócony w lewo (jak przy stuknięciu), pije od 1. klatki, na »five« odstawia butelkę
        pije = 1 - ease(pr(t, t_fi - 0.35, 0.3))

        def w_przod(s_):
            usta = s_["punkt"](200, 172)
            blat = (s_["x"] - 60, GW_BLAT_Y - 24)
            return w_zasiegu(s_, nie_przy_barku(s_, (lerp(blat[0], usta[0] - 4, pije), lerp(blat[1], usta[1] + 6, pije))))
        sw = gw_warren(st, t, flip=-1, przod=w_przod, tyl=lambda s_: K.U.Uklad.dlon_z_kata(s_, 0, "tyl"), lean=-3 * pije)
        rzecz(st, t, "butelka", J.gw_butelka_otwarta(), sw, 50, chwyt=(0.5, 0.6), rot=-105 * pije)
        mrug(st, sw, t, 0.6)
        # chłopiec (stał przed biurkiem przy stuknięciu) od 1. klatki wybiega w lewo, do drzwi — wychodzi z kadru
        xb = GW_CH_X - 640 * pr(t, 0.0, 0.9)
        if xb > 60:
            sb = K.lalka(st, t, "chłopiec", "wb_warren1", xb, GW_CH_H, flip=-1, wejscie=False, hop=8, lean=-5,
                         przod=lambda s_: spocz_dloni(s_, 25 * math.sin(t * 14)), tyl=lambda s_: K.U.Uklad.dlon_z_kata(s_, 12, "tyl"))
            rzecz(st, t, "sześciopak", J.szesciopak(), sb, 56, chwyt=(0.5, 0.05), reka="tyl", z=-0.04)
            rzecz(st, t, "butelka chłopca", J.gw_butelka_otwarta(), sb, 50, chwyt=(0.5, 0.6))
    else:
        # w drzwiach: toast w stronę korytarza · sylwetka napełnia się colą do ćwierci · bąbelek z ucha
        t_toast = t_ca + 0.05
        unosi = ease(pr(t, t_toast, 0.3))
        stuk = 3 * _bump(t, t_toast + 0.38, 0.1)

        def w_przod(s_):
            sp_ = spocz_dloni(s_, 10)
            gora = (s_["x"] - 78, s_["yy"] - 0.9 * CW_W_H - stuk)
            return w_zasiegu(s_, nie_przy_barku(s_, (lerp(sp_[0], gora[0], unosi), lerp(sp_[1], gora[1], unosi))))
        sw = K.lalka(st, t, "Warren", "wb_warren4", CW_W_X, CW_W_H, flip=-1, wejscie=False, przod=w_przod,
                     tyl=lambda s_: K.U.Uklad.dlon_z_kata(s_, 4, "tyl"), lean=-2 * unosi)
        rzecz(st, t, "butelka", J.gw_butelka_otwarta(), sw, 50, chwyt=(0.5, 0.6), rot=-12 * unosi)
        if sw is not None:
            f = J.figura("wb_warren4")
            nap = ease(pr(t, t_on, 0.6))
            q = int(round(25 * nap))
            if q > 0:
                faza = int(t * 9) % 6 if q == 25 else 0  # po napełnieniu poziom faluje
                st.put(J.gw_cola_sylwetka("wb_warren4", q, faza), sw["x"], sw["yy"], sw["p"], h=f.ch * sw["sc"], anchor=(0.5, f.stopa / f.ch),
                       rot=sw["rot"], sx=sw["flip"], z=0.01, shadow=None)
                poziom = f.stopa - q / 100.0 * f.wys
                for j, (u, v) in enumerate(J.gw_cola_babelki_pkt("wb_warren4")):
                    vv = v - ((t * 60 + j * 23) % 80)  # bąbelki wznoszą się i rodzą od nowa przy dnie
                    vv = vv if vv > poziom + 6 else vv + 80
                    if vv <= poziom + 6 or vv > f.stopa - 4:
                        continue
                    bx, by = sw["korpus"](u, vv)
                    st.put(J.gw_babel(), bx, by, sw["p"], h=(6 + 3 * (j % 3)) * sw["sc"] * 2, anchor=(0.5, 0.5), shadow=None, z=0.012)
            # podziałka zjeżdża na nitce przy opasce drzwi; „¼” zakreśla się, kiedy cola dojdzie do kreski
            zj = back(pr(t, t_on - 0.12, 0.3), 1.4)
            if zj > 0:
                yb = STOPY - (1 - zj) * 330
                st.put(J.gw_podzialka(), CW_SKALA_X, yb, P.lalki + 0.004, h=CW_W_H + 6, anchor=(0.5, 1.0), shadow=(2, 3, 3, 0.3))
                st.line([(CW_SKALA_X, yb - CW_W_H - 6 + 2), (CW_SKALA_X, -400)], P.lalki + 0.004, width=1.5, color=(70, 66, 60))
                if nap >= 1:
                    sk_ = (CW_W_H + 6) / 300
                    yq = yb - 6 * sk_ - 2 * sk_ * (300 - 20) / 8
                    st.put(J.gw_obwodka(), CW_SKALA_X + 14 * sk_, yq, P.lalki + 0.0045,
                           h=30 * back(pr(t, t_on + 0.6, 0.2), 1.6), anchor=(0.5, 0.5), shadow=None)
            brwi(st, sw, t, _plateau(t, t_on + 0.1, 0.9, 0.12) + _plateau(t, t_gag + 0.5, 0.6, 0.1))
            mrug(st, sw, t, t_ca + 1.1)
            usmiech_krzywy(st, sw, ease(pr(t, t_toast + 0.3, 0.2)) * (1 - ease(pr(t, t_gag + 0.45, 0.1))))
            # gag: bąbelek wylatuje z ucha, rośnie, wznosi się i pęka nad głową
            ux, uy = sw["punkt"](132, 140)
            fb = pr(t, t_gag, 0.5)
            if 0 < fb < 1:
                st.put(J.gw_babel(), ux - 6 * fb + 3 * math.sin(t * 20), uy - 70 * fb, sw["p"] + 0.004, h=10 + 26 * back(fb, 1.3),
                       anchor=(0.5, 0.5), shadow=None)
            fp = pr(t, t_gag + 0.5, 0.22)
            if 0 < fp < 1:
                cx, cy = ux - 6, uy - 70
                for i in range(8):
                    an = math.radians(i * 45)
                    r0, r1 = 6 + 18 * fp, 14 + 26 * fp
                    st.line([(cx + r0 * math.cos(an), cy + r0 * math.sin(an)), (cx + r1 * math.cos(an), cy + r1 * math.sin(an))],
                            sw["p"] + 0.004, width=3.5, color=(120, 62, 36), alpha=1 - fp)
                for i in range(5):  # kropelki coli rozpryskują się
                    an = math.radians(30 + i * 72)
                    st.put(Z0.prop("kulka"), cx + (10 + 30 * fp) * math.cos(an), cy + (10 + 30 * fp) * math.sin(an) + 30 * fp * fp,
                           sw["p"] + 0.004, h=7, anchor=(0.5, 0.5), tint=(0.45, 0.22, 0.13), alpha=1 - fp, shadow=None)
    koniec(st, w, t)


# ---------------------------------------------------------------- akt III: sklep naprzeciwko, 1989 (naprzeciwko)
from scena import P_UM_PROG, P_UM_SKRZ, um_sc  # noqa: E402
from ujecia_a import _na_lalki, brwi_gniew  # noqa: E402

UM_B_X = 520  # wózek pani B staje przed salonem, tuż przy drzwiach (wózek przodem w prawo)
UM_B2_X = 1060  # wózek pani B przed nowym sklepem po drugiej stronie ulicy
UM_WNUK_H = 255  # wnukowie w progu (plan za fasadą)
UM_WNUKI = (("wnuk 1", "wb_wnuk89a", 318), ("wnuk 2", "wb_wnuk89b", 384))
KAM_UM_C = (440, 500, 2.1)
UM_SWIATLO = (1.05, 0.99, 0.9)  # złota godzina: cieplej niż dzień


def um_krawedz_skrz(k):
    """x wolnej krawędzi skrzydła drzwi salonu (plan skrzydła) przy otwarciu k 0..1 (zawias z prawej)."""
    d0, _, d1, _ = J.UM_DRZWI_L
    return d1 - (d1 - d0) * max(0.08, 1 - 0.92 * ease(clamp(k)))


def s_naprzeciwko(st, w, t, T):
    """AKCJA · pani B · Skok (gabinet 1988 → ulica 1989, złota godzina): od 1. klatki auta jeżdżą ulicą w głąb, szyld
    „SINCE 1937” kołysze się nad drzwiami salonu; kamera płynie w prawo; z lewej wjeżdża wózek pani B (łącznik), zawieszka
    „Omaha, 1989” · »ninety-five« pani B na wózku przed salonem, podpis „Mrs. B, 95” · »fell out« CIĘCIE (bliżej):
    drzwi salonu się otwierają, w progu dwaj wnukowie w garniturach wymachują rękami i krzyczą; ona zadziera nos ·
    »quit« CIĘCIE (blisko): sięga ręką za siebie i pcha skrzydło — drzwi trzaskają, szyld bije o łańcuszki, wnukowie
    zostają za szybą · »rival store« CIĘCIE (szeroko na drugą stronę ulicy): pani B przejeżdża przez zebrę, nad attyką
    pustego sklepu wyrasta szyld „MRS. B'S”, kartka „FOR RENT” znika, witryny się zapalają; pani B staje przed nowym
    sklepem i obraca się przodem do salonu."""
    k = "naprzeciwko"
    t_95, t_fe, t_qu, t_ri = sl(k, "ninety"), sl(k, "fell"), sl(k, "quit"), sl(k, "rival")
    t_pcha = t_qu + 0.3  # dłoń na krawędzi skrzydła
    t_trzask = t_pcha + 0.16
    t_odj = t_ri + 0.15  # pani B rusza przez ulicę
    t_staje = t_ri + 1.55
    t_obrot = t_staje + 0.3

    def kam_c_x(t_):
        return KAM_UM_C[0] + 6 * _bump(t_, t_trzask + 0.04, 0.14) * math.sin(t_ * 90)
    plany(st, t, k, (None, lambda t_: lerp(430, 560, pr(t_, 0.0, t_fe)), 400, 1.12), (t_fe, 430, 455, 1.6), (t_qu, kam_c_x, KAM_UM_C[1], KAM_UM_C[2]),
          (t_ri, lambda t_: lerp(1000, 1060, pr(t_, t_ri, T - t_ri)), 390, 1.22))
    otw = ease(pr(t, t_fe - 0.05, 0.3)) * 0.75 if t < t_pcha else None
    if otw is None:
        otw = 0.75 * (1 - ease_out(pr(t, t_pcha, t_trzask - t_pcha)))
    szyld = clamp((t - t_ri - 0.1) / 0.7)
    szyld = 0 if szyld <= 0 else min(1.06, back(szyld, 1.4))
    um_sc(st, t, w, drzwi_k=otw, szyld_k=szyld, swiatlo=pr(t, t_ri + 0.7, 0.5), kartka=1 - pr(t, t_ri + 0.6, 0.3),
          uderzenie_t=t_trzask)
    podpis(w, t, "Omaha, 1989", 960, 110, 0.15, 2.0)
    podpis(w, t, "Mrs. B, 95", 480, 370, t_95 + 0.05, 1.4)

    # wnukowie: od »fell out« w progu za otwartym skrzydłem; wymachują rękami i krzyczą; trzask — odskakują, zostają za szybą
    if t_fe - 0.05 <= t < t_ri:
        odsk = _bump(t, t_trzask + 0.08, 0.2)
        krzyk = 1 - pr(t, t_trzask, 0.1)
        for i, (nm, key, x) in enumerate(UM_WNUKI):
            fz = t * 9 + 1.7 * i

            def wp(s_, fz=fz):
                return K.U.Uklad.dlon_z_kata(s_, lerp(30, 150 + 18 * math.sin(fz), krzyk), "przod")

            def wt(s_, fz=fz):
                return K.U.Uklad.dlon_z_kata(s_, lerp(14, 120 + 22 * math.sin(fz + 1.4), krzyk), "tyl")
            s = K.lalka(st, t, nm, key, x, UM_WNUK_H, rzad=rzad(st, t, "próg salonu", P_UM_PROG - 0.0004 * i), flip=1, wejscie=False,
                        przod=wp, tyl=wt, lean=-6 * odsk + 3 * math.sin(fz * 0.5) * krzyk, hop=4 * abs(math.sin(fz * 0.5)) * krzyk)
            brwi_gniew(st, s, krzyk)
            usta_otwarte(st, s, (0.4 + 0.4 * abs(math.sin(fz))) * krzyk)
            if not krzyk:
                brwi(st, s, t, 1.0)

    # pani B na wózku: wjeżdża z lewej, staje przy drzwiach; »quit« pcha skrzydło ręką za siebie; »rival store« jedzie przez
    # zebrę na drugą stronę i obraca się przodem do salonu
    if t < t_odj:
        xb = lerp(-300, UM_B_X, ease_out(pr(t, 0.0, 2.1)))
    else:
        xb = lerp(UM_B_X, UM_B2_X, ease(pr(t, t_odj, t_staje - t_odj)))
    droga = xb + 300 if t < t_odj else UM_B_X + 300 + (xb - UM_B_X)
    jedzie = (t < 2.1) or (t_odj <= t < t_staje)
    flip = 1 if t < t_obrot else -1
    sieg = _plateau(t, t_pcha - 0.22, t_trzask - t_pcha + 0.3, 0.12)

    def pb_tyl(s_):
        if sieg <= 0:
            return None
        kk = (KAM_UM_C[0], KAM_UM_C[1], KAM_UM_C[2] * (1 + 0.025 * min(1.0, (t - t_qu) / 4.0)))
        ex = um_krawedz_skrz(otw)
        cel = _na_lalki(kk, ex, J.UM_DRZWI_L[3] - 170, P_UM_SKRZ)
        sp = K.U.Uklad.dlon_z_kata(s_, 10, "tyl")
        return w_zasiegu(s_, (lerp(sp[0], cel[0], sieg), lerp(sp[1], cel[1], sieg)), "tyl")
    sb, _ = pani_b_na_wozku(st, t, xb, STOPY, FM_WOZ_W, FM_B_H, P.lalki, flip=flip, droga=droga,
                            lean=(5 if jedzie else 0) - 5 * _plateau(t, t_fe + 0.3, t_qu - t_fe - 0.3, 0.2),
                            tyl=(pb_tyl if sieg > 0 else None))
    if t_fe + 0.3 < t < t_qu + 0.2:
        brwi_gniew(st, sb, 0.6)
    if t_trzask <= t < t_trzask + 0.28:  # trzask: kreski wokół ościeżnicy
        k_ = pr(t, t_trzask, 0.28)
        d0, e0, d1, e1 = J.UM_DRZWI_L
        for i in range(6):
            a = math.radians(-70 + 28 * i)
            cx, cy = d0 - 10, (e0 + e1) / 2 - 40
            r0, r1 = 30 + 40 * k_, 60 + 60 * k_
            st.line([(cx + r0 * math.cos(a + math.pi), cy + r0 * math.sin(a + math.pi) * 1.6),
                     (cx + r1 * math.cos(a + math.pi), cy + r1 * math.sin(a + math.pi) * 1.6)], P_UM_SKRZ + 0.004, 5, (60, 40, 36), 1 - k_, z=0)
    koniec(st, w, t, extra=UM_SWIATLO)


# ---------------------------------------------------------------- akt III: kupił i ten, 1992 (kupil_tez)
KT_W_X = (500, 890)  # Warren przechodzi przez zebrę z lewej i staje przed nosem wózka
KT_NAJAZD = 60  # o ile pani B podjeżdża wózkiem (przednie koło na palcach Warrena)
RAMPA_Y = 676  # górna krawędź rampy (scena.RAMPA)


def s_kupil_tez(st, w, t, T):
    """ZWROT · pani B, Warren · Ciąg (ta sama ulica): od 1. klatki auta jeżdżą, szyld „MRS. B'S” kołysze się nad attyką,
    witryny świecą; pani B czeka na wózku przed nowym sklepem przodem do salonu · »bought« CIĘCIE: z lewej przez zebrę
    idzie Warren z otwartą książeczką czekową, zawieszka „1992”; staje przed nosem wózka, wyrywa czek · »too« podaje go
    pani B; ona bierze, ogląda, krzywo się uśmiecha · po kwestii GAG (szarpnięcie kamery): pani B rusza wózkiem —
    przednie koło wjeżdża Warrenowi na palce (wózek podskakuje), „AW!”; cofa się, a Warren skacze na jednej nodze,
    trzymając się za kolano; ona macha czekiem."""
    k = "kupil_tez"
    t_bo, t_on, t_to, t_kw = sl(k, "bought"), sl(k, "one"), sl(k, "too"), po_kw(k)
    t_staje = t_on + 0.1
    t_wyrywa = t_staje + 0.12
    t_bierze = t_to + 0.25
    t_rusza = t_kw + 0.05
    t_naj = t_rusza + 0.22  # przednie koło na palcach
    t_cofa = t_naj + 0.3
    xw = lerp(KT_W_X[0], KT_W_X[1], ease_out(pr(t, t_bo, t_staje - t_bo)))

    def kam_c_x(t_):
        return 930 + 14 * _bump(t_, t_naj + 0.03, 0.16) * math.sin(t_ * 80)
    plany(st, t, k, (None, lambda t_: lerp(1160, 1080, pr(t_, 0.0, t_bo)), 420, 1.3),
          (t_bo, lambda t_: lerp(KT_W_X[0], KT_W_X[1], ease_out(pr(t_, t_bo, t_staje - t_bo))) + 120, 470, 1.7),
          (t_naj, kam_c_x, lambda t_: 545 - 10 * _bump(t_, t_naj + 0.03, 0.16), 2.0))
    um_sc(st, t, w, drzwi_k=0.0, szyld_k=1.0, swiatlo=1.0, kartka=0.0)
    podpis(w, t, "1992", 640, 250, t_bo + 0.05, 1.6)

    # pani B: czeka przodem do salonu; bierze czek; rusza — koło na palcach (wózek podskakuje) — cofa się
    jazda = KT_NAJAZD * ease(pr(t, t_rusza, t_naj - t_rusza)) * (1 - ease(pr(t, t_cofa, 0.35)))
    xb = UM_B2_X - jazda
    podsk = 12 * _bump(t, t_naj, 0.12)
    ma_czek = t >= t_bierze
    macha = _plateau(t, t_cofa + 0.1, 3.0, 0.15)

    def pb_przod(s_):
        bierze = _plateau(t, t_to + 0.05, t_bierze - t_to + 0.2, 0.15)
        x0, y0 = s_["punkt"](230, 260)
        if macha > 0:
            return w_zasiegu(s_, (x0 - 20 + 8 * math.sin(t * 16), y0 - 70 * macha))
        if bierze > 0:
            return w_zasiegu(s_, (lerp(x0, xw + 70, bierze), lerp(y0, STOPY - 196, bierze)))
        return None
    sb, kier = pani_b_na_wozku(st, t, xb, STOPY - podsk, FM_WOZ_W, FM_B_H, P.lalki, flip=-1, droga=-jazda,
                               lean=-4 * _bump(t, t_naj, 0.2) + 3 * macha,
                               przod=lambda s_: pb_przod(s_) or w_zasiegu(s_, J_kier(xb, STOPY - podsk)))
    if ma_czek:
        rzecz(st, t, "czek", J.czek_b(), sb, 26, chwyt=(0.15, 0.5), rot=-10 + 12 * math.sin(t * 16) * macha, napis=True)
    if t_bierze + 0.2 < t:
        usmiech_krzywy(st, sb, 1.0)

    # Warren: od »bought« idzie przez zebrę z książeczką; wyrywa czek i podaje; po najeździe skacze na jednej nodze
    if t >= t_bo:
        idzie = t < t_staje
        boli = t >= t_naj
        skok = abs(math.sin((t - t_naj) * 11)) if boli else 0.0
        poda = _plateau(t, t_to - 0.05, t_bierze - t_to + 0.12, 0.14)

        def w_przod(s_):
            if boli:
                return w_zasiegu(s_, s_["punkt"](200, 470))  # trzyma się za kolano
            c = spocz_dloni(s_, 10)
            wy = _plateau(t, t_wyrywa, 0.25, 0.08)
            c = (c[0] + 18 * wy, c[1] - 40 - 10 * wy)
            return w_zasiegu(s_, (lerp(c[0], xw + 70, poda), lerp(c[1], STOPY - 196, poda)))

        def w_tyl(s_):
            return w_zasiegu(s_, (s_["x"] + 30, STOPY - 160), "tyl")
        sw = K.lalka(st, t, "Warren", "wb_warren4", xw - 18 * ease_out(pr(t, t_naj, 0.15)), 300, flip=1, wejscie=False,
                     hop=(7 * idzie) + ((16 + 22 * (1 - pr(t, t_naj, 0.3))) * skok if boli else 0), lean=(-3 if idzie else 0) + (10 + 6 * math.sin((t - t_naj) * 11) if boli else 0),
                     przod=w_przod, tyl=w_tyl)
        rzecz(st, t, "książeczka czekowa", J.ksiazeczka_czekowa(), sw, 34, chwyt=(0.3, 0.6), reka="tyl", rot=-8, napis=True)
        if t_wyrywa <= t < t_bierze and not boli:
            rzecz(st, t, "czek (Warren)", J.czek_b(), sw, 26, chwyt=(0.15, 0.5), rot=-6, napis=True)
        if boli:
            oczy_drzemka(st, sw)
            usta_otwarte(st, sw, 0.7)
            podpis(w, t, "AW!", xw - 110, 400, t_naj, 1.4)
        if t_naj <= t < t_naj + 0.3:  # najazd: kreski uderzenia nad przednim kołem (stopa za rampą)
            k_ = pr(t, t_naj, 0.3)
            kx = fm_wozek_pkt(*J.FM_WOZ_KOLA[1][:2], xb, STOPY, FM_WOZ_W, -1)[0] - 20
            for i in range(5):
                a_ = math.radians(-160 + 35 * i)
                r0, r1 = 26 + 30 * k_, 50 + 50 * k_
                st.line([(kx + r0 * math.cos(a_), RAMPA_Y - 6 + r0 * math.sin(a_)), (kx + r1 * math.cos(a_), RAMPA_Y - 6 + r1 * math.sin(a_))],
                        P.lalki + 0.002, 5, (60, 40, 36), 1 - k_, z=0)
    koniec(st, w, t, extra=UM_SWIATLO)


def J_kier(cx, y):
    """Rączka kierownicy wózka pani B przodem w lewo (cx — środek wózka, y — podłoga pod kołami)."""
    return fm_wozek_pkt(*J.FM_WOZ_KIER, cx, y, FM_WOZ_W, -1)


# ---------------------------------------------------------------- akt IV: drzwi GEICO latem 1996 (geico96)
# Te same drzwi co w akcie II (scena.geico_sc, pora "lato"): skrzydło otwarte na oścież, nad portalem dwie flagi na drzewcach.
# Zwinięty czerwony dywan leży od 1. klatki na rampie pod progiem; woźny wychodzi z holu w otwór drzwi (rząd holu, jak
# w „wozny”), trąca rolkę miotłą, a ta toczy się sama do stóp Warrena i zostawia za sobą dywan. Dywan i rolka leżą na
# rampie (przód sceny), bo ziemi przed fasadą rampa nie odsłania.
from scena import GEICO_X0, P_GEICO, P_GEICO_IN, geico_otwor, geico_sc  # noqa: E402,F401
from ujecia_a import _plan_na_plan, _skala  # noqa: E402,F401

LATO = (1.04, 1.0, 0.93)  # ciepłe światło letniego przedpołudnia
G96_FLAGI = ((640, 0), (884, 1))  # drzewce na gzymsie portalu: (x, wariant flagi); flagi łopoczą w prawo
G96_GZYMS = 222  # górna krawędź obramienia portalu (tu stoją drzewca)
G96_DRZEWCE_H = 150
G96_FLAGA_H = 64  # wysokość płachty flagi
KAM96_B = (690, 410, 1.4)  # »GEICO«: szyld i drzwi, z lewej wchodzi Warren
KAM96_C = (650, 470, 1.3)  # »that«: Warren przed progiem, woźny w drzwiach, dywan na rampie (rampa wyraźnie w kadrze)
G96_W_X = 590  # tu staje Warren (zwrócony w prawo, pod lewym skrajem szyldu; latarnia za plecami, nie za głową)
G96_WOZNY_X = 800  # woźny w otworze drzwi (rząd holu, zwrócony w lewo), cały w otworze
G96_WOZNY_ZA = 1060  # do wyjścia woźny czeka w holu za ścianą (niewidoczny)
G96_ROLKA = (712, 76, 30, 440)  # rolka: x startu (środek), średnica zwinięta, średnica na końcu, x końca (za Warrenem)
G96_DYWAN_Y = RAMPA_Y + 2  # górny brzeg dywanu na rampie
G96_DYWAN_H = 30
G96_MIOTLA_H = 240


def flagi96(st, t):
    """Dwie flagi na drzewcach na gzymsie portalu GEICO; płachty łopoczą (fazy falowania co ok. 0,11 s)."""
    for i, (x, v) in enumerate(G96_FLAGI):
        st.put(J.drzewce(), x, G96_GZYMS, P_GEICO + 0.001, h=G96_DRZEWCE_H, anchor=(0.5, 1.0), shadow=(2, 3, 4, 0.3))
        faza = int(t * 9 + 3 * i) % J.FLAGA_FAZY
        hf = G96_FLAGA_H * (J.FLAGA[1] + 28) / J.FLAGA[1]  # wycinek ma zapas 14 px na falę u góry i u dołu
        st.put(J.flaga_wb(v, faza), x + 4, G96_GZYMS - G96_DRZEWCE_H + 10, P_GEICO + 0.0015, h=hf, anchor=(0.0, 14 / (J.FLAGA[1] + 28)),
               shadow=(3, 4, 5, 0.3))


def rolka96(t, t_trac):
    """Rolka dywanu: (x środka, średnica, obrót) — leży pod progiem, po trąceniu miotłą toczy się w lewo, mija stopy
    Warrena i zwalnia za nim: Warren stoi na czerwonym dywanie; im dalej, tym rolka cieńsza (dywan się rozwija)."""
    x0, d0, d1, x_kon = G96_ROLKA
    f = ease_out(pr(t, t_trac, 0.95))
    x = lerp(x0, x_kon, f)
    d = d1 + (d0 - d1) * math.sqrt(max(0.0, 1 - f))
    return x, d, (x0 - x) / (math.pi * (d0 + d) / 2) * 360


def s_geico96(st, w, t, T):
    """AKT IV · drzwi wracają. Skok (data „1996”, przemiana dojrzały → starszy pan): od 1. klatki flagi łopoczą nad wejściem,
    kamera jedzie wzdłuż ulicy ku fasadzie · »1996« te same drzwi co w 1951, w słońcu, otwarte na oścież; zawieszka
    „Washington, 1996”; pod progiem leży zwinięty czerwony dywan · »GEICO« CIĘCIE: siwy Warren wchodzi z lewej pod szyld
    i staje przed drzwiami; z holu w otwór drzwi wychodzi siwy woźny z miotłą · »that Saturday« CIĘCIE: woźny trąca rolkę
    miotłą, rolka toczy się do stóp Warrena i rozwija przed nim czerwony dywan · GAG po kwestii: woźny staje na baczność
    i salutuje — miotła pionowo przy boku jak karabin, dłoń przy daszku czapki; Warren kiwa mu głową."""
    t_19, t_ge, t_th = (sl("geico96", s_) for s_ in ("1996", "geico", "that"))
    t_g = po_kw("geico96", 0.1)
    t_trac = t_th + 0.12  # miotła trąca rolkę
    jazda = lambda t_: 1 - (1 - min(1.0, t_ / 4.0)) ** 2  # od 1. klatki kamera rusza wzdłuż ulicy ku fasadzie i hamuje do »GEICO«  # noqa: E731
    plany(st, t, "geico96", (None, lambda t_: 520 + 220 * jazda(t_), lambda t_: 350 + 25 * jazda(t_), 1.0), ("geico", *KAM96_B),
          ("that", *KAM96_C))
    geico_sc(st, t, w, drzwi_k=1.0, pora="lato")
    flagi96(st, t)
    podpis(w, t, "Washington, 1996", 220, 250, t_19, t_ge - t_19 + 0.4)  # nad dachami w głębi ulicy: flagi i słońce odsłonięte
    u = K.uk(st, t)
    # dywan: rolka pod progiem, po trąceniu toczy się w lewo; za nią pas dywanu od progu
    rx, rd, rrot = rolka96(t, t_trac)
    x_prog = G96_WOZNY_X + 20  # koniec dywanu leży pod progiem, pod stopami woźnego
    if rx < x_prog - 4:
        u.put("dywan", J.dywan_pas(), rx, G96_DYWAN_Y, P.rampa + 0.0004, "rzecz", h=G96_DYWAN_H, anchor=(0.0, 0.0),
              sx=(x_prog - rx) / (600 * G96_DYWAN_H / 26), shadow=(0, 2, 3, 0.3))
    u.put("rolka dywanu", J.dywan_rolka(), rx, G96_DYWAN_Y + G96_DYWAN_H - 2 - rd / 2, P.rampa + 0.0006, "rzecz", h=rd,
          anchor=(0.5, 0.5), rot=rrot, shadow=(2, 3, 4, 0.35))  # obrót wokół środka: rolka toczy się po dywanie
    # Warren W5: od »GEICO« wchodzi z lewej (zza kadru poprzedniego planu) i staje przed drzwiami
    if t >= t_ge:
        idzie = pr(t, t_ge, 1.35)
        x = lerp(150, G96_W_X, 1 - (1 - idzie) ** 1.4)  # start poza kadrem jadącej kamery
        kiwa = _bump(t, t_g + 0.45, 0.2)
        mach = 14 * math.sin(t * 9) * (idzie < 1)
        sw = K.lalka(st, t, "Warren", "wb_warren5", x, 290, flip=1, wejscie=False, hop=7 * (idzie < 1), lean=7 * kiwa,
                     przod=10 + mach, tyl=6 - mach)
        if t >= t_g + 0.3:
            usmiech_krzywy(st, sw, ease(pr(t, t_g + 0.3, 0.2)))
    # woźny: do »that« czeka w holu za ścianą, przy końcu »GEICO« wychodzi w otwór drzwi
    wx = lerp(G96_WOZNY_ZA, G96_WOZNY_X, ease(pr(t, t_th - 0.85, 0.7)))
    salut = ease(pr(t, t_g, 0.18))
    rz = rzad(st, t, "hol GEICO", P_GEICO_IN)
    # kontakt miotły z rolką (wierzch rolki od strony woźnego) — punkt na ekranie przeniesiony na rząd holu
    ox, oy = _plan_na_plan(st.cam, rx + rd * 0.35, G96_DYWAN_Y + G96_DYWAN_H - 2 - rd * 0.8, P.rampa + 0.0006, P_GEICO_IN)
    trac = _bump(t, t_trac, 0.12)
    miotla_na_rolce = t_th - 0.15 <= t < t_trac + 0.12 and salut <= 0  # witki na rolce: przyłożenie i trącenie

    def przod(s_):
        if salut > 0:  # baczność: dłoń z miotłą przy boku, na wysokości bioder
            return w_zasiegu(s_, (s_["x"] - 20, s_["yy"] - 120))
        if not miotla_na_rolce:
            return 10
        return w_zasiegu(s_, (ox + 70 + 16 * (1 - trac), oy - 80))  # dłoń nad rolką, przy trąceniu pchnięcie w lewo

    def tyl(s_):
        if salut > 0:  # salut: dłoń przy daszku czapki
            return w_zasiegu(s_, s_["punkt"](lerp(150, 182, salut), lerp(160, 104, salut)), reka="tyl")
        return 8
    g = K.lalka(st, t, "woźny", "wb_wozny96", wx, 300, rzad=rz, flip=-1, wejscie=False, hop=6 * (0 < pr(t, t_th - 0.85, 0.7) < 1),
                lean=-5 * trac + 2 * salut, przod=przod, tyl=tyl)
    if g:
        hx, hy = g["przod"]["dlon"]
        if not miotla_na_rolce:  # miotła pionowo (niesiona, po trąceniu opuszczona, w salucie przy nodze jak karabin)
            rzecz(st, t, "miotła", J.miotla(), g, G96_MIOTLA_H, chwyt=(0.5, 0.42))
        else:  # miotła skośnie: witki na wierzchu rolki, póki rolka jest blisko
            dx, dy = ox - hx, oy - hy
            dl = max(40.0, math.hypot(dx, dy))
            kat = math.degrees(math.atan2(-dx, dy))  # od pionu, witki w lewo
            rzecz(st, t, "miotła", J.miotla(), g, G96_MIOTLA_H, chwyt=(0.5, clamp(1 - dl / G96_MIOTLA_H, 0.15, 0.7)), rot=kat * g["flip"])
    koniec(st, w, t, extra=LATO)


# ---------------------------------------------------------------- akt IV: hala zgromadzenia akcjonariuszy (oracle, tysiace)
# Tło, trybuny i kotara: scena.hala_sc. Stół stoi we własnym rzędzie przed lalkami, za nim dwa fotele; Warren i Munger
# siedzą obok siebie, obaj zwróceni w lewo — ku trybunom (lalka z profilu nie siedzi przodem do widowni).
from scena import HA_SZYLD, HA_ZEGAR, P_HA_KOT, P_HA_SZYLD, P_HA_TLUM, ha_zegar, hala_sc  # noqa: E402,F401
import random  # noqa: E402

HA_SWIATLO = (1.05, 1.0, 0.9)  # miodowe światło hali
HA_STOL_X = 1010
HA_BLAT_Y = STOPY - J.HA_STOL[1] + 12  # linia blatu
HA_SIEDZ_Y = 598  # siedziska foteli (jak krzesła w restauracji: blat na wysokości łokci)
HA_FOTEL_H = (STOPY - HA_SIEDZ_Y) / (1 - J.HA_FOTEL[2] / J.HA_FOTEL[1])
HA_W_X, HA_M_X = 905, 1115  # Warren bliżej trybun, Munger obok
HA_W_H, HA_M_H = 290, 306
HA_MIKROFONY = (846, 1056)  # mikrofon przed każdym (z lewej, bo patrzą w lewo)


def hala(st, t, w, fotele=(("Warrena", HA_W_X), ("Mungera", HA_M_X)), **kw):
    """Hala (scena.hala_sc), za stołem fotele, stół z białym obrusem we własnym rzędzie, na nim dwa mikrofony.
    Zwraca rząd stołu."""
    hala_sc(st, t, w, **kw)
    u = K.uk(st, t)
    p_s = rzad(st, t, "stół", P.lalki + 0.015)
    for kto, x in fotele:
        u.put(f"fotel {kto}", J.ha_fotel(), x + 6, STOPY, P.lalki - 0.004, "mebel", h=HA_FOTEL_H, anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.3))
    u.put("stół", J.ha_stol(), HA_STOL_X, STOPY, u.p(p_s), "mebel", w=J.HA_STOL[0], anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.35))
    for i, x in enumerate(HA_MIKROFONY):
        u.put(f"mikrofon {i + 1}", J.ha_mikrofon(), x, HA_BLAT_Y + 3, u.p(p_s) + 0.002, "rzecz", h=70, anchor=(0.5, 1.0), shadow=(2, 3, 3, 0.3))
    return p_s


def flesze_przod(st, t, x0, x1, n=0.6, seed=7):
    """Flesze z widowni przed sceną (widzowie siedzą przed rampą): gwiazdki błysku nisko w kadrze."""
    slot = int(t * 12)
    r = random.Random(slot * 13 + seed)
    if r.random() < n:
        st.put(J.rg_flesz(), r.uniform(x0, x1), r.uniform(600, 700), P.rampa + 0.02, h=r.uniform(50, 76), anchor=(0.5, 0.5), shadow=None,
               alpha=1 - 0.6 * (t * 12 - slot))


def munger_przy_stole(st, t, x=HA_M_X, lean=0.0, przod=None, tyl=None, key="wb_munger96"):
    """Munger siedzi w fotelu przy stole, zwrócony w lewo; dłonie domyślnie na blacie."""
    return K.lalka(st, t, "Munger", key, x, HA_M_H, y=K.y_siedzi(key, HA_M_H, HA_SIEDZ_Y), siedzi=True, nogi=STOPY, flip=-1, wejscie=False,
                   lean=lean, przod=przod or (lambda s_: w_zasiegu(s_, (s_["x"] - 62, HA_BLAT_Y - 6))),
                   tyl=tyl or (lambda s_: w_zasiegu(s_, (s_["x"] - 40, HA_BLAT_Y - 4), "tyl")))


def warren_przy_stole(st, t, x=HA_W_X, lean=0.0, lift=0.0, przod=None, tyl=None):
    """Warren W5 siedzi w fotelu przy stole, zwrócony w lewo; dłonie domyślnie na blacie."""
    return K.lalka(st, t, "Warren", "wb_warren5", x, HA_W_H, y=K.y_siedzi("wb_warren5", HA_W_H, HA_SIEDZ_Y), siedzi=True, nogi=STOPY, flip=-1,
                   wejscie=False, lean=lean, lift=lift, przod=przod or (lambda s_: w_zasiegu(s_, (s_["x"] - 60, HA_BLAT_Y - 6))),
                   tyl=tyl or (lambda s_: w_zasiegu(s_, (s_["x"] - 38, HA_BLAT_Y - 4), "tyl")))


KAM_OR_B = (900, 425, 1.3)  # »Oracle«: scena — stół z Mungerem, tabliczka zjeżdża nad stół, Warren dochodzi po chodniku


def s_oracle(st, w, t, T):
    """Skok (łącznik: czerwony dywan spod drzwi GEICO przechodzi w czerwony chodnik na rampie hali): od 1. klatki flesze
    błyskają, po rzędach widzów idzie fala, kamera jedzie od trybun ku scenie; Munger siedzi przy stole · z lewej po
    chodniku wchodzi Warren W5 · »called him« idzie po czerwonym chodniku na scenę · »Oracle of Omaha« CIĘCIE: scena — na
    nitkach zjeżdża tabliczka „ORACLE OF OMAHA”, Warren dochodzi do stołu i siada obok Mungera."""
    k = "oracle"
    t_or = sl(k, "oracle")
    jazda = lambda t_: 1 - (1 - min(1.0, t_ / t_or)) ** 2  # noqa: E731
    plany(st, t, k, (None, lambda t_: 470 + 240 * jazda(t_), 380, 1.0), ("oracle", *KAM_OR_B))
    hala(st, t, w)
    flesze_przod(st, t, 500, 1400)
    J.hang(st, J.szyld_oracle(), HA_SZYLD[0], HA_SZYLD[1], P_HA_SZYLD, pr(t, t_or + 0.05, 0.6), t, 2131, h=64, drop=440, sway=0.5,
           strings=(0.1, 0.9), shadow=(3, 4, 6, 0.35))
    sm = munger_przy_stole(st, t)
    mrug(st, sm, t, 0.6)
    mrug(st, sm, t, 3.2)
    if t >= t_or + 0.3:
        brwi(st, sm, t, _plateau(t, t_or + 0.3, 1.0, 0.15))
    # Warren: od 0,9 s wchodzi z lewej (zza kadru) po chodniku, przy stole siada
    t_wej, t_siada = 0.9, 4.05
    if t >= t_wej:
        if t < t_siada:
            f = pr(t, t_wej, t_siada - t_wej)
            x = lerp(-80, HA_W_X, f)
            mach = 14 * math.sin(t * 9)
            sw = K.lalka(st, t, "Warren", "wb_warren5", x, HA_W_H, flip=1 if x < HA_W_X - 60 else -1, wejscie=False, hop=7, przod=10 + mach,
                         tyl=6 - mach)
        else:
            sw = warren_przy_stole(st, t, lift=16 * (1 - ease(pr(t, t_siada, 0.2))), lean=4 * _bump(t, t_siada + 0.5, 0.25))
            mrug(st, sw, t, t_siada + 0.45)
    koniec(st, w, t, extra=HA_SWIATLO)


KAM_TY_A = (900, 425, 1.3)  # od 1. klatki: scena jak na końcu „oracle”, kamera odjeżdża
KAM_TY_B = (170, 430, 1.2)  # »thousands«: trybuny; z dołu kadru wznoszą się fale głów
KAM_TY_C = (1010, 455, 1.7)  # »answer questions«: Warren i Munger przy stole
KAM_TY_D = (1360, 236, 2.4)  # »hours«: zegar na kotarze
KAM_TY_E = (1005, 470, 2.0)  # gag: Warren z butelką i Munger, rząd pustych butelek, kapsel leci do Mungera
TY_BUTELKI = (790, 804, 818, 832)  # puste butelki po coli na blacie, z lewej od mikrofonu Warrena
TY_BUT_H = 50


def s_tysiace(st, w, t, T):
    """Ciąg „oracle”: Warren i Munger przy stole, nad nimi tabliczka „ORACLE OF OMAHA” · od 1. klatki flesze błyskają,
    po rzędach widzów idzie fala, kamera odjeżdża · »thousands« CIĘCIE na trybuny: z dołu kadru wznoszą się kolejne fale
    głów — hala zapełnia się po brzegi · »answer questions« CIĘCIE na stół: Warren odpowiada, gestykulując, a Munger obok
    podnosi tabliczkę „NOTHING TO ADD.” · »hours« CIĘCIE na zegar nad sceną: wskazówki pędzą · GAG po kwestii (CIĘCIE na
    stół): przed Warrenem rząd pustych butelek; Warren otwiera kolejną colę, kapsel wylatuje łukiem i trafia Mungera
    w okulary — Munger mruga i marszczy brwi, kapsel spada na obrus."""
    k = "tysiace"
    t_th, t_an, t_ho = sl(k, "thousands"), sl(k, "answer"), sl(k, "hours")
    t_g = po_kw(k, 0.1)
    odj = lambda t_: 1 - (1 - min(1.0, t_ / t_th)) ** 2  # noqa: E731
    plany(st, t, k, (None, lambda t_: 900 - 150 * odj(t_), lambda t_: 425 - 25 * odj(t_), lambda t_: 1.3 - 0.18 * odj(t_)),
          ("thousands", *KAM_TY_B), ("answer", *KAM_TY_C), ("hours", *KAM_TY_D), (t_g, *KAM_TY_E))
    minuty = 600 + t * 0.4 + max(0.0, t - t_ho) * 620  # po »hours« dziesięć godzin na sekundę
    p_s = hala(st, t, w, minuty=minuty)
    u = K.uk(st, t)
    J.hang(st, J.szyld_oracle(), HA_SZYLD[0], HA_SZYLD[1], P_HA_SZYLD, 1.0, t, 2131, h=64, drop=440, sway=0.5, strings=(0.1, 0.9),
           shadow=(3, 4, 6, 0.35))
    flesze_przod(st, t, 300, 1400)
    # fale głów: od »thousands« z dołu kadru wznoszą się trzy bliskie rzędy widzów (przed trybunami, z lewej od sceny)
    for r_ in range(3):
        f = pr(t, t_th + 0.08 + 0.32 * r_, 0.45)
        if f <= 0:
            continue
        y = 640 + 40 * r_ + 320 * (1 - back(f, 1.4))
        for i in range(4):
            xs = -760 + 330 * i - 60 * r_  # kończą się przed sceną (x < 600): stołu nie zasłaniają
            fal = max(0.0, math.sin(t * 3.4 - xs / 160.0 - r_)) ** 2
            st.put(J.ha_tlum(r_ + 5, i, True), xs, y - 8 * fal, P.lalki + 0.03 + 0.01 * r_, w=330, anchor=(0.0, 1.0), shadow=(3, 4, 6, 0.3),
                   tint=(0.86, 0.84, 0.82))
    # butelki: jedna pusta od 1. klatki; po »hours« (po godzinach) cały rząd
    n_but = 1 if t < t_ho else len(TY_BUTELKI)
    for i, x in enumerate(TY_BUTELKI[:n_but]):
        u.put(f"pusta butelka {i + 1}", J.butelka(False), x, HA_BLAT_Y + 3, u.p(p_s) + 0.001, "rzecz", h=TY_BUT_H, anchor=(0.5, 1.0),
              shadow=(2, 3, 3, 0.3))
    # Munger: »answer« podnosi tabliczkę „NOTHING TO ADD.” i trzyma · gag: kapsel w okulary — mruga, brwi, odchyla się
    t_tab = t_an + 0.35
    tabl = back(pr(t, t_tab, 0.25), 1.6) * (1 - ease(pr(t, t_ho - 0.1, 0.1)))
    t_pop = t_g + 0.14  # na cięciu Warren trzyma już nową butelkę (sięgnął po nią, kiedy pędził zegar)
    t_traf = t_pop + 0.32
    odrzut = _bump(t, t_traf + 0.08, 0.2)

    def m_tyl(s_):
        sp = (s_["x"] - 40, HA_BLAT_Y - 4)
        c = (s_["x"] - 24, 384)  # tabliczka nad głową
        return w_zasiegu(s_, (lerp(sp[0], c[0], tabl), lerp(sp[1], c[1], tabl)), "tyl")
    sm = munger_przy_stole(st, t, lean=8 * odrzut - 2 * tabl, tyl=m_tyl)
    if tabl > 0.02:
        rzecz(st, t, "tabliczka „NOTHING TO ADD.”", J.tabliczka_nic(), sm, 110, chwyt=J.TABL_NIC_CHWYT, reka="tyl", z=0.07, napis=True)
    mrug(st, sm, t, 0.7)
    mrug(st, sm, t, t_traf, 0.3)
    if t >= t_traf:
        brwi_gniew(st, sm, ease(pr(t, t_traf + 0.05, 0.12)))
    # Warren: »answer« odpowiada, gestykulując · gag: bierze nową butelkę, kapsel strzela
    mowi = _plateau(t, t_an, t_ho - t_an, 0.1)
    bierze = 1.0 if t >= t_g else 0.0

    def w_przod(s_):
        sp = (s_["x"] - 60, HA_BLAT_Y - 6)
        if mowi > 0:
            g = (s_["x"] - 78 + 10 * math.sin(t * 7), HA_BLAT_Y - 60 - 22 * abs(math.sin(t * 5)))
            return w_zasiegu(s_, (lerp(sp[0], g[0], mowi), lerp(sp[1], g[1], mowi)))
        c = (s_["x"] - 66, HA_BLAT_Y - 52)  # butelka przed piersią
        return w_zasiegu(s_, (lerp(sp[0], c[0], bierze), lerp(sp[1], c[1], bierze) - 8 * _bump(t, t_pop, 0.12)))
    sw = warren_przy_stole(st, t, lean=-6 * mowi * abs(math.sin(t * 4)) + 3 * _bump(t, t_pop, 0.15), przod=w_przod)
    if mowi > 0:
        usta_otwarte(st, sw, 0.3 * abs(math.sin(t * 13)) * mowi)
    mrug(st, sw, t, 2.4)
    if t >= t_g:
        rzecz(st, t, "nowa butelka", J.gw_butelka_otwarta() if t >= t_pop else J.butelka(True), sw, TY_BUT_H + 4, chwyt=(0.5, 0.6))
    if t >= t_traf + 0.15:
        usmiech_krzywy(st, sw, ease(pr(t, t_traf + 0.15, 0.2)))
    # kapsel: z szyjki łukiem do okularów Mungera, odbija się i spada na obrus
    if sw is not None and sm is not None and t >= t_pop:
        hx, hy = sw["przod"]["dlon"]
        a = (hx, hy - (TY_BUT_H + 4) * 0.6 - 2)
        oko = sm["punkt"](150, 123)
        lt = lot(t, t_pop, t_traf - t_pop, a, oko, wys=90)
        if lt is None:
            lt = lot(t, t_traf, 0.3, oko, (oko[0] - 26, HA_BLAT_Y - 2), wys=26)
        if lt is not None:
            st.put(J.gw_kapsel(), lt[0], lt[1], P.lalki + 0.02, w=17, anchor=(0.5, 0.5), rot=900 * lt[2], shadow=None)
        elif t > t_traf + 0.35:
            u.put("kapsel", J.gw_kapsel(), oko[0] - 26, HA_BLAT_Y + 2, u.p(p_s) + 0.002, "rzecz", w=17, anchor=(0.5, 1.0), shadow=None)
        if t_traf <= t < t_traf + 0.25:  # trafienie: gwiazdka przy szkle
            f = pr(t, t_traf, 0.25)
            for i in range(6):
                an = math.radians(i * 60 + 15)
                r0, r1 = 8 + 14 * f, 18 + 26 * f
                st.line([(oko[0] + r0 * math.cos(an), oko[1] + r0 * math.sin(an)), (oko[0] + r1 * math.cos(an), oko[1] + r1 * math.sin(an))],
                        P.lalki + 0.021, width=4, color=(255, 250, 230), alpha=1 - f)
        if t < t_pop + 0.14:
            st.put(Z0.prop("kulka"), a[0], a[1] - 4, P.lalki + 0.019, h=8 + 40 * pr(t, t_pop, 0.14), anchor=(0.5, 0.5),
                   alpha=0.7 * (1 - pr(t, t_pop, 0.14)), tint=(0.95, 0.93, 0.9), shadow=None)
    koniec(st, w, t, extra=HA_SWIATLO)


# ---------------------------------------------------------------- akt IV: gabinet zimą 2006 (rozdaje_b, jeden_procent)
# Ten sam gabinet co w 1988 (scena.gw_sc, pora „zima”): za oknem pada śnieg, ticker pod kloszem milczy. Warren W5 za
# biurkiem, zwrócony w prawo, do okna (jak w 1988). Na blacie od lewej: stos listów, telefon, list z przyrzeczeniem przed
# Warrenem, malutki stosik (1 %) z butelką coli, ramka ze zdjęciem rodziny, cztery wysokie stosy akcji na prawym końcu.
from scena import P_GW, P_GW_WIDOK  # noqa: E402
from ujecia_a import _UJ  # noqa: E402

RB_W_H = 290
RB_STOI_X = 752  # na stojąco: pochylony nad listem
RB_STOI_LEAN = 12
RB_LISTY_X = 500  # stos listów do wysłania
RB_TELEFON_X = 586  # telefon za plecami Warrena
RB_LIST = (830, 120, 0.5)  # list na skórzanej podkładce z prawej od Warrena: x środka, szerokość, spłaszczenie (widziany z góry)
RB_STOSIK = (950, 64, 5)  # malutki stosik (1 %): x środka, szerokość, arkuszy
RB_RAMKA = (1048, 92)  # ramka ze zdjęciem rodziny: x środka, szerokość
RB_STOSY = (1150, 1240, 1330, 1420)  # cztery wysokie stosy akcji
RB_STOS_W = 88
RB_PIORO_H = 46
RB_PIORO_CHWYT = (0.5, 0.7)
RB_PIORO_KAT = -28  # pióro pochylone obsadką do piszącego (ujemny kąt: obsadka w lewo)
RB_SZUFLADA = (691, 116)  # środkowa szuflada pod Warrenem: x środka, szerokość
RB_SZUF_Y = GW_BLAT_Y + 11  # górny brzeg arkusza szuflady (tuż pod grubym blatem)
KAM_RB_B = (772, 512, 2.1)  # »pledged«: list, pióro i dłoń
KAM_RB_C = (520, 440, 1.2)  # »charity«: drzwi i lewy koniec biurka
P_RB_WOZKI = P.lalki + 0.004  # wózki jadą przed biurkiem
RB_WOZEK_W = 130
RB_WOZKI = tuple(520 + 168 * i for i in range(4))  # lewy (przedni) koniec wózków w chwili »charity«
RB_V = 400  # px/s
RB_WOZEK_Y = RAMPA_Y  # kółka toczą się po krawędzi rampy
RB_LINA_Y = RB_WOZEK_Y - 22
RB_DRZWI_PKT = (180, RB_LINA_Y)  # lina wchodzi w drzwi (plan wózków)


def rb_list_pkt(u, v):
    """Punkt (u, v) arkusza listu 220 × 290 → kadr (list leży na blacie, spłaszczony)."""
    x, w_, sy = RB_LIST
    k = w_ / 220
    return x - w_ / 2 + u * k, GW_BLAT_Y - (290 - v) * k * sy


def rb_podpis(f):
    """Podpis (zawijas) na linii listu do ułamka f 0..1, z zamaszystym podkreśleniem w ostatniej ćwiartce."""
    u0, v0, u1, _ = J.LIST06_PODPIS
    pts = []
    n = max(2, int(48 * f))
    for i in range(n + 1):
        s = f * i / n
        if s < 0.78:
            q = s / 0.78
            u = u0 + (u1 - u0) * q + 7 * math.cos(q * 30)
            v = v0 - 16 * max(0.0, math.sin(q * 30)) * (1 - 0.5 * q) - 6 * math.sin(q * 6)
        else:
            q = (s - 0.78) / 0.22
            u = lerp(u1, u0 + 10, q)
            v = v0 + 12 - 4 * math.sin(q * math.pi)
        pts.append(rb_list_pkt(u, v))
    return pts


def rb_pioro_chwyt(stalowka, flip=1):
    """Gdzie ma być dłoń, żeby stalówka pióra trzymanego w RB_PIORO_CHWYT stała w punkcie `stalowka`."""
    d = (1 - RB_PIORO_CHWYT[1]) * RB_PIORO_H
    a = math.radians(RB_PIORO_KAT)
    return stalowka[0] + flip * d * math.sin(a), stalowka[1] - d * math.cos(a)


def rb_snieg(st, t, n=46, seed=2006):
    """Śnieg za oknem gabinetu (płatki w pasie szerszym niż okno: ściana zasłania resztę)."""
    o0, p0, o1, p1 = J.GW_OKNO
    r = random.Random(seed)
    for i in range(n):
        v, xa, f0, sz = r.uniform(0.26, 0.42), r.uniform(o0 - 160, o1 + 160), r.random(), r.uniform(6, 10)
        f = (t * v + f0) % 1.0
        st.put(Z0.prop("kulka"), xa + 24 * math.sin(t * 1.4 + i) + 30 * f, p0 - 30 + f * (p1 - p0 + 60), P_GW_WIDOK + 0.002, h=sz,
               anchor=(0.5, 0.5), tint=(1.0, 1.0, 1.0), shadow=None)


def rb_biurko(st, t, stosy=True, butelka=True, podpis=1.0, pioro_lezy=False, szuflada=0.0, fotel_sy=1.0):
    """Fotel, biurko i rzeczy na blacie gabinetu 2006 · stosy — cztery wysokie stosy akcji jeszcze stoją · butelka — cola
    na malutkim stosiku · podpis 0..1 — ile podpisu na liście · pioro_lezy — pióro odłożone na blat · szuflada 0..1 —
    środkowa szuflada wysunięta (1) albo zamknięta (0)."""
    u = K.uk(st, t)
    p_b = P_GW_BIURKO
    p_r = P_GW_ZA - 0.006  # rzeczy na blacie: za Warrenem (jego ręka z piórem jest przed listem), przed fotelem
    u.put("fotel", J.gw_fotel(), GW_FOTEL_X, STOPY, P_GW_FOTEL, "mebel", w=J.GW_FOTEL[0], sy=fotel_sy, anchor=(0.5, 1.0), shadow=(3, 5, 6, 0.3))
    u.put("biurko", J.gw_biurko(), GW_BIURKO_X, STOPY, p_b, "mebel", w=J.GW_BIURKO[0], anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.35))
    sx_, sw_ = RB_SZUFLADA
    st.put(J.gw_szuflada(szuflada > 0.5), sx_, RB_SZUF_Y + 3 * szuflada, p_b + 0.0045, w=sw_, anchor=(0.5, 0.0), shadow=(1, 2, 2, 0.25))
    for i in range(5):  # stos listów do wysłania
        st.put(J.list_2006(), RB_LISTY_X + 4 * math.sin(i * 2.1), GW_BLAT_Y - 4 * i, p_r + 0.002 + 0.0001 * i, w=104, sy=0.1,
               anchor=(0.5, 1.0), shadow=(1, 1, 2, 0.2))
    st.put(J.gw_telefon(), RB_TELEFON_X, GW_BLAT_Y, p_r + 0.002, w=96, anchor=(0.5, 1.0), shadow=(2, 3, 3, 0.3))
    st.put(J.gw_sluchawka(), RB_TELEFON_X, GW_BLAT_Y - 38, p_r + 0.003, w=100, anchor=(0.5, 0.5), shadow=(2, 3, 3, 0.25))
    x, w_, sy = RB_LIST
    plama(st, x - w_ / 2 - 8, GW_BLAT_Y - 290 * w_ / 220 * sy - 8, x + w_ / 2 + 8, GW_BLAT_Y + 1, p_r + 0.0018, (52, 74, 60))  # podkładka
    u.put("list", J.list_2006(), x, GW_BLAT_Y, p_r + 0.002, "rzecz", w=w_, sy=sy, anchor=(0.5, 1.0), shadow=(1, 2, 2, 0.25))
    if podpis > 0:
        st.line(rb_podpis(podpis), p_r + 0.0022, width=2.6, color=(28, 40, 112))
    if pioro_lezy:
        st.put(J.pioro_wieczne(), x + 76, GW_BLAT_Y - 12, p_r + 0.0025, h=RB_PIORO_H, anchor=(0.5, 0.5), rot=84, shadow=(1, 2, 2, 0.3))
    xs, ws, ns = RB_STOSIK
    hs = ws * (8 * ns + 14) / 130
    u.put("malutki stosik", J.stos_akcji_wys(ns, 9), xs, GW_BLAT_Y, p_r + 0.002, "rzecz", w=ws, anchor=(0.5, 1.0), shadow=(1, 2, 2, 0.3))
    st.line([(xs + 18, GW_BLAT_Y - hs * 0.5), (xs + 22, GW_BLAT_Y + 8)], p_b + 0.0041, width=1.5, color=(120, 100, 80))  # sznureczek
    st.put(J.etykieta_1proc(), xs + 22, GW_BLAT_Y + 6, p_b + 0.0042, w=34, anchor=(0.5, 0.0), rot=-6, shadow=(1, 2, 2, 0.3))
    if butelka:
        u.put("butelka na stosiku", J.butelka(True), xs - 6, GW_BLAT_Y - hs + 2, p_r + 0.003, "rzecz", h=46, anchor=(0.5, 1.0),
              shadow=(1, 2, 2, 0.3))
    xr, wr = RB_RAMKA
    u.put("ramka ze zdjęciem rodziny", J.ramka_rodzina(), xr, GW_BLAT_Y, p_r + 0.002, "rzecz", w=wr, anchor=(0.5, 1.0), shadow=(2, 3, 4, 0.3))
    if stosy:
        for i, xx in enumerate(RB_STOSY):
            u.put(f"stos akcji {i + 1}", J.stos_akcji_wys(18, i), xx, GW_BLAT_Y, p_r + 0.002 + 0.0001 * i, "rzecz", w=RB_STOS_W,
                  anchor=(0.5, 1.0), shadow=(2, 3, 4, 0.3))


def rb_warren(st, t, flip=1, lean=0.0, lift=0.0, przod=None, tyl=None, stoi=False, x=GW_FOTEL_X, hop=0.0):
    """Warren W5 za biurkiem (nogi pod blatem): w fotelu albo — stoi=True — na stojąco, pochylony nad listem."""
    rz = rzad(st, t, "za biurkiem", P_GW_ZA)
    if stoi:
        return K.lalka(st, t, "Warren", "wb_warren5", x, RB_W_H, rzad=rz, flip=flip, lean=lean, przod=przod, tyl=tyl, wejscie=False, hop=hop)
    return K.lalka(st, t, "Warren", "wb_warren5", GW_FOTEL_X, RB_W_H, rzad=rz, y=K.y_siedzi("wb_warren5", RB_W_H, GW_SIEDZ), siedzi=True,
                   nogi=STOPY, flip=flip, lean=lean, lift=lift, przod=przod, tyl=tyl, wejscie=False)


def rb_pioro(st, t, sw):
    """Pióro w przedniej dłoni Warrena."""
    return rzecz(st, t, "pióro", J.pioro_wieczne(), sw, RB_PIORO_H, chwyt=RB_PIORO_CHWYT, rot=RB_PIORO_KAT)


def rb_bazgrze(t, u0=40, v0=60):
    """Stalówka sunie po wierszach listu (pióro skrzypi): punkt kadru."""
    return rb_list_pkt(u0 + 70 + 60 * math.sin(t * 5.3) + 14 * math.sin(t * 23), v0 + 40 + 26 * math.sin(t * 1.7) + 4 * math.sin(t * 31))


def rb_wozki(st, t, s):
    """»charity«: pociąg czterech wózków ze stosami akcji jedzie przed biurkiem w lewo i za drzwi (s — sekundy od cięcia).
    Ciągnie go na linie tragarz, który wychodzi przez drzwi pierwszy (Wytyczne 1.6). Wózek, który cały mieści się
    w otworze drzwi, przechodzi na plan progu (za ścianą) i chowa się za lewą framugą. Zwraca lewy koniec pierwszego
    wózka (plan wózków) i to, czy jest już w progu."""
    c = st.cam
    d0 = J.GW_DRZWI[0]
    p_w = P_RB_WOZKI
    k_w = RB_WOZEK_W / 190
    lj = c.screen(d0 + 4, 600, P_GW)[0]  # lewa framuga na ekranie
    lj_w = na_plan(st, d0 + 4, 600, P_GW, p_w)[0]  # ta sama framuga na planie wózków
    lina = (150, 120, 80)
    stan = []
    for i, x0 in enumerate(RB_WOZKI):
        xl = x0 - RB_V * s
        prog = c.screen(xl, RB_WOZEK_Y, p_w)[0] <= lj
        stan.append((xl, prog))
        if prog:
            x_, y_ = na_plan(st, xl, RB_WOZEK_Y, p_w, P_GW_PROG)
            g = c.mag(p_w) / c.mag(P_GW_PROG)
            p_ = P_GW_PROG + 0.0005
        else:
            x_, y_, g, p_ = xl, RB_WOZEK_Y, 1.0, p_w + 0.0002 * i
        if x_ + RB_WOZEK_W * g < d0 - 40:
            continue
        drg = 1.5 * math.sin(t * 40 + i)  # stos drży na jadącym wózku
        st.put(J.wozek_akcji(), x_, y_, p_, w=RB_WOZEK_W * g, anchor=(0.0, 1.0), shadow=(2, 3, 4, 0.3))
        st.put(J.stos_akcji_wys(18, i), x_ + 92 * k_w * g, y_ - 36 * k_w * g + 2, p_ + 0.0001,
               w=RB_STOS_W * g, anchor=(0.5, 1.0), rot=drg, shadow=(2, 3, 4, 0.3))
    for i in range(len(stan) - 1):  # linki między wózkami (za lewą framugą schowane)
        (xa, pa), (xb, pb) = stan[i], stan[i + 1]
        if pb:
            continue
        a = (max(xa + RB_WOZEK_W - 8, lj_w), RB_LINA_Y)
        st.line([a, (xb + 4, RB_LINA_Y)], p_w + 0.0003, width=3, color=lina)
    return stan[0]


def rb_tragarz(st, t, s, pierwszy):
    """Tragarz w progu ciągnie linę: idzie w lewo, pochylony, i znika za lewą framugą; lina biegnie od przodu pierwszego
    wózka przez otwór drzwi do jego dłoni (za framugą schowana)."""
    d0, _, d1, _ = J.GW_DRZWI
    p_w = P_RB_WOZKI
    lina = (150, 120, 80)
    xl0, prog0 = pierwszy
    srodek = na_plan(st, (d0 + d1) / 2, 600, P_GW, p_w)[0]  # środek otworu drzwi na planie wózków
    x = 236 - RB_V * 1.05 * s
    koniec_ = None
    if x > -70:
        mach = 18 * math.sin(t * 13)
        sz = K.lalka(st, t, "tragarz", "wb_tragarz06", x, 300, rzad=rzad(st, t, "próg gabinetu", P_GW_PROG), flip=-1, lean=-12, hop=6,
                     wejscie=False, przod=24 + mach, tyl=lambda s_: w_zasiegu(s_, (s_["x"] + 70, STOPY - 150), "tyl"))
        if sz is not None:
            koniec_ = sz["tyl"]["dlon"]
    if prog0:
        a = na_plan(st, xl0 + 4, RB_LINA_Y, p_w, P_GW_PROG)
        st.line([a, koniec_ or (a[0] - 300, a[1])], P_GW_PROG + 0.0004, width=3, color=lina)
        return
    d_ = (min(srodek, xl0 + 4), RB_LINA_Y)
    st.line([(xl0 + 4, RB_LINA_Y), d_], p_w + 0.0003, width=3, color=lina)
    d2 = na_plan(st, *d_, p_w, P_GW_PROG)
    st.line([d2, koniec_ or (d2[0] - 300, d2[1])], P_GW_PROG + 0.0004, width=3, color=lina)


def s_rozdaje_b(st, w, t, T):
    """ZWROT · odpowiedź na »Why?« z haka · Skok (łącznik: data „2006”): ten sam gabinet co w 1988, za oknem zima i pada
    śnieg; od 1. klatki pióro skrzypi — Warren W5 stoi za biurkiem pochylony nad listem i pisze, kamera dojeżdża · na
    blacie list, malutki stosik z colą, ramka ze zdjęciem rodziny i cztery wysokie stosy akcji · »2006« siada przy biurku
    · »pledged« CIĘCIE (list): podpisuje list wiecznym piórem, zamaszyste podkreślenie · »charity« CIĘCIE (drzwi
    i biurko): tragarz wyciąga przez drzwi pociąg czterech wózków ze stosami akcji; Warren odwraca się i macha im piórem,
    potem pisze dalej. Na blacie zostaje malutki stosik."""
    k = "rozdaje_b"
    t_tw, t_pl, t_ch = sl(k, "two"), sl(k, "pledged"), sl(k, "charity")
    jazda = lambda t_: 1 - (1 - min(1.0, t_ / 2.4)) ** 2  # noqa: E731
    plany(st, t, k, (None, lambda t_: 760 + 90 * jazda(t_), lambda t_: 404 + 16 * jazda(t_), lambda t_: 1.06 + 0.2 * jazda(t_)),
          ("pledged", *KAM_RB_B), ("charity", *KAM_RB_C))
    gw_sc(st, t, w, drzwi_k=1.0 if t >= t_ch else 0.0, pora="zima")
    rb_snieg(st, t)
    gw_ticker(st, t, 0.0)
    t_po = t_pl + 1.0  # podpis gotowy (z podkreśleniem)
    podpis_f = ease(pr(t, t_pl + 0.08, t_po - t_pl - 0.08)) if t >= t_pl else 0.0
    rb_biurko(st, t, stosy=t < t_ch, podpis=podpis_f, fotel_sy=1 - 0.035 * _bump(t, t_tw + 0.36, 0.12))  # fotel ugina się pod nim
    podpis(w, t, "2006", 1026, 290, t_tw - 0.05, 1.25)
    # Warren: pisze na stojąco, pochylony nad listem · »2006« cofa się do fotela i siada · »pledged« podpisuje · »charity«
    # odwraca się, macha piórem · pisze dalej
    t_si = t_tw + 0.3  # siada
    siedzi = t >= t_si
    x_w = lerp(RB_STOI_X, GW_FOTEL_X, ease(pr(t, t_tw, 0.3)))
    macha = t_ch + 0.12 <= t < t_ch + 1.3
    flip = -1 if macha else 1
    if t < t_tw:
        stal = rb_bazgrze(t)
    elif t < t_pl + 0.08:
        g = ease(pr(t, t_si, 0.5))
        u0, v0 = J.LIST06_PODPIS[:2]
        a, b = rb_bazgrze(t_tw), rb_list_pkt(u0, v0 - 30)
        stal = (lerp(a[0], b[0], g), lerp(a[1], b[1], g) - 18 * math.sin(math.pi * g) - 4 * _bump(t, t_pl - 0.3, 0.15))
    elif t < t_po + 0.1:
        pts = rb_podpis(max(0.02, podpis_f))
        stal = pts[-1]
    elif t < t_ch:
        u0, _, u1, v0 = J.LIST06_PODPIS
        stal = rb_list_pkt(lerp(u0 + 10, u1, 0.4), v0 - 40 - 30 * ease(pr(t, t_po + 0.1, 0.3)))
    else:
        stal = rb_bazgrze(t, 20, 40)

    def w_przod(s_):
        if macha:
            bx, by = s_["bark_przod"]
            return w_zasiegu(s_, nie_przy_barku(s_, (bx - 46 + 16 * math.sin(t * 15), by - 74)))
        return w_zasiegu(s_, nie_przy_barku(s_, rb_pioro_chwyt(stal)))

    def w_tyl(s_):
        return w_zasiegu(s_, (s_["x"] + 40 * s_["flip"], GW_BLAT_Y - 6), "tyl")

    lift = 16 * (1 - ease(pr(t, t_si, 0.2)))
    if not siedzi:
        lean = RB_STOI_LEAN * (1 - ease(pr(t, t_tw, 0.2))) + 2 * math.sin(t * 9) * (t < t_tw)
    else:
        lean = 3 * math.sin(t * 9) * (t >= t_ch + 1.3) - 5 * _bump(t, t_si + 0.08, 0.16)  # opada na oparcie
    sw = rb_warren(st, t, flip=flip, lean=lean, lift=lift if siedzi else 0.0, przod=w_przod, tyl=w_tyl, stoi=not siedzi, x=x_w,
                   hop=5 * (t_tw < t < t_si))
    if sw is not None:
        rb_pioro(st, t, sw)
        mrug(st, sw, t, 0.5)
        mrug(st, sw, t, t_po + 0.25)
        if t >= t_po:
            usmiech_krzywy(st, sw, ease(pr(t, t_po, 0.2)) * (1 - 0.5 * ease(pr(t, t_ch + 1.3, 0.3))))
    if t >= t_ch:
        s = t - t_ch
        rb_tragarz(st, t, s, rb_wozki(st, t, s))
    koniec(st, w, t)


KAM_JP_A = (700, 468, 2.0)  # od 1. klatki: Warren pisze, z lewej przez kadr wyjeżdża ostatni wózek
KAM_JP_B = (930, 548, 3.3)  # »one percent«: malutki stosik z etykietą „1%” i colą na wierzchu
KAM_JP_C = (1048, 528, 3.4)  # »family«: ramka ze zdjęciem rodziny
KAM_JP_D = (790, 520, 1.9)  # gag: Warren, stosik, szuflada


def s_jeden_procent(st, w, t, T):
    """Ciąg „rozdaje_b”: od 1. klatki pióro skrzypi, za oknem pada śnieg; zbliżenie — Warren pisze dalej · »reason« odkłada
    pióro na blat · »one percent« CIĘCIE (blat): pusty blat, na nim jeden malutki stosik z etykietą „1%” i colą na wierzchu
    · »family« CIĘCIE: ramka ze zdjęciem rodziny, wszyscy się uśmiechają · po kwestii GAG (CIĘCIE na Warrena): bierze colę
    ze stosika, rozgląda się, szuflada się wysuwa, butelka ląduje w środku, szuflada się zamyka; Warren mruga."""
    k = "jeden_procent"
    t_re, t_one, t_fa = sl(k, "reason"), sl(k, "one"), sl(k, "family")
    t_g = po_kw(k, 0.05)
    plany(st, t, k, (None, *KAM_JP_A), ("one", lambda t_: KAM_JP_B[0] + 40 * ease(pr(t_, t_one, 1.6)), KAM_JP_B[1], KAM_JP_B[2]),
          ("family", *KAM_JP_C), (t_g, *KAM_JP_D))
    gw_sc(st, t, w, drzwi_k=1.0, pora="zima")
    rb_snieg(st, t)
    gw_ticker(st, t, 0.0)
    s_w = _UJ["rozdaje_b"][5] - sl("rozdaje_b", "charity") + t  # wózki z „rozdaje_b” jadą dalej (ciąg)
    if s_w < 3.0:
        rb_tragarz(st, t, s_w, rb_wozki(st, t, s_w))
    t_odl = t_re + 0.1  # pióro na blat
    t_bierze, t_rozgl = t_g + 0.1, t_g + 0.42
    t_szuf, t_wklada, t_zam = t_g + 0.66, t_g + 0.8, t_g + 1.12
    szuf = ease(pr(t, t_szuf, 0.12)) * (1 - ease(pr(t, t_zam, 0.08)))
    rb_biurko(st, t, stosy=False, butelka=t < t_bierze + 0.12, pioro_lezy=t >= t_odl + 0.2, szuflada=szuf)
    xs, ws, ns = RB_STOSIK
    hs = ws * (8 * ns + 14) / 130
    butelka_st = (xs - 6, GW_BLAT_Y - hs + 2)
    szx = RB_SZUFLADA[0]

    def w_przod(s_):
        if t < t_odl:
            return w_zasiegu(s_, nie_przy_barku(s_, rb_pioro_chwyt(rb_bazgrze(t + 6.5, 20, 40))))
        lezy = (RB_LIST[0] + 70, GW_BLAT_Y - 8)
        if t < t_bierze:
            g = ease(pr(t, t_odl, 0.22))
            a = rb_pioro_chwyt(rb_bazgrze(t_odl + 6.5, 20, 40))
            return w_zasiegu(s_, nie_przy_barku(s_, (lerp(a[0], lezy[0], g), lerp(a[1], lezy[1], g))))
        g = ease(pr(t, t_bierze, 0.12))
        cel = (lerp(lezy[0], butelka_st[0], g), lerp(lezy[1], butelka_st[1] - 26, g))
        g2 = ease(pr(t, t_bierze + 0.14, 0.2))  # butelka do piersi
        cel = (lerp(cel[0], s_["x"] + 70, g2), lerp(cel[1], GW_BLAT_Y - 70, g2))
        g3 = ease(pr(t, t_wklada - 0.08, 0.12))  # nad szufladę (tuż nad blatem)
        cel = (lerp(cel[0], szx + 30, g3), lerp(cel[1], GW_BLAT_Y - 30, g3))
        g4 = ease(pr(t, t_wklada + 0.2, 0.2))  # dłoń wraca na blat
        cel = (lerp(cel[0], s_["x"] + 60, g4), lerp(cel[1], GW_BLAT_Y - 8, g4))
        return w_zasiegu(s_, nie_przy_barku(s_, cel))

    def w_tyl(s_):
        return w_zasiegu(s_, (s_["x"] + 40 * s_["flip"], GW_BLAT_Y - 6), "tyl")

    rozgl = t_rozgl <= t < t_rozgl + 0.22  # zerka za siebie (w lewo, ku drzwiom)
    sw = rb_warren(st, t, flip=-1 if rozgl else 1, lean=3 * math.sin(t * 9) * (t < t_odl) + 4 * _bump(t, t_zam, 0.15), przod=w_przod,
                   tyl=w_tyl)
    if sw is not None:
        if t < t_odl + 0.2:
            rb_pioro(st, t, sw)
        if t_bierze + 0.12 <= t < t_wklada:
            rzecz(st, t, "butelka", J.butelka(True), sw, 46, chwyt=(0.5, 0.6))
        mrug(st, sw, t, 1.3)
        mrug(st, sw, t, t_zam + 0.15, 0.3)
        brwi(st, sw, t, _plateau(t, t_rozgl - 0.05, 0.35, 0.08))
        if t >= t_zam:
            usmiech_krzywy(st, sw, ease(pr(t, t_zam, 0.15)))
    # butelka wpada do wysuniętej szuflady: kładzie się na boku i znika za frontem
    if sw is not None and t_wklada <= t < t_zam + 0.05:
        f = ease(pr(t, t_wklada, 0.3))
        a = sw["przod"]["dlon"]
        y = lerp(a[1] + 6, RB_SZUF_Y + 28, f)
        st.put(J.butelka(True), lerp(a[0], szx, f), y, P_GW_BIURKO + 0.0043, h=46, anchor=(0.5, 0.5), rot=lerp(0, 90, f), shadow=None)
    if t_zam <= t < t_zam + 0.25:  # trzask szuflady: pyłek spod frontu
        f = pr(t, t_zam, 0.25)
        for e in (-1, 1):
            st.put(Z0.prop("kulka"), szx + e * (RB_SZUFLADA[1] / 2 + 6 + 20 * f), RB_SZUF_Y + 30, P_GW_BIURKO + 0.005, h=10 + 14 * f,
                   anchor=(0.5, 0.5), alpha=0.6 * (1 - f), tint=(0.9, 0.86, 0.8), shadow=None)
    koniec(st, w, t)


# ---------------------------------------------------------------- akt IV: dom przy Farnam Street nocą 2008 (zostal)
from ujecia_a import iskry  # noqa: E402,F401
from scena import DOM_B, ark_prost  # noqa: E402

KAM_ZO = (700, 300, 1.7, P_DOM)  # plan pełny domu: drzwi z wycieraczką, okna, pas nieba nad dachem między rezydencjami
ZO_W_H = 78  # Warren w drzwiach domu (jak w „b_pytanie”)
ZO_MAG_H = 34
ZO_FAJERWERKI = ((0.0, 772, 146, (1.0, 0.42, 0.36)), (0.18, 636, 128, (1.0, 0.86, 0.4)), (0.36, 712, 168, (0.5, 0.95, 0.6)))  # (od gagu, x, y, barwa)
ZO_OKNA = tuple(o for o in J.DOM_WB_OKNA if o != J.DOM_WB_OKNO) + (J.DOM_WB_OKNO,)  # okno z telewizorem gaśnie ostatnie
ZO_CIEMNA_SZYBA = (34, 38, 60)


def zo_okna_gasna(st, t, t0):
    """Okna domu gasną jedno po drugim od t0 (szybko, w 0,3 s; ostatnie — okno z telewizorem): ciemne szyby w ramach."""
    x, y, wd = DOM_B
    for n, (x0, y0, x1, y1) in enumerate(ZO_OKNA):
        if t < t0 + 0.06 * n:
            continue
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        for q in ((x0, y0, cx - 3, cy - 3), (cx + 3, y0, x1, cy - 3), (x0, cy + 3, cx - 3, y1), (cx + 3, cy + 3, x1, y1)):
            a0, b0, a1, b1 = ark_prost((760, 560), q, x, y, wd=wd)
            plama(st, a0, b0, a1, b1, P_DOM + 0.0008, ZO_CIEMNA_SZYBA)


def fajerwerk(st, t, t0, x, y, p, kolor, seed=0, n=16, r=120, dl=0.9):
    """Fajerwerk nad dachem: od t0 − 0,3 s raca leci w górę z iskrzącym ogonem, w t0 rozkwita kulą iskier, które opadają i gasną."""
    if t0 - 0.3 <= t < t0:  # raca
        f = (t - t0 + 0.3) / 0.3
        yy = lerp(y + 230, y, ease_out(f))
        st.line([(x, yy), (x + 2, yy + 34)], p, width=3, color=(255, 236, 190), alpha=0.9)
        return
    f = (t - t0) / dl
    if not 0 <= f < 1:
        return
    c = tuple(int(255 * v) for v in kolor)
    st.put(J.glow(), x, y, p - 0.0005, w=260 + 160 * f, anchor=(0.5, 0.5), mode="add", alpha=0.6 * (1 - f) ** 2, tint=kolor, shadow=None)
    rr = random.Random(seed)
    for i in range(n):
        a = 2 * math.pi * i / n + rr.uniform(-0.12, 0.12)
        d1 = r * ease_out(min(1.0, f * 1.6)) * rr.uniform(0.85, 1.05)
        d0 = max(0.0, d1 - 34 * (1 - f))
        g = 70 * f * f
        p0 = (x + math.cos(a) * d0, y + math.sin(a) * d0 + g)
        p1 = (x + math.cos(a) * d1, y + math.sin(a) * d1 + g)
        st.line([p0, p1], p, width=3.4 * (1 - 0.5 * f), color=c, alpha=1 - f * f)
        if f > 0.35 and i % 2 == 0:  # migoczące kropki na końcach
            st.put(Z0.prop("kulka"), p1[0], p1[1], p, h=7, anchor=(0.5, 0.5), tint=kolor, alpha=(1 - f) * (0.5 + 0.5 * math.sin(t * 40 + i)),
                   shadow=None)


def s_zostal(st, w, t, T):
    """Ciąg „najbogatszy_b”: ten sam dom nocą, rezydencje wyrosły, drzwi uchylone, na wycieraczce magazyn · od 1. klatki:
    w rezydencjach migają okna, bliższym pasem przejeżdża biała limuzyna · »stayed« drzwi otwierają się szerzej, Warren W5
    w swetrze schyla się po magazyn, wraca do środka i zamyka drzwi · po kwestii GAG: nad rezydencją obok strzelają
    fajerwerki, a w jego oknie gaśnie światło."""
    k = "zostal"
    t_st = sl(k, "stayed")
    t_g = po_kw(k, 0.06)
    dx0, dy0, dx1, dy1 = dom_drzwi()
    xd = (dx0 + dx1) / 2
    odj = lambda t_: 1 - (1 - min(1.0, t_ / 0.7)) ** 2  # noqa: E731  od zbliżenia na drzwi z „najbogatszy_b” do planu pełnego
    plany(st, t, k, (None, lambda t_: lerp(xd + 20, KAM_ZO[0], odj(t_)), lambda t_: lerp(430, KAM_ZO[1], odj(t_)),
                     lambda t_: lerp(2.23, KAM_ZO[2], odj(t_)), P_DOM))
    t_otw, t_bierze, t_zam = t_st - 0.4, t_st + 0.05, t_st + 0.62
    drzwi = lerp(0.22, 0.8, ease(pr(t, t_otw, 0.2))) * (1 - ease(pr(t, t_zam, 0.22)))
    t_ciemno = t_g + 0.2  # ostatnie okno gaśnie 0,7 s przed cięciem (Wytyczne 1.35)
    swiatlo = 1.0 if t < t_ciemno + 0.3 else 0.0  # okno z telewizorem gaśnie ostatnie
    omaha_sc(st, t, w, pora="noc", rosna=1.0, tv=swiatlo, drzwi_k=drzwi, swiatlo_domu=swiatlo)
    plama(st, -700, -900, 1980, -30, P.niebo, (30, 33, 56))  # nocne niebo wyżej (jak w „najbogatszy_b”)
    limuzyna(st, t, LIMO_LEWA, v=0, tint=NOC, nazwa="limuzyna (lewa)")
    limuzyna(st, t, LIMO_PRAWA, v=0, tint=NOC, nazwa="limuzyna (prawa)")
    przejezdza_limo(st, t, -1.1, 2.4, tint=NOC)
    sedan(st, t, 640, pas="postoj", warren=False, tint=NOC)
    if t >= t_ciemno:
        zo_okna_gasna(st, t, t_ciemno)
    for i, (dt, x, y, kol) in enumerate(ZO_FAJERWERKI):  # strzelają zza prawej rezydencji
        fajerwerk(st, t, t_g + dt, x, y, P.miasto - 0.02, kol, seed=31 + i, r=54, n=14)
    # Warren: w drzwiach, kiedy skrzydło się otwiera · schyla się po magazyn · prostuje się i cofa, drzwi się zamykają
    mag = ((dx0 + dx1) / 2 + 8, dy1 + 8)
    w_drzwiach = t_otw + 0.05 <= t < t_zam + 0.24
    if t < t_bierze + 0.1:
        K.uk(st, t).put("magazyn", J.magazyn(), mag[0], mag[1], P_DOM + 0.013, "rzecz", h=ZO_MAG_H, anchor=(0.5, 1.0), rot=8, tint=NOC,
                        shadow=(2, 3, 3, 0.35))
    if w_drzwiach:
        schyla = _plateau(t, t_bierze - 0.12, 0.3, 0.1)
        rzad(st, t, "drzwi domu", P_DOM + 0.010)

        def w_przod(s_):
            sp = spocz_dloni(s_, 20)
            cel = (mag[0] - 4, mag[1] - 10)
            return w_zasiegu(s_, (lerp(sp[0], cel[0], schyla), lerp(sp[1], cel[1], schyla)))
        szk = K.lalka(st, t, "Warren", "wb_warren5", xd - 4, ZO_W_H, rzad="drzwi domu", y=dy1 - 2, flip=1, lean=26 * schyla, wejscie=False,
                      przod=w_przod, tyl=10, tint=(0.92, 0.82, 0.72))
        if szk is not None and t >= t_bierze + 0.1:
            rzecz(st, t, "magazyn", J.magazyn(), szk, ZO_MAG_H * 0.9, chwyt=(0.5, 0.5), rot=-10, tint=NOC)
    koniec(st, w, t)


# ---------------------------------------------------------------- akt IV: pusta hala 2023 (krzeslo, architekt)
# Ta sama hala co w „oracle” i „tysiace”, ale pusta i ciemna (POWAGA: bez gagu): trybuny bez ludzi, kotara w półmroku,
# bez chodnika i tabliczki „ORACLE”; przy stole został jeden fotel — Mungera — i jego mikrofon. Na siedzisku, oparta
# o oparcie, leży odwrócona tabliczka „NO.” (widać tył: szarą tekturę i trzonek). Z góry snop reflektora (plan przed
# stołem, mode add), w snopie unoszą się pyłki.
from ujecia_a import oczy_zamkniete  # noqa: E402

KR_CIEMNO = (0.46, 0.44, 0.54)  # półmrok pustej sali: stół, fotel i lalka poza snopem
KR_FOTEL_X = HA_M_X + 6  # fotel Mungera (jak w hala())
KR_TABL_H = 96
KR_SNOP_W = 420
P_KR_SNOP = P.lalki + 0.02  # snop przed stołem: rozjaśnia stół, fotel, tabliczkę i lalkę
P_KR_TABL = P.lalki - 0.002  # tabliczka na siedzisku: przed oparciem fotela, za lalką
KR_W_X = 990  # Warren staje za stołem obok fotela (»architect«: dłoń na oparciu)
KR_OPARCIE = (KR_FOTEL_X - 38, 496)  # lewy bark oparcia fotela (dłoń Warrena)


def kr_swiatlo(x, snop_x):
    """Ile snopu pada na punkt x (1 — w środku, 0 — w półmroku)."""
    return clamp(1.2 - abs(x - snop_x) / 170.0, 0.0, 1.0)


def kr_snop(st, t, x, k=1.0):
    """Snop reflektora z góry: stożek od sufitu do podłogi, plama światła na blacie i siedzisku, pyłki wolno opadają."""
    a = k * (1 + 0.04 * math.sin(t * 1.7))
    st.put(J.rg_reflektor(), x, STOPY + 10, P_KR_SNOP, w=KR_SNOP_W, sy=2.3, anchor=(0.5, 1.0), mode="add", alpha=0.5 * a, shadow=None)
    st.put(J.glow(), x, HA_BLAT_Y - 10, P_KR_SNOP + 0.001, w=380, sy=0.45, anchor=(0.5, 0.5), mode="add", alpha=0.3 * a, shadow=None,
           tint=(1.0, 0.92, 0.76))
    r = random.Random(2023)
    for i in range(22):
        y0, u, sz, fa = r.uniform(0, 1), r.uniform(-1, 1), r.uniform(4, 8), r.uniform(0, 6.3)
        f = (y0 + t * r.uniform(0.02, 0.05)) % 1.0
        y = lerp(120, 660, f)
        pol = 0.5 * KR_SNOP_W * (0.2 + 0.76 * (y + 150) / 870) * 0.8
        px = x + u * pol + 6 * math.sin(t * 0.9 + fa)
        st.put(J.glow(), px, y, P_KR_SNOP + 0.002, w=sz, anchor=(0.5, 0.5), mode="add", shadow=None,
               alpha=k * 0.7 * (0.6 + 0.4 * math.sin(t * 2.3 + fa)) * min(1.0, 4 * f, 4 * (1 - f)), tint=(1.0, 0.95, 0.8))


def kr_hala(st, t, w, snop_x, snop_k=1.0):
    """Pusta hala 2023: tło hali w półmroku, fotel Mungera z odwróconą tabliczką „NO.”, stół z jednym mikrofonem, snop."""
    hala_sc(st, t, w, tlum=0.0, flesze=0.0, swiatlo=0.5, chodnik=False, fala=0.0)
    u = K.uk(st, t)
    p_s = rzad(st, t, "stół", P.lalki + 0.015)
    u.put("fotel Mungera", J.ha_fotel(), KR_FOTEL_X, STOPY, P.lalki - 0.004, "mebel", h=HA_FOTEL_H, anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.3),
          tint=KR_CIEMNO)
    u.put("tabliczka „NO.”", J.tabliczka_no_tyl(), KR_FOTEL_X - 2, HA_SIEDZ_Y + 2, P_KR_TABL, "rzecz", h=KR_TABL_H, anchor=(0.5, 1.0), rot=-5,
          shadow=(2, 3, 4, 0.35), tint=KR_CIEMNO)
    u.put("stół", J.ha_stol(), HA_STOL_X, STOPY, u.p(p_s), "mebel", w=J.HA_STOL[0], anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.35), tint=KR_CIEMNO)
    u.put("mikrofon Mungera", J.ha_mikrofon(), HA_MIKROFONY[1], HA_BLAT_Y + 3, u.p(p_s) + 0.002, "rzecz", h=70, anchor=(0.5, 1.0),
          shadow=(2, 3, 3, 0.3), tint=KR_CIEMNO)
    kr_snop(st, t, snop_x, snop_k)
    return p_s


KAM_KR_B = (1100, 500, 1.9)  # »Charlie Munger«: fotel w snopie
KAM_KR_C = (KR_FOTEL_X, 520, 2.9)  # »one hundred«: odwrócona tabliczka na siedzisku


def s_krzeslo(st, w, t, T):
    """POWAGA · Skok (łącznik: data „2023”): ta sama hala, ale pusta i w półmroku; przy stole jeden fotel · od 1. klatki
    snop reflektora wolno sunie po stole, w snopie opadają pyłki · »2023« na nitce zjeżdża data · »Charlie Munger« CIĘCIE:
    snop dojeżdża do fotela Mungera i staje · »one hundred« CIĘCIE: na siedzisku odwrócona tabliczka „NO.”. Bez gagu."""
    k = "krzeslo"
    t_tw, t_ch, t_one = sl(k, "twenty"), sl(k, "charlie"), sl(k, "one")
    plany(st, t, k, (None, lambda t_: 800 + 70 * ease(pr(t_, 0.0, t_ch)), 400, 1.06), ("charlie", *KAM_KR_B), ("one", *KAM_KR_C))
    snop_x = lerp(800, KR_FOTEL_X, ease_out(pr(t, 0.0, t_ch + 0.6)))
    kr_hala(st, t, w, snop_x)
    podpis(w, t, "2023", 560, 226, t_tw - 0.05, 1.3)
    koniec(st, w, t, extra=(0.9, 0.92, 1.0))


def s_architekt(st, w, t, T):
    """POWAGA · Ciąg „krzeslo”: odwrócona tabliczka na fotelu w snopie · od 1. klatki kamera odjeżdża od fotela, snop
    powoli przesuwa się po stole w lewo · »called him« z lewej, z półmroku, wchodzi Warren W5 i staje za stołem w kręgu
    światła obok fotela · »architect« CIĘCIE: kładzie dłoń na oparciu fotela; po kwestii zamyka oczy."""
    k = "architekt"
    t_ar = sl(k, "architect")
    m0 = KAM_KR_C[2] * (1 + 0.025 * min(1.0, (_UJ["krzeslo"][5] - sl("krzeslo", "one")) / 4.0))
    od = lambda t_: ease_out(pr(t_, 0.0, 0.9))  # noqa: E731
    plany(st, t, k, (None, lambda t_: lerp(KAM_KR_C[0], 1060, od(t_)), lambda t_: lerp(KAM_KR_C[1], 500, od(t_)),
                     lambda t_: lerp(m0, 1.85, od(t_)) / (1 + 0.025 * min(1.0, t_ / 4.0))), ("architect", 1050, 500, 2.4))
    snop_x = lerp(KR_FOTEL_X, 1072, ease(pr(t, 0.5, 1.8)))
    kr_hala(st, t, w, snop_x)
    # Warren: z półmroku wchodzi z lewej i staje za stołem obok fotela; »architect« dłoń na oparciu; po kwestii zamyka oczy
    t_wej, t_stoi = 0.62, 2.0
    if t >= t_wej:
        idzie = pr(t, t_wej, t_stoi - t_wej)
        x = lerp(680, KR_W_X, 1 - (1 - idzie) ** 1.6)
        dlon = ease(pr(t, t_ar + 0.05, 0.35))

        def przod(s_):
            sp = 10
            if dlon <= 0:
                return sp
            cel = w_zasiegu(s_, KR_OPARCIE)
            return cel if dlon >= 1 else w_zasiegu(s_, (lerp(s_["x"] + 20, KR_OPARCIE[0], dlon), lerp(s_["yy"] - 110, KR_OPARCIE[1], dlon)))
        jasn = kr_swiatlo(x, snop_x)
        tn = tuple(lerp(a, 1.0, jasn) for a in KR_CIEMNO)
        sw = K.lalka(st, t, "Warren", "wb_warren5", x, 290, flip=1, wejscie=False, hop=4 * (idzie < 1), przod=przod, tyl=6,
                     tint=tn)
        if t >= t_ar + 1.0:
            oczy_zamkniete(st, sw, ease(pr(t, t_ar + 1.0, 0.3)))
    koniec(st, w, t, extra=(0.9, 0.92, 1.0))


# ---------------------------------------------------------------- akt IV: gabinet 1.01.2026 (przekazanie)
# Ten sam gabinet (scena.gw_sc, pora „zima”): za oknem nad miastem noworoczne konfetti. Na ścianie z lewej od fotela
# mosiężny kołek z grafitowym płaszczem Warrena. Na blacie: pudełko czekoladek i butelka coli na lewym końcu, telefon,
# ramka ze zdjęciem rodziny; stosów już nie ma. Klucze leżą w górnej szufladzie lewego kontenera biurka.
PK_KOLEK = (538, 362)  # kołek na ścianie (środek podkładki); gałka haczyka 8 px w prawo i 20 px niżej
PK_GALKA = (PK_KOLEK[0] + 8, PK_KOLEK[1] + 20)
PK_PLASZCZ_H = 196
PK_SZUFLADA = (528, 124)  # górna szuflada kontenera: x środka, szerokość (front na y GW_BLAT_Y + 22 .. + 50)
PK_COLA_X = 562
PK_PUDELKO = (624, 80)  # pudełko czekoladek: x środka, szerokość
PK_PRALINKA = (PK_PUDELKO[0] - PK_PUDELKO[1] / 2 + 22 * PK_PUDELKO[1] / 160, GW_BLAT_Y - 15)  # pierwsza z lewej pralinka w pudełku
PK_W_STOI = 610  # Warren przy kołku i lewym kontenerze
PK_W_ODDAJE = 522  # Warren przy lewym końcu biurka: oddaje klucze, potem bierze colę i czekoladkę
PK_G_H = 304
PK_G_PROG = 178  # Greg staje w otworze drzwi (plan progu)
PK_G_X = 412  # Greg w pokoju, przed lewym końcem biurka (z prawej od tickera)
PK_KLUCZE_H = 34
from ujecia_a import KLUCZE_CHWYT  # noqa: E402
KAM_PK_B = (440, 440, 1.6)  # »ninety-five«: Warren wstaje, płaszcz z kołka; drzwi i lewy koniec biurka
KAM_PK_C = (468, 470, 2.0)  # »Greg Abel«: klucze z ręki do ręki; pudełko i cola na blacie
PK_WYBUCHY = ((0.0, 930, 240), (0.22, 1112, 214), (0.46, 1020, 320))  # konfetti nad miastem: (dt od »New Year's«, x, y)


def pk_konfetti(st, t, t_wyb, n=44):
    """Konfetti za oknem: od 1. klatki listki opadają i wirują (obracają się, migają szerokością), od t_wyb nad miastem
    wybuchają trzy obłoki listków, które rozlatują się, hamują w powietrzu i opadają."""
    o0, p0, o1, p1 = J.GW_OKNO
    p = P_GW_WIDOK + 0.002
    r = random.Random(2026)
    for i in range(n):
        v, xa, f0, sz, fa = r.uniform(0.16, 0.3), r.uniform(o0 - 120, o1 + 120), r.random(), r.uniform(12, 18), r.uniform(0, 6.3)
        f = (t * v + f0) % 1.0
        st.put(J.konfetti(i), xa + 26 * math.sin(t * 1.6 + fa) + 20 * f, p0 - 30 + f * (p1 - p0 + 60), p, w=sz,
               sx=max(0.18, abs(math.cos(t * 5 + fa))), rot=fa * 57 + 160 * t * (1 if i % 2 else -1), shadow=None)
    for j, (dt, bx, by) in enumerate(PK_WYBUCHY):
        s = t - (t_wyb + dt)
        if not 0 <= s < 2.2:
            continue
        rb = random.Random(700 + j)
        for i in range(40):
            a, v, sz, fa = rb.uniform(0, 2 * math.pi), rb.uniform(160, 360), rb.uniform(12, 18), rb.uniform(0, 6.3)
            d = (1 - math.exp(-3.2 * s)) / 3.2  # opór powietrza: listki hamują
            x = bx + math.cos(a) * v * d + 10 * math.sin(t * 3 + fa)
            y = by + math.sin(a) * v * d + 46 * s * s * 0.5 + 30 * s
            st.put(J.konfetti(i + 3 * j), x, y, p + 0.0002, w=sz, sx=max(0.18, abs(math.cos(t * 6 + fa))), rot=fa * 57 + 300 * s,
                   alpha=min(1.0, 3 * (2.2 - s)), shadow=None)
        if s < 0.25:  # błysk wystrzału
            st.put(J.glow(), bx, by, p + 0.0001, w=150, anchor=(0.5, 0.5), mode="add", alpha=0.6 * (1 - s / 0.25), shadow=None,
                   tint=(1.0, 0.92, 0.7))


def pk_biurko(st, t, szuflada=0.0, cola=True, pralinka=True, fotel_sy=1.0):
    """Fotel, biurko i rzeczy na blacie gabinetu 2026 · szuflada 0..1 — górna szuflada lewego kontenera wysunięta ·
    cola / pralinka — jeszcze na biurku (gag: Warren je zabiera)."""
    u = K.uk(st, t)
    p_b = P_GW_BIURKO
    p_r = P_GW_ZA - 0.006  # rzeczy na blacie: za Warrenem, przed fotelem
    u.put("fotel", J.gw_fotel(), GW_FOTEL_X, STOPY, P_GW_FOTEL, "mebel", w=J.GW_FOTEL[0], sy=fotel_sy, anchor=(0.5, 1.0), shadow=(3, 5, 6, 0.3))
    u.put("biurko", J.gw_biurko(), GW_BIURKO_X, STOPY, p_b, "mebel", w=J.GW_BIURKO[0], anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.35))
    if szuflada > 0.02:  # górna szuflada kontenera wysunięta: front zsunięty w dół, nad nim ciemne wnętrze
        sx_, sw_ = PK_SZUFLADA
        k_ = sw_ / 150
        st.put(J.gw_szuflada(True), sx_, GW_BLAT_Y + 22 - 16 * k_ + 4 * szuflada, p_b + 0.0045, w=sw_, anchor=(0.5, 0.0), shadow=(1, 2, 2, 0.25))
    st.put(J.gw_telefon(), GW_TELEFON_X, GW_BLAT_Y, p_r + 0.002, w=96, anchor=(0.5, 1.0), shadow=(2, 3, 3, 0.3))
    st.put(J.gw_sluchawka(), GW_TELEFON_X, GW_BLAT_Y - 38, p_r + 0.003, w=100, anchor=(0.5, 0.5), shadow=(2, 3, 3, 0.25))
    xr, wr = RB_RAMKA
    u.put("ramka ze zdjęciem rodziny", J.ramka_rodzina(), xr, GW_BLAT_Y, p_r + 0.002, "rzecz", w=wr, anchor=(0.5, 1.0), shadow=(2, 3, 4, 0.3))
    xp, wp = PK_PUDELKO
    u.put("pudełko czekoladek", J.pudelko_dno(True), xp, GW_BLAT_Y, p_r + 0.002, "rzecz", w=wp, anchor=(0.5, 1.0), shadow=(2, 3, 3, 0.3))
    if not pralinka:  # pierwsza pralinka zabrana: w jej miejscu pusta złota papilotka
        plama(st, PK_PRALINKA[0] - 5, PK_PRALINKA[1] - 4, PK_PRALINKA[0] + 5, PK_PRALINKA[1] + 1, p_r + 0.0021, (206, 166, 84))
    if cola:
        u.put("cola na biurku", J.butelka(True), PK_COLA_X, GW_BLAT_Y, p_r + 0.003, "rzecz", h=46, anchor=(0.5, 1.0), shadow=(1, 2, 2, 0.3))


def s_przekazanie(st, w, t, T):
    """Skok (łącznik: data „1.01.2026”): ten sam gabinet w Nowy Rok, za oknem zima · od 1. klatki za szybą sypie się
    konfetti; Warren W5 siedzi przy biurku · »New Year's Day« nad miastem wybuchają obłoki konfetti, Warren uśmiecha się
    · »ninety-five« CIĘCIE: Warren wstaje i zdejmuje z kołka płaszcz · »handed« wyjmuje z szuflady pęk kluczy; drzwi
    się otwierają, w progu staje następca · »Greg Abel« CIĘCIE: następca wchodzi, Warren podaje mu klucze; podpis
    „Greg Abel” · GAG po kwestii: Warren odwraca się do biurka i zabiera tylko butelkę coli i jedną czekoladkę."""
    k = "przekazanie"
    t_ny, t_nf, t_ha, t_gr = sl(k, "new"), sl(k, "ninety"), sl(k, "handed"), sl(k, "greg")
    t_g = po_kw(k, 0.0)
    jazda = lambda t_: 1 - (1 - min(1.0, t_ / t_nf)) ** 2  # noqa: E731  od 1. klatki kamera dojeżdża do okna i biurka
    plany(st, t, k, (None, lambda t_: 640 + 70 * jazda(t_), lambda t_: 420 + 10 * jazda(t_), lambda t_: 1.1 + 0.2 * jazda(t_)),
          ("ninety", *KAM_PK_B), ("greg", *KAM_PK_C))
    t_drzwi = t_ha + 0.02
    gw_sc(st, t, w, drzwi_k=ease(pr(t, t_drzwi, 0.3)), pora="zima")
    pk_konfetti(st, t, t_ny + 0.02)
    gw_ticker(st, t, 0.0)
    podpis(w, t, "1.01.2026", 250, 118, t_ny - 0.05, 1.6)
    podpis(w, t, "Greg Abel", PK_G_X, 292, t_gr + 0.05, 3.0)
    # Warren: siedzi zwrócony do okna · »ninety-five« wstaje, obraca się w lewo, krok do kołka, płaszcz w tylnej dłoni ·
    # »handed« przednia dłoń do górnej szuflady i z kluczami w górę · idzie do lewego końca biurka · »Greg« podaje klucze ·
    # gag: obraca się do biurka, bierze colę i jedną czekoladkę
    t_wst = t_nf + 0.04
    t_krok, t_siega, t_zdejm = t_nf + 0.3, t_nf + 0.56, t_nf + 0.76
    t_szu, t_klucze = t_ha + 0.02, t_ha + 0.3
    t_idzie, t_dochodzi = t_ha + 0.62, t_gr - 0.2
    t_daje, t_bierze_g = t_gr + 0.05, t_gr + 0.3
    t_cola, t_pral = t_g, t_g + 0.14
    szuflada = ease(pr(t, t_szu, 0.1)) * (1 - ease(pr(t, t_klucze + 0.1, 0.12)))
    pk_biurko(st, t, szuflada=szuflada, cola=t < t_cola + 0.12, pralinka=t < t_pral + 0.12,
              fotel_sy=1 + 0.03 * _bump(t, t_wst + 0.22, 0.12))
    u = K.uk(st, t)
    u.put("kołek", J.kolek_scienny(), PK_KOLEK[0], PK_KOLEK[1], P_GW + 0.001, "dekoracja", w=34, anchor=(0.5, 0.35), shadow=(1, 2, 2, 0.3))
    if t < t_zdejm:
        u.put("płaszcz na kołku", J.plaszcz_wb(), *PK_GALKA, P_GW + 0.0015, "rzecz", h=PK_PLASZCZ_H, anchor=J.PLASZCZ_CHWYT,
              rot=1.5 * math.sin(t * 1.3), shadow=(3, 4, 6, 0.3))
    if t < t_wst + 0.2:
        flip, x = 1, GW_FOTEL_X
    elif t < t_g - 0.06:
        flip = -1 if t >= t_wst + 0.24 else 1
        x = lerp(GW_FOTEL_X, PK_W_STOI, ease(pr(t, t_krok, 0.28)))
        x = lerp(x, PK_W_ODDAJE, ease(pr(t, t_idzie, t_dochodzi - t_idzie)))
    else:
        flip, x = 1, PK_W_ODDAJE + 10 * ease(pr(t, t_g - 0.06, 0.12))
    idzie = 0 < pr(t, t_krok, 0.28) < 1 or 0 < pr(t, t_idzie, t_dochodzi - t_idzie) < 1
    siega = ease(pr(t, t_siega, t_zdejm - t_siega))
    dip = _plateau(t, t_szu + 0.02, t_klucze - t_szu - 0.02, 0.12)
    podaje = ease(pr(t, t_daje - 0.1, 0.2)) * (1 - ease(pr(t, t_bierze_g + 0.05, 0.25)))
    do_coli = _plateau(t, t_cola - 0.04, 0.12, 0.06)
    do_pral = _plateau(t, t_pral - 0.02, 0.12, 0.06)
    pokaz = ease(pr(t, t_pral + 0.14, 0.14))
    plaszcz = t >= t_zdejm
    klucze_w = t_klucze <= t < t_bierze_g

    def w_przod(s_):
        if t < t_wst + 0.2:
            return w_zasiegu(s_, (s_["x"] + 70, GW_BLAT_Y - 6))
        sp = (s_["x"] + 30 * s_["flip"], s_["yy"] - 186)  # dłoń przed piersią (nad blatem)
        if dip > 0:
            c = (PK_SZUFLADA[0] + 8, GW_BLAT_Y + 26)
            return w_zasiegu(s_, (lerp(sp[0], c[0], dip), lerp(sp[1], c[1], dip)))
        if podaje > 0:
            c = (PK_W_ODDAJE - 52, 512)
            return w_zasiegu(s_, (lerp(sp[0], c[0], podaje), lerp(sp[1], c[1], podaje)))
        if do_coli > 0:
            c = (PK_COLA_X, GW_BLAT_Y - 26)
            return w_zasiegu(s_, (lerp(sp[0], c[0], do_coli), lerp(sp[1], c[1], do_coli)))
        if do_pral > 0:
            c = (PK_PRALINKA[0] - 6, PK_PRALINKA[1] - 26)
            return w_zasiegu(s_, (lerp(sp[0], c[0], do_pral), lerp(sp[1], c[1], do_pral)))
        if t >= t_cola:  # cola z czekoladką uniesione przed sobą
            return w_zasiegu(s_, (s_["x"] + 40, s_["yy"] - 196 - 22 * pokaz))
        if idzie:
            return w_zasiegu(s_, (s_["x"] + (30 + 8 * math.sin(t * 9)) * s_["flip"], s_["yy"] - 182))
        return sp

    def w_tyl(s_):
        if t < t_wst + 0.2:
            return w_zasiegu(s_, (s_["x"] + 44, GW_BLAT_Y - 4), "tyl")
        bx, by = s_["bark_tyl"]
        sp = (s_["x"] + 6 * s_["flip"], s_["yy"] - 120)  # dłoń przy boku
        ramie = nie_przy_barku(s_, (bx - 16 * s_["flip"], by - 20), "tyl")  # płaszcz przerzucony przez ramię: dłoń na barku
        if t < t_zdejm:
            c = (PK_GALKA[0] + 2, PK_GALKA[1] + 4)
            return w_zasiegu(s_, (lerp(sp[0], c[0], siega), lerp(sp[1], c[1], siega)), "tyl")
        g = ease(pr(t, t_zdejm, 0.22))
        c = (PK_GALKA[0] + 2, PK_GALKA[1] + 4)
        return w_zasiegu(s_, (lerp(c[0], ramie[0], g), lerp(c[1], ramie[1], g)), "tyl")
    if t < t_wst + 0.2:
        sw = rb_warren(st, t, flip=1, przod=w_przod, tyl=w_tyl, lift=14 * ease(pr(t, t_wst, 0.2)), lean=10 * _bump(t, t_wst + 0.08, 0.14))
    else:
        sw = rb_warren(st, t, flip=flip, stoi=True, x=x, hop=5 * idzie, przod=w_przod, tyl=w_tyl)
    mrug(st, sw, t, 0.5)
    mrug(st, sw, t, 2.6)
    mrug(st, sw, t, t_gr + 0.6)
    if t_ny + 0.25 <= t < t_nf:
        usmiech_krzywy(st, sw, ease(pr(t, t_ny + 0.25, 0.2)))
    if t >= t_pral + 0.18:
        usmiech_krzywy(st, sw, ease(pr(t, t_pral + 0.18, 0.12)))
    if plaszcz:
        rzecz(st, t, "płaszcz", J.plaszcz_wb(), sw, PK_PLASZCZ_H, chwyt=J.PLASZCZ_CHWYT, reka="tyl", z=-0.004)
    if klucze_w:
        rzecz(st, t, "klucze", J.klucze58(), sw, PK_KLUCZE_H, chwyt=KLUCZE_CHWYT, rot=6 * math.sin(t * 11))
    if t >= t_cola + 0.12:
        rzecz(st, t, "cola", J.butelka(True), sw, 46, chwyt=(0.5, 0.6))
    if t >= t_pral + 0.12 and sw is not None:  # czekoladka przyciśnięta kciukiem do butelki
        hx, hy = sw["przod"]["dlon"]
        u.put("czekoladka", J.pralinka(True), hx + 8 * sw["flip"], hy - 22, P_GW_ZA + 0.002, "rzecz", w=16, anchor=(0.5, 1.0),
              shadow=(1, 2, 2, 0.3))
    # Greg Abel: »handed« po otwarciu drzwi wchodzi z korytarza w próg · krok za próg, w pokój · »Greg« bierze klucze
    t_gw, t_gs = t_drzwi + 0.2, t_drzwi + 0.75
    t_gwej, t_gjest = t_idzie + 0.2, t_gr - 0.12
    if t >= t_gw:
        dlon_g = ease(pr(t, t_daje, 0.25)) * (1 - ease(pr(t, t_bierze_g + 0.1, 0.3)))

        def g_przod(s_):
            sp = (s_["x"] + 20, s_["yy"] - 122)
            if t >= t_bierze_g + 0.1:  # klucze przed sobą: przygląda się im
                sp = (s_["x"] + 36, s_["yy"] - 190)
            if dlon_g > 0:
                c = (PK_W_ODDAJE - 46, 516)
                sp = (lerp(sp[0], c[0], dlon_g), lerp(sp[1], c[1], dlon_g))
            return nie_przy_barku(s_, w_zasiegu(s_, sp))
        if t < t_gwej:
            f = pr(t, t_gw, t_gs - t_gw)
            sg = K.lalka(st, t, "Greg Abel", "wb_abel", lerp(20, PK_G_PROG, 1 - (1 - f) ** 1.4), PK_G_H, rzad=rzad(st, t, "próg gabinetu", P_GW_PROG),
                         flip=1, wejscie=False, hop=6 * (f < 1), przod=g_przod, tyl=10)
        else:
            x0_, y0_, h0_ = _na_lalki_h(KAM_PK_B, PK_G_PROG, STOPY, PK_G_H, P_GW_PROG)
            f = pr(t, t_gwej, t_gjest - t_gwej)
            sg = K.lalka(st, t, "Greg Abel", "wb_abel", lerp(x0_, PK_G_X, 1 - (1 - f) ** 1.3), PK_G_H * lerp(h0_ / PK_G_H, 1.0, f),
                         y=lerp(y0_, STOPY, f), flip=1, wejscie=False, hop=6 * (f < 1), przod=g_przod, tyl=10)
        mrug(st, sg, t, t_gs + 0.3)
        if t >= t_bierze_g:
            rzecz(st, t, "klucze", J.klucze58(), sg, PK_KLUCZE_H, chwyt=KLUCZE_CHWYT, rot=8 * math.sin(t * 9) * (1 - pr(t, t_bierze_g, 0.8)))
        if t >= t_bierze_g + 0.2:
            usmiech_krzywy(st, sg, ease(pr(t, t_bierze_g + 0.2, 0.2)))
    koniec(st, w, t)


# ---------------------------------------------------------------- akt IV: pusta scena teatru (smierc)
# Sam teatr papierowy bez dekoracji (POWAGA, bez gagu): czarna ściana sceny, ciemne deski, czarne kulisy po bokach, nad
# sceną ruszt — dwa sztankiety na linach i dwa worki ze śniegiem (snop reflektora przechodzi między nimi). Pośrodku krzesło: na oparciu czerwony sweter Warrena,
# na siedzisku butelka coli. Z góry snop reflektora (jak w pustej hali, kr_snop), od 1. klatki lekko drży.
from scena import rampa_b, reflektor_k  # noqa: E402

P_SM_TLO = P.lalki - 0.1
P_SM_RUSZT = P.lalki - 0.05
P_SM_PODLOGA = P.lalki - 0.03
P_SM_KULISY = P.lalki + 0.03
SM_KRZ = (640, 260)  # krzesło: x środka, wysokość (arkusz krzeslo_wb 220 × 400, siedzisko na y 224)
SM_SIEDZ_Y = STOPY - SM_KRZ[1] + 224 * SM_KRZ[1] / 400
SM_WOREK = (640, 96)  # środek między dwoma workami ze śniegiem na drugim sztankiecie (snop przechodzi między nimi), y sztankietu
SM_WORKI = (380, 900)
SM_ZE_WORKA_Y = SM_WOREK[1] + 60  # skąd sypie się śnieg (dno worka)
KAM_SM_B = (640, 540, 1.9)  # »died«: krzesło ze swetrem, reflektor przygasa
KAM_SM_C = (640, 362, 1.1)  # »ninety-six«: cała scena z rusztem, z worka sypie się śnieg


def sm_scena(st, t, w):
    """Pusta scena teatru: tło, deski, ruszt z dwoma workami śniegu, kulisy, rampa."""
    plama(st, -900, -600, 2200, 800, P_SM_TLO, (24, 22, 26))
    plama(st, -900, 430, 2200, 800, P_SM_TLO + 0.0005, (30, 27, 30))  # dolna część ściany: o ton jaśniejsza
    st.put(J.deski_sceny((58, 44, 36)), 640, 588, P_SM_PODLOGA, w=2600, anchor=(0.5, 0.0), shadow=None)  # deski tego filmu (11.12), nie z B&C
    for y in (40, SM_WOREK[1]):  # sztankiety i liny
        plama(st, -700, y, 2000, y + 8, P_SM_RUSZT, (46, 42, 44))
        for x in range(-560, 1900, 220):
            st.line([(x, -300), (x + 4, y)], P_SM_RUSZT - 0.0005, width=2, color=(70, 64, 58))
    for i, xw in enumerate(SM_WORKI):
        st.put(J.worek_sniegu(), xw, SM_WOREK[1] - 30, P_SM_RUSZT + 0.0005, w=300, anchor=(0.5, 0.0), rot=0.6 * math.sin(t * 0.8 + i),
               shadow=(2, 3, 4, 0.3))
    for x0, x1, kr in ((-600, 226, 226), (1054, 1900, 1054)):  # czarne kulisy z oświetloną krawędzią
        plama(st, x0, -300, x1, 760, P_SM_KULISY, (16, 15, 18))
        plama(st, kr - 4, -300, kr + 4, 760, P_SM_KULISY + 0.0002, (52, 48, 46))
    rampa_b(st)


def sm_snieg(st, t, t0, n=70):
    """Papierowy śnieg z dwóch worków na ruszcie: od t0 płatki wysypują się z dna worków i rozchodzą na boki, opadają z wahaniem."""
    if t < t0:
        return
    r = random.Random(2612)
    for i in range(n):
        start, v, u, sz, fa = r.uniform(0, 2.4), r.uniform(150, 230), r.uniform(-1, 1), r.uniform(8, 13), r.uniform(0, 6.3)
        s = t - t0 - start
        if s < 0:
            continue
        y = SM_ZE_WORKA_Y + v * s
        if y > STOPY + 20:
            continue
        x = SM_WORKI[i % 2] + u * (90 + 150 * min(1.0, s / 1.6)) + 18 * math.sin(t * 1.8 + fa)
        p = P.lalki + 0.012 if i % 3 else P.lalki - 0.008
        st.put(J.konfetti(4), x, y, p, w=sz, sx=max(0.2, abs(math.cos(t * 4 + fa))), rot=fa * 57 + 120 * s, shadow=None, tint=(0.96, 0.96, 1.0))


def s_smierc(st, w, t, T):
    """PĘTLA 5 · POWAGA · Skok (bez daty): pusta scena teatru, pośrodku krzesło — na oparciu czerwony sweter Warrena,
    na siedzisku butelka coli · od 1. klatki reflektor nad krzesłem lekko drży, kamera wolno dojeżdża · »died« CIĘCIE:
    krzesło ze swetrem; reflektor przygasa do połowy · »ninety-six« CIĘCIE: cała scena — z worków na ruszcie zaczyna
    sypać papierowy śnieg. Bez gagu."""
    k = "smierc"
    t_d, t_n = sl(k, "died"), sl(k, "ninety")
    jazda = lambda t_: 1 - (1 - min(1.0, t_ / t_d)) ** 2  # noqa: E731
    plany(st, t, k, (None, 640, lambda t_: 410 + 50 * jazda(t_), lambda t_: 1.0 + 0.34 * jazda(t_)), ("died", *KAM_SM_B), ("ninety", *KAM_SM_C))
    sm_scena(st, t, w)
    u = K.uk(st, t)
    x, h = SM_KRZ
    u.put("krzesło", J.krzeslo_wb(0), x, STOPY, P.lalki - 0.004, "mebel", h=h, anchor=(0.5, 1.0), shadow=(3, 5, 6, 0.35), tint=(0.62, 0.58, 0.58))
    sk = h / 400
    u.put("sweter na oparciu", J.sweter_na_oparciu(), x, STOPY - h + 20 * sk, P.lalki - 0.003, "rzecz", w=220 * sk, anchor=(0.5, 0.1),
          shadow=(2, 3, 4, 0.35), tint=(0.8, 0.74, 0.74))
    u.put("cola na krześle", J.butelka(True), x + 32, SM_SIEDZ_Y + 3, P.lalki - 0.002, "rzecz", h=58, anchor=(0.5, 1.0), shadow=(2, 3, 3, 0.35))
    gasnie = 1 - 0.5 * ease(pr(t, t_d + 0.1, 1.0))
    drga = 5 * math.sin(t * 13) * math.sin(t * 7.1)
    mig = reflektor_k(t) / 0.82  # stary reflektor drży: migocze i na chwilę przygasa (jak na kursie przemawiania)
    kr_snop(st, t, x + drga, gasnie * mig)
    sm_snieg(st, t, t_n + 0.05)
    koniec(st, w, t, extra=(0.92, 0.92, 1.0))


# ---------------------------------------------------------------- akt IV: długie zbocze zimą (kula, zbocze)
# Stok (arkusz zb_stok) leży tuż za lalkami: płaski szczyt z lewej, zaokrąglona krawędź, długi spadek w prawo. Za nim
# dalekie wzgórza, w dole na równinie miniatury dekoracji z całego filmu (sklep dziadka, młyn, beczka, salon meblowy),
# na stoku świerki. Od 1. klatki wiatr niesie płatki śniegu. Chłopiec W1 w zimowym płaszczyku i czerwonych rękawiczkach.
ZB_X0, ZB_Y0 = -500, 470  # lewy górny róg arkusza stoku w świecie
P_ZB_STOK = P.lalki - 0.002
P_ZB_WZG = P.miasto - 0.06
P_ZB_DOL = P.miasto
ZB_B_X = -60  # chłopiec na szczycie
ZB_B_H = 200
ZB_KRAWEDZ_X = 150  # tu chłopiec kładzie śnieżkę (krawędź stoku)
ZB_R0 = 26  # śnieżka ulepiona: promień
ZB_ROSNIE = 0.045  # przyrost promienia na piksel drogi
ZB_KULA_W = 57 / 60  # kula zajmuje tyle szerokości arkusza śnieżki
ZB_DEKORACJE = (("sklep dziadka", "sklep_dziadka", 600, 130), ("młyn", "fabryka_nb", 1000, 150),
                ("beczka", "beczka_ub", 1400, 90), ("salon meblowy", "um_fasada_l", 1850, 140))  # (nazwa, wycinek, x, wysokość) — na stoku
ZB_SWIERKI = ((-420, 0, 210), (330, 3, 170), (800, 5, 190), (1200, 2, 180), (1620, 6, 200), (2100, 1, 190), (2500, 4, 200),
              (2900, 3, 180), (3300, 5, 210), (3700, 2, 190))
ZB_KULA_X0 = 0  # tu chłopiec kładzie śnieżkę (zbocze, plan B)
ZB_PCHA = (2.55, 3.4)  # pchanie po płaskim aż do krawędzi
ZB_V0, ZB_A, ZB_VMAX = 176.0, 800.0, 950.0  # stoczenie: prędkość po pchnięciu, przyspieszenie, prędkość graniczna (px/s)
# Skrót „zbocza” w zapowiedzi (ujęcie 10/86): kula dwa razy większa niż w oryginale — reżyser 11.12.2026: „z ujęcia 10/86
# chcę, abyś tylko w tym ujęciu, nie w tym oryginalnym, z którego to brałeś […] zrobił, że ta kula staje się 2x większa”.
# Oryginał „zbocze” (akt IV) zostaje bez zmian: skrót podaje swój klucz w st.skrot (render.uloz).
ZB_SKROT_SKALA = {"zap_kula": 2.0}


def zb_y(x):
    """Wierzch stoku w świecie nad punktem x."""
    return ZB_Y0 + J.zb_wierzch(x - ZB_X0)


def zb_platki(st, t, n=60, seed=1936):
    """Płatki śniegu niesione wiatrem w prawo i w dół — zawsze w kadrze (wokół punktu, na który patrzy kamera)."""
    c = st.cam
    m = c.m
    r = random.Random(seed)
    for i in range(n):
        u0, v0, vx, vy, sz, fa = r.random(), r.random(), r.uniform(0.18, 0.3), r.uniform(0.08, 0.16), r.uniform(7, 12), r.uniform(0, 6.3)
        u = (u0 + t * vx) % 1.0
        v = (v0 + t * vy + 0.03 * math.sin(t * 2 + fa)) % 1.0
        x = c.x + (u - 0.5) * 1400 / m
        y = c.y + (v - 0.5) * 800 / m
        st.put(Z0.prop("kulka"), x, y, P.lalki + 0.03, h=sz / max(0.6, m) * 1.3, anchor=(0.5, 0.5), tint=(1.0, 1.0, 1.0), shadow=None)


def zb_sc(st, t, w):
    """Długie zbocze zimą: niebo, słońce za mgłą, wzgórza, równina z miniaturami dekoracji filmu, świerki, stok."""
    plama(st, -3000, -2000, 5000, 3000, P.niebo, (198, 212, 230))
    plama(st, -3000, 300, 5000, 3000, P.niebo + 0.0005, (218, 226, 238))
    st.put(J.zb_wzgorza(), -1200, 640, P_ZB_WZG, w=J.ZB_WZGORZA_W, anchor=(0.0, 1.0), shadow=None)
    plama(st, -3000, 620, 5000, 3000, P_ZB_WZG + 0.001, (192, 204, 224))  # dolina w dole: w cieniu, ciemniejsza od stoku
    u = K.uk(st, t)
    for nazwa, f, x, h in ZB_DEKORACJE:  # papierowe dekoracje z całego filmu stoją wzdłuż stoku, przyprószone śniegiem
        sp = getattr(J, f)()
        pol = h * sp.w / sp.h / 2  # stopa dekoracji równo z wierzchem stoku po stronie dolnej (żaden róg nie wisi w powietrzu)
        u.put(nazwa, sp, x, zb_y(x + pol) + 3, P_ZB_STOK - 0.003, "dekoracja", h=h, anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.25),
              tint=(0.9, 0.92, 1.0))
    for x, v, h in ZB_SWIERKI:
        st.put(J.swierk(v), x, zb_y(x) + 14, P_ZB_STOK - 0.004, h=h, anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.25))
    st.put(J.zb_stok(), ZB_X0, ZB_Y0, P_ZB_STOK, w=J.ZB_STOK[0], anchor=(0.0, 0.0), shadow=None)


def zb_chlopiec(st, t, x=ZB_B_X, przod=None, tyl=None, lean=0.0, hop=0.0, flip=1, sink=0.0):
    """Chłopiec W1 zimą na szczycie stoku; czerwone rękawiczki na dłoniach."""
    s = K.lalka(st, t, "Warren", "wb_warren1_zima", x, ZB_B_H, y=zb_y(x) + 2, flip=flip, wejscie=False, lean=lean, hop=hop, sink=sink,
                przod=przod, tyl=tyl)
    if s is not None:
        for reka, dz in (("tyl", -0.003), ("przod", 0.003)):
            hx, hy = s[reka]["dlon"]
            st.put(J.rekawiczka(), hx, hy, P.lalki + dz, h=15, anchor=(0.5, 0.45), sx=s["flip"], shadow=None)
    return s


def zb_w_dloniach(st, t, s, r, pat=0.0):
    """Cele dłoni dla śnieżki o promieniu r trzymanej przed piersią: przednia na wierzchu (klepie), tylna pod spodem."""
    c = (s["x"] + (30 + r) * s["flip"], s["yy"] - 112)
    return (c[0], c[1] - r - 2 + pat), (c[0] - 4 * s["flip"], c[1] + r + 2), c


def s_kula(st, w, t, T):
    """Skok (łącznik: papierowy śnieg z rusztu przechodzi w śnieg na zboczu): długie zbocze zimą · od 1. klatki wiatr
    niesie płatki śniegu · »once said« na szczycie zbocza chłopiec W1 nabiera śniegu i lepi śnieżkę · »snowball« CIĘCIE:
    śnieżka rośnie mu w rękach."""
    k = "kula"
    t_on, t_sn = sl(k, "once"), sl(k, "snowball")
    jazda = lambda t_: 1 - (1 - min(1.0, t_ / t_sn)) ** 3  # noqa: E731  (najszybciej od 1. klatki)
    plany(st, t, k, (None, lambda t_: 260 - 100 * jazda(t_), lambda t_: 430 - 10 * jazda(t_), lambda t_: 1.2 + 0.25 * jazda(t_)),
          ("snowball", -10, 404, 2.6))
    zb_sc(st, t, w)
    nabiera = _plateau(t, t_on, 0.45, 0.15)
    r = 0.0 if t < t_on + 0.4 else lerp(8, 14, ease(pr(t, t_on + 0.4, t_sn - t_on - 0.4))) + (12 * ease(pr(t, t_sn + 0.05, 0.6)) if t >= t_sn else 0)
    pat = 6 * abs(math.sin(t * 9)) * (1 - ease(pr(t, t_sn + 0.7, 0.2))) if r > 0 else 0.0
    stan = {}

    trze = 6 * math.sin(t * 15) * (1 - ease(pr(t, t_on - 0.35, 0.25)))  # od 1. klatki rozciera zmarznięte dłonie

    def przod(s_):
        if t < t_on - 0.1:
            return w_zasiegu(s_, (s_["x"] + 24 * s_["flip"], s_["yy"] - 112 + trze))
        if nabiera > 0 and r == 0:
            return w_zasiegu(s_, (s_["x"] + 40, s_["yy"] - 10))
        if r > 0:
            stan["s"] = s_
            return w_zasiegu(s_, zb_w_dloniach(st, t, s_, r, pat)[0])
        return w_zasiegu(s_, (s_["x"] + 14, s_["yy"] - 80))

    def tyl(s_):
        if t < t_on - 0.1:
            return w_zasiegu(s_, (s_["x"] + 20 * s_["flip"], s_["yy"] - 106 - trze), "tyl")
        if nabiera > 0 and r == 0:
            return w_zasiegu(s_, (s_["x"] + 30, s_["yy"] - 8), "tyl")
        if r > 0:
            return w_zasiegu(s_, zb_w_dloniach(st, t, s_, r)[1], "tyl")
        return w_zasiegu(s_, (s_["x"] + 4, s_["yy"] - 80), "tyl")
    sb = zb_chlopiec(st, t, przod=przod, tyl=tyl, lean=16 * nabiera, sink=0.05 * nabiera)
    mrug(st, sb, t, 0.4)
    mrug(st, sb, t, t_sn + 1.0)
    if sb is not None and r > 0:
        c = zb_w_dloniach(st, t, sb, r)[2]
        K.uk(st, t).put("śnieżka", J.sniezka(), c[0], c[1], P.lalki + 0.0015, "rzecz", w=2 * r / ZB_KULA_W, anchor=(0.5, 0.5), rot=20 * math.sin(t * 3),
                        shadow=(1, 2, 2, 0.25))
    zb_platki(st, t)
    koniec(st, w, t, extra=(0.96, 0.98, 1.04))


def zb_kula_x(t):
    """Droga śnieżki w zboczu: leży, pchana po płaskim do krawędzi, potem toczy się sama coraz szybciej."""
    a, b = ZB_PCHA
    if t < a:
        return ZB_KULA_X0
    if t < b:
        return lerp(ZB_KULA_X0, ZB_KRAWEDZ_X, ease(pr(t, a, b - a)))
    tau = t - b
    t_v = (ZB_VMAX - ZB_V0) / ZB_A
    if tau < t_v:
        return ZB_KRAWEDZ_X + ZB_V0 * tau + 0.5 * ZB_A * tau * tau
    return ZB_KRAWEDZ_X + ZB_V0 * t_v + 0.5 * ZB_A * t_v * t_v + ZB_VMAX * (tau - t_v)


def zb_kula_r(x):
    return ZB_R0 + ZB_ROSNIE * max(0.0, x - ZB_KULA_X0)


def zb_na_stoku(x, r):
    """Środek kuli o promieniu r leżącej na stoku nad punktem x (odległość od pochyłej linii = r)."""
    s = (zb_y(x + 4) - zb_y(x - 4)) / 8
    return x, zb_y(x) - r * math.sqrt(1 + s * s) + 3


def zb_kula(st, t, x, r, oddala=0.0, skala=1.0):
    """Śnieżka na stoku: obrót z przebytej drogi, rowek za nią, pył śniegu spod spodu. skala: promień kuli razy tyle
    (skrót w zapowiedzi, ZB_SKROT_SKALA) — kula dalej leży na stoku, a obraca się tyle razy wolniej (droga ÷ promień, 1.12)."""
    r0, r = r, r * skala
    cx, cy = zb_na_stoku(x, r)
    rot = math.degrees(math.log(r0 / ZB_R0) / ZB_ROSNIE) / skala if x > ZB_KULA_X0 else 0.0
    xx, kon = ZB_KULA_X0, x - r * 0.5
    while xx < kon:  # ślad: wciśnięty w śnieg pas, coraz szerszy (kula rośnie)
        x2 = min(kon, xx + 40)
        y1, y2 = zb_y(xx), zb_y(x2)
        dl = math.hypot(x2 - xx, y2 - y1) + 4
        gr = 3 + zb_kula_r(xx) * skala * 0.16
        st.put(J.plama_wb(), (xx + x2) / 2, (y1 + y2) / 2 + gr * 0.4, P_ZB_STOK + 0.0005, w=dl, sy=gr / (dl * 36 / 64), anchor=(0.5, 0.5),
               rot=math.degrees(math.atan2(y2 - y1, x2 - xx)), tint=(0.8, 0.85, 0.94), alpha=0.75, shadow=None)
        xx = x2
    K.uk(st, t).put("śnieżka", J.sniezka(3 if skala > 1 else 1), cx, cy, P.lalki + 0.0015, "rzecz", w=2 * r / ZB_KULA_W, anchor=(0.5, 0.5),
                    rot=rot, shadow=(2, 4, 4, 0.3))  # większa kula w skrócie: wycinek 360 px, żeby nie był miękki
    if x > ZB_KRAWEDZ_X:  # pył spod kuli: rozpryskuje się w tył i w górę
        rnd = random.Random(int(t * 24))
        for _ in range(10):
            a = rnd.uniform(0, 1)
            st.put(Z0.prop("kulka"), cx - r * (0.6 + 0.9 * a), zb_y(cx - r * 0.6) - 4 - r * 0.7 * a * rnd.uniform(0.4, 1.0), P.lalki + 0.002,
                   h=rnd.uniform(4, 9) * (1 - 0.5 * a) + r * 0.04, anchor=(0.5, 0.5), tint=(1.0, 1.0, 1.0), shadow=None,
                   alpha=1 - 0.7 * a)
    return cx, cy


def zb_oddech(st, t, s, t0):
    """Para z ust na mrozie: biała chmurka rośnie, unosi się i odpływa z wiatrem w prawo."""
    if s is None or not (t0 <= t < t0 + 0.9):
        return
    k = (t - t0) / 0.9
    x, y = s["punkt"](178, 160)
    st.put(J.chmura_wb(1), x + s["flip"] * (14 + 36 * k), y - 4 - 20 * k, P.lalki + 0.01, w=22 + 46 * k, sx=s["flip"], anchor=(0.5, 0.5),
           tint=(1.0, 1.0, 1.0), alpha=0.9 * (1 - k * k) * min(1.0, k * 8), shadow=None)  # obłoczek pary z ust


def s_zbocze(st, w, t, T):
    """Ciąg: chłopiec stawia śnieżkę na śniegu i chucha w rękawiczki przy »important« · »wet snow« CIĘCIE: pcha śnieżkę po
    płaskim szczycie do krawędzi, ta przechyla się i rusza w dół · »really long hill« CIĘCIE: kamera jedzie z kulą, która
    toczy się w prawo, rośnie i mija papierowe dekoracje z całego filmu (sklep dziadka, młyn, beczka, salon meblowy).
    Skrót „zap_kula” (ujęcie 10/86, zapowiedź) rysuje to ujęcie od »really« + 0,3 s z kulą dwa razy większą
    (ZB_SKROT_SKALA, reżyser 11.12.2026); kamera trzyma środek większej kuli, oryginał bez zmian."""
    k = "zbocze"
    t_im, t_wet, t_re = sl(k, "important"), sl(k, "wet"), sl(k, "really")
    skala = ZB_SKROT_SKALA.get(getattr(st, "skrot", None), 1.0)
    xk = zb_kula_x(t)
    rk = zb_kula_r(xk)
    jd = pr(t, t_re, T - t_re)
    auto = lambda t_, t0: 1 + 0.025 * min(1.0, (t_ - t0) / 4)  # noqa: E731
    plany(st, t, k, (None, lambda t_: -10 + 10 * ease(t_ / t_wet), 404, lambda t_: (2.62 - 0.32 * ease(t_ / t_wet)) / auto(t_, 0.0)),
          ("wet", 40, 430, 1.55),
          ("really", lambda t_: zb_kula_x(t_) + 230 / (1.2 - 0.25 * pr(t_, t_re, T - t_re)),
           lambda t_: zb_na_stoku(zb_kula_x(t_), zb_kula_r(zb_kula_x(t_)) * skala)[1] - 40,
           lambda t_: (1.2 - 0.25 * pr(t_, t_re, T - t_re)) / auto(t_, t_re)))
    zb_sc(st, t, w)
    a, b = ZB_PCHA
    stawia = ease(pr(t, 0.3, 0.45))
    chucha = _plateau(t, t_im - 0.12, 1.1, 0.18)
    pcha = _plateau(t, a - 0.15, b - a + 0.15, 0.15)
    bx = ZB_B_X if t < a - 0.3 else (lerp(ZB_B_X, xk - rk - 34, ease(pr(t, a - 0.3, 0.3))) if t < a else min(xk - rk - 34, ZB_KRAWEDZ_X - rk - 30))
    idzie = a - 0.3 < t < b
    # kula przed postawieniem: w dłoniach przy piersi, potem w dół na śnieg przed chłopcem
    stan = {}

    def przod(s_):
        if t < 0.75:
            c = zb_w_dloniach(st, t, s_, ZB_R0)[2]
            cel_dol = zb_na_stoku(ZB_KULA_X0, ZB_R0)
            stan["c"] = (lerp(c[0], cel_dol[0], stawia), lerp(c[1], cel_dol[1], stawia))
            return w_zasiegu(s_, (stan["c"][0] - 4 * s_["flip"], stan["c"][1] - ZB_R0 - 2))
        if chucha > 0:
            return w_zasiegu(s_, s_["punkt"](186, 166))
        if pcha > 0:
            c = zb_na_stoku(xk, rk)
            return w_zasiegu(s_, (c[0] - rk * 0.8, c[1] - rk * 0.3))
        return 16

    def tyl(s_):
        if t < 0.75:
            c = stan.get("c") or zb_w_dloniach(st, t, s_, ZB_R0)[2]
            return w_zasiegu(s_, (c[0] - 6 * s_["flip"], c[1] + ZB_R0 + 2), "tyl")
        if chucha > 0:
            return w_zasiegu(s_, s_["punkt"](176, 172), "tyl")
        if pcha > 0:
            c = zb_na_stoku(xk, rk)
            return w_zasiegu(s_, (c[0] - rk * 0.85, c[1] + rk * 0.2), "tyl")
        return 8
    lean = 18 * stawia * (1 - ease(pr(t, 0.75, 0.25))) + 14 * pcha
    sb = zb_chlopiec(st, t, x=bx, przod=przod, tyl=tyl, lean=lean, hop=6 * idzie, sink=0.04 * stawia * (t < 0.9))
    for t0 in (t_im + 0.05, t_im + 0.55):
        zb_oddech(st, t, sb, t0)
    mrug(st, sb, t, 1.9)
    if t < 0.75:
        c = stan.get("c") or zb_na_stoku(ZB_KULA_X0, ZB_R0)
        K.uk(st, t).put("śnieżka", J.sniezka(), c[0], c[1], P.lalki + 0.0015, "rzecz", w=2 * ZB_R0 / ZB_KULA_W, anchor=(0.5, 0.5), shadow=(1, 2, 2, 0.25))
    else:
        zb_kula(st, t, xk, rk, skala=skala)
    zb_platki(st, t)
    koniec(st, w, t, extra=(0.96, 0.98, 1.04))


# ---------------------------------------------------------------- akt IV: dom przy Farnam Street zimą 2026, zmierzch (b_koniec, obraczki)
# PUENTA. Ten sam dom co w prologu i „zostal”, rezydencje sąsiadów tak samo wyrośnięte, ale zima i zmierzch: niebo „zmrok”,
# śnieg na dachu, na parapetach i na trawniku, z komina idzie dym, w rezydencjach spokojne światła, latarnie świecą.
# Śnieżka ze zbocza (łącznik) wtacza się z lewej i staje na trawniku; tabliczka „#3” wbija się w śnieg; w oknie zapala się
# lampa i siwy Warren W5 siada przy parapecie. W „obraczki” zbliżenie na parapet przy jego dłoni: dwie obrączki błyskają.
from scena import DOM_B, P_DOM, dom_okno, okna_swiatla, rez_okna, REZYDENCJE, REZ_W, ark_pkt, niebo_b, rampa, bk, dom_drzwi, noise, CX  # noqa: E402,F811

BK_TN = (0.6, 0.62, 0.8)  # zmierzch: chłodne światło na domach, drzewach i trawniku
BK_SNIEG = (0.8, 0.84, 1.0)  # śnieg o zmierzchu: niebieskawy
BK_KULA_X = (-260, 452)  # śnieżka: skąd się wtacza i gdzie staje (plan trawnika)
BK_KULA_R = 46
BK_TRAWNIK_Y = 516  # wierzch śniegu na trawniku (plan P.droga)
P_BK_KULA = P.droga + 0.008
BK_TABL = (722, BK_TRAWNIK_Y + 22)  # tabliczka „#3”: x, dół palika (wbity w śnieg)
BK_TABL_H = 92
P_BK_TABL = P.droga + 0.004
BK_W_H = 120  # Warren za oknem (jak w „b_pytanie”)
BK_OKNO_M = 3.6  # »ever made«: plan okna (okno, lampa, Warren przy parapecie, u dołu kadru czubek tabliczki)


def bk_platki(st, t, n=46, seed=2026, dp=0.03):
    """Śnieg pada spokojnie (lekki wiatr w prawo) — zawsze w kadrze, przed domem."""
    c = st.cam
    m = c.m
    r = random.Random(seed)
    for i in range(n):
        u0, v0, vx, vy, sz, fa = r.random(), r.random(), r.uniform(0.01, 0.04), r.uniform(0.07, 0.12), r.uniform(6, 11), r.uniform(0, 6.3)
        u = (u0 + t * vx + 0.012 * math.sin(t * 1.3 + fa)) % 1.0
        v = (v0 + t * vy) % 1.0
        st.put(Z0.prop("kulka"), c.x + (u - 0.5) * 1400 / m, c.y + (v - 0.5) * 800 / m, c.pf + dp, h=sz / max(0.6, m) * 1.3,
               anchor=(0.5, 0.5), tint=(0.92, 0.94, 1.0), shadow=None)


def bk_dym(st, t):
    """Dym z komina: szare kłęby rosną, unoszą się i odpływają w prawo (od 1. klatki)."""
    x, y, wd = DOM_B
    kx, ky = ark_pkt((760, 560), 495, 0, x, y, wd=wd)
    for i in range(6):
        f = (t / 2.4 + i / 6) % 1.0
        st.put(J.chmura_wb(i % 3), kx + 6 + 50 * f + 6 * math.sin(t * 1.7 + i), ky - 6 - 110 * f, P_DOM - 0.001, w=18 + 56 * f,
               anchor=(0.5, 0.5), tint=(0.66, 0.66, 0.76), alpha=0.75 * (1 - f) * min(1.0, f * 6), shadow=None, sx=1 if i % 2 else -1)


def bk_sc(st, t, w, lampa=0.0, latarnie=1.0):
    """Ulica w Omaha zimą 2026 o zmierzchu (dom przy Farnam Street); lampa 0..1 — w oknie domu zapala się światło;
    latarnie 0..1 — latarnie uliczne się zapalają (zmierzch)."""
    niebo_b(st, "zmrok")
    for n, (x, v, hh) in enumerate(((430, 0, 400), (860, 1, 380))):  # te same drzewa za domami, ciemne na tle zmierzchu
        st.put(J.drzewo_wb(v), x, 490, P.miasto - 0.012, h=hh, anchor=(0.5, 1.0), rot=0.6 * noise(t, 700 + n, 0.3), tint=(0.3, 0.32, 0.46),
               shadow=(3, 4, 6, 0.25))
    for n, (x, v) in enumerate(REZYDENCJE):
        st.put(J.rezydencja(v), x, 500, P.miasto, w=REZ_W, anchor=(0.5, 1.0), sy=1.9, tint=BK_TN, shadow=(4, 6, 8, 0.3))
        okna_swiatla(st, t, rez_okna(n, 1.0), P.miasto + 0.001, k=1.0, seed=3 * n + 50, mig=0.15, w=84, alpha=0.45)
    x, y, wd = DOM_B
    ox0, oy0, ox1, oy1 = dom_okno()
    cx = (ox0 + ox1) / 2
    plama(st, ox0 - 4, oy0 - 4, ox1 + 4, oy1 + 4, P_DOM - 0.006, (70, 52, 40))
    swiatlo_ = lerp(0.3, 1.0, lampa)
    st.put(J.wnetrze_dom_wb(True), cx, oy1 + 4, P_DOM - 0.005, w=max((ox1 - ox0) * 1.3, (oy1 - oy0 + 10) * 300 / 240), anchor=(0.5, 1.0),
           shadow=None,
           tint=(swiatlo_ * 0.9, swiatlo_ * 0.86, lerp(0.42, 0.8, lampa)))
    if lampa > 0:  # lampa w pokoju: ciepłe światło za szybą
        st.put(J.glow(), cx + 16, oy0 + 10, P_DOM - 0.004, w=170, anchor=(0.5, 0.5), mode="add", alpha=0.55 * lampa, shadow=None,
               tint=(1.0, 0.8, 0.5))
    st.put(J.dom_wb(False, True), x, y, P_DOM, w=wd, anchor=(0.5, 1.0), tint=BK_TN, shadow=(4, 6, 8, 0.3))
    st.put(J.okno_dom_wb(False), x, y, P_DOM, w=wd, anchor=(0.5, 1.0), tint=BK_TN, shadow=None, z=1)  # rama z krzyżem jak w oknach obok
    st.put(J.szyba_dom_wb(lampa > 0.5), x, y, P_DOM + 0.001, w=wd, anchor=(0.5, 1.0), shadow=None, tint=BK_TN if lampa < 0.5 else None)
    st.put(J.snieg_dom_wb(), x, y, P_DOM + 0.0015, w=wd, anchor=(0.5, 1.0), tint=BK_SNIEG, shadow=None)
    dx0, dy0, dx1, dy1 = dom_drzwi()
    st.put(J.drzwi_dom_wb(), dx0, dy1, P_DOM + 0.012, h=dy1 - dy0, anchor=(0.0, 1.0), tint=BK_TN, shadow=(2, 3, 4, 0.3))
    lx, ly = ark_pkt((760, 560), J.DOM_WB_DRZWI[2] + 24, J.DOM_WB_DRZWI[1] + 22, x, y, wd=wd)  # lampka przy drzwiach
    st.put(J.glow(), lx, ly, P_DOM + 0.002, w=90, anchor=(0.5, 0.5), mode="add", alpha=0.45, shadow=None, tint=(1.0, 0.85, 0.55))
    bk_dym(st, t)
    st.put(J.trawnik(), CX, 720, P.droga, w=2200, anchor=(0.5, 1.0), shadow=None, tint=BK_TN)
    st.put(J.zaspa(5, 2200, 120), CX, 574, P.droga + 0.001, w=2200, anchor=(0.5, 1.0), tint=BK_SNIEG, shadow=None)  # śnieg na trawniku
    if lampa > 0:  # ciepła plama światła z okna na śniegu
        st.put(J.glow(), cx + 30, BK_TRAWNIK_Y + 6, P.droga + 0.002, w=260, sy=0.35, anchor=(0.5, 0.5), mode="add", alpha=0.3 * lampa,
               shadow=None, tint=(1.0, 0.8, 0.5))
    for n, lx in enumerate((300, 980)):
        st.put(J.latarnia_wb(), lx, 616, P.droga + 0.006, h=360, anchor=(0.5, 1.0), sx=1 if n else -1, tint=BK_TN, shadow=(3, 4, 6, 0.3))
        if latarnie > 0:
            st.put(J.glow(), lx + (1 if n else -1) * 20, 262, P.droga + 0.007, w=190, anchor=(0.5, 0.5), mode="add", alpha=0.5 * latarnie,
                   shadow=None, tint=(1.0, 0.86, 0.6))
    rampa(st, bk(w, 0.6, 0.6))


def bk_kula(st, t, t0, dl=1.1):
    """Śnieżka ze zbocza wtacza się z lewej (hamuje w śniegu) i staje na trawniku; obrót z przebytej drogi."""
    a, b = BK_KULA_X
    f = ease_out(pr(t, t0, dl))
    x = lerp(a, b, f)
    rot = math.degrees((x - a) / BK_KULA_R)
    K.uk(st, t).put("śnieżka", J.sniezka(), x, BK_TRAWNIK_Y - BK_KULA_R + 6, P_BK_KULA, "rzecz", w=2 * BK_KULA_R / ZB_KULA_W, anchor=(0.5, 0.5),
                    rot=rot, tint=BK_SNIEG, shadow=(3, 5, 6, 0.35))
    if t0 < t < t0 + dl:  # pył śniegu spod kuli
        rnd = random.Random(int(t * 24))
        for _ in range(8):
            q = rnd.random()
            st.put(Z0.prop("kulka"), x - BK_KULA_R * (0.4 + q), BK_TRAWNIK_Y - 2 - 30 * q * rnd.random(), P_BK_KULA + 0.001, h=5 + 5 * (1 - q),
                   anchor=(0.5, 0.5), tint=(0.9, 0.92, 1.0), alpha=(1 - q) * (1 - f), shadow=None)


def bk_tabliczka(st, t, t0):
    """Tabliczka „#3” spada z góry i wbija się palikiem w śnieg (drży i staje); pył śniegu przy uderzeniu."""
    if t < t0:
        return
    f = pr(t, t0, 0.16)
    x, y = BK_TABL
    yy = lerp(y - 320, y, f * f)
    rot = 7 * math.sin((t - t0 - 0.16) * 26) * math.exp(-(t - t0 - 0.16) * 6) if f >= 1 else 0.0
    K.uk(st, t).put("tabliczka #3", J.tabliczka_palik("#3"), x, yy, P_BK_TABL, "rzecz", h=BK_TABL_H, anchor=(0.5, 1.0), rot=rot,
                    tint=(0.86, 0.86, 0.96), shadow=(3, 4, 5, 0.35))
    if f >= 1 and t < t0 + 0.6:
        g = pr(t, t0 + 0.16, 0.44)
        for e in (-1, 1):
            for j in range(3):
                st.put(Z0.prop("kulka"), x + e * (8 + 26 * g + 6 * j), y - 22 - 18 * math.sin(math.pi * g) * (1 - 0.25 * j), P_BK_TABL + 0.001,
                       h=6 + 3 * j, anchor=(0.5, 0.5), tint=(0.9, 0.92, 1.0), alpha=1 - g, shadow=None)


BK_W_DLON = -7  # siedząc ma oczy pod poprzeczką ramy okna; dłoń Warrena na parapecie: x względem środka okna (lewa szyba, obok obrączek)
BK_OBRACZKI = (-21, -14)  # obrączki na parapecie: x względem środka okna (lewa szyba, okno ma pół szerokości 27,6)


def bk_warren(st, t, t0):
    """Siwy Warren W5 od t0 wchodzi do okna z lewej (zza ściany domu; z prawej za oknem jest już niebo nad gankiem), siada
    przy parapecie i obraca się twarzą w lewo, ku trawnikowi; przednia dłoń kładzie się na parapecie."""
    ox0, oy0, ox1, oy1 = dom_okno()
    cx = (ox0 + ox1) / 2
    rzad(st, t, "w domu", P_DOM - 0.002)
    idzie = ease(pr(t, t0, 0.4))
    siada = ease(pr(t, t0 + 0.4, 0.2))
    reka = ease(pr(t, t0 + 0.5, 0.15))

    def przod(s_):
        if reka <= 0:
            return 20
        sp = spocz_dloni(s_, 20)
        cel = (cx + BK_W_DLON, oy1 - 3)
        return w_zasiegu(s_, (lerp(sp[0], cel[0], reka), lerp(sp[1], cel[1], reka)))

    sw = K.lalka(st, t, "Warren", "wb_warren5", lerp(cx - 66, cx + 16, idzie), BK_W_H, rzad="w domu", y=oy1 + 70 + 18 * siada,
                 flip=1 if siada <= 0 else -1,
                 hop=4 * (0 < idzie < 1), wejscie=False, przod=przod, tyl=10, tint=(1.0, 0.9, 0.8))
    plama(st, ox0, oy1 - 3, ox1, oy1 + 2, P_DOM - 0.0015, (120, 88, 64))  # parapet od środka (deska)
    return sw


def s_b_koniec(st, w, t, T):
    """PUENTA · skok (łącznik: śnieżka ze zbocza toczy się pod dom, z lewej) · ten sam dom zimą 2026 o zmierzchu, od
    1. klatki: śnieg pada, z komina idzie dym · »that house« śnieżka wtacza się z lewej i staje na trawniku · »third best«
    CIĘCIE: tabliczka „#3” wbija się w śnieg · »ever made« w oknie zapala się lampa, siwy Warren siada przy parapecie."""
    k = "b_koniec"
    t_th, t_3, t_ev = sl(k, "that"), sl(k, "third"), sl(k, "ever")
    ox0, oy0, ox1, oy1 = dom_okno()
    jazda = lambda t_: 1 - (1 - min(1.0, t_ / t_3)) ** 3  # noqa: E731  (od 1. klatki, najszybciej na początku)
    plany(st, t, k, (None, lambda t_: 610 + 50 * jazda(t_), lambda t_: 296 + 10 * jazda(t_), lambda t_: 1.3 + 0.16 * jazda(t_), P_DOM),
          ("third", 640, 400, 2.3, P_DOM), ("ever", (ox0 + ox1) / 2 - 10, (oy0 + oy1) / 2 + 14, BK_OKNO_M, P_DOM))
    lampa = ease(pr(t, t_ev + 0.15, 0.2))
    bk_sc(st, t, w, lampa, latarnie=ease(pr(t, 0.04, 0.2)) * (0.7 + 0.3 * (t > 0.16)))  # latarnie zapalają się (mrugnięcie)
    bk_kula(st, t, t_th - 0.1)
    bk_tabliczka(st, t, t_3 + 0.12)
    if t >= t_ev:
        sw = bk_warren(st, t, t_ev + 0.35)
        mrug(st, sw, t, t_ev + 1.2)
    bk_platki(st, t)
    koniec(st, w, t, extra=(0.96, 0.96, 1.04))


def s_obraczki(st, w, t, T):
    """Ciąg „b_koniec”: Warren przy parapecie · »top two« CIĘCIE: zbliżenie na parapet przy jego dłoni (obok dłoni leżą dwie
    obrączki) · »Wedding rings« obie obrączki błyskają; twarde cięcie zaraz po błysku (PAUZA_UJ)."""
    k = "obraczki"
    t_top, t_we = sl(k, "top"), sl(k, "wedding")
    ox0, oy0, ox1, oy1 = dom_okno()
    cx = (ox0 + ox1) / 2
    dojazd = lambda t_: 1 - (1 - min(1.0, t_ / t_top)) ** 3  # noqa: E731  od 1. klatki kamera dojeżdża do okna
    plany(st, t, k, (None, lambda t_: cx - 10 - 2 * dojazd(t_), lambda t_: (oy0 + oy1) / 2 + 14 - 4 * dojazd(t_),
                     lambda t_: BK_OKNO_M * (1.02 + 0.3 * dojazd(t_)), P_DOM),
          ("top", lambda t_: cx - 12, lambda t_: oy1 - 12, lambda t_: 6.2 + 0.5 * (1 - (1 - min(1.0, (t_ - t_top) / 2.0)) ** 2), P_DOM))
    bk_sc(st, t, w, 1.0)
    bk_kula(st, t, -5.0)
    bk_tabliczka(st, t, -5.0)
    sw = bk_warren(st, t, -5.0)
    mrug(st, sw, t, 0.5)
    ry = oy1 - 2.5
    for i, rx in enumerate(cx + d for d in BK_OBRACZKI):
        K.uk(st, t).put(f"obrączka {i + 1}", J.obraczka(i), rx, ry, P_DOM - 0.0013, "rzecz", w=7, anchor=(0.5, 1.0), shadow=(0.5, 0.8, 1, 0.4))
        b = _bump(t, t_we + 0.12 * i, 0.4)  # błysk: poświata i czteroramienna gwiazdka nad obrączką
        if b > 0:
            st.put(J.glow(), rx, ry - 2.5, P_DOM - 0.0012, w=26 * b, anchor=(0.5, 0.5), mode="add", alpha=0.9 * b, shadow=None, tint=(1.0, 0.9, 0.6))
            d = 9 * b
            st.line([(rx - d, ry - 3), (rx + d, ry - 3)], P_DOM - 0.0011, width=0.8, color=(255, 246, 210), alpha=b)
            st.line([(rx, ry - 3 - d), (rx, ry - 3 + d * 0.6)], P_DOM - 0.0011, width=0.8, color=(255, 246, 210), alpha=b)
    bk_platki(st, t, n=30)
    koniec(st, w, t, extra=(0.96, 0.96, 1.04))
