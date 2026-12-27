#!/usr/bin/env bash
# Grader for task 1.2: Sidecar that ships the access log. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
c1() {
  [ -n "$(jp build 'pod api-logger' '{.spec.volumes[?(@.name=="logs")].emptyDir}')" ]
}
c2() {
  [ "$(jp build 'pod api-logger' '{.spec.containers[?(@.name=="api")].image}')" = "busybox:1.36" ] && has "$(jp build 'pod api-logger' '{.spec.containers[?(@.name=="api")].volumeMounts[*].mountPath}')" "/var/log/app"
}
c3() {
  has "$(jp build 'pod api-logger' '{.spec.containers[?(@.name=="log-shipper")].volumeMounts[*].mountPath}{.spec.initContainers[?(@.name=="log-shipper")].volumeMounts[*].mountPath}')" "/var/log/app"
}
c4() {
  has "$(jp build 'pod api-logger' '{.spec.containers[?(@.name=="log-shipper")].command}{.spec.containers[?(@.name=="log-shipper")].args}{.spec.initContainers[?(@.name=="log-shipper")].command}{.spec.initContainers[?(@.name=="log-shipper")].args}')" "access.log"
}
c5() {
  [ "$(jp build 'pod api-logger' '{.status.phase}')" = "Running" ]
}
c6() {
  kubectl -n build logs api-logger -c log-shipper --tail=20 | grep -q "GET /books"
}

ok 'volume logs is an emptyDir' c1
ok 'container api (busybox:1.36) mounts /var/log/app' c2
ok 'container log-shipper mounts /var/log/app' c3
ok 'log-shipper runs tail on access.log' c4
rt 'Pod is Running' c5
rt 'log-shipper'\''s logs show GET /books' c6
finish 1.2 6
