"""Mała sala projekcyjna (`pokaz15`): ciemne panele, okienko projektora, wykładzina, rzędy foteli i jeden zajęty.

Wariant A — sala od strony ekranu, grudzień 2015, snop z tyłu (`d_nowego`). Ujęcie poważne: bez gagów.
"""
from wspolne import *  # noqa: F401,F403
from wspolne import A, CX, GL, GL2, KL, P_LALKI, TLO, Image, ImageDraw, math, np

GRAFIT, AKSAMIT, POPIEL, SNOP = (29, 31, 38), (92, 36, 52), (107, 111, 120), (207, 224, 238)


@KL.klocek
def _tyl_sali(w=2300, h=1000, seed=4201):
    """Tylna ściana: grafitowe panele akustyczne, kinkiety zgaszone, pośrodku okienko projektora."""
    r = np.random.default_rng(seed)
    par = [(KL.R(0, 0, w, h), KL.sh(GRAFIT, 1.25), dict(TLO, contrast=0.5))]
    for x in range(30, w, 190):
        for y in (180, 420, 660):
            par.append((KL.R(x, y, x + 176, y + 226), KL.sh(GRAFIT, float(r.uniform(1.5, 1.9))), dict(kind="gladki", edge=2)))
    par += [(KL.R(1070, 392, 1230, 488), KL.sh(GRAFIT, 0.7), dict(edge=3)), (KL.R(1086, 406, 1214, 474), (232, 240, 248), dict(kind="gladki", edge=2)), (KL.E(1150, 440, 24, 24), (120, 136, 156), GL2)]
    for x in (560, 1740):
        par += [(KL.P([(x - 26, 470), (x + 26, 470), (x + 14, 516), (x - 14, 516)]), KL.sh(AKSAMIT, 1.2), dict(edge=2))]
    return KL.sklej(w, h, par, seed)


@KL.klocek
def _fotel15(w=190, h=230, seed=4203):
    """Fotel kinowy od przodu: wysokie oparcie, siedzisko, podłokietniki."""
    p_, a = POPIEL, AKSAMIT
    return KL.sklej(w, h, [(KL.M(KL.R(24, 26, w - 24, h - 70), KL.E(w / 2, 30, w / 2 - 24, 24)), a, dict(edge=3, shade=0.2)), (KL.M(KL.R(40, 40, w - 40, h - 90), KL.E(w / 2, 44, w / 2 - 42, 16)), KL.sh(a, 1.22), dict(kind="gladki", edge=1)),
                           (KL.R(28, h - 92, w - 28, h - 34), KL.sh(a, 1.36), dict(edge=3)), (KL.R(4, h - 116, 32, h - 4), KL.sh(p_, 0.72), dict(edge=2)), (KL.R(w - 32, h - 116, w - 4, h - 4), KL.sh(p_, 0.72), dict(edge=2)),
                           (KL.R(0, h - 124, 38, h - 106), p_, dict(edge=2)), (KL.R(w - 38, h - 124, w, h - 106), p_, dict(edge=2)), (KL.R(32, h - 36, w - 32, h - 6), KL.sh(GRAFIT, 1.1), GL2)], seed)


@KL.klocek
def _snop15(w=1500, h=760, seed=4205):
    """Snop projektora z tyłu sali ku widzowi: rozchodzi się w dół i na boki."""
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    cx = w / 2
    pol = 26 + (w / 2 - 40) * (y / h) ** 0.9
    a = np.clip(1 - np.abs(x - cx) / pol, 0, 1) ** 0.55 * (1 - 0.80 * (y / h) ** 0.7)
    pr = 0.82 + 0.18 * np.sin((x - cx) / np.maximum(pol, 1) * 13)
    return Image.fromarray(np.dstack([np.full((h, w), 214), np.full((h, w), 230), np.full((h, w), 246), np.clip(a * pr, 0, 1) * 255]).astype(np.uint8), "RGBA")


@KL.klocek
def _okladka7(w=640, h=600, seed=47):
    """Gładka okładka SEVEN: tytuł wydrukowany, ani jednej naklejki i ani jednego skreślenia."""
    im = okladka(w, h, "", seed=seed).copy()
    lit = Image.new("RGBA", im.size, (0, 0, 0, 0))
    pisz(ImageDraw.Draw(lit), (w * 0.57, h * 0.40), "SEVEN", 132, (248, 230, 188))
    im.alpha_composite(tusz(lit, 0.2, seed))
    return im


def _migot(t):
    """Światło ekranu: łagodne zmiany co ujęcie oglądanego filmu, bez błysków."""
    k = int(t / 0.62)
    a, b = (0.62, 0.92, 0.74, 1.0, 0.66, 0.88, 0.72, 0.95, 0.70, 0.85, 0.75)[k % 11], (0.62, 0.92, 0.74, 1.0, 0.66, 0.88, 0.72, 0.95, 0.70, 0.85, 0.75)[(k + 1) % 11]
    return a + (b - a) * A.gladko(A.okno(t / 0.62 - k, 0.0, 0.35)) + 0.02 * math.sin(t * 50)


def cz_d_nowego():
    ve, no, ne = sl("d_nowego", "verdict"), sl("d_nowego", "nothing"), sl("d_nowego", "new")
    return dict(przesuwa=[ve - 0.10, no - 0.16], rog=no + 0.02, drugi=ne + 0.16, konczy=ne + 0.62)


def s_d_nowego(st, w, t, T):
    """Pusta sala, zajęty jeden fotel. Lucas przesuwa palcem po gładkiej okładce SEVEN i szuka rogu do oderwania: nie ma żadnego."""
    cz = cz_d_nowego()
    (p0, p1), ro, dr, ko = cz["przesuwa"], cz["rog"], cz["drugi"], cz["konczy"]
    kadr(st, t, T, "PO", na=(650 - 10 * A.okno(t, 0, T), 490 - 62 * A.gladko(A.okno(t, 0, T))), ruch_="stoi", pf=P_LALKI, seed=79, drift=0.2, mnoznik=1.66 - 0.38 * A.gladko(A.okno(t, 0.0, T)), wejscie=(0, -30, 0.5))
    osiada = 1 - A.gladko(A.okno(t, -0.05, 0.55))  # siada głębiej i opuszcza okładkę na kolana
    u = uk(st, t)
    m = _migot(t)
    tlo(st, _tyl_sali(), p=0.50)
    podloga(st, KL.podloga(2300, 240, "wykladzina", (46, 38, 48)), y=520)
    with u.obiekt("snop projektora", "dekoracja", p=0.53):
        st.put(KL.spr("snop projektora", _snop15(), rim=0, crop=False, pad=0), 640, 138, 0.53, w=1500, anchor=(0.5, 0.0), mode="add", alpha=0.36 * m, shadow=None)
    swieci(st, 640, 140, 300, 0.531, alpha=0.75 * m, barwa=(0.86, 0.94, 1.0))
    r = np.random.default_rng(5)
    for i in range(16):  # pył w snopie
        q = (r.uniform(0, 1) + t * r.uniform(0.03, 0.07)) % 1.0
        x = 640 + (r.uniform(-1, 1)) * (40 + 420 * q)
        swieci(st, x, 150 + 330 * q, 12 + 8 * q, 0.70, alpha=0.8 * math.sin(math.pi * q) * m, barwa=(0.9, 0.95, 1.0))
    # rzędy foteli: dalsze wyżej i mniejsze
    for j, (y, p_, wf, odst, tn) in enumerate(((470, 0.62, 104, 118, 0.56), (556, 0.70, 136, 156, 0.72))):
        for i in range(-6, 7):
            klad(st, f"fotel {j}.{i}", _fotel15(), 640 + odst * (i + 0.5 * (j % 2)), y, p_, w=wf, rodzaj="mebel", rzad="podloga" if j == 0 else "przy_scianie", tint=(tn, tn, tn * 1.08), cien=(4, 6, 8, 0.4))
    FX = 640
    for i in (-3, -2, -1, 0, 1, 2, 3):
        klad(st, f"fotel w pierwszym rzędzie {i}", _fotel15(), FX + 222 * i, 700, P_LALKI - 0.012, w=204, rodzaj="mebel", rzad="lalki", tint=(0.96, 0.96, 1.0), cien=(6, 8, 10, 0.45))
    H = 392
    ob = A.gladko(A.okno(t, p0 - 0.4, p0 - 0.05))
    OX, OY, OW = FX + 66 + 34 * osiada, 668 - 62 * osiada, 168
    OH = OW * 600 / 640 * 0.86
    gy = OY - OH

    def palec(s):
        a = (OX - OW / 2 + 22, OY - 14)
        if t < p0 - 0.4:
            return a
        # sunie po gładkiej okładce w dół i w bok, potem szuka rogu
        f = A.gladko(A.okno(t, p0, p1))
        b = (OX - 40 + 84 * f, gy + 104 - 8 * math.sin(math.pi * f))
        x, y = a[0] + (b[0] - a[0]) * ob, a[1] + (b[1] - a[1]) * ob
        q = A.gladko(A.okno(t, p1, ro))
        rog = (OX + OW / 2 - 12, gy + 22)
        x, y = x + (rog[0] - x) * q, y + (rog[1] - y) * q
        if ro < t < dr - 0.14:
            x, y = x + 5 * abs(math.sin((t - ro) * 13)), y - 4 * abs(math.sin((t - ro) * 13))
        q = A.gladko(A.okno(t, dr - 0.14, dr + 0.06))
        dol = (OX + OW / 2 - 12, OY - 16)
        x, y = x + (dol[0] - x) * q, y + (dol[1] - y) * q
        if dr + 0.06 < t < ko:
            x, y = x + 5 * abs(math.sin((t - dr) * 13)), y + 3 * abs(math.sin((t - dr) * 13))
        return x, y
    pat = A.gladko(A.okno(t, p0 - 0.5, p0 - 0.1))  # odrywa wzrok od ekranu
    L = u.lalka("Lucas", "lucas12", FX - 8, H, y=y_siedzi("lucas12", H, 626) - 26 * osiada, flip=1.0, siedzi=True, nogi=704, rzad="lalki", lean=-2 + 5 * pat, przod=blisko(palec), tyl=blisko(lambda s: (OX - 66, OY - 44), "tyl"), rece=0.0125, kiwa=10 * pat + 3 * A.gladko(A.okno(t, ko, ko + 0.3)), mina=[(0, "neutral"), (ro + 0.1, "zmeczenie")], wejscie=False)
    klad(st, "okładka SEVEN na kolanach", _okladka7(), OX, OY, L["p"] + 0.0100, w=OW, sy=0.86 + 0.14 * osiada, rot=2.0 + 9 * osiada, cien=(6, 9, 10, 0.45))
    if 0.55 < t < p0 - 0.5:
        u.napis("okładka SEVEN na kolanach", (0.24, 0.26, 0.92, 0.54), "SEVEN", oprocz=("Lucas",))
    swieci(st, FX + 60, 430, 620, P_LALKI + 0.018, alpha=0.20 * m, barwa=(0.78, 0.90, 1.0))
    swiatlo(st, w, t, barwa=(0.90, 0.97, 1.10), dim=0.98 + 0.16 * m, reflektor=(650, 470, P_LALKI, 640, 0.46))
