#!/usr/bin/env bash
# Official solution for task 5.5: Report: custom columns, filtered and sorted. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
cd "$LAB_DIR"

# Step 1: One line.
kubectl -n observe get pods -l tier=backend --sort-by=.metadata.name \
  -o custom-columns=NAME:.metadata.name,IMAGE:.spec.containers[0].image > "$OUT"/5.5-backend.txt
cat "$OUT"/5.5-backend.txt
