"""Kontrola ciągłości ujęć filmu o Jobsie i Gatesie: kto jest na scenie, w jakim stroju i gdzie — w każdej klatce i na każdym cięciu.

  python3 -I kontrola_ciaglosci.py [klucz,klucz,…]   → docs/filmy/jobs-gates/kontrola_ciaglosci.md, kod wyjścia 1 przy błędach
"""
import os
import sys
from multiprocessing import Pool
from pathlib import Path

os.environ.setdefault("SZKIC", "1")

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import render  # noqa: E402
import dane  # noqa: E402

RAPORT = HERE.parents[1] / "docs/filmy/jobs-gates/kontrola_ciaglosci.md"
KROK = 1 / 12
W, H = 1280, 720
MIEJSCE = 70


def lalki(t, z_kamera=False):
    st, _ = render.uloz(t)
    u = getattr(st, "uklad", None)
    out = {}
    if u is None:
        return (out, st.cam) if z_kamera else out
    for n, o in u.obiekty.items():
        if o.get("rodzaj") != "lalka" or o.get("k", 0) <= 0.02 or o.get("sink", 0) >= 1 or "key" not in o:
            continue
        sx, sy = st.cam.screen(o["x"], o["y"] - 0.5 * o["h"], o["p"])
        out[n] = dict(key=o["key"], x=o["x"], y=o["y"], k=o["k"], sx=sx, sy=sy, p=o["p"], h=o["h"],
                      w_kadrze=60 <= sx <= W - 60 and 40 <= sy <= H - 20 and o["k"] >= 0.9 and o.get("sink", 0) < 0.5,
                      na_scenie=-40 <= o["x"] <= W + 40 and o["k"] >= 0.9 and o.get("sink", 0) < 0.5)
    return (out, st.cam) if z_kamera else out


def _w_kadrze(cam, o):
    sx, sy = cam.screen(o["x"], o["y"] - 0.5 * o["h"], o["p"])
    return 60 <= sx <= W - 60 and 40 <= sy <= H - 20


def _przemiana(klucz, a, b):
    return any((a, b) == (x, y) or (a, b) == (y, x) for x, y in dane.PRZEMIANY.get(klucz, ()))


def w_ujeciu(i):
    a, b = render.SCENES[i][:2]
    klucz = render.KOL[i]
    bl, prev, cam0 = [], None, None
    dozw = set(dane.WEJSCIA_W_UJECIU.get(klucz, ()))
    n = int((b - a) / KROK)
    for f in range(n + 1):
        lt = min(f * KROK, b - a - 1e-3)
        cur, cam = lalki(a + lt, z_kamera=True)
        if prev is not None:
            for nm, o in prev.items():
                if nm in dozw:
                    continue
                if nm not in cur and o["w_kadrze"] and _w_kadrze(cam, o):
                    zast = [m for m, c in cur.items() if m not in prev and c["w_kadrze"] and abs(c["x"] - o["x"]) < 120]
                    if zast and any(_przemiana(klucz, nm, m) for m in zast):
                        continue
                    bl.append((lt, f"„{nm}” znika w kadrze (x {o['x']:.0f})" + (f" — w tym miejscu pojawia się „{zast[0]}”" if zast else "")))
                elif (nm in cur and cur[nm]["key"] != o["key"] and o["w_kadrze"] and cur[nm]["w_kadrze"] and _w_kadrze(cam, o)
                      and not _przemiana(klucz, o["key"], cur[nm]["key"])):
                    bl.append((lt, f"„{nm}” zmienia strój: {o['key']} → {cur[nm]['key']}"))
            for nm, c in cur.items():
                if nm in dozw:
                    continue
                if nm not in prev and c["w_kadrze"] and _w_kadrze(cam0, c) and not any(_przemiana(klucz, m, nm) for m in prev):
                    bl.append((lt, f"„{nm}” pojawia się w kadrze znikąd (x {c['x']:.0f})"))
        prev, cam0 = cur, cam
    seen, out = set(), []
    for lt, txt in bl:
        k_ = txt.split(" (x")[0]
        if k_ not in seen:
            seen.add(k_)
            out.append((lt, txt))
    return out


def na_cieciu(i):
    klucz = render.KOL[i]
    zapis = dane.CIAGLOSC_UJEC.get(klucz)
    if zapis is None:
        return ["brak zapisu w dane.CIAGLOSC_UJEC (ciąg czy skok, wejście, wyjście)"]
    rodzaj = zapis[0]
    if rodzaj.startswith("skok"):
        return [] if len(rodzaj.split(":", 1)) == 2 and rodzaj.split(":", 1)[1].strip() else ["skok bez łącznika"]
    if rodzaj != "ciąg":
        return []
    a_prev = render.SCENES[i - 1][1]
    przed, po = lalki(a_prev - 1e-3), lalki(render.SCENES[i][0])
    wej = set(dane.WEJSCIA_NA_CIECIU.get(klucz, ()))
    bl = []
    po_key = {}
    for nm, c in po.items():
        po_key.setdefault(c["key"], []).append(nm)
    uzyte = set()
    przed = {k_: v_ for k_, v_ in przed.items() if v_["na_scenie"]}
    for nm, o in przed.items():
        if nm in po:
            c, m = po[nm], nm
        elif po_key.get(o["key"]):
            m = next((x for x in po_key[o["key"]] if x not in uzyte), None)
            if m is None:
                bl.append(f"„{nm}” ({o['key']}) jest na końcu „{render.KOL[i - 1]}”, a nie ma go na początku „{klucz}”")
                continue
            c = po[m]
        else:
            bl.append(f"„{nm}” ({o['key']}) jest na końcu „{render.KOL[i - 1]}”, a nie ma go na początku „{klucz}”")
            continue
        uzyte.add(m)
        if c["key"] != o["key"]:
            bl.append(f"„{nm}” zmienia strój na cięciu: {o['key']} → {c['key']}")
        if abs(c["x"] - o["x"]) > MIEJSCE:
            bl.append(f"„{nm}” przeskakuje na cięciu o {c['x'] - o['x']:+.0f} px sceny")
    for nm, c in po.items():
        if nm not in uzyte and nm not in przed and nm not in wej and c["na_scenie"]:
            bl.append(f"„{nm}” ({c['key']}) pojawia się na początku „{klucz}”, a nie było go na końcu „{render.KOL[i - 1]}”")
    return bl


def _jedno(i):
    """Kontrola jednego ujęcia (osobny proces): cięcie i wnętrze ujęcia."""
    return i, (na_cieciu(i) if i > 0 else []), w_ujeciu(i)


def kontroluj(klucze=None):
    czesci, bledy = [], 0
    lista = [i for i, klucz in enumerate(render.KOL) if render.FNS[i] is not None and klucz not in render.WYCINEK and (not klucze or klucz in klucze)]
    with Pool(min(4, os.cpu_count() or 1)) as pool:
        wyniki = pool.map(_jedno, lista, chunksize=1)
    for i, cie, wu in wyniki:
        klucz = render.KOL[i]
        zap = dane.CIAGLOSC_UJEC.get(klucz, ("?", "", ""))
        bledy += len(cie) + len(wu)
        lin = [f"## {i + 1}. {klucz} — {zap[0]}", "", f"- wejście: {zap[1] if len(zap) > 1 else '—'}",
               f"- wyjście: {zap[2] if len(zap) > 2 else '—'}"]
        lin += [f"- **cięcie:** {x}" for x in cie] + [f"- **{lt:.2f} s:** {x}" for lt, x in wu]
        if not cie and not wu:
            lin.append("- OK")
        czesci.append("\n".join(lin))
        for x in cie + [f"{lt:.2f} s: {x}" for lt, x in wu]:
            print(f"{i + 1:2} {klucz:18} {x}", flush=True)
    RAPORT.write_text("# Kontrola ciągłości ujęć — Jobs i Gates\n\n"
                      "Zapis ciągłości: `docs/filmy/jobs-gates/ujecia/dane.py` → `CIAGLOSC_UJEC`; kontrola: "
                      "`output/jobs-gates/kontrola_ciaglosci.py`.\n\n" + f"Błędów: {bledy}.\n\n" + "\n\n".join(czesci) + "\n",
                      encoding="utf-8")
    print(f"ujęć {len(lista)}, błędów {bledy} → {RAPORT}")
    return bledy


if __name__ == "__main__":
    kl = set(sys.argv[1].split(",")) if len(sys.argv) > 1 else None
    sys.exit(1 if kontroluj(kl) else 0)
