"""Składa z rozpiski i księgi plan filmu dla Studio (legacy.production_flow). Używają go kontrola_rozpiski.py i studio_projekt.py."""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ksiega  # noqa: E402
from dane import AKTY, POWAGA, kwestia, ujecia  # noqa: E402
from miejsca import GDZIE, MIEJSCA  # noqa: E402

TYTUL = "The Repairman Who Saved Nintendo"
KADR = {"PO": "plan ogólny", "PP": "plan pełny", "PŚ": "plan średni", "Z": "zbliżenie", "D": "detal"}
RUCH = {"stat": "statyczna", "naj": "najazd", "odj": "odjazd", "pan": "panorama", "jaz": "jazda za postacią", "szarp": "szarpnięcie kamery"}
TYPE = {"PO": "wide", "PP": "wide", "PŚ": "medium", "Z": "close-up", "D": "insert"}
NAPIECIE = {0: 8, 1: 6, 2: 6, 3: 8, 4: 8, 5: 7}  # 0–10, na początku aktu


def tc(t):
    return f"{int(t // 60)}:{t % 60:04.1f}"


def nazwa(akt):
    return "Prolog" if akt == 0 else f"Akt {akt}"


def node(nid, title, description):
    return {"id": nid, "variants": [{"id": nid + "_v1", "title": title, "description": description}], "selected": nid + "_v1"}


def tytul(opis):
    """Krótki tytuł ujęcia z pierwszego wydarzenia."""
    glowa = re.sub(r"^0,0 s ", "", opis).split(";")[0].split(" (")[0].strip()
    glowa = re.sub(r"^(skrót|zbliżenie|scena poważna)[^:]*: ", "", glowa)
    glowa = glowa[0].upper() + glowa[1:]
    return glowa if len(glowa) <= 70 else glowa[:67].rsplit(" ", 1)[0] + "…"


def dzwiek(snd):
    """Kontrola ciągłości rozpoznaje mowę po cudzysłowach „ ”; bez zamiany nie sprawdzałaby spoilerów w kwestiach."""
    return f"Lektor EN: „{kwestia(snd)}”" if kwestia(snd) else ""


def wiersze():
    """Ujęcia z miejscem w planie: akt, scena, beat, czasy i identyfikatory."""
    flat, out, t = iter(ujecia()), [], 0.0
    for n, _t, _o, sceny in AKTY:
        for si, (scena, beaty) in enumerate(sceny, 1):
            for bi, (beat, shots) in enumerate(beaty, 1):
                for k in range(1, len(shots) + 1):
                    _n, nr, klucz, kadr, ruch, sec, opis, snd = next(flat)
                    oid = f"sc_d{n:02d}_{si}"
                    out.append(dict(akt=n, nr=nr, scena=scena, beat=beat, klucz=klucz, kadr=kadr, ruch=ruch, sec=sec, opis=opis, snd=snd, t0=t, tytul=tytul(opis),
                                    miejsce=GDZIE[klucz], ref=f"d{n:02d}_{nr:02d}", oid=oid, bid=f"{oid}_b{bi}", sid=f"{oid}_b{bi}_s{k}"))
                    t += sec
    return out


def _beat(bid, brows, napiecie, ostatni):
    return {"id": bid, "title": brows[0]["beat"], "goal": " ".join(r["opis"] for r in brows)[:3900], "tensionBefore": max(0, napiecie - 1),
            "tensionAfter": min(10, napiecie + int(ostatni)), "viewerKnows": " ".join(kwestia(r["snd"]) for r in brows)[:1900], "characterKnows": "",
            "soundCue": "Scena poważna: muzyka cicho, bez akcentów." if any(r["klucz"] in POWAGA for r in brows) else "",
            "patternId": "rapid-intercut" if any(r["ruch"] == "szarp" for r in brows) else "slow-burn"}


def plan(stary=None):
    """Plan filmu. `stary` to dotychczasowy plan z projektu: zostają w nim szkice, dziennik i recenzje."""
    rows = wiersze()
    flow = {**(stary or {}), "version": 1, "factual": True, "bible": ksiega.BIBLIA, "book": ksiega.WARSZTAT,
            "world": {**ksiega.SWIAT, "prologue": {"1": sum(r["akt"] == 0 for r in rows)}}, "master": node("master", TYTUL, " ".join(a[2] for a in AKTY)),
            "acts": [], "sequences": [], "outlines": [], "scripts": {}, "director": {"mode": "manual", "plans": {}, "customPatterns": []}}
    for n, atitle, aopis, sceny in AKTY:
        act, seq = f"act_{max(1, n):02d}", f"seq_d{n:02d}"  # prolog należy do aktu 1 (world.prologue)
        mine = [r for r in rows if r["akt"] == n]
        if n:
            flow["acts"].append(node(act, f"Akt {n} · {atitle}", (AKTY[0][2] + " " if n == 1 else "") + aopis))
        flow["sequences"].append({**node(seq, f"{nazwa(n)} · {atitle}", " → ".join(s[0] for s in sceny) + "."), "actId": act, "seconds": round(sum(r["sec"] for r in mine), 1)})
        flow["scripts"][act] = "\n\n".join(x for x in [flow["scripts"].get(act, "")] + [kwestia(r["snd"]) for r in mine] if x)
        for oid in dict.fromkeys(r["oid"] for r in mine):
            sr = [r for r in mine if r["oid"] == oid]
            bids = list(dict.fromkeys(r["bid"] for r in sr))
            gdzie = "; ".join(MIEJSCA[m][1] for m in dict.fromkeys(r["miejsce"] for r in sr))
            t0, t1 = sr[0]["t0"], sr[-1]["t0"] + sr[-1]["sec"]
            flow["outlines"].append({**node(oid, sr[0]["scena"], f"{gdzie}. Beaty: {', '.join(dict.fromkeys(r['beat'] for r in sr))}."), "sectionId": seq, "seconds": round(t1 - t0, 1)})
            beats = [_beat(b, [r for r in sr if r["bid"] == b], NAPIECIE[n], b == bids[-1]) for b in bids]
            flow["director"]["plans"][oid] = {
                "outlineId": oid, "sourceSignature": "", "patternId": beats[0]["patternId"], "mode": "manual", "beats": beats,
                "notes": f"{nazwa(n)} · {tc(t0)}–{tc(t1)} filmu. Rozpiska: docs/filmy/nintendo/ujecia/dane.py",
                "shots": [{"id": r["sid"], "beatId": r["bid"], "typeId": TYPE[r["kadr"]], "title": r["tytul"], "duration": r["sec"], "transition": "cut", "sound": dzwiek(r["snd"]),
                           "description": f"[{tc(r['t0'])}–{tc(r['t0'] + r['sec'])}] ({KADR[r['kadr']]} · {RUCH[r['ruch']]}) {r['opis']}"} for r in sr]}
    return flow
