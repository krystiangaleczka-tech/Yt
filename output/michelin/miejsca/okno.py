"""Okno: okrągły bulaj w drzwiach kuchni, szyba na całą ścianę latem i zimą. Rama bulaja to opona; ta sama opona leży za szybą w trawie."""
import math

import rzeczy as RZ
import wspolne as W
from sala import kinkiet, stolik
from wspolne import A, K, KL, sl


# ---------- 38: okrągłe okienko w drzwiach ----------

@KL.klocek
def skrzydlo_bulaj(r=196, seed=2601):
    """Skrzydło drzwi kuchni z wyciętym okrągłym otworem (środek arkusza)."""
    w, h = 1500, 900
    k = (62, 48, 42)
    parts = [(KL.R(0, 0, w, h), k, dict(edge=0, shade=0.06))]
    for a in ((40, 40, 440, 860), (w - 440, 40, w - 40, 860)):
        parts.append((KL.R(*a), KL.sh(k, 0.86), dict(edge=2)))
    parts += [(KL.R(w / 2 - 260, h - 170, w / 2 + 260, h - 60), (150, 122, 80), dict(edge=2, shade=0.1))]
    parts += [(KL.E(w / 2 + s * 240, h - 150 + d, 5, 5), (90, 70, 46), dict(cien=0.1)) for s in (-1, 1) for d in (0, 70)]
    im = KL.sklej(w, h, parts, seed)
    a = KL.np.asarray(im.getchannel("A")).copy()
    yy, xx = KL.np.mgrid[0:h, 0:w]
    a[(xx - w / 2) ** 2 + (yy - h / 2) ** 2 < r * r] = 0
    im.putalpha(KL.Image.fromarray(a))
    return im


def s_str_para(st, w, t, T):
    tp, tb = sl("str_para", "couple"), sl("str_para", "bite")
    A.kadr(st, t, T, "Z", na=(640, 496), ruch_="dojazd", seed=38, wejscie=(0, -34, 0.8), drift=0.4, truck=0.2)
    W.wnetrze(st, (92, 64, 54), wzor="pasy", wzor_kolor=(84, 58, 49), gzyms=(-20, (120, 84, 60)), boaz=(470, (108, 74, 54), "plyciny"), podl=("deski", (120, 88, 64)), seed=2603)
    # sala przesuwa się w okienku: od samotnego gościa do szepczącej pary
    k = A.gladko(A.okno(t, tp - 0.55, tp + 0.35))
    dx = -430 * k
    for i, x in enumerate((430, 860, 1250)):
        W.deko(st, f"kinkiet {i}", kinkiet(), x + dx * 0.8, 340, h=70, napisy=False)
        W.poswiata(st, x + dx * 0.8, 354, 260, W.P_DEKO + 0.01, 0.34, (1.0, 0.8, 0.5))
    zw = A.gladko(A.okno(t, tb - 0.06, tb + 0.10))
    ALL = lambda f: f if zw < 0.5 else -f  # noqa: E731
    # tło: dwoje gości przy dalszym stoliku
    for i, (kto, x, f) in enumerate((("gosc_kapelusz", 470, 1), ("gosc_pani", 1210, -1), ("gosc_chudy", 880, -1))):
        K.lalka(st, t, f"gość w głębi {i + 1}", kto, x + dx * 0.92, h=250, y=W.y_siedzi(kto, 250, 590), siedzi=True, flip=ALL(f), rzad="przy_scianie", przod=30, mina=[(0.0, "neutral"), (tb, "zdziwienie")], twarz_zakryta=True)
        stolik(st, t, 30 + i, x + dx * 0.92 + 6, 640, 150, 92, W.P.droga + 0.05, obrus=(206, 190, 164), swieca=None)
    # samotny gość wącha widelec
    gx = 628 + dx
    wa = 1 - A.okno(t, tp - 0.4, tp)
    if gx > 300:
        sg = K.lalka(st, t, "samotny gość", "gosc_melonik", gx, h=330, y=W.y_siedzi("gosc_melonik", 330, 636), siedzi=True, przod=(lambda s: (s["punkt"](238, 158)[0] + 12 + 2 * math.sin(t * 9), s["punkt"](238, 158)[1] + 44)), tyl=26, lokiec=("dol", "dol"), lean=2 * math.sin(t * 2), kiwa=4 * math.sin(t * 9) * wa, mina=[(0.0, "zdziwienie")])
        W.w_dloni(st, t, "widelec", RZ.sztuciec("widelec", 130), sg, (0.5, 0.8), 70, rot=-16, napis=False)
        stolik(st, t, 0, gx + 40, 712, 220, 134, W.P_PRZOD, obrus=(240, 230, 208), swieca=None)
        W.rz(st, t, "talerz samotnego", RZ.talerz(200, "mieso"), gx + 40, 584, w=112, p=W.P_PRZOD + 0.003, anchor=(0.5, 0.8))
    # para: szepczą nad talerzem, potem wszyscy patrzą na nas
    px = 1070 + dx
    if px < 1000:
        sz = 1 - zw
        for i, (kto, x, f) in enumerate((("gosc_dama", px - 84, 1), ("gosc_broda", px + 84, -1))):
            K.lalka(st, t, f"para {i + 1}", kto, x, h=316, y=W.y_siedzi(kto, 316, 636), siedzi=True, flip=ALL(f) if i == 1 else f, lean=f * (7 + 1.5 * math.sin(t * 6 + i)) * sz, przod=(lambda s: (s["bark_przod"][0] + s["flip"] * 34, s["bark_przod"][1] - 30 * (0.5 + 0.5 * math.sin(t * 5)) + 20)) if sz > 0.5 else 24, tyl=18, kiwa=(6 + 3 * math.sin(t * 9 + i)) * sz - 8 * zw, mina=[(0.0, "neutral"), (tb, "zdziwienie")], mowi=[(tp - 0.4, tb)] if i == 0 else None)
        stolik(st, t, 1, px, 712, 200, 130, W.P_PRZOD, obrus=(240, 230, 208), swieca=None)
        W.rz(st, t, "talerz pary", RZ.talerz(200, "ryba"), px, 588, w=108, p=W.P_PRZOD + 0.003, anchor=(0.5, 0.8))
    # skrzydło drzwi z okrągłym okienkiem i ramą z opony (najbliższy plan)
    p = W.P.rekwizyty
    st.put(KL.spr("skrzydło z okienkiem", skrzydlo_bulaj(), rim=0, crop=False, pad=0), 640, 496, p, w=1500, anchor=(0.5, 0.5), shadow=(0, 0, 16, 0.7))
    W.opona(st, t, "opona rama okienka", 640, 496, 474, p=p + 0.002, felga="pusta", rot=3)
    st.put(W.J.glow(), 640, 496, p + 0.004, w=560, anchor=(0.5, 0.5), mode="add", alpha=0.08, shadow=None, tint=(1.0, 0.85, 0.6))
    W.swiatlo(st, w, t, dim=1.04, extra=(1.05, 0.98, 0.88))


# ---------- wielka szyba ----------

@KL.klocek
def szyby(rama=(110, 100, 86), seed=2611):
    """Rama wielkiego okna na całą ścianę: słupki i belki, środek wycięty."""
    w, h = 1700, 640
    parts = [(KL.R(0, 0, w, 34), rama, dict(edge=2)), (KL.R(0, h - 44, w, h), rama, dict(edge=2))]
    parts += [(KL.R(x, 0, x + 20, h), KL.sh(rama, 0.94), dict(edge=2, shade=0.1)) for x in (0, 335, 690, 1045, 1400, w - 20)]
    return KL.sklej(w, h, parts, seed)


def widok_i_okno(st, t, niebo, dal, srodek, blisko, rama, podl, snieg=False, chmury=None, seed=2613):
    W.niebo_barwy(st, niebo[0], niebo[1], chmury, t=t, seed=seed)
    W.pas(st, 372, W.P.gory_dal, KL.mix(dal, niebo[1], 0.4), amp=60, faza=0.5, okresy=1.6, trawa=False, seed=seed + 1)
    W.pas(st, 420, W.P.gory, dal, amp=46, faza=2.4, okresy=1.1, trawa=False, seed=seed + 2)
    W.pas(st, 470, W.P_WIDOK, srodek, amp=30, faza=1.0, okresy=1.0, trawa=not snieg, snieg=snieg, seed=seed + 3)
    st.put(KL.spr("wielkie okno", szyby(rama)), 640, -20, W.P_SC, w=1700, anchor=(0.5, 0.0), shadow=(2, 4, 6, 0.35))
    W.podloga(st, KL.podloga(2400, 200, "deski", podl, seed=seed + 5))


@KL.klocek
def lawka(w=420, kolor=(150, 122, 88), seed=2621):
    h = 120
    return KL.sklej(w, h, [(KL.R(40, 30, 62, h), KL.sh(kolor, 0.75), dict(edge=1)), (KL.R(w - 62, 30, w - 40, h), KL.sh(kolor, 0.75), dict(edge=1)), (KL.R(4, 8, w - 4, 38), kolor, dict(edge=2, shade=0.1)), (KL.R(4, 8, w - 4, 15), KL.sh(kolor, 1.15), dict(cien=0.0))], seed)


@KL.klocek
def slad_na_szyi(seed=2623):
    return KL.sklej(60, 30, [(KL.L([(5, 6), (18, 19), (30, 23), (42, 19), (55, 6)], 8), (255, 240, 222), dict(edge=0, cien=0.1))], seed)


def s_list_wolny(st, w, t, T):
    tf, tw = sl("list_wolny", "famous"), sl("list_wolny", "free")
    A.kadr(st, t, T, "PB", na=(640, 418), ruch_="dojazd", seed=40, wejscie=(0, -30, 0.9), wstrzas=[(tf + 0.42, 4)])
    widok_i_okno(st, t, ((190, 208, 206), (247, 241, 223)), (186, 192, 160), (217, 197, 142), None, (150, 160, 136), (190, 168, 128), chmury=(252, 249, 238), seed=2625)
    W.rz(st, t, "opona kwietnik", RZ.opona_lezy(200, 80), 830, 540, w=170, p=W.P_WIDOK + 0.012)
    W.rz(st, t, "kwiaty w oponie", RZ.kwiaty(180, 90), 830, 508, w=140, p=W.P_WIDOK + 0.011, rot=2 * math.sin(t * 1.7), rodzaj="dekoracja")
    # ptak za szybą
    q = (t - tw + 0.15) / 1.3
    if 0 < q < 1.15:
        W.rz(st, t, "ptak", RZ.ptak(90, int(t * 9) % 2), 520 + 640 * q, 330 - 90 * q + 14 * math.sin(q * 9), w=62, p=W.P_WIDOK + 0.02, anchor=(0.5, 0.5), rot=-12)
    W.rz(st, t, "ławka", lawka(), 930, 704, w=380, p=W.P_LALKI - 0.012, rodzaj="mebel")
    # Bras ściąga nitkę przez głowę, nitka spada na podłogę
    x = 610
    k = A.gladko(A.okno(t, -0.35, tf - 0.15))
    sp = W.clamp((t - tf) / 0.42)
    pr = A.gladko(A.okno(t, tw, tw + 0.5))
    H = 392
    opus = A.gladko(A.okno(t, tf + 0.05, tf + 0.5))
    gora = -30 - 114 * k  # wysokość pętli nad barkami
    lg = 46 + 10 * math.sin(math.pi * k)
    odch = 78 * A.gladko(A.okno(t, tf - 0.45, tf))
    def reka(s, z):  # noqa: E306
        b = s["bark_przod"] if z > 0 else s["bark_tyl"]
        c = (x + z * lg + odch, s["bark_przod"][1] + gora + 26 * A.okno(t, tf - 0.4, tf))
        d = (b[0] + z * 14, b[1] + 118)
        return c[0] + (d[0] - c[0]) * opus, c[1] + (d[1] - c[1]) * opus
    szk = K.lalka(st, t, "Bras", "bras", x, h=H, przod=lambda s: reka(s, 1), tyl=lambda s: reka(s, -1), lokiec=("gora", "gora"), kiwa=10 * (1 - opus) - 9 * pr, lean=2.5 * pr, lift=5 * pr, mina=[(0.0, "neutral"), (tf + 0.4, "zdziwienie"), (tw + 0.2, "radosc")], twarz_zakryta=t < tf + 0.5)
    # jasny ślad po nitce
    u = szk["punkt"](168, 214)
    W.rz(st, t, "ślad po nitce", slad_na_szyi(), u[0], u[1] - 9, w=52, p=szk["p"] + 0.0012, anchor=(0.5, 0.0), rodzaj="dekoracja", alpha=0.95)
    a, b = szk["tyl"]["dlon"], szk["przod"]["dlon"]
    p = szk["p"] + 0.003
    if sp <= 0:
        sr = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        lin = [a, (sr[0] - 24, sr[1] + 60), (sr[0], sr[1] + 88), (sr[0] + 24, sr[1] + 60), b]
        W.nitka(st, t, "ciężka nitka", lin, p, width=6, color=(120, 100, 78), alpha=1.0)
        W.nitka(st, t, "ciężka nitka", [a, (sr[0], sr[1] - 16), b], p, width=6, color=(120, 100, 78), alpha=1.0)
        W.opona(st, t, "ciężarek nitki", sr[0], sr[1] + 104, 34, p=p + 0.0004, felga="pusta")
    else:
        cx, cy = x + odch + 30 * sp, 706
        y = 330 + (cy - 330) * sp ** 2
        r = 26 + 40 * sp
        lin = [(cx + r * math.cos(g), y - 10 + r * (1 - 0.72 * sp) * math.sin(g)) for g in [i * math.pi / 10 for i in range(21)]]
        W.nitka(st, t, "ciężka nitka", lin, W.P_LALKI + 0.006, width=6, color=(120, 100, 78), alpha=1.0)
        W.opona(st, t, "ciężarek nitki", cx + r, y - 14, 34, p=W.P_LALKI + 0.0064, felga="pusta")
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.05, extra=(1.02, 1.01, 0.96))


def s_pow_watpliwosci(st, w, t, T):
    tc, td = sl("pow_watpliwosci", "contradictory"), sl("pow_watpliwosci", "doubts")
    A.kadr(st, t, T, "PB", na=(640, 420), do=(640, 400), typ_do="Z", ruch_="przejazd", od=0.0, przez=T, wejscie=(0, -34, 1.0), seed=51, drift=0.4)
    widok_i_okno(st, t, ((143, 154, 163), (199, 205, 209)), (172, 180, 186), (218, 222, 226), None, (84, 82, 86), (126, 122, 120), snieg=True, chmury=(178, 186, 193), seed=2633)
    W.platki(st, t, n=80, p=W.P_WIDOK + 0.02, seed=9, v=(50, 100), wiatr=16.0)
    W.rz(st, t, "opona w śniegu", RZ.opona_lezy(200, 80), 850, 538, w=170, p=W.P_WIDOK + 0.012)
    W.rz(st, t, "śnieg na oponie", RZ.zaspa(500, 90, zanik=False), 866, 568, w=210, p=W.P_WIDOK + 0.013, rodzaj="dekoracja")
    W.rz(st, t, "zeschłe trawy", trawy(), 812, 560, w=96, p=W.P_WIDOK + 0.0135, rot=2 * math.sin(t * 1.5), rodzaj="dekoracja")
    for i, x in enumerate((330, 990)):
        W.rz(st, t, f"krzesło na stoliku {i + 1}", KL.krzeslo(240, (116, 108, 104), "drewno", seed=2635 + i), x, 446, h=186, p=W.P_LALKI - 0.05, anchor=(0.5, 0.5), rot=180, rodzaj="dekoracja")
        stolik(st, t, 40 + i, x, 676, 190, 136, W.P_LALKI - 0.048, obrus=(196, 198, 200), swieca=None)
    # Bras tyłem do sali, w szybie odbicie dwóch gwiazd dokładnie na ramionach
    x = 640
    sp = A.gladko(A.okno(t, td - 0.1, td + 0.95))
    szk = K.lalka(st, t, "Bras", "bras", x, h=396, przod=5, tyl=5, kiwa=2 + 17 * sp, lean=1.5 * sp, mina=[(0.0, "neutral")], oczy="zamkniete" if t > td + 0.6 else None)
    ko = A.gladko(A.okno(t, tc - 0.1, tc + 0.7))
    if ko > 0:
        for s in (-1, 1):
            gx, gy = x + 4 + s * 98, 424 + 3 * math.sin(t * 1.6 + s)
            st.put(KL.spr("gwiazda 260", RZ.gwiazda(260)), gx, gy, W.P_SC + 0.004, w=104, anchor=(0.5, 0.53), alpha=0.62 * ko, rot=6 * s, shadow=None, tint=(0.94, 0.95, 0.92))
            W.poswiata(st, gx, gy, 190, W.P_SC + 0.005, 0.22 * ko, (0.9, 0.92, 1.0))
        for i in range(4):  # smugi szyby: to tylko odbicie
            st.line([(560 + 70 * i, 300), (520 + 70 * i, 470)], W.P_SC + 0.006, width=3, color=(236, 242, 246), alpha=0.16 * ko)
    W.rampa(st)
    W.swiatlo(st, w, t, dim=0.98, extra=(0.96, 0.99, 1.04))


@KL.klocek
def trawy(kolor=(150, 138, 112), seed=2637):
    w, h = 200, 100
    r = KL.random.Random(seed)
    parts = []
    for i in range(26):
        x = 8 + i * 7.2
        d = r.uniform(-16, 16)
        parts.append((KL.P([(x - 3, h), (x + d * 0.6, h * 0.5), (x + d, r.uniform(6, 34)), (x + d * 0.6 + 4, h * 0.5), (x + 4, h)]), KL.sh(kolor, r.uniform(0.8, 1.2)), dict(cien=0.2)))
    return KL.sklej(w, h, parts, seed)
