#!/usr/bin/env bash
# Grader for task 6.5: Fix: a NetworkPolicy that blocks the client. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
c1() {
  [ "$(jp fix-net 'netpol lockdown' '{.spec.podSelector}|{.spec.ingress[0].from[0].podSelector.matchLabels.role}')" = "{}|admin" ]
}
c2() {
  kubectl -n fix-net get netpol -o jsonpath='{range .items[*]}{.spec.podSelector.matchLabels.app}|{.spec.ingress[*].from[*].podSelector.matchLabels.app}|{.spec.ingress[*].ports[*].port}{"\n"}{end}' | grep -qE '^web\|client\|80$'
}
c3() {
  [ "$(jp fix-net 'pod web' '{.metadata.labels.app}')|$(jp fix-net 'pod client' '{.metadata.labels.app}')" = "web|client" ]
}
c4() {
  kubectl -n fix-net exec client -- wget -qO- -T 3 http://web 2>/dev/null | grep -qi nginx
}

ok 'lockdown still exists unchanged' c1
ok 'a policy lets app=client reach app=web on port 80' c2
ok 'Pod labels unchanged' c3
rt 'client reaches web' c4
finish 6.5 6
