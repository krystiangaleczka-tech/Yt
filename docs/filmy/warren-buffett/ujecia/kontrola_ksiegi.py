"""Kontrola ciągłości księgi świata bez Studio — ta sama funkcja, co w Studio (POST /api/projects/{id}/continuity/check).

  python3 -I docs/filmy/warren-buffett/ujecia/kontrola_ksiegi.py
      plan filmu z rozpiski (dane.py) i księgi (ksiega.py) → studio_core.continuity.check; potem zwroty wspólne z innymi
      filmami kanału (3 słowa, jak przy szkicach); kod wyjścia 1 przy błędach wagi 3 albo 2

Plan powstaje tak samo jak w output/<film>/studio_film.py plan (akty, sekwencje, sceny, plan reżyserski z ujęciami, prolog
jako jednostka 0 w akcie 1), więc odwołania dNN_KK i kotwice znaczą tu to samo co w Studio. Studio sprawdza to samo po wgraniu
planu (Continuity Editor → Kontrola).
"""
import importlib.util
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT))

import ksiega  # noqa: E402
from dane import AKTY, kwestia, ujecia  # noqa: E402
from studio_core import continuity  # noqa: E402

KADR = {"PO": "plan ogólny", "PP": "plan pełny", "PŚ": "plan średni", "Z": "zbliżenie", "D": "detal", "TYT": "karta / napis"}
RUCH = {"stat": "statyczna", "naj": "najazd", "odj": "odjazd", "pan": "panorama", "jaz": "jazda za postacią",
        "szarp": "szarpnięcie kamery"}
TYPE = {"PO": "wide", "PP": "wide", "PŚ": "medium", "Z": "close-up", "D": "insert", "TYT": "insert"}


def tc(t):
    return f"{int(t // 60)}:{t % 60:04.1f}"


def node(nid, title, description):
    return {"id": nid, "variants": [{"id": nid + "_v1", "title": title, "description": description}], "selected": nid + "_v1"}


def tytul(opis):
    head = re.sub(r"^\d+(,\d+)? s ", "", opis.split(" · ")[0]).split(";")[0].split(":")[0].strip()
    head = head[0].upper() + head[1:]
    return head if len(head) <= 70 else head[:67].rsplit(" ", 1)[0] + "…"


def plan():
    """Plan filmu (legacy.production_flow) jak w studio_film.py plan — bez Studio i bez przeliczania sekund na oś."""
    flat, rows = iter(ujecia()), []
    for n, _, _, sceny in AKTY:
        for si, (_, _, beaty) in enumerate(sceny, 1):
            for bi, (_, shots) in enumerate(beaty, 1):
                for k in range(1, len(shots) + 1):
                    _, nr, klucz, kadr, ruch, sec, opis, snd = next(flat)
                    rows.append(dict(akt=n, scena=si, beat=bi, k=k, klucz=klucz, kadr=kadr, ruch=ruch, sec=sec, opis=opis, snd=snd))
    flow = {"version": 1, "factual": True, "bible": ksiega.BIBLIA, "world": dict(ksiega.SWIAT), "book": ksiega.WARSZTAT,
            "acts": [], "sequences": [], "outlines": [], "scripts": {},
            "director": {"mode": "manual", "plans": {}, "customPatterns": []}}
    flow["world"]["prologue"] = {"1": sum(r["akt"] == 0 for r in rows)}
    t = 0.0
    for n, atitle, aopis, sceny in AKTY:
        act, seq = f"act_{n:02d}", f"seq_d{n:02d}"
        owner = "act_01" if n == 0 else act
        mine = [r for r in rows if r["akt"] == n]
        if n != 0:
            flow["acts"].append(node(act, f"Akt {n} · {atitle}", aopis))
        flow["sequences"].append({**node(seq, f"{'Prolog' if n == 0 else 'Akt ' + str(n)} · {atitle}",
                                         " → ".join(s[0] for s in sceny) + "."), "actId": owner})
        flow["scripts"][owner] = "\n\n".join(x for x in [flow["scripts"].get(owner, "")] + [kwestia(r["snd"]) for r in mine] if x)
        for si, (stitle, place, _) in enumerate(sceny, 1):
            oid = f"sc_d{n:02d}_{si}"
            shots = []
            for r in (r for r in mine if r["scena"] == si):
                shots.append({"id": f"{oid}_b{r['beat']}_s{r['k']}", "beatId": f"{oid}_b{r['beat']}", "typeId": TYPE[r["kadr"]],
                              "title": tytul(r["opis"]),
                              "description": f"[{tc(t)}–{tc(t + r['sec'])}] ({KADR[r['kadr']]} · {RUCH[r['ruch']]}) {r['opis']}",
                              "duration": r["sec"], "transition": "dip" if r["kadr"] == "TYT" else "cut", "sound": r["snd"]})
                t += r["sec"]
            flow["outlines"].append({**node(oid, stitle, place), "sectionId": seq})
            flow["director"]["plans"][oid] = {"outlineId": oid, "mode": "manual", "shots": shots}
    return flow


def powtorzenia():
    """Zwroty z 3 słów wspólne z kwestiami innych filmów kanału i powtórzone w tym filmie (funkcja szkiców)."""
    spec = importlib.util.spec_from_file_location("buduj_szkice", HERE.parent / "szkice" / "buduj_szkice.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.powtorzenia([{"k": u[2], "kw": kwestia(u[7])} for u in ujecia()])


def main():
    rep = continuity.check(plan())
    for u in rep["units"]:
        print(f"jednostka {u['unit']} {u['title'] or 'Prolog':34s} {u['shots']:3d} ujęć {u['seconds']:6.1f} s, "
              f"lektor {u['voiceShare']:.0%}, błędy 3/2/1: {u['issues']['3']}/{u['issues']['2']}/{u['issues']['1']}")
    for i in rep["issues"]:
        print(f"  [{i['severity']}] {i['ref'] or 'akt ' + str(i['unit'])} {i['rule']}: {i['message']}")
    tot = rep["totals"]
    print(f"kontrola ciągłości (waga 3 / 2 / 1): {tot['3']} / {tot['2']} / {tot['1']}")
    zew, wew = powtorzenia()
    print(f"zwroty wspólne z innymi filmami kanału (3 słowa): {'; '.join(zew) if zew else 'brak'}")
    print(f"zwroty powtórzone w filmie: {'; '.join(wew) if wew else 'brak'}")
    return 1 if tot["3"] or tot["2"] else 0


if __name__ == "__main__":
    sys.exit(main())
