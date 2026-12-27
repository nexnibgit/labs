#!/usr/bin/env bash
# Grader for task 5.3: Events: why is the Pod Pending?. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
c1() {
  fileis "$OUT/5.3-reason.txt" "FailedScheduling"
}
c2() {
  [ "$(jp observe 'pod big-order' '{.spec.containers[0].resources.requests.cpu}|{.spec.containers[0].resources.requests.memory}')" = "100m|128Mi" ]
}
c3() {
  [ "$(jp observe 'pod big-order' '{.spec.containers[0].image}')" = "nginx:1.27-alpine" ]
}
c4() {
  [ "$(jp observe 'pod big-order' '{.status.phase}')" = "Running" ]
}

ok 'reason file says FailedScheduling' c1
ok 'big-order requests 100m CPU and 128Mi memory' c2
ok 'still image nginx:1.27-alpine' c3
rt 'big-order is Running' c4
finish 5.3 6
