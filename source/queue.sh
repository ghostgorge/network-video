#!/bin/sh
# queue.sh eNN "name": wait for any running HQ pipeline, then render + assemble
while pgrep -f "render.sh e[0-9]* h" >/dev/null || pgrep -f assemble_series >/dev/null; do sleep 20; done
./render.sh $1 h > logs/$1_h.txt 2>&1 && python3 assemble_series.py $1 "$2" > logs/$1_asm.txt 2>&1
echo done >> logs/$1_h.txt
