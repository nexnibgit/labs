#!/usr/bin/env bash
# Official solution for task 5.1: Readiness and liveness probes. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
cd "$LAB_DIR"

# Step 1: In the exam you would kubectl edit and type the probes under the container. This patch adds the same thing:
kubectl -n observe patch deploy shelf-web -p '
spec:
  template:
    spec:
      containers:
      - name: web
        readinessProbe:
          httpGet:
            path: /
            port: 80
          initialDelaySeconds: 5
          periodSeconds: 5
        livenessProbe:
          tcpSocket:
            port: 80
          periodSeconds: 10
          failureThreshold: 3
'

# Step 2: Prove it.
kubectl -n observe rollout status deploy/shelf-web
kubectl -n observe describe deploy shelf-web | grep -E 'Liveness|Readiness'
