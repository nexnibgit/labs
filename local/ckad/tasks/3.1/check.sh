#!/usr/bin/env bash
# Grader for task 3.1: ConfigMap and Secret into the API Pod. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
c1() {
  [ "$(jp secure 'cm store-config' '{.data.STORE_NAME}|{.data.CURRENCY}')" = "NexNib Books|USD" ]
}
c2() {
  [ "$(jp secure 'secret db-cred' '{.data.user}' | base64 --decode)" = "bookadmin" ] && [ "$(jp secure 'secret db-cred' '{.data.password}' | base64 --decode)" = "Sh3lf-2026" ]
}
c3() {
  has "$(jp secure 'pod api' '{.spec.containers[0].envFrom[*].configMapRef.name}')" "store-config"
}
c4() {
  [ "$(jp secure 'pod api' '{.spec.containers[0].env[?(@.name=="DB_PASSWORD")].valueFrom.secretKeyRef.name}|{.spec.containers[0].env[?(@.name=="DB_PASSWORD")].valueFrom.secretKeyRef.key}')" = "db-cred|password" ]
}
c5() {
  has "$(jp secure 'pod api' '{.spec.volumes[*].secret.secretName}')" "db-cred" && has "$(jp secure 'pod api' '{range .spec.containers[0].volumeMounts[*]}{.mountPath}:{.readOnly} {end}')" "/etc/db:true"
}
c6() {
  [ "$(kubectl -n secure exec api -- cat /etc/db/user)" = "bookadmin" ]
}

ok 'ConfigMap store-config has both keys' c1
ok 'Secret db-cred has user and password' c2
ok 'Pod api loads store-config with envFrom' c3
ok 'DB_PASSWORD comes from db-cred/password' c4
ok 'db-cred mounted read-only at /etc/db' c5
rt 'inside the Pod, /etc/db/user says bookadmin' c6
finish 3.1 6
