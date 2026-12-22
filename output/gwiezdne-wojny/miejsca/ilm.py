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
    return dict(brama=0.0, otwarta=1.25, wchodzi=fi + 0.05, drugi=fi + 0.55, klinuje=stu + 0.12, puszcza=stu + 1.15)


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
