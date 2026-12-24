"""Studio: film „Why Steve Jobs and Bill Gates Couldn't Talk” — plan, ujęcia na żywo, muzyka, efekty, lektor i recenzje robocze.

  python3 -I output/jobs-gates/studio_film.py wszystko   — wszystko po kolei (Studio musi działać)
  … plan      — Story Bible, akty, sekwencje, scenariusz, reżyseria, 75 ujęć (legacy.teatr: Studio rysuje je z kodu), księga świata
  … klatki    — klatka zapasowa każdego ujęcia i oś v1
  … dzwiek    — muzyka (a2, głośność 0,8) i efekty (a3, 1,0) z dzwiek_en/ na cały film
  … lektor    — kwestie z lektor_en/ na a1 w swoich chwilach (na razie głos TYMCZASOWY)
  … recenzje  — recenzje robocze aktów: status „robocza”, zatwierdza reżyser
  … log "co" "dlaczego" "wynik" [plik,plik]  — wpis w dzienniku pracy

Skrypt niczego nie zatwierdza za reżysera. Uruchomiony drugi raz odświeża ten sam projekt (szuka go po tytule), więc działa
i w chmurze, i na komputerze reżysera. Źródła i fakty wgrywa docs/filmy/jobs-gates/studio_projekt.py.
"""
import json
import math
import mimetypes
import os
import re
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
import uuid
import wave
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
FILM = REPO / "docs/filmy/jobs-gates"
os.environ.setdefault("SZKIC", "1")
sys.path[:0] = [str(HERE), str(FILM / "ujecia"), str(FILM)]
import ksiega  # noqa: E402
from dane import AKTY, HAK, LEKTOR, kwestia, okno_kwestii, ujecia  # noqa: E402
from studio_projekt import API, OPENER, TYTUL, call, projekt  # noqa: E402
from studio_projekt import main as projekt_zrodla  # noqa: E402

AUTO_UWAGA = re.compile(r"^(Kadr|Typ|Beat|Dźwięk|Cel|Przejście):")
KADR = {"PO": "plan ogólny", "PP": "plan pełny", "PŚ": "plan średni", "Z": "zbliżenie", "D": "detal", "TYT": "karta / napis"}
RUCH = {"stat": "statyczna", "naj": "najazd", "odj": "odjazd", "pan": "panorama", "jaz": "jazda za postacią", "szarp": "szarpnięcie kamery"}
TYPE = {"PO": "wide", "PP": "wide", "PŚ": "medium", "Z": "close-up", "D": "insert", "TYT": "insert"}
NAPIECIE = {0: 8, 1: 5, 2: 7, 3: 8, 4: 6, 5: 8, 6: 6, 7: 9}


def tc(t):
    return f"{int(t // 60)}:{t % 60:04.1f}"


def node(nid, title, description):
    return {"id": nid, "variants": [{"id": nid + "_v1", "title": title, "description": description}], "selected": nid + "_v1"}


def tytul(opis):
    head = re.sub(r"^\d+(,\d+)? s ", "", opis.split(" · ")[0]).split(";")[0].split(":")[0].strip()
    head = head[0].upper() + head[1:]
    return head if len(head) <= 70 else head[:67].rsplit(" ", 1)[0] + "…"


def rozpiska():
    import render
    flat, out = iter(ujecia()), []
    for n, _, _, sceny in AKTY:
        for si, (stitle, place, beaty) in enumerate(sceny, 1):
            for bi, (btitle, shots) in enumerate(beaty, 1):
                for k in range(1, len(shots) + 1):
                    _, nr, klucz, kadr, ruch, sec, opis, snd = next(flat)
                    out.append(dict(akt=n, nr=nr, scena=si, stitle=stitle, place=place, beat=bi, btitle=btitle, klucz=klucz, kadr=kadr, ruch=ruch,
                                    sec=sec, opis=render.opis_na_osi(klucz, opis), snd=snd, ref=f"d{n:02d}_{nr:02d}", oid=f"sc_d{n:02d}_{si}",
                                    bid=f"sc_d{n:02d}_{si}_b{bi}", sid=f"sc_d{n:02d}_{si}_b{bi}_s{k}"))
    return out


def dzwieki_ujecia(klucz, sec):
    """Co słychać w ujęciu (zdarzenia.py) — do pola „Dźwięk” w Studio."""
    from lektor import sl
    from zdarzenia import ZDARZENIA
    nazwy = dict.fromkeys(k.replace("_", " ") for _t, k, _d, _o in ZDARZENIA[klucz](lambda s, n=1: sl(klucz, s, n), sec))
    return ", ".join(nazwy)


def _zapisz_flow(p, flow):
    return call("PUT", f"/projects/{p['id']}/flow", {"expected_revision": p["revision"], "flow": flow})


def _edycje(pid, ops):
    p = call("GET", f"/projects/{pid}")
    for i in range(0, len(ops), 200):
        p = call("POST", f"/projects/{pid}/edits", {"expected_revision": p["revision"], "operations": ops[i:i + 200]})
    return p


def plan():
    pid = projekt()
    p, rows = call("GET", f"/projects/{pid}"), rozpiska()
    old = p["legacy"].get("production_flow") or {}
    flow = {**old, "version": 1, "factual": True, "bible": ksiega.BIBLIA, "world": dict(ksiega.SWIAT), "book": ksiega.WARSZTAT, "acts": [], "sequences": [],
            "outlines": [], "scripts": {}, "director": {"mode": "manual", "plans": {}, "customPatterns": []}, "approved": old.get("approved") or {}}
    flow["master"] = node("master", TYTUL, " ".join(a[2] for a in AKTY))
    flow["world"]["prologue"] = {"1": sum(r["akt"] == 0 for r in rows)}
    t = 0.0
    for n, atitle, aopis, sceny in AKTY:
        act, seq = f"act_{n:02d}", f"seq_d{n:02d}"
        owner, nazwa = "act_01" if n == 0 else act, "Prolog" if n == 0 else f"Akt {n}"
        mine = [r for r in rows if r["akt"] == n]
        if n:
            flow["acts"].append(node(act, f"Akt {n} · {atitle}", aopis if n != 1 else AKTY[0][2] + " " + aopis))
        flow["sequences"].append({**node(seq, f"{nazwa} · {atitle}", " → ".join(s[0] for s in sceny) + "."), "actId": owner,
                                  "seconds": round(sum(r["sec"] for r in mine), 1)})
        flow["scripts"][owner] = "\n\n".join(x for x in [flow["scripts"].get(owner, "")] + [kwestia(r["snd"]) for r in mine] if x)
        for si, (stitle, place, beaty) in enumerate(sceny, 1):
            oid, s0, nap = f"sc_d{n:02d}_{si}", t, NAPIECIE.get(n, 6)
            beats, shots = [], []
            for bi, (btitle, _) in enumerate(beaty, 1):
                brows = [r for r in mine if r["scena"] == si and r["beat"] == bi]
                beats.append({"id": f"{oid}_b{bi}", "title": btitle, "goal": "; ".join(r["opis"] for r in brows)[:3900], "tensionBefore": max(0, nap - 1),
                              "tensionAfter": min(10, nap + (bi == len(beaty))), "viewerKnows": " ".join(kwestia(r["snd"]) for r in brows)[:1900],
                              "characterKnows": "", "soundCue": "; ".join(dzwieki_ujecia(r["klucz"], r["sec"]) for r in brows)[:990],
                              "patternId": "exposition" if any(r["kadr"] == "TYT" for r in brows) else
                              "rapid-intercut" if any(r["ruch"] == "szarp" for r in brows) else "slow-burn"})
                for r in brows:
                    r["title"] = tytul(r["opis"])
                    shots.append({"id": r["sid"], "beatId": r["bid"], "typeId": TYPE[r["kadr"]], "title": r["title"],
                                  "description": f"[{tc(t)}–{tc(t + r['sec'])}] ({KADR[r['kadr']]} · {RUCH[r['ruch']]}) {r['opis']}", "duration": r["sec"],
                                  "transition": "dip" if r["kadr"] == "TYT" else "cut", "sound": (r["snd"] + " " + dzwieki_ujecia(r["klucz"], r["sec"])).strip()[:990]})
                    t += r["sec"]
            flow["outlines"].append({**node(oid, stitle, f"{place}. Beaty: " + ", ".join(b[0] for b in beaty) + "."), "sectionId": seq, "seconds": round(t - s0, 1)})
            flow["director"]["plans"][oid] = {"outlineId": oid, "sourceSignature": "", "patternId": beats[0]["patternId"], "mode": "manual", "beats": beats,
                                              "shots": shots, "notes": f"{nazwa} · scena {si} · {tc(s0)}–{tc(t)} filmu. Rozpiska: docs/filmy/jobs-gates/ujecia/dane.py"}
    # podpisy planów liczy ten sam kod co Studio; ZATWIERDZ puste = żadnego zatwierdzenia za reżysera
    flow = json.loads(subprocess.run(["node", "--experimental-strip-types", "--no-warnings", str(REPO / "output/nvidia/podpisy.mjs"), str(REPO / "apps/studio/src/flowTypes.ts")],
                                     input=json.dumps(flow), capture_output=True, text=True, check=True, env={**os.environ, "ZATWIERDZ": ""}).stdout)
    p = _zapisz_flow(p, flow)
    fps = p["sequence"]["fps_num"] / p["sequence"]["fps_den"]
    by_key = {s["legacy"]["klucz"]: s for s in p["scenes"] if s.get("legacy", {}).get("klucz")}
    scenes, cursor = [], 0
    for r in rows:
        frames = max(1, round(r["sec"] * fps))
        s = by_key.get(r["klucz"]) or {"mode": "search", "asset_id": None, "voice_asset_id": None, "variants": [], "fact_ids": [], "role": "illustration",
                                       "locked": False, "animation": "static", "timing": "estimated"}
        jego = [x for x in (s.get("director_notes") or "").split("\n") if x.strip() and not AUTO_UWAGA.match(x.strip())]  # uwagi reżysera zostają
        auto = f"Kadr: {KADR[r['kadr']]} · {RUCH[r['ruch']]}. Beat: {r['btitle']}. Dźwięk: {dzwieki_ujecia(r['klucz'], r['sec'])}"
        s.update(title=f"{r['stitle']} · {r['nr']:02d} · {r['title']}", narration=kwestia(r["snd"]), description=r["opis"],
                 director_notes="\n\n".join([auto] + (["\n".join(jego)] if jego else []))[:3000], start=cursor, duration=frames,
                 prompt=f"Rysowane kodem: output/jobs-gates, funkcja s_{r['klucz']} ({r['ref']}).", motion_prompt=RUCH[r["ruch"]] if r["ruch"] != "stat" else "",
                 search_query=r["title"], legacy={**s.get("legacy", {}), "flow_act_id": f"act_{max(1, r['akt']):02d}", "flow_section_id": f"seq_d{r['akt']:02d}",
                                                  "flow_outline_id": r["oid"], "flow_director_shot_id": r["sid"], "flow_director_beat_id": r["bid"],
                                                  "flow_director_kind": TYPE[r["kadr"]], "klucz": r["klucz"],
                                                  "teatr": {"film": "jobs-gates", "jezyk": "en", "odn": r["ref"]}})
        scenes.append(s)
        cursor += frames
    call("PATCH", f"/projects/{pid}", {"expected_revision": p["revision"], "changes": {"scenes": scenes}})
    rep = call("POST", f"/projects/{pid}/continuity/check", {})
    for i in rep["issues"]:
        print(f"  [{i['severity']}] {i.get('ref') or ('akt ' + str(i.get('unit')))} {i['rule']}: {i['message']}")
    tot = rep["totals"]
    print(f"projekt {pid} | {len(rows)} ujęć, {tc(t)} | kontrola ciągłości świata {tot.get('3', 0)}/{tot.get('2', 0)}/{tot.get('1', 0)} (waga 3/2/1)")


def upload(pid, path, name):
    b = uuid.uuid4().hex
    mime = mimetypes.guess_type(name)[0] or ("audio/mp4" if name.endswith(".m4a") else "image/png")
    head = f"--{b}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"{name}\"\r\nContent-Type: {mime}\r\n\r\n".encode()
    req = urllib.request.Request(API + f"/projects/{pid}/media", method="POST", data=head + Path(path).read_bytes() + f"\r\n--{b}--\r\n".encode(),
                                 headers={"Content-Type": f"multipart/form-data; boundary={b}", "X-Docos-Request": "1"})
    try:
        return json.loads(OPENER.open(req, timeout=300).read())["asset"]["id"]
    except urllib.error.HTTPError as e:
        raise SystemExit(f"wgranie {name}: {e.code} {e.read().decode(errors='replace')[:400]}")


def _klatka(a):
    import render as R
    i, p = a
    t0, t1 = R.SCENES[i][:2]
    R.frame(t0 + (t1 - t0) * 0.55).save(p)


def klatki():
    from multiprocessing import Pool
    pid, rows = projekt(), rozpiska()
    with tempfile.TemporaryDirectory() as td:
        lista = [(i, f"{td}/{r['ref']}.png") for i, r in enumerate(rows)]
        with Pool(min(4, os.cpu_count() or 1)) as pool:
            pool.map(_klatka, lista, chunksize=4)
        done = {r["klucz"]: upload(pid, plik, f"{r['ref']} {r['klucz']} klatka.png") for r, (_, plik) in zip(rows, lista)}
    p = call("GET", f"/projects/{pid}")
    scenes = [{**s, **({"asset_id": done[k], "mode": "upload", "animation": "static"} if (k := s["legacy"].get("klucz")) in done else {})} for s in p["scenes"]]
    call("PATCH", f"/projects/{pid}", {"expected_revision": p["revision"], "changes": {"scenes": scenes}})
    p = _edycje(pid, [{"type": "remove_clip", "clip_id": c["id"]} for c in p["sequence"]["clips"] if c["track_id"] == "v1"])
    for s in sorted(p["scenes"], key=lambda x: x["start"]):
        p = call("POST", f"/projects/{pid}/scenes/{s['id']}/to-timeline", {"expected_revision": p["revision"]})
    v1 = [c for c in p["sequence"]["clips"] if c["track_id"] == "v1"]
    print(f"klatki: {len(done)} ujęć, na osi v1 {len(v1)} klipów")


def dzwiek():
    pid = projekt()
    p = call("GET", f"/projects/{pid}")
    fps = p["sequence"]["fps_num"] / p["sequence"]["fps_den"]
    total = max(s["start"] + s["duration"] for s in p["scenes"])
    ops = [{"type": "remove_clip", "clip_id": c["id"]} for c in p["sequence"]["clips"] if c["track_id"] in ("a2", "a3")]
    from zloz import EFEKTY, MUZYKA, _znajdz_dzwiek, dlugosc_audio
    for track, name, vol in (("a2", "muzyka", MUZYKA), ("a3", "efekty", EFEKTY)):
        src = _znajdz_dzwiek(name) or sys.exit(f"brak dzwiek_en/{name}.m4a — uruchom {name}.py")
        aid = upload(pid, src, f"{name} — cały film{src.suffix}")
        ops.append({"type": "add_clip", "clip": {"track_id": track, "asset_id": aid, "title": f"{name.capitalize()} · cały film", "start": 0,
                                                 "duration": max(1, min(total, round(dlugosc_audio(src) * fps))), "volume": vol}})
    _edycje(pid, ops)
    print("dźwięk: muzyka na a2, efekty na a3, cały film")


def lektor():
    from zloz import LEKTOR_GLOSNOSC
    pid = projekt()
    p = call("GET", f"/projects/{pid}")
    fps = p["sequence"]["fps_num"] / p["sequence"]["fps_den"]
    po_kluczu = {s["legacy"].get("klucz"): s for s in p["scenes"]}
    ops = [{"type": "remove_clip", "clip_id": c["id"]} for c in p["sequence"]["clips"] if c["track_id"] == "a1"]
    n, zbiorcza = 0, HERE / "dzwiek_en/lektor_tymczasowy.m4a"
    if not any(LEKTOR.glob("*.wav")) and zbiorcza.exists():  # komputer bez nagrań: jedna ścieżka głosu tymczasowego
        total = max(s["start"] + s["duration"] for s in p["scenes"])
        ops.append({"type": "add_clip", "clip": {"track_id": "a1", "asset_id": upload(pid, zbiorcza, zbiorcza.name), "title": "GŁOS TYMCZASOWY · cały film",
                                                 "start": 0, "duration": total, "volume": round(LEKTOR_GLOSNOSC, 3)}})
        _edycje(pid, ops)
        print("lektor: jedna ścieżka głosu tymczasowego na a1")
        return
    for r in rozpiska():
        txt, wav = kwestia(r["snd"]), LEKTOR / f"{r['klucz']}.wav"
        if not txt:
            continue
        if not wav.exists():
            raise SystemExit(f"brak nagrania lektora: {wav}")
        meta = json.loads(wav.with_suffix(".json").read_text(encoding="utf-8"))
        tymcz = "GŁOS TYMCZASOWY · " if "zastepczy" in str(meta.get("glos", "")) else "Lektor · "
        with wave.open(str(wav)) as w:
            dl = w.getnframes() / w.getframerate()
        s = po_kluczu[r["klucz"]]
        ops.append({"type": "add_clip", "clip": {"track_id": "a1", "asset_id": upload(pid, wav, f"lektor {r['klucz']}.wav"), "scene_id": s["id"], "title": tymcz + txt[:80],
                                                 "start": max(0, s["start"] + round(okno_kwestii(r["snd"], r["klucz"] in HAK)[0] * fps)),
                                                 "duration": max(1, math.ceil(dl * fps)), "volume": round(LEKTOR_GLOSNOSC, 3)}})
        n += 1
    _edycje(pid, ops)
    print(f"lektor: {n} kwestii na a1")


def recenzje():
    """Recenzje robocze: co sprawdziły narzędzia i oglądanie klatek. „ok” tylko tam, gdzie jest wynik; decyzja należy do reżysera."""
    pid = projekt()
    lista = json.loads((FILM / "recenzje.json").read_text(encoding="utf-8"))
    for n, atitle, _, _ in AKTY:
        if n:
            p = call("GET", f"/projects/{pid}")
            call("POST", f"/projects/{pid}/flow/review/act_{n:02d}", {"expected_revision": p["revision"], "status": "robocza", "reviewer": "Claude (kontrole i oglądanie klatek)",
                                                                     "notes": f"Akt {n} · {atitle}: {lista['akty'][str(n)]} Czeka na reżysera.", "checklist": lista["lista"]})
    print(f"recenzje robocze: {len(AKTY) - 1} aktów, czekają na reżysera")


def log(co, dlaczego, wynik, pliki="output/jobs-gates/,docs/filmy/jobs-gates/"):
    pid = projekt()
    p = call("GET", f"/projects/{pid}")
    call("POST", f"/projects/{pid}/flow/log", {"expected_revision": p["revision"], "entry": {
        "who": "Claude", "kind": "tworzenie", "summary": co, "details": f"Dlaczego: {dlaczego}\n\nWynik kontroli: {wynik}", "files": pliki.split(",")}})
    print("dziennik:", co)


def wszystko():
    sys.argv = sys.argv[:1]
    projekt_zrodla()
    for f in (plan, klatki, dzwiek, lektor, recenzje):
        f()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    {"plan": plan, "klatki": klatki, "dzwiek": dzwiek, "lektor": lektor, "recenzje": recenzje, "log": log, "wszystko": wszystko}[sys.argv[1]](*(sys.argv[2:] if sys.argv[1] == "log" else ()))
