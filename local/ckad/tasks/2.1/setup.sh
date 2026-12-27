#!/usr/bin/env bash
# Setup for task 2.1: Roll back a broken update. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
keep_ns release
kubectl -n release delete deploy web --ignore-not-found --wait=true >/dev/null
rm -f "$OUT/2.1-revision.txt"
kubectl -n release create deployment web --image=nginx:1.26-alpine --replicas=3 >/dev/null
kubectl -n release annotate deploy web kubernetes.io/change-cause="first release 1.26" >/dev/null
wait_deploy release web
kubectl -n release set image deploy/web nginx=nginx:1.27-alpine >/dev/null
kubectl -n release annotate deploy web kubernetes.io/change-cause="upgrade to 1.27" --overwrite >/dev/null
wait_deploy release web
kubectl -n release set image deploy/web nginx=nginx:1.27-alpne >/dev/null
kubectl -n release annotate deploy web kubernetes.io/change-cause="hotfix" --overwrite >/dev/null
