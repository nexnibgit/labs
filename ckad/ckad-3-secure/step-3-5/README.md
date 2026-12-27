# Task 3.5: Quota and default limits for a team

This folder is one step of the Killercoda lab. Below is the page the learner sees.

## Files in this folder

| File | What it does |
|---|---|
| `background.sh` | Runs when the learner reaches this step: builds the starting state. |
| `foreground.sh` | Runs in the learner's terminal: waits until setup is done, then says Ready. |
| `text.md` | The task page shown on Killercoda (task, hints, solution). |
| `verify.sh` | Runs when the learner clicks Check. Passes only if every check is green. |

---

# Task 3.5: Quota and default limits for a team

**The apartment picture.** A namespace is a **building wing**. A **ResourceQuota** is the wing's **total budget** (at most 5 flats, this much power in total). A **LimitRange** is the **default fuse** fitted to any flat that arrives without one.

**Goal time: 6 minutes.**

## Task

Namespace: `team-books` (already created)

1. Create a ResourceQuota `books-quota`: at most `5` pods, `requests.cpu=1`, `requests.memory=1Gi`, `limits.cpu=2`, `limits.memory=2Gi`.
2. Create a LimitRange `books-limits` for containers: default limit cpu `200m` memory `256Mi`, default request cpu `100m` memory `128Mi`.
3. Create a Pod `tester`, image `nginx:1.27-alpine`, with **no** resources in its YAML. It must be admitted and get the defaults.

When you are done, click **Check**. To see exactly which parts pass, run this:

```plain
ckad-check 3.5
```

<details><summary>Hints</summary>

1. `kubectl create quota books-quota --hard=pods=5,requests.cpu=1,requests.memory=1Gi,limits.cpu=2,limits.memory=2Gi -n team-books`
2. There's no `kubectl create limitrange`: copy the example from the docs page "Limit Ranges" (`type: Container`, `default:`, `defaultRequest:`).
3. Order matters: with a quota on cpu/memory, a Pod without resources is rejected unless the LimitRange exists first.
4. `kubectl describe quota -n team-books` shows Used vs Hard.

</details>

<details><summary>Solution (try first!)</summary>


**Step 1.** Budget for the wing, then the default fuse.

```plain
kubectl -n team-books create quota books-quota --hard=pods=5,requests.cpu=1,requests.memory=1Gi,limits.cpu=2,limits.memory=2Gi
kubectl apply -f - <<'EOF'
apiVersion: v1
kind: LimitRange
metadata:
  name: books-limits
  namespace: team-books
spec:
  limits:
  - type: Container
    default:
      cpu: 200m
      memory: 256Mi
    defaultRequest:
      cpu: 100m
      memory: 128Mi
EOF
```

**Step 2.** A Pod with no resources now gets the defaults.

```plain
kubectl -n team-books run tester --image=nginx:1.27-alpine
kubectl -n team-books get pod tester -o jsonpath='{.spec.containers[0].resources}'; echo
kubectl -n team-books describe quota books-quota
```

</details>
