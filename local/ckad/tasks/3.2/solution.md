# Solution for task 3.2: ServiceAccount and RBAC for the inventory app

**Step 1.** Badge, list of doors, key card.

```bash
kubectl -n secure create serviceaccount inventory-sa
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
kubectl -n secure create rolebinding inventory-reads --role=pod-reader --serviceaccount=secure:inventory-sa
```

**Step 2.** Give the badge to the Deployment.

```bash
kubectl -n secure set serviceaccount deploy/inventory inventory-sa
```

**Step 3.** Prove it: yes, yes, no.

```bash
A=--as=system:serviceaccount:secure:inventory-sa
kubectl -n secure auth can-i list pods $A
kubectl -n secure auth can-i get pods/log $A
kubectl -n secure auth can-i delete pods $A
```

Then grade it: `./lab.sh check 3.2`. To practise again from scratch: `./lab.sh start 3.2`.
