#!/usr/bin/env bash
# Setup for task 4.5: Default deny, then allow DNS. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
fresh_ns locked
