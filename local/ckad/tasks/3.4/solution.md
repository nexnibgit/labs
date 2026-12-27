# Solution for task 3.4: Requests and limits for the cache

**Step 1.** One command does it.

```bash
kubectl -n secure set resources deploy/cache -c redis --requests=cpu=100m,memory=64Mi --limits=cpu=250m,memory=128Mi
```

**Step 2.** Prove it.

```bash
kubectl -n secure get deploy cache -o jsonpath='{.spec.template.spec.containers[0].resources}'; echo
```

Then grade it: `./lab.sh check 3.4`. To practise again from scratch: `./lab.sh start 3.4`.
