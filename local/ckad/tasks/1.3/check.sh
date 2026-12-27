#!/usr/bin/env bash
# Grader for task 1.3: Init container prepares the home page. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
c1() {
  [ "$(jp build 'pod welcome' '{.spec.initContainers[?(@.name=="prepare")].image}')" = "busybox:1.36" ] && has "$(jp build 'pod welcome' '{.spec.initContainers[?(@.name=="prepare")].volumeMounts[*].mountPath}')" "/work"
}
c2() {
  [ "$(jp build 'pod welcome' '{.spec.containers[?(@.name=="web")].image}')" = "nginx:1.27-alpine" ] && has "$(jp build 'pod welcome' '{.spec.containers[?(@.name=="web")].volumeMounts[*].mountPath}')" "/usr/share/nginx/html"
}
c3() {
  [ -n "$(jp build 'pod welcome' '{.spec.volumes[?(@.name=="site")].emptyDir}')" ]
}
c4() {
  [ "$(jp build 'pod welcome' '{.status.phase}')" = "Running" ]
}
c5() {
  kubectl -n build exec welcome -c web -- wget -qO- localhost | grep -q "Welcome to NexNib Books"
}

ok 'init container prepare (busybox:1.36) mounts /work' c1
ok 'container web (nginx:1.27-alpine) mounts /usr/share/nginx/html' c2
ok 'volume site is an emptyDir' c3
rt 'Pod is Running' c4
rt 'port 80 returns the welcome text' c5
finish 1.3 6
