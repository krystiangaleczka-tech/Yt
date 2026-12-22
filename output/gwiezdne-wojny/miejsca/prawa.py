"""Biuro właściciela praw (`prawa`): ogromne podwójne drzwi z czarnego orzecha, marmur, kolumny.

Warianty w jednym pliku: A — skrzydło drzwi na wprost jak plansza tytułowa, jeden reflektor (`d_tytul`); B — hol w głąb
o poranku (`flash_odmowa`) dochodzi z aktem 1 w tym pliku.
Tytuł na karcie jest tymczasowy: ostateczny wchodzi po analizie vidIQ z 23.12.2026 (KARTA.md, sekcja 3) — wtedy zmienia
się tylko TYTUL.
"""
from wspolne import *  # noqa: F401,F403
from wspolne import A, CX, KL, P, Image, math, np

TYTUL = ("TYTUŁ ROBOCZY", "placeholder do 23.12.2026")
MARMUR, ORZECH, MOSIADZ, CIEN_K = (207, 200, 189), (74, 50, 38), (185, 139, 62), (125, 122, 120)
P_HOL, P_DRZWI, P_TYT = 0.52, 0.72, P.lalki
ZAW_X, DRZ_W, DRZ_DOL = 1092, 904, 612  # zawias (prawy brzeg skrzydła), szerokość, próg
TYT_W, TYT_H = 640, 196
G1, G2 = (400, 206), (880, 206)  # gwoździe


@KL.klocek
def _skrzydlo(w=904, h=1000, seed=401):
    """Skrzydło drzwi: orzech w płycinach, mosiężna listwa, ćwieki, kołatka w kształcie obręczy przy wolnym (lewym) brzegu."""
    o = ORZECH
    parts = [(KL.R(0, 0, w, h), o, dict(kind="gladki", contrast=1.2, edge=2, rough=0.8)),
             (KL.R(70, 150, w - 70, h - 316), KL.sh(o, 0.76), dict(kind="gladki", contrast=1.2, edge=2)),
             (KL.R(96, 176, w - 96, h - 342), KL.sh(o, 1.08), dict(kind="gladki", contrast=1.2, edge=1, shade=0.1)),
             (KL.R(70, h - 270, w - 70, h - 74), KL.sh(o, 0.76), dict(kind="gladki", edge=2)), (KL.R(96, h - 246, w - 96, h - 98), KL.sh(o, 1.08), dict(kind="gladki", edge=1)),
             (KL.R(0, h - 48, w, h - 8), MOSIADZ, dict(kind="gladki", edge=2)), (KL.R(0, 60, w, 78), MOSIADZ, dict(kind="gladki", edge=1))]
    im = KL.sklej(w, h, parts, seed)
    r = np.random.default_rng(seed)

    def rys(d):
        for _ in range(130):
            x, y = r.uniform(0, w), r.uniform(0, h)
            d.line([(x, y), (x + r.uniform(-4, 4), y + r.uniform(50, 190))], fill=KL.sh(o, r.choice([0.6, 1.5])) + (60,), width=2)
        for x in range(30, w, 60):
            d.ellipse([x - 6, 63, x + 6, 75], fill=(236, 200, 120, 255), outline=(110, 78, 34, 255))
            d.ellipse([x - 6, h - 34, x + 6, h - 22], fill=(236, 200, 120, 255), outline=(110, 78, 34, 255))
    return KL.warstwa(im, rys)


@KL.klocek
def _obrecz(r=52, seed=403):
    im = KL.sklej(r * 2 + 12, r * 2 + 34, [(KL.E(r + 6, 20, 17, 17), MOSIADZ, dict(edge=2))], seed)
    return KL.warstwa(im, lambda d: (d.ellipse([6, 22, r * 2 + 6, r * 2 + 22], outline=(110, 78, 34, 255), width=13), d.ellipse([8, 24, r * 2 + 4, r * 2 + 20], outline=(226, 184, 98, 255), width=8)))


@KL.klocek
def _oscieze(w=420, h=1200, strona=-1, seed=405):
    """Marmurowe ościeże i żłobkowana kolumna przy drzwiach."""
    parts = [(KL.R(0, 0, w, h), KL.sh(MARMUR, 0.62), dict(kind="gladki", contrast=1.2, rough=0, cien=0)),
             (KL.R(110, 0, 330, h - 96), MARMUR, dict(kind="gladki", contrast=1.2, edge=2)), (KL.R(84, h - 104, 356, h - 62), KL.sh(MARMUR, 1.06), dict(kind="gladki", edge=2)),
             (KL.R(66, h - 64, 374, h), KL.sh(MARMUR, 0.92), dict(kind="gladki", edge=2))]
    im = KL.sklej(w, h, parts, seed)
    a = np.asarray(im, np.float32).copy()
    x = np.arange(w, dtype=np.float32)
    zl = np.where((x > 112) & (x < 328), 0.70 + 0.30 * np.abs(np.sin((x - 112) / 216 * math.pi * 6)) ** 0.7, 1.0)
    a[: h - 104, :, :3] *= zl[None, :, None]
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")
    r = np.random.default_rng(seed)

    def zyly(d):
        for _ in range(14):
            xx, yy = r.uniform(0, w), r.uniform(0, h)
            pts = [(xx, yy)]
            for _k in range(6):
                pts.append((pts[-1][0] + r.uniform(-24, 24), pts[-1][1] + r.uniform(16, 60)))
            d.line(pts, fill=(140, 130, 124, 90), width=2)
    return KL.warstwa(im, zyly)


@KL.klocek
def _posadzka(w=2400, h=230, seed=407):
    """Marmurowa szachownica w perspektywie."""
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), MARMUR, dict(kind="gladki", contrast=1.1, rough=0, cien=0))], seed)

    def rys(d):
        rz = [0]
        while rz[-1] < h:
            rz.append(rz[-1] + 14 + rz[-1] * 0.42 + 4)
        for j, (y0, y1) in enumerate(zip(rz, rz[1:])):
            for i in range(-30, 30):
                if (i + j) % 2 == 0:
                    continue
                f = lambda k, y: w / 2 + k * (58 + 0.40 * y)  # noqa: E731
                d.polygon([(f(i, y0), y0), (f(i + 1, y0), y0), (f(i + 1, y1), y1), (f(i, y1), y1)], fill=(54, 46, 46, 236))
    return KL.warstwa(im, rys)


@KL.klocek
def _tytul(l1, l2, w=TYT_W, h=TYT_H, seed=409):
    """Tablica z tytułem: gruby kremowy karton, złota ramka, czcionka maszyny."""
    im = KL.sklej(w, h, [(KL.P([(4, 8), (w * 0.5, 3), (w - 5, 7), (w - 3, h - 8), (w * 0.45, h - 3), (6, h - 6)]), (244, 234, 208), dict(kind="gladki", edge=3, contrast=0.9))], seed)
    lit = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = KL.ImageDraw.Draw(lit)
    d.rounded_rectangle([18, 18, w - 18, h - 18], radius=8, outline=(150, 34, 38, 230), width=4)
    sz = 84
    while czcionka(sz).getlength(l1) > w - 84:
        sz -= 2
    pisz(d, (w / 2, h * (0.44 if l2 else 0.53)), l1, sz, (36, 28, 32))
    if l2:
        pisz(d, (w / 2, h * 0.745), l2, 27, (120, 60, 56))
    im.alpha_composite(tusz(lit, 0.2, seed))
    return KL.warstwa(im, lambda q: [q.ellipse([x - 7, 9, x + 7, 23], fill=(70, 46, 34, 255)) for x in (w / 2 - 240, w / 2 + 240)])


@KL.klocek
def _gwozdz(seed=411):
    return KL.sklej(26, 26, [(KL.E(13, 13, 11, 11), (214, 178, 104), dict(kind="gladki", edge=2))], seed)


def scena_a(st, t, zamk=1.0):
    """zamk — domknięcie skrzydła: 1 zamknięte, mniej — uchylone (skrzydło zwęża się ku zawiasowi z prawej)."""
    u = uk(st, t)
    with u.obiekt("hol", "dekoracja", rzad="sciana", p=P_HOL):
        st.put(KL.spr("hol", _oscieze(420, 1200), rim=0, crop=False, pad=0), 300, 640, P_HOL, w=900, anchor=(0.5, 1.0), shadow=None, tint=(0.34, 0.33, 0.38))
    with u.obiekt("posadzka", "dekoracja", rzad="podloga", p=P_DRZWI - 0.02):
        st.put(KL.spr("posadzka", _posadzka(), rim=0, crop=False, pad=0), CX, DRZ_DOL - 14, P_DRZWI - 0.02, w=2400, anchor=(0.5, 0.0), shadow=None, blur=0)
    with u.obiekt("skrzydło drzwi", "mebel", rzad="drzwi", p=P_DRZWI):
        st.put(KL.spr("skrzydło", _skrzydlo(), crop=False, pad=0), ZAW_X, DRZ_DOL, P_DRZWI, w=DRZ_W, anchor=(1.0, 1.0), sx=zamk, shadow=(-10, 12, 16, 0.5), blur=0)
        st.put(KL.spr("obręcz", _obrecz()), ZAW_X - (DRZ_W - 52) * zamk, 420, P_DRZWI + 0.001, w=70, anchor=(0.5, 0.12), sx=zamk, rot=9 * math.sin(t * 9) * math.exp(-2.2 * t), blur=0)
    for x, s_ in ((ZAW_X - DRZ_W - 196, -1), (ZAW_X + 200, 1)):
        with u.obiekt(f"kolumna {s_}", "dekoracja", rzad="przy_scianie", p=P_DRZWI + 0.01):
            st.put(KL.spr("ościeże", _oscieze(), rim=0, crop=False, pad=0), x, DRZ_DOL + 26, P_DRZWI + 0.01, w=420, anchor=(0.5, 1.0), shadow=(8 * -s_, 8, 14, 0.5), blur=0)


def cz_d_tytul():
    ref, do = sl("d_tytul", "refusal"), sl("d_tytul", "do")
    zryw = do + 0.04
    # zatrz — drzwi stukają; ud — pieczątka uderza; zryw — tytuł puszcza; ladu — uderza krawędzią o marmur; klap — pada na płask
    return dict(zatrz=0.26, ud=ref + 0.04, zryw=zryw, ladu=zryw + 0.30, klap=zryw + 0.86)


def s_d_tytul(st, w, t, T):
    cz = cz_d_tytul()
    zatrz, ud, zryw, ladu, klap = cz["zatrz"], cz["ud"], cz["zryw"], cz["ladu"], cz["klap"]
    kadr(st, t, T, "PO", na=(642, 356), ruch_="stoi", pf=P_TYT, seed=6, drift=0.25, mnoznik=1.0, wstrzas=[(zatrz, 10), (ud, 15), (ladu, 9), (klap + 0.12, 11)])
    zamk = 0.84 + 0.16 * A.okno(t, -0.06, zatrz) ** 1.6
    scena_a(st, t, zamk)
    u = uk(st, t)
    # odcisk REJECTED na drzwiach
    ox, oy = 912, 486
    if t >= ud:
        with u.obiekt("odcisk REJECTED", "tekst", p=P_DRZWI + 0.004):
            st.put(KL.spr("odcisk REJECTED", odcisk(kol=(240, 70, 62), w=420), rim=0, crop=False, pad=0), ox, oy, P_DRZWI + 0.004, w=330, anchor=(0.5, 0.5), rot=-6, shadow=None, blur=0)
    # tytuł: kołysze się po stuku drzwi, przekrzywia na prawym gwoździu, zrywa i spada
    p = P_TYT
    spr = KL.spr("tytuł", _tytul(*TYTUL), crop=False, pad=0)
    ku, kv = (TYT_W / 2 + 240) / TYT_W, 16 / TYT_H  # otwór prawego gwoździa na arkuszu
    gx = ZAW_X - (ZAW_X - G2[0]) * zamk
    cien = (7, 10, 9, 0.5)
    if t < ud:
        dt = max(0.0, t - zatrz)
        kol = (5.5 * math.sin(t * 15) * math.exp(-1.9 * dt) * (0.5 + 0.5 * A.okno(t, 0, zatrz)))
        with u.obiekt("tytuł", "tekst" if zamk > 0.99 else "znak", p=p):
            st.put(spr, gx - 240 * zamk, G2[1] + 1.5 * abs(kol), p, w=TYT_W, anchor=(0.5, kv), sx=zamk, rot=0.42 * kol, z=0.2, shadow=cien, blur=0)
    elif t < zryw:
        dt = t - ud
        rot = -23.0 * (1 - math.exp(-4.2 * dt) * math.cos(dt * 11.0)) - 5.0 * A.gladko(A.okno(t, zryw - 0.22, zryw))
        with u.obiekt("tytuł", "znak", p=p):
            st.put(spr, G2[0], G2[1], p, w=TYT_W, anchor=(ku, kv), rot=rot, z=0.2, shadow=cien, blur=0)
    else:
        q = A.okno(t, zryw, ladu)
        # środek dolnej krawędzi: z pozycji przekrzywionej na posadzkę
        x0, y0, r0 = 700, 470, -28.0
        r = r0 * (1 - A.okno(t, zryw, ladu)) + 3.2 * math.sin((t - ladu) * 22) * math.exp(-8 * (t - ladu)) * (t > ladu)
        x_, y_ = x0 - 110 * q, y0 + (662 - y0) * q ** 1.9
        pad_ = A.okno(t, klap, klap + 0.13) ** 1.8
        odb = 0.05 * math.sin(math.pi * A.okno(t, klap + 0.13, klap + 0.27))
        with u.obiekt("tytuł", "rzecz", p=p + 0.01):
            cien_na(st, x_, 664, 760, p + 0.009, 0.7 * q, sy=0.10, z=0.0)
            st.put(spr, x_, y_ + 26 * pad_, p + 0.01, w=TYT_W * (1 + 0.05 * pad_), anchor=(0.5, 0.985), rot=r * (1 - pad_) - 1.2 * pad_, sy=1 - (0.80 - odb) * pad_, z=0.2, shadow=(6, 9 * (1 - pad_) + 2, 9, 0.5), blur=0,
                   tint=(1 - 0.12 * pad_,) * 3)
        kurz(st, t, ladu, x_, 664, p + 0.012, sila=1.1, ile=8, seed=5)
        kurz(st, t, klap + 0.12, x_, 690, p + 0.012, sila=1.7, ile=11, seed=8)
    # gwoździe: pierwszy wypada po uderzeniu, drugi zostaje w drzwiach
    for i, (g, t0) in enumerate(((G1, ud + 0.02), (G2, 99.0))):
        a, b = ZAW_X - (ZAW_X - g[0]) * zamk, g[1]
        if t >= t0:
            dt = t - t0
            a, b = a - 210 * dt, b - 260 * dt + 1500 * dt * dt / 2
            if b > 760:
                continue
        with u.obiekt(f"gwóźdź {i + 1}", "rzecz", p=p + 0.002):
            st.put(KL.spr("gwóźdź", _gwozdz()), a, b, p + 0.002, w=21, anchor=(0.5, 0.5), rot=0 if t < t0 else 700 * (t - t0), z=0.3, shadow=(2, 3, 3, 0.5), blur=0)
    # pieczątka na sznurku: wahadło z prawej strony, uderza obok tytułu i odjeżdża
    if ud - 0.34 <= t < ud + 0.75:
        if t < ud:
            q = A.okno(t, ud - 0.34, ud) ** 1.7
            kat, wys = -46 * (1 - q), 0.0
        else:
            q = A.gladko(A.okno(t, ud + 0.10, ud + 0.72))
            kat, wys = -15 * math.sin(math.pi * q), -760 * q ** 1.4
        dl = 720.0  # sznurek zawieszony wysoko nad kadrem
        sx_, sy_ = ox - 0, oy - 60 - dl + wys
        a, b = sx_ - math.sin(math.radians(kat)) * dl, sy_ + math.cos(math.radians(kat)) * dl
        with u.obiekt("pieczątka na sznurku", "rzecz", p=p + 0.006):
            st.line([(sx_, sy_), (a, b - 170)], p + 0.006, width=3.2, color=(196, 164, 110), alpha=1.0, z=0.3)
            st.put(KL.spr("stempel", stempel()), a, b + 104, p + 0.006, w=240, anchor=(0.5, 0.995), rot=kat * 0.5, sy=1 - 0.12 * A.puls(t, ud - 0.01, 0.02, 0.03, 0.06), z=0.35, shadow=(9, 12, 11, 0.5), blur=0)
    kreski(st, t, ud, ox, oy, p + 0.007, r=190, ile=16, trwa=0.24, gr=5)
    swieci(st, 640, 250, 1300, p + 0.03, alpha=0.18, barwa=(1.0, 0.88, 0.62), sy=0.8)
    swiatlo(st, w, t, barwa=(1.02, 0.98, 0.94), dim=1.06, reflektor=(680, 330, P_TYT, 760, 0.78))
