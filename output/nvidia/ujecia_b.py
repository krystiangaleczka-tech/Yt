"""Ujęcia filmu NVIDIA (Akt III i Akt IV) — teatr papierowy 2.5D, zasady z 8.12.2026.

Sceny poważne (krach_80, samotny_cuda) w 100 % bez gagów i akcentów muzycznych.
Wszystkie ujęcia mają akcję od t = 0.0, brak cięć w środku ujęcia i 100 % zgodność ekran–lektor.
"""
import math

import uklad_nv as K
import zestaw_nv as J
from papier import CX, CY, H, W, back, clamp, ease, ease_out
from scena import (P, STOPY, _baner, _slupek, dym, iskry, kam, lerp, lzy, okrzyk, podpis, pr,
                   sc_biuro08, sc_dennys93, sc_detal_cuda, sc_detal_wykres, sc_hala12, sc_openai16,
                   sc_sypialnia12, sc_tatuaz17, sc_toronto09, swiatlo, zawieszka_czas, zegar_na_nitce)
from ujecia_a import po_kw, sl


# ─── AKT III: THE SUICIDE BET ON FREE SILICON (2006–2009) ───

def s_cuda_wafel(st, w, t, T):
    """Detal krzemowego wafla 2006 · wafel kręci się lekko · szmaragdowy blok CUDA wpada i rozświetla układ."""
    sc_detal_cuda(st, t)
    kam(st, t, 40, CX, CY, lerp(1.0, 1.12, pr(t, 0, T)))
    st.put(J.rek("wafel_cuda"), CX, CY + 25, P.rekwizyty, h=380, rot=t * 14, z=0.15)
    t_c = sl("cuda_wafel", "CUDA")
    k_in = back(pr(t, max(0.1, t_c - 0.3), t_c + 0.5), 1.3)
    st.put(_baner("CUDA INSIDE", col=(18, 44, 34), fg=J.NEON_ZIEL, obrys=J.NEON_ZIEL),
           CX, lerp(-90, CY + 25, k_in), P.rekwizyty, h=70, z=0.35)
    iskry(st, t, t_c + 0.25, CX, CY + 25, seed=71, col=J.NEON_ZIEL)
    zawieszka_czas(st, t, "NOVEMBER 2006 · CUDA", t0=0.0, trwanie=2.8, x=300)
    swiatlo(st, w, t)


def s_cuda_koszt(st, w, t, T):
    """Laboratorium 2007 · gracz w słuchawkach ogląda pudełko CUDA? · słupek marży zjeżdża w dół."""
    sc_biuro08(st, t)
    kam(st, t, 41, CX, CY, lerp(1.04, 0.98, pr(t, 0, T)))
    szk = K.lalka(st, t, "gracz", "gracz", 420, h=298, flip=1, przod=42 + math.sin(t * 5) * 10, tyl=-6)
    K.rzecz_w_dloni(st, t, "pud_cuda", "pudelko", szk, h=96, tekst="CUDA?")
    okrzyk(st, t, "WHO ASKED?!", 430, 215, sl("cuda_koszt", "requested"), trwanie=1.7)
    # słupek marży topnieje w dół
    hm = max(48.0, lerp(310, 76, ease(pr(t, 0.2, T - 0.6))))
    st.put(_slupek(145, hm, J.CZERWIEN, "MARGIN"), 860, 610, P.rekwizyty, h=hm, anchor=(0.5, 1.0), z=0.2)
    swiatlo(st, w, t)


def s_cuda_brak_klienta(st, w, t, T):
    """Szeroka szmaragdowa autostrada obwodów CUDA · jedzie po niej jeden malutki samochodzik LAB w pustce."""
    sc_detal_cuda(st, t)
    kam(st, t, 42, lerp(600, 680, pr(t, 0, T)), CY, 1.02)
    # 10-pasmowa świetlna autostrada
    for lane in range(6):
        yy = 290 + lane * 52
        st.line([(80, yy), (1200, yy)], P.rekwizyty - 0.01, width=4, color=J.SZMARAGD, z=0.05)
    # jeden samotny samochodzik LAB
    ax = lerp(160, 1140, pr(t, 0.0, T))
    st.put(J.rek("autko_lab"), ax, 435 + math.sin(t * 16) * 3, P.rekwizyty + 0.01, h=64, z=0.25)
    zawieszka_czas(st, t, "10-LANE HIGHWAY · 1 CAR", t0=0.2, trwanie=3.0, x=320)
    swiatlo(st, w, t)


def s_bump_dym(st, w, t, T):
    """Ciemne laboratorium lipiec 2008 · trzy rzędy laptopów strzelają iskrami i puszczają jasny dym na ciemnym tle."""
    sc_biuro08(st, t, czerwien=0.45)
    t_f = sl("bump_dym", "defective")
    kam(st, t, 43, CX, CY, lerp(1.0, 1.09, pr(t, 0, T)), drg=6.0 * pr(t, t_f, T))
    K.mebel(st, t, "biuro_b", "biurko_lab", 640, h=175)
    for idx, lx in enumerate((455, 640, 825)):
        st.put(J.rek("laptop_dym"), lx, STOPY - 175, P.rekwizyty, h=80, anchor=(0.5, 1.0), rot=math.sin(t * 28 + idx) * 2.5, z=0.1)
        dym(st, t, lx, STOPY - 250, skala=1.15, seed=80 + idx)
        iskry(st, t, t_f + idx * 0.25, lx, STOPY - 220, seed=85 + idx, col=(255, 180, 72))
    zawieszka_czas(st, t, "JULY 2008 · BUMPGATE", t0=0.0, trwanie=2.8, x=300)
    swiatlo(st, w, t)


def s_bump_sec(st, w, t, T):
    """Detal formularza SEC FORM 10-Q · czerwony stempel -$196 MILLION uderza w papier."""
    sc_detal_cuda(st, t)
    t_196 = sl("bump_sec", "196")
    drg = 12.0 * max(0.0, 1.0 - abs(t - t_196) * 3.5) if t >= t_196 else 0.0
    kam(st, t, 44, CX, CY, lerp(1.02, 1.12, pr(t, 0, T)), drg=drg)
    st.put(J.rek("dokument", tekst="SEC 10-Q"), CX, CY + 20, P.rekwizyty, h=370, rot=-2, z=0.15)
    k_st = back(pr(t, max(0.2, t_196 - 0.35), t_196 + 0.15), 1.4)
    st.put(J.rek("pieczatka", tekst="-$196M"), CX, lerp(-120, CY + 35, k_st), P.rekwizyty + 0.02, h=116, rot=-11, z=0.35)
    iskry(st, t, t_196 + 0.1, CX, CY + 35, seed=91, col=J.CZERWIEN)
    swiatlo(st, w, t)


def s_krach_80(st, w, t, T):
    """SCENA POWAŻNA (0 gagów) · ciemne laboratorium 2008 · czerwona linia leci w dół -80% · inżynierowie w ciszy."""
    sc_biuro08(st, t, czerwien=0.85)
    kam(st, t, 45, CX, CY, lerp(1.06, 0.98, pr(t, 0, T)))
    K.lalka(st, t, "jensen", "jensen", 860, h=302, flip=-1, przod=10, tyl=-6)
    K.lalka(st, t, "inz1", "inzynier1", 340, h=294, flip=1, przod=8, tyl=-6)
    # pionowy spadek czerwonego słupka -80% na ekranie ściennym
    k_cr = ease(pr(t, 0.2, T - 0.5))
    st.line([(440, 200), (lerp(440, 820, k_cr), lerp(200, 440, k_cr))], P.rekwizyty, width=12, color=J.CZERWIEN, z=0.25)
    st.put(_baner("NVDA -80%", col=(72, 18, 22), fg=(255, 224, 220), obrys=J.CZERWIEN),
           640, lerp(210, 390, k_cr), P.rekwizyty + 0.01, h=66, z=0.3)
    swiatlo(st, w, t, dim=0.84, extra=(0.94, 0.86, 0.88))


def s_wallstreet_bunt(st, w, t, T):
    """Ciemne laboratorium · rząd analityków Wall Street wchodzi z lewej z tabliczkami KILL CUDA!"""
    sc_biuro08(st, t, czerwien=0.55)
    kam(st, t, 46, CX, CY, lerp(1.0, 1.07, pr(t, 0, T)))
    K.lalka(st, t, "jensen", "jensen", 870, h=302, flip=-1, przod=18, tyl=-8)
    k_in = ease_out(pr(t, 0.0, 1.4))
    for idx, (key, xcel, txt) in enumerate([("analityk1", 320, "KILL CUDA!"), ("analityk2", 475, "CUT R&D!"), ("analityk3", 620, "SELL!")]):
        xx = lerp(xcel - 340, xcel, k_in)
        K.lalka(st, t, f"an_{idx}", key, xx, h=296, flip=1, hop=abs(math.sin(t * 9 + idx)) * 8,
                przod=72 + math.sin(t * 10 + idx) * 14, tyl=-6)
        st.put(_baner(txt, col=(180, 38, 34), fg=J.KREM, obrys=J.KREM), xx + 20, 265 + (idx % 2) * 56,
               P.rekwizyty + 0.01, h=46, rot=math.sin(t * 9 + idx) * 5, z=0.3)
    swiatlo(st, w, t)


def s_samotny_cuda(st, w, t, T):
    """SCENA POWAŻNA (0 gagów) · analitycy odchodzą w lewo · zbliżenie na Jensena podkreślającego zielone CUDA pod zegarem 30 DAYS."""
    sc_biuro08(st, t, czerwien=0.25)
    kam(st, t, 47, lerp(640, 740, pr(t, 0, T)), CY - 15, lerp(1.04, 1.18, pr(t, 0, T)))
    K.lalka(st, t, "jensen", "jensen", 870, h=302, flip=-1, przod=54 * pr(t, 0.2, 1.4) + 12, tyl=-6)
    k_out = ease(pr(t, 0.05, 1.65))
    for idx, (key, x0) in enumerate([("analityk1", 320), ("analityk2", 475), ("analityk3", 620)]):
        xx = lerp(x0, -180 - idx * 90, k_out)
        K.lalka(st, t, f"an_{idx}", key, xx, h=296, flip=-1 if k_out > 0.08 else 1,
                hop=abs(math.sin(t * 9 + idx)) * 6 * (1.0 if k_out < 0.95 else 0.0), przod=14, tyl=-6)
    st.put(_baner("CUDA STAYS", col=(16, 44, 34), fg=J.NEON_ZIEL, obrys=J.NEON_ZIEL), 640, 290, P.rekwizyty, h=66, z=0.25)
    zegar_na_nitce(st, t, x=1040, y=150, napis="30 DAYS")
    swiatlo(st, w, t, dim=0.88)


def s_powrot_2009(st, w, t, T):
    """Powrót do Toronto 2009 · prof. Geoffrey Hinton z podpisem kończy pisać · koperta FREE GPU? leci w prawo."""
    sc_toronto09(st, t)
    kam(st, t, 48, CX, CY, lerp(1.02, 1.12, pr(t, 0, T)))
    K.mebel(st, t, "biurko_t2", "biurko_lab", 640, h=175)
    st.put(J.rek("monitor_crt", tekst="FREE GPU?"), 690, STOPY - 175, P.rekwizyty - 0.01, h=116, anchor=(0.5, 1.0), z=0.05)
    t_e = sl("powrot_2009", "email")
    K.lalka(st, t, "hinton", "hinton", 545, h=305, flip=1, przod=22 + math.sin(t * 12) * 12, tyl=-8)
    podpis(st, t, "Prof. Geoffrey Hinton", 495, 165, t0=sl("powrot_2009", "Geoffrey"), trwanie=2.3)
    zawieszka_czas(st, t, "TORONTO, 2009", t0=0.0, trwanie=2.2, x=240)
    if t >= t_e:
        k = ease(pr(t, t_e, min(T - 0.25, t_e + 1.5)))
        st.put(J.rek("koperta_gpu", tekst="FREE GPU?"), lerp(700, 1460, k), 425 - math.sin(k * math.pi) * 80,
               P.rekwizyty + 0.01, h=84, rot=-12 * k, z=0.35)
    swiatlo(st, w, t)


def s_hinton_cytat(st, w, t, T):
    """Zbliżenie na monitor CRT w Toronto · 1,000 RESEARCHERS · 1 FREE CARD? · migające karty w tle."""
    sc_toronto09(st, t)
    kam(st, t, 49, 640, CY - 25, lerp(1.14, 1.24, pr(t, 0, T)))
    K.mebel(st, t, "biurko_t2", "biurko_lab", 640, h=175)
    st.put(J.rek("monitor_crt", tekst="1,000 BUYERS"), 690, STOPY - 175, P.rekwizyty - 0.01, h=132, anchor=(0.5, 1.0), z=0.08)
    K.lalka(st, t, "hinton", "hinton", 545, h=305, flip=1, przod=30 + math.sin(t * 5) * 10, tyl=-6)
    st.put(_baner("1,000 RESEARCHERS · 1 FREE CARD?", col=(22, 34, 52), fg=J.NEON_ZIEL, obrys=J.SZMARAGD),
           640, 210, P.rekwizyty + 0.01, h=56, z=0.35)
    swiatlo(st, w, t)


def s_odmowa_powod(st, w, t, T):
    """Biuro Santa Clara po krachu · koperta wpada z lewej na stos rachunków · stempel NO odrzuca ją w lewo."""
    sc_biuro08(st, t, czerwien=0.5)
    t_no = sl("odmowa_powod", "no")
    drg = 11.0 * max(0.0, 1.0 - abs(t - t_no) * 4.0) if t >= t_no else 0.0
    kam(st, t, 50, CX, CY, lerp(1.02, 1.10, pr(t, 0, T)), drg=drg)
    K.mebel(st, t, "biurko_odm", "biurko_lab", 640, h=175)
    for dx in (-110, 110):
        st.put(J.rek("dokument", tekst="BILL"), 640 + dx, STOPY - 175, P.rekwizyty - 0.01, h=86, anchor=(0.5, 1.0), z=0.05)
    if t < t_no:
        k = ease_out(pr(t, 0.0, min(t_no, 1.3)))
        st.put(J.rek("koperta_gpu", tekst="FREE GPU?"), lerp(-140, 640, k), 380, P.rekwizyty + 0.01, h=84, z=0.25)
    else:
        ko = ease(pr(t, t_no + 0.2, T - 0.2))
        st.put(J.rek("koperta_gpu", tekst="NO"), lerp(640, -180, ko), 380 - math.sin(ko * math.pi) * 90,
               P.rekwizyty + 0.01, h=84, rot=-320 * ko, z=0.25)
        st.put(J.rek("pieczatka", tekst="NO"), 640, lerp(-100, 340, back(pr(t, t_no, t_no + 0.26), 1.4)),
               P.rekwizyty + 0.02, h=112, rot=-10, z=0.45)
    swiatlo(st, w, t)


def s_hinton_studenci(st, w, t, T):
    """Gabinet w Toronto · koperta NO spada na biurko · z prawej wchodzą Alex Krizhevsky i Ilya Sutskever."""
    sc_toronto09(st, t)
    kam(st, t, 51, CX, CY, lerp(1.02, 1.08, pr(t, 0, T)))
    K.mebel(st, t, "biurko_t3", "biurko_lab", 460, h=175)
    st.put(J.rek("koperta_gpu", tekst="NO"), 510, STOPY - 175, P.rekwizyty, h=56, anchor=(0.5, 1.0), rot=-8, z=0.1)
    K.lalka(st, t, "hinton", "hinton", 380, h=302, flip=1, przod=38 + math.sin(t * 4) * 10, tyl=28)
    k_in = ease_out(pr(t, 0.3, 1.8))
    K.lalka(st, t, "alex", "alex", lerp(1240, 770, k_in), h=298, flip=-1, hop=abs(math.sin(t * 8)) * 7 * (1 if t < 1.8 else 0), przod=24, tyl=-6)
    K.lalka(st, t, "ilya", "ilya", lerp(1380, 930, k_in), h=298, flip=-1, hop=abs(math.sin(t * 8 + 1)) * 7 * (1 if t < 1.8 else 0), przod=22, tyl=-6)
    podpis(st, t, "Alex Krizhevsky", 770, 170, t0=sl("hinton_studenci", "Alex"), trwanie=2.2)
    podpis(st, t, "Ilya Sutskever", 955, 225, t0=sl("hinton_studenci", "Ilya"), trwanie=2.2)
    swiatlo(st, w, t)


# ─── AKT IV: THE BEDROOM THAT CHANGED THE WORLD (2012–2024) ───

def s_alex_zakup(st, w, t, T):
    """Sypialnia Toronto 2012 · Alex wciska dwie zielone karty GeForce GTX 580 do otwartego komputera."""
    sc_sypialnia12(st, t, topnieje=0.2)
    kam(st, t, 52, CX, CY, lerp(1.0, 1.10, pr(t, 0, T)))
    K.mebel(st, t, "biurko_a", "stolik_sypialnia", 720, h=175)
    t_g = sl("alex_zakup", "GTX")
    K.lalka(st, t, "alex", "alex", 520, h=298, flip=1, przod=42 + math.sin(t * 8) * 14, tyl=12)
    for idx, cx in enumerate((665, 795)):
        k_c = back(pr(t, 0.2 + idx * 0.45, max(0.9, t_g) + idx * 0.45), 1.3)
        st.put(J.rek("karta_zielona", tekst="GTX 580"), cx, lerp(220, STOPY - 175, k_c), P.rekwizyty, h=68, anchor=(0.5, 1.0), z=0.15)
    zawieszka_czas(st, t, "TORONTO, 2012", t0=0.0, trwanie=2.3, x=260)
    swiatlo(st, w, t)


def s_alex_prad(st, w, t, T):
    """Sypialnia 2012 · komputer trzęsie biurkiem, śnieg topnieje · tata zagląda z prawej z rachunkiem ELECTRIC BILL."""
    sc_sypialnia12(st, t, topnieje=1.0)
    kam(st, t, 53, CX, CY, lerp(1.04, 1.12, pr(t, 0, T)), drg=3.0)
    K.mebel(st, t, "biurko_a", "stolik_sypialnia", 720, h=175)
    K.lalka(st, t, "alex", "alex", 520, h=298, flip=1, przod=34 + math.sin(t * 10) * 8, tyl=-6)
    for idx, cx in enumerate((665, 795)):
        st.put(J.rek("karta_zielona", tekst="GTX 580"), cx + math.sin(t * 45 + idx) * 3, STOPY - 175, P.rekwizyty, h=68, anchor=(0.5, 1.0), z=0.15)
    dym(st, t, 730, STOPY - 245, skala=1.15, seed=99)
    st.put(J.rek("licznik_prad"), 975, 345, P.rekwizyty, h=104, rot=t * 540, z=0.2)
    # tata wchodzi z prawej z długim rachunkiem za prąd
    t_p = sl("alex_prad", "parents")
    tx = lerp(1240, 1020, ease_out(pr(t, max(0.3, t_p - 0.6), t_p + 0.5)))
    szk_t = K.lalka(st, t, "tata", "tata", tx, h=302, flip=-1, przod=54, tyl=-6)
    K.rzecz_w_dloni(st, t, "rach_prad", "rachunek", szk_t, h=125)
    swiatlo(st, w, t)


def s_alex_cuda(st, w, t, T):
    """Detal autostrady CUDA · tysiące zielonych impulsów neuronowych pędzą po 10 pasach rozświetlając cały układ."""
    sc_detal_cuda(st, t)
    kam(st, t, 54, CX, CY, lerp(1.0, 1.12, pr(t, 0, T)))
    for lane in range(6):
        yy = 270 + lane * 56
        st.line([(60, yy), (1220, yy)], P.rekwizyty - 0.01, width=5, color=J.NEON_ZIEL, z=0.05)
        for p_i in range(4):
            xx = 80 + ((t * (380 + lane * 45) + p_i * 290 + lane * 70) % 1140)
            st.put(J.glow(J.NEON_ZIEL, 96), xx, yy, P.rekwizyty + 0.01, h=52, alpha=0.85, z=0.2)
    st.put(_baner("CUDA · DEEP LEARNING", col=(16, 44, 34), fg=J.NEON_ZIEL, obrys=J.NEON_ZIEL),
           CX, 165, P.rekwizyty + 0.02, h=60, z=0.35)
    swiatlo(st, w, t)


def s_alex_wygrana(st, w, t, T):
    """Detal tablicy wyników IMAGENET 2012 · zielony puchar ALEXNET rozbija rekord."""
    sc_detal_wykres(st, t)
    t_c = sl("alex_wygrana", "crushed")
    drg = 11.0 * max(0.0, 1.0 - abs(t - t_c) * 3.5) if t >= t_c else 0.0
    kam(st, t, 55, CX, CY, lerp(1.0, 1.10, pr(t, 0, T)), drg=drg)
    for x, h0, lab in [(350, 155, "OLD"), (540, 170, "LABS"), (730, 165, "GIANTS")]:
        st.put(_slupek(115, h0, (66, 98, 138), lab), x, 600, P.rekwizyty, h=h0, anchor=(0.5, 1.0), z=0.1)
    k_p = back(pr(t, max(0.1, t_c - 0.3), t_c + 0.5), 1.4)
    st.put(J.rek("puchar"), 940, lerp(-140, 440, k_p), P.rekwizyty + 0.02, h=240, z=0.3)
    iskry(st, t, t_c + 0.15, 940, 340, seed=101, col=J.NEON_ZIEL)
    zawieszka_czas(st, t, "IMAGENET 2012 WINNER", t0=0.0, trwanie=3.0, x=320)
    swiatlo(st, w, t)


def s_email_ai(st, w, t, T):
    """Nowoczesna hala Santa Clara 2012 · Jensen ściera GAMING ONLY i pisze wielkimi literami AI COMPANY."""
    t_p = sl("email_ai", "pivoted")
    sc_hala12(st, t, napis_tab="AI COMPANY", skresl="GAMING ONLY", postep=pr(t, t_p - 0.2, t_p + 0.4))
    kam(st, t, 56, CX, CY, lerp(1.0, 1.10, pr(t, 0, T)))
    szk = K.lalka(st, t, "jensen", "jensen", lerp(430, 560, pr(t, 0, T)), h=304, flip=1,
                  przod=68 + math.sin(t * 11) * 16, tyl=-8)
    K.rzecz_w_dloni(st, t, "flam_ai", "flamaster", szk, h=30, rot=-24)
    iskry(st, t, t_p + 0.2, 660, 310, seed=105, col=J.NEON_ZIEL)
    swiatlo(st, w, t)


def s_dally_cytat(st, w, t, T):
    """Hala inżynierska · rzędy kart CUDA READY · prof. Bill Dally przesuwa zegar historii o +10 YEARS."""
    sc_hala12(st, t, napis_tab="AI COMPANY", skresl="GAMING ONLY", postep=1.0)
    kam(st, t, 57, lerp(610, 670, pr(t, 0, T)), CY, 1.03)
    K.lalka(st, t, "dally", "dally", 410, h=302, flip=1, przod=48 + math.sin(t * 5) * 12, tyl=-6)
    podpis(st, t, "Prof. Bill Dally · Stanford", 420, 170, t0=sl("dally_cytat", "Bill"), trwanie=2.3)
    # rząd kart CUDA READY wjeżdża z prawej
    for idx in range(4):
        k_c = back(pr(t, 0.2 + idx * 0.25, 0.9 + idx * 0.25), 1.2)
        st.put(J.rek("karta_zielona", tekst="CUDA"), lerp(1420, 660 + idx * 120, k_c), 565 - (idx % 2) * 35,
               P.rekwizyty, h=76, z=0.15 + idx * 0.01)
    okrzyk(st, t, "+10 YEARS!", 850, 260, sl("dally_cytat", "ten"), trwanie=1.8, col=(18, 44, 34), fg=J.NEON_ZIEL)
    swiatlo(st, w, t)


def s_dgx_budowa(st, w, t, T):
    """Detal na ciemnym stole · 250 malutkich szarych serwerów sprasowuje się w jedną skrzynię DGX-1."""
    sc_detal_cuda(st, t)
    t_b = min(sl("dgx_budowa", "box"), T * 0.52)
    drg = 12.0 * max(0.0, 1.0 - abs(t - t_b) * 3.5) if t >= t_b else 0.0
    kam(st, t, 58, CX, CY, lerp(1.0, 1.12, pr(t, 0, T)), drg=drg)
    if t < t_b:
        k_s = ease(pr(t, 0.0, t_b))
        for idx in range(8):
            side = -1 if idx < 4 else 1
            xx = lerp(CX + side * (220 + (idx % 4) * 95), CX, k_s)
            yy = 290 + (idx % 4) * 68
            st.put(J.rek("cpu_box", tekst="SRV"), xx, yy, P.rekwizyty, h=58, z=0.15)
        st.put(_baner("250 SERVERS", col=(36, 44, 58), fg=J.KREM, obrys=J.ZLOTO), CX, 180, P.rekwizyty + 0.01, h=54, z=0.25)
    else:
        k_d = back(pr(t, t_b, t_b + 0.45), 1.4)
        st.put(J.rek("skrzynia_dgx", tekst="DGX-1"), CX, CY + 20, P.rekwizyty + 0.02, h=max(20.0, 220 * k_d), z=0.35)
        iskry(st, t, t_b + 0.05, CX, CY + 20, seed=111, col=J.ZLOTO)
    swiatlo(st, w, t)


def s_dgx_niesie(st, w, t, T):
    """Loft OpenAI San Francisco 2016 · Jensen wchodzi z lewej niosąc skrzynię DGX-1 oburącz na stół."""
    sc_openai16(st, t)
    kam(st, t, 59, lerp(600, 660, pr(t, 0, T)), CY, 1.03)
    K.mebel(st, t, "stol_oai", "stol_openai", 720, h=175)
    k_in = ease_out(pr(t, 0.0, 2.2))
    jx = lerp(160, 480, k_in)
    K.lalka(st, t, "jensen", "jensen", jx, h=304, flip=1, hop=abs(math.sin(t * 7)) * 7 * (1 if t < 2.2 else 0),
            przod=46, tyl=36)
    # skrzynia jedzie z Jensenem, a po 2.2 s stoi na stole OpenAI
    sx = lerp(jx + 115, 700, ease_out(pr(t, 1.8, 2.6)))
    sy = lerp(470, STOPY - 175, ease_out(pr(t, 1.8, 2.6)))
    st.put(J.rek("skrzynia_dgx", tekst="DGX-1"), sx, sy, P.rekwizyty + 0.01, h=110, anchor=(0.5, 1.0), z=0.25)
    zawieszka_czas(st, t, "SAN FRANCISCO, 2016 · OPENAI", t0=0.0, trwanie=3.0, x=350)
    swiatlo(st, w, t)


def s_dgx_ilya(st, w, t, T):
    """Stół OpenAI 2016 · Ilya Sutskever ściska rękę Jensena nad DGX-1 · blask skrzyni zakrywa echo pieczątki NO."""
    sc_openai16(st, t)
    kam(st, t, 60, CX, CY, lerp(1.04, 1.14, pr(t, 0, T)))
    K.mebel(st, t, "stol_oai", "stol_openai", 720, h=175)
    K.lalka(st, t, "jensen", "jensen", 480, h=304, flip=1, przod=48, tyl=-6)
    ix = lerp(1180, 920, ease_out(pr(t, 0.0, 1.2)))
    K.lalka(st, t, "ilya", "ilya", ix, h=298, flip=-1, przod=48, tyl=-6)
    st.put(J.rek("skrzynia_dgx", tekst="DGX-1"), 700, STOPY - 175, P.rekwizyty + 0.01, h=114, anchor=(0.5, 1.0), z=0.25)
    # klamra: echo małej pieczątki NO z 2009 rozpływa się w zielonym świetle DGX-1
    t_r = sl("dgx_ilya", "refused")
    if t < t_r + 1.0:
        al = max(0.0, 0.85 * (1.0 - pr(t, t_r, t_r + 1.0)))
        st.put(J.rek("pieczatka", tekst="2009: NO"), 700, 260, P.rekwizyty + 0.02, h=74, alpha=al, rot=-8, z=0.35)
    st.put(J.glow(J.NEON_ZIEL, 320), 700, 440, P.rekwizyty + 0.02, h=280, alpha=0.35 * pr(t, t_r, T), z=0.3)
    swiatlo(st, w, t)


def s_dgx_podpis(st, w, t, T):
    """Zbliżenie na pokrywę DGX-1 · dłoń z flamastrem kreśli dedykację · szmaragdowy rozbłysk."""
    sc_openai16(st, t)
    kam(st, t, 61, 700, CY + 20, lerp(1.16, 1.26, pr(t, 0, T)))
    K.mebel(st, t, "stol_oai", "stol_openai", 720, h=175)
    szk = K.lalka(st, t, "jensen", "jensen", 480, h=304, flip=1, przod=54 + math.sin(t * 14) * 10, tyl=-6)
    K.lalka(st, t, "ilya", "ilya", 920, h=298, flip=-1, przod=24, tyl=-6)
    K.rzecz_w_dloni(st, t, "flam_dgx", "flamaster", szk, h=32, rot=-12)
    st.put(J.rek("skrzynia_dgx", tekst="DGX-1"), 700, STOPY - 175, P.rekwizyty + 0.01, h=140, anchor=(0.5, 1.0), z=0.25)
    k_sig = back(pr(t, 0.5, 1.6), 1.2)
    st.put(_baner("TO THE FUTURE OF COMPUTING", col=(18, 28, 36), fg=J.NEON_ZIEL, obrys=J.ZLOTO),
           700, 285, P.rekwizyty + 0.02, h=max(8.0, 58 * k_sig), z=0.4)
    st.put(J.glow(J.NEON_ZIEL, 420), 700, 440, P.rekwizyty + 0.03, h=380, alpha=0.42 * pr(t, 2.0, T), z=0.45)
    swiatlo(st, w, t)


def s_tatuaz_100(st, w, t, T):
    """Neonowy salon tatuażu 2017 · NVDA $100 · Jensen podwija rękaw przed tatuażystą z igłą."""
    sc_tatuaz17(st, t)
    kam(st, t, 62, CX, CY, lerp(1.0, 1.09, pr(t, 0, T)))
    K.lalka(st, t, "jensen", "jensen", 540, h=304, flip=1, przod=42, tyl=-6)
    szk_tat = K.lalka(st, t, "tatuazysta", "tatuazysta", 815, h=306, flip=-1, przod=54 + math.sin(t * 22) * 8, tyl=-6)
    K.rzecz_w_dloni(st, t, "igla_tat", "igla", szk_tat, h=46)
    zawieszka_czas(st, t, "2017 · NVDA $100", t0=0.0, trwanie=2.5, x=280)
    swiatlo(st, w, t)


def s_tatuaz_placz(st, w, t, T):
    """Zbliżenie na salon tatuażu · komiczna fontanna łez Jensena · dwójka dzieci łapie się za głowy DAD, RELAX!"""
    sc_tatuaz17(st, t)
    kam(st, t, 63, CX, CY - 15, lerp(1.10, 1.18, pr(t, 0, T)), drg=3.5)
    K.lalka(st, t, "jensen", "jensen", 545, h=304, flip=1, lean=-6 + math.sin(t * 24) * 3, przod=76, tyl=68)
    szk_tat = K.lalka(st, t, "tatuazysta", "tatuazysta", 810, h=306, flip=-1, przod=56, tyl=-6)
    K.rzecz_w_dloni(st, t, "igla_tat", "igla", szk_tat, h=46)
    lzy(st, t, 0.0, 545, 425)
    # dzieci po lewej
    K.lalka(st, t, "dziecko1", "dziecko1", 265, h=235, flip=1, przod=84, tyl=80)
    K.lalka(st, t, "dziecko2", "dziecko2", 375, h=228, flip=1, przod=84, tyl=80)
    okrzyk(st, t, "DAD, RELAX!", 320, 250, sl("tatuaz_placz", "kids"), trwanie=1.8)
    swiatlo(st, w, t)


def s_splity_480(st, w, t, T):
    """Detal 2024 · pojedynczy bilet IPO 1999 $12 rozkłada się w gigantyczny szmaragdowy wachlarz 480 SHARES."""
    sc_detal_wykres(st, t)
    kam(st, t, 64, CX, CY, lerp(1.10, 0.96, pr(t, 0, T)))
    k_fan = ease_out(pr(t, 0.3, T - 0.6))
    for idx in range(-4, 5):
        ang = idx * 14 * k_fan
        rx = CX + math.sin(math.radians(ang)) * 180 * k_fan
        ry = CY + 80 - math.cos(math.radians(ang)) * 90 * k_fan
        st.put(J.rek("bilet_ipo", tekst="$12" if idx == 0 and k_fan < 0.3 else "NVDA"),
               rx, ry, P.rekwizyty + idx * 0.001, h=128, rot=ang, z=0.15 + abs(idx) * 0.01)
    st.put(_baner("1 SHARE -> 480 SHARES (2024)", col=(16, 44, 34), fg=J.NEON_ZIEL, obrys=J.ZLOTO),
           CX, 165, P.rekwizyty + 0.02, h=64, z=0.4)
    swiatlo(st, w, t)


def s_dennys_tabliczka(st, w, t, T):
    """Dzienna loża Denny's 2023 (Podejście 3) · nad stolikiem zjeżdża mosiężna tabliczka THE $1 TRILLION BOOTH."""
    sc_dennys93(st, t, dzien=True)
    kam(st, t, 65, CX, CY, lerp(1.0, 1.09, pr(t, 0, T)))
    K.mebel(st, t, "stolik_d23", "blat_diner", 640, h=172)
    st.put(J.rek("dzbanek"), 640, STOPY - 172, P.rekwizyty, h=72, anchor=(0.5, 1.0), z=0.1)
    dym(st, t, 640, STOPY - 242, skala=0.7, seed=120)
    K.lalka(st, t, "jensen", "jensen", 440, h=302, flip=1, przod=44, tyl=-6)
    k_pl = back(pr(t, 0.3, 1.4), 1.3)
    st.put(J.rek("plakietka"), 640, lerp(-110, 235, k_pl), P.rekwizyty + 0.01, h=110, rot=math.sin(t * 2.5) * 2.0, z=0.35)
    zawieszka_czas(st, t, "EAST SAN JOSE, 2023", t0=0.0, trwanie=2.5, x=280)
    swiatlo(st, w, t)


def s_klamra_koniec(st, w, t, T):
    """Klamra końcowa w hali · lśniący chip obok oprawionej pieczątki NO (2009) i tykającego zegara 30 DAYS · podpis."""
    sc_hala12(st, t, napis_tab="NVIDIA · $3 TRILLION", skresl="2009: NO FREE GPU", postep=1.0)
    kam(st, t, 66, CX, CY, lerp(1.08, 0.96, pr(t, 0, T)))
    K.mebel(st, t, "stol_fin", "biurko_lab", 640, h=172)
    st.put(J.rek("pieczatka", tekst="2009: NO"), 515, STOPY - 172, P.rekwizyty, h=76, anchor=(0.5, 1.0), rot=-6, z=0.15)
    st.put(J.rek("skrzynia_dgx", tekst="AI ERA"), 755, STOPY - 172, P.rekwizyty + 0.01, h=102, anchor=(0.5, 1.0), z=0.2)
    zegar_na_nitce(st, t, x=1040, y=140, napis="30 DAYS")
    swiatlo(st, w, t)
