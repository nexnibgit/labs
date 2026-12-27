# Task 2.1: Roll back a broken update

This folder is one step of the Killercoda lab. Below is the page the learner sees.

## Files in this folder

| File | What it does |
|---|---|
| `background.sh` | Runs when the learner reaches this step: builds the starting state. |
| `foreground.sh` | Runs in the learner's terminal: waits until setup is done, then says Ready. |
| `text.md` | The task page shown on Killercoda (task, hints, solution). |
| `verify.sh` | Runs when the learner clicks Check. Passes only if every check is green. |

---

# Task 2.1: Roll back a broken update

**The apartment picture.** A **Deployment** is the **building manager** who keeps N identical apartments rented. Each change to the floor plan is a numbered revision, and the manager can go back to an older plan.

**Goal time: 6 minutes.**

## Task

Namespace: `release`

The Deployment `web` was just updated and its new Pods don't start.

1. Roll `web` back to the previous working revision.
2. Write the revision number that is live after your rollback into `~/ckad-lab-out/2.1-revision.txt` (just the number).
3. Change the update strategy so that during an update at most **1** extra Pod is created and **0** Pods are unavailable.
4. Scale `web` to **4** replicas.

When you are done, click **Check**. To see exactly which parts pass, run this:

```plain
ckad-check 2.1
```

<details><summary>Hints</summary>

1. `kubectl rollout history deploy/web -n release` lists revisions; `--revision=N` shows one in detail.
2. `kubectl rollout undo deploy/web -n release` goes back one revision. Note: the rollback gets a NEW revision number.
3. The live revision is the annotation `deployment.kubernetes.io/revision` on the Deployment (`kubectl describe` shows it too).
4. Strategy: `spec.strategy.rollingUpdate.maxSurge` and `maxUnavailable`. `kubectl patch` or `kubectl edit` both work.

</details>

<details><summary>Solution (try first!)</summary>


**Step 1.** Look at the history, then go back one revision.

```plain
kubectl -n release rollout history deploy/web
kubectl -n release rollout undo deploy/web
kubectl -n release rollout status deploy/web
```

**Step 2.** Write the live revision number (it is a new number, not the old one).

```plain
kubectl -n release get deploy web -o jsonpath='{.metadata.annotations.deployment\.kubernetes\.io/revision}' > ~/ckad-lab-out/2.1-revision.txt
cat ~/ckad-lab-out/2.1-revision.txt
```

**Step 3.** Set the strategy and scale.

```plain
kubectl -n release patch deploy web -p '{"spec":{"strategy":{"type":"RollingUpdate","rollingUpdate":{"maxSurge":1,"maxUnavailable":0}}}}'
kubectl -n release scale deploy web --replicas=4
```

</details>
