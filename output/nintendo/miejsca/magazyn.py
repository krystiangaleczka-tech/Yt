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


def scena(st, w, t, sw=(0.0,) * 7, przod_sw=0.0, dzw=-24.0, rzedy=True, folia=True, wob=0.0, slup_=True, rampa=True, belki=True):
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
        if belki:
            st.put(spr, 640, ybelki, p + 0.002, w=2200, anchor=(0.5, 0.0), shadow=None, tint=_mix3((0.24, 0.3, 0.46), (1.0, 1.0, 1.0), s))
        if rzedy:
            rot = wob * (0.7 * math.sin(t * 3.1 + i * 1.3) + 0.3 * math.sin(t * 5.3 + i))
            dy = wob * 5 * p * math.sin(t * 4.0 + i * 0.9)
            if wob > 0:
                for x in (180 + 60 * i, 640 + 14 * i, 1100 - 50 * i):
                    st.line([(x, -260), (x, y_pod(p) - 413 * p + 6 + dy)], p - 0.0005, width=1.0, color=(150, 150, 160), alpha=0.5)
            K.uk(st, t).put(f"rząd automatów {i + 1}", KL.spr(f"rząd {i}", rzad(i, folia), rim=1, crop=False, pad=0), 640, y_pod(p) + 4 + dy, p,
                            "dekoracja", w=2200, anchor=(0.5, 1.0), rot=rot, tint=ton, shadow=(4, 5, 6, 0.5))
        if s > 0.01 and belki:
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


# ---------- akt 4 i 5: ten sam magazyn ----------

@KL.klocek
def latarka(swieci=True, seed=5371):
    """Latarka ręczna (arkusz 120 × 44, głowica z prawej)."""
    return KL.sklej(120, 44, [(KL.R(4, 12, 84, 32), (196, 62, 50), dict(edge=1, shade=0.2)), (KL.R(30, 8, 48, 14), (60, 62, 70), dict(edge=1)), (KL.P([(82, 12), (104, 2), (104, 42), (82, 32)]), (196, 200, 206), dict(edge=1)),
                              (KL.R(103, 3, 112, 41), (255, 244, 190) if swieci else (92, 96, 104), dict(edge=1))], seed)


@KL.klocek
def drzwi_na_mroz(otwarte=True, seed=5373):
    """Boczne drzwi magazynu (190 × 330), otwarte: za nimi noc, śnieg na progu i ani jednego człowieka."""
    parts = [(KL.R(0, 0, 190, 330), (54, 62, 76), dict(edge=2)), (KL.R(14, 14, 176, 330), (30, 40, 70), dict(cien=0)), (KL.E(134, 56, 15, 15), (240, 236, 214), dict(edge=1)), (KL.P([(14, 268), (60, 254), (120, 262), (176, 248), (176, 330), (14, 330)]), (196, 208, 226), dict(edge=1)),
             *[(KL.E(24 + 144 * ((i * 0.618) % 1), 34 + 204 * ((i * 0.377 + 0.13 * (i % 3)) % 1), 2.6, 2.6), (226, 234, 244), dict(cien=0)) for i in range(22)]]
    return KL.sklej(190, 330, parts, seed)


@KL.klocek
def skrzydlo_magazynu(seed=5375):
    k = (142, 74, 58)
    return KL.sklej(170, 320, [(KL.R(2, 2, 168, 318), k, dict(edge=2, shade=0.12)), (KL.R(20, 24, 150, 140), KL.sh(k, 0.84), dict(edge=1)), (KL.R(20, 170, 150, 296), KL.sh(k, 0.84), dict(edge=1)), (KL.E(146, 156, 7, 7), (214, 190, 120), dict(edge=1))], seed)


def snop_swiatla(st, x, y, cel, p, szer=150, alpha=0.5, tint=(1.0, 0.92, 0.66)):
    """Stożek światła latarki od (x, y) do punktu cel (kadr wzorcowy planu p) z plamą na końcu."""
    dx, dy = cel[0] - x, cel[1] - y
    dl = math.hypot(dx, dy) or 1.0
    st.put(KL.spr("snop latarki", KL.snop(300, 520, (255, 240, 190)), rim=0), x, y, p, w=szer * 2.0, anchor=(0.5, 0.0), rot=math.degrees(math.atan2(-dx, dy)), sy=dl / (szer * 2.0 * 520 / 300), mode="add", alpha=alpha, shadow=None, tint=tint)
    st.put(W.J.glow(), cel[0], cel[1], p + 0.0004, w=szer * 2.6, anchor=(0.5, 0.5), mode="add", alpha=min(1.0, alpha * 1.5), shadow=None, tint=tint)


def s_d_magazyn(st, w, t, T):
    """PO, odjazd: ten sam ciemny magazyn; Arakawa siedzi na skrzyni, snop latarki od pierwszej klatki wędruje po automatach; na „nearly two
    thousand” kamera odjeżdża i słabe lampy pokazują rzędy po horyzont; na „and no” świeci na otwarte drzwi: nikogo; na „buyers” latarka gaśnie."""
    t_n, t_a, t_b = sl("d_magazyn", "nearly"), sl("d_magazyn", "no"), sl("d_magazyn", "buyers")
    A.kadr(st, t, T, "PO", na=A.tor(t, (0.0, (470, 470)), (t_n - 0.15, (490, 460)), (t_n + 0.8, (640, 372)), (t_a - 0.2, (640, 372)), (t_a + 0.35, (760, 396)), (T, (752, 396))), ruch_="stoi", seed=541, wejscie=(-50, 0, 0.5))
    W.zbliz(st, A.tor(t, (0.0, 1.62), (t_n - 0.15, 1.5), (t_n + 0.8, 1.0), (t_a - 0.2, 1.0), (t_a + 0.35, 1.22), (t_b, 1.26), (T, 1.10)))
    zg = t_b + 0.18
    mrug = 1.0 if t < t_b - 0.05 else (0.25 if math.sin(t * 60) > 0 else 0.9) * (t < zg)
    sw = [0.42 * A.gladko(A.okno(t, t_n + 0.10 * i, t_n + 0.10 * i + 0.25)) * (1 - 0.92 * A.okno(t, zg, zg + 0.12)) for i in range(7)]
    scena(st, w, t, sw, przod_sw=0.42, slup_=False, folia=True)
    # otwarte drzwi z prawej, na planie ściany bocznej
    XD, YD, PD = 1150, y_pod(0.66), 0.66
    st.put(KL.spr("otwarte drzwi", drzwi_na_mroz()), XD, YD, PD, h=262, anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.5), tint=(0.62, 0.68, 0.86))
    st.put(KL.spr("skrzydło drzwi", skrzydlo_magazynu()), XD + 70 + 2, YD + 2, PD + 0.002, h=258, anchor=(0.0, 1.0), sx=0.55 + 0.05 * math.sin(t * 1.9), shadow=(3, 4, 6, 0.4), tint=(0.5, 0.52, 0.66))
    for i in range(14):  # śnieg wpada przez próg
        q = (t * 0.5 + i * 0.137) % 1.0
        st.put(KL.spr("płatek", W.arkusz(10, 10, [(KL.E(5, 5, 4, 4), (240, 244, 250), dict(cien=0, edge=0))], 5377), rim=0), XD + 50 - 150 * q + 20 * math.sin(q * 9 + i), YD - 180 + 170 * q + 12 * (i % 3), PD + 0.004, h=5, anchor=(0.5, 0.5), alpha=0.9 * math.sin(math.pi * q), shadow=None)
    # Arakawa na skrzyni
    XA = 380
    ton = _ton_lalki(0.55 if t < zg else 0.30)
    W.deko(st, "skrzynia Arakawy", W.skrzynia(250, 130, (150, 116, 76), seed=5379), XA - 6, W.STOPY + 2, h=122, p=W.P_LALKI - 0.006, anchor=(0.5, 1.0), napisy=False, tint=ton)
    wed = A.tor(t, (0.0, (560, 470)), (0.7, (820, 420)), (1.4, (930, 470)), (t_n, (690, 400)), (t_n + 0.9, (980, 380)), (t_a - 0.25, (900, 420)), (t_a + 0.1, (XD - 20, 520)), (T, (XD - 16, 530)))
    kat = math.degrees(math.atan2(wed[1] - 486, wed[0] - XA - 90))
    dlon = (XA + 98, 516 + 0.4 * kat + 34 * A.okno(t, zg, zg + 0.4))
    szk = K.lalka(st, t, "arakawa", "arakawa", XA, h=316, flip=1.0, wejscie=False, **W.siedzi_na("arakawa", W.STOPY - 116, h=316), przod=W.dosieg(dlon), tyl=W.dosieg((XA + 34, 560), "tyl") if t < t_b else A.tor(t, (t_b, 20), (t_b + 0.5, 8)), tint=ton,
                  mina=[(0.0, "neutral"), (t_n + 0.3, "zdziwienie"), (t_a, "strach"), (zg + 0.1, "placz")], kiwa=A.tor(t, (0, 0), (0.8, -4), (1.4, 3), (t_n + 0.8, -6), (t_a + 0.2, 0), (zg, 2), (zg + 0.4, 16), (T, 18)), lean=A.tor(t, (0, 3), (t_a, 7), (zg, 5), (zg + 0.5, 10)))
    if szk:
        hx, hy = szk["przod"]["dlon"]
        zw = A.gladko(A.okno(t, zg, zg + 0.4))
        rot = kat * (1 - zw) + 62 * zw
        ra = math.radians(rot)
        W.rzecz(st, t, "latarka", latarka(mrug > 0.5), hx + 4, hy, 26, szk["p"] + 0.005, anchor=(0.34, 0.5), rot=rot, tint=_mix3(ton, (1, 1, 1), 0.5))
        if mrug > 0:
            snop_swiatla(st, hx + 22 * math.cos(ra), hy + 22 * math.sin(ra), wed, szk["p"] + 0.006, szer=118, alpha=0.42 * mrug)
    W.swiatlo(st, w, t, dim=1.0 if t < zg else 0.9, extra=(0.98, 1.0, 1.07))


# ---------- luty 1981: przezbrajanie ----------

@KL.klocek
def lampa_robocza(seed=5381):
    """Lampa robocza na trójnogu (110 × 300)."""
    k = (232, 176, 48)
    return KL.sklej(110, 300, [(KL.L([(55, 96), (18, 296)], 6), (70, 72, 80), dict(edge=1)), (KL.L([(55, 96), (92, 296)], 6), (70, 72, 80), dict(edge=1)), (KL.R(51, 70, 59, 292), (90, 92, 100), dict(edge=1)), (KL.R(12, 10, 98, 74), k, dict(edge=2)), (KL.R(22, 20, 88, 64), (255, 246, 206), dict(edge=1)), *[(KL.R(22, 28 + 11 * i, 88, 31 + 11 * i), KL.sh(k, 0.7)) for i in range(4)]], seed)


@KL.klocek
def deska_kolka(seed=5383):
    """Leżanka mechanika (300 × 54): deska, poduszka, cztery kółka."""
    return KL.sklej(300, 54, [*[(KL.E(x, 42, 11, 11), (52, 54, 62), dict(edge=1)) for x in (30, 100, 200, 270)], (KL.R(4, 18, 296, 34), (176, 128, 76), dict(edge=2)), (KL.R(8, 6, 70, 22), (196, 62, 50), dict(edge=1))], seed)


@KL.klocek
def srubka(seed=5385):
    return KL.sklej(40, 22, [(KL.R(12, 7, 38, 15), (176, 182, 190), dict(edge=1)), (KL.R(2, 2, 13, 20), (206, 210, 216), dict(edge=1))], seed)


@KL.klocek
def stos_srubek(n=3, seed=5387):
    """Stos śrubek (240 × 130), n = 1..6: rośnie warstwami."""
    r = random.Random(seed)
    parts = []
    for w_ in range(n):
        for i in range(max(2, 9 - w_ * 1 - (6 - n))):
            sz = 100 - 15 * w_
            x, y = 120 + r.uniform(-sz, sz) * 0.98, 118 - 17 * w_ + r.uniform(-5, 5)
            a = r.uniform(0, math.pi)
            c, s = math.cos(a), math.sin(a)
            q = lambda u, v: (x + u * c - v * s, y + u * s + v * c)  # noqa: E731
            parts += [(KL.P([q(-14, -4), q(14, -4), q(14, 4), q(-14, 4)]), KL.sh((176, 182, 190), r.uniform(0.75, 1.15)), dict(edge=1)), (KL.P([q(-18, -8), q(-10, -8), q(-10, 8), q(-18, 8)]), (206, 210, 216), dict(edge=1))]
    return KL.sklej(240, 130, parts, seed + n)


@KL.klocek
def wkretak(seed=5389):
    return KL.sklej(110, 22, [(KL.R(42, 9, 108, 13), (196, 200, 206), dict(edge=1)), (KL.R(2, 3, 44, 19), (214, 72, 52), dict(edge=1, shade=0.2)), (KL.R(8, 8, 38, 11), (250, 210, 120))], seed)


@KL.klocek
def klapa_luzem(seed=5391):
    """Zdjęta tylna klapa automatu (150 × 210)."""
    im = KL.sklej(150, 210, [(KL.R(4, 4, 146, 206), (108, 78, 60), dict(edge=2, shade=0.12)), *[(KL.E(x, y, 5, 5), (60, 50, 46)) for x in (16, 134) for y in (16, 194)]], seed)
    return KL.warstwa(im, lambda d: [d.line([(40, 40 + 9 * i), (110, 40 + 9 * i)], fill=(48, 36, 32, 220), width=4) for i in range(7)])


def warsztatownia(st, w, t, sw=(0.5, 0.3, 0.2, 0.14, 0.1, 0.07, 0.05), lampy=((180, 0.74), (1120, 0.74)), **kw):
    """Magazyn w pracy: zimna hala za plecami, z przodu ciepłe lampy robocze."""
    kw.setdefault("slup_", False)
    kw.setdefault("folia", False)
    scena(st, w, t, sw, przod_sw=1.0, **kw)
    for i, (x, p) in enumerate(lampy):
        st.put(KL.spr("lampa robocza", lampa_robocza()), x, y_pod(p), p, h=250, anchor=(0.5, 1.0), shadow=(4, 5, 6, 0.4))
        st.put(W.J.glow(), x, y_pod(p) - 215, p + 0.002, w=620, anchor=(0.5, 0.5), mode="add", alpha=0.6 + 0.04 * math.sin(t * 11 + i), shadow=None, tint=(1.0, 0.82, 0.5))
        st.put(W.J.glow(), x + (180 if x < 640 else -180), 660, p + 0.0022, w=900, anchor=(0.5, 0.5), mode="add", alpha=0.22, shadow=None, tint=(1.0, 0.84, 0.56))


CIEPLO = (1.03, 0.99, 0.93)


@KL.klocek
def nogi_prosto(key, seed=5393):
    """Wyciągnięte nogi siedzącego na leżance (200 × 52, biodra z lewej, buty z prawej) w kolorze stroju lalki."""
    k = (74, 80, 104) if key == "arakawa" else (66, 72, 96)
    return KL.sklej(200, 52, [(KL.P([(2, 8), (92, 2), (166, 14), (166, 36), (92, 34), (2, 46)]), KL.sh(k, 0.82), dict(edge=2, shade=0.14)), (KL.P([(2, 16), (88, 14), (162, 24), (162, 44), (88, 44), (2, 48)]), k, dict(edge=2, shade=0.14)), (KL.P([(160, 22), (172, 4), (190, 6), (194, 22), (182, 46), (160, 46)]), (52, 40, 38), dict(edge=2))], seed)


def _lezy(st, t, nazwa, key, x, y, fl, **kw):
    """Człowiek na leżance mechanika: półleży, nogi w przód; x — biodra."""
    fl = 1.0 if fl >= 0 else -1.0  # nogi i deska odwracają się razem z lalką, bez zwężania (Wytyczne 1.42)
    st.put(KL.spr("deska na kółkach", deska_kolka()), x + 26 * fl, y, W.P_LALKI + 0.010, w=270, anchor=(0.5, 1.0), sx=fl, shadow=(3, 5, 6, 0.4))
    st.put(KL.spr(f"wyciągnięte nogi {key}", nogi_prosto(key)), x - 12 * fl, y - 34, W.P_LALKI + 0.0096, w=176, anchor=(0.08, 1.0), sx=fl, shadow=(2, 3, 4, 0.35), tint=CIEPLO)
    return K.lalka(st, t, nazwa, key, x, h=312, flip=fl, wejscie=False, glebia=0.006, **W.siedzi_na(key, y - 40, h=312, nogi=False), tint=CIEPLO, **kw)


def s_usa_srubki(st, w, t, T):
    """PP, jazda w prawo: w świetle lamp roboczych Arakawa wyjeżdża spod automatu na desce na kółkach z wkrętakiem w zębach; na „tiny crew”
    czworo ludzi przy tylnych klapach; na „by hand” śrubki sypią się na stos; na „president's own daughter” z prawej wyjeżdża Yoko (podpis),
    zatrzymują się przy stosie i Yoko podaje mu śrubkę."""
    t_c, t_h, t_y = sl("usa_srubki", "tiny"), sl("usa_srubki", "by"), sl("usa_srubki", "president's")
    A.kadr(st, t, T, "PP", na=A.tor(t, (0.0, (420, 470)), (t_c, (500, 466)), (t_h - 0.3, (720, 462)), (t_h + 0.4, (700, 500)), (t_y - 0.1, (720, 496)), (t_y + 0.6, (740, 482)), (T, (736, 484))), ruch_="stoi", seed=542, wejscie=(-60, 0, 0.5))
    W.zbliz(st, A.tor(t, (0.0, 1.22), (t_c + 0.2, 1.06), (t_h - 0.3, 1.0), (t_h + 0.4, 1.22), (t_y, 1.16), (t_y + 0.7, 1.26), (T, 1.38)))
    warsztatownia(st, w, t, lampy=((60, 0.70), (1240, 0.70)))
    p1 = 0.752
    # czworo ludzi przy automatach, każdy kręci w swoim rytmie; ostatni zdejmuje klapę
    for i, (key, x, fl) in enumerate((("ekipa_1", 292, 1.0), ("ekipa_2", 580, 1.0), ("chlopak", 1030, -1.0), ("dziewczyna", 1262, -1.0))):
        xa = x + 150 * fl
        W.deko(st, f"rozkręcany automat {i}", W.automat_tyl((0, 2, 4, 1)[i], folia=False, klapa="zamknieta" if i != 1 or t < t_h - 0.2 else "otwarta"), xa, y_pod(p1) + 2, h=322, p=p1 + 0.001 * i, anchor=(0.5, 1.0), napisy=False)
        kr = 5 * math.sin(t * (9 + i) + i * 2)
        sr = (xa - 34 * fl, 486 + 34 * (i % 2) + 22 * A.gladko((t * 0.45 + 0.3 * i) % 1.0))
        szk = K.lalka(st, t, f"ekipa {i}", key, x, h=300 - 6 * (i % 2), flip=fl, wejscie=False, rzad="przy automatach", y=y_pod(p1 + 0.012), przod=W.dosieg((sr[0] - 24 * fl, sr[1] + kr * 0.4)), tyl=W.dosieg((xa - 44 * fl, sr[1] + 60), "tyl") if i % 2 else 14, kiwa=4 + kr * 0.6, lean=6 + 0.4 * kr, mina=("neutral", "zlosc", "radosc", "neutral")[i], tint=CIEPLO) if K.uk(st, t).rzedy.setdefault("przy automatach", p1 + 0.012) else None
        if szk:
            hx, hy = szk["przod"]["dlon"]
            W.rzecz(st, t, f"wkrętak {i}", wkretak(), hx - 8 * fl, hy, 12, szk["p"] + 0.004, anchor=(0.2, 0.5), sx=fl, rot=kr * 1.5)
    # stos śrubek: rośnie; śrubki lecą łukiem od automatów
    XS, YS = 742, W.STOPY - 30
    n = 1 + int(5 * A.okno(t, 0.6, t_h + 1.1))
    W.rzecz(st, t, "stos śrubek", stos_srubek(min(6, n)), XS, YS, 104 * (34 + 17 * (min(6, n) - 1)) / 119, W.P_PRZOD + 0.003)
    for i in range(26):
        t0 = 0.2 + i * 0.26 if i < 8 else t_h - 0.35 + 0.055 * (i - 8)
        q = (t - t0) / 0.42
        if 0 < q < 1:
            x0, y0 = ((420, 700, 900, 1120)[i % 4], 440 + 30 * (i % 3)) if i < 8 else (XS - 50 + (i * 37) % 100, 210)
            if i < 8:
                x, y = x0 + (XS - x0) * q, y0 + (YS - 60 - y0) * q - 110 * math.sin(math.pi * q)
            else:
                x, y = x0 + 14 * math.sin(i), y0 + (YS - 70 - y0) * q * q
            st.put(KL.spr("śrubka", srubka()), x, y, W.P_PRZOD + 0.0035, h=15, anchor=(0.5, 0.5), rot=700 * q + 40 * i, shadow=(1, 2, 3, 0.35))
    # Arakawa z lewej, Yoko z prawej; mijają stos i stają obok siebie
    xa = A.tor(t, (-0.25, 210), (0.75, 470), (1.6, 520), (t_y, 548), (t_y + 0.7, 560), (T, 560))
    podaje = A.gladko(A.okno(t, t_y + 0.55, t_y + 0.85))
    bierze = A.gladko(A.okno(t, t_y + 0.70, t_y + 0.95))
    XY = A.tor(t, (t_y - 0.45, 1330), (t_y + 0.42, 936), (t_y + 0.6, 922), (T, 922))
    MID = (742, 512)
    ar = _lezy(st, t, "arakawa", "arakawa", xa, W.STOPY - 40, 1.0, przod=W.dosieg(lambda s: W.mix((s["punkt"](212, 380)[0], s["punkt"](212, 380)[1] + 4 * math.sin(t * 8)), (MID[0] - 16, MID[1]), bierze)), tyl=W.dosieg((xa - 62, W.STOPY - 78), "tyl"), kiwa=A.tor(t, (0, 4), (t_h, 8), (t_y - 0.2, 6), (t_y + 0.2, -6), (T, 2)), lean=A.tor(t, (0, -15), (0.5, -13), (1.3, -8), (t_y + 0.6, -3), (T, 3)), mina=[(0.0, "neutral"), (t_y + 0.1, "zdziwienie"), (t_y + 0.7, "radosc")])
    if ar and t < t_y + 0.45:  # wkrętak w zębach
        mx, my = ar["punkt"](186, 176)
        W.rzecz(st, t, "wkrętak w zębach", wkretak(), mx - 4, my, 12, ar["p"] + 0.0035, anchor=(0.45, 0.5), rot=6 + 3 * math.sin(t * 7), z=0.1)
    yo = None
    if t > t_y - 0.45:
        yo = _lezy(st, t, "yoko", "yoko", XY, W.STOPY - 40, -1.0, przod=W.dosieg(lambda s: W.mix(s["punkt"](200, 384), (MID[0] + 20, MID[1] - 4), podaje)), tyl=W.dosieg((XY + 62, W.STOPY - 78), "tyl"), kiwa=A.tor(t, (t_y - 0.4, 8), (t_y + 0.5, 0), (T, 5)), lean=A.tor(t, (t_y - 0.4, -14), (t_y + 0.4, -4), (T, 3)), mina=[(0.0, "neutral"), (t_y + 0.4, "radosc")])
        if yo:
            hx, hy = (ar if bierze > 0.98 and ar else yo)["przod"]["dlon"]
            W.rzecz(st, t, "podawana śrubka", srubka(), hx + (8 if bierze > 0.98 else -8), hy - 3, 19, yo["p"] + 0.006, anchor=(0.5, 0.5), rot=-20)
            if bierze > 0.9:
                W.SW.iskry(st, t, t_y + 0.95, MID[0], MID[1] - 6, p=yo["p"] + 0.007, seed=3)
    W.podpis(st, t, "YOKO ARAKAWA", 984, 268, t_y + 0.30, 1.7)
    W.podpis(st, t, "THE PRESIDENT'S DAUGHTER", 984, 308, t_y + 0.42, 1.6)
    W.swiatlo(st, w, t, dim=1.02, extra=(1.05, 1.0, 0.93))


@KL.klocek
def tablica_done(cyfra="3", starte=0, krok=3, seed=5401):
    """Tablica na stojaku (460 × 400): DONE i cyfra (starte 0..4 — ile zatarto rękawem; krok 0..3 — ile kresek czwórki), TO DO: NEARLY 2,000."""
    im = KL.sklej(460, 400, [(KL.R(4, 4, 456, 396), (150, 106, 66), dict(edge=2)), (KL.R(20, 20, 440, 366), (44, 74, 66), dict(edge=1, shade=0.06)), (KL.R(30, 368, 430, 386), (176, 130, 84), dict(edge=1)), (KL.R(60, 362, 96, 372), (248, 246, 238), dict(edge=0, cien=0.3))], seed)
    kr = (246, 244, 234)

    def rys(d):
        KL.napis(d, (132, 104), "DONE", 68, kr, waga=900)
        KL.napis(d, (104, 236), "TO DO:", 36, (250, 214, 110), waga=900)
        KL.napis(d, (230, 306), "NEARLY 2,000", 54, (250, 214, 110), waga=900)
        if cyfra == "3":
            KL.napis(d, (330, 116), "3", 150, kr, waga=900)
        else:
            for a, b in ((((350, 56), (282, 148)), ((282, 148), (388, 148)), ((352, 92), (352, 184))))[:krok]:
                d.line([a, b], fill=kr + (255,), width=25)
                for q in (a, b):
                    d.ellipse([q[0] - 12, q[1] - 12, q[0] + 12, q[1] + 12], fill=kr + (255,))
        r = random.Random(5)
        for i in range(starte * 26):  # smugi po rękawie
            x, y = 270 + r.uniform(0, 116), 50 + r.uniform(0, 1) * 134
            d.line([(x, y), (x + r.uniform(18, 44), y + r.uniform(-9, 9))], fill=(44, 74, 66, 235) if i % 4 else (104, 128, 120, 170), width=11)
    return KL.warstwa(im, rys)


@KL.klocek
def kreda(pol=False, seed=5403):
    return KL.sklej(46 if not pol else 24, 14, [(KL.R(1, 1, 45 if not pol else 23, 13), (250, 248, 240), dict(edge=1))], seed)


def s_d_licznik(st, w, t, T):
    """PO, odjazd: tablica DONE 3; Arakawa ściera trójkę rękawem i na „two thousand” z dumą pisze 4 (niżej TO DO: NEARLY 2,000); na „no proof”
    kamera odjeżdża, a on odwraca się, idzie dwa kroki i patrzy na rzędy automatów po horyzont; wraca do tablicy, unosi kredę
    i na „play” kreda łamie mu się w palcach (najazd)."""
    t_n, t_p, t_k = sl("d_licznik", "two") + 0.02, sl("d_licznik", "no"), sl("d_licznik", "play")
    A.kadr(st, t, T, "PO", na=A.tor(t, (0.0, (740, 456)), (t_n, (730, 450)), (t_p - 0.3, (740, 450)), (t_p + 0.6, (650, 384)), (t_k - 0.45, (650, 380)), (t_k - 0.05, (776, 424)), (T, (782, 430))), ruch_="stoi", seed=543, wejscie=(50, 0, 0.5))
    W.zbliz(st, A.tor(t, (0.0, 1.70), (t_n + 0.4, 1.76), (t_p - 0.3, 1.62), (t_p + 0.6, 1.0), (t_k - 0.45, 1.02), (t_k - 0.05, 1.70), (T, 1.86)))
    warsztatownia(st, w, t, sw=tuple(0.5 - 0.055 * i for i in range(7)), lampy=((1130, 0.70), (150, 0.72)))
    XT, YT, HT = 690, 386, 268
    WT = HT * 460 / 400
    for x in (XT - WT * 0.34, XT + WT * 0.34):
        st.line([(x, YT - 20), (x + (10 if x > XT else -10), W.STOPY - 20)], W.P_LALKI - 0.02, width=11, color=(120, 84, 52))
    sc = A.okno(t, 0.34, t_n - 0.12)  # trójka stoi chwilę cała, potem znika pod rękawem
    starte = min(4, int(sc * 4.99))
    kk = [t_n - 0.02, t_n + 0.20, t_n + 0.42]
    krok = sum(1 for x in kk if t >= x)
    cyfra = "3" if t < t_n - 0.06 else "4"
    W.deko(st, "tablica DONE", tablica_done(cyfra, starte if cyfra == "3" else 0, krok), XT, YT, h=HT, p=W.P_LALKI - 0.016, anchor=(0.5, 0.5), napisy=False)
    u = K.uk(st, t)
    u.napis("tablica DONE", (0.06, 0.68, 0.94, 0.86), "NEARLY 2,000", oprocz=())
    na = lambda px, py: (XT + (px - 230) * HT / 400, YT + (py - 200) * HT / 400)  # noqa: E731
    CYF = na(334, 120)
    t_og, t_wr = t_p + 0.10, t_k - 1.0  # ogląda się na rzędy; wraca do tablicy
    X_A = A.tor(t, (t_og + 0.2, 872), (t_og + 0.7, 966), (t_wr, 966), (t_wr + 0.45, 886), przestrzal=0.0)
    idz = t_og + 0.2 < t < t_og + 0.7 or t_wr < t < t_wr + 0.45
    fl = -1.0 if t < t_og else A.zwrot(t, t_og, -1.0, 1.0, dl=0.2) if t < t_wr - 0.1 else A.zwrot(t, t_wr - 0.1, 1.0, -1.0, dl=0.2)
    spad = t_k + 0.02
    if t < t_n - 0.14:  # ściera: rękaw jeździ po cyfrze
        cel = (CYF[0] - 6 + 22 * math.sin(t * 17), CYF[1] + 6 + 16 * math.sin(t * 8.5))
        cel = W.mix(na(424, 196), cel, A.gladko(A.okno(t, 0.12, 0.34)))
        cel = W.mix(cel, na(350, 56), A.gladko(A.okno(t, t_n - 0.26, t_n - 0.14)))
    elif t < t_n + 0.66:
        cel = A.tor(t, (kk[0], na(350, 56)), (kk[1] - 0.02, na(282, 148)), (kk[1] + 0.18, na(388, 148)), (kk[2], na(352, 92)), (kk[2] + 0.16, na(352, 184)))
    else:
        cel = None
        podn = A.gladko(A.okno(t, t_k - 0.5, t_k - 0.12))
    przod = W.dosieg((cel[0] + 20, cel[1] + 6)) if cel else W.dosieg(lambda s: W.mix(W.mix(s["punkt"](206, 330), s["punkt"](168, 396), A.gladko(A.okno(t, t_og + 0.2, t_og + 0.8))), na(404, 140) if podn > 0 else s["punkt"](206, 330), podn) if t > t_n + 0.66 else s["punkt"](206, 330))
    szk = K.lalka(st, t, "arakawa", "arakawa", X_A, h=322, flip=fl, wejscie=False, glebia=0.006, hop=6 if idz else 0, przod=przod, tyl=A.tor(t, (0, 12), (t_n + 0.6, 14), (t_n + 0.9, 58), (t_og, 50), (t_og + 0.4, 74), (t_og + 1.0, 8)) + (22 * math.sin(t * 15) if idz else 0), sink=0.03 * A.gladko(A.okno(t, t_og + 0.7, t_og + 1.0)) * (1 - A.okno(t, t_wr, t_wr + 0.3)), lean=A.tor(t, (0, 7), (t_n + 0.6, 8), (t_n + 1.0, -6), (t_og, -5), (t_og + 0.3, -7), (t_og + 0.9, 5), (t_wr, 5), (t_wr + 0.4, 3), (t_k, 3), (t_k + 0.15, -4)) + 1.5 * math.sin(t * 17) * (0.34 < t < t_n - 0.12),
                  mina=[(0.0, "neutral"), (t_n + 0.55, "radosc"), (t_og + 0.25, "zdziwienie"), (t_wr, "neutral"), (t_k + 0.05, "strach")], kiwa=A.tor(t, (0, -4), (t_n + 0.6, -6), (t_n + 1.0, -10), (t_og, -6), (t_og + 0.4, -14), (t_og + 1.1, 12), (t_wr, 10), (t_wr + 0.4, -4), (t_k, -4), (t_k + 0.3, 14), (T, 15)), tint=CIEPLO)
    if szk:
        hx, hy = szk["przod"]["dlon"]
        if t < spad:
            W.rzecz(st, t, "kreda", kreda(), hx + (-14 if fl < 0 else 14), hy - 5, 10, szk["p"] + 0.004, anchor=(0.6, 0.5) if fl < 0 else (0.4, 0.5), rot=14)
        else:
            q = t - spad
            W.rzecz(st, t, "kreda", kreda(True), hx - 8, hy - 5, 10, szk["p"] + 0.004, anchor=(0.6, 0.5), rot=14)
            for i in range(3):
                x, y = hx - 22 - (46 + 26 * i) * q, hy - 6 - (90 - 20 * i) * q + 620 * q * q
                if y < W.STOPY - 34:
                    st.put(KL.spr("kawałek kredy", kreda(True)), x, y, szk["p"] + 0.0045, h=(10, 7, 5)[i], anchor=(0.5, 0.5), rot=600 * q * (-1) ** i, shadow=(1, 2, 3, 0.35))
            st.put(KL.spr("obłoczek 2", W.obloczek(seed=53)), hx - 22, hy - 8 - 20 * q, szk["p"] + 0.0046, h=30 + 74 * q, anchor=(0.5, 0.5), alpha=max(0.0, 0.95 - 1.3 * q), shadow=None)
        if cel and t > t_n - 0.1:
            st.put(KL.spr("obłoczek 1", W.obloczek(seed=52)), hx - 14, hy + 14, szk["p"] + 0.0046, h=16, anchor=(0.5, 0.5), alpha=0.5, shadow=None)
    W.swiatlo(st, w, t, dim=1.02, extra=(1.02, 1.0, 0.97))


@KL.klocek
def tabliczka_landlord(seed=5411):
    im = KL.sklej(250, 104, [(KL.R(3, 3, 247, 101), (206, 168, 84), dict(edge=2, shade=0.18)), (KL.R(12, 12, 238, 92), (246, 234, 200), dict(edge=1, kind="gladki")), *[(KL.E(x, y, 5, 5), (110, 84, 44)) for x in (20, 230) for y in (20, 84)]], seed)
    return KL.warstwa(im, lambda d: (KL.napis(d, (125, 34), "LANDLORD:", 25, (92, 74, 60), waga=800), KL.napis(d, (125, 67), "MARIO SEGALE", 27, (160, 40, 36), waga=900)))


@KL.klocek
def ramka_hero(seed=5413):
    """Ramka HERO: ? (330 × 250), okienko na tabliczkę w dolnej części."""
    im = KL.sklej(330, 250, [(KL.R(3, 3, 327, 247), (54, 92, 146), dict(edge=2, shade=0.1)), (KL.R(20, 20, 310, 230), (252, 246, 226), dict(edge=1, kind="gladki")), (KL.R(34, 104, 296, 218), (206, 198, 176), dict(edge=1))], seed)
    return KL.warstwa(im, lambda d: (KL.napis(d, (165, 62), "HERO:", 58, (54, 72, 120), waga=900), KL.napis(d, (165, 161), "?", 100, (196, 62, 48), waga=900)))


@KL.klocek
def kubek(seed=5415):
    return KL.sklej(96, 90, [(KL.E(76, 46, 18, 22), (90, 150, 142), dict(edge=2)), (KL.E(76, 46, 9, 12), (40, 48, 52), dict(cien=0)), (KL.P([(6, 6), (74, 6), (68, 86), (12, 86)]), (104, 170, 160), dict(edge=2, shade=0.15)), (KL.E(40, 8, 34, 6), (92, 58, 42), dict(edge=1))], seed)


@KL.klocek
def wkretak_stojak(seed=5417):
    """Wielki wkrętak wbity w klocek drewna (90 × 180): stoi jak kandydat."""
    return KL.sklej(90, 180, [(KL.R(40, 84, 50, 150), (200, 204, 210), dict(edge=1)), (KL.M(KL.R(24, 14, 66, 88), KL.E(45, 14, 21, 12)), (214, 72, 52), dict(edge=2, shade=0.2)), (KL.R(32, 24, 36, 80), (250, 210, 120)), (KL.R(54, 24, 58, 80), (250, 210, 120)), (KL.R(8, 140, 82, 178), (170, 124, 78), dict(edge=2))], seed)


def s_usa_mario(st, w, t, T):
    """Z, najazd: Yoko odkręca z drzwi tabliczkę LANDLORD: MARIO SEGALE; na „little hero” przymierza ją do kubka, potem do wkrętaka; na
    „landlord” niesie do pustej ramki HERO: ?; na „Mario Segale” tabliczka pasuje, cała ekipa kiwa głowami."""
    t_l, t_h, t_w, t_o, t_m = sl("usa_mario", "little"), sl("usa_mario", "hero"), sl("usa_mario", "warehouse"), sl("usa_mario", "landlord"), sl("usa_mario", "Mario")
    A.kadr(st, t, T, "Z", na=A.tor(t, (0.0, (396, 440)), (0.8, (430, 440)), (t_l - 0.05, (560, 450)), (t_h + 0.1, (640, 450)), (t_o - 0.1, (880, 430)), (t_m, (930, 420)), (T, (920, 420))), ruch_="stoi", seed=544, wejscie=(40, 0, 0.5))
    W.zbliz(st, A.tor(t, (0.0, 1.0), (0.8, 0.92), (t_l, 0.86), (t_o - 0.1, 0.84), (t_m + 0.1, 0.98), (T, 1.04)))
    warsztatownia(st, w, t, lampy=((560, 0.70), (1250, 0.70)))
    # drzwi z lewej
    XD = 250
    W.deko(st, "drzwi magazynu", skrzydlo_magazynu(), XD, W.STOPY - 24, h=390, w=214, p=0.788, anchor=(0.5, 1.0), napisy=False)
    st.line([(XD - 112, W.STOPY - 24), (XD - 112, 290), (XD + 112, 290), (XD + 112, W.STOPY - 24)], 0.787, width=16, color=(70, 78, 92))
    # ekipa: patrzy na ramkę
    u = K.uk(st, t)
    u.rzedy["ekipa"] = 0.772
    for i, (key, nz, x, fl) in enumerate((("ekipa_1", "ekipa 0", 1078, -1.0), ("ekipa_2", "ekipa 1", 1172, -1.0), ("arakawa", "arakawa", 1266, -1.0), ("chlopak", "ekipa 2", 1342, -1.0))):
        kiw = 11 * max(0.0, math.sin((t - t_m - 0.05 * i) * 11)) * A.okno(t, t_m + 0.02 * i, t_m + 0.1)
        K.lalka(st, t, nz, key, x, h=304 - 5 * (i % 2), rzad="ekipa", y=y_pod(0.772), flip=fl if t > t_o - 0.4 else fl, wejscie=False, przod=10, tyl=12, kiwa=-8 + kiw + 2 * math.sin(t * 2 + i), lean=1.5 * math.sin(t * 1.6 + i), mina=[(0.0, "neutral"), (t_m + 0.1, "radosc")], tint=CIEPLO)
    # skrzynia z kandydatami
    YB = W.STOPY - 24 - 116
    W.deko(st, "skrzynia z kandydatami", W.skrzynia(330, 124, (150, 116, 76), seed=5419), 636, W.STOPY - 20, h=122, p=W.P_LALKI + 0.004, anchor=(0.5, 1.0), napisy=False)
    drg = lambda t0: 5 * math.sin((t - t0) * 24) * math.exp(-5 * max(0, t - t0)) * (t > t0)  # noqa: E731
    W.deko(st, "kubek", kubek(), 574, YB, h=66, p=W.P_LALKI + 0.0075, anchor=(0.5, 1.0), rot=drg(t_l), napisy=False)
    W.deko(st, "wkrętak na klocku", wkretak_stojak(), 706, YB, h=78, p=W.P_LALKI + 0.0075, anchor=(0.5, 1.0), rot=drg(t_h), napisy=False)
    # ramka HERO wisi na nitkach
    XR, YR = 904, 336
    kol = 2.2 * math.sin(t * 2.1) * (t < t_m) + drg(t_m) * 0.5
    for s_ in (-70, 70):
        st.line([(XR + s_, -200), (XR + s_, YR - 74)], W.P_LALKI + 0.0062, width=2.0, color=(196, 188, 170), alpha=0.85)
    W.deko(st, "ramka HERO", ramka_hero(), XR, YR, h=156, p=W.P_LALKI + 0.0065, anchor=(0.5, 0.5), rot=kol, napisy=False)
    if t_o - 0.1 < t:
        u.napis("ramka HERO", (0.2, 0.1, 0.8, 0.38), "HERO:", oprocz=("tabliczka LANDLORD",))
    # Yoko i tabliczka
    X = A.tor(t, (0.0, 396), (0.95, 398), (t_l - 0.02, 478), (t_l + 0.42, 486), (t_h - 0.02, 574), (t_h + 0.45, 578), (t_o - 0.05, 738), (T, 738))
    szed = abs(math.sin(t * 9)) * 6 * (0.95 < t < t_l or t_l + 0.42 < t < t_h or t_h + 0.45 < t < t_o)
    DRZ = (XD + 6, 432)
    odk = A.okno(t, 0.75, 0.95)
    GN = (XR, YR + 25)
    TAB = A.tor(t, (0.75, DRZ), (0.98, (DRZ[0] + 50, 566)), (t_l - 0.25, (X + 112, 574)), (t_l + 0.02, (608, YB - 28)), (t_l + 0.14, (578, YB - 40)), (t_l + 0.38, (574, YB - 42)), (t_h - 0.2, (X + 122, 566)), (t_h + 0.12, (724, YB - 62)), (t_h + 0.4, (716, YB - 66)), (t_o - 0.35, (X + 100, 552)), (t_m - 0.24, (944, 470)), (t_m - 0.02, GN), (T, GN))
    fl = A.zwrot(t, 0.92, -1.0, 1.0, dl=0.2)
    trz = t < t_m + 0.35
    kr = 7 * math.sin(t * 13) * (t < 0.8)
    cel = (DRZ[0] + 60, DRZ[1] + 14 + 0.5 * kr) if t < 0.78 else (TAB[0] - 58, TAB[1] + 22)
    szk = K.lalka(st, t, "yoko", "yoko", X, h=300, flip=fl, wejscie=False, glebia=0.012, twarz_zakryta=t_h + 0.45 < t < t_o - 0.1, hop=szed, przod=W.dosieg(cel) if trz else A.tor(t, (t_m + 0.35, 80), (t_m + 0.75, 22)), tyl=12 if t > 0.9 else W.dosieg((DRZ[0] + 72, DRZ[1] + 40), "tyl"), kiwa=A.tor(t, (0, -4), (0.9, 0), (t_l, 8), (t_l + 0.3, -8), (t_h, 8), (t_h + 0.35, -8), (t_o, -6), (T, -8)) + (6 * math.sin((t - t_l - 0.12) * 26) * (t_l + 0.12 < t < t_l + 0.4 or t_h + 0.12 < t < t_h + 0.42)), lean=A.tor(t, (0, 5), (0.9, 2), (t_l, 5), (t_l + 0.4, 0), (t_h, 5), (t_o, 0), (t_m, 7), (t_m + 0.4, 0)),
                  mina=[(0.0, "neutral"), (t_l + 0.1, "zlosc"), (t_h - 0.3, "neutral"), (t_h + 0.1, "zlosc"), (t_o - 0.2, "zdziwienie"), (t_m + 0.02, "radosc")], tint=CIEPLO)
    W.deko(st, "tabliczka LANDLORD", tabliczka_landlord(), TAB[0], TAB[1], h=68, p=W.P_LALKI + (0.0178 if t > 0.75 else 0.0002), anchor=(0.5, 0.5), rot=(9 * math.sin(t * 3) * (0.8 < t < t_m - 0.2)) + kol * (t >= t_m) + 0.4 * kr * odk, napisy=t < 0.6 or t > t_m + 0.05, oprocz=("yoko",))
    if t < 0.78 and szk:
        hx, hy = szk["przod"]["dlon"]
        W.rzecz(st, t, "wkrętak Yoko", wkretak(), hx + 8, hy, 14, szk["p"] + 0.006, anchor=(0.2, 0.5), sx=-1, rot=kr)
        for i in range(3):
            q = t - 0.15 - 0.22 * i
            if 0 < q < 0.7:
                st.put(KL.spr("śrubka", srubka()), DRZ[0] + 60 + 40 * q, DRZ[1] - 20 + 30 * (i % 2) - 90 * q + 620 * q * q, szk["p"] + 0.007, h=12, anchor=(0.5, 0.5), rot=800 * q, shadow=(1, 2, 3, 0.35))
    if t > t_m:
        W.SW.iskry(st, t, t_m, GN[0], GN[1] - 30, p=W.P_LALKI + 0.02, seed=31)
    W.swiatlo(st, w, t, dim=1.02, extra=(1.04, 1.0, 0.94))


TECZ = ((1.0, 0.36, 0.30), (1.0, 0.72, 0.24), (0.52, 1.0, 0.42), (0.30, 0.92, 1.0), (0.48, 0.52, 1.0), (0.92, 0.42, 1.0), (1.0, 0.45, 0.66))


def s_usa_budzi(st, w, t, T):
    """PO, odjazd: Arakawa pcha w górę tę samą dźwignię co w prologu; na „Donkey Kong” zawieszka DONKEY KONG, 1981; na „dead machines” automaty
    zapalają się od pierwszego rzędu; na „woke up” fala kolorów dochodzi po horyzont, a ekipa opuszcza wkrętaki."""
    t_k, t_d, t_w = sl("usa_budzi", "Donkey"), sl("usa_budzi", "dead"), sl("usa_budzi", "woke")
    A.kadr(st, t, T, "PB", na=(430, 490), do=(640, 366), typ_do="PO", ruch_="przejazd", od=0.7, przez=t_d + 0.9 - 0.7, seed=545, wejscie=(-60, 0, 0.5), wstrzas=[(t_d - 0.02, 4)])
    kat = A.tor(t, (-0.2, -156), (0.8, -118), (t_d - 0.55, -112), (t_d - 0.02, -22), (t_d + 0.16, -30))
    sw = []
    for i in range(7):
        on = t_d + 0.02 + 0.17 * i
        sw.append(0.10 + 0.6 * A.okno(t, on, on + 0.07) * (0.75 + 0.25 * math.sin(t * 7 - i * 1.1)))
    przod = 0.62 + 0.38 * A.okno(t, t_d, t_d + 0.1)
    scena(st, w, t, sw, przod_sw=przod, dzw=kat, folia=False)
    for i in range(7):  # blask ekranów: automaty patrzą w głąb, kolor bije zza nich w górę
        on = t_d + 0.02 + 0.17 * i
        k = A.okno(t, on, on + 0.12)
        if k <= 0:
            continue
        p = RZEDY[i]
        y = y_pod(p) - 413 * p
        for j in range(5):
            c = TECZ[int(i * 2 + j + (t - t_d) * 3.2) % 7]
            st.put(W.J.glow(), 640 + (j - 2) * 330 + 40 * math.sin(i * 2.1), y + 40 * p, p - 0.0045, w=640 * max(0.5, p / 0.62), anchor=(0.5, 0.5), mode="add", alpha=0.36 * k * (0.35 + 0.65 * p / 0.62), shadow=None, tint=c)
        st.put(W.J.glow(), 640, y + 330 * p, p + 0.0035, w=1700, anchor=(0.5, 0.5), mode="add", alpha=0.05 * k, shadow=None, tint=TECZ[int(i + (t - t_d) * 3.2) % 7])
    ton = _ton_lalki(przod)
    u = K.uk(st, t)
    # ekipa z prawej: wkrętaki w górze, na „woke” ręce opadają
    u.rzedy["ekipa"] = 0.775
    for i, (key, nz, x, fl) in enumerate((("ekipa_1", "ekipa 0", 800, -1.0), ("yoko", "yoko", 912, -1.0), ("ekipa_2", "ekipa 1", 1024, -1.0), ("chlopak", "ekipa 2", 1140, -1.0))):
        op = A.gladko(A.okno(t, t_w - 0.05 + 0.09 * i, t_w + 0.3 + 0.09 * i))
        szk = K.lalka(st, t, nz, key, x, h=(300, 290, 296, 304)[i], rzad="ekipa", y=y_pod(0.775) + 2, flip=fl if t < t_d + 0.1 + 0.08 * i else -fl if i % 2 else fl, wejscie=False, przod=W.dosieg(lambda s, o=op, i=i: W.mix((s["punkt"](214, 236)[0], s["punkt"](214, 236)[1] + 4 * math.sin(t * 9 + i)), s["punkt"](168, 420), o)), tyl=12, kiwa=A.tor(t, (0, 4), (t_d + 0.1, 0), (t_w, -12), (T, -14)), lean=A.tor(t, (0, 3), (t_w, -3)), mina=[(0.0, "neutral"), (t_d + 0.1 + 0.05 * i, "zdziwienie"), (t_w + 0.35, "radosc")], tint=ton)
        if szk and i != 1:
            hx, hy = szk["przod"]["dlon"]
            W.rzecz(st, t, f"wkrętak {i}", wkretak(), hx, hy, 13, szk["p"] + 0.003, anchor=(0.2, 0.5), sx=szk["flip"], rot=(-34 * (1 - op) + 62 * op) * szk["flip"], tint=ton)
    puszcza = t_d + 0.25
    cel = koniec_raczki(kat)
    K.lalka(st, t, "arakawa", "arakawa", X_ARA, przod=(lambda szk: cel) if t < puszcza else A.siega(koniec_raczki(-30), t - puszcza, -1.0, -0.5, 0.0, 0.3), tyl=A.tor(t, (0, 40), (t_d - 0.5, 24), (t_d, 60), (t_w, 40), (t_w + 0.4, 128), (T, 140)), wejscie=False,
            lean=A.tor(t, (0, 9), (t_d - 0.55, 8), (t_d - 0.02, -5), (t_d + 0.4, 0), (t_w + 0.4, -5)), sink=A.tor(t, (0, 0.06), (t_d - 0.55, 0.08), (t_d - 0.05, 0.0)), mina=[(0.0, "zlosc"), (t_d + 0.05, "zdziwienie"), (t_w + 0.1, "radosc")], kiwa=A.tor(t, (0, 6), (t_d, 2), (t_d + 0.4, -10), (T, -12)), tint=ton)
    W.zawieszka_czas(st, t, "DONKEY KONG, 1981", t0=t_k - 0.12, trwanie=2.2, x=330, y=96)
    W.swiatlo(st, w, t, dim=1.0, extra=(1.0, 1.0, 1.03))


def _cien(st, t, nazwa, key, x, y, h, alpha, **kw):
    u = K.uk(st, t)
    u.rzedy["cien"] = P_TYL + 0.012
    return K.lalka(st, t, nazwa, key, x, y=y, h=h, rzad="cien", wejscie=False, tint=(0.05, 0.06, 0.10), alpha=alpha, shadow=None, twarz_zakryta=True, mrugaj=False, **kw)


def s_usa_bilans(st, w, t, T):
    """Z, odjazd: Arakawa jeszcze raz pociąga dźwignię, jak w prologu; na „filled” zapala się jedna lampa nad gołą podłogą: magazyn jest pusty;
    na „a painter” na ścianie cień malarza z ołówkiem; na „a repairman” obok cień człowieka z oliwiarką; potem Arakawa opuszcza ramiona i oddycha."""
    t_f, t_p, t_r = sl("usa_bilans", "filled"), sl("usa_bilans", "painter"), sl("usa_bilans", "repairman")
    t_o = 5.0
    A.kadr(st, t, T, "Z", na=A.tor(t, (0.0, (386, 440)), (t_f - 0.1, (396, 440)), (t_f + 0.9, (590, 360)), (t_r, (640, 340)), (T, (640, 344))), ruch_="stoi", seed=546, wejscie=(40, 0, 0.5))
    W.zbliz(st, A.tor(t, (0.0, 1.0), (t_f - 0.1, 0.96), (t_f + 0.9, 0.66), (t_r, 0.62), (T, 0.66)))
    kat = A.tor(t, (-0.15, -30), (t_f - 0.05, -154), (t_f + 0.12, -148))
    on = A.okno(t, t_f, t_f + 0.05) * (1.0 if t > t_f + 0.22 or math.sin(t * 70) > 0 else 0.3)
    scena(st, w, t, tuple(x * on for x in (0.10, 0.18, 0.26, 0.34, 0.44, 0.6, 1.0)), przod_sw=0.35 + 0.5 * on, dzw=kat, rzedy=False, belki=False)
    # jedna lampa nad środkiem pustej podłogi
    XL = 1010
    st.line([(XL, -300), (XL, 40)], 0.40, width=3, color=(40, 46, 60))
    st.put(KL.spr("jedyna lampa", KL.lampa("klosz", (88, 128, 116), seed=5421)), XL, 20, 0.401, h=96, anchor=(0.5, 0.0), shadow=(2, 4, 5, 0.4), tint=_mix3(NOC, (1, 1, 1), on))
    if on > 0:
        st.put(KL.spr("snop jedynej lampy", KL.snop(460, 520, (255, 238, 196)), rim=0), XL, 96, 0.621, w=560, anchor=(0.5, 0.0), mode="add", alpha=0.42 * on, shadow=None)
        st.put(W.J.glow(), XL, y_pod(0.40) + 44, 0.622, w=900, anchor=(0.5, 0.5), mode="add", alpha=0.42 * on, shadow=None, tint=(1.0, 0.92, 0.72), sy=0.32)
        st.put(W.J.glow(), 700, 150, P_TYL + 0.006, w=1100, anchor=(0.5, 0.5), mode="add", alpha=0.62 * on, shadow=None, tint=(1.0, 0.9, 0.7))
    # kartki i sznurki, które zostały po wysyłce: ledwie ruszone przeciągiem
    for i, (x, p) in enumerate(((560, 0.5), (900, 0.42), (1040, 0.58), (470, 0.34))):
        st.put(KL.spr("strzęp folii", W.arkusz(60, 26, [(KL.P([(2, 14), (18, 4), (40, 8), (58, 3), (50, 22), (24, 18), (8, 24)]), (206, 212, 220), dict(edge=1))], 5423)), x + 5 * math.sin(t * 1.3 + i), y_pod(p) + 6, p, w=70 * p, anchor=(0.5, 1.0), rot=4 * math.sin(t * 1.7 + i), alpha=0.8, shadow=(1, 2, 3, 0.3), tint=_mix3(NOC, (0.9, 0.9, 0.95), on))
    YC = y_pod(P_TYL) + 4
    a1 = 0.80 * A.gladko(A.okno(t, t_p - 0.15, t_p + 0.3)) * on
    a2 = 0.80 * A.gladko(A.okno(t, t_r - 0.15, t_r + 0.3)) * on
    if a1 > 0.01:
        s1 = _cien(st, t, "cień malarza", "miyamoto", 548 - 60 * (1 - A.gladko(A.okno(t, t_p - 0.15, t_p + 0.4))), YC, 262, a1, flip=1.0, przod=78 + 9 * math.sin(t * 5), tyl=10, kiwa=4 + 2 * math.sin(t * 2), lean=2)
        if s1:
            hx, hy = s1["przod"]["dlon"]
            st.put(KL.spr("cień ołówka", W.arkusz(24, 120, [(KL.P([(4, 2), (20, 2), (20, 90), (12, 118), (4, 90)]), (12, 12, 18), dict(edge=0, cien=0))], 5425), rim=0), hx + 6, hy + 6, s1["p"] + 0.002, h=78, anchor=(0.5, 0.5), rot=-34 + 6 * math.sin(t * 5), alpha=a1, shadow=None)
    if a2 > 0.01:
        s2 = _cien(st, t, "cień konserwatora", "yokoi_kombinezon", 806 + 60 * (1 - A.gladko(A.okno(t, t_r - 0.15, t_r + 0.4))), YC, 268, a2, flip=-1.0, przod=70 + 4 * math.sin(t * 2.2), tyl=12, kiwa=3 + 2 * math.sin(t * 1.8), lean=1)
        if s2:
            hx, hy = s2["przod"]["dlon"]
            st.put(KL.spr("cień oliwiarki", W.oliwiarka(), rim=0), hx - 4, hy - 8, s2["p"] + 0.002, h=70, anchor=(0.5, 0.6), sx=-1, rot=-6, alpha=a2, shadow=None, tint=(0.05, 0.06, 0.10))
    ton = _ton_lalki(0.35 + 0.5 * on)
    odd = A.gladko(A.okno(t, t_o - 0.45, t_o + 0.1))
    wd = math.sin(math.pi * A.okno(t, t_o - 0.6, t_o + 0.4))
    puszcza = t_f + 0.55
    cel = koniec_raczki(kat)
    K.lalka(st, t, "arakawa", "arakawa", X_ARA, wejscie=False, przod=(lambda szk: cel) if t < puszcza else A.siega(koniec_raczki(-148), t - puszcza, -1.0, -0.5, 0.0, 0.35), tyl=A.tor(t, (0, 14), (t_f + 0.4, 30), (t_o - 0.4, 26), (t_o, 5)), lean=A.tor(t, (0, -2), (t_f - 0.05, 8), (t_f + 0.7, 0), (t_o - 0.5, -4), (t_o + 0.2, 4)) - 3 * wd, sink=0.03 * odd - 0.02 * wd,
            mina=[(0.0, "neutral"), (t_f + 0.2, "zdziwienie"), (t_r + 0.3, "neutral"), (t_o - 0.1, "radosc")], kiwa=A.tor(t, (0, 2), (t_f + 0.3, -6), (t_p, -8), (t_r + 0.3, -9), (t_o - 0.4, -12), (t_o + 0.2, 10), (T, 8)), tint=ton)
    if t > t_o:  # oddech w zimnej hali
        for i in range(3):
            q = t - t_o - 0.1 * i
            if q > 0:
                st.put(KL.spr(f"obłoczek {i}", W.obloczek(seed=51 + i)), X_ARA + 44 + 90 * q + 10 * i, 446 - 26 * q, W.P_LALKI + 0.01, h=26 + 44 * q, anchor=(0.5, 0.5), alpha=max(0.0, 0.7 - 0.75 * q), shadow=None, tint=(0.9, 0.95, 1.05))
    W.swiatlo(st, w, t, dim=1.0, extra=(1.0, 1.0, 1.02))
