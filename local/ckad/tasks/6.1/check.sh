#!/usr/bin/env bash
# Grader for task 6.1: Fix: ImagePullBackOff. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
c1() {
  grep -qE 'ErrImagePull|ImagePullBackOff' "$OUT/6.1-status.txt"
}
c2() {
  [ "$(jp fix 'deploy catalog' '{.spec.template.spec.containers[0].image}')" = "nginx:1.27-alpine" ]
}
c3() {
  [ "$(jp fix 'deploy catalog' '{.spec.replicas}')" = "2" ]
}
c4() {
  [ "$(ready_count fix catalog)" = "2" ]
}

rt 'status file says ErrImagePull or ImagePullBackOff' c1
ok 'image is nginx:1.27-alpine' c2
ok 'still 2 replicas' c3
rt '2 replicas Ready' c4
finish 6.1 6
