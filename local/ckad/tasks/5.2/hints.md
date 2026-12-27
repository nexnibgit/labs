# Hints for task 5.2

1. `kubectl logs ledger -n observe --previous` (or `-p`). Wait until the Pod has restarted at least once.
2. `kubectl logs checkout -c audit -n observe`. `kubectl get pod checkout -o jsonpath='{.spec.containers[*].name}'` lists the container names.
3. Write the number with `echo 8812 > file`, or cut it out with `grep -o` and `cut`.

Still stuck? `./lab.sh solution 5.2` shows the full answer.
