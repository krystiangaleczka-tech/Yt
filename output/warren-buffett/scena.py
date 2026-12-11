"""Świat filmu „The Richest Man on Earth Lived in a $31,500 House” (Warren Buffett, szkic B „Dom”, 8.12.2026): stan sceny,
kamera, światło, lalki i scenografie. Kopia świata Joulupukki (2.12.2026), a ten — „Bonnie and Clyde” i „Szamila”;
scenografie tego filmu są na końcu pliku (sekcja „Warren Buffett”), starsze zostają dla wspólnych funkcji.

Wzór: output/powstanie-japonii/scena.py (te same liczby lalek, kamery i światła). Stan świata liczy się z kamieni milowych
rozpiski (`po("cola")` = po ujęciu o kluczu „cola”), a nie z numerów ujęć — księga świata:
docs/filmy/warren-buffett/ujecia/ksiega.py. Ujęcie dostaje stan z początku, zmienia go w czasie (swoje wydarzenie) i woła
scenografię: `parkiet_sc()`, `omaha_sc()`, `drive_sc()`, `sklep_sc()`, `biuro42_sc()`, `waszyngton_sc()`, `kuchnia_sc()`,
`zaklad_sc()`, `biuro50_sc()`, `columbia_sc()`.

Lalki stawia silnik układu (output/warren-buffett/uklad_wb.py → uklad.py): ręce z łokciem, rzeczy w dłoni z właścicielem,
kontrola każdej klatki (Wytyczne 1.32).
"""
import math
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "docs/filmy/warren-buffett/ujecia"))

import zestaw_wb as J  # noqa: E402  (dokłada output/pierwszy-cesarz do ścieżki: papier.py, zestaw.py)
from dane import ujecia  # noqa: E402
from papier import CX, CY, H, W, Cam, back, clamp, ease, ease_out, noise, settle  # noqa: E402,F401

Z0 = J.Z0
P = J.P
KOL = [u[2] for u in ujecia()]
I = {k: n for n, k in enumerate(KOL)}

RAMPA = 676  # górna krawędź rampy: lalki stoją za nią
STOPY = 708  # linia stóp lalek na planie lalek (stopy chowają się za rampą)
DROGA_Y = 694  # linia kół aut na planie aut (P.auta)
BUDOWA = {"t": None}  # render: sekundy od początku budowania dekoracji w bieżącym ujęciu (None — dekoracja już stoi)
# Sekundy z uwag i markerów reżysera są na osi Studio, w ujęciu z prawdziwym nagraniem lektora; akcja ujęcia biegnie w rytmie
# tempa lektora (render.czas_akcji). render ustawia CZAS["akcji"]: (klucz ujęcia, sekunda na osi) → czas akcji.
CZAS = {"akcji": None}


def rs(klucz, s):
    """Sekunda reżysera w ujęciu `klucz` (oś Studio) → czas akcji ujęcia; bez renderu (np. testy) bez zmian."""
    f = CZAS["akcji"]
    return f(klucz, s) if f else s


def dekoracja(st, *a, **kw):
    """st.put dla kawałka dekoracji stawianego wprost w ujęciu (kurtyny przed ukłonami): stoi od początku budowy, nie czeka
    jak rekwizyt (render.po_budowie)."""
    st.put(*a, **kw)


def wejscie(d=1.0, dur=0.6):
    """Aktorzy i auta wchodzą dopiero, gdy dekoracja się zbuduje (ujęcie otwierające scenę)."""
    b = BUDOWA["t"]
    return 1.0 if b is None else pr(b, d, dur)
P.auta = 0.78
P.droga_dal = 0.58


class Stan(dict):
    __getattr__ = dict.__getitem__
    __setattr__ = dict.__setitem__


def stan(i):
    """Stan świata na początku ujęcia i (od 0) — księga świata Buffetta (ujecia/ksiega.py): porę dnia, epokę i rzeczy
    w miejscu ustawiają scenografie ujęć (omaha_sc „noc”/„rano”, wiek Warrena W1–W5 na skoku daty), więc stan niesie tylko
    to, co wspólne: zawieszki z datami i podpisami, światło, powagę (od śmierci Mungera, akt IV)."""
    po = lambda k: k in I and i > I[k]
    return Stan(build=None, noc=0.0, sun=1.0, sun_xy=(905, 110), moon=0.0, clouds=[1.0, 1.0, 1.0], zawieszki=[], kulisy=True,
                mgla=0.0, powaga=0.4 if po("krzeslo") else 0.0)


# ---------- czas, kamera, światło ----------

def lerp(a, b, k):
    return a + (b - a) * k


def pr(t, a, d):
    """Postęp 0..1 wydarzenia, które zaczyna się w chwili a i trwa d sekund."""
    return clamp((t - a) / d)


def bk(w, d, dur=0.7):
    """Postęp wjazdu elementu dekoracji przy zmianie scenografii (w.build — sekundy od początku budowania)."""
    b = w.get("build")
    return 1.0 if b is None else pr(b, d, dur)


def kam(st, t, i, x, y, m, pf, lens=None, truck=0.6, drift=1.0, shake=0.0):
    """Kamera ujęcia: wózek jedzie bokiem (paralaksa), kierunek zmienia się co ujęcie, lekkie pływanie z ręki."""
    r = random.Random(int(t * 24) + i)
    T = st.__dict__.get("T", 6.0)
    side = 1 if i % 2 == 0 else -1
    slide = side * 34 * drift * (min(t, T) / max(T, 0.1) - 0.5) / max(1.0, m ** 0.5)
    st.cam = Cam(x, y, m, pf, lens, truck, dx=slide + 9 * drift * noise(t, 91 + i, 0.12) + 2.6 * drift * noise(t, 93 + i, 0.3)
                 + shake * r.uniform(-1, 1), dy=1.8 * drift * noise(t, 92 + i, 0.19) + shake * r.uniform(-1, 1), trucky=0.0)
    st.focus = pf


def swiatlo(st, w, t, extra=(1.0, 1.0, 1.0), dim=1.0):
    """Dzień albo noc (w.noc 0..1) + migotanie lampy sceny; od Grapevine chłodniejsze, przygaszone światło (powaga)."""
    n = w.noc
    g = (lerp(1.0, 0.62, n), lerp(1.0, 0.72, n), 1.0)
    pw = w.get("powaga", 0.0)
    g = (g[0] * lerp(1.0, 0.93, pw), g[1] * lerp(1.0, 0.95, pw), g[2])
    st.grade = tuple(a * b for a, b in zip(g, extra))
    st.dim = dim * (1 + 0.012 * noise(t, 5, 5.0)) * lerp(1.0, 0.9, n)


# ---------- lalki ----------

def _off(du, dv, rot):
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return c * du - s * dv, s * du + c * dv


OCZY = ((137, 124), (171, 122))  # środki oczu na arkuszu korpusu (zestaw_bc._korpus_img)
CZUBEK_GLOWY = (152, 70)
USTA = (174, 160)
SLOMA = {"gault"}  # źdźbło słomy w ustach we wszystkich ujęciach (marker reżysera 23.11, ujęcie „noc”)


def lalka(st, t, key, x, h=300, k=1.0, y=STOPY, p=None, flip=1.0, lean=0.0, sink=0.0, lift=0.0, rece=(0.0, 0.0), tint=None,
          trzyma=None, seed=None, hop=0.0, alpha=1.0, shadow=True, blur=None, oczy_x=0.0, gwiazdki=0.0, kuleje=0.0, siedzi=False,
          skrot=(1.0, 1.0), tyl_przed=False, trzyma_tyl=None, kapelusz_reka=False, kapelusz_rot=0.0):
    """Lalka na patyczku: wysuwa się zza rampy (k), opada pod nią (sink), obraca się (flip: 1 w prawo, -1 w lewo),
    pochyla (lean, stopnie). hop — podskok przy jeździe na listwie (z położenia x). kuleje — przy jeździe lalka kołysze się
    na jedną stronę (Bonnie po Wellington, Clyde po Eastham). trzyma = (sprite, wysokość, kotwica, obrót, za_ręką).
    oczy_x — śmierć: X na oczach; gwiazdki — zamroczenie (słownik znaków, wytyczne 1.20). skrot = (przednia, tylna) — skrót ręki
    zgiętej ku kamerze (dłoń przy ustach: ręka jest jednym odcinkiem, więc zgięcie w łokciu gra jej skrócenie); tyl_przed — tylna
    ręka przed tułowiem (sięga do ust albo przez pierś, kiedy przednia trzyma rewolwer; marker reżysera 21.11, ujęcie 12).
    trzyma_tyl — rzecz w tylnej dłoni (jedna ręka — jedna rzecz, 1.28; pióro i zeszyt Bonnie, marker 23.11).
    kapelusz_reka — nakrycie głowy zdjęte i trzymane w przedniej dłoni (tak, jak leżało na głowie, gdy dłoń była przy czubku
    głowy — zamiana w jednej klatce, 1.28), kapelusz_rot — jego przechył (uchylanie). Lalki z SLOMA mają źdźbło w ustach.
    Zwraca położenie dłoni."""
    seed = sum(map(ord, key)) if seed is None else seed
    k = k * wejscie(1.0 + 0.08 * (seed % 5))
    if k <= 0 or sink >= 1:
        return None
    f = J.figura(key)
    p = P.lalki + 0.01 if p is None else p
    sc = h / f.wys
    yy = y + (1 - back(k, 1.2)) * h * 1.1 + ease(sink) * h * 1.12 - lift - abs(math.sin(x / 26.0)) * hop
    rot = 0.5 * noise(t, seed, 0.45) + lean + settle((k - 0.75) / 0.25 if k < 1 else 0, 1.5, 3) + kuleje * 4 * math.sin(x / 30.0)
    flip = math.copysign(max(abs(flip), 0.035), flip)
    af = (f.cw / 2, f.stopa)
    ax, ay = af[0] / f.cw, af[1] / f.ch
    out = None
    kw = dict(tint=tint, alpha=alpha, shadow=shadow, blur=blur)
    for name, ang, sk in (("tyl", rece[1], skrot[1]), ("przod", rece[0], skrot[0])):
        bx, by = f.bark[name]
        dx, dy = _off((bx - af[0]) * sc * flip, (by - af[1]) * sc, rot)
        sx_, sy_ = x + dx, yy + dy
        arot = rot - flip * ang
        z = (0.03 if tyl_przed else -0.05) if name == "tyl" else 0.05
        st.put(f.arm, sx_, sy_, p, h=f.ah * sc, anchor=(f.zawias[0] / f.aw, f.zawias[1] / f.ah), rot=arot, sx=flip, sy=sk, z=z, **kw)
        hx, hy = _off(0, f.dlon * sc * sk, arot)
        if name == "przod":
            out = (sx_ + hx, sy_ + hy, arot)
        elif trzyma_tyl:
            spr_, ph_, anc_, orot_, follow_ = trzyma_tyl[:5]
            st.put(spr_, sx_ + hx, sy_ + hy, p, h=ph_, anchor=anc_, rot=(arot if follow_ else rot) + orot_ * flip, sx=flip,
                   z=z + 0.004, **kw)
    kap = f.kapelusz if kapelusz_reka else None
    st.put(f.siedzi if siedzi else (f.bez_kapelusza if kap else f.body), x, yy, p, h=f.ch * sc, anchor=(ax, ay), rot=rot, sx=flip, **kw)
    kk = f.s["szer"]
    na_ark = lambda u, v: _off((f.cw / 2 + (u - 150) * kk - af[0]) * sc * flip, (v - af[1]) * sc, rot)
    if kap and out:
        spr_k, (hxp, hyp) = kap
        gx, gy = f.cw / 2 + (CZUBEK_GLOWY[0] - 150) * kk, CZUBEK_GLOWY[1] + 22
        ox, oy = _off((hxp - gx) * sc * flip, (hyp - gy) * sc, rot + kapelusz_rot * flip)
        st.put(spr_k, out[0] + ox, out[1] + oy, p, h=spr_k.h * sc, anchor=(0.5, 0.5), rot=rot + kapelusz_rot * flip, sx=flip, z=0.06, **kw)
    if key in SLOMA and not siedzi:
        ux, uy = na_ark(*USTA)
        st.put(J.rek("slomka"), x + ux, yy + uy + 2 * sc, p, h=6 * sc / 0.9, anchor=(0.04, 0.5), rot=rot + 18 * flip, sx=flip, z=0.065,
               shadow=None, tint=tint, alpha=alpha)
    if oczy_x > 0:
        for u, v in OCZY:
            ex, ey = na_ark(u, v)
            st.put(Z0.prop("x_oko"), x + ex, yy + ey, p, h=24 * sc * back(min(1.0, oczy_x), 1.6), anchor=(0.5, 0.5), rot=rot,
                   shadow=None, z=0.07, alpha=alpha)
    if gwiazdki > 0:
        cx_, cy_ = na_ark(*CZUBEK_GLOWY)
        for n in range(4):
            a = t * 6.0 + n * math.pi / 2
            st.put(Z0.prop("gwiazdka"), x + cx_ + math.cos(a) * 70 * sc, yy + cy_ - 18 * sc + math.sin(a) * 16 * sc, p,
                   h=30 * sc * gwiazdki, anchor=(0.5, 0.5), rot=t * 200 + n * 40, shadow=(2, 3, 3, 0.35),
                   z=0.09 if math.sin(a) > 0 else -0.09)
    if trzyma and out:
        spr, ph, anc, orot, follow = trzyma[:5]
        zz = trzyma[5] if len(trzyma) > 5 else 0.08  # 0.08: przed ręką; 0.02: za dłonią (dłoń widać na rzeczy — gazeta)
        # rzecz z napisem (gazeta, zdjęcie, list) nie odbija się razem z lalką zwróconą w lewo — napis byłby lustrzany
        # (przegląd 19.11: „TEXAS TRIBUNE” i „DEPRESSION DEEPENS” od tyłu w rękach klienta kawiarni)
        napis = spr.name.startswith(("gazeta", "zdjecie", "rek-list", "rek-pardon", "rek-parole", "rek-plakat"))
        st.put(spr, out[0], out[1], p, h=ph, anchor=anc, rot=(out[2] if follow else rot) + orot * flip, sx=1.0 if napis else flip, z=zz, **kw)
    return out


# ---- biomechanika lalki (Wytyczne 1.28): ręka to jeden odcinek od barku do dłoni, więc dłoń sięga tylko punktów w odległości
# długości ręki od barku. Najpierw punkt (filiżanka, blat, dłoń partnera), potem kąt ręki z tego punktu — nigdy odwrotnie.
def bark(key, x, h=300, y=STOPY, flip=1.0, lean=0.0, sink=0.0, lift=0.0, ktora="przod", skrot=1.0):
    """Bark lalki w kadrze i długość ręki do dłoni: (x, y, L); skrot — ręka zgięta ku kamerze (lalka(skrot=…))."""
    f = J.figura(key)
    sc = h / f.wys
    yy = y + ease(sink) * h * 1.12 - lift
    af = (f.cw / 2, f.stopa)
    bx, by = f.bark[ktora]
    dx, dy = _off((bx - af[0]) * sc * flip, (by - af[1]) * sc, lean)
    return x + dx, yy + dy, f.dlon * sc * skrot


def siegnij(key, x, cel, h=300, y=STOPY, flip=1.0, lean=0.0, sink=0.0, lift=0.0, ktora="przod"):
    """Kąt ręki (do `rece`), przy którym dłoń wskazuje punkt `cel`; drugi wynik: czy dłoń go dosięga (odległość ≤ ręka)."""
    sx, sy, L = bark(key, x, h, y, flip, lean, sink, lift, ktora)
    dx, dy = cel[0] - sx, cel[1] - sy
    arot = math.degrees(math.atan2(-dx, dy))
    return (lean - arot) * flip, math.hypot(dx, dy) <= L * 1.06


def dlon(key, x, kat, h=300, y=STOPY, flip=1.0, lean=0.0, sink=0.0, lift=0.0, ktora="przod", skrot=1.0):
    """Położenie dłoni przy kącie ręki `kat` (także dla ręki tylnej, która nie ma `trzyma`)."""
    sx, sy, L = bark(key, x, h, y, flip, lean, sink, lift, ktora, skrot)
    hx, hy = _off(0, L, lean - flip * kat)
    return sx + hx, sy + hy


def do_punktu(key, x, cel, h=300, y=STOPY, flip=1.0, lean=0.0, sink=0.0, lift=0.0, ktora="przod"):
    """Kąt i skrót ręki (do `rece` i `skrot`), przy których dłoń leży dokładnie w punkcie `cel` bliżej barku niż długość ręki
    (dłoń przy ustach, na guziku, przy kieszeni): ręka zgina się ku kamerze, więc w rysunku jest krótsza."""
    sx, sy, L = bark(key, x, h, y, flip, lean, sink, lift, ktora)
    kat, _ = siegnij(key, x, cel, h, y, flip, lean, sink, lift, ktora)
    return kat, clamp(math.hypot(cel[0] - sx, cel[1] - sy) / L, 0.35, 1.0)


def stan_przy(key, cel, kat, h=300, y=STOPY, flip=1.0, lean=0.0, sink=0.0, lift=0.0):
    """x lalki, przy którym dłoń wyciągnięta pod kątem `kat` trafia w x punktu `cel` (lalka podchodzi do rzeczy,
    a nie rzecz przyskakuje do dłoni)."""
    sx, sy, L = bark(key, 0.0, h, y, flip, lean, sink, lift)
    arot = lean - flip * kat
    hx, _ = _off(0, L, arot)
    return cel[0] - sx - hx


def punkt(key, x, h, u, v, y=STOPY, flip=1.0, rot=0.0, lift=0.0):
    """Punkt (u, v) arkusza korpusu lalki w kadrze (np. usta — do cygara, ręka — do sztywnego rekwizytu)."""
    f = J.figura(key)
    sc = h / f.wys
    kk = f.s["szer"]
    af = (f.cw / 2, f.stopa)
    dx, dy = _off((f.cw / 2 + (u - 150) * kk - af[0]) * sc * flip, (v - af[1]) * sc, rot)
    return x + dx, y - lift + dy


def cien(st, t, key, x, h, y, p, **kw):
    """Sylwetka lalki w teatrze cieni (czarna, lekko rozmyta, bez własnego cienia)."""
    kw.setdefault("alpha", 1.0)  # pełna czerń: przy przezroczystości ręce rysowały „X” na tułowiu
    return lalka(st, t, key, x, h, y=y, p=p, tint=(0.08, 0.06, 0.05), shadow=None, blur=1.6, **kw)


def jazda(t, a, d, x0, x1, ease_fn=None):
    """Położenie w chwili t przy przejeździe z x0 do x1 w czasie [a, a + d] (łagodny start i koniec)."""
    k = pr(t, a, d)
    return lerp(x0, x1, (ease_fn or ease)(k)), k


# ---------- auta ----------

def auto(st, t, x, h=230, y=DROGA_Y, p=None, flip=1.0, kolor="szary", napis=None, dziury=0, droga=None, pasazerowie=(), tint=None,
         alpha=1.0, shadow=True, kurz=False, przechyl=0.0, lift=0.0, blur=None, szyby=True, kola=True):
    """Ford V8 z boku. (x, y) — środek między kołami na linii jezdni; h — wysokość auta w kadrze. droga — przejechana droga
    w px kadru (obraca koła; domyślnie z x). pasazerowie = [(klucz lalki, indeks miejsca 0 — tył, 1 — kierowca, ręce)]."""
    p = P.auta if p is None else p
    spr = J.ford(kolor, napis, dziury, kurz, lustro=bool(napis) and flip < 0)  # napis na drzwiach nigdy lustrzany
    k = h / 360.0
    kb = wejscie(0.9)
    if kb <= 0:
        return spr
    yb = y - lift + (1 - back(kb, 1.2)) * h * 1.3
    kw = dict(tint=tint, alpha=alpha, blur=blur)
    for poz in pasazerowie:  # (klucz, miejsce: 0/1 albo (x, y) głowy na arkuszu auta, ręce[, obrót: -1 — twarzą do tyłu])
        key, miejsce, rece = poz[:3]
        hx, hy = J.FORD_GLOWY[miejsce] if isinstance(miejsce, int) else miejsce
        dh = h * 0.92  # wysokość lalki
        sx_ = x + (hx - 450) * k * flip
        glowa_y = yb + (hy - 356) * k
        stopy = glowa_y + (676 - 128) / 614.0 * dh
        lalka(st, t, key, sx_, dh, y=stopy, p=p - 0.004, flip=flip * (poz[3] if len(poz) > 3 else 1), rece=rece, lean=przechyl, shadow=None,
              siedzi=True, trzyma=poz[4] if len(poz) > 4 else None, **kw)
    st.put(spr, x, yb, p, h=h, anchor=(0.5, 356 / 360.0), rot=przechyl, sx=flip, shadow=shadow, **kw)
    if szyby:
        st.put(J.ford_szyby(), x, yb, p + 0.001, h=h, anchor=(0.5, 356 / 360.0), rot=przechyl, sx=flip, shadow=None, alpha=0.42 * alpha,
               tint=tint, blur=blur)
    if kola:
        dr = x if droga is None else droga
        for kx, ky in J.KOLO_FORDA:
            ox, oy = _off((kx - 450) * k * flip, (ky - 356) * k, przechyl)
            st.put(J.kolo(), x + ox, yb + oy, p + 0.002, h=2 * J.KOLO_R * k, anchor=(0.5, 0.5),
                   rot=-dr / (J.KOLO_R * k) * 57.3 * flip, shadow=(3, 4, 4, 0.35), **kw)
    return spr


def motocykl(st, t, x, h=150, y=DROGA_Y, p=None, flip=1.0, jezdziec=None, droga=None, rot=0.0, tint=None, alpha=1.0, blur=None):
    """Motocykl policji drogowej; jezdziec — klucz lalki (siedzi: stoi za maszyną, widać go od pasa w górę)."""
    p = P.auta if p is None else p
    k = h / 300.0
    if jezdziec:
        dh = h * 1.55
        lalka(st, t, jezdziec, x - 30 * k * flip, dh, y=y + 0.25 * h - 40 * k, p=p - 0.004, flip=flip, rece=(70, 60), shadow=None, tint=tint,
              alpha=alpha, blur=blur, siedzi=True)
    st.put(J.motocykl(), x, y, p, h=h, anchor=(0.5, 296 / 300.0), rot=rot, sx=flip, tint=tint, alpha=alpha, blur=blur)
    dr = x if droga is None else droga
    for kx, ky in J.MOTO_KOLA:
        ox, oy = _off((kx - 260) * k * flip, (ky - 296) * k, rot)
        st.put(J.kolo(46), x + ox, y + oy, p + 0.002, h=92 * k, anchor=(0.5, 0.5),
               rot=-dr / (46 * k) * 57.3 * flip, tint=tint, alpha=alpha, blur=blur)


def ciezarowka(st, t, x, h=220, y=DROGA_Y, p=None, flip=1.0, lewarek=0.0, kierowca=None):
    """Ciężarówka Ivy'ego; lewarek 0..1 — podniesiona na lewarku pod kabiną. Markery reżysera 23.11 („niżej to koło w ziemię”,
    „podnieś wyżej przód auta i tył niżej”): obraca się wokół tylnego koła, które stoi na ziemi, a przód z przednim kołem
    wisi wyraźnie wyżej na lewarku."""
    p = P.auta if p is None else p
    k = h / 360.0
    przechyl = -7.0 * lewarek * flip
    kx0, ky0 = J.CIEZ_KOLA[0]
    tyl = (x + (kx0 - 410) * k * flip, y + (ky0 - 350) * k)  # oś tylnego koła: zostaje na ziemi
    ox, oy = _off((410 - kx0) * k * flip, (350 - ky0) * k, przechyl)
    bx, by = tyl[0] + ox, tyl[1] + oy + 3 * lewarek
    if kierowca:
        kx_, ky_ = _off((494 - 410) * k * flip, -230 * k, przechyl)
        lalka(st, t, kierowca, bx + kx_, h * 0.92, y=by + ky_ + (676 - 128) / 614 * h * 0.92, p=p - 0.004, flip=flip, shadow=None)
    st.put(J.ciezarowka(), bx, by, p, h=h, anchor=(0.5, 350 / 360.0), rot=przechyl, sx=flip)
    for n, (kx, ky) in enumerate(J.CIEZ_KOLA):
        wx, wy = _off((kx - 410) * k * flip, (ky - 350) * k, przechyl)
        st.put(J.kolo(52), bx + wx, by + wy + (4 * lewarek if n == 0 else 0), p + 0.002, h=104 * k, anchor=(0.5, 0.5))
    if lewarek > 0:
        jx, jy = _off((676 - 410) * k * flip, 0, przechyl)
        st.put(J.lewarek(), bx + jx, y + 4, p + 0.003, h=max(1.0, (y + 4) - (by + jy) + 6), anchor=(0.5, 1.0))


# ---------- znaki teatru ----------

def podpis(w, t, txt, x, y, t0, dur=2.8):
    """Tabliczka z imieniem i rolą nad postacią przy jej pierwszym pojawieniu się (wytyczne 1.15) albo okrzyk ze słownika
    znaków („HA HA!”, „AW!”; 1.20): zjeżdża na nitce w t0, po dur s odjeżdża w górę. (x, y) — środek górnej krawędzi."""
    w.zawieszki = list(w.zawieszki) + [(txt, x, y, pr(t, t0, 0.9) * (1 - pr(t, t0 + dur, 0.6)))]


def iks(st, x, y, t, t0, h=200, p=None, mig=2):
    """Czerwony krzyż nad postacią: miga mig razy od chwili t0 (wyrok, śmierć; słownik znaków 1.20)."""
    p = P.rekwizyty + 0.03 if p is None else p
    for n in range(mig):
        a = t0 + n * 0.48
        if a <= t < a + 0.3:
            k = pr(t, a, 0.08)
            st.put(Z0.prop("x"), x, y, p, h=h * (0.8 + 0.2 * back(k, 1.6)), anchor=(0.5, 0.5), rot=-4 + 8 * n, shadow=(4, 6, 6, 0.45))


def _w_kadrze(st, x, y, p, szer, wys=46, m=36):
    """Punkt zawieszenia tabliczki przesunięty tak, żeby cała tabliczka była w kadrze tej kamery (szkic E, 28.11: zawieszki
    miejsca na y = 40 uciekały za górną krawędź, kiedy kamera była przybliżona albo opuszczona). Margines 36 px, nie 14:
    szeroka tabliczka kołysze się na nitce i przy 14 px jej róg chował się za górną krawędzią (Gemini 3.12, akt IV
    00:49–00:58: „JOULUPUKKI, KNOCK KNOCK bywają ucięte przez krawędź kadru”)."""
    cam = getattr(st, "cam", None)
    if cam is None:
        return x, y
    a0, ax, ay = cam.screen(0, 0, p), cam.screen(1, 0, p), cam.screen(0, 1, p)
    kx, ky = ax[0] - a0[0], ay[1] - a0[1]
    if not kx or not ky:
        return x, y
    sw = lambda sx: (sx - a0[0]) / kx
    sh = lambda sy: (sy - a0[1]) / ky
    y = max(y, sh(m))
    y = min(y, sh(H - 70) - wys)  # nad pasem napisów
    # z boków margines tytułowy 64 px (5 % szerokości), nie 36: Gemini 4.12 (próbka na telefon, akt IV 00:32) — „BURNED: 30
    # przy krawędzi, daj mu bezpieczny margines”; na telefonie róg kadru zasłania palec i zaokrąglenie ekranu
    mx = max(m, 64)
    lo, hi = sw(mx) + szer / 2, sw(W - mx) - szer / 2
    if lo < hi:
        x = min(max(x, lo), hi)
    return x, y


def zawieszki(st, t, w):
    for txt, x, y, k in w.zawieszki:
        spr = J.tag(txt)
        x, y = _w_kadrze(st, x, y, P.rekwizyty + 0.02, spr.w * 46 / spr.h)
        J.hang(st, spr, x, y, P.rekwizyty + 0.02, k, t, 90 + len(txt), drop=460, sway=1.6, h=46, shadow=(4, 6, 6, 0.4))


def blysk(st, x, y, p, t, t0, r=260, kolor=(1.0, 0.9, 0.6), dl=0.12):
    """Błysk (strzał, flesz): jasna plama światła dodana na chwilę."""
    if t0 <= t < t0 + dl:
        st.put(J.glow(), x, y, p, w=r, anchor=(0.5, 0.5), mode="add", alpha=0.9 * (1 - (t - t0) / dl), shadow=None, tint=kolor)


# ---------- wspólne kawałki scenografii ----------

def niebo(st, w, noc=None):
    n = w.noc if noc is None else noc
    if w.get("zmierzch") and 0.01 < n < 0.99:
        # noc zapada albo mija w trakcie ujęcia (reżyser 24.11, ujęcia 20–21: „w połowie zmieniłbym słońce na księżyc, ściemnił
        # na noc”, „z ciemności i księżyca zmienić na słońce”): papier nocy kładzie się na papier dnia coraz mocniej
        st.put(J.niebo_sp(False), CX, CY, P.niebo, w=1760, anchor=(0.5, 0.5), shadow=None)
        st.put(J.niebo_sp(True), CX, CY, P.niebo + 0.0005, w=1760, anchor=(0.5, 0.5), shadow=None, alpha=n)
        return
    st.put(J.niebo_sp(n > 0.5), CX, CY, P.niebo, w=1760, anchor=(0.5, 0.5), shadow=None)


def gwiazdy(st, t, k, seed=0, n=16, obszar=(70, 1210, 40, 250)):
    """Gwiazdy z papieru na nitkach (noc, reżyser 24.11: „dodał gwiazdy”): k 0..1 — zjeżdżają po kolei z góry (k maleje —
    wjeżdżają z powrotem w górę); migoczą, każda w swoim rytmie."""
    if k <= 0:
        return
    r = random.Random(seed)
    for i in range(n):
        x, y, sz, v = r.uniform(*obszar[:2]), r.uniform(*obszar[2:]), r.uniform(16, 30), r.uniform(2.5, 6.0)
        ki = clamp(k * 1.7 - 0.7 * i / n)
        if ki <= 0:
            continue
        mig = 0.78 + 0.22 * math.sin(t * v + i * 2.1)
        J.hang(st, Z0.prop("gwiazdka"), x, y, P.slonce + 0.0004 * i, ki, t, 600 + seed + i, h=sz * mig, drop=360 + y, sway=0.9,
               tint=(1.0, 0.96, 0.72), shadow=(2, 3, 4, 0.3))


def slonce(st, t, w, k=None, xy=None, alpha=1.0):
    k = w.sun if k is None else k
    x, y = xy or w.sun_xy
    if k > 0 and w.noc < 0.5:
        st.put(J.glow(), x, y + 85 - (1 - back(k, 1.1)) * 520, P.slonce, w=620, anchor=(0.5, 0.5), mode="add", alpha=0.30 * ease(k) * alpha,
               shadow=None, z=-1)
        J.hang(st, J.slonce_bc(), x, y, P.slonce, k, t, 1, w=140, shadow=(5, 7, 9, 0.30), haze=0.1)


def ksiezyc(st, t, k, x=980, y=150, p=None):
    p = P.slonce if p is None else p
    if k > 0:
        st.put(J.glow(), x, y + 54 - (1 - back(k, 1.1)) * 480, p, w=560, anchor=(0.5, 0.5), mode="add", alpha=0.26 * ease(k),
               shadow=None, tint=(0.75, 0.85, 1.0), z=-1)
        J.hang(st, J.moon(), x, y, p, k, t, 2, drop=480, w=96, shadow=(5, 7, 9, 0.3))


def chmury(st, t, w, k=(1.0, 1.0, 1.0), haze=1.0):
    for i, (name, x, y, wd) in enumerate((("cloud_left", 230, 70, 520), ("cloud_center", 690, 34, 560), ("cloud_right", 1090, 120, 460))):
        J.hang(st, J.S(name, 0.5), x + 6 * noise(t, 30 + i, 0.08), y, P.chmury + i * 0.008, min(k[i], bk(w, 0.1 + 0.15 * i, 0.9)), t, 4 + i,
               w=wd, sway=0.5, strings=(0.3, 0.7), shadow=(7, 10, 11, 0.26), haze=0.08 * haze,
               tint=((lerp(1.0, 0.55, w.noc), lerp(1.0, 0.58, w.noc), lerp(1.0, 0.7, w.noc)) if w.get("zmierzch") and w.noc > 0.01
                     else (0.55, 0.58, 0.7) if w.noc > 0.5 else None))


def rampa(st, k=1.0):
    """Rampa sceny; w układzie (uklad.py) to obiekt „rampa” — chowa stopy lalek i jest dozwolonym zasłonięciem w kontroli
    „widać ≥ …” (Wytyczne 1.32)."""
    if k > 0:
        u = getattr(st, "uklad", None)
        if u is not None:
            u.put("rampa", J.stage_floor(), CX, RAMPA + (1 - ease_out(k)) * 90, P.rampa, w=2100, anchor=(0.5, 0.0), shadow=(0, -7, 9, 0.45))
            return
        st.put(J.stage_floor(), CX, RAMPA + (1 - ease_out(k)) * 90, P.rampa, w=2100, anchor=(0.5, 0.0), shadow=(0, -7, 9, 0.45))


def kulisy(st, t, w, dol=True, gora=True, gazeta=True):
    """Przedplan: róg pierwszej strony gazety zwisający z góry kadru i suche trawy przy rampie — nieostre, mijają kamerę
    najszybciej (rama „z papieru”, księga świata: teatr z gazet)."""
    if not w.kulisy:
        return
    if gora and gazeta:  # przedplan: gałąź z liśćmi zwisająca z góry kadru (nieostra)
        st.put(Z0.bough(1), -60, -120, 0.95, w=420, anchor=(0.0, 0.0), rot=-8 + 1.5 * noise(t, 301, 0.3), blur=4.0,
               shadow=(8, 12, 16, 0.35), tint=(0.62, 0.66, 0.52))
    if dol:
        st.put(Z0.reeds(1), 1270, 770, 0.94, h=230, rot=1.2 * noise(t, 302, 0.4), blur=3.5, shadow=None, tint=(0.80, 0.70, 0.46))
        st.put(Z0.reeds(2), 40, 776, 0.93, h=190, rot=1.0 * noise(t, 303, 0.4), blur=3.0, shadow=None, tint=(0.78, 0.68, 0.44))


def pas(st, t, name, y, p, k=1.0, seed=0, dx=0.0, haze=0.0, tint=None, w_=2000):
    """Pas prerii (trawa, horyzont) wysuwany od dołu; y — dolna krawędź arkusza."""
    spr = J.pasmo(name, seed)
    Z0.rise(st, spr, CX + dx, y, p, k, t, 700 + seed + len(name), w=w_, wob=0.0, lift=320, haze=haze, anchor=(0.5, 1.0), tint=tint)


# ---------- scenografie ----------

def teatr_gazet(st, t, w, k=1.0):
    """Scena teatru z gazet: tło z wielkich stron gazet na nitkach, podłoga sceny, rampa (tytuł, obietnica, puenta)."""
    st.put(J.niebo_sp(False), CX, CY, P.niebo, w=1760, anchor=(0.5, 0.5), shadow=None, tint=(0.82, 0.74, 0.64))
    for n, (x, y, rot) in enumerate(((150, -40, -4), (420, -70, 3), (690, -50, -2), (960, -72, 4), (1220, -44, -3))):
        J.hang(st, J.gazeta(J.NAGLOWKI[(n + 1) % len(J.NAGLOWKI)], 20 + n, 360, 480), x, y, P.miasto + 0.01 * n, min(k, bk(w, 0.1 + 0.1 * n)),
               t, 60 + n, w=300, rot0=rot, drop=600, sway=0.8, strings=(0.2, 0.8), shadow=(6, 9, 10, 0.3))
    Z0.rise(st, J.podloga((120, 86, 60)), CX, 790, P.droga, min(k, bk(w, 0.5)), t, 77, w=2000, anchor=(0.5, 1.0), lift=200, wob=0)
    rampa(st, min(k, bk(w, 0.7, 0.6)))


def preria(st, t, w, droga=1.0, slupy=True, wiatrak=False, plot=False, mesa=False, zielen=False, tablice=(), kolor_drogi=(186, 158, 116),
           kul=True, gazeta=True, noc=None):
    """Preria lat 30.: niebo, słońce albo księżyc, chmury, horyzont (stoliwa), pasy trawy, polna droga w poprzek sceny, słupy
    telegraficzne z drutami, wiatrak, płot. tablice = [(napis, x)] — tablice przy drodze."""
    niebo(st, w, noc)
    slonce(st, t, w)
    ksiezyc(st, t, w.moon)
    chmury(st, t, w)
    if mesa:
        pas(st, t, "mesa", 560, P.gory_dal, bk(w, 0.1), seed=1, haze=0.25)
    pas(st, t, "dal", 600, P.rownina, bk(w, 0.15), seed=2, haze=0.15)
    tr = "zielen" if zielen else "trawa"
    pas(st, t, tr + "1" if not zielen else "zielen", 640, P.gory, bk(w, 0.25), seed=3, haze=0.05)
    if wiatrak:
        k = bk(w, 0.45)
        Z0.rise(st, J.wiatrak("wieza"), 300, 600, P.miasto, k, t, 81, h=300, wob=0.2)
        st.put(J.wiatrak("kolo"), 300, 600 - 300 * 0.95 + (1 - back(k, 1.3)) * 320, P.miasto + 0.002, h=130, anchor=(0.5, 0.5),
               rot=t * 40, shadow=(3, 4, 4, 0.3)) if k > 0 else None
    if slupy:
        k = bk(w, 0.5)
        xs = (-80, 380, 840, 1300)
        if k > 0:
            for n, x in enumerate(xs):
                Z0.rise(st, J.slup(), x, 650, P.most, k, t, 82 + n, h=330, wob=0.15)
            for n in range(len(xs) - 1):
                a, b = xs[n], xs[n + 1]
                yt = 650 - 330 * 0.94 + (1 - back(k, 1.3)) * 330
                st.line([(a, yt), ((a + b) / 2, yt + 26), (b, yt)], P.most - 0.001, width=1.2, color=(50, 44, 40), alpha=0.7)
    if droga > 0:
        Z0.rise(st, J.droga(0, kolor_drogi), CX, 726, P.droga + 0.06, min(droga, bk(w, 0.35)), t, 83, w=2200, wob=0.0, lift=140,
                anchor=(0.5, 1.0))
    for n, (txt, x) in enumerate(tablice):
        Z0.rise(st, J.tablica(txt), x, 640, P.wzgorza, bk(w, 0.6 + 0.1 * n), t, 85 + n, h=210, wob=0.4)
    if plot:
        Z0.rise(st, J.plot(), CX, 664, P.wzgorza + 0.01, bk(w, 0.55), t, 84, w=1700, wob=0.0)
    pas(st, t, tr + "3" if not zielen else "zielen2", 1010 if droga > 0 else 900, P.lalki + 0.06, bk(w, 0.4), seed=4)
    rampa(st, bk(w, 0.6, 0.6))
    if kul:
        kulisy(st, t, w, gazeta=gazeta)


def miasto(st, t, w, fasady=(("kawiarnia", 300), ("stacja", 900)), tyl=(("dom", 120), ("bank", 640), ("dom", 1140)), latarnie=(),
           noc=None, chodnik=True, kul=True, swiatlo_okien=None):
    """Miasteczko lat 30.: niebo, tylny rząd budynków (przymglony), główny rząd fasad z szyldami, chodnik, jezdnia."""
    niebo(st, w, noc)
    slonce(st, t, w)
    ksiezyc(st, t, w.moon)
    chmury(st, t, w)
    sw = (w.noc > 0.5) if swiatlo_okien is None else swiatlo_okien
    for n, (r, x) in enumerate(tyl):
        Z0.rise(st, J.fasada(r, n + 5, sw), x, 600, P.miasto - 0.03, bk(w, 0.15 + 0.08 * n), t, 90 + n, h=300, wob=0.0, haze=0.3,
                tint=(0.82, 0.8, 0.78))
    for n, (r, x) in enumerate(fasady):
        Z0.rise(st, J.fasada(r, n, sw), x, 652, P.most, bk(w, 0.3 + 0.1 * n), t, 95 + n, h=440, wob=0.0)
    for n, x in enumerate(latarnie):
        Z0.rise(st, J.latarnia(), x, 670, P.wzgorza, bk(w, 0.6), t, 99 + n, h=380, wob=0.2)
    if chodnik:
        Z0.rise(st, J.chodnik(), CX, 690, P.droga + 0.04, bk(w, 0.4), t, 98, w=2200, wob=0.0, lift=100, anchor=(0.5, 1.0))
    Z0.rise(st, J.droga(1, (110, 104, 98)), CX, 760, P.droga + 0.08, bk(w, 0.45), t, 97, w=2200, wob=0.0, lift=140, anchor=(0.5, 1.0))
    rampa(st, bk(w, 0.6, 0.6))
    if kul:
        kulisy(st, t, w, dol=False)


def mruganie(t, t0, dl=None):
    """Jasność migającej lampy (markery reżysera 23.11: „zacznij mrugać lampą”, „lampa zamrugała”): 1 przed t0, potem
    nieregularne przygasanie przez dl s (None — do końca ujęcia)."""
    if t < t0 or (dl is not None and t > t0 + dl):
        return 1.0
    f = t - t0
    v = math.sin(f * 29) * math.sin(f * 7.3 + 1.0) + 0.4 * math.sin(f * 53)
    return 0.22 if v > 0.35 else 1.0


def wnetrze(st, t, w, sciana="kwiaty", podloga=(130, 96, 66), okna=(), drzwi=(), meble=(), zarowki=(), kul=True, noc_za_oknem=None,
            kolor_drzwi=(110, 76, 52), tint=None, jasnosc=1.0):
    """Wnętrze: ściana z tapetą (plan ściany), okna i drzwi, podłoga, meble na planie mebli, wisząca żarówka.
    meble = [(klucz, x, wysokość, plan albo None)] — mebel stoi na podłodze (dół na linii STOPY)."""
    st.put(J.sciana(sciana), CX, 720, P.miasto, w=2200, anchor=(0.5, 1.0), shadow=None, tint=tint)
    spod(st, podloga)
    noc = w.noc > 0.5 if noc_za_oknem is None else noc_za_oknem
    for n, x in enumerate(okna):
        J.hang(st, J.okno(noc), x, 150, P.miasto + 0.01, bk(w, 0.2 + 0.1 * n), t, 120 + n, h=300, drop=500, sway=0.3, strings=(0.1, 0.9))
    for n, x in enumerate(drzwi):
        Z0.rise(st, J.drzwi(kolor_drzwi), x, 690, P.miasto + 0.015, bk(w, 0.25 + 0.1 * n), t, 125 + n, h=440, wob=0.0)
    Z0.rise(st, J.podloga(podloga), CX, 820, P.droga, bk(w, 0.3), t, 128, w=2200, wob=0.0, lift=220, anchor=(0.5, 1.0))
    for n, (key, x, hh, pp) in enumerate(meble):
        Z0.rise(st, J.mebel(key), x, 712, pp or P.wzgorza, bk(w, 0.45 + 0.08 * n), t, 130 + n, h=hh, wob=0.1)
    for n, x in enumerate(zarowki):
        J.hang(st, J.zarowka(), x, -10, P.drzewa, bk(w, 0.6), t, 140 + n, h=300, drop=420, sway=1.0, string=False,
               tint=None if jasnosc >= 1 else (0.55, 0.52, 0.48))
        st.put(J.glow(), x, 250, P.drzewa, w=520, anchor=(0.5, 0.5), mode="add", alpha=0.18 * bk(w, 0.7) * jasnosc, shadow=None)
    rampa(st, bk(w, 0.6, 0.6))
    if kul:
        kulisy(st, t, w, dol=False)


def eastham(st, t, w, mgla=0.0, brama=0.0, wieza=True, kul=True):
    """Farma więzienna Eastham: preria, trzy rzędy bawełny, płot z drutem, wieża strażnicza, brama z szyldem; mgła (styczeń 1934)."""
    niebo(st, w)
    slonce(st, t, w, alpha=1 - mgla)
    chmury(st, t, w)
    pas(st, t, "dal", 590, P.rownina, bk(w, 0.15), seed=12, haze=0.2)
    if wieza:
        Z0.rise(st, J.wieza(), 1040, 600, P.miasto, bk(w, 0.3), t, 150, h=360, wob=0.1)
    for n, (y, p) in enumerate(((610, P.gory), (650, P.wzgorza), (700, P.drzewa))):
        Z0.rise(st, J.bawelna(n), CX + 40 * n, y, p, bk(w, 0.25 + 0.1 * n), t, 151 + n, w=2200, wob=0.0, lift=180, anchor=(0.5, 1.0))
    Z0.rise(st, J.plot(1), CX, 620, P.gory + 0.01, bk(w, 0.4), t, 155, w=1900, wob=0.0)
    if brama > 0:
        Z0.rise(st, J.brama_eastham(), CX, 690, P.wzgorza + 0.02, min(brama, bk(w, 0.5)), t, 156, h=430, wob=0.0)
    if mgla > 0:
        for n in range(3):
            st.put(J.glow(r=256, color=(236, 236, 232)), 300 + 400 * n + 40 * noise(t, 160 + n, 0.1), 560, P.wzgorza + 0.02 * n, w=900,
                   anchor=(0.5, 0.5), mode="over", alpha=0.55 * mgla, shadow=None)
    rampa(st, bk(w, 0.6, 0.6))
    if kul:
        kulisy(st, t, w)


def las(st, t, w, rodzaj="sosny", droga=1.0, krzaki=True, noc=None, swit=0.0, kul=True):
    """Las: sosny Luizjany albo drzewa liściaste Iowy, droga, krzaki z przodu (w krzakach chowa się zasadzka)."""
    niebo(st, w, noc)
    if swit > 0:
        st.put(J.glow(r=256, color=(255, 200, 150)), 1000, 520, P.slonce, w=1400, anchor=(0.5, 0.5), mode="add", alpha=0.35 * swit, shadow=None)
    slonce(st, t, w)
    chmury(st, t, w)
    pas(st, t, "zielen", 620, P.rownina, bk(w, 0.15), seed=21, haze=0.2)
    fn = J.sosna if rodzaj == "sosny" else J.drzewo
    for n, x in enumerate((60, 330, 610, 890, 1170, 1420)):
        Z0.rise(st, fn(n), x, 640, P.gory + 0.01 * (n % 2), bk(w, 0.2 + 0.05 * n), t, 170 + n, h=620 if rodzaj == "sosny" else 420, wob=0.2,
                haze=0.12)
    if droga > 0:
        Z0.rise(st, J.droga(2, (160, 136, 100)), CX, 726, P.droga + 0.06, min(droga, bk(w, 0.35)), t, 178, w=2200, wob=0.0, lift=140,
                anchor=(0.5, 1.0))
    if krzaki:
        for n, x in enumerate((140, 560, 980, 1340)):
            Z0.rise(st, J.krzak(n), x, 700, P.drzewa, bk(w, 0.4 + 0.05 * n), t, 180 + n, h=150, wob=0.3)
    rampa(st, bk(w, 0.6, 0.6))
    if kul:
        kulisy(st, t, w, gazeta=False)


def wawoz(st, t, w, przeslo=1.0, kul=True):
    """Wellington nocą: dwa brzegi wąwozu, most bez przęsła, rzeka na dnie."""
    niebo(st, w)
    ksiezyc(st, t, w.moon)
    chmury(st, t, w)
    pas(st, t, "dal", 560, P.rownina, bk(w, 0.15), seed=31, haze=0.2, tint=(0.6, 0.6, 0.7))
    Z0.rise(st, J.rzeka_pas(True), CX, 780, P.wzgorza, bk(w, 0.25), t, 190, w=2200, wob=0.0, lift=160, anchor=(0.5, 1.0))
    Z0.rise(st, J.urwisko(-1), 120, 760, P.drzewa, bk(w, 0.3), t, 191, w=700, wob=0.0, tint=(0.62, 0.6, 0.7))
    Z0.rise(st, J.urwisko(1), 1180, 760, P.drzewa, bk(w, 0.35), t, 192, w=700, wob=0.0, tint=(0.62, 0.6, 0.7))
    if przeslo > 0:
        Z0.rise(st, J.przeslo(), 220, 360, P.drzewa + 0.01, bk(w, 0.4), t, 193, w=560, wob=0.0, tint=(0.62, 0.6, 0.7))
    if kul:
        kulisy(st, t, w, gazeta=False)


def ciemnosc(st, kolor=(0.05, 0.04, 0.04)):
    st.put(Z0.black(), CX, CY, P.niebo, w=2600, anchor=(0.5, 0.5), shadow=None, tint=kolor)


def parawan(st, t, w, pw=1000, y0=700, p0=0.79, swiatlo_k=1.0):
    """Teatr cieni: ciemna scena i podświetlony od tyłu papierowy parawan; zwraca (y0, p0, wysokość) do ustawiania cieni."""
    ciemnosc(st)
    ph = pw * 640 / 1500
    st.put(J.glow(), CX, y0 - ph * 0.5, p0 - 0.004, w=pw * 1.5, anchor=(0.5, 0.5), mode="add", alpha=0.35 * swiatlo_k, shadow=None,
           tint=(1.0, 0.8, 0.55))
    st.put(J.parawan(), CX, y0, p0, w=pw, anchor=(0.5, 1.0), shadow=(6, 8, 10, 0.45), tint=(swiatlo_k, swiatlo_k, swiatlo_k))
    st.spot = (CX, y0 - ph * 0.5, p0, pw * 0.62, 0.55)
    return y0, p0, ph


def drukarnia(st, t, w, obrot=0.0, kul=True, podskok=0.0):
    """Drukarnia gazety: ceglana ściana, maszyna z kręcącymi się wałkami, stos świeżych gazet. podskok — maszyna podskakuje
    (px w górę, razem z wałkami; marker reżysera 21.11: „zaczyna podskakiwać lekko maszyna”)."""
    st.put(J.sciana("cegla"), CX, 720, P.miasto, w=2200, anchor=(0.5, 1.0), shadow=None)
    spod(st, (96, 90, 84))
    Z0.rise(st, J.podloga((96, 90, 84)), CX, 820, P.droga, bk(w, 0.2), t, 200, w=2200, wob=0.0, lift=220, anchor=(0.5, 1.0))
    k = bk(w, 0.3)
    Z0.rise(st, J.maszyna(), 600, 700 - podskok, P.wzgorza, k, t, 201, h=470, wob=0.0)
    if k > 0:
        s_ = 470 / 620.0
        for n, (wx, wy) in enumerate(((330, 315), (520, 315), (330, 435), (520, 435), (700, 435))):
            st.put(J.walek(), 600 + (wx - 450) * s_, 700 - podskok - (620 - wy) * s_ + (1 - back(k, 1.3)) * 500, P.wzgorza + 0.003, h=110 * s_ * 1.3,
                   anchor=(0.5, 0.5), rot=obrot * (1 if n % 2 else -1), shadow=(2, 3, 3, 0.3))
    for n, x in enumerate((1040, 1120)):
        Z0.rise(st, J.gazeta("EXTRA!", 40 + n, 360, 480, False), x, 712, P.drzewa, bk(w, 0.5 + 0.1 * n), t, 205 + n, h=170, wob=0.0)
    for n, x in enumerate((250, 980)):
        J.hang(st, J.zarowka(), x, -10, P.drzewa + 0.01, bk(w, 0.6), t, 207 + n, h=300, drop=420, sway=1.0, string=False)
    rampa(st, bk(w, 0.6, 0.6))
    if kul:
        kulisy(st, t, w, dol=False)


def spod(st, kolor=(130, 96, 66)):
    """Stały pas podłogi pod ścianą wnętrza: zanim wjedzie podłoga (budowa dekoracji), pod ścianą nie świeci puste płótno."""
    # od y 680, nie 700: postrzępiony brzeg pasa i dolny brzeg ściany zostawiały razem 1 px płótna (raport 0,3 s, 28.11)
    st.put(J.grunt(kolor), CX, 680, P.miasto - 0.002, w=2200, anchor=(0.5, 0.0), shadow=None, tint=(0.7, 0.7, 0.7))


def mapa_scena(st, t, w, k=1.0, x=640, y=40, wd=820, sciana="deski"):
    """Biuro Hamera: ściana z desek i mapa stanów na tablicy (zjeżdża na nitkach)."""
    st.put(J.sciana(sciana, 2), CX, 720, P.miasto, w=2200, anchor=(0.5, 1.0), shadow=None)
    spod(st)
    J.hang(st, J.mapa_plansza(), x, y, P.wzgorza, min(k, bk(w, 0.2, 0.9)), t, 210, w=wd, drop=600, sway=0.4, strings=(0.08, 0.92))
    return x - wd / 2, y, wd / 1000.0  # lewy górny róg mapy i skala (do pinezek i nici)


def mapa_punkt(xy0, sk, miasto):
    mx, my = J.MIASTA[miasto]
    return xy0[0] + mx * sk, xy0[1] + my * sk


def cmentarz(st, t, w, kul=True):
    niebo(st, w)
    slonce(st, t, w)
    chmury(st, t, w)
    pas(st, t, "zielen", 620, P.rownina, bk(w, 0.15), seed=41, haze=0.15)
    for n, x in enumerate((120, 360, 600, 860, 1100)):
        Z0.rise(st, J.nagrobek(n), x, 670, P.wzgorza, bk(w, 0.25 + 0.06 * n), t, 220 + n, h=150, wob=0.0)
    Z0.rise(st, J.drzewo(4, (70, 100, 60)), 1180, 640, P.gory, bk(w, 0.2), t, 226, h=420, wob=0.2)
    pas(st, t, "zielen2", 900, P.lalki + 0.06, bk(w, 0.4), seed=42)
    rampa(st, bk(w, 0.6, 0.6))
    if kul:
        kulisy(st, t, w, gazeta=False)


def kino(st, t, w, ekran_k=1.0):
    """Kino: czerwone kurtyny, ekran z gazet (na nim film), rząd głów widzów najbliżej kamery."""
    ciemnosc(st, (0.12, 0.08, 0.08))
    Z0.rise(st, J.ekran_kina(), CX, 690, P.miasto, min(ekran_k, bk(w, 0.2)), t, 230, w=1240, wob=0.0)
    return (CX - 1240 / 2 + 130 * 1240 / 1300, 690 - 720 * 1240 / 1300 + 70 * 1240 / 1300, 1240 / 1300)  # lewy górny róg obrazu ekranu


def widownia(st, t, k=1.0):
    Z0.rise(st, J.widownia(0), CX, 800, P.rampa - 0.01, k, t, 231, w=2200, wob=0.0, blur=2.0, lift=200, anchor=(0.5, 1.0))


def west_dallas(st, t, w, woz=True, kul=True, slonce_k=None, chmury_k=1.0):
    """West Dallas lat 20. („Devil's Back Porch”): dymiące kominy cementowni, wiadukt, szałasy i namioty w błocie, wóz Barrowów.
    chmury_k < 1 — chmury unoszą się na nitkach (w nocy odsłaniają księżyc i gwiazdy)."""
    niebo(st, w)
    slonce(st, t, w, k=slonce_k, alpha=0.7)
    chmury(st, t, w, k=(chmury_k,) * 3, haze=1.6)
    for n, x in enumerate((180, 300, 1100)):
        k = bk(w, 0.1 + 0.05 * n)
        Z0.rise(st, J.komin(), x, 600, P.gory_dal, k, t, 240 + n, h=380, wob=0.0, haze=0.35)
        if k > 0.9:
            for m in range(5):
                f = (t * 0.25 + m / 5 + n * 0.3) % 1.0
                st.put(J.glow(r=256, color=(150, 140, 130)), x + 30 * f + 10 * noise(t, 250 + m, 0.3), 600 - 380 * 0.93 - 160 * f,
                       P.gory_dal - 0.005, w=90 + 160 * f, anchor=(0.5, 0.5), alpha=0.5 * (1 - f), shadow=None)
    Z0.rise(st, J.wiadukt(), CX, 590, P.rownina, bk(w, 0.15), t, 245, w=2200, wob=0.0, haze=0.3, lift=300, tint=(0.85, 0.83, 0.82))
    pas(st, t, "bloto", 640, P.gory, bk(w, 0.2), seed=51, haze=0.05)
    for n, (x, v) in enumerate(((90, 0), (420, 1), (980, 2), (1260, 0))):
        Z0.rise(st, J.szalas(v), x, 640, P.miasto, bk(w, 0.25 + 0.07 * n), t, 246 + n, h=230, wob=0.1, haze=0.08)
    Z0.rise(st, J.namiot(0), 760, 650, P.miasto + 0.02, bk(w, 0.45), t, 251, h=200, wob=0.2)
    if woz:
        Z0.rise(st, J.woz(), 560, 712, P.drzewa, bk(w, 0.55), t, 252, h=260, wob=0.0)
    pas(st, t, "bloto", 960, P.lalki + 0.06, bk(w, 0.4), seed=52)
    rampa(st, bk(w, 0.6, 0.6))
    if kul:
        kulisy(st, t, w)


# =====================================================================================================================
# ---------- scenografie filmu o Szamilu (28.11.2026) ----------
# =====================================================================================================================

def _niebo_kz(st, w, kolor=None):
    st.put(J.niebo_sp(w.noc > 0.5), CX, CY, P.niebo, w=1760, anchor=(0.5, 0.5), shadow=None, tint=kolor)


def gory_pasmo(st, t, w, which, x, y, p, d=0.1, wd=2000, tint=None, haze=0.0, seed=0):
    Z0.rise(st, J.gory(which, seed), x, y, p, bk(w, d, 0.9), t, 800 + seed + len(which), w=wd, wob=0.0, lift=360, haze=haze,
            anchor=(0.5, 1.0), tint=tint, sy=GORY_SY[which])


GORY_SY = {"dal": 0.55, "srodek": 0.55, "blisko": 0.6}  # pasma niższe niż arkusz: niebo zostaje nad górami (przegląd 28.11)


def teatr_kz(st, t, w, lewa=1.0, prawa=1.0, wydma_k=1.0, gory_k=1.0, kul=True, pora=None):
    """Scena podzielona: z lewej wydma (Arrakis), z prawej ośnieżone góry Kaukazu (prolog i puenta). pora — „noc”, „zmierzch”
    albo None (dzień): akt VI pokazuje tę samą scenę o różnych porach (dekoracje 2, reżyser 28.11)."""
    if pora:
        niebo_pory(st, w, pora)
        if pora == "noc":
            ksiezyc(st, t, bk(w, 0.2), 980, 120)
            gwiazdy(st, t, bk(w, 0.3), seed=15)
        else:
            slonce(st, t, w, xy=(330, 380))
    else:
        _niebo_kz(st, w, (0.96, 0.9, 0.82))
        slonce(st, t, w, xy=(330, 120))
        chmury(st, t, w, k=(0.0, 1.0, 1.0))
    if gory_k > 0:
        Z0.rise(st, J.gory("dal", 2), 1180, 610, P.gory_dal, min(gory_k, prawa, bk(w, 0.1, 0.9)), t, 801, w=1500, wob=0.0, lift=420,
                haze=0.15, anchor=(0.5, 1.0), sy=0.6)
        Z0.rise(st, J.gory("srodek", 1), 1240, 700, P.gory, min(gory_k, prawa, bk(w, 0.3, 0.9)), t, 802, w=1400, wob=0.0, lift=420,
                anchor=(0.5, 1.0), sy=0.62)
    if wydma_k > 0:
        Z0.rise(st, J.wydma(0), 260, 700, P.wzgorza, min(wydma_k, lewa, bk(w, 0.2, 0.9)), t, 803, w=1150, wob=0.0, lift=460,
                anchor=(0.5, 1.0))
    Z0.rise(st, J.grunt((150, 120, 84)), CX, 800, P.droga, bk(w, 0.5), t, 77, w=2000, anchor=(0.5, 1.0), lift=200, wob=0)
    rampa(st, bk(w, 0.7, 0.6))


def kaukaz(st, t, w, aul=None, twierdza=False, rzeka_=False, namioty=0, kul=True, dal=True, blisko=True, gory_tint=None, cialo=True,
           uklad=0):
    """Góry Dagestanu: trzy pasma, opcjonalnie auł (x), skała Achulgo z twierdzą, rzeka u stóp, namioty oblężenia. cialo=False —
    bez słońca, księżyca i gwiazd dekoracji (ujęcie rysuje je samo, np. cykl_dni); uklad 0..2 — trzy różne ułożenia gór
    (Wytyczne 1.33: jedna sceneria, trzy podejścia): 0 — trzy pasma w poprzek, 1 — dolina w głąb (zbocza z obu stron
    schodzą do środka), 2 — jeden wielki szczyt z przedgórzem."""
    _niebo_kz(st, w)
    if not cialo:
        chmury(st, t, w)
    elif w.noc > 0.5:
        ksiezyc(st, t, bk(w, 0.2), 1010, 120)
        gwiazdy(st, t, bk(w, 0.3), seed=7)
    else:
        slonce(st, t, w)
        chmury(st, t, w)
    if dal and uklad == 1:
        gory_dolina(st, t, w, tint=gory_tint)
    elif dal and uklad == 2:
        gory_szczyt(st, t, w, tint=gory_tint)
    elif dal:
        gory_pasma = (("dal", 560, P.gory_dal, 0.1, 0.2), ("srodek", 620, P.gory, 0.25, 0.0))
        for which, y, p, d, hz in gory_pasma:
            gory_pasmo(st, t, w, which, CX, y, p, d, haze=hz, tint=gory_tint)
    if aul is not None:
        Z0.rise(st, J.aul(0), aul, 650, P.miasto, bk(w, 0.4, 0.8), t, 820, w=760, wob=0.0, lift=420, anchor=(0.5, 1.0))
    if twierdza:
        Z0.rise(st, J.skala(), 660, 700, P.most, bk(w, 0.35, 0.9), t, 821, w=470, wob=0.0, lift=480, anchor=(0.5, 1.0))
        Z0.rise(st, J.twierdza(), 660, 700 - 470 * 620 / 760 + 470 * 100 / 760 + 8, P.most - 0.002, bk(w, 0.55, 0.8), t, 822, w=320,
                wob=0.0, lift=260, anchor=(0.5, 1.0))
    for n in range(namioty):
        Z0.rise(st, J.rek_kz("namiot"), 200 + n * 190 - (n % 2) * 40, 690 + (n % 2) * 6, P.droga + 0.004 * n, bk(w, 0.5 + 0.05 * n),
                t, 830 + n, h=110 - (n % 2) * 14, wob=0.0, anchor=(0.5, 1.0))
    if blisko:
        gory_pasmo(st, t, w, "blisko", CX, 760, P.wzgorza, 0.45, tint=gory_tint)
    if rzeka_:
        Z0.rise(st, J.rzeka(w.noc > 0.5), CX, 772, P.drzewa, bk(w, 0.5), t, 840, w=2000, wob=0.0, lift=160, anchor=(0.5, 1.0))
    rampa(st, bk(w, 0.7, 0.6))
    if kul:
        kulisy(st, t, w, gazeta=False)


def gruzja(st, t, w, dwor_k=1.0, kul=True):
    """Cinandali: daleki Kaukaz, winnice, dwór z balkonem, kamienny mur na pierwszym planie."""
    _niebo_kz(st, w)
    slonce(st, t, w)
    chmury(st, t, w)
    gory_pasmo(st, t, w, "dal", CX, 520, P.gory_dal, 0.1, haze=0.3, seed=3)
    Z0.rise(st, J.dwor(), 820, 640, P.miasto, min(dwor_k, bk(w, 0.3, 0.9)), t, 850, w=560, wob=0.0, lift=420, anchor=(0.5, 1.0))
    for n, (y, p) in enumerate(((672, P.most), (716, P.droga))):
        Z0.rise(st, J.winnica(n), CX + (n * 2 - 1) * 120, y, p, bk(w, 0.45 + 0.1 * n), t, 851 + n, w=1500, wob=0.0, lift=200,
                anchor=(0.5, 1.0), sy=0.5)
    rampa(st, bk(w, 0.7, 0.6))
    if kul:
        kulisy(st, t, w, gazeta=False)


def mur_przod(st, t, w, x=640, k=1.0):
    Z0.rise(st, J.mur(), x, 740, P.drzewa, min(k, bk(w, 0.6)), t, 860, w=1500, wob=0.0, lift=160, anchor=(0.5, 1.0))


def petersburg(st, t, w, kul=False):
    """Petersburg zimą: szare niebo, złote iglice, śnieg."""
    _niebo_kz(st, w, (0.82, 0.86, 0.94))
    chmury(st, t, w, k=(1.0, 1.0, 1.0))
    Z0.rise(st, J.iglice(), CX, 640, P.miasto, bk(w, 0.2, 0.9), t, 870, w=1500, wob=0.0, lift=460, anchor=(0.5, 1.0))
    rampa(st, bk(w, 0.7, 0.6))


def sala_balowa(st, t, w):
    """Sala balowa: ściana z oknami i kolumnami, żyrandol na nitce, posadzka (pod spodem stała podłoga — przy budowie dekoracji
    test „końca świata” 28.11 znalazł puste płótno pod salą)."""
    spod(st, (130, 92, 62))
    st.put(J.sala(), CX, 740, P.miasto, w=2100, anchor=(0.5, 1.0), shadow=None)
    J.hang(st, J.zyrandol(), CX, -20, P.most, bk(w, 0.3), t, 871, w=300, drop=500, sway=0.6, shadow=(6, 9, 10, 0.3))
    rampa(st, bk(w, 0.7, 0.6))


MICZIK_SWIATLO = {"rzeka": 0.0, "przeprawa": 0.15, "syn_wraca": 0.45, "mundur": 0.7, "uscisk": 1.0}  # dzień → złoto → zachód


def miczik(st, t, w, swiatlo=None):
    """Rzeka Miczik: góry w marcu (śnieg na szczytach), dwa kamieniste brzegi, płytki bród pośrodku. swiatlo 0..1 — wymiana
    trwa od dnia do zachodu (dekoracje 2, reżyser 28.11: tę samą scenerię pokazać w inny sposób): niebo, słońce coraz niżej
    i cieplejsze barwy w kolejnych ujęciach sceny (MICZIK_SWIATLO)."""
    swiatlo = swiatlo or 0.0
    if swiatlo > 0.6:
        niebo_pory(st, w, "zmierzch")
    else:
        _niebo_kz(st, w, (lerp(0.92, 1.02, swiatlo / 0.6), lerp(0.94, 0.9, swiatlo / 0.6), lerp(0.98, 0.76, swiatlo / 0.6)))
    slonce(st, t, w, xy=(lerp(980, 1120, swiatlo), lerp(110, 380, swiatlo)))
    chmury(st, t, w)
    ciep = (lerp(1.0, 1.08, swiatlo), lerp(1.0, 0.84, swiatlo), lerp(1.0, 0.8, swiatlo))
    gory_pasmo(st, t, w, "dal", CX, 560, P.gory_dal, 0.1, haze=0.2, seed=5, tint=ciep)
    gory_pasmo(st, t, w, "srodek", CX, 620, P.gory, 0.2, seed=5, tint=ciep)
    Z0.rise(st, J.brzeg(-1), 200, 690, P.most, bk(w, 0.35), t, 880, w=760, wob=0.0, lift=200, anchor=(0.5, 1.0), tint=ciep)
    Z0.rise(st, J.brzeg(1), 1080, 690, P.most, bk(w, 0.35), t, 881, w=760, wob=0.0, lift=200, anchor=(0.5, 1.0), tint=ciep)
    Z0.rise(st, J.rzeka(False), CX, 740, P.droga, bk(w, 0.45), t, 882, w=2000, wob=0.0, lift=160, anchor=(0.5, 1.0), tint=ciep)
    rampa(st, bk(w, 0.7, 0.6))


def izba(st, t, w, okno_noc=False):
    """Kamienna izba w aule: ściana z kamieni, okienko, podłoga z desek (pod spodem ciemne tło: podłoga wyrasta przy budowie
    dekoracji, a kontrola „końca świata” 28.11 znalazła pusty pas pod nią w pierwszej klatce ujęcia „obcy”)."""
    ciemnosc(st, (0.22, 0.16, 0.11))
    st.put(J.mur(2000, 820), CX, 720, P.miasto, w=2000, anchor=(0.5, 1.0), shadow=None, tint=(0.86, 0.82, 0.78))
    st.put(J.okno(okno_noc), 900, 300, P.most, w=200, anchor=(0.5, 0.5))
    Z0.rise(st, J.podloga((110, 80, 56)), CX, 800, P.droga, bk(w, 0.3), t, 890, w=2000, anchor=(0.5, 1.0), lift=200, wob=0)
    rampa(st, bk(w, 0.6, 0.6))


def pustynia(st, t, w, k=1.0):
    """Pustynia: ciepłe niebo, dwie wydmy, słońce (pielgrzymka, puenta)."""
    _niebo_kz(st, w, (1.0, 0.9, 0.78))
    if w.noc > 0.5:
        ksiezyc(st, t, bk(w, 0.2), 980, 120)
        gwiazdy(st, t, bk(w, 0.3), seed=9)
    else:
        slonce(st, t, w)
    Z0.rise(st, J.wydma(1), 900, 640, P.gory, min(k, bk(w, 0.2, 0.9)), t, 895, w=1300, wob=0.0, lift=440, anchor=(0.5, 1.0),
            tint=(0.9, 0.86, 0.8))
    Z0.rise(st, J.wydma(0), 400, 720, P.wzgorza, min(k, bk(w, 0.35, 0.9)), t, 896, w=1300, wob=0.0, lift=460, anchor=(0.5, 1.0))
    rampa(st, bk(w, 0.7, 0.6))


# =====================================================================================================================
# ---------- scenografie szkicu E (przebudowa 28.11.2026) ----------
# Reżyser 28.11 o wersji D: „na każdym ujęciu praktycznie nic się nie dzieje”, a w tle prawie zawsze te same szare góry.
# Szkic E: pustynia Arrakis, Gimry z wieżą, gabinet w Petersburgu, bukowy las Czeczenii, Kaługa — każda scena ma swoje miejsce.
# =====================================================================================================================

def snieg(st, t, k=1.0, n=22, seed=0, p=None, wiatr=0.0):
    """Papierowy śnieg z bibuły: płatki spadają, każdy w swoim tempie; k 0..1 — ile płatków już pada (śnieg zaczyna się)."""
    if k <= 0:
        return
    p = P.rekwizyty - 0.01 if p is None else p
    r = random.Random(seed)
    for i in range(int(n * k)):
        v, x0, f0, sz = r.uniform(0.12, 0.22), r.uniform(-60, 1340), r.random(), r.uniform(7, 12)
        f = (t * v + f0) % 1.0
        st.put(Z0.prop("kulka"), (x0 + wiatr * f * 120 + 18 * math.sin(t * 1.3 + i)) % 1400 - 60, -30 + f * 790, p, h=sz,
               anchor=(0.5, 0.5), tint=(1.0, 1.0, 1.0), shadow=None)


def arrakis_sc(st, t, w, wydmy=1.0, skala=False, skala_x=980, kul=True, dwa_slonca=True):
    """Arrakis z papieru: ciepłe niebo, dwa słońca, trzy wydmy (daleka, środkowa, bliska); skala z jaskinią (sietch) opcjonalnie.
    wydmy 0..1 — wydmy stoją; mniej — zapadają się pod scenę (zwrot w „zamiana”)."""
    _niebo_kz(st, w, (1.0, 0.88, 0.72))
    if dwa_slonca:
        slonce(st, t, w, xy=(300, 110))
        slonce(st, t, w, xy=(420, 170), alpha=0.6)
    else:
        slonce(st, t, w, xy=(330, 120))
    zap = 1.0 - wydmy
    for n, (v, x, y, p, wd, tint) in enumerate(((1, 900, 600, P.gory_dal, 1500, (0.92, 0.86, 0.8)), (0, 300, 660, P.gory, 1400, None),
                                                 (1, 1000, 720, P.wzgorza, 1300, (1.04, 1.0, 0.94)))):
        k = min(1.0, bk(w, 0.1 + 0.15 * n, 0.9))
        if k <= 0 or zap >= 1:
            continue
        Z0.rise(st, J.wydma(v), x, y + ease(zap) * 520, p, k, t, 960 + n, w=wd, wob=0.0, lift=460, anchor=(0.5, 1.0), tint=tint)
    if skala and zap < 1:  # skała przed bliską wydmą (przegląd 28.11: za wydmą jej nie było widać)
        Z0.rise(st, J.skala(), skala_x, 740 + ease(zap) * 520, P.wzgorza + 0.002, bk(w, 0.35, 0.9), t, 965, w=380, wob=0.0, lift=480,
                anchor=(0.5, 1.0), sy=0.62, tint=(1.05, 0.86, 0.64))
    rampa(st, bk(w, 0.7, 0.6))
    if kul:
        kulisy(st, t, w, gazeta=False, gora=False)


def jaskinia(st, x, y, p, h=120):
    """Ciemne wejście do jaskini w skale (sietch): półokrągły otwór."""
    if h <= 1:
        return
    st.put(J.rek_kz("jaskinia"), x, y, p, h=h, anchor=(0.5, 1.0), shadow=None)


def gimry_sc(st, t, w, wieza_x=None, aul_x=980, potok=True, kul=True, zmierzch=0.0):
    """Gimry: wąwóz w górach, auł tarasami na zboczu, kamienna wieża przy ścieżce (obiekt „wieża”), potok w dole."""
    _niebo_kz(st, w, (lerp(1.0, 0.86, zmierzch), lerp(1.0, 0.78, zmierzch), lerp(1.0, 0.9, zmierzch)))
    slonce(st, t, w, alpha=1.0 - zmierzch)
    chmury(st, t, w)
    gory_pasmo(st, t, w, "dal", CX, 560, P.gory_dal, 0.1, haze=0.2, seed=7)
    gory_pasmo(st, t, w, "srodek", CX, 640, P.gory, 0.2, seed=8)
    if aul_x is not None:
        Z0.rise(st, J.aul(1), aul_x, 660, P.miasto, bk(w, 0.4, 0.8), t, 970, w=700, wob=0.0, lift=420, anchor=(0.5, 1.0))
    if wieza_x is not None:
        u = getattr(st, "uklad", None)
        if u is not None:
            with u.obiekt("wieża", "dekoracja"):
                Z0.rise(st, J.rek_kz("wieza"), wieza_x, 712, P.most, bk(w, 0.45, 0.8), t, 971, h=560, wob=0.0, lift=600, anchor=(0.5, 1.0))
        else:
            Z0.rise(st, J.rek_kz("wieza"), wieza_x, 712, P.most, bk(w, 0.45, 0.8), t, 971, h=560, wob=0.0, lift=600, anchor=(0.5, 1.0))
    if potok:
        Z0.rise(st, J.rzeka(False), CX, 772, P.drzewa, bk(w, 0.5), t, 972, w=2000, wob=0.0, lift=160, anchor=(0.5, 1.0), sy=0.6)
    rampa(st, bk(w, 0.7, 0.6))
    if kul:
        kulisy(st, t, w, gazeta=False)


def gabinet(st, t, w, okno_x=1010, biurko_x=None, noc=False, stol_mapa=False, kul=False):
    """Gabinet w Petersburgu: zielona tapeta, wysokie okno (za nim śnieg albo dzwony), podłoga, biurko urzędnika
    (biurko_x) albo stół z mapą (stol_mapa). Zwraca y blatu."""
    st.put(J.sciana("zielen"), CX, 720, P.miasto, w=2200, anchor=(0.5, 1.0), shadow=None)
    spod(st, (110, 80, 56))
    J.hang(st, J.okno(noc), okno_x, 120, P.miasto + 0.01, bk(w, 0.2), t, 975, h=340, drop=500, sway=0.3, strings=(0.1, 0.9))
    Z0.rise(st, J.podloga((110, 80, 56)), CX, 820, P.droga, bk(w, 0.3), t, 976, w=2200, wob=0.0, lift=220, anchor=(0.5, 1.0))
    st.put(J.glow(), okno_x, 300, P.miasto + 0.012, w=700, anchor=(0.5, 0.5), mode="add", alpha=0.12, shadow=None)
    rampa(st, bk(w, 0.6, 0.6))
    if kul:
        kulisy(st, t, w, dol=False)


def las_bukowy(st, t, w, ciemno=0.0, droga=True, kul=True, x0=0.0):
    """Bukowy las Czeczenii: dalszy rząd buków przymglony, bliższy rząd wysokich pni (korony wychodzą nad kadr, więc pod nimi
    widać lalki i drogę — przegląd 28.11: niskie korony robiły z lasu zieloną ścianę); ciemno 0..1 — las gęstnieje."""
    _niebo_kz(st, w, (lerp(1.0, 0.7, ciemno), lerp(1.0, 0.74, ciemno), lerp(1.0, 0.7, ciemno)))
    slonce(st, t, w, alpha=1.0 - ciemno)
    chmury(st, t, w)
    wzgorza(st, t, w, 18, CX, 590, P.gory_dal, (110, 130, 110), d=0.1, haze=0.4)
    for n in range(8):
        x = (-80 + n * 200 + x0 * 0.5) % 1600 - 160
        Z0.rise(st, J.rek_kz("buk"), x, 620, P.gory + 0.004 * n, bk(w, 0.15 + 0.04 * n), t, 980 + n, h=330, wob=0.2, anchor=(0.5, 1.0),
                haze=0.3, tint=(0.8, 0.86, 0.82))
    if droga:
        Z0.rise(st, J.droga(2, (150, 128, 96)), CX, 726, P.droga + 0.06, bk(w, 0.35), t, 988, w=2200, wob=0.0, lift=140, anchor=(0.5, 1.0))
    for n in range(4):
        x = (120 + n * 420 + x0) % 1700 - 200
        Z0.rise(st, J.rek_kz("buk"), x, 700, P.wzgorza + 0.003 * n, bk(w, 0.3 + 0.05 * n), t, 990 + n, h=980, wob=0.25, anchor=(0.5, 1.0),
                tint=(lerp(0.92, 0.55, ciemno), lerp(0.92, 0.58, ciemno), lerp(0.9, 0.55, ciemno)))
    rampa(st, bk(w, 0.7, 0.6))
    if kul:
        kulisy(st, t, w, gazeta=True)


def kaluga_sc(st, t, w, kul=True):
    """Kaługa: niebo, łagodne zielone wzgórza, dom z kolumienkami; płot (obiekt „płot”) stawia ujęcie, bo gapie stoją za nim."""
    _niebo_kz(st, w, (0.96, 0.98, 1.0))
    slonce(st, t, w)
    chmury(st, t, w)
    gory_pasmo(st, t, w, "dal", CX, 560, P.gory_dal, 0.1, haze=0.3, seed=11, tint=(0.7, 0.86, 0.66))
    Z0.rise(st, J.rek_kz("dom_kaluga"), 760, 650, P.miasto, bk(w, 0.3, 0.9), t, 1000, w=760, wob=0.0, lift=460, anchor=(0.5, 1.0))
    rampa(st, bk(w, 0.7, 0.6))
    if kul:
        kulisy(st, t, w, gazeta=False)


# =====================================================================================================================
# ---------- dekoracje 2 (reżyser 28.11, po 2 minutach szkicu E): „od 40 s cały czas to samo, te góry… powinno ich być
# co najmniej 4 przez 2 minuty… jeśli to mają być góry, to pokazujemy je w jeden sposób, potem w inny”; „wziąłeś biuro
# z Bonnie i Clyde — ma być zupełnie inne”. Każde miejsce ma swoją dekorację, porę dnia i kompozycję; pasma gór
# (gory_pasmo) stoją tylko w planach ogólnych gór, nie w każdym tle.
# =====================================================================================================================

def niebo_pory(st, w, pora):
    st.put(J.niebo_pora(pora), CX, CY, P.niebo, w=1760, anchor=(0.5, 0.5), shadow=None)


def wzgorza(st, t, w, v, x, y, p, kolor, d=0.1, wd=2000, haze=0.0, sy=1.0):
    Z0.rise(st, J.wzgorza(v, kolor), x, y, p, bk(w, d, 0.9), t, 1300 + v, w=wd, wob=0.0, lift=300, haze=haze, anchor=(0.5, 1.0), sy=sy)


def klif(st, t, w, v, x, y, p, h=1000, d=0.2, kolor=(132, 116, 96), tint=None):
    Z0.rise(st, J.klif(v, kolor), x, y, p, bk(w, d, 0.9), t, 1310 + v, h=h, wob=0.0, lift=600, anchor=(0.5, 1.0), tint=tint)


def ziemia(st, t, w, kolor=(128, 112, 90), y=800, d=0.3, bruk=False):
    """Ziemia sceny pod lalkami (zamiast desek „Bonnie and Clyde”): ubita ziemia z kamykami albo (bruk) kamienna posadzka."""
    Z0.rise(st, (J.bruk if bruk else J.grunt)(kolor), CX, y, P.droga, bk(w, d), t, 1320, w=2200, anchor=(0.5, 1.0), lift=200, wob=0)


def rzeka_wieczor(st, t, w):
    """Rzeka o zmierzchu (hak: wymiana na rzece widziana z przyszłości): pomarańczowe niebo, nisko słońce, ciemnofioletowe
    łagodne wzgórza zamiast postrzępionych gór, brzegi i woda w ciepłym odblasku."""
    niebo_pory(st, w, "zmierzch")
    slonce(st, t, w, xy=(980, 380))
    wzgorza(st, t, w, 1, CX, 600, P.gory_dal, (96, 80, 120), d=0.1, haze=0.15)
    wzgorza(st, t, w, 2, CX + 200, 650, P.gory, (70, 58, 92), d=0.2)
    Z0.rise(st, J.brzeg(-1), 200, 690, P.most, bk(w, 0.35), t, 880, w=760, wob=0.0, lift=200, anchor=(0.5, 1.0), tint=(0.8, 0.66, 0.6))
    Z0.rise(st, J.brzeg(1), 1080, 690, P.most, bk(w, 0.35), t, 881, w=760, wob=0.0, lift=200, anchor=(0.5, 1.0), tint=(0.8, 0.66, 0.6))
    Z0.rise(st, J.rzeka(False), CX, 740, P.droga, bk(w, 0.45), t, 882, w=2000, wob=0.0, lift=160, anchor=(0.5, 1.0), tint=(1.15, 0.86, 0.7))
    rampa(st, bk(w, 0.7, 0.6))
    kulisy(st, t, w, gazeta=False)


def wieza_sc(st, t, w, wieza_x, mrok=0.0):
    """Wieża w Gimry z bliska: niebo późnego popołudnia (mrok — zmierzch), za wieżą stromy stok wąwozu (klif), daleko tylko
    mglista łagodna linia; ziemia z kamieniami. Bez aułu i bez pasm gór (ujęcie „gimry” pokazuje całą wioskę)."""
    niebo_pory(st, w, "zmierzch" if mrok > 0.5 else "lato")
    if mrok <= 0.5:
        slonce(st, t, w, xy=(1080, 150), alpha=1.0 - mrok)
    wzgorza(st, t, w, 3, CX, 620, P.gory_dal, (150, 150, 170), d=0.1, haze=0.4)
    klif(st, t, w, 0, 1180, 780, P.gory, h=900, d=0.2)
    klif(st, t, w, 3, 40, 760, P.wzgorza, h=640, d=0.25, kolor=(112, 98, 82))
    u = getattr(st, "uklad", None)
    if u is not None:
        with u.obiekt("wieża", "dekoracja"):
            Z0.rise(st, J.rek_kz("wieza"), wieza_x, 712, P.most, bk(w, 0.45, 0.8), t, 971, h=560, wob=0.0, lift=600, anchor=(0.5, 1.0))
    else:
        Z0.rise(st, J.rek_kz("wieza"), wieza_x, 712, P.most, bk(w, 0.45, 0.8), t, 971, h=560, wob=0.0, lift=600, anchor=(0.5, 1.0))
    ziemia(st, t, w, (126, 110, 88))
    rampa(st, bk(w, 0.7, 0.6))
    kulisy(st, t, w, gazeta=False)


def wawoz_sc(st, t, w):
    """Wąwóz o zmierzchu: dwie strome ściany skalne po bokach, między nimi pas nieba i mglista dal, potok na dnie."""
    niebo_pory(st, w, "zmierzch")
    wzgorza(st, t, w, 4, CX, 640, P.gory_dal, (120, 100, 140), d=0.1, haze=0.35, wd=1200)
    klif(st, t, w, 1, 130, 800, P.gory, h=1060, d=0.15, kolor=(104, 90, 80))
    klif(st, t, w, 2, 1180, 800, P.gory + 0.002, h=1100, d=0.2, kolor=(96, 84, 76))
    Z0.rise(st, J.rzeka(False), CX, 790, P.drzewa, bk(w, 0.4), t, 1330, w=2000, wob=0.0, lift=160, anchor=(0.5, 1.0), sy=0.45, tint=(0.8, 0.7, 0.8))
    ziemia(st, t, w, (96, 86, 76), y=810)
    rampa(st, bk(w, 0.7, 0.6))
    kulisy(st, t, w, gazeta=False)


def dziedziniec_sc(st, t, w):
    """Dziedziniec meczetu w aule: arkada z ostrymi łukami, drewniana galeria, minaret, kamienna posadzka; jasne letnie niebo."""
    niebo_pory(st, w, "lato")
    slonce(st, t, w, xy=(260, 120))
    chmury(st, t, w, k=(1.0, 0.0, 1.0))
    Z0.rise(st, J.arkady(), CX, 700, P.miasto, bk(w, 0.2, 0.9), t, 1340, w=1700, wob=0.0, lift=520, anchor=(0.5, 1.0))
    Z0.rise(st, J.minaret_szczyt(), CX + 1520 - 850, 700 - 760 + 2, P.miasto - 0.001, bk(w, 0.4, 0.8), t, 1341, w=140, wob=0.0, lift=300,
            anchor=(0.5, 1.0))
    ziemia(st, t, w, (170, 156, 132), bruk=True)
    rampa(st, bk(w, 0.7, 0.6))


def gabinet_cara(st, t, w, okno_x=1010, noc=False, portret_x=None, orzel_x=None):
    """Gabinet w Pałacu Zimowym (zamiast tapety i okna „Bonnie and Clyde”): szaroniebieska ściana z płycinami i złotymi
    pilastrami, łukowe okno z karmazynowymi zasłonami i widokiem na Newę, dwugłowy orzeł, portret w złotej ramie, parkiet."""
    st.put(J.sciana_palac(), CX, 720, P.miasto, w=2200, anchor=(0.5, 1.0), shadow=None)
    spod(st, (150, 104, 66))
    J.hang(st, J.okno_palac(noc), okno_x, 80, P.miasto + 0.01, bk(w, 0.2), t, 1350, h=520, drop=520, sway=0.25, strings=(0.15, 0.85))
    if orzel_x is not None:
        J.hang(st, J.orzel(), orzel_x, 60, P.miasto + 0.011, bk(w, 0.35), t, 1351, h=170, drop=420, sway=0.3, strings=(0.3, 0.7))
    if portret_x is not None:
        J.hang(st, J.portret(), portret_x, 150, P.miasto + 0.012, bk(w, 0.45), t, 1352, h=230, drop=440, sway=0.3, strings=(0.25, 0.75))
    Z0.rise(st, J.parkiet(), CX, 820, P.droga, bk(w, 0.3), t, 1353, w=2200, wob=0.0, lift=220, anchor=(0.5, 1.0))
    st.put(J.glow(), okno_x, 330, P.miasto + 0.013, w=760, anchor=(0.5, 0.5), mode="add", alpha=0.12 if not noc else 0.05, shadow=None,
           tint=(1.0, 0.96, 0.86))
    rampa(st, bk(w, 0.6, 0.6))


def przelecz_sc(st, t, w):
    """Przełęcz: kamienista droga między dwiema ścianami skał, w przerwie mglista dal; ostre letnie słońce."""
    niebo_pory(st, w, "lato")
    slonce(st, t, w, xy=(640, 110))
    chmury(st, t, w, k=(1.0, 1.0, 0.0))
    wzgorza(st, t, w, 5, CX, 600, P.gory_dal, (150, 160, 176), d=0.1, haze=0.45, wd=1400)
    klif(st, t, w, 3, 140, 720, P.gory, h=820, d=0.15, kolor=(150, 130, 104))
    klif(st, t, w, 4, 1140, 720, P.gory + 0.002, h=760, d=0.2, kolor=(140, 122, 98))
    ziemia(st, t, w, (160, 140, 110))
    rampa(st, bk(w, 0.7, 0.6))
    kulisy(st, t, w, gazeta=False)


def bateria_sc(st, t, w):
    """Rosyjska bateria pod Achulgo: szańce z koszami na pierwszym planie, w oddali mała skała z twierdzą w dymie."""
    niebo_pory(st, w, "dym")
    chmury(st, t, w, k=(1.0, 1.0, 1.0))
    wzgorza(st, t, w, 6, CX, 600, P.gory_dal, (150, 130, 110), d=0.1, haze=0.35)
    Z0.rise(st, J.skala(), 900, 610, P.gory, bk(w, 0.2, 0.9), t, 1360, w=300, wob=0.0, lift=480, anchor=(0.5, 1.0), haze=0.25)
    Z0.rise(st, J.twierdza(), 900, 610 - 300 * 620 / 760 + 300 * 100 / 760 + 4, P.gory - 0.001, bk(w, 0.35, 0.8), t, 1361, w=200, wob=0.0,
            lift=260, anchor=(0.5, 1.0), haze=0.25)
    Z0.rise(st, J.szance(), CX, 760, P.wzgorza, bk(w, 0.4, 0.9), t, 1362, w=1800, wob=0.0, lift=260, anchor=(0.5, 1.0))
    ziemia(st, t, w, (120, 100, 78))
    rampa(st, bk(w, 0.7, 0.6))
    kulisy(st, t, w, gazeta=False)


def brama_sc(st, t, w):
    """Brama twierdzy Achulgo z bliska: mur z blankami i zamkniętymi wrotami wypełnia scenę; nad nim letnie niebo."""
    niebo_pory(st, w, "lato")
    chmury(st, t, w, k=(1.0, 1.0, 1.0))
    Z0.rise(st, J.brama_twierdzy(), CX, 740, P.miasto, bk(w, 0.25, 0.9), t, 1370, w=1500, wob=0.0, lift=560, anchor=(0.5, 1.0))
    ziemia(st, t, w, (140, 124, 98))
    rampa(st, bk(w, 0.7, 0.6))


SKALA_OBOZ = (1180, 785, 420)  # x, dół, szerokość skały w obozie: płaski szczyt na y ≈ 500 (tam stoi Szamil)


def oboz_sc(st, t, w, namioty=5):
    """Obóz oblężniczy: brązowe letnie wzgórza, z prawej skała Achulgo (na szczycie stoi Szamil), rzędy namiotów."""
    niebo_pory(st, w, "lato")
    slonce(st, t, w, xy=(300, 130))
    wzgorza(st, t, w, 7, CX, 620, P.gory_dal, (170, 146, 104), d=0.1, haze=0.2)
    x, y, wd = SKALA_OBOZ
    Z0.rise(st, J.skala(), x, y, P.gory, bk(w, 0.2, 0.9), t, 1380, w=wd, wob=0.0, lift=480, anchor=(0.5, 1.0))
    for n in range(namioty):
        Z0.rise(st, J.rek_kz("namiot"), 120 + n * 170 - (n % 2) * 40, 690 + (n % 2) * 6, P.droga + 0.004 * n, bk(w, 0.5 + 0.05 * n),
                t, 1381 + n, h=120 - (n % 2) * 14, wob=0.0, anchor=(0.5, 1.0))
    ziemia(st, t, w, (150, 128, 96))
    rampa(st, bk(w, 0.7, 0.6))
    kulisy(st, t, w, gazeta=False)


SKALA_SCIANA = (CX, 850, 1500)  # x, dół, szerokość skały z jaskiniami (ujęcie „upadek”): nad skałą widać mur i niebo


def skala_sc(st, t, w):
    """Skała Achulgo z bliska po upadku: ściana z jaskiniami wypełnia kadr, u góry płonący mur, niebo w dymie."""
    niebo_pory(st, w, "dym")
    x, y, wd = SKALA_SCIANA
    Z0.rise(st, J.skala_sciana(), x, y, P.most, bk(w, 0.2, 0.9), t, 1390, w=wd, wob=0.0, lift=560, anchor=(0.5, 1.0))
    Z0.rise(st, J.mur(1500, 120), CX, skala_szczyt() + 16, P.most - 0.002, bk(w, 0.4, 0.8), t, 1391, w=1300, wob=0.0, lift=200,
            anchor=(0.5, 1.0))
    ziemia(st, t, w, (110, 96, 80))
    rampa(st, bk(w, 0.7, 0.6))


def skala_szczyt():
    """y górnej krawędzi skały z jaskiniami na ekranie (mur twierdzy stoi na niej)."""
    x, y, wd = SKALA_SCIANA
    return y - 760 * wd / 1700 + 100 * wd / 1700


def skala_jaskinia(n):
    """Środek wejścia do n-tej jaskini na ekranie (sceny skala_sc) i szerokość otworu."""
    x, y, wd = SKALA_SCIANA
    s = wd / 1700
    cx, cy = J.SKALA_JASKINIE[n]
    return x - wd / 2 + cx * s, y - 760 * s + cy * s, 140 * s


def ostaniec_sc(st, t, w):
    """Ostaniec w zimie: skalna ściana z boku, za nią szara zimowa dal i łagodne zaśnieżone wzgórza, pada śnieg."""
    niebo_pory(st, w, "zima")
    wzgorza(st, t, w, 8, CX, 620, P.gory_dal, (226, 228, 234), d=0.1, haze=0.3)
    wzgorza(st, t, w, 9, CX - 300, 680, P.gory, (208, 212, 220), d=0.2)
    klif(st, t, w, 5, 160, 790, P.wzgorza, h=980, d=0.25, kolor=(120, 112, 108))
    ziemia(st, t, w, (220, 222, 228))
    rampa(st, bk(w, 0.7, 0.6))
    kulisy(st, t, w, gazeta=False)


# ---------- dekoracje 2, akty III–VI ----------

def sala_tyflis_sc(st, t, w):
    """Pałac namiestnika w Tyflisie (Woroncow): ochrowa sala z ostrołukowymi oknami i dywanem na ścianie, żyrandol."""
    spod(st, (96, 64, 44))
    st.put(J.sala_tyflis(), CX, 740, P.miasto, w=2100, anchor=(0.5, 1.0), shadow=None)
    rampa(st, bk(w, 0.7, 0.6))


def sala_tronowa_sc(st, t, w):
    """Sala tronowa: czerwone obicia, tron pod baldachimem, czerwony chodnik."""
    spod(st, (176, 150, 120))
    st.put(J.sala_tronowa(), CX, 740, P.miasto, w=2100, anchor=(0.5, 1.0), shadow=None)
    rampa(st, bk(w, 0.7, 0.6))


def namiot_sc(st, t, w):
    """Namiot polowy Woroncowa: płótno, maszty, odchylona poła z widokiem na las; ubita ziemia."""
    spod(st, (130, 112, 84))
    st.put(J.namiot_wnetrze(), CX, 740, P.miasto, w=2100, anchor=(0.5, 1.0), shadow=None)
    ziemia(st, t, w, (130, 112, 84), y=820)
    rampa(st)


def izba_kz(st, t, w, v=0, okno_x=None, noc=False):
    """Izba w aule, trzy różne pokoje jednego domu (zamiast muru i okna „Bonnie and Clyde”): 0 — izba Szamila z dywanem
    i niszą, 1 — pokój syna z półką rosyjskich książek, 2 — sypialnia nocą ze skrzynią; okienko z okiennicami, dywan na podłodze."""
    ciemnosc(st, (0.22, 0.16, 0.11))
    st.put(J.izba_sciana(v), CX, 730, P.miasto, w=2100, anchor=(0.5, 1.0), shadow=None, tint=(0.62, 0.58, 0.6) if noc else None)
    if okno_x is not None:
        st.put(J.okienko(noc), okno_x, 300, P.most, w=200, anchor=(0.5, 0.5))
    ziemia(st, t, w, (120, 92, 64), y=820)
    Z0.rise(st, J.dywan(v), CX, 800, P.droga + 0.01, bk(w, 0.4), t, 1400 + v, w=1500, wob=0.0, lift=120, anchor=(0.5, 1.0), sy=0.5)
    rampa(st, bk(w, 0.6, 0.6))


def przedgorze_sc(st, t, w):
    """Przedgórze Czeczenii (Tołstoj): zielone łagodne wzgórza, wąski Terek, kozacka strażnica na słupach, trawa."""
    niebo_pory(st, w, "lato")
    slonce(st, t, w, xy=(1000, 130))
    chmury(st, t, w)
    wzgorza(st, t, w, 10, CX, 600, P.gory_dal, (130, 150, 120), d=0.1, haze=0.3)
    wzgorza(st, t, w, 11, CX + 300, 660, P.gory, (104, 128, 76), d=0.2)
    Z0.rise(st, J.straznica(), 1040, 650, P.miasto, bk(w, 0.3, 0.9), t, 1410, h=300, wob=0.0, lift=360, anchor=(0.5, 1.0))
    Z0.rise(st, J.rzeka(False), CX, 700, P.most, bk(w, 0.35), t, 1411, w=2000, wob=0.0, lift=160, anchor=(0.5, 1.0), sy=0.3)
    ziemia(st, t, w, (118, 132, 80))
    rampa(st, bk(w, 0.7, 0.6))
    kulisy(st, t, w, gazeta=False)


def polka_sc(st, t, w):
    """Półka nad przepaścią (księżne w drodze w góry): z lewej wysoka ściana skały, z prawej głęboka dolina z rzeką daleko
    w dole, chmury poniżej ścieżki."""
    niebo_pory(st, w, "lato")
    slonce(st, t, w, xy=(1050, 110))
    wzgorza(st, t, w, 12, CX + 200, 700, P.gory_dal, (140, 150, 170), d=0.1, haze=0.4)
    Z0.rise(st, J.rzeka(False), CX + 300, 690, P.gory_dal + 0.002, bk(w, 0.2), t, 1420, w=1200, wob=0.0, lift=120, anchor=(0.5, 1.0), sy=0.2,
            haze=0.4)
    chmury(st, t, w, k=(0.0, 1.0, 1.0))
    klif(st, t, w, 7, 120, 760, P.gory, h=1100, d=0.15, kolor=(138, 120, 98))
    ziemia(st, t, w, (140, 124, 100))
    rampa(st, bk(w, 0.7, 0.6))
    kulisy(st, t, w, gazeta=False)


def wedeno_sc(st, t, w, cialo=True):
    """Wedeno: stolica Szamila w lesistych górach — ciemnozielone zalesione stoki zamiast skał, buki w oddali."""
    _niebo_kz(st, w)
    if not cialo:
        pass
    elif w.noc > 0.5:
        gwiazdy(st, t, bk(w, 0.3), seed=13)
    else:
        slonce(st, t, w)
        chmury(st, t, w)
    wzgorza(st, t, w, 13, CX, 590, P.gory_dal, (78, 100, 80), d=0.1, haze=0.3)
    for n in range(7):
        x = 60 + n * 200
        Z0.rise(st, J.rek_kz("buk"), x, 640, P.gory + 0.003 * n, bk(w, 0.2 + 0.04 * n), t, 1430 + n, h=300, wob=0.15, anchor=(0.5, 1.0),
                haze=0.25, tint=(0.7, 0.8, 0.7))
    wzgorza(st, t, w, 14, CX - 200, 680, P.gory + 0.03, (70, 92, 60), d=0.25)
    ziemia(st, t, w, (110, 100, 80))
    rampa(st, bk(w, 0.7, 0.6))
    kulisy(st, t, w, gazeta=False)


def kaluga_sc2(st, t, w):
    """Kaługa: rosyjska równina bez gór — płaskie zielone pola, brzozy, w oddali biała cerkiew ze złotymi kopułami."""
    niebo_pory(st, w, "lato")
    slonce(st, t, w)
    chmury(st, t, w)
    wzgorza(st, t, w, 15, CX, 600, P.gory_dal, (140, 160, 110), d=0.1, haze=0.3, sy=0.5)
    Z0.rise(st, J.cerkiew(), 300, 600, P.gory, bk(w, 0.2, 0.9), t, 1440, h=210, wob=0.0, lift=300, anchor=(0.5, 1.0), haze=0.2)
    for n, x in enumerate((90, 1180, 1260)):
        Z0.rise(st, J.rek_kz("brzoza"), x, 680, P.gory + 0.01 + 0.002 * n, bk(w, 0.3 + 0.05 * n), t, 1441 + n, h=420, wob=0.2, anchor=(0.5, 1.0))
    Z0.rise(st, J.rek_kz("dom_kaluga"), 760, 650, P.miasto, bk(w, 0.3, 0.9), t, 1000, w=760, wob=0.0, lift=460, anchor=(0.5, 1.0))
    ziemia(st, t, w, (110, 130, 80))
    rampa(st, bk(w, 0.7, 0.6))
    kulisy(st, t, w, gazeta=False)


def pracownia_sc(st, t, w, v=0):
    """Pracownia pisarza (zamiast tapety „Bonnie and Clyde”): 0 — Londyn 1960, regały z książkami i okno gilotynowe;
    1 — Herbert 1965, ściana z sęczastej sosny, żaluzje, korkowa tablica."""
    spod(st, (120, 92, 64))  # pod ścianą, zanim wyrośnie ziemia sceny (koniec świata 28.11: Herbert 39 645 px pustki w 0 s)
    if v == 0:
        st.put(J.regaly(0), CX, 730, P.miasto, w=2100, anchor=(0.5, 1.0), shadow=None)
        J.hang(st, J.okno_londyn(), 1000, 130, P.miasto + 0.01, bk(w, 0.2), t, 1450, h=360, drop=500, sway=0.25, strings=(0.1, 0.9))
    else:
        st.put(J.panele_sosna(), CX, 730, P.miasto, w=2100, anchor=(0.5, 1.0), shadow=None)
    ziemia(st, t, w, (120, 92, 64), y=820)
    rampa(st, bk(w, 0.6, 0.6))


def biblioteka_sc(st, t, w, noc=False):
    """Biblioteka (akt VI, dowód ze słów): ściana regałów z książkami, ciepłe światło lampy."""
    spod(st, (110, 84, 60))
    st.put(J.regaly(0 if noc else 1), CX, 730, P.miasto, w=2100, anchor=(0.5, 1.0), shadow=None, tint=(0.8, 0.76, 0.72) if noc else None)
    st.put(J.glow(), 900, 300, P.miasto + 0.01, w=900, anchor=(0.5, 0.5), mode="add", alpha=0.16, shadow=None, tint=(1.0, 0.86, 0.6))
    ziemia(st, t, w, (110, 84, 60), y=820)
    rampa(st, bk(w, 0.6, 0.6))


def gran_wieczor_sc(st, t, w):
    """Grań o zmierzchu (puenta: biała flaga): ściana skały z boku, pomarańczowe niebo, ciemne łagodne pasma w dole."""
    niebo_pory(st, w, "zmierzch")
    slonce(st, t, w, xy=(300, 400))
    wzgorza(st, t, w, 16, CX, 640, P.gory_dal, (96, 76, 116), d=0.1, haze=0.2)
    wzgorza(st, t, w, 17, CX + 400, 700, P.gory, (64, 52, 82), d=0.2)
    klif(st, t, w, 8, 1260, 780, P.wzgorza, h=900, d=0.25, kolor=(98, 84, 86))
    ziemia(st, t, w, (90, 76, 80))
    rampa(st, bk(w, 0.7, 0.6))



# Blaty mebli tego filmu (dekoracje 2): rejestrowane tutaj, bo podgląd na żywo (na_zywo.py) przeładowuje scena.py po
# zapisie, a moduły silnika układu (uklad, uklad_wb) wczytuje raz — bez tego ujęcia z nowymi meblami zwracały błąd
# „nie ma ujęcia 'stol_palac'” (28.11).
import uklad as _U  # noqa: E402
_U.POWIERZCHNIE.update({"stol_palac": {"blat": (0, 360, 0)}, "biurko_palac": {"blat": (0, 460, 0)}, "stol_polowy": {"blat": (0, 360, 0)},
                        "biurko_pisarza": {"blat": (0, 460, 0)}, "lozko_kz": {"materac": (30, 490, 62)}, "skrzynka": {"blat": (0, 220, 0)}})



# ---------- dni mijają na nitkach (reżyser 28.11, ujęcie 24: „księżyc wlatuje przez słońce… tak nie może być”) ----------

def _trapez(u, r=0.15):
    """Droga 0..1 przy prędkości narastającej przez r, stałej i hamującej przez r — szczyt prędkości 1/(1−r) średniej
    (ease ma 1,5–2×: w środku cyklu ciała przeskakiwały po ~110 px na klatkę)."""
    u = clamp(u, 0.0, 1.0)
    v = 1.0 / (1.0 - r)
    if u < r:
        return v * u * u / (2 * r)
    if u > 1 - r:
        return 1.0 - v * (1 - u) ** 2 / (2 * r)
    return v * (u - r / 2)


def cykl_dni(t, t0, dl, cykle=2, D=1450.0, x0=905.0):
    """Położenia ciał na niebie w cyklu dni: na jednej linii jadą w lewo na nitkach po kolei słońce, księżyc, słońce…
    w odstępie D większym niż kadr z ciałem (1280 + 140), więc w kadrze jest zawsze najwyżej jedno: słońce znika za lewą
    kulisą, zanim księżyc wjedzie z prawej (Metoda filmu 4, Wytyczne 1.6). Przed t0 i po końcu słońce wisi w spoczynku (x0).
    Zwraca (lista (rodzaj, x), noc 0..1) — noc rośnie, gdy księżyc zbliża się do środka kadru (ściemnia już przy wjeździe)."""
    p = _trapez((t - t0) / dl) * cykle if dl > 0 else 0.0
    off = p * 2 * D
    ciala, noc = [], 0.0
    for k in range(2 * cykle + 1):
        x = x0 + k * D - off
        if -260 < x < 1540 + D - 1100:
            ciala.append(("slonce" if k % 2 == 0 else "ksiezyc", x))
        if k % 2:
            noc = max(noc, clamp(1 - abs(x - 640) / (D * 0.6), 0.0, 1.0))
    return ciala, ease(noc)


def niebo_dni(st, t, w, ciala, noc, y_s=110, y_k=130, gwiazdy_seed=7):
    """Rysuje cykl dni: papier nocy kładzie się na papier dnia (noc 0..1), gwiazdy zjeżdżają na nitkach, słońce i księżyc
    wiszą na nitkach w swoich położeniach (cykl_dni) PRZED pasem chmur — za chmurami księżyc w środku nocy był schowany
    i scena ciemniała bez księżyca (arkusz ujęcia 24, 28.11). Dekoracja ma być narysowana z cialo=False."""
    pc = P.chmury + 0.03
    if noc > 0.01:
        st.put(J.niebo_sp(True), CX, CY, P.niebo + 0.0005, w=1760, anchor=(0.5, 0.5), shadow=None, alpha=noc)
    for rodzaj, x in ciala:
        if rodzaj == "slonce":
            st.put(J.glow(), x, y_s + 85, pc, w=620, anchor=(0.5, 0.5), mode="add", alpha=0.30 * (1 - noc), shadow=None, z=-1)
            J.hang(st, J.slonce_bc(), x, y_s, pc, 1.0, t, 1, w=140, shadow=(5, 7, 9, 0.30), haze=0.1)
        else:
            ksiezyc(st, t, 1.0, x=x, y=y_k, p=pc)
    gwiazdy(st, t, noc, seed=gwiazdy_seed)


def gory_dolina(st, t, w, tint=None):
    """Drugie ułożenie gór: dolina w głąb — z lewej i z prawej zbocza schodzą ku środkowi, w środku daleki ośnieżony grzbiet."""
    gory_pasmo(st, t, w, "dal", CX, 520, P.gory_dal, 0.1, wd=1100, haze=0.35, tint=tint, seed=21)
    Z0.rise(st, J.gory("srodek", 22), -60, 700, P.gory, bk(w, 0.25, 0.9), t, 1460, w=1300, wob=0.0, lift=420, anchor=(0.5, 1.0), tint=tint,
            sy=0.8)
    Z0.rise(st, J.gory("srodek", 23), 1340, 700, P.gory + 0.002, bk(w, 0.3, 0.9), t, 1461, w=1300, wob=0.0, lift=420, anchor=(0.5, 1.0),
            tint=tint, sy=0.8)


def gory_szczyt(st, t, w, tint=None):
    """Trzecie ułożenie gór: jeden wielki ośnieżony szczyt pośrodku, przed nim niskie zielono-brązowe przedgórze."""
    Z0.rise(st, J.szczyt(), 760, 640, P.gory_dal, bk(w, 0.15, 0.9), t, 1462, w=1100, wob=0.0, lift=520, anchor=(0.5, 1.0), tint=tint, haze=0.1)
    wzgorza(st, t, w, 19, CX, 690, P.gory, (126, 118, 86), d=0.3)


# =====================================================================================================================
# ---------- scenografie filmu o Joulupukki (2.12.2026): własne dekoracje, trzy podejścia na scenerię (KARTA, sekcja 5) ----------
# =====================================================================================================================

def niebo_jp(st, pora):
    st.put(J.niebo_zima(pora), CX, CY, P.niebo, w=1760, anchor=(0.5, 0.5), shadow=None)


def przedplan_jp(st, t, w):
    """Przedplan: gałąź świerku z czapą śniegu z góry kadru, nieostra (własny wycinek, nie gałąź „Pierwszego cesarza”)."""
    if w.kulisy:
        st.put(J.galaz_swierku(), -40, -40, 0.95, w=460, anchor=(0.0, 0.0), rot=-6 + 1.4 * noise(t, 401, 0.3), blur=4.0,
               shadow=(8, 12, 16, 0.35))


def zorza_sc(st, t, k, y=170, n=2, mienie=1.0):
    """Zorza na nitkach: wstęgi z bibuły rozwijają się (k 0..1) i falują; mienie 0..1 — wstęgi pulsują barwą, a po nich
    przesuwają się pionowe smugi światła (reżyser 3.12, marker koniec1 5,00 s: „te zorze niech się mienią”)."""
    for v in range(n):
        kk = clamp(k * 1.6 - 0.5 * v)
        if kk <= 0:
            continue
        kol = ((110, 230, 170), (150, 120, 230))[v % 2]
        x_ = CX + 120 * (v - 0.5) + 30 * noise(t, 410 + v, 0.15)
        J.hang(st, J.zorza(v, kol), x_, y + 40 * v, P.chmury + 0.01 * v, kk, t, 410 + v, w=1500, drop=420, sway=0.6,
               strings=(0.15, 0.85), shadow=None, tint=None)
        if mienie > 0 and kk >= 1:  # puls jasności wstęgi (ta sama bibuła, dodana światłem)
            puls = 0.5 + 0.5 * math.sin(t * 2.3 + 1.9 * v)
            st.put(J.zorza(v, kol), x_, y + 40 * v, P.chmury + 0.01 * v + 0.002, w=1500, anchor=(0.5, 0.0), mode="add",
                   alpha=mienie * (0.15 + 0.35 * puls), shadow=None)
    if mienie > 0 and k > 0.3:
        for j in range(14):  # smugi płyną wzdłuż wstęg, każda w swoim tempie, i gasną/rozbłyskują
            x = CX - 760 + (j * 113 + t * (55 + 18 * (j % 4))) % 1520
            blask = max(0.0, math.sin(t * (1.7 + 0.23 * j) + j * 2.1))
            kol = (0.55, 1.0, 0.75) if j % 3 else (0.75, 0.6, 1.0)
            st.put(J.smuga_zorzy(), x, y + 40 + 50 * math.sin(x / 260 + j % 2), P.chmury + 0.015, h=320 + 60 * (j % 3), anchor=(0.5, 0.0),
                   sx=0.8 + 0.5 * (j % 3), mode="add", alpha=mienie * clamp((k - 0.3) / 0.4) * 0.75 * blask, tint=kol, shadow=None)


def pokoj_sc(st, t, w, drzwi_k=0.0, sine=0.0, drzwi_x=250, okno_x=930, piec=True, choinka=True, kot=True, puls=0.0):
    """Dzisiejszy fiński pokój w Wigilię (hak, puenta): jasne panele, okno ze świecznikiem-łukiem, biały piec kaflowy z rurą,
    choinka, drzwi wejściowe z wieńcem i wieszakiem, stół z białym obrusem, dywanik w paski. drzwi_k 0..1 — skrzydło drzwi się
    otwiera (za nim sina zamieć XIX w.), sine — światło pokoju robi się sine (wpada noc sprzed 150 lat).
    Reżyser 3.12 (markery b_wigilia, b_prog, grzeczne): bez szpar wokół drzwi — otwór ma wymiar skrzydła, a krawędzie kryje
    biała framuga; puls 0..1 — przy każdym „KNOCK” drzwi powiększają się w rytm pukania (zamiast drżenia, które odsłaniało
    otwór)."""
    kol = (lerp(1.0, 0.7, sine), lerp(1.0, 0.78, sine), lerp(1.0, 1.0, sine))
    ciemnosc(st, (0.30, 0.26, 0.22))
    st.put(J.sciana_pokoju(), CX, 720, P.miasto, w=2200, anchor=(0.5, 1.0), shadow=None, tint=kol)
    J.hang(st, J.okno_wigilia(True), okno_x, 90, P.miasto + 0.01, bk(w, 0.2), t, 120, h=380, drop=500, sway=0.2, strings=(0.1, 0.9))
    if piec:
        Z0.rise(st, J.piec_kaflowy(), 1200, 712, P.miasto + 0.02, bk(w, 0.3), t, 121, h=680, wob=0.0)
    kd = ease(bk(w, 0.25))
    lift_d = (1 - kd) * 600  # otwór i framuga wyrastają razem z drzwiami (Wytyczne 1.2)
    if kd > 0:
        st.put(J.framuga(), drzwi_x - 126 - 20 * 540 / 430, 708 + lift_d, P.miasto + 0.013, h=540 * 450 / 430, anchor=(0.0, 1.0),
               shadow=(3, 4, 6, 0.25))
    if drzwi_k > 0:
        st.put(J.otwor_drzwi(), drzwi_x - 126, 708, P.miasto + 0.012, h=540, anchor=(0.0, 1.0), shadow=None)
    s_p = 1.0 + 0.1 * clamp(puls)  # drzwi „puchną” na każdym uderzeniu, środkiem w miejscu
    # reżyser 3.12 (marker „grzeczne” 2,60 s: „popraw poszerz te drzwi żeby nie było szpary”): otwarte skrzydło nie jest już
    # wąską listwą w otworze — obraca się na zawiasie i staje szeroko do pokoju, na ścianie po lewej (lustrzane, ciemniejsze)
    sw = 1 - 1.42 * ease(drzwi_k)
    sw = sw if abs(sw) >= 0.04 else math.copysign(0.04, sw)
    Z0.rise(st, J.drzwi_wejsciowe(), drzwi_x - 126 * s_p, 708 + 27 * clamp(puls), P.miasto + 0.014, bk(w, 0.25), t, 122, h=540 * s_p,
            wob=0.0, anchor=(0.0, 1.0), sx=sw, shadow=(4, 6, 8, 0.3), tint=(1, 1, 1) if sw > 0 else (0.82, 0.8, 0.8))
    st.put(J.wieszak(), drzwi_x + 200, 250 - 400 * (1 - ease(bk(w, 0.3))), P.miasto + 0.011, w=220, anchor=(0.5, 0.5), shadow=(3, 4, 6, 0.3))
    if choinka:
        Z0.rise(st, J.choinka(), 700, 712, P.miasto + 0.025, bk(w, 0.35), t, 123, h=560, wob=0.05)
        if bk(w, 0.35) >= 1:
            lampki_choinki(st, t, 700, 712, 560, P.miasto + 0.026)
    Z0.rise(st, J.regal_ksiazki(), 1010, 712, P.miasto + 0.018, bk(w, 0.32), t, 127, h=470, wob=0.0)
    Z0.rise(st, J.lampa_stojaca(), 520, 712, P.miasto + 0.022, bk(w, 0.38), t, 128, h=430, wob=0.05)
    st.put(J.glow(), 520, 330, P.miasto + 0.023, w=420, anchor=(0.5, 0.5), mode="add", alpha=0.22 * bk(w, 0.6), shadow=None,
           tint=(1.0, 0.85, 0.6))
    Z0.rise(st, J.podloga_jasna(), CX, 820, P.droga, bk(w, 0.3), t, 124, w=2200, wob=0.0, lift=220, anchor=(0.5, 1.0))
    Z0.rise(st, J.dywan_paski(), 640, 748, P.droga + 0.01, bk(w, 0.4), t, 125, w=900, wob=0.0, lift=80, anchor=(0.5, 1.0), sy=0.5)
    if kot and bk(w, 0.6) >= 1:  # rudy kot śpi na dywaniku (zasiew gagu: ucieka, kiedy w progu staną rogi)
        st.put(J.kot(0), 930, 708, P.lalki + 0.012, h=70, anchor=(0.5, 1.0), rot=2 * noise(t, 129, 0.3))
    rampa(st, bk(w, 0.6, 0.6))


def lampki_choinki(st, t, x, y, h, p):
    """Lampki choinki mienią się jak zapalone (reżyser 3.12, uwaga do „nazwa”: „niech światełka się mienią na choince”): te same
    26 punktów co białe lampki J.choinka (to samo ziarno), każda w swoim rytmie, w czterech ciepłych kolorach."""
    r = random.Random(490)
    k = h / 640
    for j in range(26):
        yj = r.uniform(60, 540)
        dx = (yj - 40) * 0.3
        xj = 180 + r.uniform(-dx, dx)
        kol = [(1.0, 0.9, 0.55), (1.0, 0.5, 0.4), (0.6, 0.85, 1.0), (1.0, 0.78, 0.4)][j % 4]
        mig = 0.5 + 0.5 * math.sin(t * (2.6 + 0.45 * (j % 5)) + j * 2.3)
        st.put(J.glow(), x + (xj - 180) * k, y - (640 - yj) * k, p, w=34 * k / 0.875 * (0.7 + 0.6 * mig), anchor=(0.5, 0.5), mode="add",
               alpha=0.15 + 0.7 * mig, shadow=None, tint=kol)


def stol_pokoju(st, t, w, x=840, garnek=1.0, k=1.0):
    """Stół z białym obrusem przed dziećmi (dzieci chowają się pod nim) i garnek grzanego wina z parą. Zwraca y blatu."""
    h = 170
    Z0.rise(st, J.stol_dzis(), x, 716, P.lalki + 0.02, min(k, bk(w, 0.45)), t, 126, h=h, wob=0.05)
    blat = 716 - h + h * J.STOL_DZIS_BLAT / 300
    garnek = garnek * (bk(w, 0.6) >= 1)  # garnek staje na stole, kiedy stół już stoi (Wytyczne 1.2)
    if garnek > 0:
        st.put(J.garnek(), x + 60, blat + 4, P.lalki + 0.022, h=104 * garnek, anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.35))  # Gemini 3.12: czytelna etykieta
        for n in range(3):  # para
            f = (t * 0.6 + n / 3) % 1.0
            st.put(Z0.prop("kulka"), x + 20 + 22 * n + 12 * math.sin(t * 2 + n), blat - 60 - 120 * f, P.lalki + 0.023, h=26 + 30 * f,
                   anchor=(0.5, 0.5), alpha=0.35 * (1 - f) * garnek, tint=(1.0, 1.0, 1.0), shadow=None)
    return blat


def dom_dzis_sc(st, t, w, zamiec=0.0, drzwi_k=0.0, balwan_x=1000, marchew=None):
    """Dzisiejszy czerwony dom z zewnątrz w Wigilię: noc, świece w oknach, świerki, zaspy; zamieć (śnieg z wiatrem).
    marchew 0..1 — nos bałwana odpada i spada w śnieg (reżyser 3.12, marker „puk” 5,97 s: „przesuń bałwana w lewo i niech mu
    odpadnie marchewka z nosa”); None — bałwan z nosem."""
    niebo_jp(st, "noc")
    ksiezyc(st, t, bk(w, 0.2), 1080, 110)
    gwiazdy(st, t, bk(w, 0.3), seed=21)
    for n, (v, x) in enumerate(((0, 120), (2, 1180))):  # domy sąsiadów w głębi
        Z0.rise(st, J.dom_dzis(v), x, 600, P.gory, bk(w, 0.15 + 0.05 * n), t, 135 + n, w=520, wob=0.0, tint=(0.8, 0.82, 0.92))
    for n, (v, x, h) in enumerate(((1, 60, 520), (6, 1230, 560), (4, 1060, 420))):
        Z0.rise(st, J.swierk(v), x, 712, P.drzewa - 0.02 * (n == 2), bk(w, 0.2 + 0.1 * n), t, 130 + n, h=h, wob=0.1)
    Z0.rise(st, J.dom_czerwony(), CX, 712, P.miasto, bk(w, 0.3), t, 133, w=900, wob=0.0)
    Z0.rise(st, J.balwan(marchew is None or marchew <= 0), balwan_x, 716, P.wzgorza, bk(w, 0.45), t, 137, h=180, wob=0.05)
    if marchew is not None and marchew > 0:  # nos odpada: obraca się czubkiem w dół i spada w śnieg u stóp bałwana
        f = clamp(marchew)
        nx, ny = balwan_x + 6 * f, lerp(568, 704, f * f)
        st.put(J.marchewka(), nx, ny, P.wzgorza + 0.001, h=11, anchor=(0.0, 0.5), rot=lerp(0, 75, ease(min(1.0, f * 1.6))),
               shadow=(2, 3, 3, 0.3))
    Z0.rise(st, J.skrzynka(), 260, 716, P.wzgorza, bk(w, 0.5), t, 138, h=150, wob=0.05)
    Z0.rise(st, J.zaspa(1), CX, 820, P.droga, bk(w, 0.4), t, 134, w=2200, wob=0.0, lift=200, anchor=(0.5, 1.0))
    snieg(st, t, 1.0, n=int(22 + 40 * zamiec), seed=5, wiatr=4 * zamiec)
    rampa(st, bk(w, 0.6, 0.6))
    przedplan_jp(st, t, w)


def wies_sc(st, t, w, pora="zmierzch", slonce_k=1.0, domy=(3, 5, 6), obora=None):
    """Droga przez wieś XIX w. o zmierzchu: domy z bali w trzech planach, płot z żerdzi, brzozy, zaspy; słońce zjeżdża za las.
    obora — zamiast spichlerza obora z wrotami (x 1000), w której chłopcy przebierają się za kozły (reżyser 4.12: „wies” kończy się
    tam, gdzie zaczyna się „stroj”); wartość 0..1 — jak mocno obora drży (w środku trwa przebieranie)."""
    niebo_jp(st, pora)
    if slonce_k > 0:
        slonce(st, t, w, k=slonce_k, xy=(1000, 210))
    Z0.rise(st, J.brzeg_swierki(), CX, 560, P.gory_dal, bk(w, 0.1), t, 140, w=2400, wob=0.0, lift=300, anchor=(0.5, 1.0),
            tint=(0.7, 0.72, 0.85))
    for n, (x, wd, pp) in enumerate(((240, 380, P.gory), (1040, 420, P.gory), (620, 560, P.miasto))):
        Z0.rise(st, J.dom_wsi(domy[n]), x, 612 if pp == P.gory else 660, pp, bk(w, 0.2 + 0.1 * n), t, 141 + n, w=wd, wob=0.0)
    if obora is None:
        Z0.rise(st, J.aitta(0), 900, 640, P.miasto + 0.01, bk(w, 0.32), t, 148, h=260, wob=0.0)
    else:
        d = clamp(obora)
        st.put(J.stodola(1), 1000 + 4 * d * math.sin(t * 47), 652 - 3 * d * abs(math.sin(t * 31)), P.miasto + 0.01, h=300,
               anchor=(0.5, 1.0), rot=1.2 * d * math.sin(t * 38), shadow=(3, 4, 6, 0.3))
    Z0.rise(st, J.zuraw_studni(), 330, 700, P.miasto + 0.012, bk(w, 0.34), t, 149, h=300, wob=0.0)
    Z0.rise(st, J.sosna_zima(1), 1260, 712, P.drzewa - 0.01, bk(w, 0.3), t, 150, h=620, wob=0.1)
    Z0.rise(st, J.brzoza(2), 120, 712, P.drzewa, bk(w, 0.35), t, 144, h=560, wob=0.1)
    Z0.rise(st, J.brzoza(1), 1150, 712, P.drzewa, bk(w, 0.4), t, 145, h=520, wob=0.1)
    Z0.rise(st, J.plot_zerdzie(), 960, 700, P.most, bk(w, 0.45), t, 146, w=900, wob=0.0)
    Z0.rise(st, J.zaspa(0), CX, 820, P.droga, bk(w, 0.4), t, 147, w=2200, wob=0.0, lift=200, anchor=(0.5, 1.0))
    rampa(st, bk(w, 0.6, 0.6))
    przedplan_jp(st, t, w)


def obora_sc(st, t, w):
    """Obora przy latarni (wnętrze): deski, siano, latarnia na haku z ciepłym światłem."""
    ciemnosc(st, (0.16, 0.12, 0.09))
    st.put(J.sciana_obory(), CX, 730, P.miasto, w=2100, anchor=(0.5, 1.0), shadow=None, tint=(0.9, 0.82, 0.72))
    Z0.rise(st, J.siano(0), 220, 712, P.most, bk(w, 0.3), t, 150, w=520, wob=0.0)
    Z0.rise(st, J.siano(1), 1100, 712, P.most, bk(w, 0.35), t, 151, w=480, wob=0.0)
    J.hang(st, J.latarnia_wis(), 640, 120, P.drzewa, bk(w, 0.5), t, 152, h=110, drop=420, sway=1.2)
    st.put(J.glow(), 640, 230, P.drzewa, w=900, anchor=(0.5, 0.5), mode="add", alpha=0.32 * bk(w, 0.6), shadow=None, tint=(1.0, 0.8, 0.5))
    Z0.rise(st, J.podloga_jasna(), CX, 820, P.droga, bk(w, 0.3), t, 153, w=2200, wob=0.0, lift=220, anchor=(0.5, 1.0),
            tint=(0.62, 0.52, 0.42))
    rampa(st, bk(w, 0.6, 0.6))


def chata_sc(st, t, w, czapa=0.0, drzwi_k=0.0, x=640, latarnia=True, v=0, drzewa=(2, 3), czapa_w_lewo=False):
    """Chata z bali nocą: księżyc, gwiazdy, świerki, zaspy, latarnia nad drzwiami. czapa 0..1 — czapa śniegu zsuwa się z dachu
    przed drzwi (gag), drzwi_k — skrzydło drzwi się uchyla (ciepłe światło). Zwraca (x drzwi, y progu)."""
    niebo_jp(st, "noc")
    ksiezyc(st, t, bk(w, 0.2), 1040, 120)
    gwiazdy(st, t, bk(w, 0.3), seed=23)
    for n, (xx, h) in enumerate(((110, 540), (1200, 580))):
        Z0.rise(st, J.swierk(drzewa[n]), xx, 712, P.drzewa, bk(w, 0.2 + 0.1 * n), t, 160 + n, h=h, wob=0.1)
    wd = 860
    sk = wd / 900
    Z0.rise(st, J.chata(v), x, 712, P.miasto, bk(w, 0.3), t, 162, w=wd, wob=0.0)
    dx = x - wd / 2 + J.CHATA_DRZWI[0] * sk
    kb = ease(bk(w, 0.3))
    if kb < 1:  # drzwi, latarnia i czapa śniegu wyrastają razem z chatą (Wytyczne 1.2)
        czapa = max(czapa, 0.0)
    lift = (1 - kb) * 600
    if drzwi_k > 0:
        st.put(J.glow(), dx, 600, P.miasto + 0.01, w=360, anchor=(0.5, 0.5), mode="add", alpha=0.4 * ease(drzwi_k), shadow=None,
               tint=(1.0, 0.8, 0.5))
        st.put(J.wnetrze_drzwi(), dx - 75 * sk, 712 + lift, P.miasto + 0.0105, w=150 * sk, h=260 * sk, anchor=(0.0, 1.0), shadow=None,
               alpha=ease(clamp(drzwi_k * 1.6)))  # ciepła sień w otworze (reżyser 3.12: „otwórz drzwi do końca”)
    # reżyser 3.12 (marker drzwi): „otwórz drzwi do końca” — przy drzwi_k = 1 skrzydło obraca się na zawiasie do wąskiego paska
    st.put(J.drzwi_deski(), dx - 75 * sk, 712 + lift, P.miasto + 0.012, h=260 * sk, anchor=(0.0, 1.0), sx=max(0.04, 1 - 0.96 * ease(drzwi_k)),
           shadow=(3, 4, 6, 0.3))
    if latarnia:
        st.put(J.latarnia_wis(v), dx + 110, 712 - 300 * sk + lift, P.miasto + 0.013, h=90, anchor=(0.5, 0.0), rot=2 * noise(t, 163, 0.4))
        st.put(J.glow(), dx + 110, 712 - 250 * sk + lift, P.miasto + 0.013, w=260, anchor=(0.5, 0.5), mode="add", alpha=0.35 * kb, shadow=None,
               tint=(1.0, 0.8, 0.5))
    dach_y = 712 - 560 * sk + 100 * sk
    if czapa < 1 and not czapa_w_lewo:
        f = ease(czapa)
        st.put(J.czapa_sniegu(), x + 40 * f, dach_y - 30 * sk + 260 * f * f + lift, P.miasto + 0.014 + 0.2 * f, w=wd * 1.04,
               anchor=(0.5, 0.0), rot=8 * f, alpha=1 - pr(czapa, 0.8, 0.2), shadow=(3, 5, 7, 0.3))
    elif czapa < 0.5:  # czapa zsuwa się po lewej połaci dachu na kozły pod drzwiami; z okapu spada już jako kupa śniegu (ujęcie)
        f = czapa * czapa / 0.25
        st.put(J.czapa_sniegu(), x - 330 * f, dach_y - 30 * sk + 150 * f + lift, P.miasto + 0.014 + 0.2 * f, w=wd * 1.04,
               anchor=(0.5, 0.0), rot=-10 * f, alpha=1 - pr(czapa, 0.4, 0.1), shadow=(3, 5, 7, 0.3))
    Z0.rise(st, J.zaspa(2), CX, 820, P.droga, bk(w, 0.4), t, 164, w=2200, wob=0.0, lift=200, anchor=(0.5, 1.0))
    rampa(st, bk(w, 0.6, 0.6))
    return dx, 712


def izba_jp(st, t, w, swieca=1.0, v=1):
    """Izba z bali przy stole z resztkami uczty: ława, beczka z czopem, dzban, świece (wnętrze, ciepłe światło)."""
    ciemnosc(st, (0.2, 0.14, 0.1))
    st.put(J.sciana_bale(v), CX, 730, P.miasto, w=2100, anchor=(0.5, 1.0), shadow=None, tint=(0.95, 0.86, 0.74))
    Z0.rise(st, J.beczka(), 1060, 712, P.lalki - 0.012, bk(w, 0.3), t, 170, h=250, wob=0.0)
    Z0.rise(st, J.podloga_jasna(), CX, 820, P.droga, bk(w, 0.3), t, 172, w=2200, wob=0.0, lift=220, anchor=(0.5, 1.0),
            tint=(0.66, 0.54, 0.42))
    rampa(st, bk(w, 0.6, 0.6))


def stol_izby(st, t, w, x=560, k=1.0):
    """Długi stół z resztkami przed lalkami; zwraca y blatu."""
    h = 200
    Z0.rise(st, J.stol_dlugi(), x, 716, P.lalki + 0.02, min(k, bk(w, 0.45)), t, 171, w=760, wob=0.03)
    blat = 716 - 300 * (760 / 1100) + J.STOL_BLAT * (760 / 1100)
    if bk(w, 0.6) >= 1:  # resztki stają na stole, kiedy stół już stoi
        st.put(J.resztki(), x - 40, blat + 6, P.lalki + 0.021, w=640, anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.3))
    return blat


def podworze_sc(st, t, w):
    """Podwórze z boku chaty nocą: ściana stodoły, stos drew, sanie na górce, świerki."""
    niebo_jp(st, "noc")
    ksiezyc(st, t, bk(w, 0.2), 260, 110)
    gwiazdy(st, t, bk(w, 0.3), seed=27)
    Z0.rise(st, J.swierk(5), 1220, 712, P.drzewa, bk(w, 0.2), t, 180, h=560, wob=0.1)
    Z0.rise(st, J.stodola(0), 760, 650, P.miasto, bk(w, 0.25), t, 181, w=860, wob=0.0, tint=(0.8, 0.8, 0.9))
    Z0.rise(st, J.aitta(1), 120, 640, P.miasto - 0.01, bk(w, 0.3), t, 183, h=280, wob=0.0, tint=(0.8, 0.8, 0.9))
    Z0.rise(st, J.zaspa(3), CX, 820, P.droga, bk(w, 0.4), t, 182, w=2200, wob=0.0, lift=200, anchor=(0.5, 1.0))
    rampa(st, bk(w, 0.6, 0.6))
    przedplan_jp(st, t, w)


def jezioro_sc(st, t, w, zorza_k=1.0, mitra_k=0.0):
    """Zamarznięte jezioro nocą: zorza na nitkach, ciemny brzeg ze świerkami, tafla lodu; mitra wschodzi zamiast księżyca."""
    niebo_jp(st, "noc")
    gwiazdy(st, t, bk(w, 0.2), seed=31, n=22)
    zorza_sc(st, t, zorza_k)
    if mitra_k > 0:
        # reżyser 3.12: „zrób mitrę bardziej wyraźną” — przed wstęgami zorzy (już nie prześwituje przez bibułę), większa,
        # z mocniejszą poświatą; dalej za brzegiem ze świerkami (wschodzi zza horyzontu)
        st.put(J.glow(), 980, 380, P.chmury + 0.029, w=520, anchor=(0.5, 0.5), mode="add", alpha=0.5 * ease(mitra_k), shadow=None,
               tint=(1.0, 0.9, 0.6))
        st.put(J.mitra_sylwetka(), 980, 500 - 190 * ease(mitra_k), P.chmury + 0.03, h=200, anchor=(0.5, 1.0), shadow=None)
    Z0.rise(st, J.brzeg_swierki(), CX, 520, P.gory, bk(w, 0.2), t, 190, w=2400, wob=0.0, lift=300, anchor=(0.5, 1.0))
    Z0.rise(st, J.sauna(0), 260, 540, P.gory + 0.01, bk(w, 0.25), t, 193, h=150, wob=0.0, tint=(0.7, 0.72, 0.85))
    Z0.rise(st, J.lod(), CX, 740, P.most, bk(w, 0.3), t, 191, w=2200, wob=0.0, lift=200, anchor=(0.5, 1.0))
    Z0.rise(st, J.zaspa(4), CX, 830, P.droga, bk(w, 0.45), t, 192, w=2200, wob=0.0, lift=160, anchor=(0.5, 1.0))
    rampa(st, bk(w, 0.6, 0.6))


def foto_sc(st, t, w):
    """Podwórze w wiosce w 1928, w dzień (zdjęcia Public Domain Review): spichlerz na palach, studnia z żurawiem, brzozy, dom;
    blade zimowe niebo — inne miejsce i inna pora niż nocne chaty (trzy podejścia do wsi, Metoda 4)."""
    niebo_jp(st, "dzien")
    slonce(st, t, w, xy=(1060, 160))
    Z0.rise(st, J.brzeg_swierki(), CX, 560, P.gory_dal, bk(w, 0.1), t, 600, w=2400, wob=0.0, lift=300, anchor=(0.5, 1.0),
            tint=(0.7, 0.76, 0.8))
    Z0.rise(st, J.dom_wsi(7), 280, 640, P.gory, bk(w, 0.2), t, 601, w=420, wob=0.0)
    Z0.rise(st, J.aitta(2), 980, 680, P.miasto, bk(w, 0.25), t, 602, h=380, wob=0.0)
    Z0.rise(st, J.zuraw_studni(), 560, 690, P.miasto + 0.01, bk(w, 0.3), t, 603, h=320, wob=0.0)
    Z0.rise(st, J.brzoza(3), 90, 712, P.drzewa, bk(w, 0.35), t, 604, h=600, wob=0.1)
    Z0.rise(st, J.zaspa(6), CX, 820, P.droga, bk(w, 0.4), t, 605, w=2200, wob=0.0, lift=200, anchor=(0.5, 1.0))
    rampa(st, bk(w, 0.6, 0.6))


# =====================================================================================================================
# ---------- scenografie aktu II: Myra w IV w. (port w słońcu, nocna uliczka, izba z paleniskiem, sobór, kościół nocą,
# scena przedzielona) — trzy podejścia do Miry (Metoda 4) ----------
# =====================================================================================================================

def niebo_myra(st, pora):
    st.put(J.niebo_myra(pora), CX, CY, P.niebo, w=1760, anchor=(0.5, 0.5), shadow=None)


def myra_port_sc(st, t, w, slonce_k=1.0, domy=(0, 3, 6, 1, 4)):
    """Port Miry w słońcu: morze z falami, łodzie się kołyszą, białe domy w dwóch rzędach, oliwki."""
    niebo_myra(st, "poludnie")
    slonce(st, t, w, k=slonce_k, xy=(980, 150))
    Z0.rise(st, J.morze(), CX, 560, P.gory_dal, bk(w, 0.1), t, 720, w=2400, wob=0.0, lift=200, anchor=(0.5, 1.0))
    for n, (x, v) in enumerate(((820, 0), (1120, 1))):
        st.put(J.lodz(True, v), x + 14 * math.sin(t * 0.9 + n), 520 + 5 * math.sin(t * 1.4 + n * 2), P.gory_dal + 0.01, h=150,
               anchor=(0.5, 1.0), rot=3 * math.sin(t * 1.1 + n), alpha=bk(w, 0.25))
    for n, (x, wd, y, pp) in enumerate(((150, 320, 600, P.gory), (430, 360, 610, P.gory), (1180, 320, 600, P.gory),
                                       (300, 420, 680, P.miasto), (1000, 400, 680, P.miasto))):
        Z0.rise(st, J.dom_myra(domy[n]), x, y, pp, bk(w, 0.2 + 0.06 * n), t, 721 + n, w=wd, wob=0.0)
    Z0.rise(st, J.oliwka(0), 70, 712, P.drzewa, bk(w, 0.4), t, 727, h=420, wob=0.1)
    Z0.rise(st, J.oliwka(2), 1220, 712, P.drzewa, bk(w, 0.45), t, 728, h=380, wob=0.1)
    Z0.rise(st, J.podloga_jasna(), CX, 820, P.droga, bk(w, 0.4), t, 729, w=2200, wob=0.0, lift=200, anchor=(0.5, 1.0), tint=(1.0, 0.92, 0.78))
    rampa(st, bk(w, 0.6, 0.6))


DOM_OJCA = (720, 712, 660)  # x środka, dół, szerokość domu ojca w scenie nocnej uliczki


def myra_noc_sc(st, t, w, mrok=0.0, pranie_k=1.0):
    """Nocna uliczka Miry: księżyc, gwiazdy, ciemne domy w głębi, dom ubogiego ojca z otworem okna, sznur z praniem.
    Zwraca (x, y) środka okna i plan lalek za oknem."""
    niebo_myra(st, "noc")
    ksiezyc(st, t, bk(w, 0.2), 1080, 120)
    gwiazdy(st, t, bk(w, 0.3), seed=41)
    for n, (x, v) in enumerate(((140, 2), (360, 5), (1180, 7))):
        Z0.rise(st, J.dom_myra(v, True), x, 640, P.gory, bk(w, 0.2 + 0.05 * n), t, 730 + n, w=340, wob=0.0)
    x, y, wd = DOM_OJCA
    sk = wd / 660
    p_dom = P.miasto + 0.02
    Z0.rise(st, J.dom_ojca_tyl(), x, y, p_dom - 0.006, bk(w, 0.3), t, 734, w=wd, wob=0.0)
    Z0.rise(st, J.dom_ojca_przod(True), x, y, p_dom, bk(w, 0.3), t, 734, w=wd, wob=0.0, shadow=(4, 6, 8, 0.3))
    if pranie_k > 0:
        st.put(J.pranie(), 330, 250 + 400 * (1 - ease(bk(w, 0.4))), P.miasto + 0.03, w=780, anchor=(0.5, 0.0), rot=2 * noise(t, 735, 0.4))
    Z0.rise(st, J.podloga_jasna(), CX, 820, P.droga, bk(w, 0.4), t, 736, w=2200, wob=0.0, lift=200, anchor=(0.5, 1.0), tint=(0.5, 0.5, 0.62))
    rampa(st, bk(w, 0.6, 0.6))
    ox0, oy0, ox1, oy1 = J.DOM_OJCA_OKNO
    return (x - wd / 2 + (ox0 + ox1) / 2 * sk, y - 620 * sk + (oy0 + oy1) / 2 * sk, p_dom - 0.003)


def myra_izba_sc(st, t, w, ogien=1.0):
    """Wnętrze domu ojca w nocy: ochrowa ściana, palenisko z ogniem, sznur z pończochami, okienko po lewej."""
    ciemnosc(st, (0.18, 0.12, 0.08))
    st.put(J.sciana_myra(True), CX, 730, P.miasto, w=2100, anchor=(0.5, 1.0), shadow=None)
    st.put(J.okno_wigilia(True) if False else J.rama_foto(220, 180), 200, 260, P.miasto + 0.01, w=200, anchor=(0.5, 0.5), tint=(0.3, 0.32, 0.5))
    Z0.rise(st, J.palenisko(), 760, 712, P.miasto + 0.02, bk(w, 0.3), t, 740, h=380, wob=0.0)
    st.put(J.glow(), 760, 640, P.miasto + 0.03, w=600, anchor=(0.5, 0.5), mode="add", alpha=0.4 * ogien * (0.85 + 0.15 * noise(t, 741, 4.0)),
           shadow=None, tint=(1.0, 0.7, 0.4))
    Z0.rise(st, J.podloga_jasna(), CX, 820, P.droga, bk(w, 0.4), t, 742, w=2200, wob=0.0, lift=200, anchor=(0.5, 1.0), tint=(0.6, 0.48, 0.36))
    rampa(st, bk(w, 0.6, 0.6))


def sobor_sc(st, t, w):
    """Sala soboru za dnia: jasne ściany, kolumny w dwóch planach, kamienne ławy biskupów."""
    ciemnosc(st, (0.4, 0.36, 0.3))
    st.put(J.sciana_kosciola(False), CX, 730, P.miasto, w=2100, anchor=(0.5, 1.0), shadow=None)
    for n, x in enumerate((120, 420, 860, 1160)):
        Z0.rise(st, J.kolumna(n % 2), x, 712, P.miasto + 0.01, bk(w, 0.2 + 0.05 * n), t, 750 + n, h=640, wob=0.0)
    Z0.rise(st, J.podloga_jasna(), CX, 820, P.droga, bk(w, 0.4), t, 755, w=2200, wob=0.0, lift=200, anchor=(0.5, 1.0), tint=(0.95, 0.9, 0.8))
    rampa(st, bk(w, 0.6, 0.6))


def krypta_sc(st, t, w, lodz_x=1100, lodz_k=1.0):
    """Kościół w Mirze nocą: ściana z łukiem, przez łuk port i łódź (za ścianą); sarkofag stawia ujęcie."""
    niebo_myra(st, "noc")
    gwiazdy(st, t, bk(w, 0.3), seed=43, obszar=(800, 1400, 60, 300))
    Z0.rise(st, J.morze(True), CX, 640, P.gory, bk(w, 0.15), t, 760, w=2400, wob=0.0, lift=200, anchor=(0.5, 1.0))
    if lodz_k > 0:
        st.put(J.lodz(True, 1), lodz_x, 600 + 4 * math.sin(t * 1.3), P.gory + 0.01, h=200, anchor=(0.5, 1.0), rot=3 * math.sin(t), alpha=bk(w, 0.25))
    st.put(J.sciana_kosciola_luk(True), CX, 730, P.miasto, w=2100, anchor=(0.5, 1.0), shadow=None)
    Z0.rise(st, J.podloga_jasna(), CX, 820, P.droga, bk(w, 0.4), t, 761, w=2200, wob=0.0, lift=200, anchor=(0.5, 1.0), tint=(0.55, 0.52, 0.6))
    rampa(st, bk(w, 0.6, 0.6))


def dzielona_sc(st, t, w, kurtyna_k=1.0, pora_prawa="noc", strona=None):
    """Scena przedzielona (Gemini: podział ekranu na pół): z lewej Myra w słońcu z domem i oknem, z prawej śnieg i chata
    z drzwiami; pośrodku zjeżdża pas kurtyny. Zwraca (x okna po lewej, x drzwi po prawej).
    strona="lewa" / "prawa" — kamera stoi blisko na jednej połowie: niebo tej połowy sięga za kurtynę, a niebo i morze drugiej
    nie (przy najeździe paralaksa przesuwała dalekie plany i jasne niebo Miry wystawało zza kurtyny po stronie śniegu)."""
    nieba = [(J.niebo_myra("poludnie"), 320, P.niebo), (J.niebo_zima(pora_prawa), 960, P.niebo + 0.0004)]  # każda połowa ma swoje
    if strona == "prawa":
        nieba = [(J.niebo_zima(pora_prawa), 960, P.niebo + 0.0004), (J.niebo_zima(pora_prawa), 560, P.niebo + 0.0003)]
    elif strona == "lewa":
        nieba = [(J.niebo_myra("poludnie"), 320, P.niebo + 0.0005), (J.niebo_myra("poludnie"), 720, P.niebo + 0.0004)]
    for spr, x, pp in nieba:
        st.put(spr, x, CY, pp, w=700, sy=900 * spr.w / (700 * spr.h), anchor=(0.5, 0.5), shadow=None)  # niebo (rozciągnięte w pionie)
    slonce(st, t, w, xy=(240, 140))
    if strona != "lewa":
        gwiazdy(st, t, bk(w, 0.3), seed=45, n=8, obszar=(700, 1210, 40, 220))
    if strona != "prawa":
        st.put(J.morze(), 320, 560, P.gory_dal, w=700, sy=120 * 2400 / (700 * 220), anchor=(0.5, 1.0), shadow=None, alpha=bk(w, 0.2))
    Z0.rise(st, J.dom_myra(2), 330, 712, P.miasto, bk(w, 0.3), t, 770, w=460, wob=0.0)
    Z0.rise(st, J.oliwka(1), 90, 712, P.drzewa, bk(w, 0.4), t, 771, h=360, wob=0.1)
    Z0.rise(st, J.chata(2), 960, 712, P.miasto, bk(w, 0.3), t, 772, w=560, wob=0.0)
    Z0.rise(st, J.swierk(3), 1220, 712, P.drzewa, bk(w, 0.4), t, 773, h=440, wob=0.1)
    st.put(J.zaspa(7, w=700, h=180), 960, 820, P.droga, w=700, anchor=(0.5, 1.0), shadow=None, alpha=bk(w, 0.4))
    st.put(J.podloga_jasna(), 320, 820, P.droga, w=700, sy=180 * 2200 / (700 * 200), anchor=(0.5, 1.0), shadow=None, tint=(1.0, 0.92, 0.78),
           alpha=bk(w, 0.4))
    if kurtyna_k > 0:
        st.put(J.kurtyna_srodek(), 640, -40 + (1 - ease(kurtyna_k)) * -900, P.lalki + 0.05, h=900, anchor=(0.5, 0.0), shadow=(6, 0, 10, 0.4))
    rampa(st, bk(w, 0.6, 0.6))
    return 330 - 460 / 2 + 210 * 460 / 420 * 0.9, 960 - 560 / 2 + J.CHATA_DRZWI[0] * 560 / 900


# =====================================================================================================================
# ---------- scenografie aktu III: Ameryka XIX w., Finlandia 1900–1927, Laponia ----------
# =====================================================================================================================

KOMIN_NY = (700, 540)  # x, krawędź czapy komina na dachu w ujęciu „ameryka” (h=190, stopa 712)


def dachy_sc(st, t, w):
    """Dachy Nowego Jorku nocą: ceglane kamienice z kominami i wieżą ciśnień w głębi, na pierwszym planie dach z kominem."""
    niebo_jp(st, "noc")
    ksiezyc(st, t, bk(w, 0.2), 220, 110)
    gwiazdy(st, t, bk(w, 0.3), seed=51)
    for n, (x, v) in enumerate(((120, 0), (420, 2), (760, 4), (1100, 1), (1300, 5))):
        Z0.rise(st, J.kamienica_ny(v), x, 640, P.gory, bk(w, 0.15 + 0.05 * n), t, 900 + n, w=360, wob=0.0, tint=(0.75, 0.75, 0.9))
    Z0.rise(st, J.zaspa(8, w=2200, h=220, kolor=(220, 224, 236)), CX, 830, P.most, bk(w, 0.35), t, 906, w=2200, wob=0.0, lift=200, anchor=(0.5, 1.0))
    Z0.rise(st, J.komin_dach(160), KOMIN_NY[0], 712, P.lalki + 0.03, bk(w, 0.4), t, 907, h=190, wob=0.0)
    rampa(st, bk(w, 0.6, 0.6))


def oboz_sc(st, t, w):
    """Obóz żołnierzy Unii zimą o zmierzchu (1863): rzędy namiotów, ognisko z blaskiem, śnieg."""
    niebo_jp(st, "zmierzch")
    Z0.rise(st, J.brzeg_swierki(), CX, 560, P.gory_dal, bk(w, 0.1), t, 910, w=2400, wob=0.0, lift=300, anchor=(0.5, 1.0), tint=(0.6, 0.62, 0.8))
    for n, (x, y, pp, hh) in enumerate(((240, 620, P.gory, 160), (520, 620, P.gory, 170), (1000, 620, P.gory, 160), (1220, 640, P.miasto, 220),
                                        (760, 650, P.miasto, 230))):
        Z0.rise(st, J.namiot_unii(n), x, y, pp, bk(w, 0.2 + 0.05 * n), t, 911 + n, h=hh, wob=0.0)
    Z0.rise(st, J.ognisko(), 420, 712, P.lalki - 0.01, bk(w, 0.45), t, 917, h=90, wob=0.0)
    st.put(J.glow(), 420, 650, P.lalki - 0.008, w=420, anchor=(0.5, 0.5), mode="add", alpha=0.35 * bk(w, 0.6) * (0.85 + 0.15 * noise(t, 918, 5.0)),
           shadow=None, tint=(1.0, 0.7, 0.4))
    Z0.rise(st, J.zaspa(9), CX, 820, P.droga, bk(w, 0.4), t, 919, w=2200, wob=0.0, lift=200, anchor=(0.5, 1.0))
    rampa(st, bk(w, 0.6, 0.6))


def drukarnia_sc(st, t, w, plyta=0.0):
    """Drukarnia Harper's Weekly: ściana z odbitkami na sznurach, prasa; plyta 0..1 — płyta prasy zjeżdża."""
    ciemnosc(st, (0.2, 0.16, 0.12))
    st.put(J.sciana_drukarni(), CX, 730, P.miasto, w=2100, anchor=(0.5, 1.0), shadow=None)
    Z0.rise(st, J.prasa_drukarska(), 900, 712, P.miasto + 0.02, bk(w, 0.3), t, 920, h=420, wob=0.0)
    Z0.rise(st, J.podloga_jasna(), CX, 820, P.droga, bk(w, 0.4), t, 921, w=2200, wob=0.0, lift=200, anchor=(0.5, 1.0), tint=(0.62, 0.56, 0.5))
    rampa(st, bk(w, 0.6, 0.6))


def izba1900_sc(st, t, w):
    """Fińska izba ok. 1900: zielone deski, ryijy na ścianie, pierwsza choinka ze świeczkami, długi stół."""
    ciemnosc(st, (0.22, 0.2, 0.16))
    st.put(J.sciana_1900(), CX, 730, P.miasto, w=2100, anchor=(0.5, 1.0), shadow=None)
    Z0.rise(st, J.choinka_swiece(), 1120, 712, P.miasto + 0.02, bk(w, 0.3), t, 930, h=500, wob=0.05)
    Z0.rise(st, J.podloga_jasna(), CX, 820, P.droga, bk(w, 0.4), t, 931, w=2200, wob=0.0, lift=200, anchor=(0.5, 1.0), tint=(0.8, 0.7, 0.56))
    rampa(st, bk(w, 0.6, 0.6))


def szkola_sc(st, t, w, drzwi_k=0.0):
    """Sala szkolna na zabawie gwiazdkowej ok. 1920: boazeria, tablica, drzwi sali (otwierają się), choinka."""
    ciemnosc(st, (0.3, 0.26, 0.2))
    st.put(J.sciana_szkoly(), CX, 730, P.miasto, w=2100, anchor=(0.5, 1.0), shadow=None)
    if drzwi_k > 0:
        st.put(J.otwor_drzwi(), 190, 712, P.miasto + 0.01, h=460, anchor=(0.5, 1.0), shadow=None, tint=(0.5, 0.5, 0.6))
    Z0.rise(st, J.drzwi_sali(), 80, 712, P.miasto + 0.012, bk(w, 0.25), t, 940, h=460, wob=0.0, anchor=(0.0, 1.0), sx=max(0.05, 1 - 0.9 * ease(drzwi_k)))
    Z0.rise(st, J.choinka_swiece(), 1180, 712, P.miasto + 0.02, bk(w, 0.3), t, 941, h=480, wob=0.05)
    Z0.rise(st, J.podloga_jasna(), CX, 820, P.droga, bk(w, 0.4), t, 942, w=2200, wob=0.0, lift=200, anchor=(0.5, 1.0), tint=(0.86, 0.76, 0.6))
    rampa(st, bk(w, 0.6, 0.6))


def radio_sc(st, t, w, on_air=False):
    """Z lewej studio radiowe 1927 (panele, mikrofon, lampka ON AIR), z prawej kąt domu z radiem i krzesłem."""
    ciemnosc(st, (0.24, 0.2, 0.16))
    st.put(J.sciana_radia(), CX, 730, P.miasto, w=2100, anchor=(0.5, 1.0), shadow=None)
    st.put(J.lampka_on_air(on_air), 300, 120 - 300 * (1 - ease(bk(w, 0.3))), P.miasto + 0.01, w=200, anchor=(0.5, 0.5))
    if on_air:
        st.put(J.glow(), 300, 120, P.miasto + 0.012, w=360, anchor=(0.5, 0.5), mode="add", alpha=0.35, shadow=None, tint=(1.0, 0.4, 0.3))
    Z0.rise(st, J.radio_szafka(), 1000, 712, P.miasto + 0.02, bk(w, 0.35), t, 950, h=240, wob=0.0)
    Z0.rise(st, J.podloga_jasna(), CX, 820, P.droga, bk(w, 0.4), t, 951, w=2200, wob=0.0, lift=200, anchor=(0.5, 1.0), tint=(0.7, 0.6, 0.5))
    rampa(st, bk(w, 0.6, 0.6))


def fjeldy_sc(st, t, w, pora="dzien", ucho_k=1.0, ucho_wys=1.0, ucho_rot=0.0, zachod=0.0):
    """Fjeldy Laponii pod śniegiem: dalekie pasmo, Korvatunturi w kształcie ucha (ucho_wys 0..1 — wyrasta zza horyzontu,
    ucho_k 0..1 — zbocze składa się w ucho), bliskie łagodne fjeldy, zaspy. zachod 0..1 (pora „dzien”) — słońce zachodzi za
    dalekie fjeldy, niebo różowieje (reżyser 4.12: „koniec3” zaczyna się w świetle „korva” i zmierzch zapada w ujęciu)."""
    niebo_jp(st, pora if pora != "dzien" else "dzien")
    if pora == "dzien":  # błękitniejsze niebo za fjeldami, żeby śnieżne ucho się odcinało
        st.put(J.glow(), CX, 120, P.niebo + 0.001, w=1800, anchor=(0.5, 0.5), mode="mul", alpha=0.35 * (1 - zachod), shadow=None,
               tint=(0.7, 0.82, 1.0))
        if zachod > 0:
            st.put(J.glow(), CX, 260, P.niebo + 0.0015, w=2600, anchor=(0.5, 0.5), mode="mul", alpha=0.75 * zachod, shadow=None,
                   tint=(0.95, 0.55, 0.6))
        slonce(st, t, w, xy=(260 - 40 * zachod, 150 + 420 * zachod))
    Z0.rise(st, J.fjeld(0, kolor=(214, 222, 236)), CX, 560, P.gory_dal, bk(w, 0.1), t, 960, w=2400, wob=0.0, lift=300, anchor=(0.5, 1.0),
            tint=(0.75, 0.72, 0.9) if pora != "dzien" else None)
    if ucho_wys > 0:
        st.put(J.ucho_fjeld(round(ucho_k, 1)), 820, 640 + 560 * (1 - ease(ucho_wys)), P.gory, h=560, anchor=(0.5, 1.0), shadow=(6, 8, 12, 0.35),
               rot=1.5 * math.sin(t * 9) * (0.2 < ucho_k < 1.0) + ucho_rot, tint=(0.78, 0.74, 0.92) if pora != "dzien" else None)
    Z0.rise(st, J.fjeld(2), CX, 860, P.miasto, bk(w, 0.3), t, 962, w=2400, wob=0.0, lift=300, anchor=(0.5, 1.0),
            tint=(0.8, 0.76, 0.92) if pora != "dzien" else None)
    Z0.rise(st, J.zaspa(10), CX, 830, P.droga, bk(w, 0.4), t, 963, w=2200, wob=0.0, lift=200, anchor=(0.5, 1.0))
    rampa(st, bk(w, 0.6, 0.6))


# =====================================================================================================================
# ---------- scenografie aktu IV: koło podbiegunowe latem 1950, wioska Mikołaja, dzisiejsza ulica, Gävle ----------
# =====================================================================================================================

def krag_sc(st, t, w):
    """Koło podbiegunowe pod Rovaniemi latem 1950: błękitne niebo, las brzóz i świerków, łąka z kwiatami."""
    st.put(J.niebo_lato(), CX, CY, P.niebo, w=1760, anchor=(0.5, 0.5), shadow=None)
    slonce(st, t, w, xy=(1080, 130))
    Z0.rise(st, J.brzeg_swierki(), CX, 560, P.gory_dal, bk(w, 0.1), t, 1000, w=2400, wob=0.0, lift=300, anchor=(0.5, 1.0), tint=(0.6, 0.8, 0.6))
    for n, (x, v, h) in enumerate(((90, 0, 560), (220, 3, 480), (1180, 1, 540))):
        Z0.rise(st, J.brzoza(v), x, 712, P.drzewa - 0.02 * (n == 1), bk(w, 0.2 + 0.05 * n), t, 1001 + n, h=h, wob=0.1)
    Z0.rise(st, J.laka_lato(), CX, 820, P.droga, bk(w, 0.4), t, 1004, w=2200, wob=0.0, lift=200, anchor=(0.5, 1.0))
    rampa(st, bk(w, 0.6, 0.6))


def wioska_sc(st, t, w, domki=1.0):
    """Wioska Mikołaja zimą nocą: zorza, chata (z niej wyrosła wioska), domki z lampkami (domki 0..1 — wyrastają po kolei)."""
    niebo_jp(st, "noc")
    zorza_sc(st, t, bk(w, 0.3), y=140, n=1)
    gwiazdy(st, t, bk(w, 0.3), seed=61)
    for n, (x, v, wd) in enumerate(((180, 5, 340), (420, 2, 300), (900, 6, 320), (1140, 0, 340))):
        k = min(bk(w, 0.3), clamp(domki * 1.6 - 0.2 * n))
        Z0.rise(st, J.dom_wsi(v), x, 640, P.gory, k, t, 1010 + n, w=wd, wob=0.0)
        if k >= 1:
            st.put(J.lampki(260, 70, n), x, 640 - 0.5 * wd, P.gory + 0.002, w=wd * 0.8, anchor=(0.5, 0.0))
            sk = wd * 0.8 / 260  # lampki mienią się jak zapalone (reżyser 3.12, marker 2,93 s: „niech te wszystkie bombki się mienią”)
            for j in range(12):
                xj = (j + 0.5) * 260 / 12
                yj = 20 + 40 * math.sin(math.pi * xj / 260)
                kol = [(1.0, 0.86, 0.45), (1.0, 0.4, 0.35), (0.45, 0.8, 1.0), (0.55, 1.0, 0.55)][(j + n) % 4]
                mig = 0.5 + 0.5 * math.sin(t * (3.1 + 0.7 * ((j * 5 + n) % 4)) + j * 1.7 + n)
                st.put(J.glow(), x - wd * 0.4 + xj * sk, 640 - 0.5 * wd + yj * sk, P.gory + 0.003, w=46 * sk * (0.8 + 0.5 * mig), anchor=(0.5, 0.5),
                       mode="add", alpha=0.25 + 0.6 * mig, shadow=None, tint=kol)
    Z0.rise(st, J.chata(1), 660, 700, P.miasto, bk(w, 0.3), t, 1015, w=600, wob=0.0)
    st.put(J.szyld("POST"), 660, 360 - 400 * (1 - ease(bk(w, 0.5))), P.miasto + 0.01, h=50, anchor=(0.5, 0.5))
    for n, (x, v) in enumerate(((60, 7), (1250, 2))):
        Z0.rise(st, J.swierk(v), x, 712, P.drzewa, bk(w, 0.4), t, 1016 + n, h=520, wob=0.1)
    Z0.rise(st, J.zaspa(11), CX, 830, P.droga, bk(w, 0.4), t, 1018, w=2200, wob=0.0, lift=200, anchor=(0.5, 1.0))
    rampa(st, bk(w, 0.6, 0.6))


ULICA_DRZWI = (700, 712)  # drzwi pani, do której pukają dzieci (ujęcie „nuutti_dzis”)


def ulica_dzis_sc(st, t, w, drzwi_k=0.0):
    """Ulica w zachodniej Finlandii 13 stycznia w dzień: domy sąsiadów w czterech kolorach, bałwan, skrzynka, drzwi do pukania;
    drzwi_k 0..1 — skrzydło otwiera się na zawiasie z lewej, w otworze ciepła sień (reżyser 3.12, „nuutti_dzis”, marker 5,90 s)."""
    niebo_jp(st, "dzien")
    slonce(st, t, w, xy=(1100, 140))
    for n, (x, v, wd, pp, y) in enumerate(((150, 3, 420, P.gory, 620), (1150, 1, 420, P.gory, 620), (700, 0, 700, P.miasto, 712))):
        Z0.rise(st, J.dom_dzis(v), x, y, pp, bk(w, 0.2 + 0.05 * n), t, 1020 + n, w=wd, wob=0.0)
    dw = 300 * 200 / 430
    if drzwi_k > 0:
        st.put(J.wnetrze_drzwi(), ULICA_DRZWI[0] - dw / 2, 712, P.miasto + 0.0095, w=dw, h=300, anchor=(0.0, 1.0), shadow=None,
               alpha=ease(clamp(drzwi_k * 1.6)))
    Z0.rise(st, J.drzwi_wejsciowe(), ULICA_DRZWI[0] - dw / 2, 712, P.miasto + 0.01, bk(w, 0.35), t, 1023, h=300, wob=0.0, anchor=(0.0, 1.0),
            sx=max(0.04, 1 - 0.96 * ease(drzwi_k)))
    Z0.rise(st, J.balwan(), 1120, 716, P.wzgorza, bk(w, 0.45), t, 1024, h=170, wob=0.05)
    Z0.rise(st, J.swierk(6), 60, 712, P.drzewa, bk(w, 0.4), t, 1025, h=460, wob=0.1)
    Z0.rise(st, J.zaspa(12), CX, 830, P.droga, bk(w, 0.4), t, 1026, w=2200, wob=0.0, lift=200, anchor=(0.5, 1.0))
    rampa(st, bk(w, 0.6, 0.6))


def gavle_sc(st, t, w):
    """Plac w Gävle nocą: pastelowe kamienice dookoła placu, śnieg."""
    niebo_jp(st, "noc")
    gwiazdy(st, t, bk(w, 0.3), seed=63)
    for n, (x, v) in enumerate(((100, 0), (360, 1), (920, 2), (1180, 3))):
        Z0.rise(st, J.kamienica_szw(v), x, 640, P.gory, bk(w, 0.15 + 0.05 * n), t, 1030 + n, w=300, wob=0.0, tint=(0.7, 0.72, 0.9))
    Z0.rise(st, J.zaspa(13, w=2200, h=200, kolor=(214, 218, 232)), CX, 830, P.droga, bk(w, 0.4), t, 1035, w=2200, wob=0.0, lift=200, anchor=(0.5, 1.0))
    rampa(st, bk(w, 0.6, 0.6))


# =====================================================================================================================
# ---------- scenografie filmu o Warrenie Buffetcie (8.12.2026): własne dekoracje (zestaw_wb, sekcja „Warren Buffett”),
# ---------- miejsca aktu I z księgi świata (docs/filmy/warren-buffett/ujecia/ksiega.py, „places”) ----------
# =====================================================================================================================

def ark_pkt(wh, u, v, x, y, wd=None, hd=None, anchor=(0.5, 1.0), sx=1.0):
    """Punkt (u, v) arkusza W × H wycinka z crop=False w kadrze wzorcowym, gdy wycinek stoi kotwicą `anchor` w (x, y)
    i ma szerokość wd albo wysokość hd. wh — arkusz w pełnej rozdzielczości (szkic zmniejsza obraz, a nie arkusz)."""
    W_, H_ = wh
    wd = hd * W_ / H_ if wd is None else wd
    hd = wd * H_ / W_ if hd is None else hd
    return x + (u / W_ - anchor[0]) * wd * sx, y + (v / H_ - anchor[1]) * hd


def ark_prost(wh, prost, x, y, wd=None, hd=None, anchor=(0.5, 1.0)):
    """Prostokąt (x0, y0, x1, y1) arkusza w kadrze (drzwi, okno, otwór okienka)."""
    x0, y0 = ark_pkt(wh, prost[0], prost[1], x, y, wd, hd, anchor)
    x1, y1 = ark_pkt(wh, prost[2], prost[3], x, y, wd, hd, anchor)
    return x0, y0, x1, y1


def plama(st, x0, y0, x1, y1, p, kolor, alpha=1.0):
    """Prostokąt jednej barwy (wnętrze za otwartymi drzwiami, otwór okienka)."""
    w_ = max(1.0, x1 - x0)
    st.put(J.plama_wb(), (x0 + x1) / 2, y1, p, w=w_, sy=(y1 - y0) / (w_ * 36 / 64), anchor=(0.5, 1.0), shadow=None,
           tint=tuple(c / 255 for c in kolor) if max(kolor) > 1 else kolor, alpha=alpha)


def niebo_b(st, pora):
    st.put(J.niebo_wb(pora), CX, CY, P.niebo, w=1760, anchor=(0.5, 0.5), shadow=None)


def ksiezyc_b(st, t, k=1.0, x=1040, y=40):
    if k > 0:
        st.put(J.glow(), x, y + 60, P.slonce, w=420, anchor=(0.5, 0.5), mode="add", alpha=0.22 * ease(k), shadow=None,
               tint=(0.75, 0.85, 1.0), z=-1)
        J.hang(st, J.ksiezyc_wb(), x, y, P.slonce, k, t, 2, drop=480, h=110, shadow=(5, 7, 9, 0.3))


def slonce_b(st, t, k=1.0, x=980, y=40, h=140):
    if k > 0:
        st.put(J.glow(), x, y + h * 0.5, P.slonce, w=h * 4, anchor=(0.5, 0.5), mode="add", alpha=0.3 * ease(k), shadow=None, z=-1)
        J.hang(st, J.slonce_wb(), x, y, P.slonce, k, t, 1, h=h, shadow=(5, 7, 9, 0.30), haze=0.1)


def chmury_b(st, t, k=1.0, tint=None, dy=0):
    for i, (v, x, y, wd) in enumerate(((0, 220, 24, 380), (1, 700, 4, 420), (2, 1110, 50, 340))):
        J.hang(st, J.chmura_wb(v), x + 6 * noise(t, 30 + i, 0.08), y + dy, P.chmury + i * 0.008, k, t, 4 + i, w=wd, sway=0.5,
               strings=(0.3, 0.7), shadow=(7, 10, 11, 0.26), tint=tint)


def rampa_b(st, xs=(CX,)):
    """Rampa w szerokim świecie (dwie dekoracje obok siebie, kamera jedzie z jednej do drugiej): kawałki w xs."""
    u = getattr(st, "uklad", None)
    for x in xs:
        kw = dict(w=2100, anchor=(0.5, 0.0), shadow=(0, -7, 9, 0.45))
        if u is not None:
            u.put("rampa", J.stage_floor(), x, RAMPA, P.rampa, **kw)
        else:
            st.put(J.stage_floor(), x, RAMPA, P.rampa, **kw)


def okna_swiatla(st, t, pts, p, k=1.0, seed=0, kolor=(1.0, 0.84, 0.5), mig=1.0, w=56, alpha=0.6):
    """Światło w oknach (środki okien w kadrze): każde migocze w swoim rytmie (przyjęcie u sąsiadów); k 0..1 — ile okien
    się świeci: przy k → 0 gasną po kolei, nie wszystkie naraz."""
    n = len(pts)
    for j, (x, y) in enumerate(pts):
        kj = clamp(k * n - j)
        if kj <= 0:
            continue
        f = 1.0 - 0.35 * mig * (0.5 + 0.5 * math.sin(t * (2.6 + 0.9 * ((j * 7 + seed) % 5)) + j * 1.7))
        st.put(J.glow(), x, y, p, w=w, anchor=(0.5, 0.5), mode="add", alpha=alpha * kj * f, shadow=None, tint=kolor)


def papiery(st, t, t0, x, y, p, n=10, seed=0, rozrzut=300, czas=2.4, h=34, gora=(120, 260)):
    """Kartki zleceń wylatują w chwili t0 z (x, y) w górę i na boki, potem opadają, kołysząc się, i znikają za rampą
    (Wytyczne 1.12: najpierw lecą, potem spadają — nie wiszą i nie gasną)."""
    for j in range(n):
        r = random.Random(seed * 101 + j)
        f = (t - t0 - 0.03 * j) / czas
        if not 0 < f < 1:
            continue
        vx = r.uniform(-1.0, 1.0) * rozrzut
        up = r.uniform(*gora)
        xx = x + vx * ease_out(min(1.0, f * 1.5)) + 22 * math.sin(f * 11 + j)
        yy = y - up * ease_out(f / 0.3) if f < 0.3 else y - up + 900 * (f - 0.3) ** 1.5
        st.put(J.kartka_wb(j % 3), xx, yy, p, h=h, anchor=(0.5, 0.5), rot=r.uniform(-30, 30) + r.choice((-1, 1)) * 300 * f,
               shadow=(3, 4, 4, 0.3))


def papiery_deszcz(st, t, p, n=12, seed=0, x0=40, x1=1240, h=30, okres=(2.6, 4.2)):
    """Kartki stale opadają z góry nad parkietem (zrzucane z galerii): wpadają zza górnej krawędzi kadru, wirują i znikają
    za rampą."""
    for j in range(n):
        r = random.Random(seed * 53 + j)
        T_ = r.uniform(*okres)
        f = (t / T_ + r.random()) % 1.0
        x = r.uniform(x0, x1) + 40 * math.sin(f * 7 + j)
        y = -40 + 800 * f
        st.put(J.kartka_wb(j % 3), x, y, p, h=h, anchor=(0.5, 0.5), rot=60 * math.sin(f * 9 + j) + 20 * j, shadow=(3, 4, 4, 0.25))


def kurz(st, t, t0, x, y, p, n=16, szer=320, czas=1.6, kolor=(0.62, 0.58, 0.52), seed=0):
    """Kłąb kurzu: kule pyłu rosną i rzedną (zawalenie, upadek, hamowanie)."""
    for j in range(n):
        r = random.Random(seed * 37 + j)
        f = (t - t0 - 0.04 * j) / czas
        if not 0 < f < 1:
            continue
        dx = r.uniform(-0.5, 0.5) * szer * (0.4 + ease_out(f))
        dy = -r.uniform(30, 170) * ease_out(f)
        st.put(Z0.prop("kulka"), x + dx, y + dy, p, h=40 + 120 * f, anchor=(0.5, 0.5), alpha=0.75 * (1 - f) ** 0.8, tint=kolor,
               shadow=None)


def para(st, t, x, y, p, n=4, wys=110, szer=26, okres=1.6, alpha=0.4, seed=0, h=24):
    """Para z kubka, garnka albo kratki ściekowej: kłębki unoszą się, rosną i rzedną."""
    for j in range(n):
        f = (t / okres + j / n + 0.13 * seed) % 1.0
        st.put(Z0.prop("kulka"), x + szer * math.sin(f * 5 + j + seed), y - wys * f, p, h=h + 2 * h * f, anchor=(0.5, 0.5),
               alpha=alpha * (1 - f), tint=(1.0, 1.0, 1.0), shadow=None)


# ---------- parkiet giełdy, jesień 2008 (tytul, b_panika, b_banki, b_zakupy, b_miliardy) ----------

TABLICE_PARKIET = ((300, 34, 0), (980, 50, 1))  # tablice kursów nad parkietem: (x, y zawieszenia, wariant), szerokość 500
FASADA = (640, 612, 380)  # fasada banku w głębi parkietu: x, dół, wysokość (plan P.miasto + 0.006)


def parkiet_sc(st, t, w, pekla=0.0, osuwa=0.0, kurz_t0=None, tablice=(True, True), mig=1.0, bank=True):
    """Parkiet giełdy jesienią 2008 (księga: „parkiet”): ściana sali z wysokimi oknami i galerią, dwie elektroniczne tablice
    kursów na nitkach — migają na czerwono (mig), fasada banku w głębi parkietu, dwa stanowiska handlu, szara posadzka
    zasypana kartkami zleceń. pekla 0..1 — kolumny banku pękają (rysy, drżenie); osuwa 0..1 — fasada osuwa się w głąb za
    posadzkę w kłębie kurzu (kurz_t0); bank=False — po „b_banki” fasady już nie ma; tablice — które tablice wiszą (lewą
    makler wynosi na plecach w gagu „b_banki”)."""
    ciemnosc(st, (0.14, 0.12, 0.11))
    st.put(J.parkiet_sala(), CX, 690, P.miasto, w=2200, anchor=(0.5, 1.0), shadow=None, tint=(0.9, 0.88, 0.86))
    fx, fy, fh = FASADA
    if bank and osuwa < 1:
        f = osuwa * osuwa
        drz = 3.0 * clamp(pekla * 3) * (1 - f) * math.sin(t * 41)
        st.put(J.fasada_banku(pekla > 0.25), fx + drz, fy + 520 * f, P.miasto + 0.006, h=fh, anchor=(0.5, 1.0), rot=-5 * f + 0.5 * drz,
               shadow=(4, 6, 8, 0.3))
    if kurz_t0 is not None:
        kurz(st, t, kurz_t0, fx, fy - 30, P.miasto + 0.03, n=18, szer=560, czas=1.8, seed=5)
    for x, s_ in ((110, 1), (1170, -1)):
        st.put(J.stanowisko(), x, 712, P.lalki - 0.03, h=330, anchor=(0.5, 1.0), sx=s_, shadow=(4, 6, 8, 0.3))
    st.put(J.posadzka_wb("parkiet"), CX, 600, P.droga, w=2200, anchor=(0.5, 0.0), shadow=None)
    for n, (x, y, v) in enumerate(TABLICE_PARKIET):
        if not tablice[n]:
            continue
        J.hang(st, J.tablica_kursow(v), x, y, P.miasto + 0.02, 1.0, t, 210 + v, w=500, drop=420, sway=0.6, strings=(0.15, 0.85))
        if mig > 0:
            m = 0.5 + 0.5 * math.sin(t * 9.0 + n * 2.1)
            st.put(J.glow(), x, y + 80, P.miasto + 0.021, w=640, anchor=(0.5, 0.5), mode="add", alpha=0.32 * mig * m, shadow=None,
                   tint=(1.0, 0.12, 0.08))
    rampa(st, bk(w, 0.6, 0.6))


# ---------- dom przy Farnam Street w Omaha (b_dom, b_pytanie, b_why; akt IV: najbogatszy_b, zostal) ----------

OM_DRZEWO = (300, 545, 320)  # młode drzewo w ogródku w 1958: x pnia, dół (na trawniku), wysokość
OM_HUSTAWKA_L = 150  # długość lin huśtawki: od zaczepu na konarze do deski
DOM_B = (640, 492, 420)  # skromny dom: x środka, dół, szerokość (arkusz 760 × 560, plan P_DOM) — wyraźnie mniejszy od rezydencji
P_DOM = P.miasto + 0.004
REZYDENCJE = ((150, 0), (1130, 1))  # rezydencje sąsiadów: (x, wariant), szerokość REZ_W, dół 500
REZ_W = 640
REZ_H = REZ_W * 620 / 900


def dom_okno():
    x, y, wd = DOM_B
    return ark_prost((760, 560), J.DOM_WB_OKNO, x, y, wd=wd)


def dom_drzwi():
    x, y, wd = DOM_B
    return ark_prost((760, 560), J.DOM_WB_DRZWI, x, y, wd=wd)


def rez_okna(n, rosna=0.0):
    """Środki okien rezydencji n w kadrze (rosną razem z nią)."""
    x, v = REZYDENCJE[n]
    sy = 1.0 + 0.9 * ease(clamp(rosna))
    return [(x + (u / 900 - 0.5) * REZ_W, 500 - (620 - v_) / 620 * REZ_H * sy) for u, v_ in J.REZ_OKNA[v]]


def omaha_sc(st, t, w, pora="noc", rosna=0.0, okna_k=1.0, tv=0.0, drzwi_k=0.0, foto=0.0, palik=0.0, zraszacz_k=0.0, otwor=False,
             latarnie=True, swiatlo_domu=1.0, rok=2008, hustawka=0.0):
    """Ulica w Omaha z domem przy Farnam Street (księga: „dom”): skromny jasny dom ze szklanym gankiem między dwiema
    rezydencjami sąsiadów, drzewa za domami, trawnik, chodnik z latarniami. pora "noc" (2008: księżyc, gwiazdy, w rezydencjach
    migają okna — przyjęcie) albo "rano" (słońce nisko, chmury; okna rezydencji gasną po kolei, gdy okna_k → 0).
    rosna 0..1 albo (lewa, prawa) — rezydencje rosną w górę „jak na drożdżach”; tv 0..1 — w oknie domu niebieskie światło
    telewizora; drzwi_k 0..1 — drzwi domu otwierają się (wnętrze, skrzydło na zawiasie po lewej); foto 0..1 — za oknem
    zjeżdża sepiowe zdjęcie młodej rodziny; palik 0..1 — z trawnika wychyla się tabliczka „$31,500”; zraszacz_k 0..1 — zraszacz
    kręci się na trawniku; otwor — okno domu wycięte (za nim wnętrze: Warren w oknie, zdjęcie, telewizor).
    rok < 1990 (1958, pora "dzien"): ten sam dom, ale zamiast rezydencji parterowe domki sąsiadów tej samej skali, drzewa
    za domami mniejsze, w ogródku z lewej młode drzewo z huśtawką na konarze (hustawka — kąt huśtawki w °, + w prawo).
    Zwraca środek deski huśtawki (x, y, kąt) albo None."""
    noc = pora == "noc"
    tn = (0.66, 0.7, 0.86) if noc else None
    lata50 = rok < 1990
    niebo_b(st, "noc" if noc else ("dzien" if pora == "dzien" else "ranek"))
    if noc:
        ksiezyc_b(st, t, 1.0, 1030, 30)
        gwiazdy(st, t, 1.0, seed=41, n=14, obszar=(60, 1220, 10, 150))
    else:
        slonce_b(st, t, 1.0, 470, 34, h=110)
        chmury_b(st, t)
    for n, (x, v, hh) in enumerate(((430, 0, 400), (860, 1, 380))):
        st.put(J.drzewo_wb(v), x, 490, P.miasto - 0.012, h=hh * (0.8 if lata50 else 1.0), anchor=(0.5, 1.0), rot=0.6 * noise(t, 700 + n, 0.3),
               tint=tn, shadow=(3, 4, 6, 0.25))
    for n, (x, v) in enumerate(REZYDENCJE):
        if lata50:  # 1958: skromne domki sąsiadów (rezydencje wyrosną później)
            st.put(J.bungalow58(v), x + (40 if n == 0 else -40), 500, P.miasto, w=560, anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.3))
            continue
        rn = rosna if isinstance(rosna, (int, float)) else rosna[n]
        sy = 1.0 + 0.9 * ease(clamp(rn))
        st.put(J.rezydencja(v), x, 500, P.miasto, w=REZ_W, anchor=(0.5, 1.0), sy=sy, tint=tn, shadow=(4, 6, 8, 0.3))
        if okna_k > 0:
            okna_swiatla(st, t, rez_okna(n, rn), P.miasto + 0.001, k=okna_k, seed=3 * n, mig=1.0 if noc else 0.3, w=84,
                         alpha=0.6 if noc else 0.3)
    x, y, wd = DOM_B
    ox0, oy0, ox1, oy1 = dom_okno()
    if otwor:
        plama(st, ox0 - 4, oy0 - 4, ox1 + 4, oy1 + 4, P_DOM - 0.006, (70, 52, 40) if noc else (150, 124, 96))
        st.put(J.wnetrze_dom_wb(noc), (ox0 + ox1) / 2, oy1 + 4, P_DOM - 0.005, w=max((ox1 - ox0) * 1.3, (oy1 - oy0 + 10) * 300 / 240), anchor=(0.5, 1.0), shadow=None)
        if noc:  # w pokoju świeci się (reżyser 11.12.2026, b_dom: „trochę bardziej odznacz, że się świeci w tym pokoju”)
            st.put(J.glow(), (ox0 + ox1) / 2, oy0 + 20, P_DOM - 0.004, w=150, anchor=(0.5, 0.5), mode="add", alpha=0.8 * swiatlo_domu,
                   shadow=None, tint=(1.0, 0.8, 0.5))
        if foto > 0:  # zdjęcie zjeżdża za szybą z góry (nitka schowana za ścianą nad oknem)
            J.hang(st, J.foto_rodzina(), (ox0 + ox1) / 2, oy0 + 3, P_DOM - 0.002, foto, t, 731, w=(ox1 - ox0) * 0.84, drop=110, sway=0.3,
                   string=False, shadow=(2, 3, 3, 0.3))
        if tv > 0:  # niebieskie, migoczące światło telewizora od środka
            m = 0.65 + 0.35 * abs(noise(t, 733, 7.0))
            st.put(J.glow(), (ox0 + ox1) / 2, (oy0 + oy1) / 2, P_DOM - 0.001, w=170, anchor=(0.5, 0.5), mode="add", alpha=0.7 * tv * m,
                   shadow=None, tint=(0.45, 0.65, 1.0))
    st.put(J.dom_wb(noc, otwor), x, y, P_DOM, w=wd, anchor=(0.5, 1.0), tint=tn, shadow=(4, 6, 8, 0.3))
    if otwor:  # rama z krzyżem okna: łata tej samej ściany, w tym samym świetle co okna obok (reżyser 11.12.2026)
        st.put(J.okno_dom_wb(noc), x, y, P_DOM, w=wd, anchor=(0.5, 1.0), tint=tn, shadow=None, z=1)
        st.put(J.szyba_dom_wb(noc), x, y, P_DOM + 0.001, w=wd, anchor=(0.5, 1.0), shadow=None)
    elif tv > 0:
        m = 0.65 + 0.35 * abs(noise(t, 733, 7.0))
        st.put(J.glow(), (ox0 + ox1) / 2, (oy0 + oy1) / 2, P_DOM + 0.001, w=150, anchor=(0.5, 0.5), mode="add", alpha=0.6 * tv * m,
               shadow=None, tint=(0.45, 0.65, 1.0))
    dx0, dy0, dx1, dy1 = dom_drzwi()
    if drzwi_k > 0:
        plama(st, dx0, dy0, dx1, dy1, P_DOM + 0.0006, (96, 70, 50) if noc else (150, 118, 86))
        st.put(J.glow(), (dx0 + dx1) / 2, (dy0 + dy1) / 2, P_DOM + 0.0007, w=130, anchor=(0.5, 0.5), mode="add",
               alpha=0.35 * ease(drzwi_k) * swiatlo_domu, shadow=None, tint=(1.0, 0.8, 0.5))
    st.put(J.drzwi_dom_wb(), dx0, dy1, P_DOM + 0.012, h=dy1 - dy0, anchor=(0.0, 1.0), sx=max(0.05, 1 - 0.95 * ease(drzwi_k)),
           tint=tn if drzwi_k < 0.5 else (0.55, 0.5, 0.5), shadow=(2, 3, 4, 0.3))
    if noc and swiatlo_domu > 0:  # lampka przy drzwiach
        lx, ly = ark_pkt((760, 560), J.DOM_WB_DRZWI[2] + 24, J.DOM_WB_DRZWI[1] + 22, x, y, wd=wd)
        st.put(J.glow(), lx, ly, P_DOM + 0.002, w=90, anchor=(0.5, 0.5), mode="add", alpha=0.5 * swiatlo_domu, shadow=None,
               tint=(1.0, 0.85, 0.55))
    if palik > 0:  # tabliczka wychyla się zza trawnika (plan tuż za trawnikiem)
        Z0.rise(st, J.tabliczka_palik(), 470, 528, P.droga - 0.003, palik, t, 730, h=170, wob=0.4)
    st.put(J.trawnik(), CX, 720, P.droga, w=2200, anchor=(0.5, 1.0), shadow=None, tint=tn)
    siedzisko = None
    if lata50:  # młode drzewo w ogródku, na konarze huśtawka
        dx_, dy_, dh_ = OM_DRZEWO
        sw_, sh_, (zu, zv) = J.DRZEWO_MLODE
        k_ = dh_ / sh_
        st.put(J.drzewo_mlode(), dx_, dy_, P.droga + 0.004, h=dh_, anchor=(131 / sw_, 1.0), rot=0.5 * noise(t, 707, 0.3), shadow=(3, 4, 6, 0.25))
        zx, zy = dx_ + (zu - 131) * k_, dy_ - (sh_ - zv) * k_
        L = OM_HUSTAWKA_L
        a = math.radians(hustawka)
        st.put(J.hustawka(), zx, zy, P.droga + 0.005, h=L * J.HUSTAWKA[1] / (J.HUSTAWKA[1] - 10), anchor=(0.5, 0.0), rot=-hustawka,
               shadow=(2, 3, 4, 0.3))
        siedzisko = (zx + L * math.sin(a), zy + L * math.cos(a), hustawka)
    if zraszacz_k > 0:  # zraszacz kręci się na trawniku: krople lecą łukiem w kręcącym się kierunku
        zx, zy = 860, 530
        st.put(J.zraszacz(), zx, zy, P.droga + 0.003, h=26, anchor=(0.5, 1.0), shadow=None)
        for j in range(9):
            a = t * 2.6 + j * 0.7
            f = (t * 1.4 + j / 9) % 1.0
            d = 30 + 150 * f
            st.put(Z0.prop("kulka"), zx + d * math.cos(a), zy - 16 - 70 * math.sin(math.pi * f) + 10 * math.sin(a), P.droga + 0.004,
                   h=11, anchor=(0.5, 0.5), alpha=0.9 * zraszacz_k * (1 - f * 0.5), tint=(0.8, 0.92, 1.0), shadow=None)
    if latarnie:
        for n, lx in enumerate((300, 980)):
            st.put(J.latarnia_wb(), lx, 616, P.droga + 0.006, h=360, anchor=(0.5, 1.0), sx=1 if n else -1, tint=tn,
                   shadow=(3, 4, 6, 0.3))
            if noc:
                st.put(J.glow(), lx + (1 if n else -1) * 20, 262, P.droga + 0.007, w=190, anchor=(0.5, 0.5), mode="add", alpha=0.5,
                       shadow=None, tint=(1.0, 0.86, 0.6))
    rampa(st, bk(w, 0.6, 0.6))
    return siedzisko


# ---------- okienko drive-thru o poranku, 2008 (b_sniadanie) ----------

BUDKA = (760, 540, 400)  # budka drive-thru: x środka, dół, wysokość (arkusz 760 × 560, plan P_BUDKA)
P_BUDKA = P.auta - 0.05


def budka_pkt(u, v):
    x, y, h = BUDKA
    return ark_pkt((760, 560), u, v, x, y, hd=h)


def drive_sc(st, t, w):
    """Okienko drive-thru o poranku, 2008 (księga: „drive”, bez logo): niebo poranka, słońce nisko, drzewa i niski płot
    w głębi, budka z cegły z daszkiem w pasy i wyciętym okienkiem (za nim wnętrze: półka z kubkami, ekspres), tablica menu
    na słupku, asfalt parkingu. Kolejkę aut, sedan i kanapkę stawia ujęcie."""
    niebo_b(st, "ranek")
    slonce_b(st, t, 1.0, 470, 40, h=110)
    chmury_b(st, t)
    for n, (x, v, hh) in enumerate(((120, 1, 380), (430, 0, 360), (1180, 1, 400))):
        st.put(J.drzewo_wb(v), x, 520, P.miasto, h=hh, anchor=(0.5, 1.0), rot=0.5 * noise(t, 740 + n, 0.3), shadow=(3, 4, 6, 0.25))
    st.put(J.plot_wb(), 300, 540, P.miasto + 0.01, h=110, anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.25), tint=(0.9, 0.9, 0.86))
    st.put(J.chodnik_wb((150, 148, 146)), CX, 500, P.droga, w=2200, anchor=(0.5, 0.0), shadow=None)
    x, y, h = BUDKA
    o = ark_prost((760, 560), J.OKIENKO_OTWOR, x, y, hd=h)
    st.put(J.wnetrze_budki(), (o[0] + o[2]) / 2, o[3] + 6, P_BUDKA - 0.006, w=(o[2] - o[0]) * 1.2, anchor=(0.5, 1.0), shadow=None)
    st.put(J.okienko_drive(True), x, y, P_BUDKA, h=h, anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.3))
    st.put(J.menu_tablica(), 1150, 560, P_BUDKA + 0.004, h=330, anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.3))
    rampa(st, bk(w, 0.6, 0.6))


# ---------- ulica przed sklepem dziadka, upał 1936 (cola, cola_butelki) ----------

SKLEP_B = (600, 606, 760)  # sklep dziadka: x środka, dół, szerokość (arkusz 1000 × 600, plan P_SKLEP)
P_SKLEP = P.miasto + 0.004


def sklep_drzwi():
    x, y, wd = SKLEP_B
    return ark_prost((1000, 600), J.SKLEP_DRZWI, x, y, wd=wd)


def sklep_sc(st, t, w, drzwi_k=0.0):
    """Ulica przed sklepem spożywczym dziadka w upale 1936 (księga: „omaha36”): blade, rozgrzane niebo, wielkie słońce,
    kamienice z cegły i kamienia po bokach, sklep z szyldem BUFFETT & SON i markizą, chodnik i jezdnia; nad jezdnią drga
    upał. drzwi_k 0..1 — drzwi sklepu otwierają się (ciemne wnętrze, skrzydło na zawiasie po lewej). Skrzynkę, osę, słoik
    i lalki stawia ujęcie."""
    niebo_b(st, "upal")
    slonce_b(st, t, 1.0, 1060, 24, h=170)
    for n, (x, v) in enumerate(((-40, 0), (1230, 1))):
        st.put(J.kamienica_wb(v), x, 600, P.miasto - 0.004, w=540, anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.3))
    x, y, wd = SKLEP_B
    dx0, dy0, dx1, dy1 = sklep_drzwi()
    if drzwi_k > 0:
        plama(st, dx0, dy0, dx1, dy1, P_SKLEP + 0.0006, (64, 46, 34))
    st.put(J.sklep_dziadka(), x, y, P_SKLEP, w=wd, anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.3))
    if drzwi_k > 0:
        plama(st, dx0, dy0, dx1, dy1, P_SKLEP + 0.0007, (64, 46, 34))
        st.put(J.drzwi_szklane("", (122, 88, 60)), dx0, dy1, P_SKLEP + 0.012, w=dx1 - dx0, sy=(dy1 - dy0) / ((dx1 - dx0) * 520 / 240),
               anchor=(0.0, 1.0), sx=max(0.05, 1 - 0.95 * ease(drzwi_k)), shadow=(2, 3, 4, 0.3), tint=(0.7, 0.66, 0.62))
    st.put(J.chodnik_wb(), CX, 588, P.droga, w=2200, anchor=(0.5, 0.0), shadow=None)
    for j in range(4):  # upał drga nad jezdnią: przezroczyste smugi falują i unoszą się
        f = (t * 0.5 + j / 4) % 1.0
        yy = 660 - 60 * f
        pts = [(x_, yy + 3 * math.sin(x_ / 40 + t * 6 + j)) for x_ in range(-60, 1360, 40)]
        st.line(pts, P.droga + 0.01, width=7, color=(255, 246, 220), alpha=0.3 * math.sin(math.pi * f))
    rampa(st, bk(w, 0.6, 0.6))


# ---------- biuro maklerskie 1942 (akcje, akcje_spadek, akcje2, cierpliwosc) ----------

TABLICA42 = (780, 84, 640)  # tablica kredowa: x środka, góra, szerokość (arkusz 900 × 520, plan P.miasto + 0.01)


def tablica42_pkt(u, v):
    x, y, wd = TABLICA42
    return ark_pkt((900, 520), u, v, x, y, wd=wd, anchor=(0.5, 0.0))


def biuro42_sc(st, t, w):
    """Biuro maklerskie 1942 (księga: „omaha36”): kremowa ściana nad ciemną boazerią, wysokie okna, złoty napis
    STOCKS · BONDS, kredowa tablica kursów z polem wykresu, lampy na łańcuchach, deski podłogi. Drabinkę, ladę, ławę,
    kredę i lalki stawia ujęcie."""
    ciemnosc(st, (0.16, 0.13, 0.1))
    st.put(J.biuro42_sciana(), CX, 700, P.miasto, w=2200, anchor=(0.5, 1.0), shadow=None)
    x, y, wd = TABLICA42
    st.put(J.tablica_kredowa(), x, y, P.miasto + 0.01, w=wd, anchor=(0.5, 0.0), shadow=(4, 6, 8, 0.35))
    for n, lx in enumerate((300, 1100)):
        J.hang(st, J.lampa_wisz(), lx, -10, P.miasto + 0.03, 1.0, t, 760 + n, h=90, drop=300, sway=0.5)
        st.put(J.glow(), lx, 70, P.miasto + 0.031, w=300, anchor=(0.5, 0.5), mode="add", alpha=0.28, shadow=None, tint=(1.0, 0.85, 0.55))
    st.put(J.posadzka_wb("deski"), CX, 604, P.droga, w=2200, anchor=(0.5, 0.0), shadow=None)
    rampa(st, bk(w, 0.6, 0.6))


# ---------- Waszyngton o świcie, 1943 (gazety, gazeciarz) ----------

SZEREG = ((230, 0), (640, 1), (1050, 2))  # domy szeregowe: (x, wariant), szerokość 380, dół 580 (plan P.miasto)
SZEREG_W, SZEREG_Y = 380, 580
LATARNIE_43 = (420, 860)
PLOT_43 = (315, 600, 170)  # biały płot na chodniku przed prawym skrzydłem pierwszego domu: x, dół, szerokość (zza niego pies)


def ganek(n):
    """Próg ganku domu n w kadrze (tam ląduje gazeta)."""
    x, v = SZEREG[n]
    return ark_pkt((520, 560), *J.GANEK[v], x, SZEREG_Y, wd=SZEREG_W)


def waszyngton_sc(st, t, w, latarnie_k=(1.0, 1.0), slonce_k=0.0, kapitol_k=0.0, pociag_x=None, macha=0.0):
    """Ulica szeregowych domów w Waszyngtonie o świcie, 1943 (księga: „waszyngton”): niebo świtu, nad dachami tor na nitce,
    po którym przejeżdża pociąg (pociag_x — x środka; w oknie wagonu ojciec w kapeluszu, macha 0..1), kopuła Kapitolu
    zjeżdża na nitce nad dachy (kapitol_k), słońce wschodzi zza dachów (slonce_k), trzy domy szeregowe z gankami, gazowe
    latarnie gasną po kolei (latarnie_k), biały płot przed pierwszym domem (PLOT_43), z kratki ściekowej bucha para, chodnik
    i jezdnia."""
    niebo_b(st, "swit")
    if slonce_k > 0:
        st.put(J.glow(), 1000, 230 + (1 - ease(slonce_k)) * 200, P.slonce, w=560, anchor=(0.5, 0.5), mode="add",
               alpha=0.35 * ease(slonce_k), shadow=None, tint=(1.0, 0.8, 0.5), z=-1)
        Z0.rise(st, J.slonce_wb(), 1000, 270, P.slonce, slonce_k, t, 770, h=150, lift=260, wob=0.2)
    if kapitol_k > 0:
        J.hang(st, J.kapitol(), 820, 20, P.gory, kapitol_k, t, 771, h=210, drop=380, sway=0.6, strings=(0.3, 0.7), tint=(0.86, 0.84, 0.9))
    st.line([(-200, 168), (1480, 168)], P.gory + 0.004, width=2.0, color=(70, 56, 44), alpha=0.8)  # tor na nitce
    for xx in (-60, 640, 1340):
        st.line([(xx, -220), (xx, 168)], P.gory + 0.004, width=1.1, color=(70, 56, 44), alpha=0.6)
    if pociag_x is not None:
        st.put(J.pociag(True), pociag_x, 170, P.gory + 0.005, h=96, anchor=(0.5, 1.0), shadow=(3, 4, 5, 0.3))
        if macha > 0:  # ręka ojca macha z okna wagonu
            okx, oky = ark_pkt((1000, 220), (J.POCIAG_OKNO[0] + J.POCIAG_OKNO[2]) / 2, J.POCIAG_OKNO[1], pociag_x, 170, hd=96)
            st.put(J.raczka(), okx + 8, oky + 4, P.gory + 0.0055, h=26 * macha, anchor=(0.5, 1.0), rot=25 * math.sin(t * 12), shadow=None)
        for j in range(5):  # dym z komina parowozu
            f = (t * 1.2 + j / 5) % 1.0
            st.put(Z0.prop("kulka"), pociag_x - 200 + 30 * f - 60 * f, 112 - 70 * f, P.gory + 0.0045, h=16 + 30 * f, anchor=(0.5, 0.5),
                   alpha=0.5 * (1 - f), tint=(0.85, 0.85, 0.88), shadow=None)
    for x, v in SZEREG:
        st.put(J.szeregowiec(v), x, SZEREG_Y, P.miasto, w=SZEREG_W, anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.3), tint=(0.88, 0.86, 0.92))
    st.put(J.chodnik_wb(), CX, 566, P.droga, w=2200, anchor=(0.5, 0.0), shadow=None, tint=(0.9, 0.88, 0.92))
    st.put(J.plot_wb(), PLOT_43[0], PLOT_43[1], P.droga + 0.003, w=PLOT_43[2], anchor=(0.5, 1.0), shadow=(2, 3, 4, 0.3), tint=(0.92, 0.9, 0.96))
    st.put(J.kratka_sciekowa(), 700, 652, P.droga + 0.004, h=16, anchor=(0.5, 1.0), shadow=None)
    para(st, t, 700, 646, P.droga + 0.005, n=5, wys=150, szer=30, okres=2.2, alpha=0.45, seed=3, h=30)
    for n, lx in enumerate(LATARNIE_43):
        st.put(J.latarnia_wb(True), lx, 650, P.droga + 0.006, h=330, anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.3))
        kl = latarnie_k[n]
        if kl > 0:
            st.put(J.glow(), lx, 650 - 330 * 0.85, P.droga + 0.007, w=160, anchor=(0.5, 0.5), mode="add", alpha=0.6 * kl, shadow=None,
                   tint=(1.0, 0.85, 0.5))
    rampa(st, bk(w, 0.6, 0.6))


# ---------- kuchnia przy lampie, 1944 (podatki) ----------

KUCHENKA = (1130, 712, 190)  # kuchenka: x środka, dół, szerokość (arkusz 420 × 420, plan P.wzgorza); blat do pasa mamy
DRZWI_KUCH = (150, 612, 360)  # drzwi kuchni: x środka, dół, wysokość (z nich wtacza się rower)


def kuchenka_blat():
    x, y, wd = KUCHENKA
    return ark_pkt((420, 420), 210, 52, x, y, wd=wd)


def kuchnia_sc(st, t, w, drzwi_k=0.0):
    """Kuchnia przy lampie, 1944 (księga: „waszyngton”): kafle do połowy ściany, okno z falującą firanką i doniczką, zegar
    z tykającą wskazówką, lampa wisząca z ciepłym światłem, kuchenka z garnkiem, z którego bucha para, drzwi po lewej
    (drzwi_k — otwierają się, wtacza się nimi rower), deski podłogi. Stół, krzesło, formularz i lalki stawia ujęcie."""
    ciemnosc(st, (0.18, 0.14, 0.1))
    st.put(J.kuchnia_sciana(), CX, 700, P.miasto, w=2200, anchor=(0.5, 1.0), shadow=None)
    st.put(J.okno_kuchnia(), 960, 110, P.miasto + 0.01, h=260, anchor=(0.5, 0.0), shadow=(3, 4, 6, 0.3))
    st.put(J.firanka(0), 960, 112, P.miasto + 0.011, w=230, anchor=(0.5, 0.0), sy=1 + 0.06 * math.sin(t * 2.1),
           rot=1.8 * math.sin(t * 1.7), shadow=(2, 3, 4, 0.25))
    zx, zy, zh = 360, 210, 110
    st.put(J.zegar_tarcza(0), zx, zy, P.miasto + 0.01, h=zh, anchor=(0.5, 0.5), shadow=(3, 4, 6, 0.3))
    sek = math.floor(t)  # wskazówka sekundowa przeskakuje co sekundę (tyka)
    for dl, kat, gr in ((0.3, -60, 3.0), (0.4, 120, 2.4), (0.42, sek * 6 + 30, 1.2)):
        a = math.radians(kat - 90)
        st.line([(zx, zy), (zx + dl * zh * math.cos(a), zy + dl * zh * math.sin(a))], P.miasto + 0.011, width=gr, color=(40, 34, 30))
    dx, dy, dh = DRZWI_KUCH
    dw = dh * 240 / 520
    if drzwi_k > 0:
        plama(st, dx - dw / 2, dy - dh, dx + dw / 2, dy, P.miasto + 0.012, (60, 50, 46))
    st.put(J.drzwi_szklane("", (120, 92, 66)), dx - dw / 2, dy, P.miasto + 0.016, h=dh, anchor=(0.0, 1.0),
           sx=max(0.05, 1 - 0.95 * ease(drzwi_k)), shadow=(2, 3, 4, 0.3))
    x, y, wd = KUCHENKA
    st.put(J.kuchenka_wb(), x, y, P.wzgorza, w=wd, anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.3))
    bx, by = kuchenka_blat()
    st.put(J.garnek_wb(), bx - 40, by, P.wzgorza + 0.002, h=52, anchor=(0.5, 1.0), shadow=(2, 3, 4, 0.3))
    para(st, t, bx - 40, by - 60, P.wzgorza + 0.003, n=4, wys=90, szer=16, okres=1.8, alpha=0.4, seed=1)
    J.hang(st, J.lampa_wisz(), 600, -10, P.miasto + 0.03, 1.0, t, 780, h=100, drop=300, sway=0.6)
    st.put(J.glow(), 600, 80, P.miasto + 0.031, w=520, anchor=(0.5, 0.5), mode="add", alpha=0.32, shadow=None, tint=(1.0, 0.82, 0.5))
    st.put(J.posadzka_wb("deski"), CX, 604, P.droga, w=2200, anchor=(0.5, 0.0), shadow=None)
    rampa(st, bk(w, 0.6, 0.6))


# ---------- zakład fryzjerski, lata 40. (flipper) ----------

DRZWI_ZAKLAD = (130, 640, 400)  # drzwi zakładu: x środka, dół, wysokość (z nich chłopcy wtaczają flipper)
OKNO_ZAKLAD = (300, 0, 640, 380)  # okno zakładu (x0, y0, x1, y1): pod nim staje flipper; lustra 746..1714, półka y 320


def zaklad_sc(st, t, w, drzwi_k=0.0):
    """Zakład fryzjerski z lat 40. (księga: „waszyngton”): biało-czarne kafle, drzwi z szybą po lewej (drzwi_k — otwierają
    się, chłopcy wtaczają nimi flipper), zaraz za nimi okno (pod nim miejsce na flipper), słupek fryzjerski z kręcącymi się
    pasami, trzy lustra w ramach z półką toników, posadzka w szachownicę. Fotel, flipper, miskę piany i lalki stawia ujęcie."""
    ciemnosc(st, (0.16, 0.14, 0.12))
    st.put(J.zaklad_sciana(), CX, 700, P.miasto, w=2200, anchor=(0.5, 1.0), shadow=None)
    dx, dy, dh = DRZWI_ZAKLAD
    dw = dh * 240 / 520
    plama(st, dx - dw / 2, dy - dh, dx + dw / 2, dy, P.miasto + 0.012, (214, 222, 214) if drzwi_k > 0 else (120, 100, 80),
          alpha=1.0 if drzwi_k > 0 else 0.0)
    st.put(J.drzwi_szklane("", (110, 80, 58)), dx - dw / 2, dy, P.miasto + 0.016, h=dh, anchor=(0.0, 1.0),
           sx=max(0.05, 1 - 0.95 * ease(drzwi_k)), shadow=(2, 3, 4, 0.3))
    st.put(J.slup_fryzjerski(int(t * 8) % 8), 700, 600, P.miasto + 0.014, h=300, anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.3))
    st.put(J.posadzka_wb("kafle"), CX, 604, P.droga, w=2200, anchor=(0.5, 0.0), shadow=None)
    rampa(st, bk(w, 0.6, 0.6))


# ---------- pokój rozmów i korytarz w Chicago, 1950 (harvard, odrzucony) ----------

B50_X0 = -60  # lewa krawędź arkusza pokoju i korytarza (2600 × 820): pokój −60..1280, filar z drzwiami 1280..1400, korytarz dalej
B50_DRZWI = (1340, 650, 380)  # drzwi na korytarz: x środka, dół, wysokość (skrzydło na zawiasie od strony korytarza)
B50_ZEGAR = (1010, 160, 110)


def biuro50_sc(st, t, w, drzwi_k=0.0, wentylator=1.0, wskazowka=0.0):
    """Pokój rozmów w Chicago 1950 i korytarz za nim w jednym świecie (księga: „uczelnie”): bladozielona ściana z żaluzjami
    i panoramą miasta, filar ściany działowej z drzwiami na korytarz (drzwi_k — skrzydło się otwiera), zegar biurowy
    (wskazowka — minuty od 12:00: przeskakuje), wentylator sufitowy kręci łopatami (wentylator), korytarz w beżu z tablicą
    ogłoszeń, deski podłogi. Biurko, krzesła, teczki i lalki stawia ujęcie."""
    ciemnosc(st, (0.16, 0.15, 0.13))
    st.put(J.biuro50_sciana(), B50_X0, 700, P.miasto, w=2600, anchor=(0.0, 1.0), shadow=None)
    dx, dy, dh = B50_DRZWI
    st.put(J.filar_wb((150, 132, 108)), dx, 700, P.miasto + 0.008, h=820, anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.3))
    dw = dh * 180 / 500
    plama(st, dx - dw / 2, dy - dh, dx + dw / 2, dy, P.miasto + 0.009, (214, 200, 170))
    st.put(J.skrzydlo_drzwi(False), dx + dw / 2, dy, P.miasto + 0.016, h=dh, anchor=(1.0, 1.0), sx=max(0.05, 1 - 0.95 * ease(drzwi_k)),
           shadow=(2, 3, 4, 0.3))
    zx, zy, zh = B50_ZEGAR
    st.put(J.zegar_tarcza(1), zx, zy, P.miasto + 0.01, h=zh, anchor=(0.5, 0.5), shadow=(3, 4, 6, 0.3))
    for dl, kat, gr in ((0.28, 120 + wskazowka * 0.5, 3.2), (0.4, wskazowka * 6, 2.2)):
        a = math.radians(kat - 90)
        st.line([(zx, zy), (zx + dl * zh * math.cos(a), zy + dl * zh * math.sin(a))], P.miasto + 0.011, width=gr, color=(30, 28, 26))
    st.line([(560, -220), (560, 40)], P.miasto + 0.03, width=3, color=(60, 56, 50), alpha=0.95)  # pręt wentylatora
    sx = math.cos(t * 9.0 * wentylator) if wentylator > 0 else 1.0
    st.put(J.smiglo(), 560, 44, P.miasto + 0.031, w=360, anchor=(0.5, 0.5), sx=sx if abs(sx) > 0.05 else 0.05, shadow=(3, 6, 8, 0.3))
    for x0 in (CX, CX + 2000):
        st.put(J.posadzka_wb("deski"), x0, 604, P.droga, w=2200, anchor=(0.5, 0.0), shadow=None)
    rampa_b(st, (CX, CX + 2000))


# ---------- korytarz i sala wykładowa Columbii, 1950 (columbia, przyjety; akt II: graham) ----------

COL_DRZWI = (1400, 660, 340)  # drzwi wahadłowe sali: x osi, dół, wysokość (dwa skrzydła po 122 px, zawiasy na zewnątrz)
COL_DW = 340 * 180 / 500


def columbia_sc(st, t, w, drzwi_k=0.0, kreda_k=1.0, za="sala"):
    """Korytarz Columbii (cegła nad boazerią, tablica ogłoszeń) i sala wykładowa za nim (zielona tablica, wysokie okna)
    w jednym świecie (księga: „uczelnie”): między nimi filar z drzwiami wahadłowymi o dwóch skrzydłach z okrągłymi
    okienkami — przez okienka widać kawałek sali, w której kreda stuka o tablicę (kreda_k). drzwi_k 0..1 — skrzydła się
    otwierają (wahają). za — co widać przez drzwi: "sala" (kamera w korytarzu) albo "korytarz" (kamera w sali).
    Ławki, Grahama i lalki stawia ujęcie."""
    ciemnosc(st, (0.16, 0.13, 0.11))
    dx, dy, dh = COL_DRZWI
    st.put(J.korytarz_col(), dx - 60, 700, P.miasto, w=2200, anchor=(1.0, 1.0), shadow=None)
    st.put(J.sala_col(), dx + 60, 700, P.miasto, w=2200, anchor=(0.0, 1.0), shadow=None)
    if za == "sala":
        st.put(J.za_drzwiami_col(), dx, dy, P.miasto + 0.004, w=2 * COL_DW + 20, anchor=(0.5, 1.0), shadow=None)
    else:
        plama(st, dx - COL_DW - 10, dy - dh - 10, dx + COL_DW + 10, dy, P.miasto + 0.004, (150, 96, 74))
    if kreda_k > 0 and za == "sala":  # kreda stuka o tablicę: kropki przybywają co 0,4 s, przy uderzeniu błysk pyłu
        bx, by = dx - 60, dy - dh + 110
        n_ = int(t / 0.4)
        for j in range(min(n_, 12)):
            st.put(Z0.prop("kulka"), bx + 10 * j, by + 4 * math.sin(j), P.miasto + 0.005, h=5, anchor=(0.5, 0.5), tint=(0.95, 0.95, 0.9),
                   shadow=None, alpha=kreda_k)
        f = (t / 0.4) % 1.0
        st.put(J.glow(), bx + 10 * min(n_, 12), by, P.miasto + 0.005, w=30, anchor=(0.5, 0.5), mode="add", alpha=0.6 * (1 - f) * kreda_k,
               shadow=None)
    st.put(J.filar_wb((126, 92, 64), w=60), dx - COL_DW - 30, 700, P.miasto + 0.008, h=820, anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.3))
    st.put(J.filar_wb((126, 92, 64), w=60), dx + COL_DW + 30, 700, P.miasto + 0.008, h=820, anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.3))
    st.put(J.filar_wb((126, 92, 64), w=2 * COL_DW + 120, h=480), dx, dy - dh, P.miasto + 0.008, w=2 * COL_DW + 120, anchor=(0.5, 1.0),
           shadow=(3, 4, 6, 0.3))
    s_ = max(0.05, 1 - 0.9 * ease(drzwi_k))
    st.put(J.skrzydlo_drzwi(True), dx - COL_DW, dy, P.miasto + 0.016, h=dh, anchor=(0.0, 1.0), sx=s_, shadow=(2, 3, 4, 0.3))
    st.put(J.skrzydlo_drzwi(True), dx + COL_DW, dy, P.miasto + 0.016, h=dh, anchor=(1.0, 1.0), sx=s_, shadow=(2, 3, 4, 0.3))
    for x0 in (CX, CX + 2000):
        st.put(J.posadzka_wb("deski"), x0, 604, P.droga, w=2200, anchor=(0.5, 0.0), shadow=None)
    rampa_b(st, (CX, CX + 2000))


# ---------- siedziba GEICO w Waszyngtonie, zimowa sobota 1951 (akt II: geico_drzwi, zamkniete, wozny; akt IV: geico96) ----------
# Fasada stoi tuż za lalkami (P_GEICO), żeby drzwi były w skali lalek: student sięga klamki, woźny staje w otworze. Otwór
# drzwi jest w arkuszu wycięty, a za fasadą stoją skrzydło (P_GEICO_SKRZ), lalki we wnętrzu (P_GEICO_IN) i ciemny hol — kto
# wchodzi do środka, znika za ścianą, a zamknięte skrzydło go zasłania (jak drzwi domu w „b_pytanie”).

P_GEICO = P.lalki - 0.03
P_GEICO_SKRZ = P_GEICO - 0.003
P_GEICO_IN = P_GEICO - 0.006
GEICO_SF = 360 / 394  # skala arkusza fasady (1100 × 1300): otwór drzwi 394 px arkusza = 360 px kadru (student h 290)
GEICO_X = 760  # oś drzwi w kadrze
GEICO_Y = STOPY + 26 * GEICO_SF  # dół arkusza (próg 26 px arkusza): drzwi zaczynają się na linii stóp
GEICO_X0 = GEICO_X - 370 * GEICO_SF  # lewa krawędź fasady (≈ 422); z lewej widać pustą ulicę w głąb
GEICO_KAMIENICE = ((70, 0), (330, 1))  # kamienice w głębi ulicy: (x, wariant), szerokość 300, dół 566 (plan P.miasto)
GEICO_TOR_Y = 300  # tor na nitce nad dachami kamienic (plan P.gory): po nim jedzie pociąg
GEICO_LATARNIA = 520  # zgaszona latarnia przed lewą częścią fasady


def geico_pkt(u, v):
    """Punkt (u, v) arkusza fasady GEICO w kadrze (plan P_GEICO)."""
    return GEICO_X0 + u * GEICO_SF, GEICO_Y - (1300 - v) * GEICO_SF


def geico_otwor():
    """Otwór drzwi GEICO w kadrze (x0, y0, x1, y1), plan P_GEICO."""
    x0, y0 = geico_pkt(*J.GEICO_DRZWI[:2])
    x1, y1 = geico_pkt(*J.GEICO_DRZWI[2:])
    return x0, y0, x1, y1


def geico_skrzydlo(drzwi_k):
    """Szerokość skrzydła (ułamek arkusza) przy otwarciu drzwi_k 0..1: skrzydło zwęża się ku zawiasowi po lewej."""
    return max(0.05, 1 - 0.95 * ease(clamp(drzwi_k)))


def geico_klamka(drzwi_k=0.0):
    """Klamka skrzydła w kadrze (plan P_GEICO_SKRZ)."""
    x0, y0, x1, y1 = geico_otwor()
    s = (y1 - y0) / 394
    return x0 + J.GEICO_KLAMKA[0] * s * geico_skrzydlo(drzwi_k), y0 + J.GEICO_KLAMKA[1] * s


def geico_szyld():
    """Środek szyldu nad portalem w kadrze (plan P_GEICO)."""
    return geico_pkt(*J.GEICO_SZYLD)


def pociag_geico(st, t, x, h=80):
    """Malutki pociąg na torze nad dachami (bez ojca w oknie) z pióropuszem pary z komina parowozu."""
    st.put(J.pociag(False), x, GEICO_TOR_Y + 2, P.gory + 0.005, h=h, anchor=(0.5, 1.0), shadow=(3, 4, 5, 0.3))
    wd = h * 1000 / 220
    kx, ky = x + (60 / 1000 - 0.5) * wd, GEICO_TOR_Y + 2 - (220 - 20) / 220 * h
    for j in range(8):  # pióropusz pary bucha z komina i zostaje z tyłu (pociąg jedzie w prawo); szarawy, żeby odciął się od nieba
        f = (t * 1.3 + j / 8) % 1.0
        st.put(Z0.prop("kulka"), kx - 110 * f, ky - 8 - 70 * f - 10 * math.sin(f * 6 + j), P.gory + 0.0045, h=18 + 46 * f, anchor=(0.5, 0.5),
               alpha=0.9 * (1 - f) ** 0.7, tint=(0.8, 0.81, 0.84), shadow=(2, 3, 4, 0.2))


def snieg_geico(st, t, wiatr=1.0, n=44, seed=51, x0=-520.0, x1=1560.0, p=None):
    """Śnieg z bibuły nad całą ulicą GEICO (od dachów w głębi po drzwi): szerszy pas niż `snieg`, bo kamera jeździ od
    lewego krańca ulicy (x ok. −250) po fasadę; płatki niesie wiatr w prawo."""
    p = P.rekwizyty - 0.01 if p is None else p
    r = random.Random(seed)
    for i in range(n):
        v, xa, f0, sz = r.uniform(0.14, 0.24), r.uniform(x0, x1), r.random(), r.uniform(7, 11)
        f = (t * v + f0) % 1.0
        x = x0 + (xa - x0 + wiatr * f * 160 + 18 * math.sin(t * 1.3 + i)) % (x1 - x0)
        st.put(Z0.prop("kulka"), x, -40 + f * 800, p, h=sz, anchor=(0.5, 0.5), tint=(1.0, 1.0, 1.0), shadow=None)


def geico_sc(st, t, w, drzwi_k=0.0, pociag_x=None, szyld_dy=0.0, szyld_rot=0.0, pora="zima", wiatr=1.0):
    """Siedziba ubezpieczalni w Waszyngtonie, zimowa sobota 1951 (księga: „geico”): zimowe niebo; w głębi z lewej pusta
    ulica — chodnik pod śniegiem, dwie kamienice ze śniegiem na dachach, kopuła Kapitolu na nitce i tor na nitce nad dachami,
    po którym przejeżdża malutki pociąg z pióropuszem pary (pociag_x — x środka); z prawej, tuż za lalkami, kamienna fasada
    z portalem: szyld „GEICO” nad drzwiami (szyld_dy, szyld_rot — podskakuje, kiedy ktoś wali w drzwi), skrzydło w wyciętym
    otworze (drzwi_k 0..1 — otwiera się do środka, za nim ciemny hol), zgaszona latarnia, zaspy pod ścianą, śnieg sypie
    z wiatrem (wiatr). pora "lato" — te same drzwi latem (akt IV, „geico96”): bez śniegu, słońce."""
    zima = pora == "zima"
    niebo_b(st, "zima" if zima else "dzien")
    if not zima:
        slonce_b(st, t, 1.0, x=300, y=30, h=120)
    tn = (0.86, 0.89, 0.98) if zima else (1.0, 1.0, 1.0)
    J.hang(st, J.kapitol(), 210, 70, P.gory, 1.0, t, 1131, h=130, drop=380, sway=0.6, strings=(0.3, 0.7), tint=tn)
    st.line([(-300, GEICO_TOR_Y), (1480, GEICO_TOR_Y)], P.gory + 0.004, width=2.0, color=(70, 56, 44), alpha=0.8)  # tor na nitce
    for xx in (-160, 420):
        st.line([(xx, -220), (xx, GEICO_TOR_Y)], P.gory + 0.004, width=1.1, color=(70, 56, 44), alpha=0.6)
    if pociag_x is not None:
        pociag_geico(st, t, pociag_x)
    for x, v in GEICO_KAMIENICE:
        st.put(J.kamienica_wb(v), x, 566, P.miasto, w=300, anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.3), tint=tn)
        if zima:  # śnieg na dachu (gzyms kamienicy 40..70 arkusza)
            st.put(J.zaspa_wb(1 + v), x, 566 - 300 * 520 / 640 + 6, P.miasto + 0.001, w=312, sy=0.5, anchor=(0.5, 1.0), shadow=None)
    st.put(J.chodnik_wb((222, 226, 232) if zima else (176, 168, 152)), CX, 566, P.droga, w=2200, anchor=(0.5, 0.0), shadow=None, tint=tn)
    x0, y0, x1, y1 = geico_otwor()
    # hol za drzwiami (szerszy niż otwór: przy każdej kamerze wypełnia otwór) i lampa pod sufitem holu
    plama(st, x0 - 140, y0 - 40, x1 + 140, y1 + 30, P_GEICO - 0.012, (64, 54, 48))
    st.put(J.glow(), (x0 + x1) / 2 + 30, y0 + 40, P_GEICO - 0.011, w=260, anchor=(0.5, 0.5), mode="add", alpha=0.3, shadow=None,
           tint=(1.0, 0.82, 0.5))
    st.put(J.drzwi_geico(), x0, y1, P_GEICO_SKRZ, h=y1 - y0, anchor=(0.0, 1.0), sx=geico_skrzydlo(drzwi_k), shadow=(2, 3, 4, 0.3),
           tint=tn if drzwi_k < 0.5 else (0.6, 0.56, 0.56))
    st.put(J.geico_fasada(), GEICO_X0, GEICO_Y, P_GEICO, w=1100 * GEICO_SF, anchor=(0.0, 1.0), shadow=(4, 6, 8, 0.35), tint=tn)
    sx_, sy_ = geico_szyld()
    st.put(J.szyld_geico(), sx_, sy_ - szyld_dy, P_GEICO + 0.002, w=300, anchor=(0.5, 0.5), rot=szyld_rot, shadow=(3, 5, 6, 0.4))
    st.put(J.latarnia_wb(True), GEICO_LATARNIA, 700, P_GEICO + 0.01, h=330, anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.3), tint=tn)
    if zima:
        for x, v in ((GEICO_X0 + 110, 0), (x1 + 190, 2), (x1 + 520, 3)):  # zaspy pod ścianą (przy drzwiach odgarnięte)
            st.put(J.zaspa_wb(v), x, 704, P_GEICO + 0.004, w=230, sy=2.2, anchor=(0.5, 1.0), shadow=(2, 3, 4, 0.25))
        snieg_geico(st, t, wiatr)
    rampa_b(st, (CX, CX + 2000))


# ---------- biuro na szóstym piętrze GEICO, zimowa sobota 1951 (szoste_pietro) ----------

P_B6 = P.lalki - 0.03  # ściana biura tuż za lalkami (jak fasada GEICO): mała paralaksa przy cięciach
P_B6_SKRZ = P_B6 - 0.003  # skrzydło drzwi w otworze ściany
P_B6_DRZWI = P_B6 - 0.006  # lalki w drzwiach: za ścianą, przed korytarzem
P_B6_KOR = P_B6 - 0.012  # jasny korytarz za drzwiami
P_B6_SNIEG = P.miasto + 0.06  # śnieg za oknem: przed dachami, za ścianą
B6_ZEGAR = (470, 150, 300)  # zegar z wahadłem: x osi, góra, wysokość (plan ściany) — między drzwiami a oknem, poza planem rozmowy
B6_KAMIENICE = ((610, 0), (890, 1), (1170, 0))  # dachy pod oknem: (x, wariant), szerokość 300, dół 700 (plan P.miasto)


def b6_zegar_pkt(u, v):
    """Punkt (u, v) arkusza zegara z wahadłem w kadrze (plan ściany)."""
    zx, zy, zh = B6_ZEGAR
    s = zh / J.ZEGAR6[1]
    return zx + (u - J.ZEGAR6[0] / 2) * s, zy + v * s


def biuro6_sc(st, t, w, drzwi_k=0.0, zmrok=0.0, minuty=760.0, wahadlo=0.0, wiatr=0.6):
    """Biuro na szóstym piętrze siedziby GEICO, zimowa sobota 1951 (księga: „geico”; paleta: orzech, krem w pasy, bordo,
    mosiądz): za oknem zimowe niebo (zmrok 0..1 — zapada zmierzch, wszystko za oknem sinieje), kopuła Kapitolu na nitce nad
    dachami kamienic pod śniegiem, prószy śnieg; ściana w kremowe pasy nad boazerią z orzecha, bordowe zasłony przy oknie;
    zegar z wahadłem (minuty — godzina na tarczy w minutach od północy, wahadlo — kąt wahadła); z lewej drzwi na jasny
    korytarz (drzwi_k — skrzydło się otwiera), nad nimi nadświetle „GEICO · 6”. Biurko, lampkę, papiery i lalki stawia
    ujęcie."""
    niebo_b(st, "zima")
    if zmrok > 0:
        st.put(J.niebo_wb("zmrok"), CX, CY, P.niebo + 0.001, w=1760, anchor=(0.5, 0.5), shadow=None, alpha=clamp(zmrok))
    tn = tuple(lerp(a, b, clamp(zmrok)) for a, b in zip((0.86, 0.89, 0.98), (0.46, 0.48, 0.62)))
    J.hang(st, J.kapitol(), 880, 330, P.gory, 1.0, t, 1161, h=150, drop=380, sway=0.4, strings=(0.3, 0.7), tint=tn)
    for x, v in B6_KAMIENICE:
        st.put(J.kamienica_wb(v), x, 700, P.miasto, w=300, anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.3), tint=tn)
        st.put(J.zaspa_wb(1 + v), x, 700 - 300 * 520 / 640 + 6, P.miasto + 0.001, w=312, sy=0.5, anchor=(0.5, 1.0), shadow=None,
               tint=tn)
    snieg_geico(st, t, wiatr, n=34, seed=61, x0=480.0, x1=1320.0, p=P_B6_SNIEG)
    d0, e0, d1, e1 = J.B6_DRZWI
    plama(st, d0 - 160, e0 - 60, d1 + 160, e1 + 30, P_B6_KOR, (226, 214, 186))
    plama(st, d0 - 160, 596, d1 + 160, e1 + 30, P_B6_KOR + 0.0005, (150, 116, 84))  # boazeria korytarza
    st.put(J.glow(), (d0 + d1) / 2 + 20, e0 + 20, P_B6_KOR + 0.001, w=320, anchor=(0.5, 0.5), mode="add", alpha=0.28, shadow=None,
           tint=(1.0, 0.86, 0.6))
    st.put(J.drzwi_geico(), d0, e1, P_B6_SKRZ, h=e1 - e0, anchor=(0.0, 1.0), sx=geico_skrzydlo(drzwi_k), shadow=(2, 3, 4, 0.3),
           tint=(1.0, 1.0, 1.0) if drzwi_k < 0.5 else (0.7, 0.66, 0.64))
    st.put(J.biuro6_sciana(), J.B6_X0, J.B6_Y0, P_B6, w=2000, anchor=(0.0, 0.0), shadow=(4, 6, 8, 0.35))
    x0, y0, x1, y1 = J.B6_OKNO
    for xx, sx in ((x0 - 42, 1), (x1 + 42, -1)):
        st.put(J.zaslona6(), xx, y0 - 40, P_B6 + 0.004, h=y1 - y0 + 66, anchor=(0.5, 0.0), sx=sx, shadow=(3, 5, 7, 0.35))
    # zegar: ciemne wnętrze skrzynki i wahadło za wyciętym okienkiem, skrzynka, wskazówki
    zx, zy, zh = B6_ZEGAR
    s = zh / J.ZEGAR6[1]
    o0, p0, o1, p1 = J.ZEGAR6_OKNO
    a0, b0 = b6_zegar_pkt(o0, p0)
    a1, b1 = b6_zegar_pkt(o1, p1)
    plama(st, a0 - 2, b0 - 2, a1 + 2, b1 + 2, P_B6 + 0.002, (46, 32, 24))
    ox, oy = b6_zegar_pkt(*J.ZEGAR6_OS)
    st.put(J.wahadlo6(), ox, oy, P_B6 + 0.003, h=190 * s, anchor=(0.5, 0.0), rot=wahadlo, shadow=(2, 3, 3, 0.3))
    st.put(J.zegar6(), zx, zy, P_B6 + 0.004, h=zh, anchor=(0.5, 0.0), shadow=(3, 5, 7, 0.35))
    tx, ty = b6_zegar_pkt(*J.ZEGAR6_TARCZA[:2])
    tr = J.ZEGAR6_TARCZA[2] * s
    for dl, kat, gr in ((0.5, (minuty / 60.0 % 12) * 30, 3.4), (0.8, minuty % 60 * 6, 2.4)):
        a = math.radians(kat - 90)
        st.line([(tx, ty), (tx + dl * tr * math.cos(a), ty + dl * tr * math.sin(a))], P_B6 + 0.005, width=gr, color=(30, 28, 26))
    rampa_b(st)


# ---------------------------------------------------------------- akt II: gabinet Grahama na Wall Street, 1951
P_GR = P.lalki - 0.03  # ściana gabinetu tuż za lalkami (jak w biurze GEICO)
P_GR_SKRZ = P_GR - 0.003  # skrzydło drzwi w otworze ściany
P_GR_DRZWI = P_GR - 0.006  # lalki w drzwiach: za ścianą, przed sekretariatem
P_GR_KOR = P_GR - 0.012  # jasny sekretariat za drzwiami
P_GR_ULICA = P.miasto + 0.04  # auta za oknem: przed fasadą, za ścianą
GR_REGAL = (466, 400)  # regał przy ścianie: x środka, wysokość (dół na 700)
# ruch uliczny za oknem: (wariant auta, 3 = autobus; start w pętli; px/s; kierunek; dół kół; szerokość)
GR_RUCH = ((0, 1290.0, 290, 1, 600, 300), (1, 1850.0, 230, -1, 614, 300), (3, 930.0, 150, 1, 600, 360), (2, 1100.0, 270, -1, 614, 300))
GR_PETLA = (-640.0, 2600.0)  # pętla aut: od lewej krawędzi, długość (daleko poza oknem przy każdej kamerze)


def gabinet_gr_sc(st, t, w, drzwi_k=0.0, t_ruch=None):
    """Gabinet Benjamina Grahama na Wall Street, czerwiec 1951 (księga: „wall_street”; paleta: łupkowy błękit, mahoń,
    zielona skóra, kość słoniowa): za łukowym oknem fasada z piaskowca w kolumnach i ulica, po której od 1. klatki jadą
    w obie strony żółta taksówka, czarny sedan, zielony sedan z kremowym dachem i autobus (t_ruch — czas ruchu: w ciągu
    następne ujęcie podaje czas od początku sceny, żeby auta jechały dalej, a nie od nowa); z lewej drzwi na jasny
    sekretariat (drzwi_k — skrzydło się otwiera), mahoniowy regał z popiersiem filozofa, nad fotelem oprawiony akt akcji.
    Biurko, fotel, plakietkę, papiery i lalki stawia ujęcie."""
    niebo_b(st, "dzien")
    st.put(J.fasada_ws(), 780, 700, P.miasto, w=1700, anchor=(0.5, 1.0), shadow=None)
    tr = t if t_ruch is None else t_ruch
    x0, petla = GR_PETLA
    for i, (v, start, v_px, kier, y, sz) in enumerate(GR_RUCH):
        s = (start + v_px * tr) % petla
        x = x0 + s if kier > 0 else x0 + petla - s
        spr = J.autobus51() if v == 3 else J.auto51(v)
        st.put(spr, x, y + 1.5 * math.sin(tr * 9 + i), P_GR_ULICA + (0.004 if kier < 0 else 0.0) + 0.0005 * i, w=sz, anchor=(0.5, 1.0),
               sx=kier, shadow=(3, 4, 6, 0.3))
    d0, e0, d1, e1 = J.GR_DRZWI
    plama(st, d0 - 160, e0 - 60, d1 + 160, e1 + 30, P_GR_KOR, (230, 224, 206))
    plama(st, d0 - 160, 610, d1 + 160, e1 + 30, P_GR_KOR + 0.0005, (124, 118, 112))  # posadzka sekretariatu
    st.put(J.glow(), (d0 + d1) / 2 + 20, e0 + 30, P_GR_KOR + 0.001, w=320, anchor=(0.5, 0.5), mode="add", alpha=0.26, shadow=None,
           tint=(1.0, 0.92, 0.74))
    st.put(J.drzwi_gr(), d0, e1, P_GR_SKRZ, h=e1 - e0, anchor=(0.0, 1.0), sx=geico_skrzydlo(drzwi_k), shadow=(2, 3, 4, 0.3),
           tint=(1.0, 1.0, 1.0) if drzwi_k < 0.5 else (0.72, 0.68, 0.66))
    st.put(J.gabinet_gr_sciana(), J.GR_X0, J.GR_Y0, P_GR, w=2000, anchor=(0.0, 0.0), shadow=(4, 6, 8, 0.35))
    rx, rh = GR_REGAL
    st.put(J.regal_gr(), rx, 700, P_GR + 0.004, h=rh, anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.35))
    st.put(J.popiersie_gr(), rx + 40, 700 - rh + 4, P_GR + 0.005, h=104, anchor=(0.5, 1.0), shadow=(3, 5, 6, 0.35))
    rampa_b(st)


# ---------- akt II: sala kursu przemawiania, Omaha 1952 (carnegie) ----------

P_KU = P.lalki - 0.03  # ściana sali tuż za lalkami
KU_REFLEKTOR = (300, 312)  # oś głowicy reflektora na statywie (między oknami, pod zegarem)
KU_CEL = (946, 404)  # dokąd świeci reflektor: twarz mówcy przy mównicy


def reflektor_k(t):
    """Jasność reflektora, który drga od 1. klatki: szybkie migotanie i krótkie przygaśnięcia."""
    return 0.82 + 0.1 * math.sin(t * 37) * math.sin(t * 13.3) - 0.22 * max(0.0, math.sin(t * 5.1) - 0.86) / 0.14


def kurs_sc(st, t, w):
    """Sala kursu przemawiania, Omaha 1952 (księga: „omaha52”; paleta: mięta lat 50., ciemny turkus, jasny dąb, musztarda):
    miętowa ściana z boazerią z jasnego dębu, dwa okna wieczorem z żaluzjami, zegar (wpół do ósmej); z prawej ciemnoturkusowa
    kurtyna z lambrekinem i musztardową frędzlą, nad nią transparent „PUBLIC SPEAKING · EVENING COURSE”; między oknami
    reflektor na statywie świeci na mównicę — od 1. klatki drga: głowica się trzęsie, snop migocze. Podest, mównicę,
    krzesła i lalki stawia ujęcie."""
    st.put(J.kurs_sciana(), J.KU_X0, J.KU_Y0, P_KU, w=2000, anchor=(0.0, 0.0), shadow=None)
    k0, l0, k1, l1 = J.KU_KOTARA
    st.put(J.kotara_kurs(), k0, l0, P_KU + 0.002, w=k1 - k0, anchor=(0.0, 0.0), shadow=(4, 6, 8, 0.35))
    tx, ty = 980, 104
    for dx in (-232, 232):  # sznurki transparentu do sufitu
        st.line([(tx + dx, -40), (tx + dx, ty + 4)], P_KU + 0.004, width=1.6, color=(70, 60, 50))
    st.put(J.transparent_kurs(), tx, ty, P_KU + 0.005, w=520, anchor=(0.5, 0.0), rot=0.4 * math.sin(t * 1.3), shadow=(3, 5, 6, 0.3))
    rx, ry = KU_REFLEKTOR
    st.put(J.reflektor_statyw(), rx, 700, P_KU + 0.006, h=440, anchor=(0.5, 1.0), shadow=(3, 5, 6, 0.3))
    k = reflektor_k(t)
    kat = math.degrees(math.atan2(KU_CEL[1] - ry, KU_CEL[0] - rx))
    drga = 1.1 * math.sin(t * 31) + 0.6 * math.sin(t * 47)
    st.put(J.reflektor_glowa(), rx, ry, P_KU + 0.007, w=150, anchor=(80 / 170, 50 / 100), rot=kat + drga, shadow=(3, 5, 6, 0.3))
    a = math.radians(kat + drga)
    lx, ly = rx + math.cos(a) * 70, ry + math.sin(a) * 70  # soczewka
    dl = math.hypot(KU_CEL[0] - lx, KU_CEL[1] - ly) * 1.25
    st.put(J.snop_kurs(), lx, ly, P.lalki + 0.03, w=dl, anchor=(0.0, 0.5), rot=kat + drga, mode="add", alpha=0.27 * k, shadow=None)
    st.put(J.glow(), KU_CEL[0], KU_CEL[1], P.lalki + 0.03, w=300, anchor=(0.5, 0.5), mode="add", alpha=0.2 * k, shadow=None,
           tint=(1.0, 0.92, 0.74))
    rampa_b(st)


# ---------- akt II: małe biuro w Omaha, 1952–1964 (dyplom) ----------

P_B64 = P.lalki - 0.03  # ściana biura tuż za lalkami
B64_WENT = (1010, 0.0)  # wentylator na biurku: x podstawy (y = blat)


def wentylator(st, t, x, y, p, h=110, t0=0.0):
    """Oscylujący wentylator na blacie: głowica obraca się w lewo i w prawo (klatka zwęża się w profilu), łopatki się
    kręcą. (x, y) — środek stopy na blacie."""
    k = h / 110
    st.put(J.wentylator_noga(), x, y, p, h=80 * k, anchor=(0.5, 1.0), shadow=(2, 3, 4, 0.3))
    kat = 62 * math.sin((t - t0) * 1.9)  # obrót głowicy
    sx = max(0.28, math.cos(math.radians(kat)))
    gx, gy = x + 8 * k * math.sin(math.radians(kat)), y - 74 * k - 30 * k
    st.put(J.wentylator_lopatki(), gx, gy, p + 0.0002, w=82 * k, sx=sx, anchor=(0.5, 0.5), rot=0, shadow=None, alpha=0.85)
    st.put(J.wentylator_lopatki(), gx, gy, p + 0.0003, w=82 * k, sx=sx, anchor=(0.5, 0.5), rot=(t * 900) % 120, shadow=None, alpha=0.5)
    st.put(J.wentylator_klatka(), gx, gy, p + 0.0004, w=86 * k, sx=sx, anchor=(0.5, 0.5), shadow=(2, 3, 4, 0.25))


def biuro64_sc(st, t, w):
    """Małe biuro w Omaha, 1952–1964 (księga: „omaha52”; paleta: gołębioszary, szarozielona stal, zielone linoleum, ochra):
    gołębioszara ściana z grafitową listwą, z lewej drzwi z matową szybą i mosiężną szparą na listy, kalendarz „1952”.
    Biurko, szufladę, ramę, maszynę, wentylator i lalki stawia ujęcie."""
    st.put(J.biuro64_sciana(), J.B64_X0, J.B64_Y0, P_B64, w=2000, anchor=(0.0, 0.0), shadow=None)
    rampa_b(st)


# ---------- akt II: salon w Omaha, 1956 (spolka, sto_dolarow) ----------

P_SA = P.lalki - 0.03  # ściana salonu tuż za lalkami
P_SA_SKRZ = P_SA - 0.003  # skrzydło drzwi w otworze ściany
P_SA_DRZWI = P_SA - 0.006  # lalka w drzwiach: za ścianą, przed przedpokojem
P_SA_PRZED = P_SA - 0.012  # jasny przedpokój za drzwiami
P_SA_LAMPA = P_SA + 0.004  # lampa z wysięgnikiem: przed ścianą, za aktorami
SA_LAMPA = (400, 704, 1.05, 110)  # stopa lampy (x, y), skala arkusza, długość przewodu klosza
SA_LAMPA_KAT, SA_LAMPA_OKRES = 9.0, 1.9  # klosz kołysze się od 1. klatki: amplituda (°) i okres (s)


def lampa_salon(st, t):
    """Lampa stojąca z wysięgnikiem: klosz na długim przewodzie kołysze się nad stołem od 1. klatki, stożek światła i jego
    plama na stole chodzą za nim, a cień klosza przesuwa się po tapecie. Zwraca (x, y) wylotu klosza i kąt (°, + w prawo)."""
    x, y, k, L = SA_LAMPA
    kat = SA_LAMPA_KAT * math.sin(2 * math.pi * t / SA_LAMPA_OKRES + 0.6)
    a = math.radians(kat)
    sw, sh, (fx, fy), (ux, uy) = J.LAMPA_LUK
    st.put(J.lampa_luk(), x, y, P_SA_LAMPA, w=sw * k, anchor=(fx / sw, 1.0), shadow=(3, 5, 6, 0.3))
    px, py = x + (ux - fx) * k, y - (fy - uy) * k  # ucho wysięgnika
    ex, ey = px + L * math.sin(a), py + L * math.cos(a)
    st.line([(px, py), (ex, ey)], P_SA_LAMPA + 0.0005, width=2.2, color=(40, 36, 34))
    st.put(J.glow(), px - 50 + 1.7 * L * math.sin(a), py + L + 20, P_SA + 0.001, w=150, sy=0.6, anchor=(0.5, 0.5), shadow=None,
           tint=(0.12, 0.08, 0.07), alpha=0.32)  # cień klosza na tapecie
    st.put(J.klosz_luk(), ex, ey, P_SA_LAMPA + 0.001, h=76, anchor=(0.5, 0.0), rot=-kat, shadow=(3, 5, 6, 0.3))
    mx, my = ex + 64 * math.sin(a), ey + 64 * math.cos(a)
    st.put(J.snop_lampy(), mx, my, P_SA_LAMPA + 0.0008, w=300, anchor=(0.5, 0.0), rot=-kat, mode="add", alpha=0.34, shadow=None)
    return mx, my, kat


def salon_plama(st, t, lampa, y_blat, p):
    """Plama światła lampy na blacie (pod kołyszącym się kloszem) — na planie stołu, dodawana."""
    mx, my, kat = lampa
    xp = mx + (y_blat - my) * math.tan(math.radians(kat))
    st.put(J.glow(), xp, y_blat, p, w=300, sy=0.42, anchor=(0.5, 0.5), mode="add", alpha=0.3, shadow=None, tint=(1.0, 0.88, 0.62))
    return xp


def salon_sc(st, t, w, drzwi_k=0.0, t_lampa=None):
    """Salon w Omaha, 1956 (księga: „omaha56”; paleta: przygaszony koral, tik, oliwkowe zasłony, krem): tapeta w atomowe
    gwiazdki, z lewej drzwi z tiku na jasny przedpokój (drzwi_k — skrzydło się otwiera), okno wieczorem z oliwkowymi
    zasłonami, zegar-słońce; lampa z wysięgnikiem, której klosz kołysze się od 1. klatki (t_lampa — czas lampy: w ciągu
    następne ujęcie podaje czas od początku sceny). Stół, krzesła, koperty i lalki stawia ujęcie. Zwraca lampę
    (wylot klosza i kąt) dla plamy światła na blacie."""
    d0, e0, d1, e1 = J.SA_DRZWI
    plama(st, d0 - 160, e0 - 60, d1 + 160, e1 + 30, P_SA_PRZED, (236, 214, 158))
    plama(st, d0 - 160, 646, d1 + 160, e1 + 30, P_SA_PRZED + 0.0005, (142, 112, 82))  # podłoga przedpokoju
    st.put(J.glow(), (d0 + d1) / 2, e0 + 60, P_SA_PRZED + 0.001, w=300, anchor=(0.5, 0.5), mode="add", alpha=0.3, shadow=None,
           tint=(1.0, 0.92, 0.72))
    st.put(J.drzwi_salon(), d0, e1, P_SA_SKRZ, h=e1 - e0, anchor=(0.0, 1.0), sx=geico_skrzydlo(drzwi_k), shadow=(2, 3, 4, 0.3),
           tint=(1.0, 1.0, 1.0) if drzwi_k < 0.5 else (0.74, 0.7, 0.68))
    st.put(J.salon_sciana(), J.SA_X0, J.SA_Y0, P_SA, w=2000, anchor=(0.0, 0.0), shadow=(4, 6, 8, 0.35))
    lampa = lampa_salon(st, t if t_lampa is None else t_lampa)
    rampa_b(st)
    return lampa


# ---------- akt II: przędzalnia Berkshire Hathaway w New Bedford, zima 1962 (berkshire, niedopalek) ----------

P_NB = P.miasto + 0.1  # hala przędzalni za chodnikiem
NB_X, NB_Y = 600, 640  # środek bramy (x) i dół hali na scenie
NB_SK = 0.92  # skala arkusza hali: nad dachem pas nieba z kominami i dymem
NB_KOMIN = (1040, 560, 500)  # wysoki komin za halą: x, dół, wysokość
NB_KOMIN2 = (150, 420, 330)  # niższy komin kotłowni za lewym skrzydłem hali
NB_SZYLD_W = 352  # szerokość szyldu nad bramą (arkusz 440 × 76 w skali 0,8)


def nb_pkt(u, v):
    """Punkt arkusza hali (u, v) na scenie."""
    return NB_X + (u - J.FABRYKA_NB[0] / 2) * NB_SK, NB_Y + (v - J.FABRYKA_NB[1]) * NB_SK


def nb_brama():
    x0, y0, x1, y1 = J.NB_BRAMA
    return (*nb_pkt(x0, y0), *nb_pkt(x1, y1))


def nb_wylot(komin=NB_KOMIN):
    """Wylot komina (x, y) na scenie."""
    x, y, h = komin
    return x, y - (J.KOMIN_NB[1] - J.KOMIN_NB[2]) * h / J.KOMIN_NB[1]


def nb_szyld_sruby():
    """Lewa i prawa śruba szyldu nad bramą (na scenie, szyld w poziomie)."""
    sw, sh, (lx, ly), (rx, ry) = J.SZYLD_NB
    k = NB_SZYLD_W / sw
    x0, y0 = NB_X - NB_SZYLD_W / 2, nb_pkt(0, J.NB_SZYLD_Y)[1]
    return (x0 + lx * k, y0 + ly * k), (x0 + rx * k, y0 + ry * k)


def dym(st, t, x, y, p, n=5, wys=180, dryf=90, okres=2.6, alpha=0.5, seed=0, h=40, kolor=(0.62, 0.6, 0.62)):
    """Dym z komina: kłęby unoszą się, wiatr znosi je w prawo, rosną i rzedną."""
    for j in range(n):
        f = (t / okres + j / n + 0.17 * seed) % 1.0
        st.put(Z0.prop("kulka"), x + dryf * f * f + 8 * math.sin(f * 6 + j), y - wys * f, p, h=h * (0.6 + 1.6 * f), anchor=(0.5, 0.5),
               alpha=alpha * (1 - f) ** 0.8, tint=kolor, shadow=None)


def nb_czolenka(st, t, p, seed=0, zgas=None):
    """Krosna w oknach hali stukają: w każdym oknie czółenko przelatuje szarpnięciem od ramy do ramy i stoi chwilę.
    zgas — funkcja okna i → 0..1: okno gaśnie (krosno staje, szyba ciemnieje)."""
    for i, (x0, y0, x1, y1) in enumerate(J.NB_OKNA):
        k = zgas(i) if zgas else 0.0
        if k > 0:
            a_, b_ = nb_pkt(x0 + 4, y0 + 4), nb_pkt(x1 - 4, y1 - 4)
            plama(st, a_[0], a_[1], b_[0], b_[1], p + 0.0005, (34, 30, 38), alpha=0.86 * k)
        if k >= 0.5:
            continue
        okres = 0.55 + 0.17 * ((i * 7 + seed) % 5) / 4
        f = (t / okres + 0.37 * i) % 1.0
        g = ease(clamp(f / 0.22)) if f < 0.5 else 1 - ease(clamp((f - 0.5) / 0.22))
        a, b = nb_pkt(x0 + 18, y0 + 27), nb_pkt(x1 - 18, y0 + 27)
        st.put(Z0.prop("kulka"), lerp(a[0], b[0], g), a[1], p, w=12 * NB_SK, sy=0.4, anchor=(0.5, 0.5), tint=(0.96, 0.92, 0.84), shadow=None)


def nb_liscie(st, t, n=26):
    """Jesień 1967: liście z kartonu lecą z prawej na lewo, wirują i kołyszą się (od 1. klatki); kilkanaście leży na chodniku
    i pod murem."""
    r = random.Random(1967)
    for i in range(14):  # leżące
        x, y = r.uniform(-300, 1600), r.uniform(NB_Y + 4, 700)
        st.put(J.lisc_wb(i % 4), x, y, P.droga + 0.002, h=16, anchor=(0.5, 0.5), rot=r.uniform(0, 360), sy=0.55, shadow=None)
    for i in range(n):  # w locie: każdy ma własny okres, wysokość i fazę
        okres = r.uniform(3.2, 5.0)
        f = (t / okres + r.random()) % 1.0
        y0 = r.uniform(-60, 380)
        x = 1650 - 2100 * f + 40 * math.sin(t * r.uniform(2.0, 3.4) + i)
        y = y0 + 330 * f + 18 * math.sin(t * r.uniform(3.0, 4.6) + 2 * i)
        p = P_NB + 0.02 + 0.18 * (i % 3) / 2
        st.put(J.lisc_wb(i % 4), x, y, p, h=18 + 6 * (i % 3), anchor=(0.5, 0.5), rot=(t * r.uniform(90, 260) + 40 * i) % 360,
               sx=math.cos(t * r.uniform(3, 6) + i), shadow=(2, 3, 3, 0.25))


def nb_sc(st, t, w, szyld_rot=0.0, szyld=True, komin_kaszel=0.0, dym_czarny=0.0, rok=1962, pora="zima", zgas=None, dym_k=1.0):
    """Przędzalnia Berkshire Hathaway w New Bedford (księga: „mlyn”; paleta: cegła wołowej krwi, sadza, granit, bursztynowe
    okna, żelazo w zieleni butelkowej; zima 1962 — szare niebo): długa ceglana hala z rzędami okien, w których od 1. klatki
    stukają krosna (czółenka), wieża schodowa, w głębi sine hale nad zatoką; za halą wysoki komin i niższy komin kotłowni —
    od 1. klatki dym; łukowa brama z szyldem „BERKSHIRE HATHAWAY” (szyld_rot — przechył w ° wokół prawej śruby, + zgodnie
    z zegarem w dół w lewo… tu ujemny: lewy koniec opada); granitowy chodnik i bruk. komin_kaszel 0..1 — komin się kurczy
    w kaszlu; dym_czarny 0..1 — z wylotu bucha czarny kłąb. pora="jesien" (1967): bursztynowe niebo, rzadki dym, liście
    lecą z prawej na lewo i leżą na chodniku; zgas — okna gasną (nb_czolenka); dym_k — gęstość dymu (0: komin wygasł)."""
    jesien = pora == "jesien"
    niebo_b(st, pora)
    chmury_b(st, t, 0.7, tint=(0.94, 0.86, 0.8) if jesien else (0.82, 0.84, 0.88))
    st.put(J.mlyny_dal(), 640, 330, P.miasto, w=2200, anchor=(0.5, 1.0), shadow=None, tint=(0.86, 0.88, 0.94), haze=0.35)  # nad dachem hali sine wieże i kominy
    for n, (kx, ky, kh) in enumerate((NB_KOMIN2, NB_KOMIN)):
        sq = 1 - 0.12 * komin_kaszel * (n == 1)
        st.put(J.komin_nb(), kx, ky, P_NB - 0.006 + 0.001 * n, h=kh * sq, anchor=(0.5, 1.0), sx=1 + 0.16 * komin_kaszel * (n == 1), shadow=(3, 4, 6, 0.3))
        wx, wy = nb_wylot((kx, ky, kh * sq))
        if jesien:  # rzadki dym: młyn pracuje na pół gwizdka
            dym(st, t, wx, wy, P_NB - 0.007 + 0.001 * n, n=3, wys=150, dryf=120, okres=3.4, alpha=0.5 * dym_k, seed=n, h=34 if n else 24)
        else:
            dym(st, t, wx, wy, P_NB - 0.007 + 0.001 * n, n=5, wys=120 if n else 90, dryf=240 if n else 160, alpha=0.55 * dym_k, seed=n, h=44 if n else 30)  # zimowy wiatr kładzie dym
        if n == 1 and dym_czarny > 0:
            dym(st, t, wx, wy, P_NB - 0.0045, n=7, wys=70, dryf=380, okres=1.6, alpha=0.95 * dym_czarny, seed=5, h=110, kolor=(0.16, 0.15, 0.16))
            for j, (dx, dy, r) in enumerate(((0, -30, 90), (-40, -60, 70), (44, -70, 80))):  # kłąb bucha z wylotu
                st.put(Z0.prop("kulka"), wx + dx * (0.6 + 0.4 * dym_czarny), wy + dy * dym_czarny, P_NB - 0.0044, h=r * (0.4 + 0.8 * dym_czarny),
                       anchor=(0.5, 0.5), alpha=0.95 * dym_czarny, tint=(0.14, 0.13, 0.14), shadow=None)
    st.put(J.fabryka_nb(), NB_X, NB_Y, P_NB, w=J.FABRYKA_NB[0] * NB_SK, anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.3))
    nb_czolenka(st, t, P_NB + 0.001, zgas=zgas)
    if szyld:
        sw, sh, _, (rx, ry) = J.SZYLD_NB
        (_, _), (px, py) = nb_szyld_sruby()
        st.put(J.szyld_nb(), px, py, P_NB + 0.003, w=NB_SZYLD_W, anchor=(rx / sw, ry / sh), rot=szyld_rot, shadow=(3, 4, 6, 0.35))
    plama(st, -400, NB_Y - 6, 1700, 704, P.droga, (164, 160, 152))  # granitowe płyty chodnika pod murem
    st.line([(-400, NB_Y + 14), (1700, NB_Y + 14)], P.droga + 0.001, width=1.6, color=(124, 120, 114), alpha=0.8)
    for x in range(-380, 1700, 150):  # spoiny płyt, zbiegają się lekko ku murowi
        st.line([(x, NB_Y - 6), (x - 14, 704)], P.droga + 0.001, width=1.6, color=(124, 120, 114), alpha=0.8)
    if jesien:
        nb_liscie(st, t)
    rampa_b(st)


# ---------- akt II: gabinet prezesa przędzalni w New Bedford, 1964 (stanton, umowa, dluto, przejecie, m200, tonie) ----------

P_GB = P.lalki - 0.06  # ściana gabinetu
P_GB_HALA = P_GB - 0.02  # tkalnia za wewnętrznym oknem
P_GB_KORYTARZ = P_GB - 0.012  # korytarz za drzwiami
P_GB_SKRZ = P_GB - 0.004  # skrzydło drzwi w otworze
P_GB_BIURKO = P.lalki + 0.02  # biurko przed prezesem
P_GB_FOTEL = P.lalki - 0.012  # fotel za prezesem
GB_BIURKO_X = 780  # środek biurka
GB_BLAT_Y = STOPY - J.GB_BIURKO[1]  # wierzch blatu
GB_FOTEL_X = 850  # kolumna fotela (siedzisko nad nią)
GB_WENT = (968, 130)  # mosiężny wentylator na prawym końcu biurka: x stopy, wysokość
GB_PIVOT = ((J.GB_OKNO[0] + J.GB_OKNO[2]) / 2, (J.GB_OKNO[1] + J.GB_OKNO[3]) / 2)  # środek okna: oś przechyłu tkalni


def gb_hala_pkt(u, v, kat=0.0):
    """Punkt arkusza tkalni (u, v) na scenie przy przechyle tkalni o kąt (°, + zgodnie z zegarem) wokół środka okna."""
    x0, y0 = J.GB_HALA_POZ
    dx, dy = x0 + u - GB_PIVOT[0], y0 + v - GB_PIVOT[1]
    a = math.radians(kat)
    return GB_PIVOT[0] + dx * math.cos(a) - dy * math.sin(a), GB_PIVOT[1] + dx * math.sin(a) + dy * math.cos(a)


def gb_wentylator(st, t, x, y, p, h=130):
    """Mosiężny wentylator na biurku prezesa (te same arkusze co w Omaha, ale cały w mosiądzu i większy): głowica obraca się
    w lewo i w prawo, łopatki się kręcą. Zwraca kąt głowicy (°; > 0 — dmucha w lewo, na gości). (x, y) — środek stopy."""
    k = h / 110
    mos = tuple(v / 255 for v in J.MOSIADZ)
    st.put(J.wentylator_noga(), x, y, p, h=80 * k, anchor=(0.5, 1.0), shadow=(2, 3, 4, 0.3), tint=(0.45, 0.4, 0.36))
    kat = 55 * math.sin(t * 1.5 + 0.8)
    sx = max(0.28, math.cos(math.radians(kat)))
    gx, gy = x + 8 * k * math.sin(math.radians(kat)), y - 74 * k - 30 * k
    st.put(J.wentylator_lopatki(), gx, gy, p + 0.0002, w=82 * k, sx=sx, anchor=(0.5, 0.5), rot=0, shadow=None, alpha=0.85, tint=mos)
    st.put(J.wentylator_lopatki(), gx, gy, p + 0.0003, w=82 * k, sx=sx, anchor=(0.5, 0.5), rot=(t * 900) % 120, shadow=None, alpha=0.5, tint=mos)
    st.put(J.wentylator_klatka(), gx, gy, p + 0.0004, w=86 * k, sx=sx, anchor=(0.5, 0.5), shadow=(2, 3, 4, 0.25), tint=mos)
    return kat


def gb_dym(st, t, gestosc=1.0, p=P.lalki - 0.025, wiatr=0.0):
    """Dym cygar w gabinecie: szerokie, rzadkie kłęby wiszą nad biurkiem i powoli płyną; wiatr (−1..1) — wentylator
    przegania je w lewo."""
    for j in range(7):
        f = (t * 0.06 + j / 7) % 1.0
        x = 1000 - 900 * f - 120 * wiatr * math.sin(j)
        y = 300 + 60 * math.sin(j * 1.3 + t * 0.4) + 14 * (j % 3)
        st.put(Z0.prop("kulka"), x, y, p, h=120 + 30 * (j % 3), sx=1.9, anchor=(0.5, 0.5), alpha=0.14 * gestosc * math.sin(math.pi * f),
               tint=(0.88, 0.86, 0.82), shadow=None)


def gb_krosna(st, t, kat=0.0):
    """Krosna w tkalni za oknem chodzą: czółenko przelatuje szarpnięciem przez osnowę, belka batanu dobija wątek."""
    for i, (u, vb, k) in enumerate(J.GB_KROSNA):
        okres = 0.62 + 0.11 * ((i * 5) % 4)
        f = (t / okres + 0.29 * i) % 1.0
        g = ease(clamp(f / 0.2)) if f < 0.5 else 1 - ease(clamp((f - 0.5) / 0.2))
        x, y = gb_hala_pkt(u + lerp(-46, 46, g) * k, vb - 66 * k, kat)
        st.put(Z0.prop("kulka"), x, y, P_GB_HALA + 0.001, w=14 * k, sy=0.45, anchor=(0.5, 0.5), rot=kat, tint=(0.97, 0.94, 0.86), shadow=None)
        dob = 5 * k * _bump01((f % 0.5) / 0.5)
        a_ = gb_hala_pkt(u - 50 * k, vb - 58 * k + dob, kat)
        b_ = gb_hala_pkt(u + 50 * k, vb - 58 * k + dob, kat)
        st.line([a_, b_], P_GB_HALA + 0.0008, width=max(1.5, 4 * k), color=(60, 46, 36))


def _bump01(f):
    return max(0.0, 1 - abs(f - 0.3) / 0.12)


def gb_sc(st, t, w, drzwi_k=0.0, przechyl=0.0):
    """Gabinet prezesa przędzalni w New Bedford, 1964 (księga: „gabinet64”; paleta: ciemny dąb, bordowa skóra, tynk
    pożółkły od cygar, mosiądz): tynk z zaciekami dymu nad dębową boazerią, z lewej drzwi na korytarz (drzwi_k 0..1 —
    skrzydło otwiera się na zawiasie z lewej), obraz statku wielorybniczego w złoconej ramie, z prawej wewnętrzne okno na
    tkalnię — od 1. klatki chodzą w niej krosna (przechyl — tkalnia przechyla się jak tonący statek, °); nad biurkiem
    wiszą kłęby dymu cygar. Biurko z mosiężnym wentylatorem, fotel, rekwizyty i lalki stawia ujęcie."""
    x0, y0 = J.GB_HALA_POZ
    hw, hh = J.GB_HALA
    st.put(J.gabinet_hala(), GB_PIVOT[0], GB_PIVOT[1], P_GB_HALA, w=hw, anchor=((GB_PIVOT[0] - x0) / hw, (GB_PIVOT[1] - y0) / hh),
           rot=przechyl, shadow=None)
    gb_krosna(st, t, przechyl)
    d0, e0, d1, e1 = J.GB_DRZWI
    plama(st, d0 - 4, e0 - 4, d1 + 4, e1, P_GB_KORYTARZ, (150, 128, 96))  # korytarz w ciepłym półmroku
    st.put(J.gabinet_sciana(), J.GB_X0, J.GB_Y0, P_GB, w=2000, anchor=(0.0, 0.0), shadow=None)
    st.put(J.gabinet_okno(), J.GB_OKNO[0], J.GB_OKNO[1], P_GB + 0.001, w=J.GB_OKNO[2] - J.GB_OKNO[0], anchor=(0.0, 0.0), shadow=(2, 3, 4, 0.3))
    k = ease(clamp(drzwi_k))
    st.put(J.gabinet_drzwi(), d0, e1, P_GB_SKRZ, w=(d1 - d0), sx=max(0.08, 1 - 0.92 * k), anchor=(0.0, 1.0), shadow=(3, 4, 6, 0.3))
    gb_dym(st, t)
    rampa_b(st)


# ---------- akt III: biuro ubezpieczalni w Omaha, 1967 (float, beczka) ----------

P_UI = P.lalki - 0.06  # ściana biura
P_UI_SIEN = P_UI - 0.012  # sień za drzwiami (wapień jak fasada od ulicy)
P_UI_PROG = P_UI - 0.006  # lalki w progu: za ścianą, przed sienią
P_UI_SKRZ = P_UI - 0.004  # skrzydło drzwi w otworze
P_UI_SZAFA = P.lalki - 0.03
P_UI_BIURKO = P.lalki - 0.02
P_UI_WIATRAK = P.lalki - 0.01
UI_BIURKO_X = 1060
UI_BLAT_Y = STOPY - J.UI_BIURKO[1] + 6  # linia, na której stoją rzeczy na blacie
UI_TELEFONY = (968, 1150)  # x aparatów na blacie
UI_WIATRAK_X, UI_WIATRAK_Y = 640, -60  # wiatrak: x pręta, górny koniec pręta (nad kadrem — wisi z sufitu)


def ui_dzwoni(t, i):
    """Siła dzwonienia aparatu i w chwili t (0..1): podwójny dzwonek (0,4 s, przerwa 0,2 s, 0,4 s) co 2 s; aparaty nie
    w takt — w biurze dzwoni bez przerwy."""
    f = (t + 0.9 * i + 0.15) % 2.0
    return 1.0 if f < 0.4 or 0.6 <= f < 1.0 else 0.0


def ui_telefon(st, t, x, i, dzwoni=True):
    """Czerwony aparat na blacie biurka; kiedy dzwoni, słuchawka podskakuje na widełkach, a obok drgają kreski dzwonka."""
    k = ui_dzwoni(t, i) if dzwoni else 0.0
    st.put(J.telefon_ub(), x, UI_BLAT_Y, P_UI_BIURKO + 0.002, w=J.UI_TELEFON[0], anchor=(0.5, 1.0), shadow=(2, 3, 3, 0.3))
    skok = 5 * abs(math.sin(t * 52 + i)) * k
    st.put(J.sluchawka_ub(), x, UI_BLAT_Y - J.UI_TELEFON[1] + 12 - skok, P_UI_BIURKO + 0.003, w=96, anchor=(0.5, 0.6),
           rot=5 * math.sin(t * 41 + i) * k, shadow=(2, 3, 3, 0.25))
    if k:
        for s in (-1, 1):  # kreski dzwonka po obu stronach słuchawki
            for j in range(2):
                r = 58 + 12 * j + 3 * math.sin(t * 40 + j)
                pts = [(x + s * r * math.cos(math.radians(a)), UI_BLAT_Y - 44 - r * 0.5 * math.sin(math.radians(a))) for a in range(-25, 30, 10)]
                st.line(pts, P_UI_BIURKO + 0.003, width=3, color=(70, 40, 30))


def ui_wiatrak(st, t, obroty=0.9):
    """Wiatrak sufitowy nad środkiem biura: cztery orzechowe łopatki obracają się (widziane lekko od dołu)."""
    x, y = UI_WIATRAK_X, UI_WIATRAK_Y
    hx, hy = x, y + 128
    st.put(J.wiatrak_ub(), x, y, P_UI_WIATRAK, w=J.UI_WIATRAK[0], anchor=(0.5, 0.0), shadow=None)
    for i in range(4):
        a = 2 * math.pi * obroty * t + i * math.pi / 2
        c, s = math.cos(a), math.sin(a)
        st.put(J.lopatka_ub(), hx, hy + 9 * s, P_UI_WIATRAK + 0.001 * (1 if s > 0 else -1), w=160, sx=(1 if c >= 0 else -1) * max(0.06, abs(c)),
               anchor=(0.0, 0.5), rot=-5 * s * (1 if c >= 0 else -1), shadow=None)


def ui_sc(st, t, w, drzwi_k=0.0, dzwonia=True):
    """Biuro ubezpieczalni w Omaha, 1967 (księga: „ubezp67”; paleta: złoto żniw, butelkowa zieleń, czerwone telefony,
    szarozielona stal, dąb beczki): ściana w złocie żniw z zieloną listwą i cokołem, z lewej drzwi do sieni z wapienia
    (drzwi_k 0..1 — skrzydło otwiera się na zawiasie z lewej), korkowa tablica „CLAIMS”, okno z żaluzjami na rude korony
    drzew; z prawej biurko z dwoma czerwonymi telefonami — od 1. klatki dzwonią na zmianę — i stalowa szafa na akta;
    pod sufitem kręci się wiatrak. Beczkę, rekwizyty i lalki stawia ujęcie."""
    d0, e0, d1, e1 = J.UI_DRZWI
    plama(st, d0 - 4, e0 - 4, d1 + 4, e1, P_UI_SIEN, J._shade(J.UB_KAMIEN, 0.74))
    st.put(J.ui_sciana(), J.UI_X0, J.UI_Y0, P_UI, w=2000, anchor=(0.0, 0.0), shadow=None)
    k = ease(clamp(drzwi_k))
    st.put(J.ui_drzwi(), d0, e1, P_UI_SKRZ, w=(d1 - d0), sx=max(0.08, 1 - 0.92 * k), anchor=(0.0, 1.0), shadow=(3, 4, 6, 0.3))
    st.put(J.szafa_akt_ub(), 1300, STOPY, P_UI_SZAFA, h=300, anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.3))
    st.put(J.biurko_ub(), UI_BIURKO_X, STOPY, P_UI_BIURKO, w=J.UI_BIURKO[0], anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.35))
    for i, x in enumerate(UI_TELEFONY):
        ui_telefon(st, t, x, i, dzwonia)
    ui_wiatrak(st, t)
    rampa_b(st)


# ---------- restauracja w Omaha wieczorem (munger, wspaniale) ----------
P_RE = P.lalki - 0.06  # ściana restauracji
P_RE_ULICA = P_RE - 0.012  # wieczorna ulica za drzwiami
P_RE_PROG = P_RE - 0.006  # lalki w progu: za ścianą, przed ulicą
P_RE_SKRZ = P_RE - 0.004  # skrzydło drzwi w otworze
RE_KUBELEK_X = 360  # kubełek z lodem na trójnogu — w kadrze tam, gdzie w „beczce” wisiało wiadro
RE_STOJAK_H = 150


def re_swiatla(st, t, p=P_RE + 0.001):
    """Kinkiety: ciepła poświata wokół kloszy, lekko pulsuje (żarówki na starej instalacji)."""
    for i, x in enumerate(J.RE_KINKIETY):
        k = 0.92 + 0.08 * math.sin(t * 2.3 + i * 1.7)
        st.put(J.glow(), x, J.RE_KINKIET_Y + 6, p, w=300, anchor=(0.5, 0.5), mode="add", alpha=0.34 * k, shadow=None, tint=(1.0, 0.8, 0.55))


def re_swieca(st, t, x, y, p, alpha=1.0):
    """Świeca w czerwonym szkle na obrusie (dno na y): płomyk migocze, wokół ciepła poświata."""
    st.put(J.swieca_re(), x, y, p, h=34, anchor=(0.5, 1.0), shadow=(2, 3, 3, 0.3), alpha=alpha)
    mig = 0.8 + 0.2 * noise(t, 1360, 9) + 0.1 * math.sin(t * 23)
    st.put(J.flame(2 + int(t * 12) % 2), x + 1.5 * math.sin(t * 17), y - 25, p + 0.0005, h=16 * mig, anchor=(0.5, 1.0),
           rot=6 * noise(t, 1361, 7), shadow=None, alpha=alpha)
    st.put(J.glow(), x, y - 30, p + 0.001, w=170 * mig, anchor=(0.5, 0.5), mode="add", alpha=0.42 * mig * alpha, shadow=None,
           tint=(1.0, 0.7, 0.42))


def re_sc(st, t, w, drzwi_k=0.0):
    """Restauracja w Omaha wieczorem (księga: „firmy”; paleta: bordo ze złotym adamaszkiem, ciemny orzech, mosiądz, biel
    obrusu, czerwone szkło świecy, srebro kubełka): ściana z obrazem nad stolikiem i dwoma kinkietami, z lewej drzwi na
    wieczorną ulicę (drzwi_k 0..1 — skrzydło otwiera się na zawiasie z lewej), przy drzwiach kubełek z lodem na trójnogu.
    Stolik, krzesła, świecę i lalki stawia ujęcie."""
    d0, e0, d1, e1 = J.RE_DRZWI
    st.put(J.re_ulica(), (d0 + d1) / 2, e1, P_RE_ULICA, w=(d1 - d0) + 40, anchor=(0.5, 1.0), shadow=None)
    st.put(J.glow(), d0 + 24, e0 + 120, P_RE_ULICA + 0.001, w=120, anchor=(0.5, 0.5), mode="add", alpha=0.5, shadow=None, tint=(1.0, 0.9, 0.6))
    st.put(J.re_sciana(), J.RE_X0, J.RE_Y0, P_RE, w=2000, anchor=(0.0, 0.0), shadow=None)
    k = ease(clamp(drzwi_k))
    st.put(J.re_drzwi(), d0, e1, P_RE_SKRZ, w=(d1 - d0), sx=max(0.08, 1 - 0.92 * k), anchor=(0.0, 1.0), shadow=(3, 4, 6, 0.3))
    re_swiatla(st, t)
    st.put(J.stojak_kubelka(), RE_KUBELEK_X, STOPY, P.lalki - 0.008, h=RE_STOJAK_H, anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.3))
    st.put(J.kubelek_lod(), RE_KUBELEK_X, STOPY - RE_STOJAK_H + 4, P.lalki - 0.007, w=J.RE_KUBELEK[0], anchor=(0.5, 70 / 130),
           shadow=(2, 3, 4, 0.3))
    rampa_b(st)


# ---------- fabryka czekoladek, 1972 (sees, czekoladki) ----------
P_FC = P.lalki - 0.06  # ściana fabryki
P_FC_KOCIOL = P.lalki - 0.04
P_FC_TYL = P.lalki - 0.02  # tylna taśma z pralinkami i polewarka (za lalkami)
P_FC_PRZOD = P.lalki + 0.015  # przednia taśma z pudełkami (przed lalkami, na wysokości bioder)
P_FC_KARTON = P.lalki + 0.02
FC_TYL = (130, 1000, 520)  # tylna taśma: x0, x1, górna krawędź
FC_PRZOD = (-60, 600, 600)  # przednia taśma: x0, x1 (koniec, zsyp do kartonu), górna krawędź
FC_PRAL_CO = 40  # odstęp pralinek na taśmie
FC_PUD_CO = 170  # odstęp pudełek na taśmie
FC_KARTON_X, FC_KARTON_Y = 690, 612  # karton: środek, górna krawędź
FC_ZSYP = ((600, 600), (662, 634))  # zsyp z końca przedniej taśmy do kartonu
FC_POL_SPOD = STOPY - J.FC_POL[1] + J.FC_POL[2]  # spód polewarki (stąd leje się czekolada)


def fc_pudelko(st, x, y, p, rot=0.0):
    """Zamknięte pudełko czekoladek (dno + wieko ze wstążką), stoi dnem na y."""
    sc = J.PUD_W / J.PUD[0]
    st.put(J.pudelko_dno(False), x, y, p, w=J.PUD_W, anchor=(0.5, 1.0), rot=rot, shadow=(2, 3, 3, 0.3))
    d, a = (J.PUD[1] - 10) * sc, math.radians(rot)  # zawias wieka obraca się razem z dnem (wokół jego dolnej krawędzi)
    st.put(J.pudelko_wieko(False), x + math.sin(a) * d, y - math.cos(a) * d, p + 0.0005, w=J.PUD_W, anchor=(0.5, 0.0), rot=rot, shadow=None)


def fc_na_zsypie(f):
    """Punkt i obrót pudełka zsuwającego się z końca taśmy do kartonu (f 0..1)."""
    (x0, y0), (x1, y1) = FC_ZSYP
    return lerp(x0, x1 + 20, f), lerp(y0, y1 + 40, f * f), 28 * min(1.0, f * 2)


def fc_sc(st, t, w, pos_tyl=0.0, pos_przod=0.0, w_kartonie=0, drzenie=0.0, bez_pudelek=()):
    """Fabryka czekoladek, 1972 (księga: „firmy”; paleta: miętowe kafle, kakaowa boazeria, stal, miedź, czekolada):
    ściana z oknami fabrycznymi, z lewej miedziany kocioł i rura do polewarki; tylna taśma wiezie pralinki pod polewarką
    (pos_tyl — przesuw taśmy w px; przed polewarką jasne nadzienie, za nią polane), z polewarki leje się czekolada;
    przednia taśma (przed lalkami) wiezie zamknięte pudełka (pos_przod) i zsypuje je do kartonu; w kartonie kopiec
    w_kartonie pudełek, drzenie 0..1 — pudełka w kartonie brzęczą. bez_pudelek — numery pudełek, których nie rysować."""
    st.put(J.fc_sciana(), J.FC_X0, J.FC_Y0, P_FC, w=2400, anchor=(0.0, 0.0), shadow=None)
    st.put(J.kociol_fc(), J.FC_KOCIOL_X, STOPY, P_FC_KOCIOL, h=300, anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.3))
    x0, x1, yt = FC_TYL
    st.put(J.tasma_fc(x1 - x0, STOPY - yt), x0, yt, P_FC_TYL, w=x1 - x0, anchor=(0.0, 0.0), shadow=(3, 4, 6, 0.3))
    n = int((x1 - x0) / FC_PRAL_CO)
    for i in range(n):
        x = x0 + 10 + (pos_tyl + i * FC_PRAL_CO) % (x1 - x0 - 20)
        st.put(J.pralinka(x > J.FC_POL_X + 4), x, yt + 1, P_FC_TYL + 0.001, w=22, anchor=(0.5, 1.0), shadow=(1, 2, 2, 0.3))
    st.put(J.polewarka_fc(), J.FC_POL_X, STOPY, P_FC_TYL + 0.002, h=J.FC_POL[1], anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.3))
    st.put(J.strumien_fc(int(t * 12) % 3), J.FC_POL_X, FC_POL_SPOD - 2, P_FC_TYL + 0.003, w=40, sy=(yt - FC_POL_SPOD + 6) / 60, anchor=(0.5, 0.0),
           shadow=None)
    x0, x1, yp = FC_PRZOD
    st.put(J.tasma_fc(x1 - x0, STOPY - yp), x0, yp, P_FC_PRZOD, w=x1 - x0, anchor=(0.0, 0.0), shadow=(3, 4, 6, 0.3))
    st.line(list(FC_ZSYP), P_FC_PRZOD + 0.001, width=10, color=J.FC_STAL)
    dl = x1 - x0 + 120  # pudełko jedzie do końca taśmy, potem zsypuje się (120 px drogi) i znika w kartonie
    for j in range(int(dl / FC_PUD_CO) + 1):
        if j in bez_pudelek:
            continue
        s = (pos_przod + j * FC_PUD_CO) % dl
        x = x0 + s
        if x <= x1 - 8:
            fc_pudelko(st, x, yp + 1, P_FC_PRZOD + 0.002)
        else:
            px, py, rot = fc_na_zsypie((x - (x1 - 8)) / 128)
            fc_pudelko(st, px, py, P_FC_PRZOD + 0.002, rot=rot)
    for k in range(w_kartonie):  # kopiec pudełek wystaje z kartonu; drżą, kiedy brzęczą
        dx = (k % 3 - 1) * 46 + (k // 3) * 20
        dy = -(k // 3) * 14
        dr = drzenie * 3 * math.sin(t * 60 + k * 1.3)
        fc_pudelko(st, FC_KARTON_X + dx + dr, FC_KARTON_Y + 14 + dy - abs(dr), P_FC_KARTON - 0.001 - 0.0001 * k, rot=(k % 2 * 2 - 1) * 6 + 2 * dr)
    st.put(J.karton_fc(), FC_KARTON_X, STOPY + 14, P_FC_KARTON, h=STOPY + 20 - FC_KARTON_Y, anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.3))
    rampa_b(st)


# ---------------------------------------------------------------- drukarnia i redakcja gazety, Waszyngton 1973 (post)
P_PO = P.lalki - 0.07  # ściana
P_PO_BIURKA = P.lalki - 0.035  # biurka redakcji (reporter siedzi za nimi)
P_PO_PRASA = P.lalki - 0.03  # rola, wieże drukujące, składarka
P_PO_DRUKARZ = P.lalki - 0.022  # drukarz przed prasą
P_PO_ROWER = P.lalki - 0.003  # przejazd chłopca na rowerze i psa (za Warrenem, przed stosem, prasą i biurkami)
P_PO_STOS = P.lalki - 0.006  # stół ze stosem gazet (Warren stoi przy nim z prawej)
PO_V = 220.0  # px/s: wstęga papieru biegnie przez prasę
PO_CO = 0.42  # co ile sekund składarka wyrzuca gazetę
PO_LOT = 0.3  # lot gazety z wylotu na stos
PO_GRUB = 4.5  # grubość złożonej gazety na stosie
PO_WSTEGA = ((-40, 516), (70, 553), (150, 553), (330, 553), (420, 553), (482, 334), (520, 334))  # droga wstęgi: rola → walce → lej składarki


def po_stos_y(n):
    """Górna krawędź stosu n gazet na stole."""
    return STOPY - J.PO_STOL[2] - n * PO_GRUB


def po_wyrzucone(t, t0=0.0):
    """Ile gazet doleciało na stos od chwili t0 (składarka wyrzuca jedną co PO_CO s)."""
    return max(0, int((t - t0 - PO_LOT) / PO_CO) + 1) if t >= t0 + PO_LOT else 0


def _po_punkt(s):
    """Punkt na drodze wstęgi w odległości s od roli."""
    for (x0, y0), (x1, y1) in zip(PO_WSTEGA, PO_WSTEGA[1:]):
        d = math.hypot(x1 - x0, y1 - y0)
        if s <= d:
            return x0 + (x1 - x0) * s / d, y0 + (y1 - y0) * s / d
        s -= d
    return PO_WSTEGA[-1]


def po_sc(st, t, w, stos0=8, zabrane=0, druk=True):
    """Drukarnia i redakcja gazety w Waszyngtonie, 1973 (księga: „post”; paleta lat 70.: musztardowe pustaki, oliwkowa
    lamperia z pomarańczowym pasem, ciemnozielona stal, czarna farba, papier gazetowy): z lewej rola papieru, dwie wieże
    drukujące z walcami i składarka z lejem — wstęga biegnie przez walce, składarka co PO_CO s wyrzuca złożoną gazetę na
    stos na stalowym stole; z prawej redakcja: trzy stalowe biurka z maszynami do pisania pod świetlówkami, zegar ścienny,
    korkowa tablica, oprawiona pierwsza strona. stos0 — gazet na stosie w 1. klatce, zabrane — ile zdjęto ze stosu."""
    st.put(J.po_sciana(), J.PO_X0, J.PO_Y0, P_PO, w=2600, anchor=(0.0, 0.0), shadow=None)
    zx, zy = J.PO_ZEGAR
    st.put(J.zegar_po(), zx, zy, P_PO + 0.001, w=90, anchor=(0.5, 0.5), shadow=(2, 3, 4, 0.3))
    for kat, dl, gr in ((300 + t * 0.1, 26, 4), (90 + t * 6, 34, 2)):  # wskazówki: godzinowa, sekundnik
        a = math.radians(kat - 90)
        st.line([(zx, zy), (zx + dl * math.cos(a), zy + dl * math.sin(a))], P_PO + 0.0015, width=gr, color=(40, 40, 42) if gr > 2 else (190, 50, 40))
    st.put(J.rama_po(), 880, 300, P_PO + 0.001, h=170, anchor=(0.5, 0.5), shadow=(3, 4, 6, 0.3))
    st.put(J.gazeta_po_strona(), 880, 300, P_PO + 0.0015, h=148, anchor=(0.5, 0.5), shadow=None)
    for i, x in enumerate(J.PO_LAMPY):  # świetlówki: zimne światło, jedna lekko mruga (stara oprawa)
        st.put(J.swietlowka_po(), x, 166, P_PO_BIURKA - 0.002, w=300, anchor=(0.5, 1.0), shadow=(2, 3, 4, 0.25))
        k = 0.9 + (0.1 * (math.sin(t * 37) > 0.6) if i == 1 else 0.0)
        st.put(J.glow(), x, 176, P_PO_BIURKA - 0.0015, w=520, sy=0.5, anchor=(0.5, 0.5), mode="add", alpha=0.22 * k, shadow=None, tint=(0.86, 1.0, 0.94))
    for i, x in enumerate(J.PO_BIURKA):
        st.put(J.biurko_po(), x, STOPY, P_PO_BIURKA, w=250, anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.3))
        top = STOPY - 150
        st.put(J.maszyna_po(), x - 40, top + 2, P_PO_BIURKA + 0.001, w=88, anchor=(0.5, 1.0), shadow=(2, 3, 3, 0.3))
        for j in range(3 + i % 2):
            st.put(J.gazeta_zlozona(), x + 72 + (j % 2) * 3, top + 1 - j * 4, P_PO_BIURKA + 0.001, w=80, sy=0.5, anchor=(0.5, 1.0), shadow=None)
    # prasa: rola na kozłach, wieże z walcami i kołami zębatymi, wstęga papieru, składarka
    rx, ry, rr = J.PO_ROLA
    for dx in (-70, 70):
        st.line([(rx + dx, STOPY), (rx, ry)], P_PO_PRASA - 0.001, width=14, color=J._shade(J.PO_STAL, 0.85))
    v = PO_V if druk else 0.0
    st.put(J.rola_po(), rx, ry, P_PO_PRASA, w=2 * rr, anchor=(0.5, 0.5), rot=math.degrees(v * t / rr), shadow=(3, 4, 6, 0.3))
    for xw in J.PO_WIEZE:
        st.put(J.wieza_po(), xw, STOPY, P_PO_PRASA, h=J.PO_WIEZA[1], anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.3))
        st.put(J.kolo_po(), xw - 34, STOPY - 280, P_PO_PRASA + 0.0008, w=66, anchor=(0.5, 0.5), rot=math.degrees(v * t / 60), shadow=(2, 2, 3, 0.3))
    pts = list(PO_WSTEGA)
    st.line(pts, P_PO_PRASA + 0.0005, width=7, color=J.GAZETA)
    L = sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:]))
    for k in range(int(L / 46)):  # zadrukowane pola biegną po wstędze
        x, y = _po_punkt((v * t + k * 46) % L)
        st.put(Z0.prop("kulka"), x, y, P_PO_PRASA + 0.0006, w=7, sy=0.5, anchor=(0.5, 0.5), tint=(0.3, 0.3, 0.32), shadow=None)
    y1, y2, rw = J.PO_WALCE
    for xw in J.PO_WIEZE:
        st.put(J.walec_po(), xw, y1, P_PO_PRASA + 0.001, w=2 * rw, anchor=(0.5, 0.5), rot=-math.degrees(v * t / rw), shadow=None)
        st.put(J.walec_po(), xw, y2, P_PO_PRASA + 0.001, w=2 * rw, anchor=(0.5, 0.5), rot=math.degrees(v * t / rw), shadow=None)
    sx_, sw_, sh_ = J.PO_SKL
    st.put(J.skladarka_po(), sx_, STOPY, P_PO_PRASA + 0.002, h=sh_, anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.3))
    # stół i stos złożonych gazet; świeże gazety lecą z wylotu na stos
    tx, tw, th = J.PO_STOL
    st.put(J.stol_po(), tx, STOPY, P_PO_STOS, w=tw, anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.3))
    n = stos0 + (po_wyrzucone(t) if druk else 0) - zabrane
    for i in range(n):
        st.put(J.gazeta_zlozona(), tx + 4 * math.sin(i * 2.3), po_stos_y(i) + 1, P_PO_STOS + 0.001 + 0.00002 * i, w=J.PO_GAZ[0], sy=0.45,
               rot=1.2 * math.sin(i * 1.7), anchor=(0.5, 1.0), shadow=None)
    if druk:
        k = int(t / PO_CO)
        for j in (k - 1, k):
            t0 = j * PO_CO
            f = (t - t0) / PO_LOT
            if 0 <= f < 1 and j >= 0:
                n_ = stos0 + j - zabrane
                x0, y0 = J.PO_WYLOT
                x = lerp(x0, tx, ease_out(f))
                y = lerp(y0, po_stos_y(n_) + 1, f * f) - 14 * math.sin(math.pi * f)
                st.put(J.gazeta_zlozona(), x, y, P_PO_STOS + 0.0012, w=J.PO_GAZ[0], sy=0.8, rot=-10 * (1 - f), anchor=(0.5, 1.0), shadow=(2, 3, 3, 0.3))
    rampa_b(st, xs=(CX, CX + 1200))


# ---------- sklep meblowy pani B w Omaha, 1983 (pani_b) ----------

P_FM = P.lalki - 0.09  # tło hali
P_FM_BANER = P.lalki - 0.075  # baner i metki pod sufitem
P_FM_K2 = P.lalki - 0.05  # dalszy rząd kanap
P_FM_ALEJKA = P.lalki - 0.035  # tylna alejka między rzędami
P_FM_K1 = P.lalki - 0.015  # bliższy rząd kanap
FM_K2_Y, FM_K2_W = 572, 190
FM_K1_W = 300
FM_ALEJKA_Y = 612
FM_PODLOGA = 668  # podłoga przejazdu wózka nad rampą (rampa zasłania ok. 30 px nad STOPY)
FM_RZAD2 = ((-150, 3), (130, 4), (420, 1), (860, 5), (1110, 2), (1380, 0))  # dalszy rząd: x, barwa (środkiem przejście 515–765)
FM_RZAD1 = ((-160, 4), (300, 0), (1060, 2), (1400, 3))  # bliższy rząd: x, barwa (środkiem przejście 450–910)


def fm_siedzisko(x, y_podlogi, w):
    """Górna krawędź siedziska kanapy (x, y) o szerokości w stojącej na y_podlogi."""
    return x, y_podlogi - (J.FM_KAN[1] - J.FM_KAN[2]) * w / J.FM_KAN[0]


def fm_sc(st, t, w):
    """Hala sklepu meblowego pani B w Omaha, 1983 (księga: „sklep_b”; paleta: brzoskwiniowa daleka ściana, kremowy sufit
    z panelami w kratce, turkusowa wykładzina, kanapy rdza/złoto/awokado/brąz/krem/wino): tło z rzędami kanap po horyzont,
    dwa rzędy kanap-wycinków (dalszy i bliższy, środkiem przejście), pod sufitem baner „SALE” i dwie metki na nitkach,
    kołyszą się od 1. klatki."""
    st.put(J.fm_tlo(), J.FM_X0, J.FM_Y0, P_FM, w=2600, anchor=(0.0, 0.0), shadow=None)
    J.hang(st, J.baner_fm("SALE"), 640, 266, P_FM_BANER, 1.0, t, 1852, h=66, sway=0.8, strings=(0.12, 0.88), shadow=(3, 4, 6, 0.3))
    for x, txt, sd in ((262, "$199", 1853), (1030, "$99", 1854)):
        J.hang(st, J.metka_fm(txt), x, 290, P_FM_BANER + 0.001, 1.0, t, sd, h=40, sway=1.6, shadow=(2, 3, 4, 0.3))
    for x, c in FM_RZAD2:
        st.put(J.kanapa_fm(c), x, FM_K2_Y, P_FM_K2, w=FM_K2_W, anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.3))
    for x, c in FM_RZAD1:
        st.put(J.kanapa_fm(c), x, STOPY, P_FM_K1, w=FM_K1_W, anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.3))
    rampa_b(st, xs=(CX,))


# ---------- ring zapaśniczy — wyobrażenie z listu, 1983 (grizzly) ----------

P_RG_TLO = P.lalki - 0.11  # tło hali
P_RG_TLUM = P.lalki - 0.09  # najdalszy rząd kibiców (bliższe rzędy co 0.006)
P_RG_RING = P.lalki - 0.012  # ring (płótno, słupki, liny z tyłu i po bokach)
P_RG_SWIATLO = P.lalki - 0.014  # snop reflektora za ringiem (świeci w półmrok hali)
P_RG_POZA = P.lalki - 0.0125  # za ringiem (za linami, za falbaną), przed snopem światła
RG_PODLOGA = 668  # podłoga przejazdu wózka nad rampą
RG_DZWON = (310, 414)  # dzwonek rundy na tylnym lewym słupku


def rg_sc(st, t, w, dzwon=(), flesze=1.0, omiata=0.0):
    """Ring w hali (księga: „sklep_b” — ring z listu, 1983; paleta: granatowa hala w półmroku, ciepły snop reflektora,
    płótno w kolorze kości, narożniki czerwone i niebieskie): tło z kratownicą i lampami, cztery rzędy kibiców — po rzędach
    od 1. klatki idzie fala, w tłumie błyskają flesze (flesze — ile ich na klatkę), ring, snop światła, dzwonek rundy na
    przednim słupku: dzwon — chwile uderzeń młoteczka; omiata — drugi snop reflektora wahadłem omiata halę (0..1, jasność)."""
    st.put(J.rg_tlo(), J.RG_X0, J.RG_Y0, P_RG_TLO, w=2400, anchor=(0.0, 0.0), shadow=None)
    for j in range(4):
        p = P_RG_TLUM + 0.006 * j
        for i in range(8):
            xs = -420 + 300 * i + 70 * j
            fala = max(0.0, math.sin(t * 4.2 - xs / 170.0 - j * 0.6)) ** 2
            st.put(J.rg_tlum(j, i), xs, 432 + 64 * j - 26 * fala + 2 * math.sin(t * 3 + i + j), p, w=300, anchor=(0.0, 1.0), shadow=None,
                   tint=(0.5, 0.5, 0.62))  # tłum w półmroku: lalki na ringu mają odstawać
    slot = int(t * 12)
    r = random.Random(slot * 7 + 3)
    for _ in range(max(0, int(round(2 * flesze + r.random() - 0.5)))):
        x, y = r.uniform(-120, 1400), r.uniform(330, 560)
        st.put(J.rg_flesz(), x, y, P_RG_TLUM + 0.01, h=r.uniform(46, 70), anchor=(0.5, 0.5), shadow=None, alpha=1 - 0.6 * (t * 12 - slot))
    st.put(J.rg_ring(), J.RG_RX0, J.RG_RY0, P_RG_RING, w=1240, anchor=(0.0, 0.0), shadow=(3, 4, 8, 0.35))
    st.put(J.rg_reflektor(), 640, -140, P_RG_SWIATLO, w=1150, anchor=(0.5, 0.0), shadow=None, alpha=0.55)
    if omiata > 0:
        st.put(J.rg_reflektor(), 640, -140, P_RG_SWIATLO + 0.0001, w=820, anchor=(0.5, 0.0), shadow=None, alpha=0.5 * omiata,
               rot=32 * math.sin(t * 2.6))
    uderz = max([max(0.0, 1 - abs(t - t0) / 0.07) for t0 in dzwon] + [0.0])  # młoteczek przy czaszy w chwili uderzenia
    bx, by = RG_DZWON
    st.put(J.rg_dzwon(), bx, by, P_RG_RING + 0.0002, w=70, anchor=(0.5, 0.5), rot=4 * math.sin(t * 60) * uderz, shadow=(2, 3, 4, 0.3))
    st.put(J.rg_mloteczek(), bx + 38, by + 32, P_RG_RING + 0.0003, w=56, anchor=(0.0, 0.5), rot=-138 + 25 * (1 - uderz), shadow=None)
    rampa_b(st, xs=(CX,))


# ---------- hala młyna w New Bedford, 1985 (koniec_mlyna) ----------

P_HK_TLO = P.lalki - 0.11  # tło: ściana z oknami, najdalsze rzędy pod płachtami
P_HK_R3 = P.lalki - 0.07  # dalszy rząd krosien pod płachtami
P_HK_R2 = P.lalki - 0.05  # bliższy rząd pod płachtami
P_HK_SMUGA = P.lalki - 0.04  # smugi światła z okien (z kurzem)
P_HK_R1 = P.lalki - 0.03  # ostatni pracujący rząd krosien
P_HK_SLUP = P.lalki - 0.012  # żeliwne słupy; na prawym rozdzielnia z dźwignią
HK_R3 = (560, 150, (-260, 0, 260, 520, 780, 1040, 1300, 1560))  # podstawa, szerokość, x
HK_R2 = (598, 190, (-300, 20, 340, 660, 980, 1300))
HK_R1 = (644, 230, (220, 520, 820))  # pracujące krosna; środkowe (520) — ostatnie
HK_LAMPY = ((P_HK_R3, 300, (0, 520, 1040)), (P_HK_R2, 340, (180, 820, 1300)), (P_HK_R1, 392, (220, 520, 820)))  # plan, y, x
HK_SMUGI = (-90, 380, 760)  # lewy górny róg smug (u góry przy oknach); środkowa pada na ostatnie krosno
HK_SLUPY = (40, 1110)
HK_SKRZ = (1140, 485, 120)  # rozdzielnia: środek, szerokość
HK_SWIATLO = (0.93, 0.97, 1.05)


def hk_kr_pkt(x, u, v, w=None):
    """Punkt arkusza krosna (u, v) w świecie dla krosna o środku arkusza x stojącego na podstawie rzędu HK_R1."""
    s = (w or HK_R1[1]) / J.HK_KR[0]
    return x + (u - J.HK_KR[0] / 2) * s, HK_R1[0] - (J.HK_KR[1] - v) * s


def hk_os():
    """Oś dźwigni wyłącznika w świecie."""
    cx, cy, ww = HK_SKRZ
    s = ww / 150
    return cx - 75 * s + J.HK_SKRZ_OS[0] * s, cy - 100 * s + J.HK_SKRZ_OS[1] * s


def hk_rot(pociag):
    """Obrót dźwigni: 0 — w górze po lewej (praca), 1 — w dole po lewej (wyłączone)."""
    return 225 - 90 * pociag


def hk_uchwyt(pociag):
    """Środek czerwonej rękojeści dźwigni w świecie."""
    ox, oy = hk_os()
    a = math.radians(hk_rot(pociag))
    d = 76 * HK_SKRZ[2] / 150 * 1.1
    return ox + d * math.cos(a), oy + d * math.sin(a)


def hk_sc(st, t, w, fazy=(0.0, 0.0, 0.0), lampy=(1.0, 1.0, 1.0), pociag=0.0, drzy=0.0, nitka_t0=None, smuga_k=0.0):
    """Hala młyna w New Bedford, 1985 (księga: „mlyn” — hala 1985, krosna pod płachtami, smugi światła; paleta zimna:
    wyblakła cegła, mleczne okna, szarozielone płachty, żeliwo; ciepłe tylko lampy nad ostatnim rzędem): tło z oknami,
    dwa rzędy krosien pod płachtami, smugi światła z wirującym kurzem, ostatni rząd pracujących krosien (fazy — przebyte
    cykle bidła każdego krosna: bidło bije, czółenko przelatuje, koło się kręci), lampy rzędami (lampy — jasność rzędów
    od dalszego), słupy i rozdzielnia z dźwignią (pociag 0..1), drzy — drżenie ostatniego krosna, nitka_t0 — od tej chwili
    z zębów płochy ostatniego krosna zwisa zerwana nitka; smuga_k — smuga światła na ostatnim krośnie jaśnieje (0..1)."""
    st.put(J.hk_tlo(), J.HK_X0, J.HK_Y0, P_HK_TLO, w=2400, anchor=(0.0, 0.0), shadow=None)
    for (yb, ww, xs), p in ((HK_R3, P_HK_R3), (HK_R2, P_HK_R2)):
        for i, x in enumerate(xs):
            st.put(J.hk_plachta(i % 3), x, yb, p, w=ww, anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.3))
    for (p, y, xs), b in zip(HK_LAMPY, lampy):
        for x in xs:
            plama(st, x - 1, -260, x + 1, y - 18, p - 0.0004, (40, 40, 42))
            st.put(J.hk_lampa(b > 0.5), x, y, p - 0.0003, w=60, anchor=(0.5, 0.5), shadow=None)
            if b > 0:
                st.put(J.hk_blask(), x, y + 8, p - 0.0002, w=110, anchor=(0.5, 0.5), shadow=None, alpha=0.8 * b)
    for j, x0 in enumerate(HK_SMUGI):
        st.put(J.hk_smuga(), x0, 150, P_HK_SMUGA, w=300, sy=0.66, anchor=(0.0, 0.0), shadow=None, alpha=0.42 + 0.33 * smuga_k * (j == 1))
        for n in range(9):  # kurz wiruje w smudze
            v = (0.05 * t + n * 0.137 + j * 0.31) % 1.0
            u = 0.25 + 0.5 * ((n * 0.618 + j * 0.2) % 1.0)
            xa, xb = x0 + lerp(20, 170, v) * 300 / 360, x0 + lerp(150, 340, v) * 300 / 360
            px = lerp(xa, xb, u) + 9 * math.cos(t * 1.6 + n * 2.1)
            py = 150 + v * 900 * 0.66 * 300 / 360 + 9 * math.sin(t * 1.6 + n * 2.1)
            st.put(J.hk_pylek(), px, py, P_HK_SMUGA + 0.0002, w=7, anchor=(0.5, 0.5), shadow=None, alpha=0.75 * math.sin(math.pi * v))
    yb, ww, xs = HK_R1
    s = ww / J.HK_KR[0]
    for i, (x, f) in enumerate(zip(xs, fazy)):
        dx, dr = (2.5 * math.sin(t * 47) * drzy, 1.2 * math.sin(t * 39) * drzy) if i == 1 else (0.0, 0.0)
        st.put(J.hk_krosno(), x + dx, yb, P_HK_R1, w=ww, anchor=(0.5, 1.0), rot=dr, shadow=(3, 4, 6, 0.3))
        kx, ky = hk_kr_pkt(x + dx, *J.HK_KR_KOLO)
        st.put(J.hk_kolo(), kx, ky, P_HK_R1 + 0.0003, w=64 * s, anchor=(0.5, 0.5), rot=180 * f, shadow=None)
        bx, by = hk_kr_pkt(x + dx, *J.HK_KR_BATAN)
        bij = 0.5 - 0.5 * math.cos(2 * math.pi * f)
        st.put(J.hk_batan(), bx, by + 10 * bij, P_HK_R1 + 0.0004, w=166 * s, anchor=(0.5, 0.5), rot=2.5 * bij * (1 if i % 2 else -1), shadow=None)
        u = f % 2.0
        tri = u if u < 1 else 2 - u
        cx, cy = hk_kr_pkt(x + dx, 104 - 62 + 124 * ease(tri), 186 - 70 * 1.6)
        st.put(J.hk_czolenko(), cx, cy, P_HK_R1 + 0.0002, w=48 * s, anchor=(0.5, 0.5), shadow=None)
        if i == 1 and nitka_t0 is not None and t >= nitka_t0:
            k = t - nitka_t0
            st.put(J.hk_nitka(), bx + 26 * s, by + 10 * bij + 9 * s, P_HK_R1 + 0.0005, h=150 * s * min(1.0, k / 0.12), anchor=(0.5, 0.0),
                   rot=26 * math.exp(-2.2 * k) * math.sin(k * 7) - 4, shadow=None)
    if smuga_k > 0:  # dzienne światło kładzie się na ostatnim krośnie (ta sama smuga, przed krosnem)
        st.put(J.hk_smuga(), HK_SMUGI[1], 150, P_HK_R1 + 0.0008, w=300, sy=0.66, anchor=(0.0, 0.0), shadow=None, alpha=0.3 * smuga_k)
    b1 = lampy[2]
    if b1 > 0:
        for x in xs:
            st.put(J.hk_blask(), x, yb + 22, P_HK_R1 + 0.001, w=300, sy=0.5, anchor=(0.5, 0.5), shadow=None, alpha=0.5 * b1)
    for x in HK_SLUPY:
        st.put(J.hk_slup(), x, STOPY, P_HK_SLUP, h=900, anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.3))
    cx, cy, ww = HK_SKRZ
    st.put(J.hk_skrzynka(), cx, cy, P_HK_SLUP + 0.0005, w=ww, anchor=(0.5, 0.5), shadow=(3, 4, 6, 0.35))
    ox, oy = hk_os()
    st.put(J.hk_dzwignia(), ox, oy, P_HK_SLUP + 0.0008, w=90 * ww / 150 * 1.1, anchor=(4 / 90, 0.5), rot=hk_rot(pociag), shadow=(2, 3, 4, 0.3))
    rampa_b(st, xs=(CX,))


# ---------- akt III–IV: gabinet Warrena w Omaha (1988: cola88, cwierc; ten sam gabinet w 2006 i 2026) ----------
P_GW = P.lalki - 0.06  # ściana gabinetu
P_GW_WIDOK = P_GW - 0.03  # miasto za oknem
P_GW_KORYTARZ = P_GW - 0.012  # korytarz za drzwiami
P_GW_PROG = P_GW - 0.006  # lalki w progu: za ścianą, przed korytarzem
P_GW_SKRZ = P_GW - 0.004  # skrzydło drzwi w otworze
P_GW_FOTEL = P.lalki - 0.03  # fotel za Warrenem
P_GW_ZA = P.lalki - 0.02  # rząd Warrena za biurkiem
P_GW_BIURKO = P.lalki - 0.01  # biurko (przed nim, na planie lalek, staje gość)
P_GW_TICKER = P.lalki - 0.007  # postument z tickerem z lewej od biurka: przed biurkiem (taśma kładzie się na blat), za gościem
GW_BIURKO_X = 940  # środek biurka (lewy koniec 440, prawy za kadrem)
GW_BLAT_Y = STOPY - J.GW_BIURKO[1] + 6  # linia, na której stoją rzeczy na blacie
GW_FOTEL_X = 700  # fotel i Warren za biurkiem
GW_SIEDZ = STOPY - J.GW_FOTEL[1] + 220  # siedzisko fotela
GW_TELEFON_X = 832
GW_TICKER_X = 340
GW_TICKER_Y = STOPY - J.GW_POSTUMENT[1]  # spód tickera = wierzch postumentu
GW_SZCZ = (GW_TICKER_X - J.GW_TICKER[0] / 2 + J.GW_TICKER_SZCZ[0], GW_TICKER_Y - J.GW_TICKER[1] + J.GW_TICKER_SZCZ[1])
GW_KOLO = (GW_TICKER_X - J.GW_TICKER[0] / 2 + J.GW_TICKER_KOLO[0], GW_TICKER_Y - J.GW_TICKER[1] + J.GW_TICKER_KOLO[1])
GW_CHMURY = ((0, 900, 150, 14.0), (1, 1080, 210, 9.0), (2, 760, 250, 11.0))  # (wzór, x startu, y, px/s)


def gw_tasma(st, t, dl, rot, kolo_v=1.0):
    """Taśma tickera: wysunięty kawałek długości dl (czoło — pierwsze notowania — z prawej) wychodzi ze szczeliny pod kątem
    rot (° w dół); ogon chowa się za podstawą tickera. Koło z czcionkami pod kloszem obraca się z prędkością kolo_v."""
    sx, sy = GW_SZCZ
    n = int(max(8, dl + 24) // 8 * 8)
    a = math.radians(rot)
    st.put(J.gw_tasma(n), sx - 24 * math.cos(a), sy - 24 * math.sin(a), P_GW_TICKER + 0.0004, w=n, anchor=(0.0, 0.5), rot=rot,
           shadow=(2, 3, 3, 0.25))


def gw_ticker(st, t, kolo_obr=0.0):
    """Postument, ticker pod kloszem i koło z czcionkami (kolo_obr — przebyte obroty; ticker stuka skokami)."""
    st.put(J.gw_postument(), GW_TICKER_X, STOPY, P_GW_TICKER, w=J.GW_POSTUMENT[0], anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.3))
    st.put(J.gw_ticker(), GW_TICKER_X, GW_TICKER_Y, P_GW_TICKER + 0.0006, w=J.GW_TICKER[0], anchor=(0.5, 1.0), shadow=(2, 3, 4, 0.3))
    st.put(J.gw_kolo(), GW_KOLO[0], GW_KOLO[1], P_GW_TICKER + 0.0007, w=40, anchor=(0.5, 0.5), rot=360 * kolo_obr, shadow=None)
    st.put(J.gw_klosz(), GW_TICKER_X, GW_TICKER_Y - J.GW_TICKER[1] + 124, P_GW_TICKER + 0.0008, w=104, anchor=(0.5, 1.0), shadow=None)


def gw_sc(st, t, w, drzwi_k=0.0, pora="dzien", dyplom=True):
    """Gabinet Warrena w Omaha (księga: „biuro88”; paleta: szałwiowa tapeta w pasy, miodowy dąb, orzech, koniakowa skóra,
    mosiądz, czerwień proporczyka): z lewej drzwi na korytarz (drzwi_k 0..1 — skrzydło otwiera się na zawiasie z lewej),
    na ścianie dyplom kursu w orzechowej ramie i czerwony proporczyk z Nebraski, z prawej okno na Omahę — od 1. klatki
    płyną za nim chmury. Ticker, meble, rekwizyty i lalki stawia ujęcie (gw_ticker, gw_meble)."""
    o0, p0, o1, p1 = J.GW_OKNO
    st.put(J.gw_widok(pora), (o0 + o1) / 2, (p0 + p1) / 2 + 30, P_GW_WIDOK, w=520, anchor=(0.5, 0.5), shadow=None)
    for i, x0, y, v in GW_CHMURY:
        x = (x0 + v * t - 700) % 560 + 700
        st.put(J.gw_chmura(i), x, y, P_GW_WIDOK + 0.001, w=150 - 20 * i, anchor=(0.5, 0.5), shadow=None)
    d0, e0, d1, e1 = J.GW_DRZWI
    plama(st, d0 - 4, e0 - 4, d1 + 4, e1, P_GW_KORYTARZ, (204, 196, 176))  # korytarz: jasne światło jarzeniówek
    plama(st, d0 - 4, e1 - 64, d1 + 4, e1, P_GW_KORYTARZ + 0.0002, (132, 112, 96))  # wykładzina korytarza
    plama(st, d0 - 4, e1 - 70, d1 + 4, e1 - 64, P_GW_KORYTARZ + 0.0003, (236, 230, 214))  # listwa
    plama(st, d0 + 52, e0 + 70, d1 - 36, e0 + 150, P_GW_KORYTARZ + 0.0003, (150, 160, 140))  # oprawiona rycina na ścianie korytarza
    plama(st, d0 + 58, e0 + 76, d1 - 42, e0 + 144, P_GW_KORYTARZ + 0.0004, (226, 222, 204))
    st.put(J.gw_sciana(), J.GW_X0, J.GW_Y0, P_GW, w=2000, anchor=(0.0, 0.0), shadow=None)
    st.put(J.gw_okno(), o0, p0, P_GW + 0.001, w=o1 - o0, anchor=(0.0, 0.0), shadow=(2, 3, 4, 0.3))
    if dyplom:
        st.put(J.dyplom_kursu(), *J.GW_DYPLOM, P_GW + 0.001, w=88, anchor=(0.5, 0.5), shadow=(1, 2, 2, 0.25))
    st.put(J.gw_proporzec(), 548, 196, P_GW + 0.001, w=210, anchor=(0.0, 0.5), rot=4, shadow=(2, 3, 3, 0.3))
    k = ease(clamp(drzwi_k))
    st.put(J.gw_drzwi(), d0, e1, P_GW_SKRZ, w=(d1 - d0), sx=max(0.08, 1 - 0.92 * k), anchor=(0.0, 1.0), shadow=(3, 4, 6, 0.3))
    rampa_b(st)



# ---------- akt III: ulica z dwoma sklepami naprzeciw siebie, Omaha 1989–1992 (naprzeciwko, kupil_tez) ----------
P_UM = P.lalki - 0.06  # fasady obu sklepów
P_UM_NIEBO = P_UM - 0.08
P_UM_ULICA = P_UM - 0.01  # ulica w głąb (ściany boczne wchodzą pod fasady)
P_UM_WNETRZE = P_UM - 0.009  # salon za drzwiami
P_UM_AUTA = P_UM - 0.007
P_UM_PROG = P_UM - 0.005  # lalki w progu salonu: za skrzydłem
P_UM_SKRZ = P_UM - 0.003  # skrzydło drzwi salonu w otworze
P_UM_SZYLD = P_UM - 0.002  # szyld „MRS. B'S” za attyką sklepu naprzeciwko
UM_SZYLD_X = 1236
UM_SZYLD_Y = (J.UM_P_DACH + 8, 90)  # górna krawędź tablicy: schowana za attyką → wysunięta
UM_RUCH = ((0, False, 0.0, 4.2), (2, True, 1.6, 4.8), (1, False, 2.9, 4.2), (3, True, 4.1, 4.8))  # (wzór, przodem?, faza, s przejazdu)


def um_auta(st, t):
    """Auta na ulicy w głąb od 1. klatki: od tyłu prawym pasem odjeżdżają do słońca, przodem lewym pasem nadjeżdżają
    i znikają za rampą. Skala z odległości (wysokość na ziemi), daleko bledną w mgiełce."""
    vx, vy = J.UM_VP
    for v, przod, faza, dur in UM_RUCH:
        s = ((t + faza) % (2 * dur)) / dur  # co drugi przejazd pas jest pusty (ruch nie jest taśmą)
        if s > 1.0:
            continue
        if przod:
            s = 1.0 - s
        y = vy + (850 - vy) / (1 + 9 * s)
        f = (y - vy) / (720 - vy)
        if f < 0.16:
            continue
        x = vx + (-60 if przod else 60) * f
        w = 104 * f
        st.put(J.um_auto(v, przod), x, y, P_UM_AUTA + 0.0001 * f, w=w, anchor=(0.5, 1.0), shadow=None, alpha=min(1.0, (f - 0.16) / 0.12))


def um_szyld_1937(st, t, uderzenie_t=None):
    """Szyld „SINCE 1937” wisi na dwóch łańcuszkach pod gzymsem salonu i kołysze się od 1. klatki; po trzaśnięciu drzwiami
    (uderzenie_t) bije mocniej i gaśnie."""
    x, y = J.UM_SZYLD_L
    rot = 3.0 * math.sin(t * 2.2)
    if uderzenie_t is not None and t >= uderzenie_t:
        d = t - uderzenie_t
        rot += 16 * math.exp(-d * 2.6) * math.sin(d * 13)
    a = math.radians(rot)
    for dx in (-51, 51):
        ex, ey = x + dx * math.cos(a) - 8 * math.sin(a) * 0, y + 24 + dx * math.sin(a)
        st.line([(x + dx, y), (ex, ey)], P_UM + 0.001, 2.5, (58, 50, 46), 1.0, z=0)
    st.put(J.um_szyld_1937(), x, y + 16, P_UM + 0.0012, w=150, anchor=(0.5, 0.0), rot=rot, shadow=(2, 3, 4, 0.3))


def um_sc(st, t, w, drzwi_k=0.0, szyld_k=0.0, swiatlo=0.0, kartka=1.0, uderzenie_t=None):
    """Ulica z dwoma sklepami naprzeciw siebie (księga: „ulica_meble”; paleta złotej godziny): z lewej salon meblowy
    z czerwonej cegły z tablicą „FURNITURE MART” na dachu i wiszącym szyldem „SINCE 1937” nad drzwiami (drzwi_k 0..1 —
    skrzydło na zawiasie z prawej otwiera się), z prawej kremowy sklep z morską markizą — pusty lokal z kartką „FOR RENT”
    (kartka 0..1), szyld „MRS. B'S” wysuwa się zza attyki (szyld_k 0..1), witryny się zapalają (swiatlo 0..1). Między nimi
    ulica w głąb, nisko słońce, auta jeżdżą od 1. klatki."""
    st.put(J.um_niebo(), 640 - 1300, -300, P_UM_NIEBO, w=2600, anchor=(0.0, 0.0), shadow=None)
    st.put(J.um_ulica(), J.UM_ULICA_X0, J.UM_ULICA_Y0, P_UM_ULICA, w=400, anchor=(0.0, 0.0), shadow=None)
    um_auta(st, t)
    d0, e0, d1, e1 = J.UM_DRZWI_L
    plama(st, d0 - 4, e0 - 4, d1 + 4, e1, P_UM_WNETRZE, (240, 214, 168))  # salon: ciepłe światło lamp
    plama(st, d0 - 4, e1 - 50, d1 + 4, e1, P_UM_WNETRZE + 0.0002, (150, 96, 70))  # dywan
    plama(st, d0 + 20, e1 - 130, d1 - 50, e1 - 70, P_UM_WNETRZE + 0.0003, (96, 120, 150))  # kanapa w głębi
    plama(st, d0 + 20, e1 - 150, d1 - 50, e1 - 126, P_UM_WNETRZE + 0.0004, (80, 104, 134))
    k = ease(clamp(drzwi_k))
    st.put(J.um_drzwi_l(), d1, e1, P_UM_SKRZ, w=(d1 - d0), sx=max(0.08, 1 - 0.92 * k), anchor=(1.0, 1.0), shadow=(3, 4, 6, 0.3))
    ys = lerp(UM_SZYLD_Y[0], UM_SZYLD_Y[1], ease(clamp(szyld_k)))
    if szyld_k > 0:
        kol = math.sin(t * 2.6) * 1.6 * clamp(szyld_k * 2)
        st.put(J.um_szyld_mrsb(), UM_SZYLD_X, ys, P_UM_SZYLD, w=340, anchor=(0.5, 0.0), rot=kol, shadow=(3, 4, 6, 0.3))
    st.put(J.um_fasada_l(), J.UM_L[0], J.UM_L_Y0, P_UM, w=J.UM_L[1] - J.UM_L[0], anchor=(0.0, 0.0), shadow=None)
    st.put(J.um_fasada_p(), J.UM_P[0], J.UM_P_Y0, P_UM, w=J.UM_P[1] - J.UM_P[0], anchor=(0.0, 0.0), shadow=None)
    if swiatlo > 0:  # witryny się zapalają: ciepłe światło, w nim sylwetki kanap i lamp
        s_ = clamp(swiatlo)
        for x0, y0, x1, y1 in J.UM_OKNA_P:
            plama(st, x0, y0, x1, y1, P_UM + 0.0005, (255, 214, 140), alpha=0.62 * s_)
            for xs in range(int(x0) + 14, int(x1) - 90, 128):
                plama(st, xs, y1 - 58, xs + 92, y1 - 8, P_UM + 0.0006, (120, 70, 52), alpha=0.8 * s_)
                plama(st, xs + 4, y1 - 82, xs + 88, y1 - 54, P_UM + 0.0006, (104, 60, 46), alpha=0.8 * s_)
            if x1 - x0 > 200:
                plama(st, x1 - 60, y0 + 40, x1 - 26, y0 + 70, P_UM + 0.0006, (255, 240, 200), alpha=s_)
                plama(st, x1 - 45, y0 + 70, x1 - 41, y1 - 8, P_UM + 0.0006, (90, 70, 60), alpha=s_)
    if kartka > 0:
        st.put(J.um_kartka(), 1286, 420, P_UM + 0.0008, w=120, anchor=(0.5, 0.5), rot=-3, shadow=(1, 2, 3, 0.3), alpha=clamp(kartka))
    um_szyld_1937(st, t, uderzenie_t)
    rampa_b(st, xs=(CX, CX + 1600))


# ---------- hala zgromadzenia akcjonariuszy, Omaha od 1996 (oracle, tysiace; pusta sala 2023: krzeslo, architekt) ----------
# Trybuny z tłumem (z lewej) stoją głęboko za sceną; śliwkowa kotara sceny (od HA_KOT_X0 w prawo) zasłania trybuny za
# stołem. Stół, fotele i mikrofony stawia ujęcie (ujecia_b.hala), bo stół ma własny rząd przed lalkami. Czerwony chodnik
# leży na rampie, jak dywan spod drzwi GEICO (łącznik „geico96” → „oracle”).

P_HA_TLO = P.lalki - 0.12
P_HA_TLUM = P.lalki - 0.10  # najdalszy rząd widzów (bliższe co 0.006)
P_HA_KOT = P.lalki - 0.05  # kotara sceny
P_HA_ZEGAR = P_HA_KOT + 0.002
P_HA_SZYLD = P_HA_KOT + 0.006  # tabliczka „ORACLE OF OMAHA” wisi przed kotarą
HA_ZEGAR = (1360, 214)  # środek zegara na kotarze (nad Mungerem)
HA_SZYLD = (1000, 196)  # punkt zawieszenia tabliczki „ORACLE OF OMAHA” (nad stołem)
HA_CHODNIK = (-700, 790)  # czerwony chodnik na rampie: od lewej kulisy do skraju sceny


def ha_zegar(st, minuty, p=P_HA_ZEGAR, alpha=1.0):
    """Zegar na kotarze: tarcza i wskazówki (minuty — od północy; po »hours« pędzą)."""
    zx, zy = HA_ZEGAR
    r = J.HA_ZEGAR_R
    st.put(J.ha_zegar(), zx, zy, p, w=2 * r + 12, anchor=(0.5, 0.5), shadow=(3, 4, 6, 0.35), alpha=alpha)
    for dl, kat, sz in ((r * 0.5, 2 * math.pi * minuty / 720, 5.0), (r * 0.78, 2 * math.pi * minuty / 60, 3.0)):
        st.line([(zx, zy), (zx + dl * math.sin(kat), zy - dl * math.cos(kat))], p + 0.0003, width=sz, color=(34, 30, 28), alpha=alpha)


def hala_sc(st, t, w, tlum=1.0, flesze=1.0, swiatlo=1.0, chodnik=True, minuty=600.0, fala=1.0):
    """Hala zgromadzenia akcjonariuszy w Omaha (księga: „hala”; paleta: miodowe trybuny pod czekoladowym sufitem, tłum
    w pełnym świetle i żywych barwach, śliwkowa kotara ze złotą frędzlą, biały obrus, czerwony chodnik): tło z kratownicą
    i lampami, pięć rzędów widzów na trybunach — po rzędach od 1. klatki idzie fala (fala 0..1), w tłumie błyskają flesze
    (flesze — ile na klatkę), kotara sceny z zegarem (minuty), snop światła na stół; czerwony chodnik na rampie.
    tlum 0..1 — ile rzędów siedzi (pusta sala 2023: 0); swiatlo < 1 — półmrok pustej sali (kotara ciemna)."""
    ciemno = swiatlo < 0.7
    tn = None if not ciemno else (0.42, 0.4, 0.48)
    tt = (0.8, 0.78, 0.76) if not ciemno else tn  # tłum odrobinę przygaszony: lalki na scenie i na chodniku mają odstawać
    st.put(J.ha_tlo(), J.HA_X0, J.HA_Y0, P_HA_TLO, w=2600, anchor=(0.0, 0.0), shadow=None, tint=tn)
    for j in range(5):
        if tlum < (j + 1) / 5 - 1e-6:
            continue
        p = P_HA_TLUM + 0.006 * j
        for i in range(7):
            xs = -620 + 300 * i + 60 * j
            f = fala * max(0.0, math.sin(t * 3.2 - xs / 200.0 - j * 0.7)) ** 2
            st.put(J.ha_tlum(j, i), xs, 356 + 60 * j - 10 * f + 1.5 * math.sin(t * 2.6 + i + j), p, w=300, anchor=(0.0, 1.0), shadow=None, tint=tt)
    slot = int(t * 12)
    r = random.Random(slot * 11 + 5)
    for _ in range(max(0, int(round(2 * flesze + r.random() - 0.5)))):
        x, y = r.uniform(-560, 660), r.uniform(290, 580)
        st.put(J.rg_flesz(), x, y, P_HA_TLUM + 0.03, h=r.uniform(40, 62), anchor=(0.5, 0.5), shadow=None, alpha=1 - 0.6 * (t * 12 - slot))
    st.put(J.ha_kotara(ciemno), J.HA_KOT_X0, J.HA_Y0, P_HA_KOT, w=1000, anchor=(0.0, 0.0), shadow=(6, 0, 10, 0.4))
    ha_zegar(st, minuty, alpha=1.0 if not ciemno else 0.55)
    if not ciemno:  # snop światła na stół
        st.put(J.glow(), 1010, 470, P_HA_KOT + 0.003, w=760, anchor=(0.5, 0.5), mode="add", alpha=0.22 * swiatlo, shadow=None,
               tint=(1.0, 0.9, 0.7))
    if chodnik:
        x0, x1 = HA_CHODNIK
        dw = 600 * 30 / 26
        st.put(J.dywan_pas(), x0, RAMPA + 2, P.rampa + 0.0004, h=30, anchor=(0.0, 0.0), sx=(x1 - x0) / dw, shadow=(0, 2, 3, 0.3))
    rampa_b(st, xs=(CX,))
