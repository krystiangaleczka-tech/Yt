"""Zakłada albo odświeża projekt filmu o początkach „Gwiezdnych wojen” w DocOS Studio: źródła, fakty, idea i szkice.

  python3 docs/filmy/gwiezdne-wojny/studio_projekt.py                        — projekt, źródła, fakty, import szkiców
  python3 docs/filmy/gwiezdne-wojny/studio_projekt.py log "co" "dlaczego" "wynik kontroli"   — wpis w dzienniku pracy
  python3 docs/filmy/gwiezdne-wojny/studio_projekt.py decyzja "skrót" "słowa reżysera"   — decyzja reżysera w dzienniku, bez zatwierdzania
  python3 docs/filmy/gwiezdne-wojny/studio_projekt.py zatwierdz d "słowa reżysera"           — zapisuje zatwierdzenie szkicu, wydane przez reżysera

Studio musi działać (port 8876 albo DOCOS_API_PORT). Sam z siebie skrypt nie zatwierdza szkicu: wybiera reżyser. Uruchomiony drugi raz
odświeża ten sam projekt (szuka go po tytule), więc można go puścić i w chmurze, i na komputerze reżysera.
"""
import json
import os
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


def main():
    pid = projekt()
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
                        "constraints": "Bez postaci, statków, logo i kroju tytułowego z filmu w kadrze. Obraz opiera się na okładkach scenariuszy, pieczątkach REJECTED, kalendarzach i maszynopisach. Szkic D ma 8:11, gotowe audio 8:20–8:30 (oddechy z rekwizytem: plan/oddechy.py). Tytuł: „Star Wars Was Never Planned. The Numbers Prove It.”; do testu A/B „Everyone Said No to Star Wars. Then It Said No to Lucas.”. Bez wątku seriali. Szkic D zatwierdzony przez reżysera 22.12.2026. Finalna miniatura i tytuł A/B: do klepnięcia 23.12.2026, po odnowieniu kredytów vidIQ."},
    }
    p = call("PATCH", f"/projects/{pid}", {"expected_revision": p["revision"], "changes": zmiany})
    call("POST", f"/projects/{pid}/sketches/import", {"path": str(HERE / "szkice"), "expected_revision": p["revision"], "who": "Claude"})
    s = call("GET", f"/projects/{pid}/sketches")
    print("projekt:", pid, "| źródeł", len(zmiany["sources"]), "| faktów", len(zmiany["facts"]))
    for w in s["variants"]:
        print("  szkic:", w.get("title") or w.get("name"), "| ujęć", w.get("shots"))


if __name__ == "__main__":
    main()
