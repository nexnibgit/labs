# Task 2.3: Blue-green: switch all traffic to green

This folder is one step of the Killercoda lab. Below is the page the learner sees.

## Files in this folder

| File | What it does |
|---|---|
| `background.sh` | Runs when the learner reaches this step: builds the starting state. |
| `foreground.sh` | Runs in the learner's terminal: waits until setup is done, then says Ready. |
| `text.md` | The task page shown on Killercoda (task, hints, solution). |
| `verify.sh` | Runs when the learner clicks Check. Passes only if every check is green. |

---

# Task 2.3: Blue-green: switch all traffic to green

**The apartment picture.** Two identical buildings, **blue** and **green**. The front desk (Service) forwards calls to one of them. Switching the desk's list is the whole release: instant, and just as instant to switch back.

**Goal time: 6 minutes.**

## Task

Namespace: `release`

Deployments `shop-blue` (label `color=blue`) and `shop-green` (label `color=green`) both run behind Service `shop`, which currently sends all traffic to blue.

1. Switch Service `shop` so that it sends all traffic to green, in one step.
2. Scale `shop-blue` to 0 replicas. Don't delete it (you may need to switch back).

When you are done, click **Check**. To see exactly which parts pass, run this:

```plain
ckad-check 2.3
```

<details><summary>Hints</summary>

1. Look at the Service's selector: `kubectl -n release get svc shop -o yaml`.
2. `kubectl patch svc shop -p '{"spec":{"selector":{"app":"shop","color":"green"}}}'` changes it in one step.
3. `kubectl scale deploy shop-blue --replicas=0`.

</details>

<details><summary>Solution (try first!)</summary>


**Step 1.** Point the front desk at green, then park blue at zero.

```plain
kubectl -n release patch svc shop -p '{"spec":{"selector":{"app":"shop","color":"green"}}}'
kubectl -n release scale deploy shop-blue --replicas=0
```

**Step 2.** Prove it: the endpoints are now the green Pods.

```plain
kubectl -n release get endpointslices -l kubernetes.io/service-name=shop
kubectl -n release get pods -l color=green -o wide
```

</details>
