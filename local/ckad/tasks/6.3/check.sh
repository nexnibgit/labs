#!/usr/bin/env bash
# Grader for task 6.3: Fix: OOMKilled. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
c1() {
  fileis "$OUT/6.3-reason.txt" "OOMKilled"
}
c2() {
  [ "$(jp fix 'deploy indexer' '{.spec.template.spec.containers[0].resources.requests.memory}|{.spec.template.spec.containers[0].resources.limits.memory}')" = "128Mi|256Mi" ]
}
c3() {
  [ "$(ready_count fix indexer)" = "1" ]
}

rt 'reason file says OOMKilled' c1
ok 'memory request 128Mi, limit 256Mi' c2
rt 'indexer is ready' c3
finish 6.3 6
