#!/usr/bin/env bash
# Official solution for task 6.2: Fix: CrashLoopBackOff. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
cd "$LAB_DIR"

# Step 1: The diary tells you what's missing.
kubectl -n fix get pods -l app=worker
kubectl -n fix logs deploy/worker

# Step 2: Give it the missing note.
kubectl -n fix set env deploy/worker QUEUE_URL=redis://queue:6379
kubectl -n fix rollout status deploy/worker
kubectl -n fix logs deploy/worker
