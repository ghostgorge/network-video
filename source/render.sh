#!/bin/sh
# usage: render.sh module quality(l|h) [Class ...]  — retries a failed chapter once
mod=$1; q=$2; shift 2
classes="$@"
[ -z "$classes" ] && classes=$(python3 -c "import $mod;print(' '.join(c.__name__ for c in $mod.CHAPTERS))")
mkdir -p logs
for c in $classes; do echo $c; done | xargs -P 2 -I{} sh -c '
  if [ '$q' = l ]; then A="-ql"; else A="-r 1920,1080 --fps 30"; fi
  manim $A --disable_caching '$mod'.py {} > logs/{}_'$q'.log 2>&1; rc=$?
  if [ $rc -ne 0 ]; then sleep 3; manim $A --disable_caching '$mod'.py {} > logs/{}_'$q'.log 2>&1; rc=$?; fi
  echo "{} rc=$rc"'
