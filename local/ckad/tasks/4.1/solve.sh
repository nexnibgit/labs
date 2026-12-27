#!/usr/bin/env bash
# Official solution for task 4.1: ClusterIP Service for the API. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
cd "$LAB_DIR"

# Step 1: Give the API a front desk.
kubectl -n net expose deploy api --name=api --port=80 --target-port=5678

# Step 2: Call the desk from inside the cluster and save the answer.
kubectl -n net run tmp --rm -i --restart=Never --image=busybox:1.36 -- wget -qO- http://api > "$OUT"/4.1-curl.txt
cat "$OUT"/4.1-curl.txt
