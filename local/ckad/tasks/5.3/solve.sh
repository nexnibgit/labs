#!/usr/bin/env bash
# Official solution for task 5.3: Events: why is the Pod Pending?. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
cd "$LAB_DIR"

# Step 1: Read the incident book.
kubectl -n observe describe pod big-order | tail -5
kubectl -n observe get events --field-selector involvedObject.name=big-order -o jsonpath='{.items[-1].reason}' > "$OUT"/5.3-reason.txt
cat "$OUT"/5.3-reason.txt

# Step 2: Re-create it with a sane request. In the exam: dump the YAML, change 200Gi to 128Mi in vim, kubectl replace --force -f.
kubectl -n observe get pod big-order -o yaml | sed 's/memory: 200Gi/memory: 128Mi/' | kubectl replace --force -f -
