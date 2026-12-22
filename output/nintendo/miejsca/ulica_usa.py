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


def scena(st, w, t, szyld_kat=0.0, dziura=0.0, drzwi_otw=True, szyld=True):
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
