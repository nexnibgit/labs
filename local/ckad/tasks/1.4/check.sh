#!/usr/bin/env bash
# Grader for task 1.4: Persistent storage for Redis. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
c1() {
  [ "$(jp build 'pvc books-data' '{.spec.resources.requests.storage}|{.spec.accessModes[0]}|{.spec.storageClassName}')" = "1Gi|ReadWriteOnce|standard" ]
}
c2() {
  [ "$(jp build 'pod redis' '{.spec.containers[0].image}')" = "redis:7-alpine" ] && [ "$(jp build 'pod redis' '{.spec.volumes[*].persistentVolumeClaim.claimName}')" = "books-data" ]
}
c3() {
  has "$(jp build 'pod redis' '{.spec.containers[0].volumeMounts[*].mountPath}')" "/data"
}
c4() {
  [ "$(jp build 'pvc books-data' '{.status.phase}')" = "Bound" ]
}
c5() {
  [ "$(jp build 'pod redis' '{.status.phase}')" = "Running" ]
}

ok 'PVC books-data: 1Gi, ReadWriteOnce, standard' c1
ok 'Pod redis uses redis:7-alpine and claim books-data' c2
ok 'the claim is mounted at /data' c3
rt 'PVC is Bound' c4
rt 'Pod redis is Running' c5
finish 1.4 6
