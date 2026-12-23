"""Miejsce: nocna ulica w Ameryce, 1981 (PLAN_MIEJSC: ulica_usa, plener).

Znak rozpoznawczy: szyld AMERICAN BRANCH nad drzwiami magazynu (w prologu przekrzywia się i wisi na jednym gwoździu,
w usa_kolejka się prostuje). Paleta: ceglana pierzeja, bursztyn latarni, mokry asfalt z odbiciami, w głębi róż neonów miasta.
Ujęcia: b_rodzina (PP: automat z kartką FREE, przechodzień dostawia drugi).
"""
import math

from PIL import Image, ImageChops, ImageDraw

import magazyn
import wspolne as W
from wspolne import A, K, KL, P, sl

MIEJSCE = "ulica_usa"
PLENER = True
CEGLA, SPOINA = (122, 60, 54), (84, 42, 44)
BURSZTYN = (1.0, 0.72, 0.36)
Y_ZIEMI = 588  # styk pierzei z chodnikiem
Y_STOP = 660  # stopy lalek i kółka automatów: na chodniku, przed deską rampy
P_FAS = 0.60  # plan pierzei
FX0, FY0, FW, FH = 176, -300, 1900, 900  # arkusz pierzei: lewa krawędź budynku w kadrze (z lewej prześwit na miasto)
DRZWI = (742, 318, 942, 596)  # drzwi magazynu
SZYLD = (842, 236, 336, 62)  # środek x, góra y, szerokość, wysokość
OKNA = ((300, 40, 410, 200), (500, 40, 610, 200), (742, 0, 852, 150), (960, 0, 1070, 150), (1180, 40, 1290, 200))
WITRYNA = (290, 330, 600, 540)
X_LAT = 214


def _u(p):  # prostokąt kadru → arkusz pierzei
    return (p[0] - FX0, p[1] - FY0, p[2] - FX0, p[3] - FY0)


@KL.klocek
def _pierzeja(fx0=FX0, fy0=FY0):
    """Ceglana pierzeja z otworami okien, witryny i drzwi; fugi cegieł narysowane na papierze, żeby mur czytał się z daleka."""
    im = KL.fasada(FW, FH, CEGLA, wzor="cegla", okna=[_u(o) for o in OKNA] + [_u(WITRYNA)], drzwi=[_u(DRZWI)], opaska=(150, 118, 96),
                     cokol=(552 - FY0, (72, 62, 66)), gzyms=(268 - FY0, (104, 74, 66)), seed=5401)
    im = im.copy()
    fugi = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(fugi)
    dol = 552 - FY0
    for i, y in enumerate(range(0, dol, 24)):
        if -30 < y - (268 - FY0) < 24:
            continue
        d.line([(0, y), (FW, y + 1)], fill=(52, 26, 32, 150), width=3)
        d.line([(0, y + 3), (FW, y + 4)], fill=(190, 120, 100, 46), width=1)
        for x in range(0 if i % 2 else 30, FW, 60):
            d.line([(x, y), (x + 1, y + 24)], fill=(52, 26, 32, 130), width=3)
    for o in [*OKNA, WITRYNA, DRZWI]:  # nie na opaskach okien
        x0, y0, x1, y1 = _u(o)
        d.rectangle([x0 - 36, y0 - 40, x1 + 36, y1 + 28], fill=(0, 0, 0, 0))
    fugi.putalpha(ImageChops.multiply(fugi.getchannel("A"), im.getchannel("A")))
    im.alpha_composite(fugi)
    return im


@KL.klocek
def szyba_nocna(w, h, swieci=False, roleta=0.4, seed=5405):
    """Okno pierzei nocą: ciepłe światło za roletą albo ciemna szyba z odbiciem nieba."""
    k = (246, 190, 104) if swieci else (40, 46, 70)
    parts = [(KL.R(0, 0, w, h), k, dict(kind="gladki", contrast=0.5, shade=0.1))]
    if swieci:
        parts.append((KL.R(0, 0, w, h * roleta), (206, 150, 84), dict(edge=1)))
        parts.append((KL.R(w * 0.62, h * 0.62, w * 0.9, h), (96, 66, 54), dict(cien=0.1)))
    parts += [(KL.R(w / 2 - 3, 0, w / 2 + 3, h), (66, 52, 50)), (KL.R(0, h * 0.5 - 3, w, h * 0.5 + 3), (66, 52, 50))]
    im = KL.sklej(w, h, parts, seed)
    if not swieci:
        KL.warstwa(im, lambda d: d.polygon([(8, h), (w * 0.4, 0), (w * 0.62, 0), (30, h)], fill=(150, 160, 200, 34)))
    return im


@KL.klocek
def zaluzja(w, h, seed=5407):
    """Opuszczona żaluzja sklepu (poziome lamele) — sklep zamknięty na noc."""
    parts = [(KL.R(0, 0, w, h), (92, 96, 108), dict(edge=1))]
    for y in range(8, int(h), 14):
        parts.append((KL.R(0, y, w, y + 4), (66, 70, 82), dict(cien=0.2)))
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def schody_ppoz(seed=5409):
    """Schody przeciwpożarowe na pierzei (arkusz 300 × 560): dwa podesty z barierką i zygzak schodów."""
    k = (34, 32, 40)
    parts = []
    for y in (150, 400):
        parts += [(KL.R(10, y, 290, y + 10), k, dict(edge=1)), (KL.R(10, y - 62, 290, y - 56), k)]
        for x in range(14, 290, 22):
            parts.append((KL.R(x, y - 60, x + 4, y), k, dict(cien=0.2)))
    for (x0, y0), (x1, y1) in (((250, 150), (60, 400)), ((60, 400), (210, 556))):
        parts += [(KL.L([(x0, y0), (x1, y1)], 7), k), (KL.L([(x0 + 34, y0), (x1 + 34, y1)], 7), k)]
        for i in range(1, 9):
            u = i / 9
            parts.append((KL.R(x0 + (x1 - x0) * u - 2, y0 + (y1 - y0) * u, x0 + (x1 - x0) * u + 36, y0 + (y1 - y0) * u + 5), k, dict(cien=0.15)))
    return KL.sklej(300, 560, parts, seed)


@KL.klocek
def hydrant(seed=5411):
    """Hydrant (arkusz 80 × 120), czerwień z odpryskami."""
    k = (186, 54, 42)
    return KL.sklej(80, 120, [(KL.R(22, 36, 58, 112), k, dict(edge=2, shade=0.2)), (KL.E(40, 34, 24, 20), KL.sh(k, 1.08), dict(edge=2)),
                              (KL.R(8, 56, 72, 74), KL.sh(k, 0.86), dict(edge=1)), (KL.R(34, 6, 46, 18), KL.sh(k, 0.8), dict(edge=1)),
                              (KL.R(14, 106, 66, 119), KL.sh(k, 0.8), dict(edge=1))], seed)


@KL.klocek
def plyta(polowa=0, seed=5413):
    """Połowa pękniętej płyty chodnika (arkusz 190 × 60): 0 — lewa, 1 — prawa; pęknięcie po wewnętrznej stronie."""
    k = (150, 140, 136)
    if polowa == 0:
        g = [(4, 8), (178, 8), (186, 22), (172, 34), (182, 52), (0, 52)]
    else:
        g = [(6, 8), (186, 8), (190, 52), (10, 52), (2, 34), (14, 22)]
    im = KL.sklej(190, 60, [(KL.P(g), k, dict(edge=2, shade=0.2))], seed + polowa)
    return KL.warstwa(im, lambda d: d.line([(30, 20), (90, 28), (150, 22)] if polowa == 0 else [(40, 22), (100, 30), (160, 20)], fill=(96, 88, 90, 160), width=2))


@KL.klocek
def szyld_ab(seed=5415):
    """Szyld AMERICAN BRANCH (arkusz 504 × 96): emaliowana tablica w ramie, dwa gwoździe w górnych rogach."""
    w, h = 504, 96
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (206, 186, 146), dict(edge=2)), (KL.R(9, 9, w - 9, h - 9), (34, 60, 92), dict(edge=1, contrast=0.6))], seed)

    def rys(d):
        KL.napis(d, (w / 2, h / 2 + 2), "AMERICAN BRANCH", 40, (250, 240, 216), waga=900)
        for x in (22, w - 22):
            d.ellipse([x - 5, 16, x + 5, 26], fill=(230, 224, 206, 255), outline=(60, 50, 44, 255))
    return KL.warstwa(im, rys)


@KL.klocek
def wnetrze_magazynu(seed=5417):
    """Widok przez otwarte drzwi: ciemny magazyn z rzędem automatów (te same co w środku)."""
    im = KL.sklej(260, 320, [(KL.R(0, 0, 260, 320), (30, 38, 60), dict(kind="gladki", contrast=0.3)), (KL.R(0, 270, 260, 320), (58, 66, 84))], seed)
    for i, y, x0 in ((2, 262, 900), (1, 292, 980)):
        r = magazyn.rzad(i)
        r = r.crop((x0, 0, x0 + 520, r.size[1])).resize((260, r.size[1] // 2), Image.LANCZOS)
        ciem = Image.new("RGBA", r.size, (20, 26, 46, 0))
        ciem.putalpha(r.getchannel("A").point(lambda v: int(v * 0.5)))
        r.alpha_composite(ciem)
        im.alpha_composite(r, (0, y - r.size[1]))
    return im


def odbicie(st, x, barwa, w=120, h=120, alpha=0.3, y=None, p=0.70):
    """Rozmazane odbicie światła w mokrej jezdni i chodniku (pionowa smuga)."""
    st.put(W.J.glow(), x, (y if y is not None else 640), p, w=w, anchor=(0.5, 0.5), sy=h / w, mode="add", alpha=alpha, shadow=None, tint=barwa)


@KL.klocek
def dom_obok(seed=5439):
    """Sąsiedni dom (900 × 600) z niebieskawej cegły: trzy rzędy okien, dwa świecą; zamyka ulicę z prawej."""
    k = (74, 78, 112)
    parts = [(KL.R(0, 24, 900, 600), k, dict(edge=2, kind="cegla", shade=0.08)), (KL.R(-4, 4, 904, 34), KL.sh(k, 1.3), dict(edge=2)), (KL.R(0, 330, 900, 352), KL.sh(k, 1.25), dict(edge=1))]
    for j in range(3):
        for i in range(5):
            x, y = 60 + 168 * i, 66 + 134 * j if j < 2 else 396
            parts += [(KL.R(x - 8, y - 8, x + 98, y + 108), KL.sh(k, 1.3), dict(edge=1)), (KL.R(x, y, x + 90, y + 100), (246, 200, 118) if (i, j) in ((1, 0), (3, 1)) else (38, 44, 74), dict(edge=1)), (KL.R(x + 42, y, x + 48, y + 100), KL.sh(k, 0.8))]
    return KL.sklej(900, 600, parts, seed)


def scena(st, w, t, szyld_kat=0.0, dziura=0.0, drzwi_otw=True, szyld=True, ppoz=True, daleko=False):
    """Ulica: niebo i miasto w prześwicie z lewej, ceglana pierzeja z drzwiami magazynu, schody przeciwpożarowe, latarnia,
    hydrant, mokry chodnik. szyld_kat — szyld obrócony na lewym gwoździu (0 — prosto); dziura — ugięcie płyty 0..1."""
    W.niebo(st, "noc", seed=5421)
    st.put(KL.spr("miasto w głębi", KL.widok(1100, 520, "miasto", "noc", seed=5423, akcent=(244, 150, 170)), rim=0, crop=False, pad=0),
           120, Y_ZIEMI + 8, 0.40, w=1100, anchor=(0.5, 1.0), shadow=None)
    for x, y, b in ((40, 360, (1.0, 0.4, 0.6)), (120, 300, (0.4, 0.75, 1.0))):  # neony daleko, rozmyte
        st.put(W.J.glow(), x, y, 0.41, w=150, anchor=(0.5, 0.5), mode="add", alpha=0.32 + 0.05 * math.sin(t * 7 + x), shadow=None, tint=b)
    # okna i drzwi leżą za pierzeją
    for i, (x0, y0, x1, y1) in enumerate(OKNA):
        st.put(KL.spr(f"szyba {i}", szyba_nocna(120, 170, i in (1, 4), 0.42, seed=5405 + i), rim=0), (x0 + x1) / 2, y0 - 4, P_FAS - 0.01, w=x1 - x0 + 12,
               anchor=(0.5, 0.0), shadow=None)
    x0, y0, x1, y1 = WITRYNA
    st.put(KL.spr("żaluzja", zaluzja(330, 230), rim=0), (x0 + x1) / 2, y0 - 6, P_FAS - 0.008, w=x1 - x0 + 16, anchor=(0.5, 0.0), shadow=None, tint=(0.8, 0.8, 0.9))
    x0, y0, x1, y1 = DRZWI
    st.put(KL.spr("wnętrze magazynu", wnetrze_magazynu(), rim=0, crop=False, pad=0), (x0 + x1) / 2, y1 + 4, P_FAS - 0.06, w=250, anchor=(0.5, 1.0), shadow=None)
    st.put(KL.spr("pierzeja", _pierzeja(), rim=1, crop=False, pad=0), FX0, FY0, P_FAS, w=FW, anchor=(0.0, 0.0), shadow=(5, 4, 8, 0.4), tint=(0.74, 0.7, 0.82))
    kr = (78, 84, 100)
    for s in (0, 1):  # skrzydła drzwi otwarte na boki
        st.put(KL.spr("skrzydło drzwi", KL.drzwi(96, 278, kr, "metal", seed=5425)), x0 - 2 if s == 0 else x1 + 2, y1, P_FAS + 0.006, w=78, anchor=(1.0 if s == 0 else 0.0, 1.0),
               sx=1 if s == 0 else -1, shadow=(3, 3, 5, 0.4), tint=(0.8, 0.8, 0.95))
    if daleko:  # dalszy ciąg ulicy w prawo: druga pierzeja, ulica i rampa
        W.deko(st, "dom obok", dom_obok(), FX0 + FW - 8, Y_ZIEMI + 4, h=600, p=P_FAS - 0.002, anchor=(0.0, 1.0), napisy=False, tint=(0.74, 0.7, 0.82))
        st.put(KL.spr("mokra ulica", KL.ulica(2400, 240, 0.42, (44, 44, 58), (118, 108, 110), (146, 138, 134), None, mokra=True, seed=5427), rim=0, crop=False, pad=0), 640 + 2396, Y_ZIEMI, 0.6799, w=2400, anchor=(0.5, 0.0), sx=-1, shadow=None, tint=(0.82, 0.78, 0.9))
        st.put(W.J.stage_floor(), 640 + 2190, W.RAMPA, P.rampa - 0.0002, w=2200, anchor=(0.5, 0.0), sx=-1, shadow=(0, -7, 9, 0.45))
    if ppoz:
        W.deko(st, "schody przeciwpożarowe", schody_ppoz(), 1140, 30, h=470, p=P_FAS + 0.012, napisy=False)
    if szyld:
        sx, sy, sw, sh = SZYLD
        gx, gy = sx - sw / 2 + 22 / 504 * sw, sy + 21 / 96 * sh
        u = K.uk(st, t)
        u.put("szyld AMERICAN BRANCH", KL.spr("szyld ab", szyld_ab(), rim=1, crop=False, pad=0), gx, gy, P_FAS + 0.014, "dekoracja", w=sw, anchor=(22 / 504, 21 / 96),
              rot=szyld_kat, shadow=(3, 5, 6, 0.5))
        u.napis("szyld AMERICAN BRANCH", (0.06, 0.2, 0.94, 0.8), "AMERICAN BRANCH")
        st.put(W.J.glow(), sx, sy - 8, P_FAS + 0.016, w=420, anchor=(0.5, 0.5), mode="add", alpha=0.16, shadow=None, tint=BURSZTYN)
    st.put(KL.spr("mokra ulica", KL.ulica(2400, 240, 0.42, (44, 44, 58), (118, 108, 110), (146, 138, 134), None, mokra=True, seed=5427), rim=0, crop=False, pad=0),
           640, Y_ZIEMI, 0.68, w=2400, anchor=(0.5, 0.0), shadow=None, tint=(0.82, 0.78, 0.9))
    for x, b, a in ((X_LAT + 40, BURSZTYN, 0.42), (556, (1.0, 0.7, 0.35), 0.16), (1236, (1.0, 0.7, 0.35), 0.18), (60, (1.0, 0.4, 0.6), 0.22)):
        odbicie(st, x, b, 150, 150, a * (0.94 + 0.06 * math.sin(t * 3 + x)))
    W.deko(st, "hydrant", hydrant(), 1040, Y_ZIEMI - 58, h=92, p=0.70, napisy=False)
    W.latarnia(st, X_LAT, y=60, h=584, p=0.705, swieci=0.95 + 0.05 * math.sin(t * 11), barwa=BURSZTYN, plama_y=652)
    W.rampa(st)


def automat_free(st, t, nazwa, x, y, rot=0.0, wariant=1, fala=0.0, ton=(1.0, 0.94, 0.92)):
    """Automat tyłem na chodniku z kartką FREE na taśmie, która buja się w ruchu (fala — wychylenie w stopniach)."""
    h = 336
    W.rzecz(st, t, nazwa, W.automat_tyl(wariant, False, sk=1.5), x, y, h, W.P_LALKI - 0.004, rot=rot, tint=ton)
    a = math.radians(rot)
    dx = (W.AUT_TYL - W.AUT_W / 2) * h / W.AUT_H  # kartka wisi na tylnej ścianie, nie na boku
    kx, ky = x + math.sin(a) * 236 + math.cos(a) * dx, y - math.cos(a) * 236 + math.sin(a) * dx
    n = f"FREE ({nazwa})"
    W.rzecz(st, t, n, W.kartka(130, 92, "FREE"), kx, ky, 72, W.P_LALKI - 0.003, anchor=(0.5, 0.06), rot=rot + fala, tint=ton)
    K.uk(st, t).napis(n, (0.12, 0.25, 0.88, 0.9), "FREE", oprocz=("arakawa", "przechodzien"))


def s_b_rodzina(st, w, t, T):
    """PP, najazd: Arakawa od pierwszej klatki dopycha automat z drzwi magazynu na chodnik, kartka FREE kołysze się na taśmie;
    na „them” przechodzień wchodzi z lewej i dostawia obok drugi, identyczny; na „sink” płyta chodnika ugina się pod oboma;
    na „American branch” szyld AMERICAN BRANCH urywa się z jednego gwoździa i zostaje krzywo."""
    t_t, t_s, t_a = sl("b_rodzina", "them"), sl("b_rodzina", "sink"), sl("b_rodzina", "American")
    na = A.tor(t, (0.0, (640, 392)), (t_s, (640, 400)), (t_a - 0.25, (660, 392)), (t_a + 0.35, (724, 366)), (T, (728, 366)))
    A.kadr(st, t, T, "PP", na=na, ruch_="dojazd", seed=540, wstrzas=[(t_s + 0.02, 9), (t_a + 0.28, 5)], wejscie=(46, 0, 0.8))
    ugie = A.okno(t, t_s - 0.02, t_s + 0.1)
    ugie = ugie * (1 + 0.35 * math.exp(-5 * max(0.0, t - t_s - 0.1)) * math.cos(16 * (t - t_s - 0.1))) if ugie > 0 else 0.0
    if t < t_a:
        kat = 0.0
    else:
        dt = t - t_a
        kat = 13.0 * (1 - math.exp(-4.2 * dt) * math.cos(11 * dt))
    scena(st, w, t, szyld_kat=kat)
    p = W.P_LALKI
    # płyta chodnika pod automatami: pęka i zapada się w literę V
    xs = 566
    for s in (0, 1):
        st.put(KL.spr(f"płyta {s}", plyta(s)), xs - 186 if s == 0 else xs + 186, Y_STOP - 6, p - 0.012, w=190, anchor=(0.0, 0.2) if s == 0 else (1.0, 0.2),
               rot=(7.5 if s == 0 else -7.5) * ugie, shadow=None, tint=(0.86, 0.82, 0.92))
    x1 = A.tor(t, (-0.9, 830), (0.95, 668))
    x2 = A.tor(t, (t_t - 0.5, -190), (t_t + 0.95, 464), przestrzal=0.02)
    drz = 1.2 * math.sin(t * 38) * (1 - A.okno(t, 0.8, 1.0))
    osiad = 20 * ugie
    automat_free(st, t, "automat", x1, Y_STOP + osiad, -5.0 * ugie + drz * 0.4, fala=9 * math.sin(t * 6.5) * math.exp(-0.5 * t))
    if t > t_t - 0.5:
        d2 = 1.2 * math.sin(t * 41) * (1 - A.okno(t, t_t + 0.8, t_t + 1.0))
        automat_free(st, t, "drugi automat", x2, Y_STOP + osiad, 5.0 * ugie + d2 * 0.4, fala=9 * math.sin(t * 7) * math.exp(-0.9 * max(0, t - t_t - 0.6)))
    ton = (1.0, 0.94, 0.9)
    # Arakawa pcha z prawej, odskakuje, gdy płyta pęka, potem patrzy w górę na szyld
    xa = A.tor(t, (-0.9, 830 + 152), (0.95, 668 + 152), (1.3, 668 + 142), (t_s, 668 + 142), (t_s + 0.3, 668 + 168))
    bok = lambda szk: (x1 + 72, szk["bark_przod"][1] + 18)  # noqa: E731
    bok2 = lambda szk: (x1 + 84, szk["bark_tyl"][1] + 46)  # noqa: E731
    pcha = t < 1.15
    K.lalka(st, t, "arakawa", "arakawa", xa, y=Y_STOP, h=304, flip=-1.0, hop=6 if t < 0.95 else 0,
            lean=A.tor(t, (0.0, -9), (0.85, -7), (1.1, 1), (t_s, 0), (t_s + 0.2, 8), (t_s + 0.6, 2), (t_a, 2), (t_a + 0.4, 6)),
            przod=bok if pcha else A.siega((x1 + 66, 470), t, -2, -1.5, 1.15, 1.45, kat0=14), tyl=bok2 if pcha else A.tor(t, (t_s, 16), (t_s + 0.2, 70), (t_s + 0.8, 30), (t_a + 0.3, 30), (t_a + 0.6, 96)),
            mina=[(0.0, "neutral"), (t_t + 0.5, "zdziwienie"), (t_s, "strach")], kiwa=A.tor(t, (t_a, 0), (t_a + 0.35, 16)), tint=ton)
    if t > t_t - 0.5:
        xp = x2 - 172 - 18 * A.gladko(A.okno(t, t_s, t_s + 0.3))
        pch2 = t < t_t + 1.0
        otrz = 60 + 26 * math.sin(t * 17)  # otrzepuje dłonie: robota zrobiona
        K.lalka(st, t, "przechodzien", "przechodzien", xp, y=Y_STOP, h=322, flip=1.0, hop=7 if t < t_t + 0.95 else 0,
                lean=A.tor(t, (t_t, 9), (t_t + 0.95, 6), (t_t + 1.2, -2), (t_s, 0), (t_s + 0.2, -8), (t_s + 0.7, -2)),
                przod=(lambda szk: (x2 - 82, szk["bark_przod"][1] + 10)) if pch2 else (otrz if t < t_s else A.tor(t, (t_s, 60), (t_s + 0.25, 88), (t_s + 0.8, 20))),
                tyl=(lambda szk: (x2 - 84, szk["bark_tyl"][1] + 44)) if pch2 else (otrz + 8 * math.sin(t * 17 + 2) if t < t_s else A.tor(t, (t_s, 60), (t_s + 0.25, 80), (t_s + 0.8, 14))),
                mina=[(0.0, "radosc"), (t_s, "zdziwienie")], tint=ton)
    if ugie > 0:
        W.SW.dym(st, t, xs, Y_STOP + 10, p=p + 0.006, skala=0.5, seed=541, ile=3) if t < t_s + 0.7 else None
    u = K.uk(st, t)
    u.widac("automat", 0.6)
    W.swiatlo(st, w, t, dim=1.0, extra=(1.02, 0.98, 1.02))


# ---------- akt 5: kolejka do salonu ----------
NOCNY = (1.0, 0.94, 0.92)


def y_ch(p):
    """Linia chodnika na planie p: od styku z pierzeją (0,60) do krawężnika przy lalkach (0,81)."""
    return Y_ZIEMI + (Y_STOP - Y_ZIEMI) * (p - 0.60) / 0.21


@KL.klocek
def salon_arcade(seed=5441):
    """Front salonu gier (520 × 420): czarny gzyms z neonem ARCADE, dwie jasne witryny i otwarte drzwi z blaskiem; bez cudzych nazw."""
    parts = [(KL.R(4, 90, 516, 420), (54, 40, 78), dict(edge=2, shade=0.1)), (KL.R(0, 0, 520, 104), (36, 28, 52), dict(edge=2)), (KL.R(12, 12, 508, 92), (255, 96, 158), dict(cien=0)), (KL.R(20, 20, 500, 84), (30, 22, 44), dict(cien=0))]
    for x0, x1, k in ((22, 176, (120, 226, 232)), (344, 498, (255, 206, 120))):
        parts += [(KL.R(x0, 130, x1, 344), (28, 24, 40), dict(edge=2)), (KL.R(x0 + 10, 140, x1 - 10, 334), k, dict(cien=0, shade=0.1)), *[(KL.R(x0 + 18 + 44 * i, 214 + 10 * (i % 2), x0 + 52 + 44 * i, 334), (44, 40, 66), dict(edge=1)) for i in range(3)]]
    parts += [(KL.R(196, 124, 324, 420), (28, 24, 40), dict(edge=2)), (KL.R(208, 136, 312, 420), (255, 226, 170), dict(cien=0)), (KL.P([(208, 136), (234, 150), (234, 420), (208, 420)]), (170, 60, 90), dict(edge=1)), (KL.P([(312, 136), (286, 150), (286, 420), (312, 420)]), (170, 60, 90), dict(edge=1))]
    im = KL.sklej(520, 420, parts, seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (260, 53), "ARCADE", 58, (255, 214, 232), waga=900))


@KL.klocek
def zaulek(seed=5443):
    """Zaułek w pierzei (230 × 560): ciemny prześwit, ściany zbiegają się, w głębi latarnia i róż neonu."""
    return KL.sklej(230, 560, [(KL.R(0, 0, 230, 560), (26, 30, 52), dict(cien=0, kind="gladki")), (KL.E(120, 392, 44, 70), (150, 92, 104), dict(cien=0, edge=0)), (KL.E(120, 396, 22, 36), (255, 206, 140), dict(cien=0, edge=0)), (KL.P([(66, 470), (164, 470), (230, 560), (0, 560)]), (86, 80, 96), dict(edge=0)),
                               (KL.P([(0, 0), (66, 120), (66, 470), (0, 560)]), KL.sh(CEGLA, 0.72), dict(edge=2, shade=0.16)), (KL.P([(230, 0), (164, 120), (164, 470), (230, 560)]), KL.sh(CEGLA, 0.62), dict(edge=2, shade=0.16)), *[(KL.R(20, 150 + 90 * i, 44, 196 + 90 * i), (250, 204, 120) if i == 1 else (44, 48, 70), dict(edge=1)) for i in range(3)]], seed)


@KL.klocek
def ciezarowka(seed=5445):
    """Ciężarówka skrzyniowa z automatami (900 × 330), przodem w prawo: na pace rząd automatów tyłem, spiętych pasem."""
    k = (196, 74, 52)
    im = KL.sklej(900, 330, [(KL.R(6, 226, 640, 262), (90, 66, 54), dict(edge=2)), (KL.R(0, 256, 880, 280), (52, 52, 62), dict(edge=1)), (KL.P([(650, 250), (650, 84), (668, 66), (770, 66), (806, 150), (880, 166), (890, 180), (890, 262), (650, 262)]), k, dict(edge=3, shade=0.14)), (KL.P([(690, 90), (760, 90), (788, 150), (690, 150)]), (150, 190, 210), dict(edge=1)), (KL.R(866, 184, 890, 206), (255, 240, 180), dict(edge=1)),
                             *[(KL.E(x, 282, 42, 42), (34, 34, 42), dict(edge=2)) for x in (110, 210, 560, 800)], *[(KL.E(x, 282, 18, 18), (170, 172, 180), dict(edge=1)) for x in (110, 210, 560, 800)]], seed)
    for i in range(5):
        a = W.automat_tyl(i % 5, False).resize((int(222 * W.AUT_W / W.AUT_H), 222), Image.LANCZOS)
        im.alpha_composite(a, (20 + 122 * i, 8))
    KL.warstwa(im, lambda d: (d.line([(8, 120), (640, 112)], fill=(226, 190, 80, 255), width=9), d.line([(8, 120), (8, 228)], fill=(226, 190, 80, 255), width=9), d.line([(640, 112), (640, 228)], fill=(226, 190, 80, 255), width=9)))
    return im


@KL.klocek
def bilet_1(seed=5447):
    im = KL.sklej(110, 130, [(KL.R(50, 70, 60, 130), (180, 140, 90), dict(edge=1)), (KL.R(3, 3, 107, 80), (255, 236, 150), dict(edge=2, kind="gladki"))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (55, 42), "1st", 50, (180, 40, 60), waga=900))


KOLEJKA = ("gracz_1", "chlopak", "dziewczyna", "gracz_3", "przechodzien", "gracz_2", "mama", "gracz_4", "gosc", "babcia", "ekipa_2", "tata", "dziewczyna", "ekipa_1", "gracz_1", "chlopak")


def _reka_w_kolejce(i, t):
    """Co kto robi z rękami, czekając: (przód, tył) — każdy co innego, żeby tłum nie miał jednego sztywnego gestu."""
    f = math.sin(t * 4.2 + 1.9 * i)
    pt = lambda u, v, du=0.0, dv=0.0: W.dosieg(lambda s: s["punkt"](u + du, v + dv))  # noqa: E731
    return ((pt(196, 300), pt(176, 326, 0, 4 * f)),  # założone ręce
            (4 + 3 * f, 7 - 3 * f),  # wzdłuż ciała
            (pt(208, 246, 0, 4 * f), 8),  # poprawia kołnierz
            (pt(200, 262, 0, 3 * f), 9),  # zerka na zegarek
            (pt(190, 384), pt(120, 384)),  # ręce w kieszeniach
            (pt(214, 300, 6 * f, 12 * f), pt(196, 330)),  # liczy drobne na dłoni
            (152 + 14 * math.sin(t * 9 + i), 10),  # macha do kogoś
            (10, pt(132, 372, 0, 3 * f)))[(i * 5 + 1) % 8]  # ręka na biodrze


def s_usa_kolejka(st, w, t, T):
    """PO, jazda: nocna ulica; ciężarówka z automatami odjeżdża spod salonu, kamera rusza wzdłuż kolejki od drzwi ARCADE w lewo; na „tens of
    thousands” kolejka skręca za róg, a na „machines” wyprzedza nas druga pełna ciężarówka; na „American branch” krzywy szyld z prologu prostuje się na gwoździach; na „safe”
    z drugiej strony wchodzi początek kolejki (tabliczka 1st): zamknęła się w koło."""
    t_t, t_a, t_s = sl("usa_kolejka", "tens"), sl("usa_kolejka", "American"), sl("usa_kolejka", "safe")
    X0 = A.tor(t, (0.0, 2160), (0.5, 2120), (t_t, 1700), (3.3, 1240), (t_a - 0.1, 800), (t_a + 0.5, 700), (T, 660), przestrzal=0.0)
    A.kadr(st, t, T, "PO", na=(X0, 392), ruch_="stoi", seed=547)
    W.zbliz(st, A.tor(t, (0.0, 1.18), (t_t, 1.10), (t_a - 0.2, 1.08), (t_a + 0.35, 1.30), (t_s - 0.1, 1.22), (T, 1.12)))
    # szyld wisi krzywo jak w prologu; na „American branch” prostuje się
    if t < t_a - 0.02:
        kat = 13.0 + 0.8 * math.sin(t * 2.4)
    else:
        dt = t - t_a + 0.02
        kat = 13.0 * math.exp(-6.5 * dt) * math.cos(15 * dt)
    scena(st, w, t, szyld_kat=kat, ppoz=False, daleko=True)
    fx = lambda X: 640 + (X - 640) * 0.60 / 0.81  # noqa: E731  punkt lalek → punkt pierzei
    XA = 2270
    W.deko(st, "salon ARCADE", salon_arcade(), fx(XA), Y_ZIEMI + 2, h=392, p=P_FAS + 0.013, anchor=(0.5, 1.0), napisy=False)
    pul = 0.92 + 0.08 * math.sin(t * 13) * math.sin(t * 3.1)
    st.put(W.J.glow(), fx(XA), 250, P_FAS + 0.02, w=760, anchor=(0.5, 0.5), mode="add", alpha=0.5 * pul, shadow=None, tint=(1.0, 0.42, 0.64))
    st.put(W.J.glow(), fx(XA), 480, P_FAS + 0.02, w=560, anchor=(0.5, 0.5), mode="add", alpha=0.45, shadow=None, tint=(1.0, 0.86, 0.6))
    odbicie(st, fx(XA) + 60, (1.0, 0.45, 0.66), 420, 150, 0.42)
    ZAU = (1760, 1300)
    u = K.uk(st, t)
    for j, xz in enumerate(ZAU):
        W.deko(st, f"zaułek {j}", zaulek(), fx(xz), Y_ZIEMI + 4, h=540, p=P_FAS + 0.012, anchor=(0.5, 1.0), napisy=False)
        st.put(W.J.glow(), fx(xz) + 4, 470, P_FAS + 0.0125, w=300, anchor=(0.5, 0.5), mode="add", alpha=0.35, shadow=None, tint=(1.0, 0.74, 0.5))
        for i, (dx, p, h) in enumerate(((-16, 0.618, 150), (12, 0.640, 184), (-40, 0.675, 222), (46, 0.70, 246), (-84, 0.745, 276), (92, 0.755, 282))):  # za róg i z powrotem
            rz = f"zaułek {j} {i}"
            u.rzedy[rz] = p
            K.lalka(st, t, rz, KOLEJKA[(5 + i * 3 + j * 4) % 16], 640 + (xz - 640) * p / 0.81 + dx * p / 0.81, h=h, rzad=rz, y=y_ch(p) - (10 if i < 2 else 0), flip=1.0 if dx > 0 else -1.0, wejscie=False, hop=3 * abs(math.sin(t * 5 + i)), przod=10 + 6 * math.sin(t * 2 + i), tyl=14, kiwa=3 * math.sin(t * 2.3 + i * 1.3), tint=tuple(c * (0.62 + 0.38 * (i / 5)) for c in NOCNY), twarz_zakryta=True)
    # kolejka na chodniku: każdy drepcze po swojemu
    xs = [2156 - 98 * i for i in range(16)]
    k = 0
    for i, x in enumerate(xs):
        if any(abs(x - xz) < 150 for xz in ZAU):
            continue
        k += 1
        if abs(x - X0) > 760:
            continue
        krok = (t * 0.55 + i * 0.37) % 1.0
        x_ = x + 26 * A.gladko(min(1.0, krok * 2.2)) + 26 * int(t * 0.55 + i * 0.37)
        skacze = max(0.0, math.sin(t * 9 + i * 2)) * 10 * (i % 4 == 1)
        K.lalka(st, t, f"kolejka {i}", KOLEJKA[i], x_, y=Y_STOP, h=300 + (i * 7) % 24, flip=1.0, wejscie=False, hop=4 * (krok < 0.45) + skacze, przod=_reka_w_kolejce(i, t)[0], tyl=_reka_w_kolejce(i, t)[1], lean=2 * math.sin(t * 2.1 + i), kiwa=(4, -6, 2, 7)[i % 4] + 3 * math.sin(t * 2.6 + i * 1.7), mina=("radosc", "neutral", "zdziwienie", "radosc")[(i + int(t * 0.7)) % 4], tint=NOCNY, glebia=0.0006 * i)
    # pierwszy w kolejce: przy drzwiach salonu, a na „safe” wchodzi z lewej, za plecami ostatniego
    xp = 2262 if t < 3.0 else A.tor(t, (t_s - 0.55, 40), (t_s + 0.32, 372), (T, 392))
    if t < 3.0 or t > t_s - 0.6:
        szk = K.lalka(st, t, "pierwszy w kolejce", "dziecko_1", xp, y=Y_STOP, h=236, flip=1.0, wejscie=False, hop=7 if t_s - 0.6 < t < t_s + 0.3 else 5 * max(0, math.sin(t * 8)), przod=138 + 8 * math.sin(t * 6), tyl=18, mina="radosc", kiwa=-4 + 4 * math.sin(t * 3), tint=NOCNY, glebia=0.012, twarz_zakryta=t < 1.6)  # na początku mija go ciężarówka
        if szk:
            hx, hy = szk["przod"]["dlon"]
            W.rzecz(st, t, "tabliczka 1st", bilet_1(), hx, hy + 8, 92, szk["p"] + 0.004, anchor=(0.5, 0.95), rot=5 * math.sin(t * 6))
            if t > t_s + 0.1:
                K.uk(st, t).napis("tabliczka 1st", (0.1, 0.08, 0.9, 0.58), "1st", oprocz=())
    # ostatni w kolejce: ogląda się, bo za nim staje pierwszy
    og = t > t_s + 0.05
    K.lalka(st, t, "ostatni w kolejce", "gracz_4", 552, y=Y_STOP, h=312, flip=1.0 if not og else A.zwrot(t, t_s + 0.05, 1.0, -1.0, dl=0.2), wejscie=False, przod=16, tyl=14, kiwa=A.tor(t, (0, 2), (t_s + 0.1, 0), (t_s + 0.4, 12), (T, 12)), mina=[(0.0, "neutral"), (t_s + 0.2, "zdziwienie")], tint=NOCNY) if t > 3.2 else None
    # ciężarówki: pierwsza rusza spod salonu w prawo; druga, na „thousands of machines”, wyprzedza kamerę wzdłuż kolejki w lewo
    for nr, xc, s_ in ((0, 2120 + 60 * t + 300 * t * t, 1.0), (1, A.tor(t, (2.35, 2420), (3.35, 1250), (4.35, -160), (4.9, -900), przestrzal=0.0), -1.0)):
        if abs(xc - X0) > 1180 or (nr == 1 and not 2.35 < t < 4.9):
            continue
        tr = 2.0 * math.sin(t * 38 + nr)
        pc = P.rampa - 0.006 + 0.0002 * nr
        W.rzecz(st, t, f"ciężarówka {nr}", ciezarowka(), xc, 716 + 0.5 * tr, 262, pc, rot=-0.8 * s_ + 0.2 * tr, sx=s_)
        W.para(st, t, xc - 372 * s_, 690, pc + 0.001, n=6, wys=60, szer=70, okres=0.7, h=60, alpha=0.7, seed=9, tint=(0.62, 0.6, 0.66))
        st.put(W.J.glow(), xc + 390 * s_, 640, pc + 0.002, w=420, anchor=(0.5, 0.5), mode="add", alpha=0.4, shadow=None, tint=(1.0, 0.92, 0.66))
    W.swiatlo(st, w, t, dim=1.04, extra=(1.02, 0.98, 1.02))


# ---------- akt 6: sława ----------

@KL.klocek
def kino(seed=5451):
    """Front kina (900 × 620): złoty daszek z żarówkami, kolumny, cztery pary drzwi; na daszku czyste pole i zasłony — bez napisów."""
    b, z = (124, 32, 46), (216, 170, 80)
    parts = [(KL.R(20, 60, 880, 620), b, dict(edge=2, shade=0.12)), *[(KL.R(x, 90, x + 46, 620), KL.sh(z, 0.92), dict(edge=2, shade=0.18)) for x in (40, 236, 618, 814)]]
    for x in (300, 456):
        parts += [(KL.R(x, 330, x + 144, 620), (70, 26, 34), dict(edge=2)), (KL.R(x + 10, 342, x + 68, 620), (255, 220, 150), dict(edge=1)), (KL.R(x + 76, 342, x + 134, 620), (255, 220, 150), dict(edge=1)), (KL.R(x + 60, 470, x + 66, 510), z), (KL.R(x + 78, 470, x + 84, 510), z)]
    for x in (98, 676):
        parts += [(KL.R(x, 340, x + 126, 560), z, dict(edge=2)), (KL.R(x + 10, 350, x + 116, 550), (52, 74, 116), dict(edge=1)), (KL.E(x + 63, 430, 32, 32), (240, 214, 120), dict(edge=1))]
    parts += [(KL.P([(0, 170), (900, 170), (860, 262), (40, 262)]), z, dict(edge=3, shade=0.14)), (KL.P([(24, 184), (876, 184), (846, 246), (54, 246)]), (252, 244, 222), dict(edge=1)), (KL.R(330, 0, 570, 172), b, dict(edge=2)), (KL.R(346, 12, 554, 160), z, dict(edge=1)), (KL.R(358, 24, 542, 148), KL.sh(b, 1.2), dict(edge=1))]
    parts += [(KL.E(30 + 44 * i, 176, 8, 8), (255, 244, 190), dict(edge=0)) for i in range(20)] + [(KL.E(48 + 42.5 * i, 256, 8, 8), (255, 244, 190), dict(edge=0)) for i in range(20)]
    return KL.sklej(900, 620, parts, seed)


@KL.klocek
def tablica_gwiazdy(seed=5453):
    """Tablica z gwiazdą i napisem GAME MAKER (380 × 250)."""
    gw = [(190 + (74 if i % 2 == 0 else 31) * math.sin(math.pi * i / 5), 82 - (74 if i % 2 == 0 else 31) * math.cos(math.pi * i / 5)) for i in range(10)]
    im = KL.sklej(380, 250, [(KL.R(4, 118, 376, 246), (46, 62, 104), dict(edge=2, shade=0.1)), (KL.R(14, 128, 366, 236), (252, 244, 220), dict(edge=1)), (KL.P(gw), (246, 196, 72), dict(edge=3, shade=0.12))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (190, 183), "GAME MAKER", 44, (170, 40, 60), waga=900))


@KL.klocek
def plaszcz(seed=5455):
    k = (112, 116, 132)
    return KL.sklej(110, 170, [(KL.P([(24, 8), (86, 8), (104, 150), (80, 166), (54, 158), (28, 166), (6, 150)]), k, dict(edge=2, shade=0.2)), (KL.P([(40, 8), (56, 60), (70, 8)]), KL.sh(k, 0.7), dict(edge=1)), (KL.L([(56, 60), (54, 156)], 4), KL.sh(k, 0.6))], seed)


@KL.klocek
def aparat(seed=5457):
    return KL.sklej(80, 90, [(KL.E(24, 24, 22, 22), (224, 228, 236), dict(edge=1)), (KL.R(20, 44, 28, 60), (90, 92, 100)), (KL.R(8, 40, 74, 86), (44, 46, 56), dict(edge=2)), (KL.E(46, 63, 16, 16), (110, 130, 150), dict(edge=1)), (KL.E(46, 63, 8, 8), (30, 34, 46))], seed)


def s_sl_slawa(st, w, t, T):
    """Z, odjazd: flesze przed kinem, Miyamoto z ołówkiem za uchem mruży oczy na czerwonym dywanie; na „most famous” na nitkach zjeżdża tablica
    z gwiazdą i napisem GAME MAKER; na „world” kamera odjeżdża: na skraju dywanu Yokoi trzyma mu płaszcz i też się uśmiecha."""
    from pracownia81 import olowek_za_uchem
    t_m, t_w = sl("sl_slawa", "most"), sl("sl_slawa", "world")
    t_od = t_w - 0.45
    A.kadr(st, t, T, "Z", na=A.tor(t, (0.0, (640, 420)), (t_m - 0.1, (640, 414)), (t_m + 0.5, (640, 396)), (t_od, (640, 396)), (t_od + 0.55, (590, 380)), (T, (586, 380))), ruch_="stoi", seed=561, wejscie=(-50, 0, 0.5))
    W.zbliz(st, A.tor(t, (0.0, 1.06), (t_m - 0.1, 1.0), (t_m + 0.5, 0.82), (t_od, 0.84), (t_od + 0.55, 0.60), (T, 0.61)))
    scena(st, w, t, szyld=False, ppoz=False)
    W.deko(st, "kino", kino(), 640, Y_ZIEMI + 4, h=620, p=P_FAS + 0.02, anchor=(0.5, 1.0), napisy=False)
    for i in range(20):  # biegnące żarówki
        if (i + int(t * 9)) % 3 == 0:
            st.put(W.J.glow(), 640 - 450 + 30 + 44 * i, Y_ZIEMI + 4 - 620 + 176, P_FAS + 0.021, w=64, anchor=(0.5, 0.5), mode="add", alpha=0.8, shadow=None, tint=(1.0, 0.86, 0.5))
    st.put(W.J.glow(), 640, 470, P_FAS + 0.022, w=900, anchor=(0.5, 0.5), mode="add", alpha=0.36, shadow=None, tint=(1.0, 0.84, 0.54))
    # dywan i słupki z liną
    st.put(KL.spr("czerwony dywan", W.arkusz(900, 130, [(KL.P([(250, 2), (650, 2), (880, 128), (20, 128)]), (186, 36, 44), dict(edge=2, shade=0.08)), (KL.P([(268, 2), (282, 2), (66, 128), (44, 128)]), (226, 178, 84), dict(cien=0)), (KL.P([(618, 2), (632, 2), (856, 128), (834, 128)]), (226, 178, 84), dict(cien=0))], 5459), rim=0), 640, Y_ZIEMI + 4, 0.70, w=1000, anchor=(0.5, 0.0), shadow=None)
    for s_ in (-1, 1):
        a, b = (640 + s_ * 250, 640), (640 + s_ * 420, 668)
        for x, y in (a, b):
            st.put(KL.spr("słupek", W.arkusz(40, 150, [(KL.E(20, 142, 18, 7), (206, 164, 84), dict(edge=1)), (KL.R(16, 20, 24, 142), (206, 164, 84), dict(edge=1)), (KL.E(20, 14, 10, 10), (236, 196, 110), dict(edge=1))], 5461)), x, y, 0.80, h=136, anchor=(0.5, 1.0), shadow=(2, 4, 5, 0.4))
        W.kabel(st, [a[:1] + (a[1] - 116,), b[:1] + (b[1] - 116,)], 0.801, width=9, color=(150, 30, 44), zwis=26)
    # flesze: krótkie białe błyski za plecami fotografów, od pierwszej klatki
    r = W.SW._rnd
    fl = 0.0
    for i in range(24):
        t0 = -0.02 + i * 0.235 + 0.12 * r(900 + i)
        k = A.puls(t, t0, 0.02, 0.03, 0.12)
        if k > 0:
            x = (170 + 260 * r(910 + i)) if i % 2 else (860 + 260 * r(920 + i))
            y = 560 + 70 * r(930 + i)
            fl = max(fl, k)
            st.put(W.J.glow(), x, y, 0.872, w=520, anchor=(0.5, 0.5), mode="add", alpha=1.0 * k, shadow=None, tint=(0.95, 0.98, 1.1))
            st.put(W.J.glow(), x, y, 0.873, w=130, anchor=(0.5, 0.5), mode="add", alpha=1.0 * k, shadow=None)
    # Miyamoto: mruży oczy, zasłania się dłonią, macha
    zas = A.gladko(A.okno(t, 0.35, 0.6)) * (1 - A.gladko(A.okno(t, 1.35, 1.7)))
    mach = A.okno(t, t_m + 0.7, t_m + 1.0)
    mr = "zamkniete" if fl > 0.35 or t < 0.3 else None
    kw = dict(oczy=mr) if mr else {}
    szk = K.lalka(st, t, "miyamoto", "miyamoto", 640, y=Y_STOP + 14, h=316, flip=1.0, wejscie=False, przod=W.dosieg(lambda s: W.mix(W.mix(s["punkt"](206, 430), (s["punkt"](226, 110)), zas), (s["punkt"](236 + 14 * math.sin(t * 9), 150)), mach)), tyl=14 + 3 * math.sin(t * 2), kiwa=A.tor(t, (0, -4), (0.5, 10), (1.4, 6), (t_m + 0.2, -10), (t_m + 0.8, -4), (t_od + 0.5, 4), (T, 2)), lean=A.tor(t, (0, -4), (0.5, -3), (1.6, 0)), mina=[(0.0, "zdziwienie"), (t_m + 0.4, "radosc")], tint=(1.03, 0.98, 0.95), **kw)
    olowek_za_uchem(st, t, szk)
    # tablica na nitkach
    zj = A.ruch(A.okno(t, t_m - 0.12, t_m + 0.42), 0.0, 0.08)
    if zj > 0:
        XT, YT = 640, -190 + 340 * zj
        rot = 3.0 * math.exp(-1.4 * max(0, t - t_m - 0.4)) * math.sin(t * 7)
        for s_ in (-90, 90):
            st.line([(XT + s_ * 1.02, -400), (XT + s_, YT + 84)], W.P_LALKI - 0.012, width=2, color=(226, 216, 190), alpha=0.85)
        W.deko(st, "tablica GAME MAKER", tablica_gwiazdy(), XT, YT, h=192, p=W.P_LALKI - 0.011, anchor=(0.5, 0.0), rot=rot, napisy=t > t_m + 0.5, oprocz=("miyamoto",))
        st.put(W.J.glow(), XT, YT + 62, W.P_LALKI - 0.0105, w=300, anchor=(0.5, 0.5), mode="add", alpha=0.4 + 0.1 * math.sin(t * 8), shadow=None, tint=(1.0, 0.86, 0.46))
    # Yokoi z płaszczem na skraju dywanu
    yo = K.lalka(st, t, "yokoi", "yokoi_garnitur", 262, y=Y_STOP + 14, h=318, flip=1.0, wejscie=False, przod=W.dosieg(lambda s: s["punkt"](214, 330)), tyl=12, kiwa=A.tor(t, (0, 0), (t_od, -2), (t_w + 0.2, -8), (T, -6)), lean=1.2 * math.sin(t * 1.5), mina="radosc", tint=(0.98, 0.95, 0.95))
    if yo:
        hx, hy = yo["przod"]["dlon"]
        W.rzecz(st, t, "płaszcz", plaszcz(), hx, hy - 8, 150, yo["p"] + 0.005, anchor=(0.5, 0.06), rot=2.5 * math.sin(t * 1.9))
    # fotografowie: plecy w dole kadru, aparaty w górze
    for i, (x, h, key) in enumerate(((120, 250, "gosc"), (930, 256, "gracz_4"), (1056, 244, "przechodzien"), (1186, 252, "gosc"))):
        K.uk(st, t).rzedy["fotografowie"] = 0.866
        f = K.lalka(st, t, f"fotograf {i}", key, x, y=812, h=h + 60, rzad="fotografowie", flip=1.0 if x < 640 else -1.0, wejscie=False, przod=W.dosieg(lambda s: s["punkt"](214, 150)), tyl=W.dosieg(lambda s: s["punkt"](200, 170), "tyl"), kiwa=-6 + 3 * math.sin(t * 3 + i), hop=3 * abs(math.sin(t * 4 + i)), tint=(0.42, 0.42, 0.54), twarz_zakryta=True, shadow=None)
        if f:
            hx, hy = f["przod"]["dlon"]
            st.put(KL.spr("aparat", aparat()), hx, hy, f["p"] + 0.003, h=60, anchor=(0.5, 0.7), sx=f["flip"], shadow=None, tint=(0.6, 0.6, 0.72))
    W.swiatlo(st, w, t, dim=1.0 + 0.10 * fl, extra=(1.03, 0.99, 1.0))
