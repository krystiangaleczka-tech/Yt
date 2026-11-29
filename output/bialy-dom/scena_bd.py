"""Świat Shortsa „USA vs Great Britain — When the White House Burned”: czas i słowa lektora, kamera w pionowym otworze,
lalki na patyczkach i na nitkach, zawieszki, mapa i dekoracje. Lalka i jej biomechanika jak w „Grunwaldzie” (ten sam
układ arkusza lalki), bez koni.
"""
import math
import random
import re

from papier import Cam, back, clamp, ease, ease_out, noise, settle  # noqa: F401
import zestaw_bd as J
from zestaw_bd import OTWOR, P, SRODEK, Z0, mp

KWESTIA = {"klucz": None, "start": 0.0, "dl": 0.0, "txt": "", "slowa": None}  # ustawia render przed rysowaniem ujęcia


def lerp(a, b, k):
    return a + (b - a) * k


def pr(t, a, d):
    """Postęp 0..1 wydarzenia, które zaczyna się w chwili a i trwa d sekund."""
    return clamp((t - a) / d)


def sl(slowo, n=0, koniec=False):
    """Chwila (od początku ujęcia), w której lektor mówi słowo zawierające `slowo` (n-te wystąpienie): z prawdziwego
    nagrania (znaczniki słów Whispera, KWESTIA["slowa"]) albo — zanim powstanie — z długości kwestii proporcjonalnie do liter."""
    k = KWESTIA
    if k["slowa"]:
        hits = [w for w in k["slowa"] if slowo.lower() in w[0].lower()]
        if len(hits) > n:
            return k["start"] + (hits[n][2] if koniec else hits[n][1])
    txt = k["txt"]
    pos = [m.start() for m in re.finditer(re.escape(slowo), txt, re.I)]
    if len(pos) <= n:
        raise KeyError(f"{k['klucz']}: brak słowa {slowo!r} w kwestii")
    i = pos[n] + (len(slowo) if koniec else 0)
    return k["start"] + k["dl"] * i / max(1, len(txt))


def po_kw(d=0.0):
    """Chwila tuż po końcu kwestii (+ d s): tu stoi gag w pauzie (Humor)."""
    return KWESTIA["start"] + KWESTIA["dl"] + d


def kam(st, t, T, x, y, m, pf=0.8, drift=1.0, side=1, truck=0.6, x1=None, y1=None, m1=None, ease_fn=ease, dx0=0.0, dy0=0.0):
    """Kamera: punkt (x, y) planu pf w środku otworu sceny; jazda (x→x1, y→y1, m→m1) przez całe ujęcie, lekkie pływanie
    z ręki i wózek bokiem (paralaksa)."""
    k = ease_fn(clamp(t / max(T, 0.1)))
    xx = lerp(x, x1 if x1 is not None else x, k)
    yy = lerp(y, y1 if y1 is not None else y, k)
    mm = math.exp(lerp(math.log(m), math.log(m1 if m1 is not None else m), k))
    # środek otworu jest wyżej niż środek kadru: punkt patrzenia przesunięty tak, żeby (x, y) wypadł w SRODEK otworu
    yy += (J.CY - SRODEK[1]) / mm
    slide = side * 18 * drift * (k - 0.5) / max(1.0, mm ** 0.5)
    st.cam = Cam(xx, yy, mm, pf, None, truck, dx=slide + 5 * drift * noise(t, 91, 0.12) + dx0, dy=1.2 * drift * noise(t, 92, 0.19) + dy0,
                 trucky=0.0)
    st.focus = pf


def swiatlo(st, t, grade=(1.0, 1.0, 1.0), dim=1.0):
    st.grade = grade
    st.dim = dim * (1 + 0.012 * noise(t, 5, 5.0))


# ---------- lalki ----------

def _off(du, dv, rot):
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return c * du - s * dv, s * du + c * dv


OCZY = ((137, 124), (171, 122))
CZUBEK_GLOWY = (152, 70)


def lalka(st, t, key, x, y, h=120, p=None, k=1.0, flip=1.0, lean=0.0, sink=0.0, lift=0.0, rece=(0.0, 0.0), tint=None, trzyma=None,
          trzyma_tyl=None, seed=None, hop=0.0, alpha=1.0, shadow=True, blur=None, gwiazdki=0.0, kleczy=False, zjazd=None, z=0.0,
          siedzi=False, bez_nakrycia=False):
    """Lalka na patyczku: (x, y) — stopy; wysuwa się od dołu (k 0..1, zza tego, co stoi bliżej) albo zjeżdża na nitce z góry
    (zjazd 0..1, zamiast k), opada (sink), obraca się (flip 1 w prawo, -1 w lewo), pochyla (lean). trzyma = (wycinek,
    wysokość, kotwica, obrót, za_ręką) w przedniej dłoni, trzyma_tyl — w tylnej. Zwraca położenie przedniej dłoni."""
    seed = sum(map(ord, key)) if seed is None else seed
    if (k <= 0 and zjazd is None) or sink >= 1 or (zjazd is not None and zjazd <= 0):
        return None
    f = J.figura(key)
    p = P.lalki if p is None else p
    sc = h / f.wys
    if zjazd is not None:
        yy = y - (1 - back(zjazd, 1.1)) * (h * 2.4 + 300) + ease(sink) * h * 1.12 - lift - abs(math.sin(x / 26.0)) * hop
        rot0 = settle((zjazd - 0.7) / 0.3 if zjazd < 1 else 0, 2, 4)
        top = yy - f.wys * sc - 4
        st.line([(x, -300), (x, top)], p, width=1.1, color=(70, 56, 44), alpha=0.7 * (1 - pr(zjazd, 0.999, 0.001) * 0), z=z - 0.5)
    else:
        yy = y + (1 - back(k, 1.2)) * h * 1.1 + ease(sink) * h * 1.12 - lift - abs(math.sin(x / 26.0)) * hop
        rot0 = settle((k - 0.75) / 0.25 if k < 1 else 0, 1.5, 3)
    rot = 0.5 * noise(t, seed, 0.45) + lean + rot0
    flip = math.copysign(max(abs(flip), 0.035), flip)
    af = (f.cw / 2, f.stopa)
    ax, ay = af[0] / f.cw, af[1] / f.ch
    out = None
    kw = dict(tint=tint, alpha=alpha, shadow=shadow, blur=blur)
    for name, ang in (("tyl", rece[1]), ("przod", rece[0])):
        bx, by = f.bark[name]
        dx, dy = _off((bx - af[0]) * sc * flip, (by - af[1]) * sc, rot)
        sx_, sy_ = x + dx, yy + dy
        arot = rot - flip * ang
        zz = z + (-0.05 if name == "tyl" else 0.05)
        st.put(f.arm, sx_, sy_, p, h=f.ah * sc, anchor=(f.zawias[0] / f.aw, f.zawias[1] / f.ah), rot=arot, sx=flip, z=zz, **kw)
        hx, hy = _off(0, f.dlon * sc, arot)
        if name == "przod":
            out = (sx_ + hx, sy_ + hy, arot)
        elif trzyma_tyl:
            spr_, ph_, anc_, orot_, follow_ = trzyma_tyl[:5]
            st.put(spr_, sx_ + hx, sy_ + hy, p, h=ph_, anchor=anc_, rot=(arot if follow_ else rot) + orot_ * flip, sx=flip, z=zz + 0.004, **kw)
    st.put(f.siedzi if siedzi else f.bez_glowy if bez_nakrycia else f.body, x, yy, p, h=f.ch * sc, anchor=(ax, ay), rot=rot, sx=flip, z=z, **kw)
    kk = f.s["szer"]
    na_ark = lambda u, v: _off((f.cw / 2 + (u - 150) * kk - af[0]) * sc * flip, (v - af[1]) * sc, rot)
    if gwiazdki > 0:
        cx_, cy_ = na_ark(*CZUBEK_GLOWY)
        for n in range(4):
            a = t * 6.0 + n * math.pi / 2
            st.put(Z0.prop("gwiazdka"), x + cx_ + math.cos(a) * 70 * sc, yy + cy_ - 18 * sc + math.sin(a) * 16 * sc, p,
                   h=30 * sc * gwiazdki, anchor=(0.5, 0.5), rot=t * 200 + n * 40, shadow=(2, 3, 3, 0.35), z=z + (0.09 if math.sin(a) > 0 else -0.09))
    if trzyma and out:
        spr, ph, anc, orot, follow = trzyma[:5]
        zz = trzyma[5] if len(trzyma) > 5 else 0.08
        st.put(spr, out[0], out[1], p, h=ph, anchor=anc, rot=(out[2] if follow else rot) + orot * flip, sx=flip, z=z + zz, **kw)
    return out


def glowa(key, x, y, h, flip=1.0):
    """Czubek głowy lalki w kadrze (do zawieszek nad postacią i kropli potu)."""
    f = J.figura(key)
    sc = h / f.wys
    kk = f.s["szer"]
    return x + (f.cw / 2 + (CZUBEK_GLOWY[0] - 150) * kk - f.cw / 2) * sc * flip, y - (f.stopa - CZUBEK_GLOWY[1]) * sc


# ---------- znaki teatru ----------

ZNAKI = set()  # (klucz ujęcia, chwila, napis) każdej tabliczki — efekty_bd.py daje każdej dźwięk (podsłuch ujęć)


def zawieszka(st, t, txt, x, y, t0, dur=99.0, p=None, size=40, seed=None, kolor=(240, 226, 194), farba=(48, 30, 24), h=None, drop=420):
    """Tabliczka na nitce (słownik znaków 1.20): zjeżdża w t0, po dur s odjeżdża w górę; (x, y) — środek górnej krawędzi."""
    ZNAKI.add((KWESTIA["klucz"], round(t0, 3), txt))
    k = pr(t, t0, 0.8) * (1 - pr(t, t0 + dur, 0.5))
    if k <= 0:
        return
    # tabliczki dwa razy większe, z dwa razy większym tekstem (reżyser 29.11: „tabliczki na nitce muszą być 2× większe
    # z 2× większym tekstem”); zbyt długa zmniejsza się do szerokości sceny
    size2 = size * 2
    spr = J.tag(txt, size2, kolor, farba)
    p = P.rekwizyty + 0.03 if p is None else p
    hh = h * 2 if h else size2 * 1.7 * 0.62
    # na ekranie tabliczka ma tę samą wielkość przy każdym powiększeniu kamery (na mapie m do 2,4 — tabliczki wychodziły
    # za kadr), a za długa zmniejsza się do szerokości sceny na ekranie
    g = st.cam.mag(p) or 1.0
    hh *= min(1.0, 1.3 / g)
    if hh * spr.w / spr.h * g > 600:
        hh = 600 / (spr.w / spr.h * g)
    x, y = w_otworze(st, x, y, p, hh * spr.w / spr.h, hh)
    Z0.hang(st, spr, x, y, p, k, t, seed or 90 + len(txt), drop=drop, sway=1.4, h=hh, shadow=(4, 6, 6, 0.4))


def w_otworze(st, x, y, p, szer, wys, m=14):
    """Punkt zawieszenia przesunięty tak, żeby cała tabliczka była w otworze sceny przy kamerze tego ujęcia: pod frędzlą
    lambrekinu (y ekranu ≥ 156) i z dala od bocznych pilastrów (Szamil 28.11: zawieszki uciekały za krawędź kadru)."""
    cam = st.cam
    a0, ax, ay = cam.screen(0, 0, p), cam.screen(1, 0, p), cam.screen(0, 1, p)
    kx, ky = ax[0] - a0[0], ay[1] - a0[1]
    sw = lambda sx: (sx - a0[0]) / kx
    sh = lambda sy: (sy - a0[1]) / ky
    y = max(y, sh(156))
    y = min(y, sh(OTWOR[3] - 20) - wys)
    lo, hi = sw(OTWOR[0] + m) + szer / 2, sw(OTWOR[2] - m) - szer / 2
    if lo < hi:
        x = min(max(x, lo), hi)
    return x, y


def blysk(st, x, y, p, t, t0, r=160, kolor=(1.0, 0.95, 0.8), dl=0.18):
    if t0 <= t < t0 + dl:
        st.put(J.glow(), x, y, p, w=r, anchor=(0.5, 0.5), mode="add", alpha=0.9 * (1 - (t - t0) / dl), shadow=None, tint=kolor)


def koniec(dlon, dl, kotwica_y, rot):
    """Koniec trzymanego rekwizytu (np. głowica pochodni, grot muszkietu): dłoń (x, y), długość rekwizytu w kadrze
    wzorcowym, kotwica chwytu (ułamek wysokości od góry) i obrót. Rekwizyt stoi pionowo, górą do góry."""
    x, y = dlon[0], dlon[1]
    d = dl * kotwica_y
    a = math.radians(rot)
    return x + d * math.sin(a), y - d * math.cos(a)


# ---------- mapa ----------

def mapa(st, t, napisy=()):
    """Papierowa mapa: morze, a na nim jeden sklejony arkusz (USA, Kanada Brytyjska, jeziora, rzeki, nazwy — zestaw_bd.mapa_obraz).
    napisy = [(tekst, dł., szer., rozmiar)]."""
    x0, y0 = J.MAPA_XY
    w = J.MAPA_W * J.MAPA_S
    st.put(J.morze(), x0 - 220, y0 - 220, P.mapa - 0.03, w=w + 440, anchor=(0, 0), shadow=None)
    st.put(J.mapa_obraz(tuple(tuple(x) for x in napisy)), x0, y0, P.mapa - 0.01, w=w, anchor=(0, 0), shadow=(2, 3, 4, 0.3))


NAPISY_MAPY = [("UNITED STATES", -78.4, 40.2, 88), ("CANADA", -77.6, 45.7, 120), ("(BRITISH)", -77.6, 45.05, 56),
               ("LAKE ERIE", -81.3, 42.15, 44), ("LAKE ONTARIO", -77.75, 43.62, 38), ("ATLANTIC", -71.2, 38.6, 64)]


def chmury_przod(st, t, k=1.0):
    """Przedplan: dwie papierowe chmury na nitkach blisko kamery (nieostre) — paralaksa nad mapą."""
    for i, (x, y, w_) in enumerate(((60, 100, 260), (640, 150, 230))):
        Z0.hang(st, J.chmura(i), x + 8 * noise(t, 40 + i, 0.1), y, 0.93 + 0.01 * i,
                k, t, 41 + i, w=w_, sway=0.6, strings=(0.3, 0.7), blur=3.0, shadow=(8, 12, 14, 0.25))


def przod(st, t, kolor=(110, 128, 66), k=1.0, tint=None):
    """Przedplan: niski pas trawy tuż przed rampą (blisko kamery, nieostry) — chowa stopy lalek, nie zasłania sceny."""
    Z0.rise(st, J.wzgorze(21, kolor, w=1600, h=160, base=34, amp=10), J.CX, 1010, 0.9, k, t, 22, w=1600,
            anchor=(0.5, 1.0), wob=0, lift=160, blur=2.0, tint=tint, shadow=(0, -6, 10, 0.4))


def wysun(st, spr, x, y, p, k=1.0, t=0.0, seed=1, lift=None, wob=0.5, rot=0.0, **kw):
    """Jak zestaw.rise (wycinek wysuwany od dołu na patyczku), z własnym obrotem `rot`."""
    if k <= 0:
        return
    hh = kw.get("h") or kw["w"] * spr.h / spr.w
    lift = lift if lift is not None else hh * 1.08
    yy = y + (1 - back(k, 1.3)) * lift
    r = settle((k - 0.75) / 0.25 if k < 1 else 0, 1.5, 2.5) + wob * noise(t, seed, 0.5) + rot
    st.put(spr, x, yy, p, rot=r, **kw)


# ---------- ogień, dym, deszcz, niebo nocą ----------

def ogien(st, t, x, y, p, k=1.0, h=120, seed=0, z=0.0, n=3, szer=60, alpha=1.0):
    """Kępa płomieni (migotanie: warianty kształtu co 0,12 s, kołysanie, wzrost z k). (x, y) — podstawa ognia."""
    if k <= 0:
        return
    for i in range(n):
        v = (int(t / 0.12) + i * 2 + seed) % 4
        hh = h * (0.65 + 0.35 * k) * (0.8 + 0.25 * math.sin(t * 9 + i * 2 + seed)) * clamp(k * 1.5)
        xx = x + (i - (n - 1) / 2) * szer / max(1, n - 1) * 1.6 + 4 * noise(t, seed + i, 2.0)
        st.put(J.plomien(v), xx, y, p, h=max(2.0, hh), anchor=(0.5, 1.0), rot=6 * noise(t, seed + 10 + i, 1.5), shadow=None,
               alpha=alpha, z=z + 0.01 * i)
    st.put(J.glow(), x, y - h * 0.4, p, w=h * 3.2 * k, anchor=(0.5, 0.5), mode="add", alpha=0.35 * k * alpha, shadow=None,
           tint=(1.0, 0.6, 0.3), z=z - 0.1)


def dymy(st, t, x, y, p, k=1.0, seed=0, kolor=(70, 64, 62), w=260, n=3, z=-0.2):
    """Dym unosi się nad ogniem (kłęby jadą w górę i rzedną)."""
    for i in range(n):
        u = ((t * 0.25 + i / n + seed * 0.13) % 1.0)
        st.put(J.dym(i % 3, kolor), x + 30 * math.sin(u * 3 + i) + u * 40, y - u * 360, p, w=w * (0.6 + 0.6 * u), anchor=(0.5, 1.0),
               alpha=0.8 * k * (1 - u) * min(1.0, u * 5), shadow=None, z=z)


def deszcz(st, t, k=1.0, p=0.86, n=46, seed=0):
    """Ukośne smugi deszczu na całej scenie."""
    if k <= 0:
        return
    r = random.Random(seed)
    for i in range(n):
        x0, sp, ph = r.uniform(-40, 760), r.uniform(900, 1300), r.random()
        y = ((t * sp / 1000 + ph) % 1.0) * 1100 + 60
        x = x0 - (y - 60) * 0.25
        st.line([(x, y), (x - 14, y + 48)], p, width=1.4, color=(200, 214, 220), alpha=0.55 * k, z=0.5)


def niebo_nocne(st, t, ksiezyc=(560, 220), gwiazd=12, k=1.0, p=0.17, ksiezyc_k=1.0):
    """Noc: papier nocnego nieba, księżyc i gwiazdy na nitkach (Wytyczne 1.6)."""
    st.put(J.niebo("noc"), J.CX, 420, 0.14, w=1500, anchor=(0.5, 0.5), shadow=None)
    if ksiezyc_k > 0 and ksiezyc:
        Z0.hang(st, J.ksiezyc(), ksiezyc[0], ksiezyc[1], p, ksiezyc_k, t, 3, h=110, drop=500, shadow=(4, 6, 8, 0.3))
    r = random.Random(77)
    for i in range(gwiazd):
        x, y = r.uniform(40, 680), r.uniform(150, 420)
        Z0.hang(st, J.gwiazdka_nieba(), x, y, p + 0.005, clamp(k * 3 - i * 0.15), t, 50 + i, h=18 + 10 * r.random(), drop=300, sway=0.8,
                shadow=None)


def salon(st, t, kolor=(232, 220, 190), pilastry=True, k=1.0, widok="dym", okno_x=150):
    """Wnętrze Domu Prezydenta: ściana (pilastry, gzyms), wysokie okno z zasłonami, parkiet; buduje się z k (0..1)."""
    st.put(J.niebo("wnetrze"), J.CX, 560, 0.14, w=1500, anchor=(0.5, 0.5), shadow=None)  # tylna ściana teatru (bez pustki)
    Z0.rise(st, J.salon_mur(kolor, pilastry=pilastry), J.CX, 1010, 0.5, k, t, 600, w=1500, anchor=(0.5, 1.0), wob=0, lift=900)
    Z0.rise(st, J.okno_bd(widok), okno_x, 640, 0.52, clamp(k * 1.3 - 0.2), t, 601, h=470, anchor=(0.5, 1.0), wob=0, lift=600)
    Z0.rise(st, J.parkiet_bd(), J.CX, 1306, 0.62, clamp(k * 1.4 - 0.3), t, 602, w=1700, anchor=(0.5, 1.0), wob=0, lift=300,
         shadow=(0, -4, 8, 0.3))

