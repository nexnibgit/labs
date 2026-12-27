#!/usr/bin/env bash
# Setup for task 2.3: Blue-green: switch all traffic to green. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
keep_ns release
kubectl -n release delete deploy shop-blue shop-green --ignore-not-found --wait=true >/dev/null
kubectl -n release delete svc shop --ignore-not-found >/dev/null
for c in blue green; do
  if [ $c = blue ]; then v=1.26-alpine; else v=1.27-alpine; fi
  kubectl apply -f - >/dev/null <<EOF
apiVersion: apps/v1
kind: Deployment
metadata:
  name: shop-$c
  namespace: release
spec:
  replicas: 2
  selector:
    matchLabels: {app: shop, color: $c}
  template:
    metadata:
      labels: {app: shop, color: $c}
    spec:
      containers:
      - name: nginx
        image: nginx:$v
EOF
done
kubectl apply -f - >/dev/null <<'EOF'
apiVersion: v1
kind: Service
metadata:
  name: shop
  namespace: release
spec:
  selector: {app: shop, color: blue}
  ports:
  - port: 80
EOF
