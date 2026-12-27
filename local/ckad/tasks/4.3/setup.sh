#!/usr/bin/env bash
# Setup for task 4.3: Ingress: one gate, two paths. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
keep_ns net
ensure_ingress_class
kubectl -n net delete ingress bookstore --ignore-not-found >/dev/null
kubectl -n net delete deploy books-api books-web --ignore-not-found --wait=true >/dev/null
kubectl -n net delete svc books-api books-web --ignore-not-found >/dev/null
kubectl apply -f - >/dev/null <<EOF
apiVersion: apps/v1
kind: Deployment
metadata:
  name: books-api
  namespace: net
spec:
  replicas: 1
  selector:
    matchLabels: {app: books-api}
  template:
    metadata:
      labels: {app: books-api}
    spec:
      containers:
      - name: echo
        image: hashicorp/http-echo:1.0
        args: ["-listen=:5678", "-text=api"]
        ports:
        - containerPort: 5678
EOF
kubectl apply -f - >/dev/null <<EOF
apiVersion: apps/v1
kind: Deployment
metadata:
  name: books-web
  namespace: net
spec:
  replicas: 1
  selector:
    matchLabels: {app: books-web}
  template:
    metadata:
      labels: {app: books-web}
    spec:
      containers:
      - name: echo
        image: hashicorp/http-echo:1.0
        args: ["-listen=:5678", "-text=web"]
        ports:
        - containerPort: 5678
EOF
kubectl -n net expose deploy books-api --port=80 --target-port=5678 >/dev/null
kubectl -n net expose deploy books-web --port=80 --target-port=5678 >/dev/null
