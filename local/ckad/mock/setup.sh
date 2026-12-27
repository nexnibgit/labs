#!/usr/bin/env bash
# Builds the starting state for the final mock. Safe to re-run: it deletes the mock namespaces first.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
say "Resetting mock namespaces..."
fresh_ns m-build m-release m-secure m-net m-fix m-observe
ensure_ingress_class
mkdir -p "$OUT/mock"; rm -f "$OUT/mock/"*

# M3: Deployment novels, 2 replicas on nginx 1.26
kubectl -n m-release create deployment novels --image=nginx:1.26-alpine --replicas=2 >/dev/null

# M5: properties file + Deployment ui
cat > "$OUT/mock/ui.properties" <<'EOF'
theme=dark
items.per.page=24
EOF
kubectl -n m-secure create deployment ui --image=nginx:1.27-alpine >/dev/null

# M8/M9/M10: the pay API
kubectl apply -f - >/dev/null <<'EOF'
apiVersion: apps/v1
kind: Deployment
metadata:
  name: pay
  namespace: m-net
spec:
  replicas: 2
  selector:
    matchLabels: {app: pay}
  template:
    metadata:
      labels: {app: pay}
    spec:
      containers:
      - name: echo
        image: hashicorp/http-echo:1.0
        args: ["-listen=:5678", "-text=pay ok"]
        ports:
        - containerPort: 5678
EOF

# M11: stock needs a ConfigMap that does not exist yet
kubectl apply -f - >/dev/null <<'EOF'
apiVersion: apps/v1
kind: Deployment
metadata:
  name: stock
  namespace: m-fix
spec:
  replicas: 1
  selector:
    matchLabels: {app: stock}
  template:
    metadata:
      labels: {app: stock}
    spec:
      containers:
      - name: stock
        image: busybox:1.36
        command: ["sh", "-c", "echo stock mode=$MODE; sleep 36000"]
        env:
        - name: MODE
          valueFrom:
            configMapKeyRef:
              name: stock-config
              key: MODE
EOF

# M12: tracker
kubectl -n m-observe create deployment tracker --image=busybox:1.36 -- sh -c 'touch /tmp/healthy; sleep 36000' >/dev/null
say "Mock ready. Output files go in $OUT/mock"
