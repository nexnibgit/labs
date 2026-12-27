#!/usr/bin/env bash
# Official solution for task 6.5: Fix: a NetworkPolicy that blocks the client. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
cd "$LAB_DIR"

# Step 1: See what's blocking.
kubectl -n fix-net describe netpol lockdown

# Step 2: Add a policy that lets client in, only to web, only on 80.
kubectl apply -f - <<'EOF'
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: allow-client-to-web
  namespace: fix-net
spec:
  podSelector:
    matchLabels:
      app: web
  policyTypes: ["Ingress"]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          app: client
    ports:
    - protocol: TCP
      port: 80
EOF

# Step 3: Prove it.
kubectl -n fix-net exec client -- wget -qO- -T 3 http://web | head -4
