#!/usr/bin/env bash
# Grader for task 3.5: Quota and default limits for a team. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
c1() {
  h="$(jp team-books 'quota books-quota' '{.spec.hard.pods}|{.spec.hard.requests\.cpu}|{.spec.hard.requests\.memory}')"; [ "$h" = "5|1|1Gi" ] || [ "$h" = "5|1000m|1Gi" ]
}
c2() {
  h="$(jp team-books 'quota books-quota' '{.spec.hard.limits\.cpu}|{.spec.hard.limits\.memory}')"; [ "$h" = "2|2Gi" ] || [ "$h" = "2000m|2Gi" ]
}
c3() {
  [ "$(jp team-books 'limitrange books-limits' '{.spec.limits[?(@.type=="Container")].default.cpu}|{.spec.limits[?(@.type=="Container")].default.memory}|{.spec.limits[?(@.type=="Container")].defaultRequest.cpu}|{.spec.limits[?(@.type=="Container")].defaultRequest.memory}')" = "200m|256Mi|100m|128Mi" ]
}
c4() {
  [ "$(jp team-books 'pod tester' '{.spec.containers[0].resources.limits.cpu}|{.spec.containers[0].resources.limits.memory}')" = "200m|256Mi" ]
}
c5() {
  [ "$(jp team-books 'pod tester' '{.status.phase}')" = "Running" ]
}

ok 'quota: pods 5, requests cpu 1 / memory 1Gi' c1
ok 'quota: limits cpu 2 / memory 2Gi' c2
ok 'LimitRange defaults 200m/256Mi, requests 100m/128Mi' c3
ok 'Pod tester was admitted with the default limits' c4
rt 'Pod tester is Running' c5
finish 3.5 6
