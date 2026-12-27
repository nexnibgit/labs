#!/usr/bin/env bash
# Setup for task 5.2: Logs: a crashed run and one container of many. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
keep_ns observe
kubectl -n observe delete pod ledger checkout --ignore-not-found --wait=true >/dev/null
rm -f "$OUT/5.2-ledger.log" "$OUT/5.2-order.txt"
kubectl apply -f - >/dev/null <<'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: ledger
  namespace: observe
spec:
  containers:
  - name: ledger
    image: busybox:1.36
    command: ["sh", "-c", "echo ledger starting; echo connecting to ledger-db:5432; sleep 3; echo 'ERROR ledger-db unreachable on port 5432'; exit 1"]
---
apiVersion: v1
kind: Pod
metadata:
  name: checkout
  namespace: observe
spec:
  containers:
  - name: web
    image: nginx:1.27-alpine
  - name: audit
    image: busybox:1.36
    command: ["sh", "-c", "echo 'AUDIT order=8812 status=PAID amount=49.90'; sleep 36000"]
EOF
if runtime_on; then say "Waiting for ledger's first crash..."; sleep 15; fi
