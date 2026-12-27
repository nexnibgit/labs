#!/usr/bin/env bash
# Grader for task 1.1: Build the web image and run it. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
c1() {
  grep -qiE '^FROM +nginx:1.27-alpine' "$OUT/1.1/Dockerfile"
}
c2() {
  grep -qiE '^(COPY|ADD) .*index.html' "$OUT/1.1/Dockerfile"
}
c3() {
  [ -s "$OUT/1.1/web-1.0.tar" ]
}
c4() {
  [ "$(jp build 'pod web' '{.spec.containers[0].image}')" = "bookstore/web:1.0" ]
}
c5() {
  [ "$(jp build 'pod web' '{.metadata.labels.app}')" = "web" ]
}
c6() {
  p="$(jp build 'pod web' '{.spec.containers[0].imagePullPolicy}')"; [ "$p" = "IfNotPresent" ] || [ "$p" = "Never" ]
}
c7() {
  [ "$(jp build 'pod web' '{.status.phase}')" = "Running" ]
}
c8() {
  kubectl -n build exec web -- wget -qO- localhost | grep -q "NexNib Books"
}

ok 'Dockerfile starts FROM nginx:1.27-alpine' c1
ok 'Dockerfile copies index.html' c2
ok 'web-1.0.tar was saved' c3
ok 'Pod web uses bookstore/web:1.0' c4
ok 'Pod web has label app=web' c5
ok 'pull policy is IfNotPresent (or Never)' c6
rt 'Pod web is Running' c7
rt 'the page says NexNib Books' c8
finish 1.1 6
