#!/usr/bin/env bash
# Setup for task 5.1: Readiness and liveness probes. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
keep_ns observe
kubectl -n observe delete deploy shelf-web --ignore-not-found --wait=true >/dev/null
kubectl -n observe create deployment shelf-web --image=nginx:1.27-alpine >/dev/null
kubectl -n observe patch deploy shelf-web --type=json -p '[{"op":"replace","path":"/spec/template/spec/containers/0/name","value":"web"}]' >/dev/null
