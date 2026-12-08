"""Ujęcia filmu NVIDIA (Prolog, Akt I i Akt II) — teatr papierowy 2.5D, zasady z 8.12.2026.

Każde ujęcie ma:
- listę elementów z opisu i kwestii w docstringu (Wytyczne 0),
- ciągłą kamerę bez cięć w środku ujęcia (Rytm 8.12),
- akcję od pierwszych 0,3 s i równomierny ruch (Wytyczne 1.35),
- ciągłość lalek na cięciach „ciag” (kontrola_ciaglosci.py),
- sceny poważne (zwolnienia_96, tokio_*) w 100 % bez gagów.
"""
import math
import re

import uklad_nv as K
import zestaw_nv as J
from dane import HAK, kwestia, okno_kwestii, slowa_kwestii, slowa_nagrania, ujecia
from papier import CX, CY, H, W, back, clamp, ease, ease_out
from scena import (P, STOPY, _baner, _slupek, dym, iskry, kam, lerp, okrzyk, podpis, pr,
                   sc_biuro08, sc_biuro96, sc_dennys93, sc_detal_nv1, sc_detal_wykres, sc_hala12,
                   sc_nasdaq99, sc_sequoia93, sc_stanford04, sc_sypialnia12, sc_tokio96, sc_toronto09,
                   swiatlo, zawieszka_czas, zegar_na_nitce)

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
    """Kurtyna rozsuwa się na gabinet w Toronto 2009 · profesor przy biurku z monitorem CRT · sięga klawiatury."""
    sc_toronto09(st, t)
    kam(st, t, 1, CX, CY, lerp(1.02, 1.08, pr(t, 0, T)))
    K.mebel(st, t, "biurko_tor", "biurko_lab", 640, h=175)
    st.put(J.rek("monitor_crt", tekst="TO: NVIDIA"), 690, STOPY - 175, P.rekwizyty - 0.01, h=116, anchor=(0.5, 1.0), z=0.05)
    K.lalka(st, t, "hinton", "hinton", 545, h=305, flip=1, przod=14 + math.sin(t * 4) * 12, tyl=-8)
    swiatlo(st, w, t)


def s_hak_email(st, w, t, T):
    """Zbliżenie gabinet Toronto 2009 · profesor klika ENTER · na 'one' koperta FREE GPU? leci w prawo za kadr."""
    sc_toronto09(st, t)
    kam(st, t, 2, lerp(615, 675, pr(t, 0, T)), CY - 25, lerp(1.16, 1.24, pr(t, 0, T)))
    K.mebel(st, t, "biurko_tor", "biurko_lab", 640, h=175)
    st.put(J.rek("monitor_crt", tekst="1 FREE GPU?"), 690, STOPY - 175, P.rekwizyty - 0.01, h=116, anchor=(0.5, 1.0), z=0.05)
    t_send = sl("hak_email", "emailed")
    hit = pr(t, t_send, t_send + 0.35)
    K.lalka(st, t, "hinton", "hinton", 545, h=305, flip=1,
            przod=22 + math.sin(t * 14) * (16 if t < t_send else 2) + hit * 32, tyl=-10)
    zawieszka_czas(st, t, "TORONTO, 2009", t0=0.0, trwanie=2.3, x=260)
    if t >= t_send:
        k = ease(pr(t, t_send, min(T - 0.3, t_send + 1.4)))
        ex = lerp(700, 1460, k)
        ey = 430 - math.sin(k * math.pi) * 90
        st.put(J.rek("koperta_gpu", tekst="FREE GPU?"), ex, ey, P.rekwizyty + 0.01, h=84, rot=-14 * k, z=0.4)
    swiatlo(st, w, t)


def s_hak_dym(st, w, t, T):
    """Dymiące biuro Santa Clara 2009 · koperta wpada z lewej · na 'no' czerwona pieczątka DENIED wali w monitor."""
    sc_biuro08(st, t, czerwien=0.65)
    t_no = sl("hak_dym", "no")
    drg = 12.0 * max(0.0, 1.0 - abs(t - t_no) * 4.0) if t >= t_no else 0.0
    kam(st, t, 3, CX, CY, lerp(1.0, 1.08, pr(t, 0, T)), drg=drg)
    K.mebel(st, t, "biuro_hq", "biurko_lab", 640, h=175)
    for lx in (470, 640, 810):
        st.put(J.rek("laptop_dym"), lx, STOPY - 175, P.rekwizyty - 0.01, h=74, anchor=(0.5, 1.0), z=0.05)
        dym(st, t, lx, STOPY - 245, skala=1.0, seed=int(lx))
    K.lalka(st, t, "inzynier", "inzynier1", 520, h=295, flip=1, przod=30 + math.sin(t * 7) * 14, tyl=-12)
    # koperta wpada z lewej (kierunek przez cięcie!) i zostaje odbita w lewo na 'no'
    if t < t_no:
        k = ease_out(pr(t, 0.0, min(t_no, 1.3)))
        st.put(J.rek("koperta_gpu", tekst="FREE GPU?"), lerp(-140, 640, k), 360 - math.sin(k * math.pi) * 40,
               P.rekwizyty + 0.005, h=86, rot=8 * (1 - k), z=0.35)
    else:
        k_out = ease(pr(t, t_no + 0.25, T - 0.2))
        st.put(J.rek("koperta_gpu", tekst="NO!"), lerp(640, -180, k_out), 360 - math.sin(k_out * math.pi) * 110,
               P.rekwizyty + 0.005, h=86, rot=-380 * k_out, z=0.35)
        k_st = back(pr(t, t_no, t_no + 0.28), 1.4)
        st.put(J.rek("pieczatka", tekst="DENIED"), 640, lerp(-120, 330, k_st), P.rekwizyty + 0.02, h=110, rot=-8, z=0.5)
        iskry(st, t, t_no + 0.15, 640, 350, seed=9, col=(255, 100, 80))
    swiatlo(st, w, t)


def s_hak_sypialnia(st, w, t, T):
    """Zimowa sypialnia Toronto 2012 · dwie zielone GTX 580 ryczą w PC · śnieg topnieje · licznik prądu wiruje."""
    top = pr(t, 0.4, T)
    sc_sypialnia12(st, t, topnieje=top)
    kam(st, t, 4, lerp(610, 660, pr(t, 0, T)), CY, lerp(1.02, 1.12, pr(t, 0, T)), drg=2.5 * top)
    K.mebel(st, t, "biurko_syp", "stolik_sypialnia", 720, h=175)
    K.lalka(st, t, "alex", "alex", 540, h=298, flip=1, przod=34 + math.sin(t * 9) * 10, tyl=12)
    # dwie świecące karty GTX 580 na biurku
    for idx, cx in enumerate((675, 790)):
        drg_c = math.sin(t * 42 + idx) * 2.5
        st.put(J.rek("karta_zielona", tekst="GTX 580"), cx + drg_c, STOPY - 175, P.rekwizyty - 0.005,
               h=66, anchor=(0.5, 1.0), rot=-6 if idx == 0 else 6, z=0.1)
    dym(st, t, 730, STOPY - 240, skala=0.95, seed=19)
    # wirujący licznik prądu na ścianie
    st.put(J.rek("licznik_prad"), 975, 345, P.rekwizyty, h=104, rot=t * 420, z=0.25)
    zawieszka_czas(st, t, "TORONTO, 2012", t0=0.0, trwanie=2.3, x=260)
    okrzyk(st, t, "SO HOT!", 840, 260, po_kw("hak_sypialnia", -0.3), trwanie=1.2)
    swiatlo(st, w, t)


def s_hak_wykres(st, w, t, T):
    """Detal wykresu ImageNet 2012 · słupki rywali stoją nisko · zielony słupek ALEXNET strzela w górę."""
    sc_detal_wykres(st, t)
    t_sh = sl("hak_wykres", "shattered")
    drg = 10.0 * max(0.0, 1.0 - abs(t - t_sh) * 3.5) if t >= t_sh else 0.0
    kam(st, t, 5, CX, CY, lerp(1.0, 1.07, pr(t, 0, T)), drg=drg)
    # 3 niebieskie słupki gigantów
    for x, h0, lab in [(360, 155, "OLD AI"), (540, 175, "CPU LAB"), (720, 165, "GIANT")]:
        hh = lerp(24, h0, ease_out(pr(t, 0.0, 0.9)))
        st.put(_slupek(110, hh, (66, 98, 138), lab), x, 585, P.rekwizyty - 0.01, h=hh, anchor=(0.5, 1.0), z=0.1)
    # zielony słupek ALEXNET strzela pod sufit
    k_g = back(pr(t, t_sh - 0.2, t_sh + 0.75), 1.4)
    hg = max(32.0, lerp(70, 440, k_g))
    st.put(_slupek(145, hg, J.NEON_ZIEL, "ALEXNET", "2012"), 930, 585, P.rekwizyty + 0.01, h=hg, anchor=(0.5, 1.0), z=0.25)
    iskry(st, t, t_sh + 0.15, 930, 170, seed=21, col=J.NEON_ZIEL)
    zawieszka_czas(st, t, "IMAGENET 2012", t0=0.0, trwanie=3.2, x=300)
    swiatlo(st, w, t)


def s_hak_pytanie(st, w, t, T):
    """Zbliżenie na Jensena w czarnej kurtce przed wykresem · upuszcza marker · pieczątka NO + znak zapytania."""
    sc_hala12(st, t, napis_tab="IMAGENET 2012", skresl="IMAGENET 2012", postep=1.0)
    kam(st, t, 6, CX, CY - 20, lerp(1.08, 1.18, pr(t, 0, T)))
    t_ref = sl("hak_pytanie", "refused")
    szk = K.lalka(st, t, "jensen", "jensen", 620, h=320, flip=1,
                  przod=35 - 55 * ease(pr(t, t_ref, t_ref + 0.5)), tyl=-10)
    if t < t_ref + 0.15:
        K.rzecz_w_dloni(st, t, "flamaster", "flamaster", szk, h=30, rot=-20)
    else:
        kd = ease(pr(t, t_ref + 0.15, t_ref + 0.6))
        st.put(J.rek("flamaster"), 690, lerp(450, 665, kd), P.rekwizyty, h=30, rot=lerp(-20, 78, kd), z=0.2)
    # nad głową pieczątka NO + znak zapytania
    k_no = back(pr(t, 0.2, 0.8), 1.3)
    st.put(J.rek("pieczatka", tekst="NO · $500"), 840, lerp(-80, 230, k_no), P.rekwizyty + 0.01, h=76, rot=8 * math.sin(t * 3), z=0.35)
    okrzyk(st, t, "HOW?!", 430, 240, sl("hak_pytanie", "ready"), trwanie=1.6, col=(24, 34, 52), fg=J.NEON_ZIEL)
    swiatlo(st, w, t)


def s_hak_most(st, w, t, T):
    """Pomost w czasie do 1993 · neon baru Denny's rozbłyska · zawieszka EAST SAN JOSE, 1993 · para z kawy."""
    sc_dennys93(st, t, dzien=False)
    kam(st, t, 7, lerp(580, 640, pr(t, 0, T)), CY, lerp(1.0, 1.09, pr(t, 0, T)))
    K.mebel(st, t, "stolik_den", "blat_diner", 640, h=172)
    st.put(J.rek("dzbanek"), 665, STOPY - 172, P.rekwizyty - 0.01, h=74, anchor=(0.5, 1.0), z=0.05)
    dym(st, t, 665, STOPY - 245, skala=0.75, seed=31)
    K.lalka(st, t, "jensen_mlody", "jensen_mlody", 460, h=295, flip=1, przod=14 + math.sin(t * 4) * 6, tyl=-6)
    K.lalka(st, t, "malachowsky", "malachowsky", 815, h=295, flip=-1, przod=12 + math.cos(t * 3.8) * 6, tyl=-6)
    K.lalka(st, t, "priem", "priem", 955, h=296, flip=-1, przod=10 + math.sin(t * 4.5) * 6, tyl=-8)
    zawieszka_czas(st, t, "EAST SAN JOSE, 1993", t0=0.0, trwanie=3.4, x=300)
    swiatlo(st, w, t)


# ─── AKT I: THREE STRANGERS AND A BROKEN SHAPE (1993–1997) ───

def s_dennys_trojka(st, w, t, T):
    """Nocna loża Denny's 1993 · Jensen, Malachowsky i Priem nad serwetką · podpisy i $40,000."""
    sc_dennys93(st, t, dzien=False)
    kam(st, t, 8, CX, CY, lerp(1.04, 1.12, pr(t, 0, T)))
    K.mebel(st, t, "stolik_den", "blat_diner", 640, h=172)
    st.put(J.rek("serwetka", tekst="3D CHIP"), 610, STOPY - 172, P.rekwizyty - 0.01, h=52, anchor=(0.5, 1.0), z=0.08)
    st.put(J.rek("dzbanek"), 735, STOPY - 172, P.rekwizyty - 0.01, h=70, anchor=(0.5, 1.0), z=0.08)
    dym(st, t, 735, STOPY - 242, skala=0.7, seed=32)
    K.lalka(st, t, "jensen_mlody", "jensen_mlody", 455, h=298, flip=1, przod=26 + math.sin(t * 6) * 10, tyl=-6)
    K.lalka(st, t, "malachowsky", "malachowsky", 825, h=298, flip=-1, przod=22 + math.cos(t * 5) * 10, tyl=-6)
    K.lalka(st, t, "priem", "priem", 955, h=296, flip=-1, przod=16 + math.sin(t * 5.5) * 8, tyl=-8)
    podpis(st, t, "Jensen Huang", 440, 175, t0=sl("dennys_trojka", "Jensen"), trwanie=2.2)
    podpis(st, t, "Malachowsky & Priem", 885, 175, t0=sl("dennys_trojka", "Chris"), trwanie=2.2)
    okrzyk(st, t, "$40,000", 640, 290, sl("dennys_trojka", "40,000"), trwanie=1.6, col=(226, 244, 224), fg=(26, 86, 44))
    swiatlo(st, w, t)


def s_dennys_nazwa(st, w, t, T):
    """Detal serwetki w Denny's · NVISION → INVIDIA → NVIDIA · kropla kawy barwi napis na szmaragdowo."""
    sc_detal_nv1(st, t)
    kam(st, t, 9, CX, CY, lerp(1.02, 1.14, pr(t, 0, T)))
    t_inv = sl("dennys_nazwa", "invidia")
    txt = "NVISION" if t < t_inv - 0.4 else ("INVIDIA" if t < t_inv + 0.55 else "NVIDIA")
    st.put(J.rek("serwetka", tekst=txt), CX, CY + 20, P.rekwizyty, h=330, rot=-4 + math.sin(t * 2) * 1.5, z=0.15)
    # kropla kawy / szmaragdowego blasku
    if t >= t_inv:
        k_bl = pr(t, t_inv, t_inv + 0.6)
        st.put(J.glow(J.NEON_ZIEL, 360), CX, CY + 20, P.rekwizyty + 0.01, h=320 * k_bl, alpha=0.42 * k_bl, z=0.25)
        iskry(st, t, t_inv + 0.5, CX, CY + 20, seed=33, col=J.NEON_ZIEL)
    swiatlo(st, w, t)


def s_dennys_wyjscie(st, w, t, T):
    """Loża Denny's · trójka zrywa się i wychodzi w prawo · kelnerka zastyga ze znakiem ?!"""
    sc_dennys93(st, t, dzien=False)
    kam(st, t, 10, lerp(620, 690, pr(t, 0, T)), CY, 1.03)
    K.mebel(st, t, "stolik_den", "blat_diner", 540, h=172)
    st.put(J.rek("dzbanek"), 555 + math.sin(t * 26) * 4, STOPY - 172, P.rekwizyty - 0.01, h=70, anchor=(0.5, 1.0), z=0.08)
    # trójka biegnie w prawo za kadr (kierunek ruchu od t=0!)
    mv = ease(pr(t, 0.1, T - 0.6))
    K.lalka(st, t, "jensen_mlody", "jensen_mlody", lerp(480, 1380, mv), h=298, flip=1, hop=abs(math.sin(t * 11)) * 12, przod=38, tyl=-22)
    K.lalka(st, t, "malachowsky", "malachowsky", lerp(620, 1460, mv), h=298, flip=1, hop=abs(math.sin(t * 11 + 1)) * 12, przod=34, tyl=-18)
    K.lalka(st, t, "priem", "priem", lerp(740, 1520, mv), h=296, flip=1, hop=abs(math.sin(t * 11 + 2)) * 12, przod=30, tyl=-16)
    K.lalka(st, t, "kelnerka", "kelnerka", 260, h=288, flip=1, przod=45 * pr(t, 1.2, 2.0), tyl=10)
    okrzyk(st, t, "CHECK?!", 280, 250, po_kw("dennys_wyjscie", -0.2), trwanie=1.3)
    swiatlo(st, w, t)


def s_valentine_tel(st, w, t, T):
    """Gabinet Sequoia 1993 · Don Valentine odbiera telefon od Wilfa Corrigana · dymek GIVE HIM MONEY!"""
    sc_sequoia93(st, t)
    kam(st, t, 11, CX, CY, lerp(1.02, 1.12, pr(t, 0, T)))
    K.mebel(st, t, "biurko_seq", "biurko_mahon", 740, h=180)
    szk = K.lalka(st, t, "valentine", "valentine", 770, h=312, flip=-1, przod=62 * ease_out(pr(t, 0.2, 0.9)), tyl=-6)
    K.rzecz_w_dloni(st, t, "sluchawka", "sluchawka", szk, h=44, rot=20)
    podpis(st, t, "Don Valentine · Sequoia", 780, 165, t0=sl("valentine_tel", "Don"), trwanie=2.3)
    okrzyk(st, t, "GIVE HIM MONEY!", 470, 255, sl("valentine_tel", "called"), trwanie=2.0, col=(226, 244, 224), fg=(26, 86, 44))
    swiatlo(st, w, t)


def s_valentine_pitch(st, w, t, T):
    """Gabinet Sequoia · młody Jensen wchodzi z lewej i rozsypuje kartki biznesplanu po podłodze."""
    sc_sequoia93(st, t)
    t_b = sl("valentine_pitch", "bombed")
    drg = 9.0 * max(0.0, 1.0 - abs(t - t_b) * 3.5) if t >= t_b else 0.0
    kam(st, t, 12, CX, CY, lerp(1.0, 1.07, pr(t, 0, T)), drg=drg)
    K.mebel(st, t, "biurko_seq", "biurko_mahon", 740, h=180)
    K.lalka(st, t, "valentine", "valentine", 770, h=312, flip=-1, przod=8, tyl=-6)
    # Jensen wchodzi z lewej i potyka się na 'bombed'
    jx = lerp(80, 440, ease_out(pr(t, 0.0, max(0.8, t_b))))
    lean = 18 * math.sin(pr(t, t_b, t_b + 0.6) * math.pi) if t >= t_b else 0.0
    K.lalka(st, t, "jensen_mlody", "jensen_mlody", jx, h=298, flip=1, lean=lean,
            hop=abs(math.sin(t * 10)) * 8 * (1 if t < t_b else 0), przod=58 if t >= t_b else 24, tyl=20 if t >= t_b else -8)
    # kartki lecące zygzakiem po potknięciu (Wytyczne 1.12)
    if t >= t_b:
        dt = t - t_b
        for k in range(6):
            kf = clamp((dt - k * 0.06) / 1.8)
            px = 470 + k * 42 + math.sin(kf * 7 + k) * 36
            py = lerp(340, 648 - (k % 2) * 14, ease(kf))
            st.put(J.rek("dokument", tekst="PLAN"), px, py, P.rekwizyty, h=56, rot=math.sin(kf * 8 + k) * 34, z=0.2 + k * 0.01)
    swiatlo(st, w, t)


def s_valentine_grozba(st, w, t, T):
    """Zbliżenie Sequoia · Valentine przesuwa czek $2 MILLION i grozi palcem DON'T LOSE IT!"""
    sc_sequoia93(st, t)
    kam(st, t, 13, 620, CY - 15, lerp(1.10, 1.20, pr(t, 0, T)))
    K.mebel(st, t, "biurko_seq", "biurko_mahon", 740, h=180)
    t_w = sl("valentine_grozba", "warned")
    K.lalka(st, t, "jensen_mlody", "jensen_mlody", 450, h=298, flip=1, lean=-10 * pr(t, t_w, t_w + 0.35), przod=14, tyl=-10)
    K.lalka(st, t, "valentine", "valentine", 770, h=312, flip=-1, przod=76 * ease_out(pr(t, t_w - 0.1, t_w + 0.35)) + 16, tyl=-6)
    cx = lerp(740, 560, ease_out(pr(t, 0.2, 1.2)))
    st.put(J.rek("czek", tekst="$2 MILLION"), cx, STOPY - 180, P.rekwizyty, h=64, anchor=(0.5, 1.0), z=0.15)
    okrzyk(st, t, "DON'T LOSE IT!", 640, 215, t_w, trwanie=1.8)
    swiatlo(st, w, t)


def s_nv1_porty(st, w, t, T):
    """Detal karty NV1 1995 · zbliżenie na płytkę PCB z dwoma gniazdami padów Sega Saturn."""
    sc_detal_nv1(st, t)
    kam(st, t, 14, lerp(610, 680, pr(t, 0, T)), CY, lerp(1.04, 1.18, pr(t, 0, T)))
    st.put(J.rek("karta_nv1"), 610, CY + 25, P.rekwizyty, h=290, rot=-2 + math.sin(t * 2) * 1.2, z=0.15)
    # dwa kable padów wpinające się z prawej strony
    t_p = sl("nv1_porty", "Sega")
    k_in = ease_out(pr(t, t_p - 0.2, t_p + 0.7))
    for dy in (-48, 52):
        px = lerp(1180, 915, k_in)
        st.line([(px + 30, CY + 25 + dy), (1320, CY + 25 + dy + 25)], P.rekwizyty, width=8, color=(28, 30, 36), z=0.18)
        st.put(J.rek("cpu_box", tekst="PAD"), px, CY + 25 + dy, P.rekwizyty + 0.01, h=46, z=0.22)
    zawieszka_czas(st, t, "1995 · NV1", t0=0.0, trwanie=2.8, x=260)
    swiatlo(st, w, t)


def s_nv1_kwadraty(st, w, t, T):
    """Tablica NV1 · błyszczące zielone kwadraty układają się w kulę · Priem i Malachowsky kiwają głowami."""
    sc_detal_nv1(st, t)
    kam(st, t, 15, lerp(620, 660, pr(t, 0, T)), CY, 1.02)
    K.lalka(st, t, "priem", "priem", 270, h=296, flip=1, przod=34 + math.sin(t * 5) * 10, tyl=-6)
    K.lalka(st, t, "malachowsky", "malachowsky", 1010, h=296, flip=-1, przod=30 + math.cos(t * 4.5) * 10, tyl=-6)
    # 9 zielonych kwadratów tworzących układ na środku
    for idx in range(9):
        r, c = divmod(idx, 3)
        k_q = back(pr(t, idx * 0.14, idx * 0.14 + 0.45), 1.3)
        qx = 530 + c * 110
        qy = lerp(-80, 240 + r * 110, k_q)
        st.put(J.rek("kwadrat_qtm"), qx, qy, P.rekwizyty, h=92, rot=math.sin(t * 3 + idx) * 4, z=0.15)
    swiatlo(st, w, t)


def s_nv1_mlot(st, w, t, T):
    """Młot DirectX · gigantyczny stalowy trójkąt DIRECTX spada z góry i rozgniata kwadraty na drzazgi."""
    sc_detal_nv1(st, t)
    t_hit = sl("nv1_mlot", "triangles")
    drg = 18.0 * max(0.0, 1.0 - abs(t - t_hit) * 3.0) if t >= t_hit else 0.0
    kam(st, t, 16, CX, CY, lerp(1.0, 1.08, pr(t, 0, T)), drg=drg)
    K.lalka(st, t, "priem", "priem", 270, h=296, flip=1, lean=-14 * pr(t, t_hit, t_hit + 0.3), przod=70 * pr(t, t_hit, t_hit + 0.3), tyl=40 * pr(t, t_hit, t_hit + 0.3))
    K.lalka(st, t, "malachowsky", "malachowsky", 1010, h=296, flip=-1, lean=14 * pr(t, t_hit, t_hit + 0.3), przod=70 * pr(t, t_hit, t_hit + 0.3), tyl=40 * pr(t, t_hit, t_hit + 0.3))
    # kwadraty rozlatują się na boki po uderzeniu
    for idx in range(9):
        r, c = divmod(idx, 3)
        qx0, qy0 = 530 + c * 110, 260 + r * 105
        if t < t_hit:
            st.put(J.rek("kwadrat_qtm"), qx0, qy0, P.rekwizyty - 0.01, h=90, z=0.1)
        else:
            dt = t - t_hit
            dx = (c - 1) * 260 + (idx % 2 * 2 - 1) * 70
            st.put(J.rek("kwadrat_qtm"), qx0 + dx * dt * 1.4, qy0 + 180 * dt * dt + (r - 1) * 90 * dt,
                   P.rekwizyty - 0.01, h=76, rot=dt * 420 * (1 if idx % 2 else -1), z=0.1)
    # gigantyczny stalowy trójkąt DIRECTX spada z góry już od początku ujęcia
    k_tr = ease(pr(t, 0.0, max(0.9, t_hit)))
    ty = lerp(-180, 390, k_tr)
    st.put(J.rek("trojkat_dx", tekst="DIRECTX"), CX, ty, P.rekwizyty + 0.02, h=330, z=0.35)
    iskry(st, t, t_hit + 0.05, CX, 460, seed=41, col=(255, 224, 96))
    swiatlo(st, w, t)


def s_nv1_polki(st, w, t, T):
    """Biuro Santa Clara 1996 · sterta zwróconych pudełek NV1 · zegar 30 DAYS spada nad drzwiami."""
    sc_biuro96(st, t)
    kam(st, t, 17, CX, CY, lerp(1.04, 0.96, pr(t, 0, T)))
    K.lalka(st, t, "jensen_mlody", "jensen_mlody", 380, h=298, flip=1, przod=16, tyl=-8)
    # zwrócone pudełka NV1 spadają w stos na środku
    for idx in range(7):
        kf = back(pr(t, idx * 0.25, idx * 0.25 + 0.45), 1.1)
        px = 580 + (idx % 3) * 115
        py = lerp(-100, STOPY - 60 - (idx // 3) * 95, kf)
        st.put(J.rek("pudelko", tekst="NV1"), px, py, P.rekwizyty, h=110, rot=(idx - 3) * 6, z=0.1 + idx * 0.01)
    t_z = sl("nv1_polki", "dry")
    zegar_na_nitce(st, t, x=990, y=155, napis="30 DAYS" if t >= t_z - 0.4 else "90 DAYS", zjazd=back(pr(t, 0.2, 1.1), 1.2))
    zawieszka_czas(st, t, "SANTA CLARA, 1996", t0=0.0, trwanie=2.5, x=280)
    swiatlo(st, w, t)


def s_zwolnienia_96(st, w, t, T):
    """SCENA POWAŻNA (0 gagów) · biuro Santa Clara 1996 · pracownicy w ciszy wynoszą szare kartony w prawo."""
    sc_biuro96(st, t)
    kam(st, t, 18, CX, CY, lerp(1.04, 0.96, pr(t, 0, T)))
    K.lalka(st, t, "jensen_mlody", "jensen_mlody", 260, h=298, flip=1, lean=4, przod=6, tyl=-6)
    zegar_na_nitce(st, t, x=990, y=155, napis="30 DAYS")
    # trzy sylwetki wynoszą szare kartony w prawo (poważne, bez gagów)
    mv = pr(t, 0.0, T)
    for idx, (key, x0) in enumerate([("inzynier1", 460), ("inzynier2", 640), ("malachowsky", 820)]):
        xx = lerp(x0, x0 + 460, mv)
        szk = K.lalka(st, t, f"out_{idx}", key, xx, h=294, flip=1, hop=abs(math.sin(t * 5.2 + idx)) * 5, przod=38, tyl=28)
        K.rzecz_w_dloni(st, t, f"karton_{idx}", "karton", szk, h=72)
    swiatlo(st, w, t, dim=0.84, extra=(0.86, 0.90, 0.98))


def s_tokio_wejscie(st, w, t, T):
    """SCENA POWAŻNA (0 gagów) · gabinet Segi w Tokio 1996 · Jensen wchodzi z lewej z teczką NV2 przed Irimajiriego."""
    sc_tokio96(st, t, swit=False)
    kam(st, t, 19, CX, CY, lerp(1.0, 1.08, pr(t, 0, T)))
    K.mebel(st, t, "stol_tok", "stol_shoji", 640, h=118)
    K.lalka(st, t, "irimajiri", "irimajiri", 855, h=300, flip=-1, przod=10, tyl=-6)
    jx = lerp(120, 415, ease_out(pr(t, 0.0, 1.9)))
    szk = K.lalka(st, t, "jensen_mlody", "jensen_mlody", jx, h=298, flip=1, hop=abs(math.sin(t * 7)) * 6 * (1 if t < 1.9 else 0),
                  przod=26, tyl=-8)
    K.rzecz_w_dloni(st, t, "kontrakt_nv2", "dokument", szk, h=76, tekst="NV2")
    zawieszka_czas(st, t, "TOKYO, 1996", t0=0.0, trwanie=2.5, x=260)
    podpis(st, t, "Shoichiro Irimajiri · Sega", 870, 165, t0=sl("tokio_wejscie", "Shoichiro"), trwanie=2.3)
    swiatlo(st, w, t, dim=0.92)


def s_tokio_spowiedz(st, w, t, T):
    """SCENA POWAŻNA (0 gagów) · zbliżenie na stół shoji · Jensen kładzie kontrakt NV2 i cofa ręce."""
    sc_tokio96(st, t, swit=False)
    kam(st, t, 20, CX, CY - 10, lerp(1.10, 1.18, pr(t, 0, T)))
    K.mebel(st, t, "stol_tok", "stol_shoji", 640, h=118)
    t_c = sl("tokio_spowiedz", "cancel")
    K.lalka(st, t, "jensen_mlody", "jensen_mlody", 420, h=298, flip=1, lean=8 * pr(t, 0.3, t_c),
            przod=lerp(42, 12, pr(t, t_c, t_c + 0.6)), tyl=-6)
    K.lalka(st, t, "irimajiri", "irimajiri", 850, h=300, flip=-1, lean=-5 * pr(t, t_c, T), przod=14, tyl=-6)
    kx = lerp(490, 620, ease_out(pr(t, 0.2, 1.4)))
    st.put(J.rek("dokument", tekst="NV2"), kx, STOPY - 118, P.rekwizyty, h=82, anchor=(0.5, 1.0), rot=-4, z=0.15)
    swiatlo(st, w, t, dim=0.90)


def s_tokio_ratunek(st, w, t, T):
    """SCENA POWAŻNA (0 gagów) · świt nad Tokio · Irimajiri podaje oburącz kopertę $5 MILLION."""
    sc_tokio96(st, t, swit=True)
    kam(st, t, 21, CX, CY - 10, lerp(1.08, 1.15, pr(t, 0, T)))
    K.mebel(st, t, "stol_tok", "stol_shoji", 640, h=118)
    t_5 = sl("tokio_ratunek", "5")
    k_p = ease_out(pr(t, 0.3, max(1.4, t_5 + 0.5)))
    K.lalka(st, t, "jensen_mlody", "jensen_mlody", 425, h=298, flip=1, lean=6 * k_p, przod=28 + 20 * k_p, tyl=12)
    K.lalka(st, t, "irimajiri", "irimajiri", 845, h=300, flip=-1, lean=-10 * k_p, przod=34 + 18 * k_p, tyl=14)
    st.put(J.rek("czek", tekst="$5 MILLION"), lerp(760, 560, k_p), STOPY - 118, P.rekwizyty, h=74, anchor=(0.5, 1.0), z=0.2)
    swiatlo(st, w, t, dim=0.96)


def s_ikos_sejf(st, w, t, T):
    """Biuro Santa Clara 1996 · otwarty sejf $3M · gigantyczna szafa IKOS $1M zjeżdża i połyka 1/3 gotówki."""
    sc_biuro96(st, t)
    t_m = sl("ikos_sejf", "IKOS")
    drg = 12.0 * max(0.0, 1.0 - abs(t - t_m) * 3.5) if t >= t_m else 0.0
    kam(st, t, 22, CX, CY, lerp(1.0, 1.07, pr(t, 0, T)), drg=drg)
    K.lalka(st, t, "jensen_mlody", "jensen_mlody", 270, h=298, flip=1, przod=42 * pr(t, 0.4, 1.2), tyl=-8)
    K.lalka(st, t, "inz1", "inzynier1", 440, h=294, flip=1, przod=24 + math.sin(t * 6) * 8, tyl=-8)
    st.put(J.rek("sejf_nv", tekst="$2M LEFT" if t >= t_m + 0.4 else "$3M CASH"), 520, STOPY, P.rekwizyty - 0.01, h=220, anchor=(0.5, 1.0), z=0.1)
    k_ik = back(pr(t, 0.2, max(1.2, t_m)), 1.3)
    st.put(J.rek("szafa_ikos"), 850, lerp(-260, STOPY, k_ik), P.rekwizyty + 0.01, h=330, anchor=(0.5, 1.0), z=0.25)
    if t >= t_m - 0.2:
        k_eat = ease(pr(t, t_m - 0.2, t_m + 0.55))
        st.put(J.rek("czek", tekst="$1 MILLION"), lerp(540, 820, k_eat), lerp(560, 510, k_eat), P.rekwizyty + 0.02,
               h=max(8.0, 62 * (1 - 0.7 * k_eat)), z=0.3)
    zegar_na_nitce(st, t, x=1080, y=145, napis="30 DAYS")
    swiatlo(st, w, t)


def s_ikos_wyscig(st, w, t, T):
    """Biuro z szafą IKOS · inżynierowie biegną ze schematami · licznik miesięcy skacze 1 → 9."""
    sc_biuro96(st, t)
    kam(st, t, 23, lerp(610, 670, pr(t, 0, T)), CY, 1.04)
    st.put(J.rek("szafa_ikos"), 850, STOPY, P.rekwizyty - 0.01, h=330, anchor=(0.5, 1.0), z=0.1)
    st.put(J.glow(J.NEON_ZIEL, 220), 850, 490, P.rekwizyty, h=220, alpha=0.25 + 0.2 * math.sin(t * 18), z=0.15)
    # inżynierowie kursują w lewo i w prawo wokół szafy
    x1 = 440 + math.sin(t * 3.8) * 140
    f1 = 1 if math.cos(t * 3.8) >= 0 else -1
    K.lalka(st, t, "inz1", "inzynier1", x1, h=294, flip=f1, hop=abs(math.sin(t * 12)) * 10, przod=38, tyl=-16)
    K.lalka(st, t, "jensen_mlody", "jensen_mlody", 270, h=298, flip=1, przod=46 + math.sin(t * 8) * 14, tyl=-8)
    mies = min(9, 1 + int(pr(t, 0.0, T - 0.6) * 9))
    st.put(_baner(f"MONTH {mies} / 9", col=(24, 34, 52), fg=J.NEON_ZIEL, obrys=J.SZMARAGD), 520, 210, P.rekwizyty + 0.01, h=58, z=0.35)
    swiatlo(st, w, t)


def s_riva_premiera(st, w, t, T):
    """Stół inżynierski 1997 · błyszcząca RIVA 128 wjeżdża na środek · kolumna pudełek 1,000,000 SOLD."""
    sc_detal_nv1(st, t)
    kam(st, t, 24, CX, CY, lerp(1.0, 1.09, pr(t, 0, T)))
    k_r = back(pr(t, 0.0, 0.85), 1.3)
    st.put(J.rek("karta_zielona", tekst="RIVA 128"), lerp(-200, 460, k_r), CY + 40, P.rekwizyty + 0.01, h=190, rot=-3, z=0.2)
    t_m = sl("riva_premiera", "million")
    for idx in range(5):
        kp = back(pr(t, t_m - 0.3 + idx * 0.14, t_m + 0.25 + idx * 0.14), 1.2)
        st.put(J.rek("pudelko", tekst="RIVA 128"), 810 + (idx % 2) * 140, lerp(-120, 560 - (idx // 2) * 130, kp),
               P.rekwizyty, h=145, rot=(idx - 2) * 3, z=0.12 + idx * 0.01)
    zawieszka_czas(st, t, "AUGUST 1997 · 1,000,000 SOLD", t0=0.0, trwanie=3.4, x=340)
    swiatlo(st, w, t)


def s_riva_przychod(st, w, t, T):
    """Detal wykresu 1997 · przychód kwartalny skacze z $5.5M do $23.5M."""
    sc_detal_wykres(st, t)
    t_sk = sl("riva_przychod", "23.5")
    kam(st, t, 25, CX, CY, lerp(1.0, 1.08, pr(t, 0, T)))
    st.put(_slupek(140, 115, (86, 108, 138), "$5.5M", "BEFORE"), 440, 595, P.rekwizyty, h=115, anchor=(0.5, 1.0), z=0.15)
    k_up = back(pr(t, 0.3, max(1.5, t_sk + 0.5)), 1.3)
    hh = max(40.0, lerp(115, 430, k_up))
    st.put(_slupek(165, hh, J.NEON_ZIEL, "$23.5M", "4 MONTHS"), 820, 595, P.rekwizyty + 0.01, h=hh, anchor=(0.5, 1.0), z=0.25)
    iskry(st, t, t_sk, 820, 175, seed=51, col=J.NEON_ZIEL)
    swiatlo(st, w, t)


def s_riva_zegar(st, w, t, T):
    """Biuro Santa Clara · czyjaś ręka sięga wyłącznika zegara 30 DAYS · Jensen łapie ją i wiesza zegar wyżej."""
    sc_biuro96(st, t)
    kam(st, t, 26, CX, CY - 30, lerp(1.08, 1.0, pr(t, 0, T)))
    t_k = sl("riva_zegar", "thirty")
    K.lalka(st, t, "inzynier", "inzynier1", 510, h=296, flip=1, przod=lerp(75, 15, pr(t, t_k - 0.2, t_k + 0.4)), tyl=-8)
    K.lalka(st, t, "jensen_mlody", "jensen_mlody", 770, h=298, flip=-1, przod=lerp(20, 82, pr(t, t_k - 0.3, t_k + 0.3)), tyl=-8)
    zy = lerp(240, 145, ease_out(pr(t, t_k, t_k + 0.5)))
    zegar_na_nitce(st, t, x=640, y=zy, napis="30 DAYS")
    okrzyk(st, t, "LEAVE IT ON!", 880, 250, t_k, trwanie=1.6, col=(24, 34, 52), fg=J.NEON_ZIEL)
    swiatlo(st, w, t)


# ─── AKT II: THE ASSASSIN OF KINGS (1999–2005) ───

def s_ipo_dzwon(st, w, t, T):
    """Parkiet Nasdaq 22.01.1999 · NVDA $12 · dokument SEC S-1 $92.7M · zielone konfetti."""
    sc_nasdaq99(st, t)
    kam(st, t, 27, CX, CY, lerp(0.98, 1.08, pr(t, 0, T)))
    K.lalka(st, t, "jensen_mlody", "jensen_mlody", 460, h=300, flip=1, przod=70 + math.sin(t * 10) * 14, tyl=50)
    K.lalka(st, t, "malachowsky", "malachowsky", 820, h=298, flip=-1, przod=65 + math.cos(t * 9) * 14, tyl=45)
    st.put(J.rek("bilet_ipo", tekst="$12"), 640, lerp(-80, 320, back(pr(t, 0.2, 0.9), 1.3)), P.rekwizyty + 0.01, h=110, z=0.25)
    st.put(J.rek("dokument", tekst="$92.7M S-1"), 980, lerp(-100, 440, back(pr(t, 1.4, 2.2), 1.2)), P.rekwizyty, h=140, rot=6, z=0.2)
    zawieszka_czas(st, t, "JANUARY 22, 1999 · NASDAQ", t0=0.0, trwanie=3.0, x=320)
    iskry(st, t, 0.7, 640, 280, seed=61, col=J.NEON_ZIEL)
    swiatlo(st, w, t)


def s_sega_sprzedaz(st, w, t, T):
    """Gabinet Tokio · urzędnik Segi podbija kwit $5M → $15M i wychodzi · za oknem wykres przebija dach."""
    sc_tokio96(st, t, swit=True)
    kam(st, t, 28, CX, CY, lerp(1.02, 1.10, pr(t, 0, T)))
    K.mebel(st, t, "stol_tok", "stol_shoji", 560, h=118)
    t_e = sl("sega_sprzedaz", "early")
    ix = lerp(520, 1280, ease(pr(t, 0.25, T - 0.5)))
    szk = K.lalka(st, t, "irimajiri", "irimajiri", ix, h=298, flip=1, hop=abs(math.sin(t * 9)) * 7,
                  przod=36, tyl=-6)
    K.rzecz_w_dloni(st, t, "kwit15", "czek", szk, h=58, tekst="$5M -> $15M")
    # za jego plecami gigantyczny zielony słupek strzela pod sufit od początku ujęcia
    hh = max(40.0, lerp(60, 460, ease_out(pr(t, 0.0, T - 0.8))))
    st.put(_slupek(110, hh, J.NEON_ZIEL, "NVDA"), 920, 560, P.miasto + 0.005, h=hh, anchor=(0.5, 1.0), z=0.02)
    okrzyk(st, t, "OOPS!", 920, 165, t_e, trwanie=1.5)
    swiatlo(st, w, t)


def s_geforce_gpu(st, w, t, T):
    """Detal płyty głównej 1999 · zmęczony CPU dźwiga wielokąty · zjeżdża GEFORCE 256 (GPU) i przejmuje ciężar."""
    sc_detal_nv1(st, t)
    kam(st, t, 29, CX, CY, lerp(1.0, 1.09, pr(t, 0, T)))
    t_g = sl("geforce_gpu", "GPU")
    # zmęczony CPU po lewej
    st.put(J.rek("cpu_box", tekst="CPU"), 420 + math.sin(t * 24) * (4 if t < t_g else 0), 535, P.rekwizyty, h=140, z=0.15)
    # GeForce 256 zjeżdża z prawej i przejmuje ciężar trójkątów
    k_in = back(pr(t, 0.3, max(1.2, t_g + 0.3)), 1.3)
    st.put(J.rek("karta_zielona", tekst="GEFORCE 256"), lerp(1400, 820, k_in), 500, P.rekwizyty + 0.01, h=155, z=0.25)
    k_mv = ease(pr(t, t_g, t_g + 0.9))
    st.put(J.rek("trojkat_dx", tekst="3D MATH"), lerp(420, 820, k_mv), lerp(360, 315, k_mv) - math.sin(k_mv * math.pi) * 90,
           P.rekwizyty + 0.02, h=165, z=0.35)
    zawieszka_czas(st, t, "1999 · FIRST GPU", t0=0.0, trwanie=2.8, x=280)
    swiatlo(st, w, t)


def s_dfx_krol(st, w, t, T):
    """Neonowa arena targów 3D 1999 · wielki król 3dfx Voodoo na podium · po lewej małe stoisko NVIDII."""
    sc_nasdaq99(st, t)
    kam(st, t, 30, lerp(680, 620, pr(t, 0, T)), CY, 1.02)
    K.mebel(st, t, "pod_dfx", "podium_targi", 880, h=205)
    K.lalka(st, t, "dfx_krol", "dfx_krol", 880, h=320, y=STOPY - 195, flip=-1, przod=52 + math.sin(t * 4) * 14, tyl=40)
    K.lalka(st, t, "jensen_mlody", "jensen_mlody", 340, h=296, flip=1, przod=22 + math.sin(t * 6) * 8, tyl=-6)
    podpis(st, t, "3dfx · King of Voodoo", 880, 125, t0=sl("dfx_krol", "3dfx"), trwanie=2.4)
    swiatlo(st, w, t)


def s_dfx_wyscig(st, w, t, T):
    """Arena targów · z lewej wyskakują co 0,8 s pudełka 6 MONTHS · podium 3dfx trzęsie się i pęka."""
    sc_nasdaq99(st, t)
    t_st = sl("dfx_wyscig", "stumbled")
    drg = 8.0 * pr(t, t_st, T)
    kam(st, t, 31, CX, CY, lerp(1.02, 1.08, pr(t, 0, T)), drg=drg * 0.4)
    K.mebel(st, t, "pod_dfx", "podium_targi", 880 + math.sin(t * 32) * drg, h=205)
    K.lalka(st, t, "dfx_krol", "dfx_krol", 880 + math.sin(t * 32) * drg, h=320, y=STOPY - 195, flip=-1,
            lean=14 * pr(t, t_st, T), przod=60, tyl=50)
    K.lalka(st, t, "jensen_mlody", "jensen_mlody", 320, h=296, flip=1, przod=48 + math.sin(t * 14) * 20, tyl=-10)
    # zielone pudełka 6 MONTHS lecą seriami z lewej w stronę 3dfx
    for idx in range(4):
        kf = clamp((t - idx * 0.75) / 1.4)
        if 0 < kf < 1:
            st.put(J.rek("pudelko", tekst="6 MONTHS"), lerp(380, 820, kf), 440 - math.sin(kf * math.pi) * 120,
                   P.rekwizyty + 0.01, h=110, rot=kf * 180, z=0.25)
    swiatlo(st, w, t)


def s_dfx_korona(st, w, t, T):
    """Arena targów grudzień 2000 · korona Voodoo spada na umowę $70 MILLION · zielony blask zalewa scenę."""
    sc_nasdaq99(st, t)
    t_70 = sl("dfx_korona", "70")
    drg = 12.0 * max(0.0, 1.0 - abs(t - t_70) * 3.5) if t >= t_70 else 0.0
    kam(st, t, 32, CX, CY, lerp(1.04, 1.12, pr(t, 0, T)), drg=drg)
    K.mebel(st, t, "stol_um", "biurko_lab", 640, h=172)
    K.lalka(st, t, "jensen_mlody", "jensen_mlody", 340, h=298, flip=1, przod=38, tyl=-6)
    # pokonany król 3dfx zjeżdża w prawo za kulisę
    K.lalka(st, t, "dfx_krol", "dfx_krol", lerp(880, 1380, ease(pr(t, 0.3, T - 0.5))), h=310, flip=1, przod=20, tyl=10)
    st.put(J.rek("czek", tekst="$70 MILLION"), 640, STOPY - 172, P.rekwizyty, h=72, anchor=(0.5, 1.0), z=0.15)
    # korona spada z góry na umowę
    k_kor = ease(pr(t, 0.1, max(1.1, t_70)))
    st.put(J.rek("korona"), 640, lerp(110, STOPY - 240, k_kor), P.rekwizyty + 0.02, h=96, rot=lerp(0, 22, k_kor), z=0.3)
    st.put(J.glow(J.NEON_ZIEL, 480), 640, 380, P.rekwizyty + 0.03, h=460, alpha=0.30 * k_kor, z=0.35)
    zawieszka_czas(st, t, "DECEMBER 2000", t0=0.0, trwanie=2.5, x=260)
    swiatlo(st, w, t)


def s_priem_odchodzi(st, w, t, T):
    """Biuro Santa Clara · Curtis Priem oddaje akcje do pudła CHARITY i odchodzi w lewo · zegar 30 DAYS tyka."""
    sc_biuro96(st, t)
    kam(st, t, 33, CX, CY, lerp(1.04, 0.98, pr(t, 0, T)))
    st.put(J.rek("karton_charity"), 760, STOPY, P.rekwizyty, h=136, anchor=(0.5, 1.0), z=0.15)
    t_a = sl("priem_odchodzi", "away")
    px = lerp(610, 140, ease_out(pr(t, 0.1, T - 0.5)))
    K.lalka(st, t, "priem", "priem", px, h=298, flip=-1, hop=abs(math.sin(t * 7)) * 7, przod=65, tyl=-6)
    zegar_na_nitce(st, t, x=1020, y=150, napis="30 DAYS")
    okrzyk(st, t, "BYE!", px, 230, t_a - 0.6, trwanie=1.4, col=(226, 244, 224), fg=(26, 86, 44))
    swiatlo(st, w, t)


def s_stanford_buck(st, w, t, T):
    """Laboratorium Stanforda 2004 · Ian Buck podłącza stos kart do tablicy BROOK GPU."""
    sc_stanford04(st, t)
    kam(st, t, 34, CX, CY, lerp(1.0, 1.09, pr(t, 0, T)))
    K.mebel(st, t, "stolik_st", "stolik_sypialnia", 740, h=172)
    K.lalka(st, t, "buck", "buck", 520, h=298, flip=1, przod=38 + math.sin(t * 6) * 14, tyl=-6)
    for idx in range(3):
        st.put(J.rek("karta_zielona", tekst="GPU"), 680 + idx * 65, STOPY - 172 - idx * 14,
               P.rekwizyty, h=64, anchor=(0.5, 1.0), rot=-8 + idx * 6, z=0.1 + idx * 0.01)
    zawieszka_czas(st, t, "STANFORD, 2004", t0=0.0, trwanie=2.5, x=260)
    podpis(st, t, "Ian Buck · PhD Student", 510, 175, t0=sl("stanford_buck", "Ian"), trwanie=2.3)
    swiatlo(st, w, t)


def s_stanford_haki(st, w, t, T):
    """Zbliżenie na tablicę Stanforda · wzory fizyki w pikselowych hełmach wskakują do karty · Buck kręci głową."""
    sc_stanford04(st, t)
    kam(st, t, 35, 650, CY - 25, lerp(1.12, 1.20, pr(t, 0, T)))
    K.lalka(st, t, "buck", "buck", 515, h=298, flip=1, lean=-5 * math.sin(t * 4), przod=54, tyl=-6)
    # wzory lecą w stronę karty
    for idx, txt in enumerate(["E=mc2", "F=ma", "SIN(X)"]):
        kf = (t * 0.55 + idx * 0.33) % 1.0
        st.put(_baner(txt, col=(42, 68, 56), fg=J.NEON_ZIEL, obrys=J.ZLOTO),
               lerp(560, 860, kf), 340 - math.sin(kf * math.pi) * 65, P.rekwizyty + 0.01, h=44, z=0.25)
    st.put(J.rek("karta_zielona", tekst="PIXEL HACK"), 880, 420, P.rekwizyty + 0.02, h=86, z=0.3)
    swiatlo(st, w, t)


def s_buck_rekrutacja(st, w, t, T):
    """Stanford 2004 · Jensen wchodzi z lewej W NOWEJ CZARNEJ KURTCE · ściska dłoń Bucka · obaj idą w prawo."""
    sc_stanford04(st, t)
    kam(st, t, 36, lerp(610, 680, pr(t, 0, T)), CY, 1.03)
    t_p = sl("buck_rekrutacja", "pitched")
    if t < t_p:
        jx = lerp(140, 430, ease_out(pr(t, 0.0, t_p)))
        bx = 560
    else:
        mv = ease(pr(t, t_p, T - 0.3))
        jx = lerp(430, 1240, mv)
        bx = lerp(560, 1360, mv)
    K.lalka(st, t, "jensen", "jensen", jx, h=302, flip=1, hop=abs(math.sin(t * 8)) * 7, przod=42, tyl=-8)
    K.lalka(st, t, "buck", "buck", bx, h=298, flip=-1 if t < t_p else 1, hop=abs(math.sin(t * 8 + 1)) * 7 * (1 if t >= t_p else 0),
            przod=42, tyl=-8)
    okrzyk(st, t, "CRAZY?!", 680, 215, sl("buck_rekrutacja", "crazy"), trwanie=1.5)
    swiatlo(st, w, t)


def s_cuda_pomysl(st, w, t, T):
    """Ciemne laboratorium Santa Clara 2006 · Jensen i Buck wchodzą z lewej · na 'free' ekran świeci szmaragdowo."""
    sc_biuro08(st, t)
    kam(st, t, 37, CX, CY, lerp(1.0, 1.10, pr(t, 0, T)))
    t_f = sl("cuda_pomysl", "free")
    k_in = ease_out(pr(t, 0.0, 1.3))
    K.lalka(st, t, "jensen", "jensen", lerp(120, 440, k_in), h=302, flip=1, przod=54 * pr(t, 1.0, 1.8), tyl=-6)
    K.lalka(st, t, "buck", "buck", lerp(20, 300, k_in), h=298, flip=1, przod=34, tyl=-6)
    # na ściennym ekranie rozbłyska napis CUDA FREE
    k_glow = back(pr(t, max(0.4, t_f - 0.6), t_f + 0.35), 1.3)
    st.put(_baner("CUDA ENGINE · FREE", col=(18, 42, 34), fg=J.NEON_ZIEL, obrys=J.NEON_ZIEL),
           730, 295, P.rekwizyty, h=max(10.0, 78 * k_glow), z=0.2)
    st.put(J.glow(J.NEON_ZIEL, 360), 730, 295, P.rekwizyty + 0.01, h=320, alpha=0.35 * k_glow, z=0.25)
    swiatlo(st, w, t)
