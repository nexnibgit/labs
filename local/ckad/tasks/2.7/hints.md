# Hints for task 2.7

1. `kubectl kustomize DIR` prints what would be applied; `kubectl apply -k DIR` applies it.
2. In the overlay's `kustomization.yaml`: `resources: [../../base]`, `namespace:`, `namePrefix:`, `replicas:`, `images:`, `labels:`.
3. `replicas:` and `images:` refer to the ORIGINAL names (`catalog`, `nginx`), before the prefix.
4. Docs: search *kustomization* on kubernetes.io; the "Declarative Management with Kustomize" page has every field.

Still stuck? `./lab.sh solution 2.7` shows the full answer.
