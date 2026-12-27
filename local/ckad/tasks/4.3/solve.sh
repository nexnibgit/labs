#!/usr/bin/env bash
# Official solution for task 4.3: Ingress: one gate, two paths. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
cd "$LAB_DIR"

# Step 1: One imperative line (the  makes it Prefix).
kubectl -n net create ingress bookstore --class=nginx \
  --rule='books.local/api*=books-api:80' \
  --rule='books.local/*=books-web:80'

# Step 2: Prove it.
kubectl -n net describe ingress bookstore
