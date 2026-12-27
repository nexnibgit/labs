#!/usr/bin/env bash
# Official solution for task 6.3: Fix: OOMKilled. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
cd "$LAB_DIR"

# Step 1: Find the reason.
kubectl -n fix get pods -l app=indexer
kubectl -n fix get pod -l app=indexer -o jsonpath='{.items[0].status.containerStatuses[0].lastState.terminated.reason}' > "$OUT"/6.3-reason.txt
cat "$OUT"/6.3-reason.txt

# Step 2: Give it a bigger fuse.
kubectl -n fix set resources deploy/indexer --requests=memory=128Mi --limits=memory=256Mi
kubectl -n fix rollout status deploy/indexer
