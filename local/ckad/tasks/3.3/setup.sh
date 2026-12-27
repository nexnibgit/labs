#!/usr/bin/env bash
# Setup for task 3.3: A locked-down nginx Pod. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
keep_ns secure
kubectl -n secure delete pod safe-web --ignore-not-found --wait=true >/dev/null
