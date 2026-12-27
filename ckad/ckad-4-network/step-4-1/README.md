# Task 4.1: ClusterIP Service for the API

This folder is one step of the Killercoda lab. Below is the page the learner sees.

## Files in this folder

| File | What it does |
|---|---|
| `background.sh` | Runs when the learner reaches this step: builds the starting state. |
| `foreground.sh` | Runs in the learner's terminal: waits until setup is done, then says Ready. |
| `text.md` | The task page shown on Killercoda (task, hints, solution). |
| `verify.sh` | Runs when the learner clicks Check. Passes only if every check is green. |

---

# Task 4.1: ClusterIP Service for the API

**The apartment picture.** Apartments come and go, and each new one gets a new address (Pod IP). The **Service** is the **front desk with one fixed phone number**: callers dial the desk, and the desk forwards the call to any apartment with the right label.

**Goal time: 6 minutes.**

## Task

Namespace: `net`

The Deployment `api` (label `app=api`) answers HTTP on container port `5678`.

1. Expose it as a Service named `api`, type `ClusterIP`, on port `80`, forwarding to port `5678`.
2. From a temporary `busybox:1.36` Pod in the same namespace, request `http://api` and save the answer into `~/ckad-lab-out/4.1-curl.txt`.

When you are done, click **Check**. To see exactly which parts pass, run this:

```plain
ckad-check 4.1
```

<details><summary>Hints</summary>

1. `kubectl expose deploy api --name=api --port=80 --target-port=5678 -n net`
2. One-shot Pod: `kubectl run tmp --rm -i --restart=Never --image=busybox:1.36 -n net -- wget -qO- http://api`
3. Redirect with `> ~/ckad-lab-out/4.1-curl.txt` at the end of that line (it runs on your computer).
4. `kubectl get endpointslices -n net` shows the Pod IPs behind the Service. Empty = selector or port problem.

</details>

<details><summary>Solution (try first!)</summary>


**Step 1.** Give the API a front desk.

```plain
kubectl -n net expose deploy api --name=api --port=80 --target-port=5678
```

**Step 2.** Call the desk from inside the cluster and save the answer.

```plain
kubectl -n net run tmp --rm -i --restart=Never --image=busybox:1.36 -- wget -qO- http://api > ~/ckad-lab-out/4.1-curl.txt
cat ~/ckad-lab-out/4.1-curl.txt
```

</details>
