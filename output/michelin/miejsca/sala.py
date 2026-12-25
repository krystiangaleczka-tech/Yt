"""Sala jadalna: wieczór z ośmioma stolikami i kominkiem, lina kelnera nad obrusami, rachunek, którego nikt nie chce."""
import math

import rzeczy as RZ
import wspolne as W
from wspolne import A, K, KL, U, sl

BORDO, ZLOTO, KREM = (112, 40, 50), (217, 164, 65), (241, 230, 208)
TYL = ((128, "gosc_kapelusz"), (404, "gosc_dama"), (876, "gosc_slomka"), (1152, "gosc_pani"))  # stoliki w głębi
PRZOD = ((-16, "gosc_beret"), (268, "gosc_broda"), (640, "gosc_ruda"), (1010, "gosc_mlody"), (1300, "gosc_melonik"))
P_TYL = W.P.wzgorza


@KL.klocek
def kominek(w=300, h=250, kolor=(150, 118, 92), ogien=True, seed=1301):
    """Kominek z kamienia z ogniem w środku."""
    parts = [(KL.R(10, 30, w - 10, h), kolor, dict(edge=2, shade=0.16)), (KL.R(0, 8, w, 36), KL.sh(kolor, 1.2), dict(edge=2)), (KL.M(KL.R(62, 120, w - 62, h), KL.E(w / 2, 122, (w - 124) / 2, 46)), (38, 26, 24), dict(cien=0.1))]
    for i, (x, hh) in enumerate(((104, 62), (130, 92), (158, 78), (186, 58)) if ogien else ()):
        parts.append((KL.P([(x - 20, h - 12), (x, h - 12 - hh), (x + 20, h - 12)]), (222, 104, 44) if i % 2 else (246, 170, 74), dict(cien=0.0)))
    parts += [(KL.R(84, h - 22, w - 84, h - 6), (92, 62, 44), dict(edge=1))]
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def tafla(d=150, seed=1303):
    """Tafla lustra: sala w odbiciu, dwie smugi."""
    im = KL.sklej(d, d, [(KL.E(d / 2, d / 2, d / 2 - 2, d / 2 - 2), (170, 178, 176), dict(kind="gladki", shade=0.2)), (KL.M(KL.R(d * 0.12, d * 0.62, d * 0.88, d * 0.8)), (128, 74, 70), dict(kind="gladki", cien=0.0))], seed)
    return KL.warstwa(im, lambda dr: (dr.line([(d * 0.24, d * 0.56), (d * 0.52, d * 0.2)], fill=(255, 255, 255, 130), width=8), dr.line([(d * 0.4, d * 0.62), (d * 0.66, d * 0.28)], fill=(255, 255, 255, 90), width=5)))


@KL.klocek
def kinkiet(seed=1305):
    return KL.sklej(60, 90, [(KL.R(26, 40, 34, 84), (180, 140, 70), dict(edge=1)), (KL.P([(8, 40), (52, 40), (42, 8), (18, 8)]), (250, 222, 156), dict(edge=1, kind="gladki"))], seed)


def lustro(st, t, x, y, d=176):
    """Lustro nad kominkiem w ramie z opony."""
    W.rz(st, t, "tafla lustra", tafla(), x, y, w=d * 0.68, p=W.P_DEKO, anchor=(0.5, 0.5), rodzaj="dekoracja")
    W.rz(st, t, "rama lustra z opony", RZ.opona(240, "pusta"), x, y, w=d, p=W.P_DEKO + 0.002, anchor=(0.5, 0.5))


def tlo(st, t, sciana=BORDO, wzor=None, podl=(118, 78, 60), ogien=1.0, kinkiety=True, y_pod=522, seed=1307):
    W.sciana(st, KL.sciana(W.SC_W, W.SC_H, sciana, wzor="romby", wzor_kolor=wzor or KL.sh(sciana, 0.86), gzyms=(-6, (150, 108, 66)), boazeria=(420, KL.sh(sciana, 0.7), "plyciny"), cokol=(506, KL.sh(sciana, 0.5)),
                          x0=W.SC_X0, y0=W.SC_Y0, seed=seed))
    W.podloga(st, KL.podloga(2600, 280, "parkiet", podl, seed=seed + 1), y=y_pod)
    W.deko(st, "kominek", kominek(ogien=ogien > 0), 640, 292, h=242, napisy=False)
    lustro(st, t, 640, 196)
    if ogien > 0:
        W.poswiata(st, 640, 490, 420 + 26 * math.sin(t * 7), W.P_DEKO + 0.01, 0.42 * ogien, (1.0, 0.62, 0.3))
    for x in (120, 360, 920, 1160):
        W.deko(st, f"kinkiet {x}", kinkiet(), x, 210, h=84, napisy=False)
        if kinkiety:
            W.poswiata(st, x, 226, 260, W.P_DEKO + 0.01, 0.3, (1.0, 0.82, 0.5))


def stolik(st, t, i, x, y, w, h, p, obrus=KREM, swieca=1.0, strona=1):
    """Stolik z obrusem do ziemi i świecą; (x, y) — środek dołu."""
    img, _ = W.stolik(150, 230, obrus, True, 1311 + i % 3)
    W.rz(st, t, f"stolik {i}", img, x, y, w=w, p=p, rodzaj="mebel")
    top = y - w * 150 / 230 * 0.925
    if swieca is not None:
        W.rz(st, t, f"świeca {i}", RZ.swieca(90, swieca > 0.05), x + strona * w * 0.32, top + 3, h=w * 0.27, p=p + 0.0012, sx=1.0)
        if swieca > 0.05:
            W.poswiata(st, x + strona * w * 0.32, top - w * 0.2, w * (0.95 + 0.08 * math.sin(t * 9 + i * 2)), p + 0.0014, 0.34 * swieca, (1.0, 0.78, 0.42))
    return top


def gosc(st, t, key, x, y_siedz, h, p_rzad, flip=1, **kw):
    return K.lalka(st, t, kw.pop("nazwa", key), key, x, h=h, y=W.y_siedzi(key, h, y_siedz), siedzi=True, flip=flip, rzad=p_rzad[0], glebia=p_rzad[1], **kw)


K.RZEDY["sala_tyl"] = P_TYL
K.RZEDY["sala_przod"] = W.P_LALKI


def talerz_na_nitkach(st, t, nazwa, x, y, w, danie, p, z=0.0, nitki=True):
    W.rz(st, t, nazwa, RZ.talerz(200, danie), x, y, w=w, p=p, anchor=(0.5, 0.62), rot=2.4 * math.sin(t * 2.6 + x * 0.01), z=z)
    if nitki:
        for s in (-1, 1):
            W.nitka(st, t, nazwa, [(x + s * w * 0.46, y), (x + s * w * 0.12, y - 150), (x + s * w * 0.1, -160)], p, z=z - 0.001)


def s_hak_talerze(st, w, t, T):
    tp, ti, tj = sl("hak_talerze", "plates"), sl("hak_talerze", "inspectors"), sl("hak_talerze", "judge")
    A.kadr(st, t, T, "PO", na=(560, 372), do=(716, 380), ruch_="panorama", seed=3, wejscie=(-60, 0, 0.9), wstrzas=[(ti, 5)])
    tlo(st, t)
    kk = A.ruch(A.okno(t, ti - 0.14, ti + 0.1), 0.1, 0.1)  # karty w górę
    kj = A.gladko(A.okno(t, tj, tj + 0.18))  # nad kartami zostają oczy
    for grupa, (rzad, h, base, sw, sh_) in ((TYL, ("sala_tyl", 226, 616, 150, 96)), (PRZOD, ("sala_przod", 306, 700, 206, 132))):
        for i, (x, key) in enumerate(grupa):
            f = 1 if x < 640 else -1
            top = base - sw * 150 / 230 * 0.925
            n = f"{key} {i}"
            je = 0.5 + 0.5 * math.sin(t * 3.1 + i * 1.9 + h)
            sk = h / 306
            yt = lambda s: s["punkt"](162, 170)  # noqa: E731
            karta = lambda s: (yt(s)[0] + f * 18 * sk, yt(s)[1] + (-20 + 44 * kj) * sk)  # noqa: E731
            cel = (lambda s, je=je, f=f, sk=sk, top=top: (s["bark_przod"][0] + f * 52 * sk + (karta(s)[0] - s["bark_przod"][0] - f * 52 * sk) * kk, top - 8 - 40 * je * sk * (1 - kk) + (karta(s)[1] - top + 8) * kk))
            szk = gosc(st, t, key, x + 18 * f * -1, top + 62 * sk, h, (rzad, -0.6), flip=f, nazwa=n, przod=cel, tyl=(lambda s, sk=sk, f=f: (s["bark_tyl"][0] + f * 20 * sk, s["bark_tyl"][1] + 58 * sk)), twarz_zakryta=kk > 0.02,
                       kiwa=5 * math.sin(t * 2.2 + i * 2) * (1 - kk), mina=[(0.0, "neutral" if i % 2 else "radosc"), (ti, "strach")])
            if kk > 0.02:
                hx, hy = szk["przod"]["dlon"]
                W.rz(st, t, f"karta dań {n}", RZ.karta_dan(110, 150), hx - f * 6 * sk, hy + 8 * sk, h=84 * sk, p=szk["p"] + 0.0012, anchor=(0.5, 0.5), rot=(1 - kk) * 40 * f, z=0.3)
            stolik(st, t, i + (10 if rzad == "sala_tyl" else 0), x + 26 * f, base, sw, sh_, (P_TYL if rzad == "sala_tyl" else W.P_LALKI) + 0.003, swieca=1.0, strona=f)
    # talerze suną po nitkach nad stolikami; jeden schodzi przed gościa
    for i in range(7):
        dania = ("ryba", "mieso", "zupa", "salatka", "deser", "ryba", "mieso")[i]
        x = -260 + i * 236 + 118 * t
        y = 330 + 26 * math.sin(i * 2.1) + 5 * math.sin(t * 3 + i)
        pw = 128
        if i == 3:
            cel = (640 - 26 - 28, 700 - 206 * 150 / 230 * 0.925 + 2)
            k = A.gladko(A.okno(t, tp - 0.5, tp + 0.12))
            x0 = -260 + i * 236 + 118 * min(t, tp - 0.5)
            x, y, pw = x0 + (cel[0] - x0) * min(1.0, 2.2 * k), y + (cel[1] - y) * k + 3 * A.puls(t, tp + 0.12, 0.03, 0.02, 0.12), 128 - 30 * k
        talerz_na_nitkach(st, t, f"talerz {i}", x, y, pw, dania, W.P_LALKI + 0.006, z=0.01 * i, nitki=i != 3 or t < tp + 0.25)
    W.rampa(st)
    st.spot = (640, 430, W.P_LALKI, 820, 0.3)
    W.swiatlo(st, w, t, dim=1.05, extra=(1.06, 0.99, 0.9))


# ---------- lina nad salą ----------

def _sala_ciemna(st, t, swiece, seed=1331):
    tlo(st, t, sciana=(78, 28, 38), podl=(84, 52, 44), ogien=0.35 * swiece, kinkiety=False, seed=seed)


def s_list_talerz(st, w, t, T):
    tp, tr, tk = sl("list_talerz", "plate"), sl("list_talerz", "reputation"), W.koniec_kw("list_talerz")
    A.kadr(st, t, T, "PS", na=(560, 400), do=(680, 396), ruch_="panorama", seed=36, wejscie=(-70, 0, 1.0))
    gas = 1 - 0.75 * A.gladko(A.okno(t, tk, tk + 0.5))
    _sala_ciemna(st, t, gas)
    kol = 16 * math.sin(t * 3.0) * A.okno(t, tp - 0.3, tp + 0.6) * (1 - 0.85 * A.gladko(A.okno(t, tr, tr + 0.5)))
    x = A.tor(t, (-0.4, 430), (0.5, 478), (0.9, 486), (tp + 0.2, 528), (tp + 1.0, 552), (tr - 0.4, 640), (tr, 654))
    ylina = 470
    pts = [(-120, 402), (x - 150, ylina - 16), (x, ylina + 4), (x + 150, ylina - 16), (1420, 402)]
    with K.uk(st, t).obiekt("lina", "rzecz", p=W.P_LALKI - 0.004):
        st.line(pts, W.P_LALKI - 0.004, width=5, color=(214, 184, 128), alpha=1.0)
        st.line([(a, b + 1.6) for a, b in pts], W.P_LALKI - 0.0042, width=5, color=(120, 90, 56), alpha=1.0)
    ruch_ = 0.4 < abs(A.tor(t + 0.04, (-0.4, 430), (0.5, 478), (0.9, 486), (tp + 0.2, 528), (tp + 1.0, 552), (tr - 0.4, 640), (tr, 654)) - x) / 0.04
    lean = kol * 0.8
    rowno = A.ruch(A.okno(t, tr, tr + 0.4), 0.05, 0.08)
    szk = K.lalka(st, t, "kelner", "kelner", x, h=300, y=ylina + 6, lean=lean, hop=5 if ruch_ else 0, przod=(lambda s: (s["bark_przod"][0] + 84, s["bark_przod"][1] - 34 - kol * 0.9)), tyl=(lambda s: (s["bark_tyl"][0] - 60 - 24 * rowno, s["bark_tyl"][1] + 30 - 62 * rowno + kol)),
                  mina=[(0.0, "neutral"), (tp, "strach"), (tr + 0.3, "neutral")], kiwa=-kol * 0.4)
    hx, hy = szk["przod"]["dlon"]
    W.rz(st, t, "jedyny talerz", RZ.talerz(200, "ryba"), hx + 4, hy - 9, w=132, p=W.P_LALKI + 0.002, anchor=(0.5, 0.86), rot=-lean * 0.4 + kol * 1.25, z=0.3)
    # goście pod liną: głowy odwracają się za kelnerem, na końcu wstrzymują oddech
    for i, (gx, key) in enumerate(((150, "gosc_dama"), (420, "gosc_broda"), (730, "gosc_beret"), (1010, "gosc_mlody"), (1260, "gosc_pani"))):
        f = 1 if gx < x else -1
        gosc(st, t, key, gx, 690, 306, ("sala_przod", -0.4), flip=f, przod=(lambda s, f=f: (s["bark_przod"][0] + f * 24, s["bark_przod"][1] + 54)), tyl=18, kiwa=-13 - 5 * A.gladko(A.okno(t, tk, tk + 0.3)), mina=[(0.0, "neutral"), (tp + 0.15 * i, "zdziwienie"), (tk, "strach")])
        stolik(st, t, i, gx + 30 * f, 742, 200, 130, W.P_LALKI + 0.004, swieca=gas, strona=f)
    W.snop(st, x + 40, -60, 620, 420, p=W.P_LALKI + 0.012, kolor=(255, 236, 184), alpha=0.32)
    W.rampa(st)
    st.spot = (x + 30, 360, W.P_LALKI, 360 + 120 * gas, 0.55)
    W.swiatlo(st, w, t, dim=1.06, extra=(1.05, 0.98, 0.9))


def s_str_winni(st, w, t, T):
    td, te, tg = sl("str_winni", "dining"), sl("str_winni", "everybody"), sl("str_winni", "guilty")
    A.kadr(st, t, T, "PP", na=(470, 420), do=(760, 420), ruch_="panorama", seed=37, wejscie=(-90, 0, 0.8))
    _sala_ciemna(st, t, 0.4, seed=1331)
    X = (300, 590, 850)
    sx = A.tor(t, (-0.3, 20), (td - 0.05, X[0]), (te - 0.25, X[0] + 20), (te + 0.02, X[1]), (te + 0.3, X[1] + 20), (te + 0.5, X[2]), (tg - 0.2, X[2] + 10), (tg + 0.05, 1052), (T, 1060))
    chw = (td, te, te + 0.45)
    with K.uk(st, t).obiekt("lina", "rzecz", p=W.P_LALKI - 0.006):
        st.line([(-120, 300), (640, 352), (1420, 300)], W.P_LALKI - 0.006, width=4, color=(190, 160, 112), alpha=1.0)
    for i, (gx, key) in enumerate(zip(X, ("gosc_kapelusz", "gosc_dama", "gosc_chudy"))):
        k = A.ruch(A.okno(t, chw[i], chw[i] + 0.22), 0.05, 0.1)
        f = -1 if i == 0 else 1
        a0 = 34 + 6 * math.sin(t * 4 + i)
        gosc(st, t, key, gx, 640, 330, ("sala_przod", -0.4), flip=f, przod=a0 + (158 - a0) * k + 3 * math.sin(t * 13) * (k > 0.9), tyl=-(12 + 150 * k) if False else 12 + 146 * k, lift=10 * A.puls(t, chw[i], 0.08, 0.05, 0.2), mina=[(0.0, "neutral"), (chw[i], "strach")])
        stolik(st, t, i, gx + 8, 712, 212, 130, W.P_LALKI + 0.004, swieca=0.4, strona=-1)
        if t < chw[i]:
            W.rz(st, t, f"talerz gościa {i}", RZ.talerz(200, ("mieso", "deser", "ryba")[i]), gx + 30, 578, w=92, p=W.P_LALKI + 0.0052, anchor=(0.5, 0.7))
        else:
            W.rz(st, t, f"talerz gościa {i}", RZ.talerz(200, ("mieso", "deser", "ryba")[i]), gx + 30, 578 - 14 * A.puls(t, chw[i], 0.05, 0.02, 0.14), w=92, p=W.P_LALKI + 0.0052, anchor=(0.5, 0.7))
    k = A.ruch(A.okno(t, tg, tg + 0.2), 0.0, 0.1)
    W.rz(st, t, "pies", RZ.pies(170, 150, lapy=k > 0.4), 1066, 706 - 16 * math.sin(math.pi * W.clamp((t - tg) / 0.3)), h=150, p=W.P_LALKI + 0.002, sx=-1.0, rot=3 * math.sin(t * 20) * A.puls(t, tg, 0.05, 0.1, 0.3))
    # reflektor śledczy: krąg światła i snop z góry
    W.snop(st, sx, -40, 660, 330, p=W.P_LALKI + 0.012, kolor=(255, 240, 196), alpha=0.42)
    W.rampa(st)
    st.spot = (sx, 520, W.P_LALKI, 250, 0.74)
    W.swiatlo(st, w, t, dim=1.1, extra=(1.04, 0.99, 0.92))


def s_z_kto_placi(st, w, t, T):
    ts, tp, td = sl("z_kto_placi", "say"), sl("z_kto_placi", "paying"), sl("z_kto_placi", "dinners")
    A.kadr(st, t, T, "PS", na=(500, 440), do=(800, 440), ruch_="panorama", seed=58, wejscie=(-60, 0, 1.0))
    tlo(st, t, sciana=(142, 104, 84), podl=(150, 112, 82), ogien=0.0, kinkiety=True, seed=1351)
    W.lampa(st, t, 470, KL.lampa("kula", (236, 226, 200)), h=120, y=-30, seed=1353, alpha=0.36, w_swiatla=620, swiatlo_=(1.0, 0.95, 0.84))
    W.lampa(st, t, 900, KL.lampa("kula", (236, 226, 200)), h=120, y=-30, seed=1354, alpha=0.36, w_swiatla=620, swiatlo_=(1.0, 0.95, 0.84))
    G = ((470, "gosc_melonik", ts), (690, "gosc_beret", tp), (890, "gosc_slomka", tp + 0.45), (1090, "gosc_kapelusz", td))
    for i, (gx, key, tz) in enumerate(G):
        kz = A.ruch(A.okno(t, tz - 0.05, tz + 0.4), 0.08, 0.0)
        W.rz(st, t, f"krzesło {i}", KL.krzeslo(300, (122, 84, 58), "drewno", seed=1361 + i), gx, W.STOPY, h=246, p=W.P_LALKI - 0.006)
        h = 312
        y_s = 610
        bliz = A.gladko(A.okno(t, tz - 1.0, tz - 0.3))
        _, hat = U.bez_kapelusza(key)
        f = W.J.figura(key)
        szk = None
        if kz < 0.97:
            szk = gosc(st, t, W.goly(key), gx, y_s + 150 * max(0.0, kz), h, ("sala_przod", -0.5), flip=-1, nazwa=key, przod=18 + 40 * bliz * (kz <= 0), tyl=14, kiwa=6 * math.sin(t * 2 + i), twarz_zakryta=kz > 0.0, mina=[(0.0, "neutral"), (tz - 0.9, "strach")])
        # kapelusz zostaje: przez chwilę wisi w powietrzu, potem siada na oparciu krzesła
        sc = h / f.wys
        if kz <= 0.02 and szk:
            hx, hy = szk["punkt_g"](150, 104)
            ho = szk["rot"]
        else:
            dt = t - tz
            yk0 = W.y_siedzi(key, h, y_s) - (f.stopa - 104) * sc
            yk = min(yk0 + 4 + 900 * max(0.0, dt - 0.3) ** 2, 470)
            hx, hy, ho = gx, yk, 5 * math.sin(dt * 14) * math.exp(-3 * dt)
        K.uk(st, t).put(f"kapelusz {key}", hat, hx, hy, W.P_LALKI - 0.0006, "rzecz", h=f.ch * sc, anchor=(0.5, 104 / f.ch), rot=ho, sx=-1.0, z=0.03, shadow=(2, 3, 2.5, 0.42))
        stolik(st, t, i, gx - 12, W.STOPY + 2, 196, 130, W.P_LALKI + 0.004, obrus=(228, 218, 198), swieca=None)
        fal = 3 * math.sin(t * 24) * A.puls(t, tz + 0.2, 0.1, 0.2, 0.5)
        W.rz(st, t, f"resztki {i}", RZ.talerz(200, "pusty"), gx - 30, 586 + fal * 0.4, w=78, p=W.P_LALKI + 0.0052, anchor=(0.5, 0.7))
        W.rz(st, t, f"kieliszek {i}", RZ.kieliszek(80), gx + 38, 588 + fal * 0.4, h=48, p=W.P_LALKI + 0.0054, rot=fal)
    x = A.tor(t, (-0.5, 210), (ts - 0.6, 288), (ts + 0.5, 294), (tp - 0.2, 524), (tp + 0.6, 536), (td - 0.35, 878), (T, 886))
    v = abs(A.tor(t + 0.04, (-0.5, 210), (ts - 0.6, 288), (ts + 0.5, 294), (tp - 0.2, 524), (tp + 0.6, 536), (td - 0.35, 878), (T, 886)) - x) / 0.04
    wyc = A.puls(t, ts - 0.6, 0.3, 0.7, 0.4) + A.puls(t, tp - 0.3, 0.3, 0.8, 0.4) + A.puls(t, td - 0.4, 0.3, 5, 0.3)
    szk = K.lalka(st, t, "Bras", "bras", x, h=330, rzad="przod", glebia=1.0, przod=34 + 46 * min(1.0, wyc), tyl=12, hop=6 if v > 10 else 0, lean=2 if v > 10 else 0, mina=[(0.0, "neutral"), (ts + 0.3, "zdziwienie"), (tp + 0.5, "zlosc"), (td + 0.2, "zdziwienie")])
    W.w_dloni(st, t, "rachunek", RZ.rachunek(150, 300, "BILL"), szk, (0.5, 0.04), 150, rot=5 * math.sin(t * 5))
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.04, extra=(1.02, 0.99, 0.93))
