#!/usr/bin/env bash
# Setup for task 4.2: NodePort Service for the web front. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
keep_ns net
kubectl -n net delete deploy web --ignore-not-found --wait=true >/dev/null
kubectl -n net delete svc web-np --ignore-not-found >/dev/null
kubectl -n net create deployment web --image=nginx:1.27-alpine --replicas=2 >/dev/null
wait_deploy net web
