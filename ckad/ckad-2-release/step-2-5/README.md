# Task 2.5: Nightly CronJob, then run it now

This folder is one step of the Killercoda lab. Below is the page the learner sees.

## Files in this folder

| File | What it does |
|---|---|
| `background.sh` | Runs when the learner reaches this step: builds the starting state. |
| `foreground.sh` | Runs in the learner's terminal: waits until setup is done, then says Ready. |
| `text.md` | The task page shown on Killercoda (task, hints, solution). |
| `verify.sh` | Runs when the learner clicks Check. Passes only if every check is green. |

---

# Task 2.5: Nightly CronJob, then run it now

**The apartment picture.** A **CronJob** is the **cleaning rota** pinned in the lobby: "every night at 02:30, someone cleans". Each night it sends a new one-off Job.

**Goal time: 6 minutes.**

## Task

Namespace: `release`

1. Create a CronJob named `nightly-report` that runs every day at **02:30**: image `busybox:1.36`, command `date; echo sales report done`.
   Keep **3** successful and **1** failed Job in history, never let two runs overlap, and restart failed containers in place (`OnFailure`).
2. Don't wait for tonight: create a Job named `report-now` from this CronJob, so it runs right away.

When you are done, click **Check**. To see exactly which parts pass, run this:

```plain
ckad-check 2.5
```

<details><summary>Hints</summary>

1. `kubectl create cronjob nightly-report --image=busybox:1.36 --schedule='30 2 * * *' --dry-run=client -o yaml -- sh -c 'date; echo sales report done'`
2. Add `successfulJobsHistoryLimit`, `failedJobsHistoryLimit` and `concurrencyPolicy: Forbid` under the CronJob's `spec:`.
3. `kubectl create job report-now --from=cronjob/nightly-report`
4. Cron format: minute hour day-of-month month day-of-week.

</details>

<details><summary>Solution (try first!)</summary>


**Step 1.** Create the CronJob with every field in one go.

```plain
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

```plain
kubectl -n release create job report-now --from=cronjob/nightly-report
kubectl -n release wait --for=condition=complete job/report-now --timeout=60s
kubectl -n release logs job/report-now
```

</details>
