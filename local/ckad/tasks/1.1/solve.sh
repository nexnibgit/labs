#!/usr/bin/env bash
# Official solution for task 1.1: Build the web image and run it. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
cd "$LAB_DIR"

# Step 1: Write the Dockerfile (the floor plan).
cd "$OUT"/1.1
cat > Dockerfile <<'EOF'
FROM nginx:1.27-alpine
COPY index.html /usr/share/nginx/html/index.html
EOF

# Step 2: Build it, save it as a tar, and load it into kind. Replace ckad with your cluster name if it is different (kind get clusters).
docker build -t bookstore/web:1.0 .
docker save -o web-1.0.tar bookstore/web:1.0
kind load docker-image bookstore/web:1.0 --name "$(kind_cluster)"

# Step 3: Run the Pod.
kubectl -n build run web --image=bookstore/web:1.0 --image-pull-policy=IfNotPresent --labels=app=web

# Step 4: Prove it: the page from inside the Pod should say NexNib Books.
kubectl -n build wait --for=condition=Ready pod/web --timeout=60s
kubectl -n build exec web -- wget -qO- localhost
