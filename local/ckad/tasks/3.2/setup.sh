#!/usr/bin/env bash
# Setup for task 3.2: ServiceAccount and RBAC for the inventory app. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
keep_ns secure
kubectl -n secure delete deploy inventory --ignore-not-found --wait=true >/dev/null
kubectl -n secure delete sa inventory-sa --ignore-not-found >/dev/null
kubectl -n secure delete role pod-reader --ignore-not-found >/dev/null
kubectl -n secure delete rolebinding inventory-reads --ignore-not-found >/dev/null
kubectl -n secure create deployment inventory --image=busybox:1.36 -- sleep 3600 >/dev/null
