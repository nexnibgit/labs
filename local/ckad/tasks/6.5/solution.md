# Solution for task 6.5: Fix: a NetworkPolicy that blocks the client

**Step 1.** See what's blocking.

```bash
kubectl -n fix-net describe netpol lockdown
```

**Step 2.** Add a policy that lets client in, only to web, only on 80.

```bash
kubectl apply -f - <<'EOF'
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: allow-client-to-web
  namespace: fix-net
spec:
  podSelector:
    matchLabels:
      app: web
  policyTypes: ["Ingress"]
  ingress:
  - from:
    - podSelector:
        matchLabels:
          app: client
    ports:
    - protocol: TCP
      port: 80
EOF
```

**Step 3.** Prove it.

```bash
kubectl -n fix-net exec client -- wget -qO- -T 3 http://web | head -4
```

Then grade it: `./lab.sh check 6.5`. To practise again from scratch: `./lab.sh start 6.5`.
