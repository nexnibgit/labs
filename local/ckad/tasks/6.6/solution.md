# Solution for task 6.6: Fix: Pods Running but never Ready

**Step 1.** See why it's not ready.

```bash
kubectl -n fix get pods -l app=front
kubectl -n fix describe pod -l app=front | grep -i readiness
```

**Step 2.** Point the probe at the right door.

```bash
kubectl -n fix patch deploy front --type=json -p '[{"op":"replace","path":"/spec/template/spec/containers/0/readinessProbe/httpGet/port","value":80}]'
kubectl -n fix rollout status deploy/front
```

Then grade it: `./lab.sh check 6.6`. To practise again from scratch: `./lab.sh start 6.6`.
