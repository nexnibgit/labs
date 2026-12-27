#!/usr/bin/env bash
# Setup for task 6.6: Fix: Pods Running but never Ready. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
keep_ns fix
kubectl -n fix delete deploy front --ignore-not-found --wait=true >/dev/null
kubectl -n fix delete svc front --ignore-not-found >/dev/null
kubectl apply -f - >/dev/null <<'EOF'
apiVersion: apps/v1
kind: Deployment
metadata:
  name: front
  namespace: fix
spec:
  replicas: 2
  selector:
    matchLabels: {app: front}
  template:
    metadata:
      labels: {app: front}
    spec:
      containers:
      - name: nginx
        image: nginx:1.27-alpine
        readinessProbe:
          httpGet:
            path: /
            port: 8080
          periodSeconds: 5
---
apiVersion: v1
kind: Service
metadata:
  name: front
  namespace: fix
spec:
  selector: {app: front}
  ports:
  - port: 80
EOF
