#!/usr/bin/env bash
# Grader for task 2.2: Canary: send 1 in 4 requests to v2. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
c1() {
  [ "$(jp release 'deploy api-v2' '{.spec.replicas}')" = "1" ]
}
c2() {
  [ "$(jp release 'deploy api-v2' '{.spec.template.metadata.labels.app}|{.spec.template.metadata.labels.version}')" = "api|v2" ]
}
c3() {
  [ "$(jp release 'deploy api-v2' '{.spec.template.spec.containers[0].image}')" = "hashicorp/http-echo:1.0" ] && has "$(jp release 'deploy api-v2' '{.spec.template.spec.containers[0].args}')" "-text=v2"
}
c4() {
  [ "$(jp release 'deploy api-v1' '{.spec.replicas}')" = "3" ]
}
c5() {
  [ "$(jp release 'svc api' '{.spec.selector}')" = '{"app":"api"}' ]
}
c6() {
  [ "$(kubectl -n release get endpointslices -l kubernetes.io/service-name=api -o jsonpath='{range .items[*].endpoints[*]}{.addresses[0]} {end}' | wc -w | tr -d ' ')" = "4" ]
}

ok 'api-v2 has 1 replica' c1
ok 'api-v2 Pods are labelled app=api, version=v2' c2
ok 'api-v2 uses http-echo with -text=v2' c3
ok 'api-v1 still has 3 replicas' c4
ok 'Service api still selects only app=api' c5
rt 'Service api has 4 endpoints' c6
finish 2.2 6
