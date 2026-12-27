# Solution for task 5.1: Readiness and liveness probes

**Step 1.** In the exam you would `kubectl edit` and type the probes under the container. This patch adds the same thing:

```bash
kubectl -n observe patch deploy shelf-web -p '
spec:
  template:
    spec:
      containers:
      - name: web
        readinessProbe:
          httpGet:
            path: /
            port: 80
          initialDelaySeconds: 5
          periodSeconds: 5
        livenessProbe:
          tcpSocket:
            port: 80
          periodSeconds: 10
          failureThreshold: 3
'
```

**Step 2.** Prove it.

```bash
kubectl -n observe rollout status deploy/shelf-web
kubectl -n observe describe deploy shelf-web | grep -E 'Liveness|Readiness'
```

Then grade it: `./lab.sh check 5.1`. To practise again from scratch: `./lab.sh start 5.1`.
