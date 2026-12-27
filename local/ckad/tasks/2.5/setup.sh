#!/usr/bin/env bash
# Setup for task 2.5: Nightly CronJob, then run it now. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
keep_ns release
kubectl -n release delete cronjob nightly-report --ignore-not-found >/dev/null
kubectl -n release delete job report-now --ignore-not-found --wait=true >/dev/null
