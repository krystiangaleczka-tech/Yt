"""Scenografie 2.5D, światło, kamera z głębią ostrości, rampa, papierowe tabliczki i efekty filmu NVIDIA.

Przebudowa v2 (9.12.2026) na 100% standard teatru papierowego kanału (wzór: „Warren Buffett” / „Joulupukki”):
- Kamera z prawdziwym wózkiem bocznym (truck=0.6, dx=slide) i głębią ostrości (st.focus = pf) — zero pompowania zoomu.
- Drewniana rampa teatru (RAMPA=676, STOPY=708), za którą stoją wszystkie lalki i meble.
- Wielowarstwowe scenografie z wyciętymi otworami okien i drzwi (niebo/panorama za oknem na dalszym planie P.niebo/P.gory),
  wiszące lampy na nitkach (Z0.hang) z ciepłym światłem (mode='add'), otwierane skrzydła drzwi, drewniane/kafelkowe posadzki.
- Papierowe tabliczki Z0.tag() + Z0.hang(), mruganie oczu (mrug), gwiazdki oszołomienia, deszcz kartek i papierowy dym.
"""
import math
import sys
from functools import lru_cache
from pathlib import Path
from types import SimpleNamespace

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "docs/filmy/nvidia/ujecia"))
sys.path.append(str(HERE.parent / "pierwszy-cesarz"))

import dane  # noqa: E402
import papier  # noqa: E402
import zestaw as Z0  # noqa: E402
import zestaw_nv as J  # noqa: E402
from papier import CX, CY, H, W, Cam, Sprite, back, clamp, ease, ease_out, noise, settle  # noqa: E402,F401

P = J.P
RAMPA = 676
STOPY = 708
BUDOWA = [0.0]

UJ = dane.ujecia()
KOL = [u[2] for u in UJ]
I = {k: i for i, k in enumerate(KOL)}


def lerp(a, b, k):
    return a + (b - a) * k


def pr(t, a, b):
    return clamp((t - a) / max(1e-6, b - a))


def _off(du, dv, rot):
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return c * du - s * dv, s * du + c * dv


def _rnd(seed):
    return (seed * 2654435761 % 1000) / 1000.0


def wejscie(k=1.0):
    return k


def stan(i):
    k = KOL[i]
    return SimpleNamespace(
        klucz=k,
        idx=i,
        kurtka=(k in ("hak_pytanie", "buck_rekrutacja", "cuda_pomysl") or i >= I["buck_rekrutacja"]),
        zegar_wisi=(i >= I["nv1_polki"]),
        powaga=(k in dane.POWAGA),
        zawieszki=[],
    )


def kam(st, t, seed, x=CX, y=CY, m=1.0, pf=0.80, drg=0.0, drift=1.0, truck=0.6):
    """Kamera 2.5D teatru papierowego: płynny wózek boczny z paralaksą + głębia ostrości (st.focus = pf)."""
    T = max(0.2, float(getattr(st, "T", 6.0)))
    side = 1.0 if seed % 2 == 0 else -1.0
    slide = side * 34.0 * drift * (min(t, T) / T - 0.5) / max(1.0, m ** 0.5)
    dx = slide + 7.0 * drift * noise(t, 91 + seed, 0.14) + 2.2 * drift * noise(t, 93 + seed, 0.3)
    dy = 1.8 * drift * noise(t, 92 + seed, 0.19)
    if drg:
        dx += math.sin(t * 58 + seed) * drg
        dy += math.cos(t * 64 + seed) * drg * 0.75
    st.cam = Cam(x=x, y=y, m=m, pf=pf, truck=truck, dx=dx, dy=dy, trucky=0.0)
    st.focus = pf


def rampa(st, k=1.0):
    """Drewniana rampa na dole sceny (P.rampa): chowają się za nią stopy lalek i spody mebli."""
    if k <= 0:
        return
    u = getattr(st, "uklad", None)
    yy = RAMPA + (1.0 - ease_out(k)) * 90.0
    if u is not None:
        u.put("rampa", J.stage_floor(), CX, yy, P.rampa, w=2200, anchor=(0.5, 0.0), shadow=(0, -7, 9, 0.45))
    else:
        st.put(J.stage_floor(), CX, yy, P.rampa, w=2200, anchor=(0.5, 0.0), shadow=(0, -7, 9, 0.45))


def _sc_x(u_sheet, y_sheet=0):
    """Przelicza współrzędną arkusza ściany (2200 × 820, położonego w CX, STOPY + 18) na kadr wzorcowy."""
    return CX - 1100.0 + u_sheet, (STOPY + 18 - 820) + y_sheet


def _okno_prost(okno):
    x0, y0 = _sc_x(okno[0], okno[1])
    x1, y1 = _sc_x(okno[2], okno[3])
    return x0, y0, x1, y1


def _plama(st, x0, y0, x1, y1, p, kolor=(64, 46, 34), alpha=1.0):
    t = tuple(c / 255.0 for c in kolor)
    ww = max(2.0, float(x1 - x0))
    hh = max(2.0, float(y1 - y0))
    st.put(J.plama_nv(), (x0 + x1) / 2, (y0 + y1) / 2, p, w=ww, sy=hh / (ww * 72.0 / 128.0),
           anchor=(0.5, 0.5), tint=t, alpha=alpha, shadow=None)


# ─── PAPIEROWE POMOCNIKI NARRACJI I ZNAKÓW (Z0.tag() + Z0.hang(), mrug, gwiazdki, deszcz kartek) ───

def _w_kadrze(st, x, y, p, szer, wys=46, m=6):
    """Tabliczka na nitce w strefie bezpiecznej (Wytyczne 1.36): 64 px od boków, 48 px od góry, dół najwyżej y = 576,
    także przy najeździe kamery. (x, y) — środek górnej krawędzi; m — zapas na kołysanie."""
    for _ in range(3):
        sx, sy = st.cam.screen(x, y, p)
        kx = (st.cam.screen(x + 1, y, p)[0] - sx) or 1.0
        ky = (st.cam.screen(x, y + 1, p)[1] - sy) or 1.0
        hw = szer * kx / 2 + m
        hh = wys * ky + m
        dx = clamp(sx, 64 + hw, W - 64 - hw) - sx
        dy = clamp(sy, 48 + m, 576 - hh) - sy
        x, y = x + dx / kx, y + dy / ky
    return x, y


def zawies(st, spr, x, y, p, k, t, seed, nazwa, **kw):
    """Z0.hang, a wycinek (bez nitki) należy w układzie do napisu `nazwa`: po zjeździe (k ≥ 0,98) to „tekst” i kontrola
    pilnuje strefy bezpiecznej; w trakcie zjazdu — znak wjeżdżający zza kadru."""
    if k <= 0:
        return
    Z0.hang(st, spr, x, y, p, k, t, seed, **kw)
    u = getattr(st, "uklad", None)
    if u is not None and u.st is st and st.items:
        u.wl[len(st.items) - 1] = nazwa
        u.obiekty.setdefault(nazwa, {}).update(rodzaj="tekst" if k >= 0.98 else "znak", p=p)


@lru_cache(None)
def _tag_czerwony(txt, size=34):
    """Czerwony papierowy kartonik do okrzyków-akcentów (np. DENIED!, KILL CUDA!)."""
    f = J._font(size, weight=800)
    tw = int(f.getlength(txt))
    w, h = tw + 64, size + 38
    parts = [
        (J.rbox(4, 4, w - 4, h - 4), (192, 52, 46), dict(edge=3, kind="gnieciony")),
        J._tekst_m(txt, size, (w / 2, h / 2), (252, 242, 224)),
    ]
    return Sprite(J.stack(w, h, parts, seed=810 + len(txt)), f"nv-tagc-{txt}", rim=2, clean=False)


@lru_cache(None)
def _tag_zielony(txt, size=34):
    """Szmaragdowy papierowy kartonik (np. CUDA INSIDE, AI COMPANY)."""
    f = J._font(size, weight=800)
    tw = int(f.getlength(txt))
    w, h = tw + 64, size + 38
    parts = [
        (J.rbox(4, 4, w - 4, h - 4), (36, 98, 62), dict(edge=3, kind="gnieciony")),
        J._tekst_m(txt, size, (w / 2, h / 2), (236, 248, 228)),
    ]
    return Sprite(J.stack(w, h, parts, seed=820 + len(txt)), f"nv-tagz-{txt}", rim=2, clean=False)


def zawieszka_czas(st, t, tekst, t0=0.0, trwanie=2.8, x=280, y=92):
    """Kremowa papierowa zawieszka miejsca i czasu na nitkach (Z0.tag + Z0.hang, Wytyczne 1.27)."""
    dt = t - t0
    if dt < 0 or dt > trwanie + 0.65:
        return
    k = pr(dt, 0.0, 0.55) * (1.0 - pr(dt, trwanie, trwanie + 0.5))
    if k <= 0.01:
        return
    spr = Z0.tag(tekst, 34)
    p = P.rekwizyty + 0.02
    x_, y_ = _w_kadrze(st, x, y, p, spr.w * 46 / spr.h, wys=46)
    zawies(st, spr, x_, y_, p, k, t, 90 + len(tekst), f"zawieszka „{tekst}”", drop=420, sway=1.5, h=46,
           shadow=(4, 6, 6, 0.4), blur=0)


def podpis(st, t, tekst, x, y, t0=0.4, trwanie=2.4):
    """Papierowa tabliczka z imieniem postaci zjeżdżająca na nitce (Wytyczne 1.15)."""
    zawieszka_czas(st, t, tekst, t0=t0, trwanie=trwanie, x=x, y=y)


def okrzyk(st, t, tekst, x, y, t0, trwanie=1.6, styl="czerwony"):
    """Papierowa tabliczka reakcji/okrzyku zawieszona na nitce (Wytyczne 1.20, 1.35)."""
    dt = t - t0
    if dt < 0 or dt > trwanie + 0.45:
        return
    k = pr(dt, 0.0, 0.35) * (1.0 - pr(dt, trwanie, trwanie + 0.4))
    if k <= 0.02:
        return
    spr = _tag_czerwony(tekst) if styl == "czerwony" else (_tag_zielony(tekst) if styl == "zielony" else Z0.tag(tekst, 36))
    p = P.rekwizyty + 0.025
    x_, y_ = _w_kadrze(st, x, y, p, spr.w * 48 / spr.h, wys=48)
    zawies(st, spr, x_, y_, p, k, t, 140 + len(tekst), f"okrzyk „{tekst}”", drop=360, sway=1.8, h=48,
           shadow=(4, 6, 6, 0.45), blur=0)


def tabliczka_akcent(st, tekst, x, y, styl="zielony", h=56, rot=0.0, p=None, z=0.35):
    """Stała papierowa tabliczka na obiekcie lub wykresie (zero plastikowego HUD)."""
    spr = _tag_zielony(tekst) if styl == "zielony" else (_tag_czerwony(tekst) if styl == "czerwony" else Z0.tag(tekst, 36))
    st.put(spr, x, y, P.rekwizyty + 0.01 if p is None else p, h=h, anchor=(0.5, 0.5), rot=rot,
           shadow=(4, 6, 6, 0.4), blur=0, z=z)


def zegar_na_nitce(st, t, x=1040, y=130, napis="30 DAYS", zjazd=1.0):
    """Mechaniczny zegar 30 DAYS wiszący na brązowej nitce (motyw przewodni filmu!)."""
    p = P.rekwizyty + 0.015
    x_, y_ = _w_kadrze(st, x, y, p, 190, wys=110)
    Z0.hang(st, J.rek("zegar_30", tekst=napis), x_, y_, p, zjazd, t, 303, drop=360, sway=1.2, h=110,
            shadow=(4, 6, 7, 0.42), blur=0)


@lru_cache(None)
def _tablica_tekst(napis, skresl, po):
    im = Image.new("RGBA", (620, 240), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if po:
        J._txt(im, 310, 66, skresl, sz=32, fill=(104, 108, 114), serif=True)
        d.line([(120, 66), (500, 66)], fill=J.CZERWIEN, width=9)
        J._txt(im, 310, 156, napis, sz=50, fill=(32, 124, 58), serif=True)
    else:
        J._txt(im, 310, 118, skresl or napis, sz=44, fill=(44, 48, 54), serif=True)
    return Sprite(im, f"nv-tabt-{abs(hash((napis, skresl, po))) % 99999}", rim=0, clean=False, crop=False)


@lru_cache(None)
def slupek_pap(w, h, col, txt="", top_txt=""):
    """Słupek wykresu wycięty z gniecionego kartonu z dartym brzegiem (Wytyczne 1.33)."""
    w, h = max(54, int(w)), max(54, int(h))
    parts = [
        (J.rbox(4, 4, w - 4, h - 4), col, dict(edge=2, shade=0.14)),
        (J.rbox(12, 12, w - 12, 22), J._shade(col, 1.25)),
    ]
    if txt:
        fg = J.GRANAT if col[1] > 150 else J.KREM
        sz_t = 32 if len(txt) <= 6 else 25
        parts.append(J._tekst_m(txt, sz_t, (w / 2, h / 2), fg))
    if top_txt:
        parts.append(J._tekst_p(top_txt, 26, (w / 2, 28), J.GRANAT if col[1] > 150 else J.KREM))
    return Sprite(J.stack(w, h, parts, seed=850 + w + h + col[0]),
                  f"nv-slp-{w}-{h}-{col[0]}-{abs(hash((txt, top_txt))) % 9999}", rim=2, clean=False, crop=False)


def para(st, t, x, y, p=P.rekwizyty, n=5, wys=120, szer=24, okres=2.2, alpha=0.55, seed=1, h=28, tint=(0.94, 0.94, 0.92)):
    """Papierowe obłoczki pary z kółek bibuły (Z0.prop('kulka'))."""
    spr = Z0.prop("kulka")
    for j in range(n):
        f = (t / okres + j / n + _rnd(seed + j)) % 1.0
        yy = y - wys * f
        xx = x + math.sin(f * 6.0 + seed + j) * szer
        st.put(spr, xx, yy, p, h=h * (0.6 + 0.9 * f), anchor=(0.5, 0.5),
               alpha=alpha * math.sin(math.pi * f), tint=tint, shadow=None, z=0.04 + j * 0.001)


def dym(st, t, x, y, p=P.rekwizyty - 0.01, skala=1.0, seed=1, ile=6):
    """Gęste jasne papierowe obłoczki dymu na ciemnym tle z miękkim cieniem."""
    para(st, t, x, y, p=p, n=ile, wys=150 * skala, szer=26 * skala, okres=1.8, alpha=0.82, seed=seed,
         h=46 * skala, tint=(0.94, 0.96, 0.98))


def plomien(st, t, x, y, p=P.rekwizyty, h=52, seed=1):
    """Papierowe języki ognia z bibuły (Z0.flame)."""
    fl = Z0.flame(seed % 4)
    sc = 1.0 + 0.14 * math.sin(t * 15 + seed)
    st.put(fl, x, y, p, h=h * sc, anchor=(0.5, 1.0), rot=math.sin(t * 11 + seed) * 7, shadow=(2, 3, 4, 0.3), z=0.05)


def iskry(st, t, t0, x, y, p=P.rekwizyty, seed=1, col=(1.0, 0.86, 0.35)):
    """Rozbłysk papierowych gwiazdek z bibuły po uderzeniu lub zdarzeniu."""
    dt = t - t0
    if not (0.0 <= dt <= 0.78):
        return
    sp = Z0.prop("gwiazdka")
    for k in range(8):
        ang = k * (math.tau / 8) + _rnd(seed + k) * 0.5
        spd = 130 + 110 * _rnd(seed * 3 + k)
        xx = x + math.cos(ang) * spd * dt
        yy = y + math.sin(ang) * spd * dt + 190 * dt * dt
        al = max(0.0, 1.0 - dt / 0.78)
        st.put(sp, xx, yy, p, h=20 * (1 - 0.35 * dt), anchor=(0.5, 0.5),
               rot=dt * 240 + k * 40, alpha=al, tint=col, shadow=(2, 3, 3, 0.35), z=0.4)


def papiery_deszcz(st, t, p=P.rekwizyty - 0.02, n=10, seed=1):
    """Fruwające kartki papieru opadające zygzakiem (wzór: Wall Street w Buffecie)."""
    spr = J.rek("dokument", tekst="SEC")
    for j in range(n):
        f = (t * 0.24 + j / n + _rnd(seed + j)) % 1.0
        xx = 120 + ((j * 137 + seed * 43) % 1040) + math.sin(f * 9.0 + j) * 55
        yy = lerp(-60, RAMPA - 20, f)
        st.put(spr, xx, yy, p, h=34, rot=math.sin(f * 10 + j) * 32, alpha=0.88 * math.sin(f * math.pi),
               shadow=(2, 3, 4, 0.3), z=-0.02)


def mrug(st, szk, t, t0, dl=0.14):
    """Naturalne mrugnięcie oczu lalki (kropki powiek w kolorze skóry na punktach oczu)."""
    if szk is None or not (t0 <= t < t0 + dl):
        return
    sk = tuple(c / 255.0 for c in J.SKORA)
    spr = Z0.prop("kulka")
    for u_, v_ in J.OCZY:
        x, y = szk["punkt"](u_, v_)
        st.put(spr, x, y, szk["p"], h=15 * szk["sc"] * 1.6, anchor=(0.5, 0.5), tint=sk, shadow=None, z=0.02)


def gwiazdki(st, szk, t, k=1.0, n=4, r=56):
    """Wirujące papierowe gwiazdki oszołomienia nad głową lalki."""
    if szk is None or k <= 0:
        return
    gx, gy = szk["punkt"](152, 42)
    sp = Z0.prop("gwiazdka")
    for j in range(n):
        a = t * 6.0 + j * math.tau / n
        st.put(sp, gx + math.cos(a) * r * szk["sc"] / 0.5, gy - 12 + math.sin(a) * 14, szk["p"], h=24 * k,
               anchor=(0.5, 0.5), rot=t * 200 + j * 40, shadow=(2, 3, 3, 0.35),
               z=0.09 if math.sin(a) > 0 else -0.09, tint=(1.0, 0.86, 0.3))


def lzy(st, t, t0, x, y, p=P.rekwizyty):
    """Komiczna fontanna papierowych łez z oczu (wyłącznie w scenie salonu tatuażu)."""
    dt = t - t0
    if dt < 0:
        return
    sp = J.rek("lza_pap")
    for strona in (-1, 1):
        for k in range(6):
            f = (dt * 1.55 + k / 6.0) % 1.0
            xx = x + strona * (18 + f * 135)
            yy = y - 35 * f + 155 * f * f
            st.put(sp, xx, yy, p, h=22, rot=strona * 45 * f, alpha=math.sin(f * math.pi),
                   shadow=(2, 3, 3, 0.3), z=0.35)


# ─── WIELOWARSTWOWE SCENOGRAFIE 2.5D (P.niebo → P.gory → P.miasto → P.wzgorza → P.droga → P.rampa) ───

def _staw_sciane(st, nazwa, podloze="drewno", rampa_k=1.0):
    st.put(J.sciana_nv(nazwa), CX, STOPY + 18, P.miasto, h=820, anchor=(0.5, 1.0), shadow=None)
    st.put(J.podloze_nv(podloze), CX, 604, P.droga, w=2200, anchor=(0.5, 0.0), shadow=None)
    rampa(st, rampa_k)


def _lampa_i_swiatlo(st, t, x, styl="biuro", kolor=(1.0, 0.86, 0.56), seed=760, alpha=0.28, klosz_tint=None):
    J.hang(st, J.lampa_nv(styl), x, 58, P.miasto + 0.03, 1.0, t, seed, h=68, drop=240, sway=0.55, tint=klosz_tint)
    st.put(J.glow(), x, 118, P.miasto + 0.032, w=420, anchor=(0.5, 0.5), mode="add",
           alpha=alpha, shadow=None, tint=kolor)


def sc_toronto09(st, t):
    """Gabinet prof. Hintona w Toronto 2009: nocne niebo z sypiącym śniegiem za oknem, dwa regały z książkami,
    okrągłe ciepłe światło zielonej lampy bankierskiej, dębowa podłoga i drewniana rampa."""
    st.put(J.niebo_nv("zima_tor"), CX, CY, P.niebo, w=2200, anchor=(0.5, 0.5), shadow=None)
    ox0, oy0, ox1, oy1 = _okno_prost(J.TORONTO_OKNO)
    st.put(J.ksiezyc_nv(), ox1 - 80, oy0 + 70, P.gory, h=68, anchor=(0.5, 0.5), shadow=None)
    sn = Z0.prop("kulka")
    for k in range(14):
        px = lerp(ox0 + 25, ox1 - 25, ((k * 73 + t * 18) % 400) / 400.0)
        py = lerp(oy0 + 20, oy1 - 20, ((k * 41 + t * 55) % 300) / 300.0)
        st.put(sn, px, py, P.gory + 0.004, h=8, alpha=0.82, tint=(0.95, 0.98, 1.0), shadow=None)
    _staw_sciane(st, "toronto09", podloze="drewno")
    # dwa wielowarstwowe regały z papierowymi książkami po bokach okna
    st.put(J.regal_ksiazek_nv(0), 210, STOPY + 6, P.wzgorza, h=490, anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.32))
    st.put(J.regal_ksiazek_nv(1), 1070, STOPY + 6, P.wzgorza, h=490, anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.32))
    _lampa_i_swiatlo(st, t, 640, styl="bankier", kolor=(0.74, 1.0, 0.72), seed=761, alpha=0.32)


def sc_biuro08(st, t, czerwien=0.0):
    """Warsztat/laboratorium inżynierskie NVIDIA 2006–2009: bogate stalowo-łupkowe ściany z półkami i dużym ekranem,
    lampa warsztatowa, wykładzina i czerwony blask alarmu przy Bumpgate/krachu."""
    _staw_sciane(st, "biuro08", podloze="biuro_wykl")
    _lampa_i_swiatlo(st, t, 320, styl="hala", kolor=(0.82, 0.94, 1.0), seed=762, alpha=0.22)
    _lampa_i_swiatlo(st, t, 960, styl="hala", kolor=(0.82, 0.94, 1.0), seed=763, alpha=0.22)
    if czerwien > 0:
        st.put(J.glow(), CX, 280, P.miasto + 0.02, w=720, anchor=(0.5, 0.5), mode="add",
               alpha=0.34 * czerwien, shadow=None, tint=(1.0, 0.28, 0.24))


def sc_sypialnia12(st, t, topnieje=0.0, drzwi_k=0.0):
    """Sypialnia Alexa Krizhevsky'ego w Toronto 2012: za wyciętym oknem noc z padającym śniegiem (topniejącym przy cieple),
    po prawej otwierane na zawiasie drzwi na korytarz (wchodzi tata z rachunkiem!), drewniana podłoga."""
    st.put(J.niebo_nv("zima_tor"), CX, CY, P.niebo, w=2200, anchor=(0.5, 0.5), shadow=None)
    ox0, oy0, ox1, oy1 = _okno_prost(J.SYPIALNIA_OKNO)
    sn = Z0.prop("kulka")
    for k in range(18):
        px = lerp(ox0 + 24, ox1 - 24, ((k * 67 + t * 24) % 420) / 420.0)
        py = lerp(oy0 + 24, oy1 - 24, ((k * 47 + t * (65 + 45 * topnieje)) % 310) / 310.0)
        st.put(sn, px, py, P.gory + 0.004, h=8 if topnieje < 0.5 else 6, alpha=0.85,
               tint=(0.95, 0.98, 1.0), shadow=None)
    # ciepłe wnętrze korytarza za drzwiami
    dx0, dy0, dx1, dy1 = _okno_prost(J.SYPIALNIA_DRZWI)
    _plama(st, dx0 - 8, dy0 - 8, dx1 + 8, dy1 + 8, P.gory, (218, 198, 162))
    _staw_sciane(st, "sypialnia12", podloze="drewno")
    # otwierane drzwi pokojowe
    st.put(J.drzwi_skrzydlo_nv((118, 88, 62)), dx0, dy1, P.miasto + 0.015, w=dx1 - dx0,
           sy=(dy1 - dy0) / 480.0 * (dx1 - dx0) / 220.0 if False else (dy1 - dy0) / ((dx1 - dx0) * 480 / 220),
           anchor=(0.0, 1.0), sx=max(0.06, 1.0 - 0.92 * ease(drzwi_k)), shadow=(2, 3, 5, 0.35))
    _lampa_i_swiatlo(st, t, 760, styl="biuro", kolor=(1.0, 0.88, 0.62), seed=764, alpha=0.25)


def sc_detal_wykres(st, t):
    """Detal wykresu na kremowym papierze milimetrowym z delikatnym ciepłym oświetleniem."""
    st.put(J.sciana_nv("detal_wykres"), CX, CY, P.miasto, h=960, anchor=(0.5, 0.5), shadow=None)
    st.put(J.glow(), CX, 200, P.miasto + 0.01, w=680, anchor=(0.5, 0.5), mode="add",
           alpha=0.16, shadow=None, tint=(1.0, 0.94, 0.8))


def sc_hala12(st, t, napis_tab="AI COMPANY", skresl="GAMING ONLY", postep=1.0):
    """Jasna, architektoniczna hala inżynierska Santa Clara 2012–2024: wielka biała tablica na osobnym planie,
    szmaragdowa posadzka, wiszące reflektory i drewniana rampa."""
    _staw_sciane(st, "hala12", podloze="hala")
    st.put(J.tablica_kredowa_nv("hala"), CX, 285, P.wzgorza, h=290, anchor=(0.5, 0.5), shadow=(4, 6, 8, 0.35))
    if napis_tab or skresl:
        spr = _tablica_tekst(napis_tab, skresl, postep > 0.5)
        st.put(spr, CX, 285, P.wzgorza + 0.004, h=220, anchor=(0.5, 0.5), blur=0, shadow=None)
    _lampa_i_swiatlo(st, t, 360, styl="hala", kolor=(0.82, 1.0, 0.86), seed=765, alpha=0.24)
    _lampa_i_swiatlo(st, t, 920, styl="hala", kolor=(0.82, 1.0, 0.86), seed=766, alpha=0.24)


def sc_dennys93(st, t, dzien=False):
    """Przydrożny bar Denny's przy Berryessa Road: wycięte okno na niebo Kalifornii (noc z palmami vs słoneczny dzień),
    czerwone kanapy loży za stolikiem, wiszący neonowy szyld i szachownica posadzki."""
    st.put(J.niebo_nv("dzien_kal" if dzien else "noc_kal"), CX, CY, P.niebo, w=2200, anchor=(0.5, 0.5), shadow=None)
    ox0, oy0, ox1, oy1 = _okno_prost(J.DINER_OKNO)
    st.put(J.gory_kalifornia_nv(), CX, oy1 + 12, P.gory, h=210, anchor=(0.5, 1.0), shadow=None,
           tint=(0.98, 0.96, 0.92) if dzien else (0.48, 0.52, 0.68))
    for px in (260, 1020):
        st.put(J.palma_nv(), px, oy1 + 18, P.gory + 0.005, h=270, anchor=(0.5, 1.0),
               rot=1.2 * math.sin(t * 1.4 + px), tint=(0.95, 0.95, 0.9) if dzien else (0.36, 0.42, 0.55), shadow=None)
    if dzien:
        st.put(J.slonce_nv(), 1020, 120, P.gory - 0.004, h=110, anchor=(0.5, 0.5), shadow=None)
    else:
        st.put(J.ksiezyc_nv(), 1020, 130, P.gory - 0.004, h=86, anchor=(0.5, 0.5), shadow=None)
    _staw_sciane(st, "diner93", podloze="diner_kafle")
    # charakterystyczne czerwone kanapy loży Denny's i wisząca lampa nad stołem
    st.put(J.kanapa_diner_nv(1), 330, STOPY + 2, P.wzgorza + 0.005, h=205, anchor=(0.5, 1.0), shadow=(4, 5, 6, 0.3))
    st.put(J.kanapa_diner_nv(-1), 950, STOPY + 2, P.wzgorza + 0.005, h=205, anchor=(0.5, 1.0), shadow=(4, 5, 6, 0.3))
    tabliczka_akcent(st, "DENNY'S · 24H", CX, 108, styl="czerwony" if not dzien else "zloto", h=44, p=P.miasto + 0.025)
    for lx, s0 in ((355, 767), (925, 777)):
        _lampa_i_swiatlo(st, t, lx, styl="diner", kolor=(1.0, 0.78, 0.46), seed=s0,
                         alpha=0.28 if not dzien else 0.14)


def sc_sequoia93(st, t):
    """Gabinet Dona Valentine'a (Sequoia Capital 1993): ciepła boazeria mahoniowa, słoneczne kalifornijskie wzgórza
    za wyciętym oknem, tykający zegar na ścianie i dyplomy w ramach."""
    st.put(J.niebo_nv("dzien_kal"), CX, CY, P.niebo, w=2200, anchor=(0.5, 0.5), shadow=None)
    ox0, oy0, ox1, oy1 = _okno_prost(J.SEQUOIA_OKNO)
    st.put(J.gory_kalifornia_nv(), 300, oy1 + 10, P.gory, h=200, anchor=(0.5, 1.0), shadow=None)
    st.put(J.chmura_nv(0), 220 + math.sin(t * 0.4) * 14, oy0 + 75, P.gory + 0.002, h=70, shadow=None)
    _staw_sciane(st, "sequoia93", podloze="drewno")
    # klasyczny zegar gabinetowy na ścianie po prawej (zero kWh z Toronto 2012!)
    zx, zy = 1045, 210
    st.put(J.rek("zegar_biurowy"), zx, zy, P.miasto + 0.02, h=142, anchor=(0.5, 0.5), blur=0, shadow=(3, 4, 5, 0.3))
    sek = math.floor(t)
    a = math.radians(sek * 6 - 90)
    st.line([(zx, zy), (zx + 44 * math.cos(a), zy + 44 * math.sin(a))], P.miasto + 0.022, width=3.0, color=(40, 34, 30))
    _lampa_i_swiatlo(st, t, 760, styl="biuro", kolor=(1.0, 0.9, 0.65), seed=768, alpha=0.25)


def sc_detal_nv1(st, t):
    """Zielona mata inżynierska z papieru z podziałką i ciepłym światłem lampy — do detali sprzętu i kart."""
    st.put(J.sciana_nv("detal_nv1"), CX, CY, P.miasto, h=960, anchor=(0.5, 0.5), shadow=None)
    st.put(J.glow(), CX + math.sin(t * 1.1) * 70, 220, P.miasto + 0.01, w=680, anchor=(0.5, 0.5),
           mode="add", alpha=0.20, shadow=None, tint=(0.68, 1.0, 0.78))


def sc_biuro96(st, t, drzwi_k=0.0):
    """Pierwsze biuro start-upu NVIDIA 1995–1997: jasnoszare ściany, tablica, otwierane drzwi na korytarz po prawej."""
    dx0, dy0, dx1, dy1 = _okno_prost(J.BIURO96_DRZWI)
    _plama(st, dx0 - 8, dy0 - 8, dx1 + 8, dy1 + 8, P.gory, (194, 182, 160))
    _staw_sciane(st, "biuro96", podloze="biuro_wykl")
    st.put(J.drzwi_skrzydlo_nv((112, 120, 134)), dx0, dy1, P.miasto + 0.015, w=dx1 - dx0,
           sy=(dy1 - dy0) / ((dx1 - dx0) * 480 / 220), anchor=(0.0, 1.0),
           sx=max(0.06, 1.0 - 0.92 * ease(drzwi_k)), shadow=(2, 3, 5, 0.35))
    _lampa_i_swiatlo(st, t, 540, styl="biuro", kolor=(1.0, 0.94, 0.76), seed=769, alpha=0.24)


def sc_tokio96(st, t, swit=False):
    """Gabinet Shoji w Tokio (Sega 1996 / sprzedaż akcji 1999): wielowarstwowa panorama wieżowców za wyciętym oknem,
    niebo nocy lub świtu ze wschodzącym słońcem na nitce, panele shoji i podłoga tatami."""
    st.put(J.niebo_nv("swit_tok" if swit else "noc_tok"), CX, CY, P.niebo, w=2200, anchor=(0.5, 0.5), shadow=None)
    ox0, oy0, ox1, oy1 = _okno_prost(J.TOKIO_OKNO)
    if swit:
        st.put(J.slonce_nv(), ox1 - 150, oy0 + 130, P.gory - 0.005, h=118, anchor=(0.5, 0.5), shadow=None)
    else:
        st.put(J.ksiezyc_nv(), ox1 - 140, oy0 + 80, P.gory - 0.005, h=76, anchor=(0.5, 0.5), shadow=None)
    st.put(J.wiezowce_tokio_nv(swit=swit), CX, oy1 + 8, P.gory, w=ox1 - ox0 + 80, anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.35))
    _staw_sciane(st, "tokio96", podloze="tatami")
    _lampa_i_swiatlo(st, t, CX, styl="diner", kolor=(1.0, 0.86, 0.62) if not swit else (0.94, 0.96, 1.0), seed=770, alpha=0.25)


def sc_nasdaq99(st, t):
    """Arena targów 3D i parkiet Nasdaq 1999–2000: szmaragdowo-purpurowe strefy, wiszące reflektory poza tekstem."""
    _staw_sciane(st, "nasdaq99", podloze="biuro_wykl")
    _lampa_i_swiatlo(st, t, 165, styl="hala", kolor=(0.32, 1.0, 0.45), seed=771, alpha=0.38, klosz_tint=(0.62, 1.0, 0.70))
    _lampa_i_swiatlo(st, t, 1060, styl="hala", kolor=(0.78, 0.34, 1.0), seed=772, alpha=0.38, klosz_tint=(0.88, 0.62, 1.0))


def sc_stanford04(st, t):
    """Sala wykładowa Stanforda 2004: słoneczne okna, osobna zielona tablica kredowa BrookGPU z ramą, podłoga dębowa."""
    _staw_sciane(st, "stanford04", podloze="drewno")
    st.put(J.tablica_kredowa_nv("stanford"), CX, 285, P.wzgorza, h=290, anchor=(0.5, 0.5), blur=0, shadow=(4, 6, 8, 0.35))
    _lampa_i_swiatlo(st, t, 460, styl="biuro", kolor=(1.0, 0.92, 0.72), seed=773, alpha=0.20)


def sc_detal_cuda(st, t):
    """Stół laboratoryjny do zbliżeń układów krzemowych CUDA i budowy DGX-1."""
    sc_detal_nv1(st, t)


def sc_openai16(st, t, drzwi_k=0.0):
    """Słoneczny loft OpenAI z czerwonej cegły w San Francisco (2016): wycięte okna na most Golden Gate i chmury,
    otwierane drzwi wejściowe po lewej (wchodzi Jensen z DGX-1!)."""
    st.put(J.niebo_nv("dzien_sf"), CX, CY, P.niebo, w=2200, anchor=(0.5, 0.5), shadow=None)
    st.put(J.golden_gate_nv(), 640, 445, P.gory, h=295, anchor=(0.5, 1.0), shadow=(3, 4, 5, 0.25))
    st.put(J.chmura_nv(1), 540 + math.sin(t * 0.45) * 18, 175, P.gory + 0.004, h=76, shadow=None)
    dx0, dy0, dx1, dy1 = _okno_prost(J.OPENAI_DRZWI)
    _plama(st, dx0 - 8, dy0 - 8, dx1 + 8, dy1 + 8, P.gory, (194, 186, 172))
    _staw_sciane(st, "openai16", podloze="drewno")
    st.put(J.drzwi_skrzydlo_nv((96, 102, 112)), dx0, dy1, P.miasto + 0.015, w=dx1 - dx0,
           sy=(dy1 - dy0) / ((dx1 - dx0) * 480 / 220), anchor=(0.0, 1.0),
           sx=max(0.06, 1.0 - 0.92 * ease(drzwi_k)), shadow=(2, 3, 5, 0.35))
    _lampa_i_swiatlo(st, t, 760, styl="biuro", kolor=(1.0, 0.95, 0.85), seed=774, alpha=0.22)


def sc_tatuaz17(st, t):
    """Salon tatuażu 2017: burgundowe ściany z oprawionymi wzorami z papieru, neonowy szyld i reflektor nad fotelem."""
    _staw_sciane(st, "tatuaz17", podloze="drewno")
    for lx, s0 in ((360, 775), (920, 776)):
        _lampa_i_swiatlo(st, t, lx, styl="diner", kolor=(1.0, 0.64, 0.86), seed=s0, alpha=0.28)


def sc_dennys_zewn(st, t):
    """Zewnętrzna fasada nocnego baru Denny's 1993: palmy Kalifornii na P.niebo/P.gory, ciepłe okna i zaparkowane auta."""
    st.put(J.niebo_nv("noc_kal"), CX, CY, P.niebo, w=2200, anchor=(0.5, 0.5), shadow=None)
    st.put(J.gory_kalifornia_nv(), CX, 385, P.gory, h=200, anchor=(0.5, 1.0), shadow=None, tint=(0.45, 0.50, 0.68))
    for px in (250, 1040):
        st.put(J.palma_nv(), px, 410, P.gory + 0.005, h=270, anchor=(0.5, 1.0),
               rot=1.4 * math.sin(t * 1.4 + px), tint=(0.38, 0.44, 0.58), shadow=None)
    st.put(J.ksiezyc_nv(), 1010, 115, P.gory - 0.004, h=84, anchor=(0.5, 0.5), shadow=None)
    for ox0, oy0, ox1, oy1 in [_okno_prost(o) for o in J.DINER_ZEWN_OKNA]:
        _plama(st, ox0 - 10, oy0 - 10, ox1 + 10, oy1 + 10, P.gory + 0.01, (246, 186, 98))
    _staw_sciane(st, "dennys_zewn", podloze="asfalt_noc")
    st.put(J.auto_retro_nv((74, 102, 134)), 340, STOPY - 6, P.rekwizyty - 0.02, h=110, anchor=(0.5, 1.0),
           shadow=(5, 7, 9, 0.42), z=0.05)
    st.put(J.auto_retro_nv((142, 68, 62)), 960, STOPY - 4, P.rekwizyty - 0.02, h=114, anchor=(0.5, 1.0),
           sx=-1.0, shadow=(5, 7, 9, 0.42), z=0.05)
    blink = 0.85 + 0.15 * math.sin(t * 9.0)
    tabliczka_akcent(st, "DENNY'S · 24H", CX, 128, styl="czerwony", h=54, p=P.miasto + 0.025, z=0.35)
    st.put(J.glow(), CX, 128, P.miasto + 0.03, w=520, anchor=(0.5, 0.5), mode="add",
           alpha=0.32 * blink, shadow=None, tint=(1.0, 0.72, 0.36))


def sc_nasdaq_parkiet(st, t):
    """Dedykowany parkiet giełdowy Nasdaq 1999: granatowe kolumny, złoty pasek i migające reflektory."""
    _staw_sciane(st, "nasdaq_parkiet", podloze="drewno")
    for lx, s0 in ((185, 781), (1095, 782)):
        _lampa_i_swiatlo(st, t, lx, styl="hala", kolor=(1.0, 0.90, 0.54), seed=s0, alpha=0.28)


def sc_autostrada_cuda(st, t, ruch=0.0):
    """10-pasmowa perspektywiczna autostrada obwodów CUDA (akt III pusta vs akt IV rozświetlona pędem neuronów)."""
    _staw_sciane(st, "autostrada_cuda", podloze="autostrada")
    st.put(J.glow(), CX, 200, P.miasto + 0.02, w=680, anchor=(0.5, 0.5), mode="add",
           alpha=0.18 + 0.24 * ruch, shadow=None, tint=(0.45, 1.0, 0.58))
    if ruch > 0:
        for k in range(28):
            f = (t * (1.25 + 0.3 * (k % 3)) + k * 0.17) % 1.0
            lane = (k % 9) - 4
            xx = CX + lane * lerp(22, 108, f * f)
            yy = lerp(338, STOPY - 26, f * f)
            ww = lerp(10, 44, f * f)
            st.put(Z0.prop("kulka"), xx, yy, P.rekwizyty + 0.02, h=ww, anchor=(0.5, 0.5),
                   alpha=0.88 * ruch, tint=(0.45, 1.0, 0.58) if k % 3 else (1.0, 0.92, 0.45),
                   shadow=None, z=0.15 + f * 0.2)


def swiatlo(st, w, t, dim=1.0, extra=(1.0, 1.0, 1.0)):
    """Końcowe światło sceny na prawdziwych atrybutach Stage (st.grade + st.dim z lekkim migotaniem lampy)."""
    pw = 0.45 if w.powaga else 0.0
    st.grade = (extra[0] * lerp(1.0, 0.92, pw), extra[1] * lerp(1.0, 0.94, pw), extra[2])
    st.dim = dim * (1.0 + 0.012 * noise(t, 5, 5.0))
