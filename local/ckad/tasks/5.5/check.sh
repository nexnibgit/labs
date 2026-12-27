#!/usr/bin/env bash
# Grader for task 5.5: Report: custom columns, filtered and sorted. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
c1() {
  head -1 "$OUT/5.5-backend.txt" | grep -qE '^NAME +IMAGE *$'
}
c2() {
  [ "$(sed 1d "$OUT/5.5-backend.txt" | awk '{print $1"="$2}' | tr '\n' ' ')" = "auth=nginx:1.27-alpine billing=busybox:1.36 orders-db=redis:7-alpine " ]
}
c3() {
  ! grep -q storefront "$OUT/5.5-backend.txt"
}

ok 'header is NAME and IMAGE' c1
ok 'rows are auth, billing, orders-db in that order, with images' c2
ok 'frontend Pod storefront is not listed' c3
finish 5.5 6
