# Solution for task 6.3: Fix: OOMKilled

**Step 1.** Find the reason.

```bash
kubectl -n fix get pods -l app=indexer
kubectl -n fix get pod -l app=indexer -o jsonpath='{.items[0].status.containerStatuses[0].lastState.terminated.reason}' > ~/ckad-lab-out/6.3-reason.txt
cat ~/ckad-lab-out/6.3-reason.txt
```

**Step 2.** Give it a bigger fuse.

```bash
kubectl -n fix set resources deploy/indexer --requests=memory=128Mi --limits=memory=256Mi
kubectl -n fix rollout status deploy/indexer
```

Then grade it: `./lab.sh check 6.3`. To practise again from scratch: `./lab.sh start 6.3`.
