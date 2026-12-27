# Task 1.3: Init container prepares the home page

This folder is one step of the Killercoda lab. Below is the page the learner sees.

## Files in this folder

| File | What it does |
|---|---|
| `background.sh` | Runs when the learner reaches this step: builds the starting state. |
| `foreground.sh` | Runs in the learner's terminal: waits until setup is done, then says Ready. |
| `text.md` | The task page shown on Killercoda (task, hints, solution). |
| `verify.sh` | Runs when the learner clicks Check. Passes only if every check is green. |

---

# Task 1.3: Init container prepares the home page

**The apartment picture.** An **init container** is the cleaner who gets the apartment ready before the tenant moves in. It must finish its job and leave; only then do the normal rooms start.

**Goal time: 6 minutes.**

## Task

Namespace: `build`

Create a Pod named `welcome`:

- An init container named `prepare`, image `busybox:1.36`, writes the text `Welcome to NexNib Books` into `/work/index.html`.
- A container named `web`, image `nginx:1.27-alpine`.
- An `emptyDir` volume named `site` is mounted at `/work` in `prepare` and at `/usr/share/nginx/html` in `web`.

Requests to the Pod on port 80 must return `Welcome to NexNib Books`.

When you are done, click **Check**. To see exactly which parts pass, run this:

```plain
ckad-check 1.3
```

<details><summary>Hints</summary>

1. `initContainers:` is a list next to `containers:`, with the same fields.
2. The init command: `["sh", "-c", "echo 'Welcome to NexNib Books' > /work/index.html"]`.
3. Same volume, different mountPath in each container: that is how the file appears where nginx looks for it.
4. Check: `kubectl -n build exec welcome -c web -- wget -qO- localhost`.

</details>

<details><summary>Solution (try first!)</summary>


**Step 1.** The init container writes the file into the shared volume; nginx serves it.

```plain
kubectl apply -f - <<'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: welcome
  namespace: build
spec:
  volumes:
  - name: site
    emptyDir: {}
  initContainers:
  - name: prepare
    image: busybox:1.36
    command: ["sh", "-c", "echo 'Welcome to NexNib Books' > /work/index.html"]
    volumeMounts:
    - name: site
      mountPath: /work
  containers:
  - name: web
    image: nginx:1.27-alpine
    volumeMounts:
    - name: site
      mountPath: /usr/share/nginx/html
EOF
```

**Step 2.** Prove it.

```plain
kubectl -n build wait --for=condition=Ready pod/welcome --timeout=60s
kubectl -n build exec welcome -c web -- wget -qO- localhost
```

</details>
