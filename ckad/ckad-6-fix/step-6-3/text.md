# Task 6.3: Fix: OOMKilled

**The apartment picture.** The flat's **fuse is too small** for the tenant's appliances. Every time they switch everything on (the app needs about 150 Mi), the fuse blows (OOMKilled) and the flat restarts.

**Goal time: 6 minutes.**

## Task

Namespace: `fix`

The Pods of Deployment `indexer` keep restarting.

1. Write the reason for the last termination into `~/ckad-lab-out/6.3-reason.txt`.
2. The app needs about 150Mi of memory. Fix the Deployment: memory request `128Mi`, memory limit `256Mi`.

When you are done, click **Check**. To see exactly which parts pass, run this:

```plain
ckad-check 6.3
```{{exec}}

<details><summary>Hints</summary>

1. `kubectl describe pod -l app=indexer -n fix`: look for `Last State: Terminated, Reason: ...`.
2. jsonpath: `.status.containerStatuses[0].lastState.terminated.reason`
3. `kubectl set resources deploy/indexer --requests=memory=128Mi --limits=memory=256Mi -n fix`

</details>

<details><summary>Solution (try first!)</summary>


**Step 1.** Find the reason.

```plain
kubectl -n fix get pods -l app=indexer
kubectl -n fix get pod -l app=indexer -o jsonpath='{.items[0].status.containerStatuses[0].lastState.terminated.reason}' > ~/ckad-lab-out/6.3-reason.txt
cat ~/ckad-lab-out/6.3-reason.txt
```{{exec}}

**Step 2.** Give it a bigger fuse.

```plain
kubectl -n fix set resources deploy/indexer --requests=memory=128Mi --limits=memory=256Mi
kubectl -n fix rollout status deploy/indexer
```{{exec}}

</details>
