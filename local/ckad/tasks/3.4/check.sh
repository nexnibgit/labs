#!/usr/bin/env bash
# Grader for task 3.4: Requests and limits for the cache. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
c1() {
  [ "$(jp secure 'deploy cache' '{.spec.template.spec.containers[?(@.name=="redis")].resources.requests.cpu}|{.spec.template.spec.containers[?(@.name=="redis")].resources.requests.memory}')" = "100m|64Mi" ]
}
c2() {
  [ "$(jp secure 'deploy cache' '{.spec.template.spec.containers[?(@.name=="redis")].resources.limits.cpu}|{.spec.template.spec.containers[?(@.name=="redis")].resources.limits.memory}')" = "250m|128Mi" ]
}
c3() {
  [ "$(ready_count secure cache)" = "1" ]
}

ok 'requests cpu 100m, memory 64Mi' c1
ok 'limits cpu 250m, memory 128Mi' c2
rt 'cache is ready' c3
finish 3.4 6
