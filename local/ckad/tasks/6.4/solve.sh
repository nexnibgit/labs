#!/usr/bin/env bash
# Official solution for task 6.4: Fix: a Service with no endpoints. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
cd "$LAB_DIR"

# Step 1: Compare what the desk looks for with what the Pods are.
kubectl -n fix get svc orders -o jsonpath='{.spec.selector} {.spec.ports}'; echo
kubectl -n fix get pods -l app=orders-api --show-labels
kubectl -n fix get deploy orders -o jsonpath='{.spec.template.spec.containers[0].ports}'; echo

# Step 2: Fix both the selector and the target port.
kubectl -n fix patch svc orders --type=json -p '[
  {"op":"replace","path":"/spec/selector","value":{"app":"orders-api"}},
  {"op":"replace","path":"/spec/ports/0/targetPort","value":5678}]'

# Step 3: Prove it.
kubectl -n fix run t --rm -i --restart=Never --image=busybox:1.36 -- wget -qO- -T 3 http://orders
