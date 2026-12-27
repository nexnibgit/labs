#!/usr/bin/env bash
# Official solution for task 5.2: Logs: a crashed run and one container of many. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
cd "$LAB_DIR"

# Step 1: The crashed run's diary.
kubectl -n observe get pod ledger      # RESTARTS should be 1 or more
kubectl -n observe logs ledger --previous > "$OUT"/5.2-ledger.log
cat "$OUT"/5.2-ledger.log

# Step 2: One room's diary, then just the number.
kubectl -n observe logs checkout -c audit
kubectl -n observe logs checkout -c audit | grep -o 'order=[0-9]*' | cut -d= -f2 > "$OUT"/5.2-order.txt
cat "$OUT"/5.2-order.txt
