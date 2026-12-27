# Solution for task 2.3: Blue-green: switch all traffic to green

**Step 1.** Point the front desk at green, then park blue at zero.

```bash
kubectl -n release patch svc shop -p '{"spec":{"selector":{"app":"shop","color":"green"}}}'
kubectl -n release scale deploy shop-blue --replicas=0
```

**Step 2.** Prove it: the endpoints are now the green Pods.

```bash
kubectl -n release get endpointslices -l kubernetes.io/service-name=shop
kubectl -n release get pods -l color=green -o wide
```

Then grade it: `./lab.sh check 2.3`. To practise again from scratch: `./lab.sh start 2.3`.
