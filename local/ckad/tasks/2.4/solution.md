# Solution for task 2.4: One-off Job: count the books

**Step 1.** Job-level fields go under the Job's spec; restartPolicy goes in the Pod template.

```bash
kubectl apply -f - <<'EOF'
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
EOF
```

**Step 2.** Prove it.

```bash
kubectl -n release wait --for=condition=complete job/count-books --timeout=90s
kubectl -n release logs job/count-books
```

Then grade it: `./lab.sh check 2.4`. To practise again from scratch: `./lab.sh start 2.4`.
