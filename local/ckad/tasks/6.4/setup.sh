#!/usr/bin/env bash
# Setup for task 6.4: Fix: a Service with no endpoints. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
keep_ns fix
kubectl -n fix delete deploy orders --ignore-not-found --wait=true >/dev/null
kubectl -n fix delete svc orders --ignore-not-found >/dev/null
kubectl apply -f - >/dev/null <<EOF
apiVersion: apps/v1
kind: Deployment
metadata:
  name: orders
  namespace: fix
spec:
  replicas: 2
  selector:
    matchLabels: {app: orders-api}
  template:
    metadata:
      labels: {app: orders-api}
    spec:
      containers:
      - name: echo
        image: hashicorp/http-echo:1.0
        args: ["-listen=:5678", "-text=orders ok"]
        ports:
        - containerPort: 5678
EOF
kubectl apply -f - >/dev/null <<'EOF'
apiVersion: v1
kind: Service
metadata:
  name: orders
  namespace: fix
spec:
  selector: {app: orders}
  ports:
  - port: 80
    targetPort: 8080
EOF
