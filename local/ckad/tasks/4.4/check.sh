#!/usr/bin/env bash
# Grader for task 4.4: NetworkPolicy: only the API may reach the database. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
c1() {
  [ "$(jp net 'netpol db-allow-api' '{.spec.podSelector.matchLabels.app}')" = "db" ] && has "$(jp net 'netpol db-allow-api' '{.spec.policyTypes}')" "Ingress"
}
c2() {
  [ "$(jp net 'netpol db-allow-api' '{.spec.ingress[*].from[*].podSelector.matchLabels.app}')" = "api" ] && [ -z "$(jp net 'netpol db-allow-api' '{.spec.ingress[*].from[*].namespaceSelector}{.spec.ingress[*].from[*].ipBlock}')" ]
}
c3() {
  [ "$(jp net 'netpol db-allow-api' '{.spec.ingress[*].ports[*].port}')" = "6379" ]
}
c4() {
  kubectl -n net exec api -- sh -c 'printf "PING\r\n" | nc -w 3 db 6379' 2>/dev/null | grep -q PONG
}
c5() {
  ! kubectl -n net exec stranger -- sh -c 'printf "PING\r\n" | nc -w 3 db 6379' 2>/dev/null | grep -q PONG
}

ok 'policy selects app=db and is an Ingress policy' c1
ok 'only source is podSelector app=api (same namespace)' c2
ok 'only port TCP 6379' c3
rt 'api reaches db (+PONG)' c4
info 'stranger is blocked (needs a kind network that enforces policies, kind v0.24+)' c5
finish 4.4 6
