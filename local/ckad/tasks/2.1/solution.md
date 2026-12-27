# Solution for task 2.1: Roll back a broken update

**Step 1.** Look at the history, then go back one revision.

```bash
kubectl -n release rollout history deploy/web
kubectl -n release rollout undo deploy/web
kubectl -n release rollout status deploy/web
```

**Step 2.** Write the live revision number (it is a new number, not the old one).

```bash
kubectl -n release get deploy web -o jsonpath='{.metadata.annotations.deployment\.kubernetes\.io/revision}' > ~/ckad-lab-out/2.1-revision.txt
cat ~/ckad-lab-out/2.1-revision.txt
```

**Step 3.** Set the strategy and scale.

```bash
kubectl -n release patch deploy web -p '{"spec":{"strategy":{"type":"RollingUpdate","rollingUpdate":{"maxSurge":1,"maxUnavailable":0}}}}'
kubectl -n release scale deploy web --replicas=4
```

Then grade it: `./lab.sh check 2.1`. To practise again from scratch: `./lab.sh start 2.1`.
