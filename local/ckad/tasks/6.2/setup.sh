#!/usr/bin/env bash
# Setup for task 6.2: Fix: CrashLoopBackOff. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
keep_ns fix
kubectl -n fix delete deploy worker --ignore-not-found --wait=true >/dev/null
kubectl -n fix create deployment worker --image=busybox:1.36 -- sh -c 'if [ -z "$QUEUE_URL" ]; then echo "FATAL: env var QUEUE_URL is not set"; exit 1; fi; echo "worker connected to $QUEUE_URL"; sleep 36000' >/dev/null
if runtime_on; then sleep 10; fi
