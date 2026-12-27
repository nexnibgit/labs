#!/usr/bin/env bash
# Grader for task 6.6: Fix: Pods Running but never Ready. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
c1() {
  [ "$(jp fix 'deploy front' '{.spec.template.spec.containers[0].readinessProbe.httpGet.port}')" = "80" ]
}
c2() {
  [ "$(ready_count fix front)" = "2" ]
}
c3() {
  [ -n "$(kubectl -n fix get endpointslices -l kubernetes.io/service-name=front -o jsonpath='{.items[*].endpoints[?(@.conditions.ready==true)].addresses[0]}')" ]
}

ok 'readiness probe is still there and uses port 80' c1
rt '2 replicas Ready' c2
rt 'Service front has endpoints' c3
finish 6.6 6
