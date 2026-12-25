"""Biuro właściciela praw (`prawa`): ogromne podwójne drzwi z czarnego orzecha, marmur, kolumny.

Warianty w jednym pliku: A — skrzydło drzwi na wprost jak plansza tytułowa, jeden reflektor (`d_tytul`); B — hol w głąb
o poranku (`flash_odmowa`) dochodzi z aktem 1 w tym pliku.
Na karcie stoi tytuł filmu zatwierdzony przez reżysera 22.12.2026 (decyzja D2 w księdze); drugie zdanie tytułu mówi już sam film.
"""
from wspolne import *  # noqa: F401,F403
from wspolne import A, CX, KL, P, Image, ImageChops, math, np

TYTUL = ("STAR WARS", "WAS NEVER PLANNED")
MARMUR, ORZECH, MOSIADZ, CIEN_K = (207, 200, 189), (74, 50, 38), (185, 139, 62), (125, 122, 120)
P_HOL, P_DRZWI, P_TYT = 0.52, 0.72, P.lalki
ZAW_X, DRZ_W, DRZ_DOL = 1092, 904, 612  # zawias (prawy brzeg skrzydła), szerokość, próg
TYT_W, TYT_H = 640, 272  # na dole puste pole: tam trafia pieczątka i tytuł zostaje czytelny
G1, G2 = (400, 178), (880, 178)  # gwoździe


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
    for txt, sz, y, kol in ((l1, 84, 78 / h if l2 else 0.53, (36, 28, 32)), (l2, 62, 146 / h, (150, 34, 38))):
        while txt and czcionka(sz).getlength(txt) > w - 84:
            sz -= 2
        if txt:
            pisz(d, (w / 2, h * y), txt, sz, kol)
    im.alpha_composite(tusz(lit, 0.2, seed))
    return KL.warstwa(im, lambda q: [q.ellipse([x - 7, 9, x + 7, 23], fill=(70, 46, 34, 255)) for x in (w / 2 - 240, w / 2 + 240)])


OD_X, OD_Y, OD_W, OD_R = 800, 374, 268, -5   # odcisk REJECTED: środek na scenie, szerokość, kąt; cały mieści się na tabliczce, drzwi zostają czyste


def _odcisk_na(w, h, x, y, kol):
    """Odcisk REJECTED na przezroczystym arkuszu w × h, środkiem w (x, y)."""
    o = odcisk(kol=kol, w=420)
    o = o.resize((OD_W, round(o.height * OD_W / o.width)), Image.LANCZOS).rotate(-OD_R, resample=Image.BICUBIC, expand=True)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    im.paste(o, (round(x - o.width / 2), round(y - o.height / 2)), o)
    return im


def _na_tablicy():
    """Środek odcisku we współrzędnych arkusza tabliczki wiszącej prosto na dwóch gwoździach."""
    return OD_X - (G2[0] - 240) + TYT_W / 2, OD_Y - G2[1] + 16


@KL.klocek
def _tytul_z_odciskiem(l1, l2, w=TYT_W, h=TYT_H):
    """Tabliczka po uderzeniu: tusz zostaje na kartonie i spada razem z nim (recenzja 25.12.2026)."""
    im = _tytul(l1, l2).copy()
    tu = _odcisk_na(w, h, *_na_tablicy(), kol=(206, 40, 40))
    tu.putalpha(ImageChops.multiply(tu.getchannel("A"), im.getchannel("A")))
    im.alpha_composite(tu)
    return im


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
    ox, oy = OD_X, OD_Y  # odcisk REJECTED jest częścią tabliczki i spada razem z nią
    # tytuł: kołysze się po stuku drzwi, przekrzywia na prawym gwoździu, zrywa i spada
    p = P_TYT
    spr = KL.spr("tytuł", _tytul(*TYTUL), crop=False, pad=0) if t < ud else KL.spr("tytuł z odciskiem", _tytul_z_odciskiem(*TYTUL), crop=False, pad=0)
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
        r0 = -28.0
        c_, s_ = math.cos(math.radians(r0)), math.sin(math.radians(r0))
        du, dv = -240.0, TYT_H * 0.985 - 16   # środek dolnej krawędzi względem prawego gwoździa
        x0, y0 = G2[0] + du * c_ - dv * s_, G2[1] + du * s_ + dv * c_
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
    zaslona(st, t, T, 1)


# ---------- wariant B: hol w głąb (flash_odmowa, 1971) ----------
DRZ2_X, DRZ2_Y, DRZ2_W, DRZ2_H = 640, 560, 236, 440  # środek progu, próg i wymiary jednego skrzydła


@KL.klocek
def _hol_tyl(w=2300, h=900, seed=421):
    """Tylna ściana holu: marmurowe bloki, gzyms, wycięty portal drzwi, za nim ciemny gabinet."""
    parts = [(KL.R(0, 0, w, h), KL.sh(MARMUR, 0.8), dict(TLO, contrast=0.9)), (KL.R(0, 150, w, 186), KL.sh(MARMUR, 1.05), GL2), (KL.R(0, 196, w, 206), KL.sh(MARMUR, 0.7), GL)]
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        for j, y in enumerate(range(206, h, 92)):
            d.line([(0, y), (w, y)], fill=(140, 132, 124, 170), width=3)
            for x in range((j % 2) * 90, w, 180):
                d.line([(x, y), (x, y + 92)], fill=(140, 132, 124, 150), width=3)
    KL.warstwa(im, rys)
    cx = w / 2
    KL._przyklej(im, KL.sklej(w, h, [(KL.R(cx - DRZ2_W - 46, h - DRZ2_H - 60, cx + DRZ2_W + 46, h), KL.sh(MARMUR, 1.08), GL2), (KL.P([(cx - DRZ2_W - 70, h - DRZ2_H - 56), (cx, h - DRZ2_H - 150), (cx + DRZ2_W + 70, h - DRZ2_H - 56)]), KL.sh(MARMUR, 1.0), GL2)], seed + 2), 0, 0)
    return KL.wytnij(im, [(cx - DRZ2_W, h - DRZ2_H - 8, cx + DRZ2_W, h)])


@KL.klocek
def _gabinet(w=700, h=560, seed=423):
    """Ciemny gabinet za drzwiami: regał z teczkami i zielona lampa."""
    r = np.random.default_rng(seed)
    parts = [(KL.R(0, 0, w, h), (58, 40, 34), TLO)]
    for y in (110, 230, 350):
        parts.append((KL.R(40, y, w - 40, y + 12), (96, 64, 44), GL))
        x = 52
        while x < w - 70:
            b = r.uniform(16, 30)
            parts.append((KL.R(x, y - r.uniform(56, 92), x + b, y), ((120, 52, 44), (76, 84, 74), (146, 112, 66), (84, 66, 84))[int(r.integers(0, 4))], GL))
            x += b + 3
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def _skrzydlo_b(w=236, h=440, seed=425):
    o = ORZECH
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), o, dict(kind="gladki", edge=2)), (KL.R(26, 30, w - 26, h * 0.46), KL.sh(o, 1.3), GL2), (KL.R(26, h * 0.54, w - 26, h - 40), KL.sh(o, 1.3), GL2), (KL.R(0, h - 20, w, h - 4), MOSIADZ, GL)], seed)
    return KL.warstwa(im, lambda d: (d.ellipse([w - 30, h * 0.47, w - 8, h * 0.52], fill=(226, 184, 98, 255), outline=(110, 78, 34, 255), width=2),))


@KL.klocek
def _kolumna(w=190, h=1040, seed=427):
    return _oscieze(420, 1200).resize((w * 420 // 262, h)).crop((int(w * 420 / 262 * 0.155), 0, int(w * 420 / 262 * 0.895), h))


def cz_flash_odmowa():
    aw = sl("flash_odmowa", "away")
    return dict(trzask=aw + 0.03, laduje=aw + 0.34, but=aw + 1.52)


def s_flash_odmowa(st, w, t, T):
    """Dorosły Lucas idzie w głąb holu z rakietą; drzwi zatrzaskują się i odcinają jej dziób, dziób toczy się do buta."""
    cz = cz_flash_odmowa()
    tr, lad, but = cz["trzask"], cz["laduje"], cz["but"]
    kadr(st, t, T, "PO", na=(640, 396), ruch_="stoi", pf=P_LALKI, seed=4, drift=0.5, mnoznik=1.10 + 0.05 * A.okno(t, 0, tr), wejscie=(-60, 0, 0.5), wstrzas=[(tr, 15)])
    najazd(st, t, tr + 0.03, (640, 512), P_LALKI, m=1.62, dl=0.28)
    u = uk(st, t)
    # hol: gabinet, ściana z portalem, posadzka, kolumny malejące w głąb, pasy słońca
    with u.obiekt("gabinet", "dekoracja", rzad="korytarz", p=0.47):
        st.put(KL.spr("gabinet", _gabinet(), rim=0, crop=False, pad=0), 640, 590, 0.47, w=760, anchor=(0.5, 1.0), shadow=None)
    with u.obiekt("ściana holu", "dekoracja", rzad="sciana", p=0.52):
        st.put(KL.spr("ściana holu", _hol_tyl(), rim=0, crop=False, pad=0), 640, DRZ2_Y + 6, 0.52, w=2300, anchor=(0.5, 1.0), shadow=None)
    with u.obiekt("posadzka", "dekoracja", rzad="podloga", p=0.60):
        st.put(KL.spr("posadzka", _posadzka(), rim=0, crop=False, pad=0), CX, DRZ2_Y - 4, 0.60, w=2500, anchor=(0.5, 0.0), shadow=None)
    for i in range(5):  # pasy słońca na posadzce
        klad(st, f"pas słońca {i}", KL.plama(420, 90), 210 + 230 * i + 6 * math.sin(t * 0.7 + i), 604 + 9 * (i % 2), 0.605, w=210, rodzaj="dekoracja", anchor=(0.5, 0.5), rot=-14, cien=None, mode="add", alpha=0.5)
    # skrzydła: uchylone, zatrzaskują się w 0,12 s
    zam = A.tor(t, (0.0, 0.30), (tr - 0.62, 0.36), (tr - 0.13, 0.30))
    if t > tr - 0.13:
        zam = 0.30 + 0.70 * A.okno(t, tr - 0.13, tr) ** 1.6 - 0.05 * math.sin(math.pi * A.okno(t, tr, tr + 0.16))
    for str_ in (-1, 1):
        klad(st, f"skrzydło {'lewe' if str_ < 0 else 'prawe'}", _skrzydlo_b(), DRZ2_X + str_ * DRZ2_W, DRZ2_Y + 4, 0.525, w=DRZ2_W + 2, rodzaj="mebel", anchor=(0.0, 1.0), sx=-str_ * zam, cien=(str_ * -5, 6, 8, 0.45), blur=None, rzad="drzwi")
    for i, (xx, pp, ww) in enumerate(((318, 0.62, 120), (962, 0.62, 120), (96, 0.72, 170), (1184, 0.72, 170))):
        klad(st, f"kolumna {i}", _kolumna(), xx, 640 if pp < 0.7 else 672, pp, w=ww, rodzaj="dekoracja", cien=(9, 8, 14, 0.4), blur=None)
    # Lucas idzie do drzwi, rakieta pod pachą wystaje przodem; po trzasku staje jak wryty
    x = A.tor(t, (-1.2, 40), (tr - 0.16, 470))
    v = t < tr - 0.16
    X0 = x - 7 * A.puls(t, tr, 0.04, 0.06, 0.3)
    mina = [(0, "radosc"), (tr - 0.05, "strach"), (tr + 0.42, "zdziwienie"), (but + 0.05, "zmeczenie")]
    H_ = 380
    rk = lambda szk: szk["korpus"](212, 388)  # noqa: E731
    szk = u.lalka("Lucas", "lucas71", X0, H_, y=STOPY - 6, flip=1.0, hop=7 if v else 0, lean=2.5 * v - 6 * A.puls(t, tr, 0.05, 0.1, 0.35), przod=rk, tyl=16, mina=mina, wejscie=False, kiwa=16 * A.gladko(A.okno(t, tr + 0.5, tr + 0.85)))
    rx, ry = szk["przod"]["dlon"]
    ob = t >= tr
    drga = 5 * math.sin((t - tr) * 40) * math.exp(-6 * (t - tr)) if ob else 1.6 * math.sin(t * 9)
    klad(st, "rakieta", rakieta(not ob), rx + 10, ry - 10, P_LALKI + 0.001, w=300, anchor=(0.46, 0.5), rot=-7 + drga, z=0.02)
    # dziób odpada przy trzasku, spada na marmur i toczy się do buta
    if ob:
        tipx, tipy = rx + 158, ry - 34
        bx = szk["korpus"](222, 676)[0] + 26
        if t < lad:
            q = A.okno(t, tr, lad)
            a, b, r_ = tipx + 46 * q, tipy + (648 - tipy) * q ** 2 - 40 * math.sin(math.pi * q), 210 * q
        else:
            q = A.okno(t, lad, but)
            e = 1 - (1 - q) ** 1.7
            a, b = tipx + 46 + 60 * math.sin(math.pi * min(1, q * 1.7)) * (q < 0.59) + (bx - tipx - 46) * e, 650 - 16 * abs(math.sin(q * 9)) * (1 - q) ** 2
            r_ = 210 - 620 * e + 9 * math.sin((t - but) * 20) * math.exp(-7 * (t - but)) * (t > but)
        cien_na(st, a, 664, 90, P_LALKI + 0.003, 0.5 * A.okno(t, lad - 0.2, lad), sy=0.16)
        klad(st, "dziób", dziob(), a, b, P_LALKI + 0.004, w=62, anchor=(0.42, 0.5), rot=r_, z=0.05)
        if t > tr + 0.6:
            u.w_kadrze("dziób", "odcięty dziób w kadrze")
    kreski(st, t, tr, 640, 470, P_LALKI + 0.006, r=130, ile=14, trwa=0.24, gr=5)
    kurz(st, t, tr, 640, 560, 0.53, sila=1.4, ile=9, seed=4)
    podpis(st, t, "1971", 300, 236, t0=-0.3, trwanie=2.4)
    rampa(st)
    for i in range(3):
        klad(st, f"snop {i}", KL.snop(300, 620), 200 + 330 * i, 90, 0.7, w=330, rodzaj="dekoracja", anchor=(0.5, 0.0), rot=17, cien=None, mode="add", alpha=0.16)
    swiatlo(st, w, t, barwa=(1.04, 1.0, 0.93), dim=1.03)
