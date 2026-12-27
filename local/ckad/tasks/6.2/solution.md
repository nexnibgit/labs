# Solution for task 6.2: Fix: CrashLoopBackOff

**Step 1.** The diary tells you what's missing.

```bash
kubectl -n fix get pods -l app=worker
kubectl -n fix logs deploy/worker
```

**Step 2.** Give it the missing note.

```bash
kubectl -n fix set env deploy/worker QUEUE_URL=redis://queue:6379
kubectl -n fix rollout status deploy/worker
kubectl -n fix logs deploy/worker
```

Then grade it: `./lab.sh check 6.2`. To practise again from scratch: `./lab.sh start 6.2`.
