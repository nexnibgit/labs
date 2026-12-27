#!/usr/bin/env bash
# Setup for task 2.6: Helm: install, then upgrade the shelf chart. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
keep_ns release
command -v helm >/dev/null 2>&1 || die "helm is not installed: see https://helm.sh/docs/intro/install/"
helm uninstall shelf -n release >/dev/null 2>&1 || true
rm -f "$OUT/2.6-releases.txt"
say "Chart folder: $LAB_DIR/files/charts/bookstore-web (run helm from the lab folder)"
