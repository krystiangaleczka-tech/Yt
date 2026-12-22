"""Miejsce: magazyn w Ameryce, 1981 (PLAN_MIEJSC: magazyn; prolog i akt 5).

Znak rozpoznawczy: rzędy automatów stojących tyłem do nas po sam horyzont i dźwignia światła na stalowym słupie.
Paleta: granat i zimna stal; światło zapala się rząd po rzędzie. Perspektywa jest prawdziwa: każdy rząd leży na własnym
planie, a stopy, wysokość i lampy rzędu wynikają z planu (`y_pod`), więc jazda kamery rozsuwa rzędy.
Ujęcia: zap_3 (PO: rzędy na nitkach gasną w głąb), b_magazyn (PO: Arakawa szarpie dźwignię, dwa tysiące automatów),
usa_telefon (Z: ukłony do telefonu, kabel w prawo).
"""
import math
import random

from PIL import Image

import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "magazyn"
STAL, GRANAT, BETON = (78, 90, 108), (34, 44, 66), (120, 124, 128)
HORYZONT = 210.0
RZEDY = (0.62, 0.50, 0.40, 0.32, 0.255, 0.20, 0.155)  # plany rzędów, od najbliższego
ALEJKA, ALEJKA_SZ = 300.0, 230.0  # środek i szerokość alejki (świat: x kadru = 640 + X · p)
P_TYL = 0.13  # tylna ściana z bramą
SLUP_X, P_SLUP = 424, 0.775  # stalowy słup z dźwignią
DZWIGNIA = (SLUP_X, 500)  # oś dźwigni
DZW_L = 56  # długość rączki
X_ARA = 308  # Arakawa przy słupie
NOC = (0.17, 0.22, 0.36)  # barwa papieru, na który nie świeci lampa
JASNO = (0.96, 1.0, 1.06)


def y_pod(p):
    """Linia podłogi na planie p (kadr wzorcowy); na planie lalek wypada linia stóp 708."""
    return HORYZONT + (W.STOPY - HORYZONT) / 0.81 * p


def _mix3(a, b, k):
    return tuple(a[i] + (b[i] - a[i]) * k for i in range(3))


@KL.klocek
def rzad(i, folia=True, w=2200, seed=5327):
    """Rząd automatów tyłem (arkusz w × wysokość): kopie pięciu wariantów z drobnymi różnicami i alejką po środku.
    Z obu stron alejki widać bok od jej strony (perspektywa), więc prawa połowa jest lustrzana. Arkusz jest pamiętany pod
    kodem tej funkcji: po zmianie W.automat_tyl trzeba podnieść `seed`, inaczej zostają stare automaty."""
    p = RZEDY[i]
    sk = 1.5 if i == 0 else 1.25
    h = int(413 * p * sk)
    b = int(h * W.AUT_W / W.AUT_H)
    im = Image.new("RGBA", (int(w * sk), h + 8), (0, 0, 0, 0))
    r = random.Random(seed + i)
    kopie = [W.automat_tyl(v, folia).resize((b, h), Image.LANCZOS) for v in range(5)]
    lustro = [k.transpose(Image.FLIP_LEFT_RIGHT) for k in kopie]
    srodek = (w / 2 + ALEJKA * p) * sk
    pol = ALEJKA_SZ * p * sk / 2
    x = srodek + pol
    ost = -1
    while x < im.size[0]:
        v = r.choice([n for n in range(5) if n != ost])
        im.alpha_composite(lustro[v], (int(x), 8 - r.randint(0, 6)))
        ost, x = v, x + b * r.uniform(1.03, 1.1)
    x = srodek - pol - b
    while x > -b:
        v = r.choice([n for n in range(5) if n != ost])
        if x >= 0:
            im.alpha_composite(kopie[v], (int(x), 8 - r.randint(0, 6)))
        else:
            cz = kopie[v].crop((int(-x), 0, b, h))
            im.alpha_composite(cz, (0, 8 - r.randint(0, 6)))
        ost, x = v, x - b * r.uniform(1.03, 1.1)
    return im


@KL.klocek
def belka(i, w=2200, seed=5311):
    """Dźwigar kratownicy nad rzędem z lampami na drążkach (arkusz w × 190·skala)."""
    p = RZEDY[i]
    sk = max(0.32, p / 0.62)
    h = int(210 * sk)
    st_ = KL.mix(STAL, GRANAT, 0.35)
    parts = [(KL.R(0, 0, w, 14 * sk), st_, dict(edge=1)), (KL.R(0, 66 * sk, w, 78 * sk), st_, dict(edge=1))]
    kr = 90 * sk
    x = 0.0
    n = 0
    while x < w:
        a, b_ = (12 * sk, 68 * sk) if n % 2 else (68 * sk, 12 * sk)
        parts.append((KL.L([(x, a), (x + kr, b_)], 7 * sk), KL.sh(st_, 0.85), dict(cien=0.25)))
        x, n = x + kr, n + 1
    for xl in lampy_x(i, w):
        parts += [(KL.R(xl - 2 * sk, 78 * sk, xl + 2 * sk, 150 * sk), (40, 42, 48)),
                  (KL.P([(xl - 13 * sk, 148 * sk), (xl + 13 * sk, 148 * sk), (xl + 48 * sk, 188 * sk), (xl - 48 * sk, 188 * sk)]), (64, 92, 90), dict(edge=1)),
                  (KL.E(xl, 189 * sk, 36 * sk, 8 * sk), (252, 246, 222), dict(kind="gladki", cien=0))]
    return KL.sklej(w, h, parts, seed + i)


def lampy_x(i, w=2200):
    p = RZEDY[i]
    krok = 520 * p
    n = int(w / krok) + 1
    faza = (0.5 + 0.37 * i) % 1.0  # lampy sąsiednich rzędów mijają się, żeby snopy nie sumowały się w jedną białą plamę
    return [x for x in (w / 2 + ALEJKA * p + (j + faza) * krok for j in range(-n - 1, n + 1)) if 0 < x < w]


@KL.klocek
def swiatla(i, w=2200):
    """Snopy wszystkich lamp rzędu na jednym arkuszu (do mode="add")."""
    p = RZEDY[i]
    sk = max(0.32, p / 0.62)
    h = int((y_pod(p) - (HORYZONT - 330 * p) - 180 * sk) * 0.5)
    im = Image.new("RGBA", (w // 2, h), (0, 0, 0, 0))
    sn = KL.snop(int(230 * sk), h, (214, 232, 255), gora=0.2)
    for xl in lampy_x(i, w):
        im.alpha_composite(sn, (max(0, int(xl / 2 - sn.size[0] / 2)), 0))
    return im


@KL.klocek
def pas_podlogi(i, w=2200, seed=5321):
    """Pas betonu od linii rzędu i ku nam (do następnego planu) z fugami zbiegającymi się w głębi."""
    p = RZEDY[i]
    p0 = RZEDY[i - 1] if i else 0.90
    h = int(y_pod(p0) - y_pod(p)) + 16
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), BETON, dict(kind="gladki", contrast=0.5))], seed + i)

    def rys(d):
        cx = w / 2
        for X in range(-3600, 3601, 300):
            d.line([(cx + X * p, 0), (cx + X * p0, h)], fill=(70, 74, 82, 120), width=2)
        d.line([(0, 2), (w, 2)], fill=(70, 74, 82, 110), width=2)
        # żółte linie alejki
        for s in (-1, 1):
            X = ALEJKA + s * (ALEJKA_SZ / 2 - 8)
            d.line([(cx + X * p, 0), (cx + X * p0, h)], fill=(214, 176, 60, 170), width=max(2, int(9 * p)))
    return KL.warstwa(im, rys)


@KL.klocek
def tyl_hali(seed=5331):
    """Tylna ściana hali z blachy falistej (arkusz 1700 × 420) z bramą w osi alejki."""
    im = KL.sciana(1700, 420, KL.mix(STAL, GRANAT, 0.3), wzor="blacha", seed=seed)
    g = KL.sklej(66, 74, [(KL.R(0, 0, 66, 74), (54, 62, 76), dict(edge=1)), (KL.R(6, 6, 60, 74), (104, 116, 130))], seed)
    im.alpha_composite(g, (850 + int(ALEJKA * P_TYL) - 33, 420 - 74))
    return im


@KL.klocek
def slup(seed=5341):
    """Stalowy słup hali (dwuteownik, arkusz 64 × 820) z nitami i żółto-czarnym pasem ostrzegawczym u dołu."""
    k = (92, 104, 120)
    parts = [(KL.R(16, 0, 48, 820), KL.sh(k, 0.78)), (KL.R(4, 0, 20, 820), k, dict(edge=1)), (KL.R(44, 0, 60, 820), KL.sh(k, 0.92), dict(edge=1))]
    parts.append((KL.R(2, 700, 62, 790), (214, 176, 60), dict(edge=1)))
    for y in range(690, 800, 36):
        parts.append((KL.P([(2, y + 30), (62, y), (62, y + 16), (2, y + 46)]), (40, 40, 44), dict(cien=0)))
    im = KL.sklej(64, 820, parts, seed)

    def rys(d):
        for y in range(16, 690, 44):
            for x in (12, 52):
                d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(56, 64, 78, 230))
    return KL.warstwa(im, rys)


@KL.klocek
def skrzynka_dzwigni(seed=5343):
    """Skrzynka wyłącznika światła (arkusz 120 × 190): blacha, prowadnica dźwigni, tabliczka LIGHTS."""
    parts = [(KL.R(4, 4, 116, 186), (148, 156, 160), dict(edge=2, shade=0.15)), (KL.R(16, 52, 104, 174), (118, 126, 132), dict(edge=1)),
             (KL.R(52, 62, 68, 164), (44, 46, 52), dict(cien=0.2)), (KL.R(14, 14, 106, 44), (196, 58, 48), dict(edge=1))]
    im = KL.sklej(120, 190, parts, seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (60, 29), "LIGHTS", 21, (250, 242, 226), waga=900))


@KL.klocek
def raczka(seed=5345):
    """Rączka dźwigni (arkusz 40 × 130, oś w (20, 118)): stalowe ramię i czerwona kula."""
    return KL.sklej(40, 130, [(KL.R(14, 22, 26, 124), (196, 200, 204), dict(edge=1)), (KL.E(20, 118, 11, 11), (90, 96, 104), dict(edge=1)),
                              (KL.E(20, 18, 16, 16), (206, 54, 44), dict(edge=2))], seed)


def koniec_raczki(kat):
    """Kula dźwigni w kadrze przy kącie `kat` (0 — do góry, −90 — poziomo w lewo, ku Arakawie)."""
    a = math.radians(kat)
    return DZWIGNIA[0] + DZW_L * math.sin(a), DZWIGNIA[1] - DZW_L * math.cos(a)


def scena(st, w, t, sw=(0.0,) * 7, przod_sw=0.0, dzw=-24.0, rzedy=True, folia=True, wob=0.0, slup_=True, rampa=True):
    """Magazyn: tylna ściana, rzędy automatów z lampami (sw — światło nad rzędem 0..1, od najbliższego), betonowa podłoga,
    słup z dźwignią (dzw — kąt rączki). przod_sw — światło na podłodze przy lalkach; wob — kołysanie rzędów na nitkach."""
    st.put(KL.spr("ciemność hali", W.arkusz(200, 120, [(KL.R(0, 0, 200, 120), (22, 28, 44), dict(kind="gladki", contrast=0.2, cien=0))], 5350), rim=0,
                  crop=False, pad=0), 640, 340, 0.10, w=2600, anchor=(0.5, 0.5), shadow=None)
    gl = max(sw[-1], 0.0)
    st.put(KL.spr("tył hali", tyl_hali(), rim=0, crop=False, pad=0), 640, y_pod(P_TYL) + 2, P_TYL, w=1700, anchor=(0.5, 1.0), shadow=None,
           tint=_mix3((0.2, 0.25, 0.4), (0.62, 0.7, 0.84), gl), blur=0.6)
    for i in reversed(range(len(RZEDY))):
        p, s = RZEDY[i], sw[i]
        dal = 0.78 + 0.22 * (p / RZEDY[0])  # dalsze rzędy trochę bledsze i ciemniejsze
        zgas = tuple(c * (0.8 + 0.2 * dal) for c in NOC)
        ton = _mix3(zgas, tuple(c * dal for c in JASNO), s)
        st.put(KL.spr(f"podłoga {i}", pas_podlogi(i), rim=0, crop=False, pad=0), 640, y_pod(p) - 2, p - 0.004, w=2200, anchor=(0.5, 0.0),
               shadow=None, tint=_mix3(ton, tuple(c * 0.9 for c in ton), 0.5), blur=0)
        ybelki = HORYZONT - 330 * p
        spr = KL.spr(f"belka {i}", belka(i), rim=1, crop=False, pad=0)
        st.put(spr, 640, ybelki, p + 0.002, w=2200, anchor=(0.5, 0.0), shadow=None, tint=_mix3((0.24, 0.3, 0.46), (1.0, 1.0, 1.0), s))
        if rzedy:
            rot = wob * (0.7 * math.sin(t * 3.1 + i * 1.3) + 0.3 * math.sin(t * 5.3 + i))
            dy = wob * 5 * p * math.sin(t * 4.0 + i * 0.9)
            if wob > 0:
                for x in (180 + 60 * i, 640 + 14 * i, 1100 - 50 * i):
                    st.line([(x, -260), (x, y_pod(p) - 413 * p + 6 + dy)], p - 0.0005, width=1.0, color=(150, 150, 160), alpha=0.5)
            K.uk(st, t).put(f"rząd automatów {i + 1}", KL.spr(f"rząd {i}", rzad(i, folia), rim=1, crop=False, pad=0), 640, y_pod(p) + 4 + dy, p,
                            "dekoracja", w=2200, anchor=(0.5, 1.0), rot=rot, tint=ton, shadow=(4, 5, 6, 0.5))
        if s > 0.01:
            sk = max(0.32, p / 0.62)
            st.put(KL.spr(f"snopy {i}", swiatla(i), rim=0, crop=False, pad=0), 640, ybelki + 186 * sk, p + 0.003, w=2200, anchor=(0.5, 0.0),
                   mode="add", alpha=0.30 * s * (p / 0.62) ** 0.8, shadow=None)
    if slup_:
        ton = _mix3((0.34, 0.4, 0.56), (1.0, 1.0, 1.02), przod_sw)
        st.put(KL.spr("słup", slup(), rim=2, crop=False, pad=0), SLUP_X, 712, P_SLUP, h=820, anchor=(0.5, 1.0), tint=ton)
        W.rzecz(st, t, "skrzynka dźwigni", skrzynka_dzwigni(), *DZWIGNIA, 150, P_SLUP + 0.004, anchor=(0.5, 118 / 190), tint=ton)
        W.rzecz(st, t, "dźwignia światła", raczka(), *DZWIGNIA, DZW_L * 130 / 100, P_SLUP + 0.008, anchor=(0.5, 118 / 130), rot=dzw, tint=ton)
    if rampa:
        W.rampa(st)


def _ton_lalki(k):
    return _mix3((0.42, 0.48, 0.66), (1.0, 1.0, 1.0), k)


def s_zap_3(st, w, t, T):
    """PO, odjazd (pierwsza klatka filmu): rzędy automatów kołyszą się na nitkach w ciemnym magazynie, światło gaśnie od
    przodu w głąb; 1,1 s gaśnie ostatni rząd i kamera drga (uderzenie)."""
    t_h = 1.1
    A.kadr(st, t, T, "PO", na=(690, 372), ruch_="odjazd", seed=530, wstrzas=[(t_h, 7)], wejscie=(-60, 0, 0.9))
    n = len(RZEDY)
    sw = []
    for i in range(n):
        gas = 0.12 + (t_h - 0.12) * i / (n - 1)
        blysk = 0.25 * A.puls(t, gas - 0.1, 0.04, 0.02, 0.05)
        sw.append(max(0.0, 1.0 - A.okno(t, gas - 0.05, gas + 0.05)) + blysk)
    scena(st, w, t, sw, przod_sw=0.0, wob=0.55, slup_=False)
    K.uk(st, t).widac("rząd automatów 1", 0.5)
    W.swiatlo(st, w, t, dim=1.0, extra=(0.98, 1.0, 1.05))


def s_b_magazyn(st, w, t, T):
    """PO, odjazd: Arakawa jest od pierwszej klatki w pół ruchu i szarpie dźwignię w dół; zawieszka AMERICA, 1981 i podpis
    MINORU ARAKAWA; na „nearly two thousand” lampy zapalają się rząd po rzędzie, kamera odjeżdża i odsłania automaty po
    horyzont; na „brand-new” drugie szarpnięcie, rzędy mrugają; na „dead” gaśnie od głębi ku nam, ostatni automat gaśnie
    tuż przy jego nosie."""
    t_n, t_b, t_d = sl("b_magazyn", "nearly"), sl("b_magazyn", "brand"), sl("b_magazyn", "dead")
    A.kadr(st, t, T, "PB", na=(430, 500), do=(640, 366), typ_do="PO", ruch_="przejazd", od=0.55, przez=t_n + 1.0 - 0.55, seed=531,
           wstrzas=[(t_b + 0.16, 4)])
    # dźwignia: 0 s w pół drogi w dół; wraca i drugi raz w dół na „brand-new”; na „dead” sama odskakuje w górę
    kat = A.tor(t, (-0.12, -34), (0.34, -154), (t_b - 0.45, -154), (t_b - 0.1, -30), (t_b + 0.16, -156), (t_d - 0.12, -156), (t_d + 0.1, -26))
    n = len(RZEDY)
    gas0, gas1 = t_d + 0.05, T - 0.75
    sw = []
    for i in range(n):
        on = t_n - 0.1 + 0.17 * i
        s = A.okno(t, on, on + 0.07) * (0.72 + 0.28 * A.okno(t, on + 0.12, on + 0.2))
        mr = A.okno(t, t_b - 0.3, t_b - 0.25) * (1 - A.okno(t, t_b + 0.42, t_b + 0.5))  # przy drugim szarpnięciu wszystko mruga
        s *= 1 - mr * (0.6 if math.sin(t * 30 + i * 1.7) > 0 else 0.1)
        off = gas0 + (gas1 - gas0) * (n - 1 - i) / n
        s *= 1 - A.okno(t, off, off + 0.05)
        sw.append(s)
    przod = A.okno(t, 0.36, 0.44) * (1 - A.okno(t, gas1, gas1 + 0.05))
    scena(st, w, t, sw, przod_sw=przod, dzw=kat)
    ton = _ton_lalki(przod)
    u = K.uk(st, t)
    # ostatni automat: tuż za słupem, przy nosie Arakawy
    W.rzecz(st, t, "automat przy słupie", W.automat_tyl(1, True, sk=1.5), 562, 714, 338, W.P_LALKI - 0.02, tint=ton)
    puszcza = t_d - 0.12
    cel = koniec_raczki(kat)
    reka = (lambda szk: cel) if t < puszcza else A.siega(koniec_raczki(-156), t - puszcza, -1.0, -0.5, 0.0, 0.3)
    patrzy = A.tor(t, (0.4, 0.0), (0.9, -8), (t_b - 0.5, -8), (t_b - 0.2, 4), (t_d, 0), (t_d + 0.3, -5))
    K.lalka(st, t, "arakawa", "arakawa", X_ARA, przod=reka, tyl=A.tor(t, (0.8, 8), (1.3, 30), (t_b - 0.5, 30), (t_b, 12), (t_d + 0.1, 12), (t_d + 0.5, 46)),
            lean=A.tor(t, (-0.1, -3), (0.34, 7), (0.9, 5), (t_b - 0.45, 5), (t_b - 0.1, -3), (t_b + 0.16, 8), (t_b + 0.7, 5), (t_d - 0.1, 5), (t_d + 0.3, -3)),
            mina=[(0.0, "neutral"), (t_n + 0.2, "zdziwienie"), (t_b - 0.3, "zlosc"), (t_d, "zdziwienie")], kiwa=patrzy, tint=ton)
    if przod > 0:
        st.put(W.J.glow((214, 232, 255)), 440, 420, W.P_LALKI + 0.02, w=760, anchor=(0.5, 0.5), mode="add", alpha=0.10 * przod, shadow=None)
    W.zawieszka_czas(st, t, "AMERICA, 1981", t0=-0.25, trwanie=2.3, x=300, y=80)
    W.podpis(st, t, "MINORU ARAKAWA", 330, 330, t0=t_n + 0.9, trwanie=1.7)
    u.widac("arakawa", 0.4)
    W.swiatlo(st, w, t, dim=1.0, extra=(0.98, 1.0, 1.05))


@KL.klocek
def zdjecie_slubne(seed=5361):
    """Ślubne zdjęcie w ramce (arkusz 330 × 270): Arakawa i Yoko, a między nimi surowy teść — prezes."""
    im = KL.sklej(330, 270, [(KL.R(2, 2, 328, 268), (186, 142, 66), dict(edge=2, shade=0.2)), (KL.R(20, 20, 310, 250), (246, 240, 224), dict(edge=1)),
                             (KL.R(32, 32, 298, 238), (176, 150, 128), dict(kind="gladki", contrast=0.5))], seed)
    osoby = Image.new("RGBA", (266, 206), (0, 0, 0, 0))
    for klucz, x, y, sk in (("arakawa_slub", -18, 12, 0.62), ("yoko_slub", 118, 24, 0.60), ("yamauchi", 40, -6, 0.68)):
        f = W.J.figura(klucz)
        b = W.J._korpus_img(f.s)
        b = b.crop((0, 40, b.size[0], 420)).resize((int(b.size[0] * sk), int(380 * sk)), Image.LANCZOS)
        warst = Image.new("RGBA", osoby.size, (0, 0, 0, 0))
        warst.paste(b, (x, y))
        osoby = Image.alpha_composite(osoby, warst)
    osoby = KL.wytnij(osoby, [])
    im.alpha_composite(osoby, (32, 32))
    KL.warstwa(im, lambda d: d.polygon([(40, 36), (96, 36), (52, 234), (40, 234)], fill=(255, 255, 255, 40)))
    return im


def s_usa_telefon(st, w, t, T):
    """Z, najazd: Arakawa ze słuchawką przy uchu od pierwszej klatki kłania się telefonowi na skrzyni; na „son-in-law” kamera
    mija ramkę ze ślubnym zdjęciem (między młodymi surowy teść); na „begs” drugi, niższy ukłon; na „new game” trzeci
    i Arakawa znika pod dolną krawędzią — zostaje napięty kabel, który biegnie w prawo, do Kioto."""
    t_s, t_b, t_g = sl("usa_telefon", "son"), sl("usa_telefon", "begs"), sl("usa_telefon", "new")
    xt, y_bl = 884, 560  # telefon na skrzyni; wierzch skrzyni
    kx = A.tor(t, (0.0, 700), (t_s - 0.1, 716), (t_s + 0.45, 700), (t_b - 0.25, 700), (t_b + 0.25, 770), (t_g + 0.3, 790), (T, 830))
    ky = A.tor(t, (0.0, 452), (t_s - 0.1, 452), (t_s + 0.45, 462), (t_b - 0.25, 452), (t_b + 0.25, 452), (T, 462))
    A.kadr(st, t, T, "Z", na=(kx, ky), ruch_="dojazd", seed=532, truck=0.85)
    W.najazd(st, t, t_s - 0.12, (600, 500), W.P_PRZOD, m=3.1, dl=0.32, t1=t_b - 0.42, dl1=0.42)  # twarze na zdjęciu: teść w środku
    lampa = 0.86 + 0.06 * math.sin(t * 9)
    scena(st, w, t, (0.55, 0.12, 0.05, 0.0, 0.0, 0.0, 0.0), przod_sw=1.0, slup_=False)
    u = K.uk(st, t)
    p = W.P_PRZOD
    # skrzynia, a na niej ramka i telefon z kablem
    W.rzecz(st, t, "skrzynia z telefonem", W.skrzynia(520, 170, (150, 116, 76)), 772, 716, 156, p - 0.004)
    W.rzecz(st, t, "zdjęcie ślubne", zdjecie_slubne(), 600, y_bl + 4, 128, p + 0.001, rot=-3)
    W.rzecz(st, t, "telefon", KL.telefon(150, 90, (176, 52, 44), "przyciski"), xt, y_bl + 5, 62, p)
    # ukłony: kąt tułowia i zejście w dół
    lean = A.tor(t, (0.0, 10), (0.42, 21), (0.95, 3), (t_b - 0.12, 0), (t_b + 0.34, 30), (t_b + 0.9, 8), (t_g - 0.1, 5), (t_g + 0.4, 36))
    spad = 330 * A.gladko(A.okno(t, t_g + 0.12, t_g + 0.62))
    xa = 716 + 30 * A.gladko(A.okno(t, t_b - 0.3, t_b))
    ucho = lambda szk: szk["punkt"](122, 150)  # noqa: E731
    trzyma = lambda szk: (ucho(szk)[0] + 4, ucho(szk)[1] + 12)  # noqa: E731
    szk = K.lalka(st, t, "arakawa", "arakawa", xa, y=W.STOPY + spad, lean=lean, przod=trzyma, tyl=A.tor(t, (0.0, 26), (t_b, 14), (t_b + 0.4, 52), (T, 40)),
                  mina=[(0.0, "strach"), (t_b, "placz")], mowi=[(0.05, t_s - 0.1), (t_b, t_g + 0.4)], kiwa=0.35 * lean, h=330,
                  twarz_zakryta=t > t_g + 0.2)  # schodzi za skrzynię: twarz znika celowo
    if szk:
        hx, hy = szk["przod"]["dlon"]
        W.rzecz(st, t, "słuchawka", KL.sluchawka(150, 44, (176, 52, 44)), hx - 3, hy - 3, 20, szk["p"] + 0.002, anchor=(0.5, 0.42),
                rot=74 + szk["rot"], z=0.045)
        W.kabel(st, [(hx - 8, hy + 30), (xt - 40, y_bl - 30)], szk["p"] + 0.001, width=3.0, color=(122, 34, 30), zwis=34)  # za skrzynią
    # kabel do Kioto: od telefonu w prawo, z każdym ukłonem mocniej napięty; na końcu zostaje sam i drga
    nap = A.tor(t, (0.0, 30), (t_b, 26), (t_b + 0.4, 12), (t_g + 0.5, 1))
    drg = 4 * math.sin(t * 40) * A.puls(t, t_g + 0.45, 0.05, 0.25, 0.9)
    W.kabel(st, [(xt + 58, y_bl - 12), (1500, y_bl - 96 + drg)], p + 0.002, width=4.0, color=(122, 34, 30), zwis=nap)
    st.put(W.J.glow((255, 226, 176)), 760, 380, W.P_LALKI - 0.05, w=900, anchor=(0.5, 0.5), mode="add", alpha=0.16 * lampa, shadow=None)
    u.widac("arakawa", 0.25) if t < t_g else None
    W.swiatlo(st, w, t, dim=0.98, extra=(1.0, 0.99, 1.02))
