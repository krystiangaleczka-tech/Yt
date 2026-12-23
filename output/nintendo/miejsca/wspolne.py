"""Wspólne narzędzia miejsc filmu Nintendo (szybka pracownia, Podręcznik rozdz. 15).

Każda dekoracja to jeden plik w tym katalogu: `scena(st, w, t, …)` buduje ją z klocków (output/pracownia/klocki.py),
a funkcje `s_<klucz>(st, w, t, T)` grają w niej ujęcia. Tu jest to, co wspólne: chwile słów lektora, układ wnętrza,
kamera, a na końcu rekwizyty-bohaterowie filmu (automat tyłem, składane ramię, oliwiarka, kartki, słuchawka).
"""
import math
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FILM = HERE.parent
sys.path.insert(0, str(FILM))
sys.path.insert(0, str(FILM.parent / "pracownia"))
sys.path.insert(0, str(FILM.parents[1] / "docs/filmy/nintendo/ujecia"))
sys.path.append(str(FILM.parent / "pierwszy-cesarz"))

import aktor as A  # noqa: E402
import klocki as KL  # noqa: E402
import scena as SW  # noqa: E402
import uklad as U  # noqa: E402
import uklad_nt as K  # noqa: E402
import zestaw as Z0  # noqa: E402
import zestaw_nt as J  # noqa: E402
from dane import HAK, kwestia, okno_kwestii, slowa_kwestii, slowa_nagrania, ujecia  # noqa: E402
from papier import CX, CY, Cam, clamp, noise  # noqa: E402,F401
from scena import P, RAMPA, STOPY, okrzyk, podpis, rampa, swiatlo, zawieszka_czas  # noqa: E402,F401

# ---------- układ wnętrza w kadrze wzorcowym 1280 × 720 ----------
SC_X0, SC_Y0, SC_W, SC_H = -400, -300, 2080, 1020  # arkusz ściany: x od -400 do 1680, y od -300 do 720
POD_Y = 598  # górna krawędź podłogi (plan P.droga); listwa przypodłogowa ściany kończy się pod nią
P_SC = U.RZEDY_WNETRZA["sciana"]
P_KOR = U.RZEDY_WNETRZA["korytarz"]
P_WIDOK = P_SC - 0.07
P_DEKO = P_SC + 0.004
P_LALKI = U.RZEDY_WNETRZA["lalki"]
P_PRZOD = U.RZEDY_WNETRZA["przod"]
P_TEKST = P.rekwizyty + 0.02

_UJ = {u[2]: u for u in ujecia()}


def _n(s):
    return re.sub(r"[^a-z0-9']", "", s.lower())


def sl(klucz, slowo, n=1):
    """Chwila (s od początku ujęcia) wypowiedzenia `slowo` z nagrania albo tempa rozpiski."""
    start, dl = okno_kwestii(_UJ[klucz][7], klucz in HAK)
    ws = [_n(s) for s in slowa_kwestii(kwestia(_UJ[klucz][7]))]
    cel = _n(slowa_kwestii(slowo)[0])
    trafy = [i for i, s in enumerate(ws) if s.startswith(cel)]
    if not trafy:
        return start + dl * 0.5
    i = trafy[min(n, len(trafy)) - 1]
    real = slowa_nagrania(_UJ[klucz][7])
    if real and len(real) == len(ws):
        return start + real[i]
    return start + dl * i / max(1, len(ws))


def koniec_kw(klucz):
    start, dl = okno_kwestii(_UJ[klucz][7], klucz in HAK)
    return start + dl


# ---------- dekoracja ----------

def sciana(st, img, p=P_SC, x0=SC_X0, y0=SC_Y0):
    st.put(KL.spr("sciana", img, rim=0, crop=False, pad=0), x0, y0, p, w=img.size[0], anchor=(0, 0), shadow=None)


def okno(st, prost, rama, widok, p=P_SC, dx=0.0):
    """Okno w otworze ściany: widok na dalszym planie (z zapasem na paralaksę), rama w otworze."""
    x0, y0, x1, y1 = prost
    st.put(KL.spr("widok", widok, rim=0, crop=False, pad=0), (x0 + x1) / 2 + dx, (y0 + y1) / 2, P_WIDOK, w=widok.size[0],
           anchor=(0.5, 0.5), shadow=None)
    st.put(KL.spr("rama", rama, rim=2, crop=False, pad=0), (x0 + x1) / 2, (y0 + y1) / 2, p + 0.002, w=x1 - x0,
           anchor=(0.5, 0.5), shadow=(2, 3, 4, 0.4))


def drzwi(st, prost, skrzydlo, korytarz, otwarcie=0.0, p=P_SC):
    """Drzwi w otworze: korytarz za ścianą, skrzydło na zawiasie z lewej (otwarcie 0..1 zwęża skrzydło)."""
    x0, y0, x1, y1 = prost
    st.put(KL.spr("korytarz", korytarz, rim=0, crop=False, pad=0), (x0 + x1) / 2, y1 + 4, P_KOR, w=korytarz.size[0],
           anchor=(0.5, 1.0), shadow=None)
    sx = max(0.06, math.cos(math.radians(80 * clamp(otwarcie))))
    st.put(KL.spr("skrzydlo", skrzydlo, rim=2), x0, y1, p + 0.015, w=x1 - x0, anchor=(0.0, 1.0), sx=sx,
           shadow=(3, 2, 5, 0.45))


def podloga(st, img, y=POD_Y):
    st.put(KL.spr("podloga", img, rim=0, crop=False, pad=0), CX, y, P.droga, w=img.size[0], anchor=(0.5, 0.0), shadow=None)


def lampa(st, t, x, img, h=150, y=-30, seed=760, swiatlo_=(1.0, 0.86, 0.56), alpha=0.26, w_swiatla=460, p=None):
    """Lampa wisząca na kablu (kołysze się lekko) i jej światło (dodawane)."""
    p = P_SC + 0.03 if p is None else p
    Z0.hang(st, KL.spr("lampa", img), x, y, p, 1.0, t, seed, h=h, drop=200, sway=0.5, string=False)
    st.put(J.glow(), x, y + h * 0.92, p + 0.002, w=w_swiatla, anchor=(0.5, 0.5), mode="add", alpha=alpha, shadow=None,
           tint=swiatlo_)


def deko(st, nazwa, img, x, y, h=None, w=None, p=P_DEKO, anchor=(0.5, 0.0), rot=0.0, rim=2, cien=(2, 4, 5, 0.42),
         napisy=True, oprocz=(), **o):
    """Rzecz na ścianie albo przy niej (obraz, tablica, plakat, zegar, regał): wpis w układzie jako dekoracja.
    napisy — każdy napis narysowany w klocku (KL.napis) dostaje kontrolę „cały i odsłonięty” (Wytyczne 1.36);
    False — dekoracja bez napisów do czytania (tło, wzór); oprocz — obiekty, które zasłaniają napis celowo."""
    u = K.uk(st, st.t)
    kw = dict(h=h, **o) if h else dict(w=w or img.size[0], **o)
    spr = KL.spr(nazwa, img, rim=rim)
    u.put(nazwa, spr, x, y, p, "dekoracja", anchor=anchor, rot=rot, shadow=cien, **kw)
    if napisy:
        for x0, y0, x1, y1, txt in KL.napisy(img):
            a = ark(nazwa, img)
            u.napis(nazwa, a.ulamek(x0, y0) + a.ulamek(x1, y1), txt, oprocz)


def y_siedzi(key, h, y_siedziska):
    """Linia stóp lalki siedzącej (korpus bez nóg), przy której biodro leży na wysokości y_siedziska."""
    f = J.figura(key)
    return y_siedziska + (f.stopa - J.BIODRO) * h / f.wys


def wstaje(key, t, t0, y_siedziska, h=312, dl=0.3, nogi=False):
    """Lalka wstaje z siedziska w chwili t0: słownik y/siedzi/nogi do lalki (**wstaje(...)); przed t0 siedzi.
    nogi — siedząca ma nogi zwieszone do podłogi (False: biodra zasłania przód siedziska, stolik albo lada)."""
    k = A.gladko(A.okno(t, t0, t0 + dl))
    ys = y_siedzi(key, h, y_siedziska)
    siedzi = k < 0.5
    return dict(y=ys + (STOPY - ys) * k, siedzi=siedzi, nogi=STOPY if (siedzi and nogi) else None)


def mebel(st, t, nazwa, key, klocek, x, h, rzad="przod", glebia=0.0, y=STOPY):
    """Mebel z klocka (arkusz, powierzchnie) na podłodze sceny: rejestr w układzie, wysuwa się jak każdy mebel."""
    img, pows = klocek
    U.rejestruj_mebel(key, img, pows)
    return K.mebel(st, t, nazwa, key, x, h=h, y=y, rzad=rzad, glebia=glebia)


_ARK = {}


def ark(nazwa, img):
    """Rzecz z klocka jako arkusz układu (chwyt, dno, środek liczone z arkusza)."""
    k = (nazwa, id(img))
    if k not in _ARK:
        _ARK[k] = U.Ark(KL.spr(nazwa, img), img)
    return _ARK[k]


def rzecz(st, t, nazwa, img, x, y, h, p, anchor=(0.5, 1.0), rot=0.0, sx=1.0, z=0.0, **kw):
    """Rzecz z klocka w (x, y) planu p (kotwica jako ułamek arkusza): wpis w układzie jako rzecz."""
    u = K.uk(st, t)
    u.put(nazwa, KL.spr(nazwa, img), x, y, p, "rzecz", h=h, anchor=anchor, rot=rot, sx=sx, z=z, **kw)


def na_meblu(st, t, nazwa, img, mebel_n, fu, h, pow_="blat", **kw):
    """Rzecz z klocka stoi na powierzchni mebla (dno na blacie, bez szpary)."""
    return K.uk(st, t).na(nazwa, ark(nazwa, img), mebel_n, pow_, fu, h, **kw)


def w_dloni(st, t, nazwa, img, szk, chwyt, h, rot=0.0, reka="przod", z=0.08, napis=True, **kw):
    """Rzecz z klocka w dłoni: punkt chwytu (ułamek arkusza) w dłoni lalki. napis — rzecz z napisem nie odbija się
    lustrzanie, gdy lalka patrzy w lewo (czytelny HYDRO BILL, GTX 580); chwyt przechodzi na drugą stronę arkusza."""
    if szk is None:
        return None
    u = K.uk(st, t)
    hx, hy = szk[reka]["dlon"]
    fl = szk["flip"]
    lustro = napis and fl < 0
    kotw = ((1 - chwyt[0]) if lustro else chwyt[0], chwyt[1])
    u.put(nazwa, KL.spr(nazwa, img), hx, hy, szk["p"] + 0.002, "rzecz", h=h, anchor=kotw, rot=rot * (1 if fl >= 0 else -1),
          sx=1.0 if napis else fl, z=z, **kw)
    u.dotyka(nazwa, (hx, hy, szk["p"]), f"{nazwa}: w dłoni", 3.0)
    return hx, hy


def niebo(st, pora="noc", seed=1, w=2800, y=-60, tint=None, **kw):
    """Niebo pleneru na planie najdalszym (KL.niebo: gradient pory dnia, chmury, gwiazdy, księżyc)."""
    st.put(KL.spr(f"niebo {pora} {seed}", KL.niebo(w, 780, pora, seed=seed, **kw)), CX, y, P_WIDOK - 0.1, w=w,
           anchor=(0.5, 0.0), shadow=None, tint=tint)


def latarnia(st, x, y=150, h=560, p=None, swieci=1.0, barwa=(1.0, 0.86, 0.6), styl="wysiegnik", plama_y=700, seed=233):
    """Latarnia uliczna z kloszem, snopem światła i plamą na ziemi (swieci 0..1)."""
    p = P.wzgorza + 0.004 if p is None else p
    deko(st, f"latarnia {x}", KL.latarnia(h, styl=styl, seed=seed), x, y, h=h, p=p, rim=1, napisy=False)
    if swieci <= 0.01:
        return
    kx = x + (64 if styl == "wysiegnik" else 0) * h / 560
    ky = y + (32 if styl == "wysiegnik" else 46) * h / 560
    kol = tuple(int(255 * c) for c in barwa)
    st.put(J.glow(), kx, ky, p + 0.002, w=300 * h / 560, anchor=(0.5, 0.5), mode="add", alpha=0.34 * swieci, shadow=None, tint=barwa)
    st.put(KL.spr(f"snop {kol}", KL.snop(300, 520, kol)), kx, ky + 4, p + 0.001, h=plama_y - ky, anchor=(0.5, 0.0),
           mode="add", alpha=0.3 * swieci, shadow=None)
    st.put(KL.spr(f"plama {kol}", KL.plama(460, 90, kol)), kx, plama_y, P.wzgorza - 0.002, w=460 * h / 560, anchor=(0.5, 0.5),
           mode="add", alpha=0.35 * swieci, shadow=None)


def przechodnie(st, t, ludzie, y=606, p=None):
    """Sylwetki tła idące chodnikiem przed fasadą: [(x0, prędkość px/s, wysokość, barwa, rodzaj, ziarno)] — x(t) = x0 + v·t,
    krok podskakuje; poza kadrem (±200 px) nie kładzie się nic."""
    p = P_SC + 0.008 if p is None else p
    for i, (x0, v, h, kol, rodzaj, sd) in enumerate(ludzie):
        x = x0 + v * t
        if x < -260 or x > 1540:
            continue
        hop = 3 * abs(math.sin(t * 8.5 + i)) if v else 0.0
        spr = KL.spr(f"przechodzień {sd}", KL.sylwetka(int(h), kol, rodzaj, seed=sd))
        st.put(spr, x, y - hop, p, h=h, anchor=(0.5, 1.0), shadow=None, sx=-1.0 if v < 0 else 1.0)


def pierwszy_plan(st, rodzaj, x, y=720, w=520, h=150, kolor=(34, 46, 40), seed=263, anchor=(0.5, 1.0)):
    """Ciemna rzecz tuż przed kamerą (krzaki w rogu, gałąź z góry, barierka): głębia planu ogólnego.
    Krzaki mają pod spodem KL.KRZAKI_ZAPAS px gęstwiny: arkusz schodzi o tyle niżej, pod dolną krawędź kadru."""
    if rodzaj == "krzaki":
        y += KL.KRZAKI_ZAPAS
    st.put(KL.spr(f"pierwszy plan {rodzaj} {seed}", KL.pierwszy_plan(rodzaj, w, h, kolor, seed=seed)), x, y, P.rampa + 0.01, w=w,
           anchor=anchor, shadow=None)


def deszcz(st, t, n=70, seed=5, kat=0.18, alpha=0.22, p=None):
    """Deszcz: krótkie ukośne kreski spadające przez cały kadr (alpha < 0,3 — nie zasłaniają twarzy ani napisów)."""
    import random
    p = P.rekwizyty - 0.005 if p is None else p
    r = random.Random(seed)
    for _ in range(n):
        x0, y0, v, dl = r.uniform(-200, 1480), r.uniform(0, 760), r.uniform(900, 1300), r.uniform(18, 34)
        y = (y0 + v * t) % 800 - 40
        x = x0 + kat * (y - y0)
        st.line([(x, y), (x + kat * dl, y + dl)], p, width=1.2, color=(200, 210, 230), alpha=alpha)


def najazd(st, t, t0, cel, p, m=2.6, dl=0.3, t1=None, dl1=0.45):
    """Szybki najazd na szczegół albo twarz (ocena 16.12.2026: „brakuje zbliżeń na emocje/detale… szybszych najazdów
    w kluczowych momentach”; drobne napisy „za drobne na ekran telefonu… bez szybkiego najazdu kamery”).
    Wołać PO A.kadr: od t0 w `dl` s kamera doskakuje (szybki start, miękkie hamowanie) do punktu `cel` planu `p`
    z powiększeniem `m` (plan Z = 1,72, D = 2,2); od t1 (opcjonalnie) wraca do kadru z A.kadr w `dl1` s."""
    from papier import Cam
    k = 1.0 - (1.0 - A.okno(t, t0, t0 + dl)) ** 3
    if t1 is not None:
        k *= 1.0 - A.gladko(A.okno(t, t1, t1 + dl1))
    if k <= 0.0:
        return 0.0
    c = st.cam
    st.cam = Cam.mix(c, Cam(x=cel[0], y=cel[1], m=m, pf=p, truck=c.truck, dx=0.35 * c.dx, dy=0.35 * c.dy), k)
    st.focus = st.cam.pf
    return k


def twarz(szk):
    """Środek twarzy lalki (oczy–nos) w kadrze wzorcowym i jej plan: cel dla najazd()."""
    x, y = (szk.get("punkt_g") or szk["punkt"])(155, 138)
    return (x, y), szk["p"]


@KL.klocek
def arkusz(w, h, parts, seed=0):
    """Mały arkusz sklejany w miejscu użycia (płomyk, kontrolka, futryna). Samo KL.sklej w środku ujęcia dawało nowy obraz
    w każdej klatce, a podgląd na żywo — setki kopii tego samego wycinka."""
    return KL.sklej(w, h, parts, seed)


# ---------- rekwizyty-bohaterowie filmu ----------

AUTOMATY = ((52, 66, 104), (86, 96, 108), (110, 48, 56), (40, 92, 98), (122, 88, 52))  # laminat tylnych ścian (bez napisów)
AUT_W, AUT_H = 240, 420  # arkusz automatu (człowiek 312 px przy lalkach → automat ok. 335 px)
AUT_TYL = 87  # środek tylnej ściany na arkuszu (na niej wisi kartka FREE); od x = 164 w prawo widać bok


@KL.klocek
def automat_tyl(wariant=0, folia=True, sk=1.0, kabel=True, klapa="zamknieta", seed=31):
    """Automat do gier widziany od tyłu, lekko z boku (arkusz 240 × 420, sk — skala). Po bocznej ścianie poznaje się automat
    (sama tylna klapa wyglądała jak szafka szatniowa): wysunięty daszek, cofnięta wnęka ekranu, pulpit z czerwoną kulką
    drążka i przyciskami, ukośne pasy. Tył: klapa z żaluzją i zamkiem, zwinięty kabel z wtyczką, kółka; folia — nowy, jeszcze
    w folii. Ekranu, napisów i grafik nie widać (rozpiska, „bez logo i postaci z gier”). klapa: zamknieta | otwarta."""
    k = AUTOMATY[wariant % len(AUTOMATY)]
    bx = lambda x: (10 + (x - 12) * 0.875) * sk  # noqa: E731  tylna ściana ścieśniona: 10..164
    R = lambda x0, y0, x1, y1: KL.R(bx(x0), y0 * sk, bx(x1), y1 * sk)  # noqa: E731
    E = lambda x, y, rx, ry: KL.E(bx(x), y * sk, rx * sk, ry * sk)  # noqa: E731
    Pb = lambda pts: KL.P([(bx(x), y * sk) for x, y in pts])  # noqa: E731
    Pw = lambda pts: KL.P([(x * sk, y * sk) for x, y in pts])  # noqa: E731
    jasny, bok = KL.mix(k, (236, 226, 200), 0.45), KL.sh(k, 1.3)
    pas1, pas2 = ((232, 176, 58), (206, 66, 48)) if wariant % 5 not in (2, 4) else ((236, 226, 200), (232, 176, 58))
    profil = [(160, 14), (224, 20), (230, 62), (196, 80), (188, 160), (232, 196), (232, 214), (206, 232), (204, 404), (160, 404)]
    parts = [
        (E(40, 408, 12, 10), (34, 32, 34)), (KL.E(196 * sk, 408 * sk, 11 * sk, 10 * sk), (34, 32, 34)),
        (KL.L([(212 * sk, 184 * sk), (217 * sk, 154 * sk)], 5 * sk), (58, 58, 62)), (KL.E(218 * sk, 148 * sk, 10 * sk, 10 * sk), (214, 48, 40) if wariant % 5 != 3 else (236, 188, 62), dict(edge=1)),  # drążek
        (KL.E(227 * sk, 190 * sk, 5 * sk, 5 * sk), (240, 200, 70), dict(cien=0.2)), (KL.E(200 * sk, 168 * sk, 5 * sk, 5 * sk), (240, 236, 220), dict(cien=0.2)),  # przyciski
        (Pw(profil), bok, dict(edge=2, shade=0.16)),
        (Pw([(164, 262), (205, 236), (205, 262), (164, 290)]), pas1, dict(kind="gladki", cien=0.15)), (Pw([(164, 298), (205, 270), (204, 296), (164, 326)]), pas2, dict(kind="gladki", cien=0.15)),
        (Pw([(222, 24), (228, 58), (222, 60), (214, 23)]), (248, 236, 196), dict(kind="gladki", cien=0.1)),  # krawędź podświetlanego daszka
        (Pb([(16, 62), (184, 62), (188, 404), (12, 404)]), k, dict(edge=2, shade=0.18)),
        (Pb([(6, 14), (188, 14), (188, 66), (10, 66)]), KL.sh(k, 0.78), dict(edge=2)),
        (R(20, 26, 180, 40), KL.sh(k, 0.5), dict(cien=0.2)),
        (R(12, 66, 20, 402), jasny, dict(kind="gladki")), (R(180, 66, 188, 402), jasny, dict(kind="gladki")),
        (R(34, 92, 166, 330), KL.sh(k, 0.62) if klapa == "otwarta" else KL.sh(k, 1.16), dict(edge=1, shade=0.1)),
    ]
    if klapa == "otwarta":  # wnętrze: płytka, kineskop od tyłu, wiązka kabli
        parts += [(Pb([(62, 112), (138, 112), (154, 176), (46, 176)]), (62, 66, 74), dict(edge=1)), (R(84, 98, 116, 116), (44, 46, 52)), (R(48, 206, 152, 292), (48, 110, 74), dict(edge=1))]
        for i, (x, y) in enumerate(((58, 216), (86, 216), (116, 214), (60, 250), (96, 252), (126, 256))):
            parts.append((R(x, y, x + 20, y + 24), ((34, 36, 40), (176, 150, 70), (50, 54, 60))[i % 3]))
    else:
        for y in range(108, 172, 12):
            parts.append((R(54, y, 146, y + 6), KL.sh(k, 0.42), dict(cien=0.15)))
        parts += [(E(150, 214, 6, 6), (206, 184, 110), dict(edge=1)), (R(60, 196, 118, 226), (222, 216, 198), dict(kind="gladki", contrast=0.4))]
    if kabel:
        parts += [(E(98, 288, 22, 22), (26, 26, 28), dict(cien=0.3)), (E(98, 288, 14, 13), KL.sh(k, 1.05), dict(cien=0)),
                  (KL.L([(bx(x), y * sk) for x, y in ((116, 296), (134, 320), (128, 352))], 5 * sk), (26, 26, 28)), (R(120, 350, 138, 370), (232, 226, 210), dict(edge=1))]
    im = KL.sklej(AUT_W * sk, AUT_H * sk, parts, seed + wariant * 3)
    if not folia:
        return im

    def rys(d):  # folia: jasne zagniecenia i węzeł u góry
        import random
        r = random.Random(seed + wariant)
        for _ in range(11):
            x, y = r.uniform(18, 160), r.uniform(30, 340)
            dl, ob = r.uniform(30, 90), r.uniform(-16, 16)
            d.polygon([(x * sk, y * sk), ((x + 5) * sk, (y + 2) * sk), ((x + ob + 3) * sk, (y + dl) * sk), ((x + ob) * sk, (y + dl) * sk)],
                      fill=(226, 238, 246, r.randint(50, 105)))
        d.rectangle([10 * sk, 16 * sk, 204 * sk, 402 * sk], fill=(200, 220, 234, 26))
        for y in (74, 246, 384):
            d.line([(10 * sk, y * sk), (204 * sk, (y + 5) * sk)], fill=(232, 240, 246, 90), width=max(1, int(3 * sk)))
    return KL.warstwa(im, rys)


@KL.klocek
def skrzynia(w=220, h=150, kolor=(150, 116, 76), napis="", seed=37):
    """Drewniana skrzynia z desek z listwami i gwoździami."""
    parts = [(KL.R(0, 0, w, h), kolor, dict(edge=2, shade=0.16))]
    n = max(2, int(h / 38))
    for i in range(n):
        parts.append((KL.R(6, 6 + i * (h - 12) / n, w - 6, (i + 1) * (h - 12) / n + 2), KL.sh(kolor, 1.0 + 0.08 * (i % 2)), dict(edge=1, cien=0.3)))
    parts += [(KL.R(0, 0, 18, h), KL.sh(kolor, 0.8), dict(edge=1)), (KL.R(w - 18, 0, w, h), KL.sh(kolor, 0.8), dict(edge=1))]
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        for x in (8, w - 10):
            for y in range(12, int(h), 36):
                d.ellipse([x - 2, y - 2, x + 3, y + 3], fill=(60, 50, 44, 230))
        if napis:
            KL.napis(d, (w / 2, h / 2), napis, 22, KL.sh(kolor, 0.4), waga=900)
    return KL.warstwa(im, rys)


def kabel(st, pts, p, width=4.0, color=(30, 28, 30), z=0.05, zwis=0.0, n=18):
    """Kabel telefonu: łuk między dwoma punktami (zwis — o ile px opada w środku) albo łamana wygładzona."""
    if len(pts) == 2:
        (x0, y0), (x1, y1) = pts
        pts = [(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n + 4 * zwis * (i / n) * (1 - i / n)) for i in range(n + 1)]
    st.line(pts, p, width=width, color=color, alpha=0.96, z=z)


@KL.klocek
def kartka(w=120, h=88, tekst="", kolor=(246, 240, 224), kol_txt=(176, 40, 36), tasma=True, linie=0, seed=41):
    """Kartka papieru: z napisem odręcznym (tekst), z liniami szkicu na odwrocie (linie) albo czysta; tasma — przylepiec."""
    parts = [(KL.R(3, 8, w - 3, h - 2), kolor, dict(edge=1, kind="gladki", contrast=0.8))]
    if tasma:
        parts.append((KL.P([(w * 0.36, 0), (w * 0.66, 3), (w * 0.64, 18), (w * 0.35, 15)]), (222, 208, 160), dict(cien=0.25)))
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        if tekst:
            sz = min(h * 0.56, (w - 16) * 1.5 / max(1, len(tekst)))
            KL.napis(d, (w / 2, h * 0.56), tekst, sz, kol_txt, waga=900)
        for i in range(linie):  # prześwit ołówka z drugiej strony: rysunku nie widać, tylko cień kresek
            y = 18 + i * (h - 30) / max(1, linie)
            d.line([(12, y), (w - 16 - 18 * (i % 3), y + 3 * (-1) ** i)], fill=(150, 146, 140, 60), width=2)
    return KL.warstwa(im, rys)


@KL.klocek
def oliwiarka(seed=43):
    """Oliwiarka konserwatora (arkusz 120 × 170, chwyt za puszkę w (52, 126), dziobek w (108, 14)): blaszana puszka
    z czerwonym pasem, stożek i długi zagięty dziobek. Ta sama w 1965 i 1981 roku."""
    bl = (176, 170, 156)
    return KL.sklej(120, 170, [(KL.L([(54, 74), (66, 34), (106, 14)], 8), KL.sh(bl, 0.86), dict(edge=1)), (KL.P([(34, 94), (74, 94), (60, 60), (50, 60)]), bl, dict(edge=1)),
                               (KL.R(14, 90, 94, 164), bl, dict(edge=2, shade=0.2)), (KL.R(14, 112, 94, 138), (196, 58, 44), dict(edge=1)),
                               (KL.L([(94, 100), (112, 112), (110, 142), (94, 152)], 7), KL.sh(bl, 0.7), dict(edge=1))], seed)


@KL.klocek
def kropla(w=40, h=14, seed=45):
    """Plamka oliwy na podłodze: ciemna, z jasnym refleksem."""
    im = KL.sklej(w, h, [(KL.E(w / 2, h / 2, w / 2 - 2, h / 2 - 1), (46, 34, 26), dict(kind="gladki", cien=0))], seed)
    return KL.warstwa(im, lambda d: d.ellipse([w * 0.28, h * 0.22, w * 0.46, h * 0.44], fill=(236, 210, 150, 200)))


@KL.klocek
def plik_kartek(w=130, h=100, n=7, seed=47):
    """Plik szkiców widziany od rewersu: wystające brzegi wielu kartek, bez rysunków."""
    import random
    r = random.Random(seed)
    parts = []
    for i in range(n):
        dx, dy, s = r.uniform(-7, 7), r.uniform(-6, 6), r.uniform(-5, 5)
        parts.append((KL.P([(12 + dx, 10 + dy + s), (w - 12 + dx, 10 + dy - s), (w - 12 + dx, h - 10 + dy - s), (12 + dx, h - 10 + dy + s)]),
                      KL.mix((250, 246, 234), (222, 212, 188), r.random()), dict(edge=1, kind="gladki", cien=0.35)))
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def obloczek(w=90, h=60, seed=51, kolor=(250, 250, 248)):
    """Obłoczek pary wycięty z bibuły: kilka zlanych kół z miękką krawędzią (zamiast przezroczystych krążków)."""
    import random
    r = random.Random(seed)
    k = [KL.E(w * (0.24 + 0.52 * i / 4), h * r.uniform(0.44, 0.6), w * r.uniform(0.15, 0.22), h * r.uniform(0.26, 0.38)) for i in range(5)]
    return KL.sklej(w, h, [(KL.M(*k), kolor, dict(edge=2, kind="gladki", contrast=0.4, shade=0.1))], seed)


def para(st, t, x, y, p, n=6, wys=150, szer=26, okres=1.8, h=34, alpha=0.8, seed=1, tint=None):
    """Para z papierowych obłoczków: wychodzą małe, rosną i rozchodzą się na boki, u góry znikają."""
    for j in range(n):
        q = (t / okres + j / n + 0.13 * math.sin(seed + j * 2.3)) % 1.0
        s = math.sin(j * 1.7 + seed)
        xx = x + s * szer * (0.3 + 1.1 * q) + 6 * math.sin(q * 7 + j)
        st.put(KL.spr(f"obłoczek {j % 4}", obloczek(seed=51 + j % 4)), xx, y - wys * q, p + 0.0001 * j, h=h * (0.45 + 0.95 * q), anchor=(0.5, 0.5),
               rot=14 * s + 20 * q, alpha=alpha * min(1.0, 7 * q) * (1 - q) ** 0.7, shadow=(2, 3, 4, 0.16), z=0.04 + 0.001 * j, tint=tint)


def zbliz(st, f, dx=0.0, dy=0.0):
    """Mnoży powiększenie kamery z A.kadr (płynny odjazd albo dojazd w ujęciu) i przesuwa jej środek."""
    c = st.cam
    st.cam = Cam(x=c.x + dx, y=c.y + dy, m=c.m * f, pf=c.pf, truck=c.truck, dx=c.dx, dy=c.dy)


def przed_soba(u, v):
    """Cel dłoni na własnym ciele lalki: punkt (u, v) arkusza korpusu (dłoń trzyma coś przy piersi)."""
    return lambda szk: szk["punkt"](u, v)


def siedzi_na(key, y, h=312, nogi=True):
    """Lalka siedząca na siedzisku o wysokości y: **siedzi_na(...) do K.lalka; nogi — zwieszone do podłogi."""
    return dict(y=y_siedzi(key, h, y), siedzi=True, nogi=STOPY if nogi else None)


@KL.klocek
def _nogi_bokiem(kol, but=(52, 42, 38), dl=88, hh=96, seed=7401):
    """Nogi siedzącego widziane z boku (arkusz (dl + 70) × (hh + 34)): udo leży na siedzisku, goleń schodzi do podłogi, but."""
    parts = []
    for dx, dy, s in ((12, -5, 0.8), (0, 0, 1.0)):  # noga dalsza, potem bliższa
        k = KL.sh(kol, s)
        x1, y0 = 22 + dl + dx, 20 + dy
        parts += [(KL.P([(x1 - 14, hh + 10), (x1 + 14, hh + 8), (x1 + 34, hh + 22), (x1 + 34, hh + 31), (x1 - 15, hh + 31)]), KL.sh(but, s), dict(edge=2)),
                  (KL.P([(x1 - 17, y0 + 4), (x1 + 15, y0 + 2), (x1 + 13, hh + 14), (x1 - 13, hh + 14)]), k, dict(edge=2, shade=0.14)),
                  (KL.M(KL.P([(8 + dx, y0 - 17), (x1 - 2, y0 - 14), (x1 + 2, y0 + 17), (8 + dx, y0 + 20)]), KL.E(x1, y0 + 1, 16, 16), KL.E(12 + dx, y0 + 1, 11, 18)), k, dict(edge=2, shade=0.12))]
    return KL.sklej(dl + 74, hh + 36, parts, seed)


def nogi_bokiem(st, t, nazwa, szk, key, y_pod=708, dl=88, kier=1.0, z=0.02):
    """Siedząca lalka dostaje nogi z boku: udo na siedzisku, kolano przed nią, goleń do podłogi (y_pod). Bez nich lalka z samym
    tułowiem wyglądała na fotelu jak stojąca figurka. Lalkę kładź z siedzi=True i nogi=None."""
    kol = J.figura(key).s["dol"]
    bx, by = szk["punkt"](150, J.BIODRO)
    hh = max(40, int(round((y_pod - by) / 4) * 4))
    img = _nogi_bokiem(tuple(kol), dl=dl, hh=hh)
    rzecz(st, t, f"nogi ({nazwa})", img, bx - 8 * kier, by - 8, img.size[1], szk["p"], anchor=(12 / img.size[0], 12 / img.size[1]) if kier > 0 else (1 - 12 / img.size[0], 12 / img.size[1]), sx=kier, z=z)
    return bx + kier * dl, by


def dosieg(cel, reka="przod"):
    """Cel dłoni przycięty do zasięgu ręki: gest bez dotykania rzeczy (zamach, rzut, wycofanie). Rzecz w dłoni kładź w szk[reka]["dlon"]."""
    def f(szk):
        c = cel(szk) if callable(cel) else cel
        if not isinstance(c, tuple):
            return c
        b = szk["bark_" + reka]
        dx, dy = c[0] - b[0], c[1] - b[1]
        d, dl, mn = math.hypot(dx, dy), sum(szk["L"]) - 5.0, abs(szk["L"][0] - szk["L"][1]) + 2.0
        if d < mn:  # za blisko barku: ręka nie złoży się bardziej, dłoń zostaje tuż pod barkiem
            k = mn / d if d > 1.0 else 0.0
            return (b[0] + dx * k, b[1] + dy * k) if k else (b[0], b[1] + mn)
        return c if d <= dl else (b[0] + dx * dl / d, b[1] + dy * dl / d)
    return f


def mix(a, b, k):
    return a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k


@KL.klocek
def grajacy(h=200, kolor=(200, 90, 70), wlosy=(46, 38, 36), seed=69):
    """Przechodzień z nosem w kieszonkowej grze (tłum, ulica 1980): głowa pochylona, obie dłonie na jasnym ekraniku. Patrzy w prawo."""
    k = h / 200
    s = lambda *p: [(x * k, y * k) for x, y in p]  # noqa: E731
    parts = [(KL.R(38 * k, 128 * k, 56 * k, h), KL.sh(kolor, 0.55), dict(edge=1)), (KL.R(60 * k, 128 * k, 78 * k, h), KL.sh(kolor, 0.6), dict(edge=1)),
             (KL.P(s((30, 140), (34, 66), (48, 54), (74, 54), (84, 68), (86, 140))), kolor, dict(edge=2, shade=0.15)),
             (KL.E(70 * k, 34 * k, 21 * k, 23 * k), (228, 186, 152), dict(edge=2)), (KL.P(s((90, 34), (99, 42), (88, 46))), (228, 186, 152), dict(edge=1)),
             (KL.P(s((47, 42), (46, 20), (60, 7), (82, 8), (92, 20), (76, 22), (64, 28), (58, 44))), wlosy, dict(edge=1)),
             (KL.L(s((46, 72), (60, 100), (98, 84)), 13 * k), KL.sh(kolor, 0.85), dict(edge=1)), (KL.R(94 * k, 66 * k, 122 * k, 84 * k), (238, 236, 226), dict(edge=2)), (KL.R(100 * k, 69 * k, 116 * k, 80 * k), (168, 196, 160), dict(edge=1)),
             (KL.E(98 * k, 82 * k, 6 * k, 6 * k), (228, 186, 152), dict(edge=1))]
    return KL.sklej(126 * k, h, parts, seed)


@KL.klocek
def teczka(napis="", w=110, h=78, kolor=(196, 158, 96), seed=71):
    """Papierowa teczka z zakładką i (opcjonalnie) napisem na etykiecie."""
    parts = [(KL.P([(8, 10), (44, 10), (50, 2), (84, 2), (90, 10), (w - 4, 10), (w - 4, h - 4), (4, h - 4)]), KL.sh(kolor, 0.86), dict(edge=1)), (KL.R(4, 16, w - 4, h - 2), kolor, dict(edge=2, shade=0.1))]
    if napis:
        parts.append((KL.R(12, 26, w - 12, h - 14), (246, 240, 224), dict(edge=1, kind="gladki")))
    im = KL.sklej(w, h, parts, seed)
    if not napis:
        return im
    wiersze = napis.split("\n")
    sz = min((h - 46) / len(wiersze) * 0.92, (w - 30) * 1.42 / max(len(x) for x in wiersze))
    return KL.warstwa(im, lambda d: [KL.napis(d, (w / 2, 6 + h / 2 + (i - (len(wiersze) - 1) / 2) * sz * 1.05), x, sz, (150, 40, 36), waga=900) for i, x in enumerate(wiersze)])


@KL.klocek
def stempel(w=80, h=96, kolor=(120, 72, 44), seed=73):
    """Stempel prezesa: drewniana gałka, trzonek, szeroka podstawa z czerwoną gumą (spód u dołu arkusza)."""
    return KL.sklej(w, h, [(KL.E(w / 2, h * 0.19, w * 0.22, h * 0.17), kolor, dict(edge=1, shade=0.2)), (KL.P([(w * 0.4, h * 0.3), (w * 0.6, h * 0.3), (w * 0.66, h * 0.68), (w * 0.34, h * 0.68)]), KL.sh(kolor, 0.9), dict(edge=1)),
                           (KL.R(3, h * 0.66, w - 3, h * 0.9), KL.sh(kolor, 0.72), dict(edge=2)), (KL.R(5, h * 0.88, w - 5, h - 2), (190, 48, 42))], seed)


@KL.klocek
def odbitka(tekst, w=200, h=70, kolor=(190, 44, 40), seed=75):
    """Odcisk stempla: ramka i napis tuszem na przezroczystym arkuszu (kładzie się na papierze)."""
    from PIL import Image, ImageDraw
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([3, 3, w - 4, h - 4], outline=kolor + (240,), width=5)
    KL.napis(d, (w / 2, h / 2), tekst, min(h * 0.62, (w - 26) * 1.42 / len(tekst)), kolor, waga=900)
    return im


GRA_KOL = {1980: ((214, 210, 196), (170, 60, 52), (196, 166, 96)), 1982: ((232, 120, 52), (90, 88, 96), (220, 214, 198))}


@KL.klocek
def gra(rok=1980, w=150, h=92, seed=77):
    """Kieszonkowa gra z jednym ekranikiem (bez logo i postaci): blaszana ramka, szary ekran LCD, po guziku z każdej strony;
    rok 1982 — zamiast lewego guzika krzyżak."""
    k, g, m = GRA_KOL[rok]
    parts = [(KL.M(KL.R(8, 2, w - 8, h - 2), KL.R(2, 8, w - 2, h - 8)), k, dict(edge=2, shade=0.12)), (KL.R(w * 0.23, h * 0.11, w * 0.77, h * 0.89), m, dict(edge=1)),
             (KL.R(w * 0.28, h * 0.2, w * 0.72, h * 0.8), (166, 178, 152), dict(edge=1, kind="gladki")), (KL.E(w * 0.885, h * 0.62, w * 0.062, w * 0.062), g, dict(edge=1))]
    if rok >= 1982:
        parts += [(KL.M(KL.R(w * 0.035, h * 0.55, w * 0.195, h * 0.69), KL.R(w * 0.0725, h * 0.49, w * 0.1575, h * 0.75)), (44, 42, 46), dict(edge=1))]
    else:
        parts += [(KL.E(w * 0.115, h * 0.62, w * 0.062, w * 0.062), g, dict(edge=1))]
    im = KL.sklej(w, h, parts, seed)

    def rys(d):  # segmenty na ekranie: kulki żonglera i cyfry wyniku, bez postaci
        for i in range(5):
            x, y = w * (0.34 + 0.08 * i), h * (0.56 - 0.16 * math.sin(math.pi * (i + 0.5) / 5))
            d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(60, 66, 58, 230 if i == 2 else 110))
        d.line([(w * 0.42, h * 0.7), (w * 0.58, h * 0.7)], fill=(60, 66, 58, 230), width=3)
    return KL.warstwa(im, rys)


@KL.klocek
def automacik(h=120, seed=79):
    """Sylwetka automatu z boku (0,72 × h): daszek, ekran, pulpit — ten sam kształt co skrzynie w magazynie."""
    w = int(h * 0.72)
    return KL.sklej(w, h, [(KL.P([(w * 0.12, 2), (w * 0.86, 2), (w * 0.94, h * 0.2), (w * 0.7, h * 0.24), (w * 0.62, h * 0.5), (w * 0.95, h * 0.58), (w * 0.92, h * 0.66), (w * 0.78, h * 0.7), (w * 0.8, h - 2), (w * 0.08, h - 2)]), (70, 62, 70), dict(edge=2, shade=0.1))], seed)


# ---------- karty hanafuda widziane zawsze od rewersu ----------

@KL.klocek
def karta(w=40, h=58, przod=False, kolor=(188, 48, 40), seed=67):
    """Karta: czerwony rewers w jasną kratkę z kremową obwódką; przod — sam kremowy papier (strona bez rysunku)."""
    im = KL.sklej(w, h, [(KL.R(1, 1, w - 1, h - 1), (244, 236, 214), dict(edge=1, kind="gladki"))] + ([] if przod else [(KL.R(5, 5, w - 5, h - 5), kolor, dict(cien=0.1))]), seed)
    if przod:
        return im

    def rys(d):
        for i in range(-h, w, 9):
            d.line([(max(6, i), 6 + max(0, 6 - i)), (min(w - 7, i + h - 12), min(h - 7, 6 + (w - 7 - i)))], fill=(244, 214, 170, 120), width=1)
            d.line([(max(6, i), h - 7 - max(0, 6 - i)), (min(w - 7, i + h - 12), max(6, h - 7 - (w - 7 - i)))], fill=(244, 214, 170, 120), width=1)
    return KL.warstwa(im, rys)


@KL.klocek
def talia(w=70, h=40, kolor=(188, 48, 40), seed=69):
    """Pudełko talii z boku-z góry: czerwony wierzch rewersem, kremowe krawędzie kart, banderola bez napisu."""
    return KL.sklej(w, h, [(KL.P([(2, 12), (w - 10, 12), (w - 2, 4), (10, 4)]), KL.sh(kolor, 1.12), dict(edge=1)), (KL.R(2, 12, w - 10, h - 2), kolor, dict(edge=1, shade=0.1)),
                           (KL.P([(w - 10, 12), (w - 2, 4), (w - 2, h - 10), (w - 10, h - 2)]), (236, 226, 200), dict(edge=1)), (KL.R(w * 0.34, 12, w * 0.52, h - 2), (240, 226, 190), dict(cien=0.1))], seed)


# ---------- składane ramię (Ultra Hand): bohater filmu od 1965 do muzeum ----------

RAMIE_BARWY = {"drewno": ((206, 160, 100), (178, 130, 76), (206, 60, 46)), "plastik": ((236, 150, 48), (54, 108, 160), (206, 60, 46))}


@KL.klocek
def _listewka(dl=80, kolor=(206, 160, 100), seed=61):
    """Jedna listewka ramienia (arkusz (dl + 14) × 16) z trzema nitami: na końcach i w środku."""
    w = dl + 14
    im = KL.sklej(w, 16, [(KL.R(1, 2, w - 1, 14), kolor, dict(edge=1, shade=0.1))], seed)

    def rys(d):
        for x in (7, w / 2, w - 7):
            d.ellipse([x - 3, 5, x + 3, 11], fill=(92, 84, 80, 255))
            d.ellipse([x - 1.6, 5.6, x + 0.4, 7.6], fill=(236, 230, 214, 200))
    return KL.warstwa(im, rys)


@KL.klocek
def _szczeka(kolor=(178, 130, 76), guma=(206, 60, 46), seed=63):
    """Górna szczęka chwytaka (arkusz 74 × 40, zawias w (6, 33)): wygięta listewka z gumową przyssawką na końcu."""
    return KL.sklej(74, 40, [(KL.P([(2, 28), (24, 10), (52, 6), (60, 12), (52, 17), (28, 21), (10, 38)]), kolor, dict(edge=1, shade=0.1)), (KL.P([(50, 2), (70, 8), (72, 24), (60, 26), (48, 18)]), guma, dict(edge=1, shade=0.15))], seed)


def ramie(st, t, nazwa, x, y, cel, p, n=12, dl=80.0, chwyt=1.0, wariant="drewno", tint=None, alpha=1.0, szcz=62.0):
    """Składane ramię z listewek na krzyż (nożyce): od uchwytów w (x, y) do punktu `cel`, chwyt 1 — szczęki otwarte,
    0 — zaciśnięte na piłce. Listewki mają stałą długość, więc im dalej sięga, tym jest niższe, a uchwyty bliżej siebie
    (naprawdę wysuwa się od ściśnięcia rączek). Zwraca {"gora","dol"}: uchwyty dla dłoni, {"czubek"}, {"kat"}."""
    a, b, guma = RAMIE_BARWY[wariant]
    D = math.hypot(cel[0] - x, cel[1] - y)
    kat = math.atan2(cel[1] - y, cel[0] - x)
    c = min(D / n, dl * 0.985)
    h = math.sqrt(max(dl * dl - c * c, 36.0))
    ux, uy = math.cos(kat), math.sin(kat)
    pkt = lambda s, v: (x + ux * s - uy * v, y + uy * s + ux * v)  # noqa: E731
    u = K.uk(st, t)
    al = math.degrees(math.atan2(h, c))
    for i in range(n):
        for s, kol, dz in ((1, KL.sh(b, 0.94), 0.0), (-1, a, 0.0006)):
            mx, my = pkt((i + 0.5) * c, 0)
            u.put(nazwa, KL.spr(f"listewka {wariant} {s}", _listewka(int(dl), kol)), mx, my, p + dz, "rzecz", w=dl + 14, anchor=(0.5, 0.5),
                  rot=math.degrees(kat) + s * al, shadow=(2, 4, 4, 0.3) if s < 0 and alpha >= 1 else None, tint=tint, alpha=alpha)
    tx, ty = pkt(n * c, 0)
    for s in (-1, 1):
        ax, ay = pkt(n * c - 2, s * min(h / 2, 13))
        u.put(nazwa, KL.spr(f"szczęka {wariant}", _szczeka(b, guma)), ax, ay, p + 0.0012, "rzecz", w=szcz, anchor=(6 / 74, 33 / 40), sy=1.0 if s < 0 else -1.0,
              rot=math.degrees(kat) + s * (4 + 24 * chwyt), shadow=(2, 4, 4, 0.3) if alpha >= 1 else None, tint=tint, alpha=alpha)
    return {"gora": pkt(0, -h / 2), "dol": pkt(0, h / 2), "czubek": pkt(n * c + 36 * szcz / 62, 0), "kat": math.degrees(kat)}


@KL.klocek
def pilka(r=22, kolor=(214, 52, 44), seed=65):
    """Gumowa piłka z jasnym paskiem i refleksem."""
    d_ = 2 * r + 4
    im = KL.sklej(d_, d_, [(KL.E(d_ / 2, d_ / 2, r, r), kolor, dict(edge=2, shade=0.2))], seed)

    def rys(d):
        d.arc([d_ * 0.1, -d_ * 0.12, d_ * 0.9, d_ * 0.62], 20, 160, fill=KL.mix(kolor, (255, 250, 236), 0.7) + (230,), width=max(3, r // 5))
        d.ellipse([d_ * 0.26, d_ * 0.16, d_ * 0.42, d_ * 0.28], fill=(255, 255, 250, 150))
    return KL.warstwa(im, rys)


# ---------- kieszonkowe konsole 1989 (własny projekt, bez napisów i logo) ----------

@KL.klocek
def szary_klocek(h=150, seed=7301):
    """Szary klocek z filmu, zawsze od pleców (arkusz 0,64 h × h): klapka baterii i szpary głośnika. Przodu nie rysujemy: byłby rozpoznawalny."""
    w, k = int(h * 0.64), (178, 178, 172)
    return KL.sklej(w, h, [(KL.M(KL.R(2, 8, w - 2, h - 2), KL.R(8, 2, w - 8, h)), k, dict(edge=2, shade=0.14)), (KL.R(w * 0.2, h * 0.55, w * 0.8, h * 0.88), KL.sh(k, 0.88), dict(edge=1)),
                           *[(KL.R(w * 0.3, h * (0.14 + 0.06 * i), w * 0.7, h * (0.165 + 0.06 * i)), KL.sh(k, 0.6), dict(cien=0)) for i in range(4)]], seed)


@KL.klocek
def szara_plytka(h=112, seed=7311):
    """Wymyślona szara płytka kieszonkowa do gabloty (arkusz 0,72 h × h): jasny ekran w środku, pod nim suwak z żółtą gałką, u góry trzy kropki.
    Celowo niepodobna do żadnej prawdziwej konsoli."""
    w, k = int(h * 0.72), (178, 178, 172)
    return KL.sklej(w, h, [(KL.M(KL.R(2, 12, w - 2, h - 2), KL.R(12, 2, w - 2, h - 2)), k, dict(edge=2, shade=0.14)), *[(KL.E(w * (0.36 + 0.14 * i), h * 0.13, w * 0.04, w * 0.04), KL.sh(k, 0.55), dict(cien=0)) for i in range(3)],
                           (KL.R(w * 0.14, h * 0.24, w * 0.86, h * 0.64), (84, 88, 100), dict(edge=1)), (KL.R(w * 0.22, h * 0.3, w * 0.78, h * 0.58), (214, 226, 232), dict(edge=1, kind="gladki")),
                           (KL.R(w * 0.16, h * 0.795, w * 0.84, h * 0.845), (84, 88, 100), dict(edge=1)), (KL.E(w * 0.64, h * 0.82, w * 0.12, w * 0.12), (238, 190, 60), dict(edge=1))], seed)


TECZA = ((226, 62, 54), (240, 146, 48), (246, 214, 72), (92, 176, 92), (66, 130, 206), (136, 84, 176))


@KL.klocek
def tecza_klocek(h=110, swieci=True, seed=7305):
    """Rywal: szeroka czarna konsola (arkusz 1,9 h × h) z ekranem w tęczowe pasy; swieci False — ekran zgaszony."""
    w = int(h * 1.9)
    ek = [(KL.P([(w * (0.27 + 0.0767 * i), h * 0.2), (w * (0.27 + 0.0767 * (i + 1)), h * 0.2), (w * (0.27 + 0.0767 * (i + 1)), h * 0.8), (w * (0.27 + 0.0767 * i), h * 0.8)]), TECZA[i] if swieci else (44, 46, 54), dict(cien=0, kind="gladki")) for i in range(6)]
    return KL.sklej(w, h, [(KL.M(KL.R(12, 2, w - 12, h - 2), KL.E(20, h / 2, 18, h * 0.46), KL.E(w - 20, h / 2, 18, h * 0.46)), (50, 50, 60), dict(edge=2, shade=0.15)), (KL.R(w * 0.25, h * 0.14, w * 0.75, h * 0.86), (22, 22, 28), dict(edge=1)), *ek,
                           (KL.E(w * 0.13, h * 0.46, h * 0.16, h * 0.16), (92, 92, 104), dict(edge=1)), (KL.E(w * 0.84, h * 0.36, h * 0.075, h * 0.075), (226, 62, 54), dict(edge=1)), (KL.E(w * 0.91, h * 0.56, h * 0.075, h * 0.075), (246, 214, 72), dict(edge=1))], seed + swieci)
