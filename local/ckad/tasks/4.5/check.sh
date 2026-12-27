#!/usr/bin/env bash
# Grader for task 4.5: Default deny, then allow DNS. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
c1() {
  [ "$(jp locked 'netpol default-deny' '{.spec.podSelector}')" = "{}" ]
}
c2() {
  t="$(jp locked 'netpol default-deny' '{.spec.policyTypes}')"; has "$t" Ingress && has "$t" Egress && [ -z "$(jp locked 'netpol default-deny' '{.spec.ingress}{.spec.egress}')" ]
}
c3() {
  [ "$(jp locked 'netpol allow-dns' '{.spec.podSelector}')" = "{}" ] && has "$(jp locked 'netpol allow-dns' '{.spec.policyTypes}')" "Egress"
}
c4() {
  p="$(jp locked 'netpol allow-dns' '{range .spec.egress[*].ports[*]}{.protocol}:{.port} {end}')"; has "$p" "UDP:53" && has "$p" "TCP:53"
}

ok 'default-deny selects all Pods' c1
ok 'default-deny covers Ingress and Egress with no allow rules' c2
ok 'allow-dns selects all Pods, Egress' c3
ok 'allow-dns opens port 53 UDP and TCP' c4
finish 4.5 6
