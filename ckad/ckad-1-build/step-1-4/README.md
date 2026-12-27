# Task 1.4: Persistent storage for Redis

This folder is one step of the Killercoda lab. Below is the page the learner sees.

## Files in this folder

| File | What it does |
|---|---|
| `background.sh` | Runs when the learner reaches this step: builds the starting state. |
| `foreground.sh` | Runs in the learner's terminal: waits until setup is done, then says Ready. |
| `text.md` | The task page shown on Killercoda (task, hints, solution). |
| `verify.sh` | Runs when the learner clicks Check. Passes only if every check is green. |

---

# Task 1.4: Persistent storage for Redis

**The apartment picture.** A **PersistentVolumeClaim** is a request to rent a **storage unit** in the basement. The apartment can be knocked down and rebuilt; the storage unit and what is in it stay.

**Goal time: 6 minutes.**

## Task

Namespace: `build`

1. Create a PersistentVolumeClaim named `books-data`: `1Gi`, access mode `ReadWriteOnce`, storage class `standard`.
2. Create a Pod named `redis`, image `redis:7-alpine`, that mounts this claim at `/data`.

The claim must end up `Bound` and the Pod `Running`.

When you are done, click **Check**. To see exactly which parts pass, run this:

```plain
ckad-check 1.4
```

<details><summary>Hints</summary>

1. There is no `kubectl create pvc`. Copy the PVC example from the docs page "Persistent Volumes" (search: *persistentvolumeclaim*).
2. In the Pod: `volumes: - name: data, persistentVolumeClaim: {claimName: books-data}` and a `volumeMount` at `/data`.
3. The `standard` class here uses `WaitForFirstConsumer`: the claim stays `Pending` until a Pod uses it. That is normal.

</details>

<details><summary>Solution (try first!)</summary>


**Step 1.** Rent the storage unit (PVC), then mount it in the Pod.

```plain
kubectl apply -f - <<'EOF'
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: books-data
  namespace: build
spec:
  accessModes: ["ReadWriteOnce"]
  storageClassName: standard
  resources:
    requests:
      storage: 1Gi
---
apiVersion: v1
kind: Pod
metadata:
  name: redis
  namespace: build
spec:
  volumes:
  - name: data
    persistentVolumeClaim:
      claimName: books-data
  containers:
  - name: redis
    image: redis:7-alpine
    volumeMounts:
    - name: data
      mountPath: /data
EOF
```

**Step 2.** Prove it.

```plain
kubectl -n build get pvc books-data
kubectl -n build wait --for=condition=Ready pod/redis --timeout=90s
```

</details>
