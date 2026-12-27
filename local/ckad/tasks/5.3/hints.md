# Hints for task 5.3

1. `kubectl describe pod big-order -n observe` (look at Events at the bottom), or `kubectl get events -n observe --field-selector involvedObject.name=big-order`.
2. Most Pod fields can't be edited in place. `kubectl get pod big-order -o yaml > p.yaml`, edit, then `kubectl replace --force -f p.yaml`.

Still stuck? `./lab.sh solution 5.3` shows the full answer.
