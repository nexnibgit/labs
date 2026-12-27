#!/usr/bin/env bash
# Setup for task 5.4: Top: which Pod burns the most CPU?. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
keep_ns observe
ensure_metrics
kubectl -n observe delete pod meter-idle meter-busy meter-sleepy --ignore-not-found --wait=true >/dev/null
rm -f "$OUT/5.4-top.txt"
kubectl -n observe run meter-idle --image=busybox:1.36 -- sleep 36000 >/dev/null
kubectl -n observe run meter-sleepy --image=busybox:1.36 -- sh -c 'while true; do sleep 1; done' >/dev/null
kubectl apply -f - >/dev/null <<'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: meter-busy
  namespace: observe
spec:
  containers:
  - name: spin
    image: busybox:1.36
    command: ["sh", "-c", "while true; do :; done"]
    resources:
      limits:
        cpu: 300m
EOF
say "Give metrics-server about 60 seconds before running kubectl top."
