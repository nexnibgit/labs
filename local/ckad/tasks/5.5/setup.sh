#!/usr/bin/env bash
# Setup for task 5.5: Report: custom columns, filtered and sorted. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
keep_ns observe
kubectl -n observe delete pod -l tier --ignore-not-found --wait=true >/dev/null
rm -f "$OUT/5.5-backend.txt"
kubectl -n observe run orders-db --image=redis:7-alpine --labels=tier=backend >/dev/null
kubectl -n observe run billing --image=busybox:1.36 --labels=tier=backend -- sleep 36000 >/dev/null
kubectl -n observe run auth --image=nginx:1.27-alpine --labels=tier=backend >/dev/null
kubectl -n observe run storefront --image=nginx:1.27-alpine --labels=tier=frontend >/dev/null
