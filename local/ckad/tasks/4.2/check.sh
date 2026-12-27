#!/usr/bin/env bash
# Grader for task 4.2: NodePort Service for the web front. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
c1() {
  [ "$(jp net 'svc web-np' '{.spec.type}|{.spec.ports[0].port}|{.spec.ports[0].targetPort}')" = "NodePort|80|80" ]
}
c2() {
  [ "$(jp net 'svc web-np' '{.spec.ports[0].nodePort}')" = "30080" ]
}
c3() {
  [ "$(jp net 'svc web-np' '{.spec.selector.app}')" = "web" ]
}
c4() {
  [ -n "$(kubectl -n net get endpointslices -l kubernetes.io/service-name=web-np -o jsonpath='{.items[*].endpoints[*].addresses[0]}')" ]
}

ok 'web-np is NodePort, port 80 -> 80' c1
ok 'nodePort is 30080' c2
ok 'web-np selects app=web' c3
rt 'web-np has endpoints' c4
finish 4.2 6
