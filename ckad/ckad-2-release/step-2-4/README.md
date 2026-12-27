# Task 2.4: One-off Job: count the books

This folder is one step of the Killercoda lab. Below is the page the learner sees.

## Files in this folder

| File | What it does |
|---|---|
| `background.sh` | Runs when the learner reaches this step: builds the starting state. |
| `foreground.sh` | Runs in the learner's terminal: waits until setup is done, then says Ready. |
| `text.md` | The task page shown on Killercoda (task, hints, solution). |
| `verify.sh` | Runs when the learner clicks Check. Passes only if every check is green. |

---

# Task 2.4: One-off Job: count the books

**The apartment picture.** A **Job** is a **one-off repair visit**: the worker comes, does the job, and leaves. The building notes it as done (Completed) instead of restarting it forever.

**Goal time: 6 minutes.**

## Task

Namespace: `release`

Create a Job named `count-books`:

- image `busybox:1.36`, command `echo counted 42 books`
- it must complete **3** times, running at most **2** Pods at the same time
- give up after **2** retries (backoffLimit), and kill it if it runs longer than **60** seconds
- Pods must never be restarted in place (restartPolicy `Never`)

When you are done, click **Check**. To see exactly which parts pass, run this:

```plain
ckad-check 2.4
```

<details><summary>Hints</summary>

1. `kubectl create job count-books --image=busybox:1.36 --dry-run=client -o yaml -- sh -c 'echo counted 42 books' > job.yaml`
2. Add under the Job's `spec:` (not the Pod's): `completions`, `parallelism`, `backoffLimit`, `activeDeadlineSeconds`.
3. `restartPolicy` lives in the Pod template spec.

</details>

<details><summary>Solution (try first!)</summary>


**Step 1.** Job-level fields go under the Job's spec; restartPolicy goes in the Pod template.

```plain
kubectl apply -f - <<'EOF'
apiVersion: batch/v1
kind: Job
metadata:
  name: count-books
  namespace: release
spec:
  completions: 3
  parallelism: 2
  backoffLimit: 2
  activeDeadlineSeconds: 60
  template:
    spec:
      restartPolicy: Never
      containers:
      - name: count
        image: busybox:1.36
        command: ["sh", "-c", "echo counted 42 books"]
EOF
```

**Step 2.** Prove it.

```plain
kubectl -n release wait --for=condition=complete job/count-books --timeout=90s
kubectl -n release logs job/count-books
```

</details>
