# Task 6.4: Fix: a Service with no endpoints

This folder is one step of the Killercoda lab. Below is the page the learner sees.

## Files in this folder

| File | What it does |
|---|---|
| `background.sh` | Runs when the learner reaches this step: builds the starting state. |
| `foreground.sh` | Runs in the learner's terminal: waits until setup is done, then says Ready. |
| `text.md` | The task page shown on Killercoda (task, hints, solution). |
| `verify.sh` | Runs when the learner clicks Check. Passes only if every check is green. |

---

# Task 6.4: Fix: a Service with no endpoints

**The apartment picture.** The front desk has the **wrong name on its list** (selector) and the **wrong room number** (targetPort). Calls come in, but the desk can't find anyone to forward them to.

**Goal time: 6 minutes.**

## Task

Namespace: `fix`

`wget -qO- http://orders` from inside the namespace fails. The Deployment `orders` is fine and must **not** be changed.

Fix the Service `orders` so that the request returns `orders ok`.

When you are done, click **Check**. To see exactly which parts pass, run this:

```plain
ckad-check 6.4
```

<details><summary>Hints</summary>

1. `kubectl get endpointslices -n fix -l kubernetes.io/service-name=orders`: no addresses means the selector matches no Pods.
2. Compare `kubectl get svc orders -o yaml` (selector, targetPort) with `kubectl get pods --show-labels` and the container port.
3. There are two mistakes.
4. Test: `kubectl -n fix run t --rm -i --restart=Never --image=busybox:1.36 -- wget -qO- -T 3 http://orders`

</details>

<details><summary>Solution (try first!)</summary>


**Step 1.** Compare what the desk looks for with what the Pods are.

```plain
kubectl -n fix get svc orders -o jsonpath='{.spec.selector} {.spec.ports}'; echo
kubectl -n fix get pods -l app=orders-api --show-labels
kubectl -n fix get deploy orders -o jsonpath='{.spec.template.spec.containers[0].ports}'; echo
```

**Step 2.** Fix both the selector and the target port.

```plain
kubectl -n fix patch svc orders --type=json -p '[
  {"op":"replace","path":"/spec/selector","value":{"app":"orders-api"}},
  {"op":"replace","path":"/spec/ports/0/targetPort","value":5678}]'
```

**Step 3.** Prove it.

```plain
kubectl -n fix run t --rm -i --restart=Never --image=busybox:1.36 -- wget -qO- -T 3 http://orders
```

</details>
