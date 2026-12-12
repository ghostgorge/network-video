#!/bin/sh
# after.sh prevNN eNN "name": wait for prev's pipeline to finish, then render + assemble
while ! grep -q done logs/$1_h.txt 2>/dev/null; do sleep 20; done
./render.sh $2 h > logs/$2_h.txt 2>&1 && python3 assemble_series.py $2 "$3" > logs/$2_asm.txt 2>&1
echo done >> logs/$2_h.txt
