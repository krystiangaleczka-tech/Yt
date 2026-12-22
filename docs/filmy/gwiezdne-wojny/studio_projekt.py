"""Zakłada albo odświeża projekt filmu o początkach „Gwiezdnych wojen” w DocOS Studio: źródła, fakty, idea i szkice.

  python3 docs/filmy/gwiezdne-wojny/studio_projekt.py                        — projekt, źródła, fakty, import szkiców
  python3 docs/filmy/gwiezdne-wojny/studio_projekt.py log "co" "dlaczego" "wynik kontroli"   — wpis w dzienniku pracy
  python3 docs/filmy/gwiezdne-wojny/studio_projekt.py decyzja "skrót" "słowa reżysera"   — decyzja reżysera w dzienniku, bez zatwierdzania
  python3 docs/filmy/gwiezdne-wojny/studio_projekt.py zatwierdz d "słowa reżysera"           — zapisuje zatwierdzenie szkicu, wydane przez reżysera
  python3 docs/filmy/gwiezdne-wojny/studio_projekt.py plan   — wgrywa Story Bible, księgę świata, rozpiskę i ujęcia; na końcu kontrola ciągłości
  python3 docs/filmy/gwiezdne-wojny/studio_projekt.py recenzja <akt> "uwagi"   — recenzja robocza jednostki (zatwierdza reżyser)

Studio musi działać (port 8876 albo DOCOS_API_PORT). Sam z siebie skrypt nie zatwierdza szkicu: wybiera reżyser. Uruchomiony drugi raz
odświeża ten sam projekt (szuka go po tytule), więc można go puścić i w chmurze, i na komputerze reżysera.
"""
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE / "szkice")]
from fakty import FAKTY, ZRODLA  # noqa: E402
from warianty import WARIANTY  # noqa: E402

API = f"http://127.0.0.1:{os.environ.get('DOCOS_API_PORT', '8876')}/api"
TYTUL = "Star Wars: Where the Idea Came From"  # roboczy, wspólny dla szkiców A–D; tytuł filmu wybiera reżyser
KANAL = "Paper Theatre"
DATA = "2026-12-22"
OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))


def call(metoda, sciezka, body=None):
    req = urllib.request.Request(API + sciezka, method=metoda, data=None if body is None else json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json", "X-Docos-Request": "1"})
    try:
        return json.loads(OPENER.open(req, timeout=60).read())
    except urllib.error.HTTPError as e:
        raise SystemExit(f"{metoda} {sciezka}: {e.code} {e.read().decode()[:600]}")


def projekt():
    for p in call("GET", "/projects"):
        if p["title"] == TYTUL and not p.get("archived"):
            return p["id"]
    kanal = next((k for k in call("GET", "/channels") if k["name"] == KANAL), None) or call("POST", "/channels", {"name": KANAL})
    return call("POST", "/projects", {"title": TYTUL, "language": "en", "channel_id": kanal["id"],
                                      "production_mode": "animation_2d"})["id"]


def plan(pid):
    """Cały plan filmu z rozpiski i księgi. Etapów nie zatwierdza: robi to reżyser w Studio."""
    sys.path.insert(0, str(HERE / "ujecia"))
    import kontrola_ksiegi as K
    if K.main():
        raise SystemExit("księga ma błędy, nic nie wgrywam")
    repo, rows = HERE.parents[2], K.rozpiska()
    p = call("GET", f"/projects/{pid}")
    flow = K.plan(p["legacy"].get("production_flow") or {})
    podpisany = subprocess.run(["node", "--experimental-strip-types", str(repo / "output/nvidia/podpisy.mjs"), str(repo / "apps/studio/src/flowTypes.ts")],
                               input=json.dumps(flow), capture_output=True, text=True, check=True, env={**os.environ, "ZATWIERDZ": ""}).stdout
    p = call("PUT", f"/projects/{pid}/flow", {"expected_revision": p["revision"], "flow": json.loads(podpisany)})
    fps = p["sequence"]["fps_num"] / p["sequence"]["fps_den"]
    stare = {s["legacy"]["klucz"]: s for s in p["scenes"] if s.get("legacy", {}).get("klucz")}
    na_zywo, sceny, klatka = narysowane(), [], 0
    for r in rows:
        dl = max(1, round(r["sec"] * fps))
        s = stare.get(r["klucz"]) or {"mode": "search", "asset_id": None, "voice_asset_id": None, "variants": [], "fact_ids": [], "role": "illustration",
                                      "locked": False, "animation": "static", "timing": "estimated"}
        jego = [x for x in (s.get("director_notes") or "").split("\n\n") if x.strip() and not x.startswith("Kadr:")]   # uwagi reżysera zostają
        leg = {**s.get("legacy", {}), "klucz": r["klucz"], "flow_act_id": f"act_{max(1, r['akt']):02d}", "flow_section_id": f"seq_d{r['akt']:02d}",
               "flow_outline_id": r["oid"], "flow_director_shot_id": r["sid"], "flow_director_beat_id": r["bid"], "flow_director_kind": K.TYPE[r["kadr"]]}
        leg.pop("teatr", None)
        if r["klucz"] in na_zywo:   # podgląd na żywo tylko dla ujęć, które są już narysowane
            leg["teatr"] = {"film": "gwiezdne-wojny", "jezyk": "en", "odn": r["ref"]}
        s.update(title=f"{r['stitle']} · {r['nr']:02d} · {r['title']}", narration=K.kwestia(r["snd"]), description=r["opis"], start=klatka, duration=dl,
                 director_notes="\n\n".join([f"Kadr: {K.KADR[r['kadr']]} · {K.RUCH[r['ruch']]}. {r['snd'].split(' · ', 1)[-1]}"] + jego)[:3000],
                 prompt=f"Rysowane kodem: output/gwiezdne-wojny, funkcja s_{r['klucz']} ({r['ref']}).",
                 motion_prompt=K.RUCH[r["ruch"]] if r["ruch"] != "stat" else "", search_query=r["title"], legacy=leg)
        sceny.append(s)
        klatka += dl
    call("PATCH", f"/projects/{pid}", {"expected_revision": p["revision"], "changes": {"scenes": sceny}})
    rap = call("POST", f"/projects/{pid}/continuity/check", {})
    for i in rap["issues"]:
        print(f"  [{i['severity']}] {i.get('ref') or i.get('unit')} {i['rule']}: {i['message']}")
    t = rap["totals"]
    print(f"Studio: {len(rows)} ujęć, na żywo {len(na_zywo)} | kontrola ciągłości (waga 3 / 2 / 1): {t['3']} / {t['2']} / {t['1']}")


def narysowane():
    """Klucze ujęć, które mają już funkcję s_<klucz> w output/gwiezdne-wojny/miejsca."""
    import re
    kat = HERE.parents[2] / "output/gwiezdne-wojny/miejsca"
    return {k for f in kat.glob("*.py") for k in re.findall(r"^def s_(\w+)\(", f.read_text(encoding="utf-8"), re.M)}


def main():
    pid = projekt()
    if len(sys.argv) > 1 and sys.argv[1] == "plan":
        plan(pid)
        return
    if len(sys.argv) > 1 and sys.argv[1] == "recenzja":
        akt, uwagi = sys.argv[2], sys.argv[3]
        p = call("GET", f"/projects/{pid}")
        call("POST", f"/projects/{pid}/flow/review/act_{int(akt):02d}", {"expected_revision": p["revision"], "status": "robocza", "reviewer": "Claude",
                                                                         "notes": uwagi})
        print("recenzja robocza: zapisana")
        return
    if len(sys.argv) > 1 and sys.argv[1] == "log":
        co, dlaczego, wynik = (sys.argv[2:] + ["", "", ""])[:3]
        r = call("POST", f"/projects/{pid}/flow/log", {"entry": {
            "who": "Claude", "kind": "tworzenie", "unit": 0, "summary": co,
            "details": f"Dlaczego: {dlaczego}\nWynik kontroli: {wynik}", "files": ["docs/filmy/gwiezdne-wojny/"]}})
        print("dziennik:", "zapisane" if r else r)
        return
    if len(sys.argv) > 1 and sys.argv[1] == "decyzja":  # wskazówka reżysera, która nie jest jeszcze zatwierdzeniem szkicu
        if len(sys.argv) != 4:
            raise SystemExit('Użycie: studio_projekt.py decyzja "skrót" "słowa reżysera"')
        call("POST", f"/projects/{pid}/flow/log", {"entry": {
            "who": "reżyser (z czatu, zapisał Claude)", "kind": "decyzja", "unit": 0, "summary": sys.argv[2], "details": sys.argv[3],
            "files": ["docs/filmy/gwiezdne-wojny/KONSPEKT.md"]}})
        print("decyzja: zapisana")
        return
    p = call("GET", f"/projects/{pid}")
    if len(sys.argv) > 1 and sys.argv[1] == "zatwierdz":
        if len(sys.argv) != 4 or not sys.argv[3].strip():
            raise SystemExit('Użycie: studio_projekt.py zatwierdz <a|b|c|d> "słowa reżysera"')
        call("POST", f"/projects/{pid}/sketches/approve", {"variant_id": f"szkic_{sys.argv[2]}", "expected_revision": p["revision"],
                                                           "who": "reżyser (z czatu, zapisał Claude)", "note": sys.argv[3]})
        s = call("GET", f"/projects/{pid}/sketches")
        print("zatwierdzony:", s["sketches"]["approved"]["title"], "| stan:", s["state"])
        return
    zmiany = {
        "sources": [{"id": i, "provider": "web", "title": t, "author": f"{a} ({r})", "url": u, "accessed_at": DATA}
                    for i, (t, a, r, u) in ZRODLA.items()],
        "facts": [{"id": f"fact_{i}", "claim": tw, "source": "; ".join(ZRODLA[z][0] for z in zr), "source_id": zr[0], "url": ZRODLA[zr[0]][3],
                   "status": st, "note": f"{uw} Ujęcia: {uj}".strip(), "checked_at": DATA} for i, uj, tw, zr, st, uw in FAKTY],
        "development": {**(p.get("development") or {}), "topic_area": "Jak powstała idea „Gwiezdnych wojen”, dlaczego 4-5-6 przed 1-2-3 i skąd wzięły się 7-8-9 i sprzedaż Disneyowi",
                        "viewer_promise": WARIANTY["d"]["idea_pl"], "target_minutes": 8,
                        "constraints": "Bez postaci, statków, logo i kroju tytułowego z filmu w kadrze. Obraz opiera się na okładkach scenariuszy, pieczątkach REJECTED, kalendarzach i maszynopisach. Szkic D ma 8:11, gotowe audio 8:20–8:30 (oddechy z rekwizytem: plan/oddechy.py). Lektor z tempem 1.00; za krótki film ratuje tempo głosu, nie dłuższe pauzy (średnia przerwa do 0,75 s). Powtarzalne lokacje to warianty w jednym pliku. Tytuł: „Star Wars Was Never Planned. The Numbers Prove It.”; do testu A/B „Everyone Said No to Star Wars. Then It Said No to Lucas.”. Bez wątku seriali. Szkic D zatwierdzony przez reżysera 22.12.2026. Finalna miniatura i tytuł A/B: do klepnięcia 23.12.2026, po odnowieniu kredytów vidIQ."},
    }
    p = call("PATCH", f"/projects/{pid}", {"expected_revision": p["revision"], "changes": zmiany})
    call("POST", f"/projects/{pid}/sketches/import", {"path": str(HERE / "szkice"), "expected_revision": p["revision"], "who": "Claude"})
    s = call("GET", f"/projects/{pid}/sketches")
    print("projekt:", pid, "| źródeł", len(zmiany["sources"]), "| faktów", len(zmiany["facts"]))
    for w in s["variants"]:
        print("  szkic:", w.get("title") or w.get("name"), "| ujęć", w.get("shots"))


if __name__ == "__main__":
    main()
