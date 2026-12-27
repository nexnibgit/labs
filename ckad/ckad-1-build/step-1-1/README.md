# Task 1.1: Build the web image and run it

This folder is one step of the Killercoda lab. Below is the page the learner sees.

## Files in this folder

| File | What it does |
|---|---|
| `background.sh` | Runs when the learner reaches this step: builds the starting state. |
| `foreground.sh` | Runs in the learner's terminal: waits until setup is done, then says Ready. |
| `text.md` | The task page shown on Killercoda (task, hints, solution). |
| `verify.sh` | Runs when the learner clicks Check. Passes only if every check is green. |

---

# Task 1.1: Build the web image and run it

**The apartment picture.** The image is the **floor plan** of an apartment. You draw the plan once (Dockerfile), print it (build), and the building can then make as many identical apartments (Pods) from it as it likes.

**Goal time: 6 minutes.**

## Task

Namespace: `build`

The folder `~/ckad-lab-out/1.1` contains a file `index.html` (the bookstore home page).

1. In that folder, write a `Dockerfile` that starts from `nginx:1.27-alpine` and copies `index.html` to `/usr/share/nginx/html/index.html`.
2. Build the image and tag it `bookstore/web:1.0`.
3. Save the image as a tar archive at `~/ckad-lab-out/1.1/web-1.0.tar`.
4. Import the image into the node's container runtime (containerd, namespace `k8s.io`).
5. Create a Pod named `web` in namespace `build` that runs `bookstore/web:1.0`, with the label `app=web` and image pull policy `IfNotPresent`.

When you are done, click **Check**. To see exactly which parts pass, run this:

```plain
ckad-check 1.1
```

<details><summary>Hints</summary>

1. Two lines are enough for the Dockerfile: `FROM ...` and `COPY ...`.
2. `podman build -t NAME:TAG .` builds from the Dockerfile in the current folder (the exam may give you `docker` instead: the flags are the same). Use the full name `docker.io/bookstore/web:1.0` so Kubernetes finds it under the short name.
3. `podman save -o FILE IMAGE` writes the tar. `ctr -n k8s.io images import FILE` puts it where the kubelet looks.
4. `kubectl run` has `--labels` and `--image-pull-policy` flags.
5. If the Pod shows `ErrImagePull`, the image was not imported, or the pull policy is `Always`.

</details>

<details><summary>Solution (try first!)</summary>


**Step 1.** Write the Dockerfile (the floor plan).

```plain
cd ~/ckad-lab-out/1.1
cat > Dockerfile <<'EOF'
FROM nginx:1.27-alpine
COPY index.html /usr/share/nginx/html/index.html
EOF
```

**Step 2.** Build it with podman, save it as a tar, and import it into containerd.

```plain
podman build -t docker.io/bookstore/web:1.0 .
podman save -o web-1.0.tar docker.io/bookstore/web:1.0
ctr -n k8s.io images import web-1.0.tar
```

**Step 3.** Run the Pod.

```plain
kubectl -n build run web --image=bookstore/web:1.0 --image-pull-policy=IfNotPresent --labels=app=web
```

**Step 4.** Prove it: the page from inside the Pod should say NexNib Books.

```plain
kubectl -n build wait --for=condition=Ready pod/web --timeout=60s
kubectl -n build exec web -- wget -qO- localhost
```

</details>
