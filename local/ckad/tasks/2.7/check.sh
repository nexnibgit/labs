#!/usr/bin/env bash
# Grader for task 2.7: Kustomize: a prod overlay for the catalog. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
c1() {
  filehas "$OUT/2.7/overlays/prod/kustomization.yaml" "base"
}
c2() {
  [ "$(jp release 'deploy prod-catalog' '{.spec.replicas}')" = "3" ]
}
c3() {
  [ "$(jp release 'deploy prod-catalog' '{.spec.template.spec.containers[0].image}')" = "nginx:1.27-alpine" ]
}
c4() {
  [ "$(jp release 'deploy prod-catalog' '{.metadata.labels.env}')" = "prod" ] && [ "$(jp release 'svc prod-catalog' '{.metadata.labels.env}')" = "prod" ]
}
c5() {
  grep -q 'replicas: 1' "$OUT/2.7/base/deployment.yaml"
}

ok 'overlay kustomization.yaml exists and uses the base' c1
ok 'Deployment prod-catalog: 3 replicas' c2
ok 'image nginx:1.27-alpine' c3
ok 'label env=prod on Deployment and Service prod-catalog' c4
ok 'base file unchanged (still 1 replica)' c5
finish 2.7 6
