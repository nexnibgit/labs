#!/usr/bin/env bash
# Official solution for task 5.4: Top: which Pod burns the most CPU?. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
cd "$LAB_DIR"

# Step 1: Read the meters, sorted.
kubectl top pod -n observe --sort-by=cpu

# Step 2: Write the top one.
P=$(kubectl top pod -n observe --sort-by=cpu --no-headers | head -1 | awk '{print $1}')
echo "observe/$P" > "$OUT"/5.4-top.txt
cat "$OUT"/5.4-top.txt
