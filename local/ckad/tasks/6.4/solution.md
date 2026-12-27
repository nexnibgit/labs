# Solution for task 6.4: Fix: a Service with no endpoints

**Step 1.** Compare what the desk looks for with what the Pods are.

```bash
kubectl -n fix get svc orders -o jsonpath='{.spec.selector} {.spec.ports}'; echo
kubectl -n fix get pods -l app=orders-api --show-labels
kubectl -n fix get deploy orders -o jsonpath='{.spec.template.spec.containers[0].ports}'; echo
```

**Step 2.** Fix both the selector and the target port.

```bash
kubectl -n fix patch svc orders --type=json -p '[
  {"op":"replace","path":"/spec/selector","value":{"app":"orders-api"}},
  {"op":"replace","path":"/spec/ports/0/targetPort","value":5678}]'
```

**Step 3.** Prove it.

```bash
kubectl -n fix run t --rm -i --restart=Never --image=busybox:1.36 -- wget -qO- -T 3 http://orders
```

Then grade it: `./lab.sh check 6.4`. To practise again from scratch: `./lab.sh start 6.4`.
