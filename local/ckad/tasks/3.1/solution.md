# Solution for task 3.1: ConfigMap and Secret into the API Pod

**Step 1.** Create the notice board and the locked mailbox.

```bash
kubectl -n secure create configmap store-config --from-literal=STORE_NAME='NexNib Books' --from-literal=CURRENCY=USD
kubectl -n secure create secret generic db-cred --from-literal=user=bookadmin --from-literal=password=Sh3lf-2026
```

**Step 2.** The Pod reads both.

```bash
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

```bash
kubectl -n secure wait --for=condition=Ready pod/api --timeout=60s
kubectl -n secure exec api -- sh -c 'echo $STORE_NAME $CURRENCY $DB_PASSWORD; cat /etc/db/user'
```

Then grade it: `./lab.sh check 3.1`. To practise again from scratch: `./lab.sh start 3.1`.
