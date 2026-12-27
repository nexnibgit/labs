#!/usr/bin/env bash
# Setup for task 6.3: Fix: OOMKilled. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
keep_ns fix
kubectl -n fix delete deploy indexer --ignore-not-found --wait=true >/dev/null
rm -f "$OUT/6.3-reason.txt"
kubectl apply -f - >/dev/null <<'EOF'
apiVersion: apps/v1
kind: Deployment
metadata:
  name: indexer
  namespace: fix
spec:
  replicas: 1
  selector:
    matchLabels: {app: indexer}
  template:
    metadata:
      labels: {app: indexer}
    spec:
      containers:
      - name: indexer
        image: python:3.13-alpine
        command: ["python", "-c", "import time; data = b'x' * (150 * 1024 * 1024); print('index loaded', flush=True); time.sleep(36000)"]
        resources:
          requests:
            memory: 50Mi
          limits:
            memory: 100Mi
EOF
if runtime_on; then say "Waiting for the first OOM kill..."; sleep 25; fi
