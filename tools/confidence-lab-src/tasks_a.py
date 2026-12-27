# Stage 1-3 task definitions for the CKAD confidence lab.
# Each task: id, title, room (apartment picture), task (exam wording), hints, setup, steps [(text, code)], checks [(kind, label, bash)]
T = []

# ------------------------------------------------------------------ STAGE 1: BUILD
T.append(dict(
id="1.1", title="Build the web image and run it",
room="The image is the **floor plan** of an apartment. You draw the plan once (Dockerfile), print it (build), and the building can then make as many identical apartments (Pods) from it as it likes.",
task=r'''Namespace: `build`

The folder `~/ckad-lab-out/1.1` contains a file `index.html` (the bookstore home page).

1. In that folder, write a `Dockerfile` that starts from `nginx:1.27-alpine` and copies `index.html` to `/usr/share/nginx/html/index.html`.
2. Build the image and tag it `bookstore/web:1.0`.
3. Save the image as a tar archive at `~/ckad-lab-out/1.1/web-1.0.tar`.
4. Load the image into your kind cluster.
5. Create a Pod named `web` in namespace `build` that runs `bookstore/web:1.0`, with the label `app=web` and image pull policy `IfNotPresent`.''',
hints=[
"Two lines are enough for the Dockerfile: `FROM ...` and `COPY ...`.",
"`docker build -t NAME:TAG .` builds from the Dockerfile in the current folder. The real exam may give you `podman` instead: the flags are the same.",
"`docker save -o FILE IMAGE` writes the tar. `kind load docker-image IMAGE --name <cluster>` copies it into the kind nodes (kind can't pull images that only exist on your Mac).",
"`kubectl run` has `--labels` and `--image-pull-policy` flags.",
"If the Pod shows `ErrImagePull`, the image was not loaded into kind, or the pull policy is `Always`.",
],
setup=r'''keep_ns build
kubectl -n build delete pod web --ignore-not-found --wait=false >/dev/null
mkdir -p "$OUT/1.1"; rm -f "$OUT/1.1/Dockerfile" "$OUT/1.1/web-1.0.tar"
cat > "$OUT/1.1/index.html" <<'EOF'
<html><body><h1>NexNib Books</h1><p>Every book you need, one shelf away.</p></body></html>
EOF
say "index.html is in $OUT/1.1"''',
steps=[
("Write the Dockerfile (the floor plan).", r'''cd ~/ckad-lab-out/1.1
cat > Dockerfile <<'EOF'
FROM nginx:1.27-alpine
COPY index.html /usr/share/nginx/html/index.html
EOF'''),
("Build it, save it as a tar, and load it into kind. Replace `ckad` with your cluster name if it is different (`kind get clusters`).", r'''docker build -t bookstore/web:1.0 .
docker save -o web-1.0.tar bookstore/web:1.0
kind load docker-image bookstore/web:1.0 --name ckad'''),
("Run the Pod.", r'''kubectl -n build run web --image=bookstore/web:1.0 --image-pull-policy=IfNotPresent --labels=app=web'''),
("Prove it: the page from inside the Pod should say NexNib Books.", r'''kubectl -n build wait --for=condition=Ready pod/web --timeout=60s
kubectl -n build exec web -- wget -qO- localhost'''),
],
checks=[
("ok", "Dockerfile starts FROM nginx:1.27-alpine", r'''grep -qiE '^FROM +nginx:1.27-alpine' "$OUT/1.1/Dockerfile"'''),
("ok", "Dockerfile copies index.html", r'''grep -qiE '^(COPY|ADD) .*index.html' "$OUT/1.1/Dockerfile"'''),
("ok", "web-1.0.tar was saved", r'''[ -s "$OUT/1.1/web-1.0.tar" ]'''),
("ok", "Pod web uses bookstore/web:1.0", r'''[ "$(jp build 'pod web' '{.spec.containers[0].image}')" = "bookstore/web:1.0" ]'''),
("ok", "Pod web has label app=web", r'''[ "$(jp build 'pod web' '{.metadata.labels.app}')" = "web" ]'''),
("ok", "pull policy is IfNotPresent (or Never)", r'''p="$(jp build 'pod web' '{.spec.containers[0].imagePullPolicy}')"; [ "$p" = "IfNotPresent" ] || [ "$p" = "Never" ]'''),
("rt", "Pod web is Running", r'''[ "$(jp build 'pod web' '{.status.phase}')" = "Running" ]'''),
("rt", "the page says NexNib Books", r'''kubectl -n build exec web -- wget -qO- localhost | grep -q "NexNib Books"'''),
]))

T.append(dict(
id="1.2", title="Sidecar that ships the access log",
room="A Pod is one **apartment**; its containers are **rooms** that share the same front door (IP) and can share a cupboard (volume). The `emptyDir` is a cupboard that is emptied when the apartment is handed back.",
task=r'''Namespace: `build`

Create a Pod named `api-logger` with two containers that share an `emptyDir` volume named `logs`, mounted at `/var/log/app` in both:

- Container `api`, image `busybox:1.36`, runs:
  `while true; do echo "$(date) GET /books 200" >> /var/log/app/access.log; sleep 5; done`
- Container `log-shipper`, image `busybox:1.36`, runs:
  `tail -F /var/log/app/access.log`

`kubectl logs api-logger -c log-shipper` must show the `GET /books` lines.''',
hints=[
"Start from `kubectl run api-logger --image=busybox:1.36 --dry-run=client -o yaml > 1.2.yaml`, then add the second container and the volume in vim.",
"Both commands need a shell: `command: [\"sh\", \"-c\", \"...\"]`.",
"`volumes:` sits under `spec:`; each container lists `volumeMounts:` with the same `name: logs`.",
"Native sidecars (Kubernetes 1.29+) are also accepted: put `log-shipper` under `initContainers:` with `restartPolicy: Always`.",
],
setup=r'''keep_ns build
kubectl -n build delete pod api-logger --ignore-not-found --wait=true >/dev/null''',
steps=[
("Write the Pod. Both containers mount the same `logs` cupboard.", r'''kubectl apply -f - <<'EOF'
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
EOF'''),
("Prove it (wait about 10 seconds for the first lines).", r'''kubectl -n build wait --for=condition=Ready pod/api-logger --timeout=60s
sleep 6; kubectl -n build logs api-logger -c log-shipper --tail=3'''),
],
checks=[
("ok", "volume logs is an emptyDir", r'''[ -n "$(jp build 'pod api-logger' '{.spec.volumes[?(@.name=="logs")].emptyDir}')" ]'''),
("ok", "container api (busybox:1.36) mounts /var/log/app", r'''[ "$(jp build 'pod api-logger' '{.spec.containers[?(@.name=="api")].image}')" = "busybox:1.36" ] && has "$(jp build 'pod api-logger' '{.spec.containers[?(@.name=="api")].volumeMounts[*].mountPath}')" "/var/log/app"'''),
("ok", "container log-shipper mounts /var/log/app", r'''has "$(jp build 'pod api-logger' '{.spec.containers[?(@.name=="log-shipper")].volumeMounts[*].mountPath}{.spec.initContainers[?(@.name=="log-shipper")].volumeMounts[*].mountPath}')" "/var/log/app"'''),
("ok", "log-shipper runs tail on access.log", r'''has "$(jp build 'pod api-logger' '{.spec.containers[?(@.name=="log-shipper")].command}{.spec.containers[?(@.name=="log-shipper")].args}{.spec.initContainers[?(@.name=="log-shipper")].command}{.spec.initContainers[?(@.name=="log-shipper")].args}')" "access.log"'''),
("rt", "Pod is Running", r'''[ "$(jp build 'pod api-logger' '{.status.phase}')" = "Running" ]'''),
("rt", "log-shipper's logs show GET /books", r'''kubectl -n build logs api-logger -c log-shipper --tail=20 | grep -q "GET /books"'''),
]))

T.append(dict(
id="1.3", title="Init container prepares the home page",
room="An **init container** is the cleaner who gets the apartment ready before the tenant moves in. It must finish its job and leave; only then do the normal rooms start.",
task=r'''Namespace: `build`

Create a Pod named `welcome`:

- An init container named `prepare`, image `busybox:1.36`, writes the text `Welcome to NexNib Books` into `/work/index.html`.
- A container named `web`, image `nginx:1.27-alpine`.
- An `emptyDir` volume named `site` is mounted at `/work` in `prepare` and at `/usr/share/nginx/html` in `web`.

Requests to the Pod on port 80 must return `Welcome to NexNib Books`.''',
hints=[
"`initContainers:` is a list next to `containers:`, with the same fields.",
"The init command: `[\"sh\", \"-c\", \"echo 'Welcome to NexNib Books' > /work/index.html\"]`.",
"Same volume, different mountPath in each container: that is how the file appears where nginx looks for it.",
"Check: `kubectl -n build exec welcome -c web -- wget -qO- localhost`.",
],
setup=r'''keep_ns build
kubectl -n build delete pod welcome --ignore-not-found --wait=true >/dev/null''',
steps=[
("The init container writes the file into the shared volume; nginx serves it.", r'''kubectl apply -f - <<'EOF'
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
EOF'''),
("Prove it.", r'''kubectl -n build wait --for=condition=Ready pod/welcome --timeout=60s
kubectl -n build exec welcome -c web -- wget -qO- localhost'''),
],
checks=[
("ok", "init container prepare (busybox:1.36) mounts /work", r'''[ "$(jp build 'pod welcome' '{.spec.initContainers[?(@.name=="prepare")].image}')" = "busybox:1.36" ] && has "$(jp build 'pod welcome' '{.spec.initContainers[?(@.name=="prepare")].volumeMounts[*].mountPath}')" "/work"'''),
("ok", "container web (nginx:1.27-alpine) mounts /usr/share/nginx/html", r'''[ "$(jp build 'pod welcome' '{.spec.containers[?(@.name=="web")].image}')" = "nginx:1.27-alpine" ] && has "$(jp build 'pod welcome' '{.spec.containers[?(@.name=="web")].volumeMounts[*].mountPath}')" "/usr/share/nginx/html"'''),
("ok", "volume site is an emptyDir", r'''[ -n "$(jp build 'pod welcome' '{.spec.volumes[?(@.name=="site")].emptyDir}')" ]'''),
("rt", "Pod is Running", r'''[ "$(jp build 'pod welcome' '{.status.phase}')" = "Running" ]'''),
("rt", "port 80 returns the welcome text", r'''kubectl -n build exec welcome -c web -- wget -qO- localhost | grep -q "Welcome to NexNib Books"'''),
]))

T.append(dict(
id="1.4", title="Persistent storage for Redis",
room="A **PersistentVolumeClaim** is a request to rent a **storage unit** in the basement. The apartment can be knocked down and rebuilt; the storage unit and what is in it stay.",
task=r'''Namespace: `build`

1. Create a PersistentVolumeClaim named `books-data`: `1Gi`, access mode `ReadWriteOnce`, storage class `standard` (kind's default).
2. Create a Pod named `redis`, image `redis:7-alpine`, that mounts this claim at `/data`.

The claim must end up `Bound` and the Pod `Running`.''',
hints=[
"There is no `kubectl create pvc`. Copy the PVC example from the docs page \"Persistent Volumes\" (search: *persistentvolumeclaim*).",
"In the Pod: `volumes: - name: data, persistentVolumeClaim: {claimName: books-data}` and a `volumeMount` at `/data`.",
"kind's `standard` class uses `WaitForFirstConsumer`: the claim stays `Pending` until a Pod uses it. That is normal.",
],
setup=r'''keep_ns build
kubectl -n build delete pod redis --ignore-not-found --wait=true >/dev/null
kubectl -n build delete pvc books-data --ignore-not-found --wait=true >/dev/null''',
steps=[
("Rent the storage unit (PVC), then mount it in the Pod.", r'''kubectl apply -f - <<'EOF'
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
EOF'''),
("Prove it.", r'''kubectl -n build get pvc books-data
kubectl -n build wait --for=condition=Ready pod/redis --timeout=90s'''),
],
checks=[
("ok", "PVC books-data: 1Gi, ReadWriteOnce, standard", r'''[ "$(jp build 'pvc books-data' '{.spec.resources.requests.storage}|{.spec.accessModes[0]}|{.spec.storageClassName}')" = "1Gi|ReadWriteOnce|standard" ]'''),
("ok", "Pod redis uses redis:7-alpine and claim books-data", r'''[ "$(jp build 'pod redis' '{.spec.containers[0].image}')" = "redis:7-alpine" ] && [ "$(jp build 'pod redis' '{.spec.volumes[*].persistentVolumeClaim.claimName}')" = "books-data" ]'''),
("ok", "the claim is mounted at /data", r'''has "$(jp build 'pod redis' '{.spec.containers[0].volumeMounts[*].mountPath}')" "/data"'''),
("rt", "PVC is Bound", r'''[ "$(jp build 'pvc books-data' '{.status.phase}')" = "Bound" ]'''),
("rt", "Pod redis is Running", r'''[ "$(jp build 'pod redis' '{.status.phase}')" = "Running" ]'''),
]))

# ------------------------------------------------------------------ STAGE 2: RELEASE
T.append(dict(
id="2.1", title="Roll back a broken update",
room="A **Deployment** is the **building manager** who keeps N identical apartments rented. Each change to the floor plan is a numbered revision, and the manager can go back to an older plan.",
task=r'''Namespace: `release`

The Deployment `web` was just updated and its new Pods don't start.

1. Roll `web` back to the previous working revision.
2. Write the revision number that is live after your rollback into `~/ckad-lab-out/2.1-revision.txt` (just the number).
3. Change the update strategy so that during an update at most **1** extra Pod is created and **0** Pods are unavailable.
4. Scale `web` to **4** replicas.''',
hints=[
"`kubectl rollout history deploy/web -n release` lists revisions; `--revision=N` shows one in detail.",
"`kubectl rollout undo deploy/web -n release` goes back one revision. Note: the rollback gets a NEW revision number.",
"The live revision is the annotation `deployment.kubernetes.io/revision` on the Deployment (`kubectl describe` shows it too).",
"Strategy: `spec.strategy.rollingUpdate.maxSurge` and `maxUnavailable`. `kubectl patch` or `kubectl edit` both work.",
],
setup=r'''keep_ns release
kubectl -n release delete deploy web --ignore-not-found --wait=true >/dev/null
rm -f "$OUT/2.1-revision.txt"
kubectl -n release create deployment web --image=nginx:1.26-alpine --replicas=3 >/dev/null
kubectl -n release annotate deploy web kubernetes.io/change-cause="first release 1.26" >/dev/null
wait_deploy release web
kubectl -n release set image deploy/web nginx=nginx:1.27-alpine >/dev/null
kubectl -n release annotate deploy web kubernetes.io/change-cause="upgrade to 1.27" --overwrite >/dev/null
wait_deploy release web
kubectl -n release set image deploy/web nginx=nginx:1.27-alpne >/dev/null
kubectl -n release annotate deploy web kubernetes.io/change-cause="hotfix" --overwrite >/dev/null''',
steps=[
("Look at the history, then go back one revision.", r'''kubectl -n release rollout history deploy/web
kubectl -n release rollout undo deploy/web
kubectl -n release rollout status deploy/web'''),
("Write the live revision number (it is a new number, not the old one).", r'''kubectl -n release get deploy web -o jsonpath='{.metadata.annotations.deployment\.kubernetes\.io/revision}' > ~/ckad-lab-out/2.1-revision.txt
cat ~/ckad-lab-out/2.1-revision.txt'''),
("Set the strategy and scale.", r'''kubectl -n release patch deploy web -p '{"spec":{"strategy":{"type":"RollingUpdate","rollingUpdate":{"maxSurge":1,"maxUnavailable":0}}}}'
kubectl -n release scale deploy web --replicas=4'''),
],
checks=[
("ok", "web runs nginx:1.27-alpine again", r'''[ "$(jp release 'deploy web' '{.spec.template.spec.containers[0].image}')" = "nginx:1.27-alpine" ]'''),
("ok", "revision file matches the live revision", r'''fileis "$OUT/2.1-revision.txt" "$(jp release 'deploy web' '{.metadata.annotations.deployment\.kubernetes\.io/revision}')"'''),
("ok", "maxSurge 1, maxUnavailable 0", r'''[ "$(jp release 'deploy web' '{.spec.strategy.rollingUpdate.maxSurge}|{.spec.strategy.rollingUpdate.maxUnavailable}')" = "1|0" ]'''),
("ok", "4 replicas wanted", r'''[ "$(jp release 'deploy web' '{.spec.replicas}')" = "4" ]'''),
("rt", "4 replicas ready", r'''[ "$(ready_count release web)" = "4" ]'''),
]))

T.append(dict(
id="2.2", title="Canary: send 1 in 4 requests to v2",
room="The **Service** is the **front desk with one phone number**. It sends each call to any apartment wearing its label. Add one new apartment with the same label, and it gets a share of the calls: that is a canary.",
task=r'''Namespace: `release`

Deployment `api-v1` (3 replicas, labels `app=api,version=v1`) sits behind Service `api` (selector `app=api`).

Create a Deployment `api-v2` with **1** replica, image `hashicorp/http-echo:1.0`, args `-listen=:5678` and `-text=v2`, and Pod labels `app=api` and `version=v2`, so that the Service sends about 1 in 4 requests to v2.

Don't change the Service or `api-v1`.''',
hints=[
"Copy `api-v1`: `kubectl -n release get deploy api-v1 -o yaml > v2.yaml`, then change the name, replicas, labels and text. Delete the `status:`, `uid`, `resourceVersion` and `creationTimestamp` lines.",
"The Deployment's `selector.matchLabels` must match its own template labels: use `app: api` and `version: v2` in both.",
"3 v1 Pods + 1 v2 Pod = 4 endpoints, so v2 gets about 25%.",
],
setup=r'''keep_ns release
kubectl -n release delete deploy api-v1 api-v2 --ignore-not-found --wait=true >/dev/null
kubectl -n release delete svc api --ignore-not-found >/dev/null
kubectl apply -f - >/dev/null <<'EOF'
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-v1
  namespace: release
spec:
  replicas: 3
  selector:
    matchLabels: {app: api, version: v1}
  template:
    metadata:
      labels: {app: api, version: v1}
    spec:
      containers:
      - name: echo
        image: hashicorp/http-echo:1.0
        args: ["-listen=:5678", "-text=v1"]
        ports:
        - containerPort: 5678
---
apiVersion: v1
kind: Service
metadata:
  name: api
  namespace: release
spec:
  selector: {app: api}
  ports:
  - port: 80
    targetPort: 5678
EOF
wait_deploy release api-v1''',
steps=[
("Create v2 with the shared `app=api` label and its own `version=v2` label.", r'''kubectl apply -f - <<'EOF'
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
EOF'''),
("Prove it: about 1 in 4 answers says v2.", r'''kubectl -n release rollout status deploy/api-v2
kubectl -n release run t --rm -i --restart=Never --image=busybox:1.36 -- sh -c 'for i in 1 2 3 4 5 6 7 8; do wget -qO- api; done' '''),
],
checks=[
("ok", "api-v2 has 1 replica", r'''[ "$(jp release 'deploy api-v2' '{.spec.replicas}')" = "1" ]'''),
("ok", "api-v2 Pods are labelled app=api, version=v2", r'''[ "$(jp release 'deploy api-v2' '{.spec.template.metadata.labels.app}|{.spec.template.metadata.labels.version}')" = "api|v2" ]'''),
("ok", "api-v2 uses http-echo with -text=v2", r'''[ "$(jp release 'deploy api-v2' '{.spec.template.spec.containers[0].image}')" = "hashicorp/http-echo:1.0" ] && has "$(jp release 'deploy api-v2' '{.spec.template.spec.containers[0].args}')" "-text=v2"'''),
("ok", "api-v1 still has 3 replicas", r'''[ "$(jp release 'deploy api-v1' '{.spec.replicas}')" = "3" ]'''),
("ok", "Service api still selects only app=api", r'''[ "$(jp release 'svc api' '{.spec.selector}')" = '{"app":"api"}' ]'''),
("rt", "Service api has 4 endpoints", r'''[ "$(kubectl -n release get endpointslices -l kubernetes.io/service-name=api -o jsonpath='{range .items[*].endpoints[*]}{.addresses[0]} {end}' | wc -w | tr -d ' ')" = "4" ]'''),
]))

T.append(dict(
id="2.3", title="Blue-green: switch all traffic to green",
room="Two identical buildings, **blue** and **green**. The front desk (Service) forwards calls to one of them. Switching the desk's list is the whole release: instant, and just as instant to switch back.",
task=r'''Namespace: `release`

Deployments `shop-blue` (label `color=blue`) and `shop-green` (label `color=green`) both run behind Service `shop`, which currently sends all traffic to blue.

1. Switch Service `shop` so that it sends all traffic to green, in one step.
2. Scale `shop-blue` to 0 replicas. Don't delete it (you may need to switch back).''',
hints=[
"Look at the Service's selector: `kubectl -n release get svc shop -o yaml`.",
"`kubectl patch svc shop -p '{\"spec\":{\"selector\":{\"app\":\"shop\",\"color\":\"green\"}}}'` changes it in one step.",
"`kubectl scale deploy shop-blue --replicas=0`.",
],
setup=r'''keep_ns release
kubectl -n release delete deploy shop-blue shop-green --ignore-not-found --wait=true >/dev/null
kubectl -n release delete svc shop --ignore-not-found >/dev/null
for c in blue green; do
  if [ $c = blue ]; then v=1.26-alpine; else v=1.27-alpine; fi
  kubectl apply -f - >/dev/null <<EOF
apiVersion: apps/v1
kind: Deployment
metadata:
  name: shop-$c
  namespace: release
spec:
  replicas: 2
  selector:
    matchLabels: {app: shop, color: $c}
  template:
    metadata:
      labels: {app: shop, color: $c}
    spec:
      containers:
      - name: nginx
        image: nginx:$v
EOF
done
kubectl apply -f - >/dev/null <<'EOF'
apiVersion: v1
kind: Service
metadata:
  name: shop
  namespace: release
spec:
  selector: {app: shop, color: blue}
  ports:
  - port: 80
EOF''',
steps=[
("Point the front desk at green, then park blue at zero.", r'''kubectl -n release patch svc shop -p '{"spec":{"selector":{"app":"shop","color":"green"}}}'
kubectl -n release scale deploy shop-blue --replicas=0'''),
("Prove it: the endpoints are now the green Pods.", r'''kubectl -n release get endpointslices -l kubernetes.io/service-name=shop
kubectl -n release get pods -l color=green -o wide'''),
],
checks=[
("ok", "Service shop selects app=shop, color=green", r'''[ "$(jp release 'svc shop' '{.spec.selector.app}|{.spec.selector.color}')" = "shop|green" ]'''),
("ok", "shop-blue still exists with 0 replicas", r'''[ "$(jp release 'deploy shop-blue' '{.spec.replicas}')" = "0" ]'''),
("ok", "shop-green still has 2 replicas", r'''[ "$(jp release 'deploy shop-green' '{.spec.replicas}')" = "2" ]'''),
]))

T.append(dict(
id="2.4", title="One-off Job: count the books",
room="A **Job** is a **one-off repair visit**: the worker comes, does the job, and leaves. The building notes it as done (Completed) instead of restarting it forever.",
task=r'''Namespace: `release`

Create a Job named `count-books`:

- image `busybox:1.36`, command `echo counted 42 books`
- it must complete **3** times, running at most **2** Pods at the same time
- give up after **2** retries (backoffLimit), and kill it if it runs longer than **60** seconds
- Pods must never be restarted in place (restartPolicy `Never`)''',
hints=[
"`kubectl create job count-books --image=busybox:1.36 --dry-run=client -o yaml -- sh -c 'echo counted 42 books' > job.yaml`",
"Add under the Job's `spec:` (not the Pod's): `completions`, `parallelism`, `backoffLimit`, `activeDeadlineSeconds`.",
"`restartPolicy` lives in the Pod template spec.",
],
setup=r'''keep_ns release
kubectl -n release delete job count-books --ignore-not-found --wait=true >/dev/null''',
steps=[
("Job-level fields go under the Job's spec; restartPolicy goes in the Pod template.", r'''kubectl apply -f - <<'EOF'
apiVersion: batch/v1
kind: Job
metadata:
  name: count-books
  namespace: release
spec:
  completions: 3
  parallelism: 2
  backoffLimit: 2
  activeDeadlineSeconds: 60
  template:
    spec:
      restartPolicy: Never
      containers:
      - name: count
        image: busybox:1.36
        command: ["sh", "-c", "echo counted 42 books"]
EOF'''),
("Prove it.", r'''kubectl -n release wait --for=condition=complete job/count-books --timeout=90s
kubectl -n release logs job/count-books'''),
],
checks=[
("ok", "completions 3, parallelism 2", r'''[ "$(jp release 'job count-books' '{.spec.completions}|{.spec.parallelism}')" = "3|2" ]'''),
("ok", "backoffLimit 2, activeDeadlineSeconds 60", r'''[ "$(jp release 'job count-books' '{.spec.backoffLimit}|{.spec.activeDeadlineSeconds}')" = "2|60" ]'''),
("ok", "busybox:1.36 with restartPolicy Never", r'''[ "$(jp release 'job count-books' '{.spec.template.spec.containers[0].image}|{.spec.template.spec.restartPolicy}')" = "busybox:1.36|Never" ]'''),
("ok", "command echoes counted 42 books", r'''has "$(jp release 'job count-books' '{.spec.template.spec.containers[0].command}{.spec.template.spec.containers[0].args}')" "counted 42 books"'''),
("rt", "Job succeeded 3 times", r'''[ "$(jp release 'job count-books' '{.status.succeeded}')" = "3" ]'''),
]))

T.append(dict(
id="2.5", title="Nightly CronJob, then run it now",
room="A **CronJob** is the **cleaning rota** pinned in the lobby: \"every night at 02:30, someone cleans\". Each night it sends a new one-off Job.",
task=r'''Namespace: `release`

1. Create a CronJob named `nightly-report` that runs every day at **02:30**: image `busybox:1.36`, command `date; echo sales report done`.
   Keep **3** successful and **1** failed Job in history, never let two runs overlap, and restart failed containers in place (`OnFailure`).
2. Don't wait for tonight: create a Job named `report-now` from this CronJob, so it runs right away.''',
hints=[
"`kubectl create cronjob nightly-report --image=busybox:1.36 --schedule='30 2 * * *' --dry-run=client -o yaml -- sh -c 'date; echo sales report done'`",
"Add `successfulJobsHistoryLimit`, `failedJobsHistoryLimit` and `concurrencyPolicy: Forbid` under the CronJob's `spec:`.",
"`kubectl create job report-now --from=cronjob/nightly-report`",
"Cron format: minute hour day-of-month month day-of-week.",
],
setup=r'''keep_ns release
kubectl -n release delete cronjob nightly-report --ignore-not-found >/dev/null
kubectl -n release delete job report-now --ignore-not-found --wait=true >/dev/null''',
steps=[
("Create the CronJob with every field in one go.", r'''kubectl apply -f - <<'EOF'
apiVersion: batch/v1
kind: CronJob
metadata:
  name: nightly-report
  namespace: release
spec:
  schedule: "30 2 * * *"
  concurrencyPolicy: Forbid
  successfulJobsHistoryLimit: 3
  failedJobsHistoryLimit: 1
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: report
            image: busybox:1.36
            command: ["sh", "-c", "date; echo sales report done"]
EOF'''),
("Run it now.", r'''kubectl -n release create job report-now --from=cronjob/nightly-report
kubectl -n release wait --for=condition=complete job/report-now --timeout=60s
kubectl -n release logs job/report-now'''),
],
checks=[
("ok", "schedule is 30 2 * * *", r'''[ "$(jp release 'cronjob nightly-report' '{.spec.schedule}')" = "30 2 * * *" ]'''),
("ok", "history 3/1 and concurrencyPolicy Forbid", r'''[ "$(jp release 'cronjob nightly-report' '{.spec.successfulJobsHistoryLimit}|{.spec.failedJobsHistoryLimit}|{.spec.concurrencyPolicy}')" = "3|1|Forbid" ]'''),
("ok", "busybox:1.36, restartPolicy OnFailure, prints the report line", r'''[ "$(jp release 'cronjob nightly-report' '{.spec.jobTemplate.spec.template.spec.containers[0].image}|{.spec.jobTemplate.spec.template.spec.restartPolicy}')" = "busybox:1.36|OnFailure" ] && has "$(jp release 'cronjob nightly-report' '{.spec.jobTemplate.spec.template.spec.containers[0].command}{.spec.jobTemplate.spec.template.spec.containers[0].args}')" "sales report done"'''),
("ok", "Job report-now was created from the CronJob", r'''[ "$(jp release 'job report-now' '{.metadata.annotations.cronjob\.kubernetes\.io/instantiate}')" = "manual" ]'''),
("rt", "report-now completed", r'''[ "$(jp release 'job report-now' '{.status.succeeded}')" = "1" ]'''),
]))

T.append(dict(
id="2.6", title="Helm: install, then upgrade the shelf chart",
room="A **Helm chart** is a **furnished-apartment package**: the floor plan plus a form (values) where you fill in the number of apartments and the paint colour. Each install or change is a numbered release.",
task=r'''Namespace: `release`

The lab folder has a chart at `files/charts/bookstore-web`.

1. Install it as release `shelf` in namespace `release`, with `replicaCount=2` and `image.tag=1.27-alpine`.
2. Upgrade the release so it runs **3** replicas. The image tag must stay `1.27-alpine`.
3. Write the output of `helm list -n release` into `~/ckad-lab-out/2.6-releases.txt`.''',
hints=[
"`helm show values files/charts/bookstore-web` shows the form you can fill in.",
"`helm install shelf files/charts/bookstore-web -n release --set replicaCount=2 --set image.tag=1.27-alpine`",
"Trap: `helm upgrade --set replicaCount=3` alone resets `image.tag` to the chart default. Add `--reuse-values`, or pass both values again.",
"`helm history shelf -n release` shows the revisions.",
],
setup=r'''keep_ns release
command -v helm >/dev/null 2>&1 || die "helm is not installed: brew install helm"
helm uninstall shelf -n release >/dev/null 2>&1 || true
rm -f "$OUT/2.6-releases.txt"
say "Chart folder: $LAB_DIR/files/charts/bookstore-web (run helm from the lab folder)"''',
steps=[
("Install with your two values (run from the lab folder).", r'''cd "$LAB_DIR"   # the ckad-confidence-lab folder
helm install shelf files/charts/bookstore-web -n release --set replicaCount=2 --set image.tag=1.27-alpine'''),
("Upgrade, keeping the earlier values.", r'''helm upgrade shelf files/charts/bookstore-web -n release --reuse-values --set replicaCount=3
helm history shelf -n release'''),
("Save the list.", r'''helm list -n release > ~/ckad-lab-out/2.6-releases.txt'''),
],
checks=[
("ok", "release shelf is deployed, revision 2 or later", r'''helm status shelf -n release 2>/dev/null | grep -q 'STATUS: deployed' && [ "$(helm status shelf -n release 2>/dev/null | awk '/^REVISION:/{print $2}')" -ge 2 ]'''),
("ok", "Deployment shelf-web wants 3 replicas", r'''[ "$(jp release 'deploy shelf-web' '{.spec.replicas}')" = "3" ]'''),
("ok", "image is still nginx:1.27-alpine", r'''[ "$(jp release 'deploy shelf-web' '{.spec.template.spec.containers[0].image}')" = "nginx:1.27-alpine" ]'''),
("ok", "releases file lists shelf", r'''filehas "$OUT/2.6-releases.txt" "shelf"'''),
]))

T.append(dict(
id="2.7", title="Kustomize: a prod overlay for the catalog",
room="**Kustomize** keeps one **standard floor plan** (base) and a short **list of changes** for each building (overlay): \"in the prod building, 3 apartments, newer paint, a prod sign on the door\". The base file is never edited.",
task=r'''Namespace: `release`

`~/ckad-lab-out/2.7/base` holds a Kustomize base (Deployment and Service named `catalog`).

Create an overlay in `~/ckad-lab-out/2.7/overlays/prod` that:

- uses the base, puts everything in namespace `release`, and adds the name prefix `prod-`
- sets the `catalog` Deployment to **3** replicas
- changes the `nginx` image tag to `1.27-alpine`
- adds the label `env=prod` to all resources

Apply the overlay. Don't edit the base files.''',
hints=[
"`kubectl kustomize DIR` prints what would be applied; `kubectl apply -k DIR` applies it.",
"In the overlay's `kustomization.yaml`: `resources: [../../base]`, `namespace:`, `namePrefix:`, `replicas:`, `images:`, `labels:`.",
"`replicas:` and `images:` refer to the ORIGINAL names (`catalog`, `nginx`), before the prefix.",
"Docs: search *kustomization* on kubernetes.io; the \"Declarative Management with Kustomize\" page has every field.",
],
setup=r'''keep_ns release
kubectl -n release delete deploy prod-catalog --ignore-not-found --wait=true >/dev/null
kubectl -n release delete svc prod-catalog --ignore-not-found >/dev/null
rm -rf "$OUT/2.7"; mkdir -p "$OUT/2.7"
cp -R "$LAB_DIR/files/kustomize/base" "$OUT/2.7/base"
say "Base copied to $OUT/2.7/base"''',
steps=[
("Write the overlay's list of changes.", r'''mkdir -p ~/ckad-lab-out/2.7/overlays/prod
cat > ~/ckad-lab-out/2.7/overlays/prod/kustomization.yaml <<'EOF'
apiVersion: kustomize.config.k8s.io/v1beta1
kind: Kustomization
resources:
- ../../base
namespace: release
namePrefix: prod-
replicas:
- name: catalog
  count: 3
images:
- name: nginx
  newTag: 1.27-alpine
labels:
- pairs:
    env: prod
EOF'''),
("Preview, then apply.", r'''kubectl kustomize ~/ckad-lab-out/2.7/overlays/prod
kubectl apply -k ~/ckad-lab-out/2.7/overlays/prod'''),
],
checks=[
("ok", "overlay kustomization.yaml exists and uses the base", r'''filehas "$OUT/2.7/overlays/prod/kustomization.yaml" "base"'''),
("ok", "Deployment prod-catalog: 3 replicas", r'''[ "$(jp release 'deploy prod-catalog' '{.spec.replicas}')" = "3" ]'''),
("ok", "image nginx:1.27-alpine", r'''[ "$(jp release 'deploy prod-catalog' '{.spec.template.spec.containers[0].image}')" = "nginx:1.27-alpine" ]'''),
("ok", "label env=prod on Deployment and Service prod-catalog", r'''[ "$(jp release 'deploy prod-catalog' '{.metadata.labels.env}')" = "prod" ] && [ "$(jp release 'svc prod-catalog' '{.metadata.labels.env}')" = "prod" ]'''),
("ok", "base file unchanged (still 1 replica)", r'''grep -q 'replicas: 1' "$OUT/2.7/base/deployment.yaml"'''),
]))

# ------------------------------------------------------------------ STAGE 3: SECURE
T.append(dict(
id="3.1", title="ConfigMap and Secret into the API Pod",
room="A **ConfigMap** is the **notice board** in the lobby: anyone can read it. A **Secret** is the **locked mailbox**: the same idea, for passwords. The Pod can read them as env vars or as files.",
task=r'''Namespace: `secure`

1. Create a ConfigMap `store-config` with `STORE_NAME=NexNib Books` and `CURRENCY=USD`.
2. Create a Secret `db-cred` with `user=bookadmin` and `password=Sh3lf-2026`.
3. Create a Pod `api`, image `busybox:1.36`, command `sleep 3600`, that:
   - gets **all** keys of `store-config` as environment variables
   - gets the env var `DB_PASSWORD` from key `password` of `db-cred`
   - mounts the Secret `db-cred` as files at `/etc/db`, read-only''',
hints=[
"`kubectl create configmap store-config --from-literal=STORE_NAME='NexNib Books' --from-literal=CURRENCY=USD`",
"`kubectl create secret generic db-cred --from-literal=user=bookadmin --from-literal=password=Sh3lf-2026`",
"All keys at once: `envFrom: - configMapRef: {name: store-config}`. One key: `env: - name: DB_PASSWORD, valueFrom: secretKeyRef: {name: db-cred, key: password}`.",
"Volume: `secret: {secretName: db-cred}`, and the mount has `readOnly: true`.",
],
setup=r'''keep_ns secure
kubectl -n secure delete pod api --ignore-not-found --wait=true >/dev/null
kubectl -n secure delete cm store-config --ignore-not-found >/dev/null
kubectl -n secure delete secret db-cred --ignore-not-found >/dev/null''',
steps=[
("Create the notice board and the locked mailbox.", r'''kubectl -n secure create configmap store-config --from-literal=STORE_NAME='NexNib Books' --from-literal=CURRENCY=USD
kubectl -n secure create secret generic db-cred --from-literal=user=bookadmin --from-literal=password=Sh3lf-2026'''),
("The Pod reads both.", r'''kubectl apply -f - <<'EOF'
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
EOF'''),
("Prove it.", r'''kubectl -n secure wait --for=condition=Ready pod/api --timeout=60s
kubectl -n secure exec api -- sh -c 'echo $STORE_NAME $CURRENCY $DB_PASSWORD; cat /etc/db/user' '''),
],
checks=[
("ok", "ConfigMap store-config has both keys", r'''[ "$(jp secure 'cm store-config' '{.data.STORE_NAME}|{.data.CURRENCY}')" = "NexNib Books|USD" ]'''),
("ok", "Secret db-cred has user and password", r'''[ "$(jp secure 'secret db-cred' '{.data.user}' | base64 --decode)" = "bookadmin" ] && [ "$(jp secure 'secret db-cred' '{.data.password}' | base64 --decode)" = "Sh3lf-2026" ]'''),
("ok", "Pod api loads store-config with envFrom", r'''has "$(jp secure 'pod api' '{.spec.containers[0].envFrom[*].configMapRef.name}')" "store-config"'''),
("ok", "DB_PASSWORD comes from db-cred/password", r'''[ "$(jp secure 'pod api' '{.spec.containers[0].env[?(@.name=="DB_PASSWORD")].valueFrom.secretKeyRef.name}|{.spec.containers[0].env[?(@.name=="DB_PASSWORD")].valueFrom.secretKeyRef.key}')" = "db-cred|password" ]'''),
("ok", "db-cred mounted read-only at /etc/db", r'''has "$(jp secure 'pod api' '{.spec.volumes[*].secret.secretName}')" "db-cred" && has "$(jp secure 'pod api' '{range .spec.containers[0].volumeMounts[*]}{.mountPath}:{.readOnly} {end}')" "/etc/db:true"'''),
("rt", "inside the Pod, /etc/db/user says bookadmin", r'''[ "$(kubectl -n secure exec api -- cat /etc/db/user)" = "bookadmin" ]'''),
]))

T.append(dict(
id="3.2", title="ServiceAccount and RBAC for the inventory app",
room="A **ServiceAccount** is the app's **resident badge**. **RBAC** decides which doors the badge opens: the Role lists the doors, the RoleBinding hands the key card to the badge.",
task=r'''Namespace: `secure`

The Deployment `inventory` must be able to read Pods and their logs, and nothing else.

1. Create a ServiceAccount `inventory-sa`.
2. Create a Role `pod-reader` that allows `get`, `list`, `watch` on `pods`, and `get` on `pods/log`.
3. Bind the Role to the ServiceAccount with a RoleBinding named `inventory-reads`.
4. Make the Deployment `inventory` run as `inventory-sa`.''',
hints=[
"`kubectl create sa`, `kubectl create role ... --verb=get,list,watch --resource=pods`, `kubectl create rolebinding ... --role=... --serviceaccount=secure:inventory-sa`.",
"Two rules with different verbs: either add `pods/log` with `get,list,watch` too (allowed, but more than asked), or write the Role in YAML with two rules.",
"`kubectl set serviceaccount deploy/inventory inventory-sa -n secure`",
"Test: `kubectl auth can-i list pods -n secure --as=system:serviceaccount:secure:inventory-sa`",
],
setup=r'''keep_ns secure
kubectl -n secure delete deploy inventory --ignore-not-found --wait=true >/dev/null
kubectl -n secure delete sa inventory-sa --ignore-not-found >/dev/null
kubectl -n secure delete role pod-reader --ignore-not-found >/dev/null
kubectl -n secure delete rolebinding inventory-reads --ignore-not-found >/dev/null
kubectl -n secure create deployment inventory --image=busybox:1.36 -- sleep 3600 >/dev/null''',
steps=[
("Badge, list of doors, key card.", r'''kubectl -n secure create serviceaccount inventory-sa
kubectl apply -f - <<'EOF'
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata:
  name: pod-reader
  namespace: secure
rules:
- apiGroups: [""]
  resources: ["pods"]
  verbs: ["get", "list", "watch"]
- apiGroups: [""]
  resources: ["pods/log"]
  verbs: ["get"]
EOF
kubectl -n secure create rolebinding inventory-reads --role=pod-reader --serviceaccount=secure:inventory-sa'''),
("Give the badge to the Deployment.", r'''kubectl -n secure set serviceaccount deploy/inventory inventory-sa'''),
("Prove it: yes, yes, no.", r'''A=--as=system:serviceaccount:secure:inventory-sa
kubectl -n secure auth can-i list pods $A
kubectl -n secure auth can-i get pods/log $A
kubectl -n secure auth can-i delete pods $A'''),
],
checks=[
("ok", "ServiceAccount inventory-sa exists", r'''g sa inventory-sa -n secure'''),
("ok", "inventory-sa can list and watch pods", r'''A=--as=system:serviceaccount:secure:inventory-sa; [ "$(kubectl -n secure auth can-i list pods $A)" = yes ] && [ "$(kubectl -n secure auth can-i watch pods $A)" = yes ]'''),
("ok", "inventory-sa can get pods/log", r'''[ "$(kubectl -n secure auth can-i get pods/log --as=system:serviceaccount:secure:inventory-sa)" = yes ]'''),
("ok", "inventory-sa can NOT delete pods or read secrets", r'''A=--as=system:serviceaccount:secure:inventory-sa; [ "$(kubectl -n secure auth can-i delete pods $A 2>/dev/null)" = no ] && [ "$(kubectl -n secure auth can-i get secrets $A 2>/dev/null)" = no ]'''),
("ok", "RoleBinding inventory-reads uses Role pod-reader", r'''[ "$(jp secure 'rolebinding inventory-reads' '{.roleRef.kind}/{.roleRef.name}')" = "Role/pod-reader" ]'''),
("ok", "Deployment inventory runs as inventory-sa", r'''[ "$(jp secure 'deploy inventory' '{.spec.template.spec.serviceAccountName}')" = "inventory-sa" ]'''),
]))

T.append(dict(
id="3.3", title="A locked-down nginx Pod",
room="The **securityContext** is the **house rules** for an apartment: no master key (not root), no climbing to the landlord's floor (no privilege escalation), the walls can't be repainted (read-only filesystem), and the tool box is taken away (drop ALL capabilities).",
task=r'''Namespace: `secure`

Create a Pod `safe-web`, image `nginxinc/nginx-unprivileged:1.27-alpine`, with:

- Pod level: run as user `101`, and refuse to run as root (`runAsNonRoot`)
- Container level: no privilege escalation, read-only root filesystem, drop **ALL** capabilities
- an `emptyDir` mounted at `/tmp` (nginx needs one writable folder)

The Pod must be `Running`.''',
hints=[
"`runAsUser` and `runAsNonRoot` can go in `spec.securityContext`. `allowPrivilegeEscalation`, `readOnlyRootFilesystem` and `capabilities` only exist in the container's `securityContext`.",
"`capabilities: {drop: [\"ALL\"]}`",
"Without the `/tmp` volume, nginx crashes with \"Read-only file system\". Check with `kubectl logs safe-web`.",
],
setup=r'''keep_ns secure
kubectl -n secure delete pod safe-web --ignore-not-found --wait=true >/dev/null''',
steps=[
("House rules at both levels, plus one writable folder.", r'''kubectl apply -f - <<'EOF'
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
EOF'''),
("Prove it.", r'''kubectl -n secure wait --for=condition=Ready pod/safe-web --timeout=60s
kubectl -n secure exec safe-web -- id'''),
],
checks=[
("ok", "runs as user 101 with runAsNonRoot", r'''has "$(jp secure 'pod safe-web' '{.spec.securityContext.runAsUser}{.spec.containers[0].securityContext.runAsUser}')" "101" && has "$(jp secure 'pod safe-web' '{.spec.securityContext.runAsNonRoot}{.spec.containers[0].securityContext.runAsNonRoot}')" "true"'''),
("ok", "no privilege escalation, read-only root filesystem", r'''[ "$(jp secure 'pod safe-web' '{.spec.containers[0].securityContext.allowPrivilegeEscalation}|{.spec.containers[0].securityContext.readOnlyRootFilesystem}')" = "false|true" ]'''),
("ok", "drops ALL capabilities", r'''has "$(jp secure 'pod safe-web' '{.spec.containers[0].securityContext.capabilities.drop}')" "ALL"'''),
("ok", "emptyDir mounted at /tmp", r'''has "$(jp secure 'pod safe-web' '{.spec.containers[0].volumeMounts[*].mountPath}')" "/tmp"'''),
("rt", "Pod is Running", r'''[ "$(jp secure 'pod safe-web' '{.status.phase}')" = "Running" ]'''),
]))

T.append(dict(
id="3.4", title="Requests and limits for the cache",
room="**Requests** are the electricity a flat is **guaranteed**; the building only places a flat on a floor with that much spare. **Limits** are the **fuse**: go over the memory limit and the fuse blows (OOMKilled); go over CPU and you are slowed down.",
task=r'''Namespace: `secure`

The Deployment `cache` runs Redis with no resource settings. For its container `redis`, set:

- requests: cpu `100m`, memory `64Mi`
- limits: cpu `250m`, memory `128Mi`''',
hints=[
"`kubectl set resources deploy/cache -c redis --requests=cpu=100m,memory=64Mi --limits=cpu=250m,memory=128Mi -n secure`",
"`kubectl explain deploy.spec.template.spec.containers.resources` if you prefer YAML.",
],
setup=r'''keep_ns secure
kubectl -n secure delete deploy cache --ignore-not-found --wait=true >/dev/null
kubectl -n secure create deployment cache --image=redis:7-alpine >/dev/null
kubectl -n secure patch deploy cache --type=json -p '[{"op":"replace","path":"/spec/template/spec/containers/0/name","value":"redis"}]' >/dev/null''',
steps=[
("One command does it.", r'''kubectl -n secure set resources deploy/cache -c redis --requests=cpu=100m,memory=64Mi --limits=cpu=250m,memory=128Mi'''),
("Prove it.", r'''kubectl -n secure get deploy cache -o jsonpath='{.spec.template.spec.containers[0].resources}'; echo'''),
],
checks=[
("ok", "requests cpu 100m, memory 64Mi", r'''[ "$(jp secure 'deploy cache' '{.spec.template.spec.containers[?(@.name=="redis")].resources.requests.cpu}|{.spec.template.spec.containers[?(@.name=="redis")].resources.requests.memory}')" = "100m|64Mi" ]'''),
("ok", "limits cpu 250m, memory 128Mi", r'''[ "$(jp secure 'deploy cache' '{.spec.template.spec.containers[?(@.name=="redis")].resources.limits.cpu}|{.spec.template.spec.containers[?(@.name=="redis")].resources.limits.memory}')" = "250m|128Mi" ]'''),
("rt", "cache is ready", r'''[ "$(ready_count secure cache)" = "1" ]'''),
]))

T.append(dict(
id="3.5", title="Quota and default limits for a team",
room="A namespace is a **building wing**. A **ResourceQuota** is the wing's **total budget** (at most 5 flats, this much power in total). A **LimitRange** is the **default fuse** fitted to any flat that arrives without one.",
task=r'''Namespace: `team-books` (already created)

1. Create a ResourceQuota `books-quota`: at most `5` pods, `requests.cpu=1`, `requests.memory=1Gi`, `limits.cpu=2`, `limits.memory=2Gi`.
2. Create a LimitRange `books-limits` for containers: default limit cpu `200m` memory `256Mi`, default request cpu `100m` memory `128Mi`.
3. Create a Pod `tester`, image `nginx:1.27-alpine`, with **no** resources in its YAML. It must be admitted and get the defaults.''',
hints=[
"`kubectl create quota books-quota --hard=pods=5,requests.cpu=1,requests.memory=1Gi,limits.cpu=2,limits.memory=2Gi -n team-books`",
"There's no `kubectl create limitrange`: copy the example from the docs page \"Limit Ranges\" (`type: Container`, `default:`, `defaultRequest:`).",
"Order matters: with a quota on cpu/memory, a Pod without resources is rejected unless the LimitRange exists first.",
"`kubectl describe quota -n team-books` shows Used vs Hard.",
],
setup=r'''fresh_ns team-books''',
steps=[
("Budget for the wing, then the default fuse.", r'''kubectl -n team-books create quota books-quota --hard=pods=5,requests.cpu=1,requests.memory=1Gi,limits.cpu=2,limits.memory=2Gi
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
EOF'''),
("A Pod with no resources now gets the defaults.", r'''kubectl -n team-books run tester --image=nginx:1.27-alpine
kubectl -n team-books get pod tester -o jsonpath='{.spec.containers[0].resources}'; echo
kubectl -n team-books describe quota books-quota'''),
],
checks=[
("ok", "quota: pods 5, requests cpu 1 / memory 1Gi", r'''h="$(jp team-books 'quota books-quota' '{.spec.hard.pods}|{.spec.hard.requests\.cpu}|{.spec.hard.requests\.memory}')"; [ "$h" = "5|1|1Gi" ] || [ "$h" = "5|1000m|1Gi" ]'''),
("ok", "quota: limits cpu 2 / memory 2Gi", r'''h="$(jp team-books 'quota books-quota' '{.spec.hard.limits\.cpu}|{.spec.hard.limits\.memory}')"; [ "$h" = "2|2Gi" ] || [ "$h" = "2000m|2Gi" ]'''),
("ok", "LimitRange defaults 200m/256Mi, requests 100m/128Mi", r'''[ "$(jp team-books 'limitrange books-limits' '{.spec.limits[?(@.type=="Container")].default.cpu}|{.spec.limits[?(@.type=="Container")].default.memory}|{.spec.limits[?(@.type=="Container")].defaultRequest.cpu}|{.spec.limits[?(@.type=="Container")].defaultRequest.memory}')" = "200m|256Mi|100m|128Mi" ]'''),
("ok", "Pod tester was admitted with the default limits", r'''[ "$(jp team-books 'pod tester' '{.spec.containers[0].resources.limits.cpu}|{.spec.containers[0].resources.limits.memory}')" = "200m|256Mi" ]'''),
("rt", "Pod tester is Running", r'''[ "$(jp team-books 'pod tester' '{.status.phase}')" = "Running" ]'''),
]))
