"""Kontrola ciągłości księgi świata filmu o Brasie (ta sama funkcja co POST /api/projects/{id}/continuity/check)."""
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
RUCH = {"stat": "statyczna", "naj": "najazd", "odj": "odjazd", "pan": "panorama", "jaz": "jazda za postacią", "szarp": "szarpnięcie kamery"}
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
                              "duration": r["sec"], "transition": "dip" if r["kadr"] == "TYT" else "cut",
                              # continuity.py szuka kwestii w cudzysłowie „…”; przy "…" kontrola spoilerów niczego nie sprawdza
                              "sound": re.sub(r'"([^"]+)"', r"„\1”", r["snd"])})
                t += r["sec"]
            flow["outlines"].append({**node(oid, stitle, place), "sectionId": seq})
            flow["director"]["plans"][oid] = {"outlineId": oid, "mode": "manual", "shots": shots}
    return flow


def main():
    rep = continuity.check(plan())
    for u in rep["units"]:
        print(f"jednostka {u['unit']} {u['title'] or 'Prolog':36s} {u['shots']:3d} ujęć {u['seconds']:6.1f} s, "
              f"lektor {u['voiceShare']:.0%}, błędy 3/2/1: {u['issues']['3']}/{u['issues']['2']}/{u['issues']['1']}")
    for i in rep["issues"]:
        print(f"  [{i['severity']}] {i['ref'] or 'akt ' + str(i['unit'])} {i['rule']}: {i['message']}")
    tot = rep["totals"]
    print(f"kontrola ciągłości (waga 3 / 2 / 1): {tot['3']} / {tot['2']} / {tot['1']}")
    return 1 if tot["3"] or tot["2"] else 0


if __name__ == "__main__":
    sys.exit(main())
