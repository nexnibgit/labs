#!/usr/bin/env bash
# Official solution for task 3.1: ConfigMap and Secret into the API Pod. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
cd "$LAB_DIR"

# Step 1: Create the notice board and the locked mailbox.
kubectl -n secure create configmap store-config --from-literal=STORE_NAME='NexNib Books' --from-literal=CURRENCY=USD
kubectl -n secure create secret generic db-cred --from-literal=user=bookadmin --from-literal=password=Sh3lf-2026

# Step 2: The Pod reads both.
kubectl apply -f - <<'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: api
  namespace: secure
spec:
  volumes:
  - name: db
    secret:
      secretName: db-cred
  containers:
  - name: api
    image: busybox:1.36
    command: ["sleep", "3600"]
    envFrom:
    - configMapRef:
        name: store-config
    env:
    - name: DB_PASSWORD
      valueFrom:
        secretKeyRef:
          name: db-cred
          key: password
    volumeMounts:
    - name: db
      mountPath: /etc/db
      readOnly: true
EOF

# Step 3: Prove it.
kubectl -n secure wait --for=condition=Ready pod/api --timeout=60s
kubectl -n secure exec api -- sh -c 'echo $STORE_NAME $CURRENCY $DB_PASSWORD; cat /etc/db/user'
