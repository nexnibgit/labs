# Final mock: solutions

## M1. Pod with labels

```bash
kubectl -n m-build run quick --image=busybox:1.36 --labels=app=quick,tier=tools -- sleep 3600
```

## M2. Init container and shared volume

```bash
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

```bash
kubectl -n m-release patch deploy novels -p '{"spec":{"strategy":{"rollingUpdate":{"maxSurge":2,"maxUnavailable":0}}}}'
kubectl -n m-release set image deploy/novels nginx=nginx:1.27-alpine
kubectl -n m-release annotate deploy novels kubernetes.io/change-cause="mock upgrade" --overwrite
```

## M4. CronJob with a deadline

```bash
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

```bash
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

```bash
kubectl -n m-secure create sa auditor
kubectl -n m-secure create role cm-viewer --verb=get,list --resource=configmaps
kubectl -n m-secure create rolebinding auditor-cm --role=cm-viewer --serviceaccount=m-secure:auditor
```

## M7. Security context and resources

```bash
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

```bash
kubectl -n m-net expose deploy pay --port=8080 --target-port=5678
```

## M9. Ingress for the pay API

```bash
kubectl -n m-net create ingress store --class=nginx --rule='shop.local/pay*=pay:8080'
```

## M10. NetworkPolicy for the pay Pods

```bash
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

```bash
kubectl -n m-fix get pods                       # CreateContainerConfigError
kubectl -n m-fix describe pod -l app=stock | tail -3   # configmap "stock-config" not found
kubectl -n m-fix create configmap stock-config --from-literal=MODE=live
```

## M12. Liveness probe with a command

```bash
kubectl -n m-observe patch deploy tracker --type=json -p '[{"op":"add","path":"/spec/template/spec/containers/0/livenessProbe","value":{"exec":{"command":["cat","/tmp/healthy"]},"initialDelaySeconds":5,"periodSeconds":5}}]'
```
