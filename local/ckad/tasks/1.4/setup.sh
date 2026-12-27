#!/usr/bin/env bash
# Setup for task 1.4: Persistent storage for Redis. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
keep_ns build
kubectl -n build delete pod redis --ignore-not-found --wait=true >/dev/null
kubectl -n build delete pvc books-data --ignore-not-found --wait=true >/dev/null
