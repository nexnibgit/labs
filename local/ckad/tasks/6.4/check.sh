#!/usr/bin/env bash
# Grader for task 6.4: Fix: a Service with no endpoints. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
c1() {
  [ "$(jp fix 'svc orders' '{.spec.selector}')" = '{"app":"orders-api"}' ]
}
c2() {
  [ "$(jp fix 'svc orders' '{.spec.ports[0].targetPort}')" = "5678" ]
}
c3() {
  [ "$(jp fix 'deploy orders' '{.spec.template.metadata.labels.app}|{.spec.replicas}')" = "orders-api|2" ]
}
c4() {
  [ -n "$(kubectl -n fix get endpointslices -l kubernetes.io/service-name=orders -o jsonpath='{.items[*].endpoints[*].addresses[0]}')" ]
}
c5() {
  kubectl -n fix run chk-$$ --rm -i --restart=Never --image=busybox:1.36 -- wget -qO- -T 3 http://orders 2>/dev/null | grep -q "orders ok"
}

ok 'selector is app=orders-api' c1
ok 'targetPort is 5678' c2
ok 'Deployment orders unchanged' c3
rt 'Service orders has endpoints' c4
rt 'http://orders answers '\''orders ok'\''' c5
finish 6.4 6
