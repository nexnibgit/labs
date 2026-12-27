#!/usr/bin/env bash
# Official solution for task 1.4: Persistent storage for Redis. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
cd "$LAB_DIR"

# Step 1: Rent the storage unit (PVC), then mount it in the Pod.
kubectl apply -f - <<'EOF'
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: books-data
  namespace: build
spec:
  accessModes: ["ReadWriteOnce"]
  storageClassName: standard
  resources:
    requests:
      storage: 1Gi
---
apiVersion: v1
kind: Pod
metadata:
  name: redis
  namespace: build
spec:
  volumes:
  - name: data
    persistentVolumeClaim:
      claimName: books-data
  containers:
  - name: redis
    image: redis:7-alpine
    volumeMounts:
    - name: data
      mountPath: /data
EOF

# Step 2: Prove it.
kubectl -n build get pvc books-data
kubectl -n build wait --for=condition=Ready pod/redis --timeout=90s
