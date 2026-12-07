"""Studio: film o Joulupukki (fiński Mikołaj = „świąteczny kozioł”) — projekt, źródła, fakty, warsztat i szkice, bez eksportu.

Wzór: output/szamil-diuna/studio_film.py (gałąź dune). Rozpiska, plan, klatki, lektor i dźwięk dojdą po wyborze szkicu.

  python3 -I studio_film.py nowy     — zakłada projekt w Studio (kanał jak „Imam / Diuna”), zapisuje studio.json
  python3 -I studio_film.py rozwoj   — źródła i fakty (karta filmu), warsztat (docs/filmy/joulupukki/warsztat.json)
  python3 -I studio_film.py szkice   — import szkiców A/B/C z docs/filmy/joulupukki/szkice/
  python3 -I studio_film.py plan     — Story Bible, księga, Master Story, akty, sekwencje, scenariusz, plan scen, reżyseria
                                       i ujęcia z rozpiski (dane.py); ujęcia dopasowane po legacy.klucz; kontrola ciągłości
                                       i wpis w dzienniku (ZATWIERDZ=master,acts,… odnawia podpisy zatwierdzonych etapów)
  python3 -I studio_film.py log "co" "dlaczego" "wynik"  — wpis w dzienniku pracy (POST /flow/log)
  python3 -I studio_film.py pc <kopia_projektu_PC.json>  — lektor, muzyka, efekty, uwagi i markery reżysera z PC (po plan
                                       i NOWA_OS=1 klatki)
Studio musi działać (port 8876). Identyfikator projektu pamięta studio.json obok skryptu.
"""
import json
import mimetypes
import os
import re
import subprocess
import sys
import tempfile
import uuid
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = Path("/Users/krystiangaleczka/Documents/YT")  # Studio żyje w głównym katalogu (worktree filmu ma dowiązania)
FILM = REPO / "docs/filmy/joulupukki"
API = f"http://127.0.0.1:{os.environ.get('DOCOS_API_PORT', '8876')}/api"
HEAD = {"Content-Type": "application/json", "X-Docos-Request": "1"}
STATE = HERE / "studio.json"
TITLE = "Joulupukki — Santa Was a Christmas Goat (robocze)"
KANAL = "channel_f066137b388e4ed8"
sys.path.insert(0, str(FILM / "ujecia"))
import ksiega  # noqa: E402
from dane import AKTY, kwestia, ujecia  # noqa: E402

AUTO_UWAGA = re.compile(r"^(Kadr|Typ|Beat|Dźwięk|Cel|Przejście):")
KADR = {"PO": "plan ogólny", "PP": "plan pełny", "PŚ": "plan średni", "Z": "zbliżenie", "D": "detal", "TYT": "karta / napis"}
RUCH = {"stat": "statyczna", "naj": "najazd", "odj": "odjazd", "pan": "panorama", "jaz": "jazda za postacią",
        "szarp": "szarpnięcie kamery"}
TYPE = {"PO": "wide", "PP": "wide", "PŚ": "medium", "Z": "close-up", "D": "insert", "TYT": "insert"}
NAPIECIE = {0: 7, 1: 7, 2: 6, 3: 6, 4: 7}  # krzywa filmu: napięcie aktu 0–10  # ten sam kanał co „Imam / Diuna” (prj_738d7663d85e4b2d)

ZRODLA = [
    ("src_yle", "Finnish Christmas traditions explained", "Yle News", "https://yle.fi/a/3-12236370"),
    ("src_joulupukki", "Joulupukki", "Wikipedia", "https://en.wikipedia.org/wiki/Joulupukki"),
    ("src_yule_goat", "Yule goat", "Wikipedia", "https://en.wikipedia.org/wiki/Yule_goat"),
    ("src_knut", "Saint Knut's Day", "Wikipedia", "https://en.wikipedia.org/wiki/Saint_Knut%27s_Day"),
    ("src_pdr", "Season's Bleatings: Finnish Photographs of the Nuuttipukki (1928)", "The Public Domain Review",
     "https://publicdomainreview.org/collection/nuuttipukki/"),
    ("src_britannica_nicholas", "St. Nicholas", "Encyclopaedia Britannica", "https://www.britannica.com/biography/Saint-Nicholas"),
    ("src_bari", "Bari Sailors – 1087", "St. Nicholas Center",
     "https://www.stnicholascenter.org/who-is-st-nicholas/saint-in-bari/bari-sailors-1087"),
    ("src_met_nast", "Santa Claus in Camp (Harper's Weekly, 1863)", "The Metropolitan Museum of Art",
     "https://metmuseum.org/art/collection/search/429261"),
    ("src_coke_sundblom", "Haddon Sundblom and the Coca-Cola Santas", "The Coca-Cola Company",
     "https://www.coca-colacompany.com/about-us/history/haddon-sundblom-and-the-coca-cola-santas"),
    ("src_rautio", "Markus Rautio", "Wikipedia", "https://en.wikipedia.org/wiki/Markus_Rautio"),
    ("src_korvatunturi", "Korvatunturi", "Wikipedia", "https://en.wikipedia.org/wiki/Korvatunturi"),
    ("src_roosevelt", "Roosevelt cottage", "Santa Claus Village", "https://santaclausvillage.info/info-and-tips/roosevelt-cottage/"),
    ("src_finland_fi", "Yes, Santa Claus is from Finland: Ten top facts about Father Christmas", "thisisFINLAND",
     "https://finland.fi/?p=113931"),
    ("src_gavle", "Gävle goat", "Wikipedia", "https://en.wikipedia.org/wiki/G%C3%A4vle_goat"),
]
FAKTY = [
    ("Joulupukki literally means 'Christmas goat'; pukki comes from Old Swedish bukker.", "src_joulupukki", "VERIFIED", ""),
    ("On St Knut's Day, 13 January, young men dressed as goats (nuuttipukki) in inverted fur coats, birch-bark or leather masks "
     "and horns, sometimes with a sauna whisk as a tail.", "src_knut", "VERIFIED", "PDR: written sources from the mid-1800s."),
    ("The goats went door to door demanding leftover food and especially leftover alcohol; if refused they scared the children "
     "or did mischief.", "src_yle", "VERIFIED", "No source says they beat people with a stick (Gemini) — not in the narration."),
    ("Nuuttipukki appear in written sources from the mid-nineteenth century and are suspected to be older; today children play "
     "them.", "src_pdr", "VERIFIED", ""),
    ("In the 19th century the Yule goat's role shifted to gift-bringer and was replaced by jultomte/julenisse, but Finland kept "
     "the name Joulupukki.", "src_yule_goat", "VERIFIED", ""),
    ("About a century ago Finnish Santa came in a fur coat and meant to scare the children before handing out gifts "
     "(archivist Juha Nirkko).", "src_yle", "VERIFIED", ""),
    ("Nicholas was a 4th-century bishop of Myra (today Turkey); the dowry gold and the slap of Arius are legends.",
     "src_britannica_nicholas", "VERIFIED", "Legend wording in the narration."),
    ("In 1087 sailors from Bari carried Saint Nicholas's relics from Myra to Italy.", "src_bari", "VERIFIED", ""),
    ("Thomas Nast's 'Santa Claus in Camp' was on the cover of Harper's Weekly on 3 January 1863.", "src_met_nast", "VERIFIED", ""),
    ("Nast changed Santa's coat from tan to red; the 1931 Sundblom ads did not invent the red suit.", "src_coke_sundblom",
     "VERIFIED", ""),
    ("In 1927 'Uncle Markus' Rautio told children on the radio that Santa lives on Korvatunturi; no recording survives.",
     "src_rautio", "VERIFIED", "Yle: traditional account, no recordings or scripts remain."),
    ("Korvatunturi means 'Ear Fell'; it is claimed the ear shape lets Santa hear every child's wish.", "src_korvatunturi",
     "VERIFIED", "Hedged in the source."),
    ("A cabin was built at the Arctic Circle near Rovaniemi in under two weeks for Eleanor Roosevelt's visit (ready 11 June "
     "1950); it grew into Santa Claus Village.", "src_roosevelt", "VERIFIED", ""),
    ("On Christmas Eve Finnish Santa often knocks on the door and asks whether there are good children there.", "src_finland_fi",
     "VERIFIED", ""),
    ("Gävle has built a straw goat since 1966; by December 2025, 43 of 60 had been destroyed or damaged, 30 burned; on "
     "3 December 2005 people dressed as Santa and a gingerbread man burned it with flaming arrows.", "src_gavle", "VERIFIED",
     "Costumes from witness accounts — 'someone dressed as Santa'."),
]


def call(path, body=None, method=None):
    req = urllib.request.Request(API + path, method=method or ("POST" if body is not None else "GET"), headers=HEAD,
                                 data=None if body is None else json.dumps(body).encode())
    try:
        with urllib.request.urlopen(req) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        raise SystemExit(f"Studio odrzuciło {method or 'POST'} {path}: {e.code} {e.read().decode()[:800]}")


def pid():
    return json.loads(STATE.read_text())["pid"]


def nowy():
    if STATE.exists():
        raise SystemExit(f"projekt już jest: {pid()}")
    p = call("/projects", {"title": TITLE, "language": "en", "channel_id": KANAL,
                           "film_format": "teatr papierowy · Joulupukki, fiński Mikołaj-kozioł · ok. 5:30"})
    STATE.write_text(json.dumps({"pid": p["id"]}, indent=1) + "\n")
    print("nowy projekt:", p["id"])


def rozwoj():
    p = call(f"/projects/{pid()}")
    flow = dict(p["legacy"].get("production_flow") or {})
    flow.setdefault("version", 1)
    flow["factual"] = True
    flow["book"] = json.loads((FILM / "warsztat.json").read_text())
    for k, v in {"master": {"id": "master", "variants": [], "selected": None}, "acts": [], "sequences": [], "outlines": [],
                 "scripts": {}, "approved": {}, "reviews": [], "director": {"mode": "manual", "plans": {}, "customPatterns": []}}.items():
        flow.setdefault(k, v)
    p = call(f"/projects/{p['id']}/flow", {"expected_revision": p["revision"], "flow": flow}, "PUT")
    zrodla = [{"provider": "web", "id": i, "title": t, "author": a, "url": u, "accessed_at": "2026-12-02"} for i, t, a, u in ZRODLA]
    tytuly = {i: t for i, t, _, _ in ZRODLA}
    adresy = {i: u for i, _, _, u in ZRODLA}
    fakty = [{"id": f"fact_{n:02d}", "claim": c, "source": tytuly[s], "source_id": s, "url": adresy[s], "status": st, "note": nt,
              "checked_at": "2026-12-02"} for n, (c, s, st, nt) in enumerate(FAKTY, 1)]
    p = call(f"/projects/{p['id']}", {"expected_revision": p["revision"], "changes": {"sources": zrodla, "facts": fakty}}, "PATCH")
    print(f"projekt {p['id']} rev {p['revision']}: {len(fakty)} faktów, {len(zrodla)} źródeł, warsztat")


def szkice():
    p = call(f"/projects/{pid()}")
    r = call(f"/projects/{p['id']}/sketches/import", {"path": str(FILM / "szkice"), "expected_revision": p["revision"],
                                                     "who": "Claude"})
    print("szkice zaimportowane:", json.dumps(r, ensure_ascii=False)[:300])


def tc(t):
    return f"{int(t // 60)}:{t % 60:04.1f}"


def node(nid, title, description):
    return {"id": nid, "variants": [{"id": nid + "_v1", "title": title, "description": description}], "selected": nid + "_v1"}


def tytul(opis):
    head = re.sub(r"^\d+(,\d+)? s ", "", opis.split(" · ")[0]).split(";")[0].split(":")[0].strip()
    head = head[0].upper() + head[1:]
    return head if len(head) <= 70 else head[:67].rsplit(" ", 1)[0] + "…"


def _na_osi():
    """render.opis_na_osi: sekundy wydarzeń z rozpiski (czas akcji) przeliczone na oś ujęcia w Studio, tak jak reżyser stawia
    markery (3.12); bez silnika rysunku opis zostaje bez zmian."""
    try:
        os.environ.setdefault("JEZYK", "en")
        sys.path.insert(0, str(HERE))
        import render
        return render.opis_na_osi
    except Exception as e:  # noqa: BLE001
        print(f"opisy bez przeliczenia sekund na oś Studio: {e}", flush=True)
        return lambda klucz, opis: opis


def rozpiska():
    flat, out, na_osi = iter(ujecia()), [], _na_osi()
    for n, _, _, sceny in AKTY:
        for si, (stitle, place, beaty) in enumerate(sceny, 1):
            for bi, (btitle, shots) in enumerate(beaty, 1):
                for k in range(1, len(shots) + 1):
                    _, nr, klucz, kadr, ruch, sec, opis, snd = next(flat)
                    out.append(dict(akt=n, nr=nr, scena=si, stitle=stitle, place=place, beat=bi, btitle=btitle, k=k, klucz=klucz,
                                    kadr=kadr, ruch=ruch, sec=sec, opis=na_osi(klucz, opis), snd=snd, ref=f"d{n:02d}_{nr:02d}",
                                    oid=f"sc_d{n:02d}_{si}", bid=f"sc_d{n:02d}_{si}_b{bi}", sid=f"sc_d{n:02d}_{si}_b{bi}_s{k}"))
    return out


def plan():
    """Wzór: output/szamil-diuna/studio_film.py plan; ujęcia z legacy.teatr (podgląd na żywo)."""
    p = call(f"/projects/{pid()}")
    rows = rozpiska()
    old = p["legacy"].get("production_flow") or {}
    flow = {**old, "version": 1, "factual": True, "bible": ksiega.BIBLIA, "world": dict(ksiega.SWIAT), "book": ksiega.WARSZTAT,
            "acts": [], "sequences": [], "outlines": [], "scripts": {},
            "director": {"mode": "manual", "plans": {}, "customPatterns": []}}
    flow["master"] = node("master", "Before Santa, a Goat Knocked on Your Door", " ".join(a[2] for a in AKTY))
    flow["world"]["prologue"] = {"1": sum(r["akt"] == 0 for r in rows)}
    t = 0.0
    for n, atitle, aopis, sceny in AKTY:
        act, seq = f"act_{n:02d}", f"seq_d{n:02d}"
        owner = "act_01" if n == 0 else act
        mine = [r for r in rows if r["akt"] == n]
        if n != 0:
            opis = aopis if n != 1 else next(a[2] for a in AKTY if a[0] == 0) + " " + aopis
            flow["acts"].append(node(act, f"Akt {n} · {atitle}", opis))
        flow["sequences"].append({**node(seq, f"{'Prolog' if n == 0 else 'Akt ' + str(n)} · {atitle}",
                                         " → ".join(s_[0] for s_ in sceny) + "."), "actId": owner,
                                  "seconds": round(sum(r["sec"] for r in mine), 1)})
        flow["scripts"][owner] = "\n\n".join(x for x in [flow["scripts"].get(owner, "")] + [kwestia(r["snd"]) for r in mine] if x)
        for si, (stitle, place, beaty) in enumerate(sceny, 1):
            oid = f"sc_d{n:02d}_{si}"
            srows = [r for r in mine if r["scena"] == si]
            s0, nap = t, NAPIECIE[n]
            beats, shots = [], []
            for bi, (btitle, _) in enumerate(beaty, 1):
                brows = [r for r in srows if r["beat"] == bi]
                beats.append({"id": f"{oid}_b{bi}", "title": btitle, "goal": "; ".join(r["opis"] for r in brows)[:3900],
                              "tensionBefore": max(0, nap - 1), "tensionAfter": min(10, nap + (1 if bi == len(beaty) else 0)),
                              "viewerKnows": " ".join(kwestia(r["snd"]) for r in brows)[:1900], "characterKnows": "",
                              "soundCue": "; ".join(r["snd"] for r in brows if r["snd"] and not r["snd"].startswith("L:"))[:990],
                              "patternId": "exposition" if any(r["kadr"] == "TYT" for r in brows) else
                              ("rapid-intercut" if any(r["ruch"] == "szarp" for r in brows) else "slow-burn")})
                for r in brows:
                    shots.append({"id": r["sid"], "beatId": r["bid"], "typeId": TYPE[r["kadr"]], "title": tytul(r["opis"]),
                                  "description": f"[{tc(t)}–{tc(t + r['sec'])}] ({KADR[r['kadr']]} · {RUCH[r['ruch']]}) {r['opis']}",
                                  "duration": r["sec"], "transition": "dip" if r["kadr"] == "TYT" else "cut", "sound": r["snd"]})
                    r["t0"], r["title"] = t, tytul(r["opis"])
                    t += r["sec"]
            flow["outlines"].append({**node(oid, stitle, f"{place}. Beaty: " + ", ".join(b[0] for b in beaty) + "."),
                                     "sectionId": seq, "seconds": round(t - s0, 1)})
            flow["director"]["plans"][oid] = {"outlineId": oid, "sourceSignature": "", "patternId": beats[0]["patternId"],
                                              "mode": "manual", "notes": f"{'Prolog' if n == 0 else 'Akt ' + str(n)} · scena {si} · "
                                              f"{tc(s0)}–{tc(t)} filmu. Rozpiska: docs/filmy/joulupukki/ujecia/dane.py",
                                              "beats": beats, "shots": shots}
    signed = subprocess.run(["node", "--experimental-strip-types", str(HERE / "podpisy.mjs"),
                             str(REPO / "apps/studio/src/flowTypes.ts")], input=json.dumps(flow), capture_output=True, text=True,
                            check=True, env={**os.environ, "ZATWIERDZ": os.environ.get("ZATWIERDZ", "")}).stdout
    p = call(f"/projects/{p['id']}/flow", {"expected_revision": p["revision"], "flow": json.loads(signed)}, "PUT")
    fps = p["sequence"]["fps_num"] / p["sequence"]["fps_den"]
    by_key = {s_["legacy"]["klucz"]: s_ for s_ in p["scenes"] if s_.get("legacy", {}).get("klucz")}
    scenes, cursor = [], 0
    for r in rows:
        frames = max(1, round(r["sec"] * fps))
        s_ = by_key.get(r["klucz"]) or {"mode": "search", "asset_id": None, "voice_asset_id": None, "variants": [], "fact_ids": [],
                                        "role": "illustration", "locked": False, "animation": "static", "timing": "estimated"}
        jego = [l for l in (s_.get("director_notes") or "").split("\n") if l.strip() and not AUTO_UWAGA.match(l.strip())]
        auto_ = f"Kadr: {KADR[r['kadr']]} · {RUCH[r['ruch']]}. Beat: {r['btitle']}. Dźwięk: {r['snd']}"
        s_.update(title=f"{r['stitle']} · {r['nr']:02d} · {r['title']}", narration=kwestia(r["snd"]), description=r["opis"],
                  director_notes=("\n\n".join([auto_] + (["\n".join(jego)] if jego else [])))[:3000],
                  start=cursor, duration=frames,
                  prompt=f"Rysowane kodem: output/joulupukki, funkcja s_{r['klucz']} ({r['ref']}).",
                  motion_prompt=RUCH[r["ruch"]] if r["ruch"] != "stat" else "", search_query=r["title"],
                  legacy={**s_.get("legacy", {}), "flow_act_id": f"act_{max(1, r['akt']):02d}", "flow_section_id": f"seq_d{r['akt']:02d}",
                          "flow_outline_id": r["oid"], "flow_director_shot_id": r["sid"], "flow_director_beat_id": r["bid"],
                          "flow_director_kind": TYPE[r["kadr"]], "klucz": r["klucz"],
                          # podgląd na żywo: Studio rysuje ujęcie z kodu (output/joulupukki/na_zywo.py), bez klipów mp4;
                          # ujęcie jeszcze nienarysowane pokazuje kartę „do narysowania”
                          "teatr": {"film": "joulupukki", "jezyk": "en", "odn": r["ref"]}})
        scenes.append(s_)
        cursor += frames
    p = call(f"/projects/{p['id']}", {"expected_revision": p["revision"], "changes": {"scenes": scenes}}, "PATCH")
    rep = call(f"/projects/{p['id']}/continuity/check", {})
    tot = rep["totals"]
    for i in rep["issues"]:
        print(f"  [{i['severity']}] {i.get('ref') or ('akt ' + str(i.get('unit')))} {i['rule']}: {i['message']}")
    p = call(f"/projects/{pid()}")
    call(f"/projects/{p['id']}/flow/log", {"expected_revision": p["revision"], "entry": {
        "who": "Claude (studio_film.py)", "kind": "tworzenie",
        "summary": f"Plan filmu wgrany z rozpiski: {len(AKTY)} jednostek (prolog + {len(AKTY) - 1} akty), {len(rows)} ujęć, {tc(t)}",
        "details": f"Kontrola ciągłości (waga 3 / 2 / 1): {tot.get('3', 0)} / {tot.get('2', 0)} / {tot.get('1', 0)}. Źródło: szkic B "
                   "„Puk, puk” (reżyser 2.12.2026: „Ja bym wziął B a te piwo zamienił na grzane wino”).",
        "files": ["docs/filmy/joulupukki/ujecia/dane.py", "docs/filmy/joulupukki/ujecia/ksiega.py"]}})
    print(f"projekt {p['id']} | {len(rows)} ujęć, {tc(t)} | kontrola {tot.get('3', 0)}/{tot.get('2', 0)}/{tot.get('1', 0)}")


def upload(pid_, path, name):
    b = uuid.uuid4().hex
    head = (f"--{b}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"{name}\"\r\n"
            f"Content-Type: {mimetypes.guess_type(name)[0] or 'image/png'}\r\n\r\n").encode()
    req = urllib.request.Request(API + f"/projects/{pid_}/media", method="POST", data=head + path.read_bytes() + f"\r\n--{b}--\r\n".encode(),
                                 headers={"Content-Type": f"multipart/form-data; boundary={b}", "X-Docos-Request": "1"})
    with urllib.request.urlopen(req) as r:
        return json.load(r)["asset"]["id"]


def klatki(args):
    """Na oś montażu po jednej klatce ze środka ujęcia (szkic 640 × 360) — wzór: output/szamil-diuna/studio_film.klatki.
    Obraz ujęć rysuje podgląd na żywo; klatki są zapasem, gdy podgląd jest wyłączony (Montaż ma co odtwarzać)."""
    pid_ = pid()
    only = sorted({int(x) for a in args if a.startswith("tylko=") for x in a[6:].split(",")})
    rows = rozpiska()
    tmp = Path(tempfile.mkdtemp(prefix="joulupukki-klatki-"))
    lista = [n for n in range(1, len(rows) + 1) if not only or n in only]
    kod = ("import sys; sys.argv=['x']; sys.path.insert(0, %r); import render as R\n"
           "for n in %r:\n    a, b = R.SCENES[n - 1][:2]\n    R.frame(a + (b - a) * 0.6).save(%r %% R.ODN[n - 1])\n") % (
        str(HERE), lista, str(tmp / "%s.png"))
    subprocess.run([sys.executable, "-c", kod], env={**os.environ, "SZKIC": "1"}, check=True)
    p = call(f"/projects/{pid_}")
    done = {}
    for n, r in enumerate(rows, 1):
        img = tmp / f"{r['ref']}.png"
        if n not in lista or not img.exists():
            continue
        done[r["klucz"]] = upload(pid_, img, f"{r['ref']} {r['klucz']} klatka.png")
        img.unlink()
    p = call(f"/projects/{pid_}")
    scenes = [{**s_, **({"asset_id": done[k], "mode": "upload", "animation": "static"} if (k := s_["legacy"].get("klucz")) in done else {})}
              for s_ in p["scenes"]]
    p = call(f"/projects/{pid_}", {"expected_revision": p["revision"], "changes": {"scenes": scenes}}, "PATCH")
    if os.environ.get("NOWA_OS") == "1":  # długości ujęć się zmieniły: stare klipy v1 schodzą, klatki kładą się od nowa w miejscach ujęć
        usun = [c for c in p["sequence"]["clips"] if c["track_id"] == "v1"]
        for i in range(0, len(usun), 200):
            p = call(f"/projects/{pid_}/edits", {"expected_revision": p["revision"],
                                                  "operations": [{"type": "remove_clip", "clip_id": c["id"]} for c in usun[i:i + 200]]})
    on_axis = {c.get("scene_id"): c for c in p["sequence"]["clips"] if c["track_id"] == "v1"}
    mine = [s_ for s_ in p["scenes"] if s_["legacy"].get("klucz") in done]
    ops = [{"type": "update_clip", "clip_id": on_axis[s_["id"]]["id"], "changes": {"asset_id": s_["asset_id"]}} for s_ in mine
           if s_["id"] in on_axis]
    for i in range(0, len(ops), 200):
        p = call(f"/projects/{pid_}/edits", {"expected_revision": p["revision"], "operations": ops[i:i + 200]})
    for s_ in sorted(mine, key=lambda x: x["start"]):
        if s_["id"] not in on_axis:
            p = call(f"/projects/{pid_}/scenes/{s_['id']}/to-timeline", {"expected_revision": p["revision"]})
    print(f"klatki: {len(done)} ujęć | klipów na osi {len(p['sequence']['clips'])} | rewizja {p['revision']}")


def z_pc(kopia):
    """Praca z PC (3.12.2026: lektor, dźwięk, markery i uwagi reżysera w projekcie prj_eb6b4307ef6443cd) w projekcie na
    Macu z podglądem na żywo. Najpierw `plan` i `NOWA_OS=1 klatki` (nowe długości ujęć z nagrań lektora), potem to:
    - ścieżki Lektor (a1), Muzyka (a2) i Efekty (a3) od nowa: kwestie z lektor_en/ w swoich oknach (+2 dB jak zloz.py),
      muzyka i efekty z dzwiek_en/ na cały film;
    - uwagi reżysera (jego linie w director_notes) i markery (frame_annotations) z kopii projektu PC; ujęcia łączy klucz
      (id ujęcia na PC: „scene_” + sha1 z „joulupukki/dNN_NN”), markery zachowują id, więc ponowne uruchomienie ich nie dubluje.
    Klatka markera liczy się od początku ujęcia; jeśli ujęcie jest teraz krótsze, marker staje na ostatniej klatce."""
    import hashlib
    import math
    import wave
    from dane import HAK, LEKTOR, okno_kwestii
    fps, glosnosc = 30, round(10 ** (2 / 20), 3)
    q = json.loads(Path(kopia).read_text(encoding="utf-8"))
    pid_ = pid()
    rows = rozpiska()
    p = call(f"/projects/{pid_}")
    po_kluczu = {s_["legacy"].get("klucz"): s_ for s_ in p["scenes"]}
    stare = [c for c in p["sequence"]["clips"] if c["track_id"] in ("a1", "a2", "a3")]
    for i in range(0, len(stare), 200):
        p = call(f"/projects/{pid_}/edits", {"expected_revision": p["revision"],
                                              "operations": [{"type": "remove_clip", "clip_id": c["id"]} for c in stare[i:i + 200]]})
    dl = lambda w: wave.open(str(w)).getnframes() / wave.open(str(w)).getframerate()  # noqa: E731
    clips, glos = [], {}
    for r in rows:
        txt, wav = kwestia(r["snd"]), LEKTOR / f"{r['klucz']}.wav"
        vs, vl = okno_kwestii(r["snd"], r["klucz"] in HAK)
        if not txt or not vl or not wav.exists():
            continue
        s_ = po_kluczu[r["klucz"]]
        glos[s_["id"]] = upload(pid_, wav, f"lektor {r['klucz']}.wav")
        clips.append({"track_id": "a1", "asset_id": glos[s_["id"]], "scene_id": s_["id"], "title": f"Lektor · {txt[:80]}",
                      "start": s_["start"] + round(vs * fps), "duration": max(1, math.ceil(dl(wav) * fps)), "volume": glosnosc})
    koniec = max(s_["start"] + s_["duration"] for s_ in p["scenes"])
    for track, name, vol in (("a2", "muzyka", 0.8), ("a3", "efekty", 1.0)):
        wav = HERE / "dzwiek_en" / f"{name}.wav"
        clips.append({"track_id": track, "asset_id": upload(pid_, wav, f"{name} — cały film.wav"), "title": f"{name.capitalize()} · cały film",
                      "start": 0, "duration": min(koniec, math.floor(dl(wav) * fps)), "volume": vol})
    p = call(f"/projects/{pid_}")
    for i in range(0, len(clips), 200):
        p = call(f"/projects/{pid_}/edits", {"expected_revision": p["revision"],
                                              "operations": [{"type": "add_clip", "clip": c} for c in clips[i:i + 200]]})
    # uwagi i markery reżysera z PC
    z_pc_id = {"scene_" + hashlib.sha1(f"joulupukki/{r['ref']}".encode()).hexdigest()[:16]: r["klucz"] for r in rows}
    uwagi = {}
    for s_ in q["scenes"]:
        jego = [l for l in (s_.get("director_notes") or "").split("\n") if l.strip() and not AUTO_UWAGA.match(l.strip())]
        if jego and s_["id"] in z_pc_id:
            uwagi[z_pc_id[s_["id"]]] = jego
    p = call(f"/projects/{pid_}")
    scenes = []
    for s_ in p["scenes"]:
        k = s_["legacy"].get("klucz")
        dn = s_.get("director_notes") or ""
        nowe = [l for l in uwagi.get(k, []) if l.strip() not in dn]
        s_ = {**s_, "voice_asset_id": glos.get(s_["id"], s_.get("voice_asset_id")),
              "director_notes": (dn + ("\n\nReżyser (PC, 3.12): " + "\n".join(nowe) if nowe else ""))[:3000]}
        scenes.append(s_)
    p = call(f"/projects/{pid_}", {"expected_revision": p["revision"], "changes": {"scenes": scenes}}, "PATCH")
    po_id = {s_["legacy"].get("klucz"): s_ for s_ in p["scenes"]}
    markery = 0
    for a_ in q.get("frame_annotations", []):
        s_ = po_id.get(z_pc_id.get(a_["scene_id"]))
        if s_ is None:
            print("marker bez ujęcia:", a_["id"], a_["scene_id"])
            continue
        p = call(f"/projects/{pid_}")
        call(f"/projects/{pid_}/frame-annotations", {"expected_revision": p["revision"], "id": a_["id"], "scene_id": s_["id"],
                                                     "frame": min(a_["frame"], s_["duration"] - 1), "fps_num": a_.get("fps_num", fps),
                                                     "fps_den": a_.get("fps_den", 1), "text": a_.get("text", ""),
                                                     "strokes": a_.get("strokes", [])})
        markery += 1
    p = call(f"/projects/{pid_}")
    print(f"z PC: {len(glos)} kwestii lektora, muzyka i efekty ({koniec / fps:.1f} s), uwagi w {len(uwagi)} ujęciach, "
          f"{markery} markerów | rewizja {p['revision']}")


def log(co, dlaczego, wynik):
    p = call(f"/projects/{pid()}")
    r = call(f"/projects/{p['id']}/flow/log", {"expected_revision": p["revision"], "entry": {
        "who": "Claude", "kind": "szkic", "summary": co, "details": f"Dlaczego: {dlaczego}\n\nWynik kontroli: {wynik}",
        "files": ["docs/filmy/joulupukki/KARTA.md", "docs/filmy/joulupukki/szkice/SZKICE.md",
                  "docs/filmy/joulupukki/szkice/buduj_szkice.py"]}})
    print("dziennik:", json.dumps(r, ensure_ascii=False)[:200])


if __name__ == "__main__":
    if sys.argv[1] == "log":
        log(*sys.argv[2:5])
    elif sys.argv[1] == "klatki":
        klatki(sys.argv[2:])
    elif sys.argv[1] == "pc":
        z_pc(sys.argv[2])
    else:
        {"nowy": nowy, "rozwoj": rozwoj, "szkice": szkice, "plan": plan}[sys.argv[1]]()
