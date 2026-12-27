# Hints for task 2.2

1. Copy `api-v1`: `kubectl -n release get deploy api-v1 -o yaml > v2.yaml`, then change the name, replicas, labels and text. Delete the `status:`, `uid`, `resourceVersion` and `creationTimestamp` lines.
2. The Deployment's `selector.matchLabels` must match its own template labels: use `app: api` and `version: v2` in both.
3. 3 v1 Pods + 1 v2 Pod = 4 endpoints, so v2 gets about 25%.

Still stuck? `./lab.sh solution 2.2` shows the full answer.
