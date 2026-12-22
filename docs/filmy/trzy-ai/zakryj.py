"""Zakrywa nazwy modeli przed oceną: kopiuje foldery opus, astra i neon jako A, B i C w losowej kolejności.

Użycie: python3 zakryj.py r1
"""
import json
import pathlib
import random
import shutil
import sys

runda = pathlib.Path(sys.argv[1])
modele = ["opus", "astra", "neon"]
random.shuffle(modele)
for litera, model in zip("ABC", modele):
    shutil.copytree(runda / model, runda / "ocena" / litera)
(runda / "klucz.json").write_text(json.dumps(dict(zip("ABC", modele))))
print("Gotowe. Oceniaj foldery A, B i C; klucz.json otwórz dopiero po ocenie.")
