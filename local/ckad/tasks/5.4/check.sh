#!/usr/bin/env bash
# Grader for task 5.4: Top: which Pod burns the most CPU?. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
c1() {
  fileis "$OUT/5.4-top.txt" "observe/meter-busy"
}

rt 'answer is observe/meter-busy' c1
finish 5.4 6
