# Hints for task 2.3

1. Look at the Service's selector: `kubectl -n release get svc shop -o yaml`.
2. `kubectl patch svc shop -p '{"spec":{"selector":{"app":"shop","color":"green"}}}'` changes it in one step.
3. `kubectl scale deploy shop-blue --replicas=0`.

Still stuck? `./lab.sh solution 2.3` shows the full answer.
