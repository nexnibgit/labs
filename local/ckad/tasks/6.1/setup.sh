#!/usr/bin/env bash
# Setup for task 6.1: Fix: ImagePullBackOff. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
keep_ns fix
kubectl -n fix delete deploy catalog --ignore-not-found --wait=true >/dev/null
rm -f "$OUT/6.1-status.txt"
kubectl -n fix create deployment catalog --image=nginx:1.27-alpne --replicas=2 >/dev/null
if runtime_on; then sleep 10; fi
