"""Cmentarzysko samolotów (`zlomowisko`): kadłuby i stateczniki w brzasku, taczka z zegarami i rurami (`d_kokpit`, kończy akt 2)."""
from wspolne import *  # noqa: F401,F403
from wspolne import A, CX, GL, GL2, KL, P_BLAT, P_LALKI, P_PRZOD, P_SC, RECE, STOPY, TLO, Image, ImageDraw, math, np

SWIT, RDZA, ALU, BRZASK = (125, 155, 184), (122, 58, 32), (195, 199, 200), (234, 176, 160)


@KL.klocek
def _niebo_z(w=3000, h=960, seed=1201):
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), SWIT, TLO)], seed)
    a = np.asarray(im).astype(np.float32).copy()
    g = np.clip((np.arange(h) - 330) / 420, 0, 1)[:, None, None]
    a[..., :3] = a[..., :3] * (1 - 0.86 * g) + np.array([240, 188, 164], np.float32) * (0.86 * g) * (0.9 + 0.1 * a[..., :3] / 160)
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")
    KL._przyklej(im, KL.sklej(w, h, [(KL.P([(200, 300), (420, 268), (760, 290), (980, 280), (900, 316), (420, 326)]), (214, 206, 208), GL), (KL.P([(1500, 236), (1800, 212), (2240, 236), (2100, 262), (1640, 268)]), (222, 208, 206), GL)], seed + 1), 0, 0)
    return im


@KL.klocek
def _kadlub(w=1000, h=400, seed=1203, kol=ALU, pas=(168, 72, 54)):
    """Kadłub starego odrzutowca bez znaków linii: nos z lewej, okienka, pas, statecznik; łaty rdzy, odsłonięte wręgi."""
    y0, y1 = h * 0.46, h * 0.86
    par = [(KL.P([(w * 0.74, y0 + 10), (w * 0.88, 8), (w * 0.965, 8), (w * 0.93, y0 + 22)]), KL.sh(kol, 0.9), dict(edge=3)), (KL.P([(w * 0.875, 14), (w * 0.965, 8), (w * 0.957, 58), (w * 0.85, 66)]), pas, GL2),
           (KL.P([(8, h * 0.68), (30, h * 0.56), (92, y0 + 4), (w * 0.78, y0), (w * 0.97, y0 + 24), (w * 0.985, y0 + 50), (w * 0.8, y1), (110, y1), (40, h * 0.8)]), kol, dict(edge=3, shade=0.25)),
           (KL.P([(56, h * 0.545), (120, y0 + 14), (138, y0 + 40), (66, h * 0.60)]), (70, 84, 98), GL2), (KL.P([(20, h * 0.685), (w * 0.95, h * 0.675), (w * 0.93, h * 0.72), (22, h * 0.725)]), pas, GL)]
    par += [(KL.E(190 + i * 46, h * 0.585, 11, 14), (62, 74, 88), GL) for i in range(12)]
    par += [(KL.R(w * 0.60, y0 + 30, w * 0.70, y1 - 26), KL.sh(kol, 0.4), GL)] + [(KL.R(w * 0.60 + i * w * 0.024, y0 + 30, w * 0.606 + i * w * 0.024, y1 - 26), KL.sh(kol, 0.82), GL) for i in range(1, 4)]
    im = KL.sklej(w, h, par, seed)
    r = np.random.default_rng(seed)

    def rys(d):
        for x in range(170, int(w * 0.92), 92):
            d.line([(x, y0 + 8), (x, y1 - 6)], fill=KL.sh(kol, 0.74) + (150,), width=2)
        for _ in range(9):
            x, y = r.uniform(120, w * 0.85), r.uniform(y0 + 14, y1 - 60)
            d.polygon([(x, y), (x + r.uniform(12, 34), y + 5), (x + r.uniform(8, 22), y + r.uniform(30, 58)), (x + 3, y + 24)], fill=(150, 82, 52, 110))
    return KL.warstwa(im, rys)


@KL.klocek
def _statecznik(w=220, h=330, seed=1207, kol=ALU, pas=(72, 104, 130)):
    return KL.sklej(w, h, [(KL.P([(8, h), (w * 0.44, 10), (w * 0.86, 6), (w * 0.94, h)]), kol, dict(edge=3, shade=0.2)), (KL.P([(w * 0.33, 88), (w * 0.44, 10), (w * 0.86, 6), (w * 0.88, 76)]), pas, GL2)], seed)


@KL.klocek
def _trawa_z(w=3000, h=190, seed=1209):
    """Ziemia: płowa trawa i plamy oleju."""
    im = KL.sklej(w, h, [(KL.R(0, 14, w, h), (132, 122, 92), dict(kind="gladki", contrast=1.0, rough=2.0, edge=1))], seed)
    r = np.random.default_rng(seed)

    def rys(d):
        for _ in range(10):
            x, y = r.uniform(0, w), r.uniform(60, h - 20)
            d.ellipse([x, y, x + r.uniform(80, 200), y + r.uniform(8, 18)], fill=(74, 68, 60, 120))
        for _ in range(900):
            x, y = r.uniform(0, w), r.uniform(12, h)
            d.line([(x, y), (x + r.uniform(-5, 5), y - r.uniform(8, 20))], fill=[(170, 156, 108, 190), (110, 104, 74, 190), (196, 176, 124, 170)][int(r.integers(0, 3))], width=2)
    return KL.warstwa(im, rys)


@KL.klocek
def _silnik(w=330, h=190, seed=1211):
    """Silnik odrzutowy leżący na ziemi: wlot z łopatkami z lewej, wystające rury."""
    k = (156, 158, 160)
    par = [(KL.L([(w * 0.55, 50), (w * 0.66, 14), (w * 0.8, 20)], 10), MIEDZ_, GL), (KL.P([(64, 16), (w * 0.74, 34), (w - 6, 66), (w - 6, 128), (w * 0.74, h - 24), (64, h - 6)]), k, dict(edge=3, shade=0.3)), (KL.E(66, h / 2, 54, h / 2 - 5), KL.sh(k, 1.16), GL2), (KL.E(66, h / 2, 43, h / 2 - 17), (62, 62, 68), GL)]
    par += [(KL.P([(66, h / 2), (66 + 41 * math.cos(a), h / 2 + (h / 2 - 19) * math.sin(a)), (66 + 41 * math.cos(a + 0.2), h / 2 + (h / 2 - 19) * math.sin(a + 0.2))]), KL.sh(k, 0.92), GL) for a in np.linspace(0, 2 * math.pi, 13, endpoint=False)]
    par += [(KL.E(66, h / 2, 12, 20), (186, 120, 74), GL), (KL.R(w * 0.46, 34, w * 0.49, h - 14), KL.sh(k, 0.7), GL), (KL.R(w * 0.66, 38, w * 0.69, h - 24), KL.sh(k, 0.7), GL)]
    return KL.sklej(w, h, par, seed)


MIEDZ_ = (184, 115, 58)


@KL.klocek
def rura(w=230, seed=1213):
    """Rura z silnika: zagięta, z kołnierzami."""
    h = 66
    return KL.sklej(w, h, [(KL.L([(12, 44), (w * 0.62, 44), (w * 0.8, 20), (w - 10, 18)], 20), (170, 172, 174), dict(edge=2, shade=0.3)), (KL.R(4, 30, 17, 60), MIEDZ_, GL), (KL.R(w * 0.34, 31, w * 0.39, 58), MIEDZ_, GL), (KL.R(w - 18, 4, w - 5, 34), MIEDZ_, GL)], seed)


@KL.klocek
def _zegar_k(i=0, d_=70, seed=1215):
    """Zegar pokładowy: czarna tarcza, kreski, wskazówka (bez napisów)."""
    im = KL.sklej(d_, d_, [(KL.E(d_ / 2, d_ / 2, d_ / 2 - 2, d_ / 2 - 2), (120, 122, 126), GL2), (KL.E(d_ / 2, d_ / 2, d_ / 2 - 9, d_ / 2 - 9), (38, 40, 46), GL)], seed + i)

    def rys(d):
        c = d_ / 2
        for j in range(10):
            a = 2.4 + j * 0.5
            d.line([(c + (c - 13) * math.cos(a), c + (c - 13) * math.sin(a)), (c + (c - 19) * math.cos(a), c + (c - 19) * math.sin(a))], fill=(236, 230, 208, 255), width=2)
        a = 2.6 + 0.9 * i
        d.line([(c, c), (c + (c - 16) * math.cos(a), c + (c - 16) * math.sin(a))], fill=((236, 150, 60), (236, 230, 208), (214, 72, 56))[i % 3] + (255,), width=4)
    return KL.warstwa(im, rys)


@KL.klocek
def _taczka(w=330, h=170, seed=1217, przod=False):
    """Taczka bez koła: skrzynia, uchwyty z lewej, nóżka; przód — sama burta (rzeczy leżą między burtami)."""
    k = (84, 116, 96)
    if not przod:
        return KL.sklej(w, h, [(KL.L([(6, 62), (w * 0.30, 92), (w * 0.80, 128), (w - 34, h - 12)], 11), (132, 92, 58), GL), (KL.L([(w * 0.42, 104), (w * 0.38, h - 4)], 10), (92, 66, 46), GL), (KL.P([(w * 0.24, 44), (w - 26, 40), (w - 60, 96), (w * 0.32, 96)]), KL.sh(k, 0.6), GL)], seed)
    return KL.sklej(w, h, [(KL.P([(w * 0.22, 48), (w - 20, 44), (w - 66, 122), (w * 0.34, 118)]), k, dict(edge=3, shade=0.15)), (KL.P([(w * 0.22, 48), (w - 20, 44), (w - 26, 56), (w * 0.235, 60)]), KL.sh(k, 1.25), GL)], seed)


@KL.klocek
def _kolo(d_=84, seed=1219):
    return KL.sklej(d_, d_, [(KL.E(d_ / 2, d_ / 2, d_ / 2 - 2, d_ / 2 - 2), (54, 50, 52), dict(edge=2)), (KL.E(d_ / 2, d_ / 2, d_ / 2 - 17, d_ / 2 - 17), (176, 150, 108), GL), (KL.L([(d_ * 0.24, d_ / 2), (d_ * 0.76, d_ / 2)], 7), (120, 84, 54), GL), (KL.L([(d_ / 2, d_ * 0.24), (d_ / 2, d_ * 0.76)], 7), (120, 84, 54), GL), (KL.E(d_ / 2, d_ / 2, 7, 7), (70, 60, 56), GL)], seed)


@KL.klocek
def budzik(w=92, seed=1221):
    """Zwykły budzik stróża: dwa dzwonki, młoteczek, nóżki."""
    h = int(w * 1.16)
    k = (196, 62, 52)
    im = KL.sklej(w, h, [(KL.L([(w * 0.3, h * 0.86), (w * 0.2, h - 3)], 8), (120, 96, 70), GL), (KL.L([(w * 0.7, h * 0.86), (w * 0.8, h - 3)], 8), (120, 96, 70), GL), (KL.E(w * 0.26, h * 0.17, w * 0.17, h * 0.12), (214, 172, 88), GL2), (KL.E(w * 0.74, h * 0.17, w * 0.17, h * 0.12), (214, 172, 88), GL2), (KL.R(w * 0.47, 4, w * 0.53, h * 0.24), (110, 96, 80), GL),
                         (KL.E(w / 2, h * 0.56, w * 0.44, w * 0.44), k, dict(edge=2)), (KL.E(w / 2, h * 0.56, w * 0.33, w * 0.33), (250, 244, 226), GL)], seed)

    def rys(d):
        c = (w / 2, h * 0.56)
        for i in range(12):
            a = i * math.pi / 6
            d.line([(c[0] + w * 0.29 * math.cos(a), c[1] + w * 0.29 * math.sin(a)), (c[0] + w * 0.24 * math.cos(a), c[1] + w * 0.24 * math.sin(a))], fill=(50, 44, 46, 255), width=3)
        d.line([c, (c[0], c[1] - w * 0.21)], fill=(50, 44, 46, 255), width=4)
        d.line([c, (c[0] - w * 0.11, c[1] - w * 0.10)], fill=(50, 44, 46, 255), width=5)
    return KL.warstwa(im, rys)


@KL.klocek
def _skrzydlo_z(w=560, h=110, seed=1223):
    """Oderwane skrzydło oparte o ziemię i kadłub."""
    return KL.sklej(w, h, [(KL.P([(6, 34), (w * 0.4, 6), (w - 8, 28), (w - 4, 52), (w * 0.4, 62), (10, 58)]), KL.sh(ALU, 0.94), dict(edge=3, shade=0.2)), (KL.P([(w * 0.70, 17), (w - 10, 29), (w - 8, 50), (w * 0.70, 58)]), (168, 72, 54), GL2), (KL.E(w * 0.36, 78, 74, 26), (150, 154, 158), dict(edge=2, shade=0.25))], seed)


def cz_d_kokpit():
    en, sc = sl("d_kokpit", "engine"), sl("d_kokpit", "scrap")
    return dict(jedzie=0.0, rura=en, wrzuca=en + 0.62, siada=en + 0.72, stroz=sc + 0.05, daje=koniec_kw("d_kokpit") - 0.42, dzwoni=koniec_kw("d_kokpit") + 0.05)


def s_d_kokpit(st, w, t, T):
    """Christian pcha przez brzask taczkę zegarów, dorzuca rurę z silnika, taczka siada na kole; stróż dokłada własny budzik, który dzwoni."""
    cz = cz_d_kokpit()
    ru, wrz, si, stz, da, dz = cz["rura"], cz["wrzuca"], cz["siada"], cz["stroz"], cz["daje"], cz["dzwoni"]
    STOI = 690  # tu taczka staje przy silniku
    kl = ((-0.3, 40), (ru - 0.35, STOI))
    TX = A.tor(t, *kl)
    kadr(st, t, T, "PO", na=(A.tor(t, (-0.3, 210), (ru - 0.35, 742), (stz, 742), (stz + 0.9, 800)), 408), ruch_="stoi", pf=P_LALKI, seed=26, drift=0.5, mnoznik=1.28 + 0.08 * A.gladko(A.okno(t, ru, stz + 0.8)), wstrzas=[(si, 6)])
    u = uk(st, t)
    tlo(st, _niebo_z(), x0=-900, p=0.36)
    swieci(st, 1020, 470, 900, 0.37, alpha=0.5, barwa=(1.0, 0.74, 0.56), sy=0.5)
    for i, (x, sk, sd, p_) in enumerate(((-160, 560, 1231, 0.44), (420, 520, 1232, 0.45), (930, 600, 1233, 0.44), (1500, 540, 1234, 0.45))):
        klad(st, f"daleki kadłub {i}", _kadlub(seed=sd, kol=(158, 170, 184), pas=(134, 112, 120)), x, 560, p_, w=sk, rodzaj="dekoracja", sx=-1 if i % 2 else 1, blur=None, cien=None, haze=0.35)
    for i, (x, p_) in enumerate(((-420, 0.5), (190, 0.51), (760, 0.5), (1330, 0.51), (1900, 0.5))):
        klad(st, f"statecznik {i}", _statecznik(seed=1207 + i, pas=((72, 104, 130), (168, 72, 54), (196, 150, 70))[i % 3]), x, 588, p_, h=300 + 30 * (i % 2), rodzaj="dekoracja", blur=None, cien=(6, 6, 10, 0.3))
    with u.obiekt("ziemia", "dekoracja", rzad="podloga", p=P.droga):
        st.put(KL.spr("ziemia", _trawa_z(), rim=0, crop=False, pad=0), CX, 574, P.droga, w=3000, anchor=(0.5, 0.0), shadow=None)
    for i, (x, sk, sd, sx) in enumerate(((60, 860, 1203, 1), (1080, 900, 1204, -1))):
        klad(st, f"kadłub {i}", _kadlub(seed=sd, pas=((168, 72, 54), (72, 104, 130))[i]), x, 622, P.droga + 0.02, w=sk, rodzaj="dekoracja", sx=sx, blur=0, cien=(10, 8, 14, 0.4))
    klad(st, "silnik", _silnik(), 960, 652, P_LALKI - 0.006, w=300, rodzaj="mebel", rzad="lalki")
    # Christian
    ide = t < ru - 0.35
    r = A.chod(t, (-0.3, 40 - 184), (ru - 0.35, STOI - 184), (ru - 0.05, STOI + 118 - 30), (wrz - 0.12, STOI + 30), (stz + 0.6, STOI + 30), (stz + 1.1, STOI - 150))
    sied = A.okno(t, si, si + 0.09)
    drg = math.exp(-6 * max(0, t - si)) * math.sin(max(0, t - si) * 34) if t > si else 0
    osiad = 15 * sied + 5 * drg
    TY = STOPY - 40
    trz = 2.0 * math.sin(t * 31) * ide
    P_T = P_LALKI + 0.003
    klad(st, "taczka (tył)", _taczka(), TX, TY + osiad - 10 + trz, P_T, w=300, rodzaj="rzecz", rot=3.0 * sied + 1.2 * drg, cien=(8, 6, 9, 0.45))
    rr = math.radians(3.0 * sied + 1.2 * drg)

    def w_taczce(dx, dy):  # punkt taczki (dx od środka, dy w górę od ziemi)
        return TX + dx * math.cos(rr) + dy * math.sin(rr), TY - 10 + osiad + trz + dx * math.sin(rr) - dy * math.cos(rr)
    for i, (dx, dy, wz) in enumerate(((-28, 122, 62), (22, 132, 70), (70, 120, 60), (-4, 160, 58), (48, 168, 64), (96, 142, 54))):
        x, y = w_taczce(dx, dy + 3 * abs(math.sin(t * 17 + i)) * ide)
        klad(st, f"zegar {i}", _zegar_k(i), x, y, P_T + 0.0002 + 0.00001 * i, w=wz, anchor=(0.5, 0.5), rot=12 * math.sin(i * 2) + 3 * math.sin(t * 13 + i) * ide, cien=(3, 4, 4, 0.4))
    # rura: z silnika do taczki
    if t >= wrz:
        x, y = w_taczce(10, 176 + 8 * drg)
        klad(st, "rura", rura(), x, y, P_T + 0.0004, w=210, anchor=(0.5, 0.5), rot=-12 + 4 * drg, cien=(4, 6, 6, 0.4))
    klad(st, "taczka", _taczka(przod=True), TX, TY + osiad - 10 + trz, P_T + 0.0006, w=300, rodzaj="rzecz", rot=3.0 * sied + 1.2 * drg, cien=None)
    kx, ky = TX + 114, TY + 4
    klad(st, "koło", _kolo(), kx, ky, P_T + 0.0007, w=74, rodzaj="rzecz", rot=0 if t >= si else (TX - STOI) * 1.5, sx=1 + 0.22 * sied, sy=1 - 0.40 * sied, cien=(4, 4, 6, 0.4))
    kurz(st, t, si, kx, ky, P_T + 0.002, sila=0.9, ile=7, seed=31)
    kreski(st, t, si, kx, ky - 24, P_LALKI + 0.006, r=52, ile=8, trwa=0.18)
    rwie = A.okno(t, ru - 0.05, wrz - 0.12)
    niesie = ru - 0.1 < t < wrz

    def c_przod(s):
        if t < ru - 0.35:
            return w_taczce(-140, 104)
        z = A.gladko(A.okno(t, ru - 0.35, ru - 0.05))
        a, b = w_taczce(-140, 104), (886, 548)
        if t < ru - 0.05:
            return a[0] + (b[0] - a[0]) * z, a[1] + (b[1] - a[1]) * z
        c = (TX + 34, 470)
        if t < wrz:
            q = A.gladko(A.okno(t, ru - 0.02, wrz))
            return b[0] + (c[0] - b[0]) * q, b[1] + (c[1] - b[1]) * q - 60 * math.sin(math.pi * q)
        q = A.gladko(A.okno(t, wrz + 0.1, wrz + 0.5))
        e = s["punkt"](236, 300)
        return c[0] + (e[0] - c[0]) * q, c[1] + (e[1] - c[1]) * q
    fl = 1.0 if t < ru + 0.02 or t > wrz + 0.2 else A.tor(t, (ru + 0.02, 1.0), (ru + 0.16, -1.0))
    if t > stz + 0.6:
        fl = 1.0
    C = u.lalka("Roger Christian", "christian", r["x"], 372, y=STOPY - 28, flip=fl, hop=r["hop"], lean=r["lean"] + 5 * ide, przod=blisko(c_przod), tyl=blisko(lambda s: (w_taczce(-140, 104)[0] + 6, w_taczce(-140, 104)[1] - 5), "tyl") if ide else 12,
                mina=[(0, "neutral"), (ru, "radosc"), (si + 0.05, "strach"), (stz + 0.2, "zdziwienie"), (da + 0.2, "radosc"), (dz, "zdziwienie")], wejscie=False, kiwa=5 * math.sin(t * 3), twarz_zakryta=ru - 0.4 < t < wrz + 0.2)
    if niesie:
        hx, hy = C["przod"]["dlon"]
        klad(st, "rura", rura(), hx + 6, hy + 2, C["p"] + 0.0036, w=210, anchor=(0.5, 0.5), rot=-4 - 40 * math.sin(math.pi * rwie), z=0.05, cien=(4, 6, 6, 0.4))
    # stróż wychyla się spod skrzydła, podchodzi i dokłada budzik
    klad(st, "skrzydło", _skrzydlo_z(), 1250, 556, P_LALKI + 0.004, w=520, rodzaj="mebel", rzad="lalki", rot=-7, cien=(10, 14, 14, 0.4))
    if t > stz - 0.15:
        rs = A.chod(t, (stz, 1130), (stz + 0.35, 1080), (stz + 0.8, 1080), (da - 0.25, 906))
        wst = A.gladko(A.okno(t, stz - 0.15, stz + 0.4))
        pod = A.gladko(A.okno(t, stz + 0.7, stz + 1.0))
        bcel = w_taczce(54, 196)
        q = A.gladko(A.okno(t, da - 0.25, da + 0.1))

        def s_przod(s):
            a = s["punkt"](238, 286)
            z = q * (1 - A.gladko(A.okno(t, da + 0.18, da + 0.5)))
            return a[0] + (bcel[0] + 26 - a[0]) * z, a[1] + (bcel[1] - 22 - a[1]) * z - 34 * math.sin(math.pi * min(1, z))
        S = u.lalka("stróż", "stroz", rs["x"], 378, y=STOPY - 22 + 60 * (1 - wst), flip=-1.0, hop=rs["hop"], lean=14 * (1 - pod) * wst + 4 * q, przod=blisko(s_przod), tyl=12, mina=[(0, "zlosc"), (stz + 0.75, "neutral"), (da, "radosc")], wejscie=False, kiwa=6 * math.sin(t * 4) * (1 - q), twarz_zakryta=wst < 1)
        if t > stz + 0.7 and t < da + 0.1:
            hx, hy = S["przod"]["dlon"]
            klad(st, "budzik", budzik(), hx - 6, hy + 22, S["p"] + 0.0046, w=56, rot=-6, z=0.06, cien=(3, 5, 5, 0.4))
    if t >= da + 0.1:
        dzw = 1.0 if t >= dz else 0.0
        x, y = w_taczce(54, 176)
        klad(st, "budzik", budzik(), x + 3 * math.sin(t * 70) * dzw, y - 5 * abs(math.sin(t * 38)) * dzw, P_T + 0.0005, w=56, rot=10 * math.sin(t * 60) * dzw, cien=(3, 5, 5, 0.4))
        for j in range(4):
            kreski(st, t, dz + 0.24 * j, x, y - 34, P_LALKI + 0.008, r=48, ile=9, trwa=0.18)
    rampa(st)
    zaslona(st, t, T, 3)
    swiatlo(st, w, t, barwa=(1.05, 0.97, 0.98), dim=1.02)
