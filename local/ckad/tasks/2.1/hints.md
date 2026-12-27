# Hints for task 2.1

1. `kubectl rollout history deploy/web -n release` lists revisions; `--revision=N` shows one in detail.
2. `kubectl rollout undo deploy/web -n release` goes back one revision. Note: the rollback gets a NEW revision number.
3. The live revision is the annotation `deployment.kubernetes.io/revision` on the Deployment (`kubectl describe` shows it too).
4. Strategy: `spec.strategy.rollingUpdate.maxSurge` and `maxUnavailable`. `kubectl patch` or `kubectl edit` both work.

Still stuck? `./lab.sh solution 2.1` shows the full answer.
