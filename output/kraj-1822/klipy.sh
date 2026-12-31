#!/bin/bash
# Klipy ujęć w pełnej jakości (podgląd dla reżysera, nie render końcowy): klipy.sh ujęcie [ujęcie…]
cd "$(dirname "$0")"
rm -f build/klipy_ok
for k in "$@"; do python3 film.py klip $k > build/klip_$k.txt 2>&1 && echo "$k ok" >> build/klipy.log || echo "BŁĄD $k" >> build/klipy.log; done
echo gotowe > build/klipy_ok
