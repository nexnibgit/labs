#!/usr/bin/env bash
# Official solution for task 6.6: Fix: Pods Running but never Ready. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
cd "$LAB_DIR"

# Step 1: See why it's not ready.
kubectl -n fix get pods -l app=front
kubectl -n fix describe pod -l app=front | grep -i readiness

# Step 2: Point the probe at the right door.
kubectl -n fix patch deploy front --type=json -p '[{"op":"replace","path":"/spec/template/spec/containers/0/readinessProbe/httpGet/port","value":80}]'
kubectl -n fix rollout status deploy/front
