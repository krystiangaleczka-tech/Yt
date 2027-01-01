"""Finał: stoisko z ujęcia 1 z lupami (odpowiedz), sąd i Caracas (pogrzeb)."""
import math

import ruch as M
import rysunki_kraj as D
import rzeczy as RZ
import tlum as T
import u_pracownia as PR
import u_stoisko as US
import u_wybrzeze as WY
from PIL import ImageDraw
from rysunki_kraj import ATRAMENT, CZERW, KREM, ZLOTO, hat, kawalek, klej, napis, nowy, pr_, px, wytnij
from u_stoisko import KX, KY, PAL_X, PAL_Y
from wspolne import Image, Kamera, Spr, arkusz, back, clamp, drga, ease, klad, koniec, krzywa, lerp, mrugniecie, plotno, pr, sh, sznur, szum, tor, wej, winieta, wyh, zrob

RY = arkusz()
ZIE = 966


@RY
def umowa(tyt="CONTRACT"):
    """Umowa albo wyrok z okrągłą pieczęcią. Kotwica: środek; pieczęć w (0, +92)."""
    w, h, cx = 300, 380, 150
    im = kawalek(w, h, krzywa([(10, 12), (150, 6), (290, 12), (286, 190), (290, 368), (150, 374), (10, 368), (14, 190)], 5), (250, 241, 214), 11, "gladki", edge=5)
    napis(im, tyt, cx, 48, 44 if len(tyt) < 9 else 40, ATRAMENT)
    RZ.kr(im, [((36, 88 + j * 19), (264 - 60 * (j % 4 == 3), 88 + j * 19)) for j in range(7)], ATRAMENT, 0.5, 3)
    s = RZ.pieczec(120)
    k = 0.50 * px(1000) / 1000 / s.ppu
    m = s.im.resize((round(s.im.size[0] * k), round(s.im.size[1] * k)), Image.LANCZOS)
    l = Image.new("RGBA", im.size, (0, 0, 0, 0))
    l.paste(m, (px(cx) - m.size[0] // 2, px(282) - m.size[1] // 2))
    im.alpha_composite(l)
    return zrob(im, (cx, 190), 1.0, kontur=2.6)[0]


@RY
def szklo():
    """Lupa z prawdziwie przezroczystym szkłem. Kotwica: środek szkła; trzonek w dół."""
    w, h, cx, cy, r = 220, 380, 110, 110, 84
    im = nowy(w, h)
    im = klej(im, kawalek(w, h, pr_(cx - 11, cy + r + 4, cx + 11, cy + 240), (92, 56, 40), 21, edge=2))
    d = ImageDraw.Draw(im)
    d.ellipse([px(cx - r), px(cy - r), px(cx + r), px(cy + r)], fill=(214, 236, 240, 46))
    d.arc([px(cx - 66), px(cy - 66), px(cx + 66), px(cy + 66)], 195, 250, fill=(255, 255, 255, 210), width=px(6))
    d.ellipse([px(cx - r - 8), px(cy - r - 8), px(cx + r + 8), px(cy + r + 8)], outline=ZLOTO + (255,), width=px(14))
    d.ellipse([px(cx - r - 9), px(cy - r - 9), px(cx + r + 9), px(cy + r + 9)], outline=(110, 74, 30, 255), width=px(2.6))
    return zrob(im, (cx, cy), 1.0, kontur=0)[0]


@RY
def w_szkle(co):
    """To, co widać powiększone w szkle: "cena", "bank", "umowa" albo "oko". Koło. Kotwica: środek."""
    w, r = 200, 82
    im = Image.new("RGBA", (px(w), px(w)), (0, 0, 0, 0))
    b = Image.new("RGBA", im.size, (252, 246, 226, 255))
    if co == "cena":
        napis(b, "2s 3d", 100, 104, 62, CZERW)
    elif co == "bank":
        napis(b, "6%", 100, 104, 92, CZERW)
    elif co == "umowa":
        s = RZ.pieczec(120)
        k = 0.62 * px(1000) / 1000 / s.ppu
        m = s.im.resize((round(s.im.size[0] * k), round(s.im.size[1] * k)), Image.LANCZOS)
        b.alpha_composite(m, (px(100) - m.size[0] // 2, px(100) - m.size[1] // 2))
    else:
        b = Image.new("RGBA", im.size, (244, 200, 170, 255))
        d = ImageDraw.Draw(b)
        d.ellipse([px(40), px(58), px(160), px(150)], fill=(255, 255, 250, 255), outline=ATRAMENT + (255,), width=px(5))
        d.ellipse([px(76), px(78), px(124), px(132)], fill=(40, 32, 36, 255))
        d.ellipse([px(100), px(86), px(114), px(102)], fill=(255, 255, 255, 255))
        d.line([(px(34), px(58)), (px(100), px(42)), (px(166), px(56))], fill=(92, 58, 40, 255), width=px(11))
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).ellipse([px(100 - r), px(100 - r), px(100 + r), px(100 + r)], fill=255)
    im.paste(b, (0, 0), m)
    return Spr(im, px(1000) / 1000, px(100), px(100))


@RY
def ptaszek():
    """Zielony znak „sprawdzone”. Kotwica: środek."""
    im = kawalek(130, 120, krzywa([(12, 62), (28, 48), (50, 72), (100, 10), (120, 24), (54, 108)], 4), (70, 148, 84), 31, "gladki", edge=3)
    return zrob(im, (65, 60), 1.0, kontur=2.6)[0]


# ---------- odpowiedz ----------
# słowa lektora: who buys 0,0–0,3 · a country 1,1 · isn't there 1,9–2,3 · Careful people 2,7–3,0 · price 4,6 · bank 5,3 · contract 6,5 · Each 6,9 · thought someone else 8,0–8,8 · checked 9,6 · the map 10,3
TRZ = (105, 50, 105)  # kierunek trzonka lupy w stopniach: 90 = poziomo w prawo, mniej = w dół; dłoń jest na jego końcu
ODPADA, OKO_, SPR, KAZDY, KCIUK, MAPA_, PIEC_ = 1.96, 2.62, (3.90, 5.02, 6.14), 6.92, (8.02, 8.26, 8.50), 9.86, 11.10
PAN = [("bankier0", 118, 0.555), ("bankier2", 352, 0.545), ("bankier1", 574, 0.555)]
RZX = (150, 372, 566)  # gdzie na ladzie stoi cena, obligacja, umowa
RZY = KY - 34
UM = 0.40  # skala umowy


def kam_odpowiedz(t):
    import u_paryz as PA
    k = PA.kam_urzednik(8.66)
    seal = (RZX[2], RZY + 92 * UM)
    p0 = M.wprost(M.kadr_za(k, (PA.PX2 + 2, PA.PY2 + 12), seal, 1.0), (330, 540, 0.98))
    x, y, z = M.kam_tor(t, [(0, p0), (0.30, p0), (1.60, (330, 540, 0.98), ease), (OKO_ - 0.1, (330, 544, 1.0)), (OKO_ + 0.22, (350, 600, 1.40), wyh), (SPR[0] - 0.34, (350, 600, 1.44)), (SPR[0] - 0.04, (RZX[0] + 30, 660, 2.10), wyh), (SPR[1] - 0.24, (RZX[0] + 34, 660, 2.16)), (SPR[1], (RZX[1] + 10, 660, 2.10), wyh),
                          (SPR[2] - 0.24, (RZX[1] + 14, 660, 2.16)), (SPR[2], (RZX[2] - 10, 660, 2.10), wyh), (KAZDY - 0.10, (RZX[2] - 10, 660, 2.16)), (KAZDY + 0.36, (330, 544, 1.0), ease), (KCIUK[0] - 0.24, (330, 546, 1.02)), (KCIUK[0] + 0.04, (330, 616, 1.62), wyh), (MAPA_ - 0.2, (330, 612, 1.70)), (MAPA_ + 0.6, (PAL_X + 20, PAL_Y + 34, 2.20), ease), (PIEC_ - 0.1, (PAL_X + 16, PAL_Y + 32, 2.34)), (12.1, p0, ease), (13, p0)])
    return Kamera(x, y, z)


def szk(i, t):
    """Środek szkła nad rzeczą i: wodzi po niej."""
    return RZX[i] + (0, 34, 0)[i] + 7 * math.sin(t * 2.2 + i) * ease(pr(t, 0.8, 0.5)), RZY + (0, -6, 92 * UM)[i]


def odpowiedz(t):
    """Pieczęć na umowie pod lupą · odjazd: stoisko z ujęcia 1, trzej panowie z lupami tyłem do mapy, Chris obok · pałac odpada, za nim dżungla, nikt się nie odwraca · lupy do oczu ·
    cena, bank, umowa: przy każdym ptaszek · każdy wskazuje kciukiem sąsiada · najazd na dziurę w mapie nad ich głowami · powrót na pieczęć."""
    kam = kam_odpowiedz(t)
    v = int(t * 8 + 1e-6) % 3
    can = plotno((116, 92, 128), 11)
    US.ulica(can, t, kam)
    kat = tor(t, [(0, 6), (ODPADA, 6), (ODPADA + 0.18, -96, wej)]) + drga(t, ODPADA + 0.18, 26, 2.2, 2.6) if t > ODPADA else 6
    US.stragan(can, t, v, kam, kat=min(kat, -60) if t > ODPADA + 0.18 else kat)
    if t > MAPA_ + 0.1:  # ślepia w dżungli
        for x, y, s, a in ((-30, 4, 0.66, 0.30), (26, -22, 0.52, 0.52)):
            o = back(pr(t, MAPA_ + a, 0.12), 2.4) * (0.1 if MAPA_ + a + 0.44 < t < MAPA_ + a + 0.52 else 1)
            if o > 0:
                klad(can, D.oczy(), PAL_X + x + 3 * math.sin(t * 5), PAL_Y + y, kam, 1.0, 0, s, s * o)
    # panowie między mapą a ladą
    rzeczy, lalki = ("cena", "bank", "umowa"), []
    for i, (kto, x, s) in enumerate(PAN):
        a = SPR[i]
        pas = ZIE - (M.BIODRO - 4) * s
        cx, cy = szk(i, t)
        tr = math.radians(TRZ[i])
        nad = ((cx + 87 * math.sin(tr) - x) / s, (cy + 87 * math.cos(tr) - pas) / s)  # dłoń na trzonku, gdy szkło jest nad rzeczą
        oko = ease(pr(t, OKO_ + 0.05 * i, 0.22)) * (1 - ease(pr(t, OKO_ + 0.92 + 0.04 * i, 0.22)))
        kc = ease(pr(t, KCIUK[i], 0.22))
        op = ease(pr(t, KAZDY + 0.1 + 0.05 * i, 0.4))
        p = dict(s=s, mina="neutral", wz=(0, 7), sq=0.008 * math.sin(t * 2.6 + i), grot=2 * math.sin(t * 1.1 + i), lean=4 * math.sin(t * 0.8 + i), mrug=mrugniecie(t + 0.3 * i, 0.8, 2.3, 5.6, 7.5, 9.1, 11.5))
        lp = tor(oko, [(0, nad), (0.3, (268, -196)), (0.6, (250, -330)), (1, (150, -330))])
        lp = (lerp(lp[0], 134, op), lerp(lp[1], -20, op))
        if a < t < a + 0.5:
            p["grot"] += 9 * math.sin(math.pi * pr(t, a + 0.12, 0.34))
        p["wP"] = lp
        p["wL"] = (-150, -30)
        if i == 2 and kc > 0:
            p["wL"], p["dL"] = tor(kc, [(0, (-150, -30)), (0.5, (-236, -120)), (1, (-262, -290))]), "otwarta"
        elif kc > 0:
            p["wP"], p["dP"] = tor(kc, [(0, lp), (0.5, (236, -120)), (1, (262, -290))]), "otwarta"
            lp = p["wP"]
        if t > KAZDY + 0.3:
            p["wz"] = (0.01, 0) if kc < 0.5 else ((-6, 0) if i == 2 else (6, 0)) if t < KCIUK[i] + 0.7 else (0.01, 0)
            p["mina"] = "neutral" if kc < 0.5 else "radosc" if t < KCIUK[i] + 1.1 else "neutral"

        def z_lupa(c, info, i=i, oko=oko):  # szkło przy oku
            d = info["rece"]["P"]["dlon"]
            klad(c, w_szkle("oko"), d[0] - 6, d[1] - 92, kam, 1.0, 0, 0.46, 0.46)
            klad(c, szklo(), d[0] - 6, d[1] - 92, kam, 1.0, 0, 0.46, 0.46)
        M.cala(can, t, v, kam, kto, x, ZIE, p, z_lupa if oko > 0.5 else None)
        lalki.append((kto, x, p, oko, op))
    klad(can, US.kram(), KX, KY, kam, 1)
    # rzeczy na ladzie i lupy nad nimi
    klad(can, D.cena(), RZX[0], RZY - 26, kam, 1.01, 3 * math.sin(t * 1.4), 1.0, 1.0)
    klad(can, T.obligacja(), RZX[1], RZY + 8, kam, 1.01, -3, 0.40, 0.40)
    klad(can, umowa(), RZX[2], RZY, kam, 1.01, 0, UM, UM)
    for i, (kto, x, p, oko, op) in enumerate(lalki):
        if oko <= 0.5:  # szkło nad rzeczą, dłoń na trzonku; potem lupa zostaje na ladzie
            cx, cy = szk(i, t)
            lx, ly, r = lerp(cx, RZX[i] + (56, 96, 62)[i], op), lerp(cy, KY + 26, op), lerp(-TRZ[i], (-96, 96, -96)[i], op)
            if op < 0.5:
                klad(can, w_szkle(rzeczy[i]), lx, ly, kam, 1.02, 0, 0.46, 0.46)
            klad(can, szklo(), lx, ly, kam, 1.02, r, 0.46 * lerp(1, 0.86, op), 0.46 * lerp(1, 0.86, op))
            if op < 0.5:
                M.reka_nad(can, v, kam, kto, x, ZIE, p)
        if t > SPR[i] + 0.42:
            q = back(pr(t, SPR[i] + 0.42, 0.18), 2.2)
            klad(can, ptaszek(), RZX[i] + 42, RZY - 74, kam, 1.03, 6 * math.sin(t * 2 + i), 0.46 * q, 0.46 * q)
    chris_od(can, t, v, kam)
    # komar wylatuje z dziury, kiedy na nią patrzymy
    if t > MAPA_ + 0.75:
        u = pr(t, MAPA_ + 0.75, 1.5)
        klad(can, D.komar(int(t * 24) % 2), PAL_X + 10 + 330 * u + 26 * math.sin(u * 14), PAL_Y - 20 + 300 * u * u + 20 * math.cos(u * 11), kam, 1.03, 0, 0.36, 0.36)
    winieta(can, sila=140)
    im = koniec(can, kam)
    return M.smuga(im, kam_odpowiedz(t - 1 / 24), kam) if t > 0.05 else im


def chris_od(can, t, v, kam):
    """Chris obok lady: widzi, że pałac odpadł, chce pokazać, nikt nie patrzy."""
    s, x = 0.60, -104
    p = dict(s=s, sq=0.008 * math.sin(t * 3), mina="neutral", wP=(132, 24), wL=(-132, 24))
    if t > ODPADA + 0.1:
        w = ease(pr(t, ODPADA + 0.16, 0.26)) * (1 - ease(pr(t, KAZDY + 1.4, 0.4)))
        a, b = tor(w, [(0, (132, 24)), (0.5, (250, -190)), (1, (236, -420))])
        p.update(wP=(a, b), dP="otwarta" if w > 0.4 else "piesc", mina="zdziwienie" if t < ODPADA + 0.9 else "neutral")
        p["grot"] = 5 * ease(pr(t, ODPADA + 0.2, 0.3))
    p["wz"] = (6, 2) if t < ODPADA else (6, -5) if t < ODPADA + 0.6 else (7, 1) if t < KAZDY + 0.6 else (7, 0) if t < 9.4 else (6, -5)
    p["mrug"] = p["mina"] == "neutral" and mrugniecie(t, 1.0, 3.4, 7.3, 9.0)
    if t > KCIUK[2] + 0.3:  # rozkłada ręce
        k = ease(pr(t, KCIUK[2] + 0.3, 0.3))
        a, b = tor(k, [(0, (132, 24)), (1, (226, -150))])
        p.update(wP=(a, b), wL=(-a, b), dP="otwarta", dL="otwarta", grot=6 * k)
    M.cialo(can, t, v, kam, x, ZIE, p)


def dz_odpowiedz(S_):
    from dzwieki import komar, papier, pop, skrzyp, stuk, swist
    S_.dodaj(skrzyp(240, 0.2), ODPADA, 0.30, 240)
    S_.dodaj(stuk(180, 0.12), ODPADA + 0.18, 0.40, 240)
    for i in range(3):
        S_.dodaj(stuk(520, 0.05), OKO_ + 0.2 + 0.05 * i, 0.18, 150 + 200 * i)
        S_.dodaj(swist(0.18, 500, 1700), SPR[i] - 0.2, 0.14, RZX[i])
        S_.dodaj(pop(520 + 60 * i), SPR[i] + 0.42, 0.40, RZX[i])
        S_.dodaj(papier(0.12), KCIUK[i], 0.16, RZX[i])
    S_.dodaj(komar(1.6), MAPA_ + 0.75, 0.10, 400)


# ---------- pogrzeb ----------
# słowa lektora: the court 0,0–0,3 · lets him go 1,1–1,5 · in the end 2,6–3,0 · Venezuela 3,4 · old soldier 4,6–5,0 · general's pension 5,7–6,1 · buries him 6,5–6,9 · cathedral 8,4 · A real one 8,8–9,6
WYROK, BRAMKA, SKLADA, WENEZ, RENTA, KATAF, PADA_, PRAWD, ZWIJA = 0.92, 1.44, 2.62, 3.30, 5.36, 6.30, 8.50, 9.14, 10.62
SAX, CAX, KTX = 330, 330, 1560  # sąd i Caracas w tym samym miejscu, katedra dalej w prawo
GX_ = 700  # MacGregor w sądzie i potem na placu


@RY
def sad_panel():
    """Odcinek ciemnej boazerii, powtarzany obok siebie co 312. Kotwica: środek dołu."""
    w, h = 324, 900
    im = kawalek(w, h, pr_(0, 4, w, h - 4), (92, 62, 50), 41, edge=2)
    for j in range(2):
        x = 20 + 156 * j
        for y0, y1 in ((60, 470), (510, 860)):
            im = klej(im, kawalek(w, h, pr_(x, y0, x + 128, y1), (112, 76, 58), 42 + j + y0, edge=4), 0.4)
            RZ.kr(im, [((x + 14, y0 + 16), (x + 114, y0 + 16)), ((x + 114, y0 + 16), (x + 114, y1 - 16)), ((x + 114, y1 - 16), (x + 14, y1 - 16)), ((x + 14, y1 - 16), (x + 14, y0 + 16))], (70, 44, 38), 0.7, 3)
    im = klej(im, kawalek(w, h, pr_(0, 476, w, 502), (136, 94, 66), 90, edge=2))
    return zrob(im, (w / 2, 890), 1.0, kontur=0, cien_=False)[0]


@RY
def godlo():
    """Tarcza z wagą. Kotwica: środek."""
    w, h, cx = 210, 250, 105
    im = kawalek(w, h, krzywa([(15, 40), (cx, 14), (195, 40), (189, 160), (cx, 230), (21, 160)], 6), (190, 146, 74), 91, edge=4)
    im = klej(im, kawalek(w, h, krzywa([(35, 58), (cx, 36), (175, 58), (169, 152), (cx, 206), (41, 152)], 6), (138, 40, 44), 92, "gladki", edge=3))
    for z_ in (-1, 1):
        RZ.kr(im, [((cx, 72), (cx + z_ * 46, 82)), ((cx + z_ * 46, 82), (cx + z_ * 44, 126)), ((cx + z_ * 28, 126), (cx + z_ * 60, 126))], ZLOTO, 1, 5)
    RZ.kr(im, [((cx, 58), (cx, 170))], ZLOTO, 1, 7)
    return zrob(im, (cx, h / 2), 1.0, kontur=2.4)[0]


@RY
def lawa_s():
    """Wysoki stół sędziowski. Kotwica: środek tylnej krawędzi blatu."""
    w, h = 640, 420
    im = kawalek(w, h, pr_(34, 40, w - 34, h - 6), (74, 46, 40), 101, edge=4)
    for j in range(3):
        im = klej(im, kawalek(w, h, pr_(64 + 176 * j, 84, 212 + 176 * j, h - 40), (96, 62, 48), 102 + j, edge=4), 0.4)
    im = klej(im, kawalek(w, h, [(30, 4), (w - 30, 4), (w - 4, 50), (4, 50)], (150, 102, 68), 106, edge=4))
    return zrob(im, (w / 2, 6), 1.0, kontur=2.8)[0]


@RY
def barierka(kl):
    """Ława oskarżonych: "przod" balustrada albo "bramka" (kotwica: dolny lewy róg przy zawiasie)."""
    if kl == "bramka":
        w, h = 150, 270
        im = nowy(w, h)
        for x in (12, 48, 84, 120):
            im = klej(im, kawalek(w, h, pr_(x, 30, x + 14, 262), (132, 88, 58), 111 + x, edge=2), 0.3)
        im = klej(im, kawalek(w, h, pr_(4, 14, 146, 40), (164, 112, 72), 115, edge=3))
        return zrob(im, (8, 262), 1.0, kontur=2.4)[0]
    w, h = 330, 280
    im = nowy(w, h)
    for j in range(8):
        im = klej(im, kawalek(w, h, pr_(16 + 40 * j, 40, 32 + 40 * j, 272), (132, 88, 58), 121 + j, edge=2), 0.3)
    im = klej(im, kawalek(w, h, pr_(4, 18, w - 4, 48), (164, 112, 72), 130, edge=3))
    return zrob(im, (w / 2, 272), 1.0, kontur=2.6)[0]


@RY
def gory():
    """Góry nad Caracas i tarasy domów. Kotwica: środek dołu."""
    w, h = 1900, 620
    im = nowy(w, h)
    for k_, (kol, q) in enumerate((((126, 158, 148), [(-20, 610), (0, 320), (240, 150), (420, 240), (640, 60), (860, 190), (1080, 40), (1340, 210), (1560, 110), (1920, 290), (1920, 610)]), ((98, 142, 112), [(-20, 610), (0, 430), (300, 300), (560, 380), (840, 270), (1140, 370), (1460, 290), (1920, 420), (1920, 610)]))):
        im = klej(im, kawalek(w, h, krzywa(q, 5), kol, 141 + k_, edge=5))
    return zrob(im, (w / 2, 610), 1.0, kontur=2.4)[0]


@RY
def dom_c(v):
    """Kolonialny dom z dachówką. Kotwica: środek dołu."""
    w, h = (330, 400, 360)[v], (340, 300, 380)[v]
    kol = ((244, 214, 150), (236, 176, 146), (198, 218, 206))[v]
    im = kawalek(w, h, pr_(16, 70, w - 16, h - 4), kol, 151 + v, edge=4)
    im = klej(im, kawalek(w, h, [(0, 78), (30, 14), (w - 30, 14), (w, 78)], (186, 92, 64), 154 + v, edge=4))
    RZ.kr(im, [((30 + j * 26, 18), (14 + j * (w - 28) / ((w - 56) // 26), 74)) for j in range((w - 60) // 26 + 1)], (136, 58, 44), 0.7, 3)
    n = 3
    for j in range(n):
        x = w * (j + 0.5) / n
        im = klej(im, kawalek(w, h, [(x - 24, h - 6 if j == 1 else h - 90), (x - 24, 150), (x, 128), (x + 24, 150), (x + 24, h - 6 if j == 1 else h - 90)], (94, 66, 62), 157 + v + j, "gladki", edge=3), 0.25)
        im = klej(im, kawalek(w, h, pr_(x - 32, h - 92, x + 32, h - 80), sh(kol, 1.1), 161 + j, "gladki", edge=2), 0.2) if j != 1 else im
    return zrob(im, (w / 2, h - 4), 1.0, kontur=2.6)[0]


@RY
def katedra_c():
    """Prawdziwa, kamienna katedra w Caracas: jedna wysoka wieża z boku, fasada, cienie i spoiny. Kotwica: środek dołu."""
    w, h = 980, 1010
    k = (214, 198, 170)
    im = kawalek(w, h, [(250, 1000), (250, 520), (430, 470), (560, 372), (690, 470), (870, 520), (870, 1000)], k, 171, edge=6, contrast=1.1)
    wz_ = kawalek(w, h, [(90, 1000), (90, 330), (112, 326), (112, 190), (274, 190), (274, 326), (296, 330), (296, 1000)], sh(k, 0.95), 172, edge=6, contrast=1.1)
    im = klej(im, wz_)
    im = klej(im, kawalek(w, h, krzywa([(108, 196), (130, 120), (193, 74), (256, 120), (278, 196)], 6), (150, 96, 74), 174, edge=4))
    d = ImageDraw.Draw(im)
    F = lambda c: tuple(int(q) for q in c[:3]) + (255,)
    for a in (pr_(189, 18, 197, 82), pr_(174, 34, 212, 42)):
        d.polygon([(px(x), px(y)) for x, y in a], fill=(70, 60, 64, 255))
    for x0, y0, x1 in ((80, 330, 306), (80, 560, 306), (80, 780, 306), (240, 520, 880), (240, 760, 880)):  # gzymsy z cieniem
        d.rectangle([px(x0), px(y0 + 18), px(x1), px(y0 + 26)], fill=F(sh(k, 0.66)))
        d.rectangle([px(x0), px(y0), px(x1), px(y0 + 18)], fill=F(sh(k, 1.12)), outline=F(sh(k, 0.6)), width=px(2))
    for x, y0, y1, r in ((193, 226, 320, 30), (193, 400, 520, 26), (193, 620, 740, 26), (360, 600, 720, 30), (760, 600, 720, 30), (360, 830, 1000, 46), (760, 830, 1000, 46), (560, 800, 1000, 78)):
        luk = lambda q_: [(x - r - q_, y1), (x - r - q_, y0 + r)] + [(x - (r + q_) * math.cos(b), y0 + r - (r + q_) * math.sin(b)) for b in (0.3, 0.6, 0.9, 1.2, 1.57, 1.94, 2.24, 2.54, 2.84)] + [(x + r + q_, y0 + r), (x + r + q_, y1)]
        d.polygon([(px(a), px(b)) for a, b in luk(10)], fill=F(sh(k, 1.14)), outline=F(sh(k, 0.6)))
        d.polygon([(px(a), px(b)) for a, b in luk(0)], fill=(62, 46, 48, 255))
    im = klej(im, kawalek(w, h, RZ.elipsa_(560, 560 - 40, 44, 44), (88, 130, 146), 200, "gladki", edge=3))
    RZ.kr(im, [((560, 520), (560 + 43 * math.cos(a), 520 + 43 * math.sin(a))) for a in (j * math.pi / 6 for j in range(12))], sh(k, 1.1), 1, 4)
    RZ.kr(im, [((256, y), (866, y)) for y in range(590, 990, 34)] + [((96, y), (290, y)) for y in range(370, 990, 34)] + [((280 + 62 * j + 31 * (y // 34 % 2), y), (280 + 62 * j + 31 * (y // 34 % 2), y + 34)) for y in range(590, 960, 34) for j in range(9)], (150, 132, 106), 0.5, 2)
    hat(im, 850, 540, 30, 0, 14, 22, -10, (120, 100, 80), 0.5, 2.4)
    hat(im, 280, 360, 40, 0, 14, 16, -8, (120, 100, 80), 0.5, 2.4)
    return zrob(im, (560, 1000), 1.0, kontur=3.0)[0]


@RY
def dzwon_():
    im = kawalek(90, 100, krzywa([(45, 8), (64, 22), (68, 60), (84, 84), (6, 84), (22, 60), (26, 22)], 5), (196, 150, 70), 211, "gladki", edge=3)
    return zrob(im, (45, 10), 1.0, kontur=2.2)[0]


@RY
def katafalk():
    """Trumna na podwyższeniu, przykryta suknem w barwach Wenezueli. Kotwica: środek dołu."""
    w, h = 560, 330
    im = kawalek(w, h, [(20, 322), (50, 262), (510, 262), (540, 322)], (120, 108, 104), 221, edge=4)
    im = klej(im, kawalek(w, h, [(70, 266), (96, 214), (464, 214), (490, 266)], (98, 84, 84), 222, edge=4))
    im = klej(im, kawalek(w, h, [(84, 218), (106, 118), (454, 118), (476, 218)], (96, 60, 44), 223, edge=4))
    for j, k_ in enumerate(((240, 196, 74), (52, 78, 138), (190, 52, 48))):
        im = klej(im, kawalek(w, h, krzywa([(150, 106 + 34 * j), (280, 102 + 34 * j), (410, 106 + 34 * j), (418, 142 + 34 * j), (280, 138 + 34 * j), (142, 142 + 34 * j)], 4), k_, 224 + j, "gladki", edge=3), 0.4)
    return zrob(im, (w / 2, 322), 1.0, kontur=2.8)[0]


def kam_pogrzeb(t):
    seal = (SAX, 690 - 6 + 92 * 0.44)
    p0 = M.wprost(M.kadr_za(kam_odpowiedz(12.34), (RZX[2], RZY + 92 * UM), seal, 0.44 / UM), (KTX, 560, 0.94))
    x, y, z = M.kam_tor(t, [(0, p0), (0.14, p0), (WYROK, (500, 590, 1.08), ease), (SKLADA, (600, 590, 1.12), ease), (SKLADA + 0.9, (680, 580, 0.98), ease), (4.7, (700, 580, 1.0)), (5.3, (930, 640, 1.62), ease), (KATAF - 0.1, (936, 640, 1.70)), (KATAF + 1.0, (KTX, 580, 1.0), ease), (PADA_ - 0.1, (KTX, 580, 1.08)), (PRAWD + 0.3, (KTX - 10, 540, 0.90), ease), (ZWIJA, (KTX - 10, 520, 0.94)), (11.4, (KTX - 10, 560, 1.0), ease)])
    d = 8 * math.exp(-8 * (t - PADA_ - 0.44)) * (t > PADA_ + 0.44)
    return Kamera(x, y, z, *M.drgniecie(d, t))


BRUK_C = (206, 180, 140)


def plac(can, t, kam, od):
    """Caracas: tło podnosi się jak strona książki; od: 0–1 ile już stoi."""
    k = back(clamp(od), 1.0) if od < 1 else 1.0
    klad(can, RZ.odcien(gory(), (1.0, 1.0, 1.0)), 400, 900, kam, 0.45, 0, 1.0, k)
    klad(can, RZ.odcien(gory(), (1.0, 1.0, 1.0)), 2100, 900, kam, 0.45, 0, 1.0, k)
    for i, (v, x, s) in enumerate(((0, -420, 1.0), (1, -60, 1.0), (2, 330, 1.0), (0, 700, 1.0), (1, 1080, 0.96), (2, 2060, 1.0), (0, 2420, 1.0))):
        klad(can, dom_c(v), x, 884, kam, 0.80, 0, s, s * (back(clamp(od * 1.5 - 0.07 * i), 1.0) if od < 1 else 1.0))
    for x in (-560, 1330, 3220):
        klad(can, RZ.odcien(RZ.bruk(BRUK_C), (1, 1, 1)), x, 866, kam, 1.0, 0, 1.0, 1.0)
    for x, s, v in ((-200, 0.9, 0), (400, 0.80, 1), (1130, 0.86, 1)):
        klad(can, WY.palma(v), x, 900, kam, 0.92, 1.2 * math.sin(t * 1.3 + x), s, s * k)


def pogrzeb(t):
    """Czerwona pieczęć na wyroku · sędzia rozkłada ręce, bramka ławy oskarżonych otwiera się · sala składa się jak strona książki, za nią Caracas · stary MacGregor dostaje kapelusz i sakiewkę z rentą, kłania się ·
    kamera jedzie dalej: trumna z kapeluszem, za nią papierowa katedra z przewodnika · papierowa pada, za nią stoi kamienna, z dzwonem · bruk placu zaczyna się zawijać."""
    kam = kam_pogrzeb(t)
    v = int(t * 8 + 1e-6) % 3
    can = plotno((236, 214, 170), 31)
    sl = wej(pr(t, SKLADA, 0.46))  # sala składa się do przodu
    od = pr(t, SKLADA + 0.34, 0.80)
    if t > SKLADA + 0.3:
        klad(can, RZ.odcien(WY.slonce(), (1.0, 0.98, 0.94)), 860, 300, kam, 0.3, t * 4, 0.8, 0.8)
        plac(can, t, kam, od)
        katedry(can, t, kam)
    if sl < 1:
        for j in range(-3, 5):
            klad(can, sad_panel(), 460 + 312 * j, 950, kam, 0.98, 0, 1.0, 1 - sl)
        klad(can, godlo(), 700, 950 - 610 * (1 - sl), kam, 0.985, 0, 1.0, 1 - sl)
        for x in (400, 2290):
            klad(can, RZ.odcien(RZ.bruk((126, 104, 92)), (1, 1, 1)), x, 900, kam, 1.0, 0, 1.0, 1.0 - 0.98 * sl)
        sedzia_gra(can, t, v, kam, 1 - sl)
    if t > WENEZ - 0.16:
        y = tor(t, [(WENEZ - 0.16, -140), (WENEZ, 206, wej), (WENEZ + 0.2, 190, back), (KATAF, 190), (KATAF + 0.4, -200, wej)])
        if y > -190:
            for z_ in (-1, 1):
                sznur(can, kam, (560 + z_ * 150, -300), (560 + z_ * 150, y + 10), 4)
            klad(can, RZ.tabliczka("VENEZUELA", 58), 560, y, kam, 1.02, drga(t, WENEZ, 5, 3, 3), 1, 1)
    gregor(can, t, v, kam, sl)
    kataf(can, t, v, kam)
    if t > ZWIJA:  # brzegi bruku podnoszą się: następne ujęcie złoży z nich kanapę
        zwin(can, kam, ease(pr(t, ZWIJA, 0.9)) * 0.34, KTX - 10)
    winieta(can, (50, 34, 30), 130)
    im = koniec(can, kam)
    return M.smuga(im, kam_pogrzeb(t - 1 / 24), kam) if t > 0.05 else im


@RY
def plyta(z_):
    """Połowa placu jako strona książki, cała z bruku. Kotwica: dolny róg przy zewnętrznej krawędzi."""
    w, h = 860, 1060
    b = RZ.bruk(BRUK_C)
    im = Image.new("RGBA", (round(w * b.ppu), round(h * b.ppu)), BRUK_C + (255,))
    kr_ = round(150 * b.ppu)
    pas = b.im.crop((round(60 * b.ppu), round(b.ay + 10 * b.ppu), round((60 + w) * b.ppu), round(b.ay + 10 * b.ppu) + kr_))
    for j in range(math.ceil(im.size[1] / kr_)):
        im.paste(pas.transpose(Image.FLIP_LEFT_RIGHT) if j % 2 else pas, (0, j * kr_))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, im.size[0] - 1, im.size[1] - 1], outline=ATRAMENT + (255,), width=round(3 * b.ppu))
    return Spr(im, b.ppu, 0 if z_ < 0 else im.size[0], im.size[1])


def zwin(can, kam, u, cx):
    """Plac zamyka się jak książka: dwie strony z bruku wychodzą od brzegów kadru do środka; u = 1 zasłaniają wszystko."""
    if u <= 0:
        return
    for z_ in (-1, 1):
        klad(can, RZ.odcien(plyta(z_), (lerp(0.72, 1, u),) * 3), cx + z_ * 852, 1100, kam, 1.03, z_ * 5 * (1 - u), max(0.004, u), 1 + 0.10 * (1 - u))


def sedzia_gra(can, t, v, kam, k):
    """Sędzia za wysokim stołem; na „lets him go” rozkłada ręce. k: ile sali jeszcze stoi."""
    s, x, zie = 0.58, SAX, 900
    pas = zie - (M.BIODRO - 4) * s
    w = ease(pr(t, WYROK - 0.1, 0.36))
    a, b = tor(w, [(0, (86, -10)), (0.5, (190, -60)), (1, (240, -300))])
    p = dict(s=s, mina="neutral" if t < WYROK else "zdziwienie" if t < WYROK + 0.5 else "neutral", wz=1 if t > 0.5 else 0, wP=(a, b), wL=(-a, b), dP="otwarta" if w > 0.4 else "piesc", dL="otwarta" if w > 0.4 else "piesc", sq=0.03 * math.sin(math.pi * w) + 0.008 * math.sin(t * 3), grot=7 * w, mrug=mrugniecie(t, 0.5, 2.1))
    if k > 0.98:
        M.cala(can, t, v, kam, "sedzia", x, zie, p)
        klad(can, lawa_s(), x, 734, kam, 1.0, 0, 1.0, 0.62)
        klad(can, umowa("VERDICT"), x, 684, kam, 1.01, 0, 0.44, 0.44)
        return
    from wspolne import warstwa
    l = warstwa(can)  # cała scena sędziego składa się razem ze ścianą
    M.cala(l, t, v, kam, "sedzia", x, zie, p)
    klad(l, lawa_s(), x, 734, kam, 1.0, 0, 1.0, 0.62)
    klad(l, umowa("VERDICT"), x, 684, kam, 1.01, 0, 0.44, 0.44)
    y0 = kam.pkt(x, 990)[1]
    h = l.size[1]
    if k > 0.03:
        can.alpha_composite(l.transform(l.size, Image.AFFINE, (1, 0, 0, 0, 1 / k, y0 - y0 / k), Image.BILINEAR))


def gregor(can, t, v, kam, sl):
    """W ławie oskarżonych, potem stary na placu w Caracas: dostaje kapelusz z powrotem na głowę i sakiewkę."""
    if t > KATAF + 1.1:
        return
    s = 0.60
    x = tor(t, [(0, GX_), (BRAMKA + 0.24, GX_), (SKLADA - 0.06, GX_ + 230, lambda u: u), (9, GX_ + 230)])
    zie = ZIE + 2
    stary = t > SKLADA + 0.40  # siwieje, kiedy strona się obraca i zasłania go na moment
    p = dict(s=s, wz=-1 if t < BRAMKA else 0, mina="neutral", sq=0.008 * math.sin(t * 3), wP=(134, 24), wL=(-134, 24), mrug=mrugniecie(t, 0.7, 1.9, 3.9, 4.9))
    if BRAMKA + 0.24 < t < SKLADA - 0.06:
        p.update(chod=t * 1.7, dlk=80, wys=40, kier=1, wP=None, wL=None, mina="radosc")
    if t > RENTA - 0.3:
        k_ = ease(pr(t, RENTA - 0.3, 0.26))
        a, b = tor(k_, [(0, (134, 24)), (0.5, (230, -60)), (1, (196, -230))])
        ud = drga(t, RENTA + 0.02, 34, 3.4, 5) if t > RENTA + 0.02 else 0
        p.update(wP=(a, b + ud), dP="otwarta", mina="radosc" if t > RENTA + 0.05 else "neutral", wz=(5, 0) if t < RENTA + 0.3 else 0)
        p["grot"] = 4 * k_
    p["lean"] = 14 * math.sin(math.pi * pr(t, 4.10, 0.8)) if t < 5 else 0

    def cz(c, info):
        if stary:
            T.na_glowie(c, kam, info, s, 206, 0.92, p.get("lean", 0) + p.get("grot", 0))
        d = info["rece"]["P"]["dlon"]
        dl.append(d)
    dl = []
    M.cala(can, t, v, kam, "macgregor_st" if stary else "macgregor", x, zie, p, cz)
    if t > RENTA - 0.2:  # sakiewka spada, dłoń łapie ją za szyjkę
        q = wej(pr(t, RENTA - 0.2, 0.22))
        klad(can, sakiewka(), dl[0][0] + 6, lerp(dl[0][1] - 420, dl[0][1] + 108, q), kam, 1.0, 5 * math.sin(t * 3) + drga(t, RENTA + 0.02, 12, 3, 4), 0.74, 0.74)
    if sl < 1:  # ława oskarżonych
        klad(can, barierka("przod"), GX_ + 0, 978, kam, 1.02, 0, 0.86, 0.80 * (1 - sl))
        o = ease(pr(t, BRAMKA, 0.3))
        klad(can, barierka("bramka"), GX_ + 142, 980, kam, 1.02, 0, 0.86 * math.cos(1.25 * o), 0.80 * (1 - sl))
    if SKLADA + 0.2 < t < SKLADA + 0.62:  # strona książki przelatuje przed nim
        u = pr(t, SKLADA + 0.2, 0.42)
        klad(can, strona_k(), GX_ + 760 - 1500 * u, 1010, kam, 1.06, 0, 1.0 - 0.3 * math.sin(math.pi * u), 1.0)


@RY
def strona_k():
    """Czysta strona książki, przewracana przed obiektywem. Kotwica: środek dołu."""
    w, h = 620, 900
    im = kawalek(w, h, krzywa([(10, 14), (310, 4), (610, 14), (604, 450), (610, 886), (310, 894), (10, 886), (16, 450)], 5), (246, 236, 208), 231, edge=6)
    napis(im, "1839", w / 2, 420, 150, ATRAMENT)
    return zrob(im, (w / 2, 890), 1.0, kontur=3.0)[0]


@RY
def sakiewka():
    """Sakiewka z napisem PENSION. Kotwica: środek dołu."""
    w, h = 190, 180
    im = kawalek(w, h, krzywa([(74, 40), (116, 40), (134, 66), (172, 112), (168, 160), (130, 174), (60, 174), (22, 160), (18, 112), (56, 66)], 7), (112, 78, 52), 241, "gnieciony", edge=4)
    im = klej(im, kawalek(w, h, krzywa([(70, 42), (56, 14), (78, 22), (95, 10), (112, 22), (134, 14), (120, 42)], 5), (134, 96, 64), 242, "gladki", edge=3))
    im = klej(im, kawalek(w, h, pr_(26, 98, 164, 140), KREM, 243, "gladki", edge=3), 0.3)
    napis(im, "PENSION", 95, 120, 30, CZERW)
    return zrob(im, (95, 172), 1.0, kontur=2.6)[0]


def katedry(can, t, kam):
    """Kamienna stoi od początku za papierową; papierowa pada na bruk na „cathedral”."""
    if t < KATAF - 0.2:
        return
    p_ = wej(pr(t, PADA_, 0.44))
    if t > PADA_:
        klad(can, katedra_c(), KTX - 10, 896, kam, 0.96, 0, 0.86, 0.86)
        kol = 24 * math.sin(t * 7.5) * ease(pr(t, PRAWD - 0.1, 0.3))
        klad(can, dzwon_(), KTX - 10 - 367 * 0.86, 896 - (1000 - 236) * 0.86, kam, 0.965, kol, 0.66, 0.66)
    chw = 1.2 * math.sin(t * 23) * (PADA_ - 0.5 < t < PADA_)
    if p_ < 1:
        klad(can, PR.katedra_p(), KTX, 900, kam, 0.98, chw, 1.36, 1.36 * (1 - 0.98 * p_))
    else:
        klad(can, PR.katedra_p(), KTX, 1000, kam, 1.0, 180, 1.36, 0.13)
    if PADA_ + 0.42 < t < PADA_ + 1.3:
        for j in range(6):
            u = (t - PADA_ - 0.42) / 0.88
            klad(can, RZ.odcien(D.dym(j % 2), (1.5, 1.4, 1.2)), KTX - 330 + 132 * j + (j - 2.5) * 60 * u, 960 - 60 * u, kam, 1.01, 30 * u, 0.5 + 0.5 * u, 0.4 + 0.4 * u, 0.7 * (1 - u))
    if t > PRAWD:  # gołębie z wieży
        for j in range(5):
            u = pr(t, PRAWD + 0.08 * j, 1.9)
            if 0 < u < 1:
                f = 0.5 + 0.5 * abs(math.sin(t * 16 + j))
                klad(can, golab(), KTX - 330 + (260 + 90 * j) * u, 330 - (150 + 36 * j) * u + 14 * math.sin(t * 5 + j), kam, 0.97, -8, 0.62, 0.62 * f)


@RY
def golab():
    im = kawalek(120, 90, krzywa([(4, 60), (40, 44), (30, 8), (64, 36), (92, 30), (116, 40), (96, 52), (62, 66), (30, 66)], 5), (250, 248, 240), 251, "gladki", edge=3)
    return zrob(im, (60, 48), 1.0, kontur=2.0)[0]


def kataf(can, t, v, kam):
    """Trumna z kapeluszem generała i dwaj żołnierze."""
    if t < KATAF - 0.2:
        return
    klad(can, katafalk(), KTX, 982, kam, 1.0, 0, 0.90, 0.90)
    klad(can, T.kapelusz(), KTX, 982 - 0.90 * 208, kam, 1.0, 0, 0.56, 0.56)
    for i, x in enumerate((KTX - 360, KTX + 360)):
        g = ease(pr(t, KATAF + 1.1, 0.5)) * (1 - ease(pr(t, PADA_ + 0.1, 0.3)))  # chylą głowy, potem unoszą
        p = dict(s=0.58, wz=(-1 if i else 1), mina="neutral", grot=(10 if not i else -10) * g, lean=(5 if not i else -5) * g, sq=0.008 * math.sin(t * 2.2 + i), mrug=mrugniecie(t + 0.2 * i, 7.1, 9.8) or g > 0.6)
        if t > PRAWD - 0.3:
            p["wz"] = 0
        M.cala(can, t, v, kam, "zolnierz", x, ZIE + 6, p)


def dz_pogrzeb(S_):
    from dzwieki import dzwon, moneta, papier, rzecz, skrzyp, stuk, swist
    S_.dodaj(rzecz("mlotek", stuk(90, 0.24)), 0.06, 0.60, 330)
    S_.dodaj(skrzyp(260, 0.26), BRAMKA, 0.24, 780)
    S_.dodaj(papier(0.5), SKLADA, 0.40, 460)
    S_.dodaj(papier(0.4), SKLADA + 0.3, 0.34, 560)
    S_.dodaj(stuk(170, 0.12), WENEZ, 0.36, 440)
    S_.dodaj(rzecz("monety", moneta(2200)), RENTA + 0.02, 0.30, 760)
    S_.dodaj(stuk(130, 0.1), RENTA + 0.02, 0.30, 760)
    S_.dodaj(swist(0.4, 200, 900), PADA_ + 0.08, 0.24, 400)
    S_.dodaj(papier(0.24), PADA_ + 0.44, 0.50, 400)
    for j in range(3):
        S_.dodaj(rzecz("koscielny", dzwon(392, 1.6), nr=3), PRAWD + 0.84 * j, 0.24 - 0.05 * j, 200)
    S_.dodaj(stuk(60, 0.3), ZWIJA, 0.20, 400)


UJECIA = {"odpowiedz": (odpowiedz, dz_odpowiedz), "pogrzeb": (pogrzeb, dz_pogrzeb)}
