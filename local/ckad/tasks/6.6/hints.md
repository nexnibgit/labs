# Hints for task 6.6

1. `kubectl describe pod -l app=front -n fix`: the events say *Readiness probe failed* and show the URL it tried.
2. nginx listens on port 80.
3. `kubectl edit deploy front -n fix`, or a `kubectl patch` with JSON patch on `/spec/template/spec/containers/0/readinessProbe/httpGet/port`.

Still stuck? `./lab.sh solution 6.6` shows the full answer.
