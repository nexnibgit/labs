# Hints for task 1.2

1. Start from `kubectl run api-logger --image=busybox:1.36 --dry-run=client -o yaml > 1.2.yaml`, then add the second container and the volume in vim.
2. Both commands need a shell: `command: ["sh", "-c", "..."]`.
3. `volumes:` sits under `spec:`; each container lists `volumeMounts:` with the same `name: logs`.
4. Native sidecars (Kubernetes 1.29+) are also accepted: put `log-shipper` under `initContainers:` with `restartPolicy: Always`.

Still stuck? `./lab.sh solution 1.2` shows the full answer.
