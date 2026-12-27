# Hints for task 6.2

1. `kubectl logs deploy/worker -n fix` (add `--previous` if the current run has just started).
2. The log names an environment variable. `kubectl set env deploy/worker NAME=VALUE -n fix`.

Still stuck? `./lab.sh solution 6.2` shows the full answer.
