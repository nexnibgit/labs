#!/usr/bin/env bash
# Setup for task 1.1: Build the web image and run it. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
keep_ns build
kubectl -n build delete pod web --ignore-not-found --wait=false >/dev/null
mkdir -p "$OUT/1.1"; rm -f "$OUT/1.1/Dockerfile" "$OUT/1.1/web-1.0.tar"
cat > "$OUT/1.1/index.html" <<'EOF'
<html><body><h1>NexNib Books</h1><p>Every book you need, one shelf away.</p></body></html>
EOF
say "index.html is in $OUT/1.1"
