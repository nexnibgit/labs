# Solution for task 1.3: Init container prepares the home page

**Step 1.** The init container writes the file into the shared volume; nginx serves it.

```bash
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

```bash
kubectl -n build wait --for=condition=Ready pod/welcome --timeout=60s
kubectl -n build exec welcome -c web -- wget -qO- localhost
```

Then grade it: `./lab.sh check 1.3`. To practise again from scratch: `./lab.sh start 1.3`.
