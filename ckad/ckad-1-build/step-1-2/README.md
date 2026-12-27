# Task 1.2: Sidecar that ships the access log

This folder is one step of the Killercoda lab. Below is the page the learner sees.

## Files in this folder

| File | What it does |
|---|---|
| `background.sh` | Runs when the learner reaches this step: builds the starting state. |
| `foreground.sh` | Runs in the learner's terminal: waits until setup is done, then says Ready. |
| `text.md` | The task page shown on Killercoda (task, hints, solution). |
| `verify.sh` | Runs when the learner clicks Check. Passes only if every check is green. |

---

# Task 1.2: Sidecar that ships the access log

**The apartment picture.** A Pod is one **apartment**; its containers are **rooms** that share the same front door (IP) and can share a cupboard (volume). The `emptyDir` is a cupboard that is emptied when the apartment is handed back.

**Goal time: 6 minutes.**

## Task

Namespace: `build`

Create a Pod named `api-logger` with two containers that share an `emptyDir` volume named `logs`, mounted at `/var/log/app` in both:

- Container `api`, image `busybox:1.36`, runs:
  `while true; do echo "$(date) GET /books 200" >> /var/log/app/access.log; sleep 5; done`
- Container `log-shipper`, image `busybox:1.36`, runs:
  `tail -F /var/log/app/access.log`

`kubectl logs api-logger -c log-shipper` must show the `GET /books` lines.

When you are done, click **Check**. To see exactly which parts pass, run this:

```plain
ckad-check 1.2
```

<details><summary>Hints</summary>

1. Start from `kubectl run api-logger --image=busybox:1.36 --dry-run=client -o yaml > 1.2.yaml`, then add the second container and the volume in vim.
2. Both commands need a shell: `command: ["sh", "-c", "..."]`.
3. `volumes:` sits under `spec:`; each container lists `volumeMounts:` with the same `name: logs`.
4. Native sidecars (Kubernetes 1.29+) are also accepted: put `log-shipper` under `initContainers:` with `restartPolicy: Always`.

</details>

<details><summary>Solution (try first!)</summary>


**Step 1.** Write the Pod. Both containers mount the same `logs` cupboard.

```plain
kubectl apply -f - <<'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: api-logger
  namespace: build
spec:
  volumes:
  - name: logs
    emptyDir: {}
  containers:
  - name: api
    image: busybox:1.36
    command: ["sh", "-c", "while true; do echo \"$(date) GET /books 200\" >> /var/log/app/access.log; sleep 5; done"]
    volumeMounts:
    - name: logs
      mountPath: /var/log/app
  - name: log-shipper
    image: busybox:1.36
    command: ["sh", "-c", "tail -F /var/log/app/access.log"]
    volumeMounts:
    - name: logs
      mountPath: /var/log/app
EOF
```

**Step 2.** Prove it (wait about 10 seconds for the first lines).

```plain
kubectl -n build wait --for=condition=Ready pod/api-logger --timeout=60s
sleep 6; kubectl -n build logs api-logger -c log-shipper --tail=3
```

</details>
