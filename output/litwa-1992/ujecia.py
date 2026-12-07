"""Ujęcia Shortsa „Lithuania 1992 — Olympic Bronze in Grateful Dead Shirts”: funkcja `s_<klucz>(st, t, T)` na ujęcie
(t — sekundy od początku ujęcia, T — długość).

Każde ujęcie ma w docstringu listę elementów z opisu i kwestii (CLAUDE.md, Wytyczne 0.1), a wydarzenia stoją na słowach
lektora: `sl("słowo")` daje chwilę, w której lektor je mówi (znaczniki słów z nagrania), `po_kw()` — pauzę po kwestii.
Etap 5 (próbka otwarć): narysowane są oba otwarcia — `s_podium_a` (typ A) i `s_podium_b` (typ B); reszta ujęć powstaje
po wyborze reżysera (render rysuje w ich miejscu tabliczkę z kluczem).
"""
import math

import mapa_lt as M
import zestaw_lt as J
from papier import Cam
from scena_lt import (KWESTIA, OTWOR, P, SRODEK, ZNAKI, Z0, back, blysk, clamp, dymek, ease, ease_out, fala, glowa,  # noqa: F401
                      kam, lalka, lerp, licznik, noise, plus, po_kw, pop, pr, rozblysk, settle, sl, smuga, strzalka, swiatlo, tab,
                      wysun, zawieszka)

ZACZEPKI = {}  # jedna zaczepka na cały Shorts: J.ZACZEPKA („OLYMPIC BRONZE IN / ROCK BAND SHIRTS?”, reżyser 2.12)
BARWY_LT = [(c[0] / 255, c[1] / 255, c[2] / 255) for c in (J.LT_ZOLTY, J.LT_ZIELEN, J.LT_CZERWIEN)]


def punkt(key, x, y, h, flip, u, v, t=0.0, lean=0.0):
    """Punkt (u, v) arkusza korpusu lalki w kadrze — ta sama rachuba co scena_lt.lalka (stojąca lalka, k = 1)."""
    f = J.figura(key)
    sc = h / f.wys
    kk = f.s["szer"]
    seed = sum(map(ord, key))
    rot = 0.5 * noise(t, seed, 0.45) + lean
    du, dv = (f.cw / 2 + (u - 150) * kk - f.cw / 2) * sc * math.copysign(max(abs(flip), 0.035), flip), (v - f.stopa) * sc
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return x + c * du - s * dv, y + s * du + c * dv


def medal_na_szyi(st, t, key, x, y, h, flip, t0, kolor="braz", wst="lt", p=0.8, z=0.6, dx=0.0, rozmiar=0.25, spad=520, nitka=False,
                  lean=0.0):
    """Medal spada z góry na szyję lalki w chwili t0 (odbicie przy lądowaniu) i dalej jedzie z lalką."""
    if t < t0:
        return
    k = pr(t, t0, 0.45)
    nx, ny = punkt(key, x, y, h, flip, 150, 198, t, lean)
    yy = ny - (1 - back(k, 1.2)) * spad
    hh = h * rozmiar
    if nitka:  # teatr spuszcza medal na nitce; po lądowaniu nitka odjeżdża w górę i gaśnie
        a = 0.7 * (1 - pr(t, t0 + 0.45, 0.3))
        if a > 0:
            st.line([(nx + dx, -300), (nx + dx, yy)], p, width=1.1, color=(70, 56, 44), alpha=a, z=z - 0.01)
    st.put(J.medal(kolor, wst), nx + dx, yy, p, h=hh, anchor=(0.5, 0.0), rot=3 * noise(t, int(x), 0.8) * (1 - k * 0.6), z=z,
           sx=max(0.04, abs(flip)), shadow=(2, 3, 3, 0.35))  # przy obrocie lalki „jak kartka” medal obraca się razem z nią
    if kolor == "zloto" and k >= 1:  # złoto świeci (Gemini 1.12: złoto i brąz od razu do rozróżnienia na telefonie)
        st.put(J.glow(), nx + dx, ny + hh * 0.78, p - 0.005, w=hh * (1.5 + 0.15 * math.sin(t * 7)), anchor=(0.5, 0.5), mode="add",
               alpha=0.55 * max(0.04, abs(flip)), tint=(1.0, 0.82, 0.25), shadow=None, z=z - 0.01)
    if 0.44 < k < 1:
        blysk(st, nx + dx, ny + hh * 0.8, p + 0.01, t, t0 + 0.42, r=110 * h / 230)
    if k >= 1:
        iskra(st, t, nx + dx - hh * 0.13, ny + hh * 0.72, hh * 0.35, p + 0.01, z + 0.02, faza=0.37 if kolor == "zloto" else 0.0)


def iskra(st, t, x, y, r, p, z=0.9, faza=0.0, okres=0.9):
    """Połysk medalu: iskra (czteroramienna gwiazdka z poświatą) błyska co `okres` s (Gemini 1.12: „podbicie połysku”)."""
    u_ = ((t / okres) + faza) % 1.0
    k = math.sin(math.pi * clamp(u_ / 0.35)) if u_ < 0.35 else 0.0
    if k <= 0.02:
        return
    st.put(J.glow(), x, y, p, w=r * 2.2 * k, anchor=(0.5, 0.5), mode="add", alpha=0.8 * k, tint=(1.0, 0.95, 0.8), shadow=None, z=z)
    st.put(Z0.prop("gwiazdka"), x, y, p, h=r * k, anchor=(0.5, 0.5), rot=45 + 90 * u_, shadow=None, z=z + 0.01, tint=(1.0, 1.0, 0.95))


def konfetti(st, t, t0, d=2.0, n=46, seed=1988):
    """Konfetti spada z góry sceny przez d s od t0 (papierowe prostokąty, kołysanie i obrót jak kartka)."""
    if not (t0 <= t < t0 + d + 1.2):
        return
    import random as _r
    r = _r.Random(seed)
    for i in range(n):
        x0, opoz, v = r.uniform(40, 680), r.uniform(0, d * 0.6), r.uniform(330, 520)
        u_ = t - t0 - opoz
        if u_ < 0:
            continue
        y = 100 + v * u_
        if y > 1000:
            continue
        x = x0 + 28 * math.sin(u_ * 3.2 + i)
        st.put(J.konfetti(i), x, y, 0.84, h=14, anchor=(0.5, 0.5), rot=(i * 37 + u_ * 260) % 360, sx=max(0.15, abs(math.cos(u_ * 6 + i))),
               shadow=None, z=0.8)


def flesze(st, t, chwile, seed=7):
    """Flesze fotoreporterów w tle (białe błyski w ciemności) na wskazanych słowach."""
    import random as _r
    r = _r.Random(seed)
    for c in chwile:
        for j in range(3):
            x, y, dt = r.uniform(80, 640), r.uniform(260, 620), r.uniform(0.0, 0.25)
            t0 = c + dt
            if t0 <= t < t0 + 0.22:
                k = 1 - (t - t0) / 0.22
                st.put(J.glow(), x, y, 0.3, w=160 * k, anchor=(0.5, 0.5), mode="add", alpha=0.9 * k, tint=(1.0, 1.0, 1.0), shadow=None)


def sl_liczba(cyfry, slowo):
    """Chwila liczby: Whisper zapisuje ją cyframi („82”), kwestia słowami („eighty-two”)."""
    try:
        return sl(cyfry)
    except KeyError:
        return sl(slowo)


# ---------- 1A. podium w Barcelonie: Litwini zrywają dresy ----------

PODIUM_P = 0.8
PODIUM_SZER = 700.0
PODIUM_DOL = 1000.0


def podium_xy(n, dx=0.0):
    """Środek górnej krawędzi stopnia n podium w kadrze (+ przesunięcie dx wzdłuż stopnia)."""
    s = PODIUM_SZER / J.PODIUM_W
    x0, x1 = J.PODIUM_X[n]
    return J.CX + ((x0 + x1) / 2 - J.PODIUM_W / 2) * s + dx, PODIUM_DOL - (J.PODIUM_H - J.PODIUM_GORA[n]) * s


def _hala(st, t, kolorowe=0.0):
    """Hala Palau Sant Jordi: ściana z trybunami, dwa reflektory, które omiatają scenę (po zerwaniu dresów kolorowe)."""
    st.put(J.hala_tlo(), J.CX, 560, 0.14, w=1500, anchor=(0.5, 0.5), shadow=None)
    for i, (x, faza) in enumerate(((190, 0.0), (540, 1.7))):
        rot = 14 * math.sin(t * 0.9 + faza)
        kol = (1.0, 0.96, 0.85)
        if kolorowe > 0:
            c = BARWY_LT[int(t * 4 + i) % 3]
            kol = tuple(lerp(a, b, kolorowe) for a, b in zip(kol, c))
        st.put(J.stozek(), x, 90, 0.5, h=1000, anchor=(0.5, 0.0), rot=rot, mode="add", alpha=0.28 + 0.12 * kolorowe, tint=kol,
               shadow=None, z=0.2 + i * 0.01)
    st.put(J.parkiet_boiska((150, 110, 72)), J.CX, 900, 0.78, w=2200, anchor=(0.5, 0.0), shadow=None, z=-0.5)


MASZTY = {2: (150, "CRO"), 1: (360, "USA"), 3: (676, "LTU")}  # flaga Litwy na prawym maszcie łopocze w lewo (do środka)


def _maszty(st, t, t_lit):
    for n, (x, kraj) in MASZTY.items():
        st.put(J.maszt(), x, 800, 0.6, h=470, anchor=(0.5, 1.0), shadow=(2, 3, 4, 0.3))
        y = 382
        if kraj == "LTU":  # flaga Litwy wystrzeliwuje w górę na „Lithuania” (Gemini/reżyser 1.12: 1–4 s bez stania)
            y = lerp(760, 382, back(pr(t, t_lit - 0.12, 0.55), 1.1))
            if t_lit + 0.4 <= t < t_lit + 1.1:
                fala(st, t, x - 50, 418, t_lit + 0.4, r=150, d=0.6, kolor=BARWY_LT[0], p=0.62)
                blysk(st, x - 50, 418, 0.62, t, t_lit + 0.4, r=200, kolor=(1.0, 0.95, 0.7))
        strona = -1 if kraj == "LTU" else 1
        st.put(J.flaga(kraj), x + strona * 5, y, 0.6, h=72, anchor=(0.0, 0.0), sx=strona * (0.94 + 0.06 * math.sin(t * 6 + n)),
               rot=1.5 * math.sin(t * 5 + n), shadow=(2, 3, 4, 0.3), z=0.1)


LITWINI = [("lit1", -64), ("lit2", 0), ("lit3", 62)]
ZRYW = 0.5  # Litwini zrywają dresy zaraz po rozsunięciu kurtyny (0,35 s)
AMERYKANIE = [("usa1", -62), ("usa2", 0), ("usa3", 62)]
CHORWACI = [("cro1", -62), ("cro2", 0), ("cro3", 62)]
WZROST = 280


def s_podium_a(st, t, T):
    """Hak (dawne otwarcie A; typ A — skutek przed przyczyną). Elementy z opisu i kwestii: pierwsza klatka — kurtyna uchylona (render),
    za nią podium w hali (trybuny z główkami i flagami, kratownica dachu), reflektory omiatają scenę · stopień 1: trzech
    Amerykanów w granatowych dresach „USA”; stopień 2: trzech Chorwatów w czerwonych dresach z szachownicą; stopień 3: trzech
    Litwinów w szarozielonych dresach zapiętych pod szyję (napis „LTU”, pas w barwach Litwy) · kamera powoli najeżdża na
    stopień 3 · 0,5 s (zaraz po rozsunięciu kurtyny; ChatGPT 1.12, reżyser: „zrób to co mówią”) — trzej Litwini jednym
    ruchem zrywają kurtki (ręce w górę), kurtki koziołkują w górę za kadr, pod spodem koszulki tie-dye z kościotrupem,
    pierścienie światła w barwach Litwy · „1992” — zjeżdża zawieszka „BARCELONA 1992”, flesze w tłumie · „Lithuania” — na
    prawym maszcie wystrzeliwuje flaga Litwy (fala, błysk), Litwini po kolei machają do trybun, pchnięcie kamery · „went
    up” — skok fala od lewej do prawej, ręce w górę, pchnięcie kamery · „Olympic” — flesze fotoreporterów · „bronze” — na
    szyje Litwinów spadają brązowe medale, błysk, flesze i pchnięcie kamery przy lądowaniu (reżyser 1.12 „popraw 1–4 s”:
    gest na każdym słowie) · numery stopni i stopy Litwinów nad napisem (Gemini 1.12) · „dressed” — podskok w koszulkach,
    drugi pierścień światła, reflektory robią się kolorowe · „Grateful Dead” — zza podium wyskakuje wielki kościotrup w tie-dye, na nitkach
    zjeżdża kosz, kościotrup wsadza piłkę (piłka przez obręcz, fala) i chowa się · GAG po kwestii: Amerykanin z prawej
    obraca się do Litwinów, nad nim „WAIT… WHAT?”."""
    t_92, t_lit, t_br, t_dr = sl("1992"), sl("Lithuania"), sl("bronze"), sl("dressed")
    t_up, t_ol = sl("up"), sl("Olympic")
    t_gd, t_dd = sl("Grateful"), sl("Dead")
    t_g = po_kw(0.05)
    # reżyser 1.12: „wyśrodkować cały content, bo jest za wysoko” — kadr nieco szerszy i niżej, środek akcji w połowie miejsca
    # między lambrekinem a napisami. Gemini 1.12 (wersja 18365): „dolne napisy miejscami zasłaniają podium” — kadr o ok. 65 px
    # ekranu wyżej: stopy Litwinów ok. y 795, numer „3” na stopniu cały nad napisem (napis od y ok. 892)
    # reżyser 1.12 „popraw 1–4 s” (Gemini chwali 0,6–1 s i 4–6 s, środek stał): krótkie pchnięcia kamery na akcentach
    pp = 1 + sum(0.03 * 4 * pr(t, a, 0.3) * (1 - pr(t, a, 0.3)) for a in (t_lit, t_up, t_br + 0.4))
    kam(st, t, T, 450, 724, 1.30 * pp, x1=500, y1=726, m1=1.47 * pp, side=1)  # +12 px ekranu: „3” nad wyższym napisem
    kolorowe = ease(pr(t, t_dr + 0.1, 0.6))
    swiatlo(st, t, (0.98, 0.98, 1.04))
    _hala(st, t, kolorowe)
    _maszty(st, t, t_lit)
    flesze(st, t, (t_92, t_ol, t_br + 0.4))  # fotoreporterzy: „1992”, „Olympic”, lądowanie brązu
    zawieszka(st, t, "BARCELONA 1992", 220, 209, t_92 - 0.3, dur=max(1.0, t_br - t_92 + 0.2), size=26, p=0.86, drop=300)
    # kosz zjeżdża na nitkach przed „Grateful”, kościotrup wysuwa się zza podium i wsadza piłkę
    hoop = (492, 385)  # kadr wyżej o ok. 77 px ekranu — kosz zostaje pod lambrekinem
    PK = 0.83  # kościotrup, kosz i piłka przed lalkami: gag ma być widać w całości
    k_kosz = pr(t, t_gd - 0.45, 0.6) * (1 - pr(t, T - 0.5, 0.4))
    sk = 130 / 240
    Z0.hang(st, J.kosz(), hoop[0], hoop[1], PK + 0.01, k_kosz, t, 7, drop=360, sway=0.6, h=130, strings=(0.2, 0.8),
            shadow=(3, 5, 6, 0.3))
    obrecz = (hoop[0], hoop[1] + J.KOSZ_OBRECZ[1] * sk)
    ks = 0.7
    k_up = ease(pr(t, t_gd - 0.1, 0.35)) * (1 - ease(pr(t, t_g - 0.2, 0.45)))
    skok = 26 * math.sin(math.pi * pr(t, t_dd - 0.05, 0.5))
    if k_up > 0:
        sx_ = obrecz[0] - (J.KOSCIOTRUP_DLON[0] - 140) * ks
        sy_ = obrecz[1] + 470 * ks - J.KOSCIOTRUP_DLON[1] * ks + 10
        sy_ = lerp(sy_ + 420, sy_, k_up) - skok
        st.put(J.kosciotrup(), sx_, sy_, PK, h=470 * ks, anchor=(0.5, 1.0), rot=2 * noise(t, 3, 1.2), shadow=(4, 6, 8, 0.35), z=0.3)
        dlon = (sx_ - 140 * ks + J.KOSCIOTRUP_DLON[0] * ks, sy_ - 470 * ks + J.KOSCIOTRUP_DLON[1] * ks)
        kp = pr(t, t_dd - 0.02, 0.35)  # piłka z dłoni do obręczy, przez siatkę i w dół
        if t < t_dd - 0.02:
            px, py = dlon[0], dlon[1] - 14
        elif kp < 1:
            px, py = lerp(dlon[0], obrecz[0], kp), lerp(dlon[1] - 14, obrecz[1] - 30, kp) - 30 * math.sin(math.pi * kp)
        else:
            u = t - (t_dd + 0.33)
            px, py = obrecz[0], obrecz[1] - 30 + 160 * u + 900 * u * u
        if py < 820:
            st.put(J.pilka(), px, py, PK + 0.005 if py > obrecz[1] - 10 else PK + 0.015, h=40, anchor=(0.5, 0.5), rot=t * 300, shadow=(2, 3, 4, 0.3),
                   z=0.35)
    if t_dd + 0.3 <= t < t_dd + 1.0:
        fala(st, t, obrecz[0], obrecz[1], t_dd + 0.3, r=170, d=0.6, kolor=BARWY_LT[0], p=PK + 0.02)
        blysk(st, obrecz[0], obrecz[1], PK + 0.02, t, t_dd + 0.3, r=180, kolor=(1.0, 0.9, 0.6))
    # podium i drużyny
    st.put(J.podium(), J.CX, PODIUM_DOL, PODIUM_P, w=PODIUM_SZER, anchor=(0.5, 1.0), shadow=(3, 6, 8, 0.4), z=0.0)
    for i, (key, dx) in enumerate(CHORWACI):
        x, y = podium_xy(2, dx)
        lalka(st, t, key, x, y + 4, h=WZROST, p=PODIUM_P, flip=1, z=0.1 + 0.01 * i, seed=40 + i)
    zwrot = t > t_g + 0.1
    for i, (key, dx) in enumerate(AMERYKANIE):
        x, y = podium_xy(1, dx)
        fl = 1 if (i == 2 and zwrot) else -1
        lalka(st, t, key, x, y + 4, h=WZROST + 6, p=PODIUM_P, flip=fl, lean=(-4 if i == 2 and zwrot else 0), z=0.2 + 0.01 * i, seed=50 + i)
        if i == 2 and zwrot:
            gx, gy = glowa(key, x, y + 4, WZROST + 6, fl)
            tab(st, t, "WAIT… WHAT?", gx + 70, gy + 30, t_g + 0.15, size=30)
    for i, (key, dx) in enumerate(LITWINI):
        x, y = podium_xy(3, dx)
        y += 4
        t_r = ZRYW + 0.08 * i  # ChatGPT 1.12 (reżyser: „zrób to co mówią”): koszulki tie-dye już w pierwszej sekundzie
        zerwane = t >= t_r
        wzor = key if zerwane else key + "_dres"
        rzut = pr(t, t_r - 0.12, 0.45)
        rece = (lerp(8, 160, math.sin(math.pi * rzut)), lerp(6, 150, math.sin(math.pi * rzut))) if 0 < rzut < 1 else (8, 6)
        # „Lithuania”: po kolei machają do trybun, gdy flaga wystrzeliwuje na maszt
        # (ręka idzie w górę szybko — w poziomie wyglądała jak wskazywanie Amerykanów)
        t_w = t_lit - 0.05 + 0.08 * i
        env = ease(pr(t, t_w, 0.14)) * (1 - ease(pr(t, t_w + 0.8, 0.14)))
        if env > 0:
            rece = (8 + env * (140 + 16 * math.sin((t - t_w) * 2 * math.pi * 3.2)), 6)
        # „went up”: skok fala od lewej do prawej, obie ręce w górę w skoku
        ku = pr(t, t_up - 0.14 + 0.07 * i, 0.4)
        hop = 30 * math.sin(math.pi * ku)
        if 0 < ku < 1:
            ej = math.sin(math.pi * ku) ** 0.4
            rece = (8 + 145 * ej, 6 + 135 * ej)
        hop += 12 * math.sin(math.pi * pr(t, t_dr + 0.06 * i, 0.35))  # „dressed”: podskok w koszulkach
        hop += 10 * math.sin(math.pi * pr(t, t_g + 0.2 + 0.1 * i, 0.35)) if t > t_g else 0.0
        lalka(st, t, wzor, x, y - hop, h=WZROST, p=PODIUM_P, flip=-1, rece=rece, z=0.4 + 0.01 * i, seed=60 + i)
        medal_na_szyi(st, t, wzor, x, y - hop, WZROST, -1, t_br + 0.09 * i, z=0.47 + 0.01 * i)
        if zerwane:  # kurtka koziołkuje w górę i za kadr
            u = pr(t, t_r, 1.0)
            if u < 1:
                cx, cy = punkt(key, x, y, WZROST, -1, 150, 300, t)
                kx = cx + 300 * u * (1 + 0.3 * i)
                ky = cy - 760 * u + 300 * u * u
                f = J.figura(key)
                st.put(J.kurtka(key + "_dres"), kx, ky, PODIUM_P + 0.02, h=248 * WZROST / f.wys, anchor=(0.5, 0.5),
                       rot=(420 + 60 * i) * u * (1 if i % 2 else -1), shadow=(4, 6, 6, 0.35), z=0.6)
            cx, cy = punkt(key, x, y - hop, WZROST, -1, 150, 300, t)
            for t0 in (t_r, t_dr + 0.06 * i):  # przy zerwaniu i drugi raz na „dressed”
                if t0 <= t < t0 + 0.7:
                    fala(st, t, cx, cy, t0, r=130, d=0.6, kolor=BARWY_LT[i], p=PODIUM_P + 0.03)
                    rozblysk(st, cx, cy, t, t0, r=200, d=0.5, kolor=BARWY_LT[(i + 1) % 3], p=PODIUM_P - 0.01)


# ---------- 2. Sabonis: złoto dla ZSRR, potem brąz (paradoks) ----------

SAB_X, SAB_Y, SAB_H = 330, 905, 620
ZLOTO_TAG = dict(kolor=(252, 214, 90), farba=(60, 40, 10))
BRAZ_TAG = dict(kolor=(176, 104, 54), farba=(250, 240, 220))


def dlon(key, x, y, h, flip, ang, ktora, t=0.0, lean=0.0):
    """Dłoń lalki (przednia albo tylna ręka uniesiona o `ang`) — ta sama rachuba co scena_lt.lalka (k = 1)."""
    f = J.figura(key)
    sc = h / f.wys
    seed = sum(map(ord, key)) if key else 0
    rot = 0.5 * noise(t, 7, 0.45) + lean
    fl = math.copysign(max(abs(flip), 0.035), flip)
    bx, by = f.bark[ktora]
    c, s_ = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    du, dv = (bx - f.cw / 2) * sc * fl, (by - f.stopa) * sc
    sx_, sy_ = x + c * du - s_ * dv, y + s_ * du + c * dv
    arot = math.radians(rot - fl * ang)
    return sx_ - math.sin(arot) * f.dlon * sc, sy_ + math.cos(arot) * f.dlon * sc


def ramie_bark(key, x, y, h, flip, ktora, t=0.0, lean=0.0):
    """Bark lalki (zawias ręki) w kadrze — ta sama rachuba co dlon()."""
    f = J.figura(key)
    sc = h / f.wys
    rot = 0.5 * noise(t, 7, 0.45) + lean
    fl = math.copysign(max(abs(flip), 0.035), flip)
    bx, by = f.bark[ktora]
    c, s_ = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    du, dv = (bx - f.cw / 2) * sc * fl, (by - f.stopa) * sc
    return x + c * du - s_ * dv, y + s_ * du + c * dv


def s_podium_b(st, t, T):
    """Paradoks (dawne otwarcie B; reżyser 1.12 za Gemini: zostaje po haku, bez stania w miejscu, medale do rozróżnienia
    od razu). Elementy z opisu i kwestii: przejście — przetarcie w bok z podium (render) · ciemna scena z aksamitną ścianą,
    reflektor z góry, maszt z boku · od pierwszej klatki z prawej wjeżdża ze smugą bardzo wysoki Arvydas Sabonis w czerwonym
    dresie „CCCP”, ląduje z podskokiem, rozbłysk; kamera najeżdża w 2,5 s; od 0,55 s kozłuje piłkę w rytm lektora · „1988” —
    zawieszka „SEOUL 1988” · „he” — wyskakuje podpis „ARVYDAS SABONIS”, Sabonis macha do trybun · „won” — podrzuca piłkę w górę za kadr i podnosi ręce jak po zwycięstwie, z góry sypie się złote i czerwone konfetti,
    w tle błyskają flesze (też na „gold”) · „gold” — na nitce zjeżdża złoty medal na czerwonej wstążce
    i zawisa na szyi, błysk, tabliczka „1988 GOLD”, Sabonis pochyla się do medalu · „Soviet Union” — wskazuje ręką maszt,
    na którym wjeżdża czerwona flaga ZSRR, scena czerwienieje · „1992” — błysk, lalka obraca się jak kartka i stoi w koszulce tie-dye, „SEOUL 1988” odjeżdża, zjeżdża
    „BARCELONA 1992”, flaga ZSRR spada · „beat” — obok złotego zjeżdża brązowy medal na wstążce tie-dye, tabliczka „1992
    BRONZE”, pod nogi spadają podarte kawałki czerwonej flagi · GAG po kwestii: brąz w jednej ręce, złoto w drugiej, pod
    każdym rok („1988”, „1992”), przechył raz do jednego, raz do drugiego; gdy piłka spada z prawej dłoni — „IT'S
    COMPLICATED.”, co najmniej 1,5 s przed przetarciem (Gemini 1.12)."""
    t_88, t_he, t_won, t_gold, t_sov = sl("1988"), sl("he"), sl("won"), sl("gold"), sl("Soviet")
    t_92, t_beat = sl("1992"), sl("beat")
    t_g = po_kw(0.05)
    # Gemini 1.12: w 0:07–0:09 „wejście etykiety dokładnie na akcencie lektora podbije rytm” — krótkie pchnięcia kamery na akcentach
    pp = 1 + sum(0.035 * 4 * pr(t, a, 0.3) * (1 - pr(t, a, 0.3)) for a in (t_88, t_won, t_gold, t_sov))
    # reżyser 1.12: „wyśrodkować cały content” — głowa ok. y 230–270 ekranu, stopy ok. y 865 (nad napisami)
    kam(st, t, min(T, 2.5), 360, 698, 0.96 * pp, m1=1.03 * pp, y1=712, side=-1)
    czerwien = ease(pr(t, t_sov, 0.6)) * (1 - ease(pr(t, t_92, 0.4)))
    swiatlo(st, t, (1.0 + 0.18 * czerwien, 1.0 - 0.2 * czerwien, 1.0 - 0.22 * czerwien))
    st.put(J.scena_ciemna(), J.CX, 560, 0.14, w=1500, anchor=(0.5, 0.5), shadow=None)
    st.put(J.deski_sceny(), J.CX, 838, 0.7, w=2200, anchor=(0.5, 0.0), shadow=None, z=-0.5)
    st.put(J.stozek(420, 1000), SAB_X, 100, 0.5, h=900, anchor=(0.5, 0.0), mode="add", alpha=0.42, tint=(1.0, 0.95, 0.85), shadow=None)
    st.put(J.glow(), SAB_X, SAB_Y - 6, 0.72, w=420, anchor=(0.5, 0.5), mode="add", alpha=0.35, tint=(1.0, 0.92, 0.75), shadow=None, sy=0.25)
    # maszt z flagą ZSRR: wjeżdża na „Soviet”, spada na „1992”
    st.put(J.maszt(), 520, 850, 0.62, h=600, anchor=(0.5, 1.0), shadow=(2, 3, 4, 0.3))
    if t >= t_sov - 0.1:
        fy = lerp(800, 300, ease_out(pr(t, t_sov - 0.1, 0.9)))
        spad = pr(t, t_92 + 0.15, 0.8)
        fy += 900 * spad * spad
        if fy < 1100:
            st.put(J.flaga("URSS"), 525, fy, 0.62, h=104, anchor=(0.0, 0.0), sx=0.94 + 0.06 * math.sin(t * 6),
                   rot=1.5 * math.sin(t * 5) + 50 * spad, shadow=(2, 3, 4, 0.3), z=0.1)
    # lata na zawieszkach nisko przy maszcie: u góry po najeździe kamery stoi głowa Sabonisa (kontrola klatki 13,4 s, 1.12)
    zawieszka(st, t, "SEOUL 1988", 575, 470, t_88 - 0.55, dur=max(1.0, t_92 - t_88 + 0.3), size=28, p=0.86, drop=420)
    # reżyser 1.12: „przesuń tę tabliczkę Barcelona na lewą stronę, minimalnie niżej niż połowa ekranu, bo zasłania medale”
    # Gemini 1.12 (0:13–0:14): „BARCELONA 1992” nie może stać przy medalach — zjeżdża na „1992”, odjeżdża, zanim spadnie brąz
    # wyskakuje na „1992” i kurczy się w miejscu tuż po rozłożeniu rąk (zawieszka odjeżdżała w górę przez lewą rękę z brązem, 1.12)
    tab(st, t, "BARCELONA 1992", 150, 750, t_92 - 0.05, dur=0.7, size=19)
    # podpis wyskakuje dokładnie na „he” (Gemini: „wejście etykiety dokładnie na akcencie lektora”)
    tab(st, t, "ARVYDAS SABONIS", 130, 228, t_he, dur=2.0, size=20)  # nad wysokością głowy — nie wchodzi na twarz
    # wjazd z prawej ze smugą ruchu i lądowanie z podskokiem (bez stania w miejscu na starcie)
    k_in = ease_out(pr(t, 0.0, 0.45))
    x = lerp(800, SAB_X, k_in)
    skok = 22 * math.sin(math.pi * pr(t, 0.45, 0.3))
    rozblysk(st, SAB_X, 560, t, 0.4, r=420, d=0.55)
    # Gemini 1.12 (piąta ocena): „0:08–0:10 ruch przez chwilę oszczędny” — konfetti po złocie i flesze fotoreporterów na akcentach
    flesze(st, t, (t_won, t_gold))
    konfetti(st, t, t_won, d=max(1.0, t_92 - t_won - 0.4))
    # obrót jak kartka na „1992”: szerokość lalki 1 → 0 → 1, w połowie dres zamienia się w tie-dye
    k_obr = pr(t, t_92 - 0.1, 0.45)
    key = "sabonis" if k_obr >= 0.5 else "sabonis_cccp"
    flip = max(0.04, abs(math.cos(math.pi * k_obr))) if 0 < k_obr < 1 else 1.0
    if 0.3 < k_obr < 0.9:
        blysk(st, SAB_X, 600, 0.82, t, t_92 + 0.1, r=420)
    gag = t > t_g
    # gesty na słowach (Gemini 1.12: w 0:07–0:10 „postać stoi dość statycznie — drobny ruch w rytmie lektora”):
    # „1988” macha do trybun · „won” ręce w górę · „gold” patrzy na medal · „Soviet Union” wskazuje flagę · po „1992”
    # kołysze się w tie-dye · gag: przechył raz do jednego, raz do drugiego medalu
    rece, lean = (8, 6), 0.0
    # Gemini 1.12 (trzecia ocena): „0:07–0:09 ruch dość spokojny” — Sabonis kozłuje piłkę w rytm lektora od lądowania do „won”
    KOZ0, KOZ_T = 0.55, 0.42  # początek kozłowania i okres odbicia
    kozluje = KOZ0 <= t < t_won - 0.05
    if kozluje:
        ph = ((t - KOZ0) / KOZ_T) % 1.0
        rece = (34 + 14 * math.cos(2 * math.pi * ph), 6)  # dłoń pcha piłkę w dół i przyjmuje ją z powrotem
        lean = 2.5 * math.sin(2 * math.pi * ph)
    zwyc = math.sin(math.pi * pr(t, t_won - 0.05, 0.75))  # „won”: ręce w górę i w dół
    if zwyc > 0:
        rece = (8 + 150 * zwyc, 6 - 150 * zwyc)
    lean += 7.0 * math.sin(math.pi * pr(t, t_gold + 0.1, 0.6))  # „gold”: pochyla się do medalu
    wsk = pr(t, t_sov - 0.05, 0.25) * (1 - pr(t, t_92 - 0.3, 0.2))  # „Soviet Union”: wskazuje flagę na maszcie
    if wsk > 0:
        rece = (8 + 88 * ease(wsk), 6)
        lean -= 3.0 * wsk
    # reżyser 1.12 (druga wersja równoważni): „ta piłka ma szybciej spaść zaraz po zmianie ubioru… jak dostaje te medale, od razu
    # spada ta piłka i on robi tak lewo, prawo… ona musi przelecieć zza tyłu jego głowy do końca lewej ręki i potem z końca
    # lewej ręki do końca prawej ręki” — zaraz po obrocie ręce rozłożone (lewa niżej), złoto w prawej, brąz spada do lewej;
    # piłka spada zza głowy, toczy się do końca lewej ręki; przechył (prawa niżej) — piłka za głową do końca prawej i za kadr
    ROZ0 = t_92 + 0.3                      # rozłożenie rąk tuż po obrocie „jak kartka” (Shorts ok. 11,5 s)
    T_SP = ROZ0 + 0.35                     # piłka zaczyna spadać zza kadru (gdy medale już są w dłoniach)
    T_N = T_SP + 0.4                       # piłka za głową, na wysokości barków
    T_L = T_N + 0.45                       # piłka na końcu lewej ręki
    T_PRZ = T_L - 0.05                     # przechył w drugą stronę (prawa niżej, lewa wyżej)
    T_R = T_L + 0.85                       # piłka na końcu prawej ręki
    PRZECHYL = -0.35                       # ile przechyłu rąk bierze ciało (ciało obraca się razem z „belką” rąk)
    rozl = t >= ROZ0
    th = 14.0 * (1 - 2 * ease(pr(t, T_PRZ, 0.35)))  # +14: lewa niżej, prawa wyżej → −14: prawa niżej, lewa wyżej (lekko)
    if rozl:
        k_r = ease(pr(t, ROZ0, 0.25))
        rece = (lerp(8, 90 + th, k_r), lerp(6, -(90 - th), k_r))
        lean = PRZECHYL * th * k_r
    trzyma = trzyma_tyl = None
    hh = SAB_H * 0.24
    pilka_r = SAB_H * 0.075
    if kozluje:  # piłka między dłonią a podłogą (odbicie na podłodze w połowie okresu)
        hx, hy = dlon(key, x, SAB_Y - skok, SAB_H, flip, rece[0], "przod", t, lean)
        fy = SAB_Y - pilka_r * 0.55
        py = hy + pilka_r * 0.6 + (fy - hy - pilka_r * 0.6) * math.sin(math.pi * ph)
        st.put(J.pilka(), hx + 6, py, 0.81, h=pilka_r * 2, anchor=(0.5, 0.5), rot=t * 260, shadow=(3, 5, 5, 0.35), z=0.45)
    elif t_won - 0.05 <= t < t_won + 0.6:  # „won”: podrzuca piłkę w górę, za kadr
        u_ = pr(t, t_won - 0.05, 0.6)
        hx, hy = dlon(key, x, SAB_Y - skok, SAB_H, flip, 34, "przod", t_won - 0.05, 0.0)
        st.put(J.pilka(), hx + 6 + 60 * u_, hy - 900 * u_ + 200 * u_ * u_, 0.81, h=pilka_r * 2, anchor=(0.5, 0.5), rot=t * 400,
               shadow=(3, 5, 5, 0.35), z=0.45)
    B_LAD = ROZ0 + 0.3                     # brąz ląduje w lewej dłoni
    if rozl:
        trzyma = (J.medal("zloto", "czerwona"), hh, (0.5, 0.04), 0, False)  # złoto z szyi do prawej dłoni
        if t >= B_LAD:
            trzyma_tyl = (J.medal("braz", "tiedye"), hh, (0.5, 0.04), 0, False)
    if k_in < 1:
        for dt in (0.09, 0.06, 0.03):  # smuga: echo lalki z chwil t − dt
            xe = lerp(800, SAB_X, ease_out(pr(t - dt, 0.0, 0.45)))
            lalka(st, t, key, xe, SAB_Y, h=SAB_H, p=0.8, flip=flip, alpha=0.18 + dt, shadow=None, z=0.35, seed=7)
    lalka(st, t, key, x, SAB_Y - skok, h=SAB_H, p=0.8, flip=flip, lean=lean, rece=rece, trzyma=trzyma, trzyma_tyl=trzyma_tyl, z=0.4, seed=7)
    nx, ny = punkt(key, x, SAB_Y, SAB_H, flip, 150, 198, t)
    if not rozl:
        medal_na_szyi(st, t, key, x, SAB_Y - skok, SAB_H, flip, t_gold - 0.35, kolor="zloto", wst="czerwona", z=0.5, rozmiar=0.23,
                      spad=700, nitka=True, dx=-16 * flip, lean=lean)
        tab(st, t, "1988 GOLD", nx - 170, ny + 120, t_gold + 0.02, dur=max(0.8, t_92 - t_gold - 0.2), size=24, **ZLOTO_TAG)
    else:
        hxp, hyp = dlon(key, x, SAB_Y, SAB_H, flip, rece[0], "przod", t, lean)
        hxt, hyt = dlon(key, x, SAB_Y, SAB_H, flip, rece[1], "tyl", t, lean)
        if t < B_LAD:  # brąz na nitce spada do lewej dłoni
            k_b = pr(t, B_LAD - 0.45, 0.45)
            if k_b > 0:
                yb = hyt - (1 - back(k_b, 1.2)) * 700
                st.line([(hxt, -300), (hxt, yb)], 0.8, width=1.1, color=(70, 56, 44), alpha=0.7, z=0.48)
                st.put(J.medal("braz", "tiedye"), hxt, yb, 0.8, h=hh, anchor=(0.5, 0.04), shadow=(2, 3, 3, 0.35), z=0.49)
        for hx_, hy_, rok, kw, t0 in ((hxp, hyp, "1988 GOLD", ZLOTO_TAG, ROZ0 + 0.2), (hxt, hyt, "1992 BRONZE", BRAZ_TAG, B_LAD)):
            if t < t0:
                continue
            if rok.startswith("1988"):
                st.put(J.glow(), hx_, hy_ + hh * 0.74, 0.83, w=hh * (1.5 + 0.15 * math.sin(t * 7)), anchor=(0.5, 0.5), mode="add",
                       alpha=0.55, tint=(1.0, 0.82, 0.25), shadow=None, z=0.45)
            iskra(st, t, hx_ - hh * 0.13, hy_ + hh * 0.68, hh * 0.35, 0.83, 0.5, faza=0.37 if rok.startswith("1988") else 0.0)
            tab(st, t, rok, hx_, hy_ + hh + 38, t0, size=22, **kw)
        # piłka za lalką (głowa i ręce ją przesłaniają): zza głowy → koniec lewej ręki → za głową → koniec prawej ręki → za kadr
        bpx, bpy = ramie_bark(key, x, SAB_Y, SAB_H, flip, "przod", t, lean)
        btx, bty = ramie_bark(key, x, SAB_Y, SAB_H, flip, "tyl", t, lean)
        gr = SAB_H * 0.03 + pilka_r  # od osi ręki do środka piłki

        def nad(ax, ay, bx2, by2):
            """Normalna „do góry” odcinka (a → b) razy gr."""
            dx_, dy_ = bx2 - ax, by2 - ay
            L = math.hypot(dx_, dy_) or 1.0
            n1, n2 = dy_ / L, -dx_ / L
            if n2 > 0:
                n1, n2 = -n1, -n2
            return n1 * gr, n2 * gr
        oL, oR = nad(btx, bty, hxt, hyt), nad(bpx, bpy, hxp, hyp)
        kark = ((btx + bpx) / 2 + (oL[0] + oR[0]) / 2, (bty + bpy) / 2 + (oL[1] + oR[1]) / 2)
        lewy = [kark, (btx + oL[0], bty + oL[1]), (hxt + oL[0], hyt + oL[1])]   # od karku do końca lewej ręki
        prawy = [(hxt + oL[0], hyt + oL[1]), (btx + oL[0], bty + oL[1]), kark, (bpx + oR[0], bpy + oR[1]), (hxp + oR[0], hyp + oR[1])]

        def po_linii(pts, k):
            dl = [0.0]
            for (ax, ay), (bx2, by2) in zip(pts, pts[1:]):
                dl.append(dl[-1] + math.hypot(bx2 - ax, by2 - ay))
            cel = dl[-1] * clamp(k)
            for i in range(1, len(pts)):
                if dl[i] >= cel:
                    f = (cel - dl[i - 1]) / max(1e-6, dl[i] - dl[i - 1])
                    return pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * f, pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * f, cel
            return pts[-1][0], pts[-1][1], dl[-1]
        pb = None
        if T_SP <= t < T_N:                # spada zza kadru za głowę (grawitacja)
            u_ = (T_N - t) / (T_N - T_SP)
            pb = (kark[0], kark[1] - 900 * u_ * u_, t * 300)
        elif T_N <= t < T_L + 0.1:         # toczy się do końca lewej ręki (lewa niżej)
            px, py, d_ = po_linii(lewy, pr(t, T_N, T_L - T_N) ** 1.4)
            pb = (px, py, -d_ / pilka_r * 57.3)
        elif T_L + 0.1 <= t < T_R:         # po przechyle: z końca lewej ręki za głową do końca prawej
            px, py, d_ = po_linii(prawy, pr(t, T_L + 0.1, T_R - T_L - 0.1) ** 1.5)
            pb = (px, py, d_ / pilka_r * 57.3)
        elif T_R <= t < T_R + 1.0:         # spada z prawej dłoni w dół i w prawo, za kadr
            px0, py0, _ = po_linii(prawy, 1.0)
            u_ = t - T_R
            pb = (px0 + 320 * u_, py0 + 120 * u_ + 1500 * u_ * u_, 500 * u_)
        if pb:
            st.put(J.pilka(), pb[0], pb[1], 0.8, h=pilka_r * 2, anchor=(0.5, 0.5), rot=pb[2], shadow=(3, 5, 5, 0.35), z=0.3)
        gx, gy = glowa(key, x, SAB_Y, SAB_H, 1.0)
        # Gemini 1.12 (wersja 18365): „IT'S COMPLICATED” wchodziło 0,2 s przed końcem — teraz razem z piłką spadającą z prawej
        # dłoni, a ujęcie trwa dłużej (dane.WYDLUZ): plansza stoi co najmniej 1,5 s przed przetarciem
        tab(st, t, "IT'S COMPLICATED.", 330, gy + 520, T_R - 0.1, size=30)
    # podarte kawałki czerwonej flagi spadają pod nogi
    for i, (dx, rr) in enumerate(((-110, -20), (-40, 30), (60, -35), (130, 15))):
        t0 = t_beat + 0.1 + 0.09 * i
        if t >= t0:
            k = pr(t, t0, 0.6)
            yy = lerp(-120, SAB_Y - 8, k * k) - 14 * math.sin(math.pi * pr(t, t0 + 0.6, 0.25))
            st.put(J.strzep(i % 2), SAB_X + dx + 30 * math.sin(k * 6 + i), yy, 0.83, h=46, anchor=(0.5, 1.0),
                   rot=rr + (1 - k) * 220, shadow=(2, 3, 4, 0.35), z=0.7)


# ---------- 3. Mapa: Litwa odrywa się od ZSRR (1990) ----------

PM = P.mapa + 0.01  # plan znaków na mapie


def s_mapa(st, t, T):
    """Elementy (opis + kwestia): przejście — przelot w głąb z podium (render) · papierowa mapa Europy Wschodniej, ZSRR jako
    jeden czerwony arkusz, napis „USSR”, Moskwa · od pierwszej klatki do „broken” po całej granicy ZSRR biegnie biała
    świecąca linia (reżyser 1.12), potem pulsuje i gaśnie, gdy kamera nurkuje do Litwy · kamera od szerokiego planu leci
    na Bałtyk · zawieszka „1990” ·
    „broken away” — Litwa odrywa się od czerwonego arkusza (unosi się z cieniem, pod nią goły ląd), zmienia barwę na
    flagę Litwy, pierścień fali, napis „LITHUANIA” · „new country” — z Moskwy kreśli się czerwona strzałka do Litwy, na
    granicy wyskakuje szlaban i tabliczka „BLOCKADE”, beczki z ropą jadą i zawracają · „broke” — nad Litwą wyskakuje
    skarbonka, licznik kasy spada do „$0” · GAG po kwestii: ze skarbonki wylatuje ćma."""
    t_br, t_new, t_broke = sl("broken"), sl("new"), sl("broke", n=1)  # n=1: „broke” na końcu, nie „broken”
    t_g = po_kw(0.0)
    lon, lat, z = M.lot(t, [(0.0, 36.0, 57.0, 15.0), (t_br - 0.1, 33.0, 56.4, 18.0), (t_br + 1.1, 28.6, 55.0, 46.0), (99.0, 28.6, 55.0, 48.0)])
    km = M.MapaKam(lon, lat, z)
    st.cam = Cam()
    st.tlo = km.tlo()
    swiatlo(st, t)
    sz = min(1.0, z / 40)
    # Moskwa i napis ZSRR
    mx, my = km.xy(*M.MIASTA["Moscow"])
    st.put(J.kropka_miasta(), mx, my, PM, h=16, anchor=(0.5, 0.5), shadow=None, z=0.3)
    pop(st, J.napis_mapy("MOSCOW", 26), mx, my + 26, PM + 0.01, t, 0.15, h=30, anchor=(0.5, 0.5), shadow=None, z=0.4)
    ux, uy = km.xy(lerp(41.0, 34.5, ease(pr(t, t_br, 1.2))), lerp(58.5, 53.2, ease(pr(t, t_br, 1.2))))  # napis zostaje w kadrze po najeździe
    pop(st, J.napis_mapy("USSR", 60, (250, 236, 220), (110, 20, 20)), ux, uy, PM + 0.01, t, 0.1, h=64, anchor=(0.5, 0.5), shadow=None,
        z=0.4)
    zawieszka(st, t, "1990", 150, 230, -0.3, dur=2.2, size=36, p=PM + 0.04, drop=360)
    granica_zsrr(st, t, km, 0.05, t_br - 0.05, t_br + 0.85)
    # Litwa: wycinek nad dziurą w czerwonym arkuszu; odrywa się na „broken away”
    lc, bc = M.srodek_litwy()
    wzor = "flaga" if t >= t_br + 0.35 else "zsrr"
    spr, (lo0, la0), r = M.litwa(wzor)
    ax = (lc - lo0) * M.C * r / spr.w
    ay = (la0 - bc) * r / spr.h
    x, y = km.xy(lc, bc)
    k_od = ease_out(pr(t, t_br, 0.35))
    unies = 14 * k_od - 4 * pr(t, t_br + 0.9, 0.4)
    sk = 1 + 0.12 * math.sin(math.pi * pr(t, t_br + 0.3, 0.3))
    rot = -6 * math.sin(math.pi * pr(t, t_br, 0.5)) * (1 - pr(t, t_br + 0.5, 0.1))
    st.put(spr, x, y - unies, P.mapa, w=spr.w / r * km.z * sk, anchor=(ax, ay), rot=rot, z=0.5,
           shadow=(2 * sz + unies * 0.4, 3 * sz + unies * 0.6, 3 * sz + unies * 0.3, 0.35 + unies / 80))
    if t >= t_br + 0.35:
        fala(st, t, x, y, t_br + 0.35, r=230, d=0.7, kolor=(1.0, 0.9, 0.5), p=PM + 0.02)
        blysk(st, x, y, PM + 0.02, t, t_br + 0.35, r=260)
        pop(st, J.napis_mapy("LITHUANIA", 34), x, y - 78 * sz - unies, PM + 0.03, t, t_br + 0.45, h=40, anchor=(0.5, 0.5), shadow=None,
            z=0.6)
    # „new country”: strzałka z Moskwy, szlaban na granicy, beczki z ropą zawracają
    gx, gy = km.xy(27.4, 54.25)
    if t >= t_new - 0.1:
        strzalka(st, t, [(mx, my), ((mx + gx) / 2, (my + gy) / 2 - 60), (gx + 30, gy - 6)], t_new - 0.1, 0.5, szer=7)
        pop(st, J.szlaban(), gx + 20, gy + 20, PM + 0.03, t, t_new + 0.25, h=50, anchor=(0.5, 1.0), z=0.7)
        tab(st, t, "BLOCKADE", gx - 70, gy + 80, t_new + 0.35, size=26)  # arkusz 1.12: na prawo zasłaniała napis „USSR”
        for i in range(3):
            u_ = pr(t, t_new + 0.2 + 0.15 * i, 0.9)
            if 0 < u_ < 1:
                tam = u_ < 0.55
                k_ = u_ / 0.55 if tam else 1 - (u_ - 0.55) / 0.45
                bx_, by_ = lerp(mx, gx + 60, k_), lerp(my, gy + 4, k_) - 40 * math.sin(math.pi * k_)
                st.put(J.beczka(), bx_ + 18 * i, by_ + 6 * i, PM + 0.02, h=30, anchor=(0.5, 1.0), rot=(1 if tam else -1) * 20 * math.sin(t * 20),
                       shadow=(2, 3, 3, 0.35), z=0.65)
    # „broke”: skarbonka i licznik kasy do zera; gag: ćma
    if t >= t_broke - 0.15:
        sx_, sy_ = x - 10, y - 120 * sz - unies
        pop(st, J.skarbonka(), sx_, sy_, PM + 0.04, t, t_broke - 0.15, h=120, anchor=(0.5, 1.0), z=0.8)
        v = licznik(st, t, sx_ + 165, sy_ - 50, t_broke, 0.7, 1000000, 0, fmt="${:,}", size=44)
        if v == 0 and t > t_broke + 0.75:
            fala(st, t, sx_ + 150, sy_ - 50, t_broke + 0.75, r=120, d=0.4, kolor=(1.0, 0.5, 0.4), p=PM + 0.05)
        if t > t_g:
            u_ = t - t_g
            st.put(J.cma(int(t * 14) % 2), sx_ + 70 * u_ + 18 * math.sin(u_ * 9), sy_ - 60 - 120 * u_, PM + 0.06, h=34, anchor=(0.5, 0.5),
                   shadow=(2, 3, 3, 0.3), z=0.9)



def _ucinek(pts, k):
    """Początek łamanej do ułamka k jej długości (i punkt końca — głowa świecącej linii)."""
    dl = [0.0]
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        dl.append(dl[-1] + math.hypot(bx - ax, by - ay))
    cel = dl[-1] * clamp(k)
    for i in range(1, len(pts)):
        if dl[i] >= cel:
            f = (cel - dl[i - 1]) / max(1e-6, dl[i] - dl[i - 1])
            g = (pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * f, pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * f)
            return pts[:i] + [g], g
    return list(pts), pts[-1]


def granica_zsrr(st, t, km, t0, t1, t_gas):
    """Reżyser 1.12: „po granicach jej leci taka biała linia glow odznaczająca granice”, a potem „skończ ją w miejscu obok
    Litwy, czyli od prawej do lewej” — od t0 do t1 z prawej (wschodnie końce granicy, za kadrem) biegną po całej granicy
    ZSRR dwie białe świecące linie z jasną głową i ogonem: północna wzdłuż Arktyki i Finlandii, południowa przez Azję
    Środkową, Kaukaz i Morze Czarne; obie kończą się na wybrzeżu Litwy, która zaraz potem się odrywa. Potem granica lekko
    pulsuje i gaśnie od t_gas (kamera nurkuje do Litwy)."""
    k = ease_out(pr(t, t0, t1 - t0))
    a = 1 - pr(t, t_gas, 0.6)
    if k <= 0 or a <= 0:
        return
    puls = 1.0 if k < 1 else 0.8 + 0.2 * math.sin((t - t1) * 9)
    ch = max(M.kontur_zsrr(), key=len)  # cały zarys; wysepki (Nowa Ziemia, Kaliningrad osobno) bez linii
    pts = [km.xy(lon, lat) for lon, lat in ch]
    sx, sy = km.xy(21.1, 55.7)  # wybrzeże Litwy: tu obie linie się kończą
    i0 = min(range(len(pts)), key=lambda i: (pts[i][0] - sx) ** 2 + (pts[i][1] - sy) ** 2)
    for droga in (pts[i0:][::-1], pts[:i0 + 1]):
        if len(droga) < 2:
            continue
        cut, (hx, hy) = _ucinek(droga, k)
        if len(cut) < 2:
            continue
        for wd, al in ((26.0, 0.08), (15.0, 0.16), (8.0, 0.35), (4.2, 1.0)):  # poświata pod jasną kreską
            st.line(cut, PM + 0.015, width=wd, color=(255, 255, 248), alpha=al * a * puls, z=0.35)
        if k < 1:  # głowa i świecący ogon (kilka rozbłysków wzdłuż ostatnich 260 px drogi)
            st.put(J.glow(), hx, hy, PM + 0.02, w=150, anchor=(0.5, 0.5), mode="add", alpha=a, tint=(1.0, 1.0, 0.95), shadow=None, z=0.37)
            dl = 0.0
            for (ax, ay), (bx, by) in zip(cut[::-1], cut[-2::-1]):
                dl += math.hypot(bx - ax, by - ay)
                if dl > 260:
                    break
                if int(dl) % 40 < math.hypot(bx - ax, by - ay) + 1:
                    st.put(J.glow(), bx, by, PM + 0.02, w=70, anchor=(0.5, 0.5), mode="add", alpha=0.5 * a * (1 - dl / 260),
                           tint=(1.0, 1.0, 0.95), shadow=None, z=0.36)


# ---------- 4. San Francisco: gwiazda NBA puka do drzwi ----------

ULICA_TOP = 640.0  # górna krawędź arkusza ulicy (w=1800, środek x 360)


def chodnik(x):
    """Wysokość chodnika (y stóp) na stromej ulicy w punkcie x — ulica idzie pod górę w prawo (arkusz ulicy: w 2400,
    lewa krawędź x −540, górna y ULICA_TOP − 40; chodnik na arkuszu od (0, 260) do (1800, 20) → skala 4/3)."""
    sk = 2400 / 1800
    return ULICA_TOP - 40 + (260 - (x + 540) / sk * 240 / 1800) * sk


DOMY = [(60, 0), (400, 1), (740, 2), (1080, 3)]  # (x środka domu, wariant)
DOM_W = 340.0  # szerokość domu w kadrze wzorcowym (arkusz 240 px → skala 1,417)
DOM_S = DOM_W / 240


def _san_francisco(st, t, tramwaj_k=None):
    st.put(J.niebo("rano"), J.CX, 560, 0.14, w=1500, anchor=(0.5, 0.5), shadow=None)
    st.put(J.wzgorze(31, (120, 150, 110), w=1800, h=380, base=170, amp=60), J.CX, 620, 0.3, w=1800, anchor=(0.5, 1.0), shadow=None, haze=0.3)
    st.put(J.golden_gate(), 330, 520, 0.33, w=820, anchor=(0.5, 1.0), shadow=None, haze=0.35)
    for i, (x, y, w_) in enumerate(((120, 470, 300), (520, 440, 280), (330, 500, 260))):  # mgła nad zatoką
        Z0.hang(st, J.chmura(5 + i), x + 14 * noise(t, 70 + i, 0.1), y, 0.36, 1.0, t, 71 + i, w=w_, sway=0.4, strings=(0.3, 0.7),
                blur=2.0, alpha=0.75, shadow=None)
    for x, v in DOMY:
        st.put(J.dom_wiktorianski(v), x, chodnik(x) + 4, 0.78, w=DOM_W, anchor=(0.5, 1.0), shadow=(3, 5, 6, 0.3), z=-0.2)
    st.put(J.stroma_ulica(), J.CX + 300, ULICA_TOP - 40, 0.79, w=2400, anchor=(0.5, 0.0), shadow=None, z=-0.3)


def sasiad_w_oknie(st, t, xh, u0=80, v0=160):
    """Reżyser 1.12: „w jednej z tych szyb u góry zrób na czarno, że ktoś jest w tym oknie i macha” — górne okno domu
    (szyba u0..u0+26, v0..v0+40 arkusza 240 × 440) robi się ciemne, w nim sąsiadka macha ręką."""
    base = chodnik(xh) + 4
    x0, y0 = xh + (u0 - 120) * DOM_S, base - (440 - v0) * DOM_S
    x1, y1 = xh + (u0 + 26 - 120) * DOM_S, base - (440 - v0 - 40) * DOM_S
    cx = (x0 + x1) / 2
    st.put(J.okno_ciemne(), cx, (y0 + y1) / 2, 0.78, w=x1 - x0, h=y1 - y0, anchor=(0.5, 0.5), shadow=None, z=-0.19)
    hb = (y1 - y0) * 0.75
    s_ = hb / 60
    kol = 1.5 * math.sin(t * 2.3)  # lekko się kołysze
    st.put(J.sasiad(), cx - 3, y1, 0.78, h=hb, anchor=(0.5, 1.0), rot=kol, shadow=None, z=-0.18)
    st.put(J.sasiad_reka(), cx - 3 + 15 * s_, y1 - 16 * s_, 0.78, h=34 * s_, anchor=(0.5, 1.0), rot=8 + 28 * math.sin(t * 11),
           shadow=None, z=-0.17)


def okno_xy(xh, u0=80, v0=160):
    """Szyba okna domu (u0..u0+26, v0..v0+40 arkusza 240 × 440) w kadrze: (x0, y0, x1, y1)."""
    base = chodnik(xh) + 4
    return xh + (u0 - 120) * DOM_S, base - (440 - v0) * DOM_S, xh + (u0 + 26 - 120) * DOM_S, base - (440 - v0 - 40) * DOM_S


def pilka_z_okna(st, t, xh, t_pop, t_rzut, t_traf, cel, przed=False):
    """Reżyser 1.12: „jak podchodzi do następnego okna, to ktoś mu zrzuca piłkę na głowę z tego żółtego” — górne okno
    żółtego domu jest ciemne, w t_pop wynurza się chłopak z piłką na parapecie, w t_rzut podrzuca ją łukiem na czubek
    głowy `cel` (trafia w t_traf), piłka odbija się w dół ulicy. przed=False rysuje okno i chłopaka, True — lecącą piłkę."""
    x0, y0, x1, y1 = okno_xy(xh)
    cx = (x0 + x1) / 2
    R = 15.0
    if not przed:
        st.put(J.okno_ciemne(), cx, (y0 + y1) / 2, 0.78, w=x1 - x0, h=y1 - y0, anchor=(0.5, 0.5), shadow=None, z=-0.19)
        k = ease_out(pr(t, t_pop, 0.25))
        if k > 0:
            st.put(J.chlopak(), cx + 2, y1, 0.78, h=(y1 - y0) * 0.75, sy=max(0.05, k), anchor=(0.5, 1.0), shadow=None, z=-0.18)
            if t < t_rzut:  # piłka w rękach na parapecie
                st.put(J.pilka(), cx + 2, y1 - R * 0.6 - 4 * (1 - k), 0.78, h=2 * R, anchor=(0.5, 0.5), rot=0, shadow=None, z=-0.16)
        return
    if t_rzut <= t < t_traf:  # łuk z parapetu na czubek głowy
        u_ = pr(t, t_rzut, t_traf - t_rzut)
        px = lerp(cx + 2, cel[0], u_)
        py = lerp(y1 - R * 0.6, cel[1] - R, u_) - 90 * 4 * u_ * (1 - u_)
        st.put(J.pilka(), px, py, 0.8, h=2 * R, anchor=(0.5, 0.5), rot=t * 400, shadow=(2, 3, 4, 0.3), z=0.35)
    elif t_traf <= t < t_traf + 1.2:  # odbicie od głowy w dół ulicy (w lewo), za kadr
        u_ = t - t_traf
        px = cel[0] - 230 * u_
        py = cel[1] - R - 360 * u_ + 1800 * u_ * u_ / 2
        dol = chodnik(px) - R
        if py > dol:  # odbija się od chodnika
            py = dol - abs(math.sin(u_ * 9)) * 60 * max(0.0, 1 - u_)
        st.put(J.pilka(), px, py, 0.8, h=2 * R, anchor=(0.5, 0.5), rot=-t * 500, shadow=(2, 3, 4, 0.3), z=0.35)


def drzwi(st, t, xd, kolor, t_otw, d=0.5):
    """Drzwi domu na zawiasie: otwierają się w t_otw (skala w poziomie maleje), po d s trzaskają z drżeniem."""
    k = math.sin(math.pi * pr(t, t_otw, d))
    yb = chodnik(xd + 35) + 4  # xd — środek domu przesunięty do drzwi; chodnik liczony pod środkiem domu
    x0 = xd - (120 - 64) * DOM_S
    st.put(J.drzwi_domu(kolor), x0, yb - (440 - 290) * DOM_S, 0.785, h=130 * DOM_S, anchor=(0.0, 0.0), sx=max(0.08, 1 - 0.85 * k),
           rot=1.5 * math.sin(t * 60) * pr(t, t_otw + d, 0.01) * (1 - pr(t, t_otw + d + 0.05, 0.2)), shadow=(2, 3, 3, 0.3), z=0.1)
    return x0 + 31 * DOM_S, yb - 100 * DOM_S


def s_drzwi(st, t, T):
    """Elementy (opis + kwestia): przejście — przetarcie w bok z mapy (render) · stroma ulica San Francisco pod górę,
    cztery wiktoriańskie domy w pastelach, w tle Golden Gate we mgle · w ciemnym górnym oknie drugiego domu sąsiadka
    przez całe ujęcie macha ręką (reżyser 1.12) · od lewej pod górę wchodzi bardzo wysoki Šarūnas
    Marčiulionis w dresie Litwy, z teczką · „NBA star” — podpis „MARČIULIONIS · NBA STAR” nad głową · „knocking” — puka do
    pierwszych drzwi: drzwi się otwierają i trzaskają, „NO!” · „doors” — przebieżka ze smugą pod górę do drugiego domu ·
    „San Francisco” — za nim przejeżdża tramwaj linowy (dzwonek); puka do drugich drzwi — wylatuje kot, „NOPE!” (reżyser
    2.12: chód równym tempem między domami, pierwsze pukanie już na „NBA”, drugie na „knocking on doors”) · GAG po
    kwestii (reżyser 1.12): przebieżka pod żółty dom, w ciemnym górnym oknie wynurza się chłopak i zrzuca mu piłkę łukiem
    na głowę — błysk, piłka odbija się w dół ulicy, Marčiulionis odchyla się, gwiazdki, „OUCH!”."""
    t_nba, t_kn, t_dr, t_san = sl("star"), sl("knocking"), sl("doors"), sl("San")
    t_g = po_kw(0.0)
    # trasa: wejście, drzwi 1, 2, 3, 4 (x drzwi = x domu − 21)
    D = [x - 35 for x, _ in DOMY]  # środek drzwi
    # reżyser 2.12: „do pierwszego domku idzie bardzo wolno, a do następnych mega szybko… rozłóż po równo” — chód równym
    # tempem (ok. 260–380 px/s na każdym odcinku zamiast 45 i 1500): wchodzi z lewej, puka do pierwszych drzwi na „NBA”,
    # do drugich na „knocking on doors”, pod żółty dom dochodzi na końcu kwestii
    T_K1 = t_nba - 0.6                      # pukanie do pierwszych drzwi
    T_K2 = t_kn + 0.25                      # pukanie do drugich drzwi
    przystanki = [(0.0, -300), (T_K1 - 0.2, D[0] - 70), (T_K1 + 0.5, D[0] - 70), (T_K2 - 0.2, D[1] - 70), (T_K2 + 0.45, D[1] - 70),
                  (t_g - 0.1, D[2] - 8), (99.0, D[2] - 8)]  # na końcu pod oknem żółtego domu
    for (ta, xa), (tb, xb) in zip(przystanki, przystanki[1:]):
        if ta <= t < tb:
            x = lerp(xa, xb, ease(pr(t, ta, tb - ta)))
            idzie = abs(xb - xa) > 1
            break
    # smuga przy przebieżkach (dom w 0,3 s)
    smuga_x = []
    for (ta, xa), (tb, xb) in zip(przystanki[1:], przystanki[2:]):
        if ta <= t < tb and abs(xb - xa) > 1 and tb - ta < 0.7:
            smuga_x = [lerp(xa, xb, ease(pr(t - dt, ta, tb - ta))) for dt in (0.08, 0.05, 0.025)]
    # kamera prowadzi Marčiulionisa (patrzy trochę przed niego, pod górę)
    kam(st, t, T, x + 150, chodnik(x) - 230, 1.0, side=1, drift=0.5)
    swiatlo(st, t, (1.03, 1.0, 0.95))
    _san_francisco(st, t)
    sasiad_w_oknie(st, t, DOMY[1][0])  # sąsiadka macha z górnego okna drugiego domu (widać ją od wejścia do drugich drzwi)
    # gag po kwestii: chłopak z górnego okna żółtego domu zrzuca piłkę na głowę (reżyser 1.12, zamiast uderzenia w nadproże)
    xf = D[2] - 8
    cel = glowa("marciulionis", xf, chodnik(xf) + 4, 300, 1)
    t_traf = t_g + 0.1
    T_RZUT = t_traf - 0.45
    pilka_z_okna(st, t, DOMY[2][0], t_g - 0.75, T_RZUT, t_traf, cel)
    # tramwaj linowy na „San Francisco” — z prawej w lewo, w dół ulicy, z tyłu (za Marčiulionisem)
    u_ = pr(t, t_san - 0.2, 1.3)
    if 0 < u_ < 1:
        tx = lerp(x + 600, x - 500, u_)
        st.put(J.tramwaj(), tx, chodnik(tx) + 60, 0.795, w=320, anchor=(0.5, 1.0), rot=-10.0, shadow=(3, 5, 6, 0.3), z=-0.1)
        # bez tabliczki „DING DING!” (dzwonek słychać): przy szybkim rytmie drzwi tabliczki nachodziły na siebie
    # drzwi
    kol = [(110, 60, 50), (60, 80, 120), (90, 110, 70), (120, 50, 70)]
    # 1.12: dwoje drzwi w kwestii (słowa co ok. 0,5 s nie mieszczą trzech) i trzecie po kwestii
    d1 = drzwi(st, t, DOMY[0][0], kol[0], T_K1 + 0.05, d=0.4)
    d3 = drzwi(st, t, DOMY[1][0], kol[1], T_K2 + 0.05, d=0.5)
    drzwi(st, t, DOMY[2][0], kol[2], 99.0)
    drzwi(st, t, DOMY[3][0], kol[3], 99.0)
    # okrzyki zza drzwi na wysokości drzwi (nad głową stoi podpis — arkusz 1.12: „NO!” nachodziło na podpis)
    tab(st, t, "NO!", d1[0] + 10, d1[1] - 10, T_K1 + 0.15, dur=0.5, size=34, klamra=False)
    tab(st, t, "NOPE!", d3[0] + 20, d3[1] - 10, T_K2 + 0.25, dur=0.55, size=30, klamra=False)
    if T_K2 + 0.1 <= t < T_K2 + 0.95:  # kot wylatuje z drugich drzwi
        u_ = pr(t, T_K2 + 0.1, 0.85)
        st.put(J.kot(), d3[0] - 300 * u_, d3[1] - 220 * math.sin(math.pi * u_) + 60 * u_, 0.82, h=50, anchor=(0.5, 0.5),
               rot=-300 * u_, shadow=(2, 3, 3, 0.3), z=0.6)
    # Marčiulionis: idzie pod górę, puka (ręka), na końcu dostaje piłką w głowę pod oknem żółtego domu
    y = chodnik(x) + 4
    puka = any(tk - 0.2 <= t < tk + 0.05 for tk in (T_K1, T_K2))
    rece = (100 + 25 * math.sin(t * 30), 8) if puka else ((20 + 18 * math.sin(t * 9), 10) if idzie else (8, 6))
    uderz = pr(t, t_traf, 0.25)
    lean = (6 if idzie else 0) - 14 * math.sin(math.pi * min(1.0, uderz * 1.5)) * (uderz > 0)
    for xe in smuga_x:
        lalka(st, t, "marciulionis", xe, chodnik(xe) + 4, h=300, p=0.8, flip=1, alpha=0.2, shadow=None, z=0.28)
    lalka(st, t, "marciulionis", x, y, h=300, p=0.8, flip=1, rece=rece, lean=lean, hop=8 if idzie else 0, gwiazdki=1.0 if t > t_g + 0.25 else 0.0,
          trzyma_tyl=(J.teczka(), 46, (0.5, 0.1), 0, False), z=0.3)
    gx, gy = glowa("marciulionis", x, y, 300, 1)
    pilka_z_okna(st, t, DOMY[2][0], t_g - 0.75, T_RZUT, t_traf, cel, przed=True)
    if t_traf <= t < t_traf + 0.5:
        blysk(st, cel[0], cel[1] - 8, 0.81, t, t_traf, r=120)
    # podpis nad głową, do pierwszego pukania (arkusz 1.12: był ucięty prawą krawędzią kadru)
    # od wejścia do odejścia od pierwszych drzwi — razem z „NBA star” w kwestii (reżyser 2.12: równe tempo, podpis wcześniej)
    tab(st, t, "MARČIULIONIS · NBA STAR", x + 40, gy - 50, 0.25, dur=max(0.8, T_K1 + 0.45 - 0.25), size=22, klamra=False)
    if t > t_g + 0.1:
        tab(st, t, "OUCH!", gx + 40, gy - 50, t_g + 0.2, size=28, klamra=False)


# ---------- 5. Garaż: Grateful Dead próbują ----------

MUZYCY = [("muzyk2", 250, 1), ("muzyk1", 360, 2), ("muzyk3", 470, 0), ("muzyk4", 575, 3)]


TALERZ = (418, 560)  # duży crash na wysokim statywie nad głowami zespołu


def _garaz_srodek(st, t, k_swiatla=1.0, t_talerz=None):
    """Wnętrze garażu: ciemna ściana, wzmacniacze, perkusja z dużym talerzem crash nad głowami zespołu, kolorowe
    światła. t_talerz — chwila uderzenia w talerz (reżyser 1.12: „i pierdolnij w talerz z perkusji”): pałeczka zza
    zespołu wali w talerz, talerz się chybocze, błysk i fala."""
    st.put(J.niebo("wnetrze"), J.CX, 560, 0.14, w=1500, anchor=(0.5, 0.5), shadow=None, tint=(0.5, 0.45, 0.55))
    st.put(J.wzmacniacz(), 180, 880, 0.74, h=150, anchor=(0.5, 1.0), shadow=(3, 5, 6, 0.3))
    st.put(J.wzmacniacz(), 640, 880, 0.74, h=150, anchor=(0.5, 1.0), shadow=(3, 5, 6, 0.3))
    st.put(J.perkusja(), 420, 850, 0.745, h=150, anchor=(0.5, 1.0), shadow=(3, 5, 6, 0.3))
    tx, ty = TALERZ
    st.line([(tx, ty + 6), (tx, 850)], 0.744, width=3.0, color=(150, 150, 156), alpha=1.0, z=-0.1)  # statyw
    rot, sy = 0.0, 1.0
    if t_talerz is not None and t >= t_talerz:
        u = t - t_talerz
        rot = 22 * math.exp(-u * 3.5) * math.sin(u * 38)
        sy = 1 + 0.5 * math.exp(-u * 4) * abs(math.sin(u * 38))
    st.put(J.talerz_crash(), tx, ty, 0.744, w=120, anchor=(0.5, 0.5), rot=rot, sy=sy, shadow=(2, 3, 4, 0.3), z=-0.05)
    if t_talerz is not None:
        # pałeczka zza zespołu: zamach w górę, uderzenie w krawędź talerza, odbicie i znika
        k_z = pr(t, t_talerz - 0.3, 0.3)
        k_o = pr(t, t_talerz, 0.35)
        if 0 < k_z and k_o < 1:
            ang = lerp(55, -38, ease(k_z) ** 2) + 30 * math.sin(math.pi * k_o)
            st.put(J.paleczka(), 486, 700, 0.75, h=120, anchor=(0.5, 1.0), rot=ang, shadow=(2, 3, 3, 0.3), z=0.1)
        if t_talerz <= t < t_talerz + 0.8:
            blysk(st, tx + 50, ty, 0.75, t, t_talerz, r=260, kolor=(1.0, 0.92, 0.6))
            fala(st, t, tx, ty, t_talerz, r=260, d=0.6, kolor=(1.0, 0.85, 0.4), p=0.75)
            iskra(st, t, tx + 40, ty - 6, 40, 0.75, 0.2, faza=0.0, okres=0.6)
    for i, (x, kol) in enumerate(((220, (1.0, 0.3, 0.3)), (420, (0.3, 0.5, 1.0)), (600, (1.0, 0.85, 0.3)))):
        st.put(J.glow(), x, 520, 0.6, w=420, anchor=(0.5, 0.5), mode="add", alpha=k_swiatla * (0.35 + 0.15 * math.sin(t * 6 + i * 2)),
               tint=kol, shadow=None)
    st.put(J.posadzka_garazu(), J.CX, 880, 0.75, w=2200, anchor=(0.5, 0.0), shadow=None, z=-0.5)


def zespol(st, t, gra=True, h=270, wybrany=None):
    """Czterej muzycy z gitarami: kołyszą głowami w rytmie, z gitar wylatują nuty."""
    for i, (key, x, g) in enumerate(MUZYCY):
        rytm = math.sin(t * 2 * math.pi * 160 / 60 / 2 + i * 0.5)  # machanie głową w rytm metalu (160 uderzeń/min, co dwa)
        lalka(st, t, key, x, 880, h=h, p=0.76, flip=-1 if x > 420 else 1, lean=8 * rytm if gra else 0,
              rece=(40 + 8 * rytm, 60), trzyma=(J.gitara(g), h * 0.42, (0.5, 0.3), -60, False), z=0.2 + 0.01 * i, seed=80 + i)
        if gra:
            for j in range(2):
                u_ = ((t * 0.8 + i * 0.27 + j * 0.5) % 1.0)
                st.put(J.nuta(i + j), x + 40 * math.sin(u_ * 5 + i) + 30, 700 - 260 * u_, 0.77, h=34, anchor=(0.5, 0.5),
                       alpha=min(1.0, u_ * 5) * (1 - u_), rot=20 * math.sin(u_ * 7), shadow=None, z=0.5)


def s_garaz(st, t, T):
    """Elementy: brama garażu z cegły, Marčiulionis puka · „garage door” — brama rolowana jedzie w górę, w środku czterech
    długowłosych muzyków z gitarami, perkusja, wzmacniacze, kolorowe światła · „Grateful Dead” — podpis „GRATEFUL DEAD”,
    nuty wylatują z gitar · „rehearsing” — grają, siwobrody muzyk macha „COME IN!”; na końcu słowa pałeczka zza zespołu
    wali w duży talerz crash nad głowami (talerz się chybocze, błysk, fala, kamera drży; reżyser 1.12) · GAG od końca
    kwestii: Marčiulionis
    szepcze do widza dymkiem „THESE GUYS? FAMOUS?” (wspomnienie Donniego Nelsona, NBC 2012: nie wyglądali na sławnych)."""
    t_gar, t_gd, t_reh = sl("garage"), sl("Grateful"), sl("rehearsing")
    t_g = po_kw(0.0)
    # 1.12: dymek krótszy (3 słowa) i od końca „rehearsing” — ok. 1,5 s na przeczytanie (Wytyczne: 0,25 s na słowo + 0,8 s)
    t_dym = min(t_g + 0.05, sl("rehearsing", koniec=True) + 0.05)
    t_tal = sl("rehearsing", koniec=True) - 0.05  # reżyser 1.12: uderzenie w talerz na końcu kwestii (lektor cichnie)
    drz = 6 * math.exp(-max(0.0, t - t_tal) * 6) * math.sin((t - t_tal) * 50) if t >= t_tal else 0.0  # kamera drży od uderzenia
    kam(st, t, T, 400, 640, 1.02, m1=1.1, y1=650, side=1, dx0=drz, dy0=drz * 0.6)
    swiatlo(st, t, (1.0, 0.97, 0.95))
    _garaz_srodek(st, t, ease(pr(t, t_gar + 0.3, 0.6)), t_talerz=t_tal)
    zespol(st, t, gra=t > t_gar + 0.3)
    k_b = ease(pr(t, t_gar - 0.05, 0.8))  # brama rolowana jedzie w górę
    st.put(J.garaz(), 400, 300, 0.78, w=720, anchor=(0.5, 0.0), shadow=None, z=0.3)
    if k_b < 1:
        st.put(J.brama_rolowana(), 400, 420 - 440 * k_b, 0.779, w=480, anchor=(0.5, 0.0), shadow=None, z=0.25)
    zawieszka(st, t, "GRATEFUL DEAD", 420, 160, t_gd - 0.5, size=30, p=0.86, drop=320)
    if t > t_reh - 0.1:
        tab(st, t, "COME IN!", 380, 470, t_reh - 0.05, dur=0.6, size=26)
    # Marčiulionis przed garażem (z lewej)
    puka = t_gar - 0.7 <= t < t_gar - 0.05
    lalka(st, t, "marciulionis", 125, 905, h=360, p=0.82, flip=1, rece=((100 + 25 * math.sin(t * 30)) if puka else 10, 8),
          lean=-4 * pr(t, t_dym, 0.3), z=0.6, trzyma_tyl=(J.teczka(), 50, (0.5, 0.1), 0, False))
    if t > t_dym:
        gx, gy = glowa("marciulionis", 125, 905, 360, 1)
        dymek(st, t, "THESE GUYS? FAMOUS?", gx + 10, gy + 40, t_dym, strona=1, size=32, maks_w=330)


# ---------- 6. Czek i licencja na koszulki ----------

def s_czek(st, t, T):
    """Elementy: wnętrze garażu z bliska (wzmacniacz, perkusja, światła) · siwobrody muzyk i Marčiulionis naprzeciw siebie
    · „wrote a check” — muzyk wypisuje czek: czek wyskakuje w jego dłoni, licznik „$5,000”, czek przechodzi z dłoni do dłoni
    · „sell its shirts” — z góry spada karton, wyskakują z niego koszulki tie-dye, tabliczka „LICENSE TO SELL” · GAG po
    kwestii: czek robi się tie-dye, Marčiulionis podnosi go do światła, „?”."""
    t_ch, t_sell, t_sh = sl("check"), sl("sell"), sl("shirts")  # „signed a check”
    t_g = po_kw(0.0)
    kam(st, t, T, 375, 740, 1.42, m1=1.52, y1=745, side=-1)  # bliżej: postacie od kolan w górę, nad napisami
    swiatlo(st, t, (1.0, 0.97, 0.95))
    _garaz_srodek(st, t)
    podaje = pr(t, t_ch + 0.6, 0.5)
    tie = t > t_g - 0.15  # 1.12: gag wcześniej — po kwestii zostaje 0,8 s
    # siwobrody muzyk (prawa) i Marčiulionis (lewa)
    lalka(st, t, "muzyk1", 520, 905, h=330, p=0.8, flip=-1, rece=(lerp(30, 95, ease(pr(t, t_ch - 0.3, 0.3))) if podaje < 1 else 20, 6),
          trzyma=(J.czek(lustro=True), 80, (0.5, 0.5), 0, False) if t_ch - 0.1 <= t < t_ch + 0.6 + 0.25 else None, z=0.3, mowi=1.0 if t < t_ch + 0.5 else 0)
    podniesienie = ease(pr(t, t_g - 0.1, 0.35))
    lalka(st, t, "marciulionis", 220, 905, h=360, p=0.8, flip=1,
          rece=(lerp(lerp(20, 95, ease(pr(t, t_ch + 0.5, 0.3))), 128, podniesienie) if t >= t_ch + 0.5 else 10, 8),  # czek przy głowie, w kadrze
          trzyma=(J.czek(tie), 80, (0.5, 0.5), 0, False) if t >= t_ch + 0.6 + 0.25 else None, z=0.31)
    if t_ch + 0.1 <= t:
        mx, my = dlon("muzyk1", 520, 905, 330, -1, 95, "przod", t)
        if t < t_ch + 0.85:
            licznik(st, t, mx, my - 70, t_ch + 0.15, 0.5, 0, 5000, fmt="${:,}", size=34)
        else:
            hx, hy = dlon("marciulionis", 220, 905, 360, 1, lerp(95, 128, podniesienie), "przod", t)
            if t < t_g:
                tab(st, t, "$5,000", hx, hy - 80, t_ch + 0.85, dur=max(0.4, t_sh - t_ch - 0.95), size=28)
    # karton z koszulkami
    if t >= t_sell - 0.4:
        kb = pr(t, t_sell - 0.4, 0.45)
        ky = lerp(-200, 905, back(kb, 1.1) if kb < 1 else 1.0)
        st.put(J.karton(), 380, ky, 0.81, h=110, anchor=(0.5, 1.0), shadow=(3, 5, 6, 0.35), z=0.4)
        for i in range(3):
            pop(st, J.koszulka_tie(i), 330 + 50 * i, 905 - 120 - 18 * i, 0.815, t, t_sh + 0.08 * i, h=90, anchor=(0.5, 1.0),
                rot=(-12 + 12 * i), z=0.35)
        tab(st, t, "LICENSE TO SELL", 380, 560, t_sh + 0.2, dur=max(0.6, t_g - t_sh), size=26)
    if tie:
        tab(st, t, "?", 330, 430, t_g + 0.1, size=40)


# ---------- 7. Stragan w Barcelonie ----------

SZNUR = [(80, 360), (640, 360)]


def _barcelona(st, t):
    st.put(J.niebo("dzien"), J.CX, 560, 0.14, w=1500, anchor=(0.5, 0.5), shadow=None)
    Z0.hang(st, J.slonce((250, 210, 90)), 600, 200, 0.17, 1.0, t, 4, h=100, drop=400, shadow=(4, 6, 8, 0.3))
    st.put(J.sagrada(), 560, 720, 0.3, h=420, anchor=(0.5, 1.0), shadow=None, haze=0.25)
    st.put(J.wzgorze(41, (200, 180, 140), w=1800, h=300, base=150, amp=30), J.CX, 760, 0.4, w=1800, anchor=(0.5, 1.0), shadow=None, haze=0.2)
    for i, x in enumerate((20, 700)):
        st.put(J.palma(i), x, 900, 0.7, h=520, anchor=(0.5, 1.0), rot=1.5 * noise(t, 40 + i, 0.4), shadow=(4, 6, 8, 0.3))
    st.put(J.pole((214, 196, 160)), J.CX, 880, 0.72, w=1800, anchor=(0.5, 0.0), shadow=(0, -4, 8, 0.3))
    st.put(J.stragan(), J.CX, 900, 0.74, w=520, anchor=(0.5, 1.0), shadow=(3, 5, 6, 0.35))
    for x in (80, 640):
        st.put(J.maszt(), x, 900, 0.75, h=560, anchor=(0.5, 1.0), shadow=(2, 3, 4, 0.3))
    st.line(SZNUR, 0.76, width=2.0, color=(240, 236, 220), alpha=0.9)


def s_koszulki(st, t, T):
    """Elementy: przejście — spalenie papieru z garażu (render) · Barcelona w słońcu: Sagrada Família, palmy, stragan
    z markizą, sznurek między masztami · „Tie-dye” — na sznurek zjeżdżają po kolei koszulki tie-dye · „Lithuania's colors”
    — pierścień światła w barwach Litwy · „slam-dunking skeleton” — środkowa koszulka rośnie, wyskakuje z niej wielki
    kościotrup i wsadza piłkę do kosza · „Fans” — z obu stron wbiegają kibice i zdejmują koszulki ze sznurka, licznik
    „20,000 SOLD” · GAG po kwestii: kibic w koszulce USA obraca się jak kartka i stoi w tie-dye, „DREAM TEAM WHO?”."""
    t_td, t_col, t_sk, t_fan = sl("Tie"), sl("colors"), sl("skeleton"), sl("Fans")
    t_g = po_kw(0.0)
    kam(st, t, T, 360, 640, 1.06, x1=360, y1=650, m1=1.14, side=1)
    swiatlo(st, t, (1.05, 1.0, 0.92))
    _barcelona(st, t)
    xs = [140, 250, 360, 470, 580]
    kibice = [("kibic1", -80, 140), ("kibic2", 800, 580), ("kibic3", -100, 250)]
    zabrane = {}
    for i, x in enumerate(xs):  # która koszulka kiedy zdjęta i przez kogo
        if i in (0, 4, 1):
            zabrane[i] = t_fan + 0.45 + 0.25 * (0 if i == 0 else 1 if i == 4 else 2)
    for i, x in enumerate(xs):
        t0 = t_td - 0.1 + 0.12 * i
        if t < t0:
            continue
        kz = pr(t, t0, 0.5)
        if i in zabrane and t > zabrane[i]:
            continue
        sk = 1.0
        if i == 2:
            sk = 1 + 0.6 * math.sin(math.pi * pr(t, t_sk - 0.2, 0.9))
        st.line([(x, 360), (x, 360 - (1 - back(kz, 1.1)) * 300)], 0.77, width=1.1, color=(70, 56, 44), alpha=0.5)
        st.put(J.koszulka_tie(i), x, 362 - (1 - back(kz, 1.1)) * 300, 0.77, h=100 * sk, anchor=(0.5, 0.0), rot=3 * math.sin(t * 3 + i),
               shadow=(3, 5, 5, 0.35), z=0.2)
    if t_col - 0.05 <= t < t_col + 0.8:
        for j, c in enumerate(BARWY_LT):
            fala(st, t, 360, 420, t_col + 0.15 * j, r=320, d=0.6, kolor=c, p=0.8)
    # kościotrup wyskakuje z koszulki i wsadza piłkę do kosza na maszcie
    if t_sk - 0.1 <= t < t_fan + 0.2:
        k_up = ease(pr(t, t_sk - 0.1, 0.3)) * (1 - ease(pr(t, t_fan - 0.2, 0.3)))
        st.put(J.kosciotrup(), 360, 900 - 160 * k_up + (1 - k_up) * 300, 0.79, h=330, anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.35), z=0.3,
               alpha=min(1.0, k_up * 3))
        Z0.hang(st, J.kosz(), 520, 470, 0.79, pr(t, t_sk - 0.4, 0.5), t, 9, drop=300, sway=0.5, h=120, strings=(0.2, 0.8))
        kp = pr(t, t_sk + 0.25, 0.4)
        px, py = lerp(430, 520, kp), lerp(580, 470 + 81, kp) - 60 * math.sin(math.pi * kp)
        st.put(J.pilka(), px, py, 0.795, h=38, anchor=(0.5, 0.5), rot=t * 300, shadow=(2, 3, 4, 0.3), z=0.35)
        if kp >= 1:
            fala(st, t, 520, 551, t_sk + 0.65, r=140, d=0.5, kolor=BARWY_LT[0], p=0.8)
    # kibice: wbiegają, sięgają po koszulki
    for j, (key, x0, xk) in enumerate(kibice):
        k_in = ease(pr(t, t_fan - 0.1 + 0.12 * j, 0.5))
        if k_in <= 0:
            continue
        x = lerp(x0, xk, k_in)
        siega = t > t_fan + 0.3 + 0.25 * j
        if key == "kibic3":
            k_obr = pr(t, t_fan + 0.55, 0.4)  # 1.12: gag w „couldn't get enough”, żeby „DREAM TEAM WHO?” stało ok. 1,5 s
            key = "kibic3_tie" if k_obr >= 0.5 else "kibic3"
            fl = max(0.05, abs(math.cos(math.pi * k_obr))) if 0 < k_obr < 1 else 1.0
        else:
            fl = 1 if x0 < 360 else -1
        lalka(st, t, key, x, 905, h=300, p=0.81, flip=fl, rece=(150 if siega else 20, 10), hop=8 if 0 < k_in < 1 else 0, z=0.5 + 0.01 * j,
              seed=90 + j)
    licznik(st, t, 360, 270, t_fan + 0.4, 1.2, 0, 20000, fmt="{:,} SOLD", size=44)
    if t > t_fan + 0.8:
        tab(st, t, "DREAM TEAM WHO?", 300, 480, t_fan + 0.85, size=26)


# ---------- 8. Półfinał: Dream Team ----------

PARKIET_KOLOR, PARKIET_Y, PARKIET_W = (196, 150, 96), 860, 2200


def _boisko(st, t, p=0.76):
    """Hala z boku boiska. p — plan parkietu (półfinał: 0,8, ten sam co lalki, żeby łatka parkietu zasłaniała wbitego)."""
    st.put(J.hala_tlo(), J.CX, 560, 0.14, w=1500, anchor=(0.5, 0.5), shadow=None)
    st.put(J.parkiet_boiska(PARKIET_KOLOR), J.CX, PARKIET_Y, p, w=PARKIET_W, anchor=(0.5, 0.0), shadow=None, z=-0.5)
    st.put(J.kosz_stojak(), 640, 905, p if p >= 0.8 else 0.77, h=560, anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.35), z=-0.2)


def latka_parkietu(st, x0, x1, y0, y1, p, z):
    """Kawałek parkietu (z tego samego arkusza, na tym samym planie) przed postacią: zasłania to, co jest „pod podłogą”."""
    k = PARKIET_W / 1800
    u0, u1 = int(900 + (x0 - J.CX) / k), int(math.ceil(900 + (x1 - J.CX) / k))
    v0, v1 = int((y0 - PARKIET_Y) / k), int(math.ceil((y1 - PARKIET_Y) / k))
    st.put(J.latka_parkietu(PARKIET_KOLOR, u0, v0, u1, min(420, v1)), J.CX + (u0 - 900) * k, PARKIET_Y + v0 * k, p, w=(u1 - u0) * k,
           anchor=(0.0, 0.0), shadow=None, z=z)


def tablica(st, t, gora, dol, t0, x=300, y=150, kolor=(250, 200, 60)):
    Z0.hang(st, J.tablica_wynikow(gora, dol, kolor), x, y, 0.84, pr(t, t0, 0.7), t, 31, drop=380, sway=0.5, h=150, strings=(0.2, 0.8),
            shadow=(4, 6, 8, 0.35))


def s_polfinal(st, t, T):
    """Elementy: przejście — pierścień światła (render) · hala z boku boiska: trybuny, parkiet, kosz na stojaku · „semifinal”
    — zjeżdża tablica „SEMIFINAL · USA – LTU” · mały Litwin z piłką robi mini dwutakt, wyskakuje i rzuca łukiem do kosza,
    piłka przez siatkę, fala, „+2” (reżyser 1.12) · „Dream Team” — wchodzi trzech ogromnych Amerykanów
    w białych strojach „USA”, gwiazdki nad nimi · „crushed” — tablica przeskakuje na „127–76”, najbliższy z Dream Teamu
    bierze zamach i wali Litwina z góry w głowę: Litwin wbity w parkiet po szyję, drzazgi, błysk, X na oczach, gwiazdki
    (reżyser 1.12) · GAG po kwestii: kamera najeżdża na Litwina (Gemini 1.12: ginął przy olbrzymach), wyskakuje z dziury
    i się otrzepuje, „*DUSTS OFF*”."""
    t_sf, t_dt, t_cr = sl("semifinal"), sl("Dream"), sl("crushed")
    t_g = po_kw(0.0)
    # Gemini 1.12 (pełna wersja, 0:44): przy olbrzymach z Dream Teamu Litwin przy „*DUSTS OFF*” ginął na małym ekranie —
    # zaraz po „crushed” kamera najeżdża na niego (×1,5), żeby otrzepywanie było widać; reżyser 1.12 (uderzenie w głowę):
    # najazd zaraz po przeskoku tablicy na „127–76”, żeby wbicie w parkiet było w zbliżeniu, nad napisem
    kb = ease(clamp(t / max(T, 0.1)))
    k_n = ease(pr(t, t_cr + 0.1, 0.35))
    # cel najazdu niżej (y 790): parkiet z dziurą ma stać nad paskiem napisów (wbity Litwin chował się pod napisem)
    # Gemini 2.12 (0:42–0:44): „postać Litwy przy gigantach USA bardzo drobna — upewnij się, że w ruchu nie ginie” — od początku
    # kadr bliżej i bardziej na Litwina (×1,12 zamiast ×1,0), sam Litwin wyższy (LIT_H) i w jasnej plamie reflektora
    kam(st, t, T, lerp(330, 262, k_n), lerp(lerp(645, 655, kb), 790, k_n), lerp(1.12 * math.exp(math.log(1.03) * kb), 1.4, k_n), side=-1)
    swiatlo(st, t, (1.0, 1.0, 1.04))
    _boisko(st, t, p=0.8)
    LIT_H = 300
    wynik = "127–76" if t >= t_cr + 0.05 else "USA – LTU"
    # tablica niżej (bliższy kadr); przy najeździe kamery zjeżdża na sznurkach razem z nim — „127–76” zostaje w kadrze
    k_tab_w_gore = ease(pr(t, t_g + 0.1, 0.4))  # przy „*DUSTS OFF*” tablica odjeżdża w górę (zrobić miejsce na tabliczkę)
    tablica(st, t, "SEMIFINAL", wynik, t_sf - 0.5, x=lerp(255, 215, k_n), y=lerp(lerp(195, 455, k_n), -60, k_tab_w_gore),
            kolor=(250, 120, 90) if t >= t_cr + 0.05 else (250, 200, 60))
    if t_cr + 0.05 <= t < t_cr + 0.6:
        blysk(st, lerp(255, 215, k_n), lerp(275, 535, k_n), 0.85, t, t_cr + 0.05, r=280)
    # Litwin z piłką (lewa). Reżyser 1.12: „tam, gdzie jest ten chłopek na początku, zrób, że robi mini dwutakt, skacze
    # i rzuca tą piłką do kosza” — dwa kroki (DWU0…), wyskok, rzut łukiem do kosza na stojaku, piłka przez siatkę, „+2”
    DWU0, KROK = 0.15, 0.2
    T_WYS = DWU0 + 2 * KROK                 # wyskok po dwóch krokach
    T_RZ = T_WYS + 0.17                     # wypuszcza piłkę u szczytu wyskoku
    T_KOSZ = T_RZ + 0.55                    # piłka w obręczy
    xl = lerp(160, 235, ease(pr(t, DWU0, 2 * KROK)))
    krok_hop = 10 * abs(math.sin(math.pi * pr(t, DWU0, KROK))) + 10 * abs(math.sin(math.pi * pr(t, DWU0 + KROK, KROK)))
    lift = 55 * math.sin(math.pi * pr(t, T_WYS, 0.4))
    sk_k = 560 / 620  # obręcz kosza na stojaku (jak w ujęciu z wynikiem)
    ox, oy = 640 - 150 * sk_k + J.KOSZ_STOJAK_OBRECZ[0] * sk_k, 905 - 620 * sk_k + J.KOSZ_STOJAK_OBRECZ[1] * sk_k
    # reżyser 1.12: „ten, co tak w głowę wali, wbijając w ziemię, po tym rzucie” — na „crushed” najbliższy z Dream Teamu
    # (usa_g1) wali Litwina z góry w głowę i wbija go w parkiet po szyję; na „*DUSTS OFF*” Litwin wyskakuje z dziury
    T_WAL = t_cr + 0.4                      # ręka spada na głowę (po przeskoku tablicy i najeździe kamery)
    wbity = 0.62 * back(pr(t, T_WAL, 0.14), 1.6) if t >= T_WAL else 0.0
    wstaje = pr(t, t_g + 0.15, 0.3)          # wyskakuje z dziury
    sink = wbity * (1 - ease(wstaje))
    pada = 1.0 if T_WAL <= t and wstaje < 0.5 else 0.0  # oczy X, kiedy siedzi w parkiecie
    lean = 0.0
    if t < T_WYS:
        rece = (40, 12)                     # piłka przy piersi w krokach
    elif t < T_RZ + 0.35:
        rece = (lerp(40, 160, ease(pr(t, T_WYS, T_RZ - T_WYS))), 12)  # ręka z piłką w górę, rzut
    elif t < t_cr:
        rece = (lerp(160, 20, ease(pr(t, T_RZ + 0.35, 0.3))), 10)
    else:
        rece = (120 + 30 * math.sin(t * 25) if wstaje > 0 else 20, 10)
    if t >= T_WAL:  # dziura w parkiecie i drzazgi
        st.put(J.dziura_w_parkiecie(), xl, 905, 0.8, w=150, anchor=(0.5, 0.5), shadow=None, z=0.27)
        for j in range(5):
            u_ = t - T_WAL
            if u_ < 0.7:
                vx, vy = (-260, -320, -120, 180, 300)[j], (-420, -300, -520, -460, -280)[j]
                st.put(J.drzazga(j), xl + vx * u_, 900 + vy * u_ + 1400 * u_ * u_, 0.805, h=10, anchor=(0.5, 0.5), rot=u_ * (400 + 90 * j),
                       alpha=1 - pr(t, T_WAL + 0.45, 0.25), shadow=None, z=0.36)
        if t < T_WAL + 0.5:
            rozblysk(st, xl, 900, t, T_WAL, r=220, d=0.4, kolor=(1.0, 0.92, 0.75), p=0.82)
            fala(st, t, xl, 905, T_WAL, r=200, d=0.45, kolor=(1.0, 0.9, 0.7), p=0.82)
    if t < T_WAL + 0.6:  # jasna plama reflektora na Litwinie (gaśnie, kiedy kamera jest już przy nim)
        st.put(J.glow(), xl, 905 - LIT_H * 0.45 - lift, 0.79, w=LIT_H * 1.4, anchor=(0.5, 0.5), mode="add",
               alpha=0.42 * (1 - pr(t, T_WAL, 0.6)), tint=(1.0, 0.92, 0.7), shadow=None, z=0.25)
        st.put(J.glow(), xl, 905, 0.8, w=LIT_H * 0.9, anchor=(0.5, 0.5), sy=0.22, mode="add",
               alpha=0.35 * (1 - pr(t, T_WAL, 0.6)), tint=(1.0, 0.9, 0.6), shadow=None, z=0.26)
    lalka(st, t, "lit_g1", xl, 905, h=LIT_H, p=0.8, flip=1, lean=lean, lift=lift, hop=krok_hop, sink=sink,
          oczy_x=pada > 0 and sink > 0.3, z=0.3, rece=rece if t < T_WAL else ((150, 140) if 0 < wstaje < 1 else rece),
          gwiazdki=1.0 if T_WAL + 0.1 < t and wstaje <= 0 else 0.0)
    if t >= T_WAL and wstaje < 1:  # parkiet przed dziurą zasłania wbitą postać od pasa w dół (łatka z arkusza parkietu)
        latka_parkietu(st, xl - 80, xl + 80, 912, 1140, 0.8, 0.33)
    R_ = 18
    if t < T_RZ:                            # piłka w dłoni
        hx, hy = dlon("lit_g1", xl, 905 - lift - krok_hop, LIT_H, 1, rece[0], "przod", t)
        st.put(J.pilka(), hx + 6, hy - 4, 0.805, h=2 * R_, anchor=(0.5, 0.5), rot=t * 200, shadow=(2, 3, 4, 0.3), z=0.35)
    else:
        rx, ry = dlon("lit_g1", lerp(160, 235, 1.0), 905 - 55 * math.sin(math.pi * pr(T_RZ, T_WYS, 0.4)), LIT_H, 1, 160, "przod", T_RZ)
        if t < T_KOSZ:                      # łuk do obręczy
            u_ = pr(t, T_RZ, T_KOSZ - T_RZ)
            px, py = lerp(rx + 6, ox, u_), lerp(ry - 4, oy - 14, u_) - 170 * 4 * u_ * (1 - u_)
        elif t < T_KOSZ + 0.2:              # przez siatkę
            px, py = ox, lerp(oy - 14, oy + 80, pr(t, T_KOSZ, 0.2))
        else:                               # spada, odbija się i toczy w prawo za kadr
            u_ = t - T_KOSZ - 0.2
            px = ox + 140 * u_
            py = min(905 - R_, oy + 80 + 1700 * u_ * u_ / 2)
            if py >= 905 - R_:
                py = 905 - R_ - abs(math.sin(u_ * 10)) * 70 * max(0.0, 1 - u_ * 1.5)
        if px < 820:
            st.put(J.pilka(), px, py, 0.805 if t < T_KOSZ else 0.8, h=2 * R_, anchor=(0.5, 0.5), rot=t * 300, shadow=(2, 3, 4, 0.3),
                   z=0.35 if t < T_KOSZ else -0.3)  # po obręczy za siatką, przed parkietem
        if T_KOSZ <= t < T_KOSZ + 0.6:
            fala(st, t, ox, oy, T_KOSZ, r=150, d=0.5, kolor=BARWY_LT[0], p=0.8)
        plus(st, t, 245, 545, T_KOSZ + 0.05, txt="+2", kolor=(110, 226, 120), size=44)  # nad strzelcem — przy koszu wchodzi „DREAM TEAM”
    # Dream Team
    for i, (key, xk) in enumerate((("usa_g1", 340), ("usa_g2", 450), ("usa_g3", 560))):
        k_in = ease(pr(t, t_dt - 0.35 + 0.1 * i, 0.5))
        if k_in <= 0:
            continue
        x = lerp(820 + 60 * i, xk, k_in)
        rece_us = (20, 10)
        if i == 0:  # zamach z góry i uderzenie w głowę Litwina na „crushed”
            k_up = ease(pr(t, T_WAL - 0.38, 0.24))
            k_dn = ease(pr(t, T_WAL - 0.1, 0.1))
            k_wr = ease(pr(t, T_WAL + 0.45, 0.35))
            rece_us = (lerp(lerp(lerp(20, 172, k_up), 58, k_dn), 20, k_wr), 10)
        lalka(st, t, key, x, 905, h=430, p=0.8, flip=-1, hop=10 if 0 < k_in < 1 else 0, z=0.2 + 0.01 * i, seed=100 + i,
              gwiazdki=0.6 if t_dt < t < t_cr else 0.0, rece=rece_us, lean=(-5 * math.sin(math.pi * pr(t, T_WAL - 0.1, 0.4)) if i == 0 else 0))
    tab(st, t, "DREAM TEAM", 480, 410, t_dt + 0.1, dur=max(0.6, t_cr - t_dt - 0.1), size=30)  # nad głowami, nie na tablicy
    if t > t_g + 0.3:
        tab(st, t, "*DUSTS OFF*", 190, 540, t_g + 0.35, size=24)  # nad Litwinem, kiedy tablica odjechała


# ---------- 9. Mecz o brąz: dawni koledzy ----------

LIT_MECZ = [("lit_g1", 90), ("lit_g2", 160), ("sabonis_g", 235), ("lit_g3", 305)]
EUN_MECZ = [("eun1", 420), ("eun2", 490), ("eun3", 560), ("eun4", 630)]


def s_braz(st, t, T):
    """Elementy: hala z boku boiska (drugie podejście: z ławki), tablica „BRONZE MEDAL GAME · LTU – EUN”, nad koszem wisi
    brązowy medal · „bronze game” — zjeżdża tablica i medal · z lewej stoją czterej Litwini w zielonych strojach „LTU” ·
    „a team” — z prawej wbiega drużyna w czerwonych strojach „EUN” (smuga ruchu) · „four of their old Soviet teammates” —
    nad czterema z nich i czterema Litwinami wyskakują po kolei złote medale z 1988 r., nad nimi błyska zdjęcie wspólnego
    podium z Seulu (wszyscy w CCCP) z tabliczką „SEOUL 1988” · GAG pod koniec kwestii: dwaj dawni koledzy machają do siebie
    niezręcznie, „HI…”."""
    t_bg, t_team, t_four = sl("bronze"), sl("team"), sl_liczba("4", "four")
    t_g = po_kw(0.0)
    kam(st, t, T, 360, 640, 1.0, m1=1.06, y1=648, side=1)
    swiatlo(st, t, (1.0, 0.99, 1.04))
    st.put(J.hala_tlo(), J.CX, 560, 0.14, w=1500, anchor=(0.5, 0.5), shadow=None)
    st.put(J.parkiet_boiska((196, 150, 96)), J.CX, 860, 0.76, w=2200, anchor=(0.5, 0.0), shadow=None, z=-0.5)
    tablica(st, t, "BRONZE MEDAL GAME", "LTU – EUN", t_bg - 0.5, x=360, y=150)
    Z0.hang(st, J.medal("braz", "lt"), 600, 330, 0.82, pr(t, t_bg - 0.2, 0.7), t, 33, drop=380, sway=0.8, h=110, shadow=(3, 5, 6, 0.35))
    for i, (key, x) in enumerate(LIT_MECZ):
        lalka(st, t, key, x, 905, h=290 if key != "sabonis_g" else 330, p=0.8, flip=1, z=0.2 + 0.01 * i, seed=110 + i,
              rece=(lerp(10, 150, ease(pr(t, t_g - 0.3, 0.3))) if i == 3 else 10, 8), lean=2 * math.sin(t * 3 + i))
    for i, (key, xk) in enumerate(EUN_MECZ):
        k_in = ease_out(pr(t, t_team - 0.25 + 0.08 * i, 0.5))
        if k_in <= 0:
            continue
        x = lerp(850 + 40 * i, xk, k_in)
        if k_in < 1:
            for dt in (0.06, 0.03):
                xe = lerp(850 + 40 * i, xk, ease_out(pr(t - dt, t_team - 0.25 + 0.08 * i, 0.5)))
                lalka(st, t, key, xe, 905, h=290, p=0.8, flip=-1, alpha=0.2, shadow=None, z=0.25, seed=120 + i)
        lalka(st, t, key, x, 905, h=290, p=0.8, flip=-1, hop=10 if k_in < 1 else 0, z=0.3 + 0.01 * i, seed=120 + i,
              rece=(lerp(10, 150, ease(pr(t, t_g - 0.3, 0.3))) if i == 0 else 10, 8))
    # arkusz 1.12: osiem tabliczek „1988 GOLD” w dwóch rzędach nachodziło na siebie i na zdjęcie — zamiast nich nad każdym
    # z ośmiu dawnych kolegów z Seulu wyskakuje złoty medal (po kolei), a nad nimi błyska zdjęcie podium z 1988 r.
    zniknij = t_g - 0.35  # przed „HI…”
    for i, (key, x) in enumerate(LIT_MECZ + EUN_MECZ):
        h_ = 330 if key == "sabonis_g" else 290
        gx, gy = glowa(key, x, 905, h_, 1 if i < 4 else -1)
        t0 = t_four + 0.05 * i
        if t >= t0:
            pop(st, J.medal("zloto", "czerwona"), gx, gy - 52, 0.82, t, t0, h=48, anchor=(0.5, 0.5), znika=zniknij, z=0.6)
            iskra(st, t, gx - 6, gy - 46, 18, 0.825, 0.62, faza=0.13 * i)
    if t >= t_four + 0.35:
        pop(st, J.zdjecie_1988(), 360, 440, 0.83, t, t_four + 0.35, h=150, anchor=(0.5, 0.5), znika=zniknij, z=0.7)
        blysk(st, 360, 440, 0.84, t, t_four + 0.35, r=300)
        tab(st, t, "SEOUL 1988", 360, 535, t_four + 0.5, dur=max(0.4, zniknij - t_four - 0.5), size=20, **ZLOTO_TAG)
    if t > t_g - 0.1:
        tab(st, t, "HI…", 362, 520, t_g - 0.05, size=34)


# ---------- 10. Wynik: wsad Sabonisa, 82:78 ----------

def s_wynik(st, t, T):
    """Elementy: hala z boku boiska, kosz na stojaku, tablica „BRONZE MEDAL GAME” · „Lithuania won” — Sabonis biegnie
    z piłką, wyskakuje i wsadza piłkę do kosza, kosz się trzęsie, błysk · „eighty-two to seventy-eight” — tablica
    przeskakuje na „82–78”, z góry spadają flagi Litwy, Litwini podskakują · GAG w „to seventy-eight”: obok Sabonisa
    wyskakuje kościotrup z koszulki tie-dye, „+1 BRONZE”."""
    t_won, t_82 = sl("Lithuania", koniec=True), sl_liczba("82", "eighty")  # Whisper słyszy „won” jako „1”
    t_g = po_kw(0.0)
    kam(st, t, T, 420, 630, 1.0, x1=470, m1=1.08, y1=640, side=1)
    swiatlo(st, t, (1.02, 1.0, 1.0))
    _boisko(st, t)
    wynik = "82–78" if t >= t_82 else "80–78"
    tablica(st, t, "BRONZE MEDAL GAME", wynik, -0.6, x=310, kolor=(120, 240, 140) if t >= t_82 else (250, 200, 60))
    if t_82 <= t < t_82 + 0.6:
        blysk(st, 310, 230, 0.85, t, t_82, r=300)
    # Sabonis: bieg, wyskok, wsad (obręcz kosza na stojaku: arkusz 300 × 620 przy h=560 → skala 0,903)
    sk = 560 / 620
    ox, oy = 640 - 150 * sk + J.KOSZ_STOJAK_OBRECZ[0] * sk, 905 - 620 * sk + J.KOSZ_STOJAK_OBRECZ[1] * sk
    kb = pr(t, t_won - 0.6, 0.6)
    ks = pr(t, t_won, 0.4)
    x = lerp(180, ox - 70, ease(kb))
    lift = 190 * math.sin(math.pi * ks)
    rece = (lerp(30, 175, ease(ks)) if ks < 1 else lerp(175, 30, pr(t, t_won + 0.4, 0.3)), 20)
    lalka(st, t, "sabonis_g", x, 905, h=360, p=0.8, flip=1, lift=lift, rece=rece, z=0.4, hop=10 if kb < 1 else 0)
    if t < t_won + 0.42:
        hx, hy = dlon("sabonis_g", x, 905 - lift, 360, 1, rece[0], "przod", t)
        st.put(J.pilka(), hx + 6, hy - 6, 0.805, h=44, anchor=(0.5, 0.5), rot=t * 300, shadow=(2, 3, 4, 0.3), z=0.45)
    elif t < t_won + 0.9:
        u_ = pr(t, t_won + 0.42, 0.48)
        st.put(J.pilka(), ox, oy + 10 + 600 * u_ * u_, 0.765, h=44, anchor=(0.5, 0.5), rot=t * 300, shadow=(2, 3, 4, 0.3), z=0.1)
    if t_won + 0.4 <= t < t_won + 1.0:
        fala(st, t, ox, oy, t_won + 0.4, r=180, d=0.5, kolor=BARWY_LT[0], p=0.8)
        blysk(st, ox, oy, 0.8, t, t_won + 0.4, r=200)
    # Litwini podskakują, flagi Litwy spadają
    for i, (key, x0) in enumerate((("lit_g1", 150), ("lit_g2", 228))):
        lalka(st, t, key, x0, 905, h=290, p=0.79, flip=1, hop=16 * abs(math.sin((t - t_82) * 9)) if t > t_82 else 0,
              rece=(150, 150) if t > t_82 else (10, 8), z=0.2 + 0.01 * i, seed=130 + i)
    if t >= t_82:
        import random as _r
        r = _r.Random(82)
        for i in range(10):
            x0, op = r.uniform(60, 660), r.uniform(0, 0.6)
            u_ = t - t_82 - op
            if u_ > 0:
                st.put(J.flaga("LTU"), x0 + 30 * math.sin(u_ * 3 + i), 120 + 420 * u_, 0.83, h=34, anchor=(0.5, 0.5),
                       rot=25 * math.sin(u_ * 4 + i), sx=max(0.2, abs(math.cos(u_ * 5 + i))), shadow=None, z=0.8)
    # gag: kościotrup przybija piątkę
    t_pi = t_82 + 0.5  # 1.12: gag w „to seventy-eight” — po kwestii zostaje 1 s, a koniec zaczyna przelot
    if t > t_pi:
        k_up = ease(pr(t, t_pi, 0.3))
        st.put(J.kosciotrup(), x + 150, 905 + (1 - k_up) * 320, 0.79, h=300, anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.35), z=0.3)
        plus(st, t, x - 20, 470, t_pi + 0.25, txt="+1 BRONZE", kolor=(214, 150, 80), size=40)


# ---------- 11. Koniec: to samo podium (klamra) ----------

def s_koniec(st, t, T):
    """Elementy: przejście — przelot z boiska (render) · to samo podium co w pierwszym ujęciu: Amerykanie i Chorwaci
    w dresach, Litwini w tie-dye z brązowymi medalami, flaga Litwy na maszcie · „That's why” — kamera odjeżdża od Litwinów
    na całe podium · „Grateful Dead” — kosz zjeżdża, zza rampy wyskakuje kościotrup i wsadza piłkę, fala w barwach Litwy,
    kolorowe reflektory · „concert” — Litwini podskakują · ostatnie 0,45 s: kurtyna uchyla się do szczeliny z pierwszej
    klatki (render) — pętla Shortsa."""
    t_why, t_gd, t_dd, t_con = sl("why"), sl("Grateful"), sl("Dead"), sl("concert")
    kam(st, t, T, 500, 726, 1.47, x1=450, y1=724, m1=1.30, side=-1)  # ten sam kadr co pierwsze ujęcie (Gemini 1.12: kadr wyżej)
    swiatlo(st, t, (0.98, 0.98, 1.04))
    _hala(st, t, 1.0)
    _maszty(st, t, -9.0)
    # kosz i kościotrup jak w pierwszym ujęciu (na „Grateful Dead”)
    hoop = (492, 385)
    PK = 0.83
    sk = 130 / 240
    Z0.hang(st, J.kosz(), hoop[0], hoop[1], PK + 0.01, pr(t, t_gd - 0.45, 0.6), t, 7, drop=360, sway=0.6, h=130, strings=(0.2, 0.8),
            shadow=(3, 5, 6, 0.3))
    obrecz = (hoop[0], hoop[1] + J.KOSZ_OBRECZ[1] * sk)
    ks = 0.7
    k_up = ease(pr(t, t_gd - 0.1, 0.35)) * (1 - ease(pr(t, t_con + 0.6, 0.45)))
    skok = 26 * math.sin(math.pi * pr(t, t_dd - 0.05, 0.5))
    if k_up > 0:
        sx_ = obrecz[0] - (J.KOSCIOTRUP_DLON[0] - 140) * ks
        sy_ = obrecz[1] + 470 * ks - J.KOSCIOTRUP_DLON[1] * ks + 10
        sy_ = lerp(sy_ + 420, sy_, k_up) - skok
        st.put(J.kosciotrup(), sx_, sy_, PK, h=470 * ks, anchor=(0.5, 1.0), rot=2 * noise(t, 3, 1.2), shadow=(4, 6, 8, 0.35), z=0.3)
        dlon_k = (sx_ - 140 * ks + J.KOSCIOTRUP_DLON[0] * ks, sy_ - 470 * ks + J.KOSCIOTRUP_DLON[1] * ks)
        kp = pr(t, t_dd - 0.02, 0.35)
        if t < t_dd - 0.02:
            px, py = dlon_k[0], dlon_k[1] - 14
        elif kp < 1:
            px, py = lerp(dlon_k[0], obrecz[0], kp), lerp(dlon_k[1] - 14, obrecz[1] - 30, kp) - 30 * math.sin(math.pi * kp)
        else:
            u = t - (t_dd + 0.33)
            px, py = obrecz[0], obrecz[1] - 30 + 160 * u + 900 * u * u
        if py < 820:
            st.put(J.pilka(), px, py, PK + 0.005 if py > obrecz[1] - 10 else PK + 0.015, h=40, anchor=(0.5, 0.5), rot=t * 300,
                   shadow=(2, 3, 4, 0.3), z=0.35)
    if t_dd + 0.3 <= t < t_dd + 1.0:
        fala(st, t, obrecz[0], obrecz[1], t_dd + 0.3, r=170, d=0.6, kolor=BARWY_LT[0], p=PK + 0.02)
    st.put(J.podium(), J.CX, PODIUM_DOL, PODIUM_P, w=PODIUM_SZER, anchor=(0.5, 1.0), shadow=(3, 6, 8, 0.4), z=0.0)
    for i, (key, dx) in enumerate(CHORWACI):
        x, y = podium_xy(2, dx)
        lalka(st, t, key, x, y + 4, h=WZROST, p=PODIUM_P, flip=1, z=0.1 + 0.01 * i, seed=40 + i)
    for i, (key, dx) in enumerate(AMERYKANIE):
        x, y = podium_xy(1, dx)
        lalka(st, t, key, x, y + 4, h=WZROST + 6, p=PODIUM_P, flip=-1, z=0.2 + 0.01 * i, seed=50 + i)
    for i, (key, dx) in enumerate(LITWINI):
        x, y = podium_xy(3, dx)
        y += 4
        hop = 12 * abs(math.sin((t - t_con) * 8 + i)) if t > t_con else 0.0
        lalka(st, t, key, x, y - hop, h=WZROST, p=PODIUM_P, flip=-1, rece=(150, 150) if t > t_con else (8, 6), z=0.4 + 0.01 * i, seed=60 + i)
        medal_na_szyi(st, t, key, x, y - hop, WZROST, -1, -9.0, z=0.47 + 0.01 * i)
