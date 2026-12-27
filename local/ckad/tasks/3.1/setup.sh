#!/usr/bin/env bash
# Setup for task 3.1: ConfigMap and Secret into the API Pod. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
keep_ns secure
kubectl -n secure delete pod api --ignore-not-found --wait=true >/dev/null
kubectl -n secure delete cm store-config --ignore-not-found >/dev/null
kubectl -n secure delete secret db-cred --ignore-not-found >/dev/null
