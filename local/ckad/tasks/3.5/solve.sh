#!/usr/bin/env bash
# Official solution for task 3.5: Quota and default limits for a team. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
cd "$LAB_DIR"

# Step 1: Budget for the wing, then the default fuse.
kubectl -n team-books create quota books-quota --hard=pods=5,requests.cpu=1,requests.memory=1Gi,limits.cpu=2,limits.memory=2Gi
kubectl apply -f - <<'EOF'
apiVersion: v1
kind: LimitRange
metadata:
  name: books-limits
  namespace: team-books
spec:
  limits:
  - type: Container
    default:
      cpu: 200m
      memory: 256Mi
    defaultRequest:
      cpu: 100m
      memory: 128Mi
EOF

# Step 2: A Pod with no resources now gets the defaults.
kubectl -n team-books run tester --image=nginx:1.27-alpine
kubectl -n team-books get pod tester -o jsonpath='{.spec.containers[0].resources}'; echo
kubectl -n team-books describe quota books-quota
