# Solution for task 2.5: Nightly CronJob, then run it now

**Step 1.** Create the CronJob with every field in one go.

```bash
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
```

**Step 2.** Run it now.

```bash
kubectl -n release create job report-now --from=cronjob/nightly-report
kubectl -n release wait --for=condition=complete job/report-now --timeout=60s
kubectl -n release logs job/report-now
```

Then grade it: `./lab.sh check 2.5`. To practise again from scratch: `./lab.sh start 2.5`.
