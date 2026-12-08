"""Ujęcia aktów III–IV filmu o Warrenie Buffetcie (szkic B „Dom”, 8.12.2026): funkcja `s_<klucz>(st, w, t, T)` na ujęcie,
te same zasady i pomocnicze funkcje co w ujecia_a.py. Rysowane po kolei z aktami; ujęcie bez funkcji render pokazuje
jako kartkę „do narysowania”. Wcześniej narysowane: „najbogatszy_b” (z niego zapowiedź otwiera film, render.WYCINEK).
"""
import math  # noqa: F401

import uklad_wb as K  # noqa: F401
import zestaw_wb as J
from scena import P, P_DOM, dom_drzwi, ease, lerp, omaha_sc, pr
from ujecia_a import LIMO_LEWA, LIMO_PRAWA, NOC, kam, koniec, limuzyna, plany, przejezdza_limo, sedan, sl  # noqa: F401


def s_najbogatszy_b(st, w, t, T):
    """Skok (akt IV): data „2008”, noc, ten sam dom co w haku; sedan Warrena stoi między limuzynami sąsiadów · od 1. klatki:
    w rezydencjach migają okna, bliższym pasem przejeżdża biała limuzyna · »2008« mały dom nocą, w oknie niebieskie
    światło telewizora · »Forbes« CIĘCIE na drzwi: magazyn z jego twarzą spada na wycieraczkę (okładka bez winiety)
    · »richest« CIĘCIE: rezydencje wokół rosną w górę jak na drożdżach · »world« CIĘCIE na inny plan: drzwi domu się
    uchylają, na wycieraczkę pada ciepłe światło."""
    t_08, t_fo, t_ri, t_wo = (sl("najbogatszy_b", s_) for s_ in ("2008", "forbes", "richest", "world"))
    dx0, dy0, dx1, dy1 = dom_drzwi()
    plany(st, t, "najbogatszy_b", (None, 640, 400, 1.0, P.auta), ("forbes", (dx0 + dx1) / 2, 440, 3.0, P_DOM), ("richest", 640, 300, 1.0, P_DOM),
          ("world", (dx0 + dx1) / 2 + 20, 430, 2.2, P_DOM))
    omaha_sc(st, t, w, pora="noc", rosna=ease(pr(t, t_ri, 1.2)), tv=ease(pr(t, t_08, 0.4)), drzwi_k=0.22 * ease(pr(t, t_wo, 0.6)))
    limuzyna(st, t, LIMO_LEWA, v=0, tint=NOC, nazwa="limuzyna (lewa)")
    limuzyna(st, t, LIMO_PRAWA, v=0, tint=NOC, nazwa="limuzyna (prawa)")
    przejezdza_limo(st, t, 0.0, 2.4, tint=NOC)
    sedan(st, t, 640, pas="postoj", warren=False, tint=NOC)
    f = pr(t, t_fo, 0.4)  # magazyn spada z góry na wycieraczkę (przyspiesza), odbija się i leży
    if f > 0:
        y = lerp(-120, dy1 + 8, f * f) - 6 * max(0.0, 1 - abs(t - t_fo - 0.5) / 0.1)
        K.uk(st, t).put("magazyn", J.magazyn(), (dx0 + dx1) / 2 + 8, y, P_DOM + 0.013, "rzecz", h=34, anchor=(0.5, 1.0),
                        rot=lerp(40, 8, f), tint=NOC, shadow=(2, 3, 3, 0.35))
    koniec(st, w, t)
