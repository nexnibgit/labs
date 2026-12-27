# Solution for task 1.2: Sidecar that ships the access log

**Step 1.** Write the Pod. Both containers mount the same `logs` cupboard.

```bash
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

```bash
kubectl -n build wait --for=condition=Ready pod/api-logger --timeout=60s
sleep 6; kubectl -n build logs api-logger -c log-shipper --tail=3
```

Then grade it: `./lab.sh check 1.2`. To practise again from scratch: `./lab.sh start 1.2`.
