#!/usr/bin/env bash
# Grader for task 4.1: ClusterIP Service for the API. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
c1() {
  [ "$(jp net 'svc api' '{.spec.type}|{.spec.ports[0].port}|{.spec.ports[0].targetPort}')" = "ClusterIP|80|5678" ]
}
c2() {
  [ "$(jp net 'svc api' '{.spec.selector.app}')" = "api" ]
}
c3() {
  [ "$(kubectl -n net get endpointslices -l kubernetes.io/service-name=api -o jsonpath='{range .items[*].endpoints[*]}{.addresses[0]} {end}' | wc -w | tr -d ' ')" = "2" ]
}
c4() {
  filehas "$OUT/4.1-curl.txt" "books api says hello"
}

ok 'Service api is ClusterIP, port 80 -> 5678' c1
ok 'Service api selects app=api' c2
rt 'Service api has 2 endpoints' c3
rt 'saved answer says '\''books api says hello'\''' c4
finish 4.1 6
