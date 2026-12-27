#!/usr/bin/env bash
# Setup for task 4.1: ClusterIP Service for the API. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
keep_ns net
kubectl -n net delete deploy api --ignore-not-found --wait=true >/dev/null
kubectl -n net delete svc api --ignore-not-found >/dev/null
rm -f "$OUT/4.1-curl.txt"
kubectl apply -f - >/dev/null <<EOF
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api
  namespace: net
spec:
  replicas: 2
  selector:
    matchLabels: {app: api}
  template:
    metadata:
      labels: {app: api}
    spec:
      containers:
      - name: echo
        image: hashicorp/http-echo:1.0
        args: ["-listen=:5678", "-text=books api says hello"]
        ports:
        - containerPort: 5678
EOF
wait_deploy net api
