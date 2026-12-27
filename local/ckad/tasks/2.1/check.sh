#!/usr/bin/env bash
# Grader for task 2.1: Roll back a broken update. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
c1() {
  [ "$(jp release 'deploy web' '{.spec.template.spec.containers[0].image}')" = "nginx:1.27-alpine" ]
}
c2() {
  fileis "$OUT/2.1-revision.txt" "$(jp release 'deploy web' '{.metadata.annotations.deployment\.kubernetes\.io/revision}')"
}
c3() {
  [ "$(jp release 'deploy web' '{.spec.strategy.rollingUpdate.maxSurge}|{.spec.strategy.rollingUpdate.maxUnavailable}')" = "1|0" ]
}
c4() {
  [ "$(jp release 'deploy web' '{.spec.replicas}')" = "4" ]
}
c5() {
  [ "$(ready_count release web)" = "4" ]
}

ok 'web runs nginx:1.27-alpine again' c1
ok 'revision file matches the live revision' c2
ok 'maxSurge 1, maxUnavailable 0' c3
ok '4 replicas wanted' c4
rt '4 replicas ready' c5
finish 2.1 6
