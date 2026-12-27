#!/usr/bin/env bash
# Setup for task 6.5: Fix: a NetworkPolicy that blocks the client. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
fresh_ns fix-net
kubectl -n fix-net run web --image=nginx:1.27-alpine --labels=app=web --port=80 >/dev/null
kubectl -n fix-net expose pod web --port=80 >/dev/null
kubectl -n fix-net run client --image=busybox:1.36 --labels=app=client -- sleep 36000 >/dev/null
kubectl apply -f - >/dev/null <<'EOF'
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: lockdown
  namespace: fix-net
spec:
  podSelector: {}
  policyTypes: ["Ingress"]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          role: admin
EOF
wait_pod fix-net web; wait_pod fix-net client
