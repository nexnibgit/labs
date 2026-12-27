#!/usr/bin/env bash
# Setup for task 4.4: NetworkPolicy: only the API may reach the database. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
keep_ns net
kubectl -n net delete netpol db-allow-api --ignore-not-found >/dev/null
kubectl -n net delete pod db api stranger --ignore-not-found --wait=true >/dev/null
kubectl -n net delete svc db --ignore-not-found >/dev/null
kubectl -n net run db --image=redis:7-alpine --labels=app=db --port=6379 >/dev/null
kubectl -n net expose pod db --port=6379 >/dev/null
kubectl -n net run api --image=busybox:1.36 --labels=app=api -- sleep 36000 >/dev/null
kubectl -n net run stranger --image=busybox:1.36 --labels=app=stranger -- sleep 36000 >/dev/null
wait_pod net db; wait_pod net api; wait_pod net stranger
