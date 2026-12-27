#!/usr/bin/env bash
# Official solution for task 2.6: Helm: install, then upgrade the shelf chart. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
cd "$LAB_DIR"

# Step 1: Install with your two values (run from the lab folder).
cd "$LAB_DIR"   # the ckad-confidence-lab folder
helm install shelf files/charts/bookstore-web -n release --set replicaCount=2 --set image.tag=1.27-alpine

# Step 2: Upgrade, keeping the earlier values.
helm upgrade shelf files/charts/bookstore-web -n release --reuse-values --set replicaCount=3
helm history shelf -n release

# Step 3: Save the list.
helm list -n release > "$OUT"/2.6-releases.txt
