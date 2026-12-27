#!/usr/bin/env bash
# Grader for task 5.2: Logs: a crashed run and one container of many. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
c1() {
  filehas "$OUT/5.2-ledger.log" "ERROR ledger-db unreachable"
}
c2() {
  fileis "$OUT/5.2-order.txt" "8812"
}

rt 'ledger log file has the crash error' c1
rt 'order file contains exactly 8812' c2
finish 5.2 6
