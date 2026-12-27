#!/usr/bin/env bash
# Grader for task 2.3: Blue-green: switch all traffic to green. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
c1() {
  [ "$(jp release 'svc shop' '{.spec.selector.app}|{.spec.selector.color}')" = "shop|green" ]
}
c2() {
  [ "$(jp release 'deploy shop-blue' '{.spec.replicas}')" = "0" ]
}
c3() {
  [ "$(jp release 'deploy shop-green' '{.spec.replicas}')" = "2" ]
}

ok 'Service shop selects app=shop, color=green' c1
ok 'shop-blue still exists with 0 replicas' c2
ok 'shop-green still has 2 replicas' c3
finish 2.3 6
