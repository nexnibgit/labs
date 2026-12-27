#!/usr/bin/env bash
# Official solution for task 2.7: Kustomize: a prod overlay for the catalog. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
cd "$LAB_DIR"

# Step 1: Write the overlay's list of changes.
mkdir -p "$OUT"/2.7/overlays/prod
cat > "$OUT"/2.7/overlays/prod/kustomization.yaml <<'EOF'
apiVersion: kustomize.config.k8s.io/v1beta1
kind: Kustomization
resources:
- ../../base
namespace: release
namePrefix: prod-
replicas:
- name: catalog
  count: 3
images:
- name: nginx
  newTag: 1.27-alpine
labels:
- pairs:
    env: prod
EOF

# Step 2: Preview, then apply.
kubectl kustomize "$OUT"/2.7/overlays/prod
kubectl apply -k "$OUT"/2.7/overlays/prod
