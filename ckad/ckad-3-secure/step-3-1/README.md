# Task 3.1: ConfigMap and Secret into the API Pod

This folder is one step of the Killercoda lab. Below is the page the learner sees.

## Files in this folder

| File | What it does |
|---|---|
| `background.sh` | Runs when the learner reaches this step: builds the starting state. |
| `foreground.sh` | Runs in the learner's terminal: waits until setup is done, then says Ready. |
| `text.md` | The task page shown on Killercoda (task, hints, solution). |
| `verify.sh` | Runs when the learner clicks Check. Passes only if every check is green. |

---

# Task 3.1: ConfigMap and Secret into the API Pod

**The apartment picture.** A **ConfigMap** is the **notice board** in the lobby: anyone can read it. A **Secret** is the **locked mailbox**: the same idea, for passwords. The Pod can read them as env vars or as files.

**Goal time: 6 minutes.**

## Task

Namespace: `secure`

1. Create a ConfigMap `store-config` with `STORE_NAME=NexNib Books` and `CURRENCY=USD`.
2. Create a Secret `db-cred` with `user=bookadmin` and `password=Sh3lf-2026`.
3. Create a Pod `api`, image `busybox:1.36`, command `sleep 3600`, that:
   - gets **all** keys of `store-config` as environment variables
   - gets the env var `DB_PASSWORD` from key `password` of `db-cred`
   - mounts the Secret `db-cred` as files at `/etc/db`, read-only

When you are done, click **Check**. To see exactly which parts pass, run this:

```plain
ckad-check 3.1
```

<details><summary>Hints</summary>

1. `kubectl create configmap store-config --from-literal=STORE_NAME='NexNib Books' --from-literal=CURRENCY=USD`
2. `kubectl create secret generic db-cred --from-literal=user=bookadmin --from-literal=password=Sh3lf-2026`
3. All keys at once: `envFrom: - configMapRef: {name: store-config}`. One key: `env: - name: DB_PASSWORD, valueFrom: secretKeyRef: {name: db-cred, key: password}`.
4. Volume: `secret: {secretName: db-cred}`, and the mount has `readOnly: true`.

</details>

<details><summary>Solution (try first!)</summary>


**Step 1.** Create the notice board and the locked mailbox.

```plain
kubectl -n secure create configmap store-config --from-literal=STORE_NAME='NexNib Books' --from-literal=CURRENCY=USD
kubectl -n secure create secret generic db-cred --from-literal=user=bookadmin --from-literal=password=Sh3lf-2026
```

**Step 2.** The Pod reads both.

```plain
kubectl apply -f - <<'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: api
  namespace: secure
spec:
  volumes:
  - name: db
    secret:
      secretName: db-cred
  containers:
  - name: api
    image: busybox:1.36
    command: ["sleep", "3600"]
    envFrom:
    - configMapRef:
        name: store-config
    env:
    - name: DB_PASSWORD
      valueFrom:
        secretKeyRef:
          name: db-cred
          key: password
    volumeMounts:
    - name: db
      mountPath: /etc/db
      readOnly: true
EOF
```

**Step 3.** Prove it.

```plain
kubectl -n secure wait --for=condition=Ready pod/api --timeout=60s
kubectl -n secure exec api -- sh -c 'echo $STORE_NAME $CURRENCY $DB_PASSWORD; cat /etc/db/user'
```

</details>
