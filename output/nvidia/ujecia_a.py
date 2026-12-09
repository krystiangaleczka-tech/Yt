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
                   pr, sc_biuro08, sc_biuro96, sc_dennys93, sc_dennys_zewn, sc_detal_nv1, sc_detal_wykres, sc_hala12,
                   sc_nasdaq99, sc_nasdaq_parkiet, sc_sequoia93, sc_stanford04, sc_sypialnia12, sc_tokio96,
                   sc_toronto09, slupek_pap, swiatlo, tabliczka_akcent, zawieszka_czas, zegar_na_nitce)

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
    """Snappy 2,5 s otwarcie · Toronto 2009 · Hinton pisze przy migającym monitorze CRT i sięga klawiatury."""
    sc_toronto09(st, t)
    kam(st, t, 1, lerp(610, 660, ease_out(pr(t, 0, T))), CY + 4, lerp(1.06, 1.24, pr(t, 0, T)), pf=P.lalki)
    K.mebel(st, t, "biurko_tor", "biurko_lab", 660, h=180)
    kursor = "_" if int(t * 5) % 2 == 0 else ""
    _, by, p_b = K.na_blacie(st, t, "mon_kur", "monitor_crt", "biurko_tor", 685, h=156, tekst=f"GPU?{kursor}", blur=0)
    szk = K.lalka(st, t, "hinton", "hinton", 510, h=320, flip=1, lean=4 * ease_out(pr(t, 0.2, T)),
                  przod=lerp(24, 68, ease_out(pr(t, max(0.6, T - 0.8), T - 0.1))) + math.sin(t * 16) * 12, tyl=-8)
    mrug(st, szk, t, 1.1)
    st.put(J.glow(), 685, by - 75, p_b + 0.004, w=240, mode="add",
           alpha=0.18 + 0.08 * math.sin(t * 10), shadow=None, tint=(0.45, 1.0, 0.55), z=0.12)
    swiatlo(st, w, t)


def s_hak_email(st, w, t, T):
    """Ciąg 'kurtyna' · zbliżenie na CRT i kopertę FREE GPU? · ENTER · koperta wystrzeliwuje w prawo."""
    sc_toronto09(st, t)
    kam(st, t, 2, lerp(605, 705, ease_out(pr(t, 0, T))), CY - 12, lerp(1.22, 1.56, ease_out(pr(t, 0, T))), pf=P.lalki)
    K.mebel(st, t, "biurko_tor", "biurko_lab", 660, h=180)
    t_send = sl("hak_email", "asked")
    txt_prog = "FREE?" if t < 0.75 else ("1 GPU?" if t < t_send else "SENT!")
    _, by, p_b = K.na_blacie(st, t, "mon_he", "monitor_crt", "biurko_tor", 685, h=162, tekst=txt_prog, blur=0)
    hit = pr(t, t_send - 0.08, t_send + 0.35)
    szk = K.lalka(st, t, "hinton", "hinton", 510, h=320, flip=1,
                  przod=28 + math.sin(t * 18) * (18 if t < t_send else 2) + hit * 42,
                  lean=5 * hit + 2 * math.sin(t * 7), tyl=-10 + math.cos(t * 16) * 14 * (1 if t < t_send else 0))
    mrug(st, szk, t, 1.8)
    zawieszka_czas(st, t, "Toronto, 2009", t0=0.0, trwanie=2.1, x=300)
    if t < t_send:
        k_pop = ease_out(pr(t, 0.0, 0.40))
        st.put(J.rek("koperta_gpu", tekst="FREE GPU?"), 685, lerp(by - 20, by - 122, k_pop), p_b + 0.005, h=106,
               rot=-5, blur=0, shadow=(3, 5, 7, 0.35), z=0.35)
    else:
        k = ease(pr(t, t_send, min(T - 0.2, t_send + 1.1)))
        ex = lerp(700, 1460, k)
        ey = by - 115 - math.sin(k * math.pi) * 90
        for tr in range(1, 4):
            kt = max(0.0, k - tr * 0.07)
            st.put(J.Z0.prop("kulka"), lerp(700, 1460, kt), by - 115 - math.sin(kt * math.pi) * 90,
                   p_b, h=max(4.0, 14 - tr * 3), alpha=0.55 * (1 - k), tint=(0.95, 0.96, 0.90), shadow=None)
        st.put(J.rek("koperta_gpu", tekst="FREE GPU?"), ex, ey, p_b + 0.005, h=114, rot=-15 * k,
               blur=0, shadow=(4, 6, 8, 0.4), z=0.4)
    swiatlo(st, w, t)


def s_hak_dym(st, w, t, T):
    """Dymiące laboratorium Santa Clara 2009 · wyraźny baner kryzysu 2009 (-80%) · punch-in zoom na stempel DENIED."""
    sc_biuro08(st, t, czerwien=0.65)
    t_no = sl("hak_dym", "no")
    drg = 14.0 * max(0.0, 1.0 - abs(t - t_no) * 4.0) if t >= t_no else 0.0
    k_zoom = ease_out(pr(t, t_no, min(T, t_no + 0.50))) if t >= t_no else 0.0
    sc_cam = lerp(1.06, 1.34, ease_out(pr(t, 0.0, max(0.8, t_no * 0.85)))) + 0.16 * k_zoom
    kam(st, t, 3, lerp(CX, 650, k_zoom), lerp(CY + 6, CY - 16, k_zoom), sc_cam, pf=P.lalki, drg=drg)
    K.mebel(st, t, "biuro_hq", "biurko_lab", 660, h=180)
    for idx_l, lx in enumerate((500, 660, 820)):
        _, by, p_b = K.na_blacie(st, t, f"lap_hd_{idx_l}", "laptop_dym", "biuro_hq", lx, h=106)
        plomien(st, t, lx, by - 46, p=p_b + 0.003, h=54, seed=int(lx))
        dym(st, t, lx, by - 92, p=p_b + 0.002, skala=1.05, seed=int(lx))
    tabliczka_akcent(st, "2009 CRISIS · -80%", CX, lerp(-50, 175, back(pr(t, 0.0, 0.48), 1.25)), styl="czerwony", h=64, z=0.42)
    szk = K.lalka(st, t, "inzynier", "inzynier1", 435, h=312, flip=1, przod=32 + math.sin(t * 7) * 14, tyl=-12)
    mrug(st, szk, t, 1.4)
    if t < t_no:
        k = ease_out(pr(t, 0.0, min(t_no, 1.15)))
        st.put(J.rek("koperta_gpu", tekst="FREE GPU?"), lerp(-140, 660, k), 360 - math.sin(k * math.pi) * 40,
               P.rekwizyty + 0.005, h=96, rot=8 * (1 - k), shadow=(4, 6, 8, 0.4), z=0.35)
    else:
        k_out = ease(pr(t, t_no + 0.25, T - 0.15))
        st.put(J.rek("koperta_gpu", tekst="NO!"), lerp(660, -180, k_out), 360 - math.sin(k_out * math.pi) * 110,
               P.rekwizyty + 0.005, h=96, rot=-380 * k_out, shadow=(4, 6, 8, 0.4), z=0.35)
        k_st = back(pr(t, t_no, t_no + 0.28), 1.4)
        st.put(J.rek("pieczatka", tekst="DENIED"), 660, lerp(-120, 330, k_st), P.rekwizyty + 0.02, h=136, rot=-8,
               shadow=(5, 7, 9, 0.45), z=0.5)
        iskry(st, t, t_no + 0.15, 660, 350, seed=9, col=(1.0, 0.55, 0.4))
    swiatlo(st, w, t)


def s_hak_sypialnia(st, w, t, T):
    """Sypialnia w Toronto 2012 · dynamiczny najazd na świecące GTX 580 i wirujący licznik kWh."""
    top = pr(t, 0.2, T)
    sc_sypialnia12(st, t, topnieje=top)
    kam(st, t, 4, lerp(610, 735, ease_out(pr(t, 0, T))), CY + 4, lerp(1.08, 1.38, pr(t, 0, T)), pf=P.lalki, drg=2.4 * top)
    K.mebel(st, t, "biurko_syp", "stolik_sypialnia", 735, h=180)
    szk = K.lalka(st, t, "alex", "alex", lerp(360, 470, ease_out(pr(t, 0.0, 0.5))), h=314, flip=1,
                  przod=36 + math.sin(t * 11) * 14, tyl=12)
    mrug(st, szk, t, 2.0)
    px_pc = 740 + math.sin(t * 36) * 2.5 * top
    _, by, p_b = K.na_blacie(st, t, "pc_syp", "obudowa_pc", "biurko_syp", px_pc, h=205, shadow=(5, 7, 9, 0.42))
    for wy in (by - 135, by - 72):
        st.put(J.rek("wiatrak_gpu"), px_pc - 24, wy, p_b + 0.004, h=50, anchor=(0.5, 0.5),
               rot=t * (540 + 420 * top), shadow=None, z=0.12)
    for idx, off_y in enumerate((-120, -56)):
        st.put(J.rek("karta_zielona", tekst="GTX 580"), px_pc + 150, by + off_y, p_b + 0.003,
               h=64, anchor=(0.5, 0.5), rot=-4 + idx * 8, blur=0, shadow=(3, 4, 6, 0.35), z=0.14)
    st.put(J.glow(), px_pc, by - 105, p_b + 0.006, w=340, anchor=(0.5, 0.5), mode="add",
           alpha=0.22 + 0.20 * top, shadow=None, tint=(0.45, 1.0, 0.55), z=0.16)
    dym(st, t, px_pc, by - 195, p=p_b + 0.002, skala=1.05, seed=19)
    for dr in range(5):
        fy = (t * 0.65 + dr * 0.21) % 1.0
        st.put(J.rek("lza_pap"), 260 + dr * 48, lerp(210, 415, fy), P.gory + 0.015, h=14, alpha=0.82 * top, shadow=None)
    st.put(J.rek("licznik_prad"), 990, 265, P.rekwizyty, h=142, anchor=(0.5, 0.5),
           blur=0, shadow=(4, 5, 6, 0.35), z=0.25)
    st.put(J.rek("wiatrak_gpu"), 990, 248, P.rekwizyty + 0.005, h=56, anchor=(0.5, 0.5),
           rot=t * (480 + 780 * top), shadow=None, z=0.28)
    zawieszka_czas(st, t, "Toronto, 2012", t0=0.0, trwanie=2.3, x=280)
    okrzyk(st, t, "SO HOT!", 845, 195, po_kw("hak_sypialnia", -0.35), trwanie=1.2)
    swiatlo(st, w, t)


def s_hak_wykres(st, w, t, T):
    """Detal ImageNet 2012 · słupek ALEXNET przebija sufit i rozwala drewnianą ramę tablicy na kawałki."""
    sc_detal_wykres(st, t)
    t_sh = sl("hak_wykres", "shattered")
    drg = 14.0 * max(0.0, 1.0 - abs(t - t_sh) * 3.2) if t >= t_sh else 0.0
    kam(st, t, 5, CX, CY, lerp(1.04, 1.18, pr(t, 0, T)), pf=P.rekwizyty, drg=drg)
    if t < t_sh + 0.15:
        st.line([(250, 165), (1050, 165)], P.rekwizyty, width=10, color=J.DREWN_CIEM, z=0.08)
    else:
        dt = t - (t_sh + 0.15)
        for sp in range(8):
            ang = -45 + sp * 14
            st.put(J.rek("karton"), 860 + math.cos(math.radians(ang)) * 320 * dt,
                   165 + math.sin(math.radians(ang)) * 180 * dt + 260 * dt * dt,
                   P.rekwizyty + 0.01, h=28, rot=dt * 380 * (1 if sp % 2 else -1), shadow=(2, 3, 4, 0.3), z=0.32)
    for x, h0, lab in [(360, 155, "OLD AI"), (540, 175, "CPU LAB"), (720, 165, "GIANT")]:
        hh = lerp(24, h0, ease_out(pr(t, 0.0, 0.55)))
        st.put(slupek_pap(115, hh, (74, 108, 148), lab), x, 585, P.rekwizyty - 0.01, h=hh, anchor=(0.5, 1.0),
               shadow=(4, 6, 8, 0.35), z=0.1)
    k_g = back(pr(t, max(0.0, t_sh - 0.35), t_sh + 0.55), 1.45)
    hg = max(56.0, lerp(65, 470, k_g))
    st.put(slupek_pap(156, hg, J.NEON_ZIEL, "ALEXNET", "2012"), 930, 585, P.rekwizyty + 0.01, h=hg, anchor=(0.5, 1.0),
           shadow=(5, 7, 9, 0.4), z=0.25)
    iskry(st, t, t_sh + 0.10, 930, 145, seed=21, col=(0.5, 1.0, 0.55))
    zawieszka_czas(st, t, "ImageNet 2012", t0=0.0, trwanie=2.6, x=300)
    swiatlo(st, w, t)


def s_hak_pytanie(st, w, t, T):
    """Zbliżenie na Jensena · wykres odbity przed nim · upuszcza flamaster · czerwona pieczątka NO? + HOW?!"""
    sc_hala12(st, t, napis_tab="IMAGENET 2012", skresl="IMAGENET 2012", postep=0.0)
    kam(st, t, 6, CX, CY + 12, lerp(1.36, 1.60, pr(t, 0, T)), pf=P.lalki)
    t_ref = sl("hak_pytanie", "refused")
    jest_o = t >= t_ref
    szk = K.lalka(st, t, "jensen", "jensen_o" if jest_o else "jensen",
                  lerp(560, 595, ease_out(pr(t, 0.0, 0.45))), h=330, flip=1,
                  lean=-8 * pr(t, t_ref, t_ref + 0.30),
                  przod=lerp(58, -18, ease(pr(t, max(0.2, t_ref - 0.1), t_ref + 0.45))), tyl=-10)
    mrug(st, szk, t, 1.4)
    if t < t_ref + 0.1:
        K.rzecz_w_dloni(st, t, "flamaster", "flamaster", szk, h=32, rot=-18)
    else:
        kd = ease(pr(t, t_ref + 0.1, min(T, t_ref + 0.55)))
        st.put(J.rek("flamaster"), 665, lerp(455, STOPY - 24, kd), P.rekwizyty, h=32,
               rot=lerp(-18, 84, kd), shadow=(3, 4, 5, 0.35), z=0.2)
    k_no = back(pr(t, 0.0, 0.48), 1.3)
    st.put(J.rek("pieczatka", tekst="NO?"), 835, lerp(-90, 265, k_no), P.rekwizyty + 0.01, h=102,
           rot=8 * math.sin(t * 4.2), shadow=(4, 6, 8, 0.4), z=0.35)
    okrzyk(st, t, "HOW?!", 430, 215, sl("hak_pytanie", "ready"), trwanie=1.4, styl="zielony")
    swiatlo(st, w, t)


def s_hak_most(st, w, t, T):
    """Pomost 1993 · zewnętrzny neon nocnego baru Denny's z palmami i autami · najazd w ciepłe okno."""
    sc_dennys_zewn(st, t)
    kam(st, t, 7, lerp(615, 760, ease_out(pr(t, 0, T))), lerp(CY + 6, CY - 8, pr(t, 0, T)),
        lerp(1.02, 1.32, ease(pr(t, 0, T))), pf=P.miasto)
    zawieszka_czas(st, t, "East San Jose, 1993", t0=0.0, trwanie=2.8, x=290)
    swiatlo(st, w, t)


# ─── AKT I: THREE STRANGERS AND A BROKEN SHAPE (1993–1997) ───

def s_dennys_trojka(st, w, t, T):
    """Ciąg 'hak_most': dynamiczny zoom-in na dzbanek kawy, serwetkę i żywo gestykulującą trójkę założycieli."""
    sc_dennys93(st, t, dzien=False)
    kz = ease_out(pr(t, 0.0, T))
    kam(st, t, 8, lerp(CX, 650, kz), lerp(CY + 8, CY + 24, kz), lerp(1.10, 1.54, kz), pf=P.lalki)
    K.mebel(st, t, "stolik_den", "blat_diner", 640, h=176)
    _, by, p_b = K.na_blacie(st, t, "serwetka_den", "serwetka", "stolik_den", 585, h=86, tekst="3D CHIP", blur=0)
    K.na_blacie(st, t, "dzbanek_den", "dzbanek", "stolik_den", 735, h=104)
    para(st, t, 735, by - 98, p_b + 0.002, n=5, wys=85, szer=16, seed=32)
    s1 = K.lalka(st, t, "jensen_mlody", "jensen_mlody", 455, h=314, flip=1,
                 lean=6 * math.sin(t * 4.0), przod=38 + math.sin(t * 9) * 18, tyl=-6 + math.cos(t * 6) * 10)
    s2 = K.lalka(st, t, "malachowsky", "malachowsky", 825, h=314, flip=-1,
                 lean=-5 * math.cos(t * 3.5), przod=34 + math.cos(t * 8) * 18, tyl=-6 + math.sin(t * 6) * 10)
    K.lalka(st, t, "priem", "priem", 955, h=310, flip=-1,
            lean=-4 * math.sin(t * 3.2), przod=26 + math.sin(t * 7.5) * 14, tyl=-8)
    mrug(st, s1, t, 1.1)
    mrug(st, s2, t, 2.3)
    podpis(st, t, "Jensen Huang", 440, 170, t0=sl("dennys_trojka", "Jensen"), trwanie=1.9)
    podpis(st, t, "Malachowsky & Priem", 885, 170, t0=sl("dennys_trojka", "Chris"), trwanie=1.9)
    okrzyk(st, t, "$40,000", 640, 250, sl("dennys_trojka", "40,000"), trwanie=1.5, styl="zielony")
    swiatlo(st, w, t)


def s_dennys_nazwa(st, w, t, T):
    """Detal serwetki · dłoń z długopisem skreśla NVISION i pisze NVIDIA · kropla kawy barwi szmaragdem."""
    sc_detal_nv1(st, t)
    kam(st, t, 9, CX, CY, lerp(1.12, 1.40, pr(t, 0, T)), pf=P.rekwizyty)
    t_inv = sl("dennys_nazwa", "invidia")
    txt = "NVISION" if t < t_inv - 0.35 else ("INVIDIA" if t < t_inv + 0.45 else "NVIDIA")
    sx_n = lerp(180, CX, ease_out(pr(t, 0.0, 0.45)))
    st.put(J.rek("serwetka", tekst=txt), sx_n, CY + 20, P.rekwizyty, h=336, rot=-4 + math.sin(t * 2) * 1.5,
           shadow=(6, 8, 12, 0.45), z=0.15)
    hx = lerp(sx_n - 110, sx_n + 140, ease_out(pr(t, 0.15, max(0.9, t_inv + 0.3))))
    hy = CY - 15 + math.sin(t * 14) * 16 * (1.0 if t < t_inv + 0.4 else 0.0)
    st.put(J.rek("dlon_dlugopis"), hx + 48, hy, P.rekwizyty + 0.02, h=145, rot=-12,
           shadow=(4, 6, 8, 0.38), z=0.32)
    if t >= t_inv - 0.35:
        k_ln = ease_out(pr(t, t_inv - 0.35, t_inv + 0.05))
        st.line([(sx_n - 140, CY + 25), (lerp(sx_n - 140, sx_n + 140, k_ln), CY + 15)],
                P.rekwizyty + 0.015, width=7, color=J.CZERWIEN, z=0.22)
    if t >= t_inv + 0.15:
        k_drop = ease(pr(t, t_inv + 0.15, t_inv + 0.55))
        if k_drop < 1.0:
            st.put(J.Z0.prop("kulka"), CX + 35, lerp(-40, CY + 20, k_drop), P.rekwizyty + 0.02, h=22,
                   tint=(0.45, 0.28, 0.14), shadow=None, z=0.35)
        k_bl = pr(t, t_inv + 0.45, t_inv + 0.9)
        st.put(J.glow(J.NEON_ZIEL, 380), CX, CY + 20, P.rekwizyty + 0.01, h=max(24.0, 340 * k_bl),
               mode="add", alpha=0.45 * k_bl, shadow=None, z=0.25)
        iskry(st, t, t_inv + 0.5, CX, CY + 20, seed=33, col=(0.55, 1.0, 0.55))
    swiatlo(st, w, t)


def s_dennys_wyjscie(st, w, t, T):
    """Loża Denny's · szybka ucieczka trójki w prawo · punch-in zoom na zszokowaną kelnerkę z miną 'O' i CHECK?!"""
    sc_dennys93(st, t, dzien=False)
    kz = ease_out(pr(t, min(1.5, T * 0.42), T - 0.1))
    kam(st, t, 10, lerp(620, 410, kz), lerp(CY + 6, CY - 8, kz), lerp(1.06, 1.46, kz), pf=P.lalki)
    K.mebel(st, t, "stolik_den", "blat_diner", 540, h=176)
    K.na_blacie(st, t, "dzbanek_wyj", "dzbanek", "stolik_den", 555 + math.sin(t * 26) * 4, h=102)
    mv = ease_out(pr(t, 0.0, min(2.1, T * 0.55)))
    K.lalka(st, t, "jensen_mlody", "jensen_mlody", lerp(480, 1400, mv), h=312, flip=1, hop=abs(math.sin(t * 14)) * 16, przod=42, tyl=-22)
    K.lalka(st, t, "malachowsky", "malachowsky", lerp(620, 1480, mv), h=312, flip=1, hop=abs(math.sin(t * 14 + 1)) * 16, przod=38, tyl=-18)
    K.lalka(st, t, "priem", "priem", lerp(740, 1540, mv), h=310, flip=1, hop=abs(math.sin(t * 14 + 2)) * 16, przod=34, tyl=-16)
    K.lalka(st, t, "kelnerka", "kelnerka_o" if t > 1.0 else "kelnerka", lerp(210, 295, ease_out(pr(t, 0.0, 0.45))), h=304, flip=1,
            lean=-6 * kz, przod=60 * pr(t, 0.2, 1.3), tyl=22 * pr(t, 0.2, 1.3))
    okrzyk(st, t, "CHECK?!", 315, 220, po_kw("dennys_wyjscie", -0.35), trwanie=1.3)
    swiatlo(st, w, t)


def s_valentine_tel(st, w, t, T):
    """Gabinet Sequoia 1993 · drgający telefon z kablem na biurku · Don Valentine podnosi słuchawkę → GIVE HIM MONEY!"""
    sc_sequoia93(st, t)
    kam(st, t, 11, lerp(CX + 30, 665, pr(t, 0, T)), CY + 10, lerp(1.18, 1.46, pr(t, 0, T)), pf=P.lalki)
    K.mebel(st, t, "biurko_seq", "biurko_mahon", 740, h=184)
    drg_tel = math.sin(t * 42) * 3.5 * (1.0 if t < 0.7 else 0.25)
    _, by, p_b = K.na_blacie(st, t, "tel_baza", "telefon_baza", "biurko_seq", 595 + drg_tel, h=94)
    vx = lerp(1000, 770, ease_out(pr(t, 0.0, 0.45)))
    szk = K.lalka(st, t, "valentine", "valentine", vx, h=322, flip=-1,
                  przod=64 * ease_out(pr(t, 0.0, 0.55)), tyl=-6)
    mrug(st, szk, t, 1.9)
    hx, hy = K.rzecz_w_dloni(st, t, "sluchawka", "sluchawka", szk, h=52, rot=20)
    st.line([(595, by - 36), (585, by - 8), (hx, hy)], p_b + 0.004, width=3.0, color=(42, 36, 32), z=0.18)
    podpis(st, t, "Don Valentine · Sequoia", 780, 165, t0=sl("valentine_tel", "Don"), trwanie=2.0)
    okrzyk(st, t, "GIVE HIM MONEY!", 480, 235, sl("valentine_tel", "called"), trwanie=1.6, styl="zielony")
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
    """Zbliżenie (Z) Sequoia · czek $2 MILLION · Valentine dźga palcem DON'T LOSE IT! · spocony Jensen cofa się w minie O."""
    sc_sequoia93(st, t)
    kam(st, t, 13, 610, CY + 10, lerp(1.40, 1.62, pr(t, 0, T)), pf=P.lalki)
    K.mebel(st, t, "biurko_seq", "biurko_mahon", 740, h=184)
    t_w = sl("valentine_grozba", "warned")
    kw = pr(t, t_w, t_w + 0.35)
    K.lalka(st, t, "jensen_mlody", "jensen_mlody_o" if t >= t_w else "jensen_mlody", 450, h=312, flip=1,
            lean=-14 * kw, przod=14 - 10 * kw, tyl=-10)
    if t >= t_w:
        pot_k = pr(t, t_w, min(T, t_w + 1.2))
        st.put(J.rek("lza_pap"), 470, lerp(310, 395, pot_k), P.rekwizyty + 0.02, h=16, alpha=1.0 - 0.5 * pot_k, shadow=None)
    szk_v = K.lalka(st, t, "valentine", "valentine", 770, h=322, flip=-1,
                    przod=84 * ease_out(pr(t, t_w - 0.1, t_w + 0.3)) + 16, lean=-6 * kw, tyl=-6)
    mrug(st, szk_v, t, 1.2)
    cx = lerp(920, 560, ease_out(pr(t, 0.0, 0.6)))
    K.na_blacie(st, t, "czek_val", "czek", "biurko_seq", cx, h=96, tekst="$2 MILLION", blur=0, z=0.15)
    okrzyk(st, t, "DON'T LOSE IT!", 640, 205, t_w, trwanie=1.8)
    swiatlo(st, w, t)


def s_nv1_porty(st, w, t, T):
    """Detal karty NV1 na zielonej macie · dwa prawdziwe pady Sega Saturn z kablami wpinają się z iskrą w porty."""
    sc_detal_nv1(st, t)
    kam(st, t, 14, lerp(610, 680, pr(t, 0, T)), CY, lerp(1.08, 1.24, pr(t, 0, T)), pf=P.rekwizyty)
    st.put(J.rek("karta_nv1"), lerp(140, 595, ease_out(pr(t, 0.0, 0.45))), CY + 25, P.rekwizyty, h=305,
           rot=-2 + math.sin(t * 2) * 1.2, shadow=(6, 8, 12, 0.45), z=0.15)
    t_p = sl("nv1_porty", "Sega")
    k_in = ease_out(pr(t, t_p - 0.25, t_p + 0.65))
    for idx, dy in enumerate((-76, 82)):
        px = lerp(1260, 935, k_in)
        py = CY + 25 + dy
        st.line([(px + 45, py), (1340, py + 32)], P.rekwizyty, width=9, color=(38, 40, 48), z=0.18)
        st.put(J.rek("pad_saturn"), px, py, P.rekwizyty + 0.01, h=132, anchor=(0.5, 0.5),
               shadow=(4, 6, 8, 0.4), z=0.24)
        iskry(st, t, t_p + 0.5 + idx * 0.2, 815, py, seed=41 + idx, col=(0.55, 1.0, 0.55))
    zawieszka_czas(st, t, "1995 · NV1", t0=0.0, trwanie=2.6, x=270)
    swiatlo(st, w, t)


def s_nv1_kwadraty(st, w, t, T):
    """9 kwadratów QUAD układa się w gładką świecącą kulę KULA_QUADS · na końcu pełznie cień trójkąta z góry."""
    sc_detal_nv1(st, t)
    kam(st, t, 15, lerp(620, 660, pr(t, 0, T)), CY + 6, 1.06, pf=P.lalki)
    K.lalka(st, t, "priem", "priem", 270, h=312, flip=1, przod=34 + math.sin(t * 6) * 12, tyl=-6)
    K.lalka(st, t, "malachowsky", "malachowsky", 1010, h=312, flip=-1, przod=30 + math.cos(t * 5.5) * 12, tyl=-6)
    k_morph = ease(pr(t, 1.4, min(T - 0.8, 2.5)))
    for idx in range(9):
        r, c = divmod(idx, 3)
        k_q = back(pr(t, idx * 0.08, idx * 0.08 + 0.38), 1.3)
        qx = lerp(530 + c * 110, CX, k_morph)
        qy = lerp(lerp(-80, 240 + r * 110, k_q), CY - 15, k_morph)
        if k_morph < 0.92:
            st.put(J.rek("kwadrat_qtm"), qx, qy, P.rekwizyty, h=max(20.0, 92 * (1 - 0.5 * k_morph)),
                   rot=math.sin(t * 3 + idx) * 4, shadow=(4, 5, 7, 0.38), z=0.15)
    if k_morph > 0.25:
        ks = back(pr(t, 1.6, 2.7), 1.2)
        st.put(J.rek("kula_quads"), CX, CY - 15, P.rekwizyty + 0.01, h=max(30.0, 235 * ks),
               rot=math.sin(t * 2) * 3, shadow=(5, 8, 12, 0.45), z=0.22)
    if t > T - 0.9:
        kc = ease(pr(t, T - 0.9, T))
        st.put(J.rek("trojkat_dx", tekst="DIRECTX"), CX, lerp(-120, 75, kc), P.rekwizyty + 0.02, h=220,
               alpha=0.65 * kc, shadow=None, z=0.35)
    swiatlo(st, w, t)


def s_nv1_mlot(st, w, t, T):
    """Ciąg 'nv1_kwadraty': stalowy trójkąt DIRECTX spada z góry i rozgniata kwadraty · gwiazdki nad głowami."""
    sc_detal_nv1(st, t)
    t_hit = sl("nv1_mlot", "triangles")
    drg = 18.0 * max(0.0, 1.0 - abs(t - t_hit) * 3.0) if t >= t_hit else 0.0
    kam(st, t, 16, CX, CY + 6, lerp(1.06, 1.38, ease_out(pr(t, 0, T))), pf=P.rekwizyty, drg=drg)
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
            k_in = ease_out(pr(t, 0.0, 0.44))
            xx0 = lerp(CX + (-680 if c < 1 else 680 if c > 1 else 0), qx0, k_in)
            yy0 = lerp(-120 if c == 1 else qy0, qy0, k_in)
            st.put(J.rek("kwadrat_qtm"), xx0, yy0, P.rekwizyty - 0.01, h=90,
                   rot=lerp(18 * (c - 1), 0, k_in), shadow=(4, 5, 7, 0.35), z=0.1)
        else:
            dt = min(t - t_hit, 0.72)
            dx = (c - 1) * 260 + (idx % 2 * 2 - 1) * 70
            st.put(J.rek("kwadrat_qtm"), qx0 + dx * dt * 1.35, qy0 + 180 * dt * dt + (r - 1) * 90 * dt,
                   P.rekwizyty - 0.01, h=76, rot=dt * 360 * (1 if idx % 2 else -1), shadow=(3, 4, 6, 0.3), z=0.1)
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
    """SCENA POWAŻNA (0 gagów) · 3 puste krzesła zostają za biurkami · pracownicy wynoszą kartony w ciszy przez drzwi."""
    dk = ease_out(pr(t, 0.0, 0.55))
    sc_biuro96(st, t, drzwi_k=dk)
    kam(st, t, 18, CX, CY + 6, lerp(1.06, 1.0, pr(t, 0, T)), pf=P.lalki)
    for kx in (460, 640, 820):
        st.put(J.rek("krzeslo_puste"), kx, STOPY - 2, P.wzgorza + 0.004, h=148, anchor=(0.5, 1.0),
               shadow=(3, 5, 6, 0.35), z=0.05)
    K.lalka(st, t, "jensen_mlody", "jensen_mlody", 240, h=314, flip=1, lean=5 * pr(t, 0.4, T), przod=6, tyl=-6)
    zegar_na_nitce(st, t, x=1040, y=140, napis="30 DAYS")
    mv = ease_out(pr(t, 0.0, T))
    for idx, (key, x0) in enumerate([("inzynier1", 460), ("inzynier2", 640), ("malachowsky", 820)]):
        xx = lerp(x0, x0 + 540, mv)
        szk = K.lalka(st, t, f"out_{idx}", key, xx, h=310, flip=1, hop=abs(math.sin(t * 7.2 + idx)) * 7,
                      przod=38, tyl=28)
        K.rzecz_w_dloni(st, t, f"karton_{idx}", "karton", szk, h=74)
    swiatlo(st, w, t, dim=lerp(0.92, 0.78, pr(t, 0.5, T)), extra=(0.90, 0.92, 0.98))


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
    K.na_blacie(st, t, "dok_tok", "dokument", "stol_tok", kx, h=124, tekst="NV2",
                rot=lerp(-18, -4, ease_out(pr(t, 0.0, 0.48))), blur=0, z=0.15)
    swiatlo(st, w, t, dim=0.90)


def s_tokio_ratunek(st, w, t, T):
    """Ciąg 'tokio_spowiedz' · Irimajiri rzuca ciężki czek $5 MILLION na ręce Jensena, Jensen drży pod ciężarem i upada na ziemię."""
    sc_tokio96(st, t, swit=True)
    drg = 11.0 * max(0.0, 1.0 - abs(t - 6.35) * 3.8) if t >= 6.1 else (3.5 * max(0.0, 1.0 - abs(t - 1.55) * 5.0) if t >= 1.45 else 0.0)
    kam(st, t, 21, CX, CY + 10, lerp(1.14, 1.40, pr(t, 0, T)), pf=P.lalki, drg=drg)
    K.mebel(st, t, "stol_tok", "stol_shoji", 640, h=124)
    k_throw = ease_out(pr(t, 0.15, 0.65))
    k_fly = pr(t, 0.55, 1.55)
    k_tr = pr(t, 1.55, 5.30)
    k_fall = ease(pr(t, 5.30, 6.35))
    jitter = math.sin(t * 34) * lerp(4.0, 11.0, k_tr) if 1.55 <= t < 5.35 else 0.0
    jx = lerp(420, 495, k_fall) + jitter
    j_lean = -16.0 * k_tr - 56.0 * k_fall + (math.sin(t * 28) * 3.5 * k_tr if t < 5.35 else 0.0)
    j_sink = 0.08 * k_tr * (1.0 - k_fall)
    j_lift = 105.0 * k_fall
    j_przod = lerp(24, 68, ease_out(pr(t, 0.4, 1.4))) + 14 * k_fall + (math.sin(t * 32) * 8 * k_tr if t < 5.35 else 0.0)
    j_tyl = lerp(-6, 56, ease_out(pr(t, 0.5, 1.45))) + 12 * k_fall
    szk_j = K.lalka(st, t, "jensen_mlody", "jensen_mlody_o" if t >= 2.0 else "jensen_mlody", jx, h=314, flip=1,
                    lean=j_lean, sink=j_sink, lift=j_lift, przod=j_przod, tyl=j_tyl)
    i_przod = lerp(20, 82, math.sin(k_throw * math.pi * 0.7)) if t < 0.7 else 24
    szk_i = K.lalka(st, t, "irimajiri", "irimajiri", 845, h=316, flip=-1,
                    lean=-14 * math.sin(pr(t, 0.0, 0.9) * math.pi), przod=i_przod, tyl=-6)
    mrug(st, szk_j, t, 1.7)
    mrug(st, szk_i, t, 3.1)
    if t < 0.55:
        K.rzecz_w_dloni(st, t, "czek_tok", "czek", szk_i, h=86, tekst="$5 MILLION", napis=True)
    elif t < 1.55:
        hx_end, hy_end = szk_j["przod"]["dlon"]
        cx_f = lerp(720, hx_end, k_fly)
        cy_f = lerp(490, hy_end, k_fly) - math.sin(k_fly * math.pi) * 95
        st.put(J.rek("czek", tekst="$5 MILLION"), cx_f, cy_f, P.rekwizyty + 0.01, h=94, anchor=(0.5, 0.5),
               rot=lerp(14, -18, k_fly), blur=0, shadow=(4, 6, 8, 0.4), z=0.28)
    else:
        K.rzecz_w_dloni(st, t, "czek_j", "czek", szk_j, h=96, tekst="$5 MILLION", rot=-16 * k_tr - 52 * k_fall)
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
    """Ciąg 'ikos_sejf': inżynier z rolkami schematów biegnie przy IKOS · szybkie diody · kartki kalendarza 1→9 spadają."""
    sc_biuro96(st, t)
    kam(st, t, 23, lerp(615, 665, pr(t, 0, T)), CY + 6, 1.08, pf=P.lalki)
    st.put(J.rek("szafa_ikos"), 865, STOPY, P.rekwizyty - 0.01, h=335, anchor=(0.5, 1.0), shadow=(6, 8, 10, 0.42), z=0.1)
    # przyspieszające diody szafy IKOS + kartka kalendarza zrywająca się 1..9
    freq = 12.0 + 28.0 * pr(t, 0, T)
    for dy in (-220, -165, -110):
        st.put(J.glow(J.NEON_ZIEL, 120), 865, STOPY + dy, P.rekwizyty, h=95, mode="add",
               alpha=0.25 + 0.35 * max(0.0, math.sin(t * freq + dy)), shadow=None, z=0.15)
    x1 = 435 + math.sin(t * 4.4) * 155
    f1 = 1 if math.cos(t * 4.4) >= 0 else -1
    szk_i = K.lalka(st, t, "inz1", "inzynier1", x1, h=310, flip=f1, hop=abs(math.sin(t * 14)) * 12, przod=42, tyl=-16)
    K.rzecz_w_dloni(st, t, "rulon_ik", "dokument", szk_i, h=52, tekst="SPEC", napis=True)
    K.lalka(st, t, "jensen_mlody", "jensen_mlody", 270, h=314, flip=1, przod=46 + math.sin(t * 10) * 18, tyl=-8)
    mies = min(9, 1 + int(pr(t, 0.0, T - 0.5) * 9))
    st.put(J.rek("kalendarz_kartka", tekst=f"M{mies}"), 560, 252, P.miasto + 0.02, h=110,
           rot=math.sin(t * 9) * 3, blur=0, shadow=(4, 6, 8, 0.35), z=0.25)
    for kart in range(3):
        fk = (t * 0.8 + kart * 0.33) % 1.0
        st.put(J.rek("kalendarz_kartka", tekst=f"M{max(1, mies - kart)}"),
               560 - kart * 35 + math.sin(fk * 8) * 35, lerp(262, STOPY - 20, fk),
               P.rekwizyty + 0.01, h=54, rot=fk * 160, alpha=1.0 - fk * 0.7, shadow=None, z=0.2)
    tabliczka_akcent(st, f"MONTH {mies} / 9", 560, 158, styl="zielony", h=46)
    swiatlo(st, w, t)


def s_riva_premiera(st, w, t, T):
    """Detal 1997 · taśma produkcyjna z kręcącymi się rolkami wyrzuca stosy pudełek RIVA 128 · 1,000,000 SOLD."""
    sc_detal_nv1(st, t)
    kam(st, t, 24, CX, CY, lerp(1.04, 1.18, pr(t, 0, T)), pf=P.rekwizyty)
    st.put(J.rek("tasma_fabryka"), CX + 130, CY + 135, P.rekwizyty - 0.01, w=680, anchor=(0.5, 0.5),
           shadow=(6, 8, 12, 0.45), z=0.05)
    k_r = back(pr(t, 0.0, 0.65), 1.3)
    st.put(J.rek("karta_zielona", tekst="RIVA 128"), lerp(-200, 320, k_r), CY + 45, P.rekwizyty + 0.02, h=195,
           rot=-3, shadow=(5, 7, 10, 0.42), z=0.25)
    t_m = sl("riva_premiera", "million")
    for idx in range(6):
        kf = clamp((t - idx * 0.35) / 1.1)
        px = lerp(520, 810 + (idx % 2) * 140, ease_out(kf))
        py = CY + 65 - (idx // 2) * 110 if kf > 0.6 else CY + 70
        st.put(J.rek("pudelko", tekst="RIVA 128"), px, py, P.rekwizyty + 0.01, h=135, rot=(idx - 2) * 2.5,
               shadow=(4, 6, 8, 0.38), z=0.14 + idx * 0.01)
    if t >= t_m - 0.2:
        tabliczka_akcent(st, "1,000,000 SOLD", 880, 180, styl="zloto", h=62, z=0.35)
        iskry(st, t, t_m + 0.05, 880, 220, seed=49, col=(0.55, 1.0, 0.55))
    zawieszka_czas(st, t, "August 1997 · RIVA 128", t0=0.0, trwanie=2.8, x=320)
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
    """Osobny parkiet Nasdaq 22.01.1999 · złoty dzwon i młotek biją na NVDA $12 · prospekt SEC S-1 $92.7M."""
    sc_nasdaq_parkiet(st, t)
    drg = 6.0 * max(0.0, math.sin(t * 28)) * (1.0 if t < 1.8 else 0.0)
    kam(st, t, 27, CX, CY + 6, lerp(1.04, 1.14, pr(t, 0, T)), pf=P.lalki, drg=drg)
    for idx, px in enumerate((195, 290, 990, 1085)):
        yy = (110 + (t * 95 + idx * 140) % 440)
        st.put(J.rek("dokument", tekst="NVDA"), px + math.sin(t * 2.2 + idx) * 18, yy,
               P.rekwizyty - 0.01, h=42, rot=-18 + math.sin(t * 3 + idx) * 24, shadow=(2, 3, 4, 0.25), z=0.04)
    st.put(J.rek("dzwon_nasdaq"), CX, 240, P.rekwizyty + 0.01, h=145, rot=math.sin(t * 14) * 7,
           shadow=(4, 6, 9, 0.4), z=0.2)
    st.put(J.rek("mlotek_ipo"), CX + 115, 225, P.rekwizyty + 0.02, h=75,
           rot=-22 + abs(math.sin(t * 6.5)) * 38, shadow=(3, 4, 6, 0.35), z=0.25)
    K.lalka(st, t, "jensen_mlody", "jensen_mlody", 435, h=314, flip=1, przod=74 + math.sin(t * 10) * 14, tyl=50)
    K.lalka(st, t, "malachowsky", "malachowsky", 845, h=314, flip=-1, przod=68 + math.cos(t * 9) * 14, tyl=45)
    st.put(J.rek("bilet_ipo", tekst="$12"), 640, lerp(-80, 425, back(pr(t, 0.1, 0.8), 1.3)), P.rekwizyty + 0.01,
           h=110, shadow=(4, 6, 8, 0.4), z=0.28)
    st.put(J.rek("dokument", tekst="$92.7M S-1"), 1020, lerp(-100, 445, back(pr(t, 1.2, 2.0), 1.2)), P.rekwizyty,
           h=142, rot=6, shadow=(4, 6, 8, 0.4), z=0.22)
    zawieszka_czas(st, t, "January 22, 1999 · Nasdaq", t0=0.0, trwanie=3.0, x=320)
    iskry(st, t, 0.6, CX, 245, seed=61, col=(1.0, 0.9, 0.45))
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
    """Detal 1999 · CPU ugina się pod ciężką wieżą wielokątów · GEFORCE 256 podnosi cały stos jedną ręką."""
    sc_detal_nv1(st, t)
    kam(st, t, 29, CX, CY, lerp(1.04, 1.18, pr(t, 0, T)), pf=P.rekwizyty)
    t_g = sl("geforce_gpu", "GPU")
    k_lift = ease_out(pr(t, t_g + 0.15, t_g + 1.05))
    cpu_sh = math.sin(t * 34) * (5.0 if k_lift < 0.3 else 1.0)
    st.put(J.rek("cpu_box", tekst="CPU"), 420 + cpu_sh, 540, P.rekwizyty, h=145, shadow=(4, 6, 8, 0.38), z=0.15)
    k_in = back(pr(t, 0.0, 0.85), 1.3)
    gx = lerp(1380, 825, k_in)
    st.put(J.rek("karta_zielona", tekst="GEFORCE"), gx, 510, P.rekwizyty + 0.01, h=168,
           shadow=(5, 7, 10, 0.42), z=0.25)
    # wieża wielokątów przelatuje znad CPU i unosi się nad GPU
    tx = lerp(420, 825, k_lift)
    ty_base = lerp(425, 295, k_lift) - math.sin(k_lift * math.pi) * 65
    for lv in range(4):
        st.put(J.rek("trojkat_dx", tekst="3D" if lv == 3 else ""), tx, ty_base - lv * 42,
               P.rekwizyty + 0.02 + lv * 0.002, h=108, shadow=(3, 5, 7, 0.35), z=0.3 + lv * 0.02)
    iskry(st, t, t_g + 0.5, 825, 310, seed=55, col=(0.55, 1.0, 0.55))
    zawieszka_czas(st, t, "1999 · First GPU", t0=0.0, trwanie=2.8, x=280)
    swiatlo(st, w, t)


def s_dfx_krol(st, w, t, T):
    """Arena 3D 1999 · dynamiczny najazd na buńczucznego Króla Voodoo i skromne stoisko NVIDII."""
    sc_nasdaq99(st, t)
    kam(st, t, 30, lerp(610, 770, ease_out(pr(t, 0, T))), CY + 6, lerp(1.06, 1.38, ease_out(pr(t, 0, T))), pf=P.lalki)
    K.mebel(st, t, "pod_dfx", "podium_targi", lerp(1120, 880, ease_out(pr(t, 0.0, 0.45))), h=205)
    by_p, _ = K.blat_y(st, t, "pod_dfx")
    sk = K.lalka(st, t, "dfx_krol", "dfx_krol", 880, h=328, y=by_p, flip=-1,
                 hop=abs(math.sin(t * 4.5)) * 8, przod=60 + math.sin(t * 6) * 24, tyl=44)
    mrug(st, sk, t, 2.0)
    # skromne zielone stoisko NVIDII po lewej wjeżdża z Jensenem
    kx_nv = lerp(120, 340, ease_out(pr(t, 0.0, 0.75)))
    st.put(J.rek("karta_zielona", tekst="NVIDIA"), kx_nv + 75, STOPY - 90, P.rekwizyty, h=84,
           shadow=(4, 5, 7, 0.35), z=0.18)
    sj = K.lalka(st, t, "jensen_mlody", "jensen_mlody", kx_nv, h=312, flip=1, przod=34 + math.sin(t * 7) * 14, tyl=-6)
    mrug(st, sj, t, 1.4)
    podpis(st, t, "3dfx · King of Voodoo", 880, 120, t0=sl("dfx_krol", "3dfx"), trwanie=2.2)
    swiatlo(st, w, t)


def s_dfx_wyscig(st, w, t, T):
    """Ciąg 'dfx_krol', PŚ · taśma 6 MONTHS zasypuje arenę · podium 3dfx trzęsie się · pudełko pęka na pół."""
    sc_nasdaq99(st, t)
    t_st = sl("dfx_wyscig", "stumbled")
    drg = 9.0 * pr(t, t_st, T)
    kam(st, t, 31, CX, CY + 6, lerp(1.22, 1.46, pr(t, 0, T)), pf=P.lalki, drg=drg * 0.45)
    K.mebel(st, t, "pod_dfx", "podium_targi", 880 + math.sin(t * 32) * drg, h=205)
    by_p, _ = K.blat_y(st, t, "pod_dfx")
    sk = K.lalka(st, t, "dfx_krol", "dfx_krol", 880 + math.sin(t * 32) * drg, h=328, y=by_p, flip=-1,
                 lean=16 * pr(t, t_st, T), przod=60, tyl=50)
    K.lalka(st, t, "jensen_mlody", "jensen_mlody", 320, h=312, flip=1, przod=50 + math.sin(t * 14) * 20, tyl=-10)
    for idx in range(5):
        kf = clamp((t - idx * 0.52) / 1.0)
        if 0 <= kf < 1:
            st.put(J.rek("pudelko", tekst="6 MONTHS"), lerp(370, 825, kf), 430 - math.sin(kf * math.pi) * 125,
                   P.rekwizyty + 0.01, h=110, rot=kf * 190, shadow=(4, 5, 7, 0.35), z=0.25)
    if t >= t_st + 0.1:
        gwiazdki(st, sk, t, k=pr(t, t_st + 0.1, t_st + 0.45))
        dt = t - (t_st + 0.1)
        for s_lr in (-1, 1):
            st.put(J.rek("pudelko_pol"), 880 + s_lr * 115 * ease_out(dt), 420 + 210 * dt * dt,
                   P.rekwizyty + 0.02, h=115, rot=s_lr * 75 * dt, shadow=(4, 5, 7, 0.35), z=0.3)
    swiatlo(st, w, t)


def s_dfx_korona(st, w, t, T):
    """Ciąg 'dfx_wyscig', Z · zbliżenie na stół: korona Voodoo spada na umowę $70 MILLION."""
    sc_nasdaq99(st, t)
    t_70 = sl("dfx_korona", "70")
    drg = 12.0 * max(0.0, 1.0 - abs(t - t_70) * 3.5) if t >= t_70 else 0.0
    kam(st, t, 32, CX, CY + 22, lerp(1.32, 1.58, pr(t, 0, T)), pf=P.lalki, drg=drg)
    K.mebel(st, t, "stol_um", "biurko_lab", 640, h=176)
    K.lalka(st, t, "jensen_mlody", "jensen_mlody", 340, h=314, flip=1, przod=38, tyl=-6)
    K.lalka(st, t, "dfx_krol", "dfx_krol", lerp(880, 1380, ease(pr(t, 0.3, T - 0.5))), h=320, flip=1, przod=20, tyl=10)
    _, by, p_b = K.na_blacie(st, t, "czek_dfx", "czek", "stol_um", 640, h=112, tekst="$70 MILLION", blur=0, z=0.15)
    k_kor = ease(pr(t, 0.0, 0.75))
    st.put(J.rek("korona"), 640, lerp(-40, by - 102, k_kor), p_b + 0.008, h=124, rot=lerp(0, 22, k_kor),
           shadow=(4, 6, 8, 0.4), z=0.3)
    st.put(J.glow(J.NEON_ZIEL, 480), 640, 380, P.rekwizyty + 0.03, h=460, mode="add", alpha=0.28 * k_kor, shadow=None, z=0.35)
    iskry(st, t, t_70 + 0.1, 640, 440, seed=65)
    zawieszka_czas(st, t, "December 2000", t0=0.0, trwanie=2.3, x=280)
    swiatlo(st, w, t)


def s_priem_odchodzi(st, w, t, T):
    """Biuro Santa Clara · Curtis wrzuca 4 pliki akcji do pudła CHARITY, zamyka karton i wychodzi z uśmiechem w lewo."""
    sc_biuro96(st, t)
    kam(st, t, 33, CX, CY + 6, lerp(1.12, 1.0, ease_out(pr(t, 0, T * 0.6))), pf=P.lalki)
    k_box = back(pr(t, 0.0, 0.45), 1.2)
    st.put(J.rek("karton_charity"), lerp(980, 760, k_box), lerp(STOPY + 90, STOPY, k_box),
           P.rekwizyty, h=142, anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.38), z=0.15)
    t_a = sl("priem_odchodzi", "away")
    for idx in range(4):
        kd = ease(pr(t, idx * 0.35, idx * 0.35 + 0.55))
        if 0 < kd < 1:
            st.put(J.rek("bilet_ipo", tekst="NVDA"), lerp(545, 760, kd), lerp(390, STOPY - 115, kd) - math.sin(kd * math.pi) * 65,
                   P.rekwizyty + 0.01, h=64, rot=lerp(-18, 12, kd), shadow=(2, 3, 5, 0.3), z=0.2)
    k_in = ease_out(pr(t, 0.0, 0.55))
    px = lerp(420, 610, k_in) if t < 2.0 else lerp(610, -80, ease(pr(t, 2.0, T - 0.3)))
    sp = K.lalka(st, t, "priem", "priem", px, h=312, flip=1 if t < 1.8 else -1,
                  hop=abs(math.sin(t * 9)) * (10 if t >= 2.0 else 5),
                  przod=68 + math.sin(t * 10) * 20, tyl=-6)
    mrug(st, sp, t, 1.7)
    zawieszka_czas(st, t, "Santa Clara · 1999", t0=0.0, trwanie=2.4, x=280)
    zegar_na_nitce(st, t, x=1040, y=145, napis="30 DAYS")
    okrzyk(st, t, "BYE!", max(200.0, px), 210, max(1.8, t_a - 0.6), trwanie=1.6, styl="zielony")
    swiatlo(st, w, t)


def s_stanford_buck(st, w, t, T):
    """Sala Stanforda 2004 · Ian Buck przy biurku z kartami GPU przed czytelną tablicą BROOK GPU."""
    sc_stanford04(st, t)
    kam(st, t, 34, CX, CY + 2, lerp(1.12, 1.30, pr(t, 0, T)), pf=P.lalki)
    K.mebel(st, t, "stolik_st", "stolik_sypialnia", 740, h=176)
    szk = K.lalka(st, t, "buck", "buck", lerp(260, 500, ease_out(pr(t, 0.0, 0.48))), h=312, flip=1, przod=38 + math.sin(t * 6) * 14, tyl=-6)
    mrug(st, szk, t, 1.8)
    k_g = ease_out(pr(t, 0.0, 0.48))
    by, p_b = K.blat_y(st, t, "stolik_st")
    for idx in range(3):
        st.put(J.rek("karta_zielona", tekst="GPU"), 670 + idx * 72, lerp(-80, by - idx * 14, k_g),
               p_b + 0.001 * idx, h=86, anchor=(0.5, K._dol_rek("karta_zielona")), rot=-8 + idx * 6,
               blur=0, shadow=(3, 4, 5, 0.35), z=0.1 + idx * 0.01)
    zawieszka_czas(st, t, "Stanford, 2004", t0=0.0, trwanie=2.3, x=280)
    podpis(st, t, "Ian Buck · PhD Student", 330, 112, t0=sl("stanford_buck", "Ian"), trwanie=2.1)
    swiatlo(st, w, t)


def s_stanford_haki(st, w, t, T):
    """Ciąg 'stanford_buck' · równania zakładają pikselowe hełmy do HACK · Ian Buck kręci głową i ściera tablicę."""
    sc_stanford04(st, t)
    kam(st, t, 35, 650, CY - 10, lerp(1.34, 1.54, pr(t, 0, T)), pf=P.lalki)
    k_wipe = ease(pr(t, T - 1.2, T - 0.1))
    sb = K.lalka(st, t, "buck", "buck", 505, h=312, flip=1, lean=-5 * math.sin(t * 5),
                 przod=54 + k_wipe * 28 + math.sin(t * 12) * 14 * k_wipe, tyl=-6)
    mrug(st, sb, t, 1.6)
    for idx, txt in enumerate(["E=mc2", "F=ma", "SIN(X)"]):
        kf = (t * 0.62 + idx * 0.33) % 1.0
        tx = lerp(560, 860, kf)
        ty = 340 - math.sin(kf * math.pi) * 65
        tabliczka_akcent(st, txt, tx, ty, styl="zielony", h=52, z=0.25)
        st.put(J.rek("helm_piksel"), tx, ty - 38, P.rekwizyty + 0.015, h=64, blur=0, shadow=(2, 3, 4, 0.3), z=0.28)
    st.put(J.rek("karta_zielona", tekst="HACK"), 885, 425, P.rekwizyty + 0.02, h=116,
           blur=0, shadow=(4, 6, 8, 0.38), z=0.3)
    if k_wipe > 0.05:
        K.rzecz_w_dloni(st, t, "gabka_st", "karton", sb, h=36)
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
    """Laboratorium Santa Clara 2006 · siatka 4×4 rdzeni CUDA rozbłyska kolejno nad tablicą · 'CUDA ENGINE · FREE'."""
    sc_biuro08(st, t)
    kam(st, t, 37, CX, CY + 6, lerp(1.04, 1.15, pr(t, 0, T)), pf=P.lalki)
    t_f = sl("cuda_pomysl", "free")
    k_in = ease_out(pr(t, 0.0, 1.15))
    sj = K.lalka(st, t, "jensen", "jensen", lerp(140, 420, k_in), h=318, flip=1,
                 hop=abs(math.sin(t * 7)) * 6 * (1 if t < 1.15 else 0), przod=58 * pr(t, 0.5, 1.6), tyl=-6)
    sb = K.lalka(st, t, "buck", "buck", lerp(20, 275, k_in), h=312, flip=1,
                 hop=abs(math.sin(t * 7 + 1)) * 6 * (1 if t < 1.15 else 0), przod=36, tyl=-6)
    mrug(st, sj, t, 2.0)
    mrug(st, sb, t, 1.4)
    # 4×4 matryca rdzeni CUDA zapalających się kolumnami po prawej stronie tablicy
    for r in range(4):
        for c in range(4):
            kc = ease_out(pr(t, 0.15 + c * 0.22 + r * 0.05, 0.45 + c * 0.22 + r * 0.05))
            if kc > 0.05:
                st.put(J.rek("kwadrat_qtm"), 675 + c * 52, 200 + r * 42, P.rekwizyty - 0.01,
                       h=max(16.0, 34 * kc), alpha=0.92, shadow=(2, 3, 4, 0.3), z=0.14)
    k_glow = back(pr(t, max(0.35, t_f - 0.55), t_f + 0.35), 1.3)
    tabliczka_akcent(st, "CUDA ENGINE · FREE", 755, 395, styl="zielony", h=max(18.0, 62 * k_glow), z=0.25)
    st.put(J.glow(J.NEON_ZIEL, 360), 755, 290, P.rekwizyty + 0.01, h=320, mode="add",
           alpha=0.35 * k_glow, shadow=None, z=0.28)
    iskry(st, t, t_f + 0.1, 755, 290, seed=69, col=(0.55, 1.0, 0.55))
    swiatlo(st, w, t)
