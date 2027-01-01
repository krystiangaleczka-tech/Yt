#!/bin/sh
# Próbki orkiestry do muzyka.py: ok. 3 GB, katalog ~/vsco (albo podany), poza repozytorium. Licencja CC0 1.0.
set -e
K="${1:-$HOME/vsco}"
[ -d "$K/Strings" ] && { echo "Próbki są już w $K"; exit 0; }
git clone --depth 1 --branch SFZ https://github.com/sgossner/VSCO-2-CE "$K"
echo "Gotowe: $K"
