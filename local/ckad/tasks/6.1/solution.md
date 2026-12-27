# Solution for task 6.1: Fix: ImagePullBackOff

**Step 1.** Look at the status and the exact error.

```bash
kubectl -n fix get pods -l app=catalog
kubectl -n fix get pods -l app=catalog --no-headers | awk '{print $3}' | head -1 > ~/ckad-lab-out/6.1-status.txt
kubectl -n fix describe pod -l app=catalog | grep -A2 -i 'failed' | head -6
```

**Step 2.** The image tag is misspelled (`alpne`). Fix it.

```bash
kubectl -n fix set image deploy/catalog nginx=nginx:1.27-alpine
kubectl -n fix rollout status deploy/catalog
```

Then grade it: `./lab.sh check 6.1`. To practise again from scratch: `./lab.sh start 6.1`.
