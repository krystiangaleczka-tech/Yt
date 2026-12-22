"""Miejsce: korytarz prezesa w Kioto (PLAN_MIEJSC: korytarz; 1965, 1980, 1981, 1996).

Znak rozpoznawczy: drzwi PRESIDENT na końcu bardzo długiego korytarza, które zmieniają wielkość. Paleta 1981: ciemny orzech
i bursztyn kinkietów, czerwony dywan. Perspektywa jest dokładna: punkt zbiegu w środku kadru (640, 360), a ściany to kulisy
stojące w świecie co KROK; `ile` przesuwa kamerę w głąb i kulisy mijają ją jedna po drugiej, więc korytarz może nie mieć końca.
Ujęcia: d_niesie (PP: plecy mężczyzny, kartki pod pachą, oliwiarka w kieszeni kapie), d_pytanie (Z: dłoń ze smarem przed
klamką, szpara światła, tytuł filmu).
"""
import math

from PIL import Image

import wspolne as W
from wspolne import A, K, KL, P, sl
from papier import Cam

MIEJSCE = "korytarz"
ORZECH, BURSZTYN, DYWAN, ZLOTO = (92, 58, 40), (176, 124, 70), (142, 40, 40), (208, 166, 88)
VX, VY = 640.0, 360.0  # punkt zbiegu
POL, GORA, DOL = 520.0, 370.0, 429.6  # połowa szerokości, sufit i podłoga (jednostki świata: px na planie p = 1)
KROK, F = 0.42, 0.81  # odstęp kulis w głąb; plan rzeczy w odległości z od kamery: p = F / z
CZL = 385.0  # wysokość człowieka w tych jednostkach
SW, SH, OX, OY = 1880, 1450, 940, 670  # arkusz kulisy i położenie punktu zbiegu na nim


def plan(z):
    return F / max(0.05, z)


def podl(p):
    """Linia podłogi na planie p."""
    return VY + DOL * p


def _q(r, x, y):  # punkt ściany w perspektywie: r — ile razy bliżej kamery niż krawędź kulisy
    return OX + x * r, OY + y * r


@KL.klocek
def kulisa(wariant=0, seed=5601):
    """Odcinek korytarza w perspektywie: obie ściany (tapeta, listwa, boazeria, kinkiet, obraz albo krzesło) i sufit."""
    R1 = 1.81
    parts, det = [], []
    parts.append((KL.P([_q(1, -POL, -GORA), _q(1, POL, -GORA), _q(R1, POL, -GORA), _q(R1, -POL, -GORA)]), (150, 118, 84), dict(kind="gladki", contrast=0.5, cien=0)))
    for r0, r1 in ((1.0, 1.03), (1.3, 1.34)):
        parts.append((KL.P([_q(r0, -POL, -GORA), _q(r0, POL, -GORA), _q(r1, POL, -GORA), _q(r1, -POL, -GORA)]), KL.sh(ORZECH, 0.9), dict(edge=1)))
    for s in (-1, 1):
        X = s * POL
        pas = lambda y0, y1, r0=1.0, r1=R1: KL.P([_q(r0, X, y0), _q(r1, X, y0), _q(r1, X, y1), _q(r0, X, y1)])  # noqa: E731,B023
        ton = 1.0 if s < 0 else 0.92
        parts += [(pas(-GORA, 130), KL.sh(BURSZTYN, ton), dict(kind="gnieciony", contrast=0.6, cien=0)), (pas(-GORA, -GORA + 26), KL.sh(ORZECH, 1.1), dict(edge=1)),
                  (pas(128, DOL), KL.sh(ORZECH, ton), dict(edge=1, shade=0.05)), (pas(116, 140), KL.sh(ORZECH, 1.35), dict(edge=1)), (pas(DOL - 34, DOL), KL.sh(ORZECH, 0.7), dict(edge=1))]
        for r0, r1 in ((1.07, 1.24), (1.30, 1.52), (1.58, 1.78)):  # płyciny boazerii
            parts.append((pas(172, DOL - 62, r0, r1), KL.sh(ORZECH, 1.16 * ton), dict(edge=1, cien=0.35)))
        if (wariant + (s > 0)) % 2 == 0:  # obraz w złotej ramie (samo tło: portrety prezesów to ciemne plamy)
            parts += [(pas(-186, 44, 1.40, 1.66), ZLOTO, dict(edge=1)), (pas(-166, 24, 1.424, 1.636), (70, 62, 54), dict(cien=0.2)), (pas(-60, 24, 1.47, 1.59), (44, 40, 44), dict(cien=0))]
        det.append(s)
        parts += [(pas(-GORA, DOL, 1.0, 1.045), KL.sh(ORZECH, 1.24 * ton), dict(edge=2, shade=0.1))]  # pilaster na krawędzi
        kx, ky = _q(1.2, X, -96)
        parts += [(KL.R(kx - 9, ky + 22, kx + 9, ky + 74), ZLOTO, dict(edge=1)), (KL.P([(kx - 30, ky + 26), (kx + 30, ky + 26), (kx + 19, ky - 34), (kx - 19, ky - 34)]), (255, 226, 164), dict(edge=2, kind="gladki"))]
    im = KL.sklej(SW, SH, parts, seed + wariant)

    def rys(d):
        for s in (-1, 1):
            for i in range(1, 15):  # pasy tapety, coraz szersze ku kamerze
                r = 1.045 * (R1 / 1.045) ** (i / 15)
                (xa, ya), (xb, yb) = _q(r, s * POL, -GORA + 28), _q(r, s * POL, 114)
                d.line([(xa, ya), (xb, yb)], fill=KL.sh(BURSZTYN, 0.82) + (120,), width=3)
    im = KL.warstwa(im, rys)
    x0, y0 = _q(1, -POL, -GORA)
    x1, _ = _q(1, POL, 0)
    return KL.wytnij(im, [(x0 + 1, y0 + 1, x1 - 1, SH)])


@KL.klocek
def podloga_zbiezna(seed=5611):
    """Podłoga korytarza (arkusz 1700 × 620, wierzchołek w punkcie zbiegu): deski i czerwony dywan ze złotą lamówką."""
    w, h = 1700, 620
    cx = w / 2
    tr = lambda X0, X1, kol, **o: (KL.P([(cx, 0), (cx + X0 / DOL * h, h), (cx + X1 / DOL * h, h)]), kol, dict(cien=0, **o))  # noqa: E731
    parts = [tr(-560, 560, (104, 68, 46), kind="gladki", contrast=0.5), tr(-214, 214, ZLOTO), tr(-200, 200, DYWAN, contrast=0.8), tr(-176, -168, ZLOTO), tr(168, 176, ZLOTO)]
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        for X in range(-560, 561, 56):
            if abs(X) > 214:
                d.line([(cx, 0), (cx + X / DOL * h, h)], fill=(66, 42, 30, 170), width=2)
    return KL.warstwa(im, rys)


@KL.klocek
def sciana_z_drzwiami(drzwi_w=300, drzwi_h=560, tabliczka="PRESIDENT", seed=5621):
    """Koniec korytarza (arkusz 1040 × 800): dwuskrzydłowe drzwi prezesa z tabliczką nad nimi."""
    w, h = 1040, 800
    cx, dol = w / 2, 800
    a, b = cx - drzwi_w / 2, cx + drzwi_w / 2
    g = dol - drzwi_h
    parts = [(KL.R(0, 0, w, h), BURSZTYN, dict(contrast=0.5, cien=0)), (KL.R(0, 0, w, 30), KL.sh(ORZECH, 1.1), dict(edge=1)), (KL.R(0, 498, w, h), ORZECH, dict(edge=1)),
             (KL.R(0, 486, w, 510), KL.sh(ORZECH, 1.35), dict(edge=1)), (KL.R(a - 34, g - 34, b + 34, dol), KL.sh(ORZECH, 1.3), dict(edge=2)),
             (KL.R(a, g, b, dol), (70, 40, 30), dict(edge=1))]
    for x0, x1 in ((a + 6, cx - 3), (cx + 3, b - 6)):
        parts.append((KL.R(x0, g + 6, x1, dol), (112, 62, 42), dict(edge=2, shade=0.12)))
        bb = x1 - x0
        for y0, y1 in ((0.05, 0.42), (0.5, 0.92)):
            parts.append((KL.R(x0 + bb * 0.16, g + drzwi_h * y0, x1 - bb * 0.16, g + drzwi_h * y1), (92, 50, 36), dict(edge=1)))
    for s in (-1, 1):
        parts.append((KL.E(cx + s * drzwi_w * 0.07, g + drzwi_h * 0.52, 11, 11), ZLOTO, dict(edge=1)))
    if tabliczka:
        parts += [(KL.R(cx - 258, g - 174, cx + 258, g - 52), ZLOTO, dict(edge=2, shade=0.1)), (KL.R(cx - 244, g - 160, cx + 244, g - 66), (52, 34, 28), dict(edge=1))]
    im = KL.sklej(w, h, parts, seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (cx, g - 112), tabliczka, 74, (246, 220, 156), waga=900)) if tabliczka else im


@KL.klocek
def sciana_pusta(schody=False, seed=5623):
    """Koniec korytarza bez drzwi (arkusz 1040 × 800); schody — otwór z klatką schodową i poręczą."""
    w, h = 1040, 800
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), BURSZTYN, dict(contrast=0.5, cien=0)), (KL.R(0, 0, w, 30), KL.sh(ORZECH, 1.1), dict(edge=1)), (KL.R(0, 498, w, h), ORZECH, dict(edge=1)),
                         (KL.R(0, 486, w, 510), KL.sh(ORZECH, 1.35), dict(edge=1))], seed)
    if not schody:
        return im
    import pracownia81
    kl = pracownia81.klatka_schodowa(420, 640)
    rama = KL.sklej(w, h, [(KL.R(270, 110, 770, h), KL.sh(ORZECH, 1.3), dict(edge=2))], seed + 1)
    im.alpha_composite(rama)
    im.alpha_composite(kl, (310, 160))
    return im


@KL.klocek
def drzwi_prezesa(seed=5625):
    """Same drzwi prezesa z futryną i tabliczką (arkusz 620 × 760), do zmiany wielkości; te same co w sciana_z_drzwiami."""
    im = sciana_z_drzwiami()
    c = im.crop((210, 40, 830, 800))
    parts = KL.M(KL.R(52, 26, 568, 148), KL.R(126, 166, 494, 760))
    from PIL import Image, ImageChops
    m = KL.sklej(620, 760, [(parts, (255, 255, 255), dict(edge=0, cien=0))], seed).getchannel("A")
    out = Image.new("RGBA", c.size, (0, 0, 0, 0))
    out.paste(c, (0, 0))
    out.putalpha(ImageChops.multiply(c.getchannel("A"), m))
    return out


def kamera(st, m=1.0, x=VX, y=VY):
    """Kamera patrzy w głąb korytarza: powiększenie obiektywem (bez dojazdu), bo jazdę robią kulisy — geometria zostaje dokładna."""
    st.cam = Cam(x=x, y=y, m=m, pf=F, lens=m, truck=0.0)
    st.focus = F


def scena(st, w, t, ile, z_drzwi, ton=(1.0, 1.0, 1.0), kinkiety=1.0, koniec=None, skala=None):
    """Korytarz widziany w głąb: kamera przejechała `ile`, ściana z drzwiami stoi w świecie na z_drzwi
    (wielokrotność KROK, inaczej za ostatnią kulisą zostaje czarna szpara). koniec — inny
    arkusz ściany końcowej (schody); skala — drzwi PRESIDENT jako osobny wycinek o zmiennej wielkości (1 — zwykłe):
    za duże chowają się pod sufitem najbliższej kulisy."""
    st.put(KL.spr("ciemność korytarza", KL.sklej(200, 120, [(KL.R(0, 0, 200, 120), (30, 18, 14), dict(cien=0))], 5630), rim=0, crop=False, pad=0), 640, 360, 0.02,
           w=2600, anchor=(0.5, 0.5), shadow=None, blur=0)
    st.put(KL.spr("podłoga korytarza", podloga_zbiezna(), rim=0, crop=False, pad=0), VX, VY, 0.03, w=1700, anchor=(0.5, 0.0), shadow=None, blur=0, tint=ton)
    zd = z_drzwi - ile
    pd = plan(zd)
    img = koniec or (sciana_z_drzwiami() if skala is None else sciana_pusta())
    c = 0.62 + 0.38 * min(1.0, 2.2 / max(0.4, zd))
    td = tuple(v * c for v in ton)
    u = K.uk(st, t)
    nz = "koniec korytarza" if (koniec or skala is not None) else "drzwi PRESIDENT"
    u.put(nz, KL.spr("ściana z drzwiami", img, rim=0, crop=False, pad=0), VX, podl(pd), pd, "dekoracja", w=1040 * pd, anchor=(0.5, 1.0), shadow=None, tint=td)
    if skala is not None:
        u.put("drzwi PRESIDENT", KL.spr("drzwi prezesa", drzwi_prezesa(), rim=0, crop=False, pad=0), VX, podl(pd), pd + 0.0004, "dekoracja", w=620 * pd * skala, anchor=(0.5, 1.0), shadow=(2, 0, 6, 0.4), tint=td)
        if skala < 1.06:
            u.napis("drzwi PRESIDENT", (0.08, 0.02, 0.92, 0.16), "PRESIDENT", oprocz=("yokoi",))
    elif koniec is None:
        u.napis("drzwi PRESIDENT", (0.27, 0.1, 0.73, 0.21), "PRESIDENT", oprocz=("yokoi",))
    n0 = math.floor(ile / KROK)
    for n in range(n0, n0 + 40):  # kulisy od najbliższej do ściany z drzwiami
        z = (n + 1) * KROK - ile
        if z < 0.50 or (n + 1) * KROK > z_drzwi + 0.001:
            continue
        p = plan(z)
        c = 0.60 + 0.40 * min(1.0, 1.5 / z)
        mig = kinkiety * (0.97 + 0.03 * math.sin(t * 8 + n))
        st.put(KL.spr(f"kulisa {n % 2}", kulisa(n % 2), rim=0, crop=False, pad=0), VX, VY, p, w=SW * p, anchor=(OX / SW, OY / SH), shadow=None,
               tint=tuple(v * c for v in ton), blur=None if z > 0.8 else 2.5)
        if kinkiety > 0.02:
            for s in (-1, 1):
                st.put(W.J.glow(), VX + s * POL * 1.2 * p, VY - 100 * 1.2 * p, p + 0.0005, w=640 * p, anchor=(0.5, 0.5), mode="add", alpha=0.30 * mig, shadow=None, tint=(1.0, 0.74, 0.4))
    # poprzeczne wzory dywanu: jadą ku nam razem z kulisami
    k0 = math.floor(ile / 0.21)
    for k in range(k0 + 3, k0 + 44):
        z = k * 0.21 - ile
        if z < 0.6 or z > zd:
            continue
        p = plan(z)
        st.line([(VX - 150 * p, podl(p)), (VX, podl(p) - 9 * p), (VX + 150 * p, podl(p))], 0.035, width=max(0.8, 5 * p), color=(206, 150, 80), alpha=0.42)
    W.rampa(st)


def yokoi_tyl(st, t, x, z, faza, **kw):
    """Mężczyzna widziany zza pleców w odległości z: rośnie i maleje jak wszystko w korytarzu."""
    p = plan(z)
    u = K.uk(st, t)
    u.rzedy["na korytarzu"] = p
    return K.lalka(st, t, "yokoi", "yokoi_garnitur_tyl", x, CZL * p, rzad="na korytarzu", y=podl(p) + 3 * p, twarz_zakryta=True, wejscie=False, lift=9 * p * abs(math.sin(faza)), **kw)


def kartki_pod_pacha(st, t, szk, s, wys=0.0):
    """Plik szkiców pod lewą pachą (rewersem do nas); wys — o ile px wysunęła się jedna kartka (0 — równo)."""
    px, py = szk["punkt"](204, 326)
    if wys > 0:
        W.rzecz(st, t, "wysunięta kartka", W.kartka(112, 84, tasma=False, linie=4, seed=5641), px - 6 * s, py + wys * s, 64 * s, szk["p"], anchor=(0.5, 0.5), rot=78 + 10 * (wys / 42) + szk["rot"], z=0.02)
    W.rzecz(st, t, "plik szkiców", W.plik_kartek(), px, py, 74 * s, szk["p"], anchor=(0.5, 0.5), rot=82 + szk["rot"], z=0.025)


def oliwiarka_w_kieszeni(st, t, szk, s, kolys):
    """Oliwiarka wystaje z tylnej kieszeni; zwraca (x, y) kieszeni."""
    kx, ky = szk["punkt"](118, 470)
    W.rzecz(st, t, "oliwiarka w kieszeni", W.oliwiarka(), kx, ky, 56 * s, szk["p"], anchor=(0.45, 0.72), rot=-14 + szk["rot"] + 3 * kolys, z=0.03)
    W.rzecz(st, t, "tylna kieszeń", KL.sklej(60, 56, [(KL.P([(4, 4), (56, 4), (52, 50), (30, 55), (8, 50)]), (92, 68, 46), dict(edge=2))], 5643), kx, ky, 24 * s, szk["p"], anchor=(0.5, 0.12), rot=szk["rot"], z=0.04)
    return kx, ky


def slad_oliwy(st, t, t0, gdzie, ile, co=0.3):
    """Równy ślad kropek na dywanie: co `co` s od t0 spada kropla i zostaje tam, gdzie wtedy szedł.
    gdzie(chwila) — jego położenie w głąb korytarza (świat), ile — droga kamery teraz."""
    for k in range(40):
        tk = t0 + co * k
        if tk > t - 0.02:
            break
        zz = gdzie(tk) - ile
        if zz < 0.3:
            continue
        pk = plan(zz)
        sp = A.okno(t, tk, tk + 0.16)
        xk = 640 + 34 * pk + 2 * (-1) ** k
        if sp < 1:
            st.put(KL.spr("kropla w locie", W.kropla()), xk, (podl(pk) - 200 * pk) + 200 * pk * sp * sp, pk + 0.002, h=11 * pk, anchor=(0.5, 0.5), sx=0.5, shadow=None)
        elif zz > 0.72:
            st.put(KL.spr("kropla oliwy", W.kropla()), xk, podl(pk), pk - 0.0004, h=13 * pk, anchor=(0.5, 0.5), shadow=None, sx=1.0 + 0.5 * math.exp(-8 * (t - tk - 0.16)))


def s_d_niesie(st, w, t, T):
    """PP, jazda: zawieszka KYOTO, 1981; bardzo długi korytarz, mężczyzna w garniturze idzie tyłem do nas z plikiem kartek pod
    pachą, kamera jedzie za nim; na „sketches” jedna kartka wysuwa się z pliku i przyciska ją łokciem; na „president” na końcu
    widać drzwi z tabliczką PRESIDENT; na „look after machines” z tylnej kieszeni wystaje oliwiarka i kapie równym śladem kropek."""
    t_k, t_p, t_l = sl("d_niesie", "sketches"), sl("d_niesie", "president"), sl("d_niesie", "look")
    ile = _jazda(t, t_l)
    z_on = _odl(t, t_l)
    faza = 2 * math.pi * 0.92 * t
    on = plan(z_on)
    kamera(st, 1.12 + 0.05 * A.gladko(t / T), 640 + 4 * math.sin(t * 0.9), 372 + 2.2 * math.sin(faza * 2))
    scena(st, w, t, ile, 13 * KROK)
    kolys = math.sin(faza)
    # kartki pod lewą pachą; jedna się wysuwa, łokieć ją dociska
    wys = 42 * A.gladko(A.okno(t, t_k - 0.1, t_k + 0.45)) - 30 * A.gladko(A.okno(t, t_k + 0.62, t_k + 0.8))
    dociska = A.puls(t, t_k + 0.55, 0.14, 0.2, 0.4)
    s = on / F
    chwyt = lambda szk: (szk["punkt"](196 - 10 * dociska, 392)[0], szk["punkt"](196, 392)[1])  # noqa: E731
    szk = yokoi_tyl(st, t, 640 + 3 * s * kolys, z_on, faza, flip=-1.0, lean=1.5 * kolys - 2.5 * dociska, przod=chwyt, tyl=-17 - 9 * kolys, lokiec=("przod", "dol"), kiwa=1.5 * math.sin(faza + 1) + 7 * A.puls(t, t_k + 0.2, 0.2, 0.5, 0.4))
    kartki_pod_pacha(st, t, szk, s, wys)
    kx, ky = oliwiarka_w_kieszeni(st, t, szk, s, kolys)
    slad_oliwy(st, t, 1.9, lambda u: _jazda(u, t_l) + _odl(u, t_l), ile)
    W.najazd(st, t, t_l - 0.12, (kx, ky + 6), szk["p"], m=3.3, dl=0.3, t1=t_l + 0.72, dl1=0.5)
    W.zawieszka_czas(st, t, "KYOTO, 1981", t0=-0.3, trwanie=1.9, x=330, y=84)
    K.uk(st, t).widac("oliwiarka w kieszeni", 0.4)
    W.swiatlo(st, w, t, dim=0.98, extra=(1.04, 0.98, 0.9))


def _jazda(t, t_l):
    """Droga kamery: jedzie za nim równo, przy oliwiarce zostaje w tyle i staje."""
    v, stop = 0.40, t_l + 0.2
    return 0.2 + v * min(t, stop) + (v * 0.35 * (1 - math.exp(-(t - stop) / 0.35)) if t > stop else 0.0)


def _odl(t, t_l):
    """Jak daleko przed kamerą idzie: jego własny krok jest równy, więc oddala się, gdy kamera zwalnia."""
    return 1.08 + 0.2 + 0.455 * t - _jazda(t, t_l)


# ---------- zbliżenie drzwi (d_pytanie, d_drzwi) ----------

SPOINA_X = 700.0  # szpara między skrzydłami
DRZ_G, DRZ_POL = 96, 312  # góra i połowa szerokości drzwi w zbliżeniu
KLAMKA_Y = 452


@KL.klocek
def skrzydlo(w=306, h=720, seed=5651):
    """Skrzydło drzwi prezesa w zbliżeniu: ciemny orzech, dwie płyciny z listwą, mosiężna szyldzik-płytka przy klamce."""
    k = (112, 62, 42)
    parts = [(KL.R(0, 0, w, h), k, dict(edge=2, shade=0.1))]
    for y0, y1 in ((44, 250), (300, h + 20)):
        parts += [(KL.R(42, y0, w - 60, y1), KL.sh(k, 1.24), dict(edge=2)), (KL.R(56, y0 + 14, w - 74, y1 - 14), KL.sh(k, 0.8), dict(edge=1)),
                  (KL.R(76, y0 + 34, w - 94, y1 - 34), KL.sh(k, 0.94), dict(edge=2, shade=0.1))]
    parts.append((KL.R(w - 44, 288, w - 14, 424), KL.sh(ZLOTO, 0.86), dict(edge=2)))
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def galka(seed=5653):
    """Mosiężna gałka drzwi (arkusz 60 × 60) z refleksem."""
    im = KL.sklej(60, 60, [(KL.E(30, 30, 27, 27), KL.sh(ZLOTO, 0.78), dict(edge=2)), (KL.E(29, 28, 21, 21), ZLOTO, dict(edge=1))], seed)
    return KL.warstwa(im, lambda d: d.ellipse([18, 14, 32, 26], fill=(255, 240, 200, 170)))


@KL.klocek
def _sciana_blisko():
    w, h = 1900, 900
    parts = [(KL.R(0, 0, w, h), BURSZTYN, dict(kind="gnieciony", contrast=0.6, cien=0)), (KL.R(0, 610, w, h), ORZECH, dict(edge=1)), (KL.R(0, 594, w, 624), KL.sh(ORZECH, 1.35), dict(edge=2))]
    for x in range(20, w, 220):
        parts.append((KL.R(x, 660, x + 180, h), KL.sh(ORZECH, 1.16), dict(edge=1)))
    im = KL.sklej(w, h, parts, 5655)

    def rys(d):
        for x in range(0, w, 44):
            d.line([(x, 0), (x, 592)], fill=KL.sh(BURSZTYN, 0.82) + (120,), width=4)
    return KL.warstwa(im, rys)


@KL.klocek
def tytul(seed=5657):
    """Tytuł filmu (arkusz 560 × 300): kremowa tablica z litero-wycinankami, własny krój, bez znaków firmowych."""
    w, h = 560, 300
    im = KL.sklej(w, h, [(KL.R(4, 4, w - 4, h - 4), (52, 34, 28), dict(edge=3)), (KL.R(16, 16, w - 16, h - 16), (244, 232, 204), dict(edge=2, contrast=0.8))], seed)

    def rys(d):
        for y, txt, sz, kol in ((58, "THE", 36, (52, 34, 28)), (112, "REPAIRMAN", 72, (168, 48, 38)), (174, "WHO SAVED", 42, (52, 34, 28)), (236, "NINTENDO", 74, (52, 34, 28))):
            KL.napis(d, (w / 2 + 2, y + 3), txt, sz, (206, 184, 146), waga=900)
            KL.napis(d, (w / 2, y), txt, sz, kol, waga=900)
        for x0, x1 in ((60, 226), (334, 500)):
            d.line([(x0, 58), (x1, 58)], fill=(168, 48, 38, 255), width=4)
    return KL.warstwa(im, rys)


def scena_drzwi(st, w, t, szpara=0.0, framuga=0.0, uchyl=0.0):
    """Zbliżenie drzwi prezesa: ściana, futryna, dwa skrzydła i światło zza nich. szpara — jasność kreski między
    skrzydłami (0..1), framuga — jasność szpary wzdłuż futryny, uchyl — o ile px rozchylone są skrzydła."""
    p = W.P_SC
    st.put(KL.spr("światło gabinetu", KL.sklej(200, 160, [(KL.R(0, 0, 200, 160), (255, 226, 160), dict(kind="gladki", cien=0))], 5659), rim=0, crop=False, pad=0), SPOINA_X, 440, p - 0.06,
           w=900, anchor=(0.5, 0.5), shadow=None, tint=(1.1, 1.05, 0.95), alpha=0.25 + 0.75 * max(szpara, framuga))
    img = KL.wytnij(_sciana_blisko(), [(950 - DRZ_POL, 100 + DRZ_G, 950 + DRZ_POL, 900)])
    st.put(KL.spr("ściana przy drzwiach", img, rim=0, crop=False, pad=0), SPOINA_X - 950, -100, p, w=1900, anchor=(0.0, 0.0), shadow=None, tint=(0.86, 0.84, 0.84))
    L = DRZ_POL
    for x0, y0, x1, y1 in ((-L - 44, DRZ_G - 44, -L, 800), (L, DRZ_G - 44, L + 44, 800), (-L - 44, DRZ_G - 44, L + 44, DRZ_G)):  # futryna
        st.put(KL.spr("futryna", KL.sklej(int(x1 - x0), int(y1 - y0), [(KL.R(0, 0, x1 - x0, y1 - y0), KL.sh(ORZECH, 1.35), dict(edge=2, shade=0.1))], 5661), rim=1, crop=False, pad=0), SPOINA_X + x0, y0,
               p + 0.004, w=x1 - x0, anchor=(0.0, 0.0), shadow=(3, 4, 6, 0.4))
    fr = 1.2 + 4.2 * framuga  # skrzydła są o włos mniejsze od otworu: przez tę szparę przechodzi światło
    sr = 0.8 + 2.2 * szpara + uchyl
    for s in (-1, 1):
        ws = L - fr - sr
        x = SPOINA_X + s * (sr + ws / 2)
        st.put(KL.spr("skrzydło drzwi prezesa", skrzydlo(), rim=0, crop=False, pad=0), x, DRZ_G + fr, p - 0.002, h=766, anchor=(0.5, 0.0), sx=-s * ws / (306 * 766 / 720), shadow=None)
        st.put(KL.spr("gałka", galka()), SPOINA_X + s * (sr + 31), KLAMKA_Y, p + 0.012, h=46, anchor=(0.5, 0.5), shadow=(4, 6, 6, 0.5))
    # poświata: kreska między skrzydłami, obrys futryny, światło na ścianie
    zar = W.J.glow()
    if szpara > 0.01:
        st.put(zar, SPOINA_X, 430, p + 0.013, w=46, anchor=(0.5, 0.5), sy=20, mode="add", alpha=0.75 * szpara, shadow=None, tint=(1.0, 0.82, 0.5))
        st.put(zar, SPOINA_X, 430, p + 0.014, w=240, anchor=(0.5, 0.5), sy=3.6, mode="add", alpha=0.26 * szpara, shadow=None, tint=(1.0, 0.78, 0.45))
    if framuga > 0.01:
        for s in (-1, 1):
            st.put(zar, SPOINA_X + s * L, 430, p + 0.013, w=60, anchor=(0.5, 0.5), sy=16, mode="add", alpha=0.7 * framuga, shadow=None, tint=(1.0, 0.82, 0.5))
        st.put(zar, SPOINA_X, DRZ_G, p + 0.013, w=760, anchor=(0.5, 0.5), sy=0.08, mode="add", alpha=0.7 * framuga, shadow=None, tint=(1.0, 0.82, 0.5))


def s_d_pytanie(st, w, t, T):
    """Z, najazd: ciąg z korytarza. Zza pleców (tył głowy, bark i ręka w kadrze) dochodzi do drzwi i sięga do klamki; na „fate”
    światło zza drzwi rysuje jasną szparę wzdłuż framugi; na „repairman's hands” dłoń ze smugą smaru zatrzymuje się tuż przed
    klamką; potem szpara gaśnie do jednej kreski, a na nitkach zjeżdża tytuł THE REPAIRMAN WHO SAVED NINTENDO."""
    t_f, t_r = sl("d_pytanie", "fate"), sl("d_pytanie", "repairman's")
    t_k = W.koniec_kw("d_pytanie") + 0.1
    A.kadr(st, t, T, "PS", na=A.tor(t, (0.0, (640, 420)), (0.9, (610, 414)), (t_k, (610, 414)), (t_k + 0.7, (690, 400))), ruch_="dojazd", seed=560, wejscie=(0, 60, 0.8))
    fr = A.gladko(A.okno(t, t_f, t_f + 0.45)) * (1 - A.gladko(A.okno(t, t_k, t_k + 0.4)))
    fr *= 0.93 + 0.07 * math.sin(t * 13)
    sp = max(A.gladko(A.okno(t, t_f, t_f + 0.4)), 0.12)
    scena_drzwi(st, w, t, szpara=sp * (0.94 + 0.06 * math.sin(t * 13)), framuga=fr)
    H = 700
    x = A.tor(t, (-0.6, 640), (0.85, 452))  # dwa ostatnie kroki
    faza = 2 * math.pi * 1.15 * t
    chod = 1 - A.gladko(A.okno(t, 0.6, 0.95))
    klam = (SPOINA_X - 34, KLAMKA_Y)
    # dłoń: sięga, na „repairman's hands” staje o szerokość kciuka od gałki i drży, potem opada
    cel = A.tor(t, (0.55, (x + 120, 640)), (t_f + 0.2, (klam[0] - 92, klam[1] + 34)), (t_r, (klam[0] - 50, klam[1] + 8)), (T, (klam[0] - 48, klam[1] + 6)))
    drz = A.okno(t, t_r, t_r + 0.1)
    cel = (cel[0] + 1.4 * drz * math.sin(t * 23), cel[1] + 1.6 * drz * math.sin(t * 19 + 1))
    chwyt = lambda szk: szk["punkt"](186, 392)  # noqa: E731
    u = K.uk(st, t)
    szk = K.lalka(st, t, "yokoi", "yokoi_garnitur_tyl", x, H, y=W.STOPY + 262, flip=-1.0, twarz_zakryta=True, wejscie=False, lift=12 * chod * abs(math.sin(faza)),
                  lean=A.tor(t, (0.0, 2.5), (0.9, 0), (t_f, 0), (t_f + 0.3, 1.6), (t_r, -2.6), (T, -3.4)), przod=chwyt, tyl=A.siega(cel, t, 0.1, 0.75, kat0=-20, reka="tyl"), lokiec=("przod", "dol"),
                  kiwa=A.tor(t, (0.0, 0), (t_r - 0.1, 0), (t_r + 0.25, 7), (t_k, 7), (t_k + 0.4, -3)))
    px, py = szk["punkt"](204, 326)
    k = H / 385.0
    W.rzecz(st, t, "plik szkiców", W.plik_kartek(), px, py, 74 * k, szk["p"], anchor=(0.5, 0.5), rot=82 + szk["rot"], z=0.025)
    if t > t_k:
        spr = KL.spr("tytuł filmu", tytul(), rim=2)
        q = A.okno(t, t_k, t_k + 0.5)
        pt, ht = P.rekwizyty + 0.02, 222
        xt, yt = W.SW._w_kadrze(st, 930, 60, pt, spr.w * ht / spr.h, wys=ht, m=8)  # strefa bezpieczna także przy najeździe
        W.SW.zawies(st, spr, xt, yt, pt, q, t, 97, "THE REPAIRMAN WHO SAVED NINTENDO", drop=460, sway=0.8, h=ht, shadow=(6, 9, 10, 0.45), blur=0)
    u.widac("yokoi", 0.4)
    W.swiatlo(st, w, t, dim=0.98, extra=(1.04, 0.98, 0.9))


def s_d_drzwi(st, w, t, T):
    """PO, jazda: ta sama chwila co w prologu, tylko widać twarz. Yokoi w garniturze, przodem do nas, podnosi kartki spod
    schodów i rusza korytarzem; na „walked” kamera obraca się i jedzie za nim (oliwiarka w tylnej kieszeni kapie na dywan);
    na „a door” drzwi, które w 1965 r. rosły, maleją do zwykłych rozmiarów; na „knew” dłoń ze smugą smaru zatrzymuje się
    przed klamką jak w prologu; potem naciska ją bez pukania."""
    t_w = sl("d_drzwi", "walked") - 0.2  # środek obrotu kamery
    t_a = sl("d_drzwi", "towards") + 0.02
    t_c = 3.38  # kamera dopada drzwi: zbliżenie (stąd bierze początek skrót zap_5: 3,4 s)
    t_k = sl("d_drzwi", "knew") - 0.05
    t_n = W.koniec_kw("d_drzwi") + 0.1
    if t < t_w:
        _podnosi(st, w, t, t_w)
    elif t < t_c:
        _za_nim(st, w, t, t_w, t_a, t_c)
    else:
        _przed_klamka(st, w, t, T, t_c, t_k, t_n)
    W.swiatlo(st, w, t, dim=0.98, extra=(1.04, 0.98, 0.9))


def _podnosi(st, w, t, t_w):
    """Przodem do nas, przy schodach: przykuca do kartek (kamera blisko, odjeżdża), wstaje, idzie ku nam; na końcu kamera ucieka w prawo."""
    k = A.gladko(A.okno(t, 0.35, 0.9))  # wstaje
    ruszyl = A.okno(t, 0.85, t_w + 0.1)
    z = 1.0 - 0.27 * ruszyl ** 1.3
    p = plan(z)
    faza = 2 * math.pi * 1.0 * (t - 0.85)
    ob = A.okno(t, t_w - 0.18, t_w) ** 2
    bl = 1 - A.gladko(A.okno(t, -0.25, 1.05))  # zaczyna blisko kartek i twarzy, odjeżdża, gdy on wstaje
    kamera(st, 1.12 + 0.5 * bl, 640 + 34 * bl + 650 * ob, 372 + 116 * bl)
    if ob > 0.05:
        st.focus = 0.15
    scena(st, w, t, 0.0, 5 * KROK, koniec=sciana_pusta(True))
    s = p / F
    K.uk(st, t).rzedy["na korytarzu"] = p
    x = 640 + 30 * ruszyl
    stos = (x + 68, 654)
    przykuc = 58 * (1 - k)
    trzyma = lambda szk: (szk["punkt"](190, 372)[0] + 16 * s, szk["punkt"](190, 372)[1])  # noqa: E731
    szk = K.lalka(st, t, "yokoi", "yokoi_garnitur", x, CZL * p, rzad="na korytarzu", y=podl(p) + 3 * p, flip=1.0, wejscie=False, lift=-przykuc + 9 * s * ruszyl ** 0.3 * abs(math.sin(faza)) * (t > 0.85),
                  lean=17 * (1 - k) + 1.5 * math.sin(faza) * (t > 0.85), przod=A.siega(stos, t, -2, -1.9) if t < 0.3 else A.siega(trzyma, t, -2, -1.9) if k >= 1 else (lambda sz: _miesz(stos, trzyma(sz), A.gladko(A.okno(t, 0.3, 0.9)))),
                  tyl=18 + 12 * math.sin(faza) * (t > 0.85), kiwa=10 * (1 - k), mina=[(0.0, "neutral"), (0.95, "radosc")])
    d = szk["przod"]["dlon"]
    W.rzecz(st, t, "plik szkiców", W.plik_kartek(), d[0] + 6 * s, d[1] - 6 * s, 74 * s, szk["p"], anchor=(0.5, 0.62), rot=A.tor(t, (0.3, 8), (0.9, 80)), z=0.06)
    for i, (dx, dy, r) in enumerate(((-150, -6, -14), (158, 4, 18))):  # dwie ostatnie kartki zostają pod schodami
        st.put(KL.spr("kartka na dywanie", W.kartka(112, 84, tasma=False, linie=4, seed=5645)), 640 + dx, 668 + dy, plan(1.02), h=40, anchor=(0.5, 0.5), rot=r, sy=0.6, shadow=(2, 3, 3, 0.35))


def _miesz(a, b, k):
    return a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k


def _za_nim(st, w, t, t_w, t_a, t_c):
    """Zza pleców: wielkie drzwi z każdym krokiem maleją; na końcu kamera dopada klamki."""
    dt = t - t_w
    ob = (1 - A.okno(t, t_w, t_w + 0.24)) ** 2
    gdzie = lambda u: 1.12 + 0.62 * max(0.0, u - t_w)  # noqa: E731  jego droga w głąb
    ile = 0.44 * dt
    z = gdzie(t) - ile
    p = plan(z)
    s = p / F
    faza = 2 * math.pi * 1.0 * t
    kolys = math.sin(faza)
    pc = A.okno(t, t_c - 0.3, t_c) ** 2
    kamera(st, 1.12 * (1 + 0.95 * pc), 640 - 580 * ob + 14 * pc, 372 + 2 * math.sin(faza * 2) + 50 * pc)
    if ob > 0.05:
        st.focus = 0.15
    maleje = A.ruch(A.okno(t, t_a, t_a + 0.55), 0.04, 0.10)
    scena(st, w, t, ile, 7 * KROK, skala=1.72 - 0.72 * maleje)
    chwyt = lambda szk: szk["punkt"](186, 392)  # noqa: E731
    szk = yokoi_tyl(st, t, 640 + 3 * s * kolys, z, faza, flip=-1.0, lean=1.5 * kolys, przod=chwyt, tyl=-17 - 9 * kolys, lokiec=("przod", "dol"), kiwa=A.tor(t, (t_w, -7), (t_a, -7), (t_a + 0.5, 0)))
    kartki_pod_pacha(st, t, szk, s)
    oliwiarka_w_kieszeni(st, t, szk, s, kolys)
    slad_oliwy(st, t, t_w - 0.5, gdzie, ile, co=0.28)


def _przed_klamka(st, w, t, T, t_c, t_k, t_n):
    """Zbliżenie jak w prologu (skrót zap_5): sięga, dłoń staje przed klamką; potem naciska ją bez pukania i wchodzi światło."""
    q = 1 - (1 - A.okno(t, t_c, t_c + 0.5)) ** 3
    otw = A.gladko(A.okno(t, t_n + 0.12, t_n + 0.62))
    A.kadr(st, t, T, "PS", na=A.tor(t, (t_c, (650, 430)), (t_c + 0.5, (616, 414)), (t_n, (616, 414)), (T, (648, 408))), ruch_="stoi", seed=590, wstrzas=[(t_n + 0.12, 4)])
    c = st.cam
    st.cam = Cam(x=c.x, y=c.y, m=c.m * (0.86 + 0.18 * q + 0.05 * A.okno(t, t_c + 0.5, T)), pf=c.pf, truck=c.truck, dx=c.dx, dy=c.dy)
    mig = 0.95 + 0.05 * math.sin(t * 13)
    scena_drzwi(st, w, t, szpara=(0.55 + 0.45 * otw) * mig, framuga=0.25 * mig, uchyl=30 * otw)
    H = 700
    x = A.tor(t, (t_c - 0.4, 520), (t_c + 0.42, 452), (t_n + 0.1, 452), (T, 470))
    chod = 1 - A.gladko(A.okno(t, t_c + 0.1, t_c + 0.45))
    klam = (SPOINA_X - 34 - 30 * otw, KLAMKA_Y)
    cel = A.tor(t, (t_c - 0.1, (x + 120, 600)), (t_c + 0.45, (klam[0] - 96, klam[1] + 30)), (t_k, (klam[0] - 50, klam[1] + 8)), (t_n - 0.02, (klam[0] - 48, klam[1] + 7)), (t_n + 0.12, (klam[0] - 6, klam[1] + 2)))
    chwyt = lambda szk: szk["punkt"](186, 392)  # noqa: E731
    u = K.uk(st, t)
    szk = K.lalka(st, t, "yokoi", "yokoi_garnitur_tyl", x, H, y=W.STOPY + 262, flip=-1.0, twarz_zakryta=True, wejscie=False, lift=12 * chod * abs(math.sin(2 * math.pi * 1.15 * t)),
                  lean=A.tor(t, (t_c, 2.5), (t_k, -1.6), (t_n, -2.4), (t_n + 0.14, 1.2), (T, 2.6)), przod=chwyt, tyl=A.siega(cel, t, t_c - 0.4, t_c + 0.2, kat0=-20, reka="tyl"), lokiec=("przod", "dol"),
                  kiwa=A.tor(t, (t_k - 0.1, 0), (t_k + 0.2, 6), (t_n, 6), (t_n + 0.3, -2)))
    k = H / 385.0
    px, py = szk["punkt"](204, 326)
    W.rzecz(st, t, "plik szkiców", W.plik_kartek(), px, py, 74 * k, szk["p"], anchor=(0.5, 0.5), rot=82 + szk["rot"], z=0.025)
    d = szk["tyl"]["dlon"]
    zar = W.J.glow()
    st.put(zar, d[0] - 30, d[1] + 16, szk["p"] + 0.004, w=230, anchor=(0.5, 0.5), mode="add", alpha=(0.34 + 0.3 * otw) * mig, shadow=None, tint=(1.0, 0.8, 0.48))  # światło na rękawie
    if otw > 0:
        st.put(zar, SPOINA_X, 420, szk["p"] + 0.005, w=900, anchor=(0.5, 0.5), mode="add", alpha=0.42 * otw, shadow=None, tint=(1.0, 0.84, 0.55))
    u.widac("yokoi", 0.35)
