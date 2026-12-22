"""Miejsce: wagon kolejki podmiejskiej o zachodzie, 1979 / 1980 / 1989 (PLAN_MIEJSC: pociag).

Znak rozpoznawczy: rząd rozłożonych gazet. Paleta: miód zachodu i zieleń siedzeń; 1989 — srebro i szary blask ekraników.
Ujęcia: auto_pociag (PP: urzędnik z kalkulatorem, uśmiech w szybie), auto_gra (PP: cały wagon gra pod gazetami),
gb_sto (PO: dzieci, babcia i mnich z szarymi klockami, licznik nad drzwiami).
"""
import math

import wspolne as W
from wspolne import A, K, KL, P, sl

MIEJSCE = "pociag"
SCIANA, LISTWA, ZIELEN, LINO = (226, 206, 168), (178, 150, 112), (62, 124, 88), (150, 126, 96)
PAL = {"79": dict(ton=(1.0, 1.0, 1.0), sw=(1.10, 0.98, 0.80), slonce=(1.0, 0.74, 0.36)), "89": dict(ton=(0.84, 0.93, 1.06), sw=(0.94, 1.0, 1.07), slonce=(0.78, 0.86, 1.0))}
OKN_W, OKN_H, OKN_KROK, OKN_Y = 330, 210, 420, 190
Y_SIEDZ = 588  # wysokość siedziska długiej ławki


@KL.klocek
def _sciana(n=7, seed=7401):
    """Ściana wagonu (2940 × 700) z rzędem okien jako dziurami: kremowe panele, listwy, półka na bagaż u góry."""
    w = n * OKN_KROK
    parts = [(KL.R(0, 0, w, 700), SCIANA, dict(cien=0, shade=0.06)), (KL.R(0, 0, w, 96), KL.sh(SCIANA, 1.08), dict(edge=2)), (KL.R(0, 440, w, 456), LISTWA, dict(edge=1)), (KL.R(0, 456, w, 700), KL.sh(SCIANA, 0.86), dict(edge=1))]
    otw = []
    for i in range(n):
        x0 = i * OKN_KROK + (OKN_KROK - OKN_W) / 2
        parts += [(KL.R(x0 - 16, OKN_Y - 16, x0 + OKN_W + 16, OKN_Y + OKN_H + 18), (206, 208, 206), dict(edge=2)), (KL.R(i * OKN_KROK - 7, 96, i * OKN_KROK + 7, 440), KL.sh(SCIANA, 0.9), dict(edge=1))]
        otw.append((int(x0), OKN_Y, int(x0 + OKN_W), OKN_Y + OKN_H))
    im = KL.sklej(w, 700, parts, seed)
    return KL.wytnij(im, otw)


@KL.klocek
def swiat(warstwa=0, zima=False, seed=7405):
    """Pas krajobrazu za oknem (1600 × 300, brzegi się schodzą): 0 — dalekie góry, 1 — dachy i drzewa blisko toru."""
    a = (176, 116, 96) if not zima else (150, 160, 178)
    b = (112, 78, 72) if not zima else (110, 120, 138)
    import random
    r = random.Random(seed + warstwa)
    if warstwa == 0:
        pts = [(0, 300), (0, 150)] + [(100 * i, 150 - 90 * abs(math.sin(i * math.pi / 8)) - r.uniform(0, 26)) for i in range(1, 16)] + [(1600, 150), (1600, 300)]
        return KL.sklej(1600, 300, [(KL.P(pts), a, dict(edge=2, cien=0))], seed)
    parts = [(KL.R(0, 236, 1600, 300), KL.sh(b, 0.8), dict(edge=1, cien=0))]
    for i in range(10):
        x, bw, bh = 30 + 158 * i, r.uniform(84, 130), r.uniform(60, 130)
        if i % 3 == 2:
            parts += [(KL.R(x + 40, 200, x + 50, 260), KL.sh(b, 0.6)), (KL.E(x + 45, 176, 44, 46), KL.sh(b, 0.92), dict(edge=2))]
        else:
            parts += [(KL.R(x, 250 - bh, x + bw, 260), KL.sh(b, 0.9 + 0.1 * (i % 2)), dict(edge=1)), (KL.P([(x - 10, 252 - bh), (x + 14, 226 - bh), (x + bw - 14, 226 - bh), (x + bw + 10, 252 - bh)]), KL.sh(b, 0.72), dict(edge=1)),
                      (KL.R(x + 16, 268 - bh, x + 34, 288 - bh), (255, 220, 140) if not zima else (226, 236, 240)), (KL.R(x + bw - 36, 268 - bh, x + bw - 18, 288 - bh), (255, 220, 140) if not zima else (226, 236, 240))]
    return KL.sklej(1600, 300, parts, seed + 1)


@KL.klocek
def lawka_dluga(n=7, seed=7411):
    """Długa ławka pod oknami (2940 × 230): zielone oparcie w segmentach, siedzisko, ciemny cokół z grzejnikiem."""
    w = n * OKN_KROK
    parts = [(KL.R(0, 0, w, 96), ZIELEN, dict(edge=2, shade=0.08)), *[(KL.R(140 * i - 2, 2, 140 * i + 2, 94), KL.sh(ZIELEN, 0.6)) for i in range(int(w / 140))],
             (KL.R(0, 88, w, 130), KL.sh(ZIELEN, 1.18), dict(edge=2, shade=0.1)), (KL.R(0, 128, w, 230), KL.sh(LISTWA, 0.62), dict(edge=1))]
    im = KL.sklej(w, 230, parts, seed)
    return KL.warstwa(im, lambda d: [d.line([(x, 146), (x, 216)], fill=(60, 46, 36, 150), width=4) for x in range(20, w, 22)])


@KL.klocek
def lawka_bok(seed=7413):
    """Ławka poprzeczna z boku (arkusz 190 × 300), oparcie z lewej: siedzący patrzy w prawo."""
    return KL.sklej(190, 300, [(KL.P([(8, 20), (22, 4), (48, 4), (58, 24), (66, 180), (18, 180)]), ZIELEN, dict(edge=3, shade=0.12)), (KL.R(6, 0, 52, 22), (240, 234, 216), dict(edge=1)), (KL.P([(18, 166), (178, 166), (184, 204), (18, 208)]), KL.sh(ZIELEN, 1.16), dict(edge=3, shade=0.1)), (KL.R(30, 204, 168, 296), KL.sh(LISTWA, 0.6), dict(edge=1))], seed)


@KL.klocek
def uchwyt(seed=7415):
    """Uchwyt dla stojących: pasek i białe kółko (40 × 130)."""
    im = KL.sklej(40, 130, [(KL.R(15, 0, 25, 92), (150, 118, 84), dict(edge=1)), (KL.E(20, 108, 18, 20), (246, 242, 230), dict(edge=1))], seed)
    from PIL import Image, ImageDraw, ImageChops
    m = Image.new("L", im.size, 255)
    ImageDraw.Draw(m).ellipse([10, 98, 30, 120], fill=0)
    im = im.copy()
    im.putalpha(ImageChops.multiply(im.getchannel("A"), m))
    return im


@KL.klocek
def gazeta(i=0, w=170, h=124, seed=7417):
    """Rozłożona gazeta od strony czytelnika obcego (szpalty bez słów, szare zdjęcie): zgięcie w środku."""
    k = ((236, 232, 218), (228, 222, 206), (240, 236, 226))[i % 3]
    parts = [(KL.P([(2, 8), (w / 2, 2), (w / 2, h - 6), (2, h - 2)]), k, dict(edge=1, kind="gladki")), (KL.P([(w / 2, 2), (w - 2, 8), (w - 2, h - 2), (w / 2, h - 6)]), KL.sh(k, 0.95), dict(edge=1, kind="gladki"))]
    im = KL.sklej(w, h, parts, seed + i)
    import random
    r = random.Random(seed + i)

    def rys(d):
        for s, x0 in ((0, 10), (1, w / 2 + 8)):
            d.rectangle([x0, 16, x0 + w / 2 - 20, 25], fill=(60, 58, 60, 230))
            fx = x0 + (0 if (i + s) % 2 else (w / 2 - 20) / 2)
            d.rectangle([fx, 34, fx + (w / 2 - 24) / 2, 66], fill=(150, 146, 140, 220))
            for c in range(2):
                cx = x0 + c * (w / 2 - 20) / 2
                for y in range(34, h - 14, 7):
                    if y < 70 and abs(cx - fx) < 3:
                        continue
                    d.line([(cx, y), (cx + (w / 2 - 26) / 2 - r.randint(0, 9), y)], fill=(110, 106, 104, 170), width=2)
    return KL.warstwa(im, rys)


@KL.klocek
def kalkulator(seed=7419):
    """Kieszonkowy kalkulator (70 × 104): ekranik i klawisze."""
    return KL.sklej(70, 104, [(KL.R(2, 2, 68, 102), (74, 74, 84), dict(edge=2, shade=0.12)), (KL.R(9, 10, 61, 32), (176, 196, 150), dict(edge=1)), *[(KL.R(9 + 18 * c, 42 + 15 * q, 22 + 18 * c, 53 + 15 * q), (236, 230, 214) if (c, q) != (2, 3) else (226, 90, 60), dict(edge=1)) for c in range(3) for q in range(4)]], seed)


@KL.klocek
def odbicie(seed=7421):
    """Odbicie w szybie (300 × 210): uśmiech, przymknięte oczy i jasny kalkulator, wycięte z bladej bibuły."""
    k = (255, 226, 170)
    im = KL.sklej(300, 210, [(KL.E(92, 92, 62, 76), k, dict(edge=0, cien=0, kind="gladki")), (KL.P([(30, 82), (32, 26), (92, 2), (150, 20), (156, 60), (92, 40)]), (150, 110, 80), dict(edge=0, cien=0, kind="gladki")), (KL.R(190, 84, 274, 206), (250, 240, 210), dict(edge=1, cien=0, kind="gladki")), (KL.R(200, 94, 264, 122), (120, 150, 110), dict(cien=0))], seed)

    def rys(d):
        d.arc([48, 84, 136, 142], 18, 162, fill=(120, 60, 44, 255), width=9)
        for x in (66, 116):
            d.arc([x - 15, 70, x + 15, 96], 200, 340, fill=(80, 50, 44, 255), width=6)
        for c in range(3):
            for q in range(4):
                d.rectangle([201 + 22 * c, 132 + 18 * q, 217 + 22 * c, 144 + 18 * q], fill=(120, 90, 70, 255))
    return KL.warstwa(im, rys)


def scena(st, w, t, x0=-420, pal="79", lawka=True, pred=300, bez=None):
    """x0 — lewa krawędź wagonu w kadrze (kamera jedzie wzdłuż przez A.kadr); pred — prędkość krajobrazu."""
    pp = PAL[pal]
    W.niebo(st, "zmierzch" if pal == "79" else "szary", seed=7431, tint=(1.16, 1.0, 0.82) if pal == "79" else (1.0, 1.04, 1.12))
    if pal == "79":
        st.put(KL.spr("słońce", W.arkusz(160, 160, [(KL.E(80, 80, 76, 76), (255, 224, 150), dict(edge=2))], 7433)), 700 - 12 * t, 330, 0.442, h=130, anchor=(0.5, 0.5), shadow=None)
        st.put(W.J.glow(), 700 - 12 * t, 330, 0.443, w=1100, anchor=(0.5, 0.5), mode="add", alpha=0.5, shadow=None, tint=(1.0, 0.7, 0.36))
    for wa, (y, h, v, p_) in enumerate(((430, 190, 0.22, 0.446), (446, 200, 1.0, 0.462))):
        dl = 1600 * h / 300
        for k in range(-1, 5):
            x = (k * dl - (pred * v * t) % dl) - 500
            if -dl - 300 < x < 1700:
                st.put(KL.spr(f"świat {wa} {pal}", swiat(wa, pal == "89"), rim=0, crop=False, pad=0), x, y, p_, w=dl + 2, anchor=(0, 1.0), shadow=None)
    for k in range(3):  # słupy trakcji przelatują za szybą
        x = 1700 - ((t * pred * 2.6 + 760 * k) % 2280)
        st.put(KL.spr("słup trakcji", W.arkusz(16, 420, [(KL.R(3, 0, 13, 420), (84, 62, 58) if pal == "79" else (96, 104, 118), dict(edge=1))], 7435)), x, 480, 0.47, h=420, anchor=(0.5, 1.0), shadow=None)
    drz = 1.4 * math.sin(t * 11) * math.sin(t * 3.7)
    st.put(KL.spr("ściana wagonu", _sciana(), rim=0, crop=False, pad=0), x0, -30 + drz, W.P_SC, w=7 * OKN_KROK, anchor=(0, 0), shadow=None, tint=pp["ton"])
    W.podloga(st, KL.podloga(2800, 170, "wykladzina", LINO if pal == "79" else (120, 128, 138), KL.sh(LINO, 0.86) if pal == "79" else (108, 116, 128), seed=7437))
    if lawka:
        u = K.uk(st, t)
        u.put("ławka pod oknami", KL.spr("ławka długa", lawka_dluga(), rim=0, crop=False, pad=0), x0, Y_SIEDZ - 104 + drz, W.P_SC + 0.03, "dekoracja", w=7 * OKN_KROK, anchor=(0, 0), shadow=(0, -3, 7, 0.4), tint=pp["ton"])
    st.put(KL.spr("poręcz", W.arkusz(2940, 14, [(KL.R(0, 2, 2940, 12), (214, 214, 208), dict(edge=1))], 7439), rim=0), x0, 96 + drz, 0.85, w=2940, anchor=(0, 0.5), shadow=(2, 5, 5, 0.3))
    for i in range(18):
        if bez and bez[0] < x0 + 90 + 160 * i < bez[1]:  # tu wisi licznik
            continue
        st.put(KL.spr("uchwyt", uchwyt()), x0 + 90 + 160 * i, 98 + drz, 0.851, h=118, anchor=(0.5, 0.0), rot=7 * math.sin(t * 2.6 + i * 0.35), shadow=(2, 4, 5, 0.3), tint=pp["ton"])
    # smugi słońca wędrują po siedzeniach
    for k in range(5):
        x = 1500 - ((t * pred * 0.9 + 330 * k) % 1900)
        st.put(KL.spr("smuga słońca", KL.plama(260, 300, (255, 226, 160) if pal == "79" else (226, 236, 250))), x, 560, 0.856, w=230, anchor=(0.5, 0.5), mode="add", alpha=0.20, rot=18, shadow=None)
    W.rampa(st)


# ---------- 1979: urzędnik z kalkulatorem ----------

def s_auto_pociag(st, w, t, T):
    """PP, najazd: przedział o zachodzie, smugi światła jadą po siedzeniach, naprzeciwko Yokoia gazeta; na „businessman” gazeta opada o centymetr;
    na „playing” palec z powagą wciska klawisze; na „pocket calculator” w szybie odbija się kalkulator i uśmiech, Yokoi wychyla się i zerka."""
    t_b, t_p, t_c = sl("auto_pociag", "businessman"), sl("auto_pociag", "playing"), sl("auto_pociag", "pocket")
    A.kadr(st, t, T, "PP", na=A.tor(t, (0.0, (590, 446)), (t_b - 0.2, (640, 456)), (t_b + 0.4, (742, 482)), (t_c - 0.15, (740, 482)), (t_c + 0.3, (634, 430)), (T, (626, 424))), ruch_="stoi", seed=711, wejscie=(-60, 0, 0.8))
    W.zbliz(st, A.tor(t, (0.0, 1.22), (t_b - 0.2, 1.30), (t_b + 0.4, 1.78), (t_c - 0.15, 1.82), (t_c + 0.3, 1.36), (T, 1.44)))
    scena(st, w, t, x0=-500, lawka=False)
    drz = 1.6 * math.sin(t * 11) * math.sin(t * 3.7)
    Y_S = 604
    X_YO, X_UR = 366, 868
    for i, (x, sx) in enumerate(((X_YO - 14, 1.0), (X_UR + 14, -1.0))):
        W.deko(st, f"ławka {i}", lawka_bok(), x, W.STOPY - 6 + drz, h=286, p=W.P_LALKI - 0.012, anchor=(0.5, 1.0), sx=sx, napisy=False)
    # odbicie w szybie między nimi
    od = A.gladko(A.okno(t, t_c - 0.1, t_c + 0.22))
    if od > 0:
        st.put(KL.spr("odbicie w szybie", odbicie()), 640, 306 + drz, W.P_SC + 0.004, h=178, anchor=(0.5, 0.5), alpha=0.72 * od, shadow=None, tint=(1.2, 1.1, 0.95))
        st.put(W.J.glow(), 680, 320, W.P_SC + 0.005, w=520, anchor=(0.5, 0.5), mode="add", alpha=0.22 * od, shadow=None, tint=(1.0, 0.8, 0.5))
    wych = A.ruch(A.okno(t, t_c - 0.05, t_c + 0.35), 0.05, 0.08)
    K.lalka(st, t, "yokoi", "yokoi_garnitur", X_YO + 26 * wych, h=312, flip=1.0, wejscie=False, **W.siedzi_na("yokoi_garnitur", Y_S), przod=lambda s: s["punkt"](190, 420), tyl=8, mina=[(0.0, "neutral"), (t_p + 0.2, "zdziwienie"), (t_c + 0.4, "radosc")],
            lean=A.tor(t, (0, -4), (1.0, -3), (t_b, -2)) + 15 * wych, kiwa=A.tor(t, (0, 14), (0.7, 10), (t_b - 0.1, 8), (t_b + 0.2, -4), (t_c, -2), (T, 2)))
    # urzędnik: gazeta zasłania twarz, opada o centymetr, pod nią kalkulator na kolanie
    op = A.gladko(A.okno(t, t_b - 0.02, t_b + 0.25))
    GX, GY = X_UR - 40, 452 + 34 * op + drz
    wys = A.gladko(A.okno(t, t_p - 0.42, t_p - 0.08))  # kalkulator wysuwa się spod gazety
    KX, KY = X_UR - 66, 500 + 100 * wys + drz
    kl = max(0.0, math.sin((t - t_p) * 13)) * (t > t_p - 0.05)
    ur = K.lalka(st, t, "urzędnik", "dyrektor_2", X_UR, h=318, flip=-1.0, wejscie=False, **W.siedzi_na("dyrektor_2", Y_S, h=318), przod=W.dosieg((GX + 46, GY + 40)) if t < t_p - 0.3 else W.dosieg(A.tor(t, (t_p - 0.3, (GX + 46, GY + 40)), (t_p, (KX + 16, KY - 14)), (T, (KX + 16, KY - 14)))),
                 tyl=W.dosieg((GX + 30, GY + 52), "tyl"), mina=[(0.0, "neutral"), (t_c + 0.2, "radosc")], kiwa=A.tor(t, (0, 6), (t_b, 8), (t_p, 13), (T, 14)) + 2.0 * kl, lean=2, twarz_zakryta=True, glebia=0.0)
    W.rzecz(st, t, "gazeta", gazeta(0), GX, GY, 132, W.P_LALKI + 0.020, anchor=(0.5, 0.5), rot=-3 + 2 * math.sin(t * 2.2) - 5 * op, sx=0.92)
    if ur:
        W.rzecz(st, t, "kalkulator", kalkulator(), KX, KY + 3 * kl, 84, W.P_LALKI + (0.024 if wys > 0.9 else 0.018), anchor=(0.5, 0.5), rot=-14)
        if t > t_p - 0.15:
            hx, hy = ur["przod"]["dlon"]
            st.put(KL.spr("palec", W.arkusz(16, 34, [(KL.M(KL.R(3, 6, 13, 34), KL.E(8, 8, 5, 7)), (222, 178, 142), dict(edge=1))], 7441)), hx - 8, hy + 2 + 7 * kl, W.P_LALKI + 0.026, h=26, anchor=(0.5, 0.2), rot=150, shadow=(1, 2, 2, 0.3))
    W.swiatlo(st, w, t, dim=1.02, extra=PAL["79"]["sw"])


# ---------- 1980: cały wagon gra ----------

PASAZ = (("dyrektor_1", 0.98), ("dyrektor_3", 1.0), ("dyrektor_5", 0.97), ("gosc", 1.02), ("dyrektor_4", 1.0), ("urzednik", 0.98), ("dyrektor_2", 1.0))


def pasazer(st, t, i, key, x, sk, t_opad, y_s=Y_SIEDZ, gra="gra", mina_po="radosc", h=300, gaz=True, pal="79", kol=0):
    """Pasażer na długiej ławce, przodem do nas: rozłożona gazeta przed twarzą, od t_opad gazeta opada na kolana i widać grę w dłoniach."""
    op = A.ruch(A.okno(t, t_opad, t_opad + 0.26), 0.0, 0.10) if gaz else 1.0
    drz = 1.4 * math.sin(t * 11) * math.sin(t * 3.7)
    hh = h * sk
    nr = f"pasażer {i}"
    fl = -1.0 if i % 2 else 1.0
    pst = 3.0 * max(0.0, math.sin(t * (9 + i % 3) + i)) * (op > 0.9)
    k = W.siedzi_na(key, y_s, h=hh)
    chw = lambda dx, dy: (lambda s: (s["punkt"](150, 300)[0] + dx, s["punkt"](150, 300)[1] + dy))  # noqa: E731
    trz = 1 - op
    szk = K.lalka(st, t, nr, key, x, h=hh, flip=fl, wejscie=False, glebia=-0.02, **k, twarz_zakryta=op < 0.95 or (gaz and i < 2),  # dwaj pierwsi opuszczają gazety już poza kadrem
                  przod=W.dosieg(chw(fl * (24 + 38 * trz), 2 - 46 * trz + pst)), tyl=W.dosieg(chw(-fl * (24 + 38 * trz), 2 - 46 * trz - pst), "tyl"),
                  mina=[(0.0, "neutral"), (t_opad + 0.1, mina_po)], kiwa=A.tor(t, (0, 4), (t_opad, 4), (t_opad + 0.2, 15)) + 1.5 * math.sin(t * 3 + i), lean=1.5 * math.sin(t * 2.2 + i * 1.3))
    if not szk:
        return None
    cx, cy = szk["punkt"](150, 300)
    p = szk["p"]
    if op > 0.02:
        if gra == "gra":
            img, gh = tyl_gry(), 50
        else:
            img, gh = klocek_plecami(), 90  # plecami do nas: ekran świeci na twarz
        W.rzecz(st, t, f"gra {i}", img, cx, cy + 2 + 0.5 * pst, gh * sk, p + 0.004, anchor=(0.5, 0.5), rot=3 * math.sin(t * 5 + i))
    if gaz and op < 1.0 or gaz:
        W.rzecz(st, t, f"gazeta {i}", gazeta(i % 3), x + 2 * math.sin(t * 2 + i), cy - 58 * trz + 98 * op + drz, 142 * sk * (1 - 0.0 * op), p + (0.006 if op < 0.98 else 0.003), anchor=(0.5, 0.5), rot=2.5 * math.sin(t * 1.9 + i) * trz + (-1) ** i * 4 * op, sy=1 - 0.52 * op)
    return szk


@KL.klocek
def klocek_plecami(seed=7449):
    """Szary klocek od tyłu, gdy gra ktoś naprzeciw nas (96 × 150): gruby korpus, wystający kartridż, żebra uchwytu, klapka baterii, śruby;
    po brzegach zielonkawa poświata ekranu, którego nie widać."""
    k = (138, 140, 150)
    parts = [(KL.R(22, 0, 74, 40), (84, 86, 98), dict(edge=2)), (KL.R(30, 5, 66, 12), (112, 114, 126), dict(cien=0)),
             (KL.M(KL.R(3, 14, 93, 140), KL.R(9, 10, 87, 148)), (206, 232, 150), dict(edge=0, cien=0, kind="gladki")),
             (KL.M(KL.R(6, 18, 90, 138), KL.R(12, 14, 84, 145)), k, dict(edge=2, shade=0.26, kind="gladki")),
             (KL.R(24, 14, 72, 44), KL.sh(k, 0.72), dict(edge=1)), (KL.R(30, 14, 66, 36), (84, 86, 98), dict(cien=0)),
             *[(KL.R(16, 54 + 8 * i, 80, 58 + 8 * i), KL.sh(k, 0.62), dict(cien=0)) for i in range(3)],
             (KL.R(18, 84, 78, 134), KL.sh(k, 0.80), dict(edge=1, kind="gladki")), (KL.P([(40, 90), (56, 90), (48, 99)]), KL.sh(k, 0.5), dict(cien=0)),
             *[(KL.E(x, y, 3.4, 3.4), (46, 46, 54), dict(cien=0)) for x in (13, 83) for y in (26, 128)]]
    return KL.sklej(96, 150, parts, seed)


@KL.klocek
def tyl_gry(seed=7443):
    """Kieszonkowa gra od tyłu (ekranem od nas): blaszana płytka z nóżką i śrubkami, jasna obwódka odbitego światła."""
    return KL.sklej(120, 74, [(KL.M(KL.R(6, 2, 114, 72), KL.R(2, 8, 118, 66)), (168, 52, 48), dict(edge=2, shade=0.12)), (KL.R(26, 12, 94, 62), (226, 186, 110), dict(edge=1)), (KL.L([(40, 52), (60, 24), (80, 52)], 4), (120, 116, 110)), *[(KL.E(x, y, 3, 3), (90, 88, 86)) for x in (12, 108) for y in (12, 62)]], seed)


def s_auto_gra(st, w, t, T):
    """PP, jazda wzdłuż ławki, zawieszka 1980: rząd rozłożonych gazet; na „Game and Watch” pierwsza opada — urzędnik gra na kieszonkowej grze (podpis);
    na „something to hide” opadają następne; na „newspapers” konduktor kasuje bilet bez patrzenia, bo też gra."""
    t_g, t_s, t_n = sl("auto_gra", "Game"), sl("auto_gra", "something"), sl("auto_gra", "newspapers")
    KROK = 168
    xs = [80 + KROK * i for i in range(9)]
    A.kadr(st, t, T, "PP", na=A.tor(t, (-0.3, (330, 452)), (t_g - 0.1, (520, 456)), (t_g + 0.4, (560, 458)), (t_s, (700, 452)), (t_n - 0.2, (1010, 446)), (T, (1090, 446))), ruch_="stoi", seed=712)
    W.zbliz(st, A.tor(t, (0.0, 1.24), (t_g - 0.1, 1.20), (t_g + 0.3, 1.32), (t_s - 0.1, 1.26), (t_s + 0.6, 1.06), (t_n, 1.14), (T, 1.24)))
    scena(st, w, t, x0=-520)
    kolej = {3: t_g - 0.04}
    for n, i in enumerate((4, 5, 2, 6, 1, 0)):
        kolej[i] = t_s - 0.06 + 0.15 * n
    for i, x in enumerate(xs[:7]):
        key, sk = PASAZ[i]
        s = pasazer(st, t, i, key, x, sk, kolej[i], mina_po=("radosc", "zdziwienie", "radosc", "radosc", "zlosc", "radosc", "zdziwienie")[i])
        if i == 6 and s and t > t_n - 0.9:  # ostatni podaje bilet, nie odrywając wzroku od gry
            pass
    # konduktor: wchodzi z prawej, w lewej dłoni gra, w prawej kasownik; ostatni pasażer wyciąga bilet
    wej = A.gladko(A.okno(t, t_n - 1.15, t_n - 0.25))
    if wej > 0:
        X_K = 1560 - 300 * wej
        krok = (1 - wej) * 6 * abs(math.sin(t * 8))
        kas = max(0.0, 1 - abs(t - t_n - 0.02) / 0.10) + max(0.0, 1 - abs(t - t_n - 0.42) / 0.10)
        BIL = (1160, 516)
        szk = K.lalka(st, t, "konduktor", "konduktor", X_K, h=322, flip=-1.0, wejscie=False, hop=krok, przod=W.dosieg((BIL[0] + 28, BIL[1] + 4)) if t > t_n - 0.42 else 30, tyl=W.dosieg(lambda s: (s["punkt"](150, 296)[0] - 18, s["punkt"](150, 296)[1]), "tyl"),
                      mina="radosc", kiwa=15 + 1.5 * math.sin(t * 5), lean=1)
        if szk:
            hx, hy = szk["tyl"]["dlon"]
            W.rzecz(st, t, "gra konduktora", tyl_gry(), hx - 8, hy - 4, 48, szk["p"] + 0.006, anchor=(0.5, 0.5), rot=-6)
            kx, ky = szk["przod"]["dlon"]
            W.rzecz(st, t, "kasownik", kasownik(kas > 0.4), kx - 8, ky, 40, szk["p"] + 0.007, anchor=(0.72, 0.5), rot=-4)
            if t > t_n - 0.55:
                W.rzecz(st, t, "bilet", bilet(t > t_n + 0.02), BIL[0] - 6, BIL[1] + 2, 34, szk["p"] + 0.005, anchor=(0.5, 0.5), rot=4)
                W.SW.iskry(st, t, t_n + 0.02, BIL[0], BIL[1], p=szk["p"] + 0.008, seed=9)
    W.zawieszka_czas(st, t, "1980", 0.0, 1.5, x=330, y=196)
    W.podpis(st, t, "GAME & WATCH", 580, 196, t_g + 0.05, 1.7)
    W.swiatlo(st, w, t, dim=1.02, extra=PAL["79"]["sw"])


@KL.klocek
def kasownik(zacisk=False, seed=7445):
    k = (180, 184, 190)
    dy = 3 if zacisk else 9
    return KL.sklej(90, 50, [(KL.P([(6, 25 - dy), (40, 14), (86, 6), (86, 16), (40, 26)]), k, dict(edge=1)), (KL.P([(6, 25 + dy), (40, 36), (86, 44), (86, 34), (40, 24)]), KL.sh(k, 0.85), dict(edge=1)), (KL.E(40, 25, 5, 5), (90, 90, 96))], seed + zacisk)


@KL.klocek
def bilet(dziurka=False, seed=7447):
    return KL.sklej(64, 34, [(KL.R(2, 2, 62, 32), (246, 214, 150), dict(edge=1)), (KL.R(8, 8, 40, 12), (150, 90, 60)), (KL.R(8, 18, 34, 22), (150, 90, 60))] + ([(KL.E(52, 17, 5, 5), (60, 40, 36), dict(cien=0))] if dziurka else []), seed + dziurka)


# ---------- 1989: szare klocki ----------

@KL.klocek
def licznik(tekst="99,999,999", seed=7451):
    """Licznik nad drzwiami wagonu (520 × 96): ciemna tablica z klapkami, cyfry jasne."""
    im = KL.sklej(520, 96, [(KL.R(0, 0, 520, 96), (126, 132, 142), dict(edge=2)), (KL.R(8, 8, 512, 88), (32, 34, 42), dict(edge=1)), *[(KL.R(14 + 45 * i, 14, 55 + 45 * i, 82), (50, 52, 62), dict(edge=1)) for i in range(11)]], seed)

    def rys(d):
        n = len(tekst)
        for i, c in enumerate(tekst):
            x = 14 + 45 * (i + (11 - n)) + 20.5
            d.text((x, 48), c, font=KL.font(56, 800), fill=(236, 240, 226, 255), anchor="mm")
        d.line([(14, 48), (508, 48)], fill=(20, 22, 28, 200), width=2)
        KL.napis(d, (-900, -900), "", 10, (0, 0, 0)) if False else None
    return KL.warstwa(im, rys)


@KL.klocek
def drzwi_wagonu(seed=7453):
    """Drzwi międzywagonowe (250 × 470) z szybą."""
    return KL.sklej(250, 470, [(KL.R(0, 0, 250, 470), (150, 158, 168), dict(edge=2)), (KL.R(14, 14, 236, 470), (186, 194, 202), dict(edge=2, shade=0.08)), (KL.R(50, 50, 200, 230), (110, 130, 150), dict(edge=2, kind="gladki")), (KL.R(196, 262, 214, 312), (90, 96, 106), dict(edge=1))], seed)


def s_gb_sto(st, w, t, T):
    """PO, panorama w prawo: ten sam wagon, srebrne światło; dzieci, babcia i mnich grają na szarych klockach; na „grey one won” tęczowy rywal gaśnie;
    na „the family” jego właściciel odkłada go na ławkę i przysiada się do sąsiada; na „hundred million” licznik nad drzwiami przeskakuje na 100,000,000."""
    t_w, t_f, t_h = sl("gb_sto", "grey"), sl("gb_sto", "family"), sl("gb_sto", "hundred")
    A.kadr(st, t, T, "PO", na=A.tor(t, (-0.3, (470, 440)), (t_w + 0.5, (590, 440)), (t_f, (660, 436)), (t_h - 0.35, (770, 416)), (t_h + 0.15, (840, 396)), (T, (850, 392))), ruch_="stoi", seed=713, wstrzas=[(t_h + 0.12, 5)])
    W.zbliz(st, A.tor(t, (0.0, 1.24), (t_w + 0.5, 1.28), (t_f, 1.24), (t_h - 0.35, 1.16), (t_h + 0.15, 1.14), (T, 1.20)))
    scena(st, w, t, x0=-520, pal="89", pred=340, bez=(820, 1420))
    # drzwi na końcu wagonu z licznikiem
    X_D = 1216
    W.deko(st, "drzwi wagonu", drzwi_wagonu(), X_D, W.POD_Y + 40, h=430, p=W.P_SC + 0.034, anchor=(0.5, 1.0), napisy=False)
    prz = A.okno(t, t_h - 0.05, t_h + 0.22)
    wl = A.okno(t, t_h - 1.0, t_h - 0.8)  # klapki puste, dopóki licznik nie jest cały w kadrze (inaczej widać urwane 99,99)
    stan = ("" if wl < 0.5 else "99,999,999") if prz < 0.5 else "100,000,000"
    W.deko(st, "licznik nad drzwiami", licznik(stan), 1080, 168, w=420, p=W.P_SC + 0.036, anchor=(0.5, 0.5), sy=max(0.12, abs(1 - 2 * prz)) if 0 < prz < 1 else max(0.12, abs(1 - 2 * wl)) if 0 < wl < 1 else 1.0, napisy=False)
    if t > t_h + 0.1:
        K.uk(st, t).napis("licznik nad drzwiami", (0.03, 0.12, 0.97, 0.88), "100,000,000")
        W.SW.iskry(st, t, t_h + 0.12, 940, 160, p=W.P_SC + 0.04, seed=3)
        W.SW.iskry(st, t, t_h + 0.2, 1220, 170, p=W.P_SC + 0.04, seed=5)
    LUD = (("dziecko_1", 50, 0.74), ("babcia", 184, 0.96), ("dziewczynka", 312, 0.74), ("mnich", 440, 1.0), ("dziecko_3", 566, 0.74))
    for i, (key, x, sk) in enumerate(LUD):
        pasazer(st, t, i, key, x, sk, -9.0, gra="klocek", gaz=False, mina_po="radosc" if i != 3 else "zdziwienie", pal="89")
        bx = x
        st.put(W.J.glow(), bx, Y_SIEDZ - 150 * sk, W.P_LALKI + 0.004, w=230, anchor=(0.5, 0.5), mode="add", alpha=0.42 + 0.05 * math.sin(t * 9 + i * 2), shadow=None, tint=(0.8, 0.95, 0.66))
    # właściciel tęczowego rywala: ekran gaśnie, zagląda, wstaje i przysiada się do sąsiada
    X_A, X_B = 850, 704
    ga = t >= t_w + 0.12
    mig = ga and not (t_w + 0.22 < t < t_w + 0.3)
    prze = A.okno(t, t_f - 0.05, t_f + 0.75)
    xg = X_A + (X_B - X_A) * A.gladko(prze)
    skok = 54 * math.sin(math.pi * prze)
    key = "chlopak"
    k = W.siedzi_na(key, Y_SIEDZ, h=304)
    k["y"] -= skok
    if k.get("nogi"):
        k["nogi"] -= skok * 0.4
    chw = lambda dx, dy: (lambda s: (s["punkt"](150, 300)[0] + dx, s["punkt"](150, 300)[1] + dy))  # noqa: E731
    potrz = 7 * math.sin(t * 22) * (t_w + 0.5 < t < t_f - 0.3)
    szk = K.lalka(st, t, "chłopak z tęczą", key, xg, h=304, flip=-1.0, wejscie=False, glebia=-0.018, **k, przod=W.dosieg(chw(-40, 6 + potrz)), tyl=W.dosieg(chw(34, 8 + potrz), "tyl"), mina=[(0.0, "radosc"), (t_w + 0.3, "zdziwienie"), (t_w + 1.0, "zlosc"), (t_f + 0.7, "radosc")],
                  lean=A.tor(t, (0, 0), (t_f - 0.1, -3), (t_f + 0.7, -9), (T, -10)), kiwa=A.tor(t, (0, 14), (t_w + 0.2, 16), (t_f - 0.3, 10), (t_f, -4), (t_f + 0.8, 14), (T, 12)))
    if szk:
        cx, cy = szk["punkt"](150, 300)
        # zgaszony rywal zostaje na jego miejscu, cały w kadrze: odkłada go na ławkę, zanim się przysiądzie
        odl = A.gladko(A.okno(t, t_f - 0.42, t_f - 0.08))
        rx, ry = W.mix((cx - 2, cy + 6 + potrz), (X_A + 64, Y_SIEDZ - 27), odl)
        W.rzecz(st, t, "tęczowy rywal", W.tecza_klocek(swieci=not mig), rx, ry - 20 * math.sin(math.pi * odl), 58, szk["p"] + 0.004 - 0.0045 * (odl > 0.6), anchor=(0.5, 0.5), rot=(2 * math.sin(t * 4) + potrz) * (1 - odl) - 4 * odl)
        if not mig:
            st.put(W.J.glow(), cx, cy - 50, szk["p"] + 0.005, w=300, anchor=(0.5, 0.5), mode="add", alpha=0.4, shadow=None, tint=(1.0, 0.7, 0.9))
        elif t < t_w + 0.9:
            W.para(st, t, cx, cy - 20, szk["p"] + 0.006, n=3, wys=70, szer=14, okres=0.9, h=20, alpha=0.6, seed=3, tint=(0.7, 0.7, 0.75))
    W.swiatlo(st, w, t, dim=1.0, extra=PAL["89"]["sw"])
