# Task 2.2: Canary: send 1 in 4 requests to v2

This folder is one step of the Killercoda lab. Below is the page the learner sees.

## Files in this folder

| File | What it does |
|---|---|
| `background.sh` | Runs when the learner reaches this step: builds the starting state. |
| `foreground.sh` | Runs in the learner's terminal: waits until setup is done, then says Ready. |
| `text.md` | The task page shown on Killercoda (task, hints, solution). |
| `verify.sh` | Runs when the learner clicks Check. Passes only if every check is green. |

---

# Task 2.2: Canary: send 1 in 4 requests to v2

**The apartment picture.** The **Service** is the **front desk with one phone number**. It sends each call to any apartment wearing its label. Add one new apartment with the same label, and it gets a share of the calls: that is a canary.

**Goal time: 6 minutes.**

## Task

Namespace: `release`

Deployment `api-v1` (3 replicas, labels `app=api,version=v1`) sits behind Service `api` (selector `app=api`).

Create a Deployment `api-v2` with **1** replica, image `hashicorp/http-echo:1.0`, args `-listen=:5678` and `-text=v2`, and Pod labels `app=api` and `version=v2`, so that the Service sends about 1 in 4 requests to v2.

Don't change the Service or `api-v1`.

When you are done, click **Check**. To see exactly which parts pass, run this:

```plain
ckad-check 2.2
```

<details><summary>Hints</summary>

1. Copy `api-v1`: `kubectl -n release get deploy api-v1 -o yaml > v2.yaml`, then change the name, replicas, labels and text. Delete the `status:`, `uid`, `resourceVersion` and `creationTimestamp` lines.
2. The Deployment's `selector.matchLabels` must match its own template labels: use `app: api` and `version: v2` in both.
3. 3 v1 Pods + 1 v2 Pod = 4 endpoints, so v2 gets about 25%.

</details>

<details><summary>Solution (try first!)</summary>


**Step 1.** Create v2 with the shared `app=api` label and its own `version=v2` label.

```plain
kubectl apply -f - <<'EOF'
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-v2
  namespace: release
spec:
  replicas: 1
  selector:
    matchLabels: {app: api, version: v2}
  template:
    metadata:
      labels: {app: api, version: v2}
    spec:
      containers:
      - name: echo
        image: hashicorp/http-echo:1.0
        args: ["-listen=:5678", "-text=v2"]
        ports:
        - containerPort: 5678
EOF
```

**Step 2.** Prove it: about 1 in 4 answers says v2.

```plain
kubectl -n release rollout status deploy/api-v2
kubectl -n release run t --rm -i --restart=Never --image=busybox:1.36 -- sh -c 'for i in 1 2 3 4 5 6 7 8; do wget -qO- api; done'
```

</details>
