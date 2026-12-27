#!/usr/bin/env bash
# Official solution for task 4.4: NetworkPolicy: only the API may reach the database. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
cd "$LAB_DIR"

# Step 1: The list on the db door: only app=api, only TCP 6379.
kubectl apply -f - <<'EOF'
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: db-allow-api
  namespace: net
spec:
  podSelector:
    matchLabels:
      app: db
  policyTypes: ["Ingress"]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          app: api
    ports:
    - protocol: TCP
      port: 6379
EOF

# Step 2: Prove it: api gets +PONG, stranger times out.
kubectl -n net exec api -- sh -c 'printf "PING\r\n" | nc -w 2 db 6379'
kubectl -n net exec stranger -- sh -c 'printf "PING\r\n" | nc -w 2 db 6379' || echo "blocked, as wanted"
