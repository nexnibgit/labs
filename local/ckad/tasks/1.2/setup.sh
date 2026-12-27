#!/usr/bin/env bash
# Setup for task 1.2: Sidecar that ships the access log. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
keep_ns build
kubectl -n build delete pod api-logger --ignore-not-found --wait=true >/dev/null
