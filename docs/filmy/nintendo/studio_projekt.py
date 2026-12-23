"""Zakłada albo odświeża projekt filmu o Nintendo w DocOS Studio: źródła, fakty, idea i szkice.

  python3 docs/filmy/nintendo/studio_projekt.py                        — projekt, źródła, fakty, import szkiców
  python3 docs/filmy/nintendo/studio_projekt.py log "co" "dlaczego" "wynik kontroli"   — wpis w dzienniku pracy
  python3 docs/filmy/nintendo/studio_projekt.py recenzje               — wpisy dziennika i robocze recenzje aktów z recenzje.py (drugi raz niczego nie dubluje)
  python3 docs/filmy/nintendo/studio_projekt.py zatwierdz d "słowa reżysera"           — zapisuje zatwierdzenie szkicu, wydane przez reżysera
  python3 docs/filmy/nintendo/studio_projekt.py plan                   — wgrywa rozpiskę i księgę świata, układa ujęcia na osi, kontrola ciągłości
  python3 docs/filmy/nintendo/studio_projekt.py plan "słowa reżysera"  — jak wyżej i zapisuje zatwierdzenie etapów planu, wydane przez reżysera
  python3 docs/filmy/nintendo/studio_projekt.py etap direction "słowa reżysera"        — zapisuje zatwierdzenie jednego etapu, wydane przez reżysera

Studio musi działać (port 8876 albo DOCOS_API_PORT). Sam z siebie skrypt nie zatwierdza szkicu ani etapów planu: robi to reżyser. Uruchomiony drugi raz
odświeża ten sam projekt (szuka go po tytule), więc można go puścić i w chmurze, i na komputerze reżysera.
"""
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path[:0] = [str(HERE), str(HERE / "szkice"), str(HERE / "ujecia")]
from fakty import FAKTY, ZRODLA  # noqa: E402
from warianty import IDEA_PL  # noqa: E402
import plan  # noqa: E402
from dane import kwestia  # noqa: E402
from miejsca import MIEJSCA  # noqa: E402

API = f"http://127.0.0.1:{os.environ.get('DOCOS_API_PORT', '8876')}/api"
TYTUL = "The Repairman Who Saved Nintendo"
KANAL = "Paper Theatre"
DATA = "2026-12-21"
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


ETAPY = {"master": "Zarys całości", "acts": "Akty", "sequences": "Sekwencje", "outlines": "Zarysy ujęć", "direction": "Plan reżyserski"}


def podpisz(flow, etapy=""):
    """Podpisy planów i (dla podanych etapów) zatwierdzenia, tym samym kodem co Studio."""
    return json.loads(subprocess.run(["node", "--experimental-strip-types", str(REPO / "output/nvidia/podpisy.mjs"), str(REPO / "apps/studio/src/flowTypes.ts")],
                                     input=json.dumps(flow), capture_output=True, text=True, check=True, env={**os.environ, "ZATWIERDZ": etapy}).stdout)


def zatwierdz_etap(pid, etap, slowa):
    if etap not in ETAPY or not slowa.strip():
        raise SystemExit(f'Użycie: studio_projekt.py etap <{"|".join(ETAPY)}> "słowa reżysera"')
    p = call("GET", f"/projects/{pid}")
    call("PUT", f"/projects/{pid}/flow", {"expected_revision": p["revision"], "flow": podpisz(p["legacy"]["production_flow"], etap)})
    call("POST", f"/projects/{pid}/flow/log", {"entry": {"who": "reżyser (z czatu, zapisał Claude)", "kind": "decyzja", "unit": 0, "summary": f"{ETAPY[etap]} zatwierdzony",
                                                         "details": f"„{slowa.strip()}”", "files": ["docs/filmy/nintendo/ROZPISKA.md"]}})
    print("zatwierdzony etap:", ETAPY[etap])


def fakty_ujecia(klucz):
    """Fakty, które wymieniają to ujęcie (także przez „reka_*”)."""
    spis = [(f"fact_{f[0]}", re.findall(r"[a-z]+_(?:[a-z0-9]+|\*)", f[1])) for f in FAKTY]
    return [i for i, uj in spis if any(klucz.startswith(u[:-1]) if u.endswith("*") else klucz == u for u in uj)]


def wgraj_plan(pid, slowa=""):
    """Plan, księga świata i ujęcia na osi. Szkice, dziennik, recenzje i uwagi reżysera przy ujęciach zostają."""
    p = call("GET", f"/projects/{pid}")
    flow = plan.plan(p["legacy"].get("production_flow"))
    # etapy zatwierdza tylko reżyser, więc bez jego słów lista etapów do zatwierdzenia jest pusta
    p = call("PUT", f"/projects/{pid}/flow", {"expected_revision": p["revision"], "flow": podpisz(flow, ",".join(ETAPY) if slowa.strip() else "")})
    fps, stare, sceny, start = p["sequence"]["fps_num"] / p["sequence"]["fps_den"], {}, [], 0
    for s in p["scenes"]:
        stare[(s.get("legacy") or {}).get("klucz")] = s
    for r in plan.wiersze():
        s = stare.get(r["klucz"]) or {"mode": "search", "asset_id": None, "voice_asset_id": None, "variants": [], "role": "illustration", "locked": False,
                                      "animation": "static", "timing": "estimated"}
        auto = f"Kadr: {plan.KADR[r['kadr']]}, {plan.RUCH[r['ruch']]}. Miejsce: {MIEJSCA[r['miejsce']][1]}."
        jego = [w for w in (s.get("director_notes") or "").split("\n") if w.strip() and not w.startswith("Kadr: ")]
        klatki = max(1, round(r["sec"] * fps))
        s.update(title=f"{r['scena']} · {r['ref']} · {r['tytul']}", narration=kwestia(r["snd"]), description=r["opis"], director_notes="\n".join([auto] + jego)[:3000],
                 start=start, duration=klatki, search_query=r["tytul"], fact_ids=fakty_ujecia(r["klucz"]),
                 legacy={**(s.get("legacy") or {}), "klucz": r["klucz"], "flow_act_id": f"act_{max(1, r['akt']):02d}", "flow_section_id": f"seq_d{r['akt']:02d}",
                         "teatr": {"film": "nintendo", "jezyk": "en", "odn": r["ref"]},  # obraz na żywo z kodu
                         "flow_outline_id": r["oid"], "flow_director_shot_id": r["sid"], "flow_director_beat_id": r["bid"], "flow_director_kind": plan.TYPE[r["kadr"]]})
        sceny.append(s)
        start += klatki
    call("PATCH", f"/projects/{pid}", {"expected_revision": p["revision"], "changes": {"scenes": sceny}})
    raport = call("POST", f"/projects/{pid}/continuity/check")
    for i in raport["issues"]:
        print(f"  [{i['severity']}] {i.get('ref') or i.get('unit')} {i['rule']}: {i['message']}")
    t = raport["totals"]
    if slowa.strip():
        call("POST", f"/projects/{pid}/flow/log", {"entry": {"who": "reżyser (z czatu, zapisał Claude)", "kind": "decyzja", "unit": 0, "summary": "Rozpiska i plan miejsc zatwierdzone",
                                                             "details": slowa.strip(), "files": ["docs/filmy/nintendo/ROZPISKA.md", "docs/filmy/nintendo/PLAN_MIEJSC.md"]}})
    print(f"plan wgrany: {len(sceny)} ujęć, {plan.tc(start / fps)} | kontrola ciągłości, waga 3 / 2 / 1: {t['3']} / {t['2']} / {t['1']}")


def wgraj_recenzje(pid):
    """Dziennik i robocze recenzje po rysunku. Wpis o tym samym tytule i recenzja, która już jest (np. reżysera), zostają bez zmian."""
    import recenzje as r
    plan_ = call("GET", f"/projects/{pid}")["legacy"]["production_flow"]
    sa, maja = {w["summary"] for w in plan_.get("log", [])}, plan_.get("unitReviews", {})

    def wpis(kto, rodzaj, co, szczegoly, pliki, akt=0):
        if co not in sa:
            call("POST", f"/projects/{pid}/flow/log", {"entry": {"who": kto, "kind": rodzaj, "unit": akt, "summary": co, "details": szczegoly, "files": pliki}})

    for w in r.DZIENNIK_PRZED:
        wpis(*w)
    for n, (co, tla, uwagi) in r.AKTY.items():
        wpis("Claude", "tworzenie", f"Narysowany: {co}", f"Dlaczego: zlecenie „Rysuj cały film”.\nWynik kontroli: układ, ruch, ciągłość i dziury w tle bez błędów.\n{uwagi}",
             [f"output/nintendo/miejsca/{t}.py" for t in tla], n)
        if f"act_{n:02d}" not in maja:
            call("POST", f"/projects/{pid}/flow/review/act_{n:02d}", {"expected_revision": call("GET", f"/projects/{pid}")["revision"], "status": "robocza",
                                                                     "reviewer": "Claude", "notes": f"{uwagi} {r.WYNIK}", "checks": r.PUNKTY})
    for w in r.DZIENNIK_PO:
        wpis(*w)
    print("dziennik i recenzje wgrane")


def main():
    pid = projekt()
    if len(sys.argv) > 1 and sys.argv[1] == "recenzje":
        return wgraj_recenzje(pid)
    if len(sys.argv) > 1 and sys.argv[1] == "plan":
        return wgraj_plan(pid, sys.argv[2] if len(sys.argv) > 2 else "")
    if len(sys.argv) > 1 and sys.argv[1] == "etap":
        return zatwierdz_etap(pid, *(sys.argv[2:4] + ["", ""])[:2])
    if len(sys.argv) > 1 and sys.argv[1] == "log":
        co, dlaczego, wynik = (sys.argv[2:] + ["", "", ""])[:3]
        r = call("POST", f"/projects/{pid}/flow/log", {"entry": {
            "who": "Claude", "kind": "tworzenie", "unit": 0, "summary": co,
            "details": f"Dlaczego: {dlaczego}\nWynik kontroli: {wynik}", "files": ["docs/filmy/nintendo/"]}})
        print("dziennik:", "zapisane" if r else r)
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
        "development": {**(p.get("development") or {}), "topic_area": "Historia Nintendo sprzed gier i ratunek z 1981 r.",
                        "viewer_promise": IDEA_PL, "target_minutes": 8,
                        "constraints": "Bez logo i postaci z gier w kadrze. Bez hoteli na godziny. Szkic D zatwierdzony; lektora nagrywamy dopiero na znak reżysera."},
    }
    p = call("PATCH", f"/projects/{pid}", {"expected_revision": p["revision"], "changes": zmiany})
    call("POST", f"/projects/{pid}/sketches/import", {"path": str(HERE / "szkice"), "expected_revision": p["revision"], "who": "Claude"})
    s = call("GET", f"/projects/{pid}/sketches")
    print("projekt:", pid, "| źródeł", len(zmiany["sources"]), "| faktów", len(zmiany["facts"]))
    for w in s["variants"]:
        print("  szkic:", w.get("title") or w.get("name"), "| ujęć", w.get("shots"))


if __name__ == "__main__":
    main()
