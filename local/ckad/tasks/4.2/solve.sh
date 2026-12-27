#!/usr/bin/env bash
# Official solution for task 4.2: NodePort Service for the web front. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
cd "$LAB_DIR"

# Step 1: Write the Service with the fixed node port.
kubectl apply -f - <<'EOF'
apiVersion: v1
kind: Service
metadata:
  name: web-np
  namespace: net
spec:
  type: NodePort
  selector:
    app: web
  ports:
  - port: 80
    targetPort: 80
    nodePort: 30080
EOF

# Step 2: Prove it: call a node's IP on 30080 from inside the cluster.
NODE=$(kubectl get nodes -o jsonpath='{.items[0].status.addresses[?(@.type=="InternalIP")].address}')
kubectl -n net run tmp --rm -i --restart=Never --image=busybox:1.36 -- wget -qO- http://$NODE:30080 | head -4
