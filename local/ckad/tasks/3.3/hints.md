# Hints for task 3.3

1. `runAsUser` and `runAsNonRoot` can go in `spec.securityContext`. `allowPrivilegeEscalation`, `readOnlyRootFilesystem` and `capabilities` only exist in the container's `securityContext`.
2. `capabilities: {drop: ["ALL"]}`
3. Without the `/tmp` volume, nginx crashes with "Read-only file system". Check with `kubectl logs safe-web`.

Still stuck? `./lab.sh solution 3.3` shows the full answer.
