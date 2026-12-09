"""Ujęcia filmu NVIDIA (Prolog, Akt I i Akt II) — teatr papierowy 2.5D v2 (9.12.2026).

Wszystkie kadry zbudowane wg wzorca kanału („Warren Buffett”, „Joulupukki”):
- prawdziwe plany kamery (PP 1.04, PŚ 1.24–1.34, Z 1.44–1.62, D) z wózkiem bocznym i głębią ostrości (DOF),
- akcja od pierwszych 0,3 s bez sztucznego pompowania kamery, mruganie oczu (mrug), otwierane drzwi, papierowe pary i iskry,
- pełna ciągłość na cięciach „ciąg” i 0 gagów w scenach poważnych (zwolnienia_96, tokio_*).
"""
import math
import re

import uklad_nv as K
import zestaw_nv as J
from dane import HAK, kwestia, okno_kwestii, slowa_kwestii, slowa_nagrania, ujecia
from papier import CX, CY, H, W, back, clamp, ease, ease_out
from scena import (P, STOPY, dym, gwiazdki, iskry, kam, lerp, mrug, okrzyk, papiery_deszcz, para, plomien, podpis,
                   pr, sc_biuro08, sc_biuro96, sc_dennys93, sc_detal_nv1, sc_detal_wykres, sc_hala12,
                   sc_nasdaq99, sc_sequoia93, sc_stanford04, sc_sypialnia12, sc_tokio96, sc_toronto09,
                   slupek_pap, swiatlo, tabliczka_akcent, zawieszka_czas, zegar_na_nitce)

_UJ = {u[2]: u for u in ujecia()}


def _n(s):
    return re.sub(r"[^a-z0-9']", "", s.lower())


def sl(klucz, slowo, n=1):
    """Chwila (s od początku ujęcia) wypowiedzenia `slowo` z nagrania albo tempa rozpiski."""
    start, dl = okno_kwestii(_UJ[klucz][7], klucz in HAK)
    ws = [_n(s) for s in slowa_kwestii(kwestia(_UJ[klucz][7]))]
    cel = _n(slowa_kwestii(slowo)[0])
    trafy = [i for i, s in enumerate(ws) if s.startswith(cel)]
    if not trafy:
        return start + dl * 0.5
    i = trafy[min(n, len(trafy)) - 1]
    real = slowa_nagrania(_UJ[klucz][7])
    if real and len(real) == len(ws):
        return start + real[i]
    return start + dl * i / max(1, len(ws))


def po_kw(klucz, d=0.18):
    start, dl = okno_kwestii(_UJ[klucz][7], klucz in HAK)
    return start + dl + d


# ─── PROLOG: KURTYNA I HAK (2009 → 2012) ───

def s_kurtyna(st, w, t, T):
    """Kurtyna rozsuwa się na gabinet w Toronto 2009 · Hinton przy biurku z monitorem CRT pisze e-mail."""
    sc_toronto09(st, t)
    kam(st, t, 1, CX, CY + 6, lerp(1.04, 1.12, pr(t, 0, T)), pf=P.lalki)
    K.mebel(st, t, "biurko_tor", "biurko_lab", 660, h=180)
    K.na(st, t, "crt_tor", "monitor_crt", "biurko_tor", 0.58, h=118)
    szk = K.lalka(st, t, "hinton", "hinton", 510, h=320, flip=1, przod=22 + math.sin(t * 7) * 14, tyl=-8)
    mrug(st, szk, t, 1.4)
    swiatlo(st, w, t)


def s_hak_email(st, w, t, T):
    """Zbliżenie gabinet Toronto 2009 · Hinton naciska ENTER · na 'emailed' koperta FREE GPU? wylatuje w prawo."""
    sc_toronto09(st, t)
    kam(st, t, 2, lerp(590, 665, ease_out(pr(t, 0, T))), CY - 10, lerp(1.16, 1.30, ease_out(pr(t, 0, T))), pf=P.lalki)
    K.mebel(st, t, "biurko_tor", "biurko_lab", 660, h=180)
    st.put(J.rek("monitor_crt", tekst="1 FREE GPU?"), 685, STOPY - 180, P.rekwizyty - 0.01, h=118, anchor=(0.5, 1.0),
           shadow=(4, 5, 6, 0.35), z=0.05)
    t_send = sl("hak_email", "emailed")
    hit = pr(t, t_send, t_send + 0.35)
    szk = K.lalka(st, t, "hinton", "hinton", 510, h=320, flip=1,
                  przod=26 + math.sin(t * 14) * (18 if t < t_send else 2) + hit * 34, tyl=-10)
    mrug(st, szk, t, 2.2)
    zawieszka_czas(st, t, "Toronto, 2009", t0=0.0, trwanie=2.4, x=280)
    k_pop = ease_out(pr(t, 0.0, 0.45))
    if t < t_send:
        st.put(J.rek("koperta_gpu", tekst="FREE GPU?"), 685, lerp(590, 480, k_pop), P.rekwizyty + 0.01, h=72, rot=-6,
               shadow=(3, 5, 7, 0.35), z=0.35)
    else:
        k = ease(pr(t, t_send, min(T - 0.25, t_send + 1.4)))
        ex = lerp(700, 1460, k)
        ey = 435 - math.sin(k * math.pi) * 90
        st.put(J.rek("koperta_gpu", tekst="FREE GPU?"), ex, ey, P.rekwizyty + 0.01, h=86, rot=-14 * k,
               shadow=(4, 6, 8, 0.4), z=0.4)
    swiatlo(st, w, t)


def s_hak_dym(st, w, t, T):
    """Dymiące laboratorium Santa Clara 2009 · koperta wpada z lewej · ciężka pieczątka DENIED ją odrzuca."""
    sc_biuro08(st, t, czerwien=0.55)
    t_no = sl("hak_dym", "no")
    drg = 12.0 * max(0.0, 1.0 - abs(t - t_no) * 4.0) if t >= t_no else 0.0
    kam(st, t, 3, CX, CY + 6, lerp(1.04, 1.12, pr(t, 0, T)), pf=P.lalki, drg=drg)
    K.mebel(st, t, "biuro_hq", "biurko_lab", 660, h=180)
    for lx in (500, 660, 820):
        st.put(J.rek("laptop_dym"), lx, STOPY - 180, P.rekwizyty - 0.01, h=76, anchor=(0.5, 1.0),
               shadow=(3, 4, 6, 0.35), z=0.05)
        plomien(st, t, lx, STOPY - 210, h=46, seed=int(lx))
        dym(st, t, lx, STOPY - 248, skala=0.95, seed=int(lx))
    szk = K.lalka(st, t, "inzynier", "inzynier1", 435, h=312, flip=1, przod=30 + math.sin(t * 7) * 14, tyl=-12)
    mrug(st, szk, t, 1.6)
    if t < t_no:
        k = ease_out(pr(t, 0.0, min(t_no, 1.3)))
        st.put(J.rek("koperta_gpu", tekst="FREE GPU?"), lerp(-140, 660, k), 360 - math.sin(k * math.pi) * 40,
               P.rekwizyty + 0.005, h=86, rot=8 * (1 - k), shadow=(4, 6, 8, 0.4), z=0.35)
    else:
        k_out = ease(pr(t, t_no + 0.25, T - 0.2))
        st.put(J.rek("koperta_gpu", tekst="NO!"), lerp(660, -180, k_out), 360 - math.sin(k_out * math.pi) * 110,
               P.rekwizyty + 0.005, h=86, rot=-380 * k_out, shadow=(4, 6, 8, 0.4), z=0.35)
        k_st = back(pr(t, t_no, t_no + 0.28), 1.4)
        st.put(J.rek("pieczatka", tekst="DENIED"), 660, lerp(-120, 330, k_st), P.rekwizyty + 0.02, h=112, rot=-8,
               shadow=(5, 7, 9, 0.45), z=0.5)
        iskry(st, t, t_no + 0.15, 660, 350, seed=9, col=(1.0, 0.55, 0.4))
    swiatlo(st, w, t)


def s_hak_sypialnia(st, w, t, T):
    """Zimowa sypialnia Toronto 2012 · dwie karty GTX 580 ryczą w PC · śnieg topnieje za oknem · wirujący licznik."""
    top = pr(t, 0.3, T)
    sc_sypialnia12(st, t, topnieje=top)
    kam(st, t, 4, lerp(615, 665, pr(t, 0, T)), CY + 6, lerp(1.06, 1.16, pr(t, 0, T)), pf=P.lalki, drg=2.0 * top)
    K.mebel(st, t, "biurko_syp", "stolik_sypialnia", 720, h=180)
    szk = K.lalka(st, t, "alex", "alex", 480, h=314, flip=1, przod=38 + math.sin(t * 9) * 12, tyl=12)
    mrug(st, szk, t, 2.0)
    for idx, cx in enumerate((675, 790)):
        drg_c = math.sin(t * 42 + idx) * 2.5
        st.put(J.rek("karta_zielona", tekst="GTX 580"), cx + drg_c, STOPY - 180, P.rekwizyty - 0.005,
               h=68, anchor=(0.5, 1.0), rot=-6 if idx == 0 else 6, shadow=(3, 4, 6, 0.35), z=0.1)
    dym(st, t, 730, STOPY - 245, skala=0.95, seed=19)
    st.put(J.rek("licznik_prad"), 975, 345, P.rekwizyty, h=104, rot=t * 420, shadow=(4, 5, 6, 0.35), z=0.25)
    zawieszka_czas(st, t, "Toronto, 2012", t0=0.0, trwanie=2.3, x=280)
    okrzyk(st, t, "SO HOT!", 840, 210, po_kw("hak_sypialnia", -0.3), trwanie=1.2)
    swiatlo(st, w, t)


def s_hak_wykres(st, w, t, T):
    """Detal papierowego wykresu ImageNet 2012 · kartonowy słupek ALEXNET strzela w górę ponad gigantów."""
    sc_detal_wykres(st, t)
    t_sh = sl("hak_wykres", "shattered")
    drg = 10.0 * max(0.0, 1.0 - abs(t - t_sh) * 3.5) if t >= t_sh else 0.0
    kam(st, t, 5, CX, CY, lerp(1.04, 1.14, pr(t, 0, T)), pf=P.rekwizyty, drg=drg)
    for x, h0, lab in [(360, 155, "OLD AI"), (540, 175, "CPU LAB"), (720, 165, "GIANT")]:
        hh = lerp(34, h0, ease_out(pr(t, 0.0, 0.9)))
        st.put(slupek_pap(115, hh, (74, 108, 148), lab), x, 585, P.rekwizyty - 0.01, h=hh, anchor=(0.5, 1.0),
               shadow=(4, 6, 8, 0.35), z=0.1)
    k_g = back(pr(t, t_sh - 0.2, t_sh + 0.75), 1.4)
    hg = max(56.0, lerp(70, 440, k_g))
    st.put(slupek_pap(150, hg, J.NEON_ZIEL, "ALEXNET", "2012"), 930, 585, P.rekwizyty + 0.01, h=hg, anchor=(0.5, 1.0),
           shadow=(5, 7, 9, 0.4), z=0.25)
    iskry(st, t, t_sh + 0.15, 930, 170, seed=21, col=(0.5, 1.0, 0.55))
    zawieszka_czas(st, t, "ImageNet 2012", t0=0.0, trwanie=3.2, x=300)
    swiatlo(st, w, t)


def s_hak_pytanie(st, w, t, T):
    """Zbliżenie na Jensena w czarnej kurtce w hali Santa Clara · upuszcza marker · pieczątka NO + HOW?!"""
    sc_hala12(st, t, napis_tab="IMAGENET 2012", skresl="IMAGENET 2012", postep=1.0)
    kam(st, t, 6, CX, CY + 12, lerp(1.34, 1.48, pr(t, 0, T)), pf=P.lalki)
    t_ref = sl("hak_pytanie", "refused")
    szk = K.lalka(st, t, "jensen", "jensen", 600, h=330, flip=1,
                  przod=38 - 58 * ease(pr(t, t_ref, t_ref + 0.5)), tyl=-10)
    mrug(st, szk, t, 1.5)
    if t < t_ref + 0.15:
        K.rzecz_w_dloni(st, t, "flamaster", "flamaster", szk, h=30, rot=-20)
    else:
        kd = ease(pr(t, t_ref + 0.15, t_ref + 0.6))
        st.put(J.rek("flamaster"), 675, lerp(470, 680, kd), P.rekwizyty, h=30, rot=lerp(-20, 78, kd),
               shadow=(3, 4, 5, 0.35), z=0.2)
    k_no = back(pr(t, 0.2, 0.8), 1.3)
    st.put(J.rek("pieczatka", tekst="NO · $500"), 830, lerp(-80, 265, k_no), P.rekwizyty + 0.01, h=76,
           rot=7 * math.sin(t * 3), shadow=(4, 6, 8, 0.4), z=0.35)
    okrzyk(st, t, "HOW?!", 435, 220, sl("hak_pytanie", "ready"), trwanie=1.6, styl="zielony")
    swiatlo(st, w, t)


def s_hak_most(st, w, t, T):
    """Pomost w czasie do 1993 · nocna loża Denny's przy palmach Kalifornii · para z dzbanka kawy."""
    sc_dennys93(st, t, dzien=False)
    kam(st, t, 7, lerp(590, 640, pr(t, 0, T)), CY + 6, lerp(1.04, 1.12, pr(t, 0, T)), pf=P.lalki)
    K.mebel(st, t, "stolik_den", "blat_diner", 640, h=176)
    st.put(J.rek("dzbanek"), 665, STOPY - 176, P.rekwizyty - 0.01, h=74, anchor=(0.5, 1.0),
           shadow=(3, 4, 5, 0.35), z=0.05)
    st.put(J.rek("serwetka", tekst="3D CHIP"), lerp(280, 560, ease_out(pr(t, 0.0, 0.5))), STOPY - 176,
           P.rekwizyty, h=58, anchor=(0.5, 1.0), rot=-4, shadow=(3, 4, 5, 0.35), z=0.08)
    para(st, t, 665, STOPY - 252, P.rekwizyty, n=5, wys=95, szer=18, seed=31)
    K.lalka(st, t, "jensen_mlody", "jensen_mlody", 460, h=312, flip=1, przod=lerp(68, 14, ease_out(pr(t, 0.0, 0.55))) + math.sin(t * 4) * 6, tyl=-6)
    K.lalka(st, t, "malachowsky", "malachowsky", 815, h=312, flip=-1, przod=lerp(64, 12, ease_out(pr(t, 0.0, 0.55))) + math.cos(t * 3.8) * 6, tyl=-6)
    K.lalka(st, t, "priem", "priem", 955, h=310, flip=-1, przod=10 + math.sin(t * 4.5) * 6, tyl=-8)
    zawieszka_czas(st, t, "East San Jose, 1993", t0=0.0, trwanie=3.4, x=300)
    swiatlo(st, w, t)


# ─── AKT I: THREE STRANGERS AND A BROKEN SHAPE (1993–1997) ───

def s_dennys_trojka(st, w, t, T):
    """Ciąg 'hak_most': loża Denny's · trzech założycieli przy parującym dzbanku · podpisy i $40,000."""
    sc_dennys93(st, t, dzien=False)
    kam(st, t, 8, CX, CY + 12, lerp(1.12, 1.24, pr(t, 0, T)), pf=P.lalki)
    K.mebel(st, t, "stolik_den", "blat_diner", 640, h=176)
    st.put(J.rek("serwetka", tekst="3D CHIP"), 605, STOPY - 176, P.rekwizyty - 0.01, h=52, anchor=(0.5, 1.0),
           shadow=(2, 3, 4, 0.35), z=0.08)
    st.put(J.rek("dzbanek"), 735, STOPY - 176, P.rekwizyty - 0.01, h=70, anchor=(0.5, 1.0),
           shadow=(3, 4, 5, 0.35), z=0.08)
    para(st, t, 735, STOPY - 248, P.rekwizyty, n=5, wys=85, szer=16, seed=32)
    s1 = K.lalka(st, t, "jensen_mlody", "jensen_mlody", 455, h=314, flip=1, przod=26 + math.sin(t * 6) * 10, tyl=-6)
    s2 = K.lalka(st, t, "malachowsky", "malachowsky", 825, h=314, flip=-1, przod=22 + math.cos(t * 5) * 10, tyl=-6)
    K.lalka(st, t, "priem", "priem", 955, h=310, flip=-1, przod=16 + math.sin(t * 5.5) * 8, tyl=-8)
    mrug(st, s1, t, 1.1)
    mrug(st, s2, t, 2.3)
    podpis(st, t, "Jensen Huang", 440, 170, t0=sl("dennys_trojka", "Jensen"), trwanie=2.2)
    podpis(st, t, "Malachowsky & Priem", 885, 170, t0=sl("dennys_trojka", "Chris"), trwanie=2.2)
    okrzyk(st, t, "$40,000", 640, 250, sl("dennys_trojka", "40,000"), trwanie=1.6, styl="zielony")
    swiatlo(st, w, t)


def s_dennys_nazwa(st, w, t, T):
    """Detal pomiętej serwetki na zielonej macie · NVISION → INVIDIA → NVIDIA z rozbłyskiem szmaragdu."""
    sc_detal_nv1(st, t)
    kam(st, t, 9, CX, CY, lerp(1.06, 1.22, pr(t, 0, T)), pf=P.rekwizyty)
    t_inv = sl("dennys_nazwa", "invidia")
    txt = "NVISION" if t < t_inv - 0.4 else ("INVIDIA" if t < t_inv + 0.55 else "NVIDIA")
    sx_n = lerp(180, CX, ease_out(pr(t, 0.0, 0.48)))
    st.put(J.rek("serwetka", tekst=txt), sx_n, CY + 20, P.rekwizyty, h=330, rot=-4 + math.sin(t * 2) * 1.5,
           shadow=(6, 8, 12, 0.45), z=0.15)
    if t >= t_inv:
        k_bl = pr(t, t_inv, t_inv + 0.6)
        st.put(J.glow(J.NEON_ZIEL, 360), CX, CY + 20, P.rekwizyty + 0.01, h=320 * k_bl, mode="add",
               alpha=0.45 * k_bl, shadow=None, z=0.25)
        iskry(st, t, t_inv + 0.5, CX, CY + 20, seed=33, col=(0.55, 1.0, 0.55))
    swiatlo(st, w, t)


def s_dennys_wyjscie(st, w, t, T):
    """Loża Denny's · trójka biegnie w prawo · zaskoczona kelnerka z miną 'O' woła CHECK?!"""
    sc_dennys93(st, t, dzien=False)
    kam(st, t, 10, lerp(615, 665, pr(t, 0, T)), CY + 6, 1.06, pf=P.lalki)
    K.mebel(st, t, "stolik_den", "blat_diner", 540, h=176)
    st.put(J.rek("dzbanek"), 555 + math.sin(t * 26) * 4, STOPY - 176, P.rekwizyty - 0.01, h=70,
           anchor=(0.5, 1.0), shadow=(3, 4, 5, 0.35), z=0.08)
    mv = ease_out(pr(t, 0.0, T - 0.4))
    K.lalka(st, t, "jensen_mlody", "jensen_mlody", lerp(480, 1380, mv), h=312, flip=1, hop=abs(math.sin(t * 11)) * 14, przod=38, tyl=-22)
    K.lalka(st, t, "malachowsky", "malachowsky", lerp(620, 1460, mv), h=312, flip=1, hop=abs(math.sin(t * 11 + 1)) * 14, przod=34, tyl=-18)
    K.lalka(st, t, "priem", "priem", lerp(740, 1520, mv), h=310, flip=1, hop=abs(math.sin(t * 11 + 2)) * 14, przod=30, tyl=-16)
    K.lalka(st, t, "kelnerka", "kelnerka_o" if t > 1.2 else "kelnerka", lerp(210, 270, ease_out(pr(t, 0.0, 0.45))), h=304, flip=1,
            przod=52 * pr(t, 0.2, 1.5), tyl=15 * pr(t, 0.2, 1.5))
    okrzyk(st, t, "CHECK?!", 285, 220, po_kw("dennys_wyjscie", -0.2), trwanie=1.3)
    swiatlo(st, w, t)


def s_valentine_tel(st, w, t, T):
    """Gabinet Sequoia 1993 · Don Valentine przy mahoniowym biurku odbiera telefon · GIVE HIM MONEY!"""
    sc_sequoia93(st, t)
    kam(st, t, 11, CX + 30, CY + 10, lerp(1.12, 1.24, pr(t, 0, T)), pf=P.lalki)
    K.mebel(st, t, "biurko_seq", "biurko_mahon", 740, h=184)
    vx = lerp(1020, 770, ease_out(pr(t, 0.0, 0.48)))
    szk = K.lalka(st, t, "valentine", "valentine", vx, h=322, flip=-1, przod=62 * ease_out(pr(t, 0.0, 0.55)), tyl=-6)
    mrug(st, szk, t, 1.9)
    K.rzecz_w_dloni(st, t, "sluchawka", "sluchawka", szk, h=44, rot=20)
    podpis(st, t, "Don Valentine · Sequoia", 780, 165, t0=sl("valentine_tel", "Don"), trwanie=2.3)
    okrzyk(st, t, "GIVE HIM MONEY!", 480, 240, sl("valentine_tel", "called"), trwanie=2.0, styl="zielony")
    swiatlo(st, w, t)


def s_valentine_pitch(st, w, t, T):
    """Ciąg 'valentine_tel': młody Jensen wpada z lewej i potyka się, rozsypując kartki po biurze Sequoia."""
    sc_sequoia93(st, t)
    t_b = sl("valentine_pitch", "bombed")
    drg = 9.0 * max(0.0, 1.0 - abs(t - t_b) * 3.5) if t >= t_b else 0.0
    kam(st, t, 12, CX, CY + 6, lerp(1.04, 1.12, pr(t, 0, T)), pf=P.lalki, drg=drg)
    K.mebel(st, t, "biurko_seq", "biurko_mahon", 740, h=184)
    K.lalka(st, t, "valentine", "valentine", 770, h=322, flip=-1, przod=8, tyl=-6)
    jx = lerp(80, 440, ease_out(pr(t, 0.0, max(0.8, t_b))))
    lean = 18 * math.sin(pr(t, t_b, t_b + 0.6) * math.pi) if t >= t_b else 0.0
    szk_j = K.lalka(st, t, "jensen_mlody", "jensen_mlody", jx, h=312, flip=1, lean=lean,
                    hop=abs(math.sin(t * 10)) * 8 * (1 if t < t_b else 0), przod=58 if t >= t_b else 24, tyl=20 if t >= t_b else -8)
    if t >= t_b:
        gwiazdki(st, szk_j, t, k=max(0.0, 1.0 - (t - t_b) / 2.2))
        dt = t - t_b
        for k in range(6):
            kf = clamp((dt - k * 0.06) / 1.8)
            px = 470 + k * 42 + math.sin(kf * 7 + k) * 36
            py = lerp(340, 665 - (k % 2) * 14, ease(kf))
            st.put(J.rek("dokument", tekst="PLAN"), px, py, P.rekwizyty, h=56, rot=math.sin(kf * 8 + k) * 34,
                   shadow=(3, 4, 5, 0.35), z=0.2 + k * 0.01)
    swiatlo(st, w, t)


def s_valentine_grozba(st, w, t, T):
    """Zbliżenie (Z) na Sequoia · Valentine przesuwa czek $2 MILLION i grozi palcem DON'T LOSE IT!"""
    sc_sequoia93(st, t)
    kam(st, t, 13, 620, CY + 10, lerp(1.36, 1.48, pr(t, 0, T)), pf=P.lalki)
    K.mebel(st, t, "biurko_seq", "biurko_mahon", 740, h=184)
    t_w = sl("valentine_grozba", "warned")
    K.lalka(st, t, "jensen_mlody", "jensen_mlody", 450, h=312, flip=1, lean=-10 * pr(t, t_w, t_w + 0.35), przod=14, tyl=-10)
    szk_v = K.lalka(st, t, "valentine", "valentine", 770, h=322, flip=-1, przod=76 * ease_out(pr(t, t_w - 0.1, t_w + 0.35)) + 16, tyl=-6)
    mrug(st, szk_v, t, 1.2)
    cx = lerp(920, 560, ease_out(pr(t, 0.0, 0.65)))
    st.put(J.rek("czek", tekst="$2 MILLION"), cx, STOPY - 184, P.rekwizyty, h=66, anchor=(0.5, 1.0),
           shadow=(3, 4, 5, 0.35), z=0.15)
    okrzyk(st, t, "DON'T LOSE IT!", 640, 210, t_w, trwanie=1.8)
    swiatlo(st, w, t)


def s_nv1_porty(st, w, t, T):
    """Detal karty NV1 na zielonej macie · wpięte dwa pady Sega Saturn."""
    sc_detal_nv1(st, t)
    kam(st, t, 14, lerp(610, 680, pr(t, 0, T)), CY, lerp(1.08, 1.24, pr(t, 0, T)), pf=P.rekwizyty)
    st.put(J.rek("karta_nv1"), lerp(140, 610, ease_out(pr(t, 0.0, 0.48))), CY + 25, P.rekwizyty, h=295, rot=-2 + math.sin(t * 2) * 1.2,
           shadow=(6, 8, 12, 0.45), z=0.15)
    t_p = sl("nv1_porty", "Sega")
    k_in = ease_out(pr(t, t_p - 0.2, t_p + 0.7))
    for dy in (-48, 52):
        px = lerp(1180, 915, k_in)
        st.line([(px + 30, CY + 25 + dy), (1320, CY + 25 + dy + 25)], P.rekwizyty, width=8, color=(38, 40, 48), z=0.18)
        st.put(J.rek("cpu_box", tekst="PAD"), px, CY + 25 + dy, P.rekwizyty + 0.01, h=46, shadow=(3, 4, 6, 0.35), z=0.22)
    zawieszka_czas(st, t, "1995 · NV1", t0=0.0, trwanie=2.8, x=270)
    swiatlo(st, w, t)


def s_nv1_kwadraty(st, w, t, T):
    """Tablica NV1 · błyszczące zielone kwadraty QUAD układają się między Priemem a Malachowskym."""
    sc_detal_nv1(st, t)
    kam(st, t, 15, lerp(620, 660, pr(t, 0, T)), CY + 6, 1.06, pf=P.lalki)
    K.lalka(st, t, "priem", "priem", 270, h=312, flip=1, przod=34 + math.sin(t * 5) * 10, tyl=-6)
    K.lalka(st, t, "malachowsky", "malachowsky", 1010, h=312, flip=-1, przod=30 + math.cos(t * 4.5) * 10, tyl=-6)
    for idx in range(9):
        r, c = divmod(idx, 3)
        k_q = back(pr(t, idx * 0.14, idx * 0.14 + 0.45), 1.3)
        qx = 530 + c * 110
        qy = lerp(-80, 240 + r * 110, k_q)
        st.put(J.rek("kwadrat_qtm"), qx, qy, P.rekwizyty, h=92, rot=math.sin(t * 3 + idx) * 4,
               shadow=(4, 5, 7, 0.38), z=0.15)
    swiatlo(st, w, t)


def s_nv1_mlot(st, w, t, T):
    """Ciąg 'nv1_kwadraty': stalowy trójkąt DIRECTX spada z góry i rozgniata kwadraty · gwiazdki nad głowami."""
    sc_detal_nv1(st, t)
    t_hit = sl("nv1_mlot", "triangles")
    drg = 18.0 * max(0.0, 1.0 - abs(t - t_hit) * 3.0) if t >= t_hit else 0.0
    kam(st, t, 16, CX, CY + 6, lerp(1.06, 1.14, pr(t, 0, T)), pf=P.rekwizyty, drg=drg)
    sp = K.lalka(st, t, "priem", "priem", 270, h=312, flip=1, lean=-14 * pr(t, t_hit, t_hit + 0.3), przod=70 * pr(t, t_hit, t_hit + 0.3), tyl=40 * pr(t, t_hit, t_hit + 0.3))
    sm = K.lalka(st, t, "malachowsky", "malachowsky", 1010, h=312, flip=-1, lean=14 * pr(t, t_hit, t_hit + 0.3), przod=70 * pr(t, t_hit, t_hit + 0.3), tyl=40 * pr(t, t_hit, t_hit + 0.3))
    if t >= t_hit + 0.1:
        gk = max(0.0, 1.0 - (t - t_hit) / 2.4)
        gwiazdki(st, sp, t, k=gk)
        gwiazdki(st, sm, t, k=gk)
    for idx in range(9):
        r, c = divmod(idx, 3)
        qx0, qy0 = 530 + c * 110, 260 + r * 105
        if t < t_hit:
            st.put(J.rek("kwadrat_qtm"), qx0, qy0, P.rekwizyty - 0.01, h=90, shadow=(4, 5, 7, 0.35), z=0.1)
        else:
            dt = t - t_hit
            dx = (c - 1) * 260 + (idx % 2 * 2 - 1) * 70
            st.put(J.rek("kwadrat_qtm"), qx0 + dx * dt * 1.4, qy0 + 180 * dt * dt + (r - 1) * 90 * dt,
                   P.rekwizyty - 0.01, h=76, rot=dt * 420 * (1 if idx % 2 else -1), shadow=(3, 4, 6, 0.3), z=0.1)
    if t < 0.45:
        ty = lerp(-40, 210, ease_out(pr(t, 0.0, 0.45)))
    else:
        ty = lerp(210, 390, ease(pr(t, 0.45, max(0.85, t_hit))))
    st.put(J.rek("trojkat_dx", tekst="DIRECTX"), CX, ty, P.rekwizyty + 0.02, h=330, shadow=(6, 9, 12, 0.45), z=0.35)
    iskry(st, t, t_hit + 0.05, CX, 460, seed=41)
    swiatlo(st, w, t)


def s_nv1_polki(st, w, t, T):
    """Biuro Santa Clara 1996 · stos zwróconych pudełek NV1 · zegar 30 DAYS zjeżdża nad drzwiami."""
    sc_biuro96(st, t)
    kam(st, t, 17, CX, CY + 6, lerp(1.06, 1.12, pr(t, 0, T)), pf=P.lalki)
    szk = K.lalka(st, t, "jensen_mlody", "jensen_mlody", 360, h=314, flip=1, przod=18, tyl=-8)
    mrug(st, szk, t, 1.5)
    for idx in range(7):
        kf = back(pr(t, idx * 0.25, idx * 0.25 + 0.45), 1.1)
        px = 580 + (idx % 3) * 115
        py = lerp(-100, STOPY - 60 - (idx // 3) * 95, kf)
        st.put(J.rek("pudelko", tekst="NV1"), px, py, P.rekwizyty, h=110, rot=(idx - 3) * 6,
               shadow=(4, 6, 8, 0.35), z=0.1 + idx * 0.01)
    t_z = sl("nv1_polki", "dry")
    zegar_na_nitce(st, t, x=990, y=145, napis="30 DAYS" if t >= t_z - 0.4 else "90 DAYS", zjazd=back(pr(t, 0.2, 1.1), 1.2))
    zawieszka_czas(st, t, "Santa Clara, 1996", t0=0.0, trwanie=2.5, x=280)
    swiatlo(st, w, t)


def s_zwolnienia_96(st, w, t, T):
    """SCENA POWAŻNA (0 gagów) · drzwi biura otwierają się, pracownicy w ciszy wynoszą kartony w prawo."""
    dk = ease_out(pr(t, 0.0, 0.48))
    sc_biuro96(st, t, drzwi_k=dk)
    kam(st, t, 18, CX, CY + 6, lerp(1.06, 1.0, pr(t, 0, T)), pf=P.lalki)
    K.lalka(st, t, "jensen_mlody", "jensen_mlody", 240, h=314, flip=1, lean=4, przod=6, tyl=-6)
    zegar_na_nitce(st, t, x=1040, y=140, napis="30 DAYS")
    mv = ease_out(pr(t, 0.0, T))
    for idx, (key, x0) in enumerate([("inzynier1", 460), ("inzynier2", 640), ("malachowsky", 820)]):
        xx = lerp(x0, x0 + 520, mv)
        szk = K.lalka(st, t, f"out_{idx}", key, xx, h=310, flip=1, hop=abs(math.sin(t * 8.2 + idx)) * 9, przod=38, tyl=28)
        K.rzecz_w_dloni(st, t, f"karton_{idx}", "karton", szk, h=72)
    swiatlo(st, w, t, dim=0.88, extra=(0.90, 0.92, 0.98))


def s_tokio_wejscie(st, w, t, T):
    """SCENA POWAŻNA (0 gagów) · gabinet Shoji w Tokio 1996 · Jensen wchodzi z lewej z kontraktem NV2."""
    sc_tokio96(st, t, swit=False)
    kam(st, t, 19, CX, CY + 6, lerp(1.04, 1.12, pr(t, 0, T)), pf=P.lalki)
    K.mebel(st, t, "stol_tok", "stol_shoji", 640, h=124)
    K.lalka(st, t, "irimajiri", "irimajiri", 855, h=316, flip=-1, przod=10, tyl=-6)
    jx = lerp(120, 415, ease_out(pr(t, 0.0, 1.9)))
    szk = K.lalka(st, t, "jensen_mlody", "jensen_mlody", jx, h=314, flip=1, hop=abs(math.sin(t * 7)) * 6 * (1 if t < 1.9 else 0),
                  przod=26, tyl=-8)
    K.rzecz_w_dloni(st, t, "kontrakt_nv2", "dokument", szk, h=76, tekst="NV2")
    zawieszka_czas(st, t, "Tokyo, 1996", t0=0.0, trwanie=2.5, x=260)
    podpis(st, t, "Shoichiro Irimajiri · Sega", 870, 165, t0=sl("tokio_wejscie", "Shoichiro"), trwanie=2.3)
    swiatlo(st, w, t, dim=0.92)


def s_tokio_spowiedz(st, w, t, T):
    """Ciąg 'tokio_wejscie', SCENA POWAŻNA (0 gagów), PŚ · Jensen kładzie kontrakt NV2 na stole shoji."""
    sc_tokio96(st, t, swit=False)
    kam(st, t, 20, CX, CY + 12, lerp(1.24, 1.34, pr(t, 0, T)), pf=P.lalki)
    K.mebel(st, t, "stol_tok", "stol_shoji", 640, h=124)
    t_c = sl("tokio_spowiedz", "cancel")
    szk_j = K.lalka(st, t, "jensen_mlody", "jensen_mlody", 420, h=314, flip=1, lean=10 * pr(t, 0.0, 0.45),
                    przod=lerp(78, 18, ease_out(pr(t, 0.0, 0.5))) if t < t_c else lerp(18, 12, pr(t, t_c, t_c + 0.6)), tyl=-6)
    szk_i = K.lalka(st, t, "irimajiri", "irimajiri", 850, h=316, flip=-1, lean=-5 * pr(t, t_c, T), przod=14, tyl=-6)
    mrug(st, szk_j, t, 1.3)
    mrug(st, szk_i, t, 2.8)
    kx = lerp(220, 620, ease_out(pr(t, 0.0, 0.48)))
    st.put(J.rek("dokument", tekst="NV2"), kx, STOPY - 124, P.rekwizyty, h=96, anchor=(0.5, 1.0), rot=lerp(-18, -4, ease_out(pr(t, 0.0, 0.48))),
           shadow=(3, 4, 5, 0.35), z=0.15)
    swiatlo(st, w, t, dim=0.90)


def s_tokio_ratunek(st, w, t, T):
    """Ciąg 'tokio_spowiedz', SCENA POWAŻNA (0 gagów), Z · świt nad Tokio · Irimajiri podaje czek $5 MILLION."""
    sc_tokio96(st, t, swit=True)
    kam(st, t, 21, CX, CY + 14, lerp(1.36, 1.48, pr(t, 0, T)), pf=P.lalki)
    K.mebel(st, t, "stol_tok", "stol_shoji", 640, h=124)
    t_5 = sl("tokio_ratunek", "5")
    k_p = ease_out(pr(t, 0.0, 0.75))
    K.lalka(st, t, "jensen_mlody", "jensen_mlody", 425, h=314, flip=1, lean=6 * k_p, przod=28 + 20 * k_p, tyl=12)
    K.lalka(st, t, "irimajiri", "irimajiri", 845, h=316, flip=-1, lean=-10 * k_p, przod=34 + 18 * k_p, tyl=14)
    st.put(J.rek("czek", tekst="$5 MILLION"), lerp(900, 560, k_p), STOPY - 124, P.rekwizyty, h=74, anchor=(0.5, 1.0),
           shadow=(3, 4, 6, 0.35), z=0.2)
    swiatlo(st, w, t, dim=0.98)


def s_ikos_sejf(st, w, t, T):
    """Biuro Santa Clara 1996 · otwarty sejf $3M · szafa IKOS $1M zjeżdża z góry z hukiem."""
    sc_biuro96(st, t)
    t_m = sl("ikos_sejf", "IKOS")
    drg = 12.0 * max(0.0, 1.0 - abs(t - t_m) * 3.5) if t >= t_m else 0.0
    kam(st, t, 22, CX, CY + 6, lerp(1.04, 1.12, pr(t, 0, T)), pf=P.lalki, drg=drg)
    K.lalka(st, t, "jensen_mlody", "jensen_mlody", 270, h=314, flip=1, przod=42 * pr(t, 0.4, 1.2), tyl=-8)
    K.lalka(st, t, "inz1", "inzynier1", 435, h=310, flip=1, przod=24 + math.sin(t * 6) * 8, tyl=-8)
    st.put(J.rek("sejf_nv", tekst="$2M LEFT" if t >= t_m + 0.4 else "$3M CASH"), 560, STOPY, P.rekwizyty - 0.01,
           h=225, anchor=(0.5, 1.0), shadow=(5, 7, 9, 0.4), z=0.1)
    k_ik = back(pr(t, 0.0, 0.75), 1.3)
    st.put(J.rek("szafa_ikos"), 865, lerp(-60, STOPY, k_ik), P.rekwizyty + 0.01, h=335, anchor=(0.5, 1.0),
           shadow=(6, 8, 10, 0.42), z=0.25)
    if t >= t_m - 0.2:
        k_eat = ease(pr(t, t_m - 0.2, t_m + 0.55))
        st.put(J.rek("czek", tekst="$1 MILLION"), lerp(560, 825, k_eat), lerp(560, 510, k_eat), P.rekwizyty + 0.02,
               h=max(10.0, 62 * (1 - 0.7 * k_eat)), shadow=(3, 4, 5, 0.35), z=0.3)
    zegar_na_nitce(st, t, x=1065, y=140, napis="30 DAYS")
    swiatlo(st, w, t)


def s_ikos_wyscig(st, w, t, T):
    """Ciąg 'ikos_sejf': inżynier kursuje wokół szafy IKOS · licznik miesięcy skacze 1 → 9."""
    sc_biuro96(st, t)
    kam(st, t, 23, lerp(615, 665, pr(t, 0, T)), CY + 6, 1.08, pf=P.lalki)
    st.put(J.rek("szafa_ikos"), 865, STOPY, P.rekwizyty - 0.01, h=335, anchor=(0.5, 1.0), shadow=(6, 8, 10, 0.42), z=0.1)
    st.put(J.glow(J.NEON_ZIEL, 220), 865, 490, P.rekwizyty, h=220, mode="add", alpha=0.25 + 0.18 * math.sin(t * 18), shadow=None, z=0.15)
    x1 = 445 + math.sin(t * 3.8) * 140
    f1 = 1 if math.cos(t * 3.8) >= 0 else -1
    K.lalka(st, t, "inz1", "inzynier1", x1, h=310, flip=f1, hop=abs(math.sin(t * 12)) * 10, przod=38, tyl=-16)
    K.lalka(st, t, "jensen_mlody", "jensen_mlody", 270, h=314, flip=1, przod=46 + math.sin(t * 8) * 14, tyl=-8)
    mies = min(9, 1 + int(pr(t, 0.0, T - 0.6) * 9))
    tabliczka_akcent(st, f"MONTH {mies} / 9", 530, 200, styl="zielony", h=54)
    swiatlo(st, w, t)


def s_riva_premiera(st, w, t, T):
    """Detal karty RIVA 128 na zielonej macie · kolumna pudełek 1,000,000 SOLD."""
    sc_detal_nv1(st, t)
    kam(st, t, 24, CX, CY, lerp(1.04, 1.16, pr(t, 0, T)), pf=P.rekwizyty)
    k_r = back(pr(t, 0.0, 0.85), 1.3)
    st.put(J.rek("karta_zielona", tekst="RIVA 128"), lerp(-200, 460, k_r), CY + 40, P.rekwizyty + 0.01, h=195,
           rot=-3, shadow=(5, 7, 10, 0.42), z=0.2)
    t_m = sl("riva_premiera", "million")
    for idx in range(5):
        kp = back(pr(t, t_m - 0.3 + idx * 0.14, t_m + 0.25 + idx * 0.14), 1.2)
        st.put(J.rek("pudelko", tekst="RIVA 128"), 810 + (idx % 2) * 140, lerp(-120, 560 - (idx // 2) * 130, kp),
               P.rekwizyty, h=145, rot=(idx - 2) * 3, shadow=(4, 6, 8, 0.38), z=0.12 + idx * 0.01)
    zawieszka_czas(st, t, "August 1997 · 1,000,000 Sold", t0=0.0, trwanie=3.4, x=340)
    swiatlo(st, w, t)


def s_riva_przychod(st, w, t, T):
    """Detal papierowego wykresu 1997 · przychód skacze z $5.5M do $23.5M."""
    sc_detal_wykres(st, t)
    t_sk = sl("riva_przychod", "23.5")
    kam(st, t, 25, CX, CY, lerp(1.04, 1.14, pr(t, 0, T)), pf=P.rekwizyty)
    st.put(slupek_pap(145, 115, (86, 108, 138), "$5.5M", "BEFORE"), lerp(140, 440, ease_out(pr(t, 0.0, 0.45))),
           595, P.rekwizyty, h=115, anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.35), z=0.15)
    k_up = back(pr(t, 0.05, max(1.2, t_sk + 0.4)), 1.3)
    hh = max(56.0, lerp(115, 430, k_up))
    st.put(slupek_pap(165, hh, J.NEON_ZIEL, "$23.5M", "4 MONTHS"), 820, 595, P.rekwizyty + 0.01, h=hh,
           anchor=(0.5, 1.0), shadow=(5, 7, 10, 0.4), z=0.25)
    iskry(st, t, t_sk, 820, 175, seed=51, col=(0.55, 1.0, 0.55))
    swiatlo(st, w, t)


def s_riva_zegar(st, w, t, T):
    """PŚ w biurze Santa Clara · inżynier sięga wyłącznika zegara 30 DAYS · Jensen go powstrzymuje."""
    sc_biuro96(st, t)
    kam(st, t, 26, CX, CY - 10, lerp(1.22, 1.32, pr(t, 0, T)), pf=P.lalki)
    t_k = sl("riva_zegar", "thirty")
    K.lalka(st, t, "inzynier", "inzynier1", lerp(240, 510, ease_out(pr(t, 0.0, 0.5))), h=312, flip=1,
            przod=lerp(75, 15, pr(t, t_k - 0.2, t_k + 0.4)), tyl=-8)
    K.lalka(st, t, "jensen_mlody", "jensen_mlody", lerp(1040, 770, ease_out(pr(t, 0.0, 0.5))), h=314, flip=-1,
            przod=lerp(20, 82, pr(t, t_k - 0.3, t_k + 0.3)), tyl=-8)
    zy = lerp(-40, 230, ease_out(pr(t, 0.0, 0.45))) if t < t_k else lerp(230, 140, ease_out(pr(t, t_k, t_k + 0.5)))
    zegar_na_nitce(st, t, x=640, y=zy, napis="30 DAYS")
    okrzyk(st, t, "LEAVE IT ON!", 885, 220, t_k, trwanie=1.6, styl="zielony")
    swiatlo(st, w, t)


# ─── AKT II: THE ASSASSIN OF KINGS (1999–2005) ───

def s_ipo_dzwon(st, w, t, T):
    """Arena Nasdaq 22.01.1999 · NVDA $12 · dokument SEC S-1 $92.7M · kartki i iskry."""
    sc_nasdaq99(st, t)
    kam(st, t, 27, CX, CY + 6, lerp(1.04, 1.12, pr(t, 0, T)), pf=P.lalki)
    papiery_deszcz(st, t, P.lalki - 0.01, n=8, seed=60)
    K.lalka(st, t, "jensen_mlody", "jensen_mlody", 460, h=314, flip=1, przod=70 + math.sin(t * 10) * 14, tyl=50)
    K.lalka(st, t, "malachowsky", "malachowsky", 820, h=314, flip=-1, przod=65 + math.cos(t * 9) * 14, tyl=45)
    st.put(J.rek("bilet_ipo", tekst="$12"), 640, lerp(-80, 320, back(pr(t, 0.2, 0.9), 1.3)), P.rekwizyty + 0.01,
           h=112, shadow=(4, 6, 8, 0.4), z=0.25)
    st.put(J.rek("dokument", tekst="$92.7M S-1"), 980, lerp(-100, 440, back(pr(t, 1.4, 2.2), 1.2)), P.rekwizyty,
           h=140, rot=6, shadow=(4, 6, 8, 0.4), z=0.2)
    zawieszka_czas(st, t, "January 22, 1999 · Nasdaq", t0=0.0, trwanie=3.0, x=320)
    iskry(st, t, 0.7, 640, 280, seed=61, col=(0.55, 1.0, 0.55))
    swiatlo(st, w, t)


def s_sega_sprzedaz(st, w, t, T):
    """Gabinet Tokio o świcie · Irimajiri sprzedaje akcje ($5M -> $15M) · słupek NVDA strzela w górę."""
    sc_tokio96(st, t, swit=True)
    kam(st, t, 28, CX, CY + 6, lerp(1.06, 1.14, pr(t, 0, T)), pf=P.lalki)
    K.mebel(st, t, "stol_tok", "stol_shoji", 560, h=124)
    t_e = sl("sega_sprzedaz", "early")
    ix = lerp(520, 1280, ease_out(pr(t, 0.0, T - 0.4)))
    szk = K.lalka(st, t, "irimajiri", "irimajiri", ix, h=314, flip=1, hop=abs(math.sin(t * 9)) * 7, przod=36, tyl=-6)
    K.rzecz_w_dloni(st, t, "kwit15", "czek", szk, h=58, tekst="$5M -> $15M")
    hh = max(56.0, lerp(110, 440, ease_out(pr(t, 0.0, T * 0.65))))
    st.put(slupek_pap(110, hh, J.NEON_ZIEL, "NVDA"), 920, 565, P.wzgorza, h=hh, anchor=(0.5, 1.0),
           shadow=(4, 6, 8, 0.35), z=0.02)
    okrzyk(st, t, "OOPS!", 920, 175, t_e, trwanie=1.5)
    swiatlo(st, w, t)


def s_geforce_gpu(st, w, t, T):
    """Detal na zielonej macie 1999 · zmęczony CPU podaje trójkąt 3D MATH karcie GEFORCE 256 (pierwsze GPU)."""
    sc_detal_nv1(st, t)
    kam(st, t, 29, CX, CY, lerp(1.04, 1.16, pr(t, 0, T)), pf=P.rekwizyty)
    t_g = sl("geforce_gpu", "GPU")
    st.put(J.rek("cpu_box", tekst="CPU"), 420 + math.sin(t * 24) * (4 if t < t_g else 0), 535, P.rekwizyty,
           h=145, shadow=(4, 6, 8, 0.38), z=0.15)
    k_in = back(pr(t, 0.3, max(1.2, t_g + 0.3)), 1.3)
    st.put(J.rek("karta_zielona", tekst="GEFORCE 256"), lerp(1400, 820, k_in), 500, P.rekwizyty + 0.01,
           h=160, shadow=(5, 7, 10, 0.42), z=0.25)
    k_mv = ease(pr(t, t_g, t_g + 0.9))
    st.put(J.rek("trojkat_dx", tekst="3D MATH"), lerp(420, 820, k_mv), lerp(360, 315, k_mv) - math.sin(k_mv * math.pi) * 90,
           P.rekwizyty + 0.02, h=165, shadow=(5, 7, 10, 0.42), z=0.35)
    zawieszka_czas(st, t, "1999 · First GPU", t0=0.0, trwanie=2.8, x=280)
    swiatlo(st, w, t)


def s_dfx_krol(st, w, t, T):
    """Arena targów 3D 1999 · Król 3dfx Voodoo na podium · po lewej młody Jensen."""
    sc_nasdaq99(st, t)
    kam(st, t, 30, lerp(680, 620, pr(t, 0, T)), CY + 6, 1.06, pf=P.lalki)
    K.mebel(st, t, "pod_dfx", "podium_targi", lerp(1180, 880, ease_out(pr(t, 0.0, 0.48))), h=205)
    K.lalka(st, t, "dfx_krol", "dfx_krol", lerp(1180, 880, ease_out(pr(t, 0.0, 0.48))), h=328, y=STOPY - 195, flip=-1, przod=52 + math.sin(t * 4) * 14, tyl=40)
    K.lalka(st, t, "jensen_mlody", "jensen_mlody", 340, h=312, flip=1, przod=22 + math.sin(t * 6) * 8, tyl=-6)
    podpis(st, t, "3dfx · King of Voodoo", 880, 120, t0=sl("dfx_krol", "3dfx"), trwanie=2.4)
    swiatlo(st, w, t)


def s_dfx_wyscig(st, w, t, T):
    """Ciąg 'dfx_krol': co 6 miesięcy lecą pudełka 6 MONTHS · podium 3dfx trzęsie się i pęka."""
    sc_nasdaq99(st, t)
    t_st = sl("dfx_wyscig", "stumbled")
    drg = 8.0 * pr(t, t_st, T)
    kam(st, t, 31, CX, CY + 6, lerp(1.06, 1.14, pr(t, 0, T)), pf=P.lalki, drg=drg * 0.4)
    K.mebel(st, t, "pod_dfx", "podium_targi", 880 + math.sin(t * 32) * drg, h=205)
    sk = K.lalka(st, t, "dfx_krol", "dfx_krol", 880 + math.sin(t * 32) * drg, h=328, y=STOPY - 195, flip=-1,
                 lean=14 * pr(t, t_st, T), przod=60, tyl=50)
    if t >= t_st + 0.15:
        gwiazdki(st, sk, t, k=pr(t, t_st + 0.15, t_st + 0.5))
    K.lalka(st, t, "jensen_mlody", "jensen_mlody", 320, h=312, flip=1, przod=48 + math.sin(t * 14) * 20, tyl=-10)
    for idx in range(4):
        kf = clamp((t - idx * 0.65) / 1.1)
        if 0 <= kf < 1:
            st.put(J.rek("pudelko", tekst="6 MONTHS"), lerp(380, 820, kf), 440 - math.sin(kf * math.pi) * 120,
                   P.rekwizyty + 0.01, h=110, rot=kf * 180, shadow=(4, 5, 7, 0.35), z=0.25)
    swiatlo(st, w, t)


def s_dfx_korona(st, w, t, T):
    """Ciąg 'dfx_wyscig': grudzień 2000 · korona Voodoo spada na umowę $70 MILLION."""
    sc_nasdaq99(st, t)
    t_70 = sl("dfx_korona", "70")
    drg = 12.0 * max(0.0, 1.0 - abs(t - t_70) * 3.5) if t >= t_70 else 0.0
    kam(st, t, 32, CX, CY + 6, lerp(1.06, 1.16, pr(t, 0, T)), pf=P.lalki, drg=drg)
    K.mebel(st, t, "stol_um", "biurko_lab", 640, h=176)
    K.lalka(st, t, "jensen_mlody", "jensen_mlody", 340, h=314, flip=1, przod=38, tyl=-6)
    K.lalka(st, t, "dfx_krol", "dfx_krol", lerp(880, 1380, ease(pr(t, 0.3, T - 0.5))), h=320, flip=1, przod=20, tyl=10)
    st.put(J.rek("czek", tekst="$70 MILLION"), 640, STOPY - 176, P.rekwizyty, h=74, anchor=(0.5, 1.0),
           shadow=(3, 4, 6, 0.35), z=0.15)
    k_kor = ease(pr(t, 0.0, 0.75))
    st.put(J.rek("korona"), 640, lerp(-40, STOPY - 245, k_kor), P.rekwizyty + 0.02, h=96, rot=lerp(0, 22, k_kor),
           shadow=(4, 6, 8, 0.4), z=0.3)
    st.put(J.glow(J.NEON_ZIEL, 480), 640, 380, P.rekwizyty + 0.03, h=460, mode="add", alpha=0.28 * k_kor, shadow=None, z=0.35)
    iskry(st, t, t_70 + 0.1, 640, 440, seed=65)
    zawieszka_czas(st, t, "December 2000", t0=0.0, trwanie=2.5, x=260)
    swiatlo(st, w, t)


def s_priem_odchodzi(st, w, t, T):
    """Biuro Santa Clara · Curtis Priem oddaje akcje do pudła CHARITY i odchodzi w lewo."""
    sc_biuro96(st, t)
    kam(st, t, 33, CX, CY + 6, lerp(1.06, 1.0, pr(t, 0, T)), pf=P.lalki)
    st.put(J.rek("karton_charity"), 760, STOPY, P.rekwizyty, h=136, anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.38), z=0.15)
    t_a = sl("priem_odchodzi", "away")
    px = lerp(700, 120, ease_out(pr(t, 0.0, T * 0.75)))
    K.lalka(st, t, "priem", "priem", px, h=312, flip=-1, hop=abs(math.sin(t * 9)) * 10, przod=65, tyl=-6)
    zegar_na_nitce(st, t, x=1040, y=145, napis="30 DAYS")
    okrzyk(st, t, "BYE!", px, 210, t_a - 0.6, trwanie=1.4, styl="zielony")
    swiatlo(st, w, t)


def s_stanford_buck(st, w, t, T):
    """Sala Stanforda 2004 · Ian Buck przy biurku z kartami GPU przed zieloną tablicą kredową BrookGPU."""
    sc_stanford04(st, t)
    kam(st, t, 34, CX, CY + 6, lerp(1.04, 1.12, pr(t, 0, T)), pf=P.lalki)
    K.mebel(st, t, "stolik_st", "stolik_sypialnia", 740, h=176)
    szk = K.lalka(st, t, "buck", "buck", lerp(260, 500, ease_out(pr(t, 0.0, 0.48))), h=312, flip=1, przod=38 + math.sin(t * 6) * 14, tyl=-6)
    mrug(st, szk, t, 1.8)
    k_g = ease_out(pr(t, 0.0, 0.48))
    for idx in range(3):
        st.put(J.rek("karta_zielona", tekst="GPU"), 680 + idx * 65, lerp(-80, STOPY - 176 - idx * 14, k_g),
               P.rekwizyty, h=64, anchor=(0.5, 1.0), rot=-8 + idx * 6, shadow=(3, 4, 5, 0.35), z=0.1 + idx * 0.01)
    zawieszka_czas(st, t, "Stanford, 2004", t0=0.0, trwanie=2.5, x=260)
    podpis(st, t, "Ian Buck · PhD Student", 510, 175, t0=sl("stanford_buck", "Ian"), trwanie=2.3)
    swiatlo(st, w, t)


def s_stanford_haki(st, w, t, T):
    """Zbliżenie PŚ na tablicę BrookGPU · papierowe kartoniki równań fizyki przemykają do karty PIXEL HACK."""
    sc_stanford04(st, t)
    kam(st, t, 35, 650, CY - 10, lerp(1.24, 1.34, pr(t, 0, T)), pf=P.lalki)
    K.lalka(st, t, "buck", "buck", 505, h=312, flip=1, lean=-4 * math.sin(t * 4), przod=54, tyl=-6)
    for idx, txt in enumerate(["E=mc2", "F=ma", "SIN(X)"]):
        kf = (t * 0.55 + idx * 0.33) % 1.0
        tabliczka_akcent(st, txt, lerp(560, 860, kf), 340 - math.sin(kf * math.pi) * 65, styl="zielony", h=44, z=0.25)
    st.put(J.rek("karta_zielona", tekst="PIXEL HACK"), 880, 420, P.rekwizyty + 0.02, h=90,
           shadow=(4, 6, 8, 0.38), z=0.3)
    swiatlo(st, w, t)


def s_buck_rekrutacja(st, w, t, T):
    """Ciąg 'stanford_haki': Jensen wchodzi z lewej W SKÓRZANEJ KURTCE, ściska dłoń Bucka, wychodzą w prawo."""
    sc_stanford04(st, t)
    kam(st, t, 36, lerp(615, 680, pr(t, 0, T)), CY + 6, 1.06, pf=P.lalki)
    t_p = sl("buck_rekrutacja", "pitched")
    if t < t_p:
        jx = lerp(240, 440, ease_out(pr(t, 0.0, 0.55)))
        bx = 560
    else:
        mv = ease_out(pr(t, t_p, T - 0.3))
        jx = lerp(440, 1240, mv)
        bx = lerp(560, 1360, mv)
    K.lalka(st, t, "jensen", "jensen", jx, h=318, flip=1, hop=abs(math.sin(t * 8)) * 7, przod=46, tyl=-8)
    K.lalka(st, t, "buck", "buck", bx, h=312, flip=-1 if t < t_p else 1, hop=abs(math.sin(t * 8 + 1)) * 7 * (1 if t >= t_p else 0),
            przod=46, tyl=-8)
    okrzyk(st, t, "CRAZY?!", 680, 210, sl("buck_rekrutacja", "crazy"), trwanie=1.5)
    swiatlo(st, w, t)


def s_cuda_pomysl(st, w, t, T):
    """Laboratorium Santa Clara 2006 · Jensen i Buck wchodzą z lewej · na ekranie rozbłyska CUDA ENGINE · FREE."""
    sc_biuro08(st, t)
    kam(st, t, 37, CX, CY + 6, lerp(1.04, 1.14, pr(t, 0, T)), pf=P.lalki)
    t_f = sl("cuda_pomysl", "free")
    k_in = ease_out(pr(t, 0.0, 1.3))
    K.lalka(st, t, "jensen", "jensen", lerp(120, 440, k_in), h=318, flip=1, przod=54 * pr(t, 1.0, 1.8), tyl=-6)
    K.lalka(st, t, "buck", "buck", lerp(20, 300, k_in), h=312, flip=1, przod=34, tyl=-6)
    k_glow = back(pr(t, max(0.4, t_f - 0.6), t_f + 0.35), 1.3)
    tabliczka_akcent(st, "CUDA ENGINE · FREE", 730, 290, styl="zielony", h=max(16.0, 74 * k_glow), z=0.2)
    st.put(J.glow(J.NEON_ZIEL, 360), 730, 290, P.rekwizyty + 0.01, h=320, mode="add", alpha=0.35 * k_glow, shadow=None, z=0.25)
    swiatlo(st, w, t)
