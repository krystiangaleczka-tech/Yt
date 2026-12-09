"""Ujęcia filmu NVIDIA (Akt III i Akt IV) — teatr papierowy 2.5D v2 (9.12.2026).

Sceny poważne (krach_80, samotny_cuda) w 100 % bez gagów i akcentów muzycznych.
Wykorzystuje wielowarstwowe scenografie z wyciętymi oknami, otwieranymi drzwiami, drewnianą rampą,
papierowymi tabliczkami Z0.tag(), głębią ostrości DOF i aktorstwem lalek.
"""
import math

import uklad_nv as K
import zestaw_nv as J
from papier import CX, CY, H, W, back, clamp, ease, ease_out
from scena import (P, STOPY, dym, gwiazdki, iskry, kam, lerp, lzy, mrug, okrzyk, papiery_deszcz, para, plomien,
                   podpis, pr, sc_autostrada_cuda, sc_biuro08, sc_dennys93, sc_detal_cuda, sc_detal_wykres,
                   sc_hala12, sc_openai16, sc_sypialnia12, sc_tatuaz17, sc_toronto09, slupek_pap, swiatlo,
                   tabliczka_akcent, zawieszka_czas, zegar_na_nitce)
from ujecia_a import po_kw, sl


# ─── AKT III: THE SUICIDE BET ON FREE SILICON (2006–2009) ───

def s_cuda_wafel(st, w, t, T):
    """Detal krzemowego wafla 2006 · 16 szmaragdowych rdzeni CUDA spada falami w kratkę chipu · CUDA INSIDE."""
    sc_detal_cuda(st, t)
    kam(st, t, 40, CX, CY, lerp(1.06, 1.20, pr(t, 0, T)), pf=P.rekwizyty)
    st.put(J.rek("wafel_cuda"), CX, CY + 25, P.rekwizyty, h=395, rot=t * 14, shadow=(6, 9, 12, 0.45), z=0.15)
    t_c = sl("cuda_wafel", "CUDA")
    for idx in range(16):
        r, c = divmod(idx, 4)
        kd = back(pr(t, idx * 0.08, idx * 0.08 + 0.35), 1.3)
        tx = CX + (c - 1.5) * 62
        ty_cel = CY + 25 + (r - 1.5) * 56
        st.put(J.rek("kwadrat_qtm"), tx, lerp(-60, ty_cel, kd), P.rekwizyty + 0.01,
               h=max(16.0, 42 * ease_out(pr(t, idx * 0.06, idx * 0.06 + 0.25))), shadow=(2, 3, 4, 0.32), z=0.22)
    k_in = back(pr(t, max(0.1, t_c - 0.3), t_c + 0.5), 1.3)
    tabliczka_akcent(st, "CUDA INSIDE", CX, lerp(-90, CY + 25, k_in), styl="zielony", h=68, z=0.35)
    iskry(st, t, t_c + 0.25, CX, CY + 25, seed=71, col=(0.55, 1.0, 0.55))
    zawieszka_czas(st, t, "November 2006 · CUDA", t0=0.0, trwanie=2.8, x=300)
    swiatlo(st, w, t)


def s_cuda_koszt(st, w, t, T):
    """Laboratorium 2007 · prawdziwa waga równowagi marży · stos złotych monet spada w dół, gracz woła WHO ASKED?!"""
    sc_biuro08(st, t)
    kam(st, t, 41, CX, CY + 8, lerp(1.10, 1.24, pr(t, 0, T)), pf=P.lalki)
    k_in = ease_out(pr(t, 0.0, 0.48))
    szk = K.lalka(st, t, "gracz", "gracz", lerp(210, 415, k_in), h=312, flip=1, przod=42 + math.sin(t * 7) * 14, tyl=-6)
    mrug(st, szk, t, 1.7)
    K.rzecz_w_dloni(st, t, "pud_cuda", "pudelko", szk, h=96, tekst="CUDA?")
    okrzyk(st, t, "WHO ASKED?!", 435, 205, sl("cuda_koszt", "requested"), trwanie=1.6)
    # waga marży: podstawa, przechylająca się belka, stos monet spada w prawo w dół
    k_w = ease_out(pr(t, 0.0, T * 0.65))
    bx = lerp(1080, 855, k_in)
    tilt = lerp(-14.0, 18.0, k_w)
    st.put(J.rek("waga_baza"), bx, STOPY, P.rekwizyty - 0.01, h=220, anchor=(0.5, 1.0),
           shadow=(4, 6, 8, 0.38), z=0.12)
    st.put(J.rek("waga_belka"), bx, STOPY - 196, P.rekwizyty, h=38, rot=tilt, shadow=(3, 4, 6, 0.35), z=0.2)
    dx_r, dy_r = 105 * math.cos(math.radians(tilt)), 105 * math.sin(math.radians(tilt))
    mon_y = lerp(-90, STOPY - 196 + dy_r + 16, k_in)
    st.put(J.rek("monety_stos"), bx + dx_r, mon_y, P.rekwizyty + 0.01, h=115,
           anchor=(0.5, 0.0), shadow=(4, 5, 7, 0.38), z=0.26)
    st.put(J.rek("karta_zielona", tekst="R&D"), bx - dx_r, STOPY - 196 - dy_r + 16, P.rekwizyty + 0.01,
           h=56, anchor=(0.5, 0.0), shadow=(3, 4, 5, 0.32), z=0.26)
    swiatlo(st, w, t)


def s_cuda_brak_klienta(st, w, t, T):
    """Pusta 10-pasmowa perspektywiczna autostrada obwodów CUDA · jedzie po niej jedno małe autko LAB w pustce."""
    sc_autostrada_cuda(st, t, ruch=0.0)
    kam(st, t, 42, lerp(605, 675, pr(t, 0, T)), CY, lerp(1.02, 1.10, pr(t, 0, T)), pf=P.rekwizyty)
    kf = pr(t, 0.0, T)
    ax = lerp(220, 1120, kf)
    ay = lerp(495, 535, math.sin(kf * math.pi)) + math.sin(t * 18) * 3
    st.put(J.rek("autko_lab"), ax, ay, P.rekwizyty + 0.01, h=74, shadow=(4, 6, 8, 0.42), z=0.25)
    # zbłąkana papierowa kulka tocząca się w poprzek pustej autostrady
    st.put(J.rek("dokument", tekst="NO USER"), lerp(1180, -80, kf), 420 + abs(math.sin(t * 7)) * 18,
           P.rekwizyty, h=38, rot=-t * 240, shadow=(2, 3, 4, 0.3), z=0.18)
    zawieszka_czas(st, t, "10-Lane Highway · 1 Car", t0=0.0, trwanie=3.0, x=215, y=68)
    swiatlo(st, w, t)


def s_bump_dym(st, w, t, T):
    """Laboratorium Santa Clara · lipiec 2008 · trzy rzędy laptopów strzelają płomieniami i jasnym papierowym dymem."""
    sc_biuro08(st, t, czerwien=0.55)
    kam(st, t, 43, CX, CY + 6, lerp(1.06, 1.34, pr(t, 0, T)), pf=P.rekwizyty, drg=3.0)
    K.mebel(st, t, "stol_b", "biurko_lab", 640, h=180)
    for idx, lx in enumerate((480, 640, 800)):
        _, by, p_b = K.na_blacie(st, t, f"lap_bd_{idx}", "laptop_dym", "stol_b", lx, h=106)
        plomien(st, t, lx, by - 50, p=p_b + 0.003, h=58, seed=81 + idx)
        dym(st, t, lx, by - 96, p=p_b + 0.002, skala=1.05, seed=81 + idx)
        if t < 1.2 + idx * 0.4:
            iskry(st, t, 0.35 + idx * 0.35, lx, by - 65, p=p_b + 0.004, seed=85 + idx, col=(1.0, 0.7, 0.35))
    zawieszka_czas(st, t, "July 2008 · Bumpgate", t0=0.0, trwanie=2.8, x=290)
    swiatlo(st, w, t)


def s_bump_sec(st, w, t, T):
    """Detal formularza SEC 10-Q · czerwony stempel -$196M uderza w papier, a słupek zysku PROFIT pęka na pół."""
    sc_detal_wykres(st, t)
    t_196 = sl("bump_sec", "196")
    drg = 14.0 * max(0.0, 1.0 - abs(t - t_196) * 3.8) if t >= t_196 else 0.0
    kam(st, t, 44, CX, CY, lerp(1.12, 1.42, pr(t, 0, T)), pf=P.rekwizyty, drg=drg)
    st.put(J.rek("dokument", tekst="SEC 10-Q"), lerp(CX - 340, CX - 110, ease_out(pr(t, 0.0, 0.45))), CY + 20,
           P.rekwizyty, h=350, rot=-3, shadow=(6, 9, 12, 0.45), z=0.15)
    # zielony słupek zysku po prawej stronie pęka w momencie stempla
    if t < t_196 + 0.08:
        st.put(slupek_pap(130, 320, J.SZMARAGD, "PROFIT"), 915, 550, P.rekwizyty, h=320,
               anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.38), z=0.18)
    else:
        dt = t - (t_196 + 0.08)
        st.put(slupek_pap(130, 155, J.SZMARAGD, "PRO"), 915, 550, P.rekwizyty, h=155,
               anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.35), z=0.18)
        st.put(slupek_pap(130, 155, J.CZERWIEN, "CRACK!"), 915 + 145 * ease_out(dt),
               min(680, 390 + 420 * dt * dt), P.rekwizyty + 0.01, h=155, rot=min(78, dt * 150),
               anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.35), z=0.24)
    k_st = back(pr(t, max(0.3, t_196 - 0.12), t_196 + 0.28), 1.4)
    if t >= max(0.3, t_196 - 0.12):
        st.put(J.rek("pieczatka", tekst="-$196M"), CX - 110, lerp(-80, CY + 35, k_st), P.rekwizyty + 0.02, h=112,
               rot=-11, shadow=(5, 7, 9, 0.45), z=0.35)
        iskry(st, t, t_196 + 0.08, CX - 110, CY + 35, seed=91, col=(1.0, 0.4, 0.35))
    swiatlo(st, w, t)


def s_krach_80(st, w, t, T):
    """SCENA POWAŻNA (0 gagów) · 8 słupków kursu giełdowego wali się kolejno jak domino w przepaść -80%."""
    sc_biuro08(st, t, czerwien=0.80)
    kam(st, t, 45, CX, CY + 6, lerp(1.08, 1.34, pr(t, 0, T)), pf=P.lalki)
    papiery_deszcz(st, t, P.lalki - 0.01, n=9, seed=92)
    sj = K.lalka(st, t, "jensen", "jensen", 900, h=318, flip=-1, przod=10, tyl=-6)
    si = K.lalka(st, t, "inz1", "inzynier1", 280, h=310, flip=1, przod=8, tyl=-6)
    mrug(st, sj, t, 2.4)
    mrug(st, si, t, 3.1)
    # 8 słupków wykresu giełdowego walących się sekwencyjnie w dół
    for idx in range(8):
        kf = ease(pr(t, idx * 0.16, idx * 0.16 + 0.75))
        bh = max(24.0, lerp(255 - idx * 14, 38, kf))
        st.put(slupek_pap(36, bh, J.CZERWIEN if kf > 0.35 else (94, 118, 146), ""),
               415 + idx * 54, 460, P.rekwizyty - 0.01, h=bh, anchor=(0.5, 1.0),
               shadow=(2, 3, 4, 0.3), z=0.14)
    k_cr = ease_out(pr(t, 0.0, T * 0.65))
    st.line([(410, 210), (lerp(410, 815, k_cr), lerp(210, 445, k_cr))], P.rekwizyty, width=12, color=J.CZERWIEN, z=0.25)
    tabliczka_akcent(st, "NVDA -80%", lerp(460, 620, k_cr), lerp(155, 390, k_cr), styl="czerwony", h=62, z=0.3)
    swiatlo(st, w, t, dim=lerp(0.92, 0.78, pr(t, 0.3, T)), extra=(0.94, 0.86, 0.88))


def s_wallstreet_bunt(st, w, t, T):
    """Ciemne laboratorium · rząd analityków Wall Street wchodzi z lewej z tabliczkami KILL CUDA!"""
    sc_biuro08(st, t, czerwien=0.50)
    kam(st, t, 46, CX, CY + 8, lerp(1.06, 1.32, pr(t, 0, T)), pf=P.lalki)
    papiery_deszcz(st, t, P.lalki - 0.01, n=6, seed=94)
    K.lalka(st, t, "jensen", "jensen", 870, h=318, flip=-1, przod=18, tyl=-8)
    k_in = ease_out(pr(t, 0.0, 1.4))
    for idx, (key, xcel, txt) in enumerate([("analityk1", 320, "KILL CUDA!"), ("analityk2", 475, "CUT R&D!"), ("analityk3", 620, "SELL!")]):
        xx = lerp(xcel - 340, xcel, k_in)
        K.lalka(st, t, f"an_{idx}", key, xx, h=312, flip=1, hop=abs(math.sin(t * 9 + idx)) * 8,
                przod=72 + math.sin(t * 10 + idx) * 14, tyl=-6)
        tabliczka_akcent(st, txt, xx + 20, 260 + (idx % 2) * 56, styl="czerwony", h=44, rot=math.sin(t * 9 + idx) * 5, z=0.3)
    swiatlo(st, w, t)


def s_samotny_cuda(st, w, t, T):
    """SCENA POWAŻNA (0 gagów), Z · analitycy znikają w mroku · Jensen flamastrem podkreśla CUDA STAYS pod zegarem 30 DAYS."""
    sc_biuro08(st, t, czerwien=0.20)
    kam(st, t, 47, lerp(650, 770, pr(t, 0, T)), CY + 12, lerp(1.24, 1.46, pr(t, 0, T)), pf=P.lalki)
    szk = K.lalka(st, t, "jensen", "jensen", 870, h=318, flip=-1, przod=58 * pr(t, 0.2, 1.5) + 12, tyl=-6)
    mrug(st, szk, t, 2.1)
    K.rzecz_w_dloni(st, t, "flam_sam", "flamaster", szk, h=30)
    k_out = ease(pr(t, 0.05, 1.6))
    for idx, (key, x0) in enumerate([("analityk1", 320), ("analityk2", 475), ("analityk3", 620)]):
        xx = lerp(x0, -180 - idx * 90, k_out)
        K.lalka(st, t, f"an_{idx}", key, xx, h=312, flip=-1 if k_out > 0.08 else 1,
                hop=abs(math.sin(t * 9 + idx)) * 6 * (1.0 if k_out < 0.95 else 0.0), przod=14, tyl=-6)
    tabliczka_akcent(st, "CUDA STAYS", 640, 290, styl="zielony", h=64, z=0.25)
    ku = ease_out(pr(t, 1.2, 2.4))
    if ku > 0.02:
        st.line([(500, 336), (lerp(500, 780, ku), 336)], P.rekwizyty + 0.01, width=7, color=J.NEON_ZIEL, z=0.28)
    zegar_na_nitce(st, t, x=1040, y=145, napis="30 DAYS")
    swiatlo(st, w, t, dim=0.90)


def s_powrot_2009(st, w, t, T):
    """Powrót do Toronto 2009 · prof. Hinton przy CRT wysyła kopertę FREE GPU? w prawo."""
    sc_toronto09(st, t)
    kam(st, t, 48, CX, CY + 6, lerp(1.06, 1.16, pr(t, 0, T)), pf=P.lalki)
    K.mebel(st, t, "biurko_t2", "biurko_lab", 660, h=180)
    K.na_blacie(st, t, "mon_p09", "monitor_crt", "biurko_t2", 690, h=148, tekst="FREE GPU?", blur=0)
    t_e = sl("powrot_2009", "email")
    hx = lerp(240, 510, ease_out(pr(t, 0.0, 0.48)))
    szk = K.lalka(st, t, "hinton", "hinton", hx, h=320, flip=1, przod=22 + math.sin(t * 14) * 14, tyl=-8)
    mrug(st, szk, t, 1.5)
    podpis(st, t, "Prof. Geoffrey Hinton", 495, 165, t0=sl("powrot_2009", "Geoffrey"), trwanie=2.3)
    zawieszka_czas(st, t, "Toronto, 2009", t0=0.0, trwanie=2.2, x=260)
    if t < t_e:
        k_pop = ease_out(pr(t, 0.0, 0.45))
        st.put(J.rek("koperta_gpu", tekst="FREE GPU?"), 690, lerp(585, 475, k_pop), P.rekwizyty + 0.01, h=72,
               rot=-8 * k_pop, shadow=(4, 6, 8, 0.35), z=0.32)
    else:
        k = ease(pr(t, t_e, min(T - 0.25, t_e + 1.5)))
        st.put(J.rek("koperta_gpu", tekst="FREE GPU?"), lerp(700, 1460, k), 425 - math.sin(k * math.pi) * 80,
               P.rekwizyty + 0.01, h=86, rot=-12 * k, shadow=(4, 6, 8, 0.4), z=0.35)
    swiatlo(st, w, t)


def s_hinton_cytat(st, w, t, T):
    """Ciąg 'powrot_2009', Z · w okularach Hintona migają setki małych ikon GPU · 1,000 RESEARCHERS · 1 FREE CARD?"""
    sc_toronto09(st, t)
    kam(st, t, 49, 635, CY + 6, lerp(1.36, 1.50, pr(t, 0, T)), pf=P.lalki)
    K.mebel(st, t, "biurko_t2", "biurko_lab", 660, h=180)
    K.na_blacie(st, t, "mon_hc", "monitor_crt", "biurko_t2", 690, h=158, tekst="1,000 BUYERS", blur=0, z=0.08)
    szk = K.lalka(st, t, "hinton", "hinton", 510, h=320, flip=1, przod=30 + math.sin(t * 5) * 10, tyl=-6)
    mrug(st, szk, t, 2.0)
    # migające miniaturowe zielone ikony GPU w obu szkłach okularów Hintona
    for u_ok in (152, 174):
        ox, oy = szk["punkt"](u_ok, 128)
        if int(t * 10 + u_ok) % 2 == 0:
            st.put(J.rek("karta_zielona", tekst=""), ox, oy, szk["p"], h=8 * szk["sc"] / 0.46,
                   anchor=(0.5, 0.5), alpha=0.88, shadow=None, z=0.04)
    k_ban = back(pr(t, 0.0, 0.48), 1.3)
    tabliczka_akcent(st, "1,000 RESEARCHERS · 1 FREE CARD?", 640, lerp(-80, 215, k_ban), styl="zielony", h=52, z=0.35)
    st.put(J.glow(J.NEON_ZIEL, 340), 690, 420, P.rekwizyty + 0.01, h=max(24.0, 300 * ease_out(pr(t, 0.0, 0.48))),
           mode="add", alpha=0.28, shadow=None, z=0.3)
    swiatlo(st, w, t)


def s_odmowa_powod(st, w, t, T):
    """PŚ Santa Clara 2009 · biurko zasypane górą rachunków Bumpgate · dłoń wali pieczątką NO i odrzuca kopertę."""
    sc_biuro08(st, t, czerwien=0.45)
    t_no = sl("odmowa_powod", "no")
    drg = 12.0 * max(0.0, 1.0 - abs(t - t_no) * 4.0) if t >= t_no else 0.0
    kam(st, t, 50, CX, CY + 10, lerp(1.18, 1.46, pr(t, 0, T)), pf=P.rekwizyty, drg=drg)
    K.mebel(st, t, "biurko_odm", "biurko_lab", 640, h=180)
    K.na_blacie(st, t, "rach_l", "sterta_rachunkow", "biurko_odm", 495, h=142, blur=0, z=0.06)
    K.na_blacie(st, t, "rach_r", "sterta_rachunkow", "biurko_odm", 790, h=150, lustro=True, sx=1.0, blur=0, z=0.06)
    if t < t_no:
        k = ease_out(pr(t, 0.0, min(t_no, 1.1)))
        st.put(J.rek("koperta_gpu", tekst="FREE GPU?"), lerp(-140, 640, k), 385, P.rekwizyty + 0.01, h=86,
               shadow=(4, 6, 8, 0.4), z=0.25)
    else:
        ko = ease(pr(t, t_no + 0.18, T - 0.2))
        st.put(J.rek("koperta_gpu", tekst="NO"), lerp(640, -180, ko), 385 - math.sin(ko * math.pi) * 90,
               P.rekwizyty + 0.01, h=86, rot=-320 * ko, shadow=(4, 6, 8, 0.4), z=0.25)
        st.put(J.rek("pieczatka", tekst="NO"), 640, lerp(-100, 345, back(pr(t, t_no, t_no + 0.24), 1.4)),
               P.rekwizyty + 0.02, h=112, rot=-10, shadow=(5, 7, 9, 0.45), z=0.45)
        iskry(st, t, t_no + 0.08, 640, 360, seed=97, col=(1.0, 0.45, 0.35))
    swiatlo(st, w, t)


def s_hinton_studenci(st, w, t, T):
    """Gabinet w Toronto · koperta NO spada na biurko · z prawej wchodzą Alex Krizhevsky i Ilya Sutskever."""
    sc_toronto09(st, t)
    kam(st, t, 51, CX, CY + 6, lerp(1.04, 1.12, pr(t, 0, T)), pf=P.lalki)
    K.mebel(st, t, "biurko_t3", "biurko_lab", 470, h=180)
    K.na_blacie(st, t, "kop_no", "koperta_gpu", "biurko_t3", 510, h=86, tekst="NO", rot=-8, blur=0, z=0.1)
    sh = K.lalka(st, t, "hinton", "hinton", 380, h=318, flip=1, przod=38 + math.sin(t * 4) * 10, tyl=28)
    mrug(st, sh, t, 1.6)
    k_in = ease_out(pr(t, 0.3, 1.8))
    K.lalka(st, t, "alex", "alex", lerp(1240, 770, k_in), h=314, flip=-1, hop=abs(math.sin(t * 8)) * 7 * (1 if t < 1.8 else 0), przod=24, tyl=-6)
    K.lalka(st, t, "ilya", "ilya", lerp(1380, 930, k_in), h=314, flip=-1, hop=abs(math.sin(t * 8 + 1)) * 7 * (1 if t < 1.8 else 0), przod=22, tyl=-6)
    podpis(st, t, "Alex Krizhevsky", 770, 170, t0=sl("hinton_studenci", "Alex"), trwanie=2.2)
    podpis(st, t, "Ilya Sutskever", 955, 225, t0=sl("hinton_studenci", "Ilya"), trwanie=2.2)
    swiatlo(st, w, t)


# ─── AKT IV: THE BEDROOM THAT CHANGED THE WORLD (2012–2024) ───

def s_alex_zakup(st, w, t, T):
    """Sypialnia Toronto 2012 · otwarta obudowa PC · Alex kolejno wciska dwie karty GTX 580 i naciska POWER."""
    sc_sypialnia12(st, t, topnieje=0.2)
    kam(st, t, 52, CX, CY + 6, lerp(1.06, 1.16, pr(t, 0, T)), pf=P.lalki)
    K.mebel(st, t, "biurko_a", "stolik_sypialnia", 720, h=180)
    t_g = sl("alex_zakup", "GTX")
    sa = K.lalka(st, t, "alex", "alex", 520, h=314, flip=1,
                 przod=44 + math.sin(t * 10) * 16, tyl=12)
    mrug(st, sa, t, 2.0)
    _, by, p_b = K.na_blacie(st, t, "pc_zak", "obudowa_pc", "biurko_a", 735, h=205, shadow=(5, 7, 9, 0.42))
    for idx, dy in enumerate((-120, -56)):
        k_c = back(pr(t, 0.1 + idx * 0.45, max(0.85, t_g) + idx * 0.45), 1.3)
        st.put(J.rek("karta_zielona", tekst="GTX 580"), lerp(885, 725, k_c), lerp(215, by + dy, k_c),
               p_b + 0.005, h=64, anchor=(0.5, 0.5), blur=0, shadow=(3, 4, 6, 0.35), z=0.14 + idx * 0.02)
    on_k = ease_out(pr(t, max(1.4, t_g + 0.7), min(T, t_g + 1.4)))
    if on_k > 0.02:
        for wy in (by - 135, by - 72):
            st.put(J.rek("wiatrak_gpu"), 713, wy, p_b + 0.006, h=50, anchor=(0.5, 0.5), rot=t * 720 * on_k, shadow=None, z=0.2)
        st.put(J.glow(), 735, by - 105, p_b + 0.008, w=320, anchor=(0.5, 0.5), mode="add",
               alpha=0.35 * on_k, shadow=None, tint=(0.45, 1.0, 0.55), z=0.25)
    zawieszka_czas(st, t, "Toronto, 2012", t0=0.0, trwanie=2.3, x=280)
    swiatlo(st, w, t)


def s_alex_prad(st, w, t, T):
    """Ciąg 'alex_zakup', PŚ · drżące biurko, fale gorąca, wirujący licznik · tata w drzwiach z długim rachunkiem BILL."""
    t_p = sl("alex_prad", "parents")
    dk = ease_out(pr(t, max(0.05, t_p - 0.8), max(0.9, t_p - 0.1)))
    sc_sypialnia12(st, t, topnieje=1.0, drzwi_k=dk)
    kam(st, t, 53, CX + 30, CY + 10, lerp(1.18, 1.28, pr(t, 0, T)), pf=P.lalki, drg=3.0)
    sh_b = math.sin(t * 42) * 3.0
    K.mebel(st, t, "biurko_a", "stolik_sypialnia", 720 + sh_b, h=180)
    K.lalka(st, t, "alex", "alex", 520, h=314, flip=1, przod=36 + math.sin(t * 10) * 10, tyl=-6)
    _, by, p_b = K.na_blacie(st, t, "pc_prad", "obudowa_pc", "biurko_a", 735 + sh_b, h=205, shadow=(5, 7, 9, 0.42))
    for wy in (by - 135, by - 72):
        st.put(J.rek("wiatrak_gpu"), 711 + sh_b, wy, p_b + 0.004, h=50, anchor=(0.5, 0.5), rot=t * 960, shadow=None, z=0.14)
    st.put(J.glow(), 735, by - 105, p_b + 0.006, w=340, anchor=(0.5, 0.5), mode="add",
           alpha=0.35 + 0.12 * math.sin(t * 18), shadow=None, tint=(0.45, 1.0, 0.55), z=0.16)
    dym(st, t, 735, by - 195, p=p_b + 0.002, skala=1.2, seed=99)
    st.put(J.rek("licznik_prad"), 985, 282, P.rekwizyty, h=138, anchor=(0.5, 0.5),
           blur=0, shadow=(4, 5, 6, 0.35), z=0.2)
    st.put(J.rek("wiatrak_gpu"), 985, 265, P.rekwizyty + 0.005, h=54, anchor=(0.5, 0.5),
           rot=t * 980, shadow=None, z=0.22)
    tx = lerp(1240, 1020, ease_out(pr(t, max(0.3, t_p - 0.6), t_p + 0.5)))
    szk_t = K.lalka(st, t, "tata", "tata_o" if t > t_p + 0.3 else "tata", tx, h=316, flip=-1, przod=54, tyl=-6)
    bill_h = lerp(95, 225, ease_out(pr(t, t_p, min(T, t_p + 0.7))))
    K.rzecz_w_dloni(st, t, "rach_prad", "rachunek_dlugi", szk_t, h=bill_h, napis=True)
    swiatlo(st, w, t)


def s_alex_cuda(st, w, t, T):
    """Bezpośrednia klamra autostrady CUDA (z aktu III) · wszystkie 10 pasów pędzą szmaragdowym pędem neuronów."""
    sc_autostrada_cuda(st, t, ruch=1.0)
    kam(st, t, 54, CX, CY, lerp(1.04, 1.18, pr(t, 0, T)), pf=P.rekwizyty)
    for idx in range(6):
        kf = (t * (1.4 + 0.25 * idx) + idx * 0.22) % 1.0
        lane_x = CX + ((idx - 2.5) * lerp(28, 120, kf * kf))
        st.put(J.rek("karta_zielona", tekst=""), lane_x, lerp(342, STOPY - 24, kf * kf),
               P.rekwizyty + 0.015, h=max(16.0, lerp(18, 66, kf * kf)), shadow=(3, 5, 7, 0.35), z=0.22)
    tabliczka_akcent(st, "CUDA · DEEP LEARNING", CX, 218, styl="zielony", h=58, z=0.35)
    swiatlo(st, w, t)


def s_alex_wygrana(st, w, t, T):
    """Detal ImageNet 2012 · puchar ALEXNET rozbija rekord · dwie małe lalki rywali upuszczają kartki z wrażenia."""
    sc_detal_wykres(st, t)
    t_c = sl("alex_wygrana", "crushed")
    drg = 12.0 * max(0.0, 1.0 - abs(t - t_c) * 3.5) if t >= t_c else 0.0
    kam(st, t, 55, CX, CY, lerp(1.04, 1.16, pr(t, 0, T)), pf=P.rekwizyty, drg=drg)
    for idx, (x, h0, lab) in enumerate([(350, 155, "OLD"), (540, 170, "LABS"), (730, 165, "GIANTS")]):
        hc = max(24.0, h0 * ease_out(pr(t, 0.0, 0.45 + idx * 0.08)))
        st.put(slupek_pap(115, hc, (74, 108, 148), lab), x, 580, P.rekwizyty, h=hc, anchor=(0.5, 1.0),
               shadow=(4, 6, 8, 0.35), z=0.1)
    # dwie małe lalki rywali na dole upuszczające notatki na "obsolete"
    drop_k = ease(pr(t, t_c + 0.1, min(T, t_c + 0.7)))
    for idx, (rk, rx) in enumerate([("inzynier1", 230), ("inzynier2", 640)]):
        sr = K.lalka(st, t, f"riv_{idx}", rk, rx, h=225, y=STOPY, flip=1,
                     lean=-12 * drop_k, przod=34 - 24 * drop_k, tyl=-6)
        if drop_k < 0.15:
            K.rzecz_w_dloni(st, t, f"not_{idx}", "dokument", sr, h=38, tekst="OLD")
        else:
            st.put(J.rek("dokument", tekst="OLD"), rx + 42, lerp(530, 675, drop_k), P.rekwizyty + 0.015,
                   h=42, rot=lerp(-10, 68, drop_k), shadow=(2, 3, 4, 0.3), z=0.22)
    k_p = back(pr(t, max(0.1, t_c - 0.3), t_c + 0.45), 1.4)
    st.put(J.rek("puchar"), 945, lerp(-140, 440, k_p), P.rekwizyty + 0.02, h=245, shadow=(5, 7, 10, 0.42), z=0.3)
    iskry(st, t, t_c + 0.15, 945, 340, seed=101, col=(0.55, 1.0, 0.55))
    zawieszka_czas(st, t, "ImageNet 2012 Winner", t0=0.0, trwanie=3.0, x=320)
    swiatlo(st, w, t)


def s_email_ai(st, w, t, T):
    """Nowoczesna hala Santa Clara 2012 · Jensen ściera GAMING ONLY i pisze AI COMPANY."""
    t_p = sl("email_ai", "pivoted")
    sc_hala12(st, t, napis_tab="AI COMPANY", skresl="GAMING ONLY", postep=pr(t, t_p - 0.2, t_p + 0.4))
    kam(st, t, 56, CX, CY + 6, lerp(1.06, 1.16, pr(t, 0, T)), pf=P.lalki)
    szk = K.lalka(st, t, "jensen", "jensen", lerp(240, 560, ease_out(pr(t, 0.0, 0.65))), h=318, flip=1,
                  przod=68 + math.sin(t * 14) * 18, tyl=-8)
    mrug(st, szk, t, 1.8)
    K.rzecz_w_dloni(st, t, "flam_ai", "flamaster", szk, h=30, rot=-24)
    iskry(st, t, t_p + 0.2, 660, 310, seed=105, col=(0.55, 1.0, 0.55))
    swiatlo(st, w, t)


def s_dally_cytat(st, w, t, T):
    """Hala PŚ · rzędy kart CUDA · prof. Bill Dally przestawia złotą wskazówkę zegara historii o +10 YEARS."""
    sc_hala12(st, t, napis_tab="AI COMPANY", skresl="GAMING ONLY", postep=1.0)
    kam(st, t, 57, lerp(615, 725, pr(t, 0, T)), CY + 10, lerp(1.18, 1.40, pr(t, 0, T)), pf=P.lalki)
    t_10 = sl("dally_cytat", "ten")
    sd = K.lalka(st, t, "dally", "dally", lerp(200, 410, ease_out(pr(t, 0.0, 0.45))), h=318, flip=1,
                 przod=48 + math.sin(t * 5) * 12 + 34 * pr(t, t_10 - 0.2, t_10 + 0.3), tyl=-6)
    mrug(st, sd, t, 1.9)
    podpis(st, t, "Prof. Bill Dally · Stanford", 420, 170, t0=sl("dally_cytat", "Bill"), trwanie=2.3)
    for idx in range(4):
        k_c = back(pr(t, idx * 0.12, 0.42 + idx * 0.14), 1.2)
        st.put(J.rek("karta_zielona", tekst="CUDA"), lerp(1280, 620 + idx * 120, k_c), 565 - (idx % 2) * 32,
               P.rekwizyty, h=96, blur=0, shadow=(4, 5, 7, 0.38), z=0.15 + idx * 0.01)
    # duży zegar historii z obracającą się wskazówką
    zx, zy = 875, 295
    st.put(J.rek("zegar_historia"), zx, zy, P.rekwizyty + 0.01, h=165, blur=0, shadow=(4, 6, 8, 0.38), z=0.25)
    ang = math.radians(lerp(-90, 270, ease_out(pr(t, max(0.3, t_10 - 0.2), t_10 + 0.65))))
    st.line([(zx, zy), (zx + 46 * math.cos(ang), zy + 46 * math.sin(ang))], P.rekwizyty + 0.02,
            width=5, color=J.CZERWIEN, z=0.28)
    okrzyk(st, t, "+10 YEARS!", 875, 195, t_10, trwanie=1.8, styl="zielony")
    iskry(st, t, t_10 + 0.2, zx, zy, seed=109, col=(0.55, 1.0, 0.55))
    swiatlo(st, w, t)


def s_dgx_budowa(st, w, t, T):
    """Detal · 24 serwery zjeżdżają między szczęki stalowej prasy DGX · po zgnieceniu wyłania się lśniący DGX-1."""
    sc_detal_cuda(st, t)
    t_b = min(sl("dgx_budowa", "box"), T * 0.50)
    drg = 14.0 * max(0.0, 1.0 - abs(t - t_b) * 3.5) if t >= t_b else 0.0
    kam(st, t, 58, CX, CY, lerp(1.06, 1.18, pr(t, 0, T)), pf=P.rekwizyty, drg=drg)
    if t < t_b:
        k_s = ease_out(pr(t, 0.0, t_b))
        for idx in range(24):
            side = -1 if idx % 2 == 0 else 1
            col_i = idx // 2
            xx = lerp(CX + side * (220 + (col_i % 3) * 125), CX, k_s)
            yy = 270 + (col_i % 4) * 52
            st.put(J.rek("cpu_box", tekst="SRV"), xx, yy, P.rekwizyty, h=62, shadow=(3, 4, 5, 0.35), z=0.14)
        st.put(J.rek("prasa_dgx"), CX, lerp(110, 278, k_s), P.rekwizyty + 0.01, h=168,
               shadow=(4, 6, 8, 0.4), z=0.25)
        st.put(J.rek("prasa_dgx", tekst=" "), CX, lerp(610, 442, k_s), P.rekwizyty + 0.01, h=168, sy=-1.0,
               shadow=(4, 6, 8, 0.4), z=0.25)
    else:
        k_d = back(pr(t, t_b, t_b + 0.35), 1.4)
        st.put(J.rek("skrzynia_dgx", tekst="DGX-1"), CX, CY + 20, P.rekwizyty + 0.02, h=max(120.0, 285 * k_d),
               shadow=(6, 9, 12, 0.45), z=0.35)
        st.put(J.glow(J.NEON_ZIEL, 420), CX, CY + 20, P.rekwizyty + 0.03, h=340, mode="add",
               alpha=0.36 * pr(t, t_b, T), shadow=None, z=0.4)
        dym(st, t, CX, CY - 95, skala=0.85, seed=113)
        iskry(st, t, t_b + 0.05, CX, CY + 20, seed=111)
    swiatlo(st, w, t)


def s_dgx_niesie(st, w, t, T):
    """Loft OpenAI w San Francisco 2016 · drzwi po lewej otwierają się, Jensen wnosi DGX-1 na stół."""
    dk = ease_out(pr(t, 0.0, 0.9))
    sc_openai16(st, t, drzwi_k=dk)
    kam(st, t, 59, lerp(450, 680, ease_out(pr(t, 0, T))), CY + 8, lerp(1.08, 1.24, pr(t, 0, T)), pf=P.lalki)
    K.mebel(st, t, "stol_oai", "stol_openai", 720, h=180)
    k_in = ease_out(pr(t, 0.0, min(2.0, T * 0.45)))
    jx = lerp(160, 480, k_in)
    sj = K.lalka(st, t, "jensen", "jensen", jx, h=320, flip=1, hop=abs(math.sin(t * 7)) * 7 * (1 if k_in < 0.99 else 0),
                 przod=46, tyl=36)
    mrug(st, sj, t, 2.2)
    by, p_b = K.blat_y(st, t, "stol_oai")
    k_put = ease_out(pr(t, min(1.6, T * 0.38), min(2.4, T * 0.56)))
    sx = lerp(jx + 115, 700, k_put)
    sy = lerp(475, by, k_put)
    st.put(J.rek("skrzynia_dgx", tekst="DGX-1"), sx, sy, p_b, h=146,
           anchor=(0.5, K._dol_rek("skrzynia_dgx")), blur=0, shadow=(4, 6, 8, 0.4), z=0.25)
    zawieszka_czas(st, t, "San Francisco, 2016 · OpenAI", t0=0.0, trwanie=2.8, x=350)
    swiatlo(st, w, t)


def s_dgx_ilya(st, w, t, T):
    """Ciąg 'dgx_niesie', PŚ · Ilya Sutskever ściska dłoń Jensena nad DGX-1 · echo pieczątki NO znika w świetle."""
    sc_openai16(st, t, drzwi_k=1.0)
    kam(st, t, 60, 680, CY + 12, lerp(1.30, 1.46, pr(t, 0, T)), pf=P.lalki)
    K.mebel(st, t, "stol_oai", "stol_openai", 720, h=180)
    K.lalka(st, t, "jensen", "jensen", 480, h=320, flip=1, przod=48, tyl=-6)
    ix = lerp(1180, 920, ease_out(pr(t, 0.0, 1.2)))
    si = K.lalka(st, t, "ilya", "ilya", ix, h=314, flip=-1, przod=48, tyl=-6)
    mrug(st, si, t, 1.8)
    K.na_blacie(st, t, "dgx_il", "skrzynia_dgx", "stol_oai", 700, h=148, tekst="DGX-1", blur=0, z=0.25)
    t_r = sl("dgx_ilya", "refused")
    if t < t_r + 1.0:
        al = max(0.0, 0.85 * (1.0 - pr(t, t_r, t_r + 1.0)))
        st.put(J.rek("pieczatka", tekst="2009: NO"), 700, 260, P.rekwizyty + 0.02, h=80, alpha=al, rot=-8,
               shadow=(3, 4, 6, 0.35), z=0.35)
    st.put(J.glow(J.NEON_ZIEL, 320), 700, 440, P.rekwizyty + 0.02, h=280, mode="add",
           alpha=0.35 * pr(t, t_r, T), shadow=None, z=0.3)
    swiatlo(st, w, t)


def s_dgx_podpis(st, w, t, T):
    """Ciąg 'dgx_ilya', Z · ekstremalne zbliżenie na pokrywę DGX-1 · Jensen podpisuje dedykację TO THE FUTURE."""
    sc_openai16(st, t, drzwi_k=1.0)
    kam(st, t, 61, 690, CY + 16, lerp(1.46, 1.68, pr(t, 0, T)), pf=P.rekwizyty)
    K.mebel(st, t, "stol_oai", "stol_openai", 720, h=180)
    szk = K.lalka(st, t, "jensen", "jensen", 480, h=320, flip=1, przod=54 + math.sin(t * 14) * 10, tyl=-6)
    K.lalka(st, t, "ilya", "ilya", 920, h=314, flip=-1, przod=24, tyl=-6)
    K.rzecz_w_dloni(st, t, "flam_dgx", "flamaster", szk, h=32, rot=-12)
    K.na_blacie(st, t, "dgx_pod", "skrzynia_dgx", "stol_oai", 700, h=170, tekst="DGX-1", blur=0, z=0.25)
    k_sig = back(pr(t, 0.0, 0.48), 1.2)
    tabliczka_akcent(st, "TO THE FUTURE", 700, lerp(-80, 290, k_sig), styl="zielony", h=68, z=0.4)
    st.put(J.glow(J.NEON_ZIEL, 420), 700, 440, P.rekwizyty + 0.03, h=max(24.0, 380 * ease_out(pr(t, 0.0, 0.6))),
           mode="add", alpha=0.38, shadow=None, z=0.45)
    swiatlo(st, w, t)


def s_tatuaz_100(st, w, t, T):
    """Salon tatuażu 2017 · ekran kursu wspina się $60 → $85 → $100 · Jensen podwija rękaw przed igłą."""
    sc_tatuaz17(st, t)
    kam(st, t, 62, CX, CY + 6, lerp(1.06, 1.18, pr(t, 0, T)), pf=P.lalki)
    kurs_t = "$60" if t < 0.7 else ("$85" if t < 1.35 else "$100!")
    st.put(J.rek("ekran_kurs", tekst=kurs_t), 235, 360, P.wzgorza + 0.01, h=128,
           shadow=(4, 6, 8, 0.38), z=0.12)
    iskry(st, t, 1.4, 235, 340, seed=114, col=(0.55, 1.0, 0.55))
    sj = K.lalka(st, t, "jensen", "jensen", lerp(320, 495, ease_out(pr(t, 0.0, 0.48))), h=320, flip=1,
                 przod=68 * ease_out(pr(t, 0.0, 0.52)), tyl=-6)
    mrug(st, sj, t, 1.7)
    szk_tat = K.lalka(st, t, "tatuazysta", "tatuazysta", lerp(960, 810, ease_out(pr(t, 0.0, 0.48))), h=320, flip=-1,
                      przod=54 + math.sin(t * 22) * 14, tyl=-6)
    K.rzecz_w_dloni(st, t, "igla_t", "igla", szk_tat, h=52, rot=-15)
    zawieszka_czas(st, t, "2017 · NVDA $100", t0=0.0, trwanie=2.5, x=280)
    swiatlo(st, w, t)


def s_tatuaz_placz(st, w, t, T):
    """Ciąg 'tatuaz_100', Z · igła dotyka ramienia, lecą papierowe łzy, dzieciaki wołają DAD, RELAX!"""
    sc_tatuaz17(st, t)
    kam(st, t, 63, 560, CY + 12, lerp(1.26, 1.38, pr(t, 0, T)), pf=P.lalki, drg=2.0)
    sj = K.lalka(st, t, "jensen", "jensen" if t < 0.3 else "jensen_o", 495, h=320, flip=1,
                 lean=-10 * ease_out(pr(t, 0.0, 0.45)), przod=lerp(24, 72, ease_out(pr(t, 0.0, 0.45))), tyl=-6)
    szk_tat = K.lalka(st, t, "tatuazysta", "tatuazysta", 810, h=320, flip=-1, przod=56 + math.sin(t * 24) * 12, tyl=-6)
    K.rzecz_w_dloni(st, t, "igla_t", "igla", szk_tat, h=52, rot=-15)
    lzy(st, t, 0.0, 515, 390)
    gwiazdki(st, sj, t, k=0.8)
    K.lalka(st, t, "dziecko1", "dziecko1", 175, h=252, flip=1, przod=110, tyl=-10)
    K.lalka(st, t, "dziecko2", "dziecko2", 315, h=246, flip=1, przod=115, tyl=-10)
    okrzyk(st, t, "DAD, RELAX!", 265, 235, sl("tatuaz_placz", "kids"), trwanie=1.8, styl="krem")
    swiatlo(st, w, t)


def s_splity_480(st, w, t, T):
    """Detal na papierze milimetrowym · bilet NVDA IPO 1999 ($12) rozkłada się w wachlarz 480 SHARES."""
    sc_detal_wykres(st, t)
    kam(st, t, 64, CX, CY, lerp(1.04, 1.16, pr(t, 0, T)), pf=P.rekwizyty)
    k_fan = ease_out(pr(t, 0.0, 1.6))
    n = 9
    for idx in range(n):
        ang = lerp(0, (idx - (n - 1) / 2) * 15, k_fan)
        dx = math.sin(math.radians(ang)) * 160
        dy = -abs(math.sin(math.radians(ang))) * 26
        st.put(J.rek("bilet_ipo", tekst="NVDA"), CX + dx, CY + 45 + dy, P.rekwizyty + idx * 0.001, h=164,
               rot=ang, shadow=(3, 4, 6, 0.32), z=0.1 + idx * 0.01)
    tabliczka_akcent(st, "1 SHARE -> 480 SHARES (2024)", CX, lerp(-80, 165, back(pr(t, 0.0, 0.48), 1.3)),
                     styl="zielony", h=56, z=0.35)
    iskry(st, t, 1.5, CX, CY - 20, seed=119, col=(0.55, 1.0, 0.55))
    swiatlo(st, w, t)


def s_dennys_tabliczka(st, w, t, T):
    """Dzienna loża Denny's 2023 przy palmach · kawa blisko Jensena · rzut kart w tył za kadr i łyk kawy pod tabliczką."""
    sc_dennys93(st, t, dzien=True)
    kam(st, t, 65, CX, CY + 6, lerp(1.04, 1.12, pr(t, 0, T)), pf=P.lalki)
    K.mebel(st, t, "stolik_d23", "blat_diner", 640, h=176)
    by, p_b = K.blat_y(st, t, "stolik_d23")
    # fazy ruchu Jensena: trzyma karty -> odmach do tyłu i rzut (3.1..3.75) -> sięga po kawę (3.75..4.35) -> pije (4.35..7.2)
    if t < 3.10:
        j_przod = 44 + math.sin(t * 4) * 5
        j_lean = 0.0
    elif t < 3.75:
        kt = pr(t, 3.10, 3.60)
        j_przod = lerp(44, -110, math.sin(kt * math.pi))
        j_lean = -8 * math.sin(kt * math.pi)
    elif t < 4.35:
        kr = ease_out(pr(t, 3.75, 4.35))
        j_przod = (lerp(420, 535, kr), lerp(485, by - 44, kr))
        j_lean = 4 * kr
    elif t < 5.35:
        kl = ease_out(pr(t, 4.35, 5.20))
        j_przod = (lerp(535, 488, kl), lerp(by - 44, 466, kl))
        j_lean = lerp(4, -6, kl)
    elif t < 6.45:
        j_przod = (488, 466 + math.sin((t - 5.35) * 6) * 4)
        j_lean = -6.0
    else:
        kd = ease_out(pr(t, 6.45, 7.35))
        j_przod = (lerp(488, 535, kd), lerp(466, by - 44, kd))
        j_lean = lerp(-6, 0, kd)
    sj = K.lalka(st, t, "jensen", "jensen", 440, h=318, flip=1, lean=j_lean, przod=j_przod, tyl=-6)
    mrug(st, sj, t, 1.6)
    # 3 karty NVDA w dłoni -> wyrzucone w tył poza lewy brzeg kadru
    if t < 3.10:
        K.rzecz_w_dloni(st, t, "karty_d", "bilet_ipo", sj, h=64, tekst="NVDA", rot=-12)
        hx, hy = sj["przod"]["dlon"]
        for off_r, dx_c in ((8, 6), (22, 12)):
            st.put(J.rek("bilet_ipo", tekst="NVDA"), hx + dx_c, hy - 3, sj["p"], h=64,
                   anchor=(0.5, 0.5), rot=off_r, blur=0, shadow=(2, 3, 4, 0.3), z=0.07)
    elif t < 3.95:
        kt = pr(t, 3.10, 3.78)
        for ci in range(3):
            kx = lerp(415, -210 - ci * 45, kt)
            ky = lerp(445, 195 + ci * 28, kt) - math.sin(kt * math.pi) * 85
            st.put(J.rek("bilet_ipo", tekst="NVDA"), kx, ky, sj["p"] + 0.01, h=64, anchor=(0.5, 0.5),
                   rot=-360 * kt - ci * 25, blur=0, shadow=(2, 3, 5, 0.32), z=0.12 + ci * 0.01)
    # kawa przysunięta blisko Jensena na stole (zero szpary) -> do ręki i łyk
    if t < 4.35:
        K.na_blacie(st, t, "dzbanek_tab", "dzbanek", "stolik_d23", 535, h=98)
        para(st, t, 535, by - 92, p_b + 0.002, n=5, wys=85, szer=16, seed=120)
    else:
        rot_k = -28.0 * pr(t, 4.45, 5.20) if t < 6.45 else lerp(-28.0, 0.0, pr(t, 6.45, 7.20))
        hx_k, hy_k = K.rzecz_w_dloni(st, t, "kawa_j", "dzbanek", sj, h=92, chwyt=(0.82, 0.45), rot=rot_k)
        para(st, t, hx_k - 18, hy_k - 42, sj["p"] + 0.01, n=4, wys=70, szer=12, seed=120)
    k_pl = back(pr(t, 0.3, 1.4), 1.3)
    st.put(J.rek("plakietka"), 640, lerp(-110, 235, k_pl), P.rekwizyty + 0.01, h=118,
           rot=math.sin(t * 2.5) * 2.0, blur=0, shadow=(4, 6, 8, 0.4), z=0.35)
    zawieszka_czas(st, t, "East San Jose, 2023", t0=0.0, trwanie=2.5, x=280)
    swiatlo(st, w, t)


def s_klamra_koniec(st, w, t, T):
    """Klamra końcowa · oprawiona pieczątka 2009: NO obok AI ERA · zegar 30 DAYS · gasną światła i zasuwa się kurtyna."""
    k_p = ease_out(pr(t, 0.0, min(1.8, T * 0.22)))
    sc_hala12(st, t, napis_tab="NVIDIA · $3 TRILLION", skresl="2009: NO FREE GPU", postep=k_p)
    kam(st, t, 66, CX, CY + 6, lerp(1.26, 1.0, ease_out(pr(t, 0, min(2.6, T * 0.28)))), pf=P.rekwizyty)
    k_in = ease_out(pr(t, 0.0, 0.65))
    y_stol = lerp(STOPY + 190, STOPY, k_in)
    K.mebel(st, t, "stol_fin", "biurko_lab", 640, h=176, y=y_stol)
    K.na_blacie(st, t, "gab_fin", "gablota_plakietka", "stol_fin", lerp(140, 505, k_in), h=156,
                tekst="2009: NO", rot=-3, blur=0, z=0.15)
    _, by, p_b = K.na_blacie(st, t, "dgx_fin", "skrzynia_dgx", "stol_fin", lerp(1140, 770, k_in), h=162,
                             tekst="AI ERA", blur=0, z=0.2)
    st.put(J.glow(J.NEON_ZIEL, 280), 770, by - 50, p_b + 0.005, h=300 * k_in + 40, mode="add",
           alpha=0.32 + 0.1 * math.sin(t * 4), shadow=None, z=0.25)
    if t < T * 0.45:
        papiery_deszcz(st, t, P.rekwizyty - 0.01, n=8, seed=199)
    zegar_na_nitce(st, t, x=1040, y=140, napis="30 DAYS")
    # końcowe wygaszenie świateł i zasunięcie kurtyny teatru papierowego
    k_cur = ease(pr(t, max(0.5, T - 1.35), T - 0.15))
    if k_cur > 0.005:
        p = 0.975
        a0, ax, ay = st.cam.screen(0, 0, p), st.cam.screen(1, 0, p), st.cam.screen(0, 1, p)
        x0, kx, y0 = a0[0], ax[0] - a0[0], a0[1]
        szer = 700.0
        for strona in (-1, 1):
            przes = (1.0 - k_cur) * (szer + 60)
            brzeg = 640 + 30 * strona * -1 + strona * przes
            wx, wy = (brzeg - x0) / kx, (-70 - y0) / (ay[1] - a0[1])
            st.put(J.Z0.kurtyna(strona), wx, wy, p, w=szer / kx,
                   anchor=(1.0 if strona < 0 else 0.0, 0.0), shadow=(8 * strona, 0, 14, 0.45), z=0.8)
        tabliczka_akcent(st, "PAPER THEATRE", CX, CY, styl="zloto", h=max(20.0, 74 * k_cur), p=p + 0.01, z=0.9)
    swiatlo(st, w, t, dim=lerp(1.0, 0.65, ease(pr(t, max(0.5, T - 1.6), T))))
