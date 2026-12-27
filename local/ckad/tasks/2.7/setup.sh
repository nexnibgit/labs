#!/usr/bin/env bash
# Setup for task 2.7: Kustomize: a prod overlay for the catalog. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
keep_ns release
kubectl -n release delete deploy prod-catalog --ignore-not-found --wait=true >/dev/null
kubectl -n release delete svc prod-catalog --ignore-not-found >/dev/null
rm -rf "$OUT/2.7"; mkdir -p "$OUT/2.7"
cp -R "$LAB_DIR/files/kustomize/base" "$OUT/2.7/base"
say "Base copied to $OUT/2.7/base"
