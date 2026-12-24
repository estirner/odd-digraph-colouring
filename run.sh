#!/usr/bin/env bash
# run.sh progA|progB|extra|fig6 : runs one program and fails if it fails or if an expected line is missing
set -euo pipefail
python3 -I "$1.py" | tee out.txt
if grep -q MISMATCH out.txt; then exit 1; fi
case $1 in
  progA|progB) grep -qx 'mismatches 0' out.txt;;
  extra) grep -qF 'E8 expected 5 | program A 5 | program B True' out.txt
         [ "$(grep -cF '| program B True ' out.txt)" = 5 ]
         grep -qF 'K5mod colourable with 3 colours (program B): False' out.txt;;
  fig6) grep -qF 'source arc in a class: False colourable with 4: False' out.txt;;
  *) exit 2;;
esac
