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
                   podpis, pr, sc_biuro08, sc_dennys93, sc_detal_cuda, sc_detal_wykres, sc_hala12,
                   sc_openai16, sc_sypialnia12, sc_tatuaz17, sc_toronto09, slupek_pap, swiatlo,
                   tabliczka_akcent, zawieszka_czas, zegar_na_nitce)
from ujecia_a import po_kw, sl


# ─── AKT III: THE SUICIDE BET ON FREE SILICON (2006–2009) ───

def s_cuda_wafel(st, w, t, T):
    """Detal krzemowego wafla na zielonej macie 2006 · szmaragdowa tabliczka CUDA INSIDE wpada z gwiazdkami."""
    sc_detal_cuda(st, t)
    kam(st, t, 40, CX, CY, lerp(1.06, 1.18, pr(t, 0, T)), pf=P.rekwizyty)
    st.put(J.rek("wafel_cuda"), CX, CY + 25, P.rekwizyty, h=385, rot=t * 14, shadow=(6, 9, 12, 0.45), z=0.15)
    t_c = sl("cuda_wafel", "CUDA")
    k_in = back(pr(t, max(0.1, t_c - 0.3), t_c + 0.5), 1.3)
    tabliczka_akcent(st, "CUDA INSIDE", CX, lerp(-90, CY + 25, k_in), styl="zielony", h=68, z=0.35)
    iskry(st, t, t_c + 0.25, CX, CY + 25, seed=71, col=(0.55, 1.0, 0.55))
    zawieszka_czas(st, t, "November 2006 · CUDA", t0=0.0, trwanie=2.8, x=300)
    swiatlo(st, w, t)


def s_cuda_koszt(st, w, t, T):
    """Laboratorium 2007 · gracz w słuchawkach z pudełkiem CUDA? · kartonowy słupek MARGIN spada w dół."""
    sc_biuro08(st, t)
    kam(st, t, 41, CX, CY + 8, lerp(1.14, 1.24, pr(t, 0, T)), pf=P.lalki)
    szk = K.lalka(st, t, "gracz", "gracz", 420, h=312, flip=1, przod=42 + math.sin(t * 5) * 10, tyl=-6)
    mrug(st, szk, t, 1.7)
    K.rzecz_w_dloni(st, t, "pud_cuda", "pudelko", szk, h=96, tekst="CUDA?")
    okrzyk(st, t, "WHO ASKED?!", 435, 210, sl("cuda_koszt", "requested"), trwanie=1.7)
    hm = max(58.0, lerp(360, 76, ease_out(pr(t, 0.0, T * 0.55))))
    st.put(slupek_pap(155, hm, J.CZERWIEN, "MARGIN"), lerp(1120, 860, ease_out(pr(t, 0.0, 0.45))), 610,
           P.rekwizyty, h=hm, anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.38), z=0.2)
    swiatlo(st, w, t)


def s_cuda_brak_klienta(st, w, t, T):
    """Detal autostrady obwodów CUDA · jedzie po niej jeden malutki papierowy samochodzik LAB."""
    sc_detal_cuda(st, t)
    kam(st, t, 42, lerp(600, 680, pr(t, 0, T)), CY, 1.08, pf=P.rekwizyty)
    for lane in range(6):
        yy = 290 + lane * 52
        st.line([(80, yy), (1200, yy)], P.rekwizyty - 0.01, width=4, color=J.SZMARAGD, z=0.05)
    ax = lerp(160, 1140, pr(t, 0.0, T))
    st.put(J.rek("autko_lab"), ax, 435 + math.sin(t * 16) * 3, P.rekwizyty + 0.01, h=66,
           shadow=(4, 6, 8, 0.4), z=0.25)
    zawieszka_czas(st, t, "10-Lane Highway · 1 Car", t0=0.2, trwanie=3.0, x=320)
    swiatlo(st, w, t)


def s_bump_dym(st, w, t, T):
    """Laboratorium Santa Clara · lipiec 2008 · trzy rzędy laptopów strzelają płomieniami i jasnym papierowym dymem."""
    sc_biuro08(st, t, czerwien=0.55)
    kam(st, t, 43, CX, CY + 6, lerp(1.06, 1.14, pr(t, 0, T)), pf=P.rekwizyty, drg=3.0)
    K.mebel(st, t, "stol_b", "biurko_lab", 640, h=180)
    for idx, lx in enumerate((480, 640, 800)):
        st.put(J.rek("laptop_dym"), lx, STOPY - 180, P.rekwizyty - 0.01, h=78, anchor=(0.5, 1.0),
               shadow=(3, 4, 6, 0.35), z=0.05)
        plomien(st, t, lx, STOPY - 214, h=52, seed=81 + idx)
        dym(st, t, lx, STOPY - 255, skala=1.05, seed=81 + idx)
        if t < 1.2 + idx * 0.4:
            iskry(st, t, 0.35 + idx * 0.35, lx, STOPY - 230, seed=85 + idx, col=(1.0, 0.7, 0.35))
    zawieszka_czas(st, t, "July 2008 · Bumpgate", t0=0.0, trwanie=2.8, x=290)
    swiatlo(st, w, t)


def s_bump_sec(st, w, t, T):
    """Detal na stole · formularz SEC FORM 10-Q · ciężki czerwony stempel -$196M uderza w papier."""
    sc_detal_wykres(st, t)
    t_196 = sl("bump_sec", "196")
    drg = 12.0 * max(0.0, 1.0 - abs(t - t_196) * 4.0) if t >= t_196 else 0.0
    kam(st, t, 44, CX, CY, lerp(1.10, 1.24, pr(t, 0, T)), pf=P.rekwizyty, drg=drg)
    st.put(J.rek("dokument", tekst="SEC 10-Q"), lerp(CX - 340, CX, ease_out(pr(t, 0.0, 0.45))), CY + 20, P.rekwizyty, h=350, rot=-3,
           shadow=(6, 9, 12, 0.45), z=0.15)
    k_st = back(pr(t, max(0.3, t_196 - 0.1), t_196 + 0.3), 1.4)
    if t >= max(0.3, t_196 - 0.1):
        st.put(J.rek("pieczatka", tekst="-$196M"), CX, lerp(-80, CY + 35, k_st), P.rekwizyty + 0.02, h=110, rot=-11,
               shadow=(5, 7, 9, 0.45), z=0.35)
        iskry(st, t, t_196 + 0.1, CX, CY + 35, seed=91, col=(1.0, 0.4, 0.35))
    swiatlo(st, w, t)


def s_krach_80(st, w, t, T):
    """SCENA POWAŻNA (0 gagów) · wielki ekran krachu w biurze Santa Clara · czerwona linia -80%, kartki opadają."""
    sc_biuro08(st, t, czerwien=0.80)
    kam(st, t, 45, CX, CY + 6, lerp(1.08, 1.02, pr(t, 0, T)), pf=P.lalki)
    papiery_deszcz(st, t, P.lalki - 0.01, n=8, seed=92)
    K.lalka(st, t, "jensen", "jensen", 860, h=318, flip=-1, przod=10, tyl=-6)
    K.lalka(st, t, "inz1", "inzynier1", 340, h=310, flip=1, przod=8, tyl=-6)
    k_cr = ease_out(pr(t, 0.0, T * 0.65))
    st.line([(440, 200), (lerp(440, 820, k_cr), lerp(200, 440, k_cr))], P.rekwizyty, width=14, color=J.CZERWIEN, z=0.25)
    tabliczka_akcent(st, "NVDA -80%", lerp(480, 640, k_cr), lerp(140, 390, k_cr), styl="czerwony", h=64, z=0.3)
    swiatlo(st, w, t, dim=0.88, extra=(0.94, 0.86, 0.88))


def s_wallstreet_bunt(st, w, t, T):
    """Ciemne laboratorium · rząd analityków Wall Street wchodzi z lewej z tabliczkami KILL CUDA!"""
    sc_biuro08(st, t, czerwien=0.50)
    kam(st, t, 46, CX, CY + 8, lerp(1.08, 1.16, pr(t, 0, T)), pf=P.lalki)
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
    """SCENA POWAŻNA (0 gagów), Z · analitycy odchodzą w lewo · zbliżenie na Jensena z tabliczką CUDA STAYS."""
    sc_biuro08(st, t, czerwien=0.20)
    kam(st, t, 47, lerp(650, 770, pr(t, 0, T)), CY + 12, lerp(1.24, 1.44, pr(t, 0, T)), pf=P.lalki)
    szk = K.lalka(st, t, "jensen", "jensen", 870, h=318, flip=-1, przod=54 * pr(t, 0.2, 1.4) + 12, tyl=-6)
    mrug(st, szk, t, 2.1)
    k_out = ease(pr(t, 0.05, 1.65))
    for idx, (key, x0) in enumerate([("analityk1", 320), ("analityk2", 475), ("analityk3", 620)]):
        xx = lerp(x0, -180 - idx * 90, k_out)
        K.lalka(st, t, f"an_{idx}", key, xx, h=312, flip=-1 if k_out > 0.08 else 1,
                hop=abs(math.sin(t * 9 + idx)) * 6 * (1.0 if k_out < 0.95 else 0.0), przod=14, tyl=-6)
    tabliczka_akcent(st, "CUDA STAYS", 640, 290, styl="zielony", h=64, z=0.25)
    zegar_na_nitce(st, t, x=1040, y=145, napis="30 DAYS")
    swiatlo(st, w, t, dim=0.90)


def s_powrot_2009(st, w, t, T):
    """Powrót do Toronto 2009 · prof. Hinton przy CRT wysyła kopertę FREE GPU? w prawo."""
    sc_toronto09(st, t)
    kam(st, t, 48, CX, CY + 6, lerp(1.06, 1.16, pr(t, 0, T)), pf=P.lalki)
    K.mebel(st, t, "biurko_t2", "biurko_lab", 660, h=180)
    st.put(J.rek("monitor_crt", tekst="FREE GPU?"), 690, STOPY - 180, P.rekwizyty - 0.01, h=118, anchor=(0.5, 1.0),
           shadow=(4, 5, 6, 0.35), z=0.05)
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
    """Ciąg 'powrot_2009', Z · zbliżenie na monitor CRT w Toronto · 1,000 RESEARCHERS · 1 FREE CARD?"""
    sc_toronto09(st, t)
    kam(st, t, 49, 640, CY + 8, lerp(1.36, 1.48, pr(t, 0, T)), pf=P.lalki)
    K.mebel(st, t, "biurko_t2", "biurko_lab", 660, h=180)
    st.put(J.rek("monitor_crt", tekst="1,000 BUYERS"), 690, STOPY - 180, P.rekwizyty - 0.01, h=132,
           anchor=(0.5, 1.0), shadow=(4, 5, 6, 0.35), z=0.08)
    szk = K.lalka(st, t, "hinton", "hinton", 510, h=320, flip=1, przod=30 + math.sin(t * 5) * 10, tyl=-6)
    mrug(st, szk, t, 2.0)
    k_ban = back(pr(t, 0.0, 0.48), 1.3)
    tabliczka_akcent(st, "1,000 RESEARCHERS · 1 FREE CARD?", 640, lerp(-80, 215, k_ban), styl="zielony", h=52, z=0.35)
    st.put(J.glow(J.NEON_ZIEL, 340), 690, 420, P.rekwizyty + 0.01, h=max(24.0, 300 * ease_out(pr(t, 0.0, 0.48))),
           mode="add", alpha=0.28, shadow=None, z=0.3)
    swiatlo(st, w, t)


def s_odmowa_powod(st, w, t, T):
    """PŚ w biurze Santa Clara po krachu · koperta wpada na stos rachunków · pieczątka NO odbija ją w lewo."""
    sc_biuro08(st, t, czerwien=0.45)
    t_no = sl("odmowa_powod", "no")
    drg = 11.0 * max(0.0, 1.0 - abs(t - t_no) * 4.0) if t >= t_no else 0.0
    kam(st, t, 50, CX, CY + 10, lerp(1.18, 1.28, pr(t, 0, T)), pf=P.rekwizyty, drg=drg)
    K.mebel(st, t, "biurko_odm", "biurko_lab", 640, h=180)
    for dx in (-110, 110):
        st.put(J.rek("dokument", tekst="BILL"), 640 + dx, STOPY - 180, P.rekwizyty - 0.01, h=88, anchor=(0.5, 1.0),
               shadow=(3, 4, 5, 0.35), z=0.05)
    if t < t_no:
        k = ease_out(pr(t, 0.0, min(t_no, 1.3)))
        st.put(J.rek("koperta_gpu", tekst="FREE GPU?"), lerp(-140, 640, k), 380, P.rekwizyty + 0.01, h=86,
               shadow=(4, 6, 8, 0.4), z=0.25)
    else:
        ko = ease(pr(t, t_no + 0.2, T - 0.2))
        st.put(J.rek("koperta_gpu", tekst="NO"), lerp(640, -180, ko), 380 - math.sin(ko * math.pi) * 90,
               P.rekwizyty + 0.01, h=86, rot=-320 * ko, shadow=(4, 6, 8, 0.4), z=0.25)
        st.put(J.rek("pieczatka", tekst="NO"), 640, lerp(-100, 340, back(pr(t, t_no, t_no + 0.26), 1.4)),
               P.rekwizyty + 0.02, h=112, rot=-10, shadow=(5, 7, 9, 0.45), z=0.45)
        iskry(st, t, t_no + 0.1, 640, 355, seed=97, col=(1.0, 0.45, 0.35))
    swiatlo(st, w, t)


def s_hinton_studenci(st, w, t, T):
    """Gabinet w Toronto · koperta NO spada na biurko · z prawej wchodzą Alex Krizhevsky i Ilya Sutskever."""
    sc_toronto09(st, t)
    kam(st, t, 51, CX, CY + 6, lerp(1.04, 1.12, pr(t, 0, T)), pf=P.lalki)
    K.mebel(st, t, "biurko_t3", "biurko_lab", 470, h=180)
    st.put(J.rek("koperta_gpu", tekst="NO"), 510, STOPY - 180, P.rekwizyty, h=58, anchor=(0.5, 1.0), rot=-8,
           shadow=(3, 4, 5, 0.35), z=0.1)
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
    """Sypialnia Toronto 2012 · Alex montuje dwie zielone karty GeForce GTX 580 w domowym PC."""
    sc_sypialnia12(st, t, topnieje=0.2)
    kam(st, t, 52, CX, CY + 6, lerp(1.06, 1.14, pr(t, 0, T)), pf=P.lalki)
    K.mebel(st, t, "biurko_a", "stolik_sypialnia", 720, h=180)
    t_g = sl("alex_zakup", "GTX")
    sa = K.lalka(st, t, "alex", "alex", 520, h=314, flip=1, przod=42 + math.sin(t * 8) * 14, tyl=12)
    mrug(st, sa, t, 2.0)
    for idx, cx in enumerate((665, 795)):
        k_c = back(pr(t, 0.2 + idx * 0.45, max(0.9, t_g) + idx * 0.45), 1.3)
        st.put(J.rek("karta_zielona", tekst="GTX 580"), cx, lerp(220, STOPY - 180, k_c), P.rekwizyty, h=68,
               anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.35), z=0.15)
    zawieszka_czas(st, t, "Toronto, 2012", t0=0.0, trwanie=2.3, x=280)
    swiatlo(st, w, t)


def s_alex_prad(st, w, t, T):
    """Ciąg 'alex_zakup', PŚ · komputer bucha parą · drzwi po prawej otwierają się i wchodzi tata z rachunkiem."""
    t_p = sl("alex_prad", "parents")
    dk = ease_out(pr(t, max(0.05, t_p - 0.8), max(0.9, t_p - 0.1)))
    sc_sypialnia12(st, t, topnieje=1.0, drzwi_k=dk)
    kam(st, t, 53, CX + 30, CY + 10, lerp(1.18, 1.26, pr(t, 0, T)), pf=P.lalki, drg=2.5)
    K.mebel(st, t, "biurko_a", "stolik_sypialnia", 720, h=180)
    K.lalka(st, t, "alex", "alex", 520, h=314, flip=1, przod=34 + math.sin(t * 10) * 8, tyl=-6)
    for idx, cx in enumerate((665, 795)):
        st.put(J.rek("karta_zielona", tekst="GTX 580"), cx + math.sin(t * 45 + idx) * 3, STOPY - 180, P.rekwizyty,
               h=68, anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.35), z=0.15)
    dym(st, t, 730, STOPY - 250, skala=1.15, seed=99)
    st.put(J.rek("licznik_prad"), 975, 345, P.rekwizyty, h=104, rot=t * 540, shadow=(4, 5, 6, 0.35), z=0.2)
    tx = lerp(1240, 1020, ease_out(pr(t, max(0.3, t_p - 0.6), t_p + 0.5)))
    szk_t = K.lalka(st, t, "tata", "tata_o" if t > t_p + 0.3 else "tata", tx, h=316, flip=-1, przod=54, tyl=-6)
    K.rzecz_w_dloni(st, t, "rach_prad", "rachunek", szk_t, h=128)
    swiatlo(st, w, t)


def s_alex_cuda(st, w, t, T):
    """Detal autostrady CUDA · tysiące zielonych impulsów neuronowych pędzą po obwodach."""
    sc_detal_cuda(st, t)
    kam(st, t, 54, CX, CY, lerp(1.04, 1.16, pr(t, 0, T)), pf=P.rekwizyty)
    for lane in range(6):
        yy = 270 + lane * 56
        st.line([(60, yy), (1220, yy)], P.rekwizyty - 0.01, width=5, color=J.NEON_ZIEL, z=0.05)
        for p_i in range(4):
            xx = 80 + ((t * (380 + lane * 45) + p_i * 290 + lane * 70) % 1140)
            st.put(J.glow(J.NEON_ZIEL, 96), xx, yy, P.rekwizyty + 0.01, h=52, mode="add", alpha=0.85, shadow=None, z=0.2)
    tabliczka_akcent(st, "CUDA · DEEP LEARNING", CX, 165, styl="zielony", h=58, z=0.35)
    swiatlo(st, w, t)


def s_alex_wygrana(st, w, t, T):
    """Detal papierowej tablicy wyników IMAGENET 2012 · złoty puchar ALEXNET rozbija rekord."""
    sc_detal_wykres(st, t)
    t_c = sl("alex_wygrana", "crushed")
    drg = 11.0 * max(0.0, 1.0 - abs(t - t_c) * 3.5) if t >= t_c else 0.0
    kam(st, t, 55, CX, CY, lerp(1.04, 1.14, pr(t, 0, T)), pf=P.rekwizyty, drg=drg)
    for idx, (x, h0, lab) in enumerate([(350, 155, "OLD"), (540, 170, "LABS"), (730, 165, "GIANTS")]):
        hc = max(24.0, h0 * ease_out(pr(t, 0.0, 0.45 + idx * 0.08)))
        st.put(slupek_pap(115, hc, (74, 108, 148), lab), x, 600, P.rekwizyty, h=hc, anchor=(0.5, 1.0),
               shadow=(4, 6, 8, 0.35), z=0.1)
    k_p = back(pr(t, max(0.1, t_c - 0.3), t_c + 0.5), 1.4)
    st.put(J.rek("puchar"), 940, lerp(-140, 440, k_p), P.rekwizyty + 0.02, h=240, shadow=(5, 7, 10, 0.42), z=0.3)
    iskry(st, t, t_c + 0.15, 940, 340, seed=101, col=(0.55, 1.0, 0.55))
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
    """Hala inżynierska PŚ · rzędy kart CUDA · prof. Bill Dally przesuwa zegar historii o +10 YEARS."""
    sc_hala12(st, t, napis_tab="AI COMPANY", skresl="GAMING ONLY", postep=1.0)
    kam(st, t, 57, lerp(615, 665, pr(t, 0, T)), CY + 10, 1.18, pf=P.lalki)
    sd = K.lalka(st, t, "dally", "dally", lerp(200, 410, ease_out(pr(t, 0.0, 0.45))), h=318, flip=1,
                 przod=48 + math.sin(t * 5) * 12, tyl=-6)
    mrug(st, sd, t, 1.9)
    podpis(st, t, "Prof. Bill Dally · Stanford", 420, 170, t0=sl("dally_cytat", "Bill"), trwanie=2.3)
    for idx in range(4):
        k_c = back(pr(t, idx * 0.12, 0.42 + idx * 0.14), 1.2)
        st.put(J.rek("karta_zielona", tekst="CUDA"), lerp(1280, 660 + idx * 120, k_c), 565 - (idx % 2) * 35,
               P.rekwizyty, h=82, shadow=(4, 5, 7, 0.38), z=0.15 + idx * 0.01)
    okrzyk(st, t, "+10 YEARS!", 850, 225, sl("dally_cytat", "ten"), trwanie=1.8, styl="zielony")
    swiatlo(st, w, t)


def s_dgx_budowa(st, w, t, T):
    """Detal na stole · 250 serwerów sprasowuje się z błyskiem w złotą skrzynię DGX-1."""
    sc_detal_cuda(st, t)
    t_b = min(sl("dgx_budowa", "box"), T * 0.52)
    drg = 12.0 * max(0.0, 1.0 - abs(t - t_b) * 3.5) if t >= t_b else 0.0
    kam(st, t, 58, CX, CY, lerp(1.06, 1.18, pr(t, 0, T)), pf=P.rekwizyty, drg=drg)
    if t < t_b:
        k_s = ease_out(pr(t, 0.0, t_b))
        for idx in range(8):
            side = -1 if idx < 4 else 1
            xx = lerp(CX + side * (220 + (idx % 4) * 95), CX, k_s)
            yy = 290 + (idx % 4) * 68
            st.put(J.rek("cpu_box", tekst="SRV"), xx, yy, P.rekwizyty, h=58, shadow=(3, 4, 6, 0.35), z=0.15)
        tabliczka_akcent(st, "250 SERVERS", CX, 180, styl="krem", h=52, z=0.25)
    else:
        k_d = back(pr(t, t_b, t_b + 0.45), 1.4)
        st.put(J.rek("skrzynia_dgx", tekst="DGX-1"), CX, CY + 20, P.rekwizyty + 0.02, h=max(20.0, 220 * k_d),
               shadow=(6, 9, 12, 0.45), z=0.35)
        iskry(st, t, t_b + 0.05, CX, CY + 20, seed=111)
    swiatlo(st, w, t)


def s_dgx_niesie(st, w, t, T):
    """Loft OpenAI w San Francisco 2016 · drzwi po lewej otwierają się, Jensen wnosi DGX-1 na stół."""
    dk = ease_out(pr(t, 0.0, 0.9))
    sc_openai16(st, t, drzwi_k=dk)
    kam(st, t, 59, lerp(600, 660, pr(t, 0, T)), CY + 6, 1.06, pf=P.lalki)
    K.mebel(st, t, "stol_oai", "stol_openai", 720, h=180)
    k_in = ease_out(pr(t, 0.0, 2.2))
    jx = lerp(160, 480, k_in)
    sj = K.lalka(st, t, "jensen", "jensen", jx, h=320, flip=1, hop=abs(math.sin(t * 7)) * 7 * (1 if t < 2.2 else 0),
                 przod=46, tyl=36)
    mrug(st, sj, t, 2.8)
    sx = lerp(jx + 115, 700, ease_out(pr(t, 1.8, 2.6)))
    sy = lerp(475, STOPY - 180, ease_out(pr(t, 1.8, 2.6)))
    st.put(J.rek("skrzynia_dgx", tekst="DGX-1"), sx, sy, P.rekwizyty + 0.01, h=112, anchor=(0.5, 1.0),
           shadow=(4, 6, 8, 0.4), z=0.25)
    zawieszka_czas(st, t, "San Francisco, 2016 · OpenAI", t0=0.0, trwanie=3.0, x=350)
    swiatlo(st, w, t)


def s_dgx_ilya(st, w, t, T):
    """Ciąg 'dgx_niesie', PŚ · Ilya Sutskever ściska dłoń Jensena nad DGX-1 · echo pieczątki NO znika w świetle."""
    sc_openai16(st, t, drzwi_k=1.0)
    kam(st, t, 60, 680, CY + 12, lerp(1.22, 1.32, pr(t, 0, T)), pf=P.lalki)
    K.mebel(st, t, "stol_oai", "stol_openai", 720, h=180)
    K.lalka(st, t, "jensen", "jensen", 480, h=320, flip=1, przod=48, tyl=-6)
    ix = lerp(1180, 920, ease_out(pr(t, 0.0, 1.2)))
    si = K.lalka(st, t, "ilya", "ilya", ix, h=314, flip=-1, przod=48, tyl=-6)
    mrug(st, si, t, 1.8)
    st.put(J.rek("skrzynia_dgx", tekst="DGX-1"), 700, STOPY - 180, P.rekwizyty + 0.01, h=114, anchor=(0.5, 1.0),
           shadow=(4, 6, 8, 0.4), z=0.25)
    t_r = sl("dgx_ilya", "refused")
    if t < t_r + 1.0:
        al = max(0.0, 0.85 * (1.0 - pr(t, t_r, t_r + 1.0)))
        st.put(J.rek("pieczatka", tekst="2009: NO"), 700, 260, P.rekwizyty + 0.02, h=74, alpha=al, rot=-8,
               shadow=(3, 4, 6, 0.35), z=0.35)
    st.put(J.glow(J.NEON_ZIEL, 320), 700, 440, P.rekwizyty + 0.02, h=280, mode="add",
           alpha=0.35 * pr(t, t_r, T), shadow=None, z=0.3)
    swiatlo(st, w, t)


def s_dgx_podpis(st, w, t, T):
    """Ciąg 'dgx_ilya', Z · zbliżenie na pokrywę DGX-1 · Jensen podpisuje dedykację, Ilya patrzy z uznaniem."""
    sc_openai16(st, t, drzwi_k=1.0)
    kam(st, t, 61, 690, CY + 16, lerp(1.36, 1.50, pr(t, 0, T)), pf=P.rekwizyty)
    K.mebel(st, t, "stol_oai", "stol_openai", 720, h=180)
    szk = K.lalka(st, t, "jensen", "jensen", 480, h=320, flip=1, przod=54 + math.sin(t * 14) * 10, tyl=-6)
    K.lalka(st, t, "ilya", "ilya", 920, h=314, flip=-1, przod=24, tyl=-6)
    K.rzecz_w_dloni(st, t, "flam_dgx", "flamaster", szk, h=32, rot=-12)
    st.put(J.rek("skrzynia_dgx", tekst="DGX-1"), 700, STOPY - 180, P.rekwizyty + 0.01, h=140, anchor=(0.5, 1.0),
           shadow=(4, 6, 8, 0.4), z=0.25)
    k_sig = back(pr(t, 0.0, 0.48), 1.2)
    tabliczka_akcent(st, "TO THE FUTURE OF COMPUTING", 700, lerp(-80, 290, k_sig), styl="zielony", h=52, z=0.4)
    st.put(J.glow(J.NEON_ZIEL, 420), 700, 440, P.rekwizyty + 0.03, h=max(24.0, 380 * ease_out(pr(t, 0.0, 0.6))),
           mode="add", alpha=0.38, shadow=None, z=0.45)
    swiatlo(st, w, t)


def s_tatuaz_100(st, w, t, T):
    """Salon tatuażu 2017 · NVDA $100 · Jensen przed tatuażystą z brzęczącą igłą."""
    sc_tatuaz17(st, t)
    kam(st, t, 62, CX, CY + 6, lerp(1.06, 1.16, pr(t, 0, T)), pf=P.lalki)
    sj = K.lalka(st, t, "jensen", "jensen", lerp(320, 495, ease_out(pr(t, 0.0, 0.48))), h=320, flip=1,
                 przod=64 * ease_out(pr(t, 0.0, 0.48)), tyl=-6)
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
    """Dzienna loża Denny's 2023 przy palmach · paruje dzbanek kawy · zjeżdża mosiężna plakietka $1 TRILLION BOOTH."""
    sc_dennys93(st, t, dzien=True)
    kam(st, t, 65, CX, CY + 6, lerp(1.04, 1.12, pr(t, 0, T)), pf=P.lalki)
    K.mebel(st, t, "stolik_d23", "blat_diner", 640, h=176)
    st.put(J.rek("dzbanek"), 640, STOPY - 176, P.rekwizyty, h=72, anchor=(0.5, 1.0), shadow=(3, 4, 5, 0.35), z=0.1)
    para(st, t, 640, STOPY - 248, P.rekwizyty, n=5, wys=85, szer=16, seed=120)
    sj = K.lalka(st, t, "jensen", "jensen", 440, h=318, flip=1, przod=44, tyl=-6)
    mrug(st, sj, t, 1.6)
    k_pl = back(pr(t, 0.3, 1.4), 1.3)
    st.put(J.rek("plakietka"), 640, lerp(-110, 235, k_pl), P.rekwizyty + 0.01, h=110,
           rot=math.sin(t * 2.5) * 2.0, shadow=(4, 6, 8, 0.4), z=0.35)
    zawieszka_czas(st, t, "East San Jose, 2023", t0=0.0, trwanie=2.5, x=280)
    swiatlo(st, w, t)


def s_klamra_koniec(st, w, t, T):
    """Klamra końcowa w hali Santa Clara · stempel 2009: NO obok świecącej skrzyni AI ERA i zegara 30 DAYS."""
    sc_hala12(st, t, napis_tab="NVIDIA · $3 TRILLION", skresl="2009: NO FREE GPU", postep=1.0)
    kam(st, t, 66, CX, CY + 6, lerp(1.12, 1.0, pr(t, 0, T)), pf=P.rekwizyty)
    K.mebel(st, t, "stol_fin", "biurko_lab", 640, h=176)
    k_in = ease_out(pr(t, 0.0, 0.48))
    st.put(J.rek("pieczatka", tekst="2009: NO"), lerp(140, 515, k_in), STOPY - 176, P.rekwizyty, h=76, anchor=(0.5, 1.0), rot=-6,
           shadow=(4, 5, 6, 0.38), z=0.15)
    st.put(J.rek("skrzynia_dgx", tekst="AI ERA"), lerp(1140, 755, k_in), STOPY - 176, P.rekwizyty + 0.01, h=102, anchor=(0.5, 1.0),
           shadow=(4, 6, 8, 0.4), z=0.2)
    st.put(J.glow(J.NEON_ZIEL, 260), 755, STOPY - 220, P.rekwizyty + 0.015, h=220, mode="add",
           alpha=0.25 + 0.1 * math.sin(t * 4), shadow=None, z=0.25)
    zegar_na_nitce(st, t, x=1040, y=140, napis="30 DAYS")
    swiatlo(st, w, t)
