#!/usr/bin/env bash
# Official solution for task 1.2: Sidecar that ships the access log. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
cd "$LAB_DIR"

# Step 1: Write the Pod. Both containers mount the same logs cupboard.
kubectl apply -f - <<'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: api-logger
  namespace: build
spec:
  volumes:
  - name: logs
    emptyDir: {}
  containers:
  - name: api
    image: busybox:1.36
    command: ["sh", "-c", "while true; do echo \"$(date) GET /books 200\" >> /var/log/app/access.log; sleep 5; done"]
    volumeMounts:
    - name: logs
      mountPath: /var/log/app
  - name: log-shipper
    image: busybox:1.36
    command: ["sh", "-c", "tail -F /var/log/app/access.log"]
    volumeMounts:
    - name: logs
      mountPath: /var/log/app
EOF

# Step 2: Prove it (wait about 10 seconds for the first lines).
kubectl -n build wait --for=condition=Ready pod/api-logger --timeout=60s
sleep 6; kubectl -n build logs api-logger -c log-shipper --tail=3
