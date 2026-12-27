#!/usr/bin/env bash
# Official solution for task 3.3: A locked-down nginx Pod. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
cd "$LAB_DIR"

# Step 1: House rules at both levels, plus one writable folder.
kubectl apply -f - <<'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: safe-web
  namespace: secure
spec:
  securityContext:
    runAsUser: 101
    runAsNonRoot: true
  volumes:
  - name: tmp
    emptyDir: {}
  containers:
  - name: web
    image: nginxinc/nginx-unprivileged:1.27-alpine
    securityContext:
      allowPrivilegeEscalation: false
      readOnlyRootFilesystem: true
      capabilities:
        drop: ["ALL"]
    volumeMounts:
    - name: tmp
      mountPath: /tmp
EOF

# Step 2: Prove it.
kubectl -n secure wait --for=condition=Ready pod/safe-web --timeout=60s
kubectl -n secure exec safe-web -- id
