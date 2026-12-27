#!/usr/bin/env bash
# Official solution for task 2.3: Blue-green: switch all traffic to green. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
cd "$LAB_DIR"

# Step 1: Point the front desk at green, then park blue at zero.
kubectl -n release patch svc shop -p '{"spec":{"selector":{"app":"shop","color":"green"}}}'
kubectl -n release scale deploy shop-blue --replicas=0

# Step 2: Prove it: the endpoints are now the green Pods.
kubectl -n release get endpointslices -l kubernetes.io/service-name=shop
kubectl -n release get pods -l color=green -o wide
