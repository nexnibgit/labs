#!/usr/bin/env bash
# Setup for task 3.4: Requests and limits for the cache. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
keep_ns secure
kubectl -n secure delete deploy cache --ignore-not-found --wait=true >/dev/null
kubectl -n secure create deployment cache --image=redis:7-alpine >/dev/null
kubectl -n secure patch deploy cache --type=json -p '[{"op":"replace","path":"/spec/template/spec/containers/0/name","value":"redis"}]' >/dev/null
