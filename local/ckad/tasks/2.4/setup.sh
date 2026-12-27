#!/usr/bin/env bash
# Setup for task 2.4: One-off Job: count the books. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
keep_ns release
kubectl -n release delete job count-books --ignore-not-found --wait=true >/dev/null
