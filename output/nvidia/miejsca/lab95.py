"""Miejsce: pierwsze laboratorium NVIDII w Sunnyvale, 1995, dzień (PLAN_MIEJSC: lab95).

Paleta: beżowe panele, pomarańczowy pas lat 90., zieleń płytek drukowanych. Z lewej stół roboczy z PC, monitorem CRT
i kartą NV1 postawioną na pokaz (śledź z gniazdami padów z prawej); z prawej na ścianie tablica korkowa z modelem
kuli z zakrzywionych kwadratów. Priem pracuje za stołem, Malachowsky stoi przy tablicy. Ujęcia: nv1_porty,
nv1_kwadraty, nv1_mlot (Akt I).
"""
import math

import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "lab95"
OKNO = (60, 140, 250, 360)
BEZ, POMARANCZ, PCB = (220, 206, 176), (214, 120, 52), (40, 112, 64)
STOL_X, STOL_H = 520, 176
FU_KARTA, H_KARTA = 0.5, 92
FU_PADY = (0.78, 0.92)
X_PRIEM_STOL, X_PRIEM_TABL, X_MAL = 735, 810, 1070
TABLICA = (770, 236, 1120, 496)
KULA, R_KULI = (945, 362), 78
BRAK = 10  # kwadrat, który Malachowsky dopina na „curved squares” (dół, prawa strona kuli)
TROJKAT_XY = (858, 440)  # papierowy trójkąt przypięty w lewym dolnym rogu tablicy


def _sciana():
    return KL.sciana(W.SC_W, W.SC_H, BEZ, wzor="panele", wzor_kolor=KL.sh(BEZ, 0.93), gzyms=(-6, (190, 176, 150)),
                     boazeria=(440, POMARANCZ, "gladka"), cokol=(566, (120, 104, 86)), otwory=[("okno", OKNO)],
                     opaska=(200, 190, 170), x0=W.SC_X0, y0=W.SC_Y0, seed=95)


# ---------- kula z zakrzywionych kwadratów (NV1 rysował krzywymi czworokątami) ----------
SZER = (-72, -48, -24, 0, 24, 48, 72)
DLUG = (-90, -60, -30, 0, 30, 60, 90)


def _kwadraty():
    """Czworokąty kuli: [(wiersz, kolumna, wielokąt w układzie środka kuli, środek, jasność)]."""
    out = []
    r = 100.0
    for i in range(len(SZER) - 1):
        for j in range(len(DLUG) - 1):
            pts = []
            la0, la1, lo0, lo1 = SZER[i], SZER[i + 1], DLUG[j], DLUG[j + 1]
            krawedz = [(la0, lo0 + (lo1 - lo0) * s / 4) for s in range(5)] + [(la0 + (la1 - la0) * s / 4, lo1) for s in range(1, 5)] + \
                      [(la1, lo1 - (lo1 - lo0) * s / 4) for s in range(1, 5)] + [(la1 - (la1 - la0) * s / 4, lo0) for s in range(1, 4)]
            for la, lo in krawedz:
                a, b = math.radians(la), math.radians(lo)
                pts.append((r * math.cos(a) * math.sin(b), -r * math.sin(a)))
            cx = sum(p[0] for p in pts) / len(pts)
            cy = sum(p[1] for p in pts) / len(pts)
            pts = [(cx + (x - cx) * 0.9, cy + (y - cy) * 0.9) for x, y in pts]  # szpara między kawałkami papieru
            lam, lom = math.radians((la0 + la1) / 2), math.radians((lo0 + lo1) / 2)
            n = (math.cos(lam) * math.sin(lom), math.sin(lam), math.cos(lam) * math.cos(lom))
            jasn = max(0.0, -0.45 * n[0] + 0.5 * n[1] + 0.74 * n[2])
            out.append((i, j, pts, (cx, cy), jasn))
    return out


KW = _kwadraty()


def srodek_kwadratu(idx):
    """Punkt kwadratu idx na tablicy (w kadrze)."""
    cx, cy = KW[idx][3]
    return KULA[0] + cx * R_KULI / 100, KULA[1] + cy * R_KULI / 100


@KL.klocek
def kula(brak=(), gladka=False, seed=601):
    """Kula z zakrzywionych zielonych kwadratów (arkusz 220 × 220, środek w środku); brak — numery zdjętych kwadratów;
    gladka — kwadraty zlały się w zaokrągloną kulę (miękki blask)."""
    s = 220
    parts = []
    for n, (i, j, pts, c, jasn) in enumerate(KW):
        if n in brak:
            continue
        baza = (118, 190, 84) if (i + j) % 2 else (86, 160, 70)
        kol = KL.mix(KL.sh(baza, 0.62), baza, min(1.0, 0.35 + 0.8 * jasn))
        parts.append((KL.P([(s / 2 + x, s / 2 + y) for x, y in pts]), kol, dict(kind="gladki", edge=1, contrast=0.4)))
    for y0, znak in ((-72, -1), (72, 1)):  # czapy biegunów
        rr = 100 * math.cos(math.radians(72))
        yy = -100 * math.sin(math.radians(y0))
        parts.append((KL.E(s / 2, s / 2 + yy, rr, rr * 0.35), (70, 140, 62), dict(kind="gladki", edge=1)))
    im = KL.sklej(s, s, parts, seed)
    if gladka:
        def rys(d):
            for k in range(10):
                a = int(70 - 6 * k)
                d.ellipse([s * 0.3 - 4 * k + 10, s * 0.24 - 3 * k + 8, s * 0.48 + 2 * k, s * 0.4 + 2 * k], fill=(240, 255, 220, max(0, a)))
        im = KL.warstwa(im, rys)
    return im


@KL.klocek
def kwadrat(n=BRAK, seed=603):
    """Jeden zakrzywiony kwadrat kuli (do dłoni i do rozsypania); arkusz 80 × 80, kawałek w środku."""
    i, j, pts, (cx, cy), jasn = KW[n]
    baza = (118, 190, 84) if (i + j) % 2 else (86, 160, 70)
    kol = KL.mix(KL.sh(baza, 0.62), baza, min(1.0, 0.35 + 0.8 * jasn))
    return KL.sklej(80, 80, [(KL.P([(40 + (x - cx) * 1.0, 40 + (y - cy) * 1.0) for x, y in pts]), kol, dict(kind="gladki", edge=1))], seed)


@KL.klocek
def trojkat_papier(seed=605):
    im = KL.sklej(70, 64, [(KL.P([(35, 2), (68, 62), (2, 62)]), (222, 96, 60), dict(kind="gladki", edge=2))], seed)
    return KL.warstwa(im, lambda d: d.ellipse([31, 18, 39, 26], fill=(200, 40, 36, 255)))


@KL.klocek
def trojkat_stal(seed=607):
    """Stalowy trójkąt DIRECTX: blacha z nitami (arkusz 320 × 280, dno na dole)."""
    w, h = 320, 280
    parts = [(KL.P([(w / 2, 4), (w - 4, h - 4), (4, h - 4)]), (150, 156, 166), dict(kind="gladki", edge=3, shade=0.3)),
             (KL.P([(w / 2, 40), (w - 50, h - 26), (50, h - 26)]), (176, 182, 192), dict(kind="gladki", edge=1))]
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        for x, y in ((w / 2, 26), (30, h - 16), (w - 30, h - 16), (w / 2, h - 16), (w * 0.33, h * 0.5), (w * 0.67, h * 0.5)):
            d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=(96, 100, 110, 255))
        KL.napis(d, (w / 2, h * 0.74), "DIRECTX", 36, (40, 44, 54), waga=900)
    return KL.warstwa(im, rys)


# ---------- karta NV1 i pady ----------

@KL.klocek
def karta_nv1(seed=611):
    """Karta NV1 od strony elementów (arkusz 300 × 110): płytka, chip NV1, złote złącze, śledź z gniazdami padów z prawej."""
    w, h = 300, 110
    parts = [(KL.R(0, 0, w - 22, h - 18), PCB, dict(kind="gladki", edge=2, contrast=0.4)),
             (KL.R(30, h - 18, 200, h), (214, 176, 72), dict(kind="gladki", rough=0.5)),
             (KL.R(96, 22, 160, 76), (34, 34, 38), dict(edge=1)),
             (KL.R(w - 22, 0, w, h - 6), (184, 186, 192), dict(kind="gladki", edge=1))]
    for x in (24, 46, 182, 204, 226):
        parts.append((KL.R(x, 30, x + 14, 46), (30, 30, 34)))
    for y in (h * 0.2, h * 0.42):  # gniazda padów
        parts.append((KL.P([(w - 20, y), (w - 2, y), (w - 4, y + 16), (w - 18, y + 16)]), (50, 50, 56), dict(edge=1)))
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        KL.napis(d, (128, 49), "NV1", 20, (210, 214, 220), waga=900)
        for x in range(30, 200, 7):
            d.line([(x, h - 17), (x, h - 2)], fill=(160, 120, 40, 200), width=2)
        for k in range(6):
            d.line([(60 + 22 * k, 80), (90 + 18 * k, 88)], fill=(150, 200, 150, 120), width=1)
    return KL.warstwa(im, rys)


GNIAZDA = ((300 - 11, 110 * 0.2 + 8), (300 - 11, 110 * 0.42 + 8))  # środki gniazd na arkuszu karty
DIODY = ((300 - 11, 110 * 0.7), (300 - 11, 110 * 0.82))


@KL.klocek
def pad(kolor=(78, 78, 88), seed=613):
    """Pad do konsoli (arkusz 120 × 70): obły korpus, krzyżak, sześć przycisków; kabel z góry pośrodku."""
    w, h = 120, 70
    parts = [(KL.M(KL.E(28, 40, 28, 28), KL.E(92, 40, 28, 28), KL.R(28, 14, 92, 66)), kolor, dict(edge=2, shade=0.2)),
             (KL.R(18, 34, 40, 44), (40, 40, 46)), (KL.R(24, 28, 34, 50), (40, 40, 46))]
    for k, (x, y) in enumerate(((80, 32), (92, 30), (104, 32), (82, 46), (94, 44), (106, 46))):
        parts.append((KL.E(x, y, 5, 5), ((200, 60, 60), (60, 160, 80), (60, 90, 190), (220, 190, 60), (180, 180, 190), (120, 80, 160))[k], dict(edge=1)))
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def wtyk(seed=615):
    return KL.sklej(18, 12, [(KL.R(0, 0, 18, 12), (70, 70, 78), dict(edge=1)), (KL.R(0, 3, 4, 9), (200, 200, 206))], seed)


def scena(st, w, t, kula_img=None):
    """Laboratorium: okno na palmy, panele, tablica korkowa (z kulą, gdy kula_img), stół z PC, monitorem i kartą NV1."""
    W.okno(st, OKNO, KL.okno(190, 220, (200, 194, 180), szpr=(1, 2), zaluzja=(226, 220, 200)), KL.widok(360, 380, "palmy", "dzien", seed=41))
    W.sciana(st, _sciana())
    W.podloga(st, KL.podloga(2400, 170, "kafle", (176, 182, 168), (150, 158, 146), seed=43))
    W.lampa(st, t, 520, KL.lampa("jarzeniowka", (210, 210, 206)), h=56, y=-10, seed=795, swiatlo_=(0.94, 1.0, 0.96), alpha=0.2, w_swiatla=640)
    W.lampa(st, t, 960, KL.lampa("jarzeniowka", (210, 210, 206)), h=56, y=-10, seed=797, swiatlo_=(0.94, 1.0, 0.96), alpha=0.2, w_swiatla=640)
    x0, y0, x1, y1 = TABLICA
    W.deko(st, "tablica korkowa", KL.tablica(x1 - x0, y1 - y0, "korek", rama_kol=(150, 110, 70), seed=45), (x0 + x1) / 2, y0, w=x1 - x0)
    W.deko(st, "kartka na tablicy", KL.plakat(70, 90, (246, 242, 230), "QUADS", kolor_txt=(40, 110, 60), motyw="brak", seed=47), 1070, 250, h=70,
           p=W.P_DEKO + 0.002, rot=4)
    W.deko(st, "plakat", KL.plakat(150, 190, (40, 60, 110), "3D\nNOW!", motyw="gwiazda", akcent=POMARANCZ, seed=49), 400, 150, h=160)
    if kula_img is not None:
        st.put(KL.spr("kula", kula_img), KULA[0], KULA[1], W.P_DEKO + 0.004, h=R_KULI * 2.2, anchor=(0.5, 0.5), shadow=(3, 5, 6, 0.4))
    W.mebel(st, t, "stół roboczy", "lab_stol", KL.stol(540, 180, blat=(196, 186, 164), nogi=(120, 124, 130), styl="metal", seed=51), STOL_X,
            STOL_H, rzad="przod")
    W.na_meblu(st, t, "monitor", KL.monitor(200, 180, seed=53), "stół roboczy", 0.08, 96)
    W.na_meblu(st, t, "pc", KL.komputer(110, 230, seed=55), "stół roboczy", 0.2, 104)
    geo = W.na_meblu(st, t, "karta NV1", karta_nv1(), "stół roboczy", FU_KARTA, H_KARTA)
    for k, fu in enumerate(FU_PADY):
        W.na_meblu(st, t, f"pad {k + 1}", pad(seed=613 + k), "stół roboczy", fu, 34)
    W.rampa(st)
    return geo


def ekran_monitora(st, t, img):
    u = K.uk(st, t)
    x, y = u.powierzchnia("stół roboczy", "blat", 0.08)
    h = 96
    w_ = h * 200 / 180
    st.put(KL.spr("ekran lab", img), x, y - h * 0.62, W.P_PRZOD + 0.006, w=w_ * 0.74, anchor=(0.5, 0.5), shadow=None)


def kabel(st, a, b, p, zwis=18):
    pts = []
    for i in range(13):
        k = i / 12
        pts.append((a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k + zwis * math.sin(math.pi * k)))
    st.line(pts, p, width=2.4, color=(40, 40, 46), alpha=1.0)


def malachowsky(st, t, x=X_MAL, **kw):
    a = dict(flip=-1, przod=8, tyl=8)
    a.update(kw)
    return K.lalka(st, t, "malachowsky", "malachowsky", x, **a)


def s_nv1_porty(st, w, t, T):
    """D, przejazd wzdłuż karty NV1 od pierwszej klatki: zawieszka SUNNYVALE, 1995; na „bolted” Priem wpina dwa pady w gniazda śledzia,
    na „ports” diody karty mrugają; Priem kiwa głową i unosi pięść nad padami („jest!”). Stoi za stołem do końca ujęcia:
    wychodząc zza jego końca do tablicy był przecięty krawędzią stołu, a dłoń wystawała zza rogu blatu (reżyser 18.12.2026:
    „postacie za jakimiś rzeczami a nie przed”)."""
    t_bolt, t_ports = sl("nv1_porty", "bolted"), sl("nv1_porty", "ports")
    A.kadr(st, t, T, "D", na=(450, 488), do=(610, 474), ruch_="panorama", od=0.0, przez=3.4, seed=51, wejscie=(-45, 0, 0.9))
    geo = scena(st, w, t, kula(brak=(BRAK,)))
    ekran_monitora(st, t, W.ekran_crt(("NV1", "QUADS", "> RUN"), kursor=int(t * 3) % 2 == 0))
    u = K.uk(st, t)
    p_st = u.obiekty["stół roboczy"]["p"] + 0.004
    porty = [geo(*g) for g in GNIAZDA]
    pady = [u.powierzchnia("stół roboczy", "blat", fu) for fu in FU_PADY]
    lezy = [(pady[0][0] - 30, pady[0][1] - 6), (pady[1][0] - 26, pady[1][1] - 6)]
    # (chwila sięgnięcia, chwila wpięcia) dla wtyku 1 i 2
    plan = ((t_bolt - 0.55, t_bolt), (t_bolt + 0.25, t_bolt + 0.7))
    t_wraca = t_bolt + 0.75

    def gdzie_wtyk(k):
        t0, t1 = plan[k]
        if t < t0 + 0.25:
            return lezy[k], False
        if t < t1:
            q = A.gladko(A.okno(t, t0 + 0.25, t1))
            return (lezy[k][0] + (porty[k][0] + 6 - lezy[k][0]) * q, lezy[k][1] + (porty[k][1] - lezy[k][1]) * q - 14 * math.sin(math.pi * q)), True
        return (porty[k][0] + 6, porty[k][1]), False

    wt = [gdzie_wtyk(k) for k in range(2)]
    if t < plan[0][0]:
        przod = 14
    elif t < plan[0][0] + 0.25:
        przod = A.siega(lezy[0], t, plan[0][0], plan[0][0] + 0.25, kat0=14)
    elif t < t_wraca - 0.05 and (wt[0][1] or wt[1][1]):
        cel = wt[0][0] if wt[0][1] else wt[1][0]
        przod = lambda szk, c=cel: c
    elif t < plan[1][0] + 0.25:  # od gniazda 1 do leżącego wtyku 2
        q = A.gladko(A.okno(t, plan[0][1], plan[1][0] + 0.25))
        a, b = (porty[0][0] + 6, porty[0][1]), lezy[1]
        przod = lambda szk, q=q: (a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q)
    else:  # od gniazda 2 pięść w górę („jest!”) nad padami, z wyrzutem na „ports”: dłoń i ramię widać nad stołem
        # (dłoń odłożona na blat chowała się za padem, a samo ramię za stołem — „ręka znikąd”, reżyser 18.12.2026)
        q = A.gladko(A.okno(t, t_wraca, t_wraca + 0.35))
        wyrzut = 12 * A.puls(t, t_ports + 0.15, 0.12, 0.1, 0.25)
        a, b = (porty[1][0] + 6, porty[1][1]), (X_PRIEM_STOL - 43, 448 - wyrzut)  # bark ≈ (720, 479), pady do y ≈ 500
        przod = lambda szk, q=q, b=b: (a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q)
    ch = dict(x=X_PRIEM_STOL, hop=0.0, lean=-4 * A.puls(t, t_bolt - 0.6, 0.3, 1.2, 0.4))
    fl = -1
    szk = K.lalka(st, t, "priem", "priem", flip=fl, przod=przod, tyl=10, kiwa=6 * A.puls(t, t_ports + 0.3, 0.12, 0.1, 0.2),
                  mina=[(0.0, "neutral"), (t_ports + 0.2, "radosc")], **ch)
    for k in range(2):  # Malachowsky stoi przy tablicy poza kadrem: pojawia się na cięciu (WEJSCIA_NA_CIECIU)
        (wx, wy), w_rece = wt[k]
        kabel(st, (pady[k][0] - 6, pady[k][1] - 30), (wx + 9, wy), p_st, zwis=10 + 6 * k)
        if w_rece and szk is not None:
            W.w_dloni(st, t, f"wtyk {k + 1}", wtyk(), szk, (0.7, 0.5), 10, napis=False)
        else:
            W.rzecz(st, t, f"wtyk {k + 1}", wtyk(), wx, wy, 10, p_st + 0.001, anchor=(0.2, 0.5))
    if t >= t_ports:
        for k, d in enumerate(DIODY):
            x, y = geo(*d)
            on = int((t - t_ports) * 6 + k) % 2 == 0
            kol = (0.3, 1.0, 0.4) if k == 0 else (1.0, 0.35, 0.3)
            st.put(W.J.glow(), x, y, p_st + 0.003, w=40 if on else 16, anchor=(0.5, 0.5), mode="add", alpha=0.9 if on else 0.3,
                   shadow=None, tint=kol)
    W.zawieszka_czas(st, t, "SUNNYVALE, 1995", t0=0.05, trwanie=2.8, x=380, y=330)
    W.swiatlo(st, w, t, extra=(1.02, 1.02, 0.98))


def s_nv1_kwadraty(st, w, t, T):
    """PŚ, panorama od stołu do tablicy: na „triangles” Priem zdejmuje papierowy trójkąt i odrzuca go za siebie;
    na „curved squares” Malachowsky dopina ostatni kwadrat, kula wygładza się; obaj kiwają głowami."""
    t_tri, t_cur = sl("nv1_kwadraty", "triangles"), sl("nv1_kwadraty", "curved")
    A.kadr(st, t, T, "PS", na=(700, 440), do=(930, 420), ruch_="panorama", od=0.0, przez=1.6, seed=52)
    t_pin = t_cur + 0.15
    gladka = t >= t_pin + 0.25
    scena(st, w, t, kula(brak=() if t >= t_pin else (BRAK,), gladka=gladka))
    if t >= t_pin:
        st.put(W.J.glow(), KULA[0], KULA[1], W.P_DEKO + 0.006, w=300, anchor=(0.5, 0.5), mode="add",
               alpha=0.45 * A.puls(t, t_pin, 0.15, 0.4, 0.8) + 0.12 * (t >= t_pin + 0.4), shadow=None, tint=(0.6, 1.0, 0.5))
    # trójkąt: przypięty → w dłoni → leci za plecy Priema (za stół)
    t_zdj, t_rzut = t_tri - 0.05, t_tri + 0.45
    przod_p = A.siega((TROJKAT_XY[0], TROJKAT_XY[1] - 8), t, t_zdj - 0.35, t_zdj, kat0=10) if t < t_zdj else (
        lambda szk: (TROJKAT_XY[0] - 30 * A.gladko(A.okno(t, t_zdj, t_rzut)), TROJKAT_XY[1] - 8 - 60 * A.gladko(A.okno(t, t_zdj, t_rzut))))
    if t >= t_rzut:
        przod_p = A.siega((TROJKAT_XY[0] - 30, TROJKAT_XY[1] - 68), t, t_rzut - 1, t_rzut - 0.99, t_rzut + 0.05, t_rzut + 0.4, kat0=10)
    priem = K.lalka(st, t, "priem", "priem", X_PRIEM_TABL, flip=1, przod=przod_p, tyl=10, lean=-3 * A.puls(t, t_rzut - 0.1, 0.1, 0.1, 0.3),
                    kiwa=7 * A.puls(t, t_pin + 0.3, 0.12, 0.1, 0.2) + 7 * A.puls(t, t_pin + 0.75, 0.12, 0.1, 0.2),
                    mina=[(0.0, "neutral"), (t_pin + 0.2, "radosc")])
    if t < t_zdj:
        W.rzecz(st, t, "trójkąt", trojkat_papier(), *TROJKAT_XY, 34, W.P_DEKO + 0.005, anchor=(0.5, 1.0))
    elif t < t_rzut and priem is not None:
        W.w_dloni(st, t, "trójkąt", trojkat_papier(), priem, (0.5, 0.3), 34, napis=False)
    else:
        k = A.okno(t, t_rzut, t_rzut + 0.8)
        if k < 1:
            x0, y0 = TROJKAT_XY[0] - 30, TROJKAT_XY[1] - 70
            W.rzecz(st, t, "trójkąt leci", trojkat_papier(), x0 + (690 - x0) * k, y0 - 90 * math.sin(math.pi * k) + 200 * k * k, 34,
                    W.P_LALKI - 0.002, anchor=(0.5, 0.5), rot=-540 * k)
    cel_m = srodek_kwadratu(BRAK)
    mal = malachowsky(st, t, przod=A.siega(cel_m, t, t_pin - 0.45, t_pin, t_pin + 0.2, t_pin + 0.55, kat0=12),
                      kiwa=7 * A.puls(t, t_pin + 0.35, 0.12, 0.1, 0.2) + 7 * A.puls(t, t_pin + 0.8, 0.12, 0.1, 0.2),
                      mina=[(0.0, "neutral"), (t_pin + 0.15, "radosc")])
    if t < t_pin and mal is not None:
        W.w_dloni(st, t, "kwadrat", kwadrat(), mal, (0.5, 0.5), 28, napis=False)
    W.swiatlo(st, w, t, extra=(1.02, 1.02, 0.98))


ROZSYPANE = [(n, 812 + (n * 37) % 300, 636 + (n * 13) % 34, ((n * 53) % 90) - 45) for n in range(0, len(KW), 3)]


def s_nv1_mlot(st, w, t, T):
    """PP: od pierwszej klatki kamera schodzi z góry za cieniem, który pada na kulę; na „DirectX” spada stalowy trójkąt DIRECTX i zgniata kulę (kamera się trzęsie);
    na „crushing” kwadraty sypią się na podłogę, inżynierowie odskakują."""
    t_dx, t_cr = sl("nv1_mlot", "directx"), sl("nv1_mlot", "crushing")
    A.kadr(st, t, T, "PP", na=(840, 420), do=(850, 430), ruch_="panorama", seed=53, wstrzas=[(t_dx, 12), (t_cr, 6)],
           wejscie=(0, -55, 0.9))
    zgniot = 1.0 - 0.6 * A.gladko(A.okno(t, t_dx, t_dx + 0.12))
    scena(st, w, t, None)
    yb = KULA[1] + R_KULI * 1.1  # dół kuli
    hk = R_KULI * 2.2
    if t < t_cr:
        st.put(KL.spr("kula", kula(gladka=True)), KULA[0], yb, W.P_DEKO + 0.004, h=hk, anchor=(0.5, 1.0), sy=zgniot, shadow=(3, 5, 6, 0.4))
    # trójkąt: spada z góry do szczytu kuli, wgniata ją, a po rozsypaniu zjeżdża na dół tablicy
    t_sp = t_dx - 0.28
    if t < t_sp:
        y_tr = -260.0
    elif t < t_dx:
        y_tr = -260 + (yb - hk - (-260)) * (A.okno(t, t_sp, t_dx) ** 2)
    elif t < t_cr:
        y_tr = yb - hk * zgniot
    else:
        y_tr = yb - hk * zgniot + (TABLICA[3] + 4 - (yb - hk * zgniot)) * A.gladko(A.okno(t, t_cr, t_cr + 0.25))
    # cień trójkąta na ścianie rośnie, zanim spadnie
    if t < t_dx:
        k = A.okno(t, 0.0, t_dx)
        st.put(KL.spr("cień trójkąta", trojkat_stal()), KULA[0] + 24, yb - 20 - 120 * (1 - k), W.P_DEKO + 0.006, h=200 + 120 * (1 - k),
               anchor=(0.5, 1.0), alpha=0.18 + 0.32 * k, tint=(0.0, 0.0, 0.0), shadow=None, blur=6 * (1 - k))
    W.rzecz(st, t, "trójkąt DIRECTX", trojkat_stal(), KULA[0], y_tr, 230, W.P_DEKO + 0.008, anchor=(0.5, 1.0),
            rot=2 * math.sin((t - t_dx) * 30) * A.puls(t, t_dx, 0.02, 0.05, 0.3))
    if t >= t_cr:  # kwadraty sypią się na podłogę
        for k, (n, x1, y1, r) in enumerate(ROZSYPANE):
            x0, y0 = srodek_kwadratu(n)
            y0 = yb - (yb - y0) * zgniot
            q = A.okno(t, t_cr + 0.02 * k, t_cr + 0.55 + 0.03 * k)
            x = x0 + (x1 - x0) * q
            y = y0 + (y1 - y0) * q * q
            W.rzecz(st, t, f"kwadrat {n}", kwadrat(n), x, y, 30, W.P_LALKI + 0.003, anchor=(0.5, 0.5), rot=r * q + 200 * q * (1 - q),
                    sy=1 - 0.55 * q)
    t_sk = t_cr + 0.02
    ch_p = A.chod(t, (t_sk, X_PRIEM_TABL), (t_sk + 0.3, X_PRIEM_TABL - 80), krok=12, pochyl=5)
    ch_m = A.chod(t, (t_sk, X_MAL), (t_sk + 0.3, X_MAL + 70), krok=12, pochyl=5)
    mina = [(0.0, "neutral"), (t_dx + 0.05, "zdziwienie")]
    K.lalka(st, t, "priem", "priem", flip=1, przod=10 + 50 * A.puls(t, t_dx, 0.1, 0.3, 0.3), tyl=10 + 40 * A.puls(t, t_cr, 0.1, 0.4, 0.3), mina=mina,
            kiwa=-6 * A.puls(t, t_dx, 0.05, 0.2, 0.3), **ch_p)
    malachowsky(st, t, przod=10 + 50 * A.puls(t, t_dx + 0.04, 0.1, 0.3, 0.3), tyl=10 + 40 * A.puls(t, t_cr, 0.1, 0.4, 0.3), mina=mina,
                kiwa=-6 * A.puls(t, t_dx, 0.05, 0.2, 0.3), **ch_m)
    W.swiatlo(st, w, t, extra=(1.02, 1.02, 0.98))
