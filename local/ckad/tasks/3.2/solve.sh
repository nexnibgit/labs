#!/usr/bin/env bash
# Official solution for task 3.2: ServiceAccount and RBAC for the inventory app. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
cd "$LAB_DIR"

# Step 1: Badge, list of doors, key card.
kubectl -n secure create serviceaccount inventory-sa
kubectl apply -f - <<'EOF'
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata:
  name: pod-reader
  namespace: secure
rules:
- apiGroups: [""]
  resources: ["pods"]
  verbs: ["get", "list", "watch"]
- apiGroups: [""]
  resources: ["pods/log"]
  verbs: ["get"]
EOF
kubectl -n secure create rolebinding inventory-reads --role=pod-reader --serviceaccount=secure:inventory-sa

# Step 2: Give the badge to the Deployment.
kubectl -n secure set serviceaccount deploy/inventory inventory-sa

# Step 3: Prove it: yes, yes, no.
A=--as=system:serviceaccount:secure:inventory-sa
kubectl -n secure auth can-i list pods $A
kubectl -n secure auth can-i get pods/log $A
kubectl -n secure auth can-i delete pods $A
