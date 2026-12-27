#!/usr/bin/env bash
# Setup for task 5.3: Events: why is the Pod Pending?. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
keep_ns observe
kubectl -n observe delete pod big-order --ignore-not-found --wait=true >/dev/null
rm -f "$OUT/5.3-reason.txt"
kubectl apply -f - >/dev/null <<'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: big-order
  namespace: observe
spec:
  containers:
  - name: app
    image: nginx:1.27-alpine
    resources:
      requests:
        cpu: 100m
        memory: 200Gi
EOF
sleep 3
