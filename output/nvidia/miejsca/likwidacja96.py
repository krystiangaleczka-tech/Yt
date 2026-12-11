"""Miejsce: hala firmy, która się zamyka, 1996, wieczór (PLAN_MIEJSC: likwidacja96).

Paleta: rdza i szarość blachy falistej, żółte taśmy, zieleń diod. Hala jest pusta: z lewej pusty metalowy regał
przekreślony żółtą taśmą i stos palet, pośrodku ostatnia wielka czarna szafa emulatora chipów (ta sama, która od
ikos_wyscig stoi w biurze w Santa Clara), z prawej skrzynka z głównym wyłącznikiem i drzwi z kartką CLOSING.
Wysokie okna pod dachem, za nimi noc; trzy lampy przemysłowe. Likwidator w szarej kurtce sprzedaje ostatnią rzecz.
Ujęcia: ikos_sejf (Akt I).
"""
import math

import wspolne as W
from wspolne import A, K, KL, SW, sl

MIEJSCE = "likwidacja96"
BLACHA, RDZA, ZOLC = (122, 116, 106), (150, 82, 40), (236, 192, 40)
OKNA = ((120, 96, 440, 206), (860, 96, 1180, 206))
DRZWI = (1100, 330, 1250, 598)
SZAFA_X, SZAFA_H = 700, 430
SKRZYNKA = (1012, 372)  # środek skrzynki z wyłącznikiem na ścianie
DZW_OS = (1034, 396)  # oś dźwigni wyłącznika; dźwignia 64 px w górę (włączone) albo w dół (wyłączone)
DZW_L = 58
LAMPY = (300, 700, 1100)
X_JEN, X_LIK = 555, 850
CZEK_UV, SOLD_UV, DLON_UV = (70, 215), (195, 130), (40, 262)  # miejsca na szafie (arkusz 230 × 430)


def _sciana():
    return KL.sciana(W.SC_W, W.SC_H, BLACHA, wzor="blacha", wzor_kolor=KL.sh(BLACHA, 0.9), cokol=(566, (70, 66, 62)),
                     otwory=[("okno", o) for o in OKNA] + [("drzwi", DRZWI)], opaska=(96, 92, 86), x0=W.SC_X0,
                     y0=W.SC_Y0, seed=196)


@KL.klocek
def regal_pusty(w=250, h=420, seed=901):
    """Pusty metalowy regał magazynowy: słupki, cztery półki, strzępy kartonu."""
    stal = (150, 156, 162)
    parts = [(KL.R(0, 0, 14, h), stal, dict(edge=2)), (KL.R(w - 14, 0, w, h), stal, dict(edge=2))]
    for k in range(4):
        y = 30 + k * (h - 50) / 3
        parts.append((KL.R(0, y, w, y + 12), KL.sh(stal, 0.9), dict(edge=2, shade=0.15)))
    parts += [(KL.P([(40, 258), (96, 250), (90, 268)]), (184, 146, 100), dict(edge=1)),
              (KL.P([(150, 128), (190, 122), (184, 140), (160, 138)]), (184, 146, 100), dict(edge=1))]
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def tasma(dl=300, gr=22, seed=903):
    """Żółto-czarna taśma ostrzegawcza (pasek dl × gr)."""
    im = KL.sklej(dl, gr, [(KL.R(0, 0, dl, gr), ZOLC, dict(kind="gladki", edge=1, contrast=0.3))], seed)

    def rys(d):
        for x in range(-gr, dl, 28):
            d.polygon([(x, gr), (x + 12, gr), (x + 12 + gr, 0), (x + gr, 0)], fill=(30, 28, 26, 235))
    return KL.warstwa(im, rys)


@KL.klocek
def paleta(w=210, h=34, seed=905):
    """Drewniana paleta (z boku): trzy deski i klocki."""
    drewno = (176, 140, 92)
    parts = [(KL.R(0, 0, w, 9), drewno, dict(edge=2)), (KL.R(0, h - 8, w, h), KL.sh(drewno, 0.9), dict(edge=2))]
    for x in (0, w / 2 - 16, w - 32):
        parts.append((KL.R(x, 9, x + 32, h - 8), KL.sh(drewno, 0.8), dict(edge=2)))
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def skrzynka(seed=907):
    """Skrzynka głównego wyłącznika (arkusz 110 × 150): szara, z tabliczką MAIN i szczeliną dźwigni."""
    w, h = 110, 150
    parts = [(KL.R(0, 0, w, h), (126, 132, 128), dict(edge=3, shade=0.2)), (KL.R(10, 10, w - 10, 36), (230, 210, 60), dict(kind="gladki", edge=1)),
             (KL.R(w / 2 + 14, 40, w / 2 + 30, h - 14), (40, 40, 42))]
    im = KL.sklej(w, h, parts, seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (w / 2, 23), "MAIN", 16, (40, 36, 30), waga=900))


@KL.klocek
def dzwignia(seed=909):
    """Dźwignia wyłącznika (arkusz 18 × 70): drążek z czerwoną gałką na końcu (u góry arkusza)."""
    w, h = 18, 70
    return KL.sklej(w, h, [(KL.R(6, 10, 12, h), (60, 62, 66), dict(edge=1)), (KL.E(w / 2, 9, 9, 9), (196, 44, 40), dict(edge=2))], seed)


@KL.klocek
def kartka_sold(seed=911):
    """Kartka SOLD likwidatora (arkusz 150 × 76): biały karton, czerwony napis, taśma u góry."""
    w, h = 150, 76
    parts = [(KL.R(0, 6, w, h), (246, 242, 232), dict(kind="gladki", edge=2)), (KL.R(w / 2 - 24, 0, w / 2 + 24, 14), (236, 226, 190), dict(kind="gladki"))]
    im = KL.sklej(w, h, parts, seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (w / 2, 43), "SOLD", 40, (196, 36, 32), waga=900))


@KL.klocek
def kartka_rewers(seed=912):
    """Tył kartki SOLD: goły karton (likwidator trzyma ją napisem do siebie, odwraca przy przyklejaniu)."""
    w, h = 150, 76
    return KL.sklej(w, h, [(KL.R(0, 6, w, h), (214, 206, 190), dict(kind="gladki", edge=2)),
                           (KL.R(w / 2 - 24, 0, w / 2 + 24, 14), (236, 226, 190), dict(kind="gladki"))], seed)


@KL.klocek
def czek_nv(seed=913):
    """Czek NVIDII (bez kwoty i nazwy odbiorcy: kwot i nazwy nie potwierdza żadne źródło, KARTA §2a)."""
    w, h = 170, 74
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (214, 232, 210), dict(kind="gladki", edge=2, contrast=0.4)),
                         (KL.R(5, 5, w - 5, h - 5), (226, 240, 222), dict(kind="gladki", edge=1))], seed)

    def rys(d):
        KL.napis(d, (w / 2, 19), "NVIDIA CORP.", 18, (40, 90, 40), waga=900)
        KL.napis(d, (12, 42), "PAY TO:", 11, (70, 80, 70), anchor="lm", waga=700)
        d.line([(62, 50), (w - 12, 50)], fill=(110, 120, 110, 220), width=2)
        d.line([(100 + i * 5, 62 + 4 * math.sin(i * 1.7)) for i in range(12)], fill=(40, 50, 120, 255), width=2)
    return KL.warstwa(im, rys)


@KL.klocek
def podkladka(seed=915):
    """Podkładka z klipsem i listą inwentarza (arkusz 60 × 84)."""
    w, h = 60, 84
    parts = [(KL.R(0, 6, w, h), (150, 110, 70), dict(edge=2)), (KL.R(6, 14, w - 6, h - 6), (244, 240, 230), dict(kind="gladki")),
             (KL.R(w / 2 - 12, 0, w / 2 + 12, 14), (170, 172, 178), dict(edge=1))]
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        for k in range(6):
            y = 24 + k * 9
            d.line([(12, y), (w - 14 - 8 * (k % 2), y)], fill=(90, 90, 100, 200), width=2)
            d.line([(w - 12, y - 3), (w - 9, y), (w - 5, y - 6)], fill=(180, 40, 36, 220), width=2)
    return KL.warstwa(im, rys)


@KL.klocek
def drzwi_closing(w=150, h=268, seed=917):
    """Metalowe skrzydło drzwi hali z przyklejonym kartonem CLOSING."""
    im = KL.drzwi(w, h, (96, 106, 108), styl="metal", seed=seed).copy()

    def rys(d):
        d.polygon([(14, h * 0.43), (w - 12, h * 0.41), (w - 10, h * 0.56), (16, h * 0.58)], fill=(240, 234, 220, 255),
                  outline=(150, 140, 120, 255))
        KL.napis(d, (w / 2, h * 0.495), "CLOSING", 25, (190, 34, 30), waga=900)
        d.rectangle([w / 2 - 20, h * 0.40, w / 2 + 20, h * 0.43], fill=(236, 226, 190, 230))
    return KL.warstwa(im, rys)


def dzwignia_kat(t, t_off):
    """Kąt dźwigni od pionu w górę: 0 — włączone (do góry), 180 — wyłączone (w dół); ruch ze szarpnięciem."""
    return 180.0 * A.ruch(A.okno(t, t_off - 0.12, t_off + 0.1), 0.15, 0.04)


def koniec_dzwigni(kat):
    r = math.radians(kat)
    return DZW_OS[0] + DZW_L * math.sin(r) * 0.25, DZW_OS[1] - DZW_L * math.cos(r)


def scena(st, w, t, t_off=None):
    """Hala: okna pod dachem, ściana z blachy, drzwi CLOSING, lampy (gasną po kolei od t_off), regał z taśmą, palety,
    skrzynka wyłącznika; szafa emulatora pośrodku z mrugającymi diodami. Zwraca geo szafy."""
    for o in OKNA:
        W.okno(st, o, KL.okno(o[2] - o[0], o[3] - o[1], (90, 92, 94), szpr=(4, 1), seed=921), KL.widok(o[2] - o[0] + 140, 220, "dachy", "noc", seed=923))
    W.drzwi(st, DRZWI, drzwi_closing(), KL.widok(360, 340, "parking", "noc", seed=925))
    W.sciana(st, _sciana())
    W.podloga(st, KL.podloga(2400, 170, "beton", (120, 118, 112), seed=927))
    for i, x in enumerate(LAMPY):
        gasnie = None if t_off is None else t_off + (0.37, 0.17, 0.02)[i]  # od wyłącznika (z prawej) w lewo
        k = 1.0 if gasnie is None else (1.0 - A.okno(t, gasnie, gasnie + 0.06)) * (1.0 + 0.6 * A.puls(t, gasnie - 0.08, 0.02, 0.03, 0.03))
        W.lampa(st, t, x, KL.lampa("stozek", (88, 96, 92)), h=96, y=30, seed=930 + i, swiatlo_=(1.0, 0.9, 0.66), alpha=0.3 * k, w_swiatla=520)
    W.mebel(st, t, "regał", "l96_regal", (regal_pusty(), {}), 240, 400, rzad="przy_scianie", glebia=3.0)
    for k_, (dl, x, y, rot) in enumerate(((300, 240, 420, 28), (300, 240, 420, -28))):
        W.deko(st, f"taśma {k_}", tasma(dl), x, y, w=dl, p=U_P("przy_scianie", 3.0) + 0.004, anchor=(0.5, 0.5), rot=rot, cien=(2, 3, 3, 0.35))
    for k_ in range(4):
        W.mebel(st, t, f"paleta {k_}", f"l96_paleta{k_}", (paleta(seed=905 + k_), {}), 430 + (k_ % 2) * 6, 34, rzad="przy_scianie",
                glebia=1.0, y=W.STOPY - 34 * k_)
    W.deko(st, "skrzynka wyłącznika", skrzynka(), SKRZYNKA[0], SKRZYNKA[1] - 75, h=150)
    geo = W.mebel(st, t, "szafa emulatora", "l96_emu", (W.szafa_emulatora(), {}), SZAFA_X, SZAFA_H, rzad="przy_scianie")
    W.rampa(st)
    return geo


def U_P(rzad, glebia=0.0):
    return W.U.RZEDY_WNETRZA[rzad] + 0.003 * glebia


def s_ikos_sejf(st, w, t, T):
    """PP → PŚ: hala zamykanej firmy, likwidator przy ostatniej szafie emulatora; od pierwszej klatki Jensen wchodzi
    z lewej (kamera idzie z nim), na „bought” przykłada czek do szafy; na „emulator” likwidator przykleja kartkę SOLD; na „shut down” idzie do skrzynki
    i zrywa główny wyłącznik — lampy gasną po kolei, świecą tylko diody szafy; Jensen kładzie dłoń na szafie,
    likwidator wychodzi w prawo; kamera podjeżdża do szafy."""
    t_bo, t_em, t_shut = sl("ikos_sejf", "bought"), sl("ikos_sejf", "emulator"), sl("ikos_sejf", "shut")
    A.kadr(st, t, T, "PP", na=(720, 430), do=(680, 450), typ_do="PS", ruch_="przejazd", od=t_shut + 0.2, przez=2.6, seed=73,
           wstrzas=[(t_em, 3.0), (t_shut, 4.0)], wejscie=(-80, 0, 1.0))
    geo = scena(st, w, t, t_off=t_shut)
    p_szafy = U_P("przy_scianie")
    ciemno = A.gladko(A.okno(t, t_shut, t_shut + 0.5))
    W.diody_emulatora(st, geo, t, p_szafy + 0.002, alpha=0.85 + 0.15 * ciemno)
    if ciemno > 0:
        st.put(W.J.glow(), *geo(115, 120), p_szafy + 0.003, w=320, anchor=(0.5, 0.5), mode="add", alpha=0.22 * ciemno,
               shadow=None, tint=(0.35, 1.0, 0.45))
    # dźwignia wyłącznika
    kat = dzwignia_kat(t, t_shut)
    st.put(KL.spr("dźwignia", dzwignia()), DZW_OS[0], DZW_OS[1], W.P_DEKO + 0.004, h=DZW_L + 12, anchor=(0.5, 0.86),
           rot=-kat, shadow=(2, 3, 3, 0.4))
    if t >= t_shut:
        SW.iskry(st, t, t_shut, DZW_OS[0], DZW_OS[1] + 30, p=W.P_DEKO + 0.006, seed=96)

    # Jensen wchodzi z lewej, przykłada czek do szafy, potem kładzie dłoń na szafie w ciemności
    czek_xy = geo(*CZEK_UV)
    t_cz = t_bo + 0.35
    ch = A.chod(t, (-0.45, -150), (t_bo + 0.05, X_JEN), krok=7, pochyl=2)
    przod = A.siega(czek_xy, t, t_bo, t_cz, t_cz + 0.1, t_cz + 0.45, kat0=34)
    if t >= t_shut + 0.6:
        przod = A.siega(geo(*DLON_UV), t, t_shut + 0.6, t_shut + 1.1, kat0=8)
    jen = K.lalka(st, t, "jensen_mlody", "jensen_mlody", flip=1, przod=przod, tyl=6,
                  mina=[(0.0, "neutral"), (t_em + 0.1, "radosc"), (t_shut + 0.3, "neutral"), (t_shut + 1.3, "radosc")],
                  kiwa=6 + 8 * A.puls(t, t_em + 0.1, 0.12, 0.2, 0.3), **ch)
    if t < t_cz and jen is not None:
        W.w_dloni(st, t, "czek w dłoni", czek_nv(), jen, (0.12, 0.5), 36)
    elif t >= t_cz:
        W.rzecz(st, t, "czek na szafie", czek_nv(), czek_xy[0], czek_xy[1], 36, p_szafy + 0.004, anchor=(0.12, 0.5), rot=-4)
    if ciemno > 0 and jen is not None:  # zielona poświata diod na twarzy
        st.put(W.J.glow(), *jen["punkt"](140, 130), jen["p"] + 0.004, w=150, anchor=(0.5, 0.5), mode="add", alpha=0.16 * ciemno,
               shadow=None, tint=(0.4, 1.0, 0.5))

    # likwidator: kartka SOLD, potem wyłącznik i wyjście w prawo
    sold_xy = geo(*SOLD_UV)
    t_ido, t_przy = t_em + 0.7, t_shut - 0.45
    ch_l = A.chod(t, (t_ido, X_LIK), (t_przy, 985), (t_shut + 0.55, 985), (t_shut + 2.6, 1460), krok=6, pochyl=2)
    flip_l = A.zwrot(t, t_ido - 0.25, -1, 1, 0.25)
    if t < t_ido:
        przod_l = A.siega(sold_xy, t, t_em - 0.4, t_em, t_em + 0.15, t_em + 0.5, kat0=40)
    else:
        przod_l = A.siega(koniec_dzwigni(kat), t, t_przy - 0.05, t_shut - 0.12, t_shut + 0.2, t_shut + 0.55, kat0=8)
    lik = K.lalka(st, t, "likwidator", "likwidator", flip=flip_l, przod=przod_l, tyl=26, kiwa=6,
                  mina=[(0.0, "neutral")], **ch_l)
    if lik is not None:
        W.w_dloni(st, t, "podkładka", podkladka(), lik, (0.5, 0.15), 54, reka="tyl")
        if t < t_em:
            odwr = t >= t_em - 0.22  # obraca kartkę napisem do szafy w połowie zamachu
            W.w_dloni(st, t, "kartka SOLD w dłoni", kartka_sold() if odwr else kartka_rewers(), lik, (0.08, 0.5), 50, napis=odwr)
    if t >= t_em:
        q = A.puls(t, t_em, 0.04, 0.05, 0.25)
        W.rzecz(st, t, "kartka SOLD na szafie", kartka_sold(), sold_xy[0], sold_xy[1], 50 * (1 + 0.12 * q), p_szafy + 0.005,
                anchor=(0.92, 0.5), rot=6)  # chwyt jak w dłoni lalki patrzącej w lewo (lustro chwytu w w_dloni)

    st.spot = (690, 440, p_szafy, 330, 0.84 * ciemno) if ciemno > 0 else None
    W.swiatlo(st, w, t, dim=0.95 - 0.3 * ciemno, extra=(1.0, 0.97, 0.92))
