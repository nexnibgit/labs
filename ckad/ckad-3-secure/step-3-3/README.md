# Task 3.3: A locked-down nginx Pod

This folder is one step of the Killercoda lab. Below is the page the learner sees.

## Files in this folder

| File | What it does |
|---|---|
| `background.sh` | Runs when the learner reaches this step: builds the starting state. |
| `foreground.sh` | Runs in the learner's terminal: waits until setup is done, then says Ready. |
| `text.md` | The task page shown on Killercoda (task, hints, solution). |
| `verify.sh` | Runs when the learner clicks Check. Passes only if every check is green. |

---

# Task 3.3: A locked-down nginx Pod

**The apartment picture.** The **securityContext** is the **house rules** for an apartment: no master key (not root), no climbing to the landlord's floor (no privilege escalation), the walls can't be repainted (read-only filesystem), and the tool box is taken away (drop ALL capabilities).

**Goal time: 6 minutes.**

## Task

Namespace: `secure`

Create a Pod `safe-web`, image `nginxinc/nginx-unprivileged:1.27-alpine`, with:

- Pod level: run as user `101`, and refuse to run as root (`runAsNonRoot`)
- Container level: no privilege escalation, read-only root filesystem, drop **ALL** capabilities
- an `emptyDir` mounted at `/tmp` (nginx needs one writable folder)

The Pod must be `Running`.

When you are done, click **Check**. To see exactly which parts pass, run this:

```plain
ckad-check 3.3
```

<details><summary>Hints</summary>

1. `runAsUser` and `runAsNonRoot` can go in `spec.securityContext`. `allowPrivilegeEscalation`, `readOnlyRootFilesystem` and `capabilities` only exist in the container's `securityContext`.
2. `capabilities: {drop: ["ALL"]}`
3. Without the `/tmp` volume, nginx crashes with "Read-only file system". Check with `kubectl logs safe-web`.

</details>

<details><summary>Solution (try first!)</summary>


**Step 1.** House rules at both levels, plus one writable folder.

```plain
kubectl apply -f - <<'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: safe-web
  namespace: secure
spec:
  securityContext:
    runAsUser: 101
    runAsNonRoot: true
  volumes:
  - name: tmp
    emptyDir: {}
  containers:
  - name: web
    image: nginxinc/nginx-unprivileged:1.27-alpine
    securityContext:
      allowPrivilegeEscalation: false
      readOnlyRootFilesystem: true
      capabilities:
        drop: ["ALL"]
    volumeMounts:
    - name: tmp
      mountPath: /tmp
EOF
```

**Step 2.** Prove it.

```plain
kubectl -n secure wait --for=condition=Ready pod/safe-web --timeout=60s
kubectl -n secure exec safe-web -- id
```

</details>
