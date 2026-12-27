#!/usr/bin/env bash
# Official solution for task 2.1: Roll back a broken update. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
cd "$LAB_DIR"

# Step 1: Look at the history, then go back one revision.
kubectl -n release rollout history deploy/web
kubectl -n release rollout undo deploy/web
kubectl -n release rollout status deploy/web

# Step 2: Write the live revision number (it is a new number, not the old one).
kubectl -n release get deploy web -o jsonpath='{.metadata.annotations.deployment\.kubernetes\.io/revision}' > "$OUT"/2.1-revision.txt
cat "$OUT"/2.1-revision.txt

# Step 3: Set the strategy and scale.
kubectl -n release patch deploy web -p '{"spec":{"strategy":{"type":"RollingUpdate","rollingUpdate":{"maxSurge":1,"maxUnavailable":0}}}}'
kubectl -n release scale deploy web --replicas=4
