# Task 6.2: Fix: CrashLoopBackOff

This folder is one step of the Killercoda lab. Below is the page the learner sees.

## Files in this folder

| File | What it does |
|---|---|
| `background.sh` | Runs when the learner reaches this step: builds the starting state. |
| `foreground.sh` | Runs in the learner's terminal: waits until setup is done, then says Ready. |
| `text.md` | The task page shown on Killercoda (task, hints, solution). |
| `verify.sh` | Runs when the learner clicks Check. Passes only if every check is green. |

---

# Task 6.2: Fix: CrashLoopBackOff

**The apartment picture.** The tenant moves in, **reads a missing note** (an env var), panics and leaves; the manager lets them back in, they leave again... The diary (logs) says exactly which note is missing.

**Goal time: 6 minutes.**

## Task

Namespace: `fix`

The Deployment `worker` is in `CrashLoopBackOff`. Find out why from its logs and fix it.
The queue it needs is at `redis://queue:6379`. The Pod must stay Running.

When you are done, click **Check**. To see exactly which parts pass, run this:

```plain
ckad-check 6.2
```

<details><summary>Hints</summary>

1. `kubectl logs deploy/worker -n fix` (add `--previous` if the current run has just started).
2. The log names an environment variable. `kubectl set env deploy/worker NAME=VALUE -n fix`.

</details>

<details><summary>Solution (try first!)</summary>


**Step 1.** The diary tells you what's missing.

```plain
kubectl -n fix get pods -l app=worker
kubectl -n fix logs deploy/worker
```

**Step 2.** Give it the missing note.

```plain
kubectl -n fix set env deploy/worker QUEUE_URL=redis://queue:6379
kubectl -n fix rollout status deploy/worker
kubectl -n fix logs deploy/worker
```

</details>
