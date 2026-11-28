"""Świat Shortsa „Grunwald 1410”: czas i słowa lektora, kamera w pionowym otworze, lalki na patyczkach i na nitkach,
zawieszki, mapa i dekoracje. Lalka i jej biomechanika to kopia scena.lalka z „Szamila” (ten sam arkusz lalki).
"""
import math
import random
import re

from papier import Cam, back, clamp, ease, ease_out, noise, settle  # noqa: F401
import zestaw_gr as J
from zestaw_gr import OTWOR, P, SRODEK, Z0, mp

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


def kam(st, t, T, x, y, m, pf=0.8, drift=1.0, side=1, truck=0.6, x1=None, y1=None, m1=None, ease_fn=ease):
    """Kamera: punkt (x, y) planu pf w środku otworu sceny; jazda (x→x1, y→y1, m→m1) przez całe ujęcie, lekkie pływanie
    z ręki i wózek bokiem (paralaksa)."""
    k = ease_fn(clamp(t / max(T, 0.1)))
    xx = lerp(x, x1 if x1 is not None else x, k)
    yy = lerp(y, y1 if y1 is not None else y, k)
    mm = math.exp(lerp(math.log(m), math.log(m1 if m1 is not None else m), k))
    # środek otworu jest wyżej niż środek kadru: punkt patrzenia przesunięty tak, żeby (x, y) wypadł w SRODEK otworu
    yy += (J.CY - SRODEK[1]) / mm
    slide = side * 18 * drift * (k - 0.5) / max(1.0, mm ** 0.5)
    st.cam = Cam(xx, yy, mm, pf, None, truck, dx=slide + 5 * drift * noise(t, 91, 0.12), dy=1.2 * drift * noise(t, 92, 0.19), trucky=0.0)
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
          siedzi=False):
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
    if kleczy:
        yy += (f.stopa - 560) * sc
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
    st.put(f.siedzi if siedzi else f.kleczy if kleczy else f.body, x, yy, p, h=f.ch * sc, anchor=(ax, ay), rot=rot, sx=flip, z=z, **kw)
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

ZNAKI = set()  # (klucz ujęcia, chwila, napis) każdej tabliczki — efekty_gr.py daje każdej dźwięk (podsłuch ujęć)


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
    if hh * spr.w / spr.h > 620:
        hh *= 620 / (hh * spr.w / spr.h)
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


# ---------- mapa ----------

def mapa(st, t, krainy=("polska", "mazowsze", "chelmno", "pomorze", "prusy", "litwa"), napisy=(), zakon=None):
    """Papierowa mapa: morze, a na nim jeden sklejony arkusz (ląd, krainy, położone pasy Zakonu, nazwy krain — zestaw_gr.mapa_obraz).
    zakon = {kraina: postęp 0..1}: biały arkusz Zakonu kładzie się pasami od zachodu — pas, który właśnie spada, jest osobnym
    wycinkiem (opada o kilka px z cieniem), położone są już w arkuszu. napisy = [(tekst, dł., szer., rozmiar)]."""
    x0, y0 = J.MAPA_XY
    w = J.MAPA_W * J.MAPA_S
    st.put(J.morze(), x0 - 200, y0 - 200, P.mapa - 0.03, w=w + 400, anchor=(0, 0), shadow=None)
    lezy, spada = [], []
    for name, k in (zakon or {}).items():
        n = J.ZAKON_PASY
        gotowe = int(clamp(k) * n + 1e-6)
        lezy.append((name, gotowe))
        if gotowe < n and k * n - gotowe > 0:
            spada.append((name, gotowe, k * n - gotowe))
    st.put(J.mapa_obraz(tuple(krainy), tuple(lezy), tuple(tuple(x) for x in napisy)), x0, y0, P.mapa - 0.01, w=w, anchor=(0, 0),
           shadow=(2, 3, 4, 0.3))
    for name, n, kn in spada:  # pas Zakonu kładzie się z lekkim opadem (zjazd o kilka px i dojście do płaskiego)
        st.put(J.zakon_kawalek(name, n), x0, y0 - (1 - back(kn, 1.4)) * 14, P.mapa, w=w, anchor=(0, 0), alpha=min(1.0, kn * 3),
               shadow=(2, 4, 4, 0.4 * kn), z=0.2)


def chmury_przod(st, t, k=1.0):
    """Przedplan: dwie papierowe chmury na nitkach blisko kamery (nieostre) — paralaksa nad mapą."""
    for i, (x, y, w_) in enumerate(((60, 100, 260), (640, 150, 230))):
        Z0.hang(st, J.chmura(i), x + 8 * noise(t, 40 + i, 0.1), y, 0.93 + 0.01 * i,
                k, t, 41 + i, w=w_, sway=0.6, strings=(0.3, 0.7), blur=3.0, shadow=(8, 12, 14, 0.25))


# ---------- jeździec ----------

def jezdziec(st, t, key, x, y, h=110, p=None, flip=1.0, masc="gniady", czaprak=None, galop=0.0, rece=(40, 20), trzyma=None, lean=0.0,
             alpha=1.0, tint=None, blur=None, shadow=True, kon_rot=0.0, bez_jezdzca=False, z=0.0):
    """Koń (wysokość h, kopyta na y) z lalką w siodle. galop > 0 — tempo galopu (fazy 1–3 i podskok), 0 — stoi.
    Zwraca położenie siodła (x, y)."""
    p = P.lalki if p is None else p
    faza = 0 if galop <= 0 else 1 + int(t * 9 * galop) % 3
    bob = 0 if galop <= 0 else 4 * abs(math.sin(t * 9 * galop * math.pi / 3)) * h / 110
    spr = J.kon(faza, masc, czaprak)
    k = h / 330.0
    yy = y - bob
    kw = dict(tint=tint, alpha=alpha, blur=blur)
    st.put(spr, x, yy, p, h=h, anchor=(0.5, 1.0), sx=flip, rot=kon_rot, shadow=shadow, z=z, **kw)
    sx_, sy_ = x + (190 - 210) * k * flip, yy - (330 - 120) * k
    if not bez_jezdzca:
        f = J.figura(key)
        dh = h * 1.15
        sc = dh / f.wys
        stopy = sy_ + (f.stopa - J.BIODRO - 40) * sc
        lalka(st, t, key, sx_, stopy, h=dh, p=p, flip=flip, rece=rece, trzyma=trzyma, lean=lean + kon_rot, alpha=alpha, tint=tint, blur=blur,
              shadow=shadow, z=z - 0.02, siedzi=True)
    return sx_, sy_


def scena_pola(st, t, pora="dzien", slonce_xy=(540, 230), slonce_k=1.0, slonce_h=120, budowa=None, las=True, wzgorze_srodek=None):
    """Pole pod Grunwaldem: niebo, słońce na nitce, dalekie wzgórza, las, pole. budowa — sekundy od początku budowania
    (elementy wjeżdżają po kolei: niebo, wzgórza, las, pole), None — dekoracja stoi."""
    bk = (lambda d, dur=0.5: 1.0) if budowa is None else (lambda d, dur=0.5: pr(budowa, d, dur))
    tint = {"dzien": None, "upal": (1.04, 0.98, 0.86), "wieczor": (0.62, 0.46, 0.46)}.get(pora)
    st.put(J.niebo(pora), J.CX, 420, 0.14, w=1500, anchor=(0.5, 0.5), shadow=None)
    if slonce_k > 0:
        Z0.hang(st, J.slonce() if pora != "wieczor" else J.slonce((236, 96, 60)), slonce_xy[0], slonce_xy[1], 0.17,
                min(slonce_k, bk(0.0, 0.7)), t, 1, h=slonce_h, shadow=(5, 7, 9, 0.3), drop=500)
    Z0.rise(st, J.wzgorze(5, (150, 168, 150), w=1500, h=240, base=70, amp=40), J.CX, 600, 0.3, bk(0.1), t, 11, w=1500, anchor=(0.5, 1.0),
            wob=0, lift=300, haze=0.25, tint=tint, shadow=(4, 4, 8, 0.2))
    if las:
        Z0.rise(st, J.las_rzad(3, h=200), J.CX, 650, 0.42, bk(0.2), t, 12, w=1500, anchor=(0.5, 1.0), wob=0, lift=260, haze=0.12, tint=tint)
    Z0.rise(st, J.pole((176, 160, 92) if pora != "wieczor" else (130, 104, 70)), J.CX, 1180, 0.56, bk(0.3), t, 13, w=1600, anchor=(0.5, 1.0),
            wob=0, lift=400, tint=tint, shadow=(4, -4, 8, 0.25))
    if wzgorze_srodek:
        x, y, kol = wzgorze_srodek
        Z0.rise(st, J.wzgorze(9, kol, w=1100, h=420, base=90, amp=50), x, y, 0.66, bk(0.4), t, 14, w=1100, anchor=(0.5, 1.0), wob=0,
                lift=300, tint=tint, shadow=(4, -4, 8, 0.3))


def przod(st, t, kolor=(120, 132, 70), y=None, k=1.0, tint=None):
    """Przedplan: niski pas trawy tuż przed rampą (blisko kamery, nieostry) — chowa stopy lalek, nie zasłania sceny."""
    Z0.rise(st, J.wzgorze(21, kolor, w=1600, h=160, base=34, amp=10), J.CX, 1010, 0.9, k, t, 22, w=1600,
            anchor=(0.5, 1.0), wob=0, lift=160, blur=2.0, tint=tint, shadow=(0, -6, 10, 0.4))


def wysun(st, spr, x, y, p, k=1.0, t=0.0, seed=1, lift=None, wob=0.5, rot=0.0, **kw):
    """Jak zestaw.rise (wycinek wysuwany od dołu na patyczku), z własnym obrotem `rot` (chorągiew łopocze, pada)."""
    if k <= 0:
        return
    hh = kw.get("h") or kw["w"] * spr.h / spr.w
    lift = lift if lift is not None else hh * 1.08
    yy = y + (1 - back(k, 1.3)) * lift
    r = settle((k - 0.75) / 0.25 if k < 1 else 0, 1.5, 2.5) + wob * noise(t, seed, 0.5) + rot
    st.put(spr, x, yy, p, rot=r, **kw)
