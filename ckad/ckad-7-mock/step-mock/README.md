# Mock exam (60 minutes)

This folder is one step of the Killercoda lab. Below is the page the learner sees.

## Files in this folder

| File | What it does |
|---|---|
| `background.sh` | Runs when the learner reaches this step: builds the starting state. |
| `foreground.sh` | Runs in the learner's terminal: waits until setup is done, then says Ready. |
| `text.md` | The task page shown on Killercoda (task, hints, solution). |
| `verify.sh` | Runs when the learner clicks Check. Passes only if every check is green. |

---

# Final mock: the whole bookstore in 60 minutes

12 tasks, every stage mixed, scored out of 100. **66 passes**, like the real exam. Set a 60-minute timer and use only kubernetes.io/docs, as in the exam.


Tips: skip any task that takes more than 6 minutes and come back to it. Each task says its namespace: always add `-n`.

## M1. Pod with labels  (5%, stage 1 Build)

Namespace `m-build`. Create a Pod `quick`, image `busybox:1.36`, command `sleep 3600`, with labels `app=quick` and `tier=tools`.

## M2. Init container and shared volume  (9%, stage 1 Build)

Namespace `m-build`. Create a Pod `reader` with an `emptyDir` volume `data`. An init container `seed` (`busybox:1.36`) writes `chapter-1` into `/data/book.txt`. The main container `read` (`busybox:1.36`) runs `cat /data/book.txt && sleep 3600`. Both mount `data` at `/data`.

## M3. Rolling update with a change-cause  (8%, stage 2 Release)

Namespace `m-release`. Update Deployment `novels` to image `nginx:1.27-alpine`. During the update at most **2** extra Pods may be created and **0** may be unavailable. Set the annotation `kubernetes.io/change-cause` to `mock upgrade`.

## M4. CronJob with a deadline  (8%, stage 2 Release)

Namespace `m-release`. Create a CronJob `cleanup` that runs every 10 minutes, image `busybox:1.36`, command `echo cleanup done`. Each Job must be stopped after **30** seconds, and only **1** successful Job is kept in history.

## M5. ConfigMap from a file, mounted  (8%, stage 3 Secure)

Namespace `m-secure`. Create a ConfigMap `ui-config` from the file `~/ckad-lab-out/mock/ui.properties` (the key must be `ui.properties`). Mount it into Deployment `ui` at `/etc/ui`.

## M6. ServiceAccount that can read ConfigMaps  (9%, stage 3 Secure)

Namespace `m-secure`. Create a ServiceAccount `auditor`, a Role `cm-viewer` that can `get` and `list` ConfigMaps, and a RoleBinding `auditor-cm` that gives the Role to the ServiceAccount.

## M7. Security context and resources  (8%, stage 3 Secure)

Namespace `m-secure`. Create a Pod `locked`, image `busybox:1.36`, command `sleep 3600`. It runs as user `1000` and group `3000`, privilege escalation is not allowed, and the container requests `50m` CPU / `32Mi` memory with limits `100m` / `64Mi`.

## M8. ClusterIP Service on a custom port  (8%, stage 4 Network)

Namespace `m-net`. Expose Deployment `pay` (container port `5678`) as a ClusterIP Service `pay` on port `8080`.

## M9. Ingress for the pay API  (9%, stage 4 Network)

Namespace `m-net`. Create an Ingress `store` with class `nginx`, host `shop.local`, path `/pay` of type `Prefix` going to Service `pay` port `8080`.

## M10. NetworkPolicy for the pay Pods  (9%, stage 4 Network)

Namespace `m-net`. Create a NetworkPolicy `pay-from-front` so that Pods with label `app=pay` accept incoming traffic only from Pods with label `role=frontend` (same namespace), on TCP port `5678`.

## M11. Fix: CreateContainerConfigError  (9%, stage 6 Fix)

Namespace `m-fix`. The Deployment `stock` doesn't start. Find out why and fix it **without changing the Deployment**. The app must run in mode `live`.

## M12. Liveness probe with a command  (10%, stage 5 Observe)

Namespace `m-observe`. Add a liveness probe to the container of Deployment `tracker` that runs the command `cat /tmp/healthy`, starts after `5` seconds and repeats every `5` seconds.

Start a 60-minute timer now. When the time is up, click **Check** (it passes at 66% or more), or see your full score in the terminal:

```plain
ckad-check mock
```

<details><summary>Solutions (only after you grade!)</summary>

## M1. Pod with labels

```plain
kubectl -n m-build run quick --image=busybox:1.36 --labels=app=quick,tier=tools -- sleep 3600
```

## M2. Init container and shared volume

```plain
kubectl apply -f - <<'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: reader
  namespace: m-build
spec:
  volumes:
  - name: data
    emptyDir: {}
  initContainers:
  - name: seed
    image: busybox:1.36
    command: ["sh", "-c", "echo chapter-1 > /data/book.txt"]
    volumeMounts:
    - name: data
      mountPath: /data
  containers:
  - name: read
    image: busybox:1.36
    command: ["sh", "-c", "cat /data/book.txt && sleep 3600"]
    volumeMounts:
    - name: data
      mountPath: /data
EOF
```

## M3. Rolling update with a change-cause

```plain
kubectl -n m-release patch deploy novels -p '{"spec":{"strategy":{"rollingUpdate":{"maxSurge":2,"maxUnavailable":0}}}}'
kubectl -n m-release set image deploy/novels nginx=nginx:1.27-alpine
kubectl -n m-release annotate deploy novels kubernetes.io/change-cause="mock upgrade" --overwrite
```

## M4. CronJob with a deadline

```plain
kubectl -n m-release create cronjob cleanup --image=busybox:1.36 --schedule='*/10 * * * *' --dry-run=client -o yaml -- sh -c 'echo cleanup done' > /tmp/cj.yaml
# in vim: add successfulJobsHistoryLimit: 1 under spec, activeDeadlineSeconds: 30 under jobTemplate.spec
kubectl apply -f - <<'EOF'
apiVersion: batch/v1
kind: CronJob
metadata:
  name: cleanup
  namespace: m-release
spec:
  schedule: "*/10 * * * *"
  successfulJobsHistoryLimit: 1
  jobTemplate:
    spec:
      activeDeadlineSeconds: 30
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: cleanup
            image: busybox:1.36
            command: ["sh", "-c", "echo cleanup done"]
EOF
```

## M5. ConfigMap from a file, mounted

```plain
cd ~/ckad-lab-out/mock
kubectl -n m-secure create configmap ui-config --from-file=ui.properties
kubectl -n m-secure patch deploy ui -p '
spec:
  template:
    spec:
      volumes:
      - name: ui-config
        configMap:
          name: ui-config
      containers:
      - name: nginx
        volumeMounts:
        - name: ui-config
          mountPath: /etc/ui
'
```

## M6. ServiceAccount that can read ConfigMaps

```plain
kubectl -n m-secure create sa auditor
kubectl -n m-secure create role cm-viewer --verb=get,list --resource=configmaps
kubectl -n m-secure create rolebinding auditor-cm --role=cm-viewer --serviceaccount=m-secure:auditor
```

## M7. Security context and resources

```plain
kubectl apply -f - <<'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: locked
  namespace: m-secure
spec:
  securityContext:
    runAsUser: 1000
    runAsGroup: 3000
  containers:
  - name: locked
    image: busybox:1.36
    command: ["sleep", "3600"]
    securityContext:
      allowPrivilegeEscalation: false
    resources:
      requests:
        cpu: 50m
        memory: 32Mi
      limits:
        cpu: 100m
        memory: 64Mi
EOF
```

## M8. ClusterIP Service on a custom port

```plain
kubectl -n m-net expose deploy pay --port=8080 --target-port=5678
```

## M9. Ingress for the pay API

```plain
kubectl -n m-net create ingress store --class=nginx --rule='shop.local/pay*=pay:8080'
```

## M10. NetworkPolicy for the pay Pods

```plain
kubectl apply -f - <<'EOF'
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: pay-from-front
  namespace: m-net
spec:
  podSelector:
    matchLabels:
      app: pay
  policyTypes: ["Ingress"]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          role: frontend
    ports:
    - protocol: TCP
      port: 5678
EOF
```

## M11. Fix: CreateContainerConfigError

```plain
kubectl -n m-fix get pods                       # CreateContainerConfigError
kubectl -n m-fix describe pod -l app=stock | tail -3   # configmap "stock-config" not found
kubectl -n m-fix create configmap stock-config --from-literal=MODE=live
```

## M12. Liveness probe with a command

```plain
kubectl -n m-observe patch deploy tracker --type=json -p '[{"op":"add","path":"/spec/template/spec/containers/0/livenessProbe","value":{"exec":{"command":["cat","/tmp/healthy"]},"initialDelaySeconds":5,"periodSeconds":5}}]'
```

</details>
