#!/usr/bin/env bash
# Official solution for task 6.1: Fix: ImagePullBackOff. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
cd "$LAB_DIR"

# Step 1: Look at the status and the exact error.
kubectl -n fix get pods -l app=catalog
kubectl -n fix get pods -l app=catalog --no-headers | awk '{print $3}' | head -1 > "$OUT"/6.1-status.txt
kubectl -n fix describe pod -l app=catalog | grep -A2 -i 'failed' | head -6

# Step 2: The image tag is misspelled (alpne). Fix it.
kubectl -n fix set image deploy/catalog nginx=nginx:1.27-alpine
kubectl -n fix rollout status deploy/catalog
