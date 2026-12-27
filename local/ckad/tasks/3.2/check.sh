#!/usr/bin/env bash
# Grader for task 3.2: ServiceAccount and RBAC for the inventory app. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
c1() {
  g sa inventory-sa -n secure
}
c2() {
  A=--as=system:serviceaccount:secure:inventory-sa; [ "$(kubectl -n secure auth can-i list pods $A)" = yes ] && [ "$(kubectl -n secure auth can-i watch pods $A)" = yes ]
}
c3() {
  [ "$(kubectl -n secure auth can-i get pods/log --as=system:serviceaccount:secure:inventory-sa)" = yes ]
}
c4() {
  A=--as=system:serviceaccount:secure:inventory-sa; [ "$(kubectl -n secure auth can-i delete pods $A 2>/dev/null)" = no ] && [ "$(kubectl -n secure auth can-i get secrets $A 2>/dev/null)" = no ]
}
c5() {
  [ "$(jp secure 'rolebinding inventory-reads' '{.roleRef.kind}/{.roleRef.name}')" = "Role/pod-reader" ]
}
c6() {
  [ "$(jp secure 'deploy inventory' '{.spec.template.spec.serviceAccountName}')" = "inventory-sa" ]
}

ok 'ServiceAccount inventory-sa exists' c1
ok 'inventory-sa can list and watch pods' c2
ok 'inventory-sa can get pods/log' c3
ok 'inventory-sa can NOT delete pods or read secrets' c4
ok 'RoleBinding inventory-reads uses Role pod-reader' c5
ok 'Deployment inventory runs as inventory-sa' c6
finish 3.2 6
