"""Biurko z maszyną (`biurko75`): detal maszyny do pisania na mahoniowym biurku.

Warianty: A — prolog, noc, tylko zielona lampa, bez człowieka (`d_maszyna`); B — finał, ten sam kadr o przedświcie,
Lucas siedzi przy maszynie z prawej, w świetle lampy (`d_koniec`). Maszyna działa jak prawdziwa: czcionka wylatuje z kosza, taśma unosi
się przed kartkę, po uderzeniu wózek z kartką przeskakuje o jedną literę w lewo, a miejsce uderzenia się nie rusza.
"""
from wspolne import *  # noqa: F401,F403
from wspolne import A, CX, KL, P, Image, math, np

MAHON, PAPIER, ZIELEN, MOSIADZ = (58, 31, 26), (239, 228, 200), (47, 125, 85), (199, 154, 75)
EMALIA, STAL = (38, 44, 46), (150, 148, 142)
P_SCIANA, P_LAMPA, P_BLAT, P_M = 0.58, 0.755, 0.79, P.lalki  # ściana, lampa, blat, maszyna i filiżanka
BLAT_Y, BLAT_X1 = 452, 1118  # wierzch blatu i jego prawy brzeg (za nim ciemność)
MASZ_Y = 642  # maszyna stoi przed blatem na niższej, wysuwanej półce: w detalu klawiatura jest pod dolną krawędzią kadru
UX, UY = 690, 284  # miejsce, w które bije czcionka (środek litery na kartce)
KROK, WIERSZ, SZ = 50, 74, 80  # krok litery, odstęp wierszy, wielkość czcionki
KART_W, KART_H = 470, 620


# ---------- wycinki ----------

@KL.klocek
def _sciana(w=2300, h=1300, seed=101):
    """Boazeria w cieniu: ciemny mahoń w kasetonach, nad nią tapeta w cienkie pasy i listwa."""
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (52, 40, 44), dict(kind="gladki", contrast=1.2, rough=0, cien=0)),
                         (KL.R(0, h * 0.5, w, h), MAHON, dict(kind="gladki", contrast=1.1, rough=0)),
                         (KL.R(-6, h * 0.49, w + 6, h * 0.515), KL.sh(MAHON, 1.5), dict(edge=1)),
                         *[(KL.R(x + 16, h * 0.55, x + 214, h * 0.86), KL.sh(MAHON, 1.16), dict(edge=1, shade=0.2)) for x in range(-60, w, 240)]], seed)

    def rys(d):
        for x in range(0, w, 46):
            d.line([(x, 0), (x, h * 0.49)], fill=(76, 58, 58, 90), width=5)
        for x in range(-60, w, 240):
            d.rectangle([x + 34, h * 0.57, x + 196, h * 0.84], outline=KL.sh(MAHON, 0.6) + (180,), width=3)
    return KL.warstwa(im, rys)


@KL.klocek
def _okno_noc(w=330, h=420, seed=103):
    """Okno w nocy: granat, księżyc za chmurą, dachy z trzema zapalonymi oknami, firanka."""
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (74, 48, 38), dict(edge=2)), (KL.R(20, 20, w - 20, h - 20), (28, 38, 66), dict(kind="gladki", shade=-0.3)),
                         (KL.E(w * 0.66, 96, 30, 30), (226, 218, 188), dict(kind="gladki", contrast=0.4)),
                         (KL.M(KL.E(w * 0.56, 118, 52, 17), KL.E(w * 0.72, 126, 46, 14)), (54, 64, 96), dict(edge=1)),
                         (KL.P([(20, h * 0.78), (70, h * 0.66), (124, h * 0.78), (168, h * 0.7), (236, h * 0.7), (w - 20, h * 0.8), (w - 20, h - 20), (20, h - 20)]),
                          (18, 24, 42), dict(edge=1)),
                         *[(KL.R(x, y, x + 13, y + 17), (246, 202, 116), dict(kind="gladki")) for x, y in ((74, h * 0.76), (190, h * 0.76), (216, h * 0.84))],
                         (KL.R(w / 2 - 6, 14, w / 2 + 6, h - 14), (74, 48, 38), dict(edge=1)), (KL.R(14, h * 0.47, w - 14, h * 0.5), (74, 48, 38), dict(edge=1)),
                         (KL.R(-2, h - 24, w + 2, h), (92, 60, 46), dict(edge=2))], seed)
    return im


@KL.klocek
def _blat(w=1700, h=320, seed=107):
    """Mahoniowe biurko od przodu: gruby blat z zaokrąglonym prawym końcem, mosiężna listwa, pod nim skrzynia z szufladami."""
    m = KL.sh(MAHON, 2.0)
    parts = [(KL.R(0, 46, w - 96, h), KL.sh(MAHON, 1.0), dict(kind="gladki", contrast=1.1, edge=1, shade=0.2)),
             *[(KL.R(x, 74, x + 300, 190), KL.sh(MAHON, 1.25), dict(edge=1, shade=0.15)) for x in range(w - 430, 0, -330)],
             *[(KL.R(x + 126, 122, x + 176, 134), MOSIADZ, dict(kind="gladki", edge=1)) for x in range(w - 430, 0, -330)],
             (KL.M(KL.R(-6, 0, w - 24, 48), KL.E(w - 26, 24, 24, 24)), m, dict(kind="gladki", contrast=1.2, edge=2, shade=0.2)),
             (KL.R(-6, 40, w - 40, 47), MOSIADZ, dict(kind="gladki", contrast=0.7)),
             (KL.M(KL.R(w - 60, 0, w - 24, 48), KL.E(w - 26, 24, 24, 24)), MOSIADZ, dict(kind="gladki", contrast=0.8, edge=2))]
    im = KL.sklej(w, h, parts, seed)
    return KL.warstwa(im, lambda d: [d.line([(0, y), (w - 20, y + 2)], fill=KL.sh(MAHON, 2.1) + (70,), width=2) for y in (7, 15, 24)])


@KL.klocek
def _lampa(w=330, h=330, seed=109):
    """Lampa bankierska: szmaragdowy klosz, mosiężna nóżka i podstawa, łańcuszek. Dno arkusza = podstawa."""
    im = KL.sklej(w, h, [(KL.R(w / 2 - 7, 96, w / 2 + 7, h - 26), MOSIADZ, dict(kind="gladki", edge=1)),
                         (KL.E(w / 2, h - 20, 78, 17), KL.sh(MOSIADZ, 0.8), dict(edge=2)), (KL.E(w / 2, h - 30, 44, 12), MOSIADZ, dict(edge=1)),
                         (KL.R(w / 2 - 20, 14, w / 2 + 20, 34), MOSIADZ, dict(edge=1)),
                         (KL.P([(48, 30), (w - 48, 30), (w - 14, 118), (14, 118)]), ZIELEN, dict(edge=2, contrast=0.8, shade=-0.35)),
                         (KL.R(12, 112, w - 12, 124), (232, 226, 176), dict(kind="gladki", edge=1))], seed)

    def rys(d):
        d.polygon([(66, 38), (120, 38), (100, 108), (36, 108)], fill=(170, 236, 196, 70))
        d.line([(w * 0.62, 122), (w * 0.62, 186)], fill=(226, 190, 110, 230), width=3)
        d.ellipse([w * 0.62 - 6, 184, w * 0.62 + 6, 198], fill=(226, 190, 110, 255))
    return KL.warstwa(im, rys)


@KL.klocek
def _korpus(w=640, h=310, seed=113):
    """Obudowa maszyny od strony piszącego: emaliowane boki, kosz czcionek pośrodku, stopnie klawiatury, złota linia."""
    e = EMALIA
    parts = [(KL.P([(52, 20), (w * 0.27, 14), (w * 0.33, 34), (w * 0.67, 34), (w * 0.73, 14), (w - 52, 20), (w - 18, 120), (w - 4, h - 12), (4, h - 12), (18, 120)]), e,
              dict(kind="gladki", contrast=0.9, edge=2, shade=0.2)),
             (KL.M(KL.E(w / 2, 122, 168, 92), KL.R(w / 2 - 168, 120, w / 2 + 168, 140)), KL.sh(e, 0.45), dict(edge=1, rough=0.8)),
             (KL.P([(44, 130), (w - 44, 130), (w - 20, h - 26), (20, h - 26)]), KL.sh(e, 0.6), dict(edge=1)),
             (KL.R(w / 2 - 74, 146, w / 2 + 74, 172), MOSIADZ, dict(kind="gladki", edge=2)),  # mosiężna tabliczka bez napisu
             (KL.R(14, h - 34, w - 14, h - 14), KL.sh(e, 1.35), dict(edge=1)),
             (KL.R(34, h - 14, 92, h), (24, 24, 26), dict(rough=0.8)), (KL.R(w - 92, h - 14, w - 34, h), (24, 24, 26), dict(rough=0.8))]
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        d.line([(66, 30), (150, 28)], fill=MOSIADZ + (230,), width=3)
        d.line([(w - 150, 28), (w - 66, 30)], fill=MOSIADZ + (230,), width=3)
        d.line([(58, 42), (32, 116)], fill=(190, 206, 206, 100), width=4)
        d.rounded_rectangle([10, 134, w - 10, h - 40], radius=14, outline=MOSIADZ + (110,), width=2)
        cx, cy = w / 2, 130  # wachlarz czcionek leżących w koszu
        for i in range(-15, 16):
            a = math.radians(90 + i * 5.2)
            x0, y0, x1, y1 = cx - math.cos(a) * 34, cy - math.sin(a) * 20, cx - math.cos(a) * 148, cy - math.sin(a) * 82
            d.line([(x0, y0), (x1, y1)], fill=(142, 142, 138, 235), width=4)
            d.line([(x1, y1), (x1 - math.cos(a) * 11, y1 - math.sin(a) * 8)], fill=(206, 202, 190, 255), width=8)
        d.pieslice([cx - 44, cy - 30, cx + 44, cy + 30], 180, 360, fill=KL.sh(STAL, 0.75) + (255,), outline=(60, 60, 60, 255), width=3)
    return KL.warstwa(im, rys)


@KL.klocek
def _klawisz(z="A", r=19, seed=117):
    im = KL.sklej(r * 2 + 6, r * 2 + 8, [(KL.E(r + 3, r + 5, r, r), (196, 188, 168), dict(kind="gladki", edge=1)), (KL.E(r + 3, r + 3, r - 3, r - 3), (30, 32, 34), dict(kind="gladki"))], seed)

    def rys(d):
        KL.napis(d, (r + 3, r + 3), z, r * 0.95, (238, 230, 208))
    return KL.warstwa(im, rys)


@KL.klocek
def _czcionka(w=26, h=190, seed=119):
    """Ramię z czcionką: stalowy pręt i kostka na końcu (góra arkusza). Obrót wokół dołu."""
    return KL.sklej(w, h, [(KL.R(w / 2 - 4, 20, w / 2 + 4, h - 2), STAL, dict(kind="gladki", edge=1)), (KL.R(1, 1, w - 1, 30), (206, 202, 190), dict(kind="gladki", edge=1)),
                           (KL.E(w / 2, h - 9, 9, 8), KL.sh(STAL, 0.7), dict(kind="gladki"))], seed)


@KL.klocek
def _walek(w=690, h=64, seed=121):
    """Wózek: czarny gumowy wałek, stalowe obejmy, mosiężne gałki, z lewej dźwignia powrotu."""
    parts = [(KL.R(8, 20, 40, 44), MOSIADZ, dict(kind="gladki", edge=2)), (KL.R(w - 40, 20, w - 8, 44), MOSIADZ, dict(kind="gladki", edge=2)),
             (KL.R(36, 8, w - 36, 56), (34, 34, 38), dict(kind="gladki", contrast=0.8, edge=1, shade=0.4)),
             (KL.R(40, 2, 62, 62), STAL, dict(kind="gladki", edge=1)), (KL.R(w - 62, 2, w - 40, 62), STAL, dict(kind="gladki", edge=1))]
    im = KL.sklej(w, h, parts, seed)
    return KL.warstwa(im, lambda d: d.line([(66, 18), (w - 66, 18)], fill=(120, 124, 130, 150), width=4))


@KL.klocek
def _dzwignia(seed=123):
    return KL.sklej(150, 90, [(KL.L([(136, 14), (60, 40), (16, 76)], 11), STAL, dict(kind="gladki", edge=2)), (KL.E(18, 74, 13, 12), (220, 214, 200), dict(kind="gladki", edge=1))], seed)


@KL.klocek
def _docisk(w=470, h=26, seed=125):
    """Pręt dociskający kartkę z dwiema gumowymi rolkami."""
    return KL.sklej(w, h, [(KL.R(0, 9, w, 16), (206, 204, 196), dict(kind="gladki", edge=1)), *[(KL.R(x, 1, x + 40, 25), (40, 38, 42), dict(kind="gladki", edge=1)) for x in (54, w - 94)]], seed)


@KL.klocek
def _kartka(seed=127):
    """Czysta kartka maszynopisu: ciepły papier, lekko pożółkłe brzegi."""
    w, h = KART_W, KART_H
    im = KL.sklej(w, h, [(KL.P([(3, 4), (w - 4, 2), (w - 2, h - 3), (2, h - 2)]), PAPIER, dict(kind="gladki", edge=2, contrast=0.8, shade=0.04))], seed)
    a = np.asarray(im, np.float32).copy()  # dół kartki zawija się na wałku: jasny grzbiet i cień pod spodem
    y = np.arange(h, dtype=np.float32) - (h - 78)
    a[..., :3] *= np.clip(np.where(y < 0, 1.0, 1.0 + 0.10 * np.sin(np.clip(y / 40, 0, 1) * math.pi) - 0.55 * np.clip((y - 34) / 44, 0, 1) ** 1.5), 0, 1.2)[:, None, None]
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")
    return KL.warstwa(im, lambda d: d.line([(56, 0), (56, h)], fill=(206, 150, 130, 70), width=2))


@KL.klocek
def _kartka_gora(wys=200):
    """Górna część kartki, dopiero wkręcanej: reszta jest jeszcze pod wałkiem."""
    return _kartka().crop((0, 0, KART_W, max(8, wys)))


@KL.klocek
def _tasma(seed=129):
    """Widełki i odcinek taśmy (góra czarna, dół czerwony): przy uderzeniu podjeżdżają przed literę."""
    return KL.sklej(210, 62, [(KL.R(0, 10, 210, 30), (32, 30, 34), dict(kind="gladki", edge=1)), (KL.R(0, 30, 210, 46), (150, 34, 36), dict(kind="gladki")),
                              (KL.R(70, 2, 80, 60), STAL, dict(kind="gladki", edge=1)), (KL.R(130, 2, 140, 60), STAL, dict(kind="gladki", edge=1))], seed)


@KL.klocek
def _filizanka(w=176, h=124, seed=131):
    """Porcelanowa filiżanka na spodku, kawa, cienki złoty pasek. Dno arkusza = spód spodka."""
    por = (242, 236, 222)
    parts = [(KL.E(142, 58, 25, 23), por, dict(edge=2)), (KL.E(142, 58, 13, 12), (120, 104, 92), dict(kind="gladki", cien=0)),
             (KL.P([(4, h - 24), (w - 4, h - 24), (w - 42, h - 3), (42, h - 3)]), KL.sh(por, 0.9), dict(edge=2, shade=0.2)),
             (KL.E(w / 2, h - 25, 84, 9), por, dict(edge=1)),
             (KL.P([(36, 24), (138, 24), (128, 82), (110, 98), (64, 98), (46, 82)]), por, dict(edge=2, shade=0.16)),
             (KL.E(87, 25, 51, 9), (232, 222, 202), dict(edge=1)), (KL.E(87, 26, 43, 6), (70, 40, 26), dict(kind="gladki"))]
    im = KL.sklej(w, h, parts, seed)
    return KL.warstwa(im, lambda d: d.line([(41, 46), (133, 46)], fill=(200, 156, 78, 230), width=4))


@KL.klocek
def _para(seed=133):
    return KL.sklej(40, 90, [(KL.L([(20, 86), (10, 66), (28, 46), (14, 26), (24, 6)], 7), (232, 228, 220), dict(kind="gladki", contrast=0.4, cien=0))], seed)


# ---------- maszyna ----------
KLAWISZE = ("QWERTYUIOP", "ASDFGHJKL", "ZXCVBNM")


def maszyna(st, t, uderzenia, powrot=None, kart_dy=0.0, walek_rot=0.0):
    """Cała maszyna z kartką. uderzenia — [(chwila, litera, kolumna, wiersz, mocne)]; powrot — (od, do) powrót wózka.
    Zwraca przesunięcie wózka i miejsce napisu na kartce: funkcja (kolumna, wiersz) → (x, y)."""
    u = uk(st, t)
    # wózek: po każdym uderzeniu o krok w lewo; powrót: w prawo, z szarpnięciem, a kartka w górę o wiersz
    col0 = uderzenia[0][2]
    wier = 0.0
    x_w = (3 - col0) * KROK
    for t0, _z, kol, _w, mocne in uderzenia:
        if powrot and t0 > powrot[0] > 0 and t > powrot[0]:
            break
        x_w += -KROK * A.gladko(A.okno(t, t0 + 0.03, t0 + 0.09))
    if powrot and t > powrot[0]:
        k = A.ruch(A.okno(t, *powrot), 0.0, 0.07)
        po = [q for q in uderzenia if q[0] > powrot[0]]
        cel = (3 - (po[0][2] if po else 2)) * KROK  # nic już nie pisze: wózek staje tam, gdzie zaczynał się numer
        x_w += (cel - x_w) * k
        wier = A.gladko(A.okno(t, powrot[0], powrot[0] + 0.12))
        for t0, *_ in po:
            x_w += -KROK * A.gladko(A.okno(t, t0 + 0.03, t0 + 0.1))
    traf = max((A.puls(t, t0, 0.02, 0.02, 0.12) * (1.0 if m else 0.35) for t0, _, _, _, m in uderzenia), default=0.0)
    dyg = 3.2 * traf
    sx_ = UX + x_w
    p = P_M

    def miejsce(kol, w):
        return sx_ + (kol - 3) * KROK, UY - (wier - w) * WIERSZ + kart_dy
    # kartka z literami (za wałkiem w dół nie wystaje: kosz i obudowa ją zakrywają)
    kx, ky = sx_, UY + 44 + kart_dy
    with u.obiekt("kartka", "rzecz", p=p):
        if kart_dy > 40:  # wkręcanie: widać tylko to, co już wyszło zza wałka
            st.put(KL.spr("kartka", _kartka_gora(int(KART_H - kart_dy) // 4 * 4), rim=0, crop=False, pad=0), kx, UY + 44, p, w=KART_W, anchor=(0.5, 1.0), z=0.10, shadow=(5, 8, 9, 0.4), blur=0)
        else:
            st.put(KL.spr("kartka", _kartka(), crop=False, pad=0), kx, ky - (wier - 1) * 0, p, w=KART_W, anchor=(0.5, 1.0), z=0.10, shadow=(5, 8, 9, 0.4), blur=0)
        for t0, zn, kol, w, mocne in uderzenia:
            if t < t0 + 0.02:
                continue
            x, y = miejsce(kol, w)
            st.put(KL.spr(f"litera {zn}", litera(zn, SZ, mocne, seed=kol + 9 * w), rim=0, crop=False, pad=0), x, y + 27, p, w=SZ * 0.9, anchor=(0.5, 0.78),
                   rot=0.8 * math.sin(kol * 2.3 + w), z=0.12, shadow=None, blur=0)
    with u.obiekt("wózek", "rzecz", p=p):
        st.put(KL.spr("wałek", _walek(), crop=False, pad=0), sx_, UY + 12, p, w=690, anchor=(0.5, 0.5), z=0.02, blur=0)
        st.put(KL.spr("dźwignia", _dzwignia()), sx_ - 318, UY + 12, p, w=130, anchor=(0.92, 0.18), rot=-14 * (A.puls(t, powrot[0] - 0.06, 0.06, 0.2, 0.12) if powrot else 0), z=0.03, blur=0)
        st.put(KL.spr("docisk", _docisk()), sx_, UY - 122 - 6 * traf, p, w=640, anchor=(0.5, 0.5), z=0.14, shadow=(2, 5, 4, 0.35), blur=0)
        for s in (-1, 1):
            st.line([(sx_ + s * 318, UY - 122), (sx_ + s * 306, UY + 8)], p, width=5, color=(176, 174, 166), z=0.13)
    with u.obiekt("maszyna", "mebel", rzad="przod", p=p):
        st.put(KL.spr("korpus", _korpus(), crop=False, pad=0), UX, MASZ_Y + dyg * 0.4, p, w=650, anchor=(0.5, 1.0), z=0.30, blur=0)
        for r, rzad_ in enumerate(KLAWISZE):
            for i, z in enumerate(rzad_):
                kl = max([A.puls(t, t0 - 0.09, 0.05, 0.05, 0.12) for t0, zz, *_ in uderzenia if zz == z] or [0.0])
                x = UX + (i - (len(rzad_) - 1) / 2) * 54 + (r - 1) * 5
                st.put(KL.spr("klawisz " + z, _klawisz(z)), x, MASZ_Y - 108 + r * 34 + 8 * kl + dyg * 0.4, p, w=40, anchor=(0.5, 0.5), z=0.32 + 0.001 * r, shadow=(2, 5 - 4 * kl, 3, 0.5), blur=0,
                       tint=(1.12, 1.08, 1.0) if kl > 0.3 else None)
        # taśma unosi się przed literę i opada
        ts = max((A.puls(t, t0 - 0.05, 0.05, 0.01, 0.09) for t0, *_ in uderzenia), default=0.0)
        st.put(KL.spr("taśma", _tasma(), crop=False), UX, UY + 62 - 46 * ts, p, w=210, anchor=(0.5, 0.5), z=0.22, shadow=(2, 4, 3, 0.3), blur=0)
        for i, (t0, zn, kol, w, mocne) in enumerate(uderzenia):  # ramię z czcionką: kosz → kartka → kosz
            g0, dl = (0.13, 0.12) if mocne else (0.09, 0.09)
            if not t0 - g0 <= t <= t0 + 0.05 + dl:
                continue
            k = (A.okno(t, t0 - g0, t0) ** 1.8) if t < t0 else 1.0 - A.gladko(A.okno(t, t0 + 0.04, t0 + 0.05 + dl))
            kat = ((ord(zn) * 37) % 11 - 5) * 13 or 26
            st.put(KL.spr("czcionka", _czcionka(), crop=False), UX, MASZ_Y - 178, p, h=184, anchor=(0.5, 0.96), rot=kat * (1 - k), sy=0.42 + 0.58 * k, z=0.36, shadow=(4, 6, 5, 0.4), blur=0)
    for t0, *_x, mocne in uderzenia:
        if mocne:
            kreski(st, t, t0, UX, UY - 4, p + 0.001, r=74, ile=11, trwa=0.2, kolor=(255, 238, 190))
    return x_w, miejsce, traf


@KL.klocek
def _okno_swit(w=330, h=420, seed=103):
    """To samo okno przed świtem: niebo od granatu do różu, księżyc blednie, dachy ciemne, okna pogaszone oprócz jednego."""
    rama = (74, 48, 38)
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), rama, dict(edge=2)), (KL.R(20, 20, w - 20, h - 20), (74, 86, 122), dict(kind="gladki", shade=-0.2)),
                         (KL.P([(20, h * 0.36), (120, h * 0.33), (230, h * 0.37), (w - 20, h * 0.34), (w - 20, h - 20), (20, h - 20)]), (134, 122, 146), dict(kind="gladki", edge=2)),
                         (KL.P([(20, h * 0.55), (130, h * 0.52), (240, h * 0.56), (w - 20, h * 0.53), (w - 20, h - 20), (20, h - 20)]), (216, 158, 142), dict(kind="gladki", edge=2)),
                         (KL.P([(20, h * 0.67), (110, h * 0.65), (220, h * 0.68), (w - 20, h * 0.66), (w - 20, h - 20), (20, h - 20)]), (246, 204, 150), dict(kind="gladki", edge=2)),
                         (KL.E(w * 0.66, 88, 28, 28), (204, 204, 206), dict(kind="gladki", contrast=0.4)),
                         (KL.P([(20, h * 0.78), (70, h * 0.66), (124, h * 0.78), (168, h * 0.7), (236, h * 0.7), (w - 20, h * 0.8), (w - 20, h - 20), (20, h - 20)]), (52, 48, 70), dict(edge=1)),
                         (KL.R(190, h * 0.76, 203, h * 0.76 + 17), (246, 202, 116), dict(kind="gladki")),
                         (KL.R(w / 2 - 6, 14, w / 2 + 6, h - 14), rama, dict(edge=1)), (KL.R(14, h * 0.47, w - 14, h * 0.5), rama, dict(edge=1)),
                         (KL.R(-2, h - 24, w + 2, h), (92, 60, 46), dict(edge=2))], seed)
    return im


def scena(st, t, wariant="A", skok=0.0, okno_=True, swieci_=1.0):
    """Dekoracja: boazeria, okno, lampa, biurko. skok — podskok lampy przy uderzeniu (0..1); swieci_ — jak mocno pali się lampa."""
    u = uk(st, t)
    with u.obiekt("ściana", "dekoracja", rzad="sciana", p=P_SCIANA):
        st.put(KL.spr("ściana maszyny", _sciana(), rim=0, crop=False, pad=0), CX, 330, P_SCIANA, w=2300, anchor=(0.5, 0.5), shadow=None)
        if okno_:
            st.put(KL.spr("okno nocą", _okno_noc()) if wariant == "A" else KL.spr("okno o świcie", _okno_swit()), 1052, 96, P_SCIANA + 0.01, w=300, anchor=(0.5, 0.18), shadow=(5, 7, 8, 0.4))
    x, y = 206, BLAT_Y - 15 * skok
    swieci(st, x, y - 236, 900, P_LAMPA - 0.02, alpha=0.34 * swieci_, barwa=(0.92, 1.0, 0.62))
    with u.obiekt("lampa", "mebel", rzad="przy_scianie", p=P_LAMPA):
        st.put(KL.spr("lampa", _lampa(), crop=False, pad=0), x, y, P_LAMPA, h=380, anchor=(0.5, 0.985), rot=2.6 * skok * math.sin(t * 40), shadow=(8, 8, 9, 0.4), blur=0.6)
    swieci(st, x, y - 214, 420, P_LAMPA + 0.002, alpha=0.75 * swieci_, barwa=(1.0, 0.92, 0.62), sy=0.55)
    with u.obiekt("biurko", "mebel", rzad="przod", p=P_BLAT):
        st.put(KL.spr("blat", _blat(), crop=False, pad=0), BLAT_X1 + 6, BLAT_Y - 4, P_BLAT, w=1700, anchor=(1.0, 0.0), shadow=(14, 14, 16, 0.5), blur=0)


# ---------- ujęcia ----------

def cz_d_maszyna():
    """Chwile zdarzeń ujęcia: z nich gra obraz i dźwięk (efekty.py)."""
    im, nu, it = sl("d_maszyna", "improvised"), sl("d_maszyna", "numbers"), koniec_kw("d_maszyna")
    ud = [(0.05 + 0.17 * i, z, i, 0, False) for i, z in enumerate("EPISODE")]
    ud += [(im + d, z, 2 + i, 1, True) for i, (d, z) in enumerate(((0.03, "O"), (0.52, "N"), (1.02, "E")))]
    return dict(uderzenia=ud, powrot=(1.17, 1.47), najazd=nu - 0.12, staje=nu, wyjazd=it + 0.02)


def s_d_maszyna(st, w, t, T):
    cz = cz_d_maszyna()
    ud, pow_, nu, it = cz["uderzenia"], cz["powrot"], cz["staje"], cz["wyjazd"] - 0.02
    kadr(st, t, T, "PO", na=(706, 236), ruch_="dojazd", pf=P_M, seed=1, drift=0.5, mnoznik=1.33, wstrzas=[(q[0], 9) for q in ud if q[4]] + [(q[0], 2.2) for q in ud if not q[4]])
    najazd(st, t, nu - 0.12, (806, 262), P_M, m=1.52, dl=0.3)
    skok = max((A.puls(t, q[0], 0.03, 0.0, 0.2) for q in ud if q[4]), default=0.0)
    scena(st, t, "A", skok)
    # po ostatnich słowach kartka wyskakuje z maszyny w górę (tym samym ruchem otwiera się okładka w ujęciu 2)
    wyj = A.okno(t, it + 0.02, it + 0.44)
    dy = 10 * A.gladko(A.okno(t, it - 0.12, it + 0.02)) * (wyj <= 0) - 760 * wyj ** 2.2
    maszyna(st, t, ud, pow_, kart_dy=dy)
    # filiżanka jedzie od uderzeń, przy „numbers” staje z połową spodka za krawędzią i jeszcze się chwieje
    c = ud[7:]
    x = A.tor(t, (0.05, 1058), (0.95, 1064), (c[0][0], 1066), (c[0][0] + 0.3, 1080), (c[1][0], 1082), (c[1][0] + 0.3, 1096), (c[2][0], 1098), (nu + 0.02, BLAT_X1 + 6))
    hop = max(A.puls(t, q[0], 0.04, 0.0, 0.14) for q in c)
    drz = 1.3 * math.sin(t * 46) * (c[0][0] < t < nu) * (0.5 + hop)
    chw = 7.5 * math.sin((t - nu) * 11) * math.exp(-2.6 * max(0, t - nu)) * (t > nu) + 2.2 * A.puls(t, it + 0.1, 0.1, 0.1, 0.3)
    u = uk(st, t)
    with u.obiekt("filiżanka", "rzecz", p=P_M + 0.004):
        for i in range(3):
            k = (t * 0.45 + i / 3.0) % 1.0
            st.put(KL.spr("para", _para(), rim=0), x - 8 + 12 * math.sin(i * 2 + t), BLAT_Y - 92 - 74 * k, P_M + 0.003, h=70, anchor=(0.5, 1.0), alpha=0.42 * math.sin(math.pi * k), shadow=None, blur=1.4, rot=6 * math.sin(t * 1.3 + i))
        st.put(KL.spr("filiżanka", _filizanka(), crop=False, pad=0), x, BLAT_Y - 12 * hop, P_M + 0.004, w=136, anchor=(0.5, 0.985), rot=drz + chw, shadow=(5, 5, 5, 0.45), blur=0)
    if t > nu:
        u.w_kadrze("filiżanka")
    if pow_[1] < t < it - 0.15:  # litery na kartce: ułamki arkusza kartki
        u.napis("kartka", (0.13, 0.755, 0.87, 0.865), "EPISODE")
        if t > ud[9][0] + 0.25:
            u.napis("kartka", (0.34, 0.875, 0.66, 0.985), "ONE")
    swieci(st, 560, 330, 1100, P_M + 0.02, alpha=0.16, barwa=(1.0, 0.9, 0.6))
    swieci(st, BLAT_X1 + 40, 480, 620, P_SCIANA + 0.03, alpha=0.34, barwa=(1.0, 0.72, 0.4))
    swiatlo(st, w, t, barwa=(1.0, 0.97, 0.9), dim=1.06 - 0.1 * skok, reflektor=(720, 360, P_M, 980, 0.66))


# ------------------------------------------------------------------------------------------------ B: finał
def cz_d_koniec():
    no, cr, nu, ty, kon = sl("d_koniec", "no"), sl("d_koniec", "cross"), sl("d_koniec", "number"), sl("d_koniec", "type"), koniec_kw("d_koniec")
    ud = [(ty + 0.03 + 0.21 * i, z, i, 0, False) for i, z in enumerate("EPISODE")]
    return dict(wkreca=(-0.30, 0.95), pochyla=cr - 0.42, odsuwa=(cr + 0.42, nu + 0.10), rece=ty - 0.42, uderzenia=ud, powrot=(kon + 0.34, kon + 0.72), prostuje=kon + 0.85, gasnie=kon + 1.75)


def s_d_koniec(st, w, t, T):
    """Ten sam kadr co na początku, przed świtem: wkręca się czysta kartka, z prawej pochyla się Lucas, odsuwa filiżankę od krawędzi
    i pisze EPISODE; wózek wraca, miejsce po numerze zostaje puste, lampa gaśnie."""
    cz = cz_d_koniec()
    ud, pow_, wk, po, od_, re_, pr, ga = cz["uderzenia"], cz["powrot"], cz["wkreca"], cz["pochyla"], cz["odsuwa"], cz["rece"], cz["prostuje"], cz["gasnie"]
    e = A.gladko(A.okno(t, po, od_[1]))
    e2 = A.gladko(A.okno(t, ud[-1][0], T - 0.7))
    kadr(st, t, T, "PO", na=(706 + 70 * e - 54 * e2, 236 + 60 * e + 24 * e2), ruch_="stoi", pf=P_M, seed=83, drift=0.4, mnoznik=1.33 - 0.17 * e - 0.20 * e2, wstrzas=[(q[0], 2.2) for q in ud] + [(pow_[1], 5)])
    lam = 1.0 - A.okno(t, ga, ga + 0.05) * (1 - 0.35 * A.puls(t, ga + 0.09, 0.02, 0.02, 0.05))
    swit = 0.35 + 0.65 * A.gladko(A.okno(t, ga - 0.6, T - 0.3))
    u = uk(st, t)
    scena(st, t, "B", 0.0, swieci_=lam)
    swieci(st, 1052, 190, 900, P_SCIANA + 0.02, alpha=0.30 * swit, barwa=(1.0, 0.80, 0.70))
    # kartka wkręca się skokami: wałek zapada ząbek po ząbku
    k = A.okno(t, *wk)
    zab = 9
    m = math.floor(k * zab)
    dy = 452 * (1 - (m + A.gladko(min(1.0, (k * zab - m) * 1.8))) / zab) if k < 1 else 0.0
    maszyna(st, t, ud, pow_, kart_dy=dy)
    if pow_[1] < t:
        u.napis("kartka", (0.13, 0.755, 0.87, 0.865), "EPISODE", oprocz=("Lucas",))
        pul = 0.5 + 0.5 * math.sin((t - pow_[1]) * 3.2)
        swieci(st, UX, UY + 2, 300, P_M + 0.0012, alpha=(0.12 + 0.10 * pul) * lam, barwa=(1.0, 0.90, 0.60), sy=0.5)  # puste miejsce po numerze
    # filiżanka: w prologu stała na krawędzi, teraz odsuwa ją dłoń
    s_ = A.gladko(A.okno(t, *od_))
    cx = 1062 - 78 * s_
    # Lucas siedzi przy maszynie z prawej: najpierw poza kadrem, potem pochyla się w światło lampy
    H, KEY = 680, "lucas75"
    wch = A.gladko(A.okno(t, po, po + 0.62))
    opar = A.gladko(A.okno(t, pr, pr + 0.7))
    LX = 1590 - 226 * wch - 108 * A.gladko(A.okno(t, od_[0] + 0.25, od_[1] + 0.35)) + 6 * opar  # nachyla się dopiero za odsuniętą filiżanką
    pis = A.gladko(A.okno(t, re_, re_ + 0.36)) * (1 - opar)
    gra = [A.puls(t, q[0] - 0.09, 0.07, 0.02, 0.10) for q in ud]
    kl_p, kl_t = max(gra[0::2]), max(gra[1::2])
    chw = A.gladko(A.okno(t, od_[0] - 0.36, od_[0])) * (1 - A.gladko(A.okno(t, od_[1] + 0.06, od_[1] + 0.4)))
    SIED = 612

    def przod(s):
        b = s["bark_przod"]
        a = (b[0] - 84, b[1] + 176)
        f = (cx + 80, BLAT_Y - 36)
        kk = (934 + 6 * math.sin(t * 9), 566 + 13 * kl_p)
        a = (a[0] + (f[0] - a[0]) * chw, a[1] + (f[1] - a[1]) * chw)
        return a[0] + (kk[0] - a[0]) * pis, a[1] + (kk[1] - a[1]) * pis

    def tyl(s):
        b = s["bark_tyl"]
        a = (b[0] - 60, b[1] + 186)
        kk = (884 + 5 * math.sin(t * 8 + 1), 590 + 13 * kl_t)
        return a[0] + (kk[0] - a[0]) * pis, a[1] + (kk[1] - a[1]) * pis
    if t > po - 0.05:
        klad(st, "krzesło", krzeslo_giete(), LX + 34, 930, P_M + 0.0060, h=520, rodzaj="mebel", rzad="przod", sx=-1, blur=0, cien=(10, 10, 14, 0.4))
        cie = 1 - 0.12 * (1 - lam)
        L = u.lalka("Lucas", KEY, LX, H, y=y_siedzi(KEY, H, SIED), flip=-1.0, siedzi=True, nogi=960, rzad="przod", lean=-12 * wch + 6 * opar, przod=blisko(przod), tyl=blisko(tyl, "tyl"), rece=0.0030, lokiec=("dol", "dol"),
                    mina=[(0, "neutral"), (od_[0], "neutral"), (ud[-1][0] + 0.2, "zdziwienie"), (pr + 0.15, "neutral"), (ga + 0.35, "radosc")], wejscie=False, kiwa=4 * (kl_p - kl_t) + 5 * pis - 8 * opar, tint=(1.0 * cie, 1.0 * cie, 1.03 * cie))
    with u.obiekt("filiżanka", "rzecz", p=P_M + 0.004):
        for i in range(3):
            q = (t * 0.45 + i / 3.0) % 1.0
            st.put(KL.spr("para", _para(), rim=0), cx - 8 + 12 * math.sin(i * 2 + t), BLAT_Y - 92 - 74 * q, P_M + 0.003, h=70, anchor=(0.5, 1.0), alpha=0.42 * math.sin(math.pi * q), shadow=None, blur=1.4, rot=6 * math.sin(t * 1.3 + i))
        st.put(KL.spr("filiżanka", _filizanka(), crop=False, pad=0), cx, BLAT_Y, P_M + 0.004, w=136, anchor=(0.5, 0.985), rot=1.2 * math.sin(t * 40) * (od_[0] < t < od_[1]) * (1 - s_), shadow=(5, 5, 5, 0.45), blur=0)
    if t > od_[1]:
        u.w_kadrze("filiżanka")
    swieci(st, 560, 330, 1100, P_M + 0.02, alpha=0.16 * lam, barwa=(1.0, 0.9, 0.6))
    swieci(st, 1010, 330, 760, P_M + 0.02, alpha=0.12 * lam * wch, barwa=(1.0, 0.88, 0.58))
    swieci(st, 1080, 220, 1500, P_M + 0.021, alpha=0.10 * swit * (1 - lam), barwa=(0.86, 0.80, 0.98))
    dim = 1.06 - 0.20 * (1 - lam)
    swiatlo(st, w, t, barwa=(1.0 - 0.10 * (1 - lam), 0.97 - 0.02 * (1 - lam), 0.9 + 0.16 * (1 - lam)), dim=dim, reflektor=(760, 350, P_M, 1000 + 300 * (1 - lam), 0.66 + 0.10 * (1 - lam)))
