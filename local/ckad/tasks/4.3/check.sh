#!/usr/bin/env bash
# Grader for task 4.3: Ingress: one gate, two paths. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
c1() {
  [ "$(jp net 'ingress bookstore' '{.spec.ingressClassName}|{.spec.rules[0].host}')" = "nginx|books.local" ]
}
c2() {
  has "$(jp net 'ingress bookstore' '{range .spec.rules[0].http.paths[*]}{.path}={.pathType}={.backend.service.name}:{.backend.service.port.number} {end}')" "/api=Prefix=books-api:80"
}
c3() {
  has " $(jp net 'ingress bookstore' '{range .spec.rules[0].http.paths[*]}{.path}={.pathType}={.backend.service.name}:{.backend.service.port.number} {end}')" " /=Prefix=books-web:80"
}

ok 'class nginx, host books.local' c1
ok '/api (Prefix) -> books-api:80' c2
ok '/ (Prefix) -> books-web:80' c3
finish 4.3 6
