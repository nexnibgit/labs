# Task 5.3: Events: why is the Pod Pending?

This folder is one step of the Killercoda lab. Below is the page the learner sees.

## Files in this folder

| File | What it does |
|---|---|
| `background.sh` | Runs when the learner reaches this step: builds the starting state. |
| `foreground.sh` | Runs in the learner's terminal: waits until setup is done, then says Ready. |
| `text.md` | The task page shown on Killercoda (task, hints, solution). |
| `verify.sh` | Runs when the learner clicks Check. Passes only if every check is green. |

---

# Task 5.3: Events: why is the Pod Pending?

**The apartment picture.** **Events** are the **building's incident book**. When a flat can't be placed, the scheduler writes why: "no floor has 200 Gi of power free".

**Goal time: 6 minutes.**

## Task

Namespace: `observe`

Pod `big-order` stays `Pending`.

1. Find out why. Write the **reason** of the warning event (one word, as shown in the REASON column) into `~/ckad-lab-out/5.3-reason.txt`.
2. Fix it: re-create `big-order` (same name and image) with requests of `100m` CPU and `128Mi` memory so it runs.

When you are done, click **Check**. To see exactly which parts pass, run this:

```plain
ckad-check 5.3
```

<details><summary>Hints</summary>

1. `kubectl describe pod big-order -n observe` (look at Events at the bottom), or `kubectl get events -n observe --field-selector involvedObject.name=big-order`.
2. Most Pod fields can't be edited in place. `kubectl get pod big-order -o yaml > p.yaml`, edit, then `kubectl replace --force -f p.yaml`.

</details>

<details><summary>Solution (try first!)</summary>


**Step 1.** Read the incident book.

```plain
kubectl -n observe describe pod big-order | tail -5
kubectl -n observe get events --field-selector involvedObject.name=big-order -o jsonpath='{.items[-1].reason}' > ~/ckad-lab-out/5.3-reason.txt
cat ~/ckad-lab-out/5.3-reason.txt
```

**Step 2.** Re-create it with a sane request. In the exam: dump the YAML, change `200Gi` to `128Mi` in vim, `kubectl replace --force -f`.

```plain
kubectl -n observe get pod big-order -o yaml | sed 's/memory: 200Gi/memory: 128Mi/' | kubectl replace --force -f -
```

</details>
