# Hints for task 6.3

1. `kubectl describe pod -l app=indexer -n fix`: look for `Last State: Terminated, Reason: ...`.
2. jsonpath: `.status.containerStatuses[0].lastState.terminated.reason`
3. `kubectl set resources deploy/indexer --requests=memory=128Mi --limits=memory=256Mi -n fix`

Still stuck? `./lab.sh solution 6.3` shows the full answer.
