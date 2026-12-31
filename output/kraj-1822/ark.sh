#!/bin/bash
# Arkusze kilku ujęć po kolei: ark.sh ujęcie [ujęcie…]
cd "$(dirname "$0")"
for k in "$@"; do Q=0.5 python3 film.py arkusz $k > build/log_$k.txt 2>&1 || echo "BŁĄD $k"; done
echo gotowe > build/ark_ok
