#!/usr/bin/env bash
# Grader for task 3.3: A locked-down nginx Pod. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
c1() {
  has "$(jp secure 'pod safe-web' '{.spec.securityContext.runAsUser}{.spec.containers[0].securityContext.runAsUser}')" "101" && has "$(jp secure 'pod safe-web' '{.spec.securityContext.runAsNonRoot}{.spec.containers[0].securityContext.runAsNonRoot}')" "true"
}
c2() {
  [ "$(jp secure 'pod safe-web' '{.spec.containers[0].securityContext.allowPrivilegeEscalation}|{.spec.containers[0].securityContext.readOnlyRootFilesystem}')" = "false|true" ]
}
c3() {
  has "$(jp secure 'pod safe-web' '{.spec.containers[0].securityContext.capabilities.drop}')" "ALL"
}
c4() {
  has "$(jp secure 'pod safe-web' '{.spec.containers[0].volumeMounts[*].mountPath}')" "/tmp"
}
c5() {
  [ "$(jp secure 'pod safe-web' '{.status.phase}')" = "Running" ]
}

ok 'runs as user 101 with runAsNonRoot' c1
ok 'no privilege escalation, read-only root filesystem' c2
ok 'drops ALL capabilities' c3
ok 'emptyDir mounted at /tmp' c4
rt 'Pod is Running' c5
finish 3.3 6
