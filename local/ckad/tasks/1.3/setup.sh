#!/usr/bin/env bash
# Setup for task 1.3: Init container prepares the home page. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
keep_ns build
kubectl -n build delete pod welcome --ignore-not-found --wait=true >/dev/null
