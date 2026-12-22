"""Plan filmu w postaci czytanej przez Studio i kontrola ciągłości księgi świata (ta sama co POST /api/projects/{id}/continuity/check).

  python3 docs/filmy/gwiezdne-wojny/ujecia/kontrola_ksiegi.py
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[3])]
import ksiega  # noqa: E402
from dane import AKTY, OPIS, kwestia, ujecia  # noqa: E402
from studio_core import continuity  # noqa: E402

TYTUL = "Star Wars Was Never Planned. The Numbers Prove It."
KADR = {"PO": "plan ogólny", "PP": "plan pełny", "PŚ": "plan średni", "Z": "zbliżenie", "D": "detal", "TYT": "karta / napis"}
RUCH = {"stat": "statyczna", "naj": "najazd", "odj": "odjazd", "pan": "panorama", "jaz": "jazda za postacią", "szarp": "szarpnięcie kamery"}
TYPE = {"PO": "wide", "PP": "wide", "PŚ": "medium", "Z": "close-up", "D": "insert", "TYT": "insert"}


def tc(t):
    return f"{int(t // 60)}:{t % 60:04.1f}"


def node(nid, title, description):
    return {"id": nid, "variants": [{"id": nid + "_v1", "title": title, "description": description}], "selected": nid + "_v1"}


def tytul(klucz):
    head = re.split(r"[;:.]", OPIS[klucz]["zd"][0][1])[0].replace(" już ", " ").strip()
    return head if len(head) <= 70 else head[:67].rsplit(" ", 1)[0] + "…"


def rozpiska():
    """Ujęcia z numerami scen, beatów i odwołaniami Studio."""
    flat, out, t = iter(ujecia()), [], 0.0
    for n, _t, _o, sceny in AKTY:
        for si, (stitle, place, beaty) in enumerate(sceny, 1):
            for bi, (btitle, shots) in enumerate(beaty, 1):
                for k in range(1, len(shots) + 1):
                    _a, nr, klucz, kadr, ruch, sec, opis, snd = next(flat)
                    oid = f"sc_d{n:02d}_{si}"
                    out.append(dict(akt=n, nr=nr, scena=si, stitle=stitle, place=place, beat=bi, btitle=btitle, klucz=klucz, kadr=kadr, ruch=ruch, sec=sec,
                                    opis=opis, snd=snd, title=tytul(klucz), t0=t, ref=f"d{n:02d}_{nr:02d}", oid=oid, bid=f"{oid}_b{bi}", sid=f"{oid}_b{bi}_s{k}"))
                    t += sec
    return out


def plan(stary=None):
    """`production_flow` Studio: Story Bible, akty, sekwencje, scenariusz, sceny, reżyseria i księga świata."""
    rows = rozpiska()
    flow = {**(stary or {}), "version": 1, "factual": True, "bible": ksiega.BIBLIA, "world": dict(ksiega.SWIAT), "book": ksiega.WARSZTAT,
            "acts": [], "sequences": [], "outlines": [], "scripts": {}, "director": {"mode": "manual", "plans": {}, "customPatterns": []},
            "master": node("master", TYTUL, " ".join(a[2] for a in AKTY))}
    flow["world"]["prologue"] = {"1": sum(r["akt"] == 0 for r in rows)}
    for n, atitle, aopis, sceny in AKTY:
        act, seq = f"act_{n:02d}", f"seq_d{n:02d}"
        owner = "act_01" if n == 0 else act
        mine = [r for r in rows if r["akt"] == n]
        if n:
            flow["acts"].append(node(act, f"Akt {n} · {atitle}", (AKTY[0][2] + " " if n == 1 else "") + aopis))
        flow["sequences"].append({**node(seq, f"{'Prolog' if n == 0 else 'Akt ' + str(n)} · {atitle}", " → ".join(s[0] for s in sceny) + "."),
                                  "actId": owner, "seconds": round(sum(r["sec"] for r in mine), 1)})
        flow["scripts"][owner] = "\n\n".join(x for x in [flow["scripts"].get(owner, "")] + [kwestia(r["snd"]) for r in mine] if x)
        for si, (stitle, place, beaty) in enumerate(sceny, 1):
            sr = [r for r in mine if r["scena"] == si]
            oid, beats = sr[0]["oid"], []
            for bi, (btitle, _s) in enumerate(beaty, 1):
                br = [r for r in sr if r["beat"] == bi]
                beats.append({"id": f"{oid}_b{bi}", "title": btitle, "goal": "; ".join(r["opis"] for r in br)[:3900], "tensionBefore": 4, "tensionAfter": 6,
                              "viewerKnows": " ".join(kwestia(r["snd"]) for r in br)[:1900], "characterKnows": "",
                              "soundCue": "; ".join(OPIS[r["klucz"]]["dzw"] for r in br)[:990],
                              "patternId": "exposition" if any(r["kadr"] == "TYT" for r in br) else "rapid-intercut" if any(r["ruch"] == "szarp" for r in br) else "slow-burn"})
            shots = [{"id": r["sid"], "beatId": r["bid"], "typeId": TYPE[r["kadr"]], "title": r["title"], "duration": r["sec"], "sound": r["snd"],
                      "description": f"[{tc(r['t0'])}–{tc(r['t0'] + r['sec'])}] ({KADR[r['kadr']]} · {RUCH[r['ruch']]}) {r['opis']}",
                      "transition": "dip" if r["kadr"] == "TYT" else "cut"} for r in sr]
            flow["outlines"].append({**node(oid, stitle, place), "sectionId": seq, "seconds": round(sum(r["sec"] for r in sr), 1)})
            flow["director"]["plans"][oid] = {"outlineId": oid, "sourceSignature": "", "patternId": beats[0]["patternId"], "mode": "manual",
                                              "notes": f"{'Prolog' if n == 0 else 'Akt ' + str(n)} · scena {si} · od {tc(sr[0]['t0'])}. Rozpiska: docs/filmy/gwiezdne-wojny/ujecia/",
                                              "beats": beats, "shots": shots}
    return flow


def main():
    rep = continuity.check(plan())
    for u in rep["units"]:
        print(f"jednostka {u['unit']} {u['title'] or 'Prolog':36s} {u['shots']:3d} ujęć {u['seconds']:6.1f} s, błędy 3/2/1: "
              f"{u['issues']['3']}/{u['issues']['2']}/{u['issues']['1']}")
    for i in rep["issues"]:
        print(f"  [{i['severity']}] {i['ref'] or 'akt ' + str(i['unit'])} {i['rule']}: {i['message']}")
    w, tot = ksiega.SWIAT, rep["totals"]
    print(f"księga: {len(w['places'])} miejsc, {len(w['characters'])} postaci, {len(w['props'])} rekwizytów, {len(w['threads'])} wątków, "
          f"{len(w['rules'])} zasad, {len(w['events'])} zdarzeń, {len(w['decisions'])} decyzji")
    print(f"kontrola ciągłości (waga 3 / 2 / 1): {tot['3']} / {tot['2']} / {tot['1']}")
    return 1 if tot["3"] or tot["2"] else 0


if __name__ == "__main__":
    sys.exit(main())
