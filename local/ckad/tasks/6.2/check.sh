#!/usr/bin/env bash
# Grader for task 6.2: Fix: CrashLoopBackOff. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
c1() {
  [ "$(jp fix 'deploy worker' '{.spec.template.spec.containers[0].env[?(@.name=="QUEUE_URL")].value}')" = "redis://queue:6379" ]
}
c2() {
  [ "$(ready_count fix worker)" = "1" ]
}
c3() {
  kubectl -n fix logs deploy/worker | grep -q "worker connected"
}

ok 'QUEUE_URL is redis://queue:6379' c1
rt 'worker is ready' c2
rt 'log says worker connected' c3
finish 6.2 6
