# Task 6.1: Fix: ImagePullBackOff

This folder is one step of the Killercoda lab. Below is the page the learner sees.

## Files in this folder

| File | What it does |
|---|---|
| `background.sh` | Runs when the learner reaches this step: builds the starting state. |
| `foreground.sh` | Runs in the learner's terminal: waits until setup is done, then says Ready. |
| `text.md` | The task page shown on Killercoda (task, hints, solution). |
| `verify.sh` | Runs when the learner clicks Check. Passes only if every check is green. |

---

# Task 6.1: Fix: ImagePullBackOff

**The apartment picture.** The building manager ordered furniture from a **catalogue number that doesn't exist** (a typo in the image name). The delivery keeps failing, so the flat stays empty.

**Goal time: 6 minutes.**

## Task

Namespace: `fix`

The Deployment `catalog` has no running Pods.

1. Write the status shown for its Pods (the STATUS column) into `~/ckad-lab-out/6.1-status.txt`.
2. Fix the Deployment so both replicas are Ready. It is meant to run nginx `1.27-alpine`.

When you are done, click **Check**. To see exactly which parts pass, run this:

```plain
ckad-check 6.1
```

<details><summary>Hints</summary>

1. `kubectl get pods -n fix` shows `ErrImagePull` or `ImagePullBackOff`. Either is a correct answer.
2. `kubectl describe pod` shows the exact image it tried to pull. Look closely at the spelling.
3. `kubectl set image deploy/catalog CONTAINER=IMAGE -n fix`. The container name is in the Deployment.

</details>

<details><summary>Solution (try first!)</summary>


**Step 1.** Look at the status and the exact error.

```plain
kubectl -n fix get pods -l app=catalog
kubectl -n fix get pods -l app=catalog --no-headers | awk '{print $3}' | head -1 > ~/ckad-lab-out/6.1-status.txt
kubectl -n fix describe pod -l app=catalog | grep -A2 -i 'failed' | head -6
```

**Step 2.** The image tag is misspelled (`alpne`). Fix it.

```plain
kubectl -n fix set image deploy/catalog nginx=nginx:1.27-alpine
kubectl -n fix rollout status deploy/catalog
```

</details>
