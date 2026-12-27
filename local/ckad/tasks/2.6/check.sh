#!/usr/bin/env bash
# Grader for task 2.6: Helm: install, then upgrade the shelf chart. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
c1() {
  helm status shelf -n release 2>/dev/null | grep -q 'STATUS: deployed' && [ "$(helm status shelf -n release 2>/dev/null | awk '/^REVISION:/{print $2}')" -ge 2 ]
}
c2() {
  [ "$(jp release 'deploy shelf-web' '{.spec.replicas}')" = "3" ]
}
c3() {
  [ "$(jp release 'deploy shelf-web' '{.spec.template.spec.containers[0].image}')" = "nginx:1.27-alpine" ]
}
c4() {
  filehas "$OUT/2.6-releases.txt" "shelf"
}

ok 'release shelf is deployed, revision 2 or later' c1
ok 'Deployment shelf-web wants 3 replicas' c2
ok 'image is still nginx:1.27-alpine' c3
ok 'releases file lists shelf' c4
finish 2.6 6
