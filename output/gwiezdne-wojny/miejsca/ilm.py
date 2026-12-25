"""Magazyn efektów (`ilm`): blaszana hala, brama na łańcuchu, stoły na kozłach, papierowe miasto.

Warianty w jednym pliku: A — z zewnątrz, parking w południe, lato 1975 (`ilm_magazyn`), B — w środku, stoły w głąb i puste skrzynie, 1976
(`ilm_garstka`, akt 3), C — miasto z kartonu pod sam dach, lata 80. (`wielkie`, akt 4).
"""
from wspolne import *  # noqa: F401,F403
from wspolne import A, CX, GL, GL2, KL, P_LALKI, P_SC, POD_Y, RECE, STOPY, TLO, Image, ImageDraw, math, np

UPAL, ASFALT, RDZA, BLEKIT = (243, 223, 179), (106, 98, 92), (178, 82, 47), (140, 195, 214)
BR = (478, 300, 802, 606)  # otwór bramy


@KL.klocek
def _niebo_a(w=2300, h=960, seed=901):
    """Wybielone upałem niebo, słońce wycięte z bibuły, płowe wzgórza."""
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (206, 224, 220), TLO), (KL.E(980, 380, 96, 96), (255, 244, 206), GL), (KL.E(980, 380, 72, 72), (255, 236, 160), GL),
                         (KL.P([(0, 700), (300, 610), (620, 660), (980, 590), (1400, 650), (1800, 596), (w, 660), (w, h), (0, h)]), (206, 186, 140), GL)], seed)
    return im


@KL.klocek
def _hala(w=1500, h=640, seed=903):
    """Front blaszanej hali: falista blacha, płaski szczyt, wywietrzniki; otwór bramy wycięty. x = 0 arkusza to x = −110 sceny, y = 0 to 60."""
    k = (214, 206, 186)
    im = KL.sklej(w, h, [(KL.P([(20, 130), (w / 2, 34), (w - 20, 130), (w - 20, h), (20, h)]), k, dict(kind="gladki", contrast=0.8, edge=2)), (KL.P([(0, 138), (w / 2, 30), (w, 138), (w, 116), (w / 2, 6), (0, 116)]), KL.sh(RDZA, 0.86), GL2),
                         (KL.R(w / 2 - 60, 92, w / 2 + 60, 150), KL.sh(k, 0.62), GL2), (KL.R(20, h - 64, w - 20, h), KL.sh(k, 0.72), GL)], seed)

    def rys(d):
        for x in range(34, w - 24, 24):
            y0 = 132 - 92 * (1 - abs(x - w / 2) / (w / 2)) + 12
            d.line([(x, y0), (x, h - 4)], fill=KL.sh(k, 0.82) + (150,), width=4)
            d.line([(x + 5, y0), (x + 5, h - 4)], fill=(250, 244, 226, 120), width=2)
        for i in range(5):
            d.line([(w / 2 - 52, 102 + i * 10), (w / 2 + 52, 102 + i * 10)], fill=(90, 80, 70, 220), width=4)
        for x, y in ((90, 300), (1330, 420), (230, 520), (1240, 250)):
            d.polygon([(x, y), (x + 16, y + 4), (x + 10, y + 60), (x + 3, y + 90)], fill=(168, 92, 58, 90))
    KL.warstwa(im, rys)
    x0, y0, x1, y1 = BR
    return KL.wytnij(im, [(x0 + 110, y0 - 60, x1 + 110, h)])


@KL.klocek
def _wnetrze_h(w=460, h=380, seed=905):
    """Ciemne wnętrze hali: regały, żarówka, stół."""
    k = (86, 74, 66)
    return KL.sklej(w, h, [(KL.R(0, 0, w, h), k, TLO), (KL.R(0, h - 60, w, h), KL.sh(k, 1.25), GL)] + [(KL.R(x, 90, x + 90, h - 58), KL.sh(k, 0.72), GL) for x in (40, 330)] + [(KL.R(x + 8, y, x + 82, y + 30), c, GL) for x in (40, 330) for y, c in ((112, (150, 118, 82)), (170, (120, 96, 78)), (228, (160, 128, 88)))]
                    + [(KL.E(w / 2, 84, 13, 16), (255, 226, 150), GL)], seed)


@KL.klocek
def _roleta_b(w=344, h=320, seed=907):
    """Rdzawa brama z blachy zwijana w górę."""
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h - 4), RDZA, dict(kind="gladki", contrast=1.0, edge=1)), (KL.R(0, h - 18, w, h), KL.sh(RDZA, 0.7), GL2)], seed)
    return KL.warstwa(im, lambda d: [d.line([(0, y), (w, y)], fill=KL.sh(RDZA, 0.74 if i % 2 else 1.24) + (220,), width=3) for i, y in enumerate(range(8, h - 18, 10))])


@KL.klocek
def _rama_b(w=380, h=332, seed=909):
    """Futryna bramy: dwa słupki i belka z rolką (osobny kawałek, bo wyjeżdża razem z basenem)."""
    k = (122, 72, 48)
    return KL.sklej(w, h, [(KL.R(3, 8, 27, h), k, GL2), (KL.R(w - 27, 8, w - 3, h), k, GL2), (KL.R(0, 3, w, 32), KL.sh(k, 1.2), GL2), (KL.E(20, 18, 11, 11), KL.sh(k, 0.6), GL), (KL.E(w - 20, 18, 11, 11), KL.sh(k, 0.6), GL)], seed)


@KL.klocek
def _lancuch(h=330, seed=911):
    im = Image.new("RGBA", (18, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i in range(h // 13):
        d.ellipse([4, i * 13, 14, i * 13 + 15], outline=(74, 68, 66, 255), width=3)
    return im


@KL.klocek
def _pas_asfaltu(i=0, w=2400, h=34, seed=913):
    """Jeden pas asfaltu z kawałkiem białych linii parkingu; pasy falują względem siebie od gorąca."""
    k = KL.sh(ASFALT, 1.18 - 0.05 * i)
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), k, dict(kind="gladki", contrast=0.8, rough=0, cien=0))], seed + i)

    def rys(d):
        for x in range(60, w, 230):
            s = (x - w / 2) * 0.10
            a, b = x + s * i, x + s * (i + 1)
            d.polygon([(a, 0), (a + 11 + 2 * i, 0), (b + 13 + 2 * i, h), (b, h)], fill=(236, 228, 206, 225))
    return KL.warstwa(im, rys)


@KL.klocek
def basen(w=430, seed=915):
    """Dmuchany basen włożony na siebie jak koło ratunkowe: trzy pierścienie."""
    h = int(w * 0.31)
    a, b, c = (70, 150, 190), (246, 236, 208), (236, 120, 84)
    parts = [(KL.M(KL.R(h * 0.17, y, w - h * 0.17, y + h * 0.31), KL.E(h * 0.17, y + h * 0.155, h * 0.16, h * 0.155), KL.E(w - h * 0.17, y + h * 0.155, h * 0.16, h * 0.155)), k, dict(edge=2, shade=0.3)) for y, k in ((h * 0.66, a), (h * 0.34, b), (h * 0.02, c))]
    im = KL.sklej(w, h, parts, seed)
    return KL.warstwa(im, lambda d: [d.line([(h * 0.3, h * (0.10 + 0.32 * i)), (w * 0.44, h * (0.10 + 0.32 * i))], fill=(255, 255, 255, 170), width=5) for i in range(3)])


@KL.klocek
def _wiertarka(w=110, seed=917):
    h = int(w * 0.62)
    return KL.sklej(w, h, [(KL.R(w * 0.70, h * 0.24, w - 2, h * 0.32), (110, 112, 118), GL), (KL.P([(w * 0.55, h * 0.12), (w * 0.74, h * 0.2), (w * 0.74, h * 0.38), (w * 0.55, h * 0.46)]), (90, 92, 98), GL), (KL.R(w * 0.1, h * 0.06, w * 0.58, h * 0.52), (224, 111, 44), dict(edge=2, shade=0.2)),
                           (KL.P([(w * 0.14, h * 0.48), (w * 0.34, h * 0.48), (w * 0.30, h - 3), (w * 0.10, h - 3)]), (60, 58, 64), GL2)], seed)


@KL.klocek
def _pudlo_rur(w=170, h=170, seed=919):
    """Karton pełen rurek, listewek i kabli."""
    k = (196, 154, 99)
    return KL.sklej(w, h, [(KL.L([(50, 80), (34, 8)], 11), (150, 152, 158), GL), (KL.L([(84, 80), (92, 4)], 9), (214, 176, 110), GL), (KL.L([(112, 80), (140, 20)], 12), (224, 111, 44), GL), (KL.R(8, 66, w - 8, h - 3), k, dict(edge=2, shade=0.1)), (KL.R(8, 66, w - 8, 82), KL.sh(k, 1.18), GL), (KL.R(w / 2 - 12, 82, w / 2 + 12, h - 3), KL.sh(k, 0.86), GL)], seed)


def scena_a(st, t, brama=1.0, rama=True):
    """Parking i hala; brama — jak wysoko zwinięta roleta (0..1); rama — futryna jeszcze na miejscu."""
    u = uk(st, t)
    tlo(st, _niebo_a(), p=0.40)
    x0, y0, x1, y1 = BR
    with u.obiekt("wnętrze hali", "dekoracja", rzad="korytarz", p=0.47):
        st.put(KL.spr("wnętrze hali", _wnetrze_h(), rim=0, crop=False, pad=0), (x0 + x1) / 2, y1 + 30, 0.47, w=470, anchor=(0.5, 1.0), shadow=None)
    if brama < 0.97:
        with u.obiekt("roleta", "dekoracja", rzad="sciana", p=P_SC - 0.004):
            st.put(KL.spr("roleta", _roleta_b(), rim=0, crop=False, pad=0), (x0 + x1) / 2, y0 - 2 + (y1 - y0) * (1 - brama) + 6, P_SC - 0.004, w=x1 - x0 + 14, anchor=(0.5, 1.0), shadow=(0, 8, 8, 0.4))
    with u.obiekt("hala", "dekoracja", rzad="sciana", p=P_SC):
        st.put(KL.spr("hala", _hala(), rim=2, crop=False, pad=0), -110, 60, P_SC, w=1500, anchor=(0.0, 0.0), shadow=(0, 6, 10, 0.4))
    if rama:
        klad(st, "futryna", _rama_b(), (x0 + x1) / 2, y1 + 4, P_SC + 0.004, w=x1 - x0 + 46, rodzaj="dekoracja", blur=0)
    with u.obiekt("asfalt", "dekoracja", rzad="podloga", p=P.droga):
        for i in range(6):
            st.put(KL.spr(f"asfalt {i}", _pas_asfaltu(i), rim=0, crop=False, pad=0), CX + (5.0 - 0.5 * i) * math.sin(t * 5.2 + i * 1.15), 604 + 24 * i, P.droga, w=2400, anchor=(0.5, 0.0), shadow=None, z=0.0001 * i)


def cz_ilm_magazyn():
    fi, stu = sl("ilm_magazyn", "filled"), sl("ilm_magazyn", "students")
    return dict(brama=0.0, otwarta=1.25, wchodzi=min(fi + 0.05, stu - 0.80), drugi=min(fi + 0.55, stu - 0.36), klinuje=stu + 0.12, puszcza=stu + 1.15)


def s_ilm_magazyn(st, w, t, T):
    """Lucas podciąga bramę na łańcuchu; wchodzą studentka z wiertarką i brodacz z pudłem, a dmuchany basen klinuje się i wchodzi razem z futryną."""
    cz = cz_ilm_magazyn()
    ot, we, dr, kl, pu = cz["otwarta"], cz["wchodzi"], cz["drugi"], cz["klinuje"], cz["puszcza"]
    kadr(st, t, T, "PO", na=(640, 412 + 10 * A.okno(t, 0, kl)), ruch_="stoi", pf=P_LALKI, seed=24, drift=0.5, mnoznik=1.20 + 0.18 * A.gladko(A.okno(t, 0.1, kl)), wejscie=(0, -30, 0.5), wstrzas=[(kl, 6), (pu, 9)])
    u = uk(st, t)
    x0, y0, x1, y1 = BR
    sr = (x0 + x1) / 2
    q = A.okno(t, -0.35, ot)
    skok = math.floor(q * 4) / 4 + 0.25 * A.gladko(min(1.0, (q * 4 % 1.0) * 1.7))  # łańcuch idzie szarpnięciami
    br = min(1.0, skok)
    scena_a(st, t, brama=br, rama=t < pu)
    # Lucas przy łańcuchu, potem macha im ręką
    ciag = abs(math.sin(q * 4 * math.pi)) * (t < ot)
    LX = 900
    klad(st, "łańcuch", _lancuch(), 850, 306, P_SC + 0.03, h=300, rodzaj="dekoracja", anchor=(0.5, 0.0), rot=1.6 * math.sin(t * 6) * (1 if t < ot else 0.5), blur=0)
    zapr = A.gladko(A.okno(t, ot, ot + 0.35))

    def reka(s, dy):
        a = (850, 440 + dy + 58 * ciag)
        b = s["punkt"](252, 262 + 22 * math.sin(t * 8))
        return a[0] + (b[0] - a[0]) * zapr, a[1] + (b[1] - a[1]) * zapr
    L = u.lalka("Lucas", "lucas75", LX, 356, y=STOPY - 48, flip=-1.0, lean=-4 * ciag, przod=blisko(lambda s: reka(s, 0)), tyl=blisko(lambda s: reka(s, 36), "tyl") if zapr < 0.5 else 14, mina=[(0, "zlosc"), (ot, "radosc"), (kl + 0.1, "zdziwienie"), (pu + 0.1, "strach")], wejscie=False, kiwa=5 * math.sin(t * 5) * zapr)
    kapelusz_na(st, t, L, stempel_=True)

    def wchodzi(nazwa, key, x_od, t_od, t_prog, rzecz_img, wys, h_rz, kotw, **kw):
        """Idzie przez parking do progu, potem w głąb hali i znika za ścianą."""
        if t < t_od:
            return
        kier = 1.0 if x_od < sr else -1.0
        r = A.chod(t, (t_od, x_od), (t_prog, sr - 40 * kier))
        gl = A.okno(t, t_prog, t_prog + 0.35)
        x = r["x"] + 260 * kier * A.gladko(A.okno(t, t_prog + 0.1, t_prog + 0.95))
        if abs(x - sr) > 226 and gl >= 1:
            return
        s = u.lalka(nazwa, key, x, wys, y=STOPY - 30 - 46 * gl, flip=kier, hop=r["hop"] or 5 * (t < t_prog + 0.95), lean=r["lean"], przod=lambda z: z["punkt"](238, 300), tyl=lambda z: z["punkt"](222, 316), rzad="lalki" if gl <= 0 else ("lalki", "korytarz", A.gladko(gl)), wejscie=False, mina="radosc", twarz_zakryta=gl > 0, **kw)
        hx, hy = s["przod"]["dlon"]
        klad(st, f"rzecz: {nazwa}", rzecz_img, hx + 6 * kier, hy + 4, s["p"] + 0.0012, h=h_rz, anchor=kotw, sx=kier, z=0.05, blur=0, cien=(4, 6, 6, 0.4))
    wchodzi("studentka", "studentka", 90, 0.35, we, _wiertarka(), 344, 46, (0.22, 0.7))
    wchodzi("brodacz", "brodacz", 1290, 0.75, dr, _pudlo_rur(), 366, 116, (0.5, 0.62))
    # basen: na głowie, szerszy niż brama
    t_b = kl - 1.55
    if t > t_b:
        r = A.chod(t, (t_b, 30), (kl, sr))
        pch = A.okno(t, kl, pu)
        napor = abs(math.sin((t - kl) * 9)) * (kl < t < pu)
        gl = A.okno(t, pu, pu + 0.4)
        if t < pu + 1.0:
            s = u.lalka("człowiek z basenem", "basenowiec", r["x"] + 10 * napor, 352, y=STOPY - 34 - 34 * A.okno(t, kl - 0.3, kl) - 12 * gl, flip=1.0, hop=r["hop"], lean=r["lean"] + 8 * napor, przod=lambda z: z["punkt"](262, 322), tyl=lambda z: z["punkt"](70, 326), rzad="lalki" if gl <= 0 else ("lalki", "korytarz", A.gladko(gl)), wejscie=False,
                        mina=[(t_b, "radosc"), (kl, "zlosc"), (pu, "zdziwienie")], twarz_zakryta=True)
            gx, gy = s["punkt"](168, 452)
            sq = 0.12 * pch + 0.05 * napor
            pb = P_LALKI + 0.0012 if gl <= 0 else s["p"] + 0.0012
            klad(st, "dmuchany basen", basen(), gx, gy + 16, pb, w=396 - 60 * A.gladko(gl), rodzaj="rzecz", sx=1 - sq, sy=1 + 1.6 * sq, rot=3 * math.sin(t * 9) * (t < kl) + 3 * napor, cien=(8, 10, 10, 0.4), blur=0)
            if gl > 0:  # futryna i roleta jadą do środka razem z basenem
                klad(st, "wyrwana futryna", _rama_b(), sr + 6, y1 + 4 - 6 * gl, s["p"] + 0.002, w=(x1 - x0 + 46) * (1 - 0.18 * A.gladko(gl)), rodzaj="rzecz", rot=9 * A.gladko(gl), cien=(6, 8, 10, 0.4), blur=0)
            for i, xx in enumerate((x0, x1)):
                kreski(st, t, kl, xx, 510, P_LALKI + 0.004, r=54, ile=8, trwa=0.2)
        for i, xx in enumerate((x0 + 10, sr, x1 - 10)):
            kurz(st, t, pu + 0.03 * i, xx, y1 + 8, P_LALKI - 0.02, sila=1.5, ile=8, seed=11 + i, trwa=0.9)
    podpis(st, t, "VAN NUYS, 1975", 300, 262, t0=0.05, trwanie=2.6)
    for i in range(5):  # drgające powietrze nad asfaltem
        klad(st, f"drganie {i}", _drganie(i % 2), 250 + 210 * i + 8 * math.sin(t * 3 + i), 640 - ((t * 26 + 31 * i) % 60), P_LALKI + 0.01, w=190, rodzaj="dekoracja", anchor=(0.5, 0.5), cien=None, alpha=0.30, mode="add", sx=1 if i % 2 else -1)
    rampa(st)
    swiatlo(st, w, t, barwa=(1.08, 1.02, 0.90), dim=1.08)


@KL.klocek
def _drganie(i=0, w=200, h=40):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for j in range(3):
        d.line([(x, 8 + 11 * j + 4 * math.sin(x * 0.10 + j + i * 2)) for x in range(8 + 14 * j, w - 8 - 18 * j, 4)], fill=(255, 246, 214, 190), width=3)
    return im


# =====================================================================================================================
# WARIANT B — W ŚRODKU: STOŁY W GŁĄB, PUSTE SKRZYNIE, 1976 (ilm_garstka)
# =====================================================================================================================
SKLEJKA, CZERN, POMAR, KARTON_B = (196, 154, 99), (38, 38, 43), (224, 111, 44), (236, 232, 223)
BLAT_B = 520  # wysokość blatu na kozłach
BRB = (-160, 214, 96, 600)  # jasna brama z lewej


@KL.klocek
def _sciana_b(w=2300, h=1000, seed=931):
    """Surowa blacha od środka, słupy, regały z wzornikami, zwinięte kable; brama z lewej wycięta."""
    k = (150, 146, 136)
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), k, TLO)], seed)
    im = KL.warstwa(im, lambda d: [(d.line([(x, 0), (x, h)], fill=KL.sh(k, 0.84) + (190,), width=5), d.line([(x + 7, 0), (x + 7, h)], fill=KL.sh(k, 1.14) + (150,), width=3)) for x in range(10, w, 34)])
    par = [(KL.R(0, 300, w, 322), KL.sh(RDZA, 0.8), GL2)] + [(KL.R(x, 0, x + 34, h), KL.sh(RDZA, 0.72), GL2) for x in (640, 1240, 1840)]
    r = np.random.default_rng(seed)
    for x0 in (760, 1370):
        for y in (520, 640, 760):
            par += [(KL.R(x0, y, x0 + 420, y + 12), SKLEJKA, GL2)]
            x = x0 + 10
            while x < x0 + 380:
                b, hh = int(r.uniform(26, 70)), int(r.uniform(30, 88))
                if r.random() < 0.72:
                    par.append((KL.R(x, y - hh, x + b, y), [KARTON_B, (170, 130, 86), (92, 112, 128), (206, 150, 84), CZERN][int(r.integers(0, 5))], GL))
                x += b + int(r.uniform(6, 26))
    KL._przyklej(im, KL.sklej(w, h, par, seed + 1), 0, 0)
    x0, y0, x1, y1 = BRB
    KL._przyklej(im, KL.sklej(w, h, [(KL.R(x0 + 510 - 22, y0 + 300 - 24, x1 + 510 + 22, h), KL.sh(RDZA, 0.62), GL2)], seed + 2), 0, 0)
    return KL.wytnij(im, [(x0 + 510, y0 + 300, x1 + 510, h)])


@KL.klocek
def _parking_b(w=420, h=460, seed=933):
    """Biały upał za bramą."""
    return KL.sklej(w, h, [(KL.R(0, 0, w, h), (250, 236, 200), TLO), (KL.P([(0, 210), (170, 176), (w, 204), (w, 260), (0, 260)]), (222, 200, 156), GL), (KL.R(0, 256, w, h), (178, 164, 146), GL)], seed)


@KL.klocek
def _koziol(w=620, h=200, seed=935):
    """Blat ze sklejki na dwóch kozłach."""
    par = []
    for x in (90, w - 90):
        par += [(KL.L([(x - 6, 24), (x - 44, h - 3)], 13), KL.sh(SKLEJKA, 0.8), GL), (KL.L([(x + 6, 24), (x + 44, h - 3)], 13), KL.sh(SKLEJKA, 0.92), GL), (KL.R(x - 34, h * 0.62, x + 34, h * 0.62 + 10), KL.sh(SKLEJKA, 0.76), GL)]
    im = KL.sklej(w, h, par + [(KL.R(2, 2, w - 2, 28), SKLEJKA, dict(edge=2))], seed)
    return KL.warstwa(im, lambda d: [d.line([(6, 10 + 6 * i), (w - 6, 9 + 6 * i)], fill=KL.sh(SKLEJKA, 0.82) + (190,), width=2) for i in range(3)])


@KL.klocek
def _liczarka(w=130, h=100, seed=937, wcisk=0):
    """Biurowa maszyna licząca: klawisze, korba, wyjście taśmy z lewej."""
    k = (96, 118, 108)
    y0 = 6 * wcisk
    par = [(KL.L([(w - 14, 40), (w - 4, 14 + 26 * wcisk)], 7), (60, 58, 62), GL), (KL.E(w - 5, 14 + 26 * wcisk, 7, 7), POMAR, GL), (KL.P([(8, 40), (34, 14), (w - 20, 14), (w - 14, h - 4), (6, h - 4)]), k, dict(edge=2, shade=0.2)), (KL.R(2, 20, 34, 40), KL.sh(k, 0.7), GL2)]
    par += [(KL.R(44 + 17 * i, 36 + 17 * j + (y0 if (i + j) % 2 else 0), 56 + 17 * i, 47 + 17 * j + (y0 if (i + j) % 2 else 0)), KARTON_B if i < 3 else POMAR, GL) for i in range(4) for j in range(3)]
    return KL.sklej(w, h, par, seed)


@KL.klocek
def _cyfra_r(ch="0", w=56, h=54, seed=939):
    """Jedno pole rachunku z cyfrą (ogniwo wstęgi)."""
    im = Image.new("RGBA", (w, h), (248, 243, 228, 255))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w, 3], fill=(206, 196, 172, 255))
    d.rectangle([0, h - 4, w, h], fill=(206, 196, 172, 255))
    pisz(d, (w / 2, h * 0.52), ch, 40, (60, 44, 48))
    return im


@KL.klocek
def _rolka(d_=74, seed=941):
    im = KL.sklej(d_, d_, [(KL.E(d_ / 2, d_ / 2, d_ / 2 - 2, d_ / 2 - 2), (246, 240, 224), dict(edge=2))], seed)
    return KL.warstwa(im, lambda d: [d.arc([d_ / 2 - r, d_ / 2 - r, d_ / 2 + r, d_ / 2 + r], 20 * r, 20 * r + 300, fill=(170, 158, 132, 255), width=2) for r in range(8, d_ // 2 - 4, 6)])


@KL.klocek
def _wentylator(h=250, seed=943):
    """Wentylator na stojaku: podstawa, drążek, tylna siatka."""
    w = int(h * 0.62)
    c = w / 2
    par = [(KL.R(c - 6, h * 0.5, c + 6, h - 14), (92, 96, 104), GL), (KL.E(c, h - 10, w * 0.32, 9), (70, 72, 80), GL2), (KL.E(c, c, c - 4, c - 4), (120, 126, 132), GL), (KL.E(c, c, c - 11, c - 11), (70, 76, 84), GL)]
    return KL.sklej(w, h, par, seed)


@KL.klocek
def _smiglo(d_=130, seed=945):
    c = d_ / 2
    par = [(KL.P([(c, c), (c + c * 0.88 * math.cos(a - 0.36), c + c * 0.88 * math.sin(a - 0.36)), (c + c * 0.96 * math.cos(a), c + c * 0.96 * math.sin(a)), (c + c * 0.80 * math.cos(a + 0.30), c + c * 0.80 * math.sin(a + 0.30))]), (206, 212, 214), GL) for a in (0, 2.09, 4.19)]
    return KL.sklej(d_, d_, par + [(KL.E(c, c, 13, 13), POMAR, GL)], seed)


@KL.klocek
def _siatka(d_=150):
    im = Image.new("RGBA", (d_, d_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = d_ / 2
    for r in range(16, int(c), 14):
        d.ellipse([c - r, c - r, c + r, c + r], outline=(58, 60, 68, 230), width=2)
    for a in np.linspace(0, math.pi, 6, endpoint=False):
        d.line([(c - c * 0.94 * math.cos(a), c - c * 0.94 * math.sin(a)), (c + c * 0.94 * math.cos(a), c + c * 0.94 * math.sin(a))], fill=(58, 60, 68, 230), width=2)
    return im


def wentylator(st, t, nazwa, x, y, h, p, faza=0.0):
    klad(st, nazwa, _wentylator(), x, y, p, h=h, rodzaj="mebel", rzad="lalki")
    d_ = h * 0.62
    cy = y - h + d_ / 2
    with uk(st, t).obiekt(f"{nazwa}: śmigło", "dekoracja", p=p + 0.0002):
        st.put(KL.spr("śmigło", _smiglo(), rim=0), x, cy, p + 0.0002, w=d_ * 0.84, anchor=(0.5, 0.5), rot=(t * 1130 + faza) % 360, shadow=None, blur=0)
        st.put(KL.spr("siatka", _siatka(), rim=0, crop=False, pad=0), x, cy, p + 0.0003, w=d_ * 0.94, anchor=(0.5, 0.5), shadow=None, blur=0)


@KL.klocek
def _klosz(w=150, h=130):
    """Szklany klosz: przezroczysty, z gałką i refleksem."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([6, 22, w - 7, h + 60], radius=62, fill=(206, 228, 232, 84), outline=(236, 246, 248, 240), width=4)
    d.arc([18, 34, w - 40, h + 40], 180, 262, fill=(255, 255, 255, 235), width=6)
    d.ellipse([w / 2 - 9, 4, w / 2 + 9, 22], fill=(236, 246, 248, 255), outline=(150, 176, 186, 255), width=2)
    d.rectangle([0, h - 1, w, h + 80], fill=(0, 0, 0, 0))
    d.line([(4, h - 4), (w - 4, h - 4)], fill=(236, 246, 248, 255), width=6)
    return im


@KL.klocek
def _podstawa(w=170, h=22, seed=947):
    return KL.sklej(w, h, [(KL.R(2, 5, w - 2, h - 2), (92, 60, 42), GL2), (KL.R(8, 1, w - 8, 8), (122, 82, 56), GL)], seed)


@KL.klocek
def _pusta_skrzynia(w=170, h=120, seed=949):
    k = (176, 134, 84)
    return KL.sklej(w, h, [(KL.R(8, 4, w - 8, 40), KL.sh(k, 0.45), GL), (KL.R(3, 30, w - 3, h - 2), k, dict(edge=2)), (KL.R(3, 30, w - 3, 48), KL.sh(k, 1.16), GL), (KL.R(3, h - 24, w - 3, h - 6), KL.sh(k, 1.16), GL), (KL.L([(16, 52), (w - 16, h - 28)], 13), KL.sh(k, 0.86), GL)], seed)


def scena_b(st, t):
    x0, y0, x1, y1 = BRB
    u = uk(st, t)
    with u.obiekt("parking za bramą", "dekoracja", rzad="korytarz", p=0.47):
        st.put(KL.spr("parking za bramą", _parking_b(), rim=0, crop=False, pad=0), (x0 + x1) / 2 + 20, 640, 0.47, w=460, anchor=(0.5, 1.0), shadow=None)
    tlo(st, _sciana_b())
    podloga(st, KL.podloga(2300, 200, "wykladzina", (142, 134, 122)), y=598)
    for i, (x, y, w_) in enumerate(((212, 640, 118), (318, 632, 96), (250, 560, 92))):
        klad(st, f"pusta skrzynia {i}", _pusta_skrzynia(seed=949 + i), x, y, P_SC + 0.07 + 0.001 * i, w=w_, rodzaj="mebel", rzad="przy_scianie", blur=0, rot=(-2, 3, -5)[i])
    swieci(st, 60, 600, 900, P_SC + 0.09, alpha=0.30, barwa=(1.0, 0.92, 0.72), sy=0.5)
    lampa(st, t, 1010, KL.lampa("klosz", (96, 92, 88)), h=170, seed=7, w_swiatla=600)


def cz_ilm_garstka():
    ha, hd = sl("ilm_garstka", "half"), sl("ilm_garstka", "handful")
    return dict(toczy=0.0, staje=ha - 0.02, idzie=ha - 0.1, podnosi=hd + 0.04)


def s_ilm_garstka(st, w, t, T):
    """Z maszyny liczącej wypada rachunek z ciągiem zer i toczy się do bramy; Lucas idzie pod prąd do stołu i pod kloszem znajduje parę klatek filmu."""
    cz = cz_ilm_garstka()
    stp, idz_, pod = cz["staje"], cz["idzie"], cz["podnosi"]
    e = A.gladko(A.okno(t, 0.05, stp))
    kadr(st, t, T, "PO", na=(A.tor(t, (0, 760), (stp, 560), (idz_ + 0.3, 560), (pod - 0.35, 800)), 432), ruch_="stoi", pf=P_LALKI, seed=29, drift=0.5, mnoznik=1.62 - 0.40 * e + 0.14 * A.gladko(A.okno(t, idz_ + 0.3, pod - 0.3)), wejscie=(20, 0, 0.3))
    najazd(st, t, pod + 0.02, (986, 440), P_LALKI, m=1.92, dl=0.3)
    u = uk(st, t)
    scena_b(st, t)
    BX = 1010
    KX, LX = 1050, 838  # klosz i maszyna licząca
    # troje z warsztatu za stołem patrzy w sufit
    pat = A.gladko(A.okno(t, pod + 0.1, pod + 0.4))
    for i, (nz, key, x, h_) in enumerate((("brodacz", "brodacz", 1238, 356), ("studentka", "studentka", 1166, 340))):
        u.lalka(nz, key, x + 3 * math.sin(t * 2 + i), h_, y=STOPY - 34, flip=-1.0, rzad="za_meblem", przod=blisko(lambda s: s["punkt"](214, 330)), tyl=12, mina=[(0, "neutral"), (idz_ + 0.6, "zdziwienie"), (pod + 0.1, "strach")], wejscie=False, kiwa=-10 * (1 - pat) * A.okno(t, idz_, idz_ + 0.4) + 7 * pat + 3 * math.sin(t * 2.2 + i))
    wentylator(st, t, "wentylator duży", 936, 690, 330, P_LALKI - 0.012)
    klad(st, "stół na kozłach", _koziol(), BX, 700, P_LALKI - 0.004, w=520, rodzaj="mebel", rzad="lalki")
    BY = 700 - 200 * 520 / 620 + 4
    wentylator(st, t, "wentylator mały", 700, 702, 170, P_LALKI - 0.0065, 90)
    klik = 1 if t < stp and math.sin(6 * t ** 1.8 * 3) > 0 else 0
    klad(st, "maszyna licząca", _liczarka(wcisk=klik), LX, BY + 2, P_LALKI - 0.0036, w=112)
    # rachunek: z maszyny przez krawędź stołu na podłogę i do bramy; cyfry jadą razem z papierem
    KR = 44
    amp = 7 + 7 * A.okno(t, 0.3, 1.2)
    fal = [(x, 662 + amp * math.sin(x / 44.0 - t * 8.5) + 4 * math.sin(x / 21.0 + t * 13)) for x in range(700, -261, -14)]
    droga = krzywa((LX - 40, BY - 58), (LX - 92, BY - 52), (LX - 116, BY + 30), (LX - 104, BY + 92), (700, fal[0][1]), n=8) + fal
    calosc = sum(math.hypot(c - a, d - b) for (a, b), (c, d) in zip(droga, droga[1:]))
    q = A.okno(t, -0.62, stp + 0.02) ** 1.5
    dlg = calosc * q
    out, s_ = [droga[0]], 0.0
    for a, b in zip(droga, droga[1:]):
        k = math.hypot(b[0] - a[0], b[1] - a[1])
        if s_ + k > dlg:
            f = (dlg - s_) / max(k, 1e-6)
            out.append((a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f))
            break
        out.append(b)
        s_ += k
    ile = int(dlg // KR)
    wstega(st, t, "rachunek", out, lambda i: _cyfra_r({0: "$", 1: "1"}.get(ile - i, "0") if ile - i >= 0 else "0"), P_LALKI - 0.0030, KR, przes=dlg % KR)
    if q < 0.995:
        rx, ry = out[-1]
        klad(st, "rolka rachunku", _rolka(), rx - 14, ry - 6, P_LALKI - 0.0028, w=60 - 22 * q, anchor=(0.5, 0.5), rot=-dlg * 1.9, cien=(5, 6, 7, 0.4))
    # Lucas pod prąd, kapelusz trzyma ręką
    if t > idz_ - 0.6:
        r = A.chod(t, (idz_ - 0.62, -90), (pod - 0.30, 950))
        ide = t < pod - 0.30
        dosz = A.gladko(A.okno(t, pod - 0.42, pod - 0.16))
        gora = A.ruch(A.okno(t, pod, pod + 0.3), 0.05, 0.08)

        def przod(s):
            a = s["punkt"](238, 300)
            b = (KX - 4, BY - 118 - 58 * gora)
            return a[0] + (b[0] - a[0]) * dosz, a[1] + (b[1] - a[1]) * dosz
        LL = u.lalka("Lucas", "lucas75", r["x"], 372, y=STOPY + 2, flip=1.0, hop=r["hop"], lean=15 * ide * (1 - dosz) + 3 * dosz, przod=blisko(przod), tyl=blisko(lambda s: (s["punkt"](150, 20)[0], s["punkt"](150, 20)[1]) if ide else s["punkt"](126, 330), "tyl"), mina=[(0, "zlosc"), (pod + 0.05, "zdziwienie"), (pod + 0.75, "zmeczenie")], wejscie=False, kiwa=3 * math.sin(t * 9) * ide + 11 * A.gladko(A.okno(t, pod + 0.2, pod + 0.5)))
        kapelusz_na(st, t, LL, stempel_=True)
        for i in range(5):  # wiatr: drobne ścinki lecą mu w twarz
            f = (t * 1.5 + i * 0.21) % 1.0
            if ide:
                klad(st, f"ścinek {i}", _cyfra_r("0"), r["x"] + 210 - 420 * f, 420 + 46 * i + 22 * math.sin(f * 9 + i), P_LALKI + 0.004, w=15, anchor=(0.5, 0.5), rot=500 * f, cien=(3, 4, 4, 0.3))
    else:
        gora = 0.0
    # klosz, a pod nim garstka klatek
    klad(st, "podstawa klosza", _podstawa(), KX, BY + 6, P_LALKI - 0.0034, w=150)
    for i, (dx, r_) in enumerate(((-44, -16), (-14, 8), (18, -6), (46, 20))):
        klad(st, f"klatka filmu {i + 1}", ogniwo(i), KX + dx, BY - 8 - 3 * (i % 2), P_LALKI - 0.0033 + 0.00002 * i, w=37, anchor=(0.5, 0.8), rot=r_, cien=(2, 3, 3, 0.4))
    kx, ky = KX, BY - 6
    if gora:
        hx, hy = LL["przod"]["dlon"]
        gk = min(1.0, gora * 6)
        kx, ky = KX + (hx + 6 - KX) * gk, BY - 6 + (hy + 112 - BY + 6) * gk
    klad(st, "klosz", _klosz(), kx, ky, P_LALKI - 0.0031 if gora < 0.02 else P_LALKI + 0.0004, w=136, rot=9 * gora, cien=(4, 6, 6, 0.25))
    kreski(st, t, pod + 0.04, KX, BY - 60, P_LALKI + 0.006, r=92, ile=10, trwa=0.2)
    rampa(st)
    swiatlo(st, w, t, barwa=(1.06, 1.0, 0.92), dim=1.04)


# =====================================================================================================================
# WARIANT C — MIASTO Z KARTONU POD SAM DACH, LATA 80. (wielkie)
# =====================================================================================================================
DACH_Y = -150  # spód dachu


@KL.klocek
def _sciana_c(w=2300, h=1300, seed=951):
    """Wysoka hala od dołu: blacha, słupy, krata okien pod dachem, wieczór."""
    k = (92, 98, 116)
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), k, TLO)], seed)
    im = KL.warstwa(im, lambda d: [(d.line([(x, 0), (x, h)], fill=KL.sh(k, 0.82) + (190,), width=5), d.line([(x + 7, 0), (x + 7, h)], fill=KL.sh(k, 1.16) + (140,), width=3)) for x in range(10, w, 38)])
    par = [(KL.R(x, 0, x + 40, h), KL.sh(RDZA, 0.62), GL2) for x in (560, 1130, 1700)] + [(KL.R(0, y, w, y + 22), KL.sh(RDZA, 0.7), GL2) for y in (420, 900)]
    for x0 in (640, 1210):
        for i in range(5):
            for j in range(2):
                par.append((KL.R(x0 + 92 * i, 500 + 92 * j, x0 + 80 + 92 * i, 580 + 92 * j), (46, 62, 104) if (i + j) % 3 else (250, 206, 122), GL))
    KL._przyklej(im, KL.sklej(w, h, par, seed + 1), 0, 0)
    return im


@KL.klocek
def _dach_c(czesc="caly", w=2300, h=190, seed=953):
    """Dach hali widziany od spodu: belki i blacha; po uderzeniu w środku dziura z odgiętymi brzegami."""
    k = (120, 82, 66)
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h - 26), KL.sh(k, 0.8), TLO), (KL.R(0, h - 40, w, h - 6), k, dict(edge=3, shade=0.2))] + [(KL.P([(x, h - 40), (x + 60, 8), (x + 76, 8), (x + 16, h - 40)]), KL.sh(k, 1.15), GL2) for x in range(-30, w, 120)], seed)
    if czesc == "dziura":
        r = np.random.default_rng(seed)
        c = w / 2 + 6
        pts = [(c - 120, h + 4)] + [(c - 118 + 26 * i + r.uniform(-8, 8), 14 + (22 if i % 2 else 0)) for i in range(10)] + [(c + 122, h + 4)]
        m = Image.new("L", (w, h), 255)
        ImageDraw.Draw(m).polygon(pts, fill=0)
        im.putalpha(Image.fromarray(np.minimum(np.asarray(im.getchannel("A")), np.asarray(m))))
    return im


@KL.klocek
def _odlamek(i=0, seed=955):
    k = (120, 82, 66)
    f = [[(4, 8), (70, 2), (62, 30), (20, 36)], [(2, 4), (50, 10), (40, 40), (8, 30)], [(6, 2), (90, 12), (84, 30), (2, 22)]][i]
    return KL.sklej(96, 44, [(KL.P(f), KL.sh(k, [1.0, 1.2, 0.86][i]), dict(edge=3))], seed + i)


@KL.klocek
def _pietro(nr=0, w=150, h=74, kol=0, seed=961):
    """Jedno piętro papierowego wieżowca: biały albo szary karton, rząd okien, gzyms."""
    k = [(236, 232, 223), (214, 206, 190), (196, 202, 208), (226, 214, 186)][kol]
    r = np.random.default_rng(seed + nr * 7 + kol)
    par = [(KL.R(2, 0, w - 2, h), k, dict(kind="gladki", edge=2, contrast=0.8)), (KL.R(0, h - 8, w, h), KL.sh(k, 0.84), GL)]
    n = max(2, int((w - 16) / 27))
    b = (w - 16) / n
    for i in range(n):
        for j in range(2):
            par.append((KL.R(10 + b * i, 9 + 29 * j, 10 + b * i + b * 0.62, 28 + 29 * j), (250, 210, 120) if r.random() < 0.42 else (92, 104, 128), GL))
    return KL.sklej(w, h, par, seed + nr)


@KL.klocek
def _czubek(kol=0, w=150, h=84, seed=971):
    k = [(236, 232, 223), (214, 206, 190), (196, 202, 208), (226, 214, 186)][kol]
    return KL.sklej(w, h, [(KL.L([(w / 2, 4), (w / 2, 40)], 7), (150, 152, 160), GL), (KL.R(w * 0.24, 34, w * 0.76, h * 0.72), k, GL2), (KL.R(2, h * 0.68, w - 2, h), KL.sh(k, 0.92), GL2), (KL.E(w / 2, 8, 6, 6), (206, 70, 56), GL)], seed)


@KL.klocek
def _drabina_c(h=600, w=130, seed=973):
    k = (206, 160, 96)
    return KL.sklej(w, h, [(KL.R(20, y, w - 20, y + 12), KL.sh(k, 0.9), GL) for y in range(26, h - 14, 56)] + [(KL.P([(24, 2), (40, 2), (20, h - 2), (2, h - 2)]), k, GL2), (KL.P([(w - 40, 2), (w - 24, 2), (w - 2, h - 2), (w - 20, h - 2)]), k, GL2)], seed)


def wieza(st, t, nazwa, x, y, p, w, n, kol, zloz=0.0, prz=0.0, gotowe=None, czubek=True, faza=0.0):
    """Wieżowiec z pięter. zloz 0..1 — składanie w harmonijkę, prz — pochylenie, gotowe — ile pięter już stoi (ułamek: spada z góry)."""
    hp = 74 * w / 150
    gotowe = n if gotowe is None else gotowe
    kat = 82 * zloz
    hh = hp * math.cos(math.radians(kat)) + 2.2
    cx, cy = x, y
    u = uk(st, t)
    with u.obiekt(nazwa, "mebel", rzad="za_meblem", p=p):
        for i in range(int(math.ceil(gotowe))):
            f = min(1.0, gotowe - i)
            f = A.gladko(f) if f < 1 else 1.0
            nad = 60 * (1 - f)
            r = prz * (0.4 + 0.6 * i / max(1, n))
            zig = (1 if i % 2 else -1) * 9 * math.sin(math.radians(kat)) * (0.5 if zloz > 0.98 else 1)
            c = 1.0 + (0.16 if i % 2 else -0.22) * min(1.0, 1.4 * zloz)
            st.put(KL.spr(f"piętro {i % 5} {kol}", _pietro(i % 5, kol=kol), rim=0, crop=False, pad=0), cx + zig, cy - nad, p + 0.00004 * i, w=w, sy=hh / hp, anchor=(0.5, 1.0), rot=r + zig * 0.35, shadow=(5, 6, 9, 0.35) if i % 3 == 0 else None, blur=0, tint=(c, c, c) if zloz > 0.02 else None, alpha=min(1.0, f * 3))
            cx += hh * math.sin(math.radians(r)) * f
            cy -= hh * math.cos(math.radians(r)) * f
        if czubek and gotowe >= n:
            st.put(KL.spr(f"czubek {kol}", _czubek(kol), rim=0, crop=False, pad=0), cx, cy + 2, p + 0.00004 * (n + 1), w=w, anchor=(0.5, 1.0), rot=prz + 34 * zloz * (1 if kol % 2 else -1), shadow=(4, 5, 7, 0.35), blur=0)
    return cx, cy


def cz_wielkie():
    en, nb = sl("wielkie", "enormous"), sl("wielkie", "nobody")
    return dict(pietro=min(0.42, en - 0.50), wybija=en + 0.02, przechyla=nb - 0.10, sklada=nb + 0.42, lezy=nb + 1.25)


def s_wielkie(st, w, t, T):
    """Modelarze na drabinach dostawiają piętra papierowego miasta; najwyższa wieża wybija dach, a potem wszystko składa się jak harmonijka."""
    cz = cz_wielkie()
    pi, wy, prz, skl, lez = cz["pietro"], cz["wybija"], cz["przechyla"], cz["sklada"], cz["lezy"]
    gora = A.gladko(A.okno(t, wy - 0.16, wy + 0.18)) * (1 - A.gladko(A.okno(t, skl - 0.05, skl + 0.62)))
    kadr(st, t, T, "PO", na=(640, 404 - 306 * gora), ruch_="stoi", pf=P_LALKI, seed=58, drift=0.4, mnoznik=1.12 - 0.06 * gora - 0.08 * A.gladko(A.okno(t, skl, lez + 0.6)), wejscie=(0, -24, 0.35), wstrzas=[(wy + 0.02, 9), (lez, 6)])
    u = uk(st, t)
    tlo(st, _sciana_c(), y0=-560, p=P_SC)
    podloga(st, KL.podloga(2300, 200, "beton", (120, 116, 120)), y=596)
    peka = t > wy + 0.02
    if peka:  # niebo nad halą w dziurze
        klad(st, "niebo w dziurze", KL.niebo(420, 300, "zmierzch", gwiazdy=True), 646, DACH_Y + 30, P_SC + 0.002, w=420, rodzaj="dekoracja", cien=None)
    with u.obiekt("dach hali", "dekoracja", p=P_SC + 0.02):
        st.put(KL.spr("dach hali", _dach_c("dziura" if peka else "caly"), rim=0, crop=False, pad=0), 640, DACH_Y + 34, P_SC + 0.02, w=2300, anchor=(0.5, 1.0), shadow=(0, 12, 16, 0.45), blur=0)
        klad(st, "ciemność nad dachem", _czern_c(), 640, DACH_Y - 140, P_SC + 0.0205, w=2300, rodzaj="dekoracja", cien=None)
    swieci(st, 330, 660, 900, P_SC + 0.03, alpha=0.26, barwa=(1.0, 0.84, 0.56), sy=0.8)
    swieci(st, 960, 660, 900, P_SC + 0.03, alpha=0.26, barwa=(1.0, 0.84, 0.56), sy=0.8)
    # miasto: dwa rzędy; środkowa wieża rośnie w górę i przebija dach
    zl = A.okno(t, skl, lez) ** 1.3
    zl = min(1.0, zl)
    kl = 9 * A.gladko(A.okno(t, prz, skl)) - 5 * A.puls(t, prz - 0.02, 0.1, 0.02, 0.12)
    kiw = 1.1 * math.sin(t * 5)
    BZ = 664
    for i, (x, w_, n, kol) in enumerate(((236, 104, 4, 2), (392, 118, 6, 1), (900, 122, 6, 3), (1052, 108, 4, 2))):
        rosnie = n if i not in (1, 2) else n - 1 + A.okno(t, pi - 0.55 + 0.42 * (i - 1), pi - 0.22 + 0.42 * (i - 1))
        zi = min(1.0, A.okno(t, skl + 0.05 * i, lez + 0.03 * i) ** 1.3)
        wieza(st, t, f"wieżowiec {i + 1}", x, BZ - 14, P_LALKI - 0.055 + 0.001 * i, w_, n, kol, zloz=zi, prz=(0.4 * kiw + kl * (0.5 if i % 2 else -0.4)) * (1 - zi) + 3 * zi * (1 if i % 2 else -1), gotowe=rosnie)
    n = 10
    rosn = 6 + 4 * A.okno(t, 0.12, wy) ** 1.15
    pod = A.gladko(A.okno(t, wy - 0.12, wy + 0.10))
    w_ = 184
    tx, ty = wieza(st, t, "najwyższa wieża", 646, BZ + 4, P_LALKI - 0.040, w_, n, 0, zloz=zl, prz=(0.3 * kiw + kl) * (1 - zl) + 2 * zl, gotowe=rosn if t < wy else n, czubek=t > wy - 0.02)
    if peka:
        r = np.random.default_rng(5)
        for i in range(9):  # kawałki dachu lecą w dół
            vx, vy, rr = r.uniform(-300, 300), r.uniform(-520, -160), r.uniform(-500, 500)
            dt = t - wy - 0.02
            y = DACH_Y + 10 + vy * dt + 1100 * dt * dt
            if y < 790:
                klad(st, f"kawałek dachu {i}", _odlamek(i % 3), 646 + (30 * (i - 4)) + vx * dt, y, P_LALKI - 0.034 + 0.0002 * i, w=50 + 9 * (i % 4), anchor=(0.5, 0.5), rot=rr * dt, cien=(5, 8, 8, 0.4))
        for i in range(3):
            kurz(st, t, wy + 0.03 * i, 560 + 86 * i, DACH_Y + 44, P_LALKI - 0.036, sila=1.5, ile=8, seed=41 + i, trwa=0.8)
        kreski(st, t, wy + 0.02, 646, DACH_Y + 20, P_LALKI - 0.03, r=150, ile=12, trwa=0.22)
    for i in range(5):
        kurz(st, t, lez - 0.05 + 0.05 * i, 240 + 200 * i, BZ + 6, P_LALKI - 0.02, sila=1.3, ile=7, seed=51 + i, trwa=0.9)
    # troje modelarzy na drabinach
    zosta = A.gladko(A.okno(t, lez - 0.1, lez + 0.35))
    for i, (key, nz, dx, dyo, fl, h_) in enumerate((("modelarz1", "modelarz 1", 168, 252, 1.0, 318), ("modelarz2", "modelarz 2", 508, 240, 1.0, 306), ("modelarz3", "modelarz 3", 1112, 248, -1.0, 316))):
        wz = 712 - dyo  # stopa na szczeblu
        dr = 3.0 * math.sin(t * 22) * A.puls(t, wy, 0.05, 0.2, 0.4) + 2.2 * math.sin(t * 13 + i) * A.puls(t, skl, 0.2, 0.5, 0.5)
        klad(st, f"drabina {i + 1}", _drabina_c(), dx + dr * 0.4, 716, P_LALKI - 0.006 + 0.0001 * i, w=118, h=None, rodzaj="mebel", rzad="lalki", rot=0.4 * dr, sy=(dyo + 214) / 600 * 130 / 118, cien=(7, 8, 9, 0.4))
        stuk = A.puls((t + 0.13 * i) % 0.42, 0.10, 0.08, 0.02, 0.10) if t < prz else 0.0

        def przod(s, i=i, fl=fl):
            a = s["punkt"](236, 236 - 30 * stuk)
            b = s["punkt"](206, 330)
            q = A.gladko(A.okno(t, prz + 0.1, prz + 0.4)) * (1 - zosta)
            c = s["punkt"](226, 150)
            k1 = (a[0] + (c[0] - a[0]) * q, a[1] + (c[1] - a[1]) * q)
            return k1[0] + (b[0] - k1[0]) * zosta, k1[1] + (b[1] - k1[1]) * zosta
        s = u.lalka(nz, key, dx + dr, h_, y=wz, flip=fl, lean=2 * fl * stuk, przod=blisko(przod), tyl=blisko(lambda s: s["punkt"](196, 262), "tyl"), mina=[(0, "radosc"), (wy + 0.05, "zdziwienie"), (prz + 0.05, "strach"), (lez + 0.45, "zmeczenie" if i != 1 else "zdziwienie")], wejscie=False, kiwa=-13 * gora + 15 * zosta + 2 * math.sin(t * 2 + i), rzad="lalki")
        if t < prz:  # młotek albo gotowe piętro w dłoni
            hx, hy = s["przod"]["dlon"]
            klad(st, f"młotek {i + 1}", _mlotek_c(), hx + 6 * fl, hy + 6, s["p"] + 0.0022, w=58, anchor=(0.24, 0.72), sx=fl, rot=(-34 + 44 * stuk) * fl, z=0.06, cien=(3, 5, 5, 0.4))
        elif i == 1:  # środkowemu został w dłoni sam czubek wieży
            hx, hy = s["przod"]["dlon"]
            klad(st, "czubek w dłoni", _czubek(0), hx + 8, hy + 14, s["p"] + 0.0022, w=74, z=0.06, rot=-8, cien=(3, 5, 5, 0.4)) if t > skl + 0.1 else None
    rampa(st)
    swiatlo(st, w, t, barwa=(1.04, 1.0, 0.96), dim=1.08)


@KL.klocek
def _czern_c(w=2300, h=500, seed=975):
    return KL.sklej(w, h, [(KL.R(0, 0, w, h), (40, 36, 48), TLO)], seed)


@KL.klocek
def _mlotek_c(w=84, h=54, seed=977):
    return KL.sklej(w, h, [(KL.L([(10, h - 8), (62, 18)], 9), (170, 120, 76), GL2), (KL.P([(48, 6), (74, 2), (82, 26), (58, 32)]), (96, 100, 110), GL2)], seed)
