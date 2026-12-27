#!/usr/bin/env bash
# Grader for task 5.1: Readiness and liveness probes. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
c1() {
  [ "$(jp observe 'deploy shelf-web' '{.spec.template.spec.containers[?(@.name=="web")].readinessProbe.httpGet.path}|{.spec.template.spec.containers[?(@.name=="web")].readinessProbe.httpGet.port}|{.spec.template.spec.containers[?(@.name=="web")].readinessProbe.initialDelaySeconds}|{.spec.template.spec.containers[?(@.name=="web")].readinessProbe.periodSeconds}')" = "/|80|5|5" ]
}
c2() {
  [ "$(jp observe 'deploy shelf-web' '{.spec.template.spec.containers[?(@.name=="web")].livenessProbe.tcpSocket.port}|{.spec.template.spec.containers[?(@.name=="web")].livenessProbe.periodSeconds}|{.spec.template.spec.containers[?(@.name=="web")].livenessProbe.failureThreshold}')" = "80|10|3" ]
}
c3() {
  [ "$(ready_count observe shelf-web)" = "1" ]
}

ok 'readiness: GET / on 80, delay 5, every 5s' c1
ok 'liveness: TCP 80, every 10s, 3 failures' c2
rt 'shelf-web is ready' c3
finish 5.1 6
