# Hints for task 5.1

1. `kubectl edit deploy shelf-web -n observe`, then add `readinessProbe:` and `livenessProbe:` at the same level as `image:`.
2. Fields: `httpGet: {path: /, port: 80}`, `tcpSocket: {port: 80}`, `initialDelaySeconds`, `periodSeconds`, `failureThreshold`.
3. Docs page: "Configure Liveness, Readiness and Startup Probes".

Still stuck? `./lab.sh solution 5.1` shows the full answer.
