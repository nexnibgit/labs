#!/usr/bin/env bash
# Official solution for task 2.5: Nightly CronJob, then run it now. Generated; run through ./lab.sh.
set -uo pipefail
LAB_DIR="${LAB_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"; export LAB_DIR
source "$LAB_DIR/lib.sh"
cd "$LAB_DIR"

# Step 1: Create the CronJob with every field in one go.
kubectl apply -f - <<'EOF'
apiVersion: batch/v1
kind: CronJob
metadata:
  name: nightly-report
  namespace: release
spec:
  schedule: "30 2 * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  failedJobsHistoryLimit: 1
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: report
            image: busybox:1.36
            command: ["sh", "-c", "date; echo sales report done"]
EOF

# Step 2: Run it now.
kubectl -n release create job report-now --from=cronjob/nightly-report
kubectl -n release wait --for=condition=complete job/report-now --timeout=60s
kubectl -n release logs job/report-now
