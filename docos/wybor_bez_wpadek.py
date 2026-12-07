"""Wybór podejść lektora bez wpadek (docos/wpadki_lektora.py) → <lektor>/podejscia/wybor.json.
Każde podejście po obróbce (<klucz>_s<z>.wav) ocenia Whisper z czasami słów. Twarde wpadki (ogon, początek, wtrącenie)
i powtórzenie modelu (zgodność < PROG z lektor.py) wykluczają podejście; pośpiech tylko obniża ocenę. Z równych zostaje
wybór automatu (oddechy na przecinkach). Wypisuje kwestie bez czystego podejścia — do dogrania z innymi ziarnami.

  python -I docos/wybor_bez_wpadek.py <katalog lektora>   (środowisko z Whisperem)
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import wpadki_lektora as W  # noqa: E402

kat = Path(sys.argv[1])
pod = kat / "podejscia"
wybor_p = pod / "wybor.json"
wybor = json.loads(wybor_p.read_text(encoding="utf-8")) if wybor_p.exists() else {}
raport, brak = {}, []
for js in sorted(pod.glob("*.json")):
    if js.name == "wybor.json":
        continue
    klucz = js.stem
    meta = json.loads(js.read_text(encoding="utf-8"))
    teraz = json.loads((kat / f"{klucz}.json").read_text(encoding="utf-8")).get("podejscie") if (kat / f"{klucz}.json").exists() else None
    oceny = {}
    for z, info in meta["podejscia"].items():
        p = pod / f"{klucz}_s{z}.wav"
        if not p.exists():
            continue
        w = W.ocen(p, meta["spoken"])
        twarde = [x for x in w if not x.startswith("pośpiech")] + (["powtórzenie modelu"] if info.get("powtorzenie") else [])
        oceny[z] = (len(twarde), len(w) - len(twarde), z != str(teraz), w + (["powtórzenie modelu"] if info.get("powtorzenie") else []))
    if not oceny:
        continue
    z = min(oceny, key=lambda k: oceny[k][:3])
    raport[klucz] = {k: v[3] for k, v in oceny.items()}
    if oceny[z][0]:
        brak.append(klucz)
    if str(teraz) != z:
        wybor[klucz] = int(z)
    print(f"{klucz}: podejście {z}" + (" (zmiana z " + str(teraz) + ")" if str(teraz) != z else "")
          + ("" if not oceny[z][3] else "  — " + "; ".join(oceny[z][3])), flush=True)
wybor_p.write_text(json.dumps(wybor, ensure_ascii=False, indent=1), encoding="utf-8")
(pod / "wpadki.json").write_text(json.dumps(raport, ensure_ascii=False, indent=1), encoding="utf-8")
print("-- bez czystego podejścia:", " ".join(brak) or "żadna")
