#!/usr/bin/env bash
# Official solution for task 2.2: Canary: send 1 in 4 requests to v2. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
cd "$LAB_DIR"

# Step 1: Create v2 with the shared app=api label and its own version=v2 label.
kubectl apply -f - <<'EOF'
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-v2
  namespace: release
spec:
  replicas: 1
  selector:
    matchLabels: {app: api, version: v2}
  template:
    metadata:
      labels: {app: api, version: v2}
    spec:
      containers:
      - name: echo
        image: hashicorp/http-echo:1.0
        args: ["-listen=:5678", "-text=v2"]
        ports:
        - containerPort: 5678
EOF

# Step 2: Prove it: about 1 in 4 answers says v2.
kubectl -n release rollout status deploy/api-v2
kubectl -n release run t --rm -i --restart=Never --image=busybox:1.36 -- sh -c 'for i in 1 2 3 4 5 6 7 8; do wget -qO- api; done'
