#!/usr/bin/env bash
# Setup for task 2.2: Canary: send 1 in 4 requests to v2. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
keep_ns release
kubectl -n release delete deploy api-v1 api-v2 --ignore-not-found --wait=true >/dev/null
kubectl -n release delete svc api --ignore-not-found >/dev/null
kubectl apply -f - >/dev/null <<'EOF'
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-v1
  namespace: release
spec:
  replicas: 3
  selector:
    matchLabels: {app: api, version: v1}
  template:
    metadata:
      labels: {app: api, version: v1}
    spec:
      containers:
      - name: echo
        image: hashicorp/http-echo:1.0
        args: ["-listen=:5678", "-text=v1"]
        ports:
        - containerPort: 5678
---
apiVersion: v1
kind: Service
metadata:
  name: api
  namespace: release
spec:
  selector: {app: api}
  ports:
  - port: 80
    targetPort: 5678
EOF
wait_deploy release api-v1
