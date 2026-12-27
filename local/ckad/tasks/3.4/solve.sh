#!/usr/bin/env bash
# Official solution for task 3.4: Requests and limits for the cache. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
cd "$LAB_DIR"

# Step 1: One command does it.
kubectl -n secure set resources deploy/cache -c redis --requests=cpu=100m,memory=64Mi --limits=cpu=250m,memory=128Mi

# Step 2: Prove it.
kubectl -n secure get deploy cache -o jsonpath='{.spec.template.spec.containers[0].resources}'; echo
